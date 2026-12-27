<!-- referee-round: 3 -->
<!-- referee-pack-hash: c93cf18bc706b257 -->
<!-- referee-strip-version: 2 -->
<!-- blind-model: GPT-6 -->

# Independent Referee Report — Round 3 (GPT-6)

**Manuscript:** `2026-rotar-kblock-phase-transition`  
**Materials reviewed:** Tier 1 blind reconstruction pack, Tier 0 blind reconstruction pack, and Lean back-translation pack.  
**Scope and limitation:** This is an independent review of the statements and Lean source *as supplied*. The mathematical proof bodies in the two reconstruction packs were deliberately stripped. Accordingly, I can assess plausibility, reconstruct proof routes, identify missing hypotheses and internal inconsistencies, but cannot certify the main theorems without the actual proofs. The Lean pack contains source excerpts but no project environment, compiler output, dependency lock, or build log; no claim of successful compilation is made here.

## 1. Executive assessment

The central programme is mathematically coherent at a high level: the truncated weight satisfies `w(x) ≤ |x|`; the one-sided CDF increment constraint is the right real-space structure to exploit; quantile couplings naturally turn convolution remainders into finite differences; and Gaussian smoothing can convert an integrated remainder estimate into a Kolmogorov estimate. The exponent arithmetic stated for the Wasserstein ladder and the Kolmogorov recursion is internally consistent.

However, the packs do **not yet provide enough evidence to accept the headline results**. The most important issues are:

1. **Lean does not formalize any headline probabilistic theorem.** `Statements.lean` is empty; `CoreLemmas.lean` proves real-variable inequalities and exponent-balancing identities. This is useful supporting formalization, but it is not a formal proof of the paper's convolution, probability, measure, or normal-approximation claims.
2. **There is a definitional mismatch around the Gaussian contraction constants.** The setup explicitly defines `C_gauss` as a sharp supremum, while Lemma `lem:gauss_contraction` defines an explicit upper-bound constant `C_gc`. The theorem `thm:subadditivity` then uses `C_gauss` as though its relationship to `C_gc` were already established. That relationship is plausible but must be stated and proved.
3. **The theorem `thm:k2_bilinear_key` has a broader variance range than its motivating block setting.** It allows each variance in `[c0,1]` without requiring their sum to be at most one. Several supporting ingredients, especially `lem:gauss_contraction`, explicitly use a total-variance-at-most-one condition. Either prove the theorem over the stated larger range or add the missing condition.
4. **The sharpness constructions and constants need explicit derivations.** The local Gaussian surgery, lattice examples, the `48` remainder prefactor, the Gaussian contraction lower bound, and the asserted `Θ`/`Ω` rates are substantive parts of the results, not routine details.
5. **Tier 0 is not a self-contained proof package.** It omits the auxiliary lemmas and the explanatory material needed to reconstruct the four headline theorem proofs. This is expected of a compressed tier, but its statements should not be treated as independently audited by Tier 0 alone.

My recommendation is **major revision / proof verification required**, rather than rejection on the basis of a demonstrated false theorem. I did not find a decisive counterexample to the main phase-transition claims in the supplied statements. I did find issues of scope, definition, and verification that should be fixed before the claims are presented as fully established.

## 2. Cross-document consistency and notation

### 2.1 Standing setup

The Tier 1 setup assumes independent, mean-zero real random variables with finite positive variances, normalizes by `B_m`, and defines `theta_j = sigma_j²/B_m²`, so `sum theta_j = 1`. The block variances therefore satisfy `sum_b Theta_b = 1`. The `k`-block condition `Theta_b ≥ c0`, with `c0 ≤ 1/k`, is consistent and gives `L_b = (2πTheta_b)^(-1/2) ≤ (2πc0)^(-1/2)`.

The weight

`w(x) = x²` for `|x| ≤ 1`, and `w(x) = |x|` for `|x| > 1`,

is continuous, even, nonnegative, and satisfies `w(x) ≤ |x|`. Its odd primitive is

`W(x) = sign(x) (|x|³/3)` for `|x| ≤ 1`, and `sign(x)(x²/2 - 1/6)` outside.

The formula is consistent at `±1`, and its derivative is `w`, including at the joining points.

### 2.2 Tonelli bound

For `U,V ∈ L²`, the stated estimate

`κ₁(U,V) ≤ ∫ |x| |F_U-F_V| dx ≤ (E[U²]+E[V²])/2`

has a direct proof: on each half-line bound the absolute CDF difference by the sum of the corresponding tails, then integrate `|x|` by the tail integral formula. In particular, for variance-matched centered variables of variance `Theta`, `κ₁ ≤ Theta`. Summing over blocks gives `tildeκ_{m,blk} ≤ 1`; summing over normalized summands gives `tildeκ_m ≤ 1`. This part appears sound.

