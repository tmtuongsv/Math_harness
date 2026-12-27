<!-- referee-pack-hash: 239d3fa9c0f04479 -->
<!-- referee-strip-version: 2 -->
<!-- blind-model: GPT-6 -->

# Blind Referee Report
## Manuscript: Sharp k-Block Phase Transitions in Wasserstein-1 and Kolmogorov Distances under the Truncated Rotar Functional

**Materials reviewed**

1. `02_blind_reconstruction_pack.md` — Tier 1: definitions, assumptions, theorem/lemma statements and selected proof-file statements.
2. `02_blind_tier0_pack.md` — Tier 0: definitions and headline theorem statements.
3. `03_lean_backtranslation_pack.md` — Lean definitions and the declarations supplied from `CoreLemmas.lean`.

**Scope limitation.** This is a blind, statement-level mathematical review. The manuscript proofs were deliberately stripped from the first two packs, and the Lean pack contains only a small collection of elementary real-analysis lemmas. Accordingly, the report assesses plausibility, proof obligations, consistency and formalization coverage; it does not certify the headline results or their constants. The Tier 0 pack is a reduced view of the same manuscript, not independent mathematical evidence.

---

# 1. Overall assessment

The manuscript has an interesting and potentially valuable architecture: replace Fourier smoothing by real-space finite-difference/rearrangement arguments; use a block partition to obtain higher-order cancellation; distinguish the block-level functional from the summand-level functional; and separately investigate Kolmogorov bounds and subadditivity. The claimed early saturation of the Wasserstein exponent at three blocks is particularly notable.

However, the claims are technically ambitious and several are not yet sufficiently supported by the statement packs. The central issue is not merely whether individual inequalities look plausible. It is whether the stated hypotheses actually support all transitions between:

- summand-level and block-level Rotar functionals;
- signed convolution remainders and genuine probability-distribution distances;
- \(L^1\) remainder bounds and full \(W_1\) bounds;
- \(W_1\)-based estimates and Kolmogorov estimates;
- finite-second-moment assumptions and every interchange, coupling, rearrangement and smoothing step.

The most important referee concerns are:

1. **The Lean material does not formalize the headline probability theorems.** `Statements.lean` is empty in the supplied pack. The Lean declarations prove elementary properties of the weight/primitive and algebraic balancing inequalities, not the \(W_1\), Kolmogorov, block-lift or subadditivity results.
2. **The multi-summand subadditivity theorem is easy to overread.** Part (ii) has a Lyapunov remainder term, and part (iii) is conditional on three regimes. Neither statement alone gives an unconditional bound \(\kappa_1(S_m/B_m,Z)\le C\tilde\kappa_m\) for arbitrary arrays. The lower bound on a hypothetical universal \(C_0\) is logically distinct from proving that such a finite \(C_0\) exists.
3. **The block lift is a major independent theorem.** The main phase-transition estimates are expressed in \(\tilde\kappa_{m,\mathrm{blk}}\), not \(\tilde\kappa_m\). The manuscript must keep this distinction prominent and must not imply a summand-level result outside the three stated regimes.
4. **Several sharpness assertions require carefully specified asymptotic families.** In particular, the local Gaussian surgery, its normalization into blocks, the Rademacher obstruction, and the lattice construction need explicit asymptotic calculations and uniformity statements.
5. **The \(k=4\) Kolmogorov exponent \(5/8\) and the \(k=2\) bilinear geometric-mean estimate are major technical claims.** Their proof must explicitly establish all smoothing, tiling, one-sided regularity and endpoint/integrability conditions; the algebraic Lean lemmas alone do not establish these analytic inputs.

**Provisional recommendation: major revision before submission.** The programme is promising, but the central results need a complete proof audit and a sharper separation between proved unconditional results, conditional transfers, conjectural/open ranges and formalized auxiliary facts.

---

# 2. Label inventory and blind reconstruction

## 2.1 Structural labels that are not mathematical claims

- **`sec:intro`** — Introduction section. No theorem to reconstruct.
- **`tab:exponents`** — Summary table. It is a derived presentation of claims, not an independent result. Every entry must be traceable to a theorem or proposition, and the distinction between “best proved” and “open” must remain explicit.
- **`sec:setup`** — Setup section. Definitions and standing assumptions; see `ass:k_block` and the discussion below.
- **`eq:tonelli_bound`** — Integral bound for \(\kappa_1\). This is a foundational estimate and should be proved with the exact hypotheses needed for the tail-integral identities. In particular, state clearly that both variables are in \(L^2\), and make the centering/equal-second-moment assumptions explicit wherever used.
- **`sec:main_results`** — Main-results section. No independent theorem.
- **`eq:w_subadd`** — Weight subadditivity, included in `lem:W_lower_bound`.
- **`eq:W_lb`** — Primitive lower bound, included in `lem:W_lower_bound`.
- **`rem:fourier_w1_barrier`** — A methodological limitation statement. It needs a derivation of the stated Fourier integrals and the precise assumptions under which the asymptotic comparison \(\asymp\) holds. It is not a universal impossibility theorem for all Fourier methods; it is a barrier for the specified information and smoothing scheme.

