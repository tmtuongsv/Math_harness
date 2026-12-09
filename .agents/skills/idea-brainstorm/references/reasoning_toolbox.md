# Mathematical Reasoning & Creative Thinking Toolbox

Use this reference during `idea-brainstorm` rounds to ensure agents combine structured creativity with measure-theoretic and probabilistic rigor.

---

## 1. Creative Expansion Frameworks (Divergent Phase)

### A. Mathematical SCAMPER
Given an existing theorem, operator, or proof method:
- **Substitute:** Replace the probability metric (Kolmogorov $\leftrightarrow$ Wasserstein-$p$ $\leftrightarrow$ Total Variation $\leftrightarrow$ Zolotarev ideal metric), distribution family, or operator class.
- **Combine:** Fuse two techniques (e.g., Trotter operators + Stein's method; martingale difference decompositions + optimal transport; Lindeberg swapping + random indexing).
- **Adapt:** Transfer a deterministic/i.i.d. result to random sums, dependent arrays ($m$-dependent, mixing, martingales), non-Feller regimes, or high-dimensional/Banach-space settings.
- **Modify / Relax / Magnify:** Weaken moment assumptions ($2+\delta \to 2$ or truncated moments), sharpen constants, move from asymptotic limits to explicit non-asymptotic bounds.
- **Eliminate:** Strip out a standard hypothesis (independence, identical distribution, Feller condition, finite variance) and ask what minimal substitute survives.
- **Reverse / Invert:** Instead of proving an upper bound, seek a matching lower bound (sharpness of exponents/constants), or characterize necessary-and-sufficient conditions.

### B. Analogical Transfer
Ask: *What solved problem in a neighboring field has the same structural skeleton?*
- Classical probability $\leftrightarrow$ Free probability / random matrices
- Discrete-time martingales $\leftrightarrow$ Continuous-time semimartingales / SDEs
- Characteristic functions $\leftrightarrow$ Smoothing operators (Trotter, Stein, semigroup interpolation)
- Scalar bounds $\leftrightarrow$ Multivariate / Hilbert-space / functional CLT

### C. First-Principles Assumption Audit
Deconstruct a known theorem into its atomic proof steps and tag each assumption as:
- **Structural** (essential to the phenomenon),
- **Technical artifact** (only needed because of a specific proof trick), or
- **Convenience** (used to avoid edge-case bookkeeping).
Targeting *technical artifacts* often yields the cleanest publishable breakthroughs.

---

## 2. Rigorous Reasoning Frameworks (Dialectical & Verification Phase)

### A. Deductive Reasoning
Trace exact implication chains from $(\Omega, \mathcal{F}, \mathbb{P})$, measurability, integrability, and filtrations to candidate conclusions. Flag any hidden interchange of limits (MCT, Fatou, DCT, Fubini–Tonelli).

### B. Inductive & Experimental Reasoning (Python Toy Models)
Before committing to a conjecture, test it numerically in `ideas/<yyyy-slug>/experiments/`:
- Sweep sample sizes / parameters on simple finite mixtures, discrete distributions, or random-index models.
- Estimate empirical decay exponents on log-log scales to see whether a conjectured rate (e.g., $\kappa^{1/3}$ vs. $\kappa^{1/4}$) matches reality.

### C. Reductio ad Absurdum & Adversarial Counterexample Hunting
Try to break every candidate theorem by constructing adversarial boundary cases:
- Degenerate / atomic / sparse-support distributions,
- Heavy-tailed laws (Pareto, Cauchy, borderline $L^2$),
- Strong dependence or random stopping times correlated with summands,
- Non-Feller variance profiles (one dominant summand).

### D. Abductive Reasoning (Diagnosis from Failure)
Whenever the Skeptic breaks a conjecture with a counterexample, do not merely discard the idea—ask:
- *What exact mechanism caused the counterexample?*
- *What minimal structural condition rules out this mechanism without collapsing into a known classical assumption?*

---

## 3. Convergence Scoring Rubric (Round 3)

Score each surviving direction on a 1–5 scale before writing `blueprint.md`:

| Criterion | Guiding Question |
| :--- | :--- |
| **Novelty** | Clearly distinct from verified arXiv/OpenAlex literature, with a genuine gap? |
| **Technical Depth** | Non-trivial proof ideas rather than a routine corollary? |
| **Proof Feasibility** | Clear lemma path with manageable, well-localized bottlenecks? |
| **Verifiability** | Amenable to Python numerical/symbolic stress-testing and Lean 4 (Tier 1–3)? |
