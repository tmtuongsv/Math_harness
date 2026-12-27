<!-- referee-round: 2 -->
<!-- referee-pack-hash: f3315697155f7dbd -->
<!-- referee-strip-version: 2 -->
<!-- blind-model: claude-sonnet-5-6 -->

# Blind Proof Reconstruction Notes — Round 2 (`claude-sonnet-5-6`)

Written from the Tier 0 pack only, before the other two packs were opened.
These are hand proofs, not machine-checked. None of the paper's numerical constants was verified unless stated.

## Summary

| Label | Verdict | Confidence |
|---|---|---|
| `thm:W1_kblock_phase` | True (up to unverified constants); `Y_r` is under-defined | high / medium for constants |
| `thm:k2_bilinear_key` | True | medium-high |
| `thm:k4_kolmogorov` | True, and **not sharp**: my argument gives exponent 7/10 up to a log | medium-high |
| `thm:subadditivity` | (i)–(iv) true up to unverified constants | high; medium for numerics of (i), (iv) upper bound |
| `ass:k_block` | Definition, nothing to prove | — |

## Common tool: scale decomposition

Let `D = F_U − Φ_θ`, `U` centred with variance θ, κ = κ1(U, γ_θ), `L = (2πθ)^{-1/2}`.

**Amplitude lemma.** `F_U` is nondecreasing and `Φ_θ` is `L`-Lipschitz. So `|D(x0)| = a` forces `|D| ≥ a/2` on a one-sided interval of length `a/(2L)`. Integrating `w` over it gives `a^4 ≤ 192 L^3 κ` (worst case: the interval centred at 0; θ ≤ 1). Away from the origin, at `|x| ~ s ≤ 1`, it gives `a^2 s^2 ≤ C κ(s)`, where κ(s) is the part of κ carried by that shell.

**Pieces** (θ ≥ c0). Put δ = κ^{1/4}. Split `D = Σ_s X_s` with a partition of unity: a core `|x| ≲ δ` (s = δ), dyadic shells δ < s < 1, and an exterior `|x| ≳ 1` (s = 1). Then, with C = C(c0):

- (P1) `‖X_s‖_1 ≤ C κ(s)/s^2`, with `Σ_s κ(s) ≤ Cκ`;
- (P2) `TV(X_s) ≤ C s`;
- (P3) `‖X_s‖_∞ ≤ C min(δ, √κ(s)/s)`.

(P2) holds because `|dD| ≤ dF_U + L dx`, so the variation on a window of length s is at most `C(s + δ)`.

## Theorem `thm:W1_kblock_phase`

**Strategy.**
1. Expand `*_b P_b = *_b (Q_b + (P_b − Q_b))` over subsets A of blocks.
2. **Proper nonempty A.** At least one Gaussian factor of variance ≥ c0 remains. Since `∫D_b = ∫x D_b = 0`, write `D_b * g(x) = ∫D_b(y)[g(x−y) − g(x) + y g'(x)]dy`. The bracket has L¹ norm ≤ C min(y², |y|) ≤ C w(y). So each such term is ≤ C κ_b, linearly. Other factors have TV ≤ 2.
3. Only the top term `F_{R_k}` remains.
4. **k = 1.** Split at |x| = δ. Inside, `‖D‖_∞ ≤ Cδ` gives Cδ² = C√κ. Outside, κ/δ² = √κ.
5. **k = 2.** `F_{R_2} = D1 * dD2`, and by (P1), (P2), for pieces of scales s1, s2:
   `‖X_{1,s1} * dX_{2,s2}‖_1 ≤ C s1 s2 min_i κ_i(s_i)/s_i^3`.
   Substitute `s_i = κ_i^{1/3} r_i`, `κ̂_i = κ_i(s_i)/κ_i`. The term becomes `(κ1κ2)^{1/3} r1 r2 min_i κ̂_i/r_i^3`. Let m be the index with the larger r. Summing the smaller dyadic r gives ≤ C κ̂_m(r_m)/r_m. Both lower cutoffs give `r_m ≥ max_i κ_i^{-1/12}`, so `1/r_m ≤ (κ1κ2)^{1/24}`. Total: **C(κ1κ2)^{3/8}**, with no log.
6. **k = 3.** The same substitution gives `(κ1κ2κ3)^{1/3} Π r_i · min κ̂_i/r_i^3`. With m the largest r, the other two geometric sums give `r_m^2`, leaving `Σ κ̂_m ≤ C`. Total: **C(κ1κ2κ3)^{1/3}**, with no log.
7. **k ≥ 4.** Each extra factor `P_b − Q_b` has TV ≤ 2, giving `2^{k−3}`.

