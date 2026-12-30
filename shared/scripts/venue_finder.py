#!/usr/bin/env python3
"""Recommend candidate journals for a paper using its MSC 2020 codes and cited venues (zero fabricated metrics).

Reads:
  * ``papers/<slug>/manuscript/main.tex`` (for ``\\subjclass[2020]{...}``)
  * ``papers/<slug>/literature/references.bib`` (real ``journal = {...}`` entries cited by the paper)
  * ``shared/data/venues_*.json`` (curated seed catalogs with official URLs and access notes)

Writes ``papers/<slug>/docs/venue_options.md`` (or prints to stdout with ``--stdout`` / ``--json``).

Usage:
    ~/.venv/bin/python shared/scripts/venue_finder.py --paper <slug> [--stdout] [--json]
"""

from __future__ import annotations

import argparse
import json
import re
from collections import Counter
from pathlib import Path

from check_citations import resolve_paper_dir
from paper_state import REPO_ROOT

DATA_DIR = REPO_ROOT / "shared" / "data"
SUBJCLASS_RE = re.compile(r"\\subjclass(?:\[[^\]]*\])?\{([^}]+)\}")
MSC_CODE_RE = re.compile(r"\b(\d{2}[A-Z]\d{2})\b")
BIB_ENTRY_RE = re.compile(r"@\w+\s*\{\s*([^,\s]+)(.*?)(?=\n@|\Z)", re.S)
BIB_JOURNAL_RE = re.compile(r"\bjournal\s*=\s*[\{\"]([^}\"]+)[\}\"]", re.I | re.S)