### 2.3 Notation and presentation issues

- `Q_b`, `gamma_b`, and `q_b` are used for the Gaussian law, Gaussian measure, and density. This is manageable but should be kept exact throughout.
- `R_k` is a finite signed measure of total mass zero, not a probability law. Statements involving its CDF, convolution, `L¹`, or `L∞` norms should continue to say “signed remainder” rather than casually calling it a distribution.
- The notation dictionary introduces several objects (`Lambda_m`, `psi`, `bar S`, `bar Y_j`, `bar mu_j`, `bar s`, `tilde Z_j`) that are not defined in the displayed theorem statements. If they occur in the omitted proof, their definitions and truncation conventions must be included in the full manuscript's setup or appendix.
- The packs refer to external works and a companion paper for some sharpness facts. The blind material alone does not permit verification of those external results. The final paper should state precisely which claims are new and which are imported, with complete bibliographic references and exact theorem hypotheses.

## 3. Tier 1 — theorem-by-theorem reconstruction and critique

### `sec:intro`

**Role:** Motivates the truncated Rotar functional as a finite-second-moment alternative to higher-order pseudomoments and explains why a real-space route may improve on a Fourier-smoothing route.

**Review:** The distinction between block-level `tildeκ_{m,blk}` and summand-level `tildeκ_m` is important and correctly emphasized. The narrative should avoid implying that a limitation of one Plancherel/characteristic-function implementation is a limitation of Fourier methods generally; the text mostly makes this qualification. Claims about prior work and the “artificial” exponent ceiling require careful attribution and exact comparison of hypotheses.

**Action:** State all imported rates with their precise parameter regimes and avoid comparing exponents unless the controlling functional and constants are made explicit.

### `tab:exponents`

**Role:** Summary of the Wasserstein and Kolmogorov exponents.

**Review:** The recursive values are arithmetically consistent: `e₄=5/8`, `e₅=e₆=3/4`, `e₇=13/16`, `e₈=e₉=7/8`. The closed forms in `thm:k4_kolmogorov` agree with the recurrence. Ensure the table distinguishes proven upper-bound exponents from sharp exponents: the paper claims sharpness for the `W₁` ladder, but explicitly does not claim that `e_k` is optimal for each finite `k≥4`.

### `sec:setup`

**Proof/use strategy:** Establish normalization, the Rotar functional, the signed convolution remainder, and the one-sided increment property. Use Tonelli for finiteness and Vallender's identity for quantile coupling.

**Hidden conditions:** The variables are in `L²`, which implies `L¹`; the Gaussian comparison has matching means and variances. For each block, independence of disjoint block sums follows from independence of all summands.

**Review:** Sound as stated. The one-sided increment inequality follows because `F_{U_b}` is nondecreasing and `F_{U_b}-F_{G_b}` has increments bounded below by minus the Gaussian CDF increment. This is the structural feature that should be central in the proofs.

### `eq:tonelli_bound`

**Proof strategy:** Split the integral at zero. For `x≥0`, use `|F_U(x)-F_V(x)| ≤ P(U>x)+P(V>x)`; for `x<0`, use the analogous lower-tail bound. Integrate `|x|` and apply the tail formula for second moments.

**Hidden assumptions:** `U,V∈L²`; no centering is needed for this inequality. The specialization `κ₁≤Theta` does require both variables centered and variance matched.

**Assessment:** High confidence; no apparent flaw.

### `ass:k_block`

**Proof/use strategy:** Partition the normalized variance mass one into `k` nonempty blocks, each carrying at least `c0`. This guarantees a lower bound on each Gaussian density scale and constants depending only on `k,c0`.

**Hidden assumptions:** The block partition is part of the hypothesis, not something guaranteed for every array. The feasibility restriction `c0≤1/k` is necessary from `sum Theta_b=1`.

**Assessment:** Correct and clearly stated.

### `sec:main_results`

**Role:** Organizes the proof programme: weight inequalities, Wasserstein phase transition, Kolmogorov improvements, and block lifting.

**Review:** The logical dependency graph should be explicit in the full paper. In particular, the `k≥4` Kolmogorov recursion depends on both the `k=3` integrated remainder estimate and the bilinear `k=2` estimate, plus the proper-subset control. The exposition should identify exactly where the linear-in-`κ` proper-subset terms are absorbed into a power `κ^{e_k}`; this uses `0≤κ≤1` and `e_k≤1`.

### `lem:W_lower_bound`

**Statement:** `w(x+y)≤2(w(x)+w(y))` and `|W(u)-W(v)|≥(1/4)|u-v|max(w(u),w(v))`, with sharp constants.

