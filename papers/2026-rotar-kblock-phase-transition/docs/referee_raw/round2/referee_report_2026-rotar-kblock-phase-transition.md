<!-- referee-pack-hash: f3315697155f7dbd -->
<!-- referee-model: claude-sonnet-5-6 -->

# Overall Verdict

**Major Revision.** I found no error that invalidates a stated theorem; the k = 2 tiling bound, the W₁ ladder, the 5/8 bound and the subadditivity arguments hold up, subject to the easy repairs in m1–m2. The paper does miss a much stronger Kolmogorov consequence of its own estimates for k ≥ 5, and it needs to be clearer about which functional its advances concern and what the companion preprint already contains.

# Editor Assessment

**Novelty.** The strongest contributions are the rearrangement argument giving the W₁ ladder without logarithms (Theorem 3.2) and the unconditional bilinear bound (Theorem 3.6). Theorem 3.7 is a short corollary of Theorem 3.2 plus smoothing. Proposition 3.8 is elementary and only rules out black-box composition. My limited search found no earlier statement of the W₁ ladder, which does not show that none exists.

**Overlap.** The companion preprint (arXiv:2612.31053) already states that no uniform bound with exponent above min(k/4, 1) can hold under the k-block partition, using the same surgery and Rademacher arrays (see M3).

**Triviality.** I see no rescaling or one-line reduction that gives Theorem 3.6 or the k = 2, 3 cases of Theorem 3.2 from Mattner's inequality. Mattner's result is homogeneous of degree one in the pair of Wasserstein distances, but it bounds the full convolution difference rather than the Gaussian-free product.

**Overclaiming.** The comparison with the 1/3 Fourier barrier mixes two different functionals (M2).

**Venue fit.** Suitable for a probability journal such as TPMS once M1–M3 are addressed.

# Major Issues

- **M1** (`04_proofs.tex:243–262, 420–427`; `01_intro.tex:18–33`): **The paper's own lemmas give much better exponents for k ≥ 5.**
  - Split five blocks as R₅ = R₃ ∗ R₂′. Then F_{R₅} ∗ γ_h = F_{R₃} ∗ (F_{R₂′} ∗ g_h′).
  - Young's inequality, Theorem 3.2(i) and Theorem 3.6 give ‖F_{R₅} ∗ γ_h‖_∞ ≤ ‖F_{R₃}‖₁ ‖F_{R₂′}‖_∞ ‖g_h′‖₁ ≤ C κ̃_blk^{3/2}/h.
  - The proper-subset terms are O(κ̃_blk). Taking h = κ̃_blk^{3/4} in the smoothing inequality gives **Δ ≤ C κ̃_blk^{3/4} at k = 5**.
  - Iterating with R_k = R₃ ∗ R_{k−3} gives e_k = (1 + e_{k−3})/2, starting from e₁ = 1/4, e₂ = e₃ = 1/2. This yields 5/8, 3/4, 3/4, 13/16, 7/8 for k = 4, …, 8.
  - Hence **e_k → 1**, so the upper bounds approach the ceiling as k grows.
  - *Fix:* state this as a theorem, using the block hypotheses of m1. It substantially strengthens the Kolmogorov part.

- **M2** (abstract; `01_intro.tex:6, 11–14`): **The advances are in κ̃_blk, while the barrier and conjecture they are measured against are in κ̃_m.**
  - The companion's k/(3k+1) bound and its open conjecture are formulated under κ̃_m.
  - The inequality κ̃_blk ≤ C κ̃_m is proved here only in the three regimes of Theorem 3.9(iii). So 5/8 in κ̃_blk does not in general improve a κ̃_m bound.
  - The Fourier route lifts for free, because |∏f_j − ∏g_j| ≤ Σ|f_j − g_j|. The real-space route does not obviously do so.
  - *Fix:* say this in the abstract and introduction, and state the κ̃_m corollaries only for regimes (a)–(c).
  - *Suggestion:* telescoping inside one block while keeping a complementary Gaussian block appears to bound all proper-subset terms by summand-level κ for arbitrary m. With Lemma 4.3 this also works in the weighted norm for the two smooth terms of a two-group split. If so, open problem 2, for arrays that split into two non-negligible groups, reduces to the Gaussian-free product.

