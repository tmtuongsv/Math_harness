# External Adversarial Review Pack — Research Blueprint (Step 0)

> **Instructions for the User:** Copy-paste or upload this entire file to an independent frontier model (e.g., Claude, GPT/o-series, DeepSeek) in a fresh chat with no prior context. It is 100% self-contained.

---

## SYSTEM / REFEREE PROMPT

You are acting as an **independent, adversarial Q1 probability referee and senior editor** (at the level of *Electronic Journal of Probability*, *Bernoulli*, *Stochastic Processes and their Applications*, or *Journal of Theoretical Probability*).

Below is a **research paper blueprint** (before full manuscript drafting) proposing a follow-up Q1 paper on sharp $k$-block phase transitions and subadditivity under the truncated Rotar functional. The authors want you to **try as hard as possible to break the blueprint right now**, before they invest weeks into writing the full paper and Lean 4 formalization.

Please audit this blueprint strictly along the following **5 mandatory dimensions** and do **not** be polite or vague:

1. **Mathematical Rigor & Hidden Bug Audit (Line-by-Line on Key Proof Sketches):**
   Carefully verify each proof sketch in Section B below. In particular, check:
   - **(a) Weight lower bound (`lem:W_lower_bound`):** Is $|W(u) - W(v)| \ge \frac{1}{6}|u-v|\max(w(u), w(v))$ true for *all* $u, v \in \mathbb{R}$, including opposite signs ($u < 0 < v$) and crossing $|x| = 1$? Check edge cases explicitly!
   - **(b) $W_1$ Rearrangement Proof (Theorem 1):** Check $\int |\Delta_k A(x)|\,dx \le 2^{k-1}\min_b|\delta_b|$, the layer-cake identity $\int_0^\infty p_b(t)^k\,dt = \int_0^1 k u^{k-1} f_b(u)\,du$, the lower bound on the increasing rearrangement $B_{b,*}(u) \ge \min(\frac{1}{4L_b^2}, 1)u^2$ (especially near $s = 1$ and $u = 1$), and the Reverse Hardy–Littlewood step. Are there any measurability, integrability, or boundary errors?
   - **(c) Zero-Log Uniform Tiling Proof (Theorem 2a):** Check $|F_{R_2}(x)| \le \int |D_1(u)|\,dP_2(x-u) + L_2 W_1(P_1,Q_1)$, the one-sided Lipschitz peak bound $M_l \le \sqrt{4 L_1(l) A_l} + \frac{2}{\delta_*}A_l$ across jumps of $D_1$, the mid-range $\sum_{2\le |l|\le 1/\delta_*}$ and tail $\sum_{|l|>1/\delta_*}$ Cauchy–Schwarz steps, and especially the asymmetric case $\kappa_1 \ll \kappa_2$ (does $L_2 W_1(P_1,Q_1)$ really stay $\le C(\kappa_1\kappa_2)^{1/4}$ when $\kappa_1 \le \kappa_2$?).
   - **(d) $k=4$ $\Delta \lesssim \tilde{\kappa}_{m,\mathrm{blk}}^{5/8}$ Breakthrough (Theorem 2b):** Check whether $\|F_{R_4} * \gamma_h\|_\infty \le \|F_{R_3}\|_{L^1}\cdot \|D_4 * \gamma_h'\|_\infty$ and $\|D_4 * \gamma_h'\|_\infty \lesssim \|D_4\|_\infty / h$ are completely rigorous (check sign/integration by parts and whether the smoothing error $\|F_{S_4} - F_{S_4}*\gamma_h\|_\infty$ or $\Delta \le \|(F_{S_4}-\Phi)*\gamma_h\|_\infty + C h$ holds with the right constant!).
   - **(e) Subadditivity & Lower Bound (Theorem 3):** Check `lem:gauss_contraction` (does $\theta_2$ truly cancel identically on $|y| \le \sqrt{\theta_2}$ and $|y| > \sqrt{\theta_2}$?), `lem:R2_kappa1`, the Bikelis (1966) truncation proof of $\kappa_1(S_m/B_m) \le C(\tilde{\kappa}_m + \sum \theta_j^{3/2})$, and the analytic lower bound $C_0 \ge 1 + 2\int_0^\infty w(x)x\phi(x)\,dx \approx 1.945197$.
