---
name: lit-radar-bibtex
description: >-
  Conducts literature search using verified arXiv and OpenAlex APIs, builds a
  structured comparison matrix, and maintains verified BibTeX entries in
  literature/references.bib. Use when surveying prior work, checking theorem
  hypotheses, or adding citations to a paper.
---

# Literature Radar and Verified BibTeX

Ensure every reference and theorem attribution in the paper is backed by real scholarly metadata.

## Rules

- Never invent BibTeX keys, authors, publication years, journal references, or DOIs.
- Always invoke the built-in `literature-search-arxiv` or `literature-search-openalex` skills (via `uv run`) to obtain real metadata.

## Steps

1. Query `literature-search-arxiv` and/or `literature-search-openalex` for key concepts, sharp bounds, and competing methods. For classical and Russian-school results that these indexes miss, also search zbMATH Open (the same source `verify_bib.py` uses for entries without a DOI) before concluding that no earlier result exists.
2. Record each relevant paper in `papers/<slug>/docs/lit_matrix.md` with columns:
   `BibTeX Key | Venue / Year | Setting & Assumptions | Main Bound / Theorem | Proof Technique | Gap / Relevance`.
3. Append verified BibTeX entries into `papers/<slug>/literature/references.bib` using consistent keys (`AuthorYearKeyword`, e.g., `Hoeffding1963Probability`).
4. Validate bibliography formatting and manuscript citation alignment:
   ```bash
   ~/.venv/bin/python shared/scripts/check_citations.py --paper "<slug>"
   ```
5. Verify that every entry is a real work with correct metadata (Crossref DOI, arXiv id or DataCite, otherwise zbMATH Open / Crossref search). Results are cached in `literature/bib_verification.json`:
   ```bash
   ~/.venv/bin/python shared/scripts/verify_bib.py --paper "<slug>"
   ```
   - `mismatch` means the DOI/eprint points to a different work: fix the entry, never ignore it.
   - `weak` usually means a translated title, a different edition, or a Russian original versus its English translation. Check the source; then either correct the entry (add the translation in `note`, or the DOI/Zbl id suggested by the script), or record the human check with `--mark-manual KEY --note "<what was checked>"`.
   - Never use `--mark-manual` without having actually looked at the source.
6. For every external result cited with a locator (`\cite[Thm~2.1]{key}`, `Theorem~2.1 in~\cite{key}`), add a row to the attribution ledger in `docs/lit_matrix.md`: exact statement with page (quoted from the PDF, not from memory), `Use` (`used` / `comparison` / `background`), and for `used` the hypothesis-by-hypothesis check in our setting plus our label where it is used. Verify with:
   ```bash
   ~/.venv/bin/python shared/scripts/attribution_audit.py --paper "<slug>"
   ```
