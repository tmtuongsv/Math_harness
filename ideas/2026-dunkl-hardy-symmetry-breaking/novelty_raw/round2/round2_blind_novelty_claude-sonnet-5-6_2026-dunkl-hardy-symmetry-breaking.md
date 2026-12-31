<!-- idea-pack-slug: 2026-dunkl-hardy-symmetry-breaking -->
<!-- idea-round: 2 -->
<!-- idea-pack-hash: f2e60d681153 -->
<!-- reviewer-role: blind_novelty -->
<!-- reviewer-model: Claude Sonnet 5.6 -->

## 1. Blind Verdict

**PARTIALLY KNOWN**

I found no counterexample to any main formula or threshold, but the mode-by-mode energy identity, the Bessel-pair corollary and the case V′ ≤ 0 are known or routine. The candidate new content is the sharp condition rV′ ≤ α_crit·V for signed-W symmetrization, the failure of necessity for W ≥ 0, and the separate positivity threshold rV′ ≤ V; each has a short proof once the identity is written down.

**Disclosures.**
- The pack is not fully blind: Corollary 1 names “Nguyen–Nguyen–Pham 2025, Thm 1.1”. Remove this before further blind rounds.
- I searched the web to check prior art, including that paper. My recognition of it was therefore prompted by the pack.
- The search was short. “I found nothing” below is not proof of novelty.
- The audit is by hand, with no numerical checks.

## 2. Independent Prior-Art Recognition

**Sources checked online**
- D. T. Nguyen, P. V. Nguyen, H. T. T. Pham, *Hardy inequalities with Bessel pair for Dunkl operator*, Adv. Nonlinear Stud. 25 (2025), 1127–1141, doi:10.1515/ans-2023-0198. **This is the closest work.**
  - Theorem 1.1 gives the Bessel-pair inequality with radial remainder on balls when V′ ≤ 0, and an identity with spherical terms when V′ = 0 or u is G-invariant.
  - Theorem 1.2 gives (A) ⇔ (B) ⇔ (C) for signed smooth W when V′ ≤ 0.
  - It already uses the h-harmonic reduction and symmetrization by spherical L² averages.
- J. Wang, *Lᵖ Hardy’s identities and inequalities for Dunkl operators*, Adv. Nonlinear Stud. 22 (2022), 416–435, doi:10.1515/ans-2022-0020. Bessel-pair identities, including for G-invariant functions.
- A. Velicu, *Hardy-type inequalities for Dunkl operators with applications to many-particle Hardy inequalities*, arXiv:1901.08866 (Commun. Contemp. Math.). Unweighted Dunkl Hardy inequality and h-harmonic methods.

**Background**
- N. Ghoussoub, A. Moradifam, *Bessel pairs and optimal Hardy and Hardy–Rellich inequalities*, Math. Ann. 349 (2011). Bessel pairs.
- N. T. Duy, N. Lam, G. Lu, J. Geom. Anal. 32 (2022). As quoted in the Nguyen–Nguyen–Pham paper, it gives the k = 0 symmetrization principle for radial V with no monotonicity condition. This matches α_crit(R,0) = +∞.
- C. Dunkl, Y. Xu, *Orthogonal Polynomials of Several Variables*; F. Dai, Y. Xu, *Analysis on h-Harmonics and Dunkl Transforms*. h-harmonics and the splitting of Δ_k.
- M. Fukushima, Y. Oshima, M. Takeda, *Dirichlet Forms and Symmetric Markov Processes*. Beurling–Deny theory, where a negative jump kernel obstructs contraction.
- M. Rösler, M. Voit, work on Markov processes related to Dunkl operators (1998) [UNVERIFIED — CHECK]. Relevant to positivity at V ≡ 1.
- Allegretto–Piepenbrink theory. Positive supersolutions for nonnegative Sturm–Liouville forms.

**Status by statement**