**Proof strategy:** For subadditivity, use evenness and monotonicity to reduce to nonnegative `a=|x|, b=|y|`, then split according to whether `a,b,a+b` are below or above one. For the primitive bound, by symmetry assume `u≥0` and `|v|≤u`; monotonicity gives `w(v)≤w(u)`. Then prove `(1/4)(u-v)w(u)≤W(u)-W(v)` by a finite case split at `u=1`, `v=0`, and `v=±1`.

**Sharpness checks:** For `x=y∈[-1/2,1/2]`, both sides of the first inequality equal `4x²`. For `v=-u/2`, `u∈[0,1]`, the cubic primitive gives equality in the second inequality. These examples support the sharp constants.

**Hidden steps:** Must handle negative arguments by evenness of `w` and oddness of `W`; all boundary cases at `±1` must be included.

**Assessment:** The claim is plausible and the stated equality cases check algebraically. High confidence in the strategy; the omitted proof must still show all case branches.

### `eq:w_subadd`

This is the first inequality within `lem:W_lower_bound`; see that entry. The constant `2` is indeed attained on the stated interval.

### `eq:W_lb`

This is the primitive lower bound within `lem:W_lower_bound`; see that entry. The claimed equality case `v=-u/2` is consistent with the cubic branch. The full proof must not silently assume `u,v` lie in the cubic region except in the equality example.

### `thm:W1_kblock_phase`

**Part (i), proof strategy:** Couple each block sum `U_b` to its Gaussian counterpart `V_b` by the comonotone quantile coupling. Write the CDF of the signed convolution remainder as the expectation of a `k`-fold finite difference of a step/indicator kernel. Integrate the absolute value and use the finite-difference identity to express the Wasserstein remainder through increments of the primitive `W`. Apply the sharp primitive lower bound and the countermonotone/reverse Hardy–Littlewood rearrangement inequality to separate the `k` quantile errors. The one-block input is the `W₁`-from-`κ` estimate; the two-block and three-block displayed bounds then yield powers `3/8` and `1` respectively. For `j≥4`, convolving the three-block remainder with the remaining signed measures costs at most a factor `2` per added signed factor, giving `2^{j-3}`.

**Part (ii), proof strategy:** For `k=1,2,3`, use independent copies of the local Gaussian surgery and establish the asymptotics `κ₁(Y_r,Z)~const·r⁴` and `W₁(sum/√k,Z)~const·r^{k+1}`. For the saturated exponent `1`, use normalized Rademacher arrays partitioned into `k` equal blocks and show both the block Rotar sum and Wasserstein error are order `m^{-1/2}`.

**Hidden assumptions / technical obligations:**
- The quantile couplings across blocks must be independent, and the signed convolution identity must be justified for finite signed measures and CDFs.
- The finite-difference integration must be justified by Fubini/Tonelli; the required integrability follows from the finite second moments but should be shown.
- The rearrangement inequality must apply to the actual quantile error functions and weight rearrangements, including possible atoms and generalized inverses.
- The constants in the `R₂` and `R₃` bounds must be tracked carefully; the claimed `48` is a concrete numerical assertion.
- The `j≥4` factor `2^{j-3}` uses total variation `||P_b-Q_b||_{TV}≤2` (with the convention for total variation made explicit).
- The surgery asymptotics need two-sided estimates, not just upper bounds. The variance-matching construction must be shown to preserve mean zero and variance one.
- For the Rademacher lower bound, prove the block-level functional and Wasserstein distance have the claimed orders uniformly along the chosen sequence.

**Potential issue:** The theorem says the Wasserstein exponent is sharp uniformly for each `k`, but the displayed local-surgery construction is only used for `k=1,2,3`; for `k≥4` the Rademacher construction supplies the ceiling `1`. This is consistent with `min((k+1)/4,1)=1` for `k≥3`, but the case `k=3` is covered by both constructions. Clarify this division in the proof.

**Assessment:** Plausible; high confidence in the exponent arithmetic, medium confidence in the analytic theorem until the finite-difference/rearrangement and lower-bound details are supplied.

### `rem:fourier_w1_barrier`

**Proof strategy:** Gaussian smooth the signed CDF remainder, bound the smoothed `L¹` norm through a weighted Cauchy–Schwarz inequality and Plancherel, then balance the smoothing error `O(h)` against the Fourier estimate `O(κ^k h^{-(6k-1)/2})`. This gives `h=κ^{2k/(6k+1)}` and exponent `2k/(6k+1)<1/3`.

