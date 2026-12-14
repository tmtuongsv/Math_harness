#!/usr/bin/env python3
"""Verify that every BibTeX entry of a paper refers to a real, correctly described work.

For each entry the script resolves, in order:
  1. ``doi`` (Crossref, then DataCite; ``10.48550/arXiv.*`` DOIs go to arXiv),
  2. ``eprint`` / arXiv id (arXiv API),
  3. otherwise a bibliographic search on zbMATH Open, then Crossref.

It compares title (fuzzy), author surnames and year, and records the verdict per entry in
``literature/bib_verification.json`` together with a hash of the entry, so unchanged entries are
not re-queried (use ``--refresh`` to force).

Statuses:
  verified         identifier resolves and metadata matches
  verified-search  no identifier in the .bib, but a search hit matches (add the suggested DOI / Zbl id)
  weak             a plausible hit exists but title/author/year do not match well -> human review
  mismatch         the identifier resolves to a DIFFERENT work (wrong/fabricated DOI or eprint)
  not-found        nothing matching was found
  error            network/API failure (re-run later)
  manual-verified  a human checked the entry (``--mark-manual KEY --note "..."``); kept until the entry changes

Exit code 1 if any *cited* entry is not verified / verified-search / manual-verified.
Network access is required except with ``--offline`` (report from the cache only).
"""

from __future__ import annotations

import argparse
import datetime as dt
import difflib
import hashlib
import json
import os
import re
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

from check_citations import audit_paper, resolve_paper_dir


CACHE_NAME = "bib_verification.json"
GOOD = {"verified", "verified-search", "manual-verified"}
MAILTO = os.environ.get("CROSSREF_MAILTO", "")
UA = "MathHarness-verify_bib/1.0" + (f" (mailto:{MAILTO})" if MAILTO else "")
TIMEOUT = 25
SLEEP = 0.3

# ---------------------------------------------------------------- BibTeX parsing


def _read_braced(text: str, i: int) -> tuple[str, int]:
    """text[i] is '{' -> return (content, index after matching '}')."""
    depth = 0
    start = i
    while i < len(text):
        c = text[i]
        if c == "\\":
            i += 2
            continue
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                return text[start + 1 : i], i + 1
        i += 1
    return text[start + 1 :], len(text)


def parse_bib_entries(text: str) -> dict[str, dict[str, str]]:
    entries: dict[str, dict[str, str]] = {}
    for m in re.finditer(r"@([A-Za-z]+)\s*\{", text):
        etype = m.group(1).lower()
        if etype in {"comment", "preamble", "string"}:
            continue
        body, _ = _read_braced(text, m.end() - 1)
        key, _, rest = body.partition(",")
        key = key.strip()
        fields: dict[str, str] = {"_type": etype, "_raw": "@" + etype + "{" + body + "}"}
        j = 0
        while j < len(rest):
            fm = re.compile(r"\s*([A-Za-z][A-Za-z0-9_\-]*)\s*=\s*").match(rest, j)
            if not fm:
                j += 1
                continue
            name = fm.group(1).lower()
            j = fm.end()
            if j < len(rest) and rest[j] == "{":
                val, j = _read_braced(rest, j)
            elif j < len(rest) and rest[j] == '"':
                end = rest.find('"', j + 1)
                val, j = rest[j + 1 : end], end + 1
            else:
                vm = re.compile(r"[^,\n]*").match(rest, j)
                val, j = vm.group(0).strip(), vm.end()
            fields[name] = val.strip()
        if key:
            entries[key] = fields
    return entries


# ---------------------------------------------------------------- normalisation

_TEX_ACCENT = re.compile(r"\\[\'\"`^~=.uvHckrbdt]\s*\{?([A-Za-z])\}?")


def detex(s: str) -> str:
    s = _TEX_ACCENT.sub(r"\1", s)
    s = re.sub(r"\$[^$]*\$", " ", s)
    s = re.sub(r"\\[A-Za-z]+\s*", " ", s)
    s = s.replace("{", "").replace("}", "").replace("~", " ").replace("--", "-")
    return s


def norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", detex(s))
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r"[^a-z0-9]+", " ", s.lower())
    return re.sub(r"\s+", " ", s).strip()


def title_sim(a: str, b: str) -> float:
    na, nb = norm(a), norm(b)
    if not na or not nb:
        return 0.0
    if na == nb:
        return 1.0
    r = difflib.SequenceMatcher(None, na, nb).ratio()
    # tolerate subtitle present on only one side
    short, long_ = sorted((na, nb), key=len)
    if len(short) >= 20 and long_.startswith(short):
        r = max(r, 0.95)
    return r


def bib_surnames(author_field: str) -> list[str]:
    out = []
    for name in re.split(r"\s+and\s+", detex(author_field)):
        name = name.strip()
        if not name or norm(name) in {"others", "et al", "etal"}:
            continue  # BibTeX "and others" is a truncation marker, not a surname
        if "," in name:
            last = name.split(",")[0]
        else:
            last = name.split()[-1]
        n = norm(last)
        if n:
            out.append(n)
    return out


def authors_match(bib_last: list[str], remote_names: list[str]) -> bool:
    if not bib_last:
        return True
    if not remote_names:
        return False
    tokens = set()
    for n in remote_names:
        tokens.update(norm(n).split())
    # transliteration noise (Rotar / Rotar'), first author must appear somewhere
    check_authors = bib_last[:2]
    return all(
        any(t == s or (len(s) > 4 and difflib.SequenceMatcher(None, t, s).ratio() > 0.85) for t in tokens)
        for s in check_authors
    )


CMP_VERSION = 2  # 2: volume / first-page comparison against Crossref


def _hash_fields(fields: dict[str, str], keys: tuple[str, ...]) -> str:
    keep = {k: fields.get(k, "") for k in keys}
    return hashlib.sha256(json.dumps(keep, sort_keys=True).encode()).hexdigest()[:16]


def entry_hash(fields: dict[str, str]) -> str:
    return _hash_fields(fields, ("author", "editor", "title", "year", "doi", "eprint", "journal", "booktitle", "volume", "pages"))


def legacy_entry_hash(fields: dict[str, str]) -> str:
    """Hash formula before volume/pages were covered; still accepted so existing caches stay valid offline."""
    return _hash_fields(fields, ("author", "editor", "title", "year", "doi", "eprint", "journal", "booktitle"))


def hash_ok(rec: dict, fields: dict[str, str]) -> bool:
    return rec.get("hash") in (entry_hash(fields), legacy_entry_hash(fields))


def _first_int(s: str | None) -> int | None:
    m = re.search(r"\d+", s or "")
    return int(m.group()) if m else None


# ---------------------------------------------------------------- HTTP helpers


def get(url: str, accept: str = "application/json") -> bytes | None:
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": accept})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
                time.sleep(SLEEP)
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            if e.code in (429, 500, 502, 503) and attempt < 2:
                time.sleep(2 * (attempt + 1))
                continue
            raise
        except urllib.error.URLError:
            if attempt < 2:
                time.sleep(2)
                continue
            raise
    return None


def _year_from_parts(obj: dict | None) -> int | None:
    try:
        return int(obj["date-parts"][0][0])
    except Exception:
        return None


def crossref_doi(doi: str) -> dict | None:
    raw = get("https://api.crossref.org/works/" + urllib.parse.quote(doi))
    if raw is None:
        return None
    return _crossref_item(json.loads(raw)["message"])


def _crossref_item(m: dict) -> dict:
    years = [y for y in (_year_from_parts(m.get(k)) for k in ("published-print", "published-online", "issued", "created")) if y]
    title = " ".join(m.get("title") or [])
    sub = " ".join(m.get("subtitle") or [])
    return {
        "source": "crossref",
        "title": title + (": " + sub if sub else ""),
        "authors": [f"{a.get('given', '')} {a.get('family', a.get('name', ''))}".strip() for a in m.get("author", []) or m.get("editor", [])],
        "years": sorted(set(years)),
        "venue": " ".join(m.get("container-title") or []),
        "volume": m.get("volume"),
        "pages": m.get("page"),
        "ids": {"doi": m.get("DOI")},
    }


