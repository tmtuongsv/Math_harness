# Brainstorm Log: Formalizing Quantile Couplings, Reverse Hardy-Littlewood Rearrangement, and Non-Classical Rotar Convolution Bounds in Lean 4

- **Idea Slug:** `2026-lean4-quantile-rearrangement-rotar`
- **Started:** `2026-12-23`

> Record each brainstorming round, the reasoning/creative frameworks applied, key disagreements between agent roles, Python toy experiments, dead ends, and user steering decisions.

---

## Round 1 — Divergent Expansion & Literature Grounding

- **Frameworks applied:**
  1. **First-Principles Assumption Audit:** Separated true Mathlib4 gaps (quantile pushforward, Vallender, Reverse Hardy–Littlewood, Bikelis) from proof-engineering artifacts (general signed-measure convolution and enlarged probability spaces are avoidable via CDF-level Bergström telescoping on canonical `Measure.pi (fun _ => volume.restrict (Ioo 0 1))`, and Gaussian IBP follows in ~25 lines from Fubini–Tonelli).
  2. **Analogical Transfer (Order Theory $\leftrightarrow$ 1D OT $\leftrightarrow$ Rearrangements):** Unified inverse CDF $F^{-1}$, comonotone coupling, rearrangements ($f^*, g_*$), and weighted Vallender under Mathlib's `Order.GaloisConnection` ($F^{-1}(u) \le x \iff u \le F(x)$), and Reverse Hardy–Littlewood via Fréchet–Hoeffding + `Layercake.lean` + Tonelli (~250–350 LOC).
  3. **Mathematical SCAMPER:** Eliminate (Fourier/Bikelis/signed conv $\to$ Dir 1), Combine (Quantiles + HL + Uniform $\delta_*$-tiling + Gaussian IBP $\to$ Dir 2), Substitute/Generalize (general 1D $W_p$ + convex-cost OT + weight typeclass $\to$ Dir 3), Magnify/Reverse (upper + lower Gaussian surgery + lattice no-go + certified $C_0 > 1.9451967$ $\to$ Dir 4).
- **Local Mathlib4 `v4.36.0` verification (`~/lean_workspace/`):**
  - *Exists:* `Probability/CDF.lean`, `MeasureTheory/Measure/Stieltjes.lean`, `MeasureTheory/Integral/Layercake.lean`, `MeasureTheory/Group/Convolution.lean`, `Algebra/Order/Rearrangement.lean` (discrete/finite only).
  - *Missing (0 matches):* any `quantile`, `wasserstein`, or measure-theoretic `rearrangement` modules.
- **Ideator proposals:**
  1. **Direction 1 — Galois-Connection 1D OT, Reverse Hardy–Littlewood & Certified $W_1$ Early Saturation** (~2.5k–3.5k LOC, Very High feasibility, CPP/ITP): Tier 3 for `lem:W_lower_bound`, `lem:one_sided_lip`, `lem:proper_subsets`, `lem:gauss_contraction`, `thm:W1_kblock_phase`(i), `thm:subadditivity`(i),(iii)(a).
  2. **Direction 2 — Complete Real-Space Rotar Suite** (~4.5k–6.0k LOC, High feasibility, ITP/JAR): Dir 1 + `thm:k2_bilinear_key` (zero-log $\delta_*$-tiling), `thm:k4_kolmogorov` (exponent $5/8 > 1/2$ via Fubini Gaussian IBP), and optionally `thm:subadditivity`(iv).
  3. **Direction 3 — Foundational Mathlib4 1D Optimal Transport ($W_p$) & Rearrangement Library** (~4.0k–5.5k LOC, Medium–High feasibility, JAR/CPP): General 1D $W_p$ & convex-cost Kantorovich optimality of comonotone coupling + `AdmissibleRotarWeight` typeclass + Dir 1 instantiation.
  4. **Direction 4 — Complete Two-Sided Mechanized Phase Transition** (~7.0k–9.5k LOC, Medium feasibility, JAR): Dir 2 + matching lower bounds (`thm:W1_kblock_phase`(ii) local Gaussian surgery $Y_r$, `prop:lattice_nogo`, certified $C_0 > 1.9451967$ without `native_decide`).