**Hidden steps:** The Fourier transform convention, the relation `hat G(t)=t^{-1} product δ_b(t) exp(-h²t²/2)`, treatment near `t=0`, and the derivative term `hat G'` all need exact bounds. The text says the obstruction is visible already from `||hat G||₂`; the actual `L¹` estimate also needs `||hat G'||₂`, which must not worsen the displayed rate.

**Assessment:** This is a limitation of the specified proof route, not a theorem about all Fourier methods. The wording mostly acknowledges this. Medium confidence pending the complete integral estimates.

### `prop:mattner_baseline`

**Proof strategy:** Apply the two-factor convolution inequality to the first two blocks, then convolve the remaining independent probability laws; use the single-block bound `W₁(P_b,Q_b)≤C(c0)κ_b^{1/2}` and sum the resulting terms. Since `sum κ_b≤1`, an arithmetic sum of square roots is bounded by a constant times `(sum κ_b)^{1/2}`.

**Hidden assumptions:** The exact version of Mattner's theorem must match the distance convention and permit the stated variances/densities. For `k>2`, explain the iteration or grouping step; do not merely cite the `k=2` result without showing why further convolution preserves the bound.

**Assessment:** Plausible, but the citation's exact hypotheses and constants must be checked in the full paper.

### `prop:kolmogorov_lower`

**Proof strategy:** Use the local surgery for `k` singleton blocks to obtain `Δ=Ω(r^k)` while each block functional is order `r⁴`; use normalized Rademacher arrays to force the exponent not to exceed one after saturation.

**Hidden assumptions:** The `Ω` lower bound requires a nonzero leading coefficient in the expansion of the Kolmogorov discrepancy. The Rademacher estimate requires a local central limit/de Moivre–Laplace lower bound at a lattice jump, plus the order of the block functional.

**Assessment:** The claimed ceiling `min(k/4,1)` is internally consistent with the two constructions. The result is described as adapted from a companion paper, so the exact transfer from summand-level to block-level must be demonstrated rather than asserted.

### `thm:k2_bilinear_key`

**Proof strategy:** Use the one-sided increment condition for the first CDF difference `D₁` to control its local peaks on a uniform tiling. Convert local area bounds to local sup bounds with `lem:one_sided_lip`; use the Gaussian density peak for the second block and the one-sided structure to estimate the convolution. Optimize the tile width `δ` and balance the two asymmetric block errors, yielding `(κ₁κ₂)^{1/4}` without stochastic ordering.

**Hidden assumptions / technical obligations:**
- The tiling must cover the real line and the sum of local errors must converge uniformly.
- Gaussian density peaks and tails must be controlled uniformly using `Theta_b≥c0`.
- The proof must handle `κ_b=0` by a limiting argument or a separate exact-Gaussian case.
- The statement needs to say whether `Theta₁+Theta₂≤1` is assumed. The current statement only requires `Theta_i∈[c0,1]`, allowing total variance up to two. The main block application has total variance at most one, and `lem:gauss_contraction` explicitly assumes `theta₁+theta₂≤1`. This is a **scope mismatch**. Add the sum condition or provide a proof and constants valid up to total variance two.

**Assessment:** Central and plausible, but the missing/unclear total-variance condition is a material issue. Medium confidence.

### `thm:k4_kolmogorov`

**Proof strategy:** Establish a smoothed CDF bound by convolving the three-block remainder with a Gaussian of scale `h`, using `||F_{R₃}||₁=O(κ)` from the `k=3` Wasserstein result. Control the smoothing error using the `k-3` block estimate and the bilinear `k=2` estimate as appropriate. Balance the two contributions `C₁κ^{1+e}/h` and `C₂h` (or the corresponding exact powers), choosing `h=κ^{(1+e)/2}`. This yields `e_k=(1+e_{k-3})/2`.

**Exponent audit:** The recurrence and closed forms are correct. The listed values `5/8, 3/4, 3/4, 13/16, 7/8, 7/8` are consistent. The inequality `1-e_k≤(3/4)2^{-floor((k-1)/3)}` is valid.

**Hidden assumptions:** Need a precise smoothing inequality for finite signed measures; justify the Gaussian derivative/supremum bound and the treatment of the proper-subset terms. Show that constants remain functions only of `(k,c0)` through the recursion. Handle `κ=0` separately, since the formal balancing uses positive smoothing scale.

**Assessment:** Recursion is correct; theorem proof depends critically on the `k=2` and `k=3` inputs and the proper-subset estimate. Medium confidence until those are verified. The manuscript appropriately disclaims finite-`k` optimality.

### `prop:lattice_nogo`

**Proof strategy:** Construct centered lattice laws of mesh `h` with exact variance `1/k`, and show their Wasserstein distance to the matching Gaussian is order `h` because the CDF is a step function while the Gaussian CDF is smooth. The convolution of the signed differences retains a jump/discrepancy of order `h`. If a bound by `sum W₁^γ` held with `γ>1`, its right side would be `O(h^γ)`, contradicting an `Ω(h)` left side.