## 2.2 Assumption

### `ass:k_block` — k-block variance partition

- **Statement:** A partition into \(k\) nonempty blocks exists with each normalized block variance \(\Theta_b\ge c_0\), where \(c_0\in(0,1/k]\).
- **Proof strategy:** No proof is required; this is a structural hypothesis.
- **Hidden conditions / checks:**
  - Since \(\sum_b\Theta_b=1\), the restriction \(c_0\le1/k\) is necessary.
  - The blocks must be disjoint and cover all indices, as stated.
  - Every block has positive variance, so its matched Gaussian density exists and \(L_b=(2\pi\Theta_b)^{-1/2}\) is finite.
  - Constants depending on \(c_0\) may deteriorate as \(c_0\downarrow0\); this dependence should be visible in every theorem.
- **Potential issue:** The assumption does not impose any lower bound on individual \(\theta_j\), nor does it impose a Feller condition. Any proof step that uses a uniform bound on individual summand scales is invalid unless separately justified.
- **Confidence:** High.

---

# 3. Tier 1 mathematical statements

## `lem:W_lower_bound` — Weight subadditivity and sharp primitive lower bound

- **Strategy:**
  1. Use evenness of \(w\) and reduce the weight inequality to nonnegative \(a=|x|\), \(b=|y|\).
  2. Split into the regimes \(a+b\le1\), \(a,b\le1<a+b\), one variable above one, and both above one.
  3. For the primitive inequality, use that \(W\) is odd and increasing; by symmetry and exchanging \(u,v\), reduce to \(u\ge0\), \(|v|\le u\).
  4. Split at the truncation point \(1\), compute \(W(u)-W(v)\) explicitly, and establish the lower bound in each case.
  5. Verify sharpness separately at the stated equality configurations.
- **Hidden assumptions / technical steps:**
  - The primitive formula must agree exactly with the integral definition at \(x=\pm1\).
  - The case splits must include boundary cases \(a+b=1\), \(|u|=1\), \(v=\pm1\).
  - “Sharp constants” requires equality, not merely limiting equality, at the configurations stated.
- **Potential issue:** The statement is plausible and the Lean back-translation contains a proof of the primitive inequality. But the Tier 1 manuscript’s equality claim for the weight subadditivity should be checked against the exact piecewise definition, including the transition boundary.
- **Confidence:** High for validity; medium for the sharpness exposition until all equality cases are checked.

## `thm:W1_kblock_phase` — Complete \(W_1\) k-block phase transition

- **Claimed exponent:** \(\alpha_k=\min((k+1)/4,1)\).
- **Strategy:**
  1. Write the difference between the convolution of the block laws \(P_b\) and the Gaussian block laws \(Q_b\) as a Bergström telescoping expansion.
  2. Bound all proper-subset terms using Gaussian smoothing/contraction and a single-block estimate.
  3. Represent the fully Gaussian-free remainder \(R_k=*_{b=1}^k(P_b-Q_b)\) through independent quantile couplings.
  4. Express its CDF as an expectation of a \(k\)-th finite difference.
  5. Apply the primitive inequality from `lem:W_lower_bound` to convert the finite difference into a product of coupling increments and weight factors.
  6. Use rearrangement inequalities and the block Rotar costs \(\kappa_b\) to obtain the \(k=2\) and \(k=3\) remainder bounds.
  7. For \(k\ge4\), use the stated reduction to the three-block remainder.
  8. Combine the remainder with the proper-subset terms and use \(\sum_b\kappa_b=\tilde\kappa_{m,\mathrm{blk}}\) to obtain the global exponent.
  9. Prove sharpness using the local surgery family for \(k=1,2,3\), and a separate Rademacher obstruction for the linear ceiling.