- **Literature Scout findings (verified):**
  - *Must cite & distinguish:* **Miller (2026, `arXiv:2607.08986`)** formalizes general metric-space $W_1$/KR duality for Vlasov in Lean 4; 2026 Lean 4 OT preprints (`arXiv:2610.40404`, `arXiv:2611.16043`) cover quadratic/martingale OT — **none** formalize 1D quantile coupling, inverse CDF pushforward, Vallender's $\int|F_\mu - F_\nu|$, or weighted $W_1$.
  - *Other baselines:* `Polarnova/ProbabilityApproximation` (Lean 4 Stein-method Berry–Esseen), Ying & Degenne (CPP 2023), Degenne et al. (`arXiv:2511.20118`, Brownian motion), Avigad–Hölzl–Serafin (JAR 2017, Isabelle CLT with `pseudoinverse` only, no $W_1$/Vallender/HL), Hirata (AFP EVT/Lévy–Prokhorov), Ito (AFP Lebesgue–Stieltjes), Affeldt & Cohen (JAR 2023, Coq `MathComp-Analysis`).
  - *Defensible novelty:* (1) **First continuous/measure-theoretic rearrangement & Reverse Hardy–Littlewood library across all proof assistants**; (2) **First Lean 4/Mathlib4 1D quantile-coupling & exact/weighted Vallender library**; (3) **First Tier 3 formalization of non-classical (Rotar) quantitative CLT / $W_1$ phase-transition bounds**.
- **User checkpoint decision:**
  - Selected direction(s): **Direction 3 — Unified 1D Optimal Transport ($W_p$ & convex cost), Rearrangement (Forward & Reverse Hardy–Littlewood), and Weighted Ideal-Metric Library in Mathlib4** (with Paper A `thm:W1_kblock_phase`(i) & `thm:subadditivity`(i),(iii)(a) as flagship Tier 3 benchmark).
  - Rationale: User wants to go deeper into Lean 4 / Mathlib4 library architecture and reusable formalization design.

---

## Round 2 — Dialectical Stress-Test & Toy Verification

- **Skeptic (Counterexamples & Abductive Diagnosis):**
  - **Scripts run:** `experiments/stress_test_dir3.py` (all assertions passed to `~1e-16`; LP vs comonotone exact match for $W_1, W_{1.5}, W_2, W_3$, non-smooth $(|x-y|-0.8)_+$, Weighted Vallender $|W(x)-W(y)|$, Reverse Hardy–Littlewood, power-tail layer-cake $k=1..4$, and sharp $c_W = 1/4$ for Rotar, $0.4142$ / $0.25$ / $0.1760$ for Zolotarev $|x|^{r-1}$).
  - **6 Breakage points / Lean 4 traps found:**
    1. **T1 (`sInf` at $u \in \{0,1\}$):** In Lean 4, `sInf ∅ = 0` and `sInf univ = 0` on `ℝ`, breaking $F^{-1}(u) \le x \iff u \le F(x)$ at endpoints.
    2. **T2 (`Order.GaloisConnection` type mismatch):** Global `GaloisConnection (quantile μ) (cdf μ)` fails on `ℝ → ℝ` and doesn't type-check on `Ioo 0 1 → ℝ` because `cdf μ` hits `0` and `1`.
    3. **T3 (Non-monotone convex cost):** $h(t) = (t-1)^2$ on $\frac{1}{2}\delta_0 + \frac{1}{2}\delta_1$ gives `LP = 0 < Com = 1` (verified in `stress_test_dir3.py`).
    4. **T4 (Bochner `∫` trap in Reverse HL):** For $X=Y=u^{-1/2}$ on $(0,1)$, $\mathbb{E}[XY] = +\infty$ so Lean's Bochner `∫` returns `0`, making `0 ≥ π` **FALSE**!
    5. **T5 (`AdmissibleWeight` axiom independence):** $w(x) = \mathbf{1}_{|x|>1}$ has $C_w = 1$ yet $c_W = 0$; sharp $c_W$ for Rotar is $1/4$ at $(1, -1/2)$.
    6. **T6 (Over-abstraction):** `lem:gauss_contraction` and $\kappa_1 \le \theta$ depend on $w(x) \le |x|$ and explicit piecewise form, not just $(C_w, c_W)$.
  - **Abductive fixes adopted:**
    - Define `quantile μ u := if u ∈ Ioo 0 1 then sInf {x | u ≤ cdf μ x} else 0` and expose `quantile_le_iff` on `u ∈ Ioo 0 1` (no global `GaloisConnection` on `ℝ`).
    - State Modules 2–4 (Rearrangement, Hardy–Littlewood, OT, Vallender, Weighted Vallender) in **`ENNReal` (`∫⁻`, `lintegral`)** as the primary API (zero integrability side conditions; Bochner `ℝ` corollaries derived at the boundary).
    - Require $h : [0,\infty) \to [0,\infty)$ **convex and non-decreasing** with $h(0)=0$.
    - Keep `AdmissibleWeight` scoped to `(w, W, C_w, c_W)` + weighted Vallender + coupling bounds (plus an `ofDoubling` constructor); keep `lem:gauss_contraction` specific to `rotarWeight`.