def datacite_doi(doi: str) -> dict | None:
    raw = get("https://api.datacite.org/dois/" + urllib.parse.quote(doi))
    if raw is None:
        return None
    a = json.loads(raw)["data"]["attributes"]
    return {
        "source": "datacite",
        "title": " ".join(t.get("title", "") for t in a.get("titles", [])[:1]),
        "authors": [c.get("name", "") for c in a.get("creators", [])],
        "years": [int(a["publicationYear"])] if a.get("publicationYear") else [],
        "venue": a.get("publisher", ""),
        "ids": {"doi": doi},
    }


def arxiv_id(aid: str) -> dict | None:
    raw = get("https://export.arxiv.org/api/query?id_list=" + urllib.parse.quote(aid), accept="application/atom+xml")
    if raw is None:
        return None
    ns = {"a": "http://www.w3.org/2005/Atom", "arxiv": "http://arxiv.org/schemas/atom"}
    root = ET.fromstring(raw)
    e = root.find("a:entry", ns)
    if e is None or e.find("a:title", ns) is None:
        return None
    title = re.sub(r"\s+", " ", e.findtext("a:title", "", ns)).strip()
    if title.lower() == "error":
        return None
    published = e.findtext("a:published", "", ns)
    jref = e.findtext("arxiv:journal_ref", "", ns)
    jdoi = e.findtext("arxiv:doi", "", ns)
    return {
        "source": "arxiv",
        "title": title,
        "authors": [x.findtext("a:name", "", ns) for x in e.findall("a:author", ns)],
        "years": [int(published[:4])] if published else [],
        "venue": jref or "arXiv",
        "ids": {"arxiv": aid, **({"journal_doi": jdoi} if jdoi else {})},
    }


def zbmath_search(title: str, surname: str | None, year: str | None) -> list[dict]:
    words = [w for w in norm(title).split() if len(w) > 3][:6]
    if not words:
        return []
    q = "ti:" + " ".join(words)
    if surname:
        q += f" au:{surname}"
    raw = get("https://api.zbmath.org/v1/document/_search?" + urllib.parse.urlencode({"search_string": q, "results_per_page": 5}))
    if raw is None:
        return []
    out = []
    for r in json.loads(raw).get("result", []) or []:
        t = r.get("title") or {}
        title_r = t.get("title") or ""
        ids = {"zbl": r.get("identifier")}
        for ln in r.get("links") or []:
            if ln.get("type") == "doi":
                ids["doi"] = ln.get("identifier")
        years = []
        try:
            years.append(int(r.get("year")))
        except Exception:
            pass
        src = r.get("source") or {}
        m = re.search(r"\((\d{4})\)", src.get("source", "") or "")
        if m:
            years.append(int(m.group(1)))
        orig = t.get("original")
        out.append(
            {
                "source": "zbmath",
                "title": title_r,
                "alt_titles": [orig] if orig else [],
                "authors": [a.get("name", "") for a in (r.get("contributors") or {}).get("authors", [])],
                "years": sorted(set(years)),
                "venue": src.get("source", ""),
                "ids": ids,
            }
        )
    return out


def crossref_search(title: str, surname: str | None) -> list[dict]:
    q = detex(title) + (" " + surname if surname else "")
    raw = get("https://api.crossref.org/works?" + urllib.parse.urlencode({"query.bibliographic": q, "rows": 5}))
    if raw is None:
        return []
    return [_crossref_item(it) for it in json.loads(raw)["message"].get("items", [])]


# ---------------------------------------------------------------- comparison


