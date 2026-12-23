# Brainstorm Log: Sharp k-Block Phase Transitions and Subadditivity under the Truncated Rotar Functional

- **Idea Slug:** `2026-rotar-kblock-phase-transition`
- **Started:** `2026-12-23`

> Record each brainstorming round, the reasoning/creative frameworks applied, key disagreements between agent roles, Python toy experiments, dead ends, and user steering decisions.

---

## Round 0 — Seed Capture & Preliminary Numerical Exploration (2026-12-23)

- Initialized idea folder via `new_idea.py` and recorded `brief.md` based on open problems left in `papers/2026-sharp-rotar-exponents` (TPMS submission).
- Saved two exploratory scripts in `experiments/`:
  - `experiments/test_k2_rotar.py`: semi-analytic exact $k=2$ surgery $Y_{r_1}, Y_{r_2}$ + named extreme discrete families + 400 random adversarial pairs + i.i.d. Rademacher up to $m=64$.
  - `experiments/test_k2_adversarial.py`: cross-location surgery $Y_1(0) + Y_2(0.8)$ in resonant regime $d_2 = r_1^2$, plus exact $W_1(R_2)/\tilde{\kappa}_2^{3/4}$ scaling on $Y_r + Y_r$.
- **Key empirical discoveries:**
  1. On $Y_r + Y_r$ ($\theta_1=\theta_2=1/2$), $\Delta/\tilde{\kappa}_2^{1/2} \to 0.7750$ and $\|F_{R_2}\|_\infty / (\tilde{\kappa}_{2,1}\tilde{\kappa}_{2,2})^{1/4} \to 1.0960$; across 400 adversarial pairs max ratios are `0.6937` and `1.4478`.
  2. **New $W_1$ phase-transition law:** $W_1(R_2)/\tilde{\kappa}_2^{3/4} \to 1.1600$ on $Y_r + Y_r$ (not linear at $k=2$!), pointing to parallel quantized ladders $\alpha^*(k) = \min(k/4, 1)$ for $\Delta$ and $\beta^*(k) = \min((k+1)/4, 1)$ for $W_1$ (early saturation at $k=3$).
  3. **Subadditivity $\kappa_1(S_m/B_m) \le C_0\tilde{\kappa}_m$:** no counterexample found (`max = 1.0722` across 400 adversarial pairs; monotonically decreasing `1.000 -> 0.616` on i.i.d. Rademacher $m=1\dots 64$).

---

## Round 1 — Divergent Expansion & Literature Grounding (2026-12-23)

### Ideator Report (First-Principles Assumption Audit, Mathematical SCAMPER, Analogical Transfer)

