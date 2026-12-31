<!-- referee-round: 1 -->
<!-- referee-pack-hash: 5662a22c46b0f0c0 -->
<!-- referee-strip-version: 2 -->
<!-- blind-model: gemini-neon -->

# Blind Lean Back-Translation Notes — Round 1 (`gemini-neon`)

## File-Level Inventory

- **`Definitions.lean`** (`namespace Papers.Y2026DunklHardySymmetryBreaking`): **0 declarations.** Imports `Mathlib.MeasureTheory.Integral.Bochner.Basic`, `Mathlib.MeasureTheory.Function.LpSpace.Basic`, and `Mathlib.Analysis.MeanInequalities`, none of which are used anywhere in the Lean files.
- **`Statements.lean`** (`namespace Papers.Y2026DunklHardySymmetryBreaking`): **0 declarations.** Imports only `Definitions`.
- **`Y2026DunklHardySymmetryBreaking.lean`**: **0 declarations.** Barrel file importing `Definitions`, `Statements`, and `CoreLemmas`.
- **`SharedProb.lean`**: **0 declarations.** Imports only `SharedProb.Basic`.
- **`CoreLemmas.lean`** (`namespace Papers.Y2026DunklHardySymmetryBreaking`): **13 public `theorem` declarations** (10 elementary scalar/list/1D-concavity lemmas + 3 existential satisfiability witnesses) and 13 `#print axioms` commands.

---

## Declaration-by-Declaration Literal Back-Translation (`CoreLemmas.lean`)

- **Lean declaration `Papers.Y2026DunklHardySymmetryBreaking.involution_prod_union_bound`:**
  - **Classification:** Self-contained elementary discrete lemma on finite integer lists; **completely unlinked** to involutions, reflection groups, measures, or probabilistic union bounds.
  - **Quantifiers & domains:** $\forall l \in \mathrm{List}(\mathbb{Z})$ (finite ordered list of integers).
  - **Hypotheses (incl. typeclass/implicit):**
    - `H1`: $\forall x \in l,\; x = 1 \lor x = -1$.
    - Implicit/typeclass: standard Mathlib `Monoid ℤ` / `AddMonoid ℤ` instances for `List.prod` and `List.sum`.
  - **Conclusion (exact inequality, constants, direction):**
    $$1 - \prod_{x \in l} x \;\le\; \sum_{x \in l} (1 - x)$$
    in $\mathbb{Z}$ (with empty product $1$ and empty sum $0$, yielding $0 \le 0$ for $l = []$).
  - **Coercions / junk-value risks:** None. Arithmetic is in $\mathbb{Z}$ (no division, no $\mathbb{N}$ subtraction, no coercions).
  - **Vacuity witness (concrete instance satisfying all hypotheses):** $l = [-1]$ satisfies `H1`; LHS $= 1 - (-1) = 2 \le 2 = (1 - (-1)) =$ RHS. (Also $l = [-1, -1]$ gives $0 \le 4$; $l = []$ gives $0 \le 0$.)
  - **Axioms / sorry:** No `sorry`, no custom `axiom`, no `native_decide` in proof body (uses `induction`, `simp`, `rcases`, `linarith`). `#print axioms involution_prod_union_bound` appears in source, but compiler output is not included in the pack and must be audited externally.