2. **Novelty & Triviality Audit vs. Classical and Modern Literature:**
   - Could any of Theorems 1–3 be a trivial corollary of Mattner (2024), Jonas–Mattner (2025), Senatov (1998), Ul'yanov (1977), Rotar (1978/1982), Zolotarev (1976/1997), Rio (2009), Bobkov (2018), or Stein's method?
   - Is there any known classical theorem (pre-1990 Russian school or recent 2020–2026 papers) that already proves a similar $W_1$ early saturation at $k=3$ or subadditivity for truncated difference pseudomoments?
3. **Counterexample Hunting:**
   - Try to construct a concrete counterexample (skewed, heavy-tailed barely in $L^2$, atomic/lattice, extreme $\theta_{\min} \to 0$, or $\kappa_1 \ll \kappa_2$) to any part of Theorems 1, 2, or 3.
4. **Q1 Editorial & Positioning Assessment:**
   - Is this package strong enough for *EJP* / *Bernoulli* / *SPA* / *JTP*, given that universal $m$-independent subadditivity (in the intermediate regime $\tilde{\kappa}_m \ll \sum\theta_j^{3/2}$) and exact $\Delta$ exponents $3/4, 1$ at $k=3,4$ remain open?
   - What is the sharpest, most compelling framing (or missing lemma) that would elevate the paper from "solid" to "unquestionable Q1 accept"?
5. **Structured Verdict & Actionable Fix List:**
   - Give an explicit verdict: **`Proceed to Drafting`**, **`Revise Blueprint First`**, or **`Major Rethink Needed`**.
   - List every issue classified as **FATAL** (breaks a theorem), **MAJOR** (significant proof gap or novelty weakness), or **MINOR** (notation, constant, or exposition).

---

## SECTION A: BLUEPRINT OVERVIEW & MAIN THEOREMS

### 1. Setup & Definitions
Let $(\Omega, \mathcal{F}, \mathbb{P})$ carry independent mean-zero random variables $X_1, \dots, X_m$ ($m \ge 1$) with finite positive variances $\sigma_j^2 := \mathbb{E}[X_j^2] \in (0, \infty)$. **No third-moment and no Feller/infinitesimality condition are assumed.** Set:
- $S_m := \sum_{j=1}^m X_j$, $B_m^2 := \sum_{j=1}^m \sigma_j^2$, $\theta_j := \sigma_j^2/B_m^2$, $Y_j := X_j/B_m$, $G_j \sim \mathcal{N}(0, \theta_j)$, $Z \sim \mathcal{N}(0,1)$ with CDF $\Phi$ and density $\phi$.
- Metrics: $\Delta(U, V) := \sup_{x \in \mathbb{R}} |F_U(x) - F_V(x)|$, $W_1(U, V) := \int_{\mathbb{R}} |F_U(x) - F_V(x)|\,dx$.
- Truncated Rotar weight and functional:
  $$w(x) := x^2\mathbf{1}_{\{|x|\le 1\}} + |x|\mathbf{1}_{\{|x|>1\}}, \qquad W(x) := \int_0^x w(t)\,dt,$$
  $$\kappa_1(U, V) := \int_{\mathbb{R}} w(x)|F_U(x) - F_V(x)|\,dx, \qquad \tilde{\kappa}_m := \sum_{j=1}^m \kappa_1(Y_j, G_j).$$
  (Note: by Tonelli, $\kappa_1(X, Z) \le \int |x||F_X - \Phi|\,dx \le \frac{1}{2}(\mathbb{E}X^2 + \mathbb{E}Z^2) = 1$ for standardized $X$.)

- **Standing Assumption (A) ($k$-block variance partition):** For fixed $1 \le k \le m$ and $c_0 \in (0, 1/k]$, $\{1, \dots, m\} = I_1 \sqcup \dots \sqcup I_k$ with $\Theta_b := \sum_{j \in I_b} \theta_j \ge c_0 > 0$. Write $U_b := \sum_{j \in I_b} Y_j$ (law $P_b$), $\gamma_b := \mathcal{N}(0, \Theta_b)$ (law $Q_b$, density $q_b$ with $L_b := \|q_b\|_\infty = (2\pi\Theta_b)^{-1/2} \le (2\pi c_0)^{-1/2}$), $D_b := F_{U_b} - F_{\gamma_b}$, $\kappa_b := \kappa_1(U_b, \gamma_b)$, and
  $$\tilde{\kappa}_{m,\mathrm{blk}} := \sum_{b=1}^k \kappa_b, \qquad R_k := *_{b=1}^k (P_b - Q_b).$$

