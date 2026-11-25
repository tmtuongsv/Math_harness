#!/usr/bin/env python3
"""Audit Lean 4 verification status (Tier 1/2/3) in ~/lean_workspace."""

from __future__ import annotations

import argparse
import os
import re
import subprocess
from pathlib import Path

from check_citations import resolve_paper_dir


DEFAULT_LEAN_ROOT = Path.home() / "lean_workspace"


def strip_lean_comments(text: str) -> str:
    out: list[str] = []
    i = 0
    n = len(text)
    block_depth = 0
    in_string = False
    while i < n:
        if in_string:
            if text[i] == "\\" and i + 1 < n:
                i += 2
                continue
            if text[i] == '"':
                in_string = False
            i += 1
            continue
        if block_depth > 0:
            if text[i : i + 2] == "/-":
                block_depth += 1
                i += 2
            elif text[i : i + 2] == "-/":
                block_depth -= 1
                i += 2
            else:
                i += 1
            continue
        if text[i : i + 2] == "--":
            while i < n and text[i] != "\n":
                i += 1
            continue
        if text[i : i + 2] == "/-":
            block_depth += 1
            i += 2
            continue
        if text[i] == '"':
            in_string = True
            out.append(" ")
            i += 1
            continue
        out.append(text[i])
        i += 1
    return "".join(out)


def infer_module_from_paper(paper_dir: Path) -> str | None:
    agents_md = paper_dir / "AGENTS.md"
    if not agents_md.exists():
        return None
    text = agents_md.read_text(encoding="utf-8")
    m = re.search(r"Papers\.[A-Za-z0-9_]+", text)
    return m.group(0) if m else None


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit Lean 4 sorry count and optionally build target module.")
    parser.add_argument("--paper", help="Paper slug or directory path")
    parser.add_argument("--module", help="Lean module name (e.g., Papers.Y2026SmokeTest)")
    parser.add_argument("--lean-root", default=str(DEFAULT_LEAN_ROOT), help="Path to shared lean_workspace")
    parser.add_argument("--build", action="store_true", help="Run `lake build <module>`")
    args = parser.parse_args()

    module = args.module
    if not module and args.paper:
        paper_dir = resolve_paper_dir(args.paper)
        module = infer_module_from_paper(paper_dir)
    if not module:
        raise SystemExit("Provide --module Papers.<Name> or --paper <slug> containing Papers.<Name> in AGENTS.md.")

    lean_root = Path(args.lean_root).expanduser().resolve()
    rel_parts = module.split(".")
    mod_dir = lean_root.joinpath(*rel_parts)
    barrel = lean_root.joinpath(*rel_parts[:-1], f"{rel_parts[-1]}.lean")

    files: list[Path] = []
    if barrel.exists():
        files.append(barrel)
    if mod_dir.exists():
        files.extend(sorted(mod_dir.rglob("*.lean")))
    if not files:
        raise SystemExit(f"No Lean files found for module '{module}' under {lean_root}")

    total_sorry = 0
    print(f"Lean module: {module} (root: {lean_root})")
    for f in files:
        clean = strip_lean_comments(f.read_text(encoding="utf-8"))
        sorries = len(re.findall(r"\bsorry\b", clean))
        axioms_checks = len(re.findall(r"#print\s+axioms\b", clean))
        total_sorry += sorries
        print(f"  - {f.relative_to(lean_root)}: sorry={sorries}, #print axioms={axioms_checks}")

    if args.build:
        env = os.environ.copy()
        elan_bin = str(Path.home() / ".elan" / "bin")
        if elan_bin not in env.get("PATH", ""):
            env["PATH"] = f"{elan_bin}:{env.get('PATH', '')}"
        proc = subprocess.run(["lake", "build", module], cwd=str(lean_root), env=env, check=False)
        if proc.returncode != 0:
            return proc.returncode

    print(f"Total sorry across {module}: {total_sorry}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