- **Core diagnosis of the $1/3$ Fourier/Esseen barrier:** Fourier bounds $|\widehat{\mu_b}(t)| \le C(|t|^3 + t^2)\tilde{\kappa}_b$ hold for arbitrary signed measures with 3 vanishing moments and throw away **positivity of $\nu_b$** + boundedness of $\gamma_b'$, i.e. the **one-sided Lipschitz bound** $D_b' \ge -\gamma_b' \ge -M_0$. Any proof breaking $1/3$ must exploit this in physical space.
- **Four candidate directions proposed:**
  1. **Direction 1 — Real-Space Dyadic Shell & One-Sided Lipschitz Convolution:** Decompose $F_{R_2}(x) = \int D_1(x-y)\,d\nu_2(y) - (D_1*\gamma_2')(x)$ into core $|x-y| \le \varepsilon_1 = \tilde{\kappa}_1^{1/4}$ and dyadic shells $S_j$ using $D_b' \ge -M_0$. Immediately shatters $1/3$ at $k=2$ down to $\tilde{\kappa}_m^{1/2}\sqrt{\log(1/\tilde{\kappa}_m)}$ in ~10 lines; removing $\sqrt{\log}$ gives the exact bilinear $k=2$ key $\|F_{R_2}\|_\infty \le C(\tilde{\kappa}_{2,1}\tilde{\kappa}_{2,2})^{1/4}$. Feasibility: **4.5/5 ($k=2$), 3.5/5 ($k=3,4$)**.
  2. **Direction 2 — $W_1$-First & Quantile-Coupling IPM Hierarchy:** Exploit the exact identity $\kappa_1(U,V) = \mathbb{E}|W(U)-W(V)| = W_1(W(U), W(V)) = \sup_{|g'|\le w}|\mathbb{E}[g(U)-g(V)]|$ ($W(x)=\int_0^x w$) plus Stein $\mathrm{Lip}_1$ regularity to prove $\beta^*(k)=\min((k+1)/4,1)$ (saturating at $k=3$) and universal subadditivity $\kappa_1(S_m/B_m) \le C_0\tilde{\kappa}_m$. Feasibility: **4/5 ($W_1$), 3.5/5 (subadd.)**.
  3. **Direction 3 — Core–Bulk Measure Decomposition + Zolotarev/Senatov Smoothing:** Split $\mu_b = \mu_b^{\mathrm{in}} + \mu_b^{\mathrm{out}}$ at $\varepsilon_b = \tilde{\kappa}_b^{1/4}$; core has $\|\mu_b^{\mathrm{in}}\|_{TV} \lesssim \tilde{\kappa}_b^{1/4}$ (giving exact target exponents for all $k$ on $R_k^{\mathrm{in}}$), while bulk controls $\zeta_1, \zeta_2$. Naive $\gamma_h$-smoothing already breaks $1/3$ for all $k \ge 3$ ($\frac{k}{2(k+1)} \to 1/2$), though hitting exact $\min(k/4,1)$ needs stronger outer-piece control. Feasibility: **4/5 (break $1/3$), 3/5 (exact)**.
  4. **Direction 4 — Ambitious Unified Heat-Semigroup & Besov/Interpolation Triad:** Heat flow split at $t_* = \tilde{\kappa}^{1/2}$ unifying $(\Delta, W_1, \kappa_1)$ and generalized weights $w_\alpha(x) = |x|^\alpha\mathbf{1}_{|x|\le 1} + |x|\mathbf{1}_{|x|>1}$ with $\alpha^*(k;\alpha) = \min(k/(\alpha+2),1)$. Feasibility: **2.5–3/5**.

### Literature Scout Findings (Verified via OpenAlex & arXiv APIs)

- **Closest prior works verified:**
  - **Mattner (2024)**, *TPMS* 111 (`doi:10.1090/tpms/1217`, `arXiv:2210.04060v4`): real-space convolution inequality bounding $\Delta(P_1*P_2, Q_1*Q_2)$ homogeneously of degree 1 in $(W_1(P_1,Q_1), W_1(P_2,Q_2))$ for Lipschitz $Q_1,Q_2$; applied to i.i.d. sums with finite 3rd moment ($\zeta_3, \zeta_1$).
  - **Jonas & Mattner (2025)**, *TPMS* (`doi:10.1090/tpms/1245`, `arXiv:2503.06653v4`): extends Mattner (2024) to i.i.d. $r \in (2,3]$; **explicitly warns that an auxiliary convolution inequality in Senatov (1980) is WRONG** — never cite Senatov (1980) as a black box!
  - **Senatov (1998)** (`doi:10.1515/9783110933666`), **Ul'yanov (1977)** (`doi:10.1137/1121033`), **Rotar (1975–1982)** (`doi:10.1137/1122088`, `doi:10.1137/1123004`), **Zolotarev (1976–1997)** (`doi:10.1515/9783110936537`), **Rio (2009)**, **Bobkov (2018)**, **Bobkov & Götze (2026)** (`doi:10.1214/26-ejp1491`), **Gaunt & Li (2023)** (`doi:10.1016/j.jmaa.2022.126985`).
- **Novelty verdict:** All 3 core problems in `brief.md` are **genuinely novel and Q1-worthy**. Notably, $\kappa_1$ is NOT an ideal metric (mixed homogeneity of $w(x)$), so subadditivity does NOT follow from Zolotarev's theory.
- **CRITICAL TRIVIALITY CHECK FLAGGED FOR ROUND 2 (Synthesizer note):** Mattner (2024) bounds $\Delta(P_1*P_2, \gamma_1*\gamma_2)$ linearly in $(W_1(P_1,\gamma_1), W_1(P_2,\gamma_2))$, and our Paper 2 proved $W_1(X,Z) \lesssim \kappa_1(X)^{1/2}$ (for $m=1$). Therefore, in Round 2, the Skeptic & Proof Architect **must check** whether $k=2$ ($m=2$) for $\Delta \lesssim \tilde{\kappa}_2^{1/2}$ already follows in 3 lines from Mattner (2024) + Paper 2's $W_1$ bound — and note that for $k=3, 4$ (rates $3/4, 1$) and for $W_1$ ($3/4, 1$) and multi-summand blocks ($m > k$), Mattner (2024) alone definitely does NOT suffice!

### User Checkpoint Decision (Round 1)

- **User approved** combining **Direction 1 + Direction 2** for Round 2 (Skeptic + Proof Architect).

---

## Round 2 — Dialectical Stress-Test & Proof Architecture (2026-12-23)

### Skeptic Report (Triviality Test, Heavy-Tail/DE Adversarial Attack, $k=3,4$ Stress-Test, Shell Audit)

1. **Triviality Test vs. Mattner (2024, `arXiv:2210.04060v4`):**
   - **Confirmed partial triviality:** For $m = k = 2$, $\Delta(S_2/B_2, Z) \le C(c_0)\tilde{\kappa}_2^{1/2}$ follows in 2–5 lines from Mattner's linear-in-$W_1$ coupling inequality $\Delta(P_1*P_2, Q_1*Q_2) \le (\sqrt{L_2 W_1(P_1,Q_1)} + \sqrt{L_1 W_1(P_2,Q_2)})^2$ combined with our Paper 2 bound $W_1(X,Z) \le \sqrt{8}\kappa_1(X)^{1/2}$.
   - **What Mattner (2024) misses completely:** (i) bilinear remainder $\|F_{R_2}\|_\infty \lesssim (\kappa_1\kappa_2)^{1/4}$ (GM vs. AM), (ii) multi-summand blocks $m > k$, (iii) $k=3, 4$ for $\Delta$ (stuck at $1/2$), and (iv) the entire $W_1$ phase-transition ladder $\beta^*(k) = \min((k+1)/4, 1)$.
2. **Adversarial attack on Subadditivity $\kappa_1(S_m/B_m) \le C_0 \tilde{\kappa}_m$:**
   - **No blowup to $\infty$ found** across heavy-tailed Pareto ($\alpha \in \{2.01, 2.05, 2.1, 2.5\}$), extreme 2-/3-point tails ($R$ up to $10^4$), $\theta_1 \in [10^{-4}, 0.5]$, $m$ up to $20$, and `differential_evolution`.
   - **Exact analytic lower bound discovered:** On i.i.d. `sym3pt(R)` taking $R \to \infty$ then $m \to \infty$,
     $$\lim_{m\to\infty}\lim_{R\to\infty} \frac{\kappa_1(S_m/\sqrt{m})}{\tilde{\kappa}_m} = 1 + 2g(1) \approx \mathbf{1.791445}.$$
     Hence $C_0 = 1$ is **false**; any universal subadditivity constant must satisfy $C_0 \ge 1.791445$.
3. **$k=3, 4$ numerical confirmation on $Y_r^{\otimes k}$ ($r = 0.2 \to 0.025$):**
   - $k=3$: $W_1(S_3/\sqrt{3}, Z)/\tilde{\kappa}_3 \to \mathbf{1.976}$ (**linear saturation at $k=3$ confirmed!**), $\Delta/\tilde{\kappa}_3^{3/4} \to \mathbf{1.213}$.
   - $k=4$: $\Delta(S_4/2, Z)/\tilde{\kappa}_4 \to \mathbf{2.545}$ (**linear saturation at $k=4$ confirmed!**).
   - `differential_evolution` on $W_1(S_2/B_2, Z)/\tilde{\kappa}_2^{3/4}$: max observed `1.097` (below $Y_r^{\otimes 2}$ constant `1.161`).
4. **Audit of Direction 1's dyadic shells:** Found that the $\sqrt{\log(1/\tilde{\kappa}_1)}$ factor is **tight** for the naive triangle-inequality split $D_1 * \nu_2 - D_1 * \gamma_2$ (and destroys bilinearity as $\tilde{\kappa}_2 \to 0$). Must avoid naive triangle splitting.

### Proof Architect Report (Complete Proofs, Breakthroughs & Honest Bottlenecks)

1. **COMPLETE, ZERO-LOG PROOF of the entire $W_1$ phase-transition ladder ($\beta^*(k) = \min((k+1)/4, 1)$ for all $k \ge 1$, $m = k$ / per-block $\kappa_1$):**
   - Uses finite differences $\Delta_k A(x)$ + `lem:W_lower_bound` ($|W(u)-W(v)| \ge \frac{1}{6}|u-v|\max(w(u),w(v))$) + **Reverse Hardy–Littlewood Rearrangement** ($B_{b,*}(u) \ge \min(\frac{1}{4L_b^2}, 1) u^2$):
     - $k=2$: $\|F_{R_2}\|_{L^1} \le C(c_0)(\kappa_1\kappa_2)^{3/8} \le C(c_0)\tilde{\kappa}_2^{3/4}$.
     - $k=3$: $\|F_{R_3}\|_{L^1} \le 72 \prod_{b=1}^3 (\max(4L_b^2,1)\kappa_b)^{1/3} \le C(c_0)\tilde{\kappa}_3$ (**exact early saturation at $k=3$!**).
     - $k \ge 4$: $\|F_{R_k}\|_{L^1} \le 2^{k-3}\|F_{R_3}\|_{L^1} \le C(c_0)\tilde{\kappa}_k$.
2. **COMPLETE, ZERO-LOG PROOF of the $k=2$ Bilinear Key $\|F_{R_2}\|_\infty \le C(c_0)(\kappa_1\kappa_2)^{1/4}$:**
   - Eliminates Ideator's $\sqrt{\log}$ completely via **Uniform Tiling** at width $\delta_* = \|D_2\|_\infty/L_2$ + local Gaussian Lipschitz constant $L_1(l)$ + $\sum n^{-2} = \pi^2/6$.
3. **Kolmogorov $\Delta$ for $k = 3, 4$:**
   - **Immediate 3-line breakthrough at $k=4$:** Combining $\|F_{R_3}\|_{L^1} \lesssim \tilde{\kappa}_4$ with $\gamma_h$-smoothing on block 4 yields **$\Delta(S_4, Z) \le C(c_0)\tilde{\kappa}_4^{5/8}$** (shattering both $1/3$ and $1/2$!).
   - **No-Go Lattice Counterexample ($h\mathbb{Z}$):** Proves no pure $W_1$-based inequality (like Mattner 2024) can ever beat exponent $1/2$ for $k \ge 3$.
   - **Honest open bottleneck:** Reaching exact $3/4$ ($k=3$) and $1$ ($k=4$) for $\Delta$ reduces to one localized target lemma (`lem:outer_tiling_k3`).
4. **Universal Subadditivity $\kappa_1(S_m/B_m) \le C_0 \tilde{\kappa}_m$:**
   - **COMPLETELY PROVED for $m = 2$ (and fixed $m$)** with NO lower bound on $\theta_{\min}$ and NO moments beyond $L^2$, via **Scale-Invariant Gaussian Contraction** (`lem:gauss_contraction`) + **Quantile-Coupling Remainder Bound** (`lem:R2_kappa1`, constant $48$).
   - **Honest open bottleneck for $m$-independent $C_0$:** Binary-tree iteration fails because `lem:gauss_contraction` has sharp constant $\ge \frac{1}{2}\int x^2|\phi''(x)|dx \approx 1.16 > 1$; global expansion leaves only $\int w|\mathcal{R}_m|\,dx \le C\tilde{\kappa}_m$ to prove.
5. **Lightweight Lean 4 Plan:** Tier 2 (`CoreLemmas.lean`, zero-`sorry`) for 7 elementary algebraic/rearrangement/tiling-balance lemmas only; Tier 1 for main theorem signatures; Python for constants & adversarial checks.

### User Checkpoint Decision (Round 2)

- **User chose:** Run **Round 2b** on `m`-independent subadditivity & multi-summand block lift; keep Lean 4 at **lightweight Tier 2** for Paper A and parked Paper B (`ideas/2026-lean4-quantile-rearrangement-rotar/`) for full Tier 3 / Mathlib4 formalization later.

---

## Round 2b — Multi-Summand Lift ($m \ge k$) & Global Remainder Stress-Test (2026-12-23)

### Skeptic Report (Large-$m$ Numerical Stress-Test)

1. **Global remainder $\int w|\mathcal{R}_m|\,dx / \tilde{\kappa}_m$ stays strictly $O(1)$ uniformly in $m$:** Tested up to $m = 1024$ across i.i.d. Rademacher (`0.614`), `sym3pt(20/100)` (`<= 0.781`), `SkewBern(0.01/0.001)` (peaks at `0.9709` near $mq \approx 0.13$, then decays), non-Feller geometric variances $\theta_j \propto 2^{-j}$ (`<= 0.389`), and $Y_r^{\otimes m}$ (decays geometrically `0.177 -> 0.00012`).
2. **New sharper analytic lower bound for $C_0$ (already at $m = 2$!):** Taking $Y_1 \sim \mathcal{N}(0, 1-\varepsilon)$, $Y_2 = \sqrt{\varepsilon}\,\mathrm{SkewBern}(q)$, letting $q \to 0$ then $\varepsilon \to 0$ yields
   $$C_0 \ge C_{\mathrm{gauss}} \ge 1 + 2\int_0^\infty w(x)x\phi(x)\,dx = \mathbf{1.94519673},$$
   beating the previous $1.791445$ bound.
3. **$W_1(S_m/B_m, Z)/\tilde{\kappa}_m$ for $k=3$ blocks stays bounded uniformly in $m$:** Tested for $m = 3 \dots 48$ on i.i.d. and non-Feller 3-block arrays ($\theta_1=\theta_2=1/3$, rest split into $m-2$ small summands); max observed `1.2168` (`SkewBern(0.05)`).

### Proof Architect Report (Path A vs. Path B)

1. **Important Negative Results (ruling out dead ends):**
   - **Fourier/Plancherel for $W_1$ STILL hits the exact $1/3$ barrier** ($\tilde{\kappa}_m^{2k/(6k+1)} < \tilde{\kappa}_m^{1/3}$ for all $k \ge 1$!) — proving real-space rearrangement is genuinely indispensable even for $W_1$.
   - Stein's method for $\mathrm{Lip}_1$ hits $1/2$; Lindeberg inside blocks loses $m^{2/3}$.
2. **New Zero-Log Multi-Summand Subadditivity Bound (arbitrary $m \ge 1$, no $L^3$ moment):**
   - Using $\psi(x) = |x|^3\mathbf{1}_{|x|\le 1} + x^2\mathbf{1}_{|x|>1}$ ($|\psi'| \le 3w$), truncation at $1$, and Bikelis (1966) non-uniform Berry–Esseen on the bounded part gives with **zero log**:
     $$\kappa_1(S_m/B_m) \le \int_{\mathbb{R}} |x|\,|F_S(x) - \Phi(x)|\,dx \le C_{\mathrm{univ}}\!\left(\tilde{\kappa}_m + \sum_{j=1}^m \theta_j^{3/2}\right).$$
3. **Complete Publication-Grade Multi-Summand Architecture (Zero Gaps, Zero Logs):**
   - State all main $k$-block theorems for **arbitrary $m \ge k$** in terms of $\tilde{\kappa}_{m,\mathrm{blk}} := \sum_{b=1}^k \kappa_1(U_b, \gamma_b)$ (since $D_b' \ge -(2\pi c_0)^{-1/2}$ holds for any $m \ge k$).
   - Prove the **Subadditivity & Block-Lift Theorem** converting $\tilde{\kappa}_{m,\mathrm{blk}} \le C\tilde{\kappa}_m$ in **3 complete regimes**: (i) bounded block size $|I_b| \le M$ (arbitrary non-Feller, no $\theta_{\min}$), (ii) Lyapunov/Feller-dominated blocks ($\sum_{j\in I_b} \theta_j^{3/2} \le C_1\tilde{\kappa}_{m,(b)}$, arbitrary $m \to \infty$), and (iii) hybrid blocks ($|\mathcal{N}_b| \le M$ non-Feller + arbitrary Feller sub-block $\mathcal{F}_b$).
   - Plus exact constant-$1$ subadditivity for $\zeta_{2,3}(S_m/B_m, Z) \le 2\tilde{\kappa}_m$ and sharp lower bound $C_0 \ge 1.945197$.

### User Checkpoint Decision (Round 2b)

- **User approved** moving to Round 3 (Convergence & Blueprint).

---

## Round 3 — Convergence, External Blueprint Review & Blueprint Approval (2026-12-23)

- Scored all surviving theorems on Novelty / Depth / Feasibility / Verifiability (all 3 core theorems score **4.5–5 / 5** across all 4 axes).
- Created self-contained `external_blueprint_review_pack.md` and received **two independent external reviews** (`Phản biện blueprint/phan_bien_external_research_blueprint.md` and `Phản biện blueprint/phan_bien_blueprint_rotar_k_block.md`).
- **External review consensus:** Both returned `Revise Blueprint First`, found **no counterexamples** to Theorems 1–3, confirmed Theorem 1 ($W_1$ early saturation at $k=3$) as the strongest Q1 headline (and suggested `lem:W_lower_bound` constant improves from $1/6$ to $1/4$), and caught 5 concrete fixes now incorporated into `blueprint.md` (v2):
  1. **Positioning vs. Mattner (2024, Thm. 3.2):** Explicitly acknowledge Mattner's baseline corollary $\Delta \le C(k,c_0)\tilde{\kappa}_{m,\mathrm{blk}}^{1/2}$ for all $k \ge 2$; shift headline to Theorem 1 ($W_1$ ladder) + Theorem 2b ($k=4$ $\Delta \lesssim \tilde{\kappa}^{5/8}$ beyond $1/2$) + Theorem 3 (subadditivity & $C_0 \ge 1.9452$).
  2. **Uniform Tiling indexing (S1 & S2):** Sum outer tiles strictly over $l \ge 2$ and $l \le -3$ (avoiding $0$ at $l=-2$); tighten trivial branch to $\delta_* > 1/4$ so $|u| \ge 1/2 \implies w(u) \ge 1/4$ on the tail.
  3. **Bikelis truncation branch (FATAL/S4):** Explicitly include the trivial branch $L_m > 1/4 \implies \kappa_1 \le 1 < 4L_m$ (ensuring $\bar{\sigma}^2 \ge 1/2 > 0$), centered summands $(\bar{Y}_j - \mathbb{E}\bar{Y}_j)/\bar{\sigma}$, and mean/scale shift bound.
  4. **Hybrid block lift (M2):** Keep explicit lower bound $\Theta_{\mathcal{F}_b} \ge c_0' > 0$ to prevent $\log(1/\Theta_{\mathcal{F}_b})$ blowup.
  5. **Exposition fixes (M3, M4, S3):** Demote Fourier $1/3$ obstruction to Remark; state Lattice No-Go accurately as total degree $\le 1$ in $W_1$; use $\Delta \le C_1\|(F-\Phi)*\gamma_h\|_\infty + C_2 h$ with Stieltjes IBP; explicitly define $\zeta_{2,3}$, $C_{\mathrm{gauss}}$, `SkewBern(q)`.
- Updated `blueprint.md` to v2 (`Status: approved`). Companion Paper B (`ideas/2026-lean4-quantile-rearrangement-rotar/`) remains parked for Lean 4 Tier 3 / Mathlib4 formalization later.



