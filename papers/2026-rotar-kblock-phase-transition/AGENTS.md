# Paper Local Rules — 2026-rotar-kblock-phase-transition

- **Title:** Sharp k-Block Phase Transitions in Wasserstein-1 and Kolmogorov Distances under the Truncated Rotar Functional
- **Created:** 2026-12-23
- **Target Documentclass:** `amsart`
- **Target Venues:** *Stochastic Processes and their Applications* (SPA) / *Journal of Theoretical Probability* (JTP) (stretch: *Bernoulli* / *EJP*)
- **Default Lean Tier:** Tier 2 (selective Tier 2 for the 7 algebraic/rearrangement/tiling-balance lemmas in `CoreLemmas.lean`; Tier 1 for main theorems in `Statements.lean`; full Tier 3 deferred to companion Paper B `ideas/2026-lean4-quantile-rearrangement-rotar/`)
- **Lean Module:** `Papers.Y2026RotarKblockPhaseTransition` (path: `~/lean_workspace/Papers/Y2026RotarKblockPhaseTransition`, built from `~/lean_workspace/`)

## Standing Mathematical Conventions

- **No third-moment and no Feller/infinitesimality assumptions:** All summands satisfy only $\mathbb{E}[X_j]=0$ and $\sigma_j^2 = \operatorname{Var}(X_j) \in (0,\infty)$.
- **Terminology hygiene:** Always distinguish *sharp exponent*, *sharp constant*, and *uniform sharpness* (uniform in $m$, block sizes, and variance profiles).
- **Mattner (2024) positioning:** Explicitly cite Mattner (2024, Thm. 3.2) for the baseline $\Delta \le C(k,c_0)\tilde{\kappa}_{m,\mathrm{blk}}^{1/2}$ ($k \ge 2$); never cite Senatov (1980)'s auxiliary convolution inequality (flagged wrong by Jonas–Mattner 2025).

## Local Standing Conventions

1. Consult [docs/notation.md](docs/notation.md) before editing proofs or manuscript sections.
2. Track lemma dependencies and Lean verification tiers in [docs/proof_map.md](docs/proof_map.md). Keep its **claims ledger** in sync with every `\label{thm:|lem:|prop:|cor:...}` and run `~/.venv/bin/python shared/scripts/claims_audit.py --paper 2026-rotar-kblock-phase-transition`; never announce a result in the abstract or introduction before its ledger status is `proved`, `lean-t3`, or `cited`.
3. Record both successful ideas and failed attempts/counterexamples in [docs/research_log.md](docs/research_log.md).
4. Keep all citations verified in [literature/references.bib](literature/references.bib): run `~/.venv/bin/python shared/scripts/verify_bib.py --paper 2026-rotar-kblock-phase-transition`, and record every theorem-level citation in the attribution ledger of [docs/lit_matrix.md](docs/lit_matrix.md) (`attribution_audit.py`).