| Statement | Assessment |
|---|---|
| Proposition 1 | V = 1 identity is standard. The radial-weight version is a direct integration by parts. |
| Proposition 2 | Elementary representation theory (Schur lemma and a tensor-power bound). |
| Theorem 1(1) | Sufficiency beyond V′ ≤ 0 is a refinement of Nguyen–Nguyen–Pham. I found no prior statement of the sharp equivalence. |
| Theorem 1(2) | I found no prior statement. |
| Theorem 2 | Standard Beurling–Deny mechanism. I found no prior statement of the threshold rV′ ≤ V. |
| Corollary 1 | Routine extension of the 2025 theorem. |
| Corollary 2 | Standard Emden–Fowler and h-harmonic computation. The explicit formulas may be new. |
| Example 1 | Elementary discrete convexity. |

## 3. Theorem-by-Theorem Triviality & Counterexample Audit

### Proposition 1

- **Correctness.** I checked (1) against (2) on odd functions for N = 1, and the signs and factors agree.
- **Side conditions.** For V ∈ AC_loc, local integrability of the V′ term follows from polar coordinates, since Ω avoids 0. State this. In (3), say that ∇u is a weak gradient on the complement of the hyperplanes.
- **Triviality.** The identity is a lemma, not a theorem to headline.

### Proposition 2

- **Formulas.** The bound μ_χ ≤ n‖M_k‖ follows from 1 − ∏εᵢ ≤ Σ(1 − εᵢ) for εᵢ = ±1, applied to the commuting reflections on tensor factors. The listed values for A, B, D, I₂(m) and Z₂ᴺ check out, including D₃ = A₃.
- **Wording error.** The spaces W_ℓ need not be G-submodules. Take G = B₂ with short multiplicity 0 and long multiplicity k > 0. Then R_act is A₁ × A₁, with W₁ = span(e₁+e₂) and W₂ = span(e₁−e₂), and the inactive reflection σ_{e₁} swaps them. M_k = 2k·I and all numerical claims remain true. Replace “submodules W_ℓ” with “the top eigenspace of M_k, which is the sum of the maximizing W_ℓ”.
- **Hypotheses.** The inequality d_k > 1 (from N ≥ 2, or from k ≢ 0) is what makes λ₁ positive. It is used correctly.

### Theorem 1(1): true

- (B) ⇔ (C) holds for **every** V, by applying the radial inequality along each ray. (A) ⇒ (C) is trivial. The only content is (C) ⇒ (A). State this, or a referee will.
- (i) ⇒ (ii): under (i), every mode potential λ_nV/r² − μ_χV′/r is nonnegative.
- (iv) ⇒ (i) has a short proof. Put ρ = r^{d_k−1}, p = ρV, q = λ₁V/r² − μV′/r with μ = ‖M_k‖. If (i) fails, then q < −ε on an interval I. Take 0 ≤ ψ ∈ C_c^∞(I) with max ψ = 1, φ = e^{Tψ} and W = −(pφ′)′/(ρφ).
  - The radial form minus W equals ∫pφ²|(u/φ)′|² ≥ 0.
  - Take v = θ(ψ)φ, where θ is a smooth cutoff, 0 below 1/4 and 1 above 1/2. In the first mode, the cutoff costs O(e^{T}) while the negative term is at least c·e^{3T/2}. So (A) fails for large T.
  - W is only continuous, because V ∈ C¹. Mollify it and subtract a small fixed bump to get a C_c^∞ minorant of W. This keeps (C) and the strict negativity.
- **Edge cases.** The argument needs no criticality assumption and covers r₁ = 0, r₂ = ∞ and N = 1.

### Theorem 1(2): true, and stronger than stated

**Finite shells are not needed.** The argument below works for any (r₁, r₂).

