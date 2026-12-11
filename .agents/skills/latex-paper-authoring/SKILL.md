---
name: latex-paper-authoring
description: >-
  Drafts, synchronizes, and compiles English probability manuscripts in LaTeX
  (.tex) using pdflatex and bibtex, enforcing notation consistency against
  docs/notation.md. Use when writing paper sections, updating proofs, adding
  R/Python figures, or compiling PDFs.
---

# LaTeX Paper Authoring (English SSOT)

Write clean, publication-grade English LaTeX under `papers/<slug>/manuscript/`.

## Steps

1. Read `papers/<slug>/docs/notation.md` and `docs/proof_map.md` before writing or editing sections.
2. Keep section files modular under `manuscript/sections/` and reference figures placed in `manuscript/figures/` using relative paths (`figures/...`).
3. Ensure every `\cite{...}` key exists in `papers/<slug>/literature/references.bib` and every `\ref{...}` / `\eqref{...}` matches an explicit `\label{...}`.
   Every new `\label{thm:|lem:|prop:|cor:|conj:|claim:...}` needs a claims-ledger row in `docs/proof_map.md`. Keep a `% claims: ...` comment inside the abstract listing the results it announces, and never announce a result whose ledger status lacks `proved`, `lean-t3`, or `cited`. Verify with `~/.venv/bin/python shared/scripts/claims_audit.py --paper "<slug>"`.
4. If generating plots with R (`Rscript`) or Python (`~/.venv/bin/python`), save PDFs directly to `manuscript/figures/`, always center plot titles and subtitles (e.g., `theme(plot.title = element_text(hjust = 0.5), plot.subtitle = element_text(hjust = 0.5))` in `ggplot2`, or centered titles in `matplotlib`), and verify they render cleanly.
5. Compile and inspect logs via:
   ```bash
   ~/.venv/bin/python shared/scripts/build_latex.py --paper "<slug>"
   ```
   Do not consider the manuscript ready until errors, undefined citations, and undefined references are all zero.