def compare(fields: dict[str, str], remote: dict) -> dict:
    sims = [title_sim(fields.get("title", ""), remote.get("title", ""))]
    sims += [title_sim(fields.get("title", ""), t) for t in remote.get("alt_titles", [])]
    sim = max(sims)
    a_ok = authors_match(bib_surnames(fields.get("author") or fields.get("editor") or ""), remote.get("authors", []))
    try:
        y = int(re.sub(r"\D", "", fields.get("year", ""))[:4])
    except ValueError:
        y = None
    years = remote.get("years") or []
    dy = min((abs(y - ry) for ry in years), default=None) if y else None
    loc: list[str] = []
    vb, vr = _first_int(fields.get("volume")), _first_int(remote.get("volume"))
    pb, pr = _first_int(fields.get("pages")), _first_int(remote.get("pages"))
    if vb and vr and vb != vr:
        loc.append(f"volume {vb} in .bib vs {vr} at {remote.get('source', 'remote')}")
    if pb and pr and pb != pr:
        loc.append(f"first page {pb} in .bib vs {pr} at {remote.get('source', 'remote')}")
    return {"title_sim": round(sim, 3), "author_ok": a_ok, "year_delta": dy, "loc_diff": loc}


def classify(cmp: dict, etype: str, by_identifier: bool) -> tuple[str, list[str]]:
    notes = []
    sim, a_ok, dy = cmp["title_sim"], cmp["author_ok"], cmp["year_delta"]
    year_tol = 15 if etype in {"book", "incollection", "inbook"} else 1
    year_ok = dy is None or dy <= year_tol
    if dy and dy <= year_tol:
        notes.append(f"year differs by {dy} (online/print, translation, or edition)")
    loc = cmp.get("loc_diff") or []
    if sim >= 0.9 and a_ok and year_ok and not loc:
        return ("verified" if by_identifier else "verified-search"), notes
    if by_identifier and (sim < 0.6 or not a_ok):
        return "mismatch", notes + [f"identifier resolves to a different work (title_sim={sim}, author_ok={a_ok})"]
    if sim >= 0.6 and a_ok:
        if loc and sim >= 0.9 and year_ok:
            return "weak", notes + [
                "title/author/year match but " + "; ".join(loc)
                + " (theorem locators depend on pages/volume): fix the .bib or record a human check with --mark-manual"
            ]
        return "weak", notes + [f"partial match (title_sim={sim}, year_delta={dy}); check translation/edition/title"]
    return ("mismatch" if by_identifier else "not-found"), notes + [f"best hit title_sim={sim}, author_ok={a_ok}, year_delta={dy}"]


def arxiv_id_of(fields: dict[str, str]) -> str | None:
    if fields.get("eprint"):
        return fields["eprint"].strip()
    m = re.search(r"arXiv[:\s]*([0-9]{4}\.[0-9]{4,5}|[a-z\-]+/[0-9]{7})", fields.get("howpublished", "") + " " + fields.get("note", "") + " " + fields.get("journal", ""), re.I)
    if m:
        return m.group(1)
    d = fields.get("doi", "")
    m = re.match(r"10\.48550/arXiv\.(.+)", d, re.I)
    return m.group(1) if m else None