def _norm(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()


def extract_msc(paper_dir: Path) -> list[str]:
    main_tex = paper_dir / "manuscript" / "main.tex"
    if not main_tex.exists():
        return []
    text = main_tex.read_text(encoding="utf-8", errors="ignore")
    codes: list[str] = []
    for m in SUBJCLASS_RE.finditer(text):
        codes.extend(MSC_CODE_RE.findall(m.group(1)))
    return list(dict.fromkeys(codes))


def extract_cited_journals(paper_dir: Path) -> tuple[Counter[str], dict[str, list[str]]]:
    bib = paper_dir / "literature" / "references.bib"
    counts: Counter[str] = Counter()
    keys_by_journal: dict[str, list[str]] = {}
    if not bib.exists():
        return counts, keys_by_journal
    raw = bib.read_text(encoding="utf-8", errors="ignore")
    for m in BIB_ENTRY_RE.finditer(raw):
        key, body = m.group(1).strip(), m.group(2)
        jm = BIB_JOURNAL_RE.search(body)
        if not jm:
            continue
        jname = re.sub(r"\s+", " ", jm.group(1).strip())
        counts[jname] += 1
        keys_by_journal.setdefault(jname, []).append(key)
    return counts, keys_by_journal


def load_catalog_venues() -> list[dict]:
    venues: list[dict] = []
    seen_ids: set[str] = set()
    for path in sorted(DATA_DIR.glob("venues_*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        for v in data.get("venues", []):
            vid = v.get("id")
            if vid and vid in seen_ids:
                continue
            if vid:
                seen_ids.add(vid)
            venues.append(v)
    return venues


def score_venues(paper_dir: Path) -> dict:
    catalog_venues = load_catalog_venues()
    msc_codes = extract_msc(paper_dir)
    msc_prefixes = {c[:2] for c in msc_codes} | {c[:3] for c in msc_codes}
    cited_counts, cited_keys = extract_cited_journals(paper_dir)

    ranked: list[dict] = []
    matched_bib_journals: set[str] = set()
    for v in catalog_venues:
        aliases = [v["name"]] + list(v.get("aliases") or [])
        norm_aliases = {_norm(a) for a in aliases}

        bib_hits: list[str] = []
        bib_count = 0
        for jname, cnt in cited_counts.items():
            nj = _norm(jname)
            if any(na == nj or (len(na) >= 4 and (na in nj or nj in na)) for na in norm_aliases):
                bib_count += cnt
                bib_hits.extend(cited_keys.get(jname, []))
                matched_bib_journals.add(jname)

        v_prefs = set(v.get("msc_prefixes") or [])
        msc_3 = sorted(p for p in msc_prefixes if len(p) == 3 and p in v_prefs)
        msc_2 = sorted(p for p in msc_prefixes if len(p) == 2 and p in v_prefs)
        msc_score = 3 * len(msc_3) + 1 * len(msc_2)
        total = 5 * bib_count + msc_score

        ranked.append({
            "id": v["id"],
            "name": v["name"],
            "tier": v["tier"],
            "score": total,
            "bib_count": bib_count,
            "bib_keys": sorted(set(bib_hits)),
            "msc_matches": msc_3 + msc_2,
            "access": v.get("access", ""),
            "notes": v.get("notes", ""),
            "url": v.get("url", ""),
        })

    ranked.sort(key=lambda x: (-x["score"], -x["bib_count"], x["name"]))
    other_cited = [
        {"journal": j, "count": c, "keys": cited_keys.get(j, [])}
        for j, c in cited_counts.most_common()
        if j not in matched_bib_journals
    ][:10]
    return {
        "paper": paper_dir.name,
        "msc_codes": msc_codes,
        "cited_journal_total": sum(cited_counts.values()),
        "ranked": ranked,
        "other_cited_venues": other_cited,
    }


def render_markdown(res: dict) -> str:
    lines = [
        f"# Candidate Venue Options — `{res['paper']}`",
        "",
        f"- **MSC 2020 codes:** `{', '.join(res['msc_codes']) or 'none detected'}`",
        f"- **Cited journal entries scanned:** {res['cited_journal_total']}",
        "- **Note:** No volatile metrics (IF, SJR, APC, turnaround) are estimated here. Verify current policies, page limits, and AI-disclosure rules on each journal's official page before submitting.",
        "",
    ]
    has_positive = any(v["score"] > 0 for v in res["ranked"])
    for tier, heading in (
        ("reach", "Reach (Top-Tier)"),
        ("target", "Target (Strong Match)"),
        ("safe", "Safe / Short-Note Venues"),
    ):
        items = [
            v for v in res["ranked"]
            if v["tier"] == tier and (v["score"] > 0 or not has_positive)
        ][:5]
        if not items:
            continue
        lines.extend([
            f"## {heading}",
            "",
            "| Venue | Score | Bib hits | MSC match | Access | Official Notes |",
            "| :--- | :---: | :---: | :--- | :--- | :--- |",
        ])
        for v in items:
            keys_str = f"{v['bib_count']} ({', '.join(f'`{k}`' for k in v['bib_keys'][:3])})" if v["bib_count"] else "0"
            msc_str = ", ".join(v["msc_matches"]) or "—"
            lines.append(
                f"| [{v['name']}]({v['url']}) | {v['score']} | {keys_str} | {msc_str} | {v['access']} | {v['notes']} |"
            )
        lines.append("")

    if res["other_cited_venues"]:
        lines.extend([
            "## Other Venues Appearing in `references.bib` (Outside Seed Catalog)",
            "",
            "| Journal | Cited count | Keys |",
            "| :--- | :---: | :--- |",
        ])
        for o in res["other_cited_venues"]:
            kstr = ", ".join(f"`{k}`" for k in o["keys"][:4])
            lines.append(f"| {o['journal']} | {o['count']} | {kstr} |")
        lines.append("")

    lines.extend([
        "## Human Verification Checklist (Before Ticking `H2`)",
        "",
        "- [ ] Confirm current scope and page limit on the journal website.",
        "- [ ] Check current OA / APC policy and copyright / arXiv policy.",
        "- [ ] Verify the journal's AI-assistance disclosure rule matches `main.tex`.",
        "- [ ] Record the chosen venue in `docs/checklist.md` (`H2`).",
    ])
    return "\n".join(lines) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description="Suggest candidate mathematics journals from MSC + references.bib.")
    ap.add_argument("--paper", required=True)
    ap.add_argument("--stdout", action="store_true", help="Print Markdown to stdout instead of writing docs/venue_options.md")
    ap.add_argument("--json", action="store_true", help="Print JSON to stdout")
    args = ap.parse_args()

    paper_dir = resolve_paper_dir(args.paper)
    res = score_venues(paper_dir)
    if args.json:
        print(json.dumps(res, indent=2, ensure_ascii=False))
        return 0
    md = render_markdown(res)
    if args.stdout:
        print(md)
        return 0
    out_path = paper_dir / "docs" / "venue_options.md"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(md, encoding="utf-8", newline="\n")
    print(f"Wrote {out_path.relative_to(paper_dir)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
