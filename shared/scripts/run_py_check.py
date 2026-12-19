#!/usr/bin/env python3
"""Run a paper's Python verification script and record its pass/fail hash + reproducibility metadata in .harness_state.json.

Upgrades (Q2/Q3):
  * Uses AST analysis instead of regex to verify the script can *fail*: rejects ``assert True``,
    comments/docstrings containing "assert", and uncalled helper functions containing assertions.
  * Warns on broad ``except`` handlers that swallow exceptions without re-raising.
  * Warns on ``iv.mpf(<float literal>)`` (binary float trap; pass strings like ``iv.mpf('4.12')`` or ``Fraction``).
  * Records ``interpreter``, ``in_venv``, installed versions (``sympy``, ``mpmath``, ``scipy``, ``numpy``, ``hypothesis``),
    and ``stdout_tail`` (last 1000 chars) alongside the script hash.
  * Fails closed when run outside a virtualenv unless ``--allow-non-venv`` is explicitly passed.
"""

from __future__ import annotations

import argparse
import ast
import importlib.metadata
import subprocess
import sys
from pathlib import Path

from check_citations import resolve_paper_dir
from paper_state import record_py_check

TRACKED_PACKAGES = ("sympy", "mpmath", "scipy", "numpy", "hypothesis")


def _package_versions() -> dict[str, str]:
    versions: dict[str, str] = {}
    for pkg in TRACKED_PACKAGES:
        try:
            versions[pkg] = importlib.metadata.version(pkg)
        except importlib.metadata.PackageNotFoundError:
            continue
    return versions


def _is_main_guard(node: ast.If) -> bool:
    test = node.test
    if not isinstance(test, ast.Compare) or len(test.ops) != 1 or not isinstance(test.ops[0], ast.Eq):
        return False
    left, right = test.left, test.comparators[0]
    names = []
    for side in (left, right):
        if isinstance(side, ast.Name):
            names.append(side.id)
        elif isinstance(side, ast.Constant) and isinstance(side.value, str):
            names.append(side.value)
    return "__name__" in names and "__main__" in names


def _body_has_real_fail(stmts: list[ast.stmt]) -> bool:
    """Return True if a statement list contains a non-constant assert, raise, or non-zero exit call."""
    for st in stmts:
        for node in ast.walk(st):
            if isinstance(node, ast.Assert) and not isinstance(node.test, ast.Constant):
                return True
            if isinstance(node, ast.Raise):
                return True
            if isinstance(node, ast.Call):
                fn = node.func
                fname = fn.id if isinstance(fn, ast.Name) else (fn.attr if isinstance(fn, ast.Attribute) else "")
                if fname == "exit":
                    if node.args and isinstance(node.args[0], ast.Constant) and node.args[0].value not in (0, None, False):
                        return True
    return False


def analyze_script(src: str) -> tuple[bool, list[str]]:
    """AST check returning (can_fail, warnings)."""
    warnings: list[str] = []
    try:
        tree = ast.parse(src)
    except SyntaxError as e:
        return False, [f"syntax error at line {e.lineno}: {e.msg}"]

    # Index top-level functions and detect which ones are called from executable code
    funcs: dict[str, ast.FunctionDef | ast.AsyncFunctionDef] = {}
    top_stmts: list[ast.stmt] = []
    for st in tree.body:
        if isinstance(st, (ast.FunctionDef, ast.AsyncFunctionDef)):
            funcs[st.name] = st
        elif isinstance(st, ast.If) and _is_main_guard(st):
            top_stmts.extend(st.body)
        else:
            top_stmts.append(st)

    called: set[str] = set()
    for st in top_stmts:
        for node in ast.walk(st):
            if isinstance(node, ast.Call):
                fn = node.func
                if isinstance(fn, ast.Name) and fn.id in funcs:
                    called.add(fn.id)
    # Transitive closure of called functions
    changed = True
    while changed:
        changed = False
        for fname in list(called):
            for node in ast.walk(funcs[fname]):
                if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
                    target = node.func.id
                    if target in funcs and target not in called:
                        called.add(target)
                        changed = True

    can_fail = _body_has_real_fail(top_stmts) or any(_body_has_real_fail(funcs[f].body) for f in called)

    # Lint: broad except swallowing errors & iv.mpf(<float literal>)
    for node in ast.walk(tree):
        if isinstance(node, ast.ExceptHandler):
            is_broad = node.type is None or (
                isinstance(node.type, ast.Name) and node.type.id in ("Exception", "BaseException")
            )
            has_raise = any(isinstance(sub, ast.Raise) for sub in ast.walk(node))
            if is_broad and not has_raise:
                warnings.append(f"line {node.lineno}: broad except handler does not re-raise (may swallow assertion failures)")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr == "mpf":
            owner = node.func.value
            if isinstance(owner, ast.Name) and owner.id == "iv" and node.args:
                arg0 = node.args[0]
                if isinstance(arg0, ast.Constant) and isinstance(arg0.value, float):
                    warnings.append(
                        f"line {node.lineno}: iv.mpf({arg0.value!r}) uses binary float literal; pass string iv.mpf('{arg0.value}') or Fraction"
                    )
    return can_fail, warnings


