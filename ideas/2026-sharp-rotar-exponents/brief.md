# Research Idea Brief: Sharp Non-Asymptotic Exponents and Unified Random Rotar Central Limit Theorems

- **Idea Slug:** `2026-sharp-rotar-exponents`
- **Created:** `2026-12-10`
- **Status:** `exploring` (`exploring` | `blueprint-ready` | `promoted` | `parked`)

---

## 1. Raw Seed Idea (User Input)

> Follow-up Q1-targeted paper building directly on the open problems deliberately deferred from our submitted VMSTA (Q2) paper *"Non-asymptotic bounds for the random Rotar central limit theorem via Trotter operators"* (`papers/2026-random-rotar-trotter`).

- **Primary Q1 Breakthrough Target — Closing the Rotar Smoothing Exponent Gap:**
  - In `2026-random-rotar-trotter`, for independent mean-zero summands $(X_j)_{j \ge 1}$ with variances $\sigma_j^2$, $B_m^2 = \sum_{j=1}^m \sigma_j^2$, and the parameter-free Rotar characteristic
    $$\kappa_m := \frac{1}{B_m^2}\sum_{j=1}^m \int_{\mathbb{R}} |u|\min\!\left(\frac{|u|}{B_m}, 1\right)\big|F_j(u) - \Phi_j(u)\big|\,du \in [0, 1], \qquad \kappa_{\nu_n}^{\mathrm{rand}} := \mathbb{E}[\kappa_{\nu_n}],$$
    elementary $C_B^3(\mathbb{R})$ smoothing from the Trotter operator bound yielded:
    $$\Delta_{\nu_n} = O\!\left((\kappa_{\nu_n}^{\mathrm{rand}})^{1/4}\right), \qquad W_1\!\left(\frac{S_{\nu_n}}{B_{\nu_n}}, X^*\right) = O\!\left((\kappa_{\nu_n}^{\mathrm{rand}})^{1/3}\right).$$
  - Meanwhile, Proposition 3.8(b) of that paper proved atomic lower-bound barriers in the general Rotar class (via $X_r = c_r Z \mathbf{1}_{\{|Z|>r\}}$):
    $$\Delta(X_r, Z) = \Theta\!\left(\kappa_1(X_r)^{1/3}\right), \qquad W_1(X_r, Z) = \Theta\!\left(\kappa_1(X_r)^{2/3}\right).$$
  - On the other hand, smooth non-Feller Gaussian mixtures (Example 3.11) exhibit linear scaling $\Delta_{\nu_n} \approx 0.12\,\kappa_{\nu_n}^{\mathrm{rand}}$.
  - **Core question:** Can we **close (or determine the exact optimal worst-case exponents for)** the gap between $1/4 \leftrightarrow 1/3$ in Kolmogorov distance $\Delta$ and $1/3 \leftrightarrow 2/3$ in $1$-Wasserstein distance $W_1$ across the Rotar class (both for deterministic sums $S_m/B_m$ and random sums $S_{\nu_n}/B_{\nu_n}$)? We are **not** restricted to elementary $C_B^3$ Trotter smoothing anymore — Stein's method, Zolotarev ideal metrics $\zeta_s$, Fourier/Esseen–Rotar bridges, or adaptive smoothing kernels are all fair game if they crack the sharp exponents!
- **Secondary / Complementary Directions (optional synergy for a Q1 manuscript):**
  1. **Unified dependent-index Random Rotar CLT (with quantitative bounds):** Unify Theorem 3.4 (independent $\nu_n$, only requires $\kappa_{\nu_n}^{\mathrm{rand}} \to 0$) and Theorem 3.9 (dependent stopping time $\nu_n$ on the variance clock $B_{\nu_n}^2/B_{k_n}^2 \xrightarrow{p} \tau > 0$, currently requiring deterministic $\kappa_m \to 0$).
  2. **Necessity (Converse) under random Feller conditions:** Establish necessity of the random Rotar condition for convergence to $\mathcal{N}(0, 1)$ (ideally with quantitative reverse bounds or non-Fourier/Stein methods).

## 2. Scope, Preferences & Constraints

- **Subfield / Setting:** Pure probability theory — non-classical central limit theorems, Rotar / Zolotarev pseudomoment characteristics, sharp non-asymptotic bounds in Kolmogorov ($\Delta$) and Wasserstein ($W_1$) metrics, random sums / stopping times.
- **Desired Outcome:** Publishable in a **Q1 probability journal** (e.g., *Bernoulli*, *Electronic Journal of Probability*, *Stochastic Processes and their Applications*, *Journal of Theoretical Probability*, *Annales de l'IHP*, *Probability Theory and Related Fields*). Needs a **genuinely sharp / optimal mathematical result** (not just an incremental constant tweak).
- **Target Verification Level:** Python symbolic/numeric stress-testing (`sympy`, `scipy`, `numpy`) in `experiments/`; Lean 4 formalization feasibility (Tier 1–3) is a bonus, not a hard constraint if the proof uses advanced Stein/Fourier tools.
- **Out of Scope:** Repeating the elementary $C_B^3$ Trotter smoothing already published in `2026-random-rotar-trotter`.
