#!/usr/bin/env python3
"""Stop hook: block finishing while any active paper has unresolved LaTeX, Lean, claims,
attribution, or bibliography checks.

Per-paper state lives in ``papers/<slug>/.harness_state.json`` (keyed by content hashes), so:
  - edits made through the shell / scripts (bypassing write_file|edit_file) are detected by
    hash mismatch or git dirty status;
  - multiple papers edited in parallel never overwrite each other's state.

Gates checked per active paper (first failing gate wins):
  1. Citation / environment errors (check_citations.py).
  2. Manuscript content hash differs from last clean build_latex.py run.
  3. Lean module content hash differs from last clean lean_audit.py --build run, or last Lean
     audit reported problems (sorry at Tier 3, sorryAx, native_decide, custom axioms...).
  4. Claims ledger fails claims_audit.py.
  5. Theorem-level citations fail attribution_audit.py.
  6. Cited BibTeX entries not verified in cached verify_bib.py output (offline, no network).
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPTS_DIR = REPO_ROOT / "shared" / "scripts"
LAST_CHECK_PATH = REPO_ROOT / ".agents" / ".last_check.json"
PY = "~/.venv/bin/python"

sys.path.insert(0, str(SCRIPTS_DIR))


def block(reason: str) -> int:
    print(json.dumps({"decision": "continue", "reason": reason}))
    return 0


def git_dirty_papers() -> set[Path]:
    """Papers with uncommitted changes in manuscript/, literature/, or docs/."""
    try:
        proc = subprocess.run(
            ["git", "status", "--porcelain", "-uall", "papers"],
            cwd=str(REPO_ROOT),
            capture_output=True,
            text=True,
            timeout=3,
            check=False,
        )
        if proc.returncode != 0:
            return set()
    except Exception:
        return set()
    dirty: set[Path] = set()
    papers_root = (REPO_ROOT / "papers").resolve()
    for line in proc.stdout.splitlines():
        if len(line) < 4:
            continue
        rel = line[3:].strip().strip('"')
        parts = Path(rel).parts
        if len(parts) >= 3 and parts[0] == "papers" and parts[2] in {"manuscript", "literature", "docs"}:
            cand = papers_root / parts[1]
            if cand.is_dir():
                dirty.add(cand)
    return dirty


def check_paper(paper_dir: Path) -> str | None:
    from paper_state import freshness, load_state

    slug = paper_dir.name
    st = load_state(paper_dir)
    fr = freshness(paper_dir)

    # 1. Live citation/environment check (catches shell edits too; fail-closed)
    try:
        from check_citations import audit_paper

        cit = audit_paper(paper_dir)
        cit_errors = cit["bib_errors"] + cit["citation_errors"] + cit["env_errors"]
    except Exception as exc:
        return f"Stop hook error running check_citations for {slug}: {exc}"
    if cit_errors:
        return (
            f"Unresolved LaTeX/BibTeX issues in {slug}: "
            + "; ".join(cit_errors[:5])
            + f". Fix them and run `{PY} shared/scripts/build_latex.py --paper {slug}`."
        )

    # 2. LaTeX freshness (hash-based)
    if not fr["latex_fresh"]:
        return (
            f"Manuscript files in {slug} changed (hash {fr['manuscript_hash']}) without a passing "
            f"build_latex.py run. Run `{PY} shared/scripts/build_latex.py --paper {slug}`."
        )

    # 3. Lean freshness & problems (hash-based)
    if fr["lean_hash"] is not None:
        if fr["lean_problems"]:
            return (
                f"Last Lean audit for {slug} ({fr['lean_module']}) reported problems: "
                + "; ".join(fr["lean_problems"][:5])
                + f". Fix them and run `{PY} shared/scripts/lean_audit.py --paper {slug} --build`."
            )
        if not fr["lean_fresh"]:
            return (
                f"Lean files for {slug} ({fr['lean_module']}, hash {fr['lean_hash']}) changed without a passing "
                f"Lean build + axiom audit. Run `{PY} shared/scripts/lean_audit.py --paper {slug} --build`."
            )

    # 4. Claims ledger (fail-closed)
    try:
        from claims_audit import audit_claims

        res = audit_claims(paper_dir)
    except Exception as exc:
        return f"Stop hook error running claims_audit for {slug}: {exc}"
    if not res.get("ok", True):
        return (
            f"Claims ledger check failed for {slug}: "
            + "; ".join(res["errors"][:5])
            + f". Update docs/proof_map.md or tone down abstract/intro, then run "
            f"`{PY} shared/scripts/claims_audit.py --paper {slug}`."
        )

    # 5. Theorem-level attribution ledger (fail-closed)
    try:
        from attribution_audit import audit_attributions

        att = audit_attributions(paper_dir)
    except Exception as exc:
        return f"Stop hook error running attribution_audit for {slug}: {exc}"
    if not att.get("ok", True):
        return (
            f"Attribution ledger check failed for {slug}: "
            + "; ".join(att["errors"][:5])
            + ". Update docs/lit_matrix.md and run "
            f"`{PY} shared/scripts/attribution_audit.py --paper {slug}`."
        )

    # 6. Offline bibliography verification (fail-closed)
    try:
        from verify_bib import offline_problems

        bib_problems = offline_problems(paper_dir)
    except Exception as exc:
        return f"Stop hook error running verify_bib offline check for {slug}: {exc}"
    if bib_problems:
        return (
            f"Unverified bibliography entries in {slug}: "
            + "; ".join(bib_problems[:6])
            + f". Run `{PY} shared/scripts/verify_bib.py --paper {slug}` (needs network); fix mismatches, "
            "or after a genuine human check record it with `--mark-manual KEY --note '...'`."
        )

    return None


def main() -> int:
    try:
        payload = json.load(sys.stdin)
    except Exception:
        print("{}")
        return 0

    if payload.get("continuationActive"):
        print("{}")
        return 0

    if payload.get("terminationReason") not in {None, "", "NO_TOOL_CALL"}:
        print("{}")
        return 0

    from paper_state import paper_dirs, state_path

    dirty = git_dirty_papers()
    active: set[Path] = set(dirty)
    if LAST_CHECK_PATH.exists():
        try:
            gstate = json.loads(LAST_CHECK_PATH.read_text(encoding="utf-8"))
            pend = gstate.get("pending_paper")
            if pend:
                p_cand = Path(pend).resolve()
                if p_cand.is_dir() and (p_cand / "manuscript" / "main.tex").exists():
                    active.add(p_cand)
        except Exception:
            pass
    # Only gate papers currently being worked on (dirty in git or active pending_paper)
    candidates = [p for p in paper_dirs() if p.resolve() in active]

    for pdir in candidates:
        reason = check_paper(pdir)
        if reason:
            return block(reason)

    # Fallback: Lean edits outside any paper module (e.g. SharedProb)
    if LAST_CHECK_PATH.exists():
        try:
            gstate = json.loads(LAST_CHECK_PATH.read_text(encoding="utf-8"))
        except Exception:
            gstate = {}
        lean_file = gstate.get("last_lean_file")
        if gstate.get("needs_lean_build") and lean_file and Path(lean_file).exists():
            return block(
                f"Lean file {lean_file} was modified without a passing Lean build + axiom audit. "
                f"Run `{PY} shared/scripts/lean_audit.py --module <Module> --build`."
            )

    print("{}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