def verify_entry(fields: dict[str, str]) -> dict:
    etype = fields.get("_type", "")
    surname = (bib_surnames(fields.get("author") or fields.get("editor") or "") or [None])[0]
    tried: list[str] = []
    try:
        doi = fields.get("doi", "").strip()
        aid = arxiv_id_of(fields)
        remote = None
        if doi and not doi.lower().startswith("10.48550/arxiv"):
            tried.append("crossref-doi")
            remote = crossref_doi(doi)
            if remote is None:
                tried.append("datacite-doi")
                remote = datacite_doi(doi)
            if remote is None:
                return {"status": "mismatch", "method": "doi", "notes": [f"DOI {doi} does not resolve on Crossref or DataCite"], "tried": tried}
        elif aid:
            tried.append("arxiv")
            try:
                remote = arxiv_id(aid)
            except Exception as exc:  # arXiv export API is often slow / rate limited
                tried.append(f"arxiv-failed({type(exc).__name__})")
                remote = None
            if remote is None:
                tried.append("datacite-arxiv-doi")
                remote = datacite_doi(f"10.48550/arXiv.{aid}")
            if remote is None:
                return {"status": "mismatch", "method": "arxiv", "notes": [f"arXiv id {aid} does not exist (arXiv API and DataCite)"], "tried": tried}
        if remote is not None:
            cmp = compare(fields, remote)
            status, notes = classify(cmp, etype, by_identifier=True)
            return {"status": status, "method": remote["source"], "remote": remote, **cmp, "notes": notes, "tried": tried}

        # no identifier: search
        cands: list[dict] = []
        tried.append("zbmath-search")
        cands += zbmath_search(fields.get("title", ""), surname, fields.get("year"))
        best = max(((compare(fields, c), c) for c in cands), key=lambda t: (t[0]["author_ok"], t[0]["title_sim"]), default=None)
        if best is None or best[0]["title_sim"] < 0.9 or not best[0]["author_ok"]:
            tried.append("crossref-search")
            cands2 = crossref_search(fields.get("title", ""), surname)
            best2 = max(((compare(fields, c), c) for c in cands2), key=lambda t: (t[0]["author_ok"], t[0]["title_sim"]), default=None)
            if best2 and (best is None or (best2[0]["author_ok"], best2[0]["title_sim"]) > (best[0]["author_ok"], best[0]["title_sim"])):
                best = best2
        if best is None:
            return {"status": "not-found", "method": "search", "notes": ["no search results"], "tried": tried}
        cmp, remote = best
        status, notes = classify(cmp, etype, by_identifier=False)
        if status == "verified-search":
            sugg = {k: v for k, v in remote["ids"].items() if v}
            if sugg:
                notes.append("consider adding to .bib: " + ", ".join(f"{k}={v}" for k, v in sugg.items()))
        return {"status": status, "method": remote["source"] + "-search", "remote": remote, **cmp, "notes": notes, "tried": tried}
    except Exception as exc:  # network or parsing failure
        return {"status": "error", "method": "-", "notes": [f"{type(exc).__name__}: {exc}"], "tried": tried}


# ---------------------------------------------------------------- cache & offline audit


def load_cache(paper_dir: Path) -> dict:
    p = paper_dir / "literature" / CACHE_NAME
    if p.exists():
        try:
            return json.loads(p.read_text(encoding="utf-8"))
        except Exception:
            return {}
    return {}


