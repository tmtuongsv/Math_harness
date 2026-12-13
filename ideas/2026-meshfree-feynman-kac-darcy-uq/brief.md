# Research Idea Brief — `2026-meshfree-feynman-kac-darcy-uq`

## Seed Idea
Develop a rigorous, publication-grade computational PDE & probability paper targeting **Computers and Mathematics with Applications (CAMWA)**, building on the lessons learned from `2026-stochastic-darcy-reflected-sdes`:

1. **Core Focus:** Mesh-free doubly stochastic Feynman--Kac / reflected SDE solvers for Neumann boundary value problems arising from stochastic Darcy flow (Karhunen--Loève log-permeability) and solute transport.
2. **Mathematical Rigor Fixes:**
   - Replace the flawed 1D two-sided `[0, L]` closed-form claim with either (a) exact half-line `(-infty, L]` benchmark + explicit quantitative upper bound / boundary local-time error estimate on `[0, L]`, or (b) eigenfunction / method-of-images benchmark.
   - Unify reflecting transport boundaries (`\partial D`) vs. Darcy pressure boundaries (`\Gamma_D \cup \Gamma_N`).
   - Remove invalid non-Markovian Feynman--Kac / generalized Fokker--Planck claims for `H != 1/2`, or isolate `H != 1/2` into a clean numerical/algorithmic sensitivity study without false PDE dualities.
3. **Computational & UQ Value for CAMWA:**
   - Genuine **Doubly Stochastic Ensemble UQ** (`N_\omega \gg 1` KL realizations, or **MLMC** coupling across time-step and KL truncation).
   - Quantitative **cost-vs-accuracy comparison** (CPU time, pointwise error) against a standard **FEM/FDM** solver for localized wellhead/target queries.

## Constraints & Goals
- Target venue: *Computers and Mathematics with Applications* (Elsevier).
- Must have provable error/bias bounds or weak convergence analysis, plus reproducible Python/R numerical experiments.
