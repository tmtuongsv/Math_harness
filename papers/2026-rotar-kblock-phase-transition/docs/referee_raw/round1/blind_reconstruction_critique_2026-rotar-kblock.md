<!-- referee-pack-hash: 239d3fa9c0f04479 -->
<!-- referee-strip-version: 2 -->
<!-- blind-model: Grok-4.5 -->

# Blind Proof Reconstruction Notes + Phản biện (Critique)

**Paper:** Sharp $k$-Block Phase Transitions in Wasserstein-1 and Kolmogorov Distances under the Truncated Rotar Functional  
**Hash:** `239d3fa9c0f04479`  
**Date of reconstruction:** 2026-12-26

---

## Global Critical Observations (Phản biện tổng quát)

1. **Strength of the programme.** The paper correctly identifies the structural limitation of pure Fourier smoothing ($|t|^3$ bounds lose positivity of $P_b$ and the one-sided Lipschitz $D_b'\ge -q_b$). Real-space finite differences + reverse Hardy–Littlewood + sharp primitive weight inequality is a coherent strategy for beating the $1/3$ barrier.

2. **Early linear saturation at $k=3$.** Claiming $W_1\le C\cdot\tilde\kappa_{m,\mathrm{blk}}$ already at three blocks is ambitious but plausible if the $L^1$ bound on the triple convolution remainder is truly multilinear of degree $1$ (product of three $\kappa_b^{1/3}$ factors). The constant $48$ is explicit and therefore falsifiable by numerical stress-testing.

3. **Kolmogorov side.** The jump from Mattner’s baseline $1/2$ to $5/8$ at $k=4$ via Stieltjes smoothing of a linear $W_1$ remainder is natural. The lattice no-go (Prop. lattice_nogo) is important: it shows that any purely $W_1$-chained argument cannot exceed total degree $1$, so the $5/8$ must genuinely use the one-sided Lipschitz information of the Rotar functional.

4. **Subadditivity.** Because $w$ has mixed homogeneity, $\kappa_1$ is *not* an ideal metric. The claim of a universal two-summand constant $C_{\mathrm{sub},2}$ independent of $\theta_{\min}$ is non-trivial and needs careful truncation / Gaussian contraction control. The explicit lower bound $C_{\mathrm{gauss}}\ge 1.945197$ is a strong negative result against constant-$1$ subadditivity and is welcome.

5. **Potential weak points / hidden hypotheses that must be checked.**
   - Uniformity of constants in $c_0$ when some blocks are barely larger than $c_0$.
   - Whether the reverse rearrangement inequality applies directly to the quantile couplings without extra integrability.
   - The passage from block-level $\tilde\kappa_{m,\mathrm{blk}}$ to summand-level $\tilde\kappa_m$ in the three regimes (especially hybrid).
   - Possible logarithmic factors that were claimed to be absent but might reappear in the tiling argument for the bilinear $k=2$ bound.

6. **Lean formalisation status.** The CoreLemmas.lean file formalises only the elementary weight inequalities and a few balancing lemmas. The heavy probabilistic content (quantile couplings, finite differences, Bergström expansion, rearrangement) is still absent. The formalised constants match the paper’s claims (factor $1/4$, subadditivity factor $2$).

---

## Tier-1 Reconstruction (Definitions + Theorems + Lemmas)

### Lemma `lem:W_lower_bound` (Weight Subadditivity and Sharp Primitive Lower Bound)

- **Strategy:**  
  (i) For $w(x+y)\le 2(w(x)+w(y))$: reduce to non-negative arguments by evenness, then case-split on the regions $\{|x|+|y|\le 1\}$, mixed, and both $>1$. Use $|x+y|\le|x|+|y|$ and the quadratic-vs-linear growth.  
  (ii) For $|W(u)-W(v)|\ge\frac14|u-v|\max(w(u),w(v))$: by oddness reduce to $u\ge0$, $|v|\le u$. Compute the difference of primitives explicitly on the four regions determined by the thresholds $1$ and the sign of $v$. The critical equality case $v=-u/2$ with $u\le1$ yields the constant $1/4$.

- **Hidden assumptions:** None beyond the piecewise definition of $w$ and $W$.  
- **Stuck at:** none.  
- **Confidence:** high.  
- **Suspected false / too strong:** no. Equality cases are correctly identified.

### Lemma `lem:one_sided_lip` (One-Sided Lipschitz Interpolation)

- **Strategy:**  
  (i) Local peak bound: on an interval of length $\delta$, the oscillation of $D$ is controlled by the area $A=\int_{I_\pm}|D|$ via the one-sided Lipschitz condition $D'\ge -q$ (hence $D$ cannot rise faster than the Gaussian density). Standard “triangle + area” argument yields $M_I\le\sqrt{4L_IA}+(2/\delta)A$.  
  (ii) Global $L^\infty$: optimise $\delta$ or use a covering argument with the weight $w$ to convert $\kappa$ into local areas; the resulting exponent $1/4$ is the natural balance of $\sqrt{L\kappa}$ versus $\kappa/\delta$.  
  (iii) $W_1$ bound: split the integral $\int|D|$ into the region where $|D|$ is large and the tail; optimise a free parameter $\varepsilon$ to obtain the Hölder-type relation $W_1\lesssim\max(D^{2/3}\kappa^{1/3},\kappa)$. When $\kappa\le1$ and $\Theta\le1$ the pure square-root bound follows.

- **Hidden assumptions:**  
  H1. The distributional derivative inequality $D'\ge -q$ almost everywhere (true because $P$ is a probability measure).  
  H2. $\Theta\in(0,1]$ for the concrete constants involving $L$.  
- **Stuck at:** precise optimisation of the covering constants that produce the factor $(192L^3)^{1/4}$.  
- **Confidence:** medium–high.  
- **Suspected false / too strong:** the constant $3(192)^{1/6}$ looks plausible but should be verified numerically.

### Lemma `lem:proper_subsets` (Proper-Subset Terms in the Bergström Expansion)

- **Strategy:** The Bergström (or telescoping) expansion of $P_1*\dots*P_k-Q_1*\dots*Q_k$ isolates the full $k$-fold remainder $R_k$ and a sum of terms in which at least one factor is a pure Gaussian. Each proper-subset term $R_A*\gamma_{A^c}$ can be bounded in $L^\infty$ and $L^1$ by iterating the single-block $W_1$ or $\kappa_1$ estimate and using the Gaussian density bound $L_b\le(2\pi c_0)^{-1/2}$. The result is linear in $\tilde\kappa_{m,\mathrm{blk}}$.

- **Hidden assumptions:**  
  H1. Independence of the blocks.  
  H2. $\Theta_b\ge c_0>0$ so that Gaussian densities remain uniformly bounded.  
- **Stuck at:** explicit tracking of the combinatorial constants $C_{\mathrm{prop}}(k,c_0)$.  
- **Confidence:** high (standard).  
- **Suspected false / too strong:** no.

### Lemma `lem:gauss_contraction` (Scale-Invariant Gaussian Contraction)

- **Strategy:** Write $(D_1*q_{\theta_2})(x)=\int D_1(x-y)q_{\theta_2}(y)\,dy$. Integrate against $w(x)$ and use Fubini + the subadditivity of $w$ (or a direct comparison of $w(x)$ with $w(x-y)+w(y)$). The resulting factor is independent of the split $(\theta_1,\theta_2)$ because of the mixed homogeneity of $w$.

- **Hidden assumptions:** $\theta_1+\theta_2\le1$ (used to keep the total variance $\le1$).  
- **Stuck at:** obtaining a fully explicit numerical value for $C_{\mathrm{gc}}$.  
- **Confidence:** medium.  
- **Suspected false / too strong:** the claim of a *universal* constant independent of $\theta_1,\theta_2$ needs careful verification near the boundary $\theta_2\to0$.

### Theorem `thm:W1_kblock_phase` (Complete $W_1$ $k$-Block Phase Transition)

- **Strategy (upper bound):**  
  1. Bergström expansion $\to$ proper-subset terms (linear by Lemma proper_subsets) + full remainder $R_k$.  
  2. Represent $F_{R_k}(x)=\mathbb{E}[\Delta_k A(x)]$ via independent quantile couplings $(U_b,V_b)$ with $\delta_b=U_b-V_b$.  
  3. Apply the sharp primitive inequality $|W(u)-W(v)|\ge\frac14|u-v|\max(w(u),w(v))$ to each finite difference.  
  4. Use reverse Hardy–Littlewood rearrangement on the product of the decreasing rearrangements $f_b=|\delta_b|^*$ and the increasing rearrangements of $w(V_b)$.  
  5. For $k=2$ obtain the $3/8$-power product; for $k=3$ the pure product of three $\kappa_b^{1/3}$ factors (constant $48$); for $k\ge4$ reduce by induction / absorbing extra factors into the linear bound.  

- **Strategy (lower bound):**  
  - Local surgery $Y_r$ (Gaussian with a small central window replaced by a Rademacher-scaled variance match) gives $\kappa_1(Y_r,Z)=\Theta(r^4)$ while the $k$-fold sum produces a $W_1$ error of order $r^{k+1}$.  
  - Rademacher arrays give the linear obstruction for large $k$.

- **Hidden assumptions:**  
  H1. Existence of simultaneous quantile couplings for all blocks.  
  H2. The rearrangements are taken with respect to Lebesgue measure on $(0,1)$.  
  H3. $c_0=1/k$ for the matching lower bounds.  
- **Stuck at:** the precise constant $8\sqrt3(192)^{1/12}$ for the $k=2$ $L^1$ bound; verification that no logarithmic factors appear.  
- **Confidence:** medium (the strategy is clear; the constant arithmetic is delicate).  
- **Suspected false / too strong:** the claim of *zero logarithmic factors* is strong; a hidden $\log(1/\kappa)$ could appear in the rearrangement step when the mass of $|\delta_b|$ concentrates near zero.

### Theorem `thm:k2_bilinear_key` (Zero-Log Bilinear $k=2$ Remainder Bound)

- **Strategy:** Exploit the one-sided Lipschitz condition $D_1'\ge -q_1$ to obtain a uniform tiling of the real line. On each tile the oscillation of the convolution $D_1*D_2$ is controlled by a geometric-mean combination of local $L^1$ masses of $D_1$ and $D_2$. Convert local masses back to $\kappa_1,\kappa_2$ via the weight $w$. The resulting bound is $(\kappa_1\kappa_2)^{1/4}$ with no logarithm.

- **Hidden assumptions:** $\Theta_b\ge c_0$ (uniform density bound).  
- **Stuck at:** the explicit dependence of $C_{\mathrm{bil}}$ on $c_0$.  
- **Confidence:** medium.  
- **Suspected false / too strong:** “zero-log” is the delicate point; classical tiling arguments sometimes produce a $\log$ factor when the number of tiles is chosen adaptively.

### Theorem `thm:k4_kolmogorov` ($k=4$ Kolmogorov Breakthrough)

- **Strategy:**  
  1. Group the four blocks into a $3+1$ or $2+2$ partition.  
  2. Apply the linear $W_1$ bound of Theorem W1 (already available at $k=3$) to three blocks, obtaining an $L^1$ remainder of order $\tilde\kappa$.  
  3. Convolve with the fourth difference and apply Stieltjes integration by parts / Gaussian smoothing of width $h\sim\tilde\kappa^{1/8}$ (or the optimal balance that yields total exponent $5/8$).  

- **Hidden assumptions:** the $W_1$ linear bound at $k=3$ is already proved.  
- **Stuck at:** the precise smoothing constant $C_4(c_0)$.  
- **Confidence:** medium–high.  
- **Suspected false / too strong:** no; $5/8$ is the natural Hölder combination of $1$ (from $W_1$) and $1/4$ (from a single Kolmogorov block).

### Proposition `prop:mattner_baseline`

- **Strategy:** Mattner’s theorem gives a homogeneous degree-$1$ bound on $\Delta(P_1*P_2,Q_1*Q_2)$ in the pair $(W_1(P_1,Q_1),W_1(P_2,Q_2))$. Iterate over $k\ge2$ blocks and insert the single-block estimate $W_1\lesssim L^{1/2}\kappa^{1/2}$.  

- **Hidden assumptions:** Mattner’s hypotheses (finite first moments, etc.) are satisfied.  
- **Stuck at:** none.  
- **Confidence:** high.  
- **Suspected false / too strong:** no. Sharpness at $k=2$ via $Y_r^{\otimes2}$ is correct.

### Proposition `prop:lattice_nogo`

- **Strategy:** Construct lattice distributions supported on $h\mathbb{Z}$ whose $W_1$ distance to the corresponding Gaussian is $\Theta(h)$ (by matching the first two moments and concentrating the discrepancy on a few atoms). The $k$-fold signed convolution remains a lattice measure whose total variation (or Kolmogorov distance) stays $\Theta(h)$. Hence any bound of the form $\|F_{R_k}\|_\infty\le C\sum W_1^\gamma$ forces $\gamma\le1$.

- **Hidden assumptions:** variance exactly $\Theta_b=1/k$.  
- **Stuck at:** none.  
- **Confidence:** high.  
- **Suspected false / too strong:** no; this is a standard obstruction.

### Theorem `thm:subadditivity`

- **Strategy:**  
  (i) Two-summand: use the Gaussian contraction lemma + a truncation argument that absorbs the mixed-homogeneity discrepancy.  
  (ii) Lyapunov-dominated: truncate at level $1$, apply Bikelis’ non-uniform bound, and control the truncated third-moment pieces by $\sum\theta_j^{3/2}$.  
  (iii) Three-regime lift: for bounded block size use induction on the number of summands; for Lyapunov-dominated blocks apply (ii) inside each block; hybrid = combination.  
  (iv) Lower bound: compute the Gaussian contraction constant explicitly for a Gaussian + a vanishingly small skewed Bernoulli; the integral $1+2\int_0^\infty w(x)x\phi(x)\,dx$ appears as the leading term.

- **Hidden assumptions:**  
  H1. Independence.  
  H2. For the Lyapunov regime the comparison $\sum\theta_j^{3/2}\lesssim\sum\kappa_1(Y_j,G_j)$ is given.  
- **Stuck at:** the numerical value of the universal constants $C_{\mathrm{sub},2}$ and $C_{\mathrm{Lyap}}$.  
- **Confidence:** medium.  
- **Suspected false / too strong:** the claim that $C_{\mathrm{sub},2}$ is completely independent of $\theta_{\min}$ is the most delicate; a logarithmic blow-up when one variance tends to zero cannot be ruled out a priori.

---

## Tier-0 Headline Theorems (identical statements)

The reconstruction strategies are exactly the same as above; only the auxiliary lemmas are hidden. The confidence levels therefore drop by half a grade because the intermediate estimates (especially the one-sided Lipschitz peak bound and the rearrangement constants) must be reinvented.

---

## Lean Back-Translation Notes

### `rotarWeight_nonneg`, `rotarWeight_neg`, `rotarWeight_abs`, `rotarWeight_mono`
- Quantifiers: $\forall x:\mathbb{R}$ (or pairs with order hypotheses).  
- Conclusion: non-negativity, evenness, absolute-value invariance, monotonicity on $[0,\infty)$.  
- Coercions / junk: none.  
- Vacuity: $x=0$ works.  
- Axioms: standard Mathlib positivity / abs lemmas.

### `rotarWeight_subadditive`
- Statement: $\mathrm{rotarWeight}(x+y)\le 2(\mathrm{rotarWeight}\,x+\mathrm{rotarWeight}\,y)$.  
- Matches Lemma W_lower_bound (i) exactly; constant $2$ is sharp.  
- Proof is fully formalised by case analysis.

### `rotarPrim_neg`
- Oddness of the primitive: $\mathrm{rotarPrim}(-x)=-\mathrm{rotarPrim}\,x$.

### `rotarPrim_lower_bound` (+ private canonical form)
- Statement: $\frac14|u-v|\max(w(u),w(v))\le|W(u)-W(v)|$.  
- Matches Lemma W_lower_bound (ii). The private lemma handles the ordered case $0\le a$, $|b|\le a$; the public theorem reduces to it by sign flips.  
- Fully formalised; no `sorry`.

### `one_sided_lip_peak_bound`
- Abstract numerical inequality: if $(M/2)\cdot\min(M/(2L),\delta)\le A$ then $M\le\sqrt{4LA}+(2/\delta)A$.  
- This is precisely the local peak bound of Lemma one_sided_lip (i).  
- No probabilistic content; pure real analysis.

### `w1_from_kappa1_balance`
- Balancing lemma: if $W_1\le 2\varepsilon D+\kappa/\varepsilon^2$ for every $\varepsilon>0$ then $W_1\le 3 D^{2/3}\kappa^{1/3}$.  
- Standard Hölder optimisation; used to turn the $L^\infty$ bound into a $W_1$ bound.

### `k2_rearrangement_exponent`
- If $M\le c_1\kappa^{1/2}$ and $N\le c_2\kappa$ then $2\sqrt{MN}\le 2\sqrt{c_1c_2}\,\kappa^{3/4}$.  
- Elementary; appears in the $k=2$ $L^1$ estimate.

### `k4_smoothing_balance`
- Algebraic identity: $C_1\kappa^{5/4}/\kappa^{5/8}+C_2\kappa^{5/8}=(C_1+C_2)\kappa^{5/8}$.  
- Used for the optimal smoothing width in the $k=4$ Kolmogorov argument.

### `tiling_delta_cancel`
- Cancellation identity that removes the free tile size $\delta$ and produces a geometric mean $(\kappa_1\kappa_2)^{1/4}$.  
- Core of the zero-log bilinear argument.

**Lean summary:** All listed lemmas are free of `sorry` and use only standard Mathlib axioms (real arithmetic, positivity, `rpow`). The formalisation covers exactly the elementary analytic engine of the paper; the probabilistic superstructure remains unformalised.

---

## Final Critical Assessment

| Claim | Plausibility | Risk | Recommendation |
|-------|--------------|------|----------------|
| $W_1$ exponent $\min((k+1)/4,1)$ | High | Medium (log factors) | Accept with numerical check of constant 48 |
| Linear saturation at $k=3$ | High | Low | Strong contribution |
| Bilinear $(\kappa_1\kappa_2)^{1/4}$ zero-log | Medium | High (tiling logs) | Demand full proof of absence of log |
| Kolmogorov $5/8$ at $k=4$ | High | Low | Accept |
| Lattice no-go | High | None | Accept |
| Universal subadditivity $C_{\mathrm{sub},2}$ | Medium | Medium ($\theta\to0$) | Require uniformity proof |
| $C_{\mathrm{gauss}}\ge1.945197$ | High | None | Accept; nice negative result |

**Overall verdict.** The manuscript presents a coherent, ambitious and largely convincing real-space attack on the truncated-Rotar CLT. The most delicate points are the claimed absence of logarithmic factors in the bilinear estimate and the uniformity of the two-summand subadditivity constant down to vanishing relative variances. Both should be scrutinised carefully in a full referee report. The explicit constants and the matching lower bounds via local surgery make the paper unusually transparent and reproducible.

---

*End of blind reconstruction pack.*
