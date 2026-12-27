<!-- referee-round: 2 -->
<!-- referee-pack-hash: f3315697155f7dbd -->
<!-- referee-strip-version: 2 -->
<!-- blind-model: Perplexity -->

# Blind Lean Back-Translation Notes — Round 2 (`Perplexity`)

Definitions (`Definitions.lean`): rotarWeight x = if |x|<=1 then x^2 else |x|, and rotarPrim x is the odd extension of x^3/3 on [0,1] and x^2/2 - 1/6 on (1,inf). Both are total functions on R with no junk values. `Statements.lean` is empty, so **no manuscript theorem is formalised**. `CoreLemmas.lean` only checks auxiliary real-variable inequalities. The `#print axioms` outputs are not included in the pack, so I cannot confirm standard-axioms-only. I see no `sorry` in the text shown.

- **Lean declaration `rotarWeight_nonneg`:**
  - Quantifiers & domains: for all x in R.
  - Hypotheses: none.
  - Conclusion: 0 <= w(x).
  - Coercions / junk-value risks: none.
  - Vacuity witness: x = 0.5, where w = 0.25.
  - Axioms / sorry: none visible.

- **Lean declaration `rotarWeight_neg`, `rotarWeight_abs`:**
  - Quantifiers & domains: all real x.
  - Hypotheses: none.
  - Conclusion: w(-x) = w(x), and w(|x|) = w(x) (w is even).
  - Coercions / junk-value risks: none.
  - Vacuity witness: x = -3 gives w = 3 on both sides.
  - Axioms / sorry: none visible.

- **Lean declaration `rotarWeight_mono`:**
  - Quantifiers & domains: reals x, y.
  - Hypotheses: 0 <= x, x <= y.
  - Conclusion: w(x) <= w(y). Monotone on [0,inf) (note w is continuous at 1: 1 = 1).
  - Coercions / junk-value risks: none.
  - Vacuity witness: x = 0.5, y = 2.
  - Axioms / sorry: none visible.

- **Lean declaration `rotarWeight_subadditive`:**
  - Quantifiers & domains: all real x, y.
  - Hypotheses: none.
  - Conclusion: w(x+y) <= 2(w(x)+w(y)). Matches eq. `w_subadd`. Sharp: equality at x=y in [-1/2,1/2] (w(2x)=4x^2=2*2x^2).
  - Coercions / junk-value risks: none. The proof reduces to |x|,|y| via monotonicity and the triangle inequality, then case-splits on thresholds.
  - Vacuity witness: x = y = 0.25: 0.25 <= 2*(0.0625+0.0625)=0.25 (equality).
  - Axioms / sorry: none visible.

- **Lean declaration `rotarPrim_neg`:**
  - Quantifiers & domains: all real x.
  - Hypotheses: none.
  - Conclusion: W(-x) = -W(x) (odd).
  - Coercions / junk-value risks: the branch at x=0 is handled by `simp`; the definition is consistent since W(0)=0.
  - Vacuity witness: x = 2: W(2) = 2 - 1/6 = 11/6.
  - Axioms / sorry: none visible.

- **Lean declaration `rotarPrim_lower_bound_canon` (private):**
  - Quantifiers & domains: reals u, v.
  - Hypotheses: 0 <= u, |v| <= u.
  - Conclusion: (1/4)(u-v) w(u) <= W(u) - W(v).
  - Coercions / junk-value risks: none. Four cases (u<=1 or >1, v sign and |v|<=1 or >1) are closed by explicit polynomial identities (I verified the last one: u^2/2 - 1/6 + b^2/2 - 1/6 - (u+b)u/4 = (u-b/2)^2/4 + 7b^2/16 - 1/3 >= 0 for b>1 since 7/16 > 1/3).
  - Vacuity witness: u = 1, v = -1/2. Both sides equal 3/8, so equality holds (this is the sharpness case in Lemma `W_lower_bound`).
  - Axioms / sorry: none visible.

- **Lean declaration `rotarPrim_lower_bound`:**
  - Quantifiers & domains: all real u, v.
  - Hypotheses: none.
  - Conclusion: (1/4)|u-v| max(w(u),w(v)) <= |W(u)-W(v)|. This is eq. `W_lb`. The proof reduces by symmetry (odd W, even w) to 0 <= a, |b| <= a, where max(w) = w(a).
  - Coercions / junk-value risks: none.
  - Vacuity witness: u = 1, v = -1/2 (equality, 3/8).
  - Axioms / sorry: none visible.

- **Lean declaration `one_sided_lip_peak_bound`:**
  - Quantifiers & domains: reals M, L, delta, A.
  - Hypotheses: 0 <= M, 0 < L, 0 < delta, 0 <= A, and (M/2) * min(M/(2L), delta) <= A.
  - Conclusion: M <= sqrt(4 L A) + (2/delta) A.
  - Coercions / junk-value risks: none (division by L and delta is safe because both are positive). The probabilistic meaning (M = sup|D|, A = local area, L = local peak of the Gaussian density) is not encoded; this is a pure real-number lemma.
  - Vacuity witness: M = 1, L = 1, delta = 1, A = 1/4. Then (1/2)*min(1/2,1)=1/4 <= A, and 1 <= sqrt(1) + 2*(1/4) = 1.5.
  - Axioms / sorry: none visible.

