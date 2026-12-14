#!/usr/bin/env python3
"""Audit the machine-readable claims ledger in ``docs/proof_map.md`` against the manuscript.

Ledger format (inside ``docs/proof_map.md``)::

    <!-- claims-ledger:start -->
    | Label | Kind | Statement hash | Context hash | Status | Check script | Lean symbol | External sources | Notes |
    | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
    | `thm:main` | theorem | `a1b2c3d4e5f6` | `0f9e8d7c6b5a` | proved, py-checked, lean-t3 | `code/python/check_main.py` | `Papers.X.main` | — | |
    <!-- claims-ledger:end -->

Status tokens (comma separated, see STATUS_TOKENS). A claim is *established* when it carries
``proved`` or ``lean-t3`` (own result) or ``cited`` (imported result with an external source).

Statement hash binding:
  * Each labelled theorem/lemma/proposition/corollary/conjecture/claim block in ``manuscript/*.tex``
    is normalized (comments and ``\\label{...}`` removed, whitespace collapsed) and hashed (12-hex SHA-256).
  * If the ledger's ``Statement hash`` differs from the current ``.tex`` statement hash, the row is
    flagged STALE (error).
  * Check scripts and Lean files can pin the verified hash with a comment
    ``claim-hash: <label>=<hash>``; any mismatch is an error (missing pin is a warning, or error
    under ``--strict``).
  * Under ``--strict`` (pre-submission gate), ``proved`` claims must also carry ``lean-t3`` or a
    fresh (non-stale) ``referee-reviewed`` stamp on the current manuscript hash.

Context hash binding (new):
  * The statement hash only covers the body of the claim environment, so it cannot see a changed
    ``assumption``/``definition`` environment, a redefined macro, or text marked ``% ctx:start`` ...
    ``% ctx:end``. The ``Context hash`` column hashes (a) every definitional environment of the manuscript
    (definition, assumption, hypothesis, condition, notation, convention, setting, setup, ctx-marked regions)
    and (b) the macros the claim uses (transitively). A mismatch is STALE (error).
  * Each claim also has a dependency-closed *fingerprint* (statement + context + its proof + everything it
    ``\\ref``s, transitively). ``paper_state.py --stamp-referee`` snapshots all fingerprints into the report,
    so ``referee-reviewed`` goes stale only for claims whose fingerprint actually changed (a typo elsewhere
    no longer invalidates the whole review). Reports stamped before this change fall back to the global
    manuscript hash.

CLI helpers:
  * ``--sync-hashes``: add the ``Statement hash`` / ``Context hash`` columns if absent and fill empty hashes
    (never overwrites mismatched hashes unless ``--force-sync`` is also passed).
  * ``--strict``: enforce statement hash column, script/Lean hash pins, and backed ``proved`` claims.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path

from check_citations import resolve_paper_dir, strip_tex_comments
from notation_audit import parse_macros


DEFAULT_PREFIXES = ("thm", "lem", "prop", "cor", "conj", "claim")
CLAIM_ENVS = (
    "theorem",
    "thm",
    "lemma",
    "lem",
    "proposition",
    "prop",
    "corollary",
    "cor",
    "conjecture",
    "conj",
    "claim",
    "fact",
    "observation",
)
CLAIM_ENV_RE = re.compile(
    r"\\begin\{(" + "|".join(CLAIM_ENVS) + r")\*?\}(.*?)\\end\{\1\*?\}",
    re.S,
)
CLAIM_HASH_PIN_RE = re.compile(r"claim-hash\s*:\s*([A-Za-z0-9_:\-]+)\s*=\s*([0-9a-fA-F]{8,64})")

STATUS_TOKENS = {
    "stated": "statement only, no proof yet",
    "conjecture": "believed, not proved",
    "sketch": "proof sketch / outline only",
    "proved": "complete written proof in the manuscript",
    "cited": "imported from the literature (External sources column required)",
    "py-checked": "numerical/symbolic check script passes (Check script column required)",
    "lean-t1": "Lean statement type-checks (Lean symbol required)",
    "lean-t2": "Core lemma proved in Lean (0 sorry, standard axioms)",
    "lean-t3": "Lean proof, 0 sorry, standard axioms only",
    "referee-reviewed": "survived an adversarial-referee round on the current manuscript hash",
}
ESTABLISHED = {"proved", "lean-t3", "cited"}
LEAN_PROVED = {"lean-t2", "lean-t3"}
STANDARD_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}

LEDGER_RE = re.compile(r"<!--\s*claims-ledger:start\s*-->(.*?)<!--\s*claims-ledger:end\s*-->", re.S)
LABEL_RE = re.compile(r"\\label\{([^}]+)\}")
REF_RE = re.compile(r"\\(?:ref|eqref|cref|Cref|autoref|nameref|pageref|thmref)\*?\{([^}]+)\}")
CLAIMS_TAG_RE = re.compile(r"%\s*claims\s*:\s*([^\n]+)", re.I)
INPUT_RE = re.compile(r"\\(?:input|include)\{([^}]+)\}")
EMPTY_CELL = {"", "-", "—", "–", "n/a", "na", "none"}


def _cell(s: str) -> str:
    return s.strip().strip("`").strip()


def _split_list(s: str) -> list[str]:
    items = [_cell(x) for x in re.split(r"[,;]", s)]
    return [x for x in items if x.lower() not in EMPTY_CELL]


def normalize_statement(body: str) -> str:
    """Normalize a LaTeX claim body for stable hashing (ignore comments, \\label, and whitespace)."""
    text = strip_tex_comments(body)
    text = LABEL_RE.sub("", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def statement_hash(body: str) -> str:
    return hashlib.sha256(normalize_statement(body).encode("utf-8")).hexdigest()[:12]


def extract_claim_statements(paper_dir: Path, prefixes: tuple[str, ...]) -> dict[str, dict]:
    """Map each claim \\label in manuscript/*.tex to its normalized statement hash and location."""
    found: dict[str, dict] = {}
    manuscript = paper_dir / "manuscript"
    if not manuscript.exists():
        return found
    for tf in sorted(manuscript.rglob("*.tex")):
        clean = strip_tex_comments(tf.read_text(encoding="utf-8"))
        rel = str(tf.relative_to(paper_dir))
        for m in CLAIM_ENV_RE.finditer(clean):
            env = m.group(1)
            body = m.group(2)
            h = statement_hash(body)
            for lm in LABEL_RE.finditer(body):
                lbl = lm.group(1).strip()
                if lbl.split(":", 1)[0] in prefixes:
                    found[lbl] = {"hash": h, "env": env, "file": rel}
        # Fallback: record any claim label that appeared outside standard environments
        for lm in LABEL_RE.finditer(clean):
            lbl = lm.group(1).strip()
            if lbl.split(":", 1)[0] in prefixes and lbl not in found:
                found[lbl] = {"hash": None, "env": None, "file": rel}
    return found


def extract_hash_pins(text: str) -> dict[str, str]:
    """Extract ``claim-hash: <label>=<hash>`` pins from a script or Lean source file."""
    pins: dict[str, str] = {}
    for m in CLAIM_HASH_PIN_RE.finditer(text):
        pins[m.group(1).strip()] = m.group(2).strip().lower()
    return pins


def parse_ledger(text: str) -> tuple[list[dict], list[str], bool]:
    m = LEDGER_RE.search(text)
    if not m:
        return [], ["docs/proof_map.md has no `<!-- claims-ledger:start -->` ... `<!-- claims-ledger:end -->` block"], False
    rows: list[dict] = []
    errors: list[str] = []
    header: list[str] | None = None
    for line in m.group(1).splitlines():
        line = line.strip()
        if not line.startswith("|"):
            continue
        cells = [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", line.strip().strip("|"))]
        if header is None:
            header = [c.lower() for c in cells]
            continue
        if all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c):
            continue
        row = dict(zip(header, cells))
        label = _cell(row.get("label", ""))
        if not label:
            continue
        raw_hash = _cell(row.get("statement hash", ""))
        rec_hash = "" if raw_hash.lower() in EMPTY_CELL else raw_hash.lower()
        raw_ctx = _cell(row.get("context hash", ""))
        rows.append(
            {
                "label": label,
                "kind": _cell(row.get("kind", "")),
                "statement_hash": rec_hash,
                "context_hash": "" if raw_ctx.lower() in EMPTY_CELL else raw_ctx.lower(),
                "ctx_col": "context hash" in header,
                "status": [t.lower() for t in _split_list(row.get("status", ""))],
                "scripts": _split_list(row.get("check script", "")),
                "lean": _split_list(row.get("lean symbol", "")),
                "sources": _split_list(row.get("external sources", "")),
            }
        )
    has_hash_col = False
    if header is None:
        errors.append("claims ledger block contains no table")
    else:
        has_hash_col = "statement hash" in header
        for col in ("label", "status", "check script", "lean symbol", "external sources"):
            if col not in header:
                errors.append(f"claims ledger table is missing column '{col}'")
    return rows, errors, has_hash_col


def lean_claim_problems(rows: list[dict], axioms: dict[str, list[str]]) -> list[str]:
    """Check every lean-t2 / lean-t3 ledger row against ``#print axioms`` results.

    ``rows`` come from :func:`parse_ledger` (so escaped pipes, missing trailing cells and several comma
    separated symbols are handled exactly as in the rest of the audit). Each named symbol must appear in the
    axiom output and may depend on the standard axioms only (so no ``sorryAx``).
    """
    problems: list[str] = []
    for r in rows:
        toks = LEAN_PROVED & set(r["status"])
        if not toks:
            continue
        tag = "/".join(sorted(toks))
        if not r["lean"]:
            problems.append(f"claim `{r['label']}` has {tag} status but no Lean symbol in the ledger")
            continue
        for sym in r["lean"]:
            matched = [d for d in axioms if d == sym or d.endswith("." + sym)]
            if not matched:
                problems.append(
                    f"claim `{r['label']}` ({tag}) names Lean symbol `{sym}`, which is absent from the "
                    "`#print axioms` output (add it to CoreLemmas.lean / AxiomAudit.lean)"
                )
                continue
            for decl in matched:
                bad = [a for a in axioms[decl] if a not in STANDARD_AXIOMS]
                if bad:
                    problems.append(
                        f"claim `{r['label']}` ({tag}) symbol `{decl}` depends on non-standard axioms: {', '.join(bad)}"
                    )
    return problems


def expand_inputs(path: Path, seen: set[Path] | None = None) -> str:
    seen = seen or set()
    path = path.resolve()
    if path in seen or not path.exists():
        return ""
    seen.add(path)
    raw = path.read_text(encoding="utf-8")

    def repl(m: re.Match[str]) -> str:
        target = m.group(1).strip()
        cand = path.parent / target
        if cand.suffix != ".tex":
            cand = cand.with_name(cand.name + ".tex")
        return expand_inputs(cand, seen)

    # do not expand \input inside comments
    out_lines = []
    for line in raw.splitlines():
        code = strip_tex_comments(line)
        if INPUT_RE.search(code):
            line = INPUT_RE.sub(repl, line)
        out_lines.append(line)
    return "\n".join(out_lines)


def claim_regions(full_raw: str) -> dict[str, str]:
    regions: dict[str, str] = {}
    abstracts = re.findall(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", full_raw, re.S)
    if abstracts:
        regions["abstract"] = "\n".join(abstracts)
    sec_iter = list(re.finditer(r"\\section\*?\{([^}]*)\}", full_raw))
    for i, m in enumerate(sec_iter):
        end = sec_iter[i + 1].start() if i + 1 < len(sec_iter) else len(full_raw)
        body = full_raw[m.start() : end]
        if re.search(r"intro", m.group(1), re.I) or re.search(r"\\label\{sec:intro", body[:300]):
            regions["introduction"] = body
            break
    return regions


def referenced_claims(region_raw: str, prefixes: tuple[str, ...]) -> set[str]:
    labels: set[str] = set()
    for m in CLAIMS_TAG_RE.finditer(region_raw):
        labels.update(_split_list(m.group(1)))
    for m in REF_RE.finditer(strip_tex_comments(region_raw)):
        for lbl in m.group(1).split(","):
            lbl = lbl.strip()
            if lbl.split(":", 1)[0] in prefixes:
                labels.add(lbl)
    return labels


DEFN_ENVS = (
    "definition", "defn", "assumption", "assump", "hypothesis", "condition",
    "notation", "convention", "setting", "setup", "ctxregion",
)
DEFN_ENV_RE = re.compile(r"\\begin\{(" + "|".join(DEFN_ENVS) + r")\*?\}(.*?)\\end\{\1\*?\}", re.S)
CTX_MARK_RE = re.compile(r"%[ \t]*ctx:start\b(.*?)%[ \t]*ctx:end\b", re.S)
PROOF_RE = re.compile(r"\\begin\{proof\}(?:\[([^\]]*)\])?(.*?)\\end\{proof\}", re.S)
DEF_MACRO_RE = re.compile(r"\\def\s*(\\[A-Za-z]+)\s*\{((?:[^{}]|\{[^{}]*\})*)\}")
CS_RE = re.compile(r"\\[A-Za-z]+")


def _squash(s: str) -> str:
    return re.sub(r"\s+", " ", strip_tex_comments(s)).strip()


def _sha(*parts: str, n: int = 12) -> str:
    h = hashlib.sha256()
    for p in parts:
        h.update(p.encode("utf-8"))
        h.update(b"\x1f")
    return h.hexdigest()[:n]


def macro_table(clean: str) -> dict[str, str]:
    macros = parse_macros(clean)
    for m in DEF_MACRO_RE.finditer(clean):
        macros[m.group(1)] = m.group(2).strip()
    return macros


def macro_closure(text: str, macros: dict[str, str]) -> list[tuple[str, str]]:
    """Macros used by ``text``, transitively through their own expansions (sorted, deterministic)."""
    seen: dict[str, str] = {}
    todo = [t for t in CS_RE.findall(text) if t in macros]
    while todo:
        name = todo.pop()
        if name in seen:
            continue
        seen[name] = macros[name]
        todo.extend(t for t in CS_RE.findall(macros[name]) if t in macros)
    return sorted(seen.items())


def context_hash(text: str, macros: dict[str, str], defn_blocks: list[str]) -> str:
    payload = json.dumps({"defs": defn_blocks, "macros": macro_closure(text, macros)}, ensure_ascii=False, sort_keys=True)
    return _sha(payload)


def _ref_labels(text: str) -> list[str]:
    return [lbl.strip() for rm in REF_RE.finditer(text) for lbl in rm.group(1).split(",") if lbl.strip()]


def extract_claim_contexts(paper_dir: Path, prefixes: tuple[str, ...] = DEFAULT_PREFIXES) -> dict[str, dict]:
    """Per claim label: statement hash, context hash, proof hash, direct deps and dependency-closed fingerprint.

    Works on the ``\\input``-expanded manuscript so definitions/macros anywhere (preamble, setup section) count.
    The proof of a claim is a ``proof`` environment whose optional argument ``\\ref``s the claim, or (failing
    that) the ``proof`` environment that directly follows the claim environment.
    """
    main_tex = paper_dir / "manuscript" / "main.tex"
    if not main_tex.exists():
        return {}
    raw = CTX_MARK_RE.sub(lambda m: "\\begin{ctxregion}" + m.group(1) + "\\end{ctxregion}", expand_inputs(main_tex))
    clean = strip_tex_comments(raw)
    macros = macro_table(clean)
    defn_blocks = [f"{m.group(1)}:{_squash(m.group(2))}" for m in DEFN_ENV_RE.finditer(clean)]

    claims: dict[str, dict] = {}
    spans: list[tuple[int, int, list[str]]] = []
    for m in CLAIM_ENV_RE.finditer(clean):
        body = m.group(2)
        labels = [lm.group(1).strip() for lm in LABEL_RE.finditer(body) if lm.group(1).strip().split(":", 1)[0] in prefixes]
        for lbl in labels:
            claims[lbl] = {"body": body, "proofs": []}
        if labels:
            spans.append((m.start(), m.end(), labels))

    for pm in PROOF_RE.finditer(clean):
        opt, pbody = pm.group(1) or "", pm.group(2)
        targets = [lbl for lbl in _ref_labels(opt) if lbl in claims]
        if not targets:
            for _s, e, labels in spans:
                if e <= pm.start() and not LABEL_RE.sub("", clean[e : pm.start()]).strip():
                    targets = labels
                    break
        for t in targets:
            claims[t]["proofs"].append(f"{_squash(opt)}|{_squash(pbody)}")

    result: dict[str, dict] = {}
    for lbl, c in claims.items():
        body, proof = c["body"], "\n".join(c["proofs"])
        stmt_text = normalize_statement(body)
        stmt = statement_hash(body)
        ctx = context_hash(stmt_text, macros, defn_blocks)
        ctx_full = context_hash(stmt_text + " " + proof, macros, defn_blocks)
        deps = sorted({d for d in _ref_labels(body) + _ref_labels(proof) if d in claims and d != lbl})
        result[lbl] = {
            "stmt": stmt,
            "ctx": ctx,
            "proof": _sha(proof) if proof else None,
            "deps": deps,
            "_own": _sha(stmt, ctx_full, proof),
        }
    for lbl, rec in result.items():
        seen: set[str] = set()
        stack = list(rec["deps"])
        while stack:
            d = stack.pop()
            if d in seen or d not in result:
                continue
            seen.add(d)
            stack.extend(result[d]["deps"])
        rec["fp"] = _sha(rec["_own"], *[f"{d}:{result[d]['_own']}" for d in sorted(seen)])
    for rec in result.values():
        rec.pop("_own")
    return result


def claim_fingerprints(paper_dir: Path, prefixes: tuple[str, ...] = DEFAULT_PREFIXES) -> dict[str, str]:
    return {lbl: rec["fp"] for lbl, rec in extract_claim_contexts(paper_dir, prefixes).items()}


MANAGED_COLUMNS = ("statement hash", "context hash")


def _fmt_row(cells: list[str]) -> str:
    return "| " + " | ".join(cells) + " |"


def sync_ledger_hashes(
    paper_dir: Path,
    prefixes: tuple[str, ...] = DEFAULT_PREFIXES,
    force: bool = False,
) -> dict:
    """Add ``Statement hash`` / ``Context hash`` columns if absent and populate empty cells (all if ``force``)."""
    proof_map = paper_dir / "docs" / "proof_map.md"
    if not proof_map.exists():
        return {"ok": False, "error": f"missing {proof_map}"}
    text = proof_map.read_text(encoding="utf-8")
    m = LEDGER_RE.search(text)
    if not m:
        return {"ok": False, "error": "no claims-ledger block found"}

    stmts = extract_claim_statements(paper_dir, prefixes)
    ctxs = extract_claim_contexts(paper_dir, prefixes)
    current = {
        lbl: {
            "statement hash": (stmts.get(lbl) or {}).get("hash"),
            "context hash": (ctxs.get(lbl) or {}).get("ctx"),
        }
        for lbl in set(stmts) | set(ctxs)
    }

    block = m.group(1)
    out_lines: list[str] = []
    header: list[str] | None = None
    inserts: list[tuple[int, str]] = []
    updated: list[str] = []
    skipped_mismatch: list[str] = []

    for line in block.splitlines():
        stripped = line.strip()
        if not stripped.startswith("|"):
            out_lines.append(line)
            continue
        cells = [c.strip() for c in re.split(r"(?<!\\)\|", stripped.strip("|"))]
        if header is None:
            header = [c.lower() for c in cells]
            if "statement hash" not in header:
                idx = header.index("status") if "status" in header else len(header)
                inserts.append((idx, "Statement hash"))
                header.insert(idx, "statement hash")
            if "context hash" not in header:
                idx = header.index("statement hash") + 1
                inserts.append((idx, "Context hash"))
                header.insert(idx, "context hash")
            for idx, title in inserts:
                cells.insert(idx, title)
            out_lines.append(_fmt_row(cells))
            continue
        if all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c):
            for idx, _title in inserts:
                cells.insert(idx, ":---")
            out_lines.append(_fmt_row(cells))
            continue

        while len(cells) < len(header) - len(inserts):
            cells.append("—")
        for idx, _title in inserts:
            cells.insert(idx, "—")
        lbl_idx = header.index("label") if "label" in header else 0
        lbl = _cell(cells[lbl_idx])
        for name in MANAGED_COLUMNS:
            ci = header.index(name)
            curv = (current.get(lbl) or {}).get(name)
            if not curv:
                continue
            rec = _cell(cells[ci])
            rec_clean = "" if rec.lower() in EMPTY_CELL else rec.lower()
            short = name.split()[0]
            if not rec_clean:
                cells[ci] = f"`{curv}`"
                updated.append(f"{lbl}.{short}={curv}")
            elif rec_clean != curv:
                if force:
                    cells[ci] = f"`{curv}`"
                    updated.append(f"{lbl}.{short}:{rec_clean}->{curv}")
                else:
                    skipped_mismatch.append(f"{lbl} ({name}: recorded {rec_clean} != current {curv})")
        out_lines.append(_fmt_row(cells))

    new_block = "\n".join(out_lines)
    if block.endswith("\n") and not new_block.endswith("\n"):
        new_block += "\n"
    proof_map.write_text(text[: m.start(1)] + new_block + text[m.end(1) :], encoding="utf-8", newline="\n")
    return {"ok": True, "updated": updated, "skipped_mismatch": skipped_mismatch, "added_columns": [t for _i, t in inserts]}


def _collect_lean_pins(paper_dir: Path) -> dict[str, str]:
    pins: dict[str, str] = {}
    try:
        from paper_state import DEFAULT_LEAN_ROOT, lean_files, lean_module

        mod = lean_module(paper_dir)
        if not mod:
            return pins
        for lf in lean_files(mod, DEFAULT_LEAN_ROOT):
            pins.update(extract_hash_pins(lf.read_text(encoding="utf-8", errors="ignore")))
    except Exception:
        pass
    return pins


def audit_claims(
    paper_dir: Path,
    prefixes: tuple[str, ...] = DEFAULT_PREFIXES,
    strict: bool = False,
) -> dict:
    errors: list[str] = []
    warnings: list[str] = []
    proof_map = paper_dir / "docs" / "proof_map.md"
    main_tex = paper_dir / "manuscript" / "main.tex"

    rows: list[dict] = []
    has_hash_col = False
    if proof_map.exists():
        rows, errs, has_hash_col = parse_ledger(proof_map.read_text(encoding="utf-8"))
        errors.extend(errs)
    else:
        errors.append(f"missing {proof_map}")

    statements = extract_claim_statements(paper_dir, prefixes)
    contexts = extract_claim_contexts(paper_dir, prefixes)
    cur_fps = {lbl: rec["fp"] for lbl, rec in contexts.items()}
    tex_labels: set[str] = set(statements.keys())
    has_ctx_col = any(r.get("ctx_col") for r in rows)

    if proof_map.exists() and not has_hash_col:
        msg = "claims ledger has no 'Statement hash' column (run `claims_audit.py --paper <slug> --sync-hashes`)"
        (errors if strict else warnings).append(msg)

    if proof_map.exists() and rows and not has_ctx_col:
        msg = (
            "claims ledger has no 'Context hash' column, so changed assumptions/definitions/macros cannot be "
            "detected (run `claims_audit.py --paper <slug> --sync-hashes`)"
        )
        (errors if strict else warnings).append(msg)

    ledger = {}
    for r in rows:
        if r["label"] in ledger:
            errors.append(f"duplicate ledger row for `{r['label']}`")
        ledger[r["label"]] = r

    for lbl in sorted(tex_labels - ledger.keys()):
        errors.append(f"`{lbl}` is labelled in the manuscript but has no claims-ledger row")
    for lbl in sorted(ledger.keys() - tex_labels):
        warnings.append(f"ledger row `{lbl}` has no matching \\label in the manuscript (stale?)")

    lean_pins = _collect_lean_pins(paper_dir)
    referee_fresh = False
    referee_msg: str | None = None
    referee_snap: dict[str, str] | None = None
    try:
        from paper_state import manuscript_hash, referee_claims, referee_hash

        referee_snap = referee_claims(paper_dir)
        rh = referee_hash(paper_dir)
        mh = manuscript_hash(paper_dir)
        if rh is None:
            referee_msg = "docs/referee_report.md has no manuscript-hash stamp"
        elif rh != mh:
            referee_msg = f"report hash {rh} != current manuscript hash {mh}"
        else:
            referee_fresh = True
    except Exception:
        pass

    def referee_ok(lbl: str) -> bool:
        if referee_snap is not None:  # per-claim snapshot written by --stamp-referee
            return referee_snap.get(lbl) is not None and referee_snap.get(lbl) == cur_fps.get(lbl)
        return referee_fresh

    def referee_why(lbl: str) -> str:
        if referee_snap is not None:
            if lbl not in referee_snap:
                return "claim was not part of the stamped referee snapshot"
            return "statement, context, proof or a dependency of this claim changed since the referee stamp"
        return referee_msg or "no valid referee stamp"

    for lbl, r in sorted(ledger.items()):
        st = r["status"]
        stmt_info = statements.get(lbl)
        cur_hash = stmt_info["hash"] if stmt_info else None
        rec_hash = r.get("statement_hash", "")

        if stmt_info is not None and cur_hash is None:
            warnings.append(f"`{lbl}` in {stmt_info['file']} is outside a standard claim environment; statement hash unavailable")

        if has_hash_col and cur_hash:
            if not rec_hash:
                if set(st) - {"stated", "conjecture"}:
                    errors.append(
                        f"`{lbl}`: missing Statement hash (current `{cur_hash}`); run `--sync-hashes` after verifying"
                    )
                else:
                    warnings.append(f"`{lbl}`: empty Statement hash (current `{cur_hash}`)")
            elif rec_hash != cur_hash:
                errors.append(
                    f"`{lbl}`: STALE Statement hash (`{rec_hash}` != current `{cur_hash}`); "
                    "statement changed in .tex — re-verify proof/script/Lean before updating hash"
                )

        cur_ctx = (contexts.get(lbl) or {}).get("ctx")
        rec_ctx = r.get("context_hash", "")
        if has_ctx_col and cur_ctx:
            if not rec_ctx:
                if set(st) - {"stated", "conjecture"}:
                    errors.append(f"`{lbl}`: missing Context hash (current `{cur_ctx}`); run `--sync-hashes` after verifying")
                else:
                    warnings.append(f"`{lbl}`: empty Context hash (current `{cur_ctx}`)")
            elif rec_ctx != cur_ctx:
                errors.append(
                    f"`{lbl}`: STALE Context hash (`{rec_ctx}` != current `{cur_ctx}`); assumptions, definitions or "
                    "macros used by this claim changed — re-verify proof/script/Lean, then `--sync-hashes --force-sync`"
                )

        if not st:
            errors.append(f"`{lbl}`: empty status")
        for t in st:
            if t not in STATUS_TOKENS:
                errors.append(f"`{lbl}`: unknown status token '{t}' (allowed: {', '.join(STATUS_TOKENS)})")
        if "py-checked" in st:
            if not r["scripts"]:
                errors.append(f"`{lbl}`: status py-checked but no check script given")
            from paper_state import load_state, script_hash

            py_checks = (load_state(paper_dir).get("py_checks") or {})
            for s in r["scripts"]:
                sp = paper_dir / s
                if not sp.exists():
                    errors.append(f"`{lbl}`: check script '{s}' does not exist (paths are relative to the paper dir)")
                else:
                    rec = py_checks.get(s) or py_checks.get(Path(s).as_posix())
                    cur_sh = script_hash(sp)
                    if rec and rec.get("hash") == cur_sh and not rec.get("ok"):
                        # an explicit failing run of the *current* script is never acceptable
                        errors.append(
                            f"`{lbl}`: check script '{s}' FAILED on its last run (exit {rec.get('exit_code')}); "
                            "fix the script or the claim and re-run run_py_check.py"
                        )
                    elif not rec or rec.get("hash") != cur_sh:
                        msg = (
                            f"`{lbl}`: check script '{s}' has no passing run matching its current content "
                            f"(run `shared/scripts/run_py_check.py --paper {paper_dir.name} --script {s}`)"
                        )
                        (errors if strict else warnings).append(msg)
                    if cur_hash:
                        pins = extract_hash_pins(sp.read_text(encoding="utf-8", errors="ignore"))
                        if lbl in pins:
                            if pins[lbl] != cur_hash:
                                errors.append(
                                    f"`{lbl}`: check script '{s}' pinned hash `{pins[lbl]}` != current `{cur_hash}` (STALE)"
                                )
                        else:
                            msg = f"`{lbl}`: check script '{s}' does not pin `# claim-hash: {lbl}={cur_hash}`"
                            (errors if strict else warnings).append(msg)
        if any(t.startswith("lean-") for t in st):
            if not r["lean"]:
                errors.append(f"`{lbl}`: Lean status but no Lean symbol given")
            elif cur_hash and lean_pins is not None:
                if lbl in lean_pins:
                    if lean_pins[lbl] != cur_hash:
                        errors.append(
                            f"`{lbl}`: Lean file pinned hash `{lean_pins[lbl]}` != current `{cur_hash}` (STALE)"
                        )
                else:
                    msg = f"`{lbl}`: Lean module does not pin `-- claim-hash: {lbl}={cur_hash}`"
                    (errors if strict else warnings).append(msg)
        if "cited" in st and not r["sources"]:
            errors.append(f"`{lbl}`: status cited but no external source given")
        if "lean-t3" in st and ("lean-t1" in st or "lean-t2" in st):
            warnings.append(f"`{lbl}`: several Lean tiers listed; keep only the highest")
        if "proved" in st and "lean-t3" not in st:
            if "referee-reviewed" not in st:
                msg = (
                    f"`{lbl}`: self-declared `proved` without `lean-t3` or `referee-reviewed` "
                    "(run adversarial-referee / blind reconstruction before submission)"
                )
                (errors if strict else warnings).append(msg)
            elif not referee_ok(lbl):
                msg = f"`{lbl}`: `proved` + `referee-reviewed` is STALE ({referee_why(lbl)})"
                (errors if strict else warnings).append(msg)

    # lean-t2 / lean-t3 claims must be backed by a fresh `#print axioms` audit recorded by lean_audit.py --build
    lean_rows = [r for r in rows if LEAN_PROVED & set(r["status"])]
    if lean_rows:
        try:
            from paper_state import lean_hash, load_state

            st_all = load_state(paper_dir)
            rec_axioms = st_all.get("lean_axioms")
            if rec_axioms is None:
                errors.append(
                    "ledger has lean-t2/lean-t3 claims but no Lean axiom audit is recorded "
                    f"(run `lean_audit.py --paper {paper_dir.name} --build`)"
                )
            elif st_all.get("lean_axioms_hash") != lean_hash(paper_dir):
                errors.append(
                    "recorded Lean axiom audit is stale (Lean files changed since it ran); "
                    f"re-run `lean_audit.py --paper {paper_dir.name} --build`"
                )
            else:
                errors.extend(lean_claim_problems(lean_rows, rec_axioms))
        except Exception as exc:  # fail closed: a claim of Lean backing we cannot verify is an error
            errors.append(f"could not verify lean-t2/lean-t3 claims: {exc}")

    for lbl, r in sorted(ledger.items()):
        if "referee-reviewed" not in r["status"]:
            continue
        if "proved" in r["status"] and "lean-t3" not in r["status"]:
            continue  # already reported above
        if not referee_ok(lbl) and (referee_snap is not None or referee_msg):
            msg = f"`{lbl}` is marked `referee-reviewed` but the review is STALE ({referee_why(lbl)})"
            (errors if strict else warnings).append(msg)

    claimed: dict[str, list[str]] = {}
    if main_tex.exists():
        regions = claim_regions(expand_inputs(main_tex))
        if "abstract" not in regions:
            warnings.append("no abstract environment found")
        for region, body in regions.items():
            refs = referenced_claims(body, prefixes)
            claimed[region] = sorted(refs)
            for lbl in sorted(refs):
                r = ledger.get(lbl)
                if r is None:
                    if lbl not in tex_labels:
                        errors.append(f"{region} claims `{lbl}`, which is neither labelled nor in the ledger")
                    continue
                if not (set(r["status"]) & ESTABLISHED):
                    errors.append(
                        f"{region} claims `{lbl}` but its status is [{', '.join(r['status'])}]; "
                        "it must be proved / lean-t3 / cited before it can be announced"
                    )
        if "abstract" in regions and not claimed.get("abstract"):
            warnings.append(
                "abstract has no traceable claims; add a `% claims: thm:..., ...` comment inside the abstract"
            )
    else:
        errors.append(f"missing {main_tex}")

    return {
        "paper": str(paper_dir),
        "tex_claim_labels": sorted(tex_labels),
        "statement_hashes": {k: v["hash"] for k, v in sorted(statements.items())},
        "context_hashes": {k: v["ctx"] for k, v in sorted(contexts.items())},
        "fingerprints": dict(sorted(cur_fps.items())),
        "ledger_rows": len(rows),
        "claimed_in": claimed,
        "strict": strict,
        "errors": errors,
        "warnings": warnings,
        "ok": not errors,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Check the claims ledger in docs/proof_map.md against the manuscript.")
    parser.add_argument("--paper", required=True, help="Paper slug or directory path")
    parser.add_argument("--prefixes", default=",".join(DEFAULT_PREFIXES), help="Comma-separated claim label prefixes")
    parser.add_argument("--strict", action="store_true", help="Pre-submission mode: require hashes, pins, and backed `proved`")
    parser.add_argument("--sync-hashes", action="store_true", help="Add Statement hash column and fill empty hashes")
    parser.add_argument("--force-sync", action="store_true", help="With --sync-hashes, also overwrite mismatched hashes")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    paper_dir = resolve_paper_dir(args.paper)
    prefixes = tuple(p.strip() for p in args.prefixes.split(",") if p.strip())

    if args.sync_hashes:
        sres = sync_ledger_hashes(paper_dir, prefixes, force=args.force_sync)
        if args.json:
            print(json.dumps(sres, indent=2))
            return 0 if sres.get("ok") else 1
        if not sres.get("ok"):
            print(f"ERROR: {sres.get('error')}")
            return 1
        print(f"Synced statement hashes in {paper_dir / 'docs' / 'proof_map.md'}:")
        print(f"  Updated: {', '.join(sres['updated']) or '(none)'}")
        if sres["skipped_mismatch"]:
            print("  Skipped mismatched (re-verify first, then pass --force-sync):")
            for item in sres["skipped_mismatch"]:
                print(f"    - {item}")
        return 0

    res = audit_claims(paper_dir, prefixes, strict=args.strict)
    if args.json:
        print(json.dumps(res, indent=2))
    else:
        print(f"Paper: {res['paper']}")
        print(f"Claim labels in manuscript: {len(res['tex_claim_labels'])} | ledger rows: {res['ledger_rows']}")
        for region, lbls in res["claimed_in"].items():
            print(f"  {region} claims: {', '.join(lbls) or '(none)'}")
        for w in res["warnings"]:
            print(f"WARNING: {w}")
        for e in res["errors"]:
            print(f"ERROR: {e}")
        print("Claims audit PASSED." if res["ok"] else "Claims audit FAILED.")
    return 0 if res["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