def save_cache(paper_dir: Path, cache: dict) -> None:
    p = paper_dir / "literature" / CACHE_NAME
    p.write_text(json.dumps(dict(sorted(cache.items())), indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")


def offline_problems(paper_dir: Path) -> list[str]:
    """Problems for *cited* keys using only the cache (used by the Stop hook)."""
    bib = paper_dir / "literature" / "references.bib"
    if not bib.exists():
        return []
    entries = parse_bib_entries(bib.read_text(encoding="utf-8"))
    cited = audit_paper(paper_dir)["cited_keys"]
    cache = load_cache(paper_dir)
    problems = []
    for k in cited:
        if k not in entries:
            continue  # check_citations reports this
        rec = cache.get(k)
        if rec is None:
            problems.append(f"`{k}` never verified")
        elif not hash_ok(rec, entries[k]):
            problems.append(f"`{k}` changed since last verification")
        elif rec.get("status") not in GOOD:
            problems.append(f"`{k}` status {rec.get('status')}")
    return problems


# ---------------------------------------------------------------- CLI


def main() -> int:
    ap = argparse.ArgumentParser(description="Verify BibTeX entries against Crossref / arXiv / zbMATH Open.")
    ap.add_argument("--paper", required=True)
    ap.add_argument("--keys", help="Comma-separated subset of keys")
    ap.add_argument("--refresh", action="store_true", help="Re-query even unchanged, already-verified entries")
    ap.add_argument("--offline", action="store_true", help="Only report from the cache")
    ap.add_argument("--mark-manual", metavar="KEY", help="Record that a human verified KEY (requires --note)")
    ap.add_argument("--note", help="Justification for --mark-manual (e.g. 'checked scan of Mat. Zametki 18(1), p.129')")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    paper_dir = resolve_paper_dir(args.paper)
    bib = paper_dir / "literature" / "references.bib"
    entries = parse_bib_entries(bib.read_text(encoding="utf-8"))
    cache = load_cache(paper_dir)
    now = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")

    if args.mark_manual:
        k = args.mark_manual
        if k not in entries:
            raise SystemExit(f"Unknown key {k}")
        if not args.note:
            raise SystemExit("--mark-manual requires --note explaining how the entry was checked")
        rec = cache.get(k, {})
        rec.update({"hash": entry_hash(entries[k]), "status": "manual-verified", "manual_note": args.note, "checked_at": now})
        cache[k] = rec
        save_cache(paper_dir, cache)
        print(f"{k}: manual-verified")
        return 0

    keys = [k.strip() for k in args.keys.split(",")] if args.keys else list(entries)
    if not args.offline:
        for k in keys:
            f = entries.get(k)
            if f is None:
                print(f"WARNING: unknown key {k}")
                continue
            h = entry_hash(f)
            rec = cache.get(k)
            cmp_current = rec is not None and (rec.get("cmp_version") == CMP_VERSION or rec.get("status") == "manual-verified")
            if rec and hash_ok(rec, f) and cmp_current and not args.refresh and rec.get("status") in GOOD | {"weak", "mismatch", "not-found"}:
                continue
            res = verify_entry(f)
            res.update({"hash": h, "checked_at": now, "cmp_version": CMP_VERSION})
            if rec and rec.get("status") == "manual-verified" and hash_ok(rec, f):
                res["status"], res["manual_note"] = "manual-verified", rec.get("manual_note")
            cache[k] = res
        for k in list(cache):
            if k not in entries:
                del cache[k]
        save_cache(paper_dir, cache)

    cited = set(audit_paper(paper_dir)["cited_keys"])
    rows = []
    for k in keys:
        if k not in entries:
            continue
        rec = cache.get(k) or {"status": "unchecked"}
        if rec.get("hash") and not hash_ok(rec, entries[k]):
            rec = {**rec, "status": "stale"}
        rows.append((k, rec))
    bad = [k for k, r in rows if k in cited and r.get("status") not in GOOD]

    if args.json:
        print(json.dumps({"paper": str(paper_dir), "results": dict(rows), "failing_cited": bad, "ok": not bad}, indent=2, ensure_ascii=False))
    else:
        print(f"Paper: {paper_dir}")
        for k, r in rows:
            mark = "OK " if r.get("status") in GOOD else "!! "
            extra = ""
            if "title_sim" in r:
                extra = f" sim={r['title_sim']} author={'y' if r.get('author_ok') else 'n'} dy={r.get('year_delta')}"
            print(f"{mark}{k:32s} {r.get('status', '?'):16s} {r.get('method', '')}{extra}{'' if k in cited else '  (not cited)'}")
            remote = r.get("remote")
            if r.get("status") not in GOOD and remote:
                print(f"     remote: {remote.get('title')!r} | {', '.join(remote.get('authors', [])[:3])} | {remote.get('years')} | {remote.get('venue', '')[:80]} | {remote.get('ids')}")
            for n in r.get("notes", []):
                print(f"     - {n}")
            if r.get("manual_note"):
                print(f"     - manual: {r['manual_note']}")
        print("Bibliography verification PASSED." if not bad else f"Bibliography verification FAILED for: {', '.join(bad)}")
    return 0 if not bad else 1


if __name__ == "__main__":
    raise SystemExit(main())