- **Lean declaration `Papers.Y2026DunklHardySymmetryBreaking.first_mode_strict_ratio`:**
  - **Classification:** Self-contained elementary scalar inequality in $\mathbb{R}$; **completely unlinked** to eigenmodes, spherical harmonics, Dunkl operators, or Hardy constants.
  - **Quantifiers & domains:** $\forall d_k, M, \mu \in \mathbb{R},\; \forall n \in \mathbb{N}$.
  - **Hypotheses (incl. typeclass/implicit):**
    - `hd`: $1 < d_k$. (Note: $1 \le d_k$ already suffices algebraically; strictness is slightly stronger than minimal.)
    - `hM`: $0 < M$.
    - `hμ`: $0 < \mu$.
    - `hn`: $2 \le n$ (in $\mathbb{N}$).
    - `hbound`: $\mu \le (n : \mathbb{R}) \cdot M$.
    - No non-standard typeclass hypotheses.
  - **Conclusion (exact inequality, constants, direction):** Strict inequality in $\mathbb{R}$:
    $$\frac{d_k - 1}{M} \;<\; \frac{n\,(n + d_k - 2)}{\mu}.$$
  - **Coercions / junk-value risks:** Coercion `(n : ℝ)` from $\mathbb{N} \to \mathbb{R}$ occurs before all subtraction, so no $\mathbb{N}$-truncation risk. Both denominators $M$ and $\mu$ are strictly positive (`hM`, `hμ`), eliminating `x / 0 = 0` junk-value risk.
  - **Vacuity witness (concrete instance satisfying all hypotheses):** $(d_k, M, \mu, n) = (6, 2, 2, 2)$ satisfies $1 < 6$, $0 < 2$, $0 < 2$, $2 \le 2$, $2 \le 2 \cdot 2 = 4$; gives $5/2 < 6$. (Also proved in `nonvac_spectral_threshold`.)
  - **Axioms / sorry:** No `sorry` in proof body (`exact_mod_cast`, `norm_num`, `mul_le_mul_of_nonneg_left`, `mul_pos`, `linarith`, `div_lt_div_iff₀`). `#print axioms` command present; compiler output not in pack.

- **Lean declaration `Papers.Y2026DunklHardySymmetryBreaking.acrit_gt_one_of_N_ge_two`:**
  - **Classification:** Self-contained elementary scalar inequality in $\mathbb{R}$; **completely unlinked** to any critical exponent $\alpha_{\mathrm{crit}}$, ambient dimension, root multiplicity sum, or spectral quantity.
  - **Quantifiers & domains:** $\forall N \in \mathbb{N},\; \forall \gamma_k, M \in \mathbb{R}$.
  - **Hypotheses (incl. typeclass/implicit):**
    - `hN`: $2 \le N$ (in $\mathbb{N}$).
    - `hγ`: $0 < \gamma_k$.
    - `hMpos`: $0 < M$.
    - `hMle`: $M \le 2\gamma_k$.
    - No non-standard typeclass hypotheses.
  - **Conclusion (exact inequality, constants, direction):** Conjunction of a strict and a non-strict inequality in $\mathbb{R}$:
    $$1 \;<\; 1 + \frac{N - 1}{2\gamma_k} \quad\land\quad 1 + \frac{N - 1}{2\gamma_k} \;\le\; \frac{N - 1 + 2\gamma_k}{M}.$$
  - **Coercions / junk-value risks:** Coercion `(N : ℝ)` occurs before `- 1` (safe, subtraction is in $\mathbb{R}$). Both denominators $2\gamma_k > 0$ and $M > 0$ are strictly positive (`hγ`, `hMpos`), eliminating division-by-zero junk risk.
  - **Vacuity witness (concrete instance satisfying all hypotheses):** $(N, \gamma_k, M) = (2, 1, 1)$ satisfies $2 \le 2$, $0 < 1$, $0 < 1$, $1 \le 2$; gives $1 < 3/2 \le 3$. (Note: no `nonvac_*` theorem in the file witnesses this tuple.)
  - **Axioms / sorry:** No `sorry` in proof body (`exact_mod_cast`, `linarith`, `div_pos`, `field_simp`, `ring`, `div_le_div_of_nonneg_left`). `#print axioms` command present; compiler output not in pack.

