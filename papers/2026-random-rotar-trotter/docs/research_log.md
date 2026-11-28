# Research Log — Trotter-Operator Proof and Convergence Rates for the Random Rotar Central Limit Theorem

Record hypotheses, symbolic checks, counterexamples, dead ends, and breakthroughs chronologically.

## 2026-11-28 — Project Initialized & Mathematical Audit

- **Goal:** Establish a pure Trotter-operator proof (without characteristic functions) and rigorous convergence rates for the Random Rotar CLT.
- **Technical Gaps Found in Prior Preprints (`arXiv:2309.13988`):**
  1. Scaling factor in the Rotar integral was written as $B_n^{-1}$ instead of the dimensionally consistent $B_n^{-2}$.
  2. Theorems 3.2 and 3.3 assumed $\sum_{j=1}^n (\mathbb{E}|X_j| + \mathbb{E}|X_j^*| + 2\sigma_j^2) \le M_1 < \infty$ uniformly in $n$, contradicting $B_n^2 = \sum_{j=1}^n \sigma_j^2 \to \infty$.
- **Breakthrough (Integration-by-Parts Trotter Identity):**
  - Subtracting the 2nd-order Taylor expansion of $g \in C_B^2(\mathbb{R})$ and integrating by parts once on $[-R, R]$ (boundary terms vanish via $R^2 \mathbb{P}(|Y| \ge R) \to 0$) yields the exact integrand $(g'(t+x) - g'(t) - g''(t)x)(F_Y(x) - F_{Y^*}(x))$.
  - Combined with the global Tonelli bound $\int_{\mathbb{R}} |u|\,|F_j(u) - \Phi_j(u)|\,du \le \sigma_j^2$, summing over $j = 1, \dots, m$ yields $\sum_{j=1}^m \sigma_j^2 / B_m^2 = 1$, completely eliminating any uniform bound on $\sum \sigma_j^2$.
  - Defining $\kappa_m := B_m^{-2} \sum_{j=1}^m \int_{\mathbb{R}} |u|\min(|u|/B_m, 1)|F_j(u)-\Phi_j(u)|\,du$ yields a parameter-free characteristic equivalent to $\forall \varepsilon > 0,\;\mathcal{R}_{\nu_n}^{\mathrm{rand}}(\varepsilon) \to 0$.
- **Symbolic & Numerical Checks (`code/python/verify_symbolic.py`):**
  - Verified exact cutoff norms for degree-7 $C_B^3(\mathbb{R})$ cutoff $\psi_7(u) = 1 - 35u^4 + 84u^5 - 70u^6 + 20u^7$ (`\|\psi_7'\|_\infty = 35/16`, `\|\psi_7''\|_\infty \approx 7.5132`, `\|\psi_7'''\|_\infty = 52.5`).
  - Verified $\int |u||F-\Phi| du \le \sigma^2$ on `Exp(1)-1` (`0.3466`) and `t(3)/sqrt(3)` (`0.3007`).
  - Verified non-Feller Gaussian-mixture example ($\sigma_j^2 = 2^{j-2}$ for $j \ge 2$, Feller ratio $= 0.5$ a.s., $\delta_j = 1/(2j)$, $\nu_n = n + \mathrm{Poisson}(n)$): $\mathbb{E}[\kappa_{\nu_n}] \to 0$ and empirical KS distance $\approx 0.0029$.