def main() -> int:
    ap = argparse.ArgumentParser(description="Run a Python check script and record its hash in .harness_state.json.")
    ap.add_argument("--paper", required=True, help="Paper slug or directory path")
    ap.add_argument("--script", required=True, help="Script path relative to the paper dir (e.g. code/python/verify.py)")
    ap.add_argument("--timeout", type=int, default=600, help="Maximum run time in seconds (default 600)")
    ap.add_argument("--allow-no-assert", action="store_true", help="Run scripts that contain no reachable non-constant assert/raise")
    ap.add_argument("--allow-non-venv", action="store_true", help="Allow running outside a virtualenv (recorded as in_venv=false)")
    args = ap.parse_args()

    paper_dir = resolve_paper_dir(args.paper)
    script_path = (paper_dir / args.script).resolve()
    if not script_path.exists():
        raise SystemExit(f"Script not found: {script_path}")
    try:
        rel = script_path.relative_to(paper_dir.resolve()).as_posix()
    except ValueError:
        raise SystemExit(f"Script must live inside the paper directory: {script_path}")

    src = script_path.read_text(encoding="utf-8", errors="ignore")
    can_fail, ast_warnings = analyze_script(src)
    for w in ast_warnings:
        print(f"WARNING ({rel}): {w}", file=sys.stderr)

    if not args.allow_no_assert and not can_fail:
        record_py_check(paper_dir, rel, False, 2, meta={"warnings": ast_warnings, "interpreter": sys.executable})
        print(
            f"REFUSED {rel}: AST check found no reachable non-constant assert/raise/non-zero exit, "
            "so the script cannot fail and proves nothing. Add real assertions (or pass --allow-no-assert).",
            file=sys.stderr,
        )
        return 2

    in_venv = sys.prefix != sys.base_prefix
    if not in_venv and not args.allow_non_venv:
        print(
            "REFUSED: not running inside a virtualenv; use ~/.venv/bin/python (or pass --allow-non-venv).",
            file=sys.stderr,
        )
        return 3

    try:
        proc = subprocess.run(
            [sys.executable, str(script_path)],
            cwd=str(paper_dir),
            capture_output=True,
            text=True,
            check=False,
            timeout=args.timeout,
        )
        code = proc.returncode
        if proc.stdout:
            sys.stdout.write(proc.stdout)
        if proc.stderr:
            sys.stderr.write(proc.stderr)
        combined = (proc.stdout or "") + (("\n" + proc.stderr) if proc.stderr else "")
        stdout_tail = combined[-1000:] if combined else ""
    except subprocess.TimeoutExpired:
        code = 124
        stdout_tail = f"TIMEOUT after {args.timeout}s"
        print(f"TIMEOUT: {rel} exceeded {args.timeout}s", file=sys.stderr)

    ok = code == 0
    meta = {
        "interpreter": sys.executable,
        "in_venv": in_venv,
        "versions": _package_versions(),
        "stdout_tail": stdout_tail,
        "warnings": ast_warnings,
    }
    record_py_check(paper_dir, rel, ok, code, meta=meta)
    print(f"Recorded py_check for {paper_dir.name}/{rel}: ok={ok} (exit={code}, in_venv={in_venv})")
    return code


if __name__ == "__main__":
    raise SystemExit(main())
