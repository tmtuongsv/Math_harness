#!/usr/bin/env python3
"""Bootstrap a new paper workspace under papers/ and a matching Lean module in ~/lean_workspace."""

from __future__ import annotations

import argparse
import datetime as dt
import re
import shutil
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[2]
TEMPLATE_DIR = REPO_ROOT / "shared" / "templates" / "paper_template"
PAPERS_DIR = REPO_ROOT / "papers"
DEFAULT_LEAN_ROOT = Path.home() / "lean_workspace"


def slug_to_camel(slug: str) -> str:
    parts = [p for p in re.split(r"[^a-zA-Z0-9]+", slug) if p]
    return "".join(p[:1].upper() + p[1:] for p in parts)


def replace_placeholders(root: Path, mapping: dict[str, str]) -> None:
    text_exts = {".md", ".tex", ".bib", ".py", ".R", ".r", ".txt"}
    for path in root.rglob("*"):
        if not path.is_file():
            continue
        if path.suffix not in text_exts and path.name != "AGENTS.md":
            continue
        content = path.read_text(encoding="utf-8")
        for key, val in mapping.items():
            content = content.replace(key, val)
        path.write_text(content, encoding="utf-8", newline="\n")


def init_lean_module(lean_root: Path, module_leaf: str, title: str) -> Path:
    papers_lean_dir = lean_root / "Papers"
    mod_dir = papers_lean_dir / module_leaf
    mod_dir.mkdir(parents=True, exist_ok=True)

    barrel = papers_lean_dir / f"{module_leaf}.lean"
    barrel.write_text(
        f"import Papers.{module_leaf}.Definitions\n"
        f"import Papers.{module_leaf}.Statements\n"
        f"import Papers.{module_leaf}.CoreLemmas\n",
        encoding="utf-8",
        newline="\n",
    )

    defs_file = mod_dir / "Definitions.lean"
    if not defs_file.exists():
        defs_file.write_text(
            f"import Mathlib.Probability.Independence.Basic\n"
            f"import Mathlib.MeasureTheory.Integral.Bochner.Basic\n\n"
            f"/-!\n# Definitions for: {title}\n-/\n\n"
            f"namespace Papers.{module_leaf}\n\n"
            f"end Papers.{module_leaf}\n",
            encoding="utf-8",
            newline="\n",
        )

    stmt_file = mod_dir / "Statements.lean"
    if not stmt_file.exists():
        stmt_file.write_text(
            f"import Papers.{module_leaf}.Definitions\n\n"
            f"/-!\n# Tier 1 Statements for: {title}\n"
            f"Place definitions and main theorem signatures here.\n-/\n\n"
            f"namespace Papers.{module_leaf}\n\n"
            f"end Papers.{module_leaf}\n",
            encoding="utf-8",
            newline="\n",
        )

    lemmas_file = mod_dir / "CoreLemmas.lean"
    if not lemmas_file.exists():
        lemmas_file.write_text(
            f"import Papers.{module_leaf}.Statements\n\n"
            f"/-!\n# Tier 2/3 Core Lemmas for: {title}\n"
            f"Prove core lemmas without `sorry` and verify with `#print axioms`.\n-/\n\n"
            f"namespace Papers.{module_leaf}\n\n"
            f"end Papers.{module_leaf}\n",
            encoding="utf-8",
            newline="\n",
        )
    return mod_dir


def main() -> int:
    parser = argparse.ArgumentParser(description="Create a new paper workspace from template.")
    parser.add_argument("--slug", required=True, help="Lowercase hyphenated slug (e.g., concentration-martingales)")
    parser.add_argument("--title", default="", help="Working paper title")
    parser.add_argument("--journal", default="amsart", choices=["amsart", "article"], help="LaTeX documentclass")
    parser.add_argument("--lean-tier", default="1", choices=["1", "2", "3"], help="Default Lean verification tier")
    parser.add_argument("--year", default=str(dt.date.today().year), help="Year prefix for folder")
    parser.add_argument("--lean-root", default=str(DEFAULT_LEAN_ROOT), help="Path to shared lean_workspace")
    args = parser.parse_args()

    slug = args.slug.strip().lower()
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", slug):
        raise SystemExit(f"Invalid slug '{slug}'. Use lowercase letters, digits, and hyphens.")

    paper_folder_name = f"{args.year}-{slug}" if not slug.startswith(f"{args.year}-") else slug
    paper_dir = PAPERS_DIR / paper_folder_name
    if paper_dir.exists():
        raise SystemExit(f"Paper directory already exists: {paper_dir}")

    if not TEMPLATE_DIR.exists():
        raise SystemExit(f"Template directory not found: {TEMPLATE_DIR}")

    title = args.title.strip() or f"Untitled Paper ({paper_folder_name})"
    module_leaf = f"Y{args.year}{slug_to_camel(slug)}"
    lean_module = f"Papers.{module_leaf}"

    PAPERS_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copytree(TEMPLATE_DIR, paper_dir)

    mapping = {
        "{{PAPER_TITLE}}": title,
        "{{PAPER_SLUG}}": paper_folder_name,
        "{{DOCUMENTCLASS}}": args.journal,
        "{{LEAN_TIER}}": args.lean_tier,
        "{{LEAN_MODULE}}": lean_module,
        "{{LEAN_MODULE_PATH}}": f"~/lean_workspace/Papers/{module_leaf}",
        "{{DATE}}": dt.date.today().isoformat(),
    }
    replace_placeholders(paper_dir, mapping)

    lean_root = Path(args.lean_root).expanduser()
    mod_dir = init_lean_module(lean_root, module_leaf, title)

    print(f"Created paper workspace: {paper_dir}")
    print(f"Created Lean module:     {mod_dir} ({lean_module})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
