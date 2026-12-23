# Research Idea Brief: Sharp k-Block Phase Transitions and Subadditivity under the Truncated Rotar Functional

- **Idea Slug:** `2026-rotar-kblock-phase-transition`
- **Created:** `2026-12-23`
- **Status:** `promoted` (`exploring` | `blueprint-ready` | `promoted` | `parked`) — promoted to `papers/2026-rotar-kblock-phase-transition/` on 2026-12-23

---

## 1. Raw Seed Idea (User Input & Context)

> Follow-up Q1-targeted paper closing the core open problems explicitly left in our submitted TPMS manuscript *"Sharp Non-Asymptotic Interpolation Exponents under the Truncated Rotar Functional"* (`papers/2026-sharp-rotar-exponents`, which itself followed our VMSTA/MSTA paper `papers/2026-random-rotar-trotter`).

- **Setup:** Let $X_1, \dots, X_m$ ($m \ge 1$) be independent mean-zero random variables with finite positive variances $\sigma_j^2 \in (0, \infty)$ (no third-moment or Feller condition assumed), $S_m = \sum_{j=1}^m X_j$, $B_m^2 = \sum_{j=1}^m \sigma_j^2$, $\theta_j = \sigma_j^2/B_m^2$. With $w(x) = x^2\mathbf{1}_{\{|x|\le 1\}} + |x|\mathbf{1}_{\{|x|>1\}}$, define
  $$\kappa_1(X) := \int_{\mathbb{R}} w(x)|F_X(x) - \Phi(x)|\,dx \quad (X \in \mathcal{S}_2),$$
  and for $Y_j = X_j/B_m$ ($\operatorname{Var}(Y_j) = \theta_j$), $D_j(x) = F_{Y_j}(x) - \Phi(x/\sqrt{\theta_j})$,
  $$\tilde{\kappa}_m := \sum_{j=1}^m \tilde{\kappa}_{m,j}, \qquad \tilde{\kappa}_{m,j} := \int_{\mathbb{R}} w(x)|D_j(x)|\,dx.$$
  Under Assumption (A), $\{1, \dots, m\}$ admits a $k$-block partition $I_1, \dots, I_k$ with $\Theta_b = \sum_{j \in I_b} \theta_j \ge c_0 > 0$.

- **Core Open Problems to Attack:**
  1. **Closing `conj:k_block_phase` (Kolmogorov $k$-block phase transition):** In `2026-sharp-rotar-exponents`, Fourier/Esseen smoothing on the Bergström multilinear expansion reached only $\Delta(S_m/B_m, Z) \le C(k, c_0)\tilde{\kappa}_m^{\frac{k}{3k+1}}$ (stuck strictly below $1/3$), whereas the lower bound via $k$ copies of local variance-matched Gaussian surgery $Y_r$ and Rademacher arrays gives ceiling $\min(k/4, 1)$. All terms $S \subsetneq \{1,\dots,k\}$ in the Bergström expansion are already $O(\tilde{\kappa}_m)$; the entire bottleneck is the Gaussian-free $k$-fold convolution remainder $R_k = *_{b=1}^k (\nu_b - \gamma_b)$.
  2. **Parallel $k$-block phase transition for Wasserstein-$1$ ($W_1$):** Preliminary semi-analytic experiments (`experiments/test_k2_rotar.py`, `experiments/test_k2_adversarial.py`) revealed that on $Y_r^{\otimes k}$, $W_1(S_k/\sqrt{k}, Z) \asymp r^{k+1} = \tilde{\kappa}_k^{(k+1)/4}$ (`W1(R2)/ktilde^{3/4} -> 1.1600` for $k=2$), suggesting a parallel quantized exponent ladder:
     $$\alpha^*(k) = \min\!\left(\frac{k}{4},\, 1\right) \text{ for } \Delta, \qquad \beta^*(k) = \min\!\left(\frac{k+1}{4},\, 1\right) \text{ for } W_1$$
     (so $W_1$ saturates to linear $O(\tilde{\kappa}_m)$ already at $k = 3$ blocks!).
  3. **Bilinear $k=2$ convolution key & Subadditivity of $\tilde{\kappa}_m$:**
     - Numerical tests strongly support the sharper bilinear remainder bound $\|F_{R_2}\|_\infty \le C(\tilde{\kappa}_{2,1}\tilde{\kappa}_{2,2})^{1/4}$ (max observed `1.096` on $Y_r+Y_r$, `0.630` on strongly asymmetric $r_1/r_2=20$, `1.448` across 400 adversarial discrete pairs).
     - Numerical tests also support the open subadditivity inequality $\kappa_1(S_m/B_m) \le C_0 \tilde{\kappa}_m$ (`max = 1.0722` across 400 adversarial pairs, decreasing from `1.000` to `0.616` on i.i.d. Rademacher $m=1\dots 64$, and $\le 0.16$ on resonant cross-location surgery $Y_1(0) + Y_2(0.8)$ with $d_2 = r_1^2$).

## 2. Scope, Preferences & Constraints

- **Subfield / Setting:** Pure probability theory — non-classical CLTs, non-Feller independent arrays, real-space convolution inequalities for signed measures / pseudomoments, sharp non-asymptotic rates in $\Delta$ and $W_1$.
- **Desired Outcome:** Publishable in a **Q1 probability journal** (e.g., *Electronic Journal of Probability*, *Bernoulli*, *Stochastic Processes and their Applications*, *Journal of Theoretical Probability*, *Probability Theory and Related Fields*).
- **Target Verification Level:** Heavy Python symbolic/numeric/adversarial verification (`numpy`, `scipy`, `mpmath`) in `experiments/`; **lightweight Lean 4** (Tier 1–2 selective for algebraic/combinatorial inequalities and parameter balancing only — do not force Tier 3 on signed-measure convolutions).
- **Out of Scope:** Repeating the Esseen-smoothing $k/(3k+1)$ bound already submitted in `2026-sharp-rotar-exponents`.