**Hidden assumptions:** Give an explicit family with exact mean and variance, not merely approximate variance. Show the signed convolution remainder has an order-`h` discrepancy for every fixed `k`, including no cancellation of the leading lattice jump. Constants may depend on fixed `k`.

**Assessment:** The no-go implication is logically correct once the construction is proved. The construction itself is nontrivial and should be explicit. It rules out the stated pure `W₁`-chaining form, not every Wasserstein method; the text correctly qualifies this.

### `thm:subadditivity`

**(i) Two-summand subadditivity.** Strategy: Expand `P₁*P₂-Q₁*Q₂` as `(P₁-Q₁)*Q₂ + P₁*(P₂-Q₂)` (or the symmetric telescoping form). Control the first term by Gaussian contraction (`lem:gauss_contraction`). For the second, use the corresponding contraction/tail estimate and the weight subadditivity inequality, with the stated additive remainder `16(κ₁+κ₂)`. Verify all signed-measure convolution inequalities and total variation constants.

**(ii) Lyapunov-dominated bound.** Strategy: Truncate the summands, recenter and renormalize the truncated array, apply a nonuniform/Bikelis-type Kolmogorov estimate, and integrate the resulting tail bound with weight `|x|`. The truncation and normalization errors should be controlled by `tildeκ_m + sum theta_j^{3/2}`.

**(iii) Three-regime block lift.** Strategy: In (a), repeatedly combine at most `M_blk` summands per block using the two-summand inequality. In (b), use the Lyapunov-dominated estimate blockwise and absorb `sum theta_j^{3/2}` into the summand Rotar sum. In (c), split each block into a bounded-size part and a Lyapunov-dominated part, then combine the two estimates. Constants must be independent of `m` and depend only on the listed parameters.

**(iv) Gaussian contraction lower bound and Zolotarev contrast.** The integral identity

`1+2∫₀∞w(x)xφ(x)dx = 1+2(2φ(0)-2φ(1)+overlineΦ(1))`

is correct by integration by parts on `[0,1]` and `[1,∞)`. The limiting skewed-Bernoulli/Gaussian construction must show the ratio tends to this value. The Zolotarev comparison needs a precise definition of the test-function class and a proof of the pointwise domination `ζ₂,₃(Y_j,G_j)≤2κ₁(Y_j,G_j)`.

**Major definitional issue:** The setup defines `C_gauss` as a supremum over `theta₁+theta₂=1`. Lemma `lem:gauss_contraction` instead proves a bound with `C_gc<6.60` for `theta₁+theta₂≤1`, and does not explicitly identify `C_gc` with the sharp supremum. The theorem's notation says `C_gc` is the Gaussian contraction constant, but then part (iv) refers to the *sharp* `C_gauss`. State the definitions distinctly and prove `C_gauss≤C_gc<6.60` (or adjust the notation). The asserted lower bound `C_gauss≥1.9451967` requires its own limiting argument.

**Other hidden conditions:** Part (i) has `theta₁+theta₂≤1`, which is important for the contraction estimate. Part (ii) needs all centering/variance-normalization details after truncation. Part (iii) should define whether the block partition is fixed in advance and ensure all sub-block variance lower bounds used in constants are satisfied. Part (iv)'s final `ζ₂,₃` inequality requires the sum of the Gaussian comparison variances to be one and a valid convolution subadditivity argument.

**Assessment:** The parts are plausible but combine several distinct results. They should be split into separate theorem/proposition statements or given a clearly modular proof. Medium-to-low confidence on the claimed explicit constants until the missing estimates are exposed.

### `lem:one_sided_lip`

**Part (i), strategy:** At a point in `I` where `|D|` is near its supremum, use the one-sided increment bound to obtain a triangular region of area at least `(M/2) min(M/(2L),δ)` inside `I±`. Rearrange this area inequality to obtain `M≤sqrt(4LA)+(2/δ)A`.

**Part (ii), strategy:** Cover the line by intervals and apply the local peak bound with the Gaussian density maximum `L`; combine with the weighted integral `κ`. For the Wasserstein estimate, split the integral of `|D|` into a central region and tails, using `w(x)=x²` centrally and `w(x)=|x|` in the tails; optimize the cutoff. If `κ≤1`, combine the Kolmogorov estimate with the interpolation inequality to get the square-root rate.

**Hidden assumptions:** The supremum may not be attained; use approximate maximizers. The one-sided increment bound is essential and must be invoked for both signs of `D`. The interval cover and tail integrals must be justified. `L` is positive and finite because `Theta>0`.

