#!/usr/bin/env python3
"""Initialize a new persistent research idea workspace under ideas/ for Step 0 brainstorming."""

from __future__ import annotations

import argparse
import datetime as dt
import re
import shutil
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[2]
TEMPLATE_DIR = REPO_ROOT / "shared" / "templates" / "idea_template"
IDEAS_DIR = REPO_ROOT / "ideas"


def replace_placeholders(root: Path, mapping: dict[str, str]) -> None:
    text_exts = {".md", ".py", ".txt"}
    for path in root.rglob("*"):
        if not path.is_file() or path.suffix not in text_exts:
            continue
        content = path.read_text(encoding="utf-8")
        for key, val in mapping.items():
            content = content.replace(key, val)
        path.write_text(content, encoding="utf-8", newline="\n")


def main() -> int:
    parser = argparse.ArgumentParser(description="Create a new idea brainstorming workspace under ideas/.")
    parser.add_argument("--slug", required=True, help="Lowercase hyphenated slug (e.g., stein-trotter-dependent)")
    parser.add_argument("--title", default="", help="Working title or short description of the idea")
    parser.add_argument("--year", default=str(dt.date.today().year), help="Year prefix for folder")
    args = parser.parse_args()

    slug = args.slug.strip().lower()
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", slug):
        raise SystemExit(f"Invalid slug '{slug}'. Use lowercase letters, digits, and hyphens.")

    idea_folder_name = f"{args.year}-{slug}" if not slug.startswith(f"{args.year}-") else slug
    idea_dir = IDEAS_DIR / idea_folder_name
    if idea_dir.exists():
        raise SystemExit(f"Idea directory already exists: {idea_dir}")

    if not TEMPLATE_DIR.exists():
        raise SystemExit(f"Idea template directory not found: {TEMPLATE_DIR}")

    title = args.title.strip() or f"Untitled Research Idea ({idea_folder_name})"

    IDEAS_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copytree(TEMPLATE_DIR, idea_dir)

    mapping = {
        "{{IDEA_TITLE}}": title,
        "{{IDEA_SLUG}}": idea_folder_name,
        "{{DATE}}": dt.date.today().isoformat(),
    }
    replace_placeholders(idea_dir, mapping)

    print(f"Created idea workspace: {idea_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
