#!/usr/bin/env python3
"""Convert a Markdown file (with LaTeX math and Unicode/Vietnamese) to a readable PDF via pandoc + xelatex.

Usage:
    ~/.venv/bin/python shared/scripts/md_to_pdf.py <input.md> [-o <output.pdf>] [--engine xelatex|lualatex|pdflatex]
"""

from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HTML_COMMENT_RE = re.compile(r"<!--.*?-->", re.S)


def pick_engine(requested: str | None) -> str:
    if requested:
        if not shutil.which(requested):
            raise SystemExit(f"Requested LaTeX engine not found on PATH: {requested}")
        return requested
    for cand in ("xelatex", "lualatex", "pdflatex"):
        if shutil.which(cand):
            return cand
    raise SystemExit("No LaTeX engine found (need xelatex, lualatex, or pdflatex).")


def convert_md_to_pdf(
    src: Path,
    dst: Path,
    *,
    engine: str | None = None,
    keep_comments: bool = False,
    font_size: str = "11pt",
    margin: str = "2cm",
) -> Path:
    if not shutil.which("pandoc"):
        raise SystemExit("pandoc is not installed or not on PATH.")
    if not src.exists():
        raise SystemExit(f"Input file not found: {src}")

    chosen = pick_engine(engine)
    raw = src.read_text(encoding="utf-8", errors="ignore")
    cleaned = raw if keep_comments else HTML_COMMENT_RE.sub("", raw)

    dst.parent.mkdir(parents=True, exist_ok=True)
    header_tex = (
        "\\usepackage{amsmath,amssymb,amsthm}\n"
        "\\usepackage{booktabs,longtable}\n"
        "\\usepackage{xcolor}\n"
        "\\setlength{\\emergencystretch}{3em}\n"
    )

    with tempfile.TemporaryDirectory() as td:
        tmp_md = Path(td) / "input.md"
        tmp_hdr = Path(td) / "header.tex"
        tmp_md.write_text(cleaned, encoding="utf-8", newline="\n")
        tmp_hdr.write_text(header_tex, encoding="utf-8", newline="\n")

        cmd = [
            "pandoc",
            str(tmp_md),
            "-f",
            "markdown+tex_math_dollars+tex_math_single_backslash+pipe_tables+fenced_code_blocks+task_lists+raw_tex",
            "-o",
            str(dst),
            f"--pdf-engine={chosen}",
            f"-V",
            f"geometry:margin={margin}",
            f"-V",
            f"fontsize={font_size}",
            "-H",
            str(tmp_hdr),
        ]
        # Set Vietnamese-friendly Unicode font when using xelatex/lualatex if available
        if chosen in ("xelatex", "lualatex"):
            cmd.extend(["-V", "colorlinks=true"])

        proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
        if proc.returncode != 0:
            err = (proc.stderr or proc.stdout or "").strip()
            raise SystemExit(f"pandoc failed (exit {proc.returncode}) using {chosen}:\n{err}")

    return dst


def main() -> int:
    ap = argparse.ArgumentParser(description="Convert Markdown with math formulas to PDF via pandoc.")
    ap.add_argument("input", help="Path to source .md file")
    ap.add_argument("-o", "--output", help="Output .pdf path (default: same name with .pdf suffix)")
    ap.add_argument("--engine", choices=("xelatex", "lualatex", "pdflatex"), help="Force PDF engine")
    ap.add_argument("--keep-comments", action="store_true", help="Keep HTML metadata comments in output")
    ap.add_argument("--font-size", default="11pt", help="Document font size (default: 11pt)")
    ap.add_argument("--margin", default="2cm", help="Page margin (default: 2cm)")
    args = ap.parse_args()

    src = Path(args.input).resolve()
    dst = Path(args.output).resolve() if args.output else src.with_suffix(".pdf")
    out = convert_md_to_pdf(
        src,
        dst,
        engine=args.engine,
        keep_comments=args.keep_comments,
        font_size=args.font_size,
        margin=args.margin,
    )
    print(f"Wrote PDF: {out} ({out.stat().st_size:,} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