**Assessment:** The local algebraic inequality is formally represented in Lean (`one_sided_lip_peak_bound`), but the analytic step deriving its area hypothesis from the CDF increment condition is not formalized there. Medium-high confidence in the argument shape.

### `lem:proper_subsets`

**Proof strategy:** Expand the full signed convolution by the Bergström/telescoping identity. For a nonempty proper subset `A`, the complementary Gaussian convolution has positive total variance at least `c0`; its density smooths the signed remainder. Express the CDF as an integral against this Gaussian density and bound it by the block `κ_b` terms, summing over subsets. The `L¹` norm additionally uses the finite first-moment/weighted integral controls.

**Hidden assumptions:** The complement is nonempty, so its Gaussian variance is at least `c0`; the signed measure `R_A` has total mass zero. Fubini and convolution-CDF identities need justification. The `L¹` bound requires integrability of the signed CDF, not just a uniform bound. The constants depend on `j,c0` and the number of subsets.

**Assessment:** Plausible but one of the least transparent technical lemmas. The exact derivation of both `L∞` and `L¹` estimates should be shown; a Gaussian smoothing argument alone does not automatically give the global `L¹` bound.

### `lem:lattice_w1_lb`

**Proof strategy:** On each lattice cell of length `h`, `F_P` is constant away from a jump endpoint. The best constant approximation in `L¹` to the increasing Gaussian CDF on that cell has error at least a constant times `h² inf q_Theta`; summing over cells inside `[-1,1]` gives a lower bound proportional to `q_Theta(1)h`.

**Hidden assumptions:** The shifted lattice may not align with `[-1,1]`; account for the two partial boundary cells. The Gaussian density is bounded below by `q_Theta(1)` on `[-1,1]` for `Theta≤1` (indeed its minimum there is at an endpoint). Be precise about whether the CDF is constant on half-open cells and how atoms at cell boundaries are assigned.

**Assessment:** The bound is plausible and the factor `1/4` is conservative. High confidence in the general method; exact endpoint accounting should be included.

### `lem:gauss_contraction`

**Proof strategy:** Write the convolution with `q_{theta₂}` as an expectation over a Gaussian shift. Use Taylor expansion of the weight or its primitive on the central region, with a second-derivative envelope `sup_{|s|≤1}|φ''(u-s)|`, and use a tail estimate outside. Split at the unit scale and exploit `theta₁+theta₂≤1` to keep constants uniform. This yields `C_gc=max(C_gc,1,5+2√(2/π))<6.60`.

**Hidden assumptions:** The convolution notation for a CDF difference and a density must be defined. Justify differentiating/integrating under the integral and control the tail contribution uniformly. The numerical integral `C_gc,1≈3.1524` needs a reproducible analytic or certified numerical bound; a floating-point approximation alone does not prove `<6.60`.

**Assessment:** Plausible; the explicit constant is testable. Note again that this lemma proves an upper bound `C_gc`, not by itself the sharpness or definition of `C_gauss`.

## 4. Tier 0 — independent headline-statement pass

Tier 0 contains five labels: `ass:k_block`, `thm:W1_kblock_phase`, `thm:k2_bilinear_key`, `thm:k4_kolmogorov`, and `thm:subadditivity`. These overlap with Tier 1 and do not introduce a different mathematical statement in the excerpts supplied.

- **`ass:k_block`:** Same assessment as Tier 1. Feasible and correctly normalized.
- **`thm:W1_kblock_phase`:** Same proof route and caveats as above. Tier 0 does not include `lem:W_lower_bound`, `lem:one_sided_lip`, or the rearrangement details, so it is not self-contained enough to assess the proof chain.
- **`thm:k2_bilinear_key`:** Same total-variance scope mismatch noted above. Tier 0 omits the local peak and Gaussian contraction lemmas needed to see where the hypothesis is used.
- **`thm:k4_kolmogorov`:** Recurrence is arithmetically correct. Tier 0 omits `prop:proper_subsets` (in Tier 1 named `lem:proper_subsets`), the bilinear estimate's technical proof, and the smoothing inequalities; the theorem therefore remains a high-level claim in this pack.
- **`thm:subadditivity`:** The four clauses are not a single elementary theorem; each requires a separate proof. Tier 0 does not include the definition of `C_gauss` in the setup excerpt, nor the Gaussian contraction lemma, so it conceals the constant issue that is visible when Tier 1 and Lean are read together.

**Tier 0 verdict:** No new contradiction appears, but the compression removes exactly the technical material needed to evaluate the headline claims. It is suitable as a blind statement-only challenge, not as a sufficient referee record.

## 5. Lean back-translation and formalization audit

### 5.1 Definitions

