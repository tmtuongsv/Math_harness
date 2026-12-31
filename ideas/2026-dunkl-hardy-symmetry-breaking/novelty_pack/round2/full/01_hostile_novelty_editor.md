<!-- idea-pack-slug: 2026-dunkl-hardy-symmetry-breaking -->
<!-- idea-round: 2 -->
<!-- idea-pack-hash: f2e60d681153 -->
<!-- pack-type: hostile_novelty_editor -->
<!-- generated-at: 2026-12-31T02:47:36+00:00 -->

# RUTHLESS STEP-0 IDEA NOVELTY & RIGOR AUDIT — ROUND 2

## Your Role & Non-Negotiable Standards

You are a **hostile, uncompromising Senior Editor** at a top pure-mathematics journal (such as *Journal of Functional Analysis*, *Calc. Var. PDE*, *Annals of Probability*, or *J. Geom. Anal.*) conducting a **pre-manuscript desk-rejection & novelty gate** on a research blueprint BEFORE the author invests weeks writing LaTeX and Lean 4 proofs.

**Operating rules (STRICT):**
1. **Default prior is REJECT / KILL.** Assume every claim of "new", "sharp", "first", or "surprising" is overclaimed, folklore, or subtly broken until proven otherwise. **Zero flattery, zero diplomatic padding.**
2. **Zero fabricated citations.** If you have web/literature search access, actively search arXiv, MathSciNet/zbMATH, and major monographs to find overlapping or earlier results. If you do NOT have live search, you may cite well-known literature from memory ONLY if you are certain, and mark anything you cannot verify as `[UNVERIFIED — CHECK]`. **Never invent DOIs, theorem numbers, or papers.**
3. **Attack EVERY candidate theorem individually** for: (a) exact or near overlap with known theorems/monographs, (b) triviality (deducible in $\le 5$ lines from known results via rescaling/conjugation/identity), (c) missing hypotheses, edge cases ($N=1$, $k=0$, reducible groups, sign of weights, boundary terms, function-space density, non-convexity), and (d) genuine mathematical depth & venue fit.
4. **Output format & filename (MANDATORY):** Return your entire review as a **single self-contained Markdown (`.md`) file** named:
   `round2_novelty_editor_<model-slug>_2026-dunkl-hardy-symmetry-breaking.md`
   (for example: `round2_novelty_editor_claude-opus-4-6_2026-dunkl-hardy-symmetry-breaking.md` — replace `<model-slug>` with your exact lowercase model name and version, e.g., `claude-opus-4-6`, `gpt-5-pro`, `o3-pro`, `grok-4`, `perplexity-sonar-pro`).
   Your file MUST begin with this exact metadata header (replacing `<YOUR_EXACT_MODEL_NAME>` with your real model name & version — placeholders will be rejected by our importer):

```markdown
<!-- idea-pack-slug: 2026-dunkl-hardy-symmetry-breaking -->
<!-- idea-round: 2 -->
<!-- idea-pack-hash: f2e60d681153 -->
<!-- reviewer-role: novelty_editor -->
<!-- reviewer-model: <YOUR_EXACT_MODEL_NAME> -->
```

## Required Sections (Include ALL 6 Headings Verbatim)

1. `## 1. Overall Verdict`
   State exactly ONE verdict token on the first line: **`GO`** | **`GO WITH SCOPE REVISION`** | **`PIVOT`** | **`KILL`**, followed by a blunt 2–3 sentence justification.
2. `## 2. Overlap, Folklore & Hidden Prior-Art Audit`
   List every prior paper, monograph, or folklore result (including under different terminology in neighboring fields) that overlaps with or comes dangerously close to each main theorem. Classify each overlap as `EXACT OVERLAP`, `CLOSE PRECEDENT`, or `VERIFIED GAP`.
3. `## 3. Triviality & Collapse Test (Theorem-by-Theorem)`
   For EVERY candidate theorem/lemma in the blueprint, check whether it collapses to a 3–5 line corollary of known results. Rate each result: `KILL` / `TRIVIAL` / `INCREMENTAL` / `SOLID` / `BREAKTHROUGH`.
4. `## 4. Fatal Flaw, Counterexample & Hypothesis-Gap Hunt`
   Actively try to BREAK every theorem statement. Check boundary regimes, singular weights, function spaces, completions, boundary vanishing, sign of potentials, degenerate dimensions/multiplicities, and overclaimed equivalences.
5. `## 5. Honest Significance & Venue Calibration`
   Give a brutally honest target-venue calibration (`Reach` / `Target` / `Safe` / `Unpublishable`). State what specific journals would desk-reject this and why, what journals are genuinely realistic, and what single mathematical upgrade (if any) would raise it by a full tier.
6. `## 6. Mandatory Conditions Before Writing LaTeX`
   Numbered list of concrete changes, cuts, or verifications the author MUST complete before promoting this blueprint to `papers/`.

---

## Author Blueprint Under Audit (`ideas/2026-dunkl-hardy-symmetry-breaking/blueprint.md`)

# Paper Blueprint: Optimal Symmetrization Thresholds, Positivity Preservation, and Symmetry Breaking for Weighted Dunkl Hardy Inequalities

- **Idea Slug:** `2026-dunkl-hardy-symmetry-breaking`
- **Last Updated:** `2026-12-31`
- **Status:** `revised-after-round1-novelty-audit` (All mandatory conditions from 6 Round-1 external reviews across Claude, OpenAI, and Grok addressed; ready for promotion to `papers/` or optional Round 2 check)

---

## 1. Core Research Question & Verified Literature Gap

- **Problem statement:** Determine the **exact necessary and sufficient condition** on a radial weight $V \in C^1((r_1, r_2))$, $V > 0$, for the Dunkl symmetrization principle
  $$\int_\Omega V(|x|)\,|\nabla_k u(x)|^2\,d\mu_k(x) \ge \int_\Omega W(|x|)\,|u(x)|^2\,d\mu_k(x) \quad \forall u \in C_c^\infty(\Omega)$$
  to be equivalent to its radial restriction (quantified over signed radial potentials $W$), on radially symmetric $G$-invariant domains $\Omega = \{r_1 < |x| < r_2\} \subset \mathbb{R}^N \setminus \{0\}$ ($0 \le r_1 < r_2 \le \infty$), and compare this symmetrization threshold with the **positivity-preservation / first Beurling–Deny threshold** $\mathcal{E}_{V,k}(|u|) \le \mathcal{E}_{V,k}(u)$.
