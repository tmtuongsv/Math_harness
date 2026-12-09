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
IDEAS_DIR = REPO_ROOT / "ideas"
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


def resolve_idea_dir(from_idea: str, year: str) -> Path:
    raw = from_idea.strip().strip("/")
    candidates = [
        IDEAS_DIR / raw,
        IDEAS_DIR / f"{year}-{raw}",
    ]
    for cand in candidates:
        if cand.is_dir():
            return cand
    raise SystemExit(f"Idea directory not found for '{from_idea}' under {IDEAS_DIR}")


def extract_title_from_idea(idea_dir: Path) -> str:
    blueprint = idea_dir / "blueprint.md"
    if blueprint.is_file():
        text = blueprint.read_text(encoding="utf-8")
        m = re.search(r"^\s*-\s*\*\*Working English Title:\*\*\s*(.+?)\s*$", text, re.MULTILINE)
        if m and m.group(1).strip() and "{{" not in m.group(1):
            return m.group(1).strip().strip("`")
        m2 = re.search(r"^#\s*Paper Blueprint:\s*(.+?)\s*$", text, re.MULTILINE)
        if m2 and m2.group(1).strip():
            return m2.group(1).strip()
    brief = idea_dir / "brief.md"
    if brief.is_file():
        text = brief.read_text(encoding="utf-8")
        m = re.search(r"^#\s*Research Idea Brief:\s*(.+?)\s*$", text, re.MULTILINE)
        if m and m.group(1).strip():
            return m.group(1).strip()
    return ""


def import_idea_artifacts(idea_dir: Path, paper_dir: Path) -> list[str]:
    imported: list[str] = []
    docs_dir = paper_dir / "docs"
    docs_dir.mkdir(parents=True, exist_ok=True)

    for src_name, dst_name in [
        ("blueprint.md", "idea_blueprint.md"),
        ("brainstorm_log.md", "brainstorm_log.md"),
    ]:
        src = idea_dir / src_name
        if src.is_file():
            shutil.copy2(src, docs_dir / dst_name)
            imported.append(f"docs/{dst_name}")

    exp_src = idea_dir / "experiments"
    if exp_src.is_dir():
        exp_files = [p for p in exp_src.iterdir() if p.is_file() and p.name != ".gitkeep"]
        if exp_files:
            exp_dst = paper_dir / "code" / "python" / "idea_experiments"
            exp_dst.mkdir(parents=True, exist_ok=True)
            for f in exp_files:
                shutil.copy2(f, exp_dst / f.name)
            imported.append(f"code/python/idea_experiments/ ({len(exp_files)} file(s))")

    research_log = docs_dir / "research_log.md"
    if research_log.is_file():
        note = (
            f"\n## {dt.date.today().isoformat()} — Promoted from Step 0 Idea (`ideas/{idea_dir.name}`)\n\n"
            f"- Imported blueprint and brainstorming records from `ideas/{idea_dir.name}/`.\n"
            f"- See `docs/idea_blueprint.md` and `docs/brainstorm_log.md` for candidate theorems, toy checks, and dead ends.\n"
        )
        with research_log.open("a", encoding="utf-8", newline="\n") as fh:
            fh.write(note)

    return imported


def main() -> int:
    parser = argparse.ArgumentParser(description="Create a new paper workspace from template.")
    parser.add_argument("--slug", default="", help="Lowercase hyphenated slug (e.g., concentration-martingales)")
    parser.add_argument("--from-idea", default="", help="Promote an existing idea folder under ideas/ (e.g., 2026-my-idea)")
    parser.add_argument("--title", default="", help="Working paper title")
    parser.add_argument("--journal", default="amsart", choices=["amsart", "article"], help="LaTeX documentclass")
    parser.add_argument("--lean-tier", default="1", choices=["1", "2", "3"], help="Default Lean verification tier")
    parser.add_argument("--year", default=str(dt.date.today().year), help="Year prefix for folder")
    parser.add_argument("--lean-root", default=str(DEFAULT_LEAN_ROOT), help="Path to shared lean_workspace")
    args = parser.parse_args()

    idea_dir: Path | None = None
    if args.from_idea.strip():
        idea_dir = resolve_idea_dir(args.from_idea, args.year)

    slug = args.slug.strip().lower()
    if not slug and idea_dir is not None:
        slug = idea_dir.name.lower()
    if not slug:
        raise SystemExit("Either --slug or --from-idea must be provided.")
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", slug):
        raise SystemExit(f"Invalid slug '{slug}'. Use lowercase letters, digits, and hyphens.")

    paper_folder_name = f"{args.year}-{slug}" if not re.match(r"^\d{4}-", slug) else slug
    paper_dir = PAPERS_DIR / paper_folder_name
    if paper_dir.exists():
        raise SystemExit(f"Paper directory already exists: {paper_dir}")

    if not TEMPLATE_DIR.exists():
        raise SystemExit(f"Template directory not found: {TEMPLATE_DIR}")

    inferred_title = extract_title_from_idea(idea_dir) if idea_dir is not None else ""
    title = args.title.strip() or inferred_title or f"Untitled Paper ({paper_folder_name})"
    slug_no_year = re.sub(r"^\d{4}-", "", paper_folder_name)
    folder_year = paper_folder_name.split("-", 1)[0]
    module_leaf = f"Y{folder_year}{slug_to_camel(slug_no_year)}"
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

    imported: list[str] = []
    if idea_dir is not None:
        imported = import_idea_artifacts(idea_dir, paper_dir)

    lean_root = Path(args.lean_root).expanduser()
    mod_dir = init_lean_module(lean_root, module_leaf, title)

    print(f"Created paper workspace: {paper_dir}")
    print(f"Created Lean module:     {mod_dir} ({lean_module})")
    if imported:
        print(f"Imported from idea:      {idea_dir} -> {', '.join(imported)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
