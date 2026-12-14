#!/usr/bin/env python3
"""Run a paper's Python verification script and record its pass/fail hash in .harness_state.json.

The script must be able to *fail*: a file with no ``assert`` / ``raise`` / ``exit`` is refused (recorded as a
failed run) unless ``--allow-no-assert`` is given, because a script that always exits 0 proves nothing.
Runs are bounded by ``--timeout`` (seconds, default 600; a timeout is recorded as exit code 124).
Use the project interpreter (``~/.venv/bin/python shared/scripts/run_py_check.py ...``) so the check sees
the same sympy / mpmath / scipy as the rest of the harness.
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

from check_citations import resolve_paper_dir
from paper_state import record_py_check

CAN_FAIL_RE = re.compile(r"\b(?:assert\w*|raise|exit|SystemExit)\b")


def _code_without_comments(src: str) -> str:
    return "\n".join(line for line in src.splitlines() if not line.lstrip().startswith("#"))


def main() -> int:
    ap = argparse.ArgumentParser(description="Run a Python check script and record its hash in .harness_state.json.")
    ap.add_argument("--paper", required=True, help="Paper slug or directory path")
    ap.add_argument("--script", required=True, help="Script path relative to the paper dir (e.g. code/python/verify.py)")
    ap.add_argument("--timeout", type=int, default=600, help="Maximum run time in seconds (default 600)")
    ap.add_argument("--allow-no-assert", action="store_true", help="Run scripts that contain no assert/raise/exit")
    args = ap.parse_args()

    paper_dir = resolve_paper_dir(args.paper)
    script_path = (paper_dir / args.script).resolve()
    if not script_path.exists():
        raise SystemExit(f"Script not found: {script_path}")
    try:
        rel = script_path.relative_to(paper_dir.resolve()).as_posix()
    except ValueError:
        raise SystemExit(f"Script must live inside the paper directory: {script_path}")

    if not args.allow_no_assert and not CAN_FAIL_RE.search(_code_without_comments(script_path.read_text(encoding="utf-8", errors="ignore"))):
        record_py_check(paper_dir, rel, False, 2)
        print(
            f"REFUSED {rel}: no assert/raise/exit found, so the script cannot fail and proves nothing. "
            "Add real assertions (or pass --allow-no-assert if it signals failure another way).",
            file=sys.stderr,
        )
        return 2

    if sys.prefix == sys.base_prefix:
        print("WARNING: not running inside a virtualenv; AGENTS.md requires ~/.venv/bin/python.", file=sys.stderr)

    try:
        proc = subprocess.run([sys.executable, str(script_path)], cwd=str(paper_dir), check=False, timeout=args.timeout)
        code = proc.returncode
    except subprocess.TimeoutExpired:
        code = 124
        print(f"TIMEOUT: {rel} exceeded {args.timeout}s", file=sys.stderr)

    ok = code == 0
    record_py_check(paper_dir, rel, ok, code)
    print(f"Recorded py_check for {paper_dir.name}/{rel}: ok={ok} (exit={code})")
    return code


if __name__ == "__main__":
    raise SystemExit(main())
