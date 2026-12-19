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


def gate(paper_dir: Path, level: str = "draft") -> list[str]:
    from attribution_audit import audit_attributions
    from checklist import evaluate_checklist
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

    if level == "submit":
        cl = evaluate_checklist(paper_dir)
        rigor = cl["referee_rigor"]
        if rigor["family_count"] < 2:
            problems.append(
                f"submit-level: multi-family referee check requires >= 2 independent model families "
                f"(found {rigor['family_count']}: {rigor['families'] or 'none'})"
            )
        t10 = next((t for t in cl["tier1"] if t["id"] == "T10"), None)
        if t10 and t10["status"] == "WARN":
            problems.append(f"submit-level: git working tree not clean ({t10['detail']})")
        h1 = next((h for h in cl["tier2"] if h["id"] == "H1"), None)
        if not cl["checklist_exists"] or h1 is None or not h1["done"]:
            problems.append(
                "submit-level: human checkbox H1 (Author read-through) is not checked in docs/checklist.md"
            )
        # R6: reject if structured referee_findings.json still has open major findings
        from referee_findings import open_major_findings

        open_maj = open_major_findings(paper_dir)
        if open_maj:
            ids = ", ".join(str(x.get("id", "?")) for x in open_maj[:8])
            problems.append(f"submit-level: {len(open_maj)} open major finding(s) in docs/referee_findings.json ({ids})")
            # T3: Verdict consistency check against open major findings
            rep_path = paper_dir / "docs" / "referee_report.md"
            if rep_path.exists():
                from paper_state import _extract_verdict

                verdict = (_extract_verdict(rep_path.read_text(encoding="utf-8", errors="ignore")) or "").lower()
                if verdict in ("accept", "minor revision"):
                    problems.append(
                        f"submit-level: verdict '{verdict}' is inconsistent with {len(open_maj)} open major finding(s)"
                    )
        # R9: require human novelty signoff record
        nov_path = paper_dir / "docs" / "novelty_signoff.json"
        if not nov_path.exists():
            problems.append(
                "submit-level: missing docs/novelty_signoff.json (human novelty confirmation: reviewer, date, scope, verdict)"
            )
        else:
            try:
                import json as _json

                nov = _json.loads(nov_path.read_text(encoding="utf-8"))
                missing_keys = [k for k in ("reviewer", "date", "scope", "verdict") if not str(nov.get(k, "")).strip()]
                if missing_keys:
                    problems.append(f"submit-level: docs/novelty_signoff.json missing field(s): {', '.join(missing_keys)}")
            except ValueError as e:
                problems.append(f"submit-level: docs/novelty_signoff.json is invalid JSON: {e}")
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
    ap.add_argument(
        "--level",
        choices=("draft", "submit"),
        default="draft",
        help="draft (default: technical audits) or submit (also requires >=2 model families, clean git, and human H1 read-through)",
    )
    ap.add_argument("--export", action="store_true", help="Stage the public/submission folder if the gate passes")
    ap.add_argument("--root", default=str(DEFAULT_PUBLIC_ROOT), help="Public papers root for --export")
    args = ap.parse_args()

    paper_dir = resolve_paper_dir(args.paper)
    from checklist import evaluate_checklist
    from claims_audit import audit_claims

    claims_preview = audit_claims(paper_dir, strict=True)
    sinfo = claims_preview.get("signoffs") or {"valid": 0, "required": 0, "details": []}
    if sinfo["details"]:
        print(f"Human signoffs ({sinfo['valid']}/{sinfo['required']}):")
        for d in sinfo["details"]:
            who = f" signer={d['signer']} signed_at={d['signed_at']}" if d.get("signer") else ""
            print(f"  - {d['label']}: {d['status']}{who}")

    problems = gate(paper_dir, level=args.level)
    if problems:
        print(f"Release gate ({args.level}) FAILED for {paper_dir.name} ({len(problems)} problem(s)):")
        for p in problems:
            print("  -", p)
        return 1
    cl = evaluate_checklist(paper_dir)
    fams = ", ".join(cl["referee_rigor"]["families"]) or "none"
    h_str = f"{cl['tier2_done']}/{cl['tier2_total']}" if cl["checklist_exists"] else "uninit"
    print(f"Release gate ({args.level}) PASSED for {paper_dir.name}.")
    print(f"Lifecycle checklist: T1={cl['tier1_done']}/{cl['tier1_total']} | model families=[{fams}] | human={h_str} | NEXT: {cl['next_step']}")
    if args.export:
        dest = export(paper_dir, Path(args.root))
        print(f"Staged {dest} (submission/ is git-ignored there). README/LICENSE/CITATION.cff stay a human decision.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
