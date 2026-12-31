#!/usr/bin/env python3
"""Export self-contained review packs for external/cross-model referees and import their reports back.

Directory layout created by ``--export`` (separates full vs. blind packs so sending ``blind/`` is always safe):
    <out>/
      full/
        01_full_review_pack.md
        <slug>.pdf                    (if manuscript/main.pdf exists)
      blind/
        02_blind_reconstruction_pack.md   (Tier 1: definitions + theorems + lemmas)
        02_blind_tier0_pack.md            (Tier 0: definitions + headline theorems only)
        03_lean_backtranslation_pack.md   (if paper has Lean files; docstrings/comments stripped)
      canary_key.json                     (only with --with-canary; kept OUTSIDE blind/)
      manifest.json

Usage:
    ~/.venv/bin/python shared/scripts/referee_pack.py --paper <slug> --export [--round N] [--include-lean] [--with-canary]
    ~/.venv/bin/python shared/scripts/referee_pack.py --paper <slug> --export [--round N] --theorem thm:main
    ~/.venv/bin/python shared/scripts/referee_pack.py --paper <slug> --import [--round N] \\
        --review <full_review.md> [--review <second_review.md>] [--blind <blind_notes.md>] [--canary hit|miss]
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import re
import shutil
import sys
from pathlib import Path

from check_citations import resolve_paper_dir
from claims_audit import CLAIM_ENVS, DEFN_ENVS, strip_proof_envs
from paper_state import (
    DEFAULT_LEAN_ROOT,
    _extract_verdict,
    freshness,
    lean_files,
    lean_module,
    load_state,
    manuscript_hash,
    record_referee_event,
    referee_report_problems,
)

STRIP_VERSION = "2"

INPUT_RE = re.compile(r"\\(?:input|include|subfile)\{([^}]+)\}")
COMMENT_RE = re.compile(r"(?m)(?<!\\)%.*$")
IFFALSE_RE = re.compile(r"\\iffalse\b.*?\\fi\b", re.S)
COMMENT_ENV_RE = re.compile(r"\\begin\{comment\}.*?\\end\{comment\}", re.S)
BLIND_KEEP_RE = re.compile(r"%[ \t]*BLIND-KEEP:start\b(.*?)%[ \t]*BLIND-KEEP:end\b", re.S)
PACK_HASH_RE = re.compile(r"<!--\s*referee-pack-hash:\s*([0-9a-f]{8,64})\s*-->", re.I)
ROUND_RE = re.compile(r"<!--\s*referee-round:\s*(\d+)\s*-->", re.I)
ROUND_DIR_RE = re.compile(r"^round(\d+)$", re.I)
STRIP_VER_RE = re.compile(r"<!--\s*referee-strip-version:\s*([^\s>]+)\s*-->", re.I)
# Matches full value including `<YOUR_MODEL_NAME>` so placeholders are caught instead of dropped.
MODEL_HEADER_RE = re.compile(r"<!--\s*(?:referee-models?|blind-model):\s*(.+?)\s*-->", re.I)
LABEL_RE = re.compile(r"\\label\{([^}]+)\}")
CUSTOM_PROOF_ENV_RE = re.compile(r"\\newenvironment\{([A-Za-z*]*proof[A-Za-z*]*)\}", re.I)
PREAMBLE_DECL_RE = re.compile(
    r"(?m)^\s*\\(?:newcommand|renewcommand|providecommand|newtheorem|DeclareMathOperator)\b[^\n]*$"
)

EXTRA_KEEP_ENVS = ("assumption", "condition", "hypothesis", "remark", "example")
HEADLINE_ENVS = ("theorem", "thm", "corollary", "cor")
ALL_KEEP_ENVS = tuple(dict.fromkeys(CLAIM_ENVS + DEFN_ENVS + EXTRA_KEEP_ENVS))
TIER0_KEEP_ENVS = tuple(dict.fromkeys(HEADLINE_ENVS + DEFN_ENVS + ("assumption", "condition", "hypothesis")))

KEEP_ENV_RE = re.compile(
    r"\\begin\{(" + "|".join(ALL_KEEP_ENVS) + r")\*?\}(?:\[[^\]]*\])?.*?\\end\{\1\*?\}",
    re.S,
)
TIER0_KEEP_ENV_RE = re.compile(
    r"\\begin\{(" + "|".join(TIER0_KEEP_ENVS) + r")\*?\}(?:\[[^\]]*\])?.*?\\end\{\1\*?\}",
    re.S,
)
CLAIM_ONLY_RE = re.compile(
    r"\\begin\{(" + "|".join(CLAIM_ENVS) + r")\*?\}(?:\[[^\]]*\])?.*?\\end\{\1\*?\}",
    re.S,
)
DEFAULT_PROOF_ENVS = ("proof", "proof*", "pf", "pf*", "proofsketch", "proofsketch*", "myproof", "sketch")

LEAK_RE = re.compile(
    r"proof\s+(?:sketch|idea|outline|of)|by\s+induction|we\s+now\s+prove"
    r"|it\s+follows\s+from\s+(?:Lemma|Proposition|Theorem)",
    re.I,
)


def _utc_now() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")


def _number_lines(text: str) -> str:
    lines = text.splitlines()
    width = max(3, len(str(len(lines))))
    return "\n".join(f"{i:>{width}} | {line}" for i, line in enumerate(lines, 1))


def collect_tex_files(
    main_tex: Path,
    seen: set[Path] | None = None,
    root: Path | None = None,
) -> list[Path]:
    """Return ordered list of .tex files reachable from main.tex via \\input/\\include/\\subfile."""
    root = root or main_tex.parent
    seen = seen if seen is not None else set()
    p = main_tex.resolve()
    if p in seen or not p.exists():
        return []
    seen.add(p)
    out = [p]
    raw = p.read_text(encoding="utf-8", errors="ignore")
    scan = COMMENT_RE.sub("", raw)
    for m in INPUT_RE.finditer(scan):
        rel = m.group(1).strip()
        name = rel if rel.endswith(".tex") else rel + ".tex"
        cand = next((c for c in (root / name, p.parent / name) if c.exists()), None)
        if cand is None:
            print(f"WARNING: {p.name}: \\input{{{rel}}} not found", file=sys.stderr)
            continue
        out.extend(collect_tex_files(cand, seen, root))
    return out


def _detect_custom_proof_envs(tex_files: list[Path]) -> tuple[str, ...]:
    extra: list[str] = []
    for tf in tex_files:
        txt = tf.read_text(encoding="utf-8", errors="ignore")
        for m in CUSTOM_PROOF_ENV_RE.finditer(txt):
            name = m.group(1)
            extra.append(name)
            if not name.endswith("*"):
                extra.append(name + "*")
    return tuple(dict.fromkeys(DEFAULT_PROOF_ENVS + tuple(extra)))


def leak_scan(rel: str, stripped: str) -> list[str]:
    """Warn about phrases that might leak proof ideas inside blind packs."""
    hits: list[str] = []
    for i, line in enumerate(stripped.splitlines(), 1):
        if line.lstrip().startswith("% ["):
            continue
        if LEAK_RE.search(line):
            msg = f"WARNING: possible proof leak {rel}:{i}: {line.strip()[:80]}"
            print(msg, file=sys.stderr)
            hits.append(msg)
    return hits


def strip_proofs_for_blind(
    path: Path,
    text: str,
    *,
    tier: int = 1,
    proof_envs: tuple[str, ...] = DEFAULT_PROOF_ENVS,
    theorem_filter: str | None = None,
) -> str:
    """Strip comments, \\iffalse, comment envs, and proof environments with nesting-depth tracking.

    - ``tier=1`` keeps definitions, standing assumptions, remarks, examples, lemmas, and theorems.
    - ``tier=0`` keeps definitions, assumptions, and headline theorems/corollaries only (strips lemmas).
    - ``theorem_filter`` keeps definitions plus only the claim environment containing ``\\label{<filter>}``.
    """
    kept_blocks: list[str] = []

    def _stash_keep(m: re.Match[str]) -> str:
        idx = len(kept_blocks)
        kept_blocks.append(m.group(1).strip())
        return f"\n@@BLIND_KEEP_SLOT_{idx}@@\n"

    text = BLIND_KEEP_RE.sub(_stash_keep, text)
    text = COMMENT_ENV_RE.sub("% [COMMENT ENV STRIPPED]", text)
    text = IFFALSE_RE.sub("% [IFFALSE STRIPPED]", text)
    text = COMMENT_RE.sub("", text)
    cleaned = strip_proof_envs(text, env_names=proof_envs)

    # Restore explicitly marked standing-assumption prose blocks
    for idx, block in enumerate(kept_blocks):
        cleaned = cleaned.replace(f"@@BLIND_KEEP_SLOT_{idx}@@", block)

    if theorem_filter:
        env_re = KEEP_ENV_RE
        kept: list[str] = []
        for m in env_re.finditer(cleaned):
            blk = m.group(0)
            env_name = m.group(1)
            if env_name in DEFN_ENVS or env_name in ("assumption", "condition", "hypothesis"):
                kept.append(blk)
            elif f"\\label{{{theorem_filter}}}" in blk:
                kept.append(blk)
        macros = PREAMBLE_DECL_RE.findall(cleaned)
        parts = macros + kept
        return "\n\n".join(parts) if parts else "% [NO MATCHING DEFINITIONS OR CLAIM IN FILE]"

    if tier == 0:
        macros = PREAMBLE_DECL_RE.findall(cleaned)
        kept = [m.group(0) for m in TIER0_KEEP_ENV_RE.finditer(cleaned)]
        kept.extend(kept_blocks)
        if not macros and not kept:
            return "% [NO DEFINITIONS OR HEADLINE THEOREMS IN FILE]"
        return "% [TIER 0: LEMMAS AND NON-STATEMENT PROSE STRIPPED]\n\n" + "\n\n".join(macros + kept)

    # Heuristic-free proof-heavy file filter: if stripping proofs removed >0 blocks and file name
    # suggests proofs/appendix/supplement, retain declarations + statement/definition/assumption envs.
    stem = path.stem.lower()
    if any(k in stem for k in ("proof", "appendix", "supplement")):
        macros = PREAMBLE_DECL_RE.findall(cleaned)
        kept = [m.group(0) for m in KEEP_ENV_RE.finditer(cleaned)]
        kept.extend(kept_blocks)
        if kept or macros:
            return "% [NON-STATEMENT PROSE IN PROOF/APPENDIX FILE STRIPPED]\n\n" + "\n\n".join(macros + kept)
        return "% [ENTIRE PROOF/APPENDIX FILE STRIPPED FOR BLIND RECONSTRUCTION]"
    return cleaned


def strip_lean_for_blind(text: str) -> str:
    """Strip Lean line comments (-- ...), block comments (/- ... -/), and docstrings (/-- ... -/)."""
    out: list[str] = []
    i = 0
    n = len(text)
    depth = 0
    in_str = False
    while i < n:
        ch = text[i]
        nxt = text[i + 1] if i + 1 < n else ""
        if depth > 0:
            if ch == "/" and nxt == "-":
                depth += 1
                i += 2
            elif ch == "-" and nxt == "/":
                depth -= 1
                i += 2
            else:
                i += 1
            continue
        if in_str:
            out.append(ch)
            if ch == "\\" and i + 1 < n:
                out.append(text[i + 1])
                i += 2
                continue
            if ch == '"':
                in_str = False
            i += 1
            continue
        if ch == '"':
            in_str = True
            out.append(ch)
            i += 1
        elif ch == "/" and nxt == "-":
            depth = 1
            i += 2
        elif ch == "-" and nxt == "-":
            while i < n and text[i] != "\n":
                i += 1
        else:
            out.append(ch)
            i += 1
    # Collapse excessive blank lines
    cleaned = re.sub(r"\n{3,}", "\n\n", "".join(out))
    return cleaned.strip() + "\n"


def _apply_simple_canary(blind_text: str) -> tuple[str, dict | None]:
    """Mutate one inequality operator inside a claim statement for canary testing (never edits repo files)."""
    swaps = [
        (r"\\leq\b", r"\\geq"),
        (r"\\le\b", r"\\ge"),
        (r"\\geq\b", r"\\leq"),
        (r"\\ge\b", r"\\le"),
    ]
    for m in CLAIM_ONLY_RE.finditer(blind_text):
        blk = m.group(0)
        labels = LABEL_RE.findall(blk)
        label = labels[0] if labels else "unknown"
        for pat, repl in swaps:
            sm = re.search(pat, blk)
            if sm:
                orig = sm.group(0)
                mutated_blk = blk[: sm.start()] + repl.replace("\\\\", "\\") + blk[sm.end() :]
                new_text = blind_text[: m.start()] + mutated_blk + blind_text[m.end() :]
                key = {
                    "label": label,
                    "mutation": f"{orig} -> {repl.replace('\\\\', '\\')}",
                    "kind": "inequality_flip",
                    "created_at": _utc_now(),
                }
                return new_text, key
    return blind_text, None


def _verification_snapshot(paper_dir: Path) -> str:
    fr = freshness(paper_dir)
    st = load_state(paper_dir)
    lines = [
        f"- **Manuscript hash:** `{fr['manuscript_hash']}`",
        f"- **Strip version:** `{STRIP_VERSION}`",
        f"- **LaTeX build:** `{'fresh' if fr['latex_fresh'] else 'STALE / missing'}`",
    ]
    mod = lean_module(paper_dir)
    if mod:
        lean_status = "fresh" if fr["lean_fresh"] else "STALE / unaudited"
        lines.append(f"- **Lean module:** `{mod}` (`{lean_status}`, problems: {len(fr['lean_problems'])})")
        axioms = st.get("lean_axioms") or {}
        if axioms:
            clean = [d for d, ax in sorted(axioms.items()) if "sorryAx" not in ax]
            sorry = [d for d, ax in sorted(axioms.items()) if "sorryAx" in ax]
            lines.append(f"  - Declarations without `sorryAx`: {len(clean)} ({', '.join(f'`{d}`' for d in clean[:12])}{' ...' if len(clean) > 12 else ''})")
            if sorry:
                lines.append(f"  - Declarations with `sorryAx`: {len(sorry)} ({', '.join(f'`{d}`' for d in sorry[:12])})")
    else:
        lines.append("- **Lean module:** none")

    py_checks = st.get("py_checks") or {}
    if py_checks:
        summary = ", ".join(
            f"`{k}` ({'PASS' if v.get('ok') else 'FAIL'})" for k, v in sorted(py_checks.items())
        )
        lines.append(f"- **Recorded Python checks:** {summary}")
    else:
        lines.append("- **Recorded Python checks:** none")
    return "\n".join(lines)


def _read_optional(path: Path) -> str | None:
    if not path.exists():
        return None
    return path.read_text(encoding="utf-8", errors="ignore").strip()


def _existing_round_dirs(paper_dir: Path) -> list[tuple[int, Path]]:
    base = paper_dir / "docs" / "referee_pack"
    if not base.exists():
        return []
    found: list[tuple[int, Path]] = []
    for p in base.iterdir():
        if p.is_dir():
            m = ROUND_DIR_RE.match(p.name)
            if m:
                found.append((int(m.group(1)), p))
    return sorted(found, key=lambda x: x[0])


def _resolve_round(paper_dir: Path, explicit_round: int | None, out_dir: Path | None) -> int:
    if explicit_round is not None:
        if explicit_round < 1:
            raise SystemExit("--round must be a positive integer (>= 1).")
        return explicit_round
    if out_dir is not None:
        m = ROUND_DIR_RE.match(out_dir.name)
        if m:
            return int(m.group(1))
    existing = _existing_round_dirs(paper_dir)
    if existing:
        return existing[-1][0] + 1
    legacy_manifest = paper_dir / "docs" / "referee_pack" / "manifest.json"
    if legacy_manifest.exists():
        try:
            data = json.loads(legacy_manifest.read_text(encoding="utf-8"))
            prev = int(data.get("round") or 1)
            return prev + 1
        except Exception:
            return 2
    return 1


def build_full_review_pack(paper_dir: Path, include_lean: bool = False, *, round_num: int = 1) -> str:
    mh = manuscript_hash(paper_dir)
    now = _utc_now()
    main_tex = paper_dir / "manuscript" / "main.tex"
    tex_files = collect_tex_files(main_tex) if main_tex.exists() else []
    out_filename = f"round{round_num}_full_review_<model-slug>_{paper_dir.name}.md"
    ex_filename = f"round{round_num}_full_review_claude-sonnet-5-6_{paper_dir.name}.md"

    round_bandaid_instruction = ""
    round_bandaid_template = ""
    if round_num >= 2:
        round_bandaid_instruction = (
            f"5. **Round {round_num} Anti-Band-Aid Audit (MANDATORY for Round >= 2):** "
            f"Inspect whether revisions from Round {round_num - 1} merely bandaged flaws by adding "
            f"unrealistic/artificial hypotheses, silently weakening headline theorems, moving gaps into "
            f"unverified remarks, or introducing new contradictions elsewhere in the manuscript.\n"
        )
        round_bandaid_template = (
            f"# Round {round_num} Anti-Band-Aid Audit\n"
            f"<Check whether Round {round_num - 1} fixes introduced artificial hypotheses, silent weakenings, or new contradictions>\n\n"
        )

    parts = [
        f"<!-- referee-pack-paper: {paper_dir.name} -->",
        f"<!-- referee-round: {round_num} -->",
        f"<!-- referee-pack-hash: {mh} -->",
        f"<!-- referee-strip-version: {STRIP_VERSION} -->",
        f"<!-- referee-pack-generated-at: {now} -->",
        "",
        f"# External Adversarial Referee Pack (Round {round_num}) — `{paper_dir.name}`",
        "",
        "## Instructions for the External Referee (Zero-Sycophancy / Iron-Tight Charter)",
        "",
        f"This is **External Review Round {round_num}** for manuscript `{paper_dir.name}`.",
        "You are an independent, uncompromising, adversarial journal referee for a pure mathematics manuscript (probability theory, functional inequalities, PDEs, or mathematical statistics).",
        "",
        "### Non-Negotiable Operating Rules (Guilty Until Proven Innocent)",
        "- **Default prior is REJECT.** Zero flattery, zero diplomatic softening, zero opening praise. The manuscript must prove every single claim deserves to survive.",
        '- **Zero tolerance for hand-waving:** Never accept phrases such as `"standard"`, `"straightforward"`, `"easily seen"`, `"similarly"`, `"by density"`, or `"integration by parts"` on trust. Any logical leap or omitted convergence/boundary/regularity justification that you cannot verify line-by-line is a **GAP (Major Issue)**, never `"Future work"`.',
        "- **Evidence-Locked Harshness & Quantifier Self-Check:** Every Major issue or Kill-Shot MUST specify (a) exact coordinates (`file:line`, equation, theorem label), (b) the exact failure mechanism, and (c) the minimal concrete fix. **Before declaring any claim `BROKEN` or alleging a counterexample, write out the exact quantifier order (`∀` vs. `∃`) and explicitly test on a concrete instance that your counterexample satisfies EVERY hypothesis of the theorem.**",
        "- **Zero fabricated citations:** Tag every prior-art / overlap reference as `[Verified DOI/arXiv/URL]` (if checked via search/metadata) or `[From Memory — Needs API Check]`. Never invent papers, DOIs, or theorem numbers.",
        "- **Active Falsification (Pure Mathematics):** Do NOT read passively. Actively construct at least 1–2 extreme test cases / boundary probes (e.g., for probability: degenerate/atomic/heavy-tailed/lattice/extreme Bernoulli `p → 0`; for functional inequalities & PDEs: boundary dimensions `N = 1, 2`, degenerate multiplicity `k ≡ 0` or reducible groups, critical exponents `p = N` or `d_k = 2`, boundary/singularity tent/bump/bubble cutoffs, signed vs. nonnegative weights `W ≥ 0`). Independently hand-verify at least one explicit constant or critical integration-by-parts / limit-interchange step in the proofs.",
        "- **100% Coverage Anti-Skimming Rule:** You MUST audit EVERY labelled theorem, proposition, lemma, and corollary in the Claim-by-Claim Audit Table below using one of four statuses: `VERIFIED` / `GAP` / `BROKEN` / `UNVERIFIED`. Honestly mark anything you did not verify line-by-line as `UNVERIFIED`; never rubber-stamp `OK`.",
        "- **Lean Scope Fidelity (if Lean files/claims are present):** Explicitly check whether the manuscript overclaims machine verification (e.g., phrasing Tier 2 finite-dimensional algebraic/spectral cores as if infinite-dimensional analytic theorems were formalized).",
        "",
        "Audit the manuscript below ruthlessly from all perspectives:",
        "1. **Proof Rigor (Referee A):** Check every step line-by-line for logical leaps, quantifier errors, missing measurability/integrability/tightness/positivity/domain-regularity/density/boundary-vanishing conditions, unjustified limit-integral swaps (MCT/Fatou/DCT/Vitali/Fubini-Tonelli/Brezis-Lieb), and wrong constants or bound directions.",
        "2. **Assumptions & Counterexamples (Referee B):** Test whether any hypothesis is missing, contradictory, vacuous, or redundant; actively attempt to break inequalities/lemmas via explicit extreme-regime counterexamples.",
        "3. **Notation, Citations & Ledger Sync (Referee C):** Cross-check `docs/notation.md`, `docs/proof_map.md`, `docs/lit_matrix.md`, `literature/references.bib`, Lean sources (if included), and the manuscript for notation drift, unverified theorem attributions, or overclaimed statuses.",
        "4. **Editor Assessment (Rename/Folklore & Venue Calibration):** Judge novelty relative to `docs/lit_matrix.md` and independently known literature (strip author terminology and run a Rename/Folklore check under neighboring fields' names), test whether main results collapse to 3–5 line corollaries via rescaling/conjugation, flag any overclaiming in abstract/intro, and give brutally honest venue calibration.",
        round_bandaid_instruction.rstrip("\n") if round_bandaid_instruction else "",
        "",
        "### Mandatory File Deliverable & Output Format",
        "",
        f"- **Always save/export your full report as a single `.md` file** (if your environment supports file creation/download, create the file directly; otherwise output one clean, self-contained Markdown document ready to save verbatim) named:",
        f"  `{out_filename}`",
        f"  (example: `{ex_filename}`).",
        f"- **Must include the exact review round (`Round {round_num}`) and your exact model name** in both the filename, the top metadata comments, and the document title (do not modify the round or hash; replace `<YOUR_MODEL_NAME>` with your exact model name, e.g. `claude-opus-4-6` or `gpt-6` — do not leave angle brackets or write `inherit`):",
        "",
        "```markdown",
        f"<!-- referee-round: {round_num} -->",
        f"<!-- referee-pack-hash: {mh} -->",
        "<!-- referee-model: <YOUR_MODEL_NAME> -->",
        "",
        f"# External Referee Report — Round {round_num} (`<YOUR_MODEL_NAME>`)",
        "",
        "# Overall Verdict",
        "<One of: Accept / Minor Revision / Major Revision / Reject, plus blunt 2-3 sentence rationale (zero flattery)>",
        "",
        "# Top 3 Kill-Shots",
        "<!-- Required even under Minor Revision: the 3 sharpest weaknesses an Annals / JFA / Calc. Var. PDE referee would use to reject -->",
        "1. **KS1** (`file:line` / Claim): <Exact fatal weakness, mechanism, and minimal fix>",
        "2. **KS2** (`file:line` / Claim): <Exact fatal weakness, mechanism, and minimal fix>",
        "3. **KS3** (`file:line` / Claim): <Exact fatal weakness, mechanism, and minimal fix>",
        "",
        "# Editor Assessment",
        "<Novelty vs. prior work (tag every external ref `[Verified DOI/arXiv/URL]` or `[From Memory — Needs API Check]`), Rename/Folklore test, triviality/collapse check, overclaiming & Lean-scope check, honest venue calibration>",
        "",
        "# Major Issues",
        "- **M1** (`file:line` / Theorem X): <Exact logical gap or error, quantifier/hypothesis self-check, failure mechanism, and minimal concrete fix>",
        "(Write `None found.` only if genuinely no major issue exists.)",
        "",
        "# Claim-by-Claim Audit Table",
        "| Label | Status (`VERIFIED`/`GAP`/`BROKEN`/`UNVERIFIED`) | What Was Actually Checked / Exact Gap |",
        "| :--- | :---: | :--- |",
        "| `<label>` | `VERIFIED` / `GAP` / `BROKEN` / `UNVERIFIED` | <1-line verification note, extreme case tested, or exact gap> |",
        "",
        round_bandaid_template.rstrip("\n") if round_bandaid_template else "",
        "# Minor Issues & Notation Discrepancies",
        "- **m1** (`file:line`): <Issue and suggested improvement>",
        "",
        "# Typos",
        "- **T1** (`file:line`): <Typo>",
        "",
        "# Verification Summary",
        "<Active falsification test cases executed, constants/IBP steps independently hand-verified, citation/attribution spot-checks, and Lean scope/alignment audit>",
        "```",
        "",
        "---",
        "",
        "## Automated Verification Status at Export Time",
        "",
        f"- **Review round:** `Round {round_num}`",
        _verification_snapshot(paper_dir),
        "",
        "---",
        "",
        "## Manuscript Sources (Line-Numbered)",
        "",
    ]

    for tf in tex_files:
        rel = tf.relative_to(paper_dir).as_posix()
        parts.extend([
            f"### File: `{rel}`",
            "",
            "```latex",
            _number_lines(tf.read_text(encoding="utf-8", errors="ignore")),
            "```",
            "",
        ])

    for title, rel_path, lang in (
        ("Notation Dictionary (`docs/notation.md`)", "docs/notation.md", "markdown"),
        ("Proof Map & Claims Ledger (`docs/proof_map.md`)", "docs/proof_map.md", "markdown"),
        ("Literature Matrix & Attribution Ledger (`docs/lit_matrix.md`)", "docs/lit_matrix.md", "markdown"),
        ("Bibliography (`literature/references.bib`)", "literature/references.bib", "bibtex"),
    ):
        content = _read_optional(paper_dir / rel_path)
        if content:
            parts.extend([f"## {title}", "", f"```{lang}", content, "```", ""])

    if include_lean:
        mod = lean_module(paper_dir)
        if mod:
            lfiles = [f for f in lean_files(mod, DEFAULT_LEAN_ROOT) if "SharedProb" not in f.parts]
            if lfiles:
                parts.extend(["## Lean 4 Formalization Sources (for Alignment Audit)", ""])
                for lf in lfiles:
                    parts.extend([
                        f"### Lean File: `{lf.name}`",
                        "",
                        "```lean",
                        _number_lines(lf.read_text(encoding="utf-8", errors="ignore")),
                        "```",
                        "",
                    ])

    return "\n".join(parts).rstrip() + "\n"


def build_blind_pack(
    paper_dir: Path,
    *,
    tier: int = 1,
    theorem_filter: str | None = None,
    round_num: int = 1,
) -> str:
    mh = manuscript_hash(paper_dir)
    now = _utc_now()
    main_tex = paper_dir / "manuscript" / "main.tex"
    tex_files = collect_tex_files(main_tex) if main_tex.exists() else []
    proof_envs = _detect_custom_proof_envs(tex_files)

    tier_label = (
        f"Tier 0 (Definitions + Headline Theorems only)"
        if tier == 0
        else f"Tier 1 (Definitions + Theorems + Lemmas)"
    )
    if theorem_filter:
        tier_label += f" — focused on `{theorem_filter}`"
    out_filename = f"round{round_num}_blind_tier{tier}_<model-slug>_{paper_dir.name}.md"
    ex_filename = f"round{round_num}_blind_tier{tier}_claude-sonnet-5-6_{paper_dir.name}.md"

    parts = [
        f"<!-- referee-pack-paper: {paper_dir.name} -->",
        f"<!-- referee-round: {round_num} -->",
        f"<!-- referee-pack-hash: {mh} -->",
        f"<!-- referee-strip-version: {STRIP_VERSION} -->",
        f"<!-- referee-blind-tier: {tier} -->",
        f"<!-- referee-pack-generated-at: {now} -->",
        "",
        f"# Blind Proof Reconstruction Pack (Round {round_num} — {tier_label}) — `{paper_dir.name}`",
        "",
        "## Instructions for the Blind Prover (Zero-Sycophancy & Active Falsification)",
        "",
        f"This is **External Review Round {round_num}** (Blind Tier {tier}) for manuscript `{paper_dir.name}`.",
        "All proofs (and LaTeX comments / `\\iffalse` blocks) have been stripped from the manuscript below.",
        "You are given **only** the definitions, standing assumptions, notation, and statements.",
        "**Operating rules (STRICT):** Default prior is skeptical — zero flattery, never assume a statement holds without checking extreme regimes (`N = 1`, `k ≡ 0`, boundary/degenerate parameters, critical exponents, sign flips). **Before marking `Suspected false / too strong: yes`, explicitly verify the exact quantifier order (`∀` vs. `∃`) and check on a concrete instance that your counterexample satisfies EVERY hypothesis.**",
        "For **every** labelled theorem/lemma/proposition/corollary present below:",
        '1. Reconstruct a proof strategy from scratch (no hand-waving `"standard"` steps).',
        "2. Explicitly list every **hidden hypothesis, side condition, or non-trivial technical step** required.",
        "3. Actively probe extreme cases and flag any statement that looks **false, vacuous, too strong, reversed, or missing a hypothesis**.",
        "",
        "### Mandatory File Deliverable & Output Format (include every `\\label{...}`)",
        "",
        f"- **Always save/export your complete notes as a single `.md` file** (if your environment supports file creation/download, create the file directly; otherwise output one clean, self-contained Markdown document ready to save verbatim) named:",
        f"  `{out_filename}`",
        f"  (example: `{ex_filename}`).",
        f"- **Must include the exact review round (`Round {round_num}`) and your exact model name** in both the filename, the top metadata comments, and the document title (replace `<YOUR_MODEL_NAME>` — do not leave angle brackets or write `inherit`):",
        "",
        "```markdown",
        f"<!-- referee-round: {round_num} -->",
        f"<!-- referee-pack-hash: {mh} -->",
        f"<!-- referee-strip-version: {STRIP_VERSION} -->",
        "<!-- blind-model: <YOUR_MODEL_NAME> -->",
        "",
        f"# Blind Proof Reconstruction Notes — Round {round_num} (`<YOUR_MODEL_NAME>`)",
        "",
        "## Top 3 Kill-Shots (Blind)",
        "1. `<label>`: <Hardest bottleneck, suspected missing hypothesis, or potential counterexample>",
        "2. `<label>`: <...>",
        "3. `<label>`: <...>",
        "",
        "## Claim-by-Claim Blind Reconstruction",
        "- **Theorem/Lemma `<label>`:**",
        "  - Status: `RECONSTRUCTED` / `GAP` / `BROKEN` / `UNVERIFIED`",
        "  - Strategy: <outline>",
        "  - Hidden assumptions: <H1, H2, ... or none>",
        "  - Stuck at: <exact step or none>",
        "  - Confidence: low / medium / high",
        "  - Suspected false / too strong: yes/no + quantifier self-check & concrete test instance",
        "```",
        "",
        "---",
        "",
    ]

    notation = _read_optional(paper_dir / "docs" / "notation.md")
    if notation:
        leak_scan("docs/notation.md", notation)
        parts.extend(["## Notation Dictionary (`docs/notation.md`)", "", "```markdown", notation, "```", ""])

    parts.extend(["## Manuscript Statements & Definitions (Proofs Stripped)", ""])
    for tf in tex_files:
        rel = tf.relative_to(paper_dir).as_posix()
        stripped = strip_proofs_for_blind(
            tf,
            tf.read_text(encoding="utf-8", errors="ignore"),
            tier=tier,
            proof_envs=proof_envs,
            theorem_filter=theorem_filter,
        )
        leak_scan(rel, stripped)
        parts.extend([
            f"### File: `{rel}`",
            "",
            "```latex",
            stripped,
            "```",
            "",
        ])

    return "\n".join(parts).rstrip() + "\n"


def build_lean_blind_pack(paper_dir: Path, *, round_num: int = 1) -> str | None:
    """Build a Lean-only blind back-translation pack (docstrings & comments stripped, zero .tex)."""
    mod = lean_module(paper_dir)
    if not mod:
        return None
    lfiles = [f for f in lean_files(mod, DEFAULT_LEAN_ROOT) if "SharedProb" not in f.parts]
    if not lfiles:
        return None

    mh = manuscript_hash(paper_dir)
    now = _utc_now()
    out_filename = f"round{round_num}_blind_lean_<model-slug>_{paper_dir.name}.md"
    ex_filename = f"round{round_num}_blind_lean_grok-4.5_{paper_dir.name}.md"
    parts = [
        f"<!-- referee-pack-paper: {paper_dir.name} -->",
        f"<!-- referee-round: {round_num} -->",
        f"<!-- referee-pack-hash: {mh} -->",
        f"<!-- referee-strip-version: {STRIP_VERSION} -->",
        f"<!-- referee-pack-generated-at: {now} -->",
        "",
        f"# Blind Lean-to-English Back-Translation Pack (Round {round_num}) — `{paper_dir.name}`",
        "",
        "## Instructions (Zero-Sycophancy Lean Fidelity Audit)",
        "",
        f"This is **External Review Round {round_num}** (Blind Lean Back-Translation) for `{paper_dir.name}`.",
        "Do NOT read any `.tex` file. Translate each public Lean declaration below back into precise",
        "mathematical English strictly from its **formal type signature and definitions** (ignore suggestive names).",
        "Be ruthlessly literal: flag whether each theorem is a genuine domain theorem or a self-contained scalar/algebraic lemma",
        "unlinked to analytic objects, and watch specifically for coercions (`ℕ → ℝ`), junk values (`x / 0 = 0`, `Real.sqrt` on negatives),",
        "hidden typeclass hypotheses, unused or redundant hypotheses, vacuous hypotheses, filter semantics (`∀ᶠ`),",
        "finite vs. σ-finite measures, and `sorry` / non-standard axioms.",
        "",
        "### Mandatory File Deliverable & Output Format",
        "",
        f"- **Always save/export your complete notes as a `.md` file** (if your environment supports file creation/download, create the file directly; otherwise output one clean, self-contained Markdown document ready to save verbatim) named:",
        f"  `{out_filename}`",
        f"  (example: `{ex_filename}`).",
        f"- **Must include the exact review round (`Round {round_num}`) and your exact model name** in both the filename, the top metadata comments, and the document title (replace `<YOUR_MODEL_NAME>` — do not leave angle brackets):",
        "",
        "```markdown",
        f"<!-- referee-round: {round_num} -->",
        f"<!-- referee-pack-hash: {mh} -->",
        f"<!-- referee-strip-version: {STRIP_VERSION} -->",
        "<!-- blind-model: <YOUR_MODEL_NAME> -->",
        "",
        f"# Blind Lean Back-Translation Notes — Round {round_num} (`<YOUR_MODEL_NAME>`)",
        "- **Lean declaration `<name>`:**",
        "  - Quantifiers & domains: ...",
        "  - Hypotheses (incl. typeclass/implicit): H1, H2, ...",
        "  - Conclusion (exact inequality, constants, direction): ...",
        "  - Coercions / junk-value risks: ...",
        "  - Vacuity witness (concrete instance satisfying all hypotheses): ...",
        "  - Axioms / sorry: ...",
        "```",
        "",
        "---",
        "",
    ]
    for lf in lfiles:
        stripped = strip_lean_for_blind(lf.read_text(encoding="utf-8", errors="ignore"))
        parts.extend([
            f"### Lean File: `{lf.name}`",
            "",
            "```lean",
            stripped.rstrip(),
            "```",
            "",
        ])
    return "\n".join(parts).rstrip() + "\n"


def _fmt_size_kb(path: Path) -> str:
    if not path.exists():
        return "—"
    sz = path.stat().st_size
    if sz < 1024:
        return f"{sz} B"
    return f"{sz / 1024:.1f} KB"


def build_send_guide(
    paper_dir: Path,
    out_dir: Path,
    *,
    round_num: int,
    mh: str,
    include_lean: bool,
    has_pdf: bool,
    has_lean_blind: bool,
    has_canary: bool,
    claim_count: int,
    theorem_filter: str | None = None,
) -> str:
    """Build a human-friendly per-round guide explaining each exported file and how to send 1 file per model."""
    slug = paper_dir.name
    now = _utc_now()
    full_md = out_dir / "full" / "01_full_review_pack.md"
    full_pdf = out_dir / "full" / f"{slug}.pdf"
    blind_t1 = out_dir / "blind" / "02_blind_reconstruction_pack.md"
    blind_t0 = out_dir / "blind" / "02_blind_tier0_pack.md"
    blind_lean = out_dir / "blind" / "03_lean_backtranslation_pack.md"

    lean_note = "có nhúng mã nguồn Lean 4" if include_lean else "không nhúng Lean 4"
    filter_note = f" (lọc riêng `{theorem_filter}`)" if theorem_filter else ""

    lines = [
        f"# Hướng dẫn gửi Phản biện ngoài — Round {round_num} (`{slug}`)",
        "",
        f"- **Bài báo:** `{slug}`",
        f"- **Vòng phản biện:** `Round {round_num}`",
        f"- **Manuscript hash:** `{mh}` | **Tổng số claims:** `{claim_count}` | **Thời điểm xuất:** `{now}`",
        f"- **Nguyên tắc vàng (1 phiên chat = 1 tệp duy nhất):** Mọi chế độ phản biện bên dưới đều đã được đóng gói thành **đúng 1 tệp `.md` tự chứa 100%**. Nếu model chỉ cho upload 1 tệp, bạn chỉ cần gửi đúng 1 tệp `.md` tương ứng là đủ toàn bộ nội dung.",
        "",
        "---",
        "",
        "## 1. Giải thích từng tệp trong thư mục `round" + str(round_num) + "/`",
        "",
        "| Tệp | Dung lượng | Chế độ phản biện | Cách gửi & Quy tắc | Tên tệp `.md` model sẽ trả về |",
        "| :--- | :---: | :--- | :--- | :--- |",
        f"| `full/01_full_review_pack.md` | {_fmt_size_kb(full_md)} | **Phản biện Toàn văn (Full Review)** | **Chỉ gửi 1 mình tệp này** (đã chứa trọn bộ `.tex` đánh số dòng, `.bib`, `notation`, `proof_map`, `lit_matrix`, {lean_note}). Dùng để kiểm tra chi tiết từng dòng chứng minh, hằng số, trích dẫn và tính mới. | `round{round_num}_full_review_<model>_{slug}.md` |",
    ]
    if has_pdf:
        lines.append(
            f"| `full/{slug}.pdf` | {_fmt_size_kb(full_pdf)} | **PDF tham khảo (tùy chọn)** | **Không bắt buộc.** Chỉ gửi kèm `01_full_review_pack.md` nếu model cho phép đính kèm 2 tệp và bạn muốn kiểm tra hiển thị PDF; nếu model chỉ nhận 1 tệp thì **bỏ qua** tệp này. | *(không cần trả file riêng)* |"
        )
    lines.extend([
        f"| `blind/02_blind_reconstruction_pack.md` | {_fmt_size_kb(blind_t1)} | **Phản biện Mù Đầy đủ (Blind Tier 1)**{filter_note} | **Chỉ gửi 1 mình tệp này trong 1 phiên chat mới hoàn toàn độc lập.** Chứa định nghĩa + tất cả định lý/mệnh đề/bổ đề, đã xóa sạch toàn bộ chứng minh để model tự dựng lại chiến lược chứng minh và săn giả thiết ẩn. **KHÔNG gửi kèm `full/` hay `02_blind_tier0_pack.md`.** | `round{round_num}_blind_tier1_<model>_{slug}.md` |",
        f"| `blind/02_blind_tier0_pack.md` | {_fmt_size_kb(blind_t0)} | **Phản biện Mù Gọn (Blind Tier 0)**{filter_note} | **Thay thế gọn cho Tier 1** (chỉ chứa định nghĩa + các định lý chính, đã xóa cả bổ đề trung gian). Gửi **1 mình tệp này** trong phiên chat độc lập nếu chỉ muốn kiểm tra cốt lõi các định lý chính. **KHÔNG gửi chung với Tier 1 hay `full/`.** | `round{round_num}_blind_tier0_<model>_{slug}.md` |",
    ])
    if has_lean_blind:
        lines.append(
            f"| `blind/03_lean_backtranslation_pack.md` | {_fmt_size_kb(blind_lean)} | **Phản biện Mù Lean 4 (Lean-only)** | **Chỉ gửi 1 mình tệp này trong 1 phiên chat riêng biệt.** Đã xóa sạch comment/docstring và không có bất kỳ chữ `.tex` nào, để model dịch ngược chữ ký Lean sang tiếng Anh toán học nhằm kiểm tra lệch nghĩa. **TUYỆT ĐỐI không gửi kèm `.tex`/`.pdf`.** | `round{round_num}_blind_lean_<model>_{slug}.md` |"
        )
    lines.append(
        "| `manifest.json` | " + _fmt_size_kb(out_dir / "manifest.json") + " | **Tệp kỹ thuật nội bộ** | **KHÔNG GỬI** cho model phản biện (chỉ dùng cho script đối chiếu hash & claims). | — |"
    )
    if has_canary:
        lines.append(
            "| `canary_key.json` | " + _fmt_size_kb(out_dir / "canary_key.json") + " | **Đáp án Canary bí mật** | **TUYỆT ĐỐI KHÔNG GỬI** cho model phản biện (dùng tự chấm điểm khi `--import`). | — |"
        )

    anti_band_aid_clause = (
        f" (4) `Round {round_num} Anti-Band-Aid Audit` kiểm tra xem các bản vá từ vòng trước có che lỗi bằng giả thiết gượng ép, làm yếu định lý chính hay tạo mâu thuẫn mới không,"
        if round_num >= 2
        else ""
    )
    tag_idx = "(5)" if round_num >= 2 else "(4)"

    lines.extend([
        "",
        "---",
        "",
        "## 2. Câu prompt copy-paste sẵn cho từng chế độ",
        "",
        "> **Lưu ý:** Mỗi chế độ mở **1 phiên chat hoàn toàn mới** trên mô hình ngoài (ví dụ Claude, GPT, Grok, Perplexity…), đính kèm **đúng 1 tệp `.md`** tương ứng và dán nguyên khối prompt bên dưới.",
        "",
        "### 2.1. Phản biện Toàn văn (Full Review)",
        "",
        (
            f"- **Đính kèm:** `full/01_full_review_pack.md` *(tùy chọn kèm `full/{slug}.pdf` nếu nền tảng cho phép 2 tệp)*"
            if has_pdf
            else "- **Đính kèm duy nhất:** `full/01_full_review_pack.md`"
        ),
        "",
        "```text",
        f"Hãy đóng vai phản biện đối kháng gay gắt nhất của tạp chí toán học hàng đầu và thực hiện đúng toàn bộ hướng dẫn trong tệp đính kèm (Round {round_num}, hash `{mh}`). Cấm khen xã giao, mặc định giả định bác bỏ cho đến khi kiểm chứng từng dòng; bắt buộc có đủ: (1) `# Top 3 Kill-Shots`, (2) Bảng kiểm phủ 100% toàn bộ {claim_count} định lý/bổ đề/mệnh đề/hệ quả (`VERIFIED`/`GAP`/`BROKEN`/`UNVERIFIED`), (3) Active Falsification trên các miền biên cực trị và tự kiểm tra thứ tự lượng từ (`∀` vs `∃`) trước khi gọi bất kỳ kết quả nào là `BROKEN`,{anti_band_aid_clause} {tag_idx} gắn thẻ trích dẫn `[Verified DOI/arXiv/URL]` hoặc `[From Memory — Needs API Check]`. Giữ nguyên đầy đủ các thẻ metadata ở đầu báo cáo (`<!-- referee-round: {round_num} -->`, `<!-- referee-pack-hash: {mh} -->`, `<!-- referee-model: <tên-mô-hình-thật-của-bạn> -->`), và xuất toàn bộ báo cáo thành đúng 1 tệp Markdown có tên `round{round_num}_full_review_<model>_{slug}.md`.",
        "```",
        "",
        "### 2.2. Phản biện Mù Đầy đủ (Blind Tier 1 — phiên chat mới, KHÔNG gửi kèm `full/`)",
        "",
        "- **Đính kèm duy nhất:** `blind/02_blind_reconstruction_pack.md`",
        "",
        "```text",
        f"Hãy thực hiện phản biện mù (Blind Proof Reconstruction — Tier 1, Round {round_num}, hash `{mh}`) theo đúng hướng dẫn trong tệp đính kèm. Đừng tin mặc định bất kỳ bất đẳng thức, chiều dấu, hằng số hay giả thiết nào — hãy chủ động kiểm tra bằng tay trên các trường hợp biên cực trị để săn lỗi sai, dấu đảo ngược hoặc giả thiết ẩn. Bắt buộc có `# Top 3 Kill-Shots (Blind Tier 1)`, phân tích đủ 5 trường (`Strategy`, `Hidden assumptions`, `Stuck at`, `Confidence`, `Suspected false / too strong`) cho MỌI nhãn `\\label{{...}}` có trong tệp, tự kiểm tra lượng từ trước khi gọi `BROKEN`, và Bảng kiểm phủ 100% nhãn. Giữ nguyên thẻ metadata đầu file (`<!-- referee-round: {round_num} -->`, `<!-- referee-pack-hash: {mh} -->`, `<!-- blind-model: <tên-mô-hình-thật-của-bạn> -->`), xuất đúng 1 tệp Markdown tên `round{round_num}_blind_tier1_<model>_{slug}.md`.",
        "```",
        "",
        "### 2.3. Phản biện Mù Gọn (Blind Tier 0 — phiên chat mới, KHÔNG gửi kèm Tier 1 hay `full/`)",
        "",
        "- **Đính kèm duy nhất:** `blind/02_blind_tier0_pack.md`",
        "",
        "```text",
        f"Hãy thực hiện phản biện mù chỉ từ các định nghĩa và định lý chính (Blind Proof Reconstruction — Tier 0, Round {round_num}, hash `{mh}`) theo đúng hướng dẫn trong tệp đính kèm. Cấm bỏ qua bước hay dùng lập luận \"hiển nhiên/tiêu chuẩn\"; bắt buộc có `# Top 3 Kill-Shots (Blind Tier 0)`, phân tích đủ 5 trường (`Strategy`, `Hidden assumptions`, `Stuck at`, `Confidence`, `Suspected false / too strong`) cho MỌI nhãn `\\label{{...}}` trong tệp, tự kiểm tra lượng từ trước khi gọi `BROKEN`, và Bảng kiểm phủ 100% nhãn. Giữ nguyên thẻ metadata đầu file (`<!-- referee-round: {round_num} -->`, `<!-- referee-pack-hash: {mh} -->`, `<!-- blind-model: <tên-mô-hình-thật-của-bạn> -->`), xuất đúng 1 tệp Markdown tên `round{round_num}_blind_tier0_<model>_{slug}.md`.",
        "```",
    ])
    if has_lean_blind:
        lines.extend([
            "",
            "### 2.4. Dịch ngược Mù Lean 4 (Blind Lean — phiên chat mới, TUYỆT ĐỐI không gửi kèm `.tex`/`.pdf`)",
            "",
            "- **Đính kèm duy nhất:** `blind/03_lean_backtranslation_pack.md`",
            "",
            "```text",
            f"Hãy thực hiện dịch ngược mù mã Lean 4 sang tiếng Anh toán học (Blind Lean Back-Translation, Round {round_num}, hash `{mh}`) theo đúng hướng dẫn trong tệp đính kèm. Chỉ dịch đúng nghĩa hình thức mà chữ ký Lean thực sự chứng minh (không suy đoán theo tên định lý); bắt buộc liệt kê đủ 6 mục (`Quantifiers & domains`, `Hypotheses`, `Conclusion`, `Coercions / junk-value risks`, `Vacuity witness`, `Axioms / sorry`) cho TỪNG khai báo trong tệp và chỉ rõ mọi giả thiết thừa/biến không dùng/file rỗng. Giữ nguyên thẻ metadata đầu file (`<!-- referee-round: {round_num} -->`, `<!-- referee-pack-hash: {mh} -->`, `<!-- blind-model: <tên-mô-hình-thật-của-bạn> -->`), xuất đúng 1 tệp Markdown tên `round{round_num}_blind_lean_<model>_{slug}.md`.",
            "```",
        ])

    lines.extend([
        "",
        "---",
        "",
        "## 3. Lưu tệp trả về & Nhập kết quả vào Harness",
        "",
        f"1. **Lưu tệp kết quả:** Tải/lưu tất cả các tệp `.md` phản biện nhận được vào ngay thư mục `docs/referee_pack/round{round_num}/` này (đúng quy ước `round{round_num}_<role>_<model>_{slug}.md`).",
        "2. **Nhập và lưu trữ vĩnh viễn vào Git:** Chạy (hoặc báo trợ lý chạy):",
        "",
        "```bash",
        f"~/.venv/bin/python shared/scripts/referee_pack.py --paper {slug} --import --round {round_num} \\",
        f"  --review docs/referee_pack/round{round_num}/round{round_num}_full_review_<model>_{slug}.md \\",
        f"  --blind docs/referee_pack/round{round_num}/round{round_num}_blind_tier1_<model>_{slug}.md",
        "```",
        "",
        f"Script sẽ tự kiểm tra hash/round/model/canary và tự động sao lưu nguyên văn toàn bộ báo cáo của vòng này vào `docs/referee_raw/round{round_num}/` (được lưu trong Git, tách bạch hoàn toàn từng vòng).",
        "",
    ])
    return "\n".join(lines)


def export_pack(
    paper_dir: Path,
    out_dir: Path,
    *,
    round_num: int = 1,
    include_lean: bool = False,
    with_canary: bool = False,
    theorem_filter: str | None = None,
) -> Path:
    full_dir = out_dir / "full"
    blind_dir = out_dir / "blind"
    full_dir.mkdir(parents=True, exist_ok=True)
    blind_dir.mkdir(parents=True, exist_ok=True)

    mh = manuscript_hash(paper_dir)
    manifest_files: list[dict] = []

    full_path = full_dir / "01_full_review_pack.md"
    full_path.write_text(
        build_full_review_pack(paper_dir, include_lean=include_lean, round_num=round_num),
        encoding="utf-8",
        newline="\n",
    )
    manifest_files.append({"path": "full/01_full_review_pack.md", "role": "full"})

    pdf = paper_dir / "manuscript" / "main.pdf"
    if pdf.exists():
        dst_pdf = full_dir / f"{paper_dir.name}.pdf"
        shutil.copy2(pdf, dst_pdf)
        manifest_files.append({"path": f"full/{dst_pdf.name}", "role": "full"})

    blind_t1 = build_blind_pack(paper_dir, tier=1, theorem_filter=theorem_filter, round_num=round_num)
    canary_info: dict | None = None
    canary_id: str | None = None
    if with_canary:
        blind_t1, canary_info = _apply_simple_canary(blind_t1)
        if canary_info:
            content_hash = hashlib.sha256(blind_t1.encode("utf-8")).hexdigest()[:16]
            canary_id = f"canary-{content_hash[:8]}"
            canary_info["round"] = round_num
            canary_info["canary_id"] = canary_id
            canary_info["pack_content_hash"] = content_hash
            canary_info["pack_hash_sent"] = content_hash
            (out_dir / "canary_key.json").write_text(
                json.dumps(canary_info, indent=2) + "\n", encoding="utf-8", newline="\n"
            )

    blind_path = blind_dir / "02_blind_reconstruction_pack.md"
    blind_path.write_text(blind_t1, encoding="utf-8", newline="\n")
    t1_content_hash = hashlib.sha256(blind_t1.encode("utf-8")).hexdigest()[:16]
    manifest_files.append({
        "path": "blind/02_blind_reconstruction_pack.md",
        "role": "blind",
        "tier": 1,
        "pack_content_hash": t1_content_hash,
    })

    blind_t0 = build_blind_pack(paper_dir, tier=0, theorem_filter=theorem_filter, round_num=round_num)
    blind_t0_path = blind_dir / "02_blind_tier0_pack.md"
    blind_t0_path.write_text(blind_t0, encoding="utf-8", newline="\n")
    manifest_files.append({
        "path": "blind/02_blind_tier0_pack.md",
        "role": "blind",
        "tier": 0,
        "pack_content_hash": hashlib.sha256(blind_t0.encode("utf-8")).hexdigest()[:16],
    })

    lean_blind = build_lean_blind_pack(paper_dir, round_num=round_num)
    if lean_blind is not None:
        lb_path = blind_dir / "03_lean_backtranslation_pack.md"
        lb_path.write_text(lean_blind, encoding="utf-8", newline="\n")
        manifest_files.append({
            "path": "blind/03_lean_backtranslation_pack.md",
            "role": "lean_blind",
            "pack_content_hash": hashlib.sha256(lean_blind.encode("utf-8")).hexdigest()[:16],
        })

    # T1: Snapshot per-claim fingerprints in manifest.json (never inside blind/!)
    claim_snap: dict[str, dict] = {}
    try:
        from claims_audit import claim_fingerprints

        t0_labels = set(LABEL_RE.findall(blind_t0))
        for lbl, fp in sorted(claim_fingerprints(paper_dir).items()):
            claim_snap[lbl] = {"fp": fp, "tier": 0 if lbl in t0_labels else 1}
    except Exception:
        pass

    manifest = {
        "paper": paper_dir.name,
        "round": round_num,
        "manuscript_hash": mh,
        "strip_version": STRIP_VERSION,
        "generated_at": _utc_now(),
        "include_lean": include_lean,
        "theorem_filter": theorem_filter,
        "canary_enabled": bool(canary_info),
        "canary_id": canary_id,
        "pack_content_hash": t1_content_hash,
        "claims": claim_snap,
        "files": manifest_files,
    }
    (out_dir / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8", newline="\n")

    guide_name = f"00_HUONG_DAN_GUI_PHAN_BIEN_ROUND{round_num}.md"
    guide_text = build_send_guide(
        paper_dir,
        out_dir,
        round_num=round_num,
        mh=mh,
        include_lean=include_lean,
        has_pdf=pdf.exists(),
        has_lean_blind=lean_blind is not None,
        has_canary=bool(canary_info),
        claim_count=len(claim_snap),
        theorem_filter=theorem_filter,
    )
    (out_dir / guide_name).write_text(guide_text, encoding="utf-8", newline="\n")
    return out_dir


def _extract_pack_hash(text: str) -> str | None:
    m = PACK_HASH_RE.search(text)
    return m.group(1).lower() if m else None


def _extract_round(text: str) -> int | None:
    m = ROUND_RE.search(text)
    return int(m.group(1)) if m else None


def _extract_strip_version(text: str) -> str | None:
    m = STRIP_VER_RE.search(text)
    return m.group(1).strip() if m else None


def _extract_model_headers(text: str) -> list[str]:
    return [m.group(1).strip() for m in MODEL_HEADER_RE.finditer(text)]


def _has_blind_heading(text: str) -> bool:
    return bool(re.search(r"^#{1,6}\s+.*blind\s+proof\s+reconstruction", text, re.I | re.M))


def _archive_round_raw(
    paper_dir: Path,
    round_num: int | None,
    reviews: list[tuple[Path, str]],
    blinds: list[tuple[Path, str]],
    merged: str,
    *,
    cur_hash: str,
    pack_hash: str | None,
    models: list[str],
    families: list[str],
    verdict: str | None,
    status: str,
    canary: str,
) -> Path:
    """Persist verbatim external reports and merged snapshot in git-tracked docs/referee_raw/round<N>/."""
    raw_base = paper_dir / "docs" / "referee_raw"
    if round_num is not None:
        rnum = round_num
    else:
        existing: list[int] = []
        if raw_base.exists():
            for p in raw_base.iterdir():
                if p.is_dir():
                    m = ROUND_DIR_RE.match(p.name)
                    if m:
                        existing.append(int(m.group(1)))
        rnum = (max(existing) + 1) if existing else 1
    rdir = raw_base / f"round{rnum}"
    rdir.mkdir(parents=True, exist_ok=True)

    archived_files: list[str] = []
    for src, _ in reviews + blinds:
        dst = rdir / src.name
        if src.resolve() != dst.resolve():
            shutil.copy2(src, dst)
        archived_files.append(dst.name)

    merged_name = f"round{rnum}_merged.md"
    (rdir / merged_name).write_text(merged, encoding="utf-8", newline="\n")
    meta = {
        "paper": paper_dir.name,
        "round": rnum,
        "archived_at": _utc_now(),
        "pack_hash": pack_hash,
        "manuscript_hash": cur_hash,
        "models": models,
        "families": families,
        "verdict": verdict,
        "status": status,
        "canary": canary,
        "merged_file": merged_name,
        "source_files": archived_files,
    }
    (rdir / f"round{rnum}_manifest.json").write_text(
        json.dumps(meta, indent=2) + "\n", encoding="utf-8", newline="\n"
    )
    return rdir


def _pack_round_candidates(paper_dir: Path, round_num: int | None = None) -> list[Path]:
    base = paper_dir / "docs" / "referee_pack"
    cands: list[Path] = []
    if round_num is not None:
        cands.append(base / f"round{round_num}")
    for _, rdir in reversed(_existing_round_dirs(paper_dir)):
        if rdir not in cands:
            cands.append(rdir)
    cands.append(base)
    return cands


def _blind_pack_labels(paper_dir: Path, round_num: int | None = None) -> set[str]:
    for root in _pack_round_candidates(paper_dir, round_num):
        for cand in (
            root / "blind" / "02_blind_reconstruction_pack.md",
            root / "02_blind_reconstruction_pack.md",
        ):
            if cand.exists():
                txt = cand.read_text(encoding="utf-8", errors="ignore")
                return set(LABEL_RE.findall(txt))
    return set()


def import_reports(
    paper_dir: Path,
    review_files: list[Path],
    blind_files: list[Path],
    dest: Path,
    force: bool = False,
    canary_result: str = "none",
    round_num: int | None = None,
) -> int:
    cur_hash = manuscript_hash(paper_dir)
    problems: list[str] = []
    pack_hashes: list[str] = []
    found_rounds: list[int] = []
    all_models: list[str] = []
    strip_versions: list[str] = []

    def read_and_check(p: Path) -> str:
        if not p.exists():
            raise SystemExit(f"Input file not found: {p}")
        txt = p.read_text(encoding="utf-8")
        ph = _extract_pack_hash(txt)
        if ph is None:
            problems.append(f"{p.name}: missing referee-pack-hash metadata comment")
        else:
            pack_hashes.append(ph)
            if ph != cur_hash.lower():
                problems.append(
                    f"{p.name}: pack hash `{ph}` differs from current manuscript hash `{cur_hash}`"
                )
        rn = _extract_round(txt)
        if rn is not None:
            found_rounds.append(rn)
            if round_num is not None and rn != round_num:
                problems.append(
                    f"{p.name}: declared `referee-round: {rn}` differs from `--round {round_num}`"
                )
        sv = _extract_strip_version(txt)
        if sv:
            strip_versions.append(sv)
        models = _extract_model_headers(txt)
        if not models or any("YOUR_MODEL_NAME" in m or "<" in m or m.strip().lower() == "inherit" for m in models):
            problems.append(f"{p.name}: missing or placeholder referee-model/blind-model header (use exact model ID, never `inherit`)")
        else:
            all_models.extend(models)
        return txt.strip()

    reviews = [(p, read_and_check(p)) for p in review_files]
    blinds = [(p, read_and_check(p)) for p in blind_files]

    if not reviews:
        raise SystemExit("At least one --review <file.md> is required for --import.")

    effective_round = round_num if round_num is not None else (found_rounds[0] if found_rounds else None)

    # P6: check that blind notes cover every label in the exported blind pack
    if blinds:
        expected_labels = _blind_pack_labels(paper_dir, effective_round)
        if expected_labels:
            notes = "\n".join(txt for _, txt in blinds)
            missing = sorted(lbl for lbl in expected_labels if lbl not in notes)
            if missing:
                problems.append(
                    f"blind notes missing {len(missing)} label(s) from blind pack: {', '.join(missing[:12])}"
                )

    if problems and not force:
        print("Import BLOCKED:", file=sys.stderr)
        for prob in problems:
            print(f"  - {prob}", file=sys.stderr)
        print("Fix the metadata/coverage issues (or pass --force to save as draft).", file=sys.stderr)
        return 1

    provenance_lines = [
        f"<!-- import-source: {p.name} round={_extract_round(txt) or effective_round or 'unspecified'} "
        f"pack_hash={_extract_pack_hash(txt) or 'missing'} "
        f"models={','.join(_extract_model_headers(txt)) or 'missing'} -->"
        for p, txt in reviews + blinds
    ]

    if len(reviews) == 1:
        merged = "\n".join(provenance_lines) + "\n\n" + reviews[0][1]
    else:
        chunks = provenance_lines + [
            f"<!-- merged-external-reviews: {', '.join(p.name for p, _ in reviews)} -->",
            "",
            reviews[0][1],
        ]
        for p, txt in reviews[1:]:
            chunks.extend(["", "---", "", f"## Additional External Review (`{p.name}`)", "", txt])
        merged = "\n".join(chunks)

    if blinds:
        blind_chunks: list[str] = []
        for p, txt in blinds:
            body = re.sub(
                r"^#{1,6}\s+.*blind\s+proof\s+reconstruction[^\n]*\n?",
                "",
                txt,
                count=1,
                flags=re.I | re.M,
            ).strip()
            prefix = f"### From `{p.name}`\n\n" if len(blinds) > 1 else ""
            blind_chunks.append(prefix + body)
        blind_section = "# Blind Proof Reconstruction Notes\n\n" + "\n\n".join(blind_chunks)
        if _has_blind_heading(merged):
            merged = merged.rstrip() + "\n\n---\n\n" + blind_section
        else:
            merged = merged.rstrip() + "\n\n" + blind_section

    merged = merged.rstrip() + "\n"
    rubric_probs = referee_report_problems(merged)

    # Soft rigor warnings (v3.2 iron-tight charter; loud WARNING without breaking legacy/variant headers)
    rigor_warnings: list[str] = []
    for p, txt in reviews:
        if not re.search(r"^#{1,6}\s+.*kill[\s-]*shots?", txt, re.I | re.M):
            rigor_warnings.append(f"{p.name}: missing `# Top 3 Kill-Shots` section (v3.2 iron-tight rubric)")
        if not re.search(r"\b(VERIFIED|GAP|BROKEN|UNVERIFIED)\b", txt):
            rigor_warnings.append(f"{p.name}: missing Claim-by-Claim Audit Table statuses (`VERIFIED`/`GAP`/`BROKEN`/`UNVERIFIED`)")
        if effective_round is not None and effective_round >= 2:
            if not re.search(r"anti[\s-]*band[\s-]*aid", txt, re.I):
                rigor_warnings.append(f"{p.name}: Round {effective_round} review missing Anti-Band-Aid Audit section")
    for w in rigor_warnings:
        print(f"WARNING (v3.2 rigor): {w}", file=sys.stderr)

    if rubric_probs and not force:
        print("Import BLOCKED: merged report does not satisfy docs/referee_report.md rubric:", file=sys.stderr)
        for prob in rubric_probs:
            print(f"  - {prob}", file=sys.stderr)
        print("Fix the missing sections (or pass --blind <file.md>, or --force to save as draft).", file=sys.stderr)
        return 1

    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(merged, encoding="utf-8", newline="\n")

    status = "ok"
    if problems and force:
        status = "forced_hash_mismatch" if any("hash" in x for x in problems) else "forced"
    elif rubric_probs and force:
        status = "forced"

    # T2: Auto-score canary if canary_key.json exists and caller did not explicitly pass --canary
    if canary_result == "none" and blinds:
        ckey_path = next(
            (root / "canary_key.json" for root in _pack_round_candidates(paper_dir, effective_round) if (root / "canary_key.json").exists()),
            None,
        )
        if ckey_path is not None:
            try:
                ck = json.loads(ckey_path.read_text(encoding="utf-8"))
                target_lbl = str(ck.get("label", ""))
                notes_all = "\n".join(txt for _, txt in blinds)
                # Inspect section around the mutated label for explicit false/flag keywords
                idx = notes_all.find(target_lbl) if target_lbl else -1
                if idx >= 0:
                    window = notes_all[idx : idx + 600].lower()
                    flagged = bool(
                        re.search(
                            r"suspected\s+false[^:\n]*:\s*yes|\b(?:false|counterexample|reversed|wrong\s+direction|sign\s+error|incorrect)\b",
                            window,
                        )
                    )
                    canary_result = "hit" if flagged else "miss"
                    print(f"Auto-scored canary ({ck.get('canary_id', '?')}, label={target_lbl}): {canary_result}", file=sys.stderr)
            except Exception:
                pass

    # Detect canonical model families from headers if checklist module is importable
    fams: list[str] = []
    try:
        from checklist import detect_model_families

        fset: set[str] = set()
        for m in all_models:
            fset.update(detect_model_families(m))
        fams = sorted(fset)
    except Exception:
        pass

    verdict = _extract_verdict(merged)
    archive_dir = _archive_round_raw(
        paper_dir,
        effective_round,
        reviews,
        blinds,
        merged,
        cur_hash=cur_hash,
        pack_hash=pack_hashes[0] if pack_hashes else None,
        models=all_models,
        families=fams,
        verdict=verdict,
        status=status,
        canary=canary_result,
    )

    record_referee_event(
        paper_dir,
        kind="external_import",
        mh=cur_hash,
        pack_hash=pack_hashes[0] if pack_hashes else None,
        import_hash=cur_hash,
        strip_version=strip_versions[0] if strip_versions else STRIP_VERSION,
        role="full+blind" if blinds else "full",
        models="; ".join(all_models) or None,
        model_families=fams or None,
        round_num=effective_round,
        verdict=verdict,
        source_files=[p.name for p, _ in reviews + blinds],
        status=status,
        canary=canary_result,
    )
    try:
        shown_dest = str(dest.relative_to(paper_dir))
    except ValueError:
        shown_dest = str(dest)
    shown_arch = str(archive_dir.relative_to(paper_dir))
    round_tag = f", round={effective_round}" if effective_round is not None else ""
    print(f"Imported external referee report to {shown_dest} (archived verbatim in {shown_arch}/, status={status}{round_tag}, canary={canary_result})")
    if problems or rubric_probs:
        print("NOTE: saved with --force despite issues:")
        for prob in problems + rubric_probs:
            print(f"  - {prob}")
    else:
        print("Rubric, hash, model provenance, and label coverage checks PASSED.")
        print("Next steps:")
        print("  1. Address every Major issue (M1, M2, ...) and re-run build_latex / lean_audit / claims_audit.")
        print(f'  2. Stamp the report: ~/.venv/bin/python shared/scripts/paper_state.py --paper {paper_dir.name} --stamp-referee --models "..."')
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Export/import self-contained review packs for external models.")
    ap.add_argument("--paper", required=True, help="Paper slug or directory path")
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument("--export", action="store_true", help="Export full/ + blind/ review packs")
    mode.add_argument("--import", dest="do_import", action="store_true", help="Import external report(s) into referee_report.md")
    ap.add_argument("--round", type=int, default=None, help="External review round number (1, 2, ...). Auto-increments on --export when omitted; default output dir is docs/referee_pack/round<N>.")
    ap.add_argument("--out", help="Output directory for --export (default: papers/<slug>/docs/referee_pack/round<N>)")
    ap.add_argument("--include-lean", action="store_true", help="Include the paper's .lean files in full/01_full_review_pack.md")
    ap.add_argument("--with-canary", action="store_true", help="Inject one controlled inequality flip into blind/02_blind_reconstruction_pack.md and save answer key outside blind/")
    ap.add_argument("--theorem", help="Export blind packs focused on a single claim label (e.g. thm:main)")
    ap.add_argument("--review", action="append", default=[], help="External full review .md file (repeatable)")
    ap.add_argument("--blind", action="append", default=[], help="External blind proof reconstruction .md file (repeatable)")
    ap.add_argument("--canary", choices=("none", "hit", "miss"), default="none", help="Canary outcome recorded on --import")
    ap.add_argument("--dest", help="Destination report path for --import (default: papers/<slug>/docs/referee_report.md)")
    ap.add_argument("--force", action="store_true", help="Save imported report even if hash/model/coverage/rubric checks fail")
    args = ap.parse_args()

    paper_dir = resolve_paper_dir(args.paper)
    if args.export:
        explicit_out = Path(args.out).resolve() if args.out else None
        round_num = _resolve_round(paper_dir, args.round, explicit_out)
        out_dir = explicit_out if explicit_out is not None else paper_dir / "docs" / "referee_pack" / f"round{round_num}"
        dest = export_pack(
            paper_dir,
            out_dir,
            round_num=round_num,
            include_lean=args.include_lean,
            with_canary=args.with_canary,
            theorem_filter=args.theorem,
        )
        print(f"Exported external referee pack (Round {round_num}) to {dest} (strip_version={STRIP_VERSION})")
        for f in sorted(dest.rglob("*")):
            if f.is_file():
                print(f"  - {f.relative_to(dest)}")
        return 0

    dest_file = Path(args.dest).resolve() if args.dest else paper_dir / "docs" / "referee_report.md"
    return import_reports(
        paper_dir,
        [Path(p).resolve() for p in args.review],
        [Path(p).resolve() for p in args.blind],
        dest_file,
        force=args.force,
        canary_result=args.canary,
        round_num=args.round,
    )


if __name__ == "__main__":
    raise SystemExit(main())
