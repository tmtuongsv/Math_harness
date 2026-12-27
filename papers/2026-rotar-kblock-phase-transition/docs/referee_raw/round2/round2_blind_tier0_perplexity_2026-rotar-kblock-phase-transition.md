<!-- referee-round: 2 -->
<!-- referee-pack-hash: f3315697155f7dbd -->
<!-- referee-strip-version: 2 -->
<!-- blind-model: Perplexity -->

# Blind Proof Reconstruction Notes — Round 2 (`Perplexity`)

Paper: `2026-rotar-kblock-phase-transition`, Tier 0 (definitions + headline theorems).
Notation: w(x)=x^2 1{|x|<=1}+|x|1{|x|>1}, W=primitive of w, D_b=F_{U_b}-Phi_{Theta_b}, kappa_b=kappa_1(U_b,gamma_b), kt=tilde-kappa_{m,blk}.
Side remarks: (a) The Tier-0 text cites Lemma `lem:gauss_contraction`, which is not in Tier 0 (dangling reference). (b) `I_l` is used both for the k variance blocks (Assumption `ass:k_block`) and for tiles in the notation entry for `thm:k2_bilinear_key` (`J_l = I_(l-1) u I_l u I_(l+1)`). This clashes and should be renamed.

## Standing facts used throughout
- Telescoping (Bergstrom): prod P_b - prod Q_b = sum over nonempty A of R_A * gamma_(A^c). Proper subsets give terms with Gaussian factors. A = full set gives R_k.
- D_b has int D_b = 0 (mean 0) and int x D_b = 0 (variance match). Taylor-subtracting q to order 1 gives |int D_b(y) q(x-y) dy| in L^inf and L^1 of order kappa_b, since the Taylor remainder is <~ min(y^2,|y|) <~ w(y). This is Lemma `proper_subsets`, which is not part of Tier 0 but is needed.
- One-sided regularity: D_b(x2)-D_b(x1) >= -int q_b, because F_(U_b) is monotone.
- Scaling check: for small scale lambda, w ~ x^2, kappa ~ lambda^3, L ~ lambda^-1, W1 ~ lambda. All displayed prefactors in `thm:W1_kblock_phase` are scale-consistent:
  - k=2: L^(5/4) (kappa1 kappa2)^(3/8) ~ lambda^1.
  - k=3: prod (L^2 kappa)^(1/3) ~ lambda^1.

---

- **Assumption `ass:k_block`:**
  - Strategy: none needed (definition).
  - Hidden assumptions: sum Theta_b = 1 forces c_0 <= 1/k. This is consistent with the stated range. k <= m is needed. Blocks are fixed deterministically, not chosen after seeing the data.
  - Stuck at: none.
  - Confidence: high.
  - Suspected false / too strong: no. The constants depend on c_0 only through L_b <= (2 pi c_0)^(-1/2).

