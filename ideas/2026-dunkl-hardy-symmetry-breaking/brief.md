# Research Idea Brief: Symmetry Breaking and Sharp Thresholds for Weighted Dunkl Hardy Inequalities

- **Slug:** `2026-dunkl-hardy-symmetry-breaking`
- **Date initialized:** 2026-12-30
- **Domain:** Functional Inequalities, Harmonic Analysis (Dunkl Theory), Spectral Theory / PDEs (`MSC 2020: 26D10, 42B37, 46E35, 35A23`)
- **Seed Papers (in `tmp/`):**
  1. D. T. Nguyen, P. V. Nguyen, H. T. T. Pham, *Hardy inequalities with Bessel pair for Dunkl operator*, Adv. Nonlinear Stud. 25(4) (2025), 1127–1141 (`tmp/10.1515_ans-2023-0198.pdf`).
  2. F. Gesztesy, M. M. H. Pang, *Optimal power-weighted Hardy inequalities on finite intervals*, arXiv:2408.01884v1 (2024) (`tmp/2408.01884v1.pdf`).
  3. V. P. Anoop, S. Parui, *Improved fractional Hardy inequalities for Dunkl gradient*, Math. Inequal. Appl. 24(1) (2021), 129–155 (`tmp/mia-24-10.pdf`).

## Core Mathematical Hunch (Direction 1)

1. **Classical contrast:** For the classical Euclidean gradient $\nabla$, Duy–Lam–Lu (2022) proved a general symmetrization principle (Theorem F in Paper 1): for *every* radial weight $V \ge 0$ and arbitrary smooth $W$ on $(0, R)$,
   $$\int_{B_R} V(|x|)|\nabla u|^2\,dx \ge \int_{B_R} W(|x|)|u|^2\,dx \quad \forall u \in C_c^\infty(B_R \setminus \{0\})$$
   is equivalent to the same inequality for radial functions only—i.e., **symmetry breaking never occurs for first-order weighted Euclidean Hardy inequalities**.
2. **Dunkl restriction ($V' \le 0$):** In Paper 1 (Nguyen–Nguyen–Pham, ANS 2025), for the Dunkl gradient $\nabla_k = (T_1, \dots, T_N)$ associated with a root system $R \subset \mathbb{R}^N \setminus \{0\}$, reflection group $G$, multiplicity function $k \ge 0$, weight $h_k(x) = \prod_{\alpha \in R^+} |\langle \alpha, x\rangle|^{2k(\alpha)}$, and effective dimension $d_k = N + 2\gamma_k$ ($\gamma_k = \sum_{\alpha \in R^+} k(\alpha)$), the authors prove Bessel-pair Hardy inequalities (Theorem 1.1) and the symmetrization principle (Theorem 1.2) for general (non-$G$-invariant) functions $u \in C_c^\infty(B_R \setminus \{0\})$ **only under the monotonicity hypothesis $V' \le 0$** (e.g., $V(r) = r^{-2\varepsilon}$ with $\varepsilon \ge 0$).
3. **Why $V' > 0$ creates a genuinely new phenomenon:**
   Integrating by parts $\int V(|x|)|\nabla_k u|^2 d\mu_k$ produces a radial gradient term, a positive spherical $h$-harmonic angular term
   $$+\sum_{n=1}^\infty \sum_{i=1}^{d(n)} \int \frac{V(r)}{r^2}\lambda_n u_{n,i}(r)^2 r^{d_k-1}\,dr, \qquad \lambda_n = n(n + d_k - 2),$$
   and a nonlocal reflection defect term
   $$-\int \frac{V'(|x|)}{|x|} \sum_{\alpha \in R^+} k(\alpha) \bigl(u(x) - u(\sigma_\alpha x)\bigr) u(x)\,d\mu_k(x) = -\frac{1}{2}\int \frac{V'(|x|)}{|x|} \sum_{\alpha \in R^+} k(\alpha) \bigl(u(x) - u(\sigma_\alpha x)\bigr)^2\,d\mu_k(x).$$
   - When $V' \le 0$, the reflection defect is $\ge 0$ (Paper 1, Lemma 2.1), so angular modes only add positive energy.
   - When **$V' > 0$** (e.g., $V(r) = r^\alpha$, $\alpha > 0$), the reflection defect is **negative** on non-$G$-invariant modes ($n \ge 1$) and competes directly against the positive spherical $h$-harmonic energy $\frac{V(r)}{r^2}\lambda_n$!
   - Preliminary algebra suggests a **sharp phase transition / symmetry-breaking threshold** in the growth rate $r V'(r)/V(r)$ (or exponent $\alpha$ for $V(r) = r^\alpha$):
     - Below a critical threshold $\alpha \le \alpha_{\mathrm{crit}}(N, R, k)$, radial/Bessel-pair Hardy inequalities and the symmetrization principle **still hold** for all general functions (strictly extending Paper 1 to increasing weights $V' > 0$).
     - Above $\alpha_{\mathrm{crit}}(N, R, k)$, **first-order symmetry breaking occurs**: non-$G$-invariant $h$-harmonic modes strictly beat the radial energy!
   - **Fusion with Paper 2 (Gesztesy–Pang 2024):** On spherical shells $A_N(r_1, r_2) = \{r_1 < |x| < r_2\}$, the power weight $|x|^\alpha$ is smooth and bounded away from $0$ and $\infty$ for *all* $\alpha \in \mathbb{R}$, enabling exact sharp constants and attained extremizers in **both** the radial regime (matching $\frac{(2-\alpha-d_k)^2}{4} + \frac{\pi^2}{\ln^2(r_2/r_1)}$) and the symmetry-breaking regime!

## User Goals & Constraints

- Find and verify **at least 5 key related papers** (beyond the 3 seed PDFs) to map the exact state of the art and confirm novelty (check whether anyone has already noticed or studied $V' > 0$, Dunkl Hardy on spherical shells, Dunkl symmetry breaking, or Dunkl Hardy–Rellich / spectral reflection bounds).
- Build 3–4 clearly contrasted, high-impact, publishable sub-directions suitable for `Math_harness` (Python symbolic/numeric checks + Lean 4 Tier 2 core lemmas + multi-family adversarial refereeing).
- Target strong journals in Functional Analysis / PDE / Inequalities (e.g., *J. Funct. Anal.*, *Calc. Var. PDE*, *Adv. Nonlinear Stud.*, *J. Geom. Anal.*, *JMAA*).