- **Closest prior results (verified via Crossref, OpenAlex, arXiv, and zbMATH Open through Dec 2026):**
  1. **D. T. Nguyen, P. V. Nguyen, H. T. T. Pham (2025)**, *Adv. Nonlinear Stud.* 25(4), 1127–1141 (`10.1515/ans-2023-0198`, Zbl `1575.42010`): Proved Bessel-pair Dunkl Hardy inequalities (Thm 1.1) and the symmetrization principle (Thm 1.2) for general functions **under the sufficient condition $V' \le 0$** (the $V' \le 0$ case of our Corollary 1 and Main Theorem 1 is explicitly known from their work; we also repair two regularity gaps in their proof: the implicit differentiation of $V'$ to $V''$ under $V \in C^1$, and the use of a non-smooth spherical $L^2$-average $U(r)$ in (C) $\Rightarrow$ (B)).
  2. **A. Velicu (2020)**, *J. Funct. Anal.* 279(7), 108695 (`10.1016/j.jfa.2020.108695`, `arXiv:1811.11118`, Zbl `1456.26019`): Established the Dunkl carré du champ formula $\Gamma_k(u) = |\nabla u|^2 + \frac{1}{2}\sum_{\alpha \in R^+} k(\alpha)\frac{|\alpha|^2}{\langle \alpha, x\rangle^2}|u(x)-u(\sigma_\alpha x)|^2$ (Lemma 3.1) and unweighted positivity contraction $\Gamma_k(|u|) \le \Gamma_k(u)$ at $V \equiv 1$.
  3. **A. Velicu (2021)**, *Commun. Contemp. Math.* 23(6), 2050024 (`10.1142/S0219199720500248`, `arXiv:1901.08866`): Sharp unweighted Dunkl Hardy ($\alpha = 0$) and non-sharp weighted Dunkl–CKN via Young's inequality.
  4. **J. Wang (2022)**, *Adv. Nonlinear Stud.* 22(1), 416–435 (`10.1515/ans-2022-0020`): $L^p$ Bessel-pair Dunkl Hardy identities restricted to $G$-invariant functions.
  5. **N. T. Duy, N. Lam, G. Lu (2022)**, *J. Geom. Anal.* 32(4), Paper No. 109 (`10.1007/s12220-021-00847-2`): Proved that for the Euclidean gradient $\nabla$ ($k \equiv 0$) and any radial $V \ge 0$, first-order weighted Hardy symmetrization holds for all signed $W$ with no restriction on $V'$.
  6. **A. X. Do, N. Lam, G. Lu (2024)**, *J. Geom. Anal.* 34(12), Paper No. 363 (`10.1007/s12220-024-01812-5`, `arXiv:2310.06637`); **C. Cazacu, I. Fidel (2024)**, *Rev. Roumaine Math. Pures Appl.* 69(3–4), 397–413 (`10.59277/rrmpa.2024.397.413`); **N. A. Dao, A. X. Do, N. T. Duy (2026)**, `arXiv:2612.43311`: Symmetrization and symmetry breaking for **Euclidean** second-order Hardy–Rellich inequalities (and on cones / antisymmetric functions), with no Dunkl gradient or reflection jump form.
  7. **L. Tang, H. Chen, S. Shen, Y. Jin (2022)**, *Chin. Ann. Math. Ser. B* 43, 281–294 (`10.1007/s11401-022-0317-6`); **J. Lyu, Y. Jin, S. Shen, L. Tang (2023)**, *Mathematics* 11(6), 1487 (`10.3390/math11061487`): Second-order weighted Dunkl Hardy–Rellich via spherical $h$-harmonics using only the crude $2\gamma_k$ reflection bound.
  8. **F. Gesztesy, M. M. H. Pang (2025)**, *Bull. London Math. Soc.* 57(6), 1819–1840 (`10.1112/blms.70063`): Optimal power-weighted Birman–Hardy–Rellich inequalities on Euclidean intervals and annuli (no Dunkl operator).
  9. **C. F. Dunkl (1989, 2020)**, **M. Rösler (2003)**, **F. Dai & Y. Xu (2013)**: Foundational theory of Dunkl operators, $\Delta_k$, and spherical $h$-harmonics.
- **Exact, honestly scoped novelty claim:**
  1. **Exact characterization of Dunkl symmetrization (Main Theorem 1):** Replacing the sufficient condition $V' \le 0$ of Nguyen–Nguyen–Pham (2025, Thm 1.2) by the **necessary and sufficient** condition $rV'(r) \le \alpha_{\mathrm{crit}}(R, k)\,V(r)$ for signed potentials $W$, where $\alpha_{\mathrm{crit}}(R, k) = (d_k - 1)/\|M_k\|_{\mathrm{op}}$ is uniquely attained at degree $n = 1$ (Proposition 2); and proving **analytically** that for **every** $N \ge 1$, $k \not\equiv 0$, and every finite shell $A_N(r_1, r_2)$, necessity fails once $W$ is restricted to nonnegative potentials $W \ge 0$.
  2. **Strict gap between positivity preservation and symmetrization (Main Theorem 2):** Proving that the first Beurling–Deny / positivity-preservation inequality $\mathcal{E}_{V,k}(|u|) \le \mathcal{E}_{V,k}(u)$ holds **if and only if** $rV'(r) \le V(r)$ (universal geometric threshold $\alpha_{\mathrm{BD}} = 1$), which is **strictly smaller** than $\alpha_{\mathrm{crit}}(R, k)$ for every $N \ge 2$ and $k \not\equiv 0$. Consequently, weighted Dunkl energies exhibit a genuine **non-Markovian yet radially symmetric intermediate regime** ($1 < \alpha \le \alpha_{\mathrm{crit}}(R,k)$) where pointwise/rearrangement tools fail but radial symmetrization persists.
  3. **Concrete consequences (Corollaries 1–2 & Example 1):** Extension of the Bessel-pair inequality with angular defect $\Phi_V$ beyond $V' \le 0$, exact power-weighted constants on $\mathbb{R}^N \setminus \{0\}$ and attained non-radial/sign-changing shell extremizers above $\alpha_{\mathrm{crit}}(R, k)$, and the explicit $\mathbb{Z}_2^N$ mode-crossing cascade.

