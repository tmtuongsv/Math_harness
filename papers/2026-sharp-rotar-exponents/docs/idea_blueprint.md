# Paper Blueprint: Sharp Non-Asymptotic Exponents and Unified Random Rotar Central Limit Theorems

- **Idea Slug:** `2026-sharp-rotar-exponents`
- **Last Updated:** `2026-12-13`
- **Status:** `draft` (`draft` | `approved` | `promoted`)

---

## 1. Core Research Question & Verified Literature Gap

- **Problem statement:** Determine the exact minimax exponents $(\alpha^*, \beta^*)$ for Kolmogorov ($\Delta$) and Wasserstein-1 ($W_1$) distances under the truncated Rotar functional $\kappa_m$ in non-Feller independent arrays and dependent-index random sums, and characterize the $k$-block phase transition $\alpha^*(k) = \min(k/4, 1)$.
- **Closest prior results (verified via OpenAlex):**
  - *Lutz Mattner (2024)*, *Theory Probab. Math. Statist.* (`doi:10.1090/tpms/1217`): sharp Berry–Esseen for **i.i.d.** sums under untruncated Zolotarev $\zeta_s$ norms.
  - *V. M. Zolotarev (1981, 1998)*, *Sergey G. Bobkov & Friedrich Götze (2026)*, *Christian Döbler (2015)*.
- **Exact research gap & novelty claim:** Mattner (2024) and classical pseudomoment theory fail when summands are non-i.i.d. (non-Feller) or have $\mathbb{E}|X_j|^3 = \infty$ ($\zeta_s = \infty$ while $\kappa_m < \infty$). Our truncated $\kappa_m$ framework yields exact minimax exponents $(1/4, 1/2)$ and a quantized $k$-block phase transition $\min(k/4, 1)$ even without third moments.

## 2. Comparative Evaluation of Candidate Directions

| Direction | Novelty (1–5) | Technical Depth (1–5) | Proof Feasibility (1–5) | Python/Lean Verifiability (1–5) | Verdict |
| :--- | :---: | :---: | :---: | :---: | :--- |
| Direction 1: Exact Minimax Exponents $(\alpha^*, \beta^*) = (1/4, 1/2)$ | 5 | 5 | 4 | 5 | **Selected** |
| Direction 2: $k$-Block Phase Transition $\alpha^*(k) = \min(k/4, 1)$ | 5 | 5 | 4 | 4 | **Selected** |
| Direction 3: Continuous $\zeta_s$–Rotar Bridge | 3 | 3 | 4 | 4 | Dropped (overlaps classical) |
| Direction 4: Quantitative Anscombe–Rotar + Converse | 4 | 4 | 4 | 4 | Backup / Optional Add-on |

## 3. Target Main Theorem(s) & Standing Assumptions

- **Probability space & objects:** $(\Omega, \mathcal{F}, \mathbb{P})$, independent mean-zero array $\{X_j\}_{j=1}^m$ with $\operatorname{Var}(X_j) = \sigma_j^2$, $B_m^2 = \sum_{j=1}^m \sigma_j^2$, $\theta_j = \sigma_j^2/B_m^2$, and truncated Rotar functional $\kappa_m$.
- **Standing assumptions (sharpened in Round 2):**
  - `(A1)` Finite second moments ($\mathbb{E}[X_j^2] < \infty$, no 3rd-moment assumption required).
  - `(A2)` For $k$-block phase transition: existence of a $k$-block partition with $\min_b \Theta_b \ge c_0 > 0$ (note: $\theta_{\max} \le 1/4$ guarantees $c_0 = 1/7$ for $k=4$, not $1/4$).
  - `(A3)` For random-sum lifting: condition explicitly on the block-good event $E_n$.
- **Candidate Theorem 1 (Sharp Minimax Lower Bounds):** Via local variance-matched surgery $Y_r$, $\alpha^* = 1/4$ for $\Delta$ and $\beta^* = 1/2$ for $W_1$ are exact/unimprovable.
- **Candidate Theorem 2 ($W_1$ Upper Bound):** $W_1(X, Z) \le 9.77\,\kappa_1(X)^{1/2}$ ($m=1$ proved in 5 lines); for $m \ge 2$, $W_1(S_m/B_m, Z) \le C\,\kappa_m^{1/2}$ via structural comparison $\kappa_1(S_m/B_m) \le C\kappa_m$.
- **Candidate Theorem 3 ($k$-Block Phase Transition):** $\Delta(S_m/B_m, Z) \le C(c_0)\,\kappa_m^{\min(k/4, 1)}$ with $C(c_0) = \Omega(c_0^{-3/2})$ as $c_0 \to 0$.

## 4. Preliminary Proof Strategy & Technical Bottlenecks

- **High-level proof architecture:** Local variance-matched surgery $Y_r$ for lower bounds; 5-line Kantorovich–Rubinstein tail-split for $m=1$ $W_1$; $k$-block Bergström convolution expansion for $\Delta$.
- **Main technical risks & mitigation:**
  - *Gaussian-free remainder $R_k = *_{b=1}^k (\nu_b - \gamma_b)$:* Decompose each $\tilde{\delta}_b$ into localized jump (TV $\mathcal{O}(\kappa_{m,b}^{1/4})$) + smooth tail ($\mathcal{O}(\kappa_{m,b})$).
  - *$W_1$ for $m \ge 2$:* Avoid dominant-summand isolation and dyadic recursion ($\varepsilon^{-1/4}$ blowup); prove $\kappa_1(S_m/B_m) \le C\kappa_m$ directly.

## 5. Toy Experiments & Verified Boundary Checks

- Python checks in Round 2 verified $\operatorname{Var}(Y_r) = 1$ exact, $\Delta/\kappa_k^{k/4}$ ratios (`0.4669, 0.7764, 1.2159, 2.5516` for $k=1..4$), $W_1/\kappa_1^{1/2} \approx 0.8364$, and Pareto $\alpha=2.02$ up to $m=4096$ without counterexamples.

## 6. Promotion Plan for Step 1 (`paper-bootstrap`)

- **Suggested Paper Slug:** `2026-sharp-rotar-exponents`
- **Working English Title:** `Sharp Non-Asymptotic Exponents and Unified Random Rotar Central Limit Theorems`
- **Target Documentclass / Journal:** `amsart` (target journal: *Electronic Journal of Probability* / *Bernoulli*)
- **Recommended Lean 4 Tier:** `2` (Tier 3 for $Y_r$ algebra; Tier 2 for Bergström telescoping & $m=1$ tail-split; Tier 1 for main theorems)
- **Promote Command:**
  ```bash
  ~/.venv/bin/python shared/scripts/new_paper.py --from-idea "2026-sharp-rotar-exponents" --journal amsart --lean-tier 2
  ```