- **Lean declaration `Papers.Y2026DunklHardySymmetryBreaking.concave_harnack_bound`:**
  - **Classification:** Self-contained 1-dimensional real-analysis lemma on concave functions on a closed interval; **NOT a PDE/ODE Harnack inequality** and **completely unlinked** to any differential operator, radial ODE, or Dunkl equation.
  - **Quantifiers & domains:** $\forall \varphi : \mathbb{R} \to \mathbb{R},\; \forall a, a', b', b, s, s_*, M_J \in \mathbb{R}$.
  - **Hypotheses (incl. typeclass/implicit):**
    - `ha`: $a < a'$.
    - `hb`: $b' < b$.
    - `hs`: $s \in [a', b']$ (i.e., $a' \le s \le b'$; implicitly forces $a' \le b'$ and hence $a < b$, so $b - a > 0$).
    - `hstar`: $s_* \in [a, b]$ (i.e., $a \le s_* \le b$).
    - `hconc`: `ConcaveOn ℝ (Set.Icc a b) φ` (for all $x, y \in [a, b]$ and $p, q \ge 0$ with $p + q = 1$, $p\,\varphi(x) + q\,\varphi(y) \le \varphi(px + qy)$; no continuity or measurability assumed).
    - `hnonneg_a`: $0 \le \varphi(a)$.
    - `hnonneg_b`: $0 \le \varphi(b)$.
    - `hval_star`: $\varphi(s_*) = M_J$ (merely aliases the value at one arbitrary point $s_* \in [a, b]$; $M_J$ is **not** constrained to equal $\sup_{[a,b]} \varphi$).
  - **Conclusion (exact inequality, constants, direction):** Non-strict inequality in $\mathbb{R}$:
    $$\min\!\left(\frac{a' - a}{b - a},\; \frac{b - b'}{b - a}\right) \cdot M_J \;\le\; \varphi(s).$$
  - **Coercions / junk-value risks:**
    - Pure $\mathbb{R}$, no coercions.
    - Denominator $b - a$ is strictly positive because $a < a' \le s \le b' < b$. Internal proof divisions by $s_* - a$ (when $s \le s_*$) and $b - s_*$ (when $s_* < s$) also have strictly positive denominators. No division-by-zero junk risk.
    - **Semantic risk:** `M_J` is only a pointwise value $\varphi(s_*)$ for an arbitrary $s_* \in [a, b]$, not $\sup_{[a,b]} \varphi$ (though the bound applies to any maximizer if one exists). Also `a' ≤ b'` is only implicitly enforced by `s ∈ [a', b']` (for $a' > b'$, `hs` would be vacuous).
  - **Vacuity witness (concrete instance satisfying all hypotheses):** $\varphi(x) \equiv 1$, $(a, a', b', b, s, s_*, M_J) = (0, 1, 2, 3, 1.5, 1.5, 1)$; gives $\min(1/3, 1/3) \cdot 1 = 1/3 \le 1$. (Note: no `nonvac_*` theorem in the file witnesses this lemma.)
  - **Axioms / sorry:** No `sorry` in proof body (`linarith`, `field_simp`, `ring`, `nlinarith`, `by_cases`, `div_le_div_of_nonneg_*`, `mul_le_mul_of_nonneg_right`). `#print axioms` command present; compiler output not in pack.

- **Lean declaration `Papers.Y2026DunklHardySymmetryBreaking.power_mode_const_eq`:**
  - **Classification:** Self-contained elementary polynomial identity in $\mathbb{R}$ (`by ring`); **completely unlinked** to power weights, Hardy inequalities, or mode decompositions.
  - **Quantifiers & domains:** $\forall d_k, \alpha, \mu \in \mathbb{R},\; \forall n \in \mathbb{N}$.
  - **Hypotheses (incl. typeclass/implicit):** None.
  - **Conclusion (exact inequality, constants, direction):** Exact equality in $\mathbb{R}$:
    $$\frac{(d_k - 2 + \alpha)^2}{4} + n(n + d_k - 2) - \alpha\mu \;=\; \frac{(\alpha + d_k - 2 - 2\mu)^2}{4} + (n + \mu)(n + d_k - 2 - \mu).$$
  - **Coercions / junk-value risks:** Coercion `(n : ℝ)` is benign (identity holds for all $n \in \mathbb{R}$). Division is by constant $4 \ne 0$. No junk-value risk.
  - **Vacuity witness (concrete instance satisfying all hypotheses):** Unconditional (no hypotheses); e.g. $(d_k, \alpha, \mu, n) = (2, 0, 0, 0)$ yields $0 = 0$.
  - **Axioms / sorry:** No `sorry` (`by ring`). `#print axioms` command present; compiler output not in pack.