1. Fix J = [a,b] inside (r₁,r₂). Let V = 1 + δ·η((r − c)/(Mδ)), with η a smooth increasing step from 0 to 1, and let I ⊂ J be the transition interval. A small fixed M violates (i), and 1 ≤ V ≤ 2 for δ ≤ 1.
2. If (C) holds with W ≥ 0, then W ∈ L¹_loc and there is a positive radial solution of (pφ′)′ + ρWφ = 0.
3. In the variable ds = dr/p, φ is positive and concave. Hence max_J φ / min_J φ is bounded, uniformly in W and δ.
4. Write a mode coefficient as φg. For n ≥ 1, q_{n,χ} ≥ (d_k−1)/r² outside I, and its negative part is at most 2γ_k V′/r, with ∫_I V′ dr = δ.
5. The inequality sup_J |g|² ≤ C(∫_J |g′|² + ∫_{J∖I} |g|²) then absorbs the negative part for small δ.

So the statement follows from a soft perturbation argument. The real open question is the sharp condition on V for the class W ≥ 0. The theorem does not answer it, and “can persist” is all it shows.

### Theorem 2: true

- **(1) Sufficiency.** The jump coefficient is nonnegative, because min over x of |α|²r²/⟨α,x⟩² is 1.
- **(1) Necessity.** The minimum is attained at x = ±r α/|α|. Take an active α (k(α) > 0) and u = f − f∘σ_α, with f a small bump near a bad point there. No other reflection couples the two supports in a way that changes under u → |u|. Those fixing the point are handled by taking f radial about it. So E(|u|) > E(u). Write this out, since the cross-terms from other roots are where a referee will look.
- **(2)** Check that T∘u ∈ H¹_{k,0}. Mollify Lipschitz functions with a radial (hence G-equivariant) kernel, then use lower semicontinuity of the closed form.
- **(3) Misnomer.** E ≥ E^loc is **not pointwise**. For N = 1, pick u′(x₀) = −k(u(x₀) − u(−x₀))/x₀ ≠ 0. Then Tu(x₀) = 0 < |u′(x₀)|. Say “integrated dominance”.
- **(3)** For N = 1, Regime II is empty. The three-regime claim needs N ≥ 2.

### Corollary 1: true, routine

The proof is Parseval in modes, the pointwise bound by Φ_V, then one-dimensional Picone. Compared with the 2025 theorem, the gain is that V′ ≤ 0 is replaced by rV′ ≤ α_crit·V (and Φ_V handles the rest), on annuli as well as balls. Say exactly that.

### Corollary 2: true as far as checked

- The two expressions for C_{n,χ} agree. Nonnegativity follows from μ_χ ≤ 2γ_k ≤ n + d_k − 2 for n ≥ 1.
- The zero set, including α = 1 ± 2k for N = 1, is correct. So is the failure of u₀ to be admissible.
- **Missing definition.** H¹_{k,loc} is not defined. The non-attainment proof also needs the logarithmic cutoff step that extends the identity to finite-energy functions.
- **Wording.** “Sign-changing” should be restricted to real-valued extremizers.
- The case d_k = 1 is correctly excluded from the uniqueness claim.

### Example 1: true

The increment is f(m) − f(m−1) = 2m + d_k − 3 − 2αk_m, which gives α_m. The phrase on ties is imprecise. If k_m = k_{m+1}, the thresholds α_m and α_{m+1} remain distinct. The extra degeneracy is among the choices of S of size m, for α in (α_m, α_{m+1}).

## 4. Most Surprising vs. Weakest Claim

**(a) Most valuable.** Theorem 1(1) and 1(2) taken together: the threshold α_crit is sharp for signed potentials but not for nonnegative ones. Theorem 2 sharpens the picture with a second, different threshold at 1. This is a coherent and attractive paper. I do not see top-general-journal value, because the proofs are short and the setting is specialized. My judgment is that a solid analysis journal is a realistic target. A characterization of the admissible V for W ≥ 0 would raise the level substantially.

**(b) Weakest.** Corollary 1 is the most incremental, and Example 1 is close behind. Present both as applications. The items most open to referee attack are:
- the “submodules W_ℓ” wording in Proposition 2;
- “pointwise dominance” in Theorem 2(3);
- any claim of novelty for the h-harmonic reduction or for symmetrization itself;
- the unnecessary finite-shell restriction and purely existential form of Theorem 1(2).
