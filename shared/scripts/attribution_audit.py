#!/usr/bin/env python3
"""Check that every *specific* external result cited in the manuscript is recorded in the
attribution ledger of ``docs/lit_matrix.md``, with its exact statement and — when the result is
used in our proofs — an explicit check that its hypotheses hold in our setting.

Detected citation forms (comments ignored)::

    \\cite[Theorem~2.1]{key}            \\cite[Ch.~III, \\S4, Thm.~1]{key}
    Theorem~5.4 in~\\cite{key}          Lemma 3 of \\cite{key}
    \\cite{key}, Theorem 2.1

Ledger format (inside ``docs/lit_matrix.md``)::

    <!-- attribution-ledger:start -->
    | Cite key | Locator | Exact statement (page) | Use | Hypotheses checked in our setting | Used in |
    | :--- | :--- | :--- | :--- | :--- | :--- |
    | `hung2023rotar` | Thm 3.1 | "If ... then ..." (p. 7) | comparison | — | sec:intro |
    <!-- attribution-ledger:end -->

``Use`` is one of ``used`` (result is invoked in one of our proofs), ``comparison`` (we compare
with / improve on it), ``background`` (pointer only, no mathematical content relied on).
*Exact statement* is mandatory for ``used`` and ``comparison`` rows; for ``used`` rows the
*Hypotheses* and *Used in* columns are mandatory as well. ``TODO`` / ``?`` anywhere in a required cell counts as missing.
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

from check_citations import resolve_paper_dir, strip_tex_comments


LEDGER_RE = re.compile(r"<!--\s*attribution-ledger:start\s*-->(.*?)<!--\s*attribution-ledger:end\s*-->", re.S)
USES = {"used", "comparison", "background"}
EMPTY = {"", "-", "—", "–", "n/a", "na", "none"}

KIND_ALIASES = [
    (r"theorems?|thms?\.?", "thm"),
    (r"lemmas?|lems?\.?", "lem"),
    (r"propositions?|props?\.?", "prop"),
    (r"corollar(?:y|ies)|cors?\.?", "cor"),
    (r"remarks?|rems?\.?", "rem"),
    (r"definitions?|defs?\.?", "def"),
    (r"examples?|exs?\.?", "ex"),
    (r"chapters?|chaps?\.?|ch\.?", "ch"),
    (r"sections?|secs?\.?|\\S|§", "sec"),
    (r"equations?|eqs?\.?", "eq"),
    (r"pages?|pp?\.", "p"),
]
KIND_RE = "|".join(f"(?:{a})" for a, _ in KIND_ALIASES)
NUM_RE = r"[0-9IVXLCDMivxlcdm]+(?:\.[0-9A-Za-z]+)*(?:\s*(?:--|-|–)\s*[0-9IVXLCDMivxlcdm]+(?:\.[0-9A-Za-z]+)*)?"
LOC_TOKEN_RE = re.compile(rf"({KIND_RE})\s*~?\s*({NUM_RE})", re.I)
CITE_CMD = r"\\(?:cite|citep|citet|parencite|textcite)\*?"
CITE_OPT_RE = re.compile(CITE_CMD + r"\s*\[([^\]]*)\]\s*\{([^}]*)\}")
PRE_RE = re.compile(rf"((?:{KIND_RE})\s*~?\s*{NUM_RE})\s*(?:in|of|from)\s*~?\s*{CITE_CMD}\s*\{{([^}}]*)\}}", re.I)
# "\cite{a}, Theorem 2" — but not "\cite{a}, Theorem 2 in \cite{b}" (that locator belongs to b)
POST_RE = re.compile(
    rf"{CITE_CMD}\s*\{{([^}}]*)\}}\s*,?\s*((?:{KIND_RE})\s*~?\s*{NUM_RE})(?![\w.])(?!\s*(?:in|of|from)\s*~?\s*{CITE_CMD})",
    re.I,
)


def canon_kind(raw: str) -> str:
    for alias, canon in KIND_ALIASES:
        if re.fullmatch(alias, raw.strip(), re.I):
            return canon
    return raw.lower()


def locator_tokens(text: str) -> frozenset[str]:
    toks = set()
    for m in LOC_TOKEN_RE.finditer(text):
        kind = canon_kind(m.group(1))
        if kind == "p":
            continue  # page numbers are informative only
        num = re.sub(r"\s+", "", m.group(2)).replace("–", "--").replace("-", "--").replace("----", "--").lower()
        toks.add(f"{kind}{num}")
    return frozenset(toks)


def find_specific_citations(paper_dir: Path) -> list[dict]:
    found: list[dict] = []
    manuscript = paper_dir / "manuscript"
    for tf in sorted(manuscript.rglob("*.tex")) if manuscript.exists() else []:
        text = strip_tex_comments(tf.read_text(encoding="utf-8"))
        lines = text.splitlines()

        def line_of(pos: int) -> int:
            return text.count("\n", 0, pos) + 1

        hits: list[tuple[str, str, int]] = []
        for m in CITE_OPT_RE.finditer(text):
            if locator_tokens(m.group(1)):
                for k in m.group(2).split(","):
                    hits.append((k.strip(), m.group(1), m.start()))
        for m in PRE_RE.finditer(text):
            for k in m.group(2).split(","):
                hits.append((k.strip(), m.group(1), m.start()))
        for m in POST_RE.finditer(text):
            for k in m.group(1).split(","):
                hits.append((k.strip(), m.group(2), m.start()))
        for key, loc, pos in hits:
            toks = locator_tokens(loc)
            if key and toks:
                found.append({"key": key, "locator": re.sub(r"\s+", " ", loc).strip(), "tokens": toks, "where": f"{tf.relative_to(paper_dir)}:{line_of(pos)}"})
        del lines
    # de-duplicate (key, tokens)
    uniq: dict[tuple[str, frozenset[str]], dict] = {}
    for f in found:
        uniq.setdefault((f["key"], f["tokens"]), f)
    return list(uniq.values())


UNLOC_RE = re.compile(
    r"([^.?!\n]{0,160}\b(?:theorem|lemma|inequality|proposition|corollary)\b[^.?!\n]{0,160}?)" + CITE_CMD + r"\s*\{([^}]*)\}",
    re.I,
)
TRIGGER_RE = re.compile(r"\b(?:by|from|using|via|appl\w+|follows?|according|invok\w+|uses?|used)\b", re.I)


def find_unlocated_result_citations(paper_dir: Path, known_keys: set[str]) -> list[dict]:
    """Heuristic: a ``\\cite{key}`` next to words like "by the ... theorem" but with no locator and no ledger row."""
    found: dict[tuple[str, str], dict] = {}
    manuscript = paper_dir / "manuscript"
    for tf in sorted(manuscript.rglob("*.tex")) if manuscript.exists() else []:
        text = strip_tex_comments(tf.read_text(encoding="utf-8"))
        for m in UNLOC_RE.finditer(text):
            if locator_tokens(m.group(1)) or not TRIGGER_RE.search(m.group(1)):
                continue
            for k in m.group(2).split(","):
                key = k.strip()
                if key and key not in known_keys:
                    found.setdefault((key, str(tf)), {"key": key, "where": f"{tf.relative_to(paper_dir)}:{text.count(chr(10), 0, m.start()) + 1}"})
    return list(found.values())


def parse_ledger(text: str) -> tuple[list[dict], list[str]]:
    m = LEDGER_RE.search(text)
    if not m:
        return [], ["docs/lit_matrix.md has no `<!-- attribution-ledger:start -->` ... `<!-- attribution-ledger:end -->` block"]
    rows, header, errors = [], None, []
    for line in m.group(1).splitlines():
        line = line.strip()
        if not line.startswith("|"):
            continue
        cells = [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", line.strip().strip("|"))]
        if header is None:
            header = [c.lower() for c in cells]
            continue
        if all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c):
            continue
        row = dict(zip(header, cells))

        def col(name: str, exact: bool = False) -> str:
            # exact header match first; prefix match only as fallback (so "use" never picks "used in")
            if name in row:
                return row[name].strip()
            if not exact:
                for h, v in row.items():
                    if h.startswith(name):
                        return v.strip()
            return ""

        key = col("cite key").strip("`").strip()
        if not key or key.lower() in EMPTY:
            continue
        rows.append(
            {
                "key": key,
                "locator": col("locator"),
                "tokens": locator_tokens(col("locator")),
                "statement": col("exact statement"),
                "use": col("use", exact=True).strip("`").lower(),
                "hypotheses": col("hypotheses"),
                "used_in": col("used in"),
            }
        )
    if header is None:
        errors.append("attribution ledger block contains no table")
    return rows, errors


def _missing(cell: str) -> bool:
    c = cell.strip().strip("`").strip()
    return c.lower() in EMPTY or bool(re.search(r"\bTODO\b|^\?+$", c, re.I))


def audit_attributions(paper_dir: Path) -> dict:
    errors: list[str] = []
    warnings: list[str] = []
    cites = find_specific_citations(paper_dir)
    lit = paper_dir / "docs" / "lit_matrix.md"
    rows: list[dict] = []
    if lit.exists():
        rows, errs = parse_ledger(lit.read_text(encoding="utf-8"))
        if cites or rows:
            errors.extend(errs)
    elif cites:
        errors.append(f"missing {lit}")

    for r in rows:
        tag = f"`{r['key']}` {r['locator'] or '(no locator)'}"
        if r["use"] not in USES:
            errors.append(f"{tag}: Use must be one of {sorted(USES)} (got '{r['use']}')")
        if r["use"] in {"used", "comparison"} and _missing(r["statement"]):
            errors.append(f"{tag}: exact statement (with page) missing")
        if r["use"] == "used":
            if _missing(r["hypotheses"]):
                errors.append(f"{tag}: used in our proofs but hypotheses check is missing")
            if _missing(r["used_in"]):
                errors.append(f"{tag}: used in our proofs but 'Used in' (our label/section) is missing")
        if not r["tokens"]:
            warnings.append(f"{tag}: locator has no recognisable Theorem/Lemma/Section number")

    matched_rows: set[int] = set()
    for c in cites:
        hit = None
        for i, r in enumerate(rows):
            if r["key"] == c["key"] and c["tokens"] <= r["tokens"]:
                hit = i
                break
        if hit is None:
            errors.append(f"{c['where']}: `{c['key']}` {c['locator']} has no attribution-ledger row")
        else:
            matched_rows.add(hit)
    for u in find_unlocated_result_citations(paper_dir, {r["key"] for r in rows}):
        warnings.append(
            f"{u['where']}: `{u['key']}` is cited next to a theorem/lemma statement without a locator or ledger row; "
            f"if a specific result is used, cite it as `Theorem X.Y in \\cite{{{u['key']}}}` and add an attribution-ledger row"
        )
    for i, r in enumerate(rows):
        if i not in matched_rows and r["tokens"]:
            warnings.append(f"ledger row `{r['key']}` {r['locator']} is not cited with that locator in the manuscript")

    return {
        "paper": str(paper_dir),
        "specific_citations": [{**c, "tokens": sorted(c["tokens"])} for c in cites],
        "ledger_rows": len(rows),
        "errors": errors,
        "warnings": warnings,
        "ok": not errors,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Check theorem-level citations against the attribution ledger in docs/lit_matrix.md.")
    ap.add_argument("--paper", required=True)
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    res = audit_attributions(resolve_paper_dir(args.paper))
    if args.json:
        print(json.dumps(res, indent=2, ensure_ascii=False))
    else:
        print(f"Paper: {res['paper']}")
        print(f"Theorem-level citations: {len(res['specific_citations'])} | ledger rows: {res['ledger_rows']}")
        for c in res["specific_citations"]:
            print(f"  - {c['where']}: {c['key']} [{c['locator']}]")
        for w in res["warnings"]:
            print(f"WARNING: {w}")
        for e in res["errors"]:
            print(f"ERROR: {e}")
        print("Attribution audit PASSED." if res["ok"] else "Attribution audit FAILED.")
    return 0 if res["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
