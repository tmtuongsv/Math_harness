<!-- idea-pack-slug: 2026-dunkl-hardy-symmetry-breaking -->
<!-- idea-round: 1 -->
<!-- idea-pack-hash: d2d130725bee -->
<!-- pack-type: hostile_novelty_editor -->
<!-- generated-at: 2026-12-30T15:04:12+00:00 -->

# RUTHLESS STEP-0 IDEA NOVELTY & RIGOR AUDIT — ROUND 1

## Your Role & Non-Negotiable Standards

You are a **hostile, uncompromising Senior Editor** at a top pure-mathematics journal (such as *Journal of Functional Analysis*, *Calc. Var. PDE*, *Annals of Probability*, or *J. Geom. Anal.*) conducting a **pre-manuscript desk-rejection & novelty gate** on a research blueprint BEFORE the author invests weeks writing LaTeX and Lean 4 proofs.

**Operating rules (STRICT):**
1. **Default prior is REJECT / KILL.** Assume every claim of "new", "sharp", "first", or "surprising" is overclaimed, folklore, or subtly broken until proven otherwise. **Zero flattery, zero diplomatic padding.**
2. **Zero fabricated citations.** If you have web/literature search access, actively search arXiv, MathSciNet/zbMATH, and major monographs to find overlapping or earlier results. If you do NOT have live search, you may cite well-known literature from memory ONLY if you are certain, and mark anything you cannot verify as `[UNVERIFIED — CHECK]`. **Never invent DOIs, theorem numbers, or papers.**
3. **Attack EVERY candidate theorem individually** for: (a) exact or near overlap with known theorems/monographs, (b) triviality (deducible in $\le 5$ lines from known results via rescaling/conjugation/identity), (c) missing hypotheses, edge cases ($N=1$, $k=0$, reducible groups, sign of weights, boundary terms, function-space density, non-convexity), and (d) genuine mathematical depth & venue fit.
4. **Output format & filename (MANDATORY):** Return your entire review as a **single self-contained Markdown (`.md`) file** named:
   `round1_novelty_editor_<model-slug>_2026-dunkl-hardy-symmetry-breaking.md`
   (for example: `round1_novelty_editor_claude-opus-4-6_2026-dunkl-hardy-symmetry-breaking.md` — replace `<model-slug>` with your exact lowercase model name and version, e.g., `claude-opus-4-6`, `gpt-5-pro`, `o3-pro`, `grok-4`, `perplexity-sonar-pro`).
   Your file MUST begin with this exact metadata header (replacing `<YOUR_EXACT_MODEL_NAME>` with your real model name & version — placeholders will be rejected by our importer):

