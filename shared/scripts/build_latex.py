#!/usr/bin/env python3
"""Cross-platform LaTeX compiler (pdflatex + bibtex) and log analyzer."""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
from pathlib import Path

from check_citations import audit_paper, resolve_paper_dir
from paper_state import record_latex


REPO_ROOT = Path(__file__).resolve().parents[2]
LAST_CHECK_PATH = REPO_ROOT / ".agents" / ".last_check.json"


def run_cmd(cmd: list[str], cwd: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(cmd, cwd=str(cwd), capture_output=True, text=True, check=False)


def parse_log(log_path: Path) -> dict:
    if not log_path.exists():
        return {"errors": ["Missing main.log"], "undefined_citations": [], "undefined_references": [], "overfull_hbox": 0}
    text = log_path.read_text(encoding="utf-8", errors="replace")
    errors = [line for line in text.splitlines() if line.startswith("! ")]
    undef_cites = sorted(set(re.findall(r"Citation `([^']+)' on page \d+ undefined", text)))
    undef_refs = sorted(set(re.findall(r"Reference `([^']+)' on page \d+ undefined", text)))
    has_undef_ref_summary = "There were undefined references" in text
    overfull = len(re.findall(r"Overfull \\hbox", text))
    return {
        "errors": errors,
        "undefined_citations": undef_cites,
        "undefined_references": undef_refs,
        "has_undefined_references_warning": has_undef_ref_summary,
        "overfull_hbox": overfull,
    }


def update_last_check(paper_dir: Path, ok: bool, summary: dict) -> None:
    record_latex(paper_dir, ok, summary)
    if not LAST_CHECK_PATH.parent.exists():
        return
    data: dict = {}
    if LAST_CHECK_PATH.exists():
        try:
            data = json.loads(LAST_CHECK_PATH.read_text(encoding="utf-8"))
        except Exception:
            data = {}
    data["needs_latex_build"] = not ok
    data["last_latex_paper"] = str(paper_dir)
    data["last_latex_ok"] = ok
    data["last_latex_summary"] = summary
    LAST_CHECK_PATH.write_text(json.dumps(data, indent=2), encoding="utf-8", newline="\n")


def main() -> int:
    parser = argparse.ArgumentParser(description="Build paper PDF with pdflatex + bibtex.")
    parser.add_argument("--paper", required=True, help="Paper slug or directory path")
    parser.add_argument("--engine", default="pdflatex", choices=["pdflatex", "xelatex", "lualatex"])
    args = parser.parse_args()

    if not shutil.which(args.engine):
        raise SystemExit(f"LaTeX engine '{args.engine}' not found on PATH.")

    paper_dir = resolve_paper_dir(args.paper)
    manuscript_dir = paper_dir / "manuscript"
    main_tex = manuscript_dir / "main.tex"
    if not main_tex.exists():
        raise SystemExit(f"Missing manuscript entrypoint: {main_tex}")

    cit_audit = audit_paper(paper_dir)
    if not cit_audit["ok"]:
        for err in cit_audit["bib_errors"] + cit_audit["citation_errors"] + cit_audit["env_errors"]:
            print(f"PRECHECK ERROR: {err}")
        update_last_check(paper_dir, False, {"precheck": cit_audit})
        return 1

    tex_cmd = [args.engine, "-interaction=nonstopmode", "-halt-on-error", "main.tex"]
    r1 = run_cmd(tex_cmd, manuscript_dir)
    if r1.returncode != 0:
        log_info = parse_log(manuscript_dir / "main.log")
        print("Pass 1 failed:")
        for e in log_info["errors"] or r1.stdout.splitlines()[-20:]:
            print(" ", e)
        update_last_check(paper_dir, False, log_info)
        return 1

    aux_path = manuscript_dir / "main.aux"
    aux_text = aux_path.read_text(encoding="utf-8", errors="replace") if aux_path.exists() else ""
    if "\\citation{" in aux_text and "\\bibdata{" in aux_text and shutil.which("bibtex"):
        rb = run_cmd(["bibtex", "main"], manuscript_dir)
        if rb.returncode != 0:
            print("BibTeX failed:")
            print(rb.stdout)
            print(rb.stderr)
            update_last_check(paper_dir, False, {"bibtex_error": rb.stdout})
            return 1

    r2 = run_cmd(tex_cmd, manuscript_dir)
    r3 = run_cmd(tex_cmd, manuscript_dir)

    log_info = parse_log(manuscript_dir / "main.log")
    pdf_exists = (manuscript_dir / "main.pdf").exists()
    ok = (
        r2.returncode == 0
        and r3.returncode == 0
        and pdf_exists
        and not log_info["errors"]
        and not log_info["undefined_citations"]
        and not log_info["undefined_references"]
        and not log_info["has_undefined_references_warning"]
    )
    update_last_check(paper_dir, ok, log_info)

    print(f"PDF: {manuscript_dir / 'main.pdf'} (exists={pdf_exists})")
    print(
        f"Errors: {len(log_info['errors'])} | Undef citations: {len(log_info['undefined_citations'])} | "
        f"Undef refs: {len(log_info['undefined_references'])} | Overfull hbox: {log_info['overfull_hbox']}"
    )
    if not ok:
        for item in log_info["errors"] + log_info["undefined_citations"] + log_info["undefined_references"]:
            print("  ->", item)
        return 1

    print("LaTeX build PASSED cleanly.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
