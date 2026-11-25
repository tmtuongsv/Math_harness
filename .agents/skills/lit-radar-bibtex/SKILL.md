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

1. Query `literature-search-arxiv` and/or `literature-search-openalex` for key concepts, sharp bounds, and competing methods.
2. Record each relevant paper in `papers/<slug>/docs/lit_matrix.md` with columns:
   `BibTeX Key | Venue / Year | Setting & Assumptions | Main Bound / Theorem | Proof Technique | Gap / Relevance`.
3. Append verified BibTeX entries into `papers/<slug>/literature/references.bib` using consistent keys (`AuthorYearKeyword`, e.g., `Hoeffding1963Probability`).
4. Validate bibliography formatting and manuscript citation alignment:
   ```bash
   ~/.venv/bin/python shared/scripts/check_citations.py --paper "<slug>"
   ```
