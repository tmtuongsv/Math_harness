#!/usr/bin/env python3
"""Export self-contained review packs for external/cross-model referees and import their reports back.

Usage:
    # 1. Export 01_full_review_pack.md + 02_blind_reconstruction_pack.md (+ PDF if built)
    ~/.venv/bin/python shared/scripts/referee_pack.py --paper <slug> --export [--out <dir>] [--include-lean]

    # 2. Import external model report(s) into docs/referee_report.md and validate rubric & hash
    ~/.venv/bin/python shared/scripts/referee_pack.py --paper <slug> --import \\
        --review <full_review.md> [--review <second_review.md>] [--blind <blind_notes.md>]
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import shutil
import sys
from pathlib import Path

from check_citations import resolve_paper_dir
from claims_audit import CLAIM_ENVS, DEFN_ENVS, PROOF_RE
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

INPUT_RE = re.compile(r"\\(?:input|include)\{([^}]+)\}")
PACK_HASH_RE = re.compile(r"<!--\s*referee-pack-hash:\s*([0-9a-f]{8,64})\s*-->", re.I)
KEEP_ENV_RE = re.compile(
    r"\\begin\{(" + "|".join(CLAIM_ENVS + DEFN_ENVS) + r")\*?\}(?:\[[^\]]*\])?.*?\\end\{\1\*?\}",
    re.S,
)


def _utc_now() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")


def _number_lines(text: str) -> str:
    lines = text.splitlines()
    width = max(3, len(str(len(lines))))
    return "\n".join(f"{i:>{width}} | {line}" for i, line in enumerate(lines, 1))


def collect_tex_files(main_tex: Path, seen: set[Path] | None = None) -> list[Path]:
    """Return ordered list of .tex files reachable from main.tex via \\input/\\include."""
    seen = seen or set()
    p = main_tex.resolve()
    if p in seen or not p.exists():
        return []
    seen.add(p)
    out = [p]
    text = p.read_text(encoding="utf-8", errors="ignore")
    for m in INPUT_RE.finditer(text):
        rel = m.group(1).strip()
        cand = p.parent / (rel if rel.endswith(".tex") else rel + ".tex")
        if cand.exists():
            out.extend(collect_tex_files(cand, seen))
    return out


def strip_proofs_for_blind(path: Path, text: str) -> str:
    """Strip all proof environments; for files named like *proof*.tex, keep only theorem/definition environments."""
    cleaned = PROOF_RE.sub("% [PROOF STRIPPED FOR BLIND RECONSTRUCTION]", text)
    if "proof" in path.stem.lower():
        kept = [m.group(0) for m in KEEP_ENV_RE.finditer(cleaned)]
        if kept:
            return "% [NON-STATEMENT PROSE IN PROOF FILE STRIPPED FOR BLIND RECONSTRUCTION]\n\n" + "\n\n".join(kept)
        return "% [ENTIRE PROOF FILE STRIPPED FOR BLIND RECONSTRUCTION]"
    return cleaned


def _verification_snapshot(paper_dir: Path) -> str:
    fr = freshness(paper_dir)
    st = load_state(paper_dir)
    lines = [
        f"- **Manuscript hash:** `{fr['manuscript_hash']}`",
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


def build_full_review_pack(paper_dir: Path, include_lean: bool = False) -> str:
    mh = manuscript_hash(paper_dir)
    now = _utc_now()
    main_tex = paper_dir / "manuscript" / "main.tex"
    tex_files = collect_tex_files(main_tex) if main_tex.exists() else []

    parts = [
        f"<!-- referee-pack-paper: {paper_dir.name} -->",
        f"<!-- referee-pack-hash: {mh} -->",
        f"<!-- referee-pack-generated-at: {now} -->",
        "",
        f"# External Adversarial Referee Pack — `{paper_dir.name}`",
        "",
        "## Instructions for the External Referee",
        "",
        "You are an independent, adversarial journal referee for a pure probability / mathematical statistics manuscript.",
        "Audit the manuscript below rigorously from four perspectives:",
        "1. **Proof Rigor (Referee A):** Check every step line-by-line for logical leaps, quantifier errors, missing measurability/integrability/tightness/positivity conditions, unjustified limit-integral swaps (MCT/Fatou/DCT/Fubini-Tonelli), and wrong constants or bound directions.",
        "2. **Assumptions & Counterexamples (Referee B):** Test whether any hypothesis is missing, contradictory, or redundant; construct explicit edge-case counterexamples (degenerate, heavy-tailed, atomic mixtures, boundary parameters) if any inequality or lemma can be broken.",
        "3. **Notation, Citations & Ledger Sync (Referee C):** Cross-check `docs/notation.md`, `docs/proof_map.md`, `docs/lit_matrix.md`, `literature/references.bib`, and the manuscript for notation drift, unverified theorem attributions, or overclaimed statuses.",
        "4. **Editor Assessment:** Judge novelty relative to `docs/lit_matrix.md`, check whether the main result is a trivial corollary of known theorems via rescaling, flag any overclaiming in the abstract/introduction, and assess venue fit.",
        "",
        "### Mandatory Output Format",
        "",
        "Start your reply with the exact metadata comment below (do not modify the hash), followed by the exact Markdown headings so the report can be imported directly back into the author's verification harness:",
        "",
        "```markdown",
        f"<!-- referee-pack-hash: {mh} -->",
        "<!-- referee-model: <YOUR_MODEL_NAME> -->",
        "",
        "# Overall Verdict",
        "<One of: Accept / Minor Revision / Major Revision / Reject, plus 2-3 sentence rationale>",
        "",
        "# Editor Assessment",
        "<Novelty vs. prior work, triviality check, overclaiming check, venue fit>",
        "",
        "# Major Issues",
        "- **M1** (`file:line` / Theorem X): <Exact logical gap or error, why it breaks, and concrete fix>",
        "(Write `None found.` only if genuinely no major issue exists.)",
        "",
        "# Minor Issues & Notation Discrepancies",
        "- **m1** (`file:line`): <Issue and suggested improvement>",
        "",
        "# Typos",
        "- **T1** (`file:line`): <Typo>",
        "",
        "# Verification Summary",
        "<Summary of what was checked, including any spot-checks of constants, citations, or Lean alignment>",
        "```",
        "",
        "---",
        "",
        "## Automated Verification Status at Export Time",
        "",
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
                parts.extend(["## Lean 4 Formalization Sources (for Back-Translation Audit)", ""])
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


def build_blind_pack(paper_dir: Path) -> str:
    mh = manuscript_hash(paper_dir)
    now = _utc_now()
    main_tex = paper_dir / "manuscript" / "main.tex"
    tex_files = collect_tex_files(main_tex) if main_tex.exists() else []

    parts = [
        f"<!-- referee-pack-paper: {paper_dir.name} -->",
        f"<!-- referee-pack-hash: {mh} -->",
        f"<!-- referee-pack-generated-at: {now} -->",
        "",
        f"# Blind Proof Reconstruction Pack — `{paper_dir.name}`",
        "",
        "## Instructions for the Blind Prover",
        "",
        "All proofs have been stripped from the manuscript below. You are given **only** the definitions, standing assumptions, notation, and theorem/lemma statements.",
        "For each headline theorem and critical non-trivial lemma:",
        "1. Attempt to reconstruct a proof outline from scratch.",
        "2. Explicitly list every **hidden hypothesis, side condition, or non-trivial technical step** you needed (e.g., uniform integrability, measurability, tail decay, positivity, boundary behavior, exact constant).",
        "3. Flag any statement that looks **false, too strong, or missing a hypothesis**.",
        "",
        "### Mandatory Output Format",
        "",
        "```markdown",
        f"<!-- referee-pack-hash: {mh} -->",
        "<!-- blind-model: <YOUR_MODEL_NAME> -->",
        "",
        "# Blind Proof Reconstruction Notes",
        "- **Theorem/Lemma `<label>`:** <Your proof strategy, sticking points, and every hypothesis you had to assume>",
        "```",
        "",
        "---",
        "",
    ]

    notation = _read_optional(paper_dir / "docs" / "notation.md")
    if notation:
        parts.extend(["## Notation Dictionary (`docs/notation.md`)", "", "```markdown", notation, "```", ""])

    parts.extend(["## Manuscript Statements & Definitions (Proofs Stripped)", ""])
    for tf in tex_files:
        rel = tf.relative_to(paper_dir).as_posix()
        stripped = strip_proofs_for_blind(tf, tf.read_text(encoding="utf-8", errors="ignore"))
        parts.extend([
            f"### File: `{rel}`",
            "",
            "```latex",
            stripped,
            "```",
            "",
        ])

    return "\n".join(parts).rstrip() + "\n"


def export_pack(paper_dir: Path, out_dir: Path, include_lean: bool = False) -> Path:
    out_dir.mkdir(parents=True, exist_ok=True)
    mh = manuscript_hash(paper_dir)
    full_path = out_dir / "01_full_review_pack.md"
    blind_path = out_dir / "02_blind_reconstruction_pack.md"
    full_path.write_text(build_full_review_pack(paper_dir, include_lean=include_lean), encoding="utf-8", newline="\n")
    blind_path.write_text(build_blind_pack(paper_dir), encoding="utf-8", newline="\n")

    exported = [full_path.name, blind_path.name]
    pdf = paper_dir / "manuscript" / "main.pdf"
    if pdf.exists():
        dst_pdf = out_dir / f"{paper_dir.name}.pdf"
        shutil.copy2(pdf, dst_pdf)
        exported.append(dst_pdf.name)

    manifest = {
        "paper": paper_dir.name,
        "manuscript_hash": mh,
        "generated_at": _utc_now(),
        "include_lean": include_lean,
        "files": exported,
    }
    (out_dir / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8", newline="\n")
    return out_dir


def _extract_pack_hash(text: str) -> str | None:
    m = PACK_HASH_RE.search(text)
    return m.group(1).lower() if m else None


def _has_blind_heading(text: str) -> bool:
    return bool(re.search(r"^#{1,6}\s+.*blind\s+proof\s+reconstruction", text, re.I | re.M))


def import_reports(
    paper_dir: Path,
    review_files: list[Path],
    blind_files: list[Path],
    dest: Path,
    force: bool = False,
) -> int:
    cur_hash = manuscript_hash(paper_dir)
    warnings: list[str] = []

    def read_and_check(p: Path) -> str:
        if not p.exists():
            raise SystemExit(f"Input file not found: {p}")
        txt = p.read_text(encoding="utf-8")
        ph = _extract_pack_hash(txt)
        if ph and ph != cur_hash:
            warnings.append(
                f"{p.name}: pack hash `{ph}` differs from current manuscript hash `{cur_hash}` "
                "(manuscript changed since the pack was exported)"
            )
        return txt.strip()

    reviews = [(p, read_and_check(p)) for p in review_files]
    blinds = [(p, read_and_check(p)) for p in blind_files]

    if not reviews:
        raise SystemExit("At least one --review <file.md> is required for --import.")

    if len(reviews) == 1:
        merged = reviews[0][1]
    else:
        chunks = [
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
            body = re.sub(r"^#{1,6}\s+.*blind\s+proof\s+reconstruction[^\n]*\n?", "", txt, count=1, flags=re.I | re.M).strip()
            prefix = f"### From `{p.name}`\n\n" if len(blinds) > 1 else ""
            blind_chunks.append(prefix + body)
        blind_section = "# Blind Proof Reconstruction Notes\n\n" + "\n\n".join(blind_chunks)
        if _has_blind_heading(merged):
            merged = merged.rstrip() + "\n\n---\n\n" + blind_section
        else:
            merged = merged.rstrip() + "\n\n" + blind_section

    merged = merged.rstrip() + "\n"
    rubric_probs = referee_report_problems(merged)

    for w in warnings:
        print(f"WARNING: {w}", file=sys.stderr)

    if rubric_probs and not force:
        print("Import BLOCKED: merged report does not satisfy docs/referee_report.md rubric:", file=sys.stderr)
        for prob in rubric_probs:
            print(f"  - {prob}", file=sys.stderr)
        print("Fix the missing sections (or pass --blind <file.md>, or --force to save as draft).", file=sys.stderr)
        return 1

    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(merged, encoding="utf-8", newline="\n")
    model_hdrs = re.findall(r"<!--\s*(?:referee-models?|blind-model):\s*([^>]+?)-->", merged, re.I)
    record_referee_event(
        paper_dir,
        kind="external_import",
        mh=cur_hash,
        models="; ".join(m.strip() for m in model_hdrs) or None,
        verdict=_extract_verdict(merged),
        source_files=[p.name for p, _ in reviews + blinds],
    )
    try:
        shown_dest = str(dest.relative_to(paper_dir))
    except ValueError:
        shown_dest = str(dest)
    print(f"Imported external referee report to {shown_dest}")
    if rubric_probs:
        print("NOTE: saved with --force despite rubric issues:")
        for prob in rubric_probs:
            print(f"  - {prob}")
    else:
        print("Rubric check PASSED (all required headings present and non-empty).")
        print("Next steps:")
        print("  1. Address every Major issue (M1, M2, ...) and re-run build_latex / lean_audit / claims_audit.")
        print(f'  2. Stamp the report: ~/.venv/bin/python shared/scripts/paper_state.py --paper {paper_dir.name} --stamp-referee --models "..."')
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Export/import self-contained review packs for external models.")
    ap.add_argument("--paper", required=True, help="Paper slug or directory path")
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument("--export", action="store_true", help="Export full + blind review packs")
    mode.add_argument("--import", dest="do_import", action="store_true", help="Import external report(s) into referee_report.md")
    ap.add_argument("--out", help="Output directory for --export (default: papers/<slug>/docs/referee_pack)")
    ap.add_argument("--include-lean", action="store_true", help="Include the paper's .lean files in 01_full_review_pack.md")
    ap.add_argument("--review", action="append", default=[], help="External full review .md file (repeatable)")
    ap.add_argument("--blind", action="append", default=[], help="External blind proof reconstruction .md file (repeatable)")
    ap.add_argument("--dest", help="Destination report path for --import (default: papers/<slug>/docs/referee_report.md)")
    ap.add_argument("--force", action="store_true", help="Save imported report even if rubric checks fail")
    args = ap.parse_args()

    paper_dir = resolve_paper_dir(args.paper)
    if args.export:
        out_dir = Path(args.out).resolve() if args.out else paper_dir / "docs" / "referee_pack"
        dest = export_pack(paper_dir, out_dir, include_lean=args.include_lean)
        print(f"Exported external referee pack to {dest}")
        for f in sorted(dest.iterdir()):
            print(f"  - {f.name}")
        return 0

    dest_file = Path(args.dest).resolve() if args.dest else paper_dir / "docs" / "referee_report.md"
    return import_reports(
        paper_dir,
        [Path(p).resolve() for p in args.review],
        [Path(p).resolve() for p in args.blind],
        dest_file,
        force=args.force,
    )


if __name__ == "__main__":
    raise SystemExit(main())