`rotarWeight(x)` is the piecewise function `x²` on `|x|≤1` and `|x|` otherwise. `rotarPrim(x)` is its odd primitive, cubic on `[-1,1]` and quadratic outside. The definitions match the mathematical setup.

`Statements.lean` contains only imports and an empty namespace. Thus none of the headline probability statements are formal declarations in the supplied Lean project.

### 5.2 Individual Lean declarations

For each declaration below, the hypotheses and conclusion are read from its formal type, not inferred from its name.

- **`rotarWeight_nonneg (x : ℝ)`**: For every real `x`, `0≤rotarWeight x`. No extra hypotheses. Direct case split. No division/coercion issue.
- **`rotarWeight_neg (x : ℝ)`**: For every real `x`, the weight is even: `rotarWeight(-x)=rotarWeight(x)`. No extra hypotheses.
- **`rotarWeight_abs (x : ℝ)`**: For every real `x`, `rotarWeight(|x|)=rotarWeight(x)`. No extra hypotheses.
- **`rotarWeight_mono {x y : ℝ}`**: If `0≤x` and `x≤y`, then `rotarWeight(x)≤rotarWeight(y)`. This is monotonicity only on the nonnegative half-line; it does not claim global monotonicity on all of `ℝ`.
- **`rotarWeight_subadditive (x y : ℝ)`**: For all real `x,y`, `rotarWeight(x+y)≤2(rotarWeight(x)+rotarWeight(y))`. The factor two is explicit. This is the only formalized subadditivity statement for the weight, not subadditivity of `κ₁`.
- **`rotarPrim_neg (x : ℝ)`**: For all real `x`, `rotarPrim(-x)=-rotarPrim(x)`. Oddness.
- **`rotarPrim_lower_bound (u v : ℝ)`**: For all real `u,v`, `(1/4)|u-v|max(rotarWeight(u),rotarWeight(v))≤|rotarPrim(u)-rotarPrim(v)|`. No domain restriction. This matches the primitive inequality in `lem:W_lower_bound`.
- **`one_sided_lip_peak_bound {M L δ A : ℝ}`**: Given `M≥0`, `L>0`, `δ>0`, `A≥0`, and `(M/2)·min(M/(2L),δ)≤A`, conclude `M≤sqrt(4LA)+(2/δ)A`. This is a purely algebraic interpolation inequality. It does **not** formalize the probability/CDF argument that produces the area lower bound.
- **`w1_from_kappa1_balance {W₁ D κ : ℝ}`**: Given `D>0`, `κ>0`, and for every `ε∈(0,1]` the bound `W₁≤2εD+κ/ε²`, conclude `W₁≤3·max(D^(2/3)κ^(1/3),κ)`. This proves an optimization step only. It does not prove that the assumed bound in `ε` holds for a CDF discrepancy.
- **`k2_rearrangement_exponent {M N c₁ c₂ κ : ℝ}`**: Given all of `M,N,c₁,c₂,κ` nonnegative, `M≤c₁κ^(1/2)` and `N≤c₂κ`, conclude `2√(MN)≤2√(c₁c₂)κ^(3/4)`. This is an exponent multiplication identity/inequality, not the rearrangement inequality itself.
- **`rotarPrim_hasDerivAt (x : ℝ)`**: For every real `x`, `rotarPrim` is differentiable at `x` with derivative `rotarWeight(x)`. The proof explicitly treats `x=±1`; this is the expected boundary check.
- **`k2_rearrangement_exponent_symm {I₁ I₂ c₁ c₂ κ₁ κ₂ : ℝ}`**: Given all six variables nonnegative, `I₁≤c₁κ₁^(3/4)` and `I₂≤c₂κ₂^(3/4)`, conclude `2√(I₁I₂)≤2√(c₁c₂)(κ₁κ₂)^(3/8)`. This is a scalar exponent estimate; it does not encode any probability variables or rearrangement hypotheses.
- **`kolmogorov_recursion_balance {C₁ C₂ κ e : ℝ}`**: Given only `κ>0`, prove the identity `C₁κ^(1+e)/κ^((1+e)/2)+C₂κ^((1+e)/2)=(C₁+C₂)κ^((1+e)/2)`. `C₁,C₂,e` are arbitrary reals; no positivity assumptions on them are needed for the identity.
- **`k4_smoothing_balance {C₁ C₂ κ : ℝ}`**: Given `κ>0`, prove the special case with exponents `5/4` and `5/8`. Again, this is algebraic balancing only.
- **`tiling_delta_cancel {L₁ L₂ κ₁ κ₂ δ : ℝ}`**: Given `L₁,L₂,κ₁≥0`, `κ₁≤κ₂`, and `δ>0`, prove the displayed inequality after cancellation of `δ`. The hypotheses imply `κ₂≥0`. The essential scalar fact is `sqrt(κ₁)≤(κ₁κ₂)^(1/4)` under `κ₁≤κ₂`; no probability or tiling objects are formalized.