- **Lean declaration `w1_from_kappa1_balance`:**
  - Quantifiers & domains: reals W1, D, kappa.
  - Hypotheses: 0 < D, 0 < kappa, and for every eps in (0,1]: W1 <= 2 eps D + kappa/eps^2.
  - Conclusion: W1 <= 3 max(D^(2/3) kappa^(1/3), kappa), with real powers (rpow on positive bases, so no junk).
  - Coercions / junk-value risks: D = 0 is excluded by hD, so the case ||D||_inf = 0 is not covered (trivial in the paper). The proof takes eps=(kappa/D)^(1/3) if kappa<=D (both terms equal D^(2/3)kappa^(1/3)), else eps=1 (2D+kappa <= 3 kappa).
  - Vacuity witness: D = 1, kappa = 1/8, W1 = 0.4. Take eps=1/2; then 2*(1/2)*1 + 0.5 = ... the hypothesis holds for all eps, the minimum of 2 eps + 1/(8 eps^2) is at eps=1/2 giving 1.5, so W1 <= 1.5; conclusion bound 3*max(0.5,0.125)=1.5.
  - Axioms / sorry: none visible.

- **Lean declaration `k2_rearrangement_exponent`:**
  - Quantifiers & domains: reals M, N, c1, c2, kappa.
  - Hypotheses: M, N, c1, c2, kappa >= 0; M <= c1 kappa^(1/2); N <= c2 kappa.
  - Conclusion: 2 sqrt(MN) <= 2 sqrt(c1 c2) kappa^(3/4).
  - Coercions / junk-value risks: the case kappa = 0 uses rpow 0 conventions (0^(1/2) = 0, 0^(3/2)=0), which are fine here. `hM0` is unused.
  - Mismatch with paper: the manuscript's k=2 bound is symmetric, (kappa_1 kappa_2)^(3/8), but this lemma has one kappa with exponents 1/2 and 1. It does not formalise the symmetric two-kappa interpolation. With M <~ kappa_1^(1/2), N <~ kappa_2 it would give kappa_1^(1/4) kappa_2^(1/2), which is not symmetric.
  - Vacuity witness: M = N = kappa = c1 = c2 = 1.
  - Axioms / sorry: none visible.

- **Lean declaration `k4_smoothing_balance`:**
  - Quantifiers & domains: reals C1, C2, kappa.
  - Hypotheses: 0 < kappa.
  - Conclusion: C1 kappa^(5/4)/kappa^(5/8) + C2 kappa^(5/8) = (C1+C2) kappa^(5/8).
  - Coercions / junk-value risks: this is an algebraic identity (the exponent arithmetic 5/4 - 5/8 = 5/8). It does not say the smoothing parameter h = kappa^(5/8) is optimal, and it does not contain any smoothing inequality.
  - Vacuity witness: kappa = 1, C1 = C2 = 1: 2 = 2.
  - Axioms / sorry: none visible.

- **Lean declaration `tiling_delta_cancel`:**
  - Quantifiers & domains: reals L1, L2, kappa1, kappa2, delta.
  - Hypotheses: L1, L2 >= 0; kappa1 >= 0; kappa1 <= kappa2; delta > 0.
  - Conclusion: 6 (L2 delta) (pi sqrt(L1 kappa1)/delta) <= 6 pi L2 sqrt(L1) (kappa1 kappa2)^(1/4).
  - Coercions / junk-value risks: delta cancels exactly; the step sqrt(kappa1) <= (kappa1 kappa2)^(1/4) needs kappa1 <= kappa2. Hence the theorem `k2_bilinear_key` is only covered under this ordering (WLOG by symmetry in the paper).
  - Vacuity witness: L1 = L2 = 1, kappa1 = kappa2 = 1, delta = 1, both sides 6 pi.
  - Axioms / sorry: none visible.

## Overall assessment of the Lean layer
- Seven auxiliary lemmas check as stated (hand re-derivation agrees for the weight inequalities and the two exponent balances).
- Zero manuscript theorems (`thm:W1_kblock_phase`, `thm:k2_bilinear_key`, `thm:k4_kolmogorov`, `thm:subadditivity`) are stated in Lean, so the Lean layer gives no evidence for the probabilistic content.
- Weakest links: `k2_rearrangement_exponent` does not match the symmetric (kappa1 kappa2)^(3/8) form, and `k4_smoothing_balance` is a trivial identity. The name `k4_smoothing_balance` suggests more than is proved.
- The authors' disclosure in the abstract ("seven auxiliary real-variable lemmas") agrees with what the file contains.
