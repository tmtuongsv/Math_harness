# Paper Blueprint: Sharp $k$-Block Phase Transitions in Wasserstein-$1$ and Kolmogorov Distances under the Truncated Rotar Functional

- **Idea Slug:** `2026-rotar-kblock-phase-transition`
- **Last Updated:** `2026-12-23` (v2 — revised after 2 independent external blueprint reviews)
- **Status:** `promoted` (`draft` | `approved` | `promoted`) — promoted to `papers/2026-rotar-kblock-phase-transition/` on 2026-12-23

---

## 1. Core Research Question & Verified Literature Gap

- **Problem statement:** For independent mean-zero random variables $X_1, \dots, X_m$ ($m \ge 1$) with finite positive variances $\sigma_j^2 := \mathbb{E}[X_j^2] \in (0, \infty)$ (no third-moment and no Feller/infinitesimality condition assumed), set $S_m := \sum_{j=1}^m X_j$, $B_m^2 := \sum_{j=1}^m \sigma_j^2$, $\theta_j := \sigma_j^2/B_m^2$, $Y_j := X_j/B_m$, $G_j \sim \mathcal{N}(0,\theta_j)$, and define the truncated Rotar functional
  $$\kappa_1(U, V) := \int_{\mathbb{R}} w(x)|F_U(x) - F_V(x)|\,dx, \qquad w(x) := x^2\mathbf{1}_{\{|x|\le 1\}} + |x|\mathbf{1}_{\{|x|>1\}},$$
  $$\tilde{\kappa}_m := \sum_{j=1}^m \kappa_1(Y_j, G_j).$$
  Under Standing Assumption (A) (a $k$-block variance partition $\{1,\dots,m\} = I_1 \sqcup \dots \sqcup I_k$ with $\Theta_b := \sum_{j\in I_b}\theta_j \ge c_0 > 0$), write $U_b := \sum_{j\in I_b} Y_j$ (law $P_b$), $\gamma_b := \mathcal{N}(0,\Theta_b)$ (law $Q_b$, density $q_b$, $L_b := \|q_b\|_\infty = (2\pi\Theta_b)^{-1/2}$), $D_b := F_{U_b} - F_{\gamma_b}$, $\kappa_b := \kappa_1(U_b, \gamma_b)$, $\tilde{\kappa}_{m,\mathrm{blk}} := \sum_{b=1}^k \kappa_b$, and $R_k := *_{b=1}^k (P_b - Q_b)$.

  We determine:
  1. **Headline 1 (Complete $W_1$ Phase Transition):** The exact sharp-exponent ladder in $1$-Wasserstein distance $W_1(S_m/B_m, Z) \lesssim \tilde{\kappa}_{m,\mathrm{blk}}^{\min((k+1)/4, 1)}$ for all $k \ge 1$, establishing **early linear saturation already at $k = 3$ blocks** (with no third moment and no Feller condition).
  2. **Headline 2 (Kolmogorov Bounds Beyond the Mattner $1/2$ Ceiling):** Explicitly acknowledging the baseline corollary of Mattner (2024, Thm. 3.2) that yields $\Delta(S_m/B_m, Z) \le C(k,c_0)\tilde{\kappa}_{m,\mathrm{blk}}^{1/2}$ for all $k \ge 2$, we prove: (i) a zero-log **bilinear geometric-mean** $k=2$ remainder bound $\|F_{R_2}\|_\infty \le C(c_0)(\kappa_1\kappa_2)^{1/4}$, (ii) a $k=4$ breakthrough $\Delta(S_m/B_m, Z) \le C(c_0)\tilde{\kappa}_{m,\mathrm{blk}}^{5/8}$ strictly surpassing both the $1/3$ Fourier barrier and the $1/2$ pure-$W_1$ ceiling, and (iii) a Lattice No-Go proposition proving no pure $W_1$-based inequality can exceed total degree $1$ in $W_1$.
  3. **Headline 3 (Subadditivity & Multi-Summand Block Lift):** Universal $m=2$ subadditivity (no $\theta_{\min}$ lower bound), zero-log Lyapunov-dominated subadditivity for arbitrary $m \ge 1$, three-regime lifting $\tilde{\kappa}_{m,\mathrm{blk}} \le C\tilde{\kappa}_m$, and the sharp analytic lower bound $C_0 \ge C_{\mathrm{gauss}} \ge 1.945197$ (disproving $C_0 = 1$).

