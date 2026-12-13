#!/usr/bin/env python3
"""Run a paper's Python verification script and record its pass/fail hash in .harness_state.json."""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

from check_citations import resolve_paper_dir
from paper_state import record_py_check


def main() -> int:
    ap = argparse.ArgumentParser(description="Run a Python check script and record its hash in .harness_state.json.")
    ap.add_argument("--paper", required=True, help="Paper slug or directory path")
    ap.add_argument("--script", required=True, help="Script path relative to the paper dir (e.g. code/python/verify.py)")
    args = ap.parse_args()

    paper_dir = resolve_paper_dir(args.paper)
    script_path = (paper_dir / args.script).resolve()
    if not script_path.exists():
        raise SystemExit(f"Script not found: {script_path}")

    proc = subprocess.run([sys.executable, str(script_path)], cwd=str(paper_dir), check=False)
    ok = proc.returncode == 0
    record_py_check(paper_dir, args.script, ok, proc.returncode)
    print(f"Recorded py_check for {paper_dir.name}/{args.script}: ok={ok} (exit={proc.returncode})")
    return proc.returncode


if __name__ == "__main__":
    raise SystemExit(main())
