<!-- referee-round: 2 -->
<!-- referee-pack-hash: f3315697155f7dbd -->
<!-- referee-strip-version: 2 -->
<!-- blind-model: grok-4.5 -->

# Blind Proof Reconstruction Notes — Round 2 (`grok-4.5`)

## Standing assumptions and notation (used throughout)
- Independent mean-zero summands with only finite second moments (no third-moment, no Feller/UAN).
- Truncated Rotar weight \(w\) and primitive \(W\) as defined; \(\kappa_1(U,V)=\int w|F_U-F_V|\).
- \(k\)-block partition (Assumption~\ref{ass:k_block}) with \(\Theta_b\ge c_0>0\), block sums \(U_b\), block functionals \(\kappa_b\), \(\tilde{\kappa}_{m,\mathrm{blk}}=\sum\kappa_b\le1\).
- One-sided increment regularity of each \(D_b=F_{U_b}-\Phi_{\Theta_b}\) (because \(F_{U_b}\) is non-decreasing).
- Gaussian-free remainder \(R_k=*_{b=1}^k(P_b-Q_b)\).
- Quantile couplings \((\tilde U_b,\tilde V_b)\) and rearrangements \(f_b=|\delta_b|^*\), \(B_{b,*}=(w(\tilde V_b))_*\) appear in the statements of the \(W_1\) theorem and the two-summand subadditivity claim.

---

### Assumption~\ref{ass:k_block} (\(k\)-Block Variance Partition)
- Strategy: Pure definitional standing assumption; no proof required. It simply guarantees that each block variance is bounded away from zero by a fixed positive constant \(c_0\le1/k\).
- Hidden assumptions: none beyond the global finite-second-moment setting.
- Stuck at: none.
- Confidence: high.
- Suspected false / too strong: no.

---

### Lemma~\ref{lem:W_lower_bound} (Weight Subadditivity and Sharp Primitive Lower Bound)
- Strategy:
  1. Subadditivity \(w(x+y)\le2(w(x)+w(y))\): reduce to the non-negative case via evenness of \(w\), then case-split on the regions \(\{|x|\le1\}\), \(\{|y|\le1\}\), \(\{|x+y|\le1\}\). The constant 2 is forced by the quadratic-to-linear transition.
  2. Primitive lower bound \(|W(u)-W(v)|\ge\frac14|u-v|\max(w(u),w(v))\): without loss of generality assume \(u\ge|v|\) (by oddness of \(W\) and evenness of \(w\)). Compute the elementary antiderivative of \(w\) explicitly on the three regimes (both inside the unit ball, one inside/one outside, both outside) and verify the algebraic inequality by clearing denominators / completing the square. Sharpness is checked by direct substitution of the claimed equality cases.
- Hidden assumptions: none (purely real-analytic).
- Stuck at: none; the case analysis is elementary but tedious.
- Confidence: high.
- Suspected false / too strong: no; the constants are claimed sharp and the equality cases are explicit.

---

### Lemma~\ref{lem:one_sided_lip} (One-Sided Lipschitz Interpolation)
- Strategy:
  1. Local peak bound: on an interval \(I\) of length \(\delta\), use the one-sided increment inequality \(D(x_2)-D(x_1)\ge-\int_{x_1}^{x_2}q\) together with the integral of \(|D|\) over a three-fold enlargement \(I_\pm\). A standard “height-versus-area” argument (if the supremum \(M_I\) is attained, either a long plateau of height \(\approx M_I\) exists or the function must climb/descend steeply, both of which cost area controlled by \(L_I\)) yields the stated quadratic/linear bound.
  2. Global \(L^\infty\): cover \(\mathbb{R}\) by intervals of optimally chosen length \(\delta\sim\kappa^{1/4}L^{-3/4}\) (or an analogous balancing) and sum the local estimates; the weight \(w\) converts the \(L^1(w|D|)\) control into an \(L^1(|D|)\) control on compact sets and a tail control.
  3. \(W_1\) bound: write \(W_1=\int|D|\). Split into a region where \(|D|\) is large (controlled by \(\|D\|_\infty\)) and a region where it is small (controlled by \(\kappa_1\) via the weight). Optimise the splitting threshold; when \(\kappa\le1\) and \(\Theta\le1\) the pure square-root bound follows by the already-established \(\|D\|_\infty\lesssim(L^3\kappa)^{1/4}\).