- **Lean declaration `Papers.Y2026DunklHardySymmetryBreaking.power_mode_const_nonneg`:**
  - **Classification:** Self-contained elementary scalar inequality in $\mathbb{R}$; **completely unlinked** to power-weighted Hardy inequalities, quadratic forms, or modes.
  - **Quantifiers & domains:** $\forall d_k, \alpha, \mu \in \mathbb{R},\; \forall n \in \mathbb{N}$.
  - **Hypotheses (incl. typeclass/implicit):**
    - `hn`: $1 \le n$ (in $\mathbb{N}$).
    - `hμ0`: $0 \le \mu$. (Note: $-n \le \mu$ would already suffice algebraically; `0 ≤ μ` is slightly stronger than minimal.)
    - `hμ1`: $\mu \le d_k - 1$. (Together with `hμ0`, implies $1 \le d_k$.)
    - Note: $\alpha \in \mathbb{R}$ is completely unconstrained.
  - **Conclusion (exact inequality, constants, direction):** Non-strict inequality in $\mathbb{R}$:
    $$0 \;\le\; \frac{(d_k - 2 + \alpha)^2}{4} + n(n + d_k - 2) - \alpha\mu.$$
  - **Coercions / junk-value risks:** Benign coercion `(n : ℝ)`; division is by constant $4$. No junk-value risk.
  - **Vacuity witness (concrete instance satisfying all hypotheses):** $(d_k, \alpha, \mu, n) = (6, 3, 2, 1)$ satisfies $1 \le 1$, $0 \le 2 \le 5$; gives $0 \le 45/4$. (Also proved in `nonvac_power_weights`.)
  - **Axioms / sorry:** No `sorry` (`rw [power_mode_const_eq]`, `exact_mod_cast`, `positivity`, `mul_nonneg`, `linarith`). `#print axioms` command present; compiler output not in pack.

- **Lean declaration `Papers.Y2026DunklHardySymmetryBreaking.coxeter_an_ambient_acrit`:**
  - **Classification:** Self-contained elementary rational-function algebraic identity; **completely unlinked** to Coxeter group $A_{N-1}$, root systems, multiplicity functions, or critical exponents.
  - **Quantifiers & domains:** $\forall N \in \mathbb{N},\; \forall k \in \mathbb{R}$.
  - **Hypotheses (incl. typeclass/implicit):**
    - `hN`: $2 \le N$ (in $\mathbb{N}$; algebraically only $N \ne 0$ is needed).
    - `hk`: $0 < k$ (algebraically only $k \ne 0$ is needed).
  - **Conclusion (exact inequality, constants, direction):** Exact equality in $\mathbb{R}$:
    $$\frac{(N - 1) + 2\!\left(\frac{N(N-1)}{2}\,k\right)}{N k} \;=\; (N - 1)\!\left(1 + \frac{1}{N k}\right).$$
  - **Coercions / junk-value risks:** Coercion `(N : ℝ)` precedes `- 1` (safe). Denominators $2$ and $N k$ are strictly positive (`hN`, `hk`), so no division-by-zero junk risk.
  - **Vacuity witness (concrete instance satisfying all hypotheses):** $(N, k) = (2, 1)$ satisfies $2 \le 2$, $0 < 1$; both sides equal $3/2$.
  - **Axioms / sorry:** No `sorry` (`exact_mod_cast`, `norm_num`, `field_simp`, `ring`). `#print axioms` command present; compiler output not in pack.

