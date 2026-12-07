# Paper Local Rules — 2026-random-rotar-trotter

- **Title:** Trotter-Operator Proof and Convergence Rates for the Random Rotar Central Limit Theorem
- **Created:** 2026-11-28
- **Target Documentclass:** `amsart`
- **Target Venues (Candidate):** *Kybernetika*, *Vietnam Journal of Mathematics*, *Lithuanian Mathematical Journal*, or *Statistics & Probability Letters*
- **Default Lean Tier:** Tier 3 (`Total sorry = 0` across all 10 files in `Papers.Y2026RandomRotarTrotter`, verified via `lean_audit.py --build` and `AxiomAudit.lean`)
- **Lean Module:** `Papers.Y2026RandomRotarTrotter` (path: `~/lean_workspace/Papers/Y2026RandomRotarTrotter`, built from `~/lean_workspace/`)

## Standing Mathematical Assumptions

1. All random variables are defined on a common probability space $(\Omega, \mathcal{F}, \mathbb{P})$.
2. $(X_j)_{j \ge 1}$ is a sequence of mutually independent real-valued random variables with $\mathbb{E}[X_j] = 0$, $\sigma_j^2 := \mathrm{Var}(X_j) \in (0, \infty)$, $F_j(x) := \mathbb{P}(X_j \le x)$, and $B_m^2 := \sum_{j=1}^m \sigma_j^2 \to \infty$ as $m \to \infty$ (and similarly for row-wise independent triangular arrays $\{X_{n,j} : 1 \le j \le k_n\}$).
3. $(X_j^*)_{j \ge 1}$ are independent normal random variables $X_j^* \sim \mathcal{N}(0, \sigma_j^2)$ with $\Phi_j(x) := \Phi(x/\sigma_j)$, independent of $(X_j)$.
4. $(\nu_n)_{n \ge 1}$ is a sequence of positive integer-valued random variables independent of $(X_j)$ and $(X_j^*)$ with $\nu_n \xrightarrow{p} \infty$ as $n \to \infty$ (extensions to stopping times / weak dependence are tracked separately).
5. Always use the dimensionally consistent normalization $B_{\nu_n}^2$ (not $B_{\nu_n}$) in the Random Rotar integral condition, and never assume $\sum_{j=1}^n \sigma_j^2 \le M_1 < \infty$ when $B_n \to \infty$.

## Local Standing Conventions

1. Consult [docs/notation.md](docs/notation.md) before editing proofs or manuscript sections.
2. Track lemma dependencies and Lean verification tiers in [docs/proof_map.md](docs/proof_map.md).
3. Record both successful ideas and failed attempts/counterexamples in [docs/research_log.md](docs/research_log.md).
4. Keep all citations verified in [literature/references.bib](literature/references.bib).