- **Theorem `thm:W1_kblock_phase` (i), upper bounds:**
  - Strategy:
    1. Write W1(S/B,Z) = ||F_S - Phi||_L1 and apply Bergstrom. The proper-subset terms are <= C_prop kt in L^1. This is linear and so dominated by kt^min((k+1)/4,1).
    2. R_k term: F_(R_k)(x)=E[Delta_k A(x)] (k-th finite difference of A(x)=1{x >= sum of independent quantile-coupled variables} in the b-th coordinates). Convert to integrals of products of delta_b=U~_b-V~_b against w-weighted density. Use |W(u)-W(v)| >= (1/4)|u-v| max(w(u),w(v)) to turn the L^1 norm into int prod |delta_b| times a w-weight.
    3. Reverse Hardy–Littlewood (decreasing f_b=|delta_b|^*, increasing B_(b,*)=(w(V~_b))_*). Hoelder with exponents 1/k-type, together with int f_b-type quantities <~ kappa_b (from kappa_b = int w|D_b| = E-type integral of W(U~)-W(V~) up to the 1/4 constant).
    4. k=3 and Hoelder with three factors (4L^2 kappa)^(1/3). k=2 uses an interpolation giving (kappa1 kappa2)^(3/8).
    5. k>=4: ||F_(R_k)||_L1 <= TV(P_k-Q_k) ||F_(R_(k-1))||_L1 <= 2||F_(R_(k-1))||_L1, which gives the 2^(k-3).
    6. Geometric mean <= arithmetic mean <= kt gives the exponent.
  - Hidden assumptions:
    - H1: the identity F_(R_k)=E[Delta_k A] needs a common probability space for independent couplings (U~_b,V~_b) built from quantile functions on (0,1)^k, so the couplings are independent across b but comonotone within each b.
    - H2: the sharp lower bound on W is used to compare E|W(U~)-W(V~)| with kappa_b. This needs the identity kappa_b = E[W(U~_b)... ] (a w-weighted Vallender formula: int w|F-G| = E|W(U~)-W(V~)| under the quantile coupling, because W is increasing).
    - H3: step 3 needs a reverse-HL inequality, int prod f_b * prod B_(b,*) <= ... in the "wrong" direction. This is the technical heart. Nonnegativity and monotone rearrangements are essential. I could not reconstruct the exact Hoelder exponents blind.
    - H4: Theta_b <= 1 (so L_b >= (2 pi)^(-1/2)) and kappa_b <= Theta_b <= 1. The max(.,1) in the prefactors absorbs L small.
    - H5: for k=2, the stated product over b of (max(2L_b,1) L_b^(1/4))^(1/2) is consistent by scaling but looks ad hoc. The asymmetry versus k=3 (max(4L^2,1)) suggests two different proof routes.
    - H6: the proper-subset L^1 bound (Taylor with vanishing 0th and 1st moments) must use the full weight w, not W1. Plain W1 gives only kappa^(1/2).
  - Stuck at: the exact reverse-HL step (3) and the constants 8*sqrt(3)*192^(1/12) and 48.
  - Confidence: medium (structure and exponents are consistent), low for the constants.
  - Suspected false / too strong: no for the exponents. The consistency checks I did all pass:
    - scaling;
    - the 2^(k-3) iteration via TV <= 2;
    - k=1 reduces to W1 <~ L^(1/2) kappa^(1/2) (Lemma `one_sided_lip`).
    - Caveat: "explicitly computable" constants cannot be verified blind.

- **Theorem `thm:W1_kblock_phase` (ii), lower bounds:**
  - Strategy:
    1. Y_r: P-Q = mu is supported on |x|<=2r, with mass ~ r and vanishing moments of order 0..3 (symmetric and variance matched). kappa_1(Y_r,Z)=Theta(r^4), W1(Y_r,Z)=Theta(r^2).
    2. For m=k copies, S_k/sqrt(k) differs from Z by sum over A of R_A*gamma_(A^c).
    3. Leading term: |A|=k, F_(R_k) = mu^(*k) has CDF amplitude ~ r^k on width ~ r, so L^1 ~ r^(k+1). Terms with a Gaussian factor are smaller (~ r^5 for |A|=1, after smoothing).
    4. kt = k kappa_1(Y_r/sqrt(k), G_(1/k)) = Theta(r^4), hence r^(k+1) = kt^((k+1)/4).
    5. Rademacher blocks: lattice sawtooth gives W1 ~ m^(-1/2) and kt ~ m^(-1/2), so gamma <= 1.
  - Hidden assumptions:
    - H1: the leading term must not cancel against the |A|<k terms. For k=1,2,3 the orders are r^(k+1) vs <= r^5 for k=2,3, which is fine, but k=1 has no competitor.
    - H2: Theta() needs a two-sided estimate of mu^(*k). The lower bound requires explicitly showing F_(mu^(*k)) is nonzero on a set of measure ~ r (it contains atoms at multiples of sigma_r).
    - H3: scaling Y_r/sqrt(k) keeps kappa_1 comparable to r^4 because w is x^2 on the relevant region (a constant factor 1/k^(3/2)).
    - H4: the Rademacher claim needs W1(S_m/sqrt(m),Z) >= c m^(-1/2). This is true (sawtooth of amplitude ~h phi(x) integrates to ~h), but should be proved, not cited. It also needs kappa_b=O(m^(-1/2)) for the blocks.
    - H5: the statement "for each fixed k and c_0=1/k" is used because i.i.d. examples force Theta_b=1/k.
  - Stuck at: none; I reconstructed the orders.
  - Confidence: medium-high.
  - Suspected false / too strong: no. Note that "gamma <= 1 for every k" is only informative for k>=3 (for k=1,2 the Y_r examples already give gamma<=1/2, 3/4).