- **M3** (`03_main_results.tex:54–61`; `01_intro.tex:6, 14`): **Proposition 3.5 is presented as new although the introduction attributes the same ceiling to the companion.**
  - With singleton blocks, κ̃_blk = κ̃_m, and the Rademacher computation is unchanged.
  - The k = 1 W₁ rate also overlaps. The companion states W₁ ≤ √8 κ₁^{1/2}, which is sharper than the constant obtained from Lemma 4.1(ii), about 4.55.
  - *Fix:* label these as recalled results, delete the duplicated proofs or state exactly what is new, and add the arXiv identifier to `references.bib`.

# Minor Issues & Notation Discrepancies

- **m1** (`04_proofs.tex:163, 197, 259`): Theorem 3.2(i) and Theorem 3.6 are stated under Assumption 1, where the block variances sum to 1. They are applied to three or two blocks of a larger partition, whose variances sum to less than 1. The proofs use only Θ_b ∈ [c₀, 1], so restate the multilinear bounds for arbitrary independent blocks with ΣΘ_b ≤ 1.
- **m2** (`04_proofs.tex:388`): The dominating inequality is **false on [b_q, 0)**. There F_{Y₁} = 1 − q, so |F − Φ_ε| = 1 − q − Φ_ε(x), which exceeds Φ_ε(x) for small q and x near 0⁻. Add the term 1_{[−1/2,0)} to the majorant. The limit is unaffected.
- **m3** (`03_main_results.tex:36–39`; `01_intro.tex:6`): Remark 3.3 concerns what one upper-bound method yields and does not prove a barrier. The bound for Ĝ′ also needs an estimate on δ_b′ that is not stated. The claim that the root cause is "structural" needs a counterexample or softer wording.
- **m4** (`01_intro.tex:13`): The reverse Hardy–Littlewood inequality is the classical countermonotone bound. Present it as a tool; its application here is the interesting part.
- **m5** (abstract): "Surpass the 1/2 ceiling" should read "1/2 baseline". The ceiling is min(k/4, 1).
- **m6** (`04_proofs.tex:47, 56–66`): The argument allows 36√(2π) ≈ 90.24 in place of 192, which improves the later constants.
- **m7** (`03_main_results.tex:101–103`): Compare Theorem 3.9(ii) with existing non-uniform bounds based on truncated moments, for example Chen–Shao (2001). I did not check whether it follows from them.
- **m8** (`03_main_results.tex:111`): The sentence beginning "more precisely, if a universal constant C₀…" is tangled. State C₀ ≥ C_gauss first, then the numerical bound.
- **m9** (notation): M is used for block size, suprema, M_Δ, M_q and M_b^{(1)}. C₁ has several meanings, L_m collides with L_b, and Δ_kA collides with the Kolmogorov distance.
- **m10** (`CoreLemmas.lean:39, 169`): The comments cite `lem:w_subadditive` and `lem:one_sided_lip_Linf`, which are not manuscript labels. Also, no Lean lemma shows that `rotarPrim` equals ∫₀ˣ w.

# Typos

- **T1** (`04_proofs.tex:390`): The last integral needs a factor 2: 2∫₁^∞ x Φ̄(x/√ε) dx. The O(ε^{3/2}) conclusion is unchanged.
- **T2** (`04_proofs.tex:193`): "Improve the prefactor by 1/2" should be "by a factor of 1/2".
- **T3** (`docs/lit_matrix.md`, `mattner2024` row): ‖∫f‖ should be |∫f|.
- **T4** (`01_intro.tex:8`): Senatov (1980) is named without a bibliography entry.

# Verification Summary

**Proofs.** I checked by hand Lemmas 3.1 and 4.1–4.3, Theorems 3.2, 3.6, 3.7 and 3.9, and Propositions 3.4, 3.5 and 3.8.

**Numerical spot checks:**

| Quantity | Result |
|---|---|
| C₁ in Lemma 4.3 | 3.15237 |
| C_gc | 6.59577 |
| C_sub,2 | 22.596 |
| Lower bound on C_gauss | 1.94519673 |
| Smallest ratio in Lemma 3.1, on a grid | 0.25 |

I also tried rare-jump alternatives with jump size up to 8 for the C_gauss lower bound; none exceeded 1.945.

**Citations.**
- Jonas–Mattner (arXiv:2503.06653) does report that an auxiliary inequality in Senatov's 1980 proof is wrong.
- I confirmed only the abstract-level form of Mattner's Theorem 3.2 (arXiv:2210.04060), not its exact formula.
- I did not consult Bikelis's original theorem.
- I saw the companion preprint only through search excerpts, so its proofs are unchecked.

**Not checked.** I did not build the Lean module, and the Python script is not in the pack.