- Hidden assumptions: one-sided regularity of \(D\) (already recorded in the setup); \(\Theta\in(0,1]\) for the global constants as written.
- Stuck at: the precise covering argument that upgrades the local peak bound to a global \(\|D\|_\infty\) estimate; the constant 192 must come from a concrete optimisation that is not visible from the statement alone.
- Confidence: medium-high (the strategy is standard for one-sided moduli of continuity, but the numerical constant is opaque).
- Suspected false / too strong: the pure \(\kappa^{1/2}\) form of \(W_1\) requires the extra hypothesis \(\kappa\le1\); without it the max of the two regimes is needed. This is correctly flagged in the statement.

---

### Lemma~\ref{lem:proper_subsets} (Proper-Subset Terms in the Bergström Expansion)
- Strategy: The Bergström telescoping identity expands the difference of the full convolution from the Gaussian convolution into a sum over non-empty subsets \(A\subset\{1,\dots,k\}\) of the signed measures \(R_A*\gamma_{A^c}\). For every proper subset the complementary Gaussian factor \(\gamma_{A^c}\) has a strictly positive variance (by the \(c_0\)-lower bound on each \(\Theta_b\)) and therefore a bounded continuous density. Convolution against a bounded density converts the \(L^1\) (or Kolmogorov) norm of \(R_A\) into a multiple of \(\sum_{b\in A}\kappa_b\le\tilde\kappa_{m,\mathrm{blk}}\) by the single-block estimate of Lemma~\ref{lem:one_sided_lip} (or a cruder crude bound \(\|F_{P_b-Q_b}\|_1\le2\)). The constant \(C_{\mathrm{prop}}\) absorbs the maximal density height \((2\pi c_0)^{-1/2}\) and the number of subsets.
- Hidden assumptions: the variance lower bound \(c_0>0\) on every block (so that every proper complement still has positive Gaussian variance); independence of the blocks.
- Stuck at: none conceptually; the constant is “explicitly computable” but its concrete value is not needed for the later theorems.
- Confidence: high.
- Suspected false / too strong: no.

---

### Lemma~\ref{lem:gauss_contraction} (Scale-Invariant Gaussian Contraction)
- Strategy: Write \(D_1*q_{\theta_2}\) as the expectation of \(D_1(x-\sqrt{\theta_2}Z)\). Split the integral \(\int w(x)|(D_1*q_{\theta_2})(x)|\,dx\) into a local region \(|x|\le2\) (where \(w(x)\asymp x^2\) and the second derivative of the Gaussian density is integrable) and a far-tail region (where \(w(x)\asymp|x|\) and one uses the elementary bound \(|D_1|\le1\) together with Gaussian tail decay). The local piece produces the constant \(C_1=\frac12\int u^2\sup_{|s|\le1}|\phi''(u-s)|\,du\); the tail produces the factor \(5+2\sqrt{2/\pi}\). The resulting constant is independent of \(\theta_1,\theta_2\) (scale-invariance) because both the weight and the Gaussian convolution scale homogeneously under the constraint \(\theta_1+\theta_2\le1\).
- Hidden assumptions: mean-zero and exact variance matching for \(Y_1\); \(\theta_1+\theta_2\le1\).
- Stuck at: the concrete numerical evaluation of \(C_1\approx3.1524\) requires a short numerical integral that is not visible from the statement.
- Confidence: high (the splitting argument is standard).
- Suspected false / too strong: the upper bound \(<6.60\) is safe; the claim that the constant is universal is plausible.

---