- **Theorem `thm:k2_bilinear_key`:**
  - Strategy:
    1. F_(R_2) = D_1 * (P_2-Q_2) = int D_1(x-y) d(P_2-Q_2)(y). WLOG kappa_1 <= kappa_2.
    2. Local peak bound: on a tile of length delta, sup|D_1| <= sqrt(4 L_(1,l) A_l) + 2A_l/delta (Lemma `one_sided_lip`), where A_l = int over the enlarged tile.
    3. Uniform tiling by delta. Sum over tiles. The tile error gives a term ~ L_2 delta, the local peak term gives pi sqrt(L_1 kappa_1)/delta. Balance gives the 6 pi L_2 sqrt(L_1) sqrt(kappa_1) term.
    4. sqrt(kappa_1) <= (kappa_1 kappa_2)^(1/4) using kappa_1 <= kappa_2.
  - Hidden assumptions:
    - H1: the final bound as written is ~ sqrt(kappa_1) after this chain, i.e. the exponent 1/2 in the smaller kappa. For this to equal (kappa1 kappa2)^(1/4) it needs kappa_1 <= kappa_2, and the conversion loses information when kappa_2 >> kappa_1. This matches the paper's remark that the geometric mean is sharp, but it also means the method itself yields only kappa_min^(1/2) up to a constant. I could not reconstruct how the dependence on kappa_2 (via the amplitude of P_2-Q_2) enters except through TV(P_2-Q_2) <= 2.
    - H2: the one-sided regularity of D_1 is essential. Without monotonicity of F_(U_1) the bound would fail (it is false for general signed measures).
    - H3: the sup of |D| over a tile may not be attained (jumps), so one uses left/right limits.
    - H4: the claim needs C_bil(c_0) to absorb both L_1, L_2 <= (2 pi c_0)^(-1/2) and the case kappa_2 > kappa_1 by symmetry (swap blocks).
  - Stuck at: the precise tile-count argument for "zero-log" (avoiding log from summing over dyadic scales).
  - Confidence: medium.
  - Suspected false / too strong: no. Sharpness: Y_r, Y_r gives ||F_R2||_inf ~ r^2 = (r^8)^(1/4). The Y_r/Rademacher example gives r = kappa_1^(1/4) and matches. A subtle point: since the proof gives kappa_min^(1/2) times constants and the claimed final bound is (kappa1 kappa2)^(1/4) >= kappa_min^(1/2), the theorem is in fact weaker than what the sketched route yields when kappa_2 << 1. The Y_r/Rademacher example (kappa_1 ~ r^4, kappa_2 ~ 1, ||F|| ~ r = kappa_1^(1/4)) shows that sqrt(kappa_min) is false in that regime, so the tiling argument must use the amplitude of P_2-Q_2, not just kappa_1<=kappa_2. This is the one place where my reconstruction does not close. I flag it for the author.

- **Theorem `thm:k4_kolmogorov`:**
  - Strategy:
    1. F_S-Phi = sum_(A proper) (...) + F_(R_4). The proper-subset sup norms are <= C kt.
    2. Smoothing: ||F_(R_4)||_inf <= ||F_(R_4)*gamma_h||_inf + C h. This uses one-sided regularity of F_(R_4) = F_S - Phi - (proper terms): F_S is monotone, and the other terms have bounded densities (<= 2^|A| L).
    3. F_(R_4)*g_h = F_(R_3) * D_4 * g_h', so ||.||_inf <= ||F_(R_3)||_L1 ||D_4||_inf ||g_h'||_L1 <~ kt * kt^(1/4) / h (using ||D||_inf <= (192 L^3)^(1/4) kappa^(1/4) and GM<=AM).
    4. Balance kt^(5/4)/h + h gives h=kt^(5/8), rate kt^(5/8).
  - Hidden assumptions:
    - H1: the regularity constant in step 2 must be independent of kt (it is: densities bounded by TV x L).
    - H2: choice of which three blocks go into F_(R_3) and which block gives D_4 must be uniform; use the block with the largest (or any) kappa. Since the bound for ||F_(R_3)||_L1 is a geometric mean of three kappas, it is <= kt.
    - H3: h <= 1 (kt small) so that Gaussian smoothing is harmless; for kt >= some constant the trivial bound Delta <= 1 <= C kt^(5/8) applies.
    - H4: the k=3 W1 theorem is used as a black box, so any error in its R_3 prefactor propagates.
  - Stuck at: none.
  - Confidence: medium-high.
  - Suspected false / too strong: no. The same method at k=3 gives kt/h + h, so only exponent 1/2. That agrees with the paper's table (k=3 open, [1/2,3/4]).