- **Hidden assumptions / technical steps:**
  - Quantile couplings must be constructed on a product space so that the \(k\) pairs are independent across blocks.
  - The quantile identity for the CDF of a signed convolution must be justified for discontinuous distributions and atoms.
  - The finite-difference representation must have the correct sign and normalization.
  - Every use of Tonelli/Fubini must be justified for the absolute integrands; finite second moments should suffice, but this must be shown.
  - The reverse Hardy–Littlewood rearrangement inequality must be applied with the correct monotonicity direction and with measurable rearrangements.
  - The \(L_b\) factors must be uniformly bounded using \(\Theta_b\ge c_0\).
  - The transition from the \(L^1\)-norm of \(F_{R_k}\) to \(W_1\) must be exact for the signed remainder and then correctly combined with the proper-subset terms.
  - The estimate for \(k\ge4\), \(\|F_{R_k}\|_1\le2^{k-3}\|F_{R_3}\|_1\), needs a proof that does not silently introduce dependence on the laws or block variances beyond the displayed factor.
  - The lower-bound examples must calculate the *block-level* \(\kappa_b\) after normalization, not substitute the unnormalized \(\kappa_1(Y_r,Z)\) without a scaling argument.
  - The Rademacher example must be an asymptotic family in which \(\tilde\kappa_{m,\mathrm{blk}}\to0\) while the claimed linear obstruction is quantified. A single fixed positive value of \(\tilde\kappa\) does not by itself rule out every exponent \(\gamma>1\).
- **Potentially false / too strong:** Not disproved from the statement pack. The main vulnerability is the sharpness proof and the transfer from block-level estimates to the exact global bound. The theorem is explicitly about \(\tilde\kappa_{m,\mathrm{blk}}\), not automatically about \(\tilde\kappa_m\).
- **Stuck at:** Verifying the finite-difference/rearrangement estimate and the claimed sharpness families without the stripped proofs.
- **Confidence:** Medium-low pending proof audit.

## `rem:fourier_w1_barrier` — Fourier \(1/3\) barrier for the specified smoothing scheme

- **Strategy:** Insert the supplied characteristic-function bound into the Plancherel representation for the smoothed signed-remainder CDF and its derivative; estimate the high-frequency integral; balance smoothing error \(O(h)\) against the Fourier term.
- **Hidden assumptions / technical steps:**
  - Define precisely \(\delta_b(t)\) and distinguish the block cost \(\kappa_b\) from the summand cost \(\tilde\kappa_m\). The statement currently switches to \(\tilde\kappa_m\) in a block-level expression.
  - State the Fourier transform convention and the exact Plancherel hypotheses.
  - Explain the high-frequency cutoff and why the integral is finite.
  - Derive the power \(h^{-(6k-1)}\), rather than merely asserting it.
  - Clarify the range of \(\tilde\kappa_m\) and the meaning of the \(\asymp\) comparison.
- **Potential issue:** The wording “cannot be replicated” is too broad unless restricted to the particular characteristic-function estimate and \(L^2\)-Plancherel smoothing architecture. It should not be read as ruling out all Fourier-analytic approaches.
- **Confidence:** Medium.

## `prop:mattner_baseline` — Baseline \(1/2\) exponent from Mattner’s convolution inequality

- **Strategy:** Apply the cited two-factor real-space convolution inequality iteratively or in the exact multi-factor form required; use the single-block bound \(W_1(P_b,Q_b)\le C L_b^{1/2}\kappa_b^{1/2}\); use \(L_b\le(2\pi c_0)^{-1/2}\); then apply a finite-dimensional sum/product inequality to obtain a constant depending only on \(k,c_0\).
- **Hidden assumptions / technical steps:**
  - The precise theorem from Mattner must match the signed/probability measures and moment assumptions used here.
  - If iteration is used, show that constants do not acquire uncontrolled dependence on intermediate Gaussian variances.
  - Establish the single-block \(W_1\) estimate for the stated range \(\Theta_b\in[c_0,1]\).
  - Explain how the \(k=2\) sharpness witness \(Y_r^{\otimes2}\) is normalized and how its Kolmogorov distance scales.
- **Potential issue:** A citation alone is insufficient for a central exponent claim. The manuscript should state the exact version of the external inequality and verify all hypotheses.
- **Confidence:** Medium.

## `thm:k2_bilinear_key` — Zero-log bilinear \(k=2\) remainder bound