**Lower bounds.**
- Take ξ Rademacher, independent of Z (see the flag below). Then `D(x) ≈ r h(x/r)` with `h ≠ 0` compactly supported, so κ = Θ(r^4).
- The top term scales as `r^k (h * dh * …)(x/r)`, with L¹ norm Θ(r^{k+1}).
- The first three moments of D vanish, so the single-block Gaussian-smoothed terms are O(r^5). The other proper subsets are smaller. This gives Θ(r^{k+1}) for k = 1, 2, 3.
- Rademacher arrays have W1 ≍ m^{-1/2} (lattice) and `κ̃_blk ≍ ℓ^{-1/2}`, which forces γ ≤ 1.

**Hidden assumptions / technical steps.**
- H1: `Q_b = N(0, Θ_b)` with Θ_b ≤ 1.
- H2: moment matching in step 2.
- H3: `κ_b ≤ Θ_b ≤ 1`.
- H4: identities for `F_{R_k}` hold a.e., hence everywhere by right-continuity.

**Stuck at:** the explicit prefactors `8√3·192^{1/12}` and `48` are not reproduced.

**Confidence:** high for exponents; low for the explicit constants.

**Suspected false / too strong:** no. **Missing definition:** ξ and σ_r in `Y_r` are not specified in this pack. ξ should be stated as an independent Rademacher (or whatever is intended), with `σ_r^2 = E[Z^2 1_{|Z|≤2r}]/P(|Z|≤2r)`. The lower bound depends on the law of ξ.

## Theorem `thm:k2_bilinear_key`

**Strategy.** Write `F_{R_2} = Σ X_{1,s} * dX_{2,t}` and let κ1 ≤ κ2.

1. **Separated scales** (say t ≤ s/8). The sup of each term is ≤ `C min(‖X_{1,s}‖_∞ t, ‖X_{2,t}‖_∞ s) ≤ C min(√κ1 t/s, √κ2 s/t)`. The dyadic sum over t/s is ≤ C(κ1κ2)^{1/4}. For a shell s, the term is supported on |x| ~ s. So at a fixed x only O(1) values of s contribute, plus the core and exterior. The case s ≤ t/8 is symmetric.
2. **Comparable scales s ~ t** (core and shells). Here s ≳ δ2. Cover the shell by windows I of length h ~ δ2. Then `|dX_{2,t}|(I) ≤ Ch`. Let `b_I = sup_I |D1(x−·)| ≤ Ch`. The amplitude lemma gives `b_I^2 ≤ C∫_{I*}|D1|`. Cauchy–Schwarz over ~s/h windows gives
   `|term| ≤ C h Σ b_I ≤ C √(h κ1(s)/s) ≤ C √κ1 · √(δ2/s)`.
   This sums over s ≳ δ2 to C√κ1 ≤ C(κ1κ2)^{1/4}.
3. **Exterior × exterior:** `‖D1‖_{∞,ext} · TV ≤ C√κ1`.

**Hidden assumptions:** bounded overlap of windows and shells; θ_b ≥ c0.

**Stuck at:** none. Window constants are not optimized.

**Note.** The trivial bound `min(κ1, κ2)^{1/4}` gives only `(κ1κ2)^{1/8}`. So the window/cancellation step is the real content, and a referee should check it carefully in the manuscript.

**Confidence:** medium-high. **Suspected false / too strong:** no.

## Theorem `thm:k4_kolmogorov`

**Strategy.** Let κ = κ̃_blk (small; otherwise trivial), δ = κ^{1/4}.

1. Gaussian smoothing: `Δ(F, Φ) ≤ 2Δ(F*γ_h, Φ*γ_h) + Ch`.
2. Proper subsets are ≤ Cκ in sup norm (same Taylor argument).
3. Top term: `‖F_{R_4} * g_h‖_∞ ≤ ∫|t|^3 Π_b |D̂_b(t)| e^{−h²t²/2} dt`.
4. Summing `min(κ(s)/s^2, Cs/|t|)` over pieces gives `|D̂_b(t)| ≤ C min(√κ, κ^{1/3}|t|^{-2/3})`.
5. For T ≥ 1/δ, translating by 1/T, using (P2), (P3) and bounded overlap:
   `∫_{T≤|t|≤2T} |D̂_b|^2 ≤ C √(κ log(2/κ)) / T`.
6. |t| ≤ κ^{-1/4} contributes ≤ Cκ.
7. On a dyadic block above that, bound two factors by step 4 and two by Cauchy–Schwarz with step 5: `C κ^{7/6} T^{2/3} √log`.
8. Summing up to T ~ 1/h gives `C κ^{7/6} h^{-2/3} √log`.

Taking `h = κ^{7/10}` gives **Δ ≤ C κ^{7/10} (log(2/κ))^{1/2}**, which implies the stated κ^{5/8}.

**Hidden assumptions:** Gaussian smoothing inequality; k = 4 distinct blocks each with Θ_b ≥ c0.

**Stuck at:** none.

**Confidence:** medium-high.