- **Theorem `thm:subadditivity` (i):**
  - Strategy: F_(Y1+Y2) - Phi_(theta1+theta2) = D_1*P_2 + D_2*q_(theta1). The second term is bounded by C_gc kappa_2 by Lemma `gauss_contraction` (scale-invariant). For the first term write P_2 = (P_2-Q_2)+Q_2. D_1*q_(theta2) gives C_gc kappa_1. The remaining cross term D_1*(P_2-Q_2) is bounded by the constant 16 times (kappa_1+kappa_2).
  - Hidden assumptions:
    - H1: the cross term D_1*(P_2-Q_2) cannot be bounded by naive Fubini. The weight inequality w(x+y)<=2(w(x)+w(y)) gives int w|D_1*P_2| <= 2kappa_1 + 2E[w(Y_2)] ||D_1||_L1, and ||D_1||_L1 = W1(Y_1,G_1) is NOT controlled by kappa_1 linearly (only by L^(1/2) kappa_1^(1/2), and L blows up as theta_1 -> 0). One needs the cancellation from both D_1 and P_2-Q_2 having vanishing 0th and 1st moments, or a bound like W1(Y_1,G_1) <= 2 sqrt(theta_1) combined with E w(Y_2)... I could not see how 16 arises.
    - H2: the case theta_1 -> 0 with no lower bound is exactly where the naive argument fails; this is the novelty claimed ("no theta_min").
    - H3: the claim C_sub,2 = C_gc + 16 < 22.60 requires 16 + 6.596 <= 22.60, true.
  - Stuck at: the cross term and the origin of 16.
  - Confidence: low.
  - Suspected false / too strong: possibly under-justified; this is the statement I trust least. A tiny-variance counter-test to try: Y_1 with theta_1 -> 0 and Y_2 a Gaussian mixture or Y_r with kappa_2 tiny, to check that the cross term is O(kappa_1+kappa_2).

- **Theorem `thm:subadditivity` (ii):**
  - Strategy: first inequality is w <= |x|. For the second, truncate Y_j at level 1 (or x-dependent level), recentre and renormalise (s-bar, Z~_j), apply Bikelis's non-uniform Berry–Esseen to the truncated sum, and account for the truncation.
  - Hidden assumptions:
    - H1: the tail |x| > 1 part needs x-dependent truncation, since int |x| P(max|Y_j|>1) dx diverges if a fixed truncation is used. One must use weights and E[Y_j^2; |Y_j|>1] <~ kappa_1(Y_j,G_j) (true because w=|x| on |x|>1).
    - H2: E|Y_j|^3 1{|Y_j|<=1} <~ kappa_1(Y_j,G_j) + theta_j^(3/2) (from int x^2 |F-Phi| >= (E|Y|^3 - E|G|^3)/3). This gives the Lyapunov term sum theta^(3/2).
    - H3: recentring: |E Y-bar_j| <= E[|Y_j|;|Y_j|>1] <~ kappa; s-bar^2 = 1 - O(kappa~).
    - H4: when kappa~ is not small, the bound is trivial since the left side is <= 1 (by (eq:tonelli_bound), E S^2/2 + 1/2).
  - Stuck at: uniform control of the non-truncated tail, E[S^2; |S|>R].
  - Confidence: medium.
  - Suspected false / too strong: no. Sanity checks: Gaussian summands (LHS 0, RHS >= 0) and i.i.d. Rademacher (both sides ~ m^(-1/2)) are consistent.

