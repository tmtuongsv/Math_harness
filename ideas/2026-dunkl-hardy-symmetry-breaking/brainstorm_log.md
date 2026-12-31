# Brainstorm Log: Symmetry Breaking and Sharp Thresholds for Weighted Dunkl Hardy Inequalities

- **Idea Slug:** `2026-dunkl-hardy-symmetry-breaking`
- **Started:** `2026-12-30`

> Record each brainstorming round, the reasoning/creative frameworks applied, key disagreements between agent roles, Python toy experiments, dead ends, and user steering decisions.

---

## Round 1 — Divergent Expansion & Literature Grounding (2026-12-30)

- **Frameworks applied:** First-Principles Assumption Audit (Paper 1 $V'\le 0$ and $V''$ artifacts), Mathematical SCAMPER (Eliminate/Invert $V'\le 0$, Combine Paper 1 + Gesztesy–Pang shells, Magnify to 2nd-order Dunkl Hardy–Rellich), Analogical Transfer (CKN Felli–Schneider, Do–Lam–Lu Hardy–Rellich, Magnetic Hardy / Beurling–Deny).
- **Literature Scout findings (verified via Crossref, OpenAlex, arXiv, zbMATH Open — 15 papers beyond the 3 seed PDFs):**
  - **Closest Dunkl papers:**
    1. **Wang (2022)**, *Adv. Nonlinear Stud.* (`10.1515/ans-2022-0020`): $p$-Bessel-pair Dunkl Hardy identities **only for $G$-invariant functions** (no symmetry breaking).
    2. **Velicu (2021)**, *Commun. Contemp. Math.* (`10.1142/S0219199720500248` / `arXiv:1901.08866`): unweighted sharp Dunkl Hardy + **non-sharp** weighted Dunkl CKN ($\int |x|^\alpha |\nabla_k f|^2 d\mu_k \ge C \int |x|^{\alpha-2}|f|^2 d\mu_k$ for $\alpha > 2-d_k$ via Young's inequality, no sharp constant / no symmetry breaking).
    3. **Velicu & Yessirkegenov (2022)**, *Israel J. Math.* (`10.1007/s11856-021-2261-7`): Dunkl Rellich / Gagliardo–Nirenberg / Trudinger / non-sharp CKN.
    4. **Tang, Chen, Shen, Jin (2022)**, *Chin. Ann. Math. Ser. B* (`10.1007/s11401-022-0317-6`): Dunkl Hardy–Rellich under artificial $N \ge 5 + 2\gamma_k$ caused by using crude Cauchy–Schwarz bound $2\gamma_k$ on the reflection defect.
    5. **Lyu, Jin, Shen, Tang (2023)**, *Mathematics* (`10.3390/math11061487`): Weighted Dunkl Hardy–Rellich using an *upper* bound on $\int |x|^{a-2}|\nabla_k u|^2 d\mu_k$ for $a \ge 2$ and crude $2\gamma_k$ for $a < 2$; never treats first-order weighted Dunkl Hardy lower bounds for $\alpha > 0$ or exact spectrum of $S_k$.
    6. **Dao, Duy, Lam, Nguyen (2023)**, *Acta Math. Vietnam.* (`10.1007/s40306-022-00494-x`): Classical $\nabla$ with Dunkl measure $d\mu_k$ (zero reflection defect).
    7. **Duy, Lam, Lu (2022)**, *J. Geom. Anal.* (`10.1007/s12220-021-00847-2`) & **Do, Lam, Lu (2024)**, *J. Geom. Anal.* (`10.1007/s12220-024-01812-5`): Classical Euclidean first-order Hardy never breaks symmetry; Euclidean Hardy–Rellich has sharp $N \ge 5$ threshold.
    8. **Gesztesy & Pang (2025)**, *Bull. London Math. Soc.* (`10.1112/blms.70063`, upgraded from `arXiv:2408.01884v1` to `v4`): Euclidean power-weighted Birman–Hardy–Rellich on intervals & annuli (zero Dunkl content).
    9. **Rejeb (2023)** (`arXiv:2304.10172`): $\Delta_k$-Green function/Poisson kernel on annuli (no inequalities).
    10. **UFM follow-ups (2025–2026):** Nguyen et al. (2025, HI-potential $V\equiv 1$), Duy–Nguyen–Thuy (2026, Dunkl-weighted Heisenberg uncertainty with classical $\nabla$).
  - **Novelty verdict:** **All 4 core gaps are wide open** (no competing paper through Dec 2026 on $V'>0$ sharp weighted Dunkl Hardy, first-order Dunkl symmetry breaking, exact spectrum of central $S_k$ on $\mathcal{P}_n$, or Dunkl spherical shells).
- **Ideator key mathematical breakthroughs:**
  1. **Exact $C^1$ joint-diagonalization identity** (eliminating Paper 1's hidden $V''$ gap):
     $\int_\Omega V(|x|)|\nabla_k u|^2 d\mu_k = \sum_{n,\chi,j} \int [V|u'_{n,\chi,j}|^2 + (\lambda_n V/r^2 - \mu_\chi V'/r)|u_{n,\chi,j}|^2] r^{d_k-1}\,dr$, where $S_k = \sum_{\alpha \in R^+} k(\alpha)(I-\sigma_\alpha) \in Z(\mathbb{R}[G])$ acts as scalar $\mu_\chi \in [0, 2\gamma_k]$ on each isotypic component $\mathcal{P}_{n,\chi}$.
  2. **Universal First-Mode Spectral Theorem (Tensor Loewner Proof):** For ALL finite Coxeter groups $G \subset O(N)$ and $k \ge 0$, $\alpha_{\mathrm{crit}}(R,k) := \inf_{n\ge 1, \mu_\chi > 0} \lambda_n/\mu_\chi = (d_k-1)/\|M_k\|_{\mathrm{op}}$ is **always** uniquely attained at degree $n=1$ ($M_k = 2\sum_{\alpha\in R^+} k(\alpha)\frac{\alpha\otimes\alpha}{|\alpha|^2}$; for irreducible $G$, $\alpha_{\mathrm{crit}} = N(1 + \frac{N-1}{2\gamma_k})$). Sharp necessary-and-sufficient condition for first-order symmetrization: $r V'(r) \le \alpha_{\mathrm{crit}} V(r)$.
  3. **Exact discriminant & $N=1$ collapse / $\mathbb{Z}_2^N$ cascade / shell extremizers:** $C_{n,\chi}(\alpha) = \frac{(\alpha+d_k-2-2\mu_\chi)^2}{4} + (n+\mu_\chi)(n+d_k-2-\mu_\chi)$ ($\ge 0$, collapses to $0$ at $\alpha = 2k+1$ in $N=1$ via $u_0(x)=|x|^{-2k}\operatorname{sgn}(x)$; strictly positive in $N\ge 2$ yet strictly $< C_{\mathrm{rad}}$ for $\alpha > \alpha_{\mathrm{crit}}$); exact $N$-step cascade on $\mathbb{Z}_2^N$; exact closed-form attained extremizers on $A_N(r_1, r_2)$ for all $\alpha \in \mathbb{R}$.
- **Ideator 4 candidate directions:**
  - **Direction A (Recommended Baseline):** *Symmetry Breaking, Sharp Symmetrization Thresholds, and Extremizers for Weighted Dunkl Hardy Inequalities* (exact $C^1$ identity + Universal First-Mode Theorem + iff symmetrization threshold + exact shell constants/extremizers & $\mathbb{Z}_2^N$ cascade + Beurling–Deny breakdown).
  - **Direction B (Representation-Theoretic Depth):** *Coxeter Phase Diagrams, Quantitative Stability, and Breakdown of Markovianity for Weighted Dunkl Dirichlet Forms* (full lower convex hull for $A_{N-1}, B_N, D_N, I_2(m)$ + quantitative spectral-gap stability + exact $\alpha_{\mathrm{BD}}$).
  - **Direction C (1st + 2nd Order Unified):** *Symmetry Breaking in Weighted Dunkl Hardy and Dunkl Hardy–Rellich Inequalities* (adds 2nd-order Dunkl Hardy–Rellich where unweighted $W(r)=r^{-2}$ breaks symmetry even for $N \ge 5$, shattering Do–Lam–Lu's Euclidean rigidity, and sharpens Tang–Chen–Shen–Jin 2022 / Lyu et al. 2023).
  - **Direction D (Uncertainty & Nonlinear CKN Bridge):** Improved Brezis–Vázquez / logarithmic Dunkl Hardy for $0 < \alpha \le \alpha_{\mathrm{crit}}$, weighted uncertainty, linearized Dunkl–CKN instability.
- **User checkpoint decision:**
  - Selected direction(s): **Direction A** (*Symmetry Breaking, Sharp Symmetrization Thresholds, and Extremizers for Weighted Dunkl Hardy Inequalities*).
  - Saved remaining directions (**Directions B, C, D** + seed-paper follow-ups on **Dunkl Rellich/Hardy–Rellich**, **higher-order/$L^p$ Gesztesy–Pang**, and **critical/supercritical fractional Dunkl Hardy**) in `future_directions.md` for later papers.

---

## Round 2 — Dialectical Stress-Test & Toy Verification (2026-12-30)

- **Skeptic (Counterexamples, Triviality Audit & Abductive Diagnosis):**
  - **Scripts run (`experiments/`):** `experiments/verify_round2_core.py` (plus exhaustive 13-group Coxeter, raw 2D quadrature, 1D `differential_evolution`, and Perron–Frobenius bump-$V$ Green's function checks).
  - **Verified to `1e-13`–`1e-16`:** Exact $C^1$ energy identity against raw $T_j u$, exact discriminant factorization, $N=1$ zero-mode $T(|x|^{-2k}\operatorname{sgn}(x))\equiv 0$, Universal First-Mode Spectral Theorem across all 13 Coxeter & reducible systems ($\mathbb{Z}_2^N, A_2, A_3, B_2, B_3, I_2(5), I_2(6), A_2\times\mathbb{Z}_2, \mathbb{R}\times\mathbb{Z}_2$), and generalized unequal-$k$ $\mathbb{Z}_2^N$ cascade $\alpha_m = (d_k+2m-3)/(2k_m)$.
  - **Major Discovery #1 — Pointwise Jump-Kernel Identity & Universal Beurling–Deny Threshold $\alpha_{\mathrm{BD}} = 1$:**
    $$\int_\Omega V(|x|)|\nabla_k u|^2\,d\mu_k = \int_\Omega V(|x|)|\nabla u|^2\,d\mu_k + \frac{1}{2}\sum_{\alpha \in R^+} k(\alpha)\int_\Omega \left(\frac{|\alpha|^2}{\langle \alpha, x\rangle^2}V(|x|) - \frac{V'(|x|)}{|x|}\right)(u(x)-u(\sigma_\alpha x))^2\,d\mu_k.$$
    Proves Beurling–Deny / Markovianity holds **iff** $rV'(r) \le V(r)$ ($\alpha \le \alpha_{\mathrm{BD}} = 1$) universally for all $N \ge 1, G, k \not\equiv 0$. For every $N \ge 2$, $\alpha_{\mathrm{BD}} = 1 < \alpha_{\mathrm{crit}}(R,k)$ strictly, creating a **three-regime phase diagram**:
    1. $\alpha \le 1$: Markovian & pointwise-dominated (3-line corollary of jump-kernel identity!).
    2. $1 < \alpha \le \alpha_{\mathrm{crit}}$: **Non-Markovian yet Symmetric** intermediate window (BD fails on localized odd bumps at $\alpha = 1.05, 1.50, 2.50$ in $\mathbb{Z}_2^2$ and $A_2$, yet global radial symmetrization still holds!).
    3. $\alpha > \alpha_{\mathrm{crit}}$: **Symmetry-breaking** regime.
  - **Major Counterexample #2 — Necessity fails if restricted to $W \ge 0$:** On $A_2(1, 3)$ for $\mathbb{Z}_2^2$ ($k_1=k_2=0.5, \alpha_{\mathrm{crit}}=3$), $V(r) = 1 + \frac{0.05}{2}(1+\tanh((r-2)/0.01))$ satisfies $\max(rV'/V) = 4.88 > 3$, yet Green's functions satisfy $0 < G_1(r,s) \le G_0(r,s)$ entrywise, so NO $W \ge 0$ can break symmetry! Necessity holds strictly when quantifying over arbitrary signed smooth $W \in C_c^\infty$ (matching Duy–Lam–Lu 2022 Thm F & Paper 1 Thm 1.2), and also for pure power weights $V(r)=r^\alpha$ with $W(r)=c r^{\alpha-2} \ge 0$.
- **Proof Architect (Lemma Skeleton, Rigor Fixes & Lean 4 Plan):**
  - **Lemma DAG:** Lemma 1 (Exact $AC_{\mathrm{loc}}/C^1$ joint-diagonalization & jump-kernel identities, zero $V''$) $\to$ Lemma 2 (Tensor Loewner inequality) + Theorem 1 (Universal First-Mode Spectral Theorem) $\to$ Theorem 2 (Subcritical & modified Bessel-pair Dunkl Hardy with $\Phi_V \le 0$) + Theorem 3 (Iff Symmetrization Principle across $C_c^\infty, C, L^1_{\mathrm{loc}}$ signed $W$, fixing Paper 1's leaky $U(r)$ average via smooth radial modes $u_{n,\chi,j}(|x|)$ and smooth downward perturbation $\widetilde{W} = W_m - \tau\rho \le W_\varepsilon$) + Theorem 4 (Exact power-weighted constants on $\mathbb{R}^N\setminus\{0\}$ & $A_N(r_1,r_2)$, complete extremizer classification in $W_{0,k}^{1,2}(A_N)$, $N=1$ collapse vs. $N\ge 2$ positivity, unequal-$k$ $\mathbb{Z}_2^N$ cascade, and Exact Three-Regime / Beurling–Deny Theorem).
  - **9 referee traps pre-emptively resolved** (hidden $V''$, leaky $U(r)$, $V\in C^1$ vs $W\in C_c^\infty$, Dunkl vs Euclidean inner product via canonical $G$-equivariant polarization $\mathcal{P}_n \hookrightarrow V^{\otimes n}$, real Schur lemma with partial zero multiplicities, non-convexity of $A_N$ in Hadamard's formula, $(N,k)=(1,0)$ edge case, $\alpha_{\mathrm{BD}} = 1 < \alpha_{\mathrm{crit}}$, and $n=0$ in $\Phi_V$).
  - **Estimated Lean 4 tier:** **Tier 2** (9 concrete zero-`sorry` core lemmas in `CoreLemmas.lean`: discriminant factorization, scalar & Kronecker Tensor Loewner bound, universal first-mode ratio, irreducible threshold formula, $\mathbb{Z}_2^N$ unequal-$k$ cascade, 1D Bessel-pair integral identity, 1D log-substitution shell identity, radial Euler cancellation & necessity DCT bound) + Tier 1 statements for Dunkl $h$-harmonic completeness.
- **User checkpoint decision:**
  - *(Pending user input)*

---

## Dead Ends & Lessons Learned (Do Not Repeat)

- ...


---

## Round 3b — External Multi-Family Novelty Audit & Blueprint Revision (2026-12-31)

- **Imported 6 external Round-1 reviews** across 3 independent model families (`claude`, `openai`, `grok`) via `idea_novelty_pack.py --import --round 1` (archived in `novelty_raw/round1/`, stamped in `novelty_report.md`):
  - **Hostile Novelty Editors (3/3):** `claude-sonnet-5-6`, `GPT-6`, `grok-4` — all **`GO WITH SCOPE REVISION`**.
  - **Blind Novelty Probes (3/3):** `Claude Sonnet 5.6`, `GPT-6`, `grok-4.5` — all **`PARTIALLY KNOWN`** (`0 SUSPECTED FALSE`, `0 LIKELY FOLKLORE`).
- **Key verified outcomes & proof upgrades:**
  1. Zero false theorems found; verified gap confirmed for the exact sharp threshold $rV' \le \alpha_{\mathrm{crit}}(R,k) V$, strict gap $1 = \alpha_{\mathrm{BD}} < \alpha_{\mathrm{crit}}(R,k)$ ($N \ge 2$), and failure of necessity for $W \ge 0$.
  2. **Bottleneck 1 eliminated:** Replaced raw cross-root cancellation with the 5-line carré du champ derivation crediting Velicu (*J. Funct. Anal.* 2020, `10.1016/j.jfa.2020.108695`, Lemma 3.1) — verified to `1e-14` for complex $u$ on $\mathbb{Z}_2^2, A_2, B_2$ in `experiments/verify_round3_upgrades.py`.
  3. **Bottleneck 2 eliminated:** Replaced numerical FEM evidence for Theorem 3(3) with a purely analytic, self-contained proof via Lax–Milgram + weak maximum principle + concavity in $s(r) = \int_{r_1}^r dt/p(t)$ + universal Harnack bound + 1D FTC/Cauchy–Schwarz + MCT, upgrading it to **every $N \ge 1$, every $R$ with $k \not\equiv 0$, every shell $A_N(r_1, r_2)$, and every measurable $W \ge 0$**.
  4. **Beurling–Deny necessity upgraded:** Explicit bump $u(x) = \phi(|x-x_0|) - \phi(|x+x_0|)$ gives $|u| \in C_c^\infty(\Omega)$ and **identically zero** contamination from every $\beta \in R^+ \setminus \{\alpha\}$ (verified to `0.00e+00` on $A_2, B_2$).
  5. **Literature verified via Crossref / arXiv / zbMATH Open:** Added Velicu (JFA 2020), Do–Lam–Lu (JGA 2024, `10.1007/s12220-024-01812-5`), Cazacu–Fidel (2024), and Dao–Do–Duy (Dec 2026, `arXiv:2612.43311`, confirmed Euclidean cones/antisymmetric Hardy–Rellich, non-overlapping with first-order Dunkl).
- **Strategic Decision (Approved by User):**
  - **Paper 1 (Direction A — Current Blueprint):** Revised `blueprint.md` around Main Theorems 1–2 and Propositions 1–2 with honest venue calibration (*J. Geom. Anal.* reach; *ANS* / *JMAA* / *CCM* target; *Arch. Math.* / *Proc. AMS* safe) and trimmed Lean 4 Tier 2 scope.
  - **Paper 2 (Direction C — Parked in `future_directions.md`):** Second-order weighted Dunkl Hardy–Rellich symmetrization thresholds and symmetry breaking, to be initiated immediately after completing Paper 1.


---

## Round 3c — External Multi-Family Novelty Audit (Round 2) & Concave-Envelope Upgrade (2026-12-31)

- **Imported Round 2 external reviews (`idea_novelty_pack.py --import --round 2`):**
  - 5 formatted reviews imported across 3 independent model families (`claude`, `grok`, `openai`) into `novelty_raw/round2/` and `novelty_report.md`:
    - Editor verdicts: Claude Sonnet 5.6 (`GO WITH SCOPE REVISION`), Grok 4.5 (`GO WITH SCOPE REVISION`), GPT-6 (`PIVOT`).
    - Blind verdicts: Claude Sonnet 5.6 (`PARTIALLY KNOWN`), Grok 4.5 (`PARTIALLY KNOWN`), plus 6th combined GPT-6 report archived at `novelty_raw/round2/bao_cao_phan_bien_4_tai_lieu_gpt-6_2026-12-31.md` (`SUSPECTED FALSE` due to a quantifier error: testing $V = r^\beta$ everywhere against the existential statement $\exists V$, which is in fact the complementary everywhere-crossing half of the $W \ge 0$ dichotomy).
- **Literature & rigor upgrades incorporated into `blueprint.md` (`hash = a7d103d275f7`):**
  - Added Crossref- and PDF-verified references **Dao–Duy–Lam–Nguyen (2023)** (*Acta Math. Vietnam.* 48(1), 133–149, `10.1007/s40306-022-00494-x`) and **Anoop–Parui (2019)** (*Collect. Math.* 70(3), 367–398, `10.1007/s13348-018-0235-9`); clarified **Duy–Lam–Lu (2022)** monomial weights and NNP Theorem 1.1 vs 1.2 regularity; replaced `(C) <=> (B)` with the 3-line radial slicing argument $v_\xi(x) = u(|x|\xi)$; honestly scoped $rV' \le V$ vs the genuinely new spectral window $V < rV' \le \alpha_{\mathrm{crit}} V$ (non-empty iff $N \ge 2$).
  - Closed all functional-analytic gaps: $\operatorname{Lip}_c \subset H_{k,0}^1$ via MVT + DCT, $H_{k,0}^1$ control of $\nabla u$ and jump quotients for all $k \ge 0$ directly from $V \equiv 1$, normal-contraction closure $T \circ u \in H_{k,0}^1$ via weak compactness + lower semicontinuity, and logarithmic cutoff non-attainment for Corollary 2(1).
  - Fixed all wording bugs: "top eigenspace of $M_k$" (for reducible $R_{\mathrm{act}}$ such as $B_2$ with $k_s = 0$), "attained exclusively in degree $n = 1$", "integrated dominance" (not pointwise), real-valued sign-changing, within-degree ties in Example 1, and zero citation leaks inside `<!-- blind-theorems -->`.
- **Breakthrough upgrade (Main Theorem 2 — Exact Concave-Envelope Variational Characterization for $W \ge 0$):**
  - Directly solved Claude's open "tier-raising upgrade": proved the 1D concave-envelope duality $\sup\{\int w |f|^2 : w \ge 0, -d^2/ds^2 \ge w\} = \int |(\widehat{|f|})'|^2\,ds$ and exact NSC $\int |(\widehat{f} - f)'|^2 + \int \tilde{q}_{n,\chi} f^2 \ge 0$ for all $(n, \chi)$ and $f \in C_c^\infty((S_-, S_+))$ on **any** radial domain $\Omega = \{r_1 < |x| < r_2\}$ ($0 \le r_1 < r_2 \le \infty$).
  - Yields in one stroke: (a) everywhere-crossing breakdown for constant $W = \Lambda_1 > 0$; (b) narrow local crossing persistence on arbitrary radial domains via a 10-line concave-Harnack argument; and (c) **strict insufficiency of the Dirichlet Green's-function / concave-only condition** $\int \tilde{q}_{1,\chi} \varphi^2 > 0$, verified numerically on real smooth Dunkl weights on $[1, 2]$ for $\mathbb{Z}_2^2$, $A_2$, and $A_1$ in `experiments/verify_round4_concave_nsc.py` (`ALL ROUND 4 CONCAVE-ENVELOPE & EDGE-CASE CHECKS PASSED`).
- **Exported Round 3 Novelty Pack (`hash = a7d103d275f7`, `0` blind leaks):**
  - `novelty_pack/round3/full/01_hostile_novelty_editor.md`
  - `novelty_pack/round3/blind/02_blind_novelty_probe.md`
  - `novelty_pack/round3/00_HUONG_DAN_GUI_PHAN_BIEN_Y_TUONG_ROUND3.md`