- **Lean declaration `Papers.Y2026DunklHardySymmetryBreaking.coxeter_bn_acrit`:**
  - **Classification:** Self-contained elementary rational-function algebraic identity; **completely unlinked** to Coxeter group $B_N$, short/long roots, or critical exponents.
  - **Quantifiers & domains:** $\forall N \in \mathbb{N},\; \forall k_s, k_l \in \mathbb{R}$.
  - **Hypotheses (incl. typeclass/implicit):**
    - `_hN`: $2 \le N$ (**UNUSED** hypothesis; explicitly prefixed with `_` and never referenced in the proof).
    - `hpos`: $0 < 2 k_s + 2(N - 1) k_l$ (only $\ne 0$ is actually used in the proof).
    - Note: Neither $k_s \ge 0$ nor $k_l \ge 0$ is assumed.
  - **Conclusion (exact inequality, constants, direction):** Exact equality in $\mathbb{R}$:
    $$\frac{(N - 1) + 2\!\left(N k_s + N(N - 1) k_l\right)}{2 k_s + 2(N - 1) k_l} \;=\; N + \frac{N - 1}{2 k_s + 2(N - 1) k_l}.$$
  - **Coercions / junk-value risks:** Coercion `(N : ℝ)` precedes `- 1` (safe). Denominator $2 k_s + 2(N - 1) k_l$ is strictly positive by `hpos`, eliminating division-by-zero junk risk. Flagged: `_hN` is an unused hypothesis.
  - **Vacuity witness (concrete instance satisfying all hypotheses):** $(N, k_s, k_l) = (3, 1, 1)$ satisfies $2 \le 3$ and $2(1) + 2(2)(1) = 6 > 0$; both sides equal $10/3$. (Also proved in `nonvac_coxeter_table`.)
  - **Axioms / sorry:** No `sorry` (`ne_of_gt`, `eq_comm`, `add_div'`, `congr 1`, `ring`). `#print axioms` command present; compiler output not in pack.

- **Lean declaration `Papers.Y2026DunklHardySymmetryBreaking.coxeter_dn_acrit`:**
  - **Classification:** Self-contained elementary rational-function algebraic identity; **completely unlinked** to Coxeter group $D_N$, root systems, or critical exponents.
  - **Quantifiers & domains:** $\forall N \in \mathbb{N},\; \forall k \in \mathbb{R}$.
  - **Hypotheses (incl. typeclass/implicit):**
    - `hN`: $3 \le N$ (in $\mathbb{N}$; algebraically only $N \ne 1$ is needed).
    - `hk`: $0 < k$ (algebraically only $k \ne 0$ is needed).
  - **Conclusion (exact inequality, constants, direction):** Exact equality in $\mathbb{R}$:
    $$\frac{(N - 1) + 2\!\left(N(N - 1) k\right)}{2(N - 1) k} \;=\; N + \frac{1}{2k}.$$
  - **Coercions / junk-value risks:** Coercion `(N : ℝ)` precedes `- 1` (safe). Denominators $2(N - 1)k$ and $2k$ are strictly positive (`hN`, `hk`), eliminating division-by-zero junk risk.
  - **Vacuity witness (concrete instance satisfying all hypotheses):** $(N, k) = (3, 1)$ satisfies $3 \le 3$ and $0 < 1$; both sides equal $7/2$.
  - **Axioms / sorry:** No `sorry` (`exact_mod_cast`, `linarith`, `ne_of_gt`, `field_simp`, `ring`). `#print axioms` command present; compiler output not in pack.

- **Lean declaration `Papers.Y2026DunklHardySymmetryBreaking.z2n_cascade_step`:**
  - **Classification:** Self-contained elementary scalar monotonicity inequality in $\mathbb{R}$; **completely unlinked** to $\mathbb{Z}_2^N$ reflection groups, symmetry-breaking cascades, or spectral thresholds.
  - **Quantifiers & domains:** $\forall d_k, k_m, k_{\mathrm{next}} \in \mathbb{R},\; \forall m \in \mathbb{N}$.
  - **Hypotheses (incl. typeclass/implicit):**
    - `hd`: $1 < d_k$. (Note: $1 \le d_k$ suffices for $0 \le d_k + 2m - 3$ when $m \ge 1$.)
    - `hm`: $1 \le m$ (in $\mathbb{N}$).
    - `hnext`: $0 < k_{\mathrm{next}}$.
    - `hord`: $k_{\mathrm{next}} \le k_m$.
  - **Conclusion (exact inequality, constants, direction):** Strict inequality in $\mathbb{R}$:
    $$\frac{d_k + 2m - 3}{2 k_m} \;<\; \frac{d_k + 2(m + 1) - 3}{2 k_{\mathrm{next}}}.$$
  - **Coercions / junk-value risks:** Coercions `(m : ℝ)` and `((m + 1 : ℕ) : ℝ)` are benign (`m + 1` in $\mathbb{N}$ casts identically to `(m : ℝ) + 1`; subtraction `- 3` is in $\mathbb{R}$). Denominators $2 k_m$ and $2 k_{\mathrm{next}}$ are strictly positive (`0 < k_next ≤ k_m`), eliminating division-by-zero junk risk.
  - **Vacuity witness (concrete instance satisfying all hypotheses):** $(d_k, k_m, k_{\mathrm{next}}, m) = (2, 2, 1, 1)$ satisfies $1 < 2$, $1 \le 1$, $0 < 1 \le 2$; LHS $= 1/4 < 3/2 =$ RHS. (Note: no `nonvac_*` theorem in the file witnesses this lemma.)
  - **Axioms / sorry:** No `sorry` (`exact_mod_cast`, `lt_of_lt_of_le`, `linarith`, `div_le_div_of_nonneg_left`, `div_lt_div_of_pos_right`, `push_cast`, `lt_of_le_of_lt`). `#print axioms` command present; compiler output not in pack.