### 5.3 Axioms, `sorry`, vacuity, and compilation

- The pack shows `#print axioms` for ten selected theorems. It does not show the resulting output. Therefore the source indicates an intention to inspect axioms but does not itself provide evidence of the actual axiom lists.
- No `sorry` appears in the displayed Lean excerpts. This is not enough to certify that the full project has no `sorry`, because imported modules and omitted project files are not included.
- The declarations are non-vacuous as scalar propositions: their hypotheses admit ordinary real witnesses (for example, choose positive `L,δ`, nonnegative `M,A` satisfying the area premise; choose `κ=1` in the balancing lemmas). None of these statements contains measure-theoretic typeclass assumptions or hidden probability hypotheses.
- There are no nontrivial `ℕ→ℝ` coercion or `x/0` junk-value hazards in the displayed signatures. The real powers are `Real.rpow`; the balance lemmas explicitly assume `κ>0` where division occurs.
- **Compilation status is unknown.** The pack supplies no Lean version, Mathlib revision, `lakefile`, dependency state, or build output. A successful build and the actual `#print axioms` output should be attached before describing the Lean component as checked.

### 5.4 What the Lean development does and does not certify

It does certify, if compiled as shown, a useful collection of elementary facts about the weight, primitive, derivative, and scalar exponent balances. It does not certify:

- the Tonelli bound for `κ₁`;
- the one-sided CDF increment property;
- the local peak estimate from a CDF area argument;
- the one-block `W₁` estimate;
- quantile coupling or the finite-difference representation of `F_{R_k}`;
- the reverse Hardy–Littlewood rearrangement step;
- the `R₂`/`R₃` remainder estimates or the factor `48`;
- the proper-subset Bergström terms;
- the Gaussian contraction inequality or its sharp constant;
- the lattice lower bounds;
- the `k=2` bilinear Kolmogorov theorem;
- the recursive Gaussian smoothing theorem;
- the Lyapunov truncation estimate or any of the three block-lift regimes.

This distinction should be reflected accurately in the paper's AI/formalization disclosure. “Auxiliary real-variable lemmas are formalized” is supported by the source; “the main theorems are formally verified” would not be.

## 6. Priority revisions

1. **Resolve the variance-domain mismatch in `thm:k2_bilinear_key`.** Either add `Theta₁+Theta₂≤1` to the statement or prove the stated result for all `Theta₁,Theta₂∈[c0,1]` and update the supporting lemmas accordingly.
2. **Separate and define `C_gauss` and `C_gc`.** Keep the sharp supremum and the explicit uniform upper bound distinct. Prove `C_gauss≤C_gc<6.60`, and give the limiting construction for the lower bound `>1.9451967`.
3. **Expose the complete proof of `lem:proper_subsets`.** The global `L¹` estimate is particularly important and cannot be inferred from Gaussian smoothing alone.
4. **Give explicit constructions for all sharpness statements.** Include exact mean/variance normalization and two-sided asymptotics for the local surgery and lattice families.
5. **Track constants in the Wasserstein remainder estimates.** In particular, show where `8√3·192^(1/12)`, `48`, and `2^(j-3)` enter, and specify the total-variation convention.
6. **Make the Kolmogorov smoothing recursion fully quantitative.** State the smoothing inequality, the selected smoothing scale, treatment of `κ=0`, and the dependence of constants on `(k,c0)`.
7. **Clarify the proof status of the Lean project.** Include a reproducible Lean/Mathlib version, build command/output, and actual `#print axioms` results. If formal verification is a stated contribution, formalize at least the main scalar-to-probability bridge lemmas rather than only their exponent algebra.
8. **Improve Tier 0 self-containment where practical.** Add a dependency map or references to the exact auxiliary results needed by each headline theorem, even if their statements remain hidden for the blind review.

## 7. Final verdict

The main ideas are promising and the exponent bookkeeping is internally consistent. The weight and primitive lemmas, Tonelli estimate, and Lean scalar inequalities look sound from the supplied statements/source. The principal mathematical risk lies in the unshown analytic bridges: rearrangement estimates, proper-subset smoothing, bilinear tiling, Gaussian contraction, sharpness constructions, and the recursive smoothing argument.

I therefore regard the paper as **not yet independently verifiable from these packs**. The strongest immediate corrections are the `k=2` variance-scope clarification and the `C_gauss`/`C_gc` distinction. Once those are resolved and the full proofs expose the listed estimates, a second referee pass can determine whether the headline theorems are proved as stated.