### 2. Context from Authors' Prior Submitted Paper (`2026-sharp-rotar-exponents`, TPMS)
In our prior submission, we proved:
- For $m = 1$: sharp minimax exponents $\Delta(X,Z) \lesssim \kappa_1(X,Z)^{1/4}$ and $W_1(X,Z) \le \sqrt{8}\kappa_1(X,Z)^{1/2}$, matched by the **local variance-matched Gaussian surgery** $Y_r := Z\mathbf{1}_{\{|Z|>2r\}} + \sigma_r \xi \mathbf{1}_{\{|Z|\le 2r\}}$ ($\sigma_r^2 = \mathbb{E}[Z^2 \mid |Z|\le 2r]$, $\xi \in \{\pm 1\}$ symmetric Rademacher), which has $\kappa_1(Y_r, Z) = \Theta(r^4)$, $\Delta(Y_r, Z) = \Theta(r)$, $W_1(Y_r, Z) = \Theta(r^2)$.
- For $k$ blocks under Assumption (A): via Bergström multilinear expansion + Esseen Fourier smoothing, $\Delta(S_m/B_m, Z) \le C(k,c_0)\tilde{\kappa}_m^{k/(3k+1)}$ (stuck strictly below $1/3$), while lower bounds via $Y_r^{\otimes k}$ and Rademacher arrays gave the upper ceiling $\gamma \le \min(k/4, 1)$.

### 3. Main Theorems of the New Blueprint

- **Theorem 1 (Complete Sharp $W_1$ $k$-Block Phase Transition — Early Saturation at $k = 3$):**
  Under Assumption (A), for every $k \ge 1$ and arbitrary $m \ge k$:
  1. *(Zero-log upper bounds):*
     $$W_1(S_m/B_m, Z) \le C_W(k, c_0)\,\tilde{\kappa}_{m,\mathrm{blk}}^{\min\!\left(\frac{k+1}{4},\, 1\right)}.$$
     Specifically, $\|F_{R_2}\|_{L^1} \le C(c_0)(\kappa_1\kappa_2)^{3/8}$ and $\|F_{R_3}\|_{L^1} \le 72\prod_{b=1}^3 (\max(4L_b^2,1)\kappa_b)^{1/3} \le C(c_0)\tilde{\kappa}_{m,\mathrm{blk}}$, saturating linearly at $k = 3$ (and $\|F_{R_k}\|_{L^1} \le 2^{k-3}\|F_{R_3}\|_{L^1}$ for $k \ge 4$).
  2. *(Matching lower bounds):* On $Y_r^{\otimes k}$ ($k=1,2,3$), $W_1(S_k/\sqrt{k}, Z) = \Theta(r^{k+1}) = \Theta(\tilde{\kappa}_k^{(k+1)/4})$; combined with i.i.d. Rademacher arrays ($k \ge 3$), no uniform exponent $\gamma > \min((k+1)/4, 1)$ can hold.
  3. *(Fourier $1/3$ obstruction for $W_1$):* Any Fourier/Plancherel $L^2$-smoothing bound using only $|\delta_b(t)| \le \min(2, (\frac{1}{2}|t|^3 + 2t^2)\tilde{\kappa}_{m,(b)})$ is trapped at $\tilde{\kappa}_m^{2k/(6k+1)} < \tilde{\kappa}_m^{1/3}$ for all $k \ge 1$.