- **Closest prior results (verified via OpenAlex & arXiv APIs):**
  - **Mattner (2024)**, *Theory Probab. Math. Statist.* 111, 45–122 (`doi:10.1090/tpms/1217`, `arXiv:2210.04060v4`): Theorem 3.2 proves $\Delta(P_1*P_2, Q_1*Q_2) \le (\sqrt{L_2 W_1(P_1,Q_1)} + \sqrt{L_1 W_1(P_2,Q_2)})^2$ (and Lemma 4.5 gives $\sqrt{L_1 L_2 W_1 W_2}$ under stochastic ordering). **Explicit baseline corollary:** Grouping any $k \ge 2$ blocks into two groups and using subadditivity of $W_1$ plus $W_1(P_b,Q_b) \lesssim \kappa_b^{1/2}$ immediately yields $\Delta(S_m/B_m, Z) \le C(k,c_0)\tilde{\kappa}_{m,\mathrm{blk}}^{1/2}$ (sharp at $k=2$). We position Mattner's corollary explicitly as the baseline and prove what Mattner cannot reach: the $W_1$ ladder ($3/4$ at $k=2$, linear $1$ at $k=3$), the unconditional geometric-mean bilinear bound $\|F_{R_2}\|_\infty \lesssim (\kappa_1\kappa_2)^{1/4}$ (without stochastic ordering), and the $5/8 > 1/2$ Kolmogorov bound at $k=4$.
  - **Jonas & Mattner (2025)**, *TPMS* (`doi:10.1090/tpms/1245`, `arXiv:2503.06653v4`): flags an auxiliary convolution inequality in **Senatov (1980)** as **wrong** (do not cite Senatov 1980 as a black box).
  - **Senatov (1998)** (`doi:10.1515/9783110933666`), **Ul'yanov (1977)** (`doi:10.1137/1121033`), **Rotar (1975–1982)** (`doi:10.1137/1122088`, `doi:10.1137/1123004`), **Zolotarev (1976–1997)** (`doi:10.1515/9783110936537`), **Rio (2009)** (`doi:10.1214/08-aihp187`), **Bobkov (2018)** (`doi:10.1007/s00440-017-0756-2`), **Bobkov & Götze (2026)** (`doi:10.1214/26-ejp1491`), **Gaunt & Li (2023)** (`doi:10.1016/j.jmaa.2022.126985`), **Bikelis (1966)**.

- **Terminology hygiene (per external review):** Always distinguish **sharp exponent** (optimal power of $\tilde{\kappa}$), **sharp constant** (optimal prefactor), and **uniform sharpness** (uniform in $m$, block sizes, and variance profiles).

---

## 2. Target Main Theorems & Revised Proof Architecture