- **Proof Architect (Lemma Skeleton & Bottlenecks):**
  - **6-Module Architecture (~3.85k–4.85k LOC total):**
    - *4 Upstream Mathlib4 PRs (~2.4k–3.0k LOC):* (1) `Probability.Quantile` (450–550 LOC), (2) `MeasureTheory.Function.Rearrangement` (600–750 LOC), (3) `Probability.OptimalTransport.OneDim` (850–1,050 LOC), (4) `Probability.Metric.WeightedCDF` (500–650 LOC).
    - *2 Paper-Specific Tier 3 Modules (~1.45k–1.85k LOC):* (5) `Papers.Y2026RotarLean.CoreAndGaussian` (700–900 LOC), (6) `Papers.Y2026RotarLean.MainTheorems` + `AxiomAudit.lean` (750–950 LOC).
  - **Key proof unification:** One ~40-line `ENNReal` Tonelli + Fréchet–Hoeffding lemma (`coupling_sub_pos_ge_comonotone`) for $(|x-y|-t)_+$ powers **Vallender ($p=1$)**, **Weighted Vallender**, **$W_p$ ($p \ge 1$)**, AND **general convex-cost OT ($C^2$-free)** without Kantorovich duality or signed-measure convolution!
  - **Top bottlenecks & fallbacks:** (1) `ConvexOn.rightDeriv` Stieltjes measure for general non-smooth $h$ — 2-layer fallback to `HasDerivAt h h' ∧ MonotoneOn h'` if Circuit Breaker trips (still covers all $W_p$, Huber, smooth Orlicz, Rotar); (2) `lem:gauss_contraction` tight constant $3.1524$ — replace with clean closed-form piecewise Gaussian tail bound (`C_gc_formal ≤ 25`, ~60 LOC, zero `native_decide`).
  - **Target Lean 4 tier:** **Tier 3** (`sorry = 0`, `AxiomAudit.lean` allowing only `{propext, Classical.choice, Quot.sound}`).
- **User checkpoint decision:**
  - *(Pending user input)*

---

## Dead Ends & Lessons Learned (Do Not Repeat)

- **Never** declare a global `Order.GaloisConnection (quantile μ) (cdf μ)` on `ℝ → ℝ` or `Ioo 0 1 → ℝ` (fails at $u \in \{0,1\}$ and doesn't type-check when `cdf μ` hits `0` or `1`).
- **Never** state Reverse Hardy–Littlewood in Lean's Bochner `∫` without `Integrable` (returns `0` on $X=Y=u^{-1/2}$, yielding `0 ≥ π`). Always use `ENNReal` `lintegral` (`∫⁻`) as the core API.
- **Never** omit monotonicity on convex cost $h(|x-y|)$ (counterexample $h(t)=(t-1)^2$ breaks comonotone optimality).
- **Never** formalize signed-measure convolution or numerical quadrature (`native_decide`) for `lem:gauss_contraction`; use CDF-level Bergström alternating sums (`kBlockFinDiffCDF`) and closed-form Gaussian tail bounds.
