<!-- referee-round: 3 -->
<!-- referee-pack-hash: c93cf18bc706b257 -->
<!-- referee-strip-version: 2 -->
<!-- blind-model: Claude Sonnet 5.6 -->

# Blind Lean Back-Translation Notes — Round 3 (`Claude Sonnet 5.6`)

**Caveats.** (1) The manuscript statements were read earlier in the same session, so this is **not blind**. (2) Nothing was compiled. The `#print axioms` output is not included in the pack, so absence of non-standard axioms is **unconfirmed**. No `sorry` appears in the shown source. `SharedProb.Basic` is imported but not supplied.

**Scope.** `Statements.lean` is empty. No probability measure, CDF, convolution, κ1 or W1 appears. Only real-variable facts are formalized; none of the manuscript's main theorems is.

All variables are reals. There are no typeclass hypotheses, ℕ→ℝ coercions in statements, or filters in statements. Axioms / sorry for every entry: none visible; unconfirmed as above.

Definitions: **`rotarWeight`**: w(x) = x² if |x| ≤ 1, else |x|. **`rotarPrim`**: odd function with x³/3 on [0,1] and x²/2 − 1/6 beyond 1.

| Lean declaration | Hypotheses | Conclusion | Junk-value risk | Witness |
|---|---|---|---|---|
| `rotarWeight_nonneg` | x real | 0 ≤ w(x) | none | x=0 |
| `rotarWeight_neg` | x real | w(−x)=w(x) | none | x=1 |
| `rotarWeight_abs` | x real | w(\|x\|)=w(x) | none | x=−1 |
| `rotarWeight_mono` | 0 ≤ x ≤ y | w(x) ≤ w(y) | none | (0,1) |
| `rotarWeight_subadditive` | x,y real | w(x+y) ≤ 2(w(x)+w(y)) | none | (1/2,1/2) |
| `rotarPrim_neg` | x real | W(−x)=−W(x) | none | x=1 |
| `rotarPrim_lower_bound_canon` (private) | 0≤u, \|v\|≤u | (u−v)w(u)/4 ≤ W(u)−W(v) | none | u=1, v=0 |
| `rotarPrim_lower_bound` | u,v real | \|u−v\| max(w u, w v)/4 ≤ \|W u − W v\| | none | (1,0) |
| `rotarPrim_hasDerivAt` | x real | W has derivative w(x) at x | none | x=0 |
| `one_sided_lip_peak_bound` | M,A≥0; L,δ>0; (M/2)·min(M/(2L),δ) ≤ A | M ≤ √(4LA)+(2/δ)A | divisors positive | M=0, A=0, L=δ=1 |
| `w1_from_kappa1_balance` | D,κ>0; ∀ε∈(0,1], W ≤ 2εD+κ/ε² | W ≤ 3 max(D^{2/3}κ^{1/3}, κ) | none | W=0, D=κ=1 |
| `k2_rearrangement_exponent` | M,N,c1,c2,κ≥0; M≤c1κ^{1/2}; N≤c2κ | 2√(MN) ≤ 2√(c1c2)κ^{3/4} | rpow at 0 harmless | all 0 |
| `k2_rearrangement_exponent_symm` | I_b,c_b,κ_b≥0; I_b≤c_bκ_b^{3/4} | 2√(I1I2) ≤ 2√(c1c2)(κ1κ2)^{3/8} | harmless | all 0 |
| `kolmogorov_recursion_balance` | κ>0; C1,C2,e any real | C1κ^{1+e}/κ^{(1+e)/2}+C2κ^{(1+e)/2} = (C1+C2)κ^{(1+e)/2} | divisor positive | κ=1 |
| `k4_smoothing_balance` | κ>0 | same identity with e=1/4 (exponents 5/4, 5/8) | none | κ=1 |
| `tiling_delta_cancel` | L1,L2≥0; 0≤κ1≤κ2; δ>0 | 6(L2δ)(π√(L1κ1)/δ) ≤ 6πL2√L1(κ1κ2)^{1/4} | divisor positive | all zero, δ=1 |

## Observations

- `one_sided_lip_peak_bound` **assumes** the area inequality. That inequality is the mathematical content of the manuscript lemma and is not proved here.
- `w1_from_kappa1_balance` **assumes** the smoothing bound, likewise.
- The last five entries are exponent bookkeeping. Their names suggest more than they prove.
- The AI-disclosure sentence in the manuscript describes this scope accurately; keep it.
- To close: attach the build log with the axiom output.
