#!/usr/bin/env python3
"""Structured JSON findings ledger and deterministic aggregator for adversarial peer review (R6).

Stores structured findings in ``papers/<slug>/docs/referee_findings.json``:
  {
    "id": "A-01",
    "role": "A",
    "claim": "lem:kernel-scaling",
    "severity": "major",       # major | minor | typo
    "location": "manuscript/04_proofs.tex:212",
    "evidence": "...",
    "fix": "...",
    "confidence": "medium",    # low | medium | high
    "status": "open",          # open | fixed | rebutted | deferred
    "note": ""
  }

Usage:
    referee_findings.py --paper <slug> --init            # create ledger (importing M*/m* stubs from referee_report.md)
    referee_findings.py --paper <slug> --add --id A-01 --role A --claim thm:main --severity major \\
        --location "04_proofs.tex:12" --evidence "..." --fix "..." [--confidence medium]
    referee_findings.py --paper <slug> --set-status A-01 fixed [--note "Fixed using DCT"]
    referee_findings.py --paper <slug> --audit           # fail (exit 1) if any major finding is still open
    referee_findings.py --paper <slug> --render          # print deterministic Markdown summary + role×claim matrix
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path

from check_citations import resolve_paper_dir

VALID_SEVERITIES = ("major", "minor", "typo")
VALID_CONFIDENCES = ("low", "medium", "high")
VALID_STATUSES = ("open", "fixed", "rebutted", "deferred")
REPORT_BULLET_RE = re.compile(
    r"^\s*-\s*\*\*(M\d+|m\d+|T\d+)\*\*\s*(?:\(([^)]*)\))?\s*:?\s*(.+)$",
    re.M,
)


def _now() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")


def findings_path(paper_dir: Path) -> Path:
    return paper_dir / "docs" / "referee_findings.json"


def load_findings(paper_dir: Path) -> list[dict]:
    p = findings_path(paper_dir)
    if not p.exists():
        return []
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
    except ValueError as e:
        raise SystemExit(f"Invalid JSON in {p}: {e}")
    return data if isinstance(data, list) else list(data.get("findings") or [])


def save_findings(paper_dir: Path, items: list[dict]) -> Path:
    p = findings_path(paper_dir)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(items, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    return p


def init_from_report(paper_dir: Path) -> list[dict]:
    existing = load_findings(paper_dir)
    if existing:
        return existing
    items: list[dict] = []
    rep = paper_dir / "docs" / "referee_report.md"
    if rep.exists():
        text = rep.read_text(encoding="utf-8", errors="ignore")
        for m in REPORT_BULLET_RE.finditer(text):
            fid, loc, body = m.group(1), (m.group(2) or "").strip(), m.group(3).strip()
            sev = "major" if fid.startswith("M") else ("minor" if fid.startswith("m") else "typo")
            claim_m = re.search(r"\b((?:thm|lem|prop|cor|conj|claim):[A-Za-z0-9_:\-]+)", loc + " " + body)
            items.append({
                "id": fid,
                "role": "imported",
                "claim": claim_m.group(1) if claim_m else "general",
                "severity": sev,
                "location": loc,
                "evidence": body,
                "fix": "",
                "confidence": "medium",
                "status": "open",
                "note": "",
                "created_at": _now(),
            })
    save_findings(paper_dir, items)
    return items


def render_markdown(items: list[dict]) -> str:
    if not items:
        return "No structured findings recorded in `docs/referee_findings.json`.\n"
    counts: dict[tuple[str, str], int] = {}
    for it in items:
        k = (str(it.get("severity", "minor")), str(it.get("status", "open")))
        counts[k] = counts.get(k, 0) + 1
    lines = [
        "### Deterministic Findings Summary",
        "",
        "| ID | Role | Claim | Severity | Confidence | Status | Location | Note |",
        "| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |",
    ]
    for it in items:
        lines.append(
            f"| `{it.get('id', '?')}` | {it.get('role', '?')} | `{it.get('claim', 'general')}` "
            f"| {it.get('severity', '?')} | {it.get('confidence', '?')} | **{it.get('status', 'open')}** "
            f"| {it.get('location', '')} | {it.get('note', '')} |"
        )
    lines.extend(["", "### Totals", ""])
    for sev in VALID_SEVERITIES:
        row = ", ".join(f"{st}={counts.get((sev, st), 0)}" for st in VALID_STATUSES)
        lines.append(f"- **{sev}:** {row}")

    # Role × Claim coverage matrix
    claims = sorted({str(it.get("claim", "general")) for it in items})
    roles = sorted({str(it.get("role", "?")) for it in items})
    lines.extend(["", "### Role × Claim Matrix", ""])
    lines.append("| Claim | " + " | ".join(roles) + " |")
    lines.append("| :--- | " + " | ".join(":---:" for _ in roles) + " |")
    for cl in claims:
        cells = []
        for rl in roles:
            n = sum(1 for it in items if str(it.get("claim", "general")) == cl and str(it.get("role", "?")) == rl)
            cells.append(str(n) if n else "·")
        lines.append(f"| `{cl}` | " + " | ".join(cells) + " |")
    return "\n".join(lines) + "\n"


def open_major_findings(paper_dir: Path) -> list[dict]:
    return [
        it
        for it in load_findings(paper_dir)
        if str(it.get("severity", "")).lower() == "major" and str(it.get("status", "open")).lower() == "open"
    ]


def main() -> int:
    ap = argparse.ArgumentParser(description="Structured referee findings ledger (R6).")
    ap.add_argument("--paper", required=True)
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument("--init", action="store_true")
    mode.add_argument("--add", action="store_true")
    mode.add_argument("--set-status", nargs=2, metavar=("ID", "STATUS"))
    mode.add_argument("--audit", action="store_true")
    mode.add_argument("--render", action="store_true")
    ap.add_argument("--id")
    ap.add_argument("--role", default="A")
    ap.add_argument("--claim", default="general")
    ap.add_argument("--severity", choices=VALID_SEVERITIES, default="minor")
    ap.add_argument("--location", default="")
    ap.add_argument("--evidence", default="")
    ap.add_argument("--fix", default="")
    ap.add_argument("--confidence", choices=VALID_CONFIDENCES, default="medium")
    ap.add_argument("--note", default="")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    paper_dir = resolve_paper_dir(args.paper)
    if args.init:
        items = init_from_report(paper_dir)
        print(f"Initialized {findings_path(paper_dir).relative_to(paper_dir)} ({len(items)} findings)")
        return 0

    if args.add:
        if not args.id:
            raise SystemExit("--id is required for --add")
        items = load_findings(paper_dir)
        if any(str(it.get("id")) == args.id for it in items):
            raise SystemExit(f"Finding id '{args.id}' already exists.")
        entry = {
            "id": args.id,
            "role": args.role,
            "claim": args.claim,
            "severity": args.severity,
            "location": args.location,
            "evidence": args.evidence,
            "fix": args.fix,
            "confidence": args.confidence,
            "status": "open",
            "note": args.note,
            "created_at": _now(),
        }
        items.append(entry)
        save_findings(paper_dir, items)
        print(f"Added finding {args.id} ({args.severity}) to {findings_path(paper_dir).relative_to(paper_dir)}")
        return 0

    if args.set_status:
        fid, new_status = args.set_status
        new_status = new_status.lower()
        if new_status not in VALID_STATUSES:
            raise SystemExit(f"Status must be one of: {', '.join(VALID_STATUSES)}")
        items = load_findings(paper_dir)
        found = False
        for it in items:
            if str(it.get("id")) == fid:
                it["status"] = new_status
                if args.note:
                    it["note"] = args.note
                it["updated_at"] = _now()
                found = True
                break
        if not found:
            raise SystemExit(f"Finding id '{fid}' not found.")
        save_findings(paper_dir, items)
        print(f"Updated {fid} -> {new_status}")
        return 0

    if args.render:
        items = load_findings(paper_dir)
        print(json.dumps(items, indent=2, ensure_ascii=False) if args.json else render_markdown(items))
        return 0

    # --audit
    items = load_findings(paper_dir)
    open_maj = open_major_findings(paper_dir)
    if args.json:
        print(json.dumps({"total": len(items), "open_major": len(open_maj), "open_major_ids": [x["id"] for x in open_maj]}, indent=2))
    else:
        print(f"Findings audit: {len(items)} total, {len(open_maj)} open major")
        for x in open_maj:
            print(f"  - OPEN MAJOR {x['id']} ({x.get('claim', 'general')}): {str(x.get('evidence', ''))[:90]}")
    return 1 if open_maj else 0


if __name__ == "__main__":
    raise SystemExit(main())
