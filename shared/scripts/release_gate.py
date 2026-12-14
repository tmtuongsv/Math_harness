#!/usr/bin/env python3
"""Pre-submission gate (the "Full audit gate" of the latex-paper-authoring checklist) and release staging.

    release_gate.py --paper <slug>                      # run every gate, exit 1 on any problem
    release_gate.py --paper <slug> --export [--root P]  # if the gate passes, stage <root>/<slug>/ with a
                                                        # .gitignore that excludes submission/

What it checks (all offline, from recorded state + live audits):
  * citations / environments, fresh LaTeX build, built ``main.pdf``;
  * Lean: fresh passing audit when the paper has a Lean module;
  * ``claims_audit --strict`` (statement + context hashes, pins, backed ``proved`` claims, per-claim referee);
  * attribution ledger, cached bibliography verification, notation audit;
  * a stamped ``docs/referee_report.md``;
  * metadata: ``\\subjclass``, ``\\keywords`` and an AI-assistance disclosure in the manuscript.

``--export`` never runs when a gate fails and never overwrites an existing ``submission/`` directory; the
public root defaults to ``$HARNESS_PUBLIC_ROOT`` or ``/mnt/data/publicPapers`` (AGENTS.md section 6).
"""

from __future__ import annotations

import argparse
import os
import re
import shutil
from pathlib import Path

from check_citations import audit_paper, resolve_paper_dir

DEFAULT_PUBLIC_ROOT = Path(os.environ.get("HARNESS_PUBLIC_ROOT", "/mnt/data/publicPapers"))
AI_RE = re.compile(r"artificial intelligence|\bAI\b|language model|\bLLM", re.I)


def gate(paper_dir: Path) -> list[str]:
    from attribution_audit import audit_attributions
    from claims_audit import audit_claims, expand_inputs
    from notation_audit import audit_notation
    from paper_state import freshness
    from verify_bib import offline_problems

    problems: list[str] = []

    cit = audit_paper(paper_dir)
    problems += [f"citations: {e}" for e in cit["bib_errors"] + cit["citation_errors"] + cit["env_errors"]]

    fr = freshness(paper_dir)
    if not fr["latex_fresh"]:
        problems.append("LaTeX build is stale or missing (run build_latex.py)")
    if not (paper_dir / "manuscript" / "main.pdf").exists():
        problems.append("manuscript/main.pdf does not exist")
    if fr["lean_hash"] is not None:
        problems += [f"lean: {p}" for p in fr["lean_problems"]]
        if not fr["lean_fresh"]:
            problems.append("Lean files changed since the last passing lean_audit.py --build")

    claims = audit_claims(paper_dir, strict=True)
    problems += [f"claims (strict): {e}" for e in claims["errors"]]
    if claims.get("required_claims") and not claims.get("hypotheses_exists"):
        hyp_msg = "hypotheses: docs/hypotheses.md is missing for required claims"
        if not any("hypotheses.md" in p for p in problems):
            problems.append(hyp_msg)

    att = audit_attributions(paper_dir)
    problems += [f"attribution: {e}" for e in att["errors"]]

    problems += [f"bibliography: {p}" for p in offline_problems(paper_dir)]

    notation = audit_notation(paper_dir)
    problems += [f"notation: {e}" for e in notation.get("errors", [])]

    if fr["referee_hash"] is None:
        problems.append("docs/referee_report.md is missing or not stamped (paper_state.py --stamp-referee)")

    main_tex = paper_dir / "manuscript" / "main.tex"
    text = expand_inputs(main_tex) if main_tex.exists() else ""
    if not re.search(r"\\subjclass", text):
        problems.append("metadata: missing \\subjclass[2020]{...} (MSC codes)")
    if not re.search(r"\\keywords", text):
        problems.append("metadata: missing \\keywords{...}")
    if not AI_RE.search(text):
        problems.append("metadata: no AI-assistance disclosure statement found in the manuscript")
    return problems


def export(paper_dir: Path, root: Path) -> Path:
    dest = root / paper_dir.name
    sub = dest / "submission"
    if sub.exists() and any(sub.iterdir()):
        raise SystemExit(f"{sub} already has content; refusing to overwrite. Remove it or export elsewhere.")
    sub.mkdir(parents=True, exist_ok=True)
    gi = dest / ".gitignore"
    lines = gi.read_text(encoding="utf-8").splitlines() if gi.exists() else []
    if not any(line.strip().rstrip("/") == "submission" for line in lines):
        lines.append("submission/")
        gi.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    src = sub / "source"
    src.mkdir(exist_ok=True)
    manuscript = paper_dir / "manuscript"
    for f in list(manuscript.rglob("*.tex")) + list(manuscript.rglob("*.sty")) + list(manuscript.rglob("*.bst")):
        target = src / f.relative_to(manuscript)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(f, target)
    bib = paper_dir / "literature" / "references.bib"
    if bib.exists():
        shutil.copy2(bib, src / "references.bib")
    pdf = manuscript / "main.pdf"
    if pdf.exists():
        shutil.copy2(pdf, sub / f"{paper_dir.name}.pdf")
    return dest


def main() -> int:
    ap = argparse.ArgumentParser(description="Pre-submission gate and release staging.")
    ap.add_argument("--paper", required=True)
    ap.add_argument("--export", action="store_true", help="Stage the public/submission folder if the gate passes")
    ap.add_argument("--root", default=str(DEFAULT_PUBLIC_ROOT), help="Public papers root for --export")
    args = ap.parse_args()

    paper_dir = resolve_paper_dir(args.paper)
    from claims_audit import audit_claims

    claims_preview = audit_claims(paper_dir, strict=True)
    sinfo = claims_preview.get("signoffs") or {"valid": 0, "required": 0, "details": []}
    if sinfo["details"]:
        print(f"Human signoffs ({sinfo['valid']}/{sinfo['required']}):")
        for d in sinfo["details"]:
            who = f" signer={d['signer']} signed_at={d['signed_at']}" if d.get("signer") else ""
            print(f"  - {d['label']}: {d['status']}{who}")

    problems = gate(paper_dir)
    if problems:
        print(f"Release gate FAILED for {paper_dir.name} ({len(problems)} problem(s)):")
        for p in problems:
            print("  -", p)
        return 1
    print(f"Release gate PASSED for {paper_dir.name}.")
    if args.export:
        dest = export(paper_dir, Path(args.root))
        print(f"Staged {dest} (submission/ is git-ignored there). README/LICENSE/CITATION.cff stay a human decision.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