- **Theorem `thm:subadditivity` (iii), block lift:**
  - Strategy: kappa_b = kappa_1(U_b,gamma_b) <= C(kappa-sum over j in I_b) by (a) iterating (i) at most M-1 times (constant C_sub,2^(M-1)); (b) applying (ii) with the Lyapunov-domination hypothesis and Theta_b >= c_0 (rescale the block); (c) splitting the block into N_b and F_b, using (a) on N_b and (b) on F_b, then (i) once more.
  - Hidden assumptions:
    - H1: (i) requires the sums of variances to be at most 1, which holds. Iterating (i) needs the Gaussian of the partial sum to have the right variance at each step: yes.
    - H2: (b) needs (ii) applied to the block normalised by sqrt(Theta_b), which changes kappa_1 because w is not homogeneous. The constant must account for scaling (Theta_b in [c_0,1]).
    - H3: in (a) the factor is C(M)=C_sub,2^(M-1), exponential in M, which is fine as stated.
    - H4: in (c) the mixed term between N_b and F_b needs (i) with the F_b Gaussian of variance Theta_(F_b) >= c_0'.
  - Stuck at: precise rescaling in (b).
  - Confidence: medium.
  - Suspected false / too strong: no. Regime (a) follows directly from (i). The title "uniformly in m" is correct only because C_lift does not depend on m (it depends on M).

- **Theorem `thm:subadditivity` (iv), lower bound and zeta_(2,3):**
  - Strategy:
    1. Take Y_1 = sqrt(eps) SkewBern(q), Y_2 ~ N(0,1-eps). kappa~_2 = kappa_1(Y_1,G_eps) (the Gaussian summand contributes 0).
    2. Let q -> 0. The SkewBern atom of mass q at height ~ sqrt(eps/q) leaves a large-scale discrepancy D_1 ~ -1{0<x<sqrt(eps/q)} * (q-type term). Its limit is a "mass-at-infinity" signed measure with the same first two moments. Compute int w|D_1*q_(1-eps)| / kappa_1 in the limit.
    3. Evaluate as eps -> 0 to get 1 + 2 int_0^inf w(x) x phi(x) dx.
    4. The closed form 2phi(0)-2phi(1)+Phibar(1): int_0^1 x^3 phi + int_1^inf x^2 phi.
    5. zeta_(2,3) subadditivity is the standard ideal-metric argument: the class {g: ||g''||,||g'''||<=1} is closed under the shifts, and the telescoping sum uses independence plus replacing summands by Gaussians one at a time. The bound <= 2 kappa~_m follows from zeta_(2,3)(Y_j,G_j) <= 2 kappa_1(Y_j,G_j).
  - Hidden assumptions:
    - H1: C_0 >= C_gauss at m=2 requires that kappa_1(S/B,Z) for the m=2 array equal the numerator int w|D_1*q_(theta2)|, which holds when Y_2 is exactly Gaussian.
    - H2: "approached in the limit" means the sup is over a non-attained family. The strict inequality > 1.9451967 needs the numeric value of 1+2(2phi(0)-2phi(1)+Phibar(1)) to exceed this by margin. Numerical check below.
    - H3: the claim zeta_(2,3) <= 2 kappa_1 needs g in C^3 with ||g''||,||g'''||<=1: E[g(U)-g(V)] = int g'' ... (integration by parts needs finite second moments; boundary terms vanish because g'' is bounded and the first two moments match).
    - H4: for zeta_(2,3), "exact constant-1 subadditivity" needs the sup to be taken over a class closed under translation and with the same bounds (true), but the integration by parts of E[g(U+Y)] needs E U^2 < infinity only.
    - H5: wording: "C_0 >= C_gauss" is used for any m-independent constant; if no such constant exists the statement is vacuous (the paper says so).
  - Stuck at: the limiting computation in step 2 (done blind only up to the closed form).
  - Confidence: medium.
  - Suspected false / too strong: no for the numeric bound (see below). The statement "1.9451967 < C_gauss < 6.60" is consistent with C_gc <= 6.596 from Lemma `gauss_contraction`.

## Numeric self-check of the closed form
- int_0^1 x^3 phi dx = 2phi(0) - 3phi(1) ... (exact: [ -(x^2+2) phi ]_0^1 = 2phi(0) - 3phi(1)), and int_1^inf x^2 phi dx = phi(1) + Phibar(1). Sum = 2phi(0) - 2phi(1) + Phibar(1). This agrees with the displayed formula.
- Value (computed numerically): 1 + 2(2phi(0) - 2phi(1) + Phibar(1)) = 1.94519673139..., so the printed bound "> 1.9451967" is correct, but only by about 3e-8. Quoting 1.94519 would be safer against rounding disputes.