```markdown
<!-- idea-pack-slug: 2026-dunkl-hardy-symmetry-breaking -->
<!-- idea-round: 1 -->
<!-- idea-pack-hash: d2d130725bee -->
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

# Paper Blueprint: Symmetry Breaking, Sharp Symmetrization Thresholds, and Extremizers for Weighted Dunkl Hardy Inequalities

- **Idea Slug:** `2026-dunkl-hardy-symmetry-breaking`
- **Last Updated:** `2026-12-30`
- **Status:** `draft` (Round 3 complete — ready for Round 3b External Multi-Family Novelty Audit before promotion)

---

## 1. Core Research Question & Verified Literature Gap

- **Problem statement:** Determine the exact sharp constants, symmetrization principle, Beurling–Deny (Markovianity) threshold, and extremizer classification for weighted first-order $L^2$ Dunkl Hardy inequalities
  $$\int_\Omega V(|x|)\,|\nabla_k u(x)|^2\,d\mu_k(x) \ge \int_\Omega W(|x|)\,|u(x)|^2\,d\mu_k(x)$$
  for **general (non-$G$-invariant)** functions $u$ on radially symmetric $G$-invariant domains $\Omega = \{r_1 < |x| < r_2\} \subset \mathbb{R}^N \setminus \{0\}$ ($0 \le r_1 < r_2 \le \infty$, covering punctured balls $B_R \setminus \{0\}$, $\mathbb{R}^N \setminus \{0\}$, and spherical shells $A_N(r_1, r_2)$) when the radial weight $V$ is **increasing** ($V' > 0$, e.g., $V(r) = r^\alpha$ with $\alpha > 0$).
- **Closest prior results (verified via Crossref, OpenAlex, arXiv, zbMATH Open — 15 papers checked through Dec 2026):**
  1. **D. T. Nguyen, P. V. Nguyen, H. T. T. Pham (2025)**, *Adv. Nonlinear Stud.* 25(4), 1127–1141 (`10.1515/ans-2023-0198`): Proved $L^2$ Bessel-pair Dunkl Hardy inequalities (Thm 1.1) and the symmetrization principle (Thm 1.2) for general functions **strictly under $V' \le 0$** (and implicitly differentiated $V'$ to $V''$ in their proof despite assuming $V \in C^1$, and used a non-smooth spherical $L^2$-average $U(r)$ in (C) $\Rightarrow$ (B)).
  2. **J. Wang (2022)**, *Adv. Nonlinear Stud.* 22(1), 416–435 (`10.1515/ans-2022-0020`): Proved $p$-Bessel-pair Dunkl Hardy identities **only for $G$-invariant functions** (no symmetry breaking possible).
  3. **A. Velicu (2021)**, *Commun. Contemp. Math.* 23(6), 2050024 (`10.1142/S0219199720500248`): Proved sharp unweighted Dunkl Hardy and a **non-sharp** weighted Dunkl–CKN inequality $\int |x|^\alpha |\nabla_k f|^2 d\mu_k \ge C \int |x|^{\alpha-2}|f|^2 d\mu_k$ ($\alpha > 2-d_k$) via Young's inequality (no sharp constants, no reflection-operator spectrum, no symmetry breaking).
  4. **N. T. Duy, N. Lam, G. Lu (2022)**, *J. Geom. Anal.* 32(4), 109 (`10.1007/s12220-021-00847-2`): Proved that for the classical Euclidean gradient $\nabla$ and **any** radial $V \ge 0$, arbitrary signed $W$, first-order weighted Hardy **never** breaks radial symmetry (Thm F).
  5. **L. Tang, H. Chen, S. Shen, Y. Jin (2022)**, *Chin. Ann. Math. Ser. B* (`10.1007/s11401-022-0317-6`) & **J. Lyu, Y. Jin, S. Shen, L. Tang (2023)**, *Mathematics* (`10.3390/math11061487`): Studied second-order Dunkl Hardy–Rellich using only the crude Cauchy–Schwarz bound $2\gamma_k$ on the reflection defect (never computing the exact spectrum of the central reflection operator $S_k$ on $\mathcal{P}_n$ and never studying first-order lower bounds for $\alpha > 0$).
  6. **F. Gesztesy, M. M. H. Pang (2025)**, *Bull. London Math. Soc.* 57(6), 1819–1840 (`10.1112/blms.70063`, upgraded from `arXiv:2408.01884v1`): Proved sharp attained power-weighted Hardy and Birman–Hardy–Rellich inequalities on finite intervals and **Euclidean** annuli $A_N(r_1, r_2)$ (zero Dunkl content).
- **Exact research gap & novelty claim:**
  - Unlike Euclidean first-order Hardy (Duy–Lam–Lu 2022, which never breaks symmetry), weighted Dunkl Hardy exhibits a **sharp three-regime phase diagram** controlled by two distinct universal thresholds:
    1. **Markovian / Beurling–Deny threshold** $\alpha_{\mathrm{BD}} = 1$ ($rV' \le V$, derived from a new pointwise jump-kernel identity),
    2. **First-order symmetry-breaking threshold** $\alpha_{\mathrm{crit}}(R, k) = (d_k - 1)/\|M_k\|_{\mathrm{op}}$ (always uniquely attained at $h$-harmonic degree $n = 1$ via a Tensor Loewner inequality on $V^{\otimes n}$).
  - For every $N \ge 2$ and $k \not\equiv 0$, **$1 = \alpha_{\mathrm{BD}} < \alpha_{\mathrm{crit}}(R, k)$ strictly**, creating a genuinely non-trivial **non-Markovian yet symmetric intermediate regime** ($1 < \alpha \le \alpha_{\mathrm{crit}}$) before **first-order symmetry breaking** occurs for $\alpha > \alpha_{\mathrm{crit}}$, together with exact closed-form attained (sign-changing, non-radial) extremizers on spherical shells $A_N(r_1, r_2)$, an exact $N=1$ zero-mode collapse at $\alpha = 2k+1$, an exact $r$-step symmetry-breaking cascade for $\mathbb{Z}_2^N$ with arbitrary multiplicities $k_1 \ge \dots \ge k_r > 0$, and an explicit Perron–Frobenius counterexample showing necessity of $rV' \le \alpha_{\mathrm{crit}} V$ fails if $W$ is restricted to $W \ge 0$.

## 2. Comparative Evaluation of Candidate Directions

| Direction | Novelty (1–5) | Technical Depth (1–5) | Proof Feasibility (1–5) | Python/Lean Verifiability (1–5) | Verdict |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **A: First-Order Dunkl Symmetry Breaking, 3-Regime Phase Diagram & Shell Extremizers** | **5** | **4.5** | **5** | **5** | **Selected** |
| B: Full Coxeter Convex Envelopes ($A_{N-1}, B_N, D_N$) & Quantitative Stability | 4.5 | 5 | 3.5 | 4 | Parked (`future_directions.md`) |
| C: Unified 1st + 2nd Order Dunkl Hardy–Rellich Symmetry Breaking ($N \ge 5$) | 5 | 5 | 3.5 | 4 | Parked (`future_directions.md`) |
| D: Weighted Dunkl Uncertainty & Linearized CKN Instability | 3.5 | 3.5 | 4 | 3.5 | Parked (`future_directions.md`) |

<!-- blind-theorems:start -->
## 3. Target Main Theorem(s) & Standing Assumptions

- **Ambient setting & objects:**
  - Let $N \ge 1$ and let $R \subset \mathbb{R}^N \setminus \{0\}$ be a finite Coxeter root system with positive subsystem $R^+$, reflection group $G = G(R) \subset O(N)$ generated by $\sigma_\alpha(x) = x - 2\frac{\langle \alpha, x\rangle}{|\alpha|^2}\alpha$, and $G$-invariant multiplicity function $k : R \to [0, \infty)$.
  - Set $\gamma_k := \sum_{\alpha \in R^+} k(\alpha) \ge 0$, effective dimension $d_k := N + 2\gamma_k \ge 1$, Dunkl weight $h_k(x) := \prod_{\alpha \in R^+} |\langle \alpha, x\rangle|^{2k(\alpha)}$, and measure $d\mu_k(x) := h_k(x)\,dx$.
  - Let $T_j u(x) := \partial_j u(x) + \sum_{\alpha \in R^+} k(\alpha)\alpha_j \frac{u(x) - u(\sigma_\alpha x)}{\langle \alpha, x\rangle}$ ($j = 1, \dots, N$), $\nabla_k u := (T_1 u, \dots, T_N u)$, $\Delta_k := \sum_{j=1}^N T_j^2$, and radial derivative $\mathcal{R}u(x) := \frac{x}{|x|}\cdot\nabla u(x) = \partial_r u$.
  - Let $\Omega := \{x \in \mathbb{R}^N : r_1 < |x| < r_2\}$ with $0 \le r_1 < r_2 \le \infty$ (covering punctured balls $B_R \setminus \{0\}$, $\mathbb{R}^N \setminus \{0\}$, and spherical shells $A_N(r_1, r_2)$ for $0 < r_1 < r_2 < \infty$; in $N = 1$, $A_1(r_1, r_2) = (-r_2, -r_1) \cup (r_1, r_2)$). For $0 < r_1 < r_2 < \infty$, let $H_{k,0}^1(A_N(r_1, r_2))$ be the completion of $C_c^\infty(A_N(r_1, r_2))$ under $\|u\|_{H_k^1}^2 := \int_{A_N} (|\nabla_k u|^2 + |u|^2)\,d\mu_k$.
  - Let $\mathcal{P}_n$ denote the space of spherical $h$-harmonics of degree $n \ge 0$ on $\mathbb{S}^{N-1}$ (eigenfunctions of $-\Delta_{k,0}$ with eigenvalue $\lambda_n = n(n + d_k - 2)$; in $N = 1$, $\mathbb{S}^0 = \{\pm 1\}$, $\mathcal{P}_0 = \operatorname{span}\{1\}$, $\mathcal{P}_1 = \operatorname{span}\{\operatorname{sgn}\}$, $\mathcal{P}_n = \{0\}$ for $n \ge 2$).
  - Define the central reflection operator $S_k u(x) := \sum_{\alpha \in R^+} k(\alpha)\bigl(u(x) - u(\sigma_\alpha x)\bigr)$ and the $N \times N$ positive-semidefinite symmetric matrix
    $$M_k := 2 \sum_{\alpha \in R^+} k(\alpha)\,\frac{\alpha \otimes \alpha}{|\alpha|^2}.$$

- **Candidate Lemma 1 (Exact $AC_{\mathrm{loc}}$ Joint-Diagonalization & Pointwise Jump-Kernel Identities):**
  Let $V \in AC_{\mathrm{loc}}((r_1, r_2))$ be real-valued (sign unrestricted). Then $S_k \in Z(\mathbb{R}[G])$ commutes with $\Delta_{k,0}$ and acts on each $G$-isotypic component $\mathcal{P}_{n,\chi}$ ($\chi \in \widehat{G}$) as the scalar $\mu_\chi := \sum_{\alpha \in R^+} k(\alpha)\bigl(1 - \chi(\sigma_\alpha)/\chi(1)\bigr) \in [0, 2\gamma_k]$. For every $u \in C_c^\infty(\Omega; \mathbb{C})$ (and every $u \in H_{k,0}^1(A_N(r_1, r_2))$ when $0 < r_1 < r_2 < \infty$ and $V \in C^1([r_1, r_2])$),
  1. *(Joint diagonalization):*
     $$\int_\Omega V(|x|)\,|\nabla_k u|^2\,d\mu_k = \sum_{n=0}^\infty \sum_{\chi \in \widehat{G}} \sum_{j=1}^{m(n,\chi)} \int_{r_1}^{r_2} \!\left[V(r)|u'_{n,\chi,j}(r)|^2 + \left(\lambda_n \frac{V(r)}{r^2} - \mu_\chi \frac{V'(r)}{r}\right)|u_{n,\chi,j}(r)|^2\right] r^{d_k-1}\,dr,$$
     with all three series converging absolutely.
  2. *(Pointwise jump-kernel identity):*
     $$\int_\Omega V(|x|)\,|\nabla_k u|^2\,d\mu_k = \int_\Omega V(|x|)\,|\nabla u|^2\,d\mu_k + \frac{1}{2}\sum_{\alpha \in R^+} k(\alpha) \int_\Omega \!\left(\frac{|\alpha|^2}{\langle \alpha, x\rangle^2} V(|x|) - \frac{V'(|x|)}{|x|}\right)|u(x) - u(\sigma_\alpha x)|^2\,d\mu_k.$$

- **Candidate Theorem 1 (Universal First-Mode Spectral Theorem):**
  Decompose $R = \bigsqcup_{\ell=1}^r R_\ell$ into irreducible subsystems spanning $W_1 \oplus \cdots \oplus W_r$ ($N_\ell = \dim W_\ell$, $\gamma_\ell = \sum_{\alpha \in R_\ell^+} k(\alpha)$) with $V_0 = (\operatorname{span} R)^\perp$. Then:
  1. $M_k|_{V_0} = 0$ and $M_k|_{W_\ell} = \frac{2\gamma_\ell}{N_\ell} I_{W_\ell}$, hence $\|M_k\|_{\mathrm{op}} = \max_{1 \le \ell \le r} \frac{2\gamma_\ell}{N_\ell}$ (with $\max \emptyset = 0$ when $k \equiv 0$).
  2. For every $n \ge 1$ and $\chi \in \widehat{G}$ with $\mathcal{P}_{n,\chi} \neq \{0\}$, $\mu_\chi \le n\,\|M_k\|_{\mathrm{op}}$.
  3. Consequently, when $k \not\equiv 0$,
     $$\alpha_{\mathrm{crit}}(R, k) := \inf\left\{\frac{\lambda_n}{\mu_\chi} : n \ge 1,\; \mathcal{P}_{n,\chi} \neq \{0\},\; \mu_\chi > 0\right\} = \frac{d_k - 1}{\|M_k\|_{\mathrm{op}}} \ge 1,$$
     is **strictly and uniquely attained at degree $n = 1$** (on the submodules $W_\ell \subset \mathbb{R}^N \cong \mathcal{P}_1$ maximizing $2\gamma_\ell / N_\ell$), with strict inequality $\lambda_n / \mu_\chi > \alpha_{\mathrm{crit}}(R, k)$ for all $n \ge 2$. Moreover, $\alpha_{\mathrm{crit}}(R, k) = 1 \iff N = 1$ (and $k > 0$), while for every $N \ge 2$ and $k \not\equiv 0$, $\alpha_{\mathrm{crit}}(R, k) \ge 1 + \frac{N-1}{2\gamma_k} > 1$. When $G$ acts irreducibly on $\mathbb{R}^N$ (or $M_k \in \mathbb{R} I_N$), $\alpha_{\mathrm{crit}}(R, k) = N\!\left(1 + \frac{N-1}{2\gamma_k}\right)$. Set $\alpha_{\mathrm{crit}}(R, 0) := +\infty$.

- **Candidate Theorem 2 (Sharp Bessel-Pair Dunkl Hardy Inequalities & Modified Remainder):**
  Let $V \in C^1((r_1, r_2))$ with $V > 0$, and define the continuous nonpositive angular defect
  $$\Phi_V(r) := \inf_{\substack{n \ge 0,\; \chi \in \widehat{G} \\ \mathcal{P}_{n,\chi} \neq \{0\}}} \left(\lambda_n \frac{V(r)}{r^2} - \mu_\chi \frac{V'(r)}{r}\right) \le 0.$$
  Then $\Phi_V \equiv 0$ on $(r_1, r_2)$ iff $r V'(r) \le \alpha_{\mathrm{crit}}(R, k)\,V(r)$ on $(r_1, r_2)$. For any $W \in C((r_1, r_2))$ such that $(r^{d_k-1}V, r^{d_k-1}W)$ is a Bessel pair on $(r_1, r_2)$ with positive solution $\varphi$, every $u \in C_c^\infty(\Omega)$ satisfies
  $$\int_\Omega V(|x|)\,|\nabla_k u|^2\,d\mu_k - \int_\Omega \bigl(W(|x|) + \Phi_V(|x|)\bigr)|u|^2\,d\mu_k \ge \int_\Omega V(|x|)\left|\varphi(|x|)\,\mathcal{R}\!\left(\frac{u}{\varphi}\right)\right|^2 d\mu_k \ge 0;$$
  in particular, whenever $r V'(r) \le \alpha_{\mathrm{crit}}(R, k)\,V(r)$, the unmodified Bessel-pair inequality ($\Phi_V \equiv 0$) holds.

- **Candidate Theorem 3 (Necessary & Sufficient Symmetrization Principle and Nonnegative-$W$ Counterexample):**
  Let $V \in C^1((r_1, r_2))$ with $V > 0$. The following are equivalent:
  1. $r V'(r) \le \alpha_{\mathrm{crit}}(R, k)\,V(r)$ for all $r \in (r_1, r_2)$;
  2. For every $W \in L^1_{\mathrm{loc}}((r_1, r_2))$ (equivalently every $W \in C((r_1, r_2))$, equivalently every $W \in C_c^\infty((r_1, r_2))$), the inequalities
     $$\text{(A) } \int_\Omega V|\nabla_k u|^2 d\mu_k \ge \int_\Omega W|u|^2 d\mu_k \;\;(\forall u \in C_c^\infty(\Omega)), \quad \text{(B) } \int_\Omega V|\mathcal{R} u|^2 d\mu_k \ge \int_\Omega W|u|^2 d\mu_k \;\;(\forall u \in C_c^\infty(\Omega)),$$
     and $\text{(C)}$ [(A) for all radial $u \in C_c^\infty(\Omega)$] are equivalent.
  3. *(Sharpness of the sign-changing $W$ quantifier):* If $W$ is restricted to nonnegative potentials $W \ge 0$, then (1) is **no longer necessary**: there exist smooth weights $V > 0$ on $A_2(1, 3)$ violating $\max(rV'/V) > \alpha_{\mathrm{crit}}(R, k)$ for which (C) $\Rightarrow$ (A) holds for every measurable $W \ge 0$.

- **Candidate Theorem 4 (Three-Regime Phase Diagram: Beurling–Deny Threshold $\alpha_{\mathrm{BD}} = 1$, Sharp Constants, Shell Extremizers & $\mathbb{Z}_2^N$ Cascade):**
  1. *(Exact Beurling–Deny / Markovianity characterization):* Let $V \in C^1((r_1, r_2))$, $V > 0$, $k \not\equiv 0$, and $\mathcal{E}_{V,k}(u) := \int_\Omega V(|x|)\,|\nabla_k u|^2\,d\mu_k$. Then $\mathcal{E}_{V,k}(|u|) \le \mathcal{E}_{V,k}(u)$ holds for all real-valued $u \in C_c^\infty(\Omega)$ **if and only if** $r V'(r) \le V(r)$ on $(r_1, r_2)$. For $V(r) = r^\alpha$, this gives $\alpha_{\mathrm{BD}} = 1$ universally, producing for every $N \ge 2$ the strict three-regime separation:
     - **Regime I ($\alpha \le 1$):** Markovian & pointwise-dominated ($\mathcal{E}_{r^\alpha, k} \ge \mathcal{E}_{r^\alpha, 0}$);
     - **Regime II ($1 < \alpha \le \alpha_{\mathrm{crit}}(R, k)$):** Non-Markovian yet radially symmetric;
     - **Regime III ($\alpha > \alpha_{\mathrm{crit}}(R, k)$):** Symmetry-breaking (both Markovianity and radial symmetrization fail).
  2. *(Exact power-weighted constants on $\mathbb{R}^N \setminus \{0\}$ and $A_N(r_1, r_2)$):* Set
     $$C_{n,\chi}(\alpha) := \frac{(d_k - 2 + \alpha)^2}{4} + \lambda_n - \alpha\mu_\chi = \frac{(\alpha + d_k - 2 - 2\mu_\chi)^2}{4} + (n + \mu_\chi)(n + d_k - 2 - \mu_\chi) \ge 0,$$
     $C_{\mathrm{Dunkl}}(\alpha) := \min_{n \ge 0, \mathcal{P}_{n,\chi} \neq \{0\}} C_{n,\chi}(\alpha)$, and $\mathcal{M}(\alpha) := \{(n, \chi) : C_{n,\chi}(\alpha) = C_{\mathrm{Dunkl}}(\alpha)\}$.
     - On $\mathbb{R}^N \setminus \{0\}$: $\int |x|^\alpha |\nabla_k u|^2 d\mu_k \ge C_{\mathrm{Dunkl}}(\alpha)\int |x|^{\alpha-2}|u|^2 d\mu_k$ for all $u \in C_c^\infty(\mathbb{R}^N \setminus \{0\})$; the constant $C_{\mathrm{Dunkl}}(\alpha)$ is **sharp** and **never attained** in the finite-RHS class. For $N \ge 2$, $C_{\mathrm{Dunkl}}(\alpha) = 0 \iff \alpha = 2 - d_k$; for $N = 1, k > 0$, $C_{\mathrm{Dunkl}}(\alpha) = 0 \iff \alpha \in \{1 - 2k, 1 + 2k\}$ (with odd zero-mode $u_0(x) = |x|^{-2k}\operatorname{sgn}(x)$ satisfying $T u_0 \equiv 0$).
     - On spherical shells $A_N(r_1, r_2)$ ($0 < r_1 < r_2 < \infty$): for all $u \in H_{k,0}^1(A_N(r_1, r_2))$ and $\alpha \in \mathbb{R}$,
       $$\int_{A_N(r_1, r_2)} |x|^\alpha |\nabla_k u|^2\,d\mu_k \ge \left(C_{\mathrm{Dunkl}}(\alpha) + \frac{\pi^2}{\ln^2(r_2/r_1)}\right)\int_{A_N(r_1, r_2)} |x|^{\alpha-2}|u|^2\,d\mu_k,$$
       with equality **if and only if** $u(r\xi) = r^{(2-\alpha-d_k)/2}\sin\!\bigl(\frac{\pi}{\ln(r_2/r_1)}\ln\frac{r}{r_1}\bigr) Y(\xi)$ for some $Y \in \bigoplus_{(n,\chi)\in\mathcal{M}(\alpha)} \mathcal{P}_{n,\chi}$. In particular (for $d_k > 1$), extremizers are unique (up to scaling) and strictly positive radial for $\alpha < \alpha_{\mathrm{crit}}$, bifurcate at $\alpha = \alpha_{\mathrm{crit}}$, and are strictly non-radial, non-$G$-invariant, and sign-changing for $\alpha > \alpha_{\mathrm{crit}}$.
  3. *(Exact $\mathbb{Z}_2^N$ $r$-step cascade):* For $G = \mathbb{Z}_2^N$ with $k_1 \ge \dots \ge k_r > 0 = k_{r+1} = \dots = k_N$, the minimizing degrees undergo an exact $r$-step cascade $m = 0 \to 1 \to \dots \to r$ at strictly increasing thresholds $\alpha_m = \frac{d_k + 2m - 3}{2k_m}$ ($m = 1, \dots, r$).
<!-- blind-theorems:end -->

## 4. Preliminary Proof Strategy & Technical Bottlenecks

- **High-level proof architecture:**
  1. **Lemma 1:** Prove the pre-expansion radial Euler cancellation ($\pm \int V' \bar{u}\partial_r u\,d\mu_k$ cancel before expanding, avoiding $V''$), mollify $V \in AC_{\mathrm{loc}}$ in $W^{1,1}_{\mathrm{loc}}$, apply Parseval + Fubini–Tonelli for (1), and expand $|\nabla_k u|^2 = |\nabla u|^2 + 2\nabla u\cdot E_k u + |E_k u|^2$ + Dunkl IBP on $C_c^\infty(\Omega)$ for the pointwise jump-kernel identity (2). Extend to $H_{k,0}^1(A_N)$ via uniform boundedness of $\mu_\chi \le 2\gamma_k$.
  2. **Theorem 1:** Prove the Tensor Loewner inequality $I^{\otimes n} - U^{\otimes n} \preceq \sum_{m=1}^n I^{\otimes(m-1)} \otimes (I-U) \otimes I^{\otimes(n-m)}$ on $V^{\otimes n}$ via $1 - \prod \varepsilon_m \le \sum(1-\varepsilon_m)$; transfer eigenvalues via the canonical $G$-equivariant polarization $\mathcal{P}_n \cong \mathcal{H}_n(k) \hookrightarrow \operatorname{Sym}^n(V) \hookrightarrow V^{\otimes n}$ (independent of inner product); compute $\|M_k\|_{\mathrm{op}}$ via real Schur's lemma on irreducible blocks $W_\ell$.
  3. **Theorems 2 & 3:** 1D Bessel-pair identity for $V \in C^1, W \in C$; smooth radial modes $u_{n,\chi,j}(|x|) \in C_c^\infty(\Omega)$ fix Paper 1's leaky $U(r)$ proof of (C) $\Rightarrow$ (B); necessity uses $\varphi_\varepsilon = \psi + \varepsilon$ + DCT + downward smooth perturbation $\widetilde{W} = W_m - \tau\rho \le W_\varepsilon$; nonnegative-$W$ counterexample proved via explicit bump $V$ and comparison of radial/mode-1 Sturm–Liouville Green's functions (Perron–Frobenius / comparison principle).
  4. **Theorem 4:** Beurling–Deny sufficiency directly from Lemma 1(2) (since $||u(x)|-|u(\sigma_\alpha x)|| \le |u(x)-u(\sigma_\alpha x)|$); necessity via localized odd bump pair supported in $B_\varepsilon(x_0) \cup B_\varepsilon(\sigma_\alpha x_0)$ with $x_0 \parallel \alpha$ where $|\alpha|^2/\langle \alpha, x\rangle^2 = |x|^{-2} + O(\varepsilon^2)$; shell extremizers via self-contained 1D log-substitution + Wirtinger Fourier sine series (no Sturm–Liouville black box); discriminant factorization for $N=1$ vs. $N \ge 2$; $\mathbb{Z}_2^N$ cascade via square-free $h$-harmonic monomials $P_S(x) = \prod_{j\in S} x_j$.
- **Main technical risks & mitigation:**
  - *Pointwise jump-kernel identity (Lemma 1(2)) for general $N \ge 2$ and non-orthogonal roots ($A_2, B_2$):* Must verify carefully that the cross-terms between distinct roots $\alpha \neq \beta$ in $|E_k u|^2$ cancel identically with the integration-by-parts terms from $2\nabla u \cdot E_k u$! (Already verified numerically to `2.3e-14` on $A_2$ and $B_2$ by Skeptic; must write out the clean algebraic proof via Dunkl–Cherednik / commutativity $[T_i, T_j] = 0$ or the exact identity $\sum_{\alpha \neq \beta} \dots = 0$ in `04_proofs.tex`!)
  - *Non-convexity of $A_N(r_1, r_2)$ in Hadamard's formula:* Resolved by zero-extension of $C_c^\infty(A_N)$ to $C_c^\infty(\mathbb{R}^N)$.
  - *Degenerate case $(N, k) = (1, 0)$:* Explicitly guarded via $d_k > 1$ in uniqueness statements.
  - *Nonnegative-$W$ counterexample proof:* Convert Skeptic's FEM bump-$V$ check into a purely analytic Sturm–Liouville comparison proof (explicitly showing $G_1 \le G_0$ for a small localized perturbation $V = 1 + \delta \eta$ on $A_2(1, 3)$, or via explicit piecewise-constant / elementary comparison).

## 5. Toy Experiments & Verified Boundary Checks

- Script [experiments/verify_round2_core.py](./experiments/verify_round2_core.py) (`ALL ROUND 2 CHECKS PASSED`):
  - Exact 1D symbolic verification (`sympy`) of raw energy $=$ diagonalized energy $+$ boundary $=$ jump-kernel energy $+$ boundary, $T(|x|^{-2k}\operatorname{sgn}(x)) = 0$, and discriminant factorization.
  - Exact numerical verification of Lemma 1(1) & 1(2) against raw $T_j u$ to $10^{-13}$–$10^{-14}$ across $\mathbb{Z}_2^2$ ($k_1\neq k_2$), $A_2$ (unit & $\sqrt{2}$-scaled roots), and $B_2$ for 7 weights (power & exponential).
  - Spectral theorem verified across 13 Coxeter & reducible systems (degrees up to 6) with strict $n \ge 2$ margin $\ge +1.0000$.
  - $\mathbb{Z}_2^3$ unequal-$k$ cascade thresholds `[2.6667, 6.0, 17.3333]` verified.
  - 2D localized odd-bump Beurling–Deny counterexamples verified in $\mathbb{Z}_2^2$ and $A_2$ at $\alpha = 1.05, 1.50, 2.50 < \alpha_{\mathrm{crit}}$ (holding at $\alpha \le 1.00$).
  - Nonnegative-$W$ counterexample verified via exact Green's function matrix comparison ($0 < G_1 \le G_0$ entrywise on $A_2(1,3)$ despite $\max(rV'/V) = 4.88 > 3.0$).

## 6. Promotion Plan for Step 1 (`paper-bootstrap`)

- **Suggested Paper Slug:** `2026-dunkl-hardy-symmetry-breaking`
- **Working English Title:** `Symmetry Breaking, Sharp Symmetrization Thresholds, and Extremizers for Weighted Dunkl Hardy Inequalities`
- **Domain:** `analysis`
- **Target Documentclass / Journal:** `amsart` (Reach: *J. Funct. Anal.*, *Calc. Var. PDE*; Target: *J. Geom. Anal.*, *Adv. Nonlinear Stud.*, *J. Differential Equations*)
- **Recommended Lean 4 Tier:** `2` (9 concrete zero-`sorry` core lemmas in `CoreLemmas.lean`: discriminant factorization, scalar & Kronecker Tensor Loewner bound, universal first-mode ratio, irreducible threshold formula, $\mathbb{Z}_2^N$ unequal-$k$ cascade, 1D Bessel-pair integral identity, 1D log-substitution shell identity, radial Euler cancellation & DCT domination bound; Tier 1 statements for Dunkl $h$-harmonic completeness)
- **Step-0 External Novelty Audit (MANDATORY NEXT STEP):**
  ```bash
  ~/.venv/bin/python shared/scripts/idea_novelty_pack.py --idea "2026-dunkl-hardy-symmetry-breaking" --export --round 1
  ```
- **Promote Command (after Round 3b novelty audit passes):**
  ```bash
  ~/.venv/bin/python shared/scripts/new_paper.py --from-idea "2026-dunkl-hardy-symmetry-breaking" --domain analysis --journal amsart --lean-tier 2
  ```
