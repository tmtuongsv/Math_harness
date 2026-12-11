#!/usr/bin/env python3
"""Audit custom LaTeX macros and notation consistency against docs/notation.md.

Checks performed:
  1. Parses custom macros (\\newcommand, \\renewcommand, \\DeclareMathOperator) from
     manuscript/preamble.tex (and main.tex before \\begin{document}).
  2. Counts uses of each macro across manuscript/sections/*.tex and main.tex body.
  3. Checks that every *used* custom macro (or its expansion, e.g. \\mathbb{P} for \\PP)
     is documented in docs/notation.md.
  4. Flags unused custom macros and inconsistent raw expansions (e.g. writing \\mathbb{P}
     in the manuscript when \\PP is defined).

Exit code: 0 if no errors (use --strict to fail on warnings too).
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

from check_citations import resolve_paper_dir, strip_tex_comments


NEWCMD_RE = re.compile(
    r"\\(?:re)?newcommand\*?\s*\{?(\\[A-Za-z]+)\}?\s*(?:\[\d+\](?:\[[^\]]*\])?)?\s*\{((?:[^{}]|\{[^{}]*\})*)\}"
)
MATHOP_RE = re.compile(
    r"\\DeclareMathOperator\*?\s*\{?(\\[A-Za-z]+)\}?\s*\{((?:[^{}]|\{[^{}]*\})*)\}"
)


def parse_macros(text: str) -> dict[str, str]:
    clean = strip_tex_comments(text)
    macros: dict[str, str] = {}
    for m in NEWCMD_RE.finditer(clean):
        macros[m.group(1)] = m.group(2).strip()
    for m in MATHOP_RE.finditer(clean):
        macros[m.group(1)] = m.group(2).strip()
    return macros


def collect_preamble_and_body(paper_dir: Path) -> tuple[str, list[tuple[Path, str]]]:
    manuscript = paper_dir / "manuscript"
    preamble_parts: list[str] = []
    bodies: list[tuple[Path, str]] = []

    preamble_tex = manuscript / "preamble.tex"
    if preamble_tex.exists():
        preamble_parts.append(preamble_tex.read_text(encoding="utf-8"))

    main_tex = manuscript / "main.tex"
    if main_tex.exists():
        raw = main_tex.read_text(encoding="utf-8")
        if "\\begin{document}" in raw:
            pre, body = raw.split("\\begin{document}", 1)
            preamble_parts.append(pre)
            bodies.append((main_tex, body))
        else:
            bodies.append((main_tex, raw))

    sections_dir = manuscript / "sections"
    if sections_dir.exists():
        for tf in sorted(sections_dir.rglob("*.tex")):
            bodies.append((tf, tf.read_text(encoding="utf-8")))

    return "\n".join(preamble_parts), bodies


def audit_notation(paper_dir: Path) -> dict:
    errors: list[str] = []
    warnings: list[str] = []

    notation_md = paper_dir / "docs" / "notation.md"
    if not notation_md.exists():
        errors.append(f"missing {notation_md}")
        notation_text = ""
    else:
        notation_text = notation_md.read_text(encoding="utf-8")
        if "| Symbol |" not in notation_text and "|" not in notation_text:
            warnings.append("docs/notation.md has no markdown symbol table")

    preamble_text, bodies = collect_preamble_and_body(paper_dir)
    macros = parse_macros(preamble_text)
    body_clean = "\n".join(strip_tex_comments(b) for _, b in bodies)

    usage: dict[str, int] = {}
    raw_inconsistencies: list[str] = []
    undocumented: list[str] = []
    unused: list[str] = []

    for macro, expansion in sorted(macros.items()):
        pat = re.compile(re.escape(macro) + r"(?![A-Za-z])")
        count = len(pat.findall(body_clean))
        usage[macro] = count
        if count == 0:
            unused.append(macro)
            continue

        # Check if macro or its expansion appears in docs/notation.md
        in_doc = (macro in notation_text) or (bool(expansion) and expansion in notation_text)
        if not in_doc:
            undocumented.append(f"{macro} (-> `{expansion}`)")

        # Check raw expansion used directly in manuscript body when macro is simple & distinct
        if expansion and len(expansion) >= 6 and "\\" in expansion and macro != expansion:
            raw_hits = len(re.findall(re.escape(expansion) + r"(?![A-Za-z])", body_clean))
            if raw_hits > 0:
                raw_inconsistencies.append(
                    f"`{expansion}` appears {raw_hits} time(s) directly in manuscript despite macro `{macro}`"
                )

    for u in unused:
        warnings.append(f"macro `{u}` defined in preamble but unused in manuscript")
    for u in undocumented:
        warnings.append(f"used macro {u} is not documented in docs/notation.md")
    warnings.extend(raw_inconsistencies)

    return {
        "paper": str(paper_dir),
        "macros": macros,
        "usage": usage,
        "errors": errors,
        "warnings": warnings,
        "ok": not errors,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Audit LaTeX macros and notation consistency against docs/notation.md.")
    ap.add_argument("--paper", required=True, help="Paper slug or directory path")
    ap.add_argument("--strict", action="store_true", help="Exit 1 on warnings as well as errors")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    res = audit_notation(resolve_paper_dir(args.paper))
    passed = res["ok"] and (not args.strict or not res["warnings"])
    if args.json:
        print(json.dumps({**res, "passed": passed}, indent=2, ensure_ascii=False))
    else:
        print(f"Paper: {res['paper']}")
        print(f"Custom macros: {len(res['macros'])} | used: {sum(1 for v in res['usage'].values() if v > 0)}")
        for w in res["warnings"]:
            print(f"WARNING: {w}")
        for e in res["errors"]:
            print(f"ERROR: {e}")
        print("Notation audit PASSED." if passed else "Notation audit FAILED.")
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