## 2. Strategic Program Split (Post-Round-1 Decision)

- **Paper 1 (Current Blueprint — Direction A, Scoped Cleanly):** Focused first-order Dunkl paper built around Main Theorems 1–2 and Propositions 1–2. Honest venue calibration: **Reach:** *J. Geom. Anal.*; **Target:** *Adv. Nonlinear Stud.*, *J. Math. Anal. Appl.*, *Commun. Contemp. Math.*; **Safe:** *Arch. Math.* / *Proc. AMS*.
- **Paper 2 (Parked in [future_directions.md](./future_directions.md) — Direction C):** Second-order Dunkl Hardy–Rellich symmetrization thresholds and symmetry breaking (where radial and angular components genuinely couple, building directly on Paper 1's spectral proposition and Do–Lam–Lu 2024 / Dao–Do–Duy 2026).

<!-- blind-theorems:start -->
## 3. Target Main Theorem(s) & Standing Assumptions

- **Ambient setting & notation:**
  - Let $N \ge 1$ and let $R \subset \mathbb{R}^N \setminus \{0\}$ be a reduced finite Coxeter root system with positive subsystem $R^+$ (one root per reflection hyperplane), finite reflection group $G = G(R) \subset O(N)$ generated by $\sigma_\alpha(x) = x - 2\frac{\langle \alpha, x\rangle}{|\alpha|^2}\alpha$, and $G$-invariant multiplicity function $k : R \to [0, \infty)$.
  - Set $\gamma_k := \sum_{\alpha \in R^+} k(\alpha) \ge 0$, effective dimension $d_k := N + 2\gamma_k \ge 1$, Dunkl weight $h_k(x) := \prod_{\alpha \in R^+} |\langle \alpha, x\rangle|^{2k(\alpha)}$, and measure $d\mu_k(x) := h_k(x)\,dx$.
  - Let $T_j u(x) := \partial_j u(x) + \sum_{\alpha \in R^+} k(\alpha)\alpha_j \frac{u(x) - u(\sigma_\alpha x)}{\langle \alpha, x\rangle}$ ($j = 1, \dots, N$), $\nabla_k u := (T_1 u, \dots, T_N u)$ with $|\nabla_k u|^2 := \sum_{j=1}^N |T_j u|^2$, $\Delta_k := \sum_{j=1}^N T_j^2$, and radial derivative $\mathcal{R} u(x) := \frac{x}{|x|} \cdot \nabla u(x) = \partial_r u$.
  - Let $\Omega := \{x \in \mathbb{R}^N : r_1 < |x| < r_2\}$ with $0 \le r_1 < r_2 \le \infty$ (covering punctured balls $B_R \setminus \{0\}$, $\mathbb{R}^N \setminus \{0\}$, and finite spherical shells $A_N(r_1, r_2)$ when $0 < r_1 < r_2 < \infty$; in $N = 1$, $A_1(r_1, r_2) = (-r_2, -r_1) \cup (r_1, r_2)$).
  - For a finite shell $A_N(r_1, r_2)$ ($0 < r_1 < r_2 < \infty$) and $V \in C^1([r_1, r_2])$ with $V > 0$, let $H_{k,0}^1(A_N(r_1, r_2))$ be the completion of $C_c^\infty(A_N(r_1, r_2))$ under $\|u\|_{H_k^1}^2 := \int_{A_N} (|\nabla_k u|^2 + |u|^2)\,d\mu_k$; since $V$ is bounded above and below by positive constants on $[r_1, r_2]$, the weighted form $\mathcal{E}_{V,k}(u) := \int_{A_N} V(|x|)\,|\nabla_k u|^2\,d\mu_k$ is closable on $L^2(A_N, d\mu_k)$ with closed form domain $H_{k,0}^1(A_N(r_1, r_2))$.
  - Let $\mathcal{P}_n$ denote the space of spherical $h$-harmonics of degree $n \ge 0$ on $\mathbb{S}^{N-1}$ (eigenfunctions of $-\Delta_{k,0}$ with eigenvalue $\lambda_n = n(n + d_k - 2)$; in $N = 1$, $\mathbb{S}^0 = \{\pm 1\}$, $\mathcal{P}_0 = \operatorname{span}\{1\}$, $\mathcal{P}_1 = \operatorname{span}\{\operatorname{sgn}\}$, $\mathcal{P}_n = \{0\}$ for $n \ge 2$). Let $\widehat{G}$ denote the set of irreducible complex characters of $G$, and for each $(n, \chi)$ let $\mathcal{P}_{n,\chi}$ be the $\chi$-isotypic subspace of $\mathcal{P}_n$ with $d(n, \chi) := \dim_{\mathbb{C}} \mathcal{P}_{n,\chi}$, equipped with an $L^2(\mathbb{S}^{N-1}, h_k d\sigma)$-orthonormal basis $\{Y_{n,\chi,j}\}_{j=1}^{d(n,\chi)}$. For $u \in C_c^\infty(\Omega; \mathbb{C})$, set $u_{n,\chi,j}(r) := \int_{\mathbb{S}^{N-1}} u(r\xi)\,\overline{Y_{n,\chi,j}(\xi)}\,h_k(\xi)\,d\sigma(\xi)$.
  - Define the central reflection operator $S_k u(x) := \sum_{\alpha \in R^+} k(\alpha)\bigl(u(x) - u(\sigma_\alpha x)\bigr)$ and the positive-semidefinite symmetric $N \times N$ matrix
    $$M_k := 2 \sum_{\alpha \in R^+} k(\alpha)\,\frac{\alpha \otimes \alpha}{|\alpha|^2}.$$

- **Proposition 1 (Weighted Dunkl Energy Identities: Joint Diagonalization & Integrated Jump-Kernel Identity):**
  Let $V \in AC_{\mathrm{loc}}((r_1, r_2))$ be real-valued (sign unrestricted). Then $S_k \in Z(\mathbb{R}[G])$ commutes with $\Delta_{k,0}$ and acts on each $\mathcal{P}_{n,\chi}$ as the real scalar $\mu_\chi := \sum_{\alpha \in R^+} k(\alpha)\bigl(1 - \chi(\sigma_\alpha)/\chi(1)\bigr) \in [0, 2\gamma_k]$. For every $u \in C_c^\infty(\Omega; \mathbb{C})$:
  1. *(Joint diagonalization):*
     $$\int_\Omega V(|x|)\,|\nabla_k u|^2\,d\mu_k = \sum_{n=0}^\infty \sum_{\chi \in \widehat{G}} \sum_{j=1}^{d(n,\chi)} \int_{r_1}^{r_2} \!\left[V(r)|u'_{n,\chi,j}(r)|^2 + \left(\lambda_n \frac{V(r)}{r^2} - \mu_\chi \frac{V'(r)}{r}\right)|u_{n,\chi,j}(r)|^2\right] r^{d_k-1}\,dr,$$
     with all three series converging absolutely.
  2. *(Integrated jump-kernel identity):*
     $$\int_\Omega V(|x|)\,|\nabla_k u|^2\,d\mu_k = \int_\Omega V(|x|)\,|\nabla u|^2\,d\mu_k + \frac{1}{2}\sum_{\alpha \in R^+} k(\alpha) \int_\Omega \!\left(\frac{|\alpha|^2}{\langle \alpha, x\rangle^2} V(|x|) - \frac{V'(|x|)}{|x|}\right)|u(x) - u(\sigma_\alpha x)|^2\,d\mu_k,$$
     where each integrand on the right is locally integrable (for $u \in C_c^\infty$, $|u(x) - u(\sigma_\alpha x)| = O(|\langle \alpha, x\rangle|)$ cancels $\langle \alpha, x\rangle^{-2}$).
  3. *(Extension to Lipschitz functions & finite shells):* Identity (2) holds for all $u \in \operatorname{Lip}_c(\Omega; \mathbb{C})$. On a finite shell $A_N(r_1, r_2)$ with $V \in C^1([r_1, r_2])$, $V > 0$, both (1) and (2) extend by density to all $u \in H_{k,0}^1(A_N(r_1, r_2))$ (interpreting $\nabla u$ off the reflection hyperplanes $\bigcup_{\alpha \in R^+} \alpha^\perp$, which is well-defined even when $k(\alpha) > 1/2$ because both the local gradient and jump terms are controlled by $\|u\|_{H_k^1}$).

- **Proposition 2 (First-Mode Spectral Threshold $\alpha_{\mathrm{crit}}(R, k)$):**
  Decompose the active root subsystem $R_{\mathrm{act}} := \{\alpha \in R : k(\alpha) > 0\} = \bigsqcup_{\ell=1}^r R_\ell$ into irreducible subsystems spanning $W_1 \oplus \cdots \oplus W_r$ ($N_\ell := \dim W_\ell$, $\gamma_\ell := \sum_{\alpha \in R_\ell^+} k(\alpha) > 0$) with $V_0 := (\operatorname{span} R_{\mathrm{act}})^\perp$. Then:
  1. $M_k|_{V_0} = 0$ and $M_k|_{W_\ell} = \frac{2\gamma_\ell}{N_\ell} I_{W_\ell}$, hence $\|M_k\|_{\mathrm{op}} = \max_{1 \le \ell \le r} \frac{2\gamma_\ell}{N_\ell}$ (with $\max \emptyset = 0$ when $k \equiv 0$).
  2. For every $n \ge 1$ and $\chi \in \widehat{G}$ with $\mathcal{P}_{n,\chi} \neq \{0\}$, $\mu_\chi \le n\,\|M_k\|_{\mathrm{op}}$.
  3. Consequently, whenever $k \not\equiv 0$,
     $$\alpha_{\mathrm{crit}}(R, k) := \inf\left\{\frac{\lambda_n}{\mu_\chi} : n \ge 1,\; \mathcal{P}_{n,\chi} \neq \{0\},\; \mu_\chi > 0\right\} = \frac{d_k - 1}{\|M_k\|_{\mathrm{op}}} \ge 1$$
     is **uniquely attained at degree $n = 1$** (precisely on the submodules $W_\ell \subset \mathbb{R}^N \cong \mathcal{P}_1$ maximizing $2\gamma_\ell / N_\ell$), with strict inequality $\lambda_n / \mu_\chi > \alpha_{\mathrm{crit}}(R, k)$ for all $n \ge 2$ (when $N \ge 2$). Moreover, for $k \not\equiv 0$, $\alpha_{\mathrm{crit}}(R, k) = 1 \iff N = 1$, while for every $N \ge 2$, $\alpha_{\mathrm{crit}}(R, k) \ge 1 + \frac{N-1}{2\gamma_k} > 1$. When $G$ acts irreducibly on $\mathbb{R}^N$, $\alpha_{\mathrm{crit}}(R, k) = N\!\left(1 + \frac{N-1}{2\gamma_k}\right)$. By convention, set $\alpha_{\mathrm{crit}}(R, 0) := +\infty$.
  4. *(Explicit values for classical Coxeter systems):*
     - $A_1$ ($N=1, k>0$): $\|M_k\|_{\mathrm{op}} = 2k$, $\alpha_{\mathrm{crit}} = 1$.
     - $A_{N-1}$ in ambient $\mathbb{R}^N$ ($N \ge 2$, $k>0$): $\|M_k\|_{\mathrm{op}} = Nk$, $\alpha_{\mathrm{crit}} = (N-1)(1 + \frac{1}{Nk})$ (in essential $\mathbb{R}^{N-1}$: $\alpha_{\mathrm{crit}} = (N-1) + \frac{N-2}{Nk}$).
     - $B_N$ ($N \ge 2$, short $k_s \ge 0$, long $k_\ell \ge 0$, not both $0$): $\|M_k\|_{\mathrm{op}} = 2k_s + 2(N-1)k_\ell$, $\alpha_{\mathrm{crit}} = N + \frac{N-1}{2k_s + 2(N-1)k_\ell}$.
     - $D_N$ ($N \ge 3, k>0$): $\|M_k\|_{\mathrm{op}} = 2(N-1)k$, $\alpha_{\mathrm{crit}} = N + \frac{1}{2k}$.
     - $I_2(m)$ ($N=2, m \ge 3$): $\|M_k\|_{\mathrm{op}} = mk$ ($m$ odd) or $\frac{m}{2}(k_1+k_2)$ ($m$ even), $\alpha_{\mathrm{crit}} = 2 + \frac{1}{\|M_k\|_{\mathrm{op}}}$.
     - $\mathbb{Z}_2^N$ ($k_1 \ge \dots \ge k_r > 0 = k_{r+1} = \dots = k_N$): $\|M_k\|_{\mathrm{op}} = 2k_1$, $\alpha_{\mathrm{crit}} = \frac{N-1+2\sum_{j=1}^r k_j}{2k_1}$.

- **Main Theorem 1 (Necessary & Sufficient Dunkl Symmetrization Principle for Signed $W$, and Failure of Necessity for $W \ge 0$):**
  Let $N \ge 1$, $V \in C^1((r_1, r_2))$ with $V > 0$, and for any radial potential $W \in L^1_{\mathrm{loc}}((r_1, r_2))$ consider the three inequalities:
  $$\text{(A) } \int_\Omega V|\nabla_k u|^2 d\mu_k \ge \int_\Omega W|u|^2 d\mu_k \;(\forall u \in C_c^\infty(\Omega)), \quad \text{(B) } \int_\Omega V|\mathcal{R} u|^2 d\mu_k \ge \int_\Omega W|u|^2 d\mu_k \;(\forall u \in C_c^\infty(\Omega)),$$
  $$\text{(C) } \int_\Omega V|\nabla_k u|^2 d\mu_k \ge \int_\Omega W|u|^2 d\mu_k \;(\forall \text{ radial } u \in C_c^\infty(\Omega)).$$
  1. *(Optimal threshold for signed $W$):* The following four conditions are equivalent:
     - **(i)** $r V'(r) \le \alpha_{\mathrm{crit}}(R, k)\,V(r)$ for all $r \in (r_1, r_2)$ (vacuously true when $k \equiv 0$);
     - **(ii)** For every $W \in L^1_{\mathrm{loc}}((r_1, r_2))$, (A) $\Leftrightarrow$ (B) $\Leftrightarrow$ (C);
     - **(iii)** For every $W \in C((r_1, r_2))$, (A) $\Leftrightarrow$ (B) $\Leftrightarrow$ (C);
     - **(iv)** For every $W \in C_c^\infty((r_1, r_2))$, (A) $\Leftrightarrow$ (B) $\Leftrightarrow$ (C).
  2. *(Failure of necessity under $W \ge 0$):* Assume $k \not\equiv 0$ and let $A_N(r_1, r_2)$ ($0 < r_1 < r_2 < \infty$) be any finite spherical shell. Then there exists a smooth positive weight $V \in C^\infty([r_1, r_2])$ violating (i) — namely $\max_{r \in [r_1, r_2]} \frac{r V'(r)}{V(r)} > \alpha_{\mathrm{crit}}(R, k)$ — such that for **every** measurable nonnegative potential $W : (r_1, r_2) \to [0, \infty]$ (interpreting the RHS in $[0, \infty]$), (C) $\implies$ (A) holds. (In particular, $\alpha_{\mathrm{crit}}(R, k)$ is sharp for the symmetrization principle quantified over signed $W$, whereas for $W \ge 0$ radial symmetrization can persist strictly beyond $rV' \le \alpha_{\mathrm{crit}} V$.)

- **Main Theorem 2 (Exact Positivity-Preservation / First Beurling–Deny Threshold and Three-Regime Separation):**
  Let $N \ge 1$, $k \not\equiv 0$, and $V \in C^1((r_1, r_2))$ with $V > 0$, and write $\mathcal{E}_{V,k}(u) := \int_\Omega V(|x|)\,|\nabla_k u|^2\,d\mu_k$ and $\mathcal{E}_{V,k}^{\mathrm{loc}}(u) := \int_\Omega V(|x|)\,|\nabla u|^2\,d\mu_k$.
  1. *(Positivity-preservation characterization):* The first Beurling–Deny inequality $\mathcal{E}_{V,k}(|u|) \le \mathcal{E}_{V,k}(u)$ holds for all real-valued $u \in \operatorname{Lip}_c(\Omega)$ **if and only if** $r V'(r) \le V(r)$ for all $r \in (r_1, r_2)$.
  2. *(Closed Dirichlet form / Markovianity on finite shells):* On a finite shell $A_N(r_1, r_2)$ with $V \in C^1([r_1, r_2])$, $V > 0$, the closed form $(\mathcal{E}_{V,k}, H_{k,0}^1(A_N))$ satisfies the normal-contraction (Markov) property $\mathcal{E}_{V,k}(T \circ u) \le \mathcal{E}_{V,k}(u)$ for every 1-Lipschitz normal contraction $T : \mathbb{R} \to \mathbb{R}$ with $T(0) = 0$ (hence is a symmetric Dirichlet form on $L^2(A_N, d\mu_k)$) **if and only if** $r V'(r) \le V(r)$ on $[r_1, r_2]$.
  3. *(Three-regime separation for power weights $V(r) = r^\alpha$):* The positivity/Markov threshold is $\alpha_{\mathrm{BD}} = 1$ (independent of $N, R, k$), whereas $\alpha_{\mathrm{crit}}(R, k) > 1$ for every $N \ge 2$ and $k \not\equiv 0$, separating three distinct regimes:
     - **Regime I ($\alpha \le 1$):** Positivity-preserving / Markovian, with pointwise dominance $\mathcal{E}_{r^\alpha, k}(u) \ge \mathcal{E}_{r^\alpha, k}^{\mathrm{loc}}(u)$;
     - **Regime II ($1 < \alpha \le \alpha_{\mathrm{crit}}(R, k)$):** Non-Markovian (positivity contraction fails) yet radially symmetric (symmetrization holds for all signed $W$);
     - **Regime III ($\alpha > \alpha_{\mathrm{crit}}(R, k)$):** Both positivity contraction and universal radial symmetrization fail (and power-weighted Hardy constants break radial symmetry).

- **Corollary 1 (Bessel-Pair Dunkl Hardy Inequality with Angular Defect $\Phi_V$):**
  Let $V \in C^1((r_1, r_2))$ with $V > 0$ and define $\Phi_V(r) := \inf\{\lambda_n V(r)/r^2 - \mu_\chi V'(r)/r : n \ge 0,\; \chi \in \widehat{G},\; \mathcal{P}_{n,\chi} \neq \{0\}\} \le 0$. Then $\Phi_V$ is finite and continuous on $(r_1, r_2)$ (locally a minimum of finitely many modes), and $\Phi_V \equiv 0$ iff $rV' \le \alpha_{\mathrm{crit}}(R, k)\,V$. If $W \in C((r_1, r_2))$ is such that $(r^{d_k-1}V, r^{d_k-1}W)$ is a Bessel pair on $(r_1, r_2)$ — meaning there exists a positive function $\varphi \in C^1((r_1, r_2))$ with $r^{d_k-1}V\varphi' \in C^1((r_1, r_2))$ satisfying $(r^{d_k-1}V\varphi')' + r^{d_k-1}W\varphi = 0$ — then every $u \in C_c^\infty(\Omega)$ satisfies
  $$\int_\Omega V(|x|)\,|\nabla_k u|^2\,d\mu_k - \int_\Omega \bigl(W(|x|) + \Phi_V(|x|)\bigr)|u|^2\,d\mu_k \ge \int_\Omega V(|x|)\left|\varphi(|x|)\,\mathcal{R}\!\left(\frac{u}{\varphi}\right)\right|^2 d\mu_k \ge 0.$$
  In particular, the unmodified Bessel-pair inequality ($\Phi_V \equiv 0$) holds whenever $rV' \le \alpha_{\mathrm{crit}}(R, k)\,V$ (extending Nguyen–Nguyen–Pham 2025, Thm 1.1 from $V' \le 0$).

- **Corollary 2 (Exact Power-Weighted Constants on $\mathbb{R}^N \setminus \{0\}$ and Attained Shell Extremizers):**
  For $\alpha \in \mathbb{R}$, set
  $$C_{n,\chi}(\alpha) := \frac{(d_k - 2 + \alpha)^2}{4} + \lambda_n - \alpha\mu_\chi = \frac{(\alpha + d_k - 2 - 2\mu_\chi)^2}{4} + (n + \mu_\chi)(n + d_k - 2 - \mu_\chi) \ge 0,$$
  $C_{\mathrm{Dunkl}}(\alpha) := \min\{C_{n,\chi}(\alpha) : n \ge 0,\; \mathcal{P}_{n,\chi} \neq \{0\}\}$, and $\mathcal{M}(\alpha) := \{(n, \chi) : \mathcal{P}_{n,\chi} \neq \{0\},\; C_{n,\chi}(\alpha) = C_{\mathrm{Dunkl}}(\alpha)\}$.
  1. *(Whole punctured space $\mathbb{R}^N \setminus \{0\}$):* For all $u \in C_c^\infty(\mathbb{R}^N \setminus \{0\})$, $\int |x|^\alpha |\nabla_k u|^2 d\mu_k \ge C_{\mathrm{Dunkl}}(\alpha)\int |x|^{\alpha-2}|u|^2 d\mu_k$, and $C_{\mathrm{Dunkl}}(\alpha)$ is optimal. For $N \ge 2$, $C_{\mathrm{Dunkl}}(\alpha) = 0 \iff \alpha = 2 - d_k$; for $N = 1, k > 0$, $C_{\mathrm{Dunkl}}(\alpha) = 0 \iff \alpha \in \{1 - 2k, 1 + 2k\}$ (with odd formal zero-mode $u_0(x) = |x|^{-2k}\operatorname{sgn}(x)$ solving $T u_0 \equiv 0$, which fails to belong to $L^2(\mathbb{R} \setminus \{0\}, |x|^{\alpha-2} d\mu_k)$ due to logarithmic divergence at $0$ and $\infty$). For every $\alpha \in \mathbb{R}$, $C_{\mathrm{Dunkl}}(\alpha)$ is never attained by a nonzero function in $\{u \in H^1_{k,\mathrm{loc}}(\mathbb{R}^N \setminus \{0\}) : \int |x|^\alpha |\nabla_k u|^2 d\mu_k < \infty,\; 0 < \int |x|^{\alpha-2}|u|^2 d\mu_k < \infty\}$.
  2. *(Spherical shells $A_N(r_1, r_2)$, $0 < r_1 < r_2 < \infty$):* For all $u \in H_{k,0}^1(A_N(r_1, r_2))$ and $\alpha \in \mathbb{R}$,
     $$\int_{A_N(r_1, r_2)} |x|^\alpha |\nabla_k u|^2\,d\mu_k \ge \left(C_{\mathrm{Dunkl}}(\alpha) + \frac{\pi^2}{\ln^2(r_2/r_1)}\right)\int_{A_N(r_1, r_2)} |x|^{\alpha-2}|u|^2\,d\mu_k,$$
     with equality **if and only if** $u(r\xi) = r^{(2-\alpha-d_k)/2}\sin\!\bigl(\frac{\pi}{\ln(r_2/r_1)}\ln\frac{r}{r_1}\bigr) Y(\xi)$ for some $Y \in \mathcal{Y}(\alpha) := \bigoplus_{(n,\chi)\in\mathcal{M}(\alpha)} \mathcal{P}_{n,\chi}$. In particular (for $d_k > 1$): when $\alpha < \alpha_{\mathrm{crit}}(R, k)$, $\mathcal{Y}(\alpha) = \mathcal{P}_0$ is 1-dimensional and the extremizer is unique up to scaling and strictly positive radial; at $\alpha = \alpha_{\mathrm{crit}}(R, k)$, radial and maximizing linear modes cross ($\dim \mathcal{Y}(\alpha) \ge 2$); and for $\alpha > \alpha_{\mathrm{crit}}(R, k)$, every nonzero extremizer has $\mu_\chi > 0$ on each component, hence is strictly non-radial, non-$G$-invariant, and sign-changing (orthogonal to constants in $L^2(\mathbb{S}^{N-1}, h_k d\sigma)$).

- **Example 1 (Explicit $r$-Step Mode-Crossing Cascade for $\mathbb{Z}_2^N$):**
  For $G = \mathbb{Z}_2^N$ with $k_1 \ge \dots \ge k_r > 0 = k_{r+1} = \dots = k_N$ ($r \ge 1$), the parity characters are indexed by $S \subset \{1, \dots, N\}$ with $\mu_S = 2\sum_{j \in S} k_j$ and minimal degree $|S|$ (realized by the square-free $h$-harmonic monomial $\prod_{j \in S} x_j$). As $\alpha$ increases, the minimizing degree undergoes an exact $r$-step cascade $m = 0 \to 1 \to \dots \to r$ at the strictly increasing thresholds $\alpha_m = \frac{d_k + 2m - 3}{2k_m}$ ($m = 1, \dots, r$), with tied eigenspaces at each crossing $\alpha = \alpha_m$ and whenever consecutive multiplicities coincide.
<!-- blind-theorems:end -->

## 4. Complete Proof Architecture (All Bottlenecks Closed Analytically)

1. **Proposition 1 (5-line carré du champ proof — zero cross-root gap, zero $V''$):**
   - For $V \in C^1$, $T_j(V f) = V T_j f + (\partial_j V)f$ and skew-symmetry of $T_j$ give $\int V|\nabla_k u|^2 d\mu_k = -\int V\operatorname{Re}(\bar{u}\Delta_k u) d\mu_k - \frac{1}{2}\int V'\partial_r(|u|^2)d\mu_k - \int \frac{V'}{r}\operatorname{Re}(\bar{u}S_k u)d\mu_k$.
   - Integrating $\Gamma_k(u) := \frac{1}{2}\Delta_k(|u|^2) - \operatorname{Re}(\bar{u}\Delta_k u)$ against $V$ via one-step IBP $\frac{1}{2}\int V\Delta_k(|u|^2)d\mu_k = -\frac{1}{2}\int \frac{V'}{r}(r\partial_r + S_k)(|u|^2)d\mu_k = -\frac{1}{2}\int V'\partial_r(|u|^2)d\mu_k$ (since $\int \frac{V'}{r}S_k(|u|^2)d\mu_k = 0$ by $G$-invariance) yields $\int V|\nabla_k u|^2 d\mu_k = \int V\Gamma_k(u)d\mu_k - \int \frac{V'}{r}\operatorname{Re}(\bar{u}S_k u)d\mu_k$.
   - Inserting Dunkl's explicit formula for $\Delta_k$ (Velicu 2020, Lemma 3.1) yields (2) in 5 lines with no cross-root terms; polar $\Delta_k$ + radial IBP yields (1); mollification in $W^{1,1}_{\mathrm{loc}}$ extends to $V \in AC_{\mathrm{loc}}$; uniform bounds on $V$ extend to $H_{k,0}^1(A_N)$.
2. **Proposition 2 (Half-page spectral proof):**
   - Real Schur's lemma + trace on each active irreducible block $W_\ell$ gives $M_k|_{W_\ell} = (2\gamma_\ell/N_\ell)I_{W_\ell}$.
   - $G$-equivariant embedding $\mathcal{P}_n \cong \mathcal{H}_n(k) \hookrightarrow \operatorname{Sym}^n(\mathbb{R}^N) \hookrightarrow (\mathbb{R}^N)^{\otimes n}$ (with standard orthogonal tensor inner product) + commuting reflection sign bound $I - \sigma_\alpha^{\otimes n} \preceq \sum_{m=1}^n (I - \sigma_\alpha)^{(m)}$ gives $S_k|_{\mathcal{P}_n} \preceq n\|M_k\|_{\mathrm{op}} I$.
   - Hence $\lambda_n/\mu_\chi \ge (n + d_k - 2)/\|M_k\|_{\mathrm{op}} > (d_k - 1)/\|M_k\|_{\mathrm{op}}$ for all $n \ge 2$ ($N \ge 2$), with equality at $n = 1$ on maximizing blocks $W_\ell$.
3. **Main Theorem 1 (Signed $W$ necessity + Analytic $W \ge 0$ theorem):**
   - *(Sufficiency):* Mode-by-mode from Proposition 1(1) using smooth radial modes $u_{n,\chi,j}(|x|) \in C_c^\infty(\Omega)$ (fixing NNP's non-smooth $U(r)$ step).
   - *(Necessity for $W \in C_c^\infty$):* If $r_0 V'(r_0) > \alpha_{\mathrm{crit}} V(r_0)$, pick $g \in C^\infty((r_1, r_2))$ with $g \ge 0$, unique nondegenerate minimum $g(r_0) = 0$, and $g \equiv 1$ outside a compact subset of $(r_1, r_2)$; put $\varphi_n = e^{-ng}$ and $W_n := -(p\varphi_n')'/(p\varphi_n) \in C_c((r_1, r_2))$ ($p = r^{d_k-1}V$). For $V \in C^1$, pick a smooth downward minorant $\widetilde{W}_n \in C_c^\infty((r_1, r_2))$ with $W_n - \delta_n \eta \le \widetilde{W}_n \le W_n$; then (C) holds by Picone, while testing (A) on $\chi(r)\varphi_n(r) Y_1(\xi)$ has exponentially small cutoff energy $O(e^{-2nc_0})$ overwhelmed by the negative angular defect $-\Theta(n^{-1/2})$ for large $n$.
   - *(Analytic proof of Part 2 — $W \ge 0$ on any shell $A_N(r_1, r_2)$):* Set $V_\varepsilon(r) := \exp\!\bigl(\int_{r_1}^r \frac{A}{t}\zeta(\frac{t-r_0}{\varepsilon})\,dt\bigr)$ with $A > \alpha_{\mathrm{crit}}$. Only finitely many modes have $\lambda_n/\mu_\chi < A$. For any $W \in L^\infty((r_1, r_2))$, $W \ge 0$ satisfying (C) and any $\theta \in (0, 1)$, Lax–Milgram + weak maximum principle yields a weak solution $\varphi \ge 1$ of $-(p_\varepsilon \varphi')' = (1-\theta)r^{d_k-1} W \varphi \ge 0$ on $[r_1, r_2]$. Changing variable to $s(r) = \int_{r_1}^r dt/p_\varepsilon(t)$ makes $\tilde{\varphi}(s)$ positive and concave, hence obeys a universal Harnack bound $c_0 M \le \varphi \le M$ on $[r_0-\delta, r_0+\delta]$ independent of $W, \theta, \varepsilon$. Applying the weak ground-state identity to $f = \varphi g$ and absorbing $\int_{I_\varepsilon} |g|^2$ via 1D FTC + Cauchy–Schwarz proves mode-by-mode validity for all $\varepsilon < \varepsilon_*$; letting $\theta \to 0^+$ and $W_M = \min(W, M) \uparrow W$ by MCT completes the proof for all measurable $W \ge 0$.
4. **Main Theorem 2 (Exact Beurling–Deny & Markovianity):**
   - Sufficiency immediate from Proposition 1(2)–(3) since $\frac{|\alpha|^2}{\langle \alpha, x\rangle^2} \ge \frac{1}{|x|^2}$ and $|T(a) - T(b)| \le |a - b|$.
   - Necessity: If $r_0 V'(r_0) > V(r_0)$, pick $\alpha \in R^+$ with $k(\alpha) > 0$, $x_0 = r_0 \alpha / |\alpha|$, and $u(x) := \phi(|x-x_0|) - \phi(|x+x_0|)$ with small $\varepsilon$. Then $|u| = \phi(|x-x_0|) + \phi(|x+x_0|) \in C_c^\infty(\Omega)$, every $\beta \in R^+ \setminus \{\alpha\}$ contributes **identically zero** to $\mathcal{E}_{V,k}(u) - \mathcal{E}_{V,k}(|u|)$ (either $\beta \perp \alpha$ gives $u(\sigma_\beta x) = u(x)$, or $\beta \not\perp \alpha$ gives disjoint reflected support), and $\alpha$ yields $2k(\alpha)\int (\frac{|\alpha|^2}{\langle \alpha, x\rangle^2}V - \frac{V'}{r})|u|^2 d\mu_k < 0$.
5. **Corollaries 1–2 & Example 1:** Standard 1D weak Picone, log-substitution + Fourier sine series on shells, and monotonicity of $\lambda_n$ in $n$ for the $\mathbb{Z}_2^N$ lower envelope.

## 5. Verified Symbolic & Numerical Checks

- [experiments/verify_round2_core.py](./experiments/verify_round2_core.py) (`ALL ROUND 2 CHECKS PASSED`): 1D symbolic identities, $h$-harmonic spectra across Coxeter systems, $\mathbb{Z}_2^3$ cascade, 2D Beurling–Deny window.
- [experiments/verify_round3_upgrades.py](./experiments/verify_round3_upgrades.py) (`ALL ROUND 3 UPGRADE CHECKS PASSED`):
  - Complex-valued 5-line carré du champ identity verified pointwise (`1e-14`) and integrally (`2.6e-14`–`1.4e-12`) on $\mathbb{Z}_2^2, A_2, B_2$.
  - Explicit classical Coxeter table ($A_{N-1}$ ambient & essential, $B_N$, $D_N$, $I_2(m)$) verified to `1e-12`.
  - Analytic concave-Harnack threshold $\varepsilon_*$ for Main Theorem 1(2) verified on $N=1$ ($A_1$) and $N=2$ ($\mathbb{Z}_2^2, A_2$) with $G_0 - G_1 > 0$ entrywise.
  - Zero-contamination Beurling–Deny necessity test verified on $A_2$ and $B_2$ (`0.00e+00` across all other roots).

## 6. Promotion Plan for Step 1 (`paper-bootstrap`)

- **Suggested Paper Slug:** `2026-dunkl-hardy-symmetry-breaking`
- **Working English Title:** `Optimal Symmetrization Thresholds, Positivity Preservation, and Symmetry Breaking for Weighted Dunkl Hardy Inequalities`
- **Domain:** `analysis`
- **Target Documentclass / Journal:** `amsart` (Reach: *J. Geom. Anal.*; Target: *Adv. Nonlinear Stud.*, *J. Math. Anal. Appl.*, *Commun. Contemp. Math.*; Safe: *Arch. Math.*, *Proc. AMS*)
- **Recommended Lean 4 Tier:** `2` (Focused strictly on high-value core lemmas: sign union bound / Kronecker bound $\mu_\chi \le n\|M_k\|_{\mathrm{op}}$, strict first-mode ratio $\lambda_n/\mu_\chi > \alpha_{\mathrm{crit}}$, explicit classical Coxeter threshold formulas, $\mathbb{Z}_2^N$ lower-envelope dominance, and concave Harnack + 1D FTC/Cauchy–Schwarz absorption bound for Main Theorem 1(2); Tier 1 statements for spherical $h$-harmonic completeness).
- **Promote Command:**
  ```bash
  ~/.venv/bin/python shared/scripts/new_paper.py --from-idea "2026-dunkl-hardy-symmetry-breaking" --domain analysis --journal amsart --lean-tier 2
  ```