- **Strategy:**
  1. Use the one-sided derivative constraint \(D_1'\ge-q_1\) (in the distributional sense) to control local peaks of \(D_1\).
  2. Tile the real line into intervals of length \(\delta\), apply the local peak estimate on each tile, and sum the contributions.
  3. Use the weighted integral costs \(\kappa_1,\kappa_2\) to control the tile areas and optimize the mesh.
  4. Exploit symmetry between the two factors, or order the costs so that \(\kappa_1\le\kappa_2\), and use the geometric-mean cancellation to remove a logarithm.
- **Hidden assumptions / technical steps:**
  - \(D_b\) need not be differentiable. The derivative inequality must be stated and proved in the sense of distributions/measures.
  - The density bound \(q_b\le L_b\) is available for the Gaussian component, but the proof must carefully identify which convolution is being differentiated.
  - The tiling must cover both tails; tail contributions must be summable with no hidden logarithmic loss.
  - The optimization must handle \(\kappa_b=0\) and the asymmetric regime \(\kappa_1\ll\kappa_2\) by continuity or a separate case.
  - Constants must depend only on \(c_0\), via the \(L_b\) bounds.
- **Potentially false / too strong:** The unconditional geometric-mean estimate is a strong claim. It is not established by the algebraic tiling-cancellation lemma alone; the full tiling and tail argument is indispensable.
- **Confidence:** Low-medium pending the analytic proof.

## `thm:k4_kolmogorov` — \(k=4\) Kolmogorov exponent \(5/8\)

- **Strategy:** Use the three-block \(W_1\) estimate to bound the relevant convolution remainder in \(L^1\), convolve with the fourth Gaussian block, and apply Stieltjes/Gaussian smoothing. Optimize the smoothing parameter by balancing a term of order \(\tilde\kappa^{5/4}/\varepsilon\) against a term of order \(\varepsilon^{5/8}\), giving \(\varepsilon\) on the scale \(\tilde\kappa^{5/8}\).
- **Hidden assumptions / technical steps:**
  - Specify exactly which three blocks are grouped and why the fourth block has a uniformly bounded Gaussian density.
  - Prove the Stieltjes smoothing inequality for the signed CDF remainder, including boundary terms.
  - Justify the exponent \(5/4\) before balancing; the Lean identity `k4_smoothing_balance` only checks the algebra after that estimate has been established.
  - Track the block variance lower bound \(c_0\) through every constant.
  - Handle \(\tilde\kappa=0\) separately, since optimization arguments often divide by powers of the error parameter.
- **Potential issue:** No contradiction is visible, but this is a headline breakthrough and requires a complete proof with every analytic estimate stated. The algebraic balancing identity is not evidence for the smoothing estimate itself.
- **Confidence:** Low-medium.

## `prop:lattice_nogo` — Lattice no-go for pure \(W_1\)-chaining

- **Strategy:** Construct lattice laws with mesh \(h\), fixed variance and mean zero; show their \(W_1\) distance to the matched Gaussian is of order \(h\); compute or lower-bound the CDF of the signed convolution remainder at a lattice-sensitive point to show its sup norm is also of order \(h\).
- **Hidden assumptions / technical steps:**
  - Give an explicit construction of each \(P_b\), including centering and exact variance matching.
  - Show both upper and lower \(\Theta(h)\) bounds for \(W_1(P_b,Q_b)\).
  - Show the lower bound for \(\|F_{R_k}\|_\infty\) does not cancel across the \(k\) signed factors.
  - Clarify whether constants are uniform over all sufficiently small \(h\) for each fixed \(k\).
  - The final implication about \(\kappa\) requires the relevant single-block estimate \(W_1\lesssim\kappa^{1/2}\) with constants uniform in the block variance range.
- **Potential issue:** The conclusion rules out bounds of a specific form \(\|F_{R_k}\|_\infty\le C(k)\sum_b W_1(P_b,Q_b)^\gamma\). It does not rule out every possible \(W_1\)-based method if additional structure or other quantities are allowed. Preserve this qualification.
- **Confidence:** Low-medium pending explicit lattice construction.

## `thm:subadditivity` — Subadditivity, multi-summand block lift and explicit lower bound

This theorem contains four logically distinct claims and should be reviewed and presented separately.

### Part (i): universal two-summand subadditivity

- **Strategy:** Telescope the two-factor convolution difference:
  \[
  (P_1*P_2)-(Q_1*Q_2)
  =(P_1-Q_1)*P_2+Q_1*(P_2-Q_2),
  \]
  or use the alternate ordering. Control the weighted CDF norm of each term by a Gaussian contraction estimate and weight subadditivity.
- **Hidden assumptions / technical steps:**
  - The convolution/CDF identity must be valid for signed finite measures.
  - The weight subadditivity constant must be combined with a contraction estimate that is uniform as either \(\theta_i\downarrow0\).
  - The variance condition \(\theta_1+\theta_2\le1\) must be used explicitly.
  - The definition of \(G_{\theta_1+\theta_2}\) and the independent Gaussian sum must be consistent.
- **Potential issue:** The statement is plausible but depends on a genuinely scale-uniform estimate. A proof that uses \(1/\sqrt{\theta_{\min}}\) would not establish the stated result.
- **Confidence:** Medium-low.

### Part (ii): Lyapunov-dominated subadditivity

- **Strategy:** Apply a truncation argument to the summands, use a classical non-uniform/Bikelis-type estimate for the truncated tails, and combine it with the Rotar costs. Normalize by \(B_m\) and sum the Lyapunov terms.
- **Hidden assumptions / technical steps:**
  - Verify the precise Bikelis inequality and its moment requirements.
  - Show truncation errors are controlled by \(\sum_j\theta_j^{3/2}\) with no hidden logarithmic factor.
  - Prove the first inequality \(\kappa_1\le\int |x||F-\Phi|\) with the exact definition of \(w\).
  - Track normalization carefully: \(Y_j=X_j/B_m\), \(\theta_j=\operatorname{Var}(Y_j)\).
- **Potential issue:** This is not a pure subadditivity estimate in \(\tilde\kappa_m\). The extra term \(\sum_j\theta_j^{3/2}\) is essential to the statement. Do not summarize it as \(\kappa_1(S_m/B_m,Z)\le C\tilde\kappa_m\).
- **Confidence:** Medium.

### Part (iii): three-regime block lift

- **Strategy:** For each block, prove a bound of the block Rotar functional by the sum of individual Rotar functionals, with constants determined by the relevant regime; then sum over the \(k\) blocks.
  - (a) Bounded block size: iterate the two-summand inequality a bounded number of times, carefully controlling intermediate variance scales.
  - (b) Lyapunov-dominated: combine the arbitrary-\(m\) Lyapunov estimate with the stated domination condition.
  - (c) Hybrid: split each block into a bounded-size exceptional part and a non-negligible-variance regular part; apply (a) and (b) and combine.
- **Hidden assumptions / technical steps:**
  - In (a), \(C(M)\) must not depend on the individual variance profile, including tiny variances.
  - In (b), the condition is blockwise and must be used with constants uniform in the block variance \(\Theta_b\ge c_0\).
  - In (c), the partition \(\mathcal N_b\sqcup\mathcal F_b\) must be disjoint; empty pieces must be handled; the regular part must have positive variance at least \(c_0'\).
  - Show the final constant is independent of \(m\) and of the number of summands in the regular part.
- **Potential issue:** The statement only transfers block to summand costs in the three specified regimes. It does not establish a universal block lift for arbitrary partitions.
- **Confidence:** Low-medium.

### Part (iv): Gaussian contraction lower bound and Zolotarev contrast

- **Strategy:** Evaluate the Gaussian perturbation limit using \(Y_1\sim N(0,1-\varepsilon)\) and the rare, large standardized skew-Bernoulli component \(Y_2=\sqrt\varepsilon\,\mathrm{SkewBern}(q)\). Compute the first-order weighted CDF perturbation, take \(q\to0\) and then \(\varepsilon\to0\), and compare numerator and denominator in the definition of \(C_{\mathrm{gauss}}\).
- **Hidden assumptions / technical steps:**
  - The order of limits \(q\to0\) then \(\varepsilon\to0\) is part of the construction and must not be interchanged without proof.
  - Establish that the denominator is positive for the approximating family.
  - Justify convergence under the weighted integral, including the tails.
  - Verify the displayed integral identity and the decimal lower bound with sufficient numerical precision.
  - Prove separately the comparison \(\zeta_{2,3}\le2\kappa_1\), with the exact test-function class and scaling.
- **Potential issue:** The assertion that the lower bound is “attained in the limit” should be distinguished from attainment of the supremum. Also, \(C_0\ge C_{\mathrm{gauss}}\) is a necessary lower bound for any universal pure subadditivity constant; it does not prove existence of such a finite universal \(C_0\).
- **Confidence:** Medium-low.

---

# 4. Additional consistency and presentation issues

## 4.1 Block-level versus summand-level quantities

The paper uses two different quantities:
\[
\tilde\kappa_m=\sum_j\kappa_1(Y_j,G_j),
\qquad
\tilde\kappa_{m,\mathrm{blk}}=\sum_b\kappa_1(U_b,\gamma_b).
\]
They are not interchangeable by definition. The principal \(W_1\) and Kolmogorov theorems are block-level statements. Any abstract, introduction, conclusion or title language that suggests a summand-level result must be qualified by the block-lift theorem and its three regimes.

## 4.2 Signed remainder is not a probability law

Each \(P_b-Q_b\) is a finite signed measure of total mass zero, and so is \(R_k\). Its cumulative function \(F_{R_k}\) is not a distribution function in the ordinary probabilistic sense. Norms such as \(\|F_{R_k}\|_1\) and \(\|F_{R_k}\|_\infty\) are legitimate, but every use of a probability-distance theorem must be checked for applicability to signed measures or derived by a separate argument.

## 4.3 Notation and definitions

- In the notation dictionary, \(\|x\|\) appears in the definition of the scalar weight; use \(|x|\) consistently.
- The notation \(Q_b\), \(\gamma_b\), and \(q_b\) should be fixed once: law, Gaussian distribution, and density should not be used interchangeably.
- The notation \(D_b'\ge-q_b\) needs a distributional interpretation, since \(F_{U_b}\) can have jumps.
- In the Fourier remark, \(\tilde\kappa_{m,(b)}\), \(\kappa_b\) and \(\tilde\kappa_m\) appear in related roles. Make the indexing unambiguous.
- The phrase “zero-log” should be defined operationally: identify the logarithmic loss that is absent and state the exact bound.

## 4.4 Abstract and contribution claims

The abstract is dense and makes many high-impact claims at once. Consider separating:
1. \(W_1\) block-level phase transition;
2. Kolmogorov \(k=2\) and \(k=4\) results;
3. subadditivity and block-lift results;
4. the Gaussian contraction lower bound.

The phrase “sharp-exponent” is appropriate only where matching lower bounds are actually supplied. For \(k\ge4\), the Rademacher obstruction supports a linear ceiling, but the proof must explicitly connect the example to the relevant block functional and parameter range.

---

# 5. Lean back-translation audit

## 5.1 What the supplied Lean code actually states

The supplied `CoreLemmas.lean` contains the following declarations:

- `rotarWeight_nonneg`
- `rotarWeight_neg`
- `rotarWeight_abs`
- `rotarWeight_mono`
- `rotarWeight_subadditive`
- `rotarPrim_neg`
- private `rotarPrim_lower_bound_canon`
- `rotarPrim_lower_bound`
- `one_sided_lip_peak_bound`
- `w1_from_kappa1_balance`
- `k2_rearrangement_exponent`
- `k4_smoothing_balance`
- `tiling_delta_cancel`

The supplied `Definitions.lean` defines `rotarWeight` and `rotarPrim`. The supplied `Statements.lean` contains only the namespace and no theorem declarations.

## 5.2 Declaration-by-declaration translation

### `rotarWeight_nonneg`

- **Quantifiers/domains:** Every real \(x\).
- **Hypotheses:** None.
- **Conclusion:** \(0\le w(x)\).
- **Coercion/junk risks:** None material.
- **Vacuity:** Not vacuous; all real inputs are covered.
- **Axioms/sorry:** No `sorry` is visible. The `#print axioms` output is not included in the pack, so the exact axiom report cannot be independently read here.

### `rotarWeight_neg`

- **Quantifiers/domains:** Every real \(x\).
- **Hypotheses:** None.
- **Conclusion:** \(w(-x)=w(x)\).
- **Risks:** None material.
- **Vacuity:** Not vacuous.
- **Axioms/sorry:** No visible `sorry`; axiom output absent.

### `rotarWeight_abs`

- **Quantifiers/domains:** Every real \(x\).
- **Hypotheses:** None.
- **Conclusion:** \(w(|x|)=w(x)\).
- **Risks:** None material.
- **Vacuity:** Not vacuous.
- **Axioms/sorry:** No visible `sorry`; axiom output absent.

### `rotarWeight_mono`

- **Quantifiers/domains:** Real \(x,y\).
- **Hypotheses:** \(0\le x\) and \(x\le y\).
- **Conclusion:** \(w(x)\le w(y)\).
- **Risks:** The nonnegative-domain restriction is essential; this is not a global monotonicity claim on \(\mathbb R\).
- **Vacuity:** For example \(x=y=0\) satisfies the hypotheses.
- **Axioms/sorry:** No visible `sorry`; axiom output absent.

### `rotarWeight_subadditive`

- **Quantifiers/domains:** Every real \(x,y\).
- **Hypotheses:** None.
- **Conclusion:** \(w(x+y)\le2(w(x)+w(y))\).
- **Risks:** The constant is 2, not 1. This is a pointwise weight inequality, not subadditivity of the Rotar functional under convolution.
- **Vacuity:** For example \(x=y=0\).
- **Axioms/sorry:** No visible `sorry`; axiom output absent.

### `rotarPrim_neg`

- **Quantifiers/domains:** Every real \(x\).
- **Hypotheses:** None.
- **Conclusion:** \(W(-x)=-W(x)\).
- **Risks:** None material.
- **Vacuity:** Not vacuous.
- **Axioms/sorry:** No visible `sorry`; axiom output absent.

### `rotarPrim_lower_bound_canon` (private)

- **Quantifiers/domains:** Real \(u,v\).
- **Hypotheses:** \(0\le u\) and \(|v|\le u\).
- **Conclusion:** \(\frac14(u-v)w(u)\le W(u)-W(v)\).
- **Risks:** This is a restricted canonical form; it is not by itself the full symmetric statement.
- **Vacuity:** \(u=v=0\) satisfies the hypotheses.
- **Axioms/sorry:** No visible `sorry`; axiom output absent.

### `rotarPrim_lower_bound`

- **Quantifiers/domains:** Every real \(u,v\).
- **Hypotheses:** None.
- **Conclusion:** \(\frac14|u-v|\max(w(u),w(v))\le|W(u)-W(v)|\).
- **Risks:** This is a deterministic real-variable inequality. It does not prove the quantile-coupling or rearrangement steps needed in the \(W_1\) theorem.
- **Vacuity:** \(u=v=0\).
- **Axioms/sorry:** No visible `sorry`; axiom output absent.

### `one_sided_lip_peak_bound`

- **Quantifiers/domains:** Real \(M,L,\delta,A\).
- **Hypotheses:** \(M\ge0\), \(L>0\), \(\delta>0\), \(A\ge0\), and
  \[
  \frac M2\min\!\left(\frac{M}{2L},\delta\right)\le A.
  \]
- **Conclusion:**
  \[
  M\le\sqrt{4LA}+\frac{2A}{\delta}.
  \]
- **Risks:** The theorem formalizes an algebraic implication from an area lower bound. It does not formalize the analytic derivation of that area lower bound from \(D'\ge-q\), nor does it formalize interval tiling.
- **Vacuity:** \(M=0,A=0,L=1,\delta=1\).
- **Axioms/sorry:** No visible `sorry`; axiom output absent.

### `w1_from_kappa1_balance`

- **Quantifiers/domains:** Real \(W_1,D,\kappa\).
- **Hypotheses:** \(D>0\), \(\kappa>0\), and for every \(\varepsilon>0\),
  \(W_1\le2\varepsilon D+\kappa/\varepsilon^2\).
- **Conclusion:**
  \[
  W_1\le3D^{2/3}\kappa^{1/3}.
  \]
- **Risks:** The positivity hypotheses exclude the zero cases; those need separate handling in any application. The lemma only optimizes a bound already assumed for every positive \(\varepsilon\).
- **Vacuity:** For example \(W_1=0,D=1,\kappa=1\).
- **Axioms/sorry:** No visible `sorry`; axiom output absent.

### `k2_rearrangement_exponent`

- **Quantifiers/domains:** Real \(M,N,c_1,c_2,\kappa\).
- **Hypotheses:** \(N,c_1,c_2,\kappa\ge0\), \(M\le c_1\kappa^{1/2}\), \(N\le c_2\kappa\).
- **Conclusion:**
  \[
  2\sqrt{MN}\le2\sqrt{c_1c_2}\,\kappa^{3/4}.
  \]
- **Risks:** There is no explicit hypothesis \(M\ge0\). The Lean real square root is defined for negative inputs by the real square-root convention, so the formal statement is not exactly the usual nonnegative-variable interpolation lemma unless \(M\ge0\) is separately supplied. Add \(M\ge0\) if that is the intended analytic quantity.
- **Vacuity:** \(M=N=0\), \(c_1=c_2=1\), \(\kappa=0\).
- **Axioms/sorry:** No visible `sorry`; axiom output absent.

### `k4_smoothing_balance`

- **Quantifiers/domains:** Real \(C_1,C_2,\kappa\).
- **Hypotheses:** \(\kappa>0\).
- **Conclusion:** The identity
  \[
  C_1\frac{\kappa^{5/4}}{\kappa^{5/8}}+C_2\kappa^{5/8}
  =(C_1+C_2)\kappa^{5/8}.
  \]
- **Risks:** Pure exponent algebra. It does not establish either analytic term being balanced in the Kolmogorov proof.
- **Vacuity:** \(C_1=C_2=0,\kappa=1\).
- **Axioms/sorry:** No visible `sorry`; axiom output absent.

### `tiling_delta_cancel`

- **Quantifiers/domains:** Real \(L_1,L_2,\kappa_1,\kappa_2,\delta\).
- **Hypotheses:** \(L_1,L_2,\kappa_1\ge0\), \(\kappa_1\le\kappa_2\), \(\delta>0\).
- **Conclusion:**
  \[
  6(L_2\delta)\frac{\pi\sqrt{L_1\kappa_1}}{\delta}
  \le6\pi L_2\sqrt{L_1}(\kappa_1\kappa_2)^{1/4}.
  \]
- **Risks:** The cancellation uses \(\delta>0\); the geometric-mean comparison uses the ordering \(\kappa_1\le\kappa_2\). This is one algebraic component of a tiling argument, not the tiling argument itself.
- **Vacuity:** \(\kappa_1=\kappa_2=0\), \(L_1=L_2=1,\delta=1\).
- **Axioms/sorry:** No visible `sorry`; axiom output absent.

## 5.3 Formalization gap — major finding

The Lean pack does **not** contain formal statements corresponding to:

- `ass:k_block`;
- `thm:W1_kblock_phase`;
- `prop:mattner_baseline`;
- `thm:k2_bilinear_key`;
- `thm:k4_kolmogorov`;
- `prop:lattice_nogo`;
- `thm:subadditivity`;
- `lem:proper_subsets`;
- `lem:gauss_contraction`;
- `lem:one_sided_lip` as a full probabilistic/analytic lemma.

`Statements.lean` is empty in the supplied material. Thus the supplied Lean development verifies a collection of auxiliary deterministic inequalities and exponent-balancing steps, but it does not formally verify the paper’s headline probability theorems. The manuscript must not describe the headline theorems as Lean-verified on the basis of this pack.

Also, the source includes `#print axioms` commands but not their resulting output. Therefore the pack does not provide enough evidence to report the exact axiom dependencies. No `sorry` appears in the displayed code, but absence from the excerpt is not a substitute for a full project audit.

---

# 6. Priority revision requests

## Major issues

1. **Provide complete proofs for the three central advances:** the \(W_1\) phase-transition theorem, the \(k=2\) bilinear bound and the \(k=4\) Kolmogorov bound. Each proof should isolate its analytic lemmas and list all hypotheses at the point of use.
2. **Separate block-level and summand-level conclusions throughout.** Add a prominent statement that the principal phase-transition estimates are in \(\tilde\kappa_{m,\mathrm{blk}}\). State exactly when the block-lift theorem permits replacement by \(\tilde\kappa_m\).
3. **Clarify the status of universal subadditivity.** Do not imply that part (i) plus part (ii) proves an unconditional all-\(m\) inequality linear in \(\tilde\kappa_m\). If existence of a finite universal \(C_0\) is not established, say so explicitly; the lower bound \(C_0>1.9451967\) is conditional on such a constant.
4. **Make the sharpness constructions fully explicit.** Include the law, normalization, block partition, exact asymptotic order of each \(\kappa_b\), and the distance lower bound. In particular, demonstrate that the Rademacher family has vanishing functional parameter in the relevant limit.
5. **Strengthen the lattice counterexample.** Give explicit lattice laws and prove non-cancellation of the signed convolution CDF at a specified point.
6. **Distinguish algebraic formalization from analytic formalization.** The current Lean files do not encode the headline probability statements. Either formalize those results or describe the Lean work narrowly as verification of auxiliary inequalities.

## Moderate issues

7. State the distributional meaning of \(D_b'\ge-q_b\) and prove it for arbitrary laws with atoms.
8. Give complete derivations of the Fourier high-frequency integral and the \(h\)-power.
9. Explain all zero-parameter cases in optimization arguments; the Lean lemmas with \(\kappa>0\) do not cover \(\kappa=0\).
10. Verify the numerical constant \(1.9451967\) independently and show enough digits to make the strict inequality reproducible.
11. Define the truncated Zolotarev test-function class carefully and prove the comparison with \(\kappa_1\).
12. Audit notation and use \(w(x)\), \(W(x)\), \(D_b\), \(P_b,Q_b,\gamma_b,q_b\) consistently.

---

# 7. Recommendation and conclusion

**Recommendation: Major revision.**

The paper presents a coherent and ambitious strategy, and the deterministic primitive inequality is a useful foundation. The proposed exponent ladder and the \(k=2\)/\(k=4\) Kolmogorov improvements are potentially significant. Nevertheless, the blind packs do not provide enough evidence to accept the headline theorems, and the supplied Lean development currently verifies only auxiliary real-variable and algebraic lemmas.

The next revision should prioritize a proof-complete version of the three central analytic results, explicit sharpness constructions, and a precise statement of the boundary between unconditional block-level results and conditional summand-level transfers. The formalization claim should be narrowed unless the probability-level theorems are actually added to the Lean project.

**Important qualification:** This report identifies proof obligations and potential gaps from stripped statements. It does not claim that a flagged theorem is false. A theorem may be correct while its blind statement pack leaves essential arguments invisible.