- **Theorem 2 (Zero-Log $k=2$ Bilinear Key, $k=4$ Kolmogorov Breakthrough to $5/8$, and Lattice No-Go):**
  Under Assumption (A):
  1. *(Zero-log $k=2$ bilinear key):* $\|F_{R_2}\|_\infty \le C(c_0)(\kappa_1\kappa_2)^{1/4}$ (geometric mean, strictly sharper than Mattner 2024's arithmetic mean in $W_1$ when $\kappa_1 \ll \kappa_2$).
  2. *($k=4$ Kolmogorov breakthrough beyond $1/2$):* $\Delta(S_m/B_m, Z) \le C(c_0)\tilde{\kappa}_{m,\mathrm{blk}}^{5/8}$ (breaking both the $1/3$ Fourier barrier and the $1/2$ pure-$W_1$ barrier).
  3. *(Lattice No-Go Proposition):* On $h\mathbb{Z}$-discretizations of $\mathcal{N}(0,1/k)$, $W_1(P_b, Q_b) \asymp h$ and $\|F_{R_k}\|_\infty \asymp h$ for all $k \ge 1$, proving no pure $W_1$-based convolution inequality (like Mattner 2024) can exceed exponent $1/2$ for $k \ge 3$.

- **Theorem 3 (Subadditivity, Three-Regime Multi-Summand Block Lift, and Sharp Lower Bound $C_0 \ge 1.9452$):**
  1. *(Universal $m=2$ subadditivity, no $\theta_{\min}$ bound):* $\kappa_1(Y_1+Y_2, Z) \le C_{\mathrm{univ}}(\kappa_1(Y_1,G_1) + \kappa_1(Y_2,G_2))$.
  2. *(Zero-log Lyapunov-dominated subadditivity, arbitrary $m \ge 1$):* $\kappa_1(S_m/B_m, Z) \le C'_{\mathrm{univ}}(\tilde{\kappa}_m + \sum_{j=1}^m \theta_j^{3/2})$.
  3. *(Three-regime multi-summand lift):* $\tilde{\kappa}_{m,\mathrm{blk}} \le C\tilde{\kappa}_m$ holds uniformly in $m$ in: (i) bounded block sizes $|I_b| \le M$ (arbitrary non-Feller, no $\theta_{\min}$), (ii) Lyapunov/Feller-dominated blocks ($\sum_{j\in I_b}\theta_j^{3/2} \le C_1\tilde{\kappa}_{m,(b)}$), and (iii) hybrid blocks ($|\mathcal{N}_b| \le M$ non-Feller + arbitrary Feller sub-block $\mathcal{F}_b$).
  4. *(Sharp analytic lower bound & $\zeta_{2,3}$ contrast):* $C_0 \ge C_{\mathrm{gauss}} \ge 1 + 2\int_0^\infty w(x)x\phi(x)\,dx \approx 1.945197$ (already at $m=2$), disproving $C_0 = 1$, whereas $\zeta_{2,3}(S_m/B_m, Z) \le 2\tilde{\kappa}_m$ holds with constant $1$ for all $m \ge 1$.

---

## SECTION B: FULL KEY PROOF SKETCHES TO AUDIT

### Sketch 1 — Theorem 1 ($W_1$ Rearrangement Proof, All $k \ge 1$)
Let $(U_b, V_b)$ ($b=1,\dots,k$) be independent comonotone (quantile) couplings of $(P_b, Q_b)$, $\delta_b := U_b - V_b$, and $p_b(t) := \mathbb{P}(|\delta_b| > t)$. Define the $k$-th finite difference
$$\Delta_k A(x) := \sum_{\epsilon \in \{0,1\}^k} (-1)^{|\epsilon|} \mathbf{1}_{\sum_{b=1}^k W_b(\epsilon_b) \le x}, \qquad W_b(0)=U_b,\; W_b(1)=V_b,$$
so $F_{R_k}(x) = \mathbb{E}[\Delta_k A(x)]$.
- **Step 1 (`lem:deltak_support_L1`):** Pairing $\epsilon_{b^*} \in \{0,1\}$ for $b^* := \arg\min_b |\delta_b|$ writes $|\Delta_k A(x)|$ as a sum of at most $2^{k-1}$ indicators of intervals of length $\min_b|\delta_b|$. Integrating in $x$ and applying Hölder's inequality:
  $$\|F_{R_k}\|_{L^1} \le 2^{k-1}\mathbb{E}[\min(|\delta_1|,\dots,|\delta_k|)] = 2^{k-1}\int_0^\infty \prod_{b=1}^k p_b(t)\,dt \le 2^{k-1}\prod_{b=1}^k \left(\int_0^\infty p_b(t)^k\,dt\right)^{1/k}.$$
- **Step 2 (`lem:W_lower_bound`):** Claim: for $W(x) = \int_0^x w(t)\,dt$ and ALL $u, v \in \mathbb{R}$,
  $$|W(u) - W(v)| \ge \frac{1}{6}|u - v|\max(w(u), w(v)) \ge \frac{1}{6}|u - v|w(v).$$
  By the Vallender/quantile-coupling identity, $\mathbb{E}|W(U_b) - W(V_b)| = \int_{\mathbb{R}} w(x)|F_{U_b}(x) - F_{V_b}(x)|\,dx = \kappa_b$, hence $\mathbb{E}[|\delta_b|w(V_b)] \le 6\kappa_b$.
- **Step 3 (Reverse Hardy–Littlewood Rearrangement):** Let $f_b(u) := |\delta_b|^*(u)$ be the decreasing rearrangement of $|\delta_b|$ on $(0,1)$, and $B_{b,*}(u)$ the increasing rearrangement of $w(V_b)$.
  - Since $V_b$ has density $\le L_b$, for $s \in [0, 1]$ we have $\mathbb{P}(w(V_b) \le s) = \mathbb{P}(|V_b| \le \sqrt{s}) \le 2L_b\sqrt{s}$, so $B_{b,*}(u) \ge \min\!\left(\frac{1}{4L_b^2}, 1\right)u^2$ for all $u \in [0,1]$.
  - By Reverse Hardy–Littlewood: $6\kappa_b \ge \mathbb{E}[|\delta_b|w(V_b)] \ge \int_0^1 f_b(u) B_{b,*}(u)\,du \ge \min\!\left(\frac{1}{4L_b^2}, 1\right)\int_0^1 u^2 f_b(u)\,du$.
  - By Fubini / layer-cake: $\int_0^\infty p_b(t)^k\,dt = \int_0^1 k u^{k-1} f_b(u)\,du$.
  - **For $k = 3$:** $\int_0^\infty p_b(t)^3\,dt = 3\int_0^1 u^2 f_b(u)\,du \le 18\max(4L_b^2, 1)\kappa_b$, giving $\|F_{R_3}\|_{L^1} \le 72 \prod_{b=1}^3 (\max(4L_b^2,1)\kappa_b)^{1/3}$.
  - **For $k = 2$:** Cauchy–Schwarz between $\int_0^1 f_b = W_1(P_b,Q_b) \lesssim L_b^{1/2}\kappa_b^{1/2}$ and $\int_0^1 u^2 f_b \lesssim \max(4L_b^2,1)\kappa_b$ gives $\int_0^\infty p_b(t)^2\,dt = 2\int_0^1 u f_b\,du \lesssim \kappa_b^{3/4}$, hence $\|F_{R_2}\|_{L^1} \le C(c_0)(\kappa_1\kappa_2)^{3/8}$.
  - **Proper subsets $A \subsetneq \{1,\dots,k\}$ in Bergström expansion:** For each proper subset, at least one Gaussian $\gamma_{b_1}$ ($\Theta_{b_1} \ge c_0$) remains; using $\int D_b = \int y D_b = 0$ and Taylor expansion of $q_{b_1}$ gives $\|D_b * q_{b_1}\|_{L^1} \le C(c_0)\kappa_b$, so all proper subsets contribute $O(\tilde{\kappa}_{m,\mathrm{blk}})$.

### Sketch 2 — Theorem 2a (Zero-Log Uniform Tiling for $\|F_{R_2}\|_\infty \le C(c_0)(\kappa_1\kappa_2)^{1/4}$)
Assume WLOG $\kappa_1 \le \kappa_2$ and $\delta_* := \|D_2\|_\infty / L_2 \le 1/2$ (otherwise $\kappa_2 \gtrsim L_2$ and $\|F_{R_2}\|_\infty \le 2\|D_1\|_\infty \lesssim \kappa_1^{1/4} \lesssim (\kappa_1\kappa_2)^{1/4}$). Fix $x \in \mathbb{R}$.
Write $|F_{R_2}(x)| \le \int_{\mathbb{R}} |D_1(u)|\,dP_2(x-u) + L_2 W_1(P_1,Q_1)$, where $L_2 W_1(P_1,Q_1) \lesssim L_2 L_1^{1/2}\kappa_1^{1/2} \le L_2 L_1^{1/2}(\kappa_1\kappa_2)^{1/4}$ (since $\kappa_1 \le \kappa_2$).
- **Core $|u| \le 2\delta_*$:** $P_2([x-2\delta_*, x+2\delta_*]) \le 2\|D_2\|_\infty + 4L_2\delta_* = 6\|D_2\|_\infty$, so the core integral is $\le 6\|D_1\|_\infty\|D_2\|_\infty \le C(L_1L_2)^{3/4}(\kappa_1\kappa_2)^{1/4}$.
- **Outer region $|u| > 2\delta_*$:** Tile by $I_l = [l\delta_*, (l+1)\delta_*]$ ($|l| \ge 2$). On each $I_l$, $P_2(x-I_l) \le 2\|D_2\|_\infty + L_2\delta_* = 3\|D_2\|_\infty$. Let $A_l := \int_{I_{l-1}\cup I_l\cup I_{l+1}}|D_1(u)|\,du$ and $L_1(l) := \sup_{I_{l-1}\cup I_l\cup I_{l+1}} q_1(u)$. Since $D_1'(u) \ge -q_1(u)$ (even across upward jumps of $F_{U_1}$), $M_l := \sup_{I_l}|D_1| \le \sqrt{4 L_1(l) A_l} + \frac{2}{\delta_*}A_l$. Summing $3\|D_2\|_\infty M_l$ (with $\|D_2\|_\infty/\delta_* = L_2$):
  $$\sum_{|l|\ge 2} 3\|D_2\|_\infty M_l \le 6\|D_2\|_\infty \sum_{|l|\ge 2}\sqrt{L_1(l)A_l} + 18 L_2 W_1(P_1,Q_1).$$
  - For $2 \le |l| \le 1/\delta_*$: $w(u) \ge ((|l|-1)\delta_*)^2$ on $I_{l-1}\cup I_l\cup I_{l+1}$ and $L_1(l) \le L_1$, so Cauchy–Schwarz gives $\sum \sqrt{L_1(l)A_l} \le \sqrt{L_1}\sqrt{3\kappa_1}\big(\frac{2}{\delta_*^2}\sum_{n\ge 1} n^{-2}\big)^{1/2} = \frac{\pi\sqrt{L_1\kappa_1}}{\delta_*}$. Multiplying by $6\|D_2\|_\infty$ cancels $\delta_*$ to give $6\pi L_2\sqrt{L_1}\kappa_1^{1/2} \le 6\pi L_2\sqrt{L_1}(\kappa_1\kappa_2)^{1/4}$.
  - For $|l| > 1/\delta_*$: $w(u) \ge 1$ so $A_l \le \int w|D_1|$, and $\sum_{|l|>1/\delta_*} L_1(l) \le \frac{2}{\delta_*}\int_{|x|\ge 1/2} q_1(x)\,dx \le \frac{2}{\delta_*}$, so Cauchy–Schwarz gives $\le \sqrt{3\kappa_1}\sqrt{2/\delta_*} \le \sqrt{6\kappa_1}/\delta_*$ (as $\delta_* \le 1/2$), multiplying by $6\|D_2\|_\infty$ to give $6\sqrt{6}L_2\kappa_1^{1/2}$.

### Sketch 3 — Theorem 2b ($k=4$ Kolmogorov $5/8$ Bound)
Using standard Gaussian smoothing $\Delta(S_4, Z) \le \|(F_{S_4} - \Phi)*\gamma_h\|_\infty + C h$ ($h > 0$), all proper subsets $A \subsetneq \{1,2,3,4\}$ contribute $O(\tilde{\kappa}_{m,\mathrm{blk}})$, and for $R_4 = R_3 * (P_4 - Q_4)$:
$$\|F_{R_4} * \gamma_h\|_\infty = \|F_{R_3} * (D_4 * \gamma_h')\|_\infty \le \|F_{R_3}\|_{L^1}\,\|D_4 * \gamma_h'\|_\infty \le C(c_0)\tilde{\kappa}_{m,\mathrm{blk}} \cdot \frac{2\|D_4\|_\infty}{\sqrt{2\pi}\,h} \le \frac{C'(c_0)\tilde{\kappa}_{m,\mathrm{blk}}^{5/4}}{h}.$$
Balancing $h$ against $\tilde{\kappa}_{m,\mathrm{blk}}^{5/4}/h$ at $h = \tilde{\kappa}_{m,\mathrm{blk}}^{5/8}$ yields $\Delta(S_4, Z) \le C''(c_0)\tilde{\kappa}_{m,\mathrm{blk}}^{5/8}$.

### Sketch 4 — Theorem 3 (Subadditivity & Analytic Lower Bound)
1. **Scale-Invariant Gaussian Contraction (`lem:gauss_contraction`):** For any $\theta_1 + \theta_2 = 1$, using $\int D_1 = \int y D_1 = 0$, write $(D_1*q_2)(x) = \int D_1(y)(q_2(x-y) - q_2(x) + y q_2'(x))\,dy$. Splitting $|y| \le \sqrt{\theta_2}$ (Taylor order 2: $\frac{y^2}{2}\int x^2 \sup_{|t|\le\sqrt{\theta_2}}|q_2''(x-t)|\,dx = \frac{y^2}{2}\int u^2\sup_{|s|\le 1}|\phi''(u-s)|\,du = C_1 w(y)$, $\theta_2$ cancels!) and $|y| > \sqrt{\theta_2}$ (using $w(x+y) \le 2(w(x)+w(y))$ and $\theta_2 \le w(y)$) yields $\int w(x)|(D_1*q_2)(x)|\,dx \le C_{\mathrm{univ}}\kappa_1(Y_1, G_1)$ independent of $\theta_2$.
2. **$m=2$ Remainder (`lem:R2_kappa1`):** On $|\Delta_2 A(x)|$ (two intervals of length $\min(|\delta_1|,|\delta_2|)$), $w(x_1+x_2) \le 2(w(x_1)+w(x_2))$ and `lem:W_lower_bound` give $\int w|F_{R_2}|\,dx \le 48(\kappa_1(Y_1,G_1)+\kappa_1(Y_2,G_2))$.
3. **Zero-Log Lyapunov-Dominated Subadditivity (arbitrary $m \ge 1$):** Set $\psi(x) = |x|^3\mathbf{1}_{|x|\le 1} + x^2\mathbf{1}_{|x|>1}$ ($|\psi'| \le 3w$), so $L_m := \sum_j \mathbb{E}[\psi(Y_j)] \le 3\tilde{\kappa}_m + \sqrt{8/\pi}\sum_j \theta_j^{3/2}$. Truncate $\bar{Y}_j = Y_j\mathbf{1}_{|Y_j|\le 1}$, bound $\int |x||F_S - F_{\bar{S}}|\,dx \le \frac{1}{2}(\mathbb{E}[S^2\mathbf{1}_E] + \mathbb{E}[\bar{S}^2\mathbf{1}_E]) \le 2\sum_j \mathbb{E}[Y_j^2\mathbf{1}_{|Y_j|>1}]$ via Tonelli + union bound, and apply **Bikelis (1966)** non-uniform Berry–Esseen $|F_{(\bar{S}-\bar{\mu})/\bar{\sigma}}(u) - \Phi(u)| \le C(1+|u|)^{-3}\sum_j \mathbb{E}|\bar{Y}_j|^3$ (integrable against $|u|$ with zero log!).
4. **Analytic Lower Bound $C_0 \ge 1.945197$ ($m=2$):** Take $Y_1 \sim \mathcal{N}(0, 1-\varepsilon)$ ($\kappa_1(Y_1,G_1)=0$) and $Y_2 = \sqrt{\varepsilon}\,X_2$ with $X_2 \sim \mathrm{SkewBern}(q)$. Letting $q \to 0$ first gives $\tilde{\kappa}_2 \to \frac{\varepsilon}{2} + O(\varepsilon^{3/2})$ while $\kappa_1(S_2, Z) \to \frac{\varepsilon}{2} + \varepsilon\int_0^\infty w(x)x\phi(x)\,dx + o(\varepsilon)$; letting $\varepsilon \to 0$ gives $C_0 \ge C_{\mathrm{gauss}} \ge 1 + 2\int_0^\infty w(x)x\phi(x)\,dx \approx 1.945197$.

---

## END OF BLUEPRINT — PLEASE DELIVER YOUR ADVERSARIAL REVIEW