### Theorem~\ref{thm:W1_kblock_phase} (Sharp-Exponent \(W_1\) \(k\)-Block Phase Transition)
- Strategy (upper bound):
  1. Represent the distribution function of the signed remainder by the \(k\)-fold finite difference of the joint quantile coupling: \(F_{R_k}(x)=\mathbb{E}[\Delta_k A(x)]\), where \(\Delta_k\) is the usual forward difference in the \(k\) independent displacement variables \(\delta_b=\tilde U_b-\tilde V_b\).
  2. Integrate \(|F_{R_k}|\) against Lebesgue measure. Apply the sharp primitive inequality of Lemma~\ref{lem:W_lower_bound} to convert each factor \(|\delta_b|\) into a multiple of \(W(\tilde U_b)-W(\tilde V_b)\) weighted by \(1/\max(w(\tilde U_b),w(\tilde V_b))\).
  3. After the change of variables the expectation factors into a product of rearrangements. Invoke a reverse Hardy–Littlewood inequality (rearrangement of the product of decreasing rearrangements of \(|\delta_b|\) against the increasing rearrangements of the weight factors) to obtain a multilinear bound in the individual \(\kappa_b=\int w|D_b|\).
  4. For \(k=2\) the resulting exponents are \(3/8\) on each \(\kappa_b\) (hence total degree \(3/4\)); for \(k=3\) one obtains a pure product of cube-roots (total degree 1). For \(k\ge4\) iterate the \(k=3\) bound by treating three blocks as a single super-block and using the crude estimate \(\|F_{R}\|_{L^1}\le2\|F_{R'}\|_{L^1}\) when an extra signed measure of total variation at most 2 is convolved.
  5. The proper-subset terms of the Bergström expansion are already linear in \(\tilde\kappa_{m,\mathrm{blk}}\) by Lemma~\ref{lem:proper_subsets}, so they do not affect the leading exponent.
- Strategy (lower bound):
  - Local surgery \(Y_r\): the single-block distance \(\kappa_1(Y_r,Z)=\Theta(r^4)\) while the \(k\)-fold convolution of the signed measures produces a remainder of size \(\Theta(r^{k+1})\) in \(W_1\) (by direct computation of the density difference near zero). This forces the exponent \(\le(k+1)/4\).
  - Rademacher arrays: each block of length \(\ell\) has \(\kappa_b=\Theta(\ell^{-1/2})\) while the total sum is still at distance \(\Theta(m^{-1/2})\) from Gaussian, forcing the exponent \(\le1\).
- Hidden assumptions: existence of a regular quantile coupling for each block; applicability of the reverse Hardy–Littlewood inequality to the particular weight functions arising from \(w\circ\tilde V_b\); the numerical prefactors 8√3·(192)^{1/12} and 48 come from concrete optimisations of the constants in Lemma~\ref{lem:one_sided_lip} and the rearrangement inequality.
- Stuck at: the precise form of the reverse Hardy–Littlewood inequality used (the classical statement needs a carefully chosen measure space and the functions must be rearranged with respect to the same measure); verification that the constant 48 is admissible for the \(k=3\) product.
- Confidence: medium (the finite-difference + rearrangement strategy is the only plausible route that can produce the sharp exponents without logarithms, but several technical steps are non-obvious).
- Suspected false / too strong: the claim of zero logarithmic factors is strong but consistent with a pure rearrangement argument. The early linear saturation already at \(k=3\) is surprising but matched by the lower bound construction, so it is plausible.

---

### Remark~\ref{rem:fourier_w1_barrier}
- Strategy: Purely illustrative calculation. Insert the crude Fourier bound \(|\widehat{P_b-Q_b}(t)|\le\min(2,(\frac12|t|^3+2t^2)\kappa_b)\) into the Plancherel identity for the smoothed remainder \(F_{R_k}*\gamma_h\), integrate, and optimise the smoothing bandwidth \(h\). The resulting exponent \(2k/(6k+1)<1/3\) is strictly worse than the real-space exponents of Theorem~\ref{thm:W1_kblock_phase}.
- Hidden assumptions: none.
- Stuck at: none.
- Confidence: high.
- Suspected false / too strong: no; it correctly explains why a pure Fourier approach cannot reach the claimed rates.

---

### Proposition~\ref{prop:mattner_baseline}
- Strategy: Apply Mattner’s real-space convolution inequality (degree-1 homogeneous bound on Kolmogorov distance in terms of the two \(W_1\) distances) iteratively to the \(k\) blocks, then insert the single-block estimate \(W_1(P_b,Q_b)\lesssim L_b^{1/2}\kappa_b^{1/2}\) of Lemma~\ref{lem:one_sided_lip}. The resulting total degree is \(1/2\). (Alternatively, the same rate follows from the bilinear Theorem~\ref{thm:k2_bilinear_key} plus the linear proper-subset control of Lemma~\ref{lem:proper_subsets}.)
- Hidden assumptions: validity of Mattner’s theorem under the sole hypothesis of finite second moments (no stochastic ordering required for the arithmetic-mean version).
- Stuck at: none (external black-box).
- Confidence: high.
- Suspected false / too strong: no; it is presented only as a baseline.

---

### Proposition~\ref{prop:kolmogorov_lower} (Kolmogorov \(k\)-Block Lower-Bound Ceiling)
- Strategy:
  - Local surgery: the density of a single \(Y_r\) differs from the Gaussian by an amount \(\Theta(r)\) on an interval of length \(\Theta(r)\); the \(k\)-fold convolution of the signed measures therefore produces a Kolmogorov distance of order \(r^k=\Theta(\kappa^{k/4})\).
  - Rademacher arrays: classical local CLT / Berry–Esseen lower bounds give \(\Delta=\Theta(m^{-1/2})\) while each equal-sized block of length \(\ell=m/k\) satisfies \(\kappa_b=\Theta(\ell^{-1/2})\), hence \(\tilde\kappa_{m,\mathrm{blk}}=\Theta(m^{-1/2})\).
- Hidden assumptions: the local surgery construction of the companion paper (existence of \(Y_r\) with \(\kappa_1(Y_r,Z)=\Theta(r^4)\) and the claimed density oscillation).
- Stuck at: none conceptually.
- Confidence: high.
- Suspected false / too strong: no; the ceiling \(\min(k/4,1)\) is consistent with the upper bounds proved later.

---

### Theorem~\ref{thm:k2_bilinear_key} (Zero-Log Bilinear \(k=2\) Remainder Bound)
- Strategy:
  1. Represent \(F_{R_2}(x)=\mathbb{E}[D_1(x-\tilde V_2)-D_1(x-\tilde U_2)]\) (or the symmetric form).
  2. Exploit the one-sided regularity of \(D_1\) to obtain a uniform Lipschitz control on short scales.
  3. Tile the real line into intervals of length \(\delta\) chosen of order \(\sqrt{\kappa_1/L_1}\) (or an analogous balancing involving both \(\kappa_1\) and \(\kappa_2\)). On each tile the oscillation of \(D_1\) is controlled by the local peak bound of Lemma~\ref{lem:one_sided_lip}; the probability that the second displacement \(\delta_2\) jumps across many tiles is controlled by \(\kappa_2\).
  4. Summing the geometric series of tile contributions produces a pure geometric mean \((\kappa_1\kappa_2)^{1/4}\) with a constant depending only on the maximal density heights (hence only on \(c_0\)).
- Hidden assumptions: one-sided regularity; the variance lower bounds that keep the Gaussian densities bounded.
- Stuck at: the precise choice of tiling scale that cancels all logarithmic factors; the constant \(C_{\mathrm{bil}}(c_0)\) is “explicitly computable” but its derivation is non-trivial.
- Confidence: medium.
- Suspected false / too strong: the geometric-mean form is optimal (the counter-example with one local-surgery block and one Rademacher block is given in the text and appears correct). The claim of a zero-log unconditional bound (no stochastic ordering) is strong relative to Mattner’s ordered bilinear lemma, but the one-sided regularity supplies the missing ingredient.

---

### Theorem~\ref{thm:k4_kolmogorov} (\(k=4\) Kolmogorov Bound Beyond Exponent \(1/2\))
- Strategy:
  1. Split the four blocks into a group of three and a single remaining block (or two groups of two).
  2. Apply the linear \(W_1\) bound of Theorem~\ref{thm:W1_kblock_phase} at \(k=3\) to the triple, obtaining an \(L^1\) control of order \(\tilde\kappa^{1}\) on the triple remainder.
  3. Convolve the triple remainder against the fourth signed measure and smooth the result by a Gaussian of bandwidth \(h\). The smoothing error is \(O(h)\); the smoothed Kolmogorov distance is controlled by the \(L^1\) norm of the triple remainder times a density factor plus a term involving the fourth \(\kappa_4\).
  4. Balance \(h\sim\tilde\kappa^{5/8}\) against the various contributions; the resulting total exponent is \(5/8\).
- Hidden assumptions: the \(W_1\) bound already proved for three blocks; the ability to absorb the proper-subset terms.
- Stuck at: the concrete Stieltjes-integration-by-parts / smoothing estimate that converts an \(L^1\) bound on a signed measure into a Kolmogorov bound after Gaussian convolution.
- Confidence: medium.
- Suspected false / too strong: the exponent \(5/8>1/2\) is the first improvement beyond the Mattner baseline; it is consistent with the lower-bound ceiling \(1\) and with the fact that a pure \(W_1\)-chaining argument cannot exceed \(1/2\) (Proposition~\ref{prop:lattice_nogo}).

---

### Proposition~\ref{prop:lattice_nogo} (Lattice No-Go for Pure \(W_1\)-Chaining)
- Strategy: Construct \(k\) independent lattice distributions supported on a common grid \(h\mathbb{Z}\) whose individual \(W_1\) distances to their Gaussian counterparts are of order \(h\), yet the \(k\)-fold signed convolution still has an atom (or a jump of size \(\Theta(h)\)) because all mass remains on the same lattice. Consequently any inequality that bounds \(\|F_{R_k}\|_\infty\) by a sum of pure powers \(W_1(P_b,Q_b)^\gamma\) with \(\gamma>1\) fails for small \(h\).
- Hidden assumptions: existence of mean-zero lattice laws with prescribed variance and \(W_1\sim h\).
- Stuck at: none.
- Confidence: high.
- Suspected false / too strong: no; it cleanly separates the limitations of pure transport-distance chaining from the real-space methods that use the one-sided regularity of the distribution functions.

---

### Theorem~\ref{thm:subadditivity} (Subadditivity, Multi-Summand Block Lift, and Explicit Lower Bound)
- Strategy (i) – two-summand subadditivity:
  Write \(\kappa_1(Y_1+Y_2,G_{\theta_1+\theta_2})\) via the triangle inequality after inserting the intermediate Gaussian convolution \(G_{\theta_1}*G_{\theta_2}\). One term is controlled by the Gaussian contraction Lemma~\ref{lem:gauss_contraction}; the other term is controlled by a direct estimate that uses the weight subadditivity of Lemma~\ref{lem:W_lower_bound} and the crude bound \(\kappa_1\le\theta\). The constant \(C_{\mathrm{gc}}+16\) follows.
- Strategy (ii) – Lyapunov-dominated subadditivity:
  Truncate each summand at a level comparable to its standard deviation, apply Bikelis’ non-uniform Berry–Esseen bound to the truncated array, and control the truncation error by the Lyapunov ratios \(\theta_j^{3/2}\). The resulting integral of \(|x||F-\Phi|\) is linear in \(\tilde\kappa_m+\sum\theta_j^{3/2}\).
- Strategy (iii) – three-regime block lift:
  (a) Bounded block cardinality: iterate the two-summand inequality a bounded number of times.
  (b) Lyapunov-dominated blocks: apply the Lyapunov estimate inside each block.
  (c) Hybrid: treat the negligible part by (a) and the non-negligible part by (b).
- Strategy (iv) – lower bound on any universal constant:
  Take \(Y_2\) exactly Gaussian and let \(Y_1\) be a tiny skewed Bernoulli. The ratio \(\kappa_1(Y_1+Y_2,G)/\kappa_1(Y_1,G_{\theta_1})\) tends to the Gaussian contraction constant \(C_{\mathrm{gauss}}\) which is bounded from below by the explicit integral \(1+2\int_0^\infty w(x)x\phi(x)\,dx>1.945\). The same construction shows that \(\zeta_{2,3}\) contracts with constant 1.
- Hidden assumptions: independence; the existence of the Bikelis non-uniform bound; the ability to realise the skewed-Bernoulli limit inside \(L^2\).
- Stuck at: the concrete numerical value of the two-summand constant (the “16” is somewhat arbitrary and could perhaps be improved); the openness of a fully universal (no regime restriction) lift from \(\tilde\kappa_m\) to \(\tilde\kappa_{m,\mathrm{blk}}\).
- Confidence: medium-high for (i),(ii),(iv); medium for the three concrete regimes of (iii).
- Suspected false / too strong: the claim that a completely unrestricted universal constant \(C_0\) may fail to exist is left open, which is honest. The explicit lower bound \(>1.9451967\) is sharp for the Gaussian-contraction part and appears correctly computed.

---

## Global remarks on the manuscript (blind perspective)
- The real-space finite-difference + reverse-rearrangement route is the only strategy visible from the statements that can simultaneously produce the sharp \(W_1\) exponents, the absence of logarithms, and the early linear saturation at \(k=3\).
- All Kolmogorov improvements beyond the \(1/2\) baseline rely on feeding a strong \(W_1\) bound back into a smoothing argument; a pure Fourier or pure \(W_1\)-chaining approach is provably insufficient (Remarks and Proposition~\ref{prop:lattice_nogo}).
- The most delicate analytic ingredients that cannot be verified from the stripped text alone are:
  - the precise reverse Hardy–Littlewood inequality adapted to the weight \(w\);
  - the optimal tiling argument that removes logarithms in the bilinear \(k=2\) bound;
  - the numerical constants 48 and \(C_{\mathrm{bil}}(c_0)\).
- No statement appears blatantly false; several claims are strong (zero-log, early saturation, unconditional bilinear geometric mean) but are accompanied by matching lower-bound constructions that make them plausible.
- The gap between the block-level functional \(\tilde\kappa_{m,\mathrm{blk}}\) and the summand-level functional \(\tilde\kappa_m\) is correctly isolated and only partially closed; the paper does not claim a universal lift.

---

End of Round-2 Tier-1 blind reconstruction notes.