- **Lean declaration `Papers.Y2026DunklHardySymmetryBreaking.nonvac_spectral_threshold`:**
  - **Classification:** Trivial existential satisfiability witness in $\mathbb{R}^3 \times \mathbb{N}$ matching the hypothesis signature of `first_mode_strict_ratio`; **unlinked** to any spectral threshold or operator.
  - **Quantifiers & domains:** Existential over $d_k, M, \mu \in \mathbb{R}$ and $n \in \mathbb{N}$.
  - **Hypotheses (incl. typeclass/implicit):** None.
  - **Conclusion (exact inequality, constants, direction):**
    $$\exists d_k, M, \mu \in \mathbb{R},\; \exists n \in \mathbb{N}:\quad 1 < d_k \;\land\; 0 < M \;\land\; 0 < \mu \;\land\; 2 \le n \;\land\; \mu \le n M.$$
  - **Coercions / junk-value risks:** Benign coercion `(n : ℝ)`. No division or subtraction.
  - **Vacuity witness (concrete instance satisfying all hypotheses):** Unconditional existential; explicitly proved with $(d_k, M, \mu, n) = (6, 2, 2, 2)$.
  - **Axioms / sorry:** No `sorry` (`norm_num`). `#print axioms` command present; compiler output not in pack.

- **Lean declaration `Papers.Y2026DunklHardySymmetryBreaking.nonvac_power_weights`:**
  - **Classification:** Trivial existential satisfiability witness in $\mathbb{R}^3 \times \mathbb{N}$ matching the hypothesis signature of `power_mode_const_nonneg`; **unlinked** to any power weights or Hardy inequality.
  - **Quantifiers & domains:** Existential over $d_k, \alpha, \mu \in \mathbb{R}$ and $n \in \mathbb{N}$.
  - **Hypotheses (incl. typeclass/implicit):** None.
  - **Conclusion (exact inequality, constants, direction):**
    $$\exists d_k, \alpha, \mu \in \mathbb{R},\; \exists n \in \mathbb{N}:\quad 1 \le n \;\land\; 0 \le \mu \;\land\; \mu \le d_k - 1.$$
    (Note: the existentially quantified `_α : ℝ` is completely unused in the predicate.)
  - **Coercions / junk-value risks:** None (pure $\mathbb{R}$ subtraction and $\mathbb{N}$ inequality). Unused existential variable `_α`.
  - **Vacuity witness (concrete instance satisfying all hypotheses):** Unconditional existential; explicitly proved with $(d_k, \alpha, \mu, n) = (6, 3, 2, 1)$.
  - **Axioms / sorry:** No `sorry` (`norm_num`). `#print axioms` command present; compiler output not in pack.

