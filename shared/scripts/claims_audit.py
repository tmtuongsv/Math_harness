#!/usr/bin/env python3
"""Audit the machine-readable claims ledger in ``docs/proof_map.md`` against the manuscript.

Ledger format (inside ``docs/proof_map.md``)::

    <!-- claims-ledger:start -->
    | Label | Kind | Status | Check script | Lean symbol | External sources | Notes |
    | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
    | `thm:main` | theorem | proved, py-checked, lean-t3 | `code/python/check_main.py` | `Papers.X.main` | — | |
    <!-- claims-ledger:end -->

Status tokens (comma separated, see STATUS_TOKENS). A claim is *established* when it carries
``proved`` or ``lean-t3`` (own result) or ``cited`` (imported result with an external source).

Errors (exit 1):
  * a ``\\label{thm:..}`` / ``lem:`` / ``prop:`` / ``cor:`` / ``conj:`` / ``claim:`` in the
    manuscript has no ledger row;
  * unknown or empty status;
  * ``py-checked`` without an existing check script; ``lean-t*`` without a Lean symbol;
    ``cited`` without an external source;
  * the abstract or the introduction references (``\\ref``/``\\cref``/... or a
    ``% claims: lbl1, lbl2`` comment) a claim that is not established.

Warnings: stale ledger rows, abstract with no traceable claim references.
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

from check_citations import resolve_paper_dir, strip_tex_comments


DEFAULT_PREFIXES = ("thm", "lem", "prop", "cor", "conj", "claim")

STATUS_TOKENS = {
    "stated": "statement only, no proof yet",
    "conjecture": "believed, not proved",
    "sketch": "proof sketch / outline only",
    "proved": "complete written proof in the manuscript",
    "cited": "imported from the literature (External sources column required)",
    "py-checked": "numerical/symbolic check script passes (Check script column required)",
    "lean-t1": "Lean statement type-checks (Lean symbol required)",
    "lean-t2": "Lean proof with documented sorry gaps",
    "lean-t3": "Lean proof, 0 sorry, standard axioms only",
    "referee-reviewed": "survived an adversarial-referee round on the current manuscript hash",
}
ESTABLISHED = {"proved", "lean-t3", "cited"}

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


def parse_ledger(text: str) -> tuple[list[dict], list[str]]:
    m = LEDGER_RE.search(text)
    if not m:
        return [], ["docs/proof_map.md has no `<!-- claims-ledger:start -->` ... `<!-- claims-ledger:end -->` block"]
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
        rows.append(
            {
                "label": label,
                "kind": _cell(row.get("kind", "")),
                "status": [t.lower() for t in _split_list(row.get("status", ""))],
                "scripts": _split_list(row.get("check script", "")),
                "lean": _split_list(row.get("lean symbol", "")),
                "sources": _split_list(row.get("external sources", "")),
            }
        )
    if header is None:
        errors.append("claims ledger block contains no table")
    else:
        for col in ("label", "status", "check script", "lean symbol", "external sources"):
            if col not in header:
                errors.append(f"claims ledger table is missing column '{col}'")
    return rows, errors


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


def audit_claims(paper_dir: Path, prefixes: tuple[str, ...] = DEFAULT_PREFIXES) -> dict:
    errors: list[str] = []
    warnings: list[str] = []
    proof_map = paper_dir / "docs" / "proof_map.md"
    main_tex = paper_dir / "manuscript" / "main.tex"

    rows: list[dict] = []
    if proof_map.exists():
        rows, errs = parse_ledger(proof_map.read_text(encoding="utf-8"))
        errors.extend(errs)
    else:
        errors.append(f"missing {proof_map}")

    tex_labels: set[str] = set()
    manuscript = paper_dir / "manuscript"
    for tf in sorted(manuscript.rglob("*.tex")) if manuscript.exists() else []:
        for m in LABEL_RE.finditer(strip_tex_comments(tf.read_text(encoding="utf-8"))):
            if m.group(1).split(":", 1)[0] in prefixes:
                tex_labels.add(m.group(1))

    ledger = {}
    for r in rows:
        if r["label"] in ledger:
            errors.append(f"duplicate ledger row for `{r['label']}`")
        ledger[r["label"]] = r

    for lbl in sorted(tex_labels - ledger.keys()):
        errors.append(f"`{lbl}` is labelled in the manuscript but has no claims-ledger row")
    for lbl in sorted(ledger.keys() - tex_labels):
        warnings.append(f"ledger row `{lbl}` has no matching \\label in the manuscript (stale?)")

    for lbl, r in sorted(ledger.items()):
        st = r["status"]
        if not st:
            errors.append(f"`{lbl}`: empty status")
        for t in st:
            if t not in STATUS_TOKENS:
                errors.append(f"`{lbl}`: unknown status token '{t}' (allowed: {', '.join(STATUS_TOKENS)})")
        if "py-checked" in st:
            if not r["scripts"]:
                errors.append(f"`{lbl}`: status py-checked but no check script given")
            for s in r["scripts"]:
                if not (paper_dir / s).exists():
                    errors.append(f"`{lbl}`: check script '{s}' does not exist (paths are relative to the paper dir)")
        if any(t.startswith("lean-") for t in st) and not r["lean"]:
            errors.append(f"`{lbl}`: Lean status but no Lean symbol given")
        if "cited" in st and not r["sources"]:
            errors.append(f"`{lbl}`: status cited but no external source given")
        if "lean-t3" in st and ("lean-t1" in st or "lean-t2" in st):
            warnings.append(f"`{lbl}`: several Lean tiers listed; keep only the highest")

    reviewed_labels = [lbl for lbl, r in sorted(ledger.items()) if "referee-reviewed" in r["status"]]
    if reviewed_labels:
        try:
            from paper_state import manuscript_hash, referee_hash

            rh = referee_hash(paper_dir)
            mh = manuscript_hash(paper_dir)
            if rh is None:
                warnings.append("claims marked `referee-reviewed` but docs/referee_report.md has no manuscript-hash stamp")
            elif rh != mh:
                warnings.append(
                    f"claims marked `referee-reviewed` are STALE (report hash {rh} != current manuscript hash {mh})"
                )
        except Exception:
            pass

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
        "ledger_rows": len(rows),
        "claimed_in": claimed,
        "errors": errors,
        "warnings": warnings,
        "ok": not errors,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Check the claims ledger in docs/proof_map.md against the manuscript.")
    parser.add_argument("--paper", required=True, help="Paper slug or directory path")
    parser.add_argument("--prefixes", default=",".join(DEFAULT_PREFIXES), help="Comma-separated claim label prefixes")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    paper_dir = resolve_paper_dir(args.paper)
    res = audit_claims(paper_dir, tuple(p.strip() for p in args.prefixes.split(",") if p.strip()))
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