**Suspected false / too strong:** no. **Possibly too weak.** The authors should check whether 5/8 is an artefact, and should not call it optimal. I do not claim that 7/10 is sharp.

## Theorem `thm:subadditivity`

### (i) Two-summand subadditivity

**Strategy.** `D_sum = D1*q_{θ2} + D2*q_{θ1} + D1*dD2`.

- **Smoothed terms.** Use the second-order Taylor bracket with the weight w. Treat |y| ≤ σ through `∫x²|q_σ''| = O(1)`, and |y| > σ through `w(y+z) ≤ C(w(y)+w(z))`, σ ≤ 1. This gives `∫w|D_1*q| ≤ Cκ1` uniformly.
- **Cross term, no θ_min.** Set `ρ_i = min(κ_i^{1/4} θ_i^{1/8}, √θ_i)` and decompose `D_i` with core ρ_i and dyadic shells (also beyond 1). Then `‖X_s‖_1 ≤ Cκ_i(s)/w(s)` and `TV(X_s) ≤ C τ_i(s)`, where `τ_i(s) = s/√θ_i` for s ≤ √θ_i and `θ_i/s²` for s ≥ √θ_i. Hence `Σ_s τ_i(s) ≤ C`.
- For scales t ≤ s the support has weight ≤ C w(s), so `∫w|X_{1,s}*dX_{2,t}| ≤ C κ1(s) τ2(t)`. Sum, then symmetrize. Total: C(κ1+κ2), no log.

**Hidden assumptions:** finite variances only; θ1+θ2 ≤ 1.

**Stuck at:** `C_gc < 6.60` and the additive 16 are not reproduced. The lemma they cite is not in this pack.

**Confidence:** high qualitatively; low for 22.60. **False:** no.

### (ii) Lyapunov-dominated subadditivity

**Strategy.**
- Set `Λ = Σ(E[Y_j²1_{|Y_j|>1}] + E[|Y_j|³1_{|Y_j|≤1}])`. Layer-cake identities give `Λ ≤ C(κ̃_m + Σθ_j^{3/2})`.
- If Λ is not small, the left side is ≤ 1, so there is nothing to prove.
- Otherwise truncate at 1. A leave-one-out coupling bounds `∫|x||F_S − F_{S̄}|` by CΛ.
- Apply the non-uniform Berry–Esseen bound `CΛ/(1+|x|)^3` (Bikelis / Chen–Shao) to the recentred truncated sum. `|x|(1+|x|)^{-3}` is integrable.
- Correct the mean and variance at cost CΛ.

**Hidden assumptions:** the external non-uniform bound. The first inequality uses `w(x) ≤ |x|`.

**Stuck at:** none. **Confidence:** high. **False:** no.

### (iii) Block lift

- (a) Iterate (i) along a binary tree, so C(M) = C_sub^{⌈log2 M⌉}.
- (b) Apply (ii) to `U_b/√Θ_b`. Since w is not homogeneous, use `w(cx) ≥ c²w(x)` for c ≤ 1. This gives a factor of order c0^{-3/2}.
- (c) Apply (i) to the near/far split, then (a) and (b). An empty side is trivial.

**Hidden assumptions:** Θ_{F_b} ≥ c0' is needed for rescaling. **Confidence:** high. **False:** no.

### (iv) Lower bound and ζ_{2,3}

- With `Y2` Gaussian, `F_S − Φ = D1*q_{1−ε}` exactly.
- As q → 0 the denominator tends to `ε/2 + O(ε^{3/2})`.
- The numerator has two asymptotically separate parts: the bulk `(ε/2)xφ(x)`, and the far tail of the large atom, with mass ε/2. Its limit is `ε(1/2 + ∫_0^∞ wxφ) + o(ε)`.
- The ratio tends to `1 + 2∫_0^∞ wxφ`.
- Check: `∫_0^∞ wxφ = 2φ(0) − 2φ(1) + Φ̄(1) = 0.4725983657`, so the bound is 1.9451967314 > 1.9451967. ✔
- ζ subadditivity: Lindeberg replacement; the test class is translation invariant.
- `ζ ≤ 2κ̃`: integrate by parts and subtract `g'(0) + g''(0)x`; the remainder is ≤ 2w(x).

**Hidden assumptions:** Y1 non-Gaussian so the ratio is defined; uniform integrability in the q → 0 limit.

**Stuck at:** the upper bound 6.60.

**Confidence:** high for the lower bound and ζ; none for 6.60. **False:** no.

## Referee requests

1. Define ξ and σ_r in `Y_r`.
2. Re-derive or numerically certify every explicit constant (`48`, `8√3·192^{1/12}`, `6.60`, `16`).
3. Reconsider the exponent 5/8 in `thm:k4_kolmogorov`.
4. State the external non-uniform Berry–Esseen theorem if (ii) relies on it.