- **Lean declaration `Papers.Y2026DunklHardySymmetryBreaking.nonvac_coxeter_table`:**
  - **Classification:** Trivial existential satisfiability witness in $\mathbb{N} \times \mathbb{R}^2$ matching the hypothesis signature of `coxeter_bn_acrit` (and **not** the full signatures of `coxeter_an_ambient_acrit` or `coxeter_dn_acrit`, which require $0 < k$ and $3 \le N$ respectively); **unlinked** to any Coxeter group or table.
  - **Quantifiers & domains:** Existential over $N \in \mathbb{N}$ and $k_s, k_l \in \mathbb{R}$.
  - **Hypotheses (incl. typeclass/implicit):** None.
  - **Conclusion (exact inequality, constants, direction):**
    $$\exists N \in \mathbb{N},\; \exists k_s, k_l \in \mathbb{R}:\quad 2 \le N \;\land\; 0 < 2 k_s + 2(N - 1) k_l.$$
  - **Coercions / junk-value risks:** Benign coercion `(N : ℝ)` before `- 1`. No division. Does not enforce $k_s > 0$, $k_l > 0$, or $3 \le N$ in the existential proposition (even though the concrete witness happens to use $N = 3, k_s = 1, k_l = 1$).
  - **Vacuity witness (concrete instance satisfying all hypotheses):** Unconditional existential; explicitly proved with $(N, k_s, k_l) = (3, 1, 1)$.
  - **Axioms / sorry:** No `sorry` (`norm_num`). `#print axioms` command present; compiler output not in pack.

---

## Lean Scope & Fidelity Verdict

1. **Zero Domain Formalization (Purely Algebraic / Elementary Scope):**
   `Definitions.lean` and `Statements.lean` are **completely empty**. Despite importing `Mathlib.MeasureTheory.Integral.Bochner.Basic`, `Mathlib.MeasureTheory.Function.LpSpace.Basic`, and `Mathlib.Analysis.MeanInequalities`, the Lean codebase defines **no** Dunkl operators, reflection/Coxeter groups, root systems, multiplicity functions, $L^p$ or Sobolev spaces, Hardy functionals, radial/angular decompositions, spherical harmonics, PDEs, or symmetry-breaking theorems. Every single declaration in `CoreLemmas.lean` is a **self-contained elementary algebraic, list, or 1D-concavity lemma** (plus 3 trivial existential witnesses) whose names carry domain semantics that do **not** exist in the formal types.

2. **Fidelity & Precision Audit of What *Is* Proved:**
   - All 13 declarations are mathematically sound, non-vacuous, and free of coercion bugs, $\mathbb{N}$-subtraction truncation, and division-by-zero junk-value exploits.
   - **Critical semantic caveat on `concave_harnack_bound`:** Formally proves only an elementary 1D concavity lower bound against the value $M_J = \varphi(s_*)$ at a single point $s_* \in [a, b]$. It does **not** formally mention $\sup_{[a, b]} \varphi$ and has no link to any PDE or ODE solution.
   - **Unused / mismatched hypotheses:**
     - `coxeter_bn_acrit` carries an unused hypothesis `_hN : 2 ≤ N` and does not constrain $k_s, k_l \ge 0$.
     - `nonvac_power_weights` existentially binds an unused variable `_α`.
     - Several lemmas (`involution_prod_union_bound`, `acrit_gt_one_of_N_ge_two`, `concave_harnack_bound`, `z2n_cascade_step`, `coxeter_an_ambient_acrit`, `coxeter_dn_acrit`) have no dedicated `nonvac_*` witness matching their exact hypotheses.
   - **Axioms / `sorry` status:** Visually, none of the 13 proofs contain `sorry`, custom `axiom`, `native_decide`, or `unsafe`/`extern`, and all 13 declarations have `#print axioms` commands at the bottom of `CoreLemmas.lean`. However, actual compiler output of `#print axioms` is absent from this pack and must be confirmed by an automated `lake build` / axiom audit.

3. **Bottom-Line Fidelity Warning for Manuscript Comparison:**
   Any manuscript claim that describes this Lean code as formalizing Dunkl–Hardy inequalities, symmetry breaking, Coxeter spectral thresholds, power-weighted Hardy inequalities, or PDE Harnack bounds would be **grossly overstated**. At most, the Lean module verifies **isolated elementary algebraic/rational identities, 1D scalar inequalities, a $\pm 1$-list product bound, and a 1D concavity inequality** (Tier 2 auxiliary arithmetic/algebraic checks only — **zero** Tier 1 or Tier 3 formalization of any main analytic theorem).
