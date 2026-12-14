#!/usr/bin/env python3
"""PostToolUse hook: run fast checks after editing .tex/.bib/.lean and record per-paper state."""

from __future__ import annotations

import datetime as dt
import json
import sys
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPTS_DIR = REPO_ROOT / "shared" / "scripts"
LAST_CHECK_PATH = REPO_ROOT / ".agents" / ".last_check.json"

sys.path.insert(0, str(SCRIPTS_DIR))


def load_global_state() -> dict:
    if LAST_CHECK_PATH.exists():
        try:
            return json.loads(LAST_CHECK_PATH.read_text(encoding="utf-8"))
        except Exception:
            return {}
    return {}


def save_global_state(state: dict) -> None:
    LAST_CHECK_PATH.write_text(json.dumps(state, indent=2), encoding="utf-8", newline="\n")


def register_active(gstate: dict, paper_dir: Path) -> None:
    """Add a paper to the multi-valued active registry that the Stop hook gates on (most recent last)."""
    key = str(paper_dir)
    active = [p for p in (gstate.get("active_papers") or []) if p != key]
    active.append(key)
    gstate["active_papers"] = active
    gstate["pending_paper"] = key  # legacy single-slot field kept for older hooks


def find_paper_root(file_path: Path) -> Path | None:
    papers_root = (REPO_ROOT / "papers").resolve()
    try:
        rel = file_path.resolve().relative_to(papers_root)
    except Exception:
        return None
    if not rel.parts:
        return None
    return papers_root / rel.parts[0]


def find_paper_for_lean(file_path: Path) -> Path | None:
    from paper_state import DEFAULT_LEAN_ROOT, lean_module, paper_dirs

    resolved = file_path.resolve()
    lean_root = DEFAULT_LEAN_ROOT.resolve()
    try:
        rel = resolved.relative_to(lean_root)
    except Exception:
        return None
    if len(rel.parts) < 2 or rel.parts[0] != "Papers":
        return None
    mod_name = f"Papers.{Path(rel.parts[1]).stem}"
    for pdir in paper_dirs():
        if lean_module(pdir) == mod_name:
            return pdir
    return None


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
    now = dt.datetime.now(dt.timezone.utc).isoformat()
    gstate = load_global_state()
    gstate["updated_at"] = now
    gstate["last_edited_file"] = str(target_path)

    if suffix in {".tex", ".bib"}:
        paper_dir = find_paper_root(target_path)
        if paper_dir is not None and paper_dir.exists():
            from paper_state import update_state

            try:
                from check_citations import audit_paper

                audit = audit_paper(paper_dir)
                cit_ok = audit["ok"]
                cit_errors = audit["bib_errors"] + audit["citation_errors"] + audit["env_errors"]
            except Exception as exc:
                cit_ok = False
                cit_errors = [f"Hook audit exception: {exc}"]

            update_state(
                paper_dir,
                last_edited_file=str(target_path),
                citation_check_ok=cit_ok,
                citation_errors=cit_errors,
            )
            register_active(gstate, paper_dir)
            save_global_state(gstate)
    elif suffix == ".lean":
        from paper_state import update_state

        paper_dir = find_paper_for_lean(target_path)
        if paper_dir is not None and paper_dir.exists():
            update_state(paper_dir, last_lean_file=str(target_path))
            register_active(gstate, paper_dir)
        gstate["needs_lean_build"] = True
        gstate["last_lean_file"] = str(target_path)
        save_global_state(gstate)

    print("{}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