### Explicit Definitions to Include in Section 2 of the Manuscript
- $\zeta_{2,3}(U, V) := \sup\{|\mathbb{E}[g(U) - g(V)]| : g \in C^2(\mathbb{R}),\; \|g''\|_\infty \le 1,\; \|g'''\|_\infty \le 1\}$ (truncated Zolotarev IPM).
- $C_{\mathrm{gauss}} := \sup_{\theta_1 + \theta_2 = 1,\, Y_1 \in \mathcal{S}_2(\theta_1)} \frac{\int w(x)|(D_1 * q_2)(x)|\,dx}{\kappa_1(Y_1, G_1)}$ (sharp Gaussian contraction constant).
- Standardized `SkewBern(q)` ($q \in (0,1)$): $\mathbb{P}(X = \sqrt{(1-q)/q}) = q$, $\mathbb{P}(X = -\sqrt{q/(1-q)}) = 1-q$ ($\mathbb{E}X = 0$, $\operatorname{Var}(X) = 1$).

### Theorem 1 (Complete Sharp-Exponent $W_1$ $k$-Block Phase Transition — Early Saturation at $k=3$)
Under Assumption (A), for every $k \ge 1$ and arbitrary $m \ge k$:
1. *(Zero-log upper bounds with explicit constants):*
   $$W_1(S_m/B_m, Z) \le C_W(k, c_0)\,\tilde{\kappa}_{m,\mathrm{blk}}^{\min\!\left(\frac{k+1}{4},\, 1\right)}.$$
   In particular, $\|F_{R_2}\|_{L^1} \le C(c_0)(\kappa_1\kappa_2)^{3/8}$ and $\|F_{R_3}\|_{L^1} \le C_3 \prod_{b=1}^3 (\max(4L_b^2,1)\kappa_b)^{1/3} \le C(c_0)\tilde{\kappa}_{m,\mathrm{blk}}$ ($C_3 = 72$ with `lem:W_lower_bound` constant $1/6$, or $C_3 = 48$ if sharpened to $1/4$!), and $\|F_{R_k}\|_{L^1} \le 2^{k-3}\|F_{R_3}\|_{L^1}$ for $k \ge 4$.
2. *(Matching lower bounds — sharp exponent):* Detailed asymptotic computation on $Y_r^{\otimes k}$ ($k=1,2,3$) proves $W_1(S_k/\sqrt{k}, Z) = \Theta(r^{k+1}) = \Theta(\tilde{\kappa}_k^{(k+1)/4})$; combined with i.i.d. Rademacher arrays ($k \ge 3$), no uniform exponent $\gamma > \min((k+1)/4, 1)$ can hold.
3. *(Remark — not a Theorem — on Fourier/Plancherel $1/3$ barrier):* Record cleanly as a Remark that the standard $L^2$-Plancherel smoothing method using only $|\delta_b(t)| \le \min(2, (\frac{1}{2}|t|^3 + 2t^2)\tilde{\kappa}_{m,(b)})$ yields exponent $\frac{2k}{6k+1} < \frac{1}{3}$ for all $k \ge 1$.

### Theorem 2 (Kolmogorov Bounds Beyond Mattner's $1/2$ Ceiling)
Baseline context (Proposition / Corollary of Mattner 2024, Thm. 3.2): $\Delta(S_m/B_m, Z) \le C(k,c_0)\tilde{\kappa}_{m,\mathrm{blk}}^{1/2}$ for all $k \ge 2$ (sharp exponent at $k=2$). Our new results beyond Mattner:
1. *(Zero-log $k=2$ unconditional bilinear key):* $\|F_{R_2}\|_\infty \le C(c_0)(\kappa_1\kappa_2)^{1/4}$ (geometric mean, without Mattner Lemma 4.5's stochastic-ordering hypothesis).
   - **Revised Uniform Tiling Proof (fixes S1 & S2 from external review):**
     - Handle $\delta_* := \|D_2\|_\infty / L_2 > 1/4$ directly via the trivial bound $\|F_{R_2}\|_\infty \le 2\|D_1\|_\infty \lesssim (\kappa_1\kappa_2)^{1/4}$.
     - Assume $\delta_* \le 1/4$ and $\kappa_1 \le \kappa_2$. Core $|u| \le 2\delta_*$ covers $I_{-2}, I_{-1}, I_0, I_1$.
     - Outer tiling sums strictly over **$l \ge 2$ and $l \le -3$**:
       - *Mid-range* ($2 \le l \le \lfloor 1/\delta_* \rfloor$ and $-\lfloor 1/\delta_* \rfloor \le l \le -3$): on $I_{l-1}\cup I_l\cup I_{l+1}$, $\min |u| = (l-1)\delta_*$ for $l \ge 2$ and $(-l-2)\delta_*$ for $l \le -3$, so $\sum 1/\min w = \delta_*^{-2}(\sum_{n\ge 1} n^{-2} + \sum_{n\ge 1} n^{-2}) = \frac{\pi^2}{3\delta_*^2}$ (zero touch of $0$, exact $\pi$ constant preserved!).
       - *Tail* ($|l| > 1/\delta_*$): since $\delta_* \le 1/4$, every $u \in I_{l-1}\cup I_l\cup I_{l+1}$ satisfies $|u| \ge 1 - 2\delta_* \ge 1/2$, hence $w(u) \ge 1/4$ uniformly (replacing the faulty "$w(u) \ge 1$").
2. *($k=4$ Kolmogorov breakthrough to $5/8 > 1/2$):* $\Delta(S_m/B_m, Z) \le C(c_0)\tilde{\kappa}_{m,\mathrm{blk}}^{5/8}$.
   - **Revised Proof (fixes S3):** State and prove the exact Gaussian smoothing inequality $\Delta(F, \Phi) \le C_1\|(F-\Phi)*\gamma_h\|_\infty + C_2 h$ (with explicit $C_1, C_2$ and $h$ = standard deviation) and justify $F_{R_4}*\gamma_h = F_{R_3}*(D_4*\gamma_h')$ rigorously via Lebesgue–Stieltjes integration by parts for arbitrary (possibly atomic) $P_4$.
3. *(Lattice No-Go Proposition — fixes M4):* On mean-zero, variance-$\Theta_b$ $h\mathbb{Z}$-lattice discretizations of $\mathcal{N}(0, \Theta_b)$, $W_1(P_b, Q_b) \asymp h$ and $\|F_{R_k}\|_\infty \asymp h$ for all $k \ge 1$. Therefore no convolution inequality bounded purely in terms of $W_1(P_b, Q_b)$ can have total degree $> 1$ in $W_1$ (and hence, when combined with $W_1 \lesssim \kappa^{1/2}$, cannot surpass exponent $1/2$ in $\tilde{\kappa}_{m,\mathrm{blk}}$).

### Theorem 3 (Subadditivity, Multi-Summand Block Lift, and Sharp Lower Bound $C_0 \ge 1.9452$)
1. *(Universal $m=2$ subadditivity, no $\theta_{\min}$ bound):* Prove `lem:gauss_contraction` cleanly for any $\theta_1 + \theta_2 \le 1$ (explicitly verifying $D_1, y D_1 \in L^1$ and uniformity on $|y| \le \sqrt{\theta_2}$ vs $|y| > \sqrt{\theta_2}$) + `lem:R2_kappa1` (explicitly bounding $w(x)$ along the support intervals of $\Delta_2 A(x)$) to obtain $\kappa_1(Y_1+Y_2, Z) \le C_{\mathrm{univ}}(\kappa_1(Y_1,G_1) + \kappa_1(Y_2,G_2))$.
2. *(Zero-log Lyapunov-dominated subadditivity, arbitrary $m \ge 1$ — fixes FATAL/S4):*
   - Set $L_m := \sum_{j=1}^m \mathbb{E}[\psi(Y_j)] \le 3\tilde{\kappa}_m + \sqrt{8/\pi}\sum_{j=1}^m \theta_j^{3/2}$.
   - **Explicit trivial branch:** If $L_m > 1/4$, then $\kappa_1(S_m/B_m, Z) \le 1 < 4 L_m$ immediately (eliminating any $\bar{\sigma} = 0$ degeneracy!).
   - If $L_m \le 1/4$, then $|\bar{\mu}| \le L_m$ and $\bar{\sigma}^2 := \operatorname{Var}(\bar{S}) \ge 1 - 2L_m \ge 1/2 > 0$. Apply **Bikelis (1966)** non-uniform Berry–Esseen rigorously to the **centered, standardized** summands $(\bar{Y}_j - \mathbb{E}\bar{Y}_j)/\bar{\sigma}$, plus explicit mean/scale shift bound $\int w(x)|\Phi((x-\bar{\mu})/\bar{\sigma}) - \Phi(x)|\,dx \le C(|\bar{\mu}| + |1-\bar{\sigma}^2|) \le C' L_m$.
3. *(Three-regime multi-summand lift — fixes M2):* $\tilde{\kappa}_{m,\mathrm{blk}} \le C \tilde{\kappa}_m$ holds uniformly in $m$ in:
   - *(i)* Bounded block size $\max_b |I_b| \le M$ (by induction on `lem:gauss_contraction` for $\theta_1+\theta_2 \le 1$, no $\theta_{\min}$ bound; $C = C(M)$),
   - *(ii)* Lyapunov/Feller-dominated blocks ($\sum_{j\in I_b}\theta_j^{3/2} \le C_1\tilde{\kappa}_{m,(b)}$, scaling by $\Theta_b \ge c_0$; $C = C(c_0, C_1)$),
   - *(iii)* Hybrid blocks ($|\mathcal{N}_b| \le M$ non-Feller summands + Feller sub-block $\mathcal{F}_b$ with explicit lower bound $\Theta_{\mathcal{F}_b} \ge c_0' > 0$; $C = C(M, c_0, c_0', C_1)$ — keeping $c_0' > 0$ avoids any $\log(1/\Theta_{\mathcal{F}_b})$ blowup).
4. *(Sharp analytic lower bound & $\zeta_{2,3}$ contrast):* With explicit standardized `SkewBern(q)` and rigorous $q \to 0$ then $\varepsilon \to 0$ asymptotics (controlling $o(\varepsilon)$ uniformly), prove $C_0 \ge C_{\mathrm{gauss}} \ge 1 + 2\int_0^\infty w(x)x\phi(x)\,dx = 1 + 2(2\phi(0)-2\phi(1)+\overline{\Phi}(1)) \approx 1.945197$ (already at $m=2$), contrasting with exact constant-$1$ subadditivity $\zeta_{2,3}(S_m/B_m, Z) \le 2\tilde{\kappa}_m$.

---

## 3. Verification Split & Lightweight Lean 4 Plan

- **Lean 4 Tier 2 (`CoreLemmas.lean`, zero-`sorry`, `#print axioms` audited):**
  1. `lem:w_subadditive`: $w(x+y) \le 2(w(x)+w(y))$.
  2. `lem:W_lower_bound`: complete case-by-case proof of $|W(u)-W(v)| \ge c|u-v|\max(w(u),w(v))$ across all sign and $|x|=1$ regimes (target sharp constant $c = 1/4$, fallback $1/6$).
  3. `lem:one_sided_lip_Linf`: $M \le \sqrt{4LA} + \frac{2}{\delta}A$ and $\|D\|_\infty \le (192 L^3)^{1/4}\kappa_1^{1/4}$.
  4. `lem:W1_from_kappa1`: $W_1 \le 3\|D\|_\infty^{2/3}\kappa_1^{1/3} \le C L^{1/2}\kappa_1^{1/2}$.
  5. `lem:deltak_support_L1`: $\int |\Delta_k A(x)|\,dx \le 2^{k-1}\min_b |\delta_b|$ ($k=2,3$).
  6. `lem:tiling_cs_balance`: revised uniform tiling ($l \ge 2$ and $l \le -3$, $\delta_* \le 1/4$) + $\sum_{n\ge 1} n^{-2} = \pi^2/6$.
  7. `lem:rearrangement_holder`: Lorentz exponent algebra ($k=2 \mapsto 3/8$, $k=3 \mapsto 1/3$, $k=4$ smoothing $\mapsto 5/8$).
- **Lean 4 Tier 1 (`Statements.lean`):** Main theorem signatures (with back-translation). Full Tier 3 formalization (quantile coupling + Reverse Hardy–Littlewood in Mathlib4) is parked in companion **Paper B** (`ideas/2026-lean4-quantile-rearrangement-rotar/`).
- **Python (`code/python/*.py` via `run_py_check.py`):** Exact constants, `lem:W_lower_bound` $1/4$ verification, $Y_r^{\otimes k}$ ($k=1..4$), Lattice No-Go check, large-$m$ subadditivity & $C_0 \ge 1.945197$ check.

---

## 4. Promotion Plan for Step 1 (`paper-bootstrap`)

- **Suggested Paper Slug:** `2026-rotar-kblock-phase-transition`
- **Working English Title:** `Sharp k-Block Phase Transitions in Wasserstein-1 and Kolmogorov Distances under the Truncated Rotar Functional`
- **Target Documentclass / Journal:** `amsart` (primary target: *Stochastic Processes and their Applications* / *Journal of Theoretical Probability*; stretch target: *Bernoulli* / *EJP* if $k=3$ $\Delta \lesssim \tilde{\kappa}^{3/4}$ is also closed during drafting)
- **Recommended Lean 4 Tier:** `2`
- **Promote Command:**
  ```bash
  ~/.venv/bin/python shared/scripts/new_paper.py --from-idea "2026-rotar-kblock-phase-transition" --journal amsart --lean-tier 2
  ```
