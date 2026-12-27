#!/usr/bin/env python3
"""Per-paper verification state based on content hashes (not on edit events).

State lives in ``papers/<slug>/.harness_state.json`` (git-ignored). Each successful check
records the content hash it verified:

* ``latex_ok_hash``  – written by ``build_latex.py`` after a clean build;
* ``lean_ok_hash``   – written by ``lean_audit.py --build`` after a clean build + axiom audit.

A paper is *dirty* when the current hash of its sources differs from the last verified hash.
Because the hash is recomputed from disk, edits made through the shell, scripts or other tools
are detected exactly like edits made with the agent's file tools, and several papers can be in
flight at once without overwriting each other's state.

CLI::

    paper_state.py --status                 # all papers: latex / lean / referee freshness
    paper_state.py --paper <slug> --hash    # print manuscript hash
    paper_state.py --paper <slug> --stamp-referee [--models "A=...,B=..."]
                                            # write the current manuscript hash into docs/referee_report.md
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import re
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
PAPERS_DIR = REPO_ROOT / "papers"
STATE_NAME = ".harness_state.json"
DEFAULT_LEAN_ROOT = Path.home() / "lean_workspace"
MANUSCRIPT_SUFFIXES = {".tex", ".bib", ".sty", ".cls", ".bst"}
REFEREE_HASH_RE = re.compile(r"<!--\s*manuscript-hash:\s*([0-9a-f]+)\s*-->")


def now() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")


def _hash_files(files: list[Path], root: Path) -> str:
    h = hashlib.sha256()
    for f in sorted(files):
        h.update(str(f.relative_to(root)).encode())
        h.update(b"\0")
        h.update(f.read_bytes())
        h.update(b"\0")
    return h.hexdigest()[:16]


def manuscript_files(paper_dir: Path) -> list[Path]:
    files = []
    for sub in ("manuscript", "literature"):
        d = paper_dir / sub
        if d.exists():
            files += [p for p in d.rglob("*") if p.is_file() and p.suffix.lower() in MANUSCRIPT_SUFFIXES]
    return files


def manuscript_hash(paper_dir: Path) -> str:
    return _hash_files(manuscript_files(paper_dir), paper_dir)


def lean_module(paper_dir: Path) -> str | None:
    agents_md = paper_dir / "AGENTS.md"
    if not agents_md.exists():
        return None
    m = re.search(r"Papers\.[A-Za-z0-9_]+", agents_md.read_text(encoding="utf-8"))
    return m.group(0) if m else None


def lean_files(module: str, lean_root: Path = DEFAULT_LEAN_ROOT) -> list[Path]:
    parts = module.split(".")
    files = []
    barrel = lean_root.joinpath(*parts[:-1], f"{parts[-1]}.lean")
    if barrel.exists():
        files.append(barrel)
    d = lean_root.joinpath(*parts)
    if d.exists():
        files += sorted(d.rglob("*.lean"))
    # Include SharedProb library files so shared library edits invalidate dependent papers
    shared_barrel = lean_root / "SharedProb.lean"
    if shared_barrel.exists():
        files.append(shared_barrel)
    shared_dir = lean_root / "SharedProb"
    if shared_dir.exists():
        files += sorted(shared_dir.rglob("*.lean"))
    return sorted(set(files))


def lean_hash(paper_dir: Path, lean_root: Path = DEFAULT_LEAN_ROOT) -> str | None:
    module = lean_module(paper_dir)
    if not module:
        return None
    files = lean_files(module, lean_root)
    return _hash_files(files, lean_root) if files else None


def state_path(paper_dir: Path) -> Path:
    return paper_dir / STATE_NAME


def load_state(paper_dir: Path) -> dict:
    p = state_path(paper_dir)
    if p.exists():
        try:
            return json.loads(p.read_text(encoding="utf-8"))
        except Exception:
            return {}
    return {}


def update_state(paper_dir: Path, **fields) -> dict:
    st = load_state(paper_dir)
    st.update(fields)
    st["updated_at"] = now()
    state_path(paper_dir).write_text(json.dumps(st, indent=2) + "\n", encoding="utf-8", newline="\n")
    return st


def record_latex(paper_dir: Path, ok: bool, summary: dict | None = None) -> None:
    fields: dict = {"latex_last_ok": ok, "latex_checked_at": now()}
    if summary is not None:
        fields["latex_summary"] = summary
    if ok:
        fields["latex_ok_hash"] = manuscript_hash(paper_dir)
    update_state(paper_dir, **fields)


def script_hash(script_path: Path) -> str:
    return hashlib.sha256(script_path.read_bytes()).hexdigest()[:16]


def record_py_check(
    paper_dir: Path,
    script_rel: str,
    ok: bool,
    exit_code: int,
    *,
    meta: dict | None = None,
) -> dict:
    p = (paper_dir / script_rel).resolve()
    st = load_state(paper_dir)
    py_checks = dict(st.get("py_checks") or {})
    entry: dict = {
        "ok": ok,
        "exit_code": exit_code,
        "hash": script_hash(p) if p.exists() else None,
        "checked_at": now(),
    }
    if meta:
        entry.update(meta)
    py_checks[script_rel] = entry
    return update_state(paper_dir, py_checks=py_checks)


def record_lean(
    paper_dir: Path,
    ok: bool,
    problems: list[str],
    lean_root: Path = DEFAULT_LEAN_ROOT,
    axioms: dict[str, list[str]] | None = None,
) -> None:
    """Record a Lean audit. ``axioms`` (decl -> axioms from ``#print axioms``) is stored together with the
    Lean hash it was computed for, so ``claims_audit.py`` can re-check ledger claims without rebuilding."""
    fields: dict = {"lean_last_ok": ok, "lean_problems": problems, "lean_checked_at": now()}
    if ok:
        fields["lean_ok_hash"] = lean_hash(paper_dir, lean_root)
    if axioms is not None:
        fields["lean_axioms"] = axioms
        fields["lean_axioms_hash"] = lean_hash(paper_dir, lean_root)
    update_state(paper_dir, **fields)


def lean_modified_since_check(paper_dir: Path, lean_root: Path = DEFAULT_LEAN_ROOT, slack: float = 3.0) -> bool:
    """True if any Lean file of the paper (incl. SharedProb) is newer than the last Lean audit.

    Lean sources live outside the git repo, so ``git status`` cannot see them; mtimes catch edits made
    through the shell or other tools. ``slack`` covers exFAT's 2-second timestamp granularity.
    """
    checked = load_state(paper_dir).get("lean_checked_at")
    module = lean_module(paper_dir)
    if not checked or not module:
        return False
    try:
        t0 = dt.datetime.fromisoformat(checked).timestamp()
    except ValueError:
        return False
    try:
        return any(f.stat().st_mtime > t0 + slack for f in lean_files(module, lean_root))
    except OSError:
        return True


REFEREE_CLAIMS_RE = re.compile(r"<!--\s*referee-claims:\s*(\{.*?\})\s*-->", re.S)


def referee_claims(paper_dir: Path) -> dict[str, str] | None:
    """Per-claim fingerprint snapshot stored by ``--stamp-referee`` (``None`` for legacy reports)."""
    rep = paper_dir / "docs" / "referee_report.md"
    if not rep.exists():
        return None
    m = REFEREE_CLAIMS_RE.search(rep.read_text(encoding="utf-8"))
    if not m:
        return None
    try:
        data = json.loads(m.group(1))
    except ValueError:
        return None
    return {str(k): str(v) for k, v in data.items()} if isinstance(data, dict) else None


def referee_hash(paper_dir: Path) -> str | None:
    rep = paper_dir / "docs" / "referee_report.md"
    if not rep.exists():
        return None
    m = REFEREE_HASH_RE.search(rep.read_text(encoding="utf-8"))
    return m.group(1) if m else None


def paper_dirs() -> list[Path]:
    if not PAPERS_DIR.exists():
        return []
    return sorted(p for p in PAPERS_DIR.iterdir() if p.is_dir() and (p / "manuscript" / "main.tex").exists())


def freshness(paper_dir: Path) -> dict:
    st = load_state(paper_dir)
    mh = manuscript_hash(paper_dir)
    lh = lean_hash(paper_dir)
    rh = referee_hash(paper_dir)
    signoffs_str = "0/0"
    try:
        from claims_audit import audit_claims

        ca = audit_claims(paper_dir, strict=False)
        so = ca.get("signoffs") or {}
        signoffs_str = f"{so.get('valid', 0)}/{so.get('required', 0)}"
    except Exception:
        signoffs_str = "?/?"
    return {
        "paper": paper_dir.name,
        "manuscript_hash": mh,
        "latex_fresh": st.get("latex_ok_hash") == mh,
        "lean_module": lean_module(paper_dir),
        "lean_hash": lh,
        "lean_fresh": lh is None or st.get("lean_ok_hash") == lh,
        "lean_problems": st.get("lean_problems") or [],
        "referee_hash": rh,
        "referee_fresh": rh is not None and rh == mh,
        "referee_claims_changed": _referee_claims_changed(paper_dir, rh, mh),
        "signoffs": signoffs_str,
    }


def _referee_claims_changed(paper_dir: Path, rh: str | None, mh: str) -> int | None:
    """Number of claims whose fingerprint differs from the stamped snapshot (None: legacy or fresh)."""
    if rh is None or rh == mh:
        return None
    snap = referee_claims(paper_dir)
    if snap is None:
        return None
    try:
        from claims_audit import claim_fingerprints

        cur = claim_fingerprints(paper_dir)
    except Exception:
        return None
    return sum(1 for k, v in snap.items() if cur.get(k) != v) + sum(1 for k in cur if k not in snap)


REFEREE_SECTIONS = {
    "Overall Verdict": (r"overall\s+verdict", 6),
    "Editor Assessment": (r"editor\s+assessment", 30),
    "Major Issues": (r"major\s+issues", 8),  # "None found." is a legitimate body
    "Blind Proof Reconstruction": (r"blind\s+proof\s+reconstruction", 30),
}
REFEREE_VERDICTS = ("accept", "minor revision", "major revision", "reject")
PLACEHOLDER_RE = re.compile(r"\b(?:TODO|TBD|FIXME)\b|^\s*\.\.\.\s*$", re.I | re.M)


def referee_report_problems(text: str) -> list[str]:
    """Structural check of docs/referee_report.md against references/referee_rubric.md.

    Each required section must exist as a Markdown heading, have a non-trivial body and no TODO/TBD
    placeholder; the verdict must be one of the four allowed values. It cannot judge the *quality* of the
    review, only that the rubric was actually filled in.
    """
    body_text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    heads = list(re.finditer(r"^#{1,6}\s+(.*)$", body_text, re.M))
    problems: list[str] = []
    for name, (pat, min_chars) in REFEREE_SECTIONS.items():
        idx = next((i for i, m in enumerate(heads) if re.search(pat, m.group(1), re.I)), None)
        if idx is None:
            problems.append(f"missing section heading '{name}'")
            continue
        end = heads[idx + 1].start() if idx + 1 < len(heads) else len(body_text)
        sec = body_text[heads[idx].end():end]
        if PLACEHOLDER_RE.search(sec):
            problems.append(f"section '{name}' still contains a TODO/TBD placeholder")
        if len(re.sub(r"[\s`*_>|\-]", "", sec)) < min_chars:
            problems.append(f"section '{name}' is empty or too short (< {min_chars} characters)")
        if name == "Overall Verdict" and not any(v in sec.lower() for v in REFEREE_VERDICTS):
            problems.append("Overall Verdict must be one of: Accept / Minor Revision / Major Revision / Reject")
    return problems


def _referee_events_path(paper_dir: Path) -> Path:
    return paper_dir / "docs" / "referee_events.jsonl"


def append_referee_event_log(paper_dir: Path, entry: dict) -> dict:
    """Append a hash-chained event line to ``docs/referee_events.jsonl`` (append-only provenance log)."""
    log_path = _referee_events_path(paper_dir)
    log_path.parent.mkdir(parents=True, exist_ok=True)
    prev_hash = "0" * 16
    if log_path.exists():
        lines = [ln.strip() for ln in log_path.read_text(encoding="utf-8", errors="ignore").splitlines() if ln.strip()]
        if lines:
            prev_hash = hashlib.sha256(lines[-1].encode("utf-8")).hexdigest()[:16]
    rec = dict(entry)
    rec["prev"] = prev_hash
    payload = json.dumps(rec, sort_keys=True, ensure_ascii=False)
    with log_path.open("a", encoding="utf-8", newline="\n") as f:
        f.write(payload + "\n")
    return rec


def record_referee_event(
    paper_dir: Path,
    kind: str,
    mh: str,
    models: str | None = None,
    verdict: str | None = None,
    source_files: list[str] | None = None,
    *,
    pack_hash: str | None = None,
    import_hash: str | None = None,
    strip_version: str | None = None,
    role: str | None = None,
    model_families: list[str] | None = None,
    round_num: int | None = None,
    status: str = "ok",
    canary: str = "none",
) -> dict:
    """Append a referee audit-trail event to .harness_state.json and hash-chained docs/referee_events.jsonl."""
    st = load_state(paper_dir)
    hist = list(st.get("referee_history") or [])
    entry: dict = {
        "kind": kind,
        "at": now(),
        "manuscript_hash": mh,
        "import_hash": import_hash or mh,
        "status": status,
        "canary": canary,
    }
    if round_num is not None:
        entry["round"] = round_num
    if pack_hash:
        entry["pack_hash"] = pack_hash
    if strip_version:
        entry["strip_version"] = strip_version
    if role:
        entry["role"] = role
    if models:
        entry["models"] = models
    if model_families:
        entry["families"] = model_families
    if verdict:
        entry["verdict"] = verdict
    if source_files:
        entry["source_files"] = source_files
    hist.append(entry)
    append_referee_event_log(paper_dir, entry)
    return update_state(paper_dir, referee_history=hist[-50:])


def _extract_verdict(text: str) -> str | None:
    m = re.search(
        r"(?:Post-Revision\s+Verdict|Overall\s+Verdict)\s*:?\s*\**\s*(Accept|Minor\s+Revision|Major\s+Revision|Reject)",
        text,
        re.I,
    )
    if m:
        return re.sub(r"\s+", " ", m.group(1).strip())
    # Fallback: search first 300 chars after "# Overall Verdict" heading
    mh = re.search(r"^#{1,6}\s+overall\s+verdict[^\n]*\n(.{1,300})", text, re.I | re.M | re.S)
    if mh:
        mv = re.search(r"\b(Accept|Minor\s+Revision|Major\s+Revision|Reject)\b", mh.group(1), re.I)
        if mv:
            return re.sub(r"\s+", " ", mv.group(1).strip())
    return None


def stamp_referee(paper_dir: Path, models: str | None) -> str:
    rep = paper_dir / "docs" / "referee_report.md"
    if not rep.exists():
        raise SystemExit(f"{rep} does not exist; write the report first.")
    text = rep.read_text(encoding="utf-8")
    problems = referee_report_problems(text)
    if problems:
        raise SystemExit(
            f"{rep} does not satisfy the adversarial-referee rubric; complete the report before stamping:\n  - "
            + "\n  - ".join(problems)
        )
    mh = manuscript_hash(paper_dir)
    line = f"<!-- manuscript-hash: {mh} -->"
    meta = f"<!-- referee-stamped-at: {now()} -->"
    if models:
        meta += f"\n<!-- referee-models: {models} -->"
    try:
        from claims_audit import claim_fingerprints

        fps = claim_fingerprints(paper_dir)
    except Exception:
        fps = {}
    if fps:
        meta += "\n<!-- referee-claims: " + json.dumps(fps, sort_keys=True) + " -->"
    text = REFEREE_HASH_RE.sub("", text)
    text = REFEREE_CLAIMS_RE.sub("", text)
    text = re.sub(r"<!--\s*referee-(?:stamped-at|models):[^>]*-->\n?", "", text)
    text = line + "\n" + meta + "\n" + text.lstrip("\n")
    rep.write_text(text, encoding="utf-8", newline="\n")
    record_referee_event(paper_dir, kind="stamp", mh=mh, models=models, verdict=_extract_verdict(text))
    return mh


def main() -> int:
    ap = argparse.ArgumentParser(description="Per-paper verification state (content hashes).")
    ap.add_argument("--paper")
    ap.add_argument("--status", action="store_true")
    ap.add_argument("--checklist", action="store_true", help="Show 2-tier lifecycle checklist")
    ap.add_argument("--hash", action="store_true")
    ap.add_argument("--stamp-referee", action="store_true")
    ap.add_argument("--record-event", action="store_true", help="Record an internal referee session event to docs/referee_events.jsonl")
    ap.add_argument("--role", help="Event role (e.g. A, B, C, Editor, Blind, LeanBlind)")
    ap.add_argument("--model-id", dest="model_id", help="Exact model ID for --record-event")
    ap.add_argument("--pack-hash", dest="pack_hash", help="Pack hash read by the session (defaults to current manuscript hash)")
    ap.add_argument("--session-id", dest="session_id", help="Optional session identifier for --record-event")
    ap.add_argument("--canary", choices=("none", "hit", "miss"), default="none")
    ap.add_argument("--models", help='e.g. "A=gemini-pro,B=flash,C=inherit,Editor=pro"')
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    if args.checklist:
        from checklist import evaluate_checklist, print_report

        if args.paper:
            from check_citations import resolve_paper_dir

            rep = evaluate_checklist(resolve_paper_dir(args.paper))
            if args.json:
                print(json.dumps(rep, indent=2))
            else:
                print_report(rep)
        else:
            reps = [evaluate_checklist(d) for d in paper_dirs()]
            if args.json:
                print(json.dumps(reps, indent=2))
            else:
                for r in reps:
                    fams = ",".join(r["referee_rigor"]["families"]) or "none"
                    h_str = f"{r['tier2_done']}/{r['tier2_total']}" if r["checklist_exists"] else "uninit"
                    print(
                        f"{r['paper']:34s} T1={r['tier1_done']}/{r['tier1_total']} "
                        f"fams=[{fams}] H={h_str:6s} | NEXT: {r['next_step']}"
                    )
        return 0

    if args.paper:
        from check_citations import resolve_paper_dir

        paper_dir = resolve_paper_dir(args.paper)
        if args.hash:
            print(manuscript_hash(paper_dir))
            return 0
        if args.record_event:
            if not args.role or not args.model_id:
                raise SystemExit("--record-event requires both --role and --model-id")
            if "YOUR_MODEL_NAME" in args.model_id or "<" in args.model_id:
                raise SystemExit("Refusing placeholder --model-id; pass the real model ID.")
            mh = manuscript_hash(paper_dir)
            ph = args.pack_hash or mh
            fams: list[str] = []
            try:
                from checklist import detect_model_families

                fams = detect_model_families(args.model_id)
            except Exception:
                pass
            record_referee_event(
                paper_dir,
                kind="internal_session",
                mh=mh,
                pack_hash=ph,
                import_hash=mh,
                role=args.role,
                models=f"{args.role}={args.model_id}" + (f" (session={args.session_id})" if args.session_id else ""),
                model_families=fams or None,
                status="ok" if ph == mh else "hash_mismatch",
                canary=args.canary,
            )
            print(f"Recorded internal referee event: role={args.role} model={args.model_id} pack_hash={ph} canary={args.canary}")
            return 0
        if args.stamp_referee:
            print(f"Stamped referee report with manuscript hash {stamp_referee(paper_dir, args.models)}")
            return 0
        dirs = [paper_dir]
    else:
        dirs = paper_dirs()

    rows = [freshness(d) for d in dirs]
    if args.json:
        print(json.dumps(rows, indent=2))
    else:
        for r in rows:
            lean = "n/a" if r["lean_hash"] is None else ("fresh" if r["lean_fresh"] else "STALE")
            ref = "none" if r["referee_hash"] is None else ("fresh" if r["referee_fresh"] else "stale")
            if r.get("referee_claims_changed") is not None:
                ref += f"({r['referee_claims_changed']} claims changed)"
            print(
                f"{r['paper']:32s} manuscript={r['manuscript_hash']} latex={'fresh' if r['latex_fresh'] else 'STALE'} "
                f"lean={lean} referee={ref} signoffs={r.get('signoffs', '0/0')}"
                + (f" lean_problems={len(r['lean_problems'])}" if r["lean_problems"] else "")
            )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
