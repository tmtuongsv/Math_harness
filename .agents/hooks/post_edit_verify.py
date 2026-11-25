#!/usr/bin/env python3
"""PostToolUse hook: run fast checks after editing .tex/.bib/.lean and record state."""

from __future__ import annotations

import datetime as dt
import json
import sys
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPTS_DIR = REPO_ROOT / "shared" / "scripts"
LAST_CHECK_PATH = REPO_ROOT / ".agents" / ".last_check.json"

sys.path.insert(0, str(SCRIPTS_DIR))


def load_state() -> dict:
    if LAST_CHECK_PATH.exists():
        try:
            return json.loads(LAST_CHECK_PATH.read_text(encoding="utf-8"))
        except Exception:
            return {}
    return {}


def save_state(state: dict) -> None:
    LAST_CHECK_PATH.write_text(json.dumps(state, indent=2), encoding="utf-8", newline="\n")


def find_paper_root(file_path: Path) -> Path | None:
    papers_root = (REPO_ROOT / "papers").resolve()
    try:
        rel = file_path.resolve().relative_to(papers_root)
    except Exception:
        return None
    if not rel.parts:
        return None
    return papers_root / rel.parts[0]


def main() -> int:
    try:
        payload = json.load(sys.stdin)
    except Exception:
        print("{}")
        return 0

    tool_call = payload.get("toolCall") or {}
    args = tool_call.get("args") or {}
    target = str(args.get("Path") or args.get("path") or "")
    if not target:
        print("{}")
        return 0

    target_path = Path(target)
    suffix = target_path.suffix.lower()
    state = load_state()
    state["updated_at"] = dt.datetime.now(dt.timezone.utc).isoformat()
    state["last_edited_file"] = str(target_path)

    if suffix in {".tex", ".bib"}:
        paper_dir = find_paper_root(target_path)
        if paper_dir is not None and paper_dir.exists():
            try:
                from check_citations import audit_paper

                audit = audit_paper(paper_dir)
                state["needs_latex_build"] = True
                state["pending_paper"] = str(paper_dir)
                state["citation_check_ok"] = audit["ok"]
                state["citation_errors"] = (
                    audit["bib_errors"] + audit["citation_errors"] + audit["env_errors"]
                )
            except Exception as exc:
                state["citation_check_ok"] = False
                state["citation_errors"] = [f"Hook audit exception: {exc}"]
            save_state(state)
    elif suffix == ".lean":
        state["needs_lean_build"] = True
        state["last_lean_file"] = str(target_path)
        save_state(state)

    print("{}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
