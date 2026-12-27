<!-- import-source: referee_report_2026_rotar_kblock.md round=2 pack_hash=f3315697155f7dbd models=gpt-6 -->
<!-- import-source: referee_report_2026-rotar-kblock-phase-transition.md round=2 pack_hash=f3315697155f7dbd models=claude-sonnet-5-6 -->
<!-- import-source: round2_full_review_grok-4.5_2026-rotar-kblock-phase-transition.md round=2 pack_hash=f3315697155f7dbd models=Grok-4.5 -->
<!-- import-source: round2_blind_tier0_claude-sonnet-5-6_2026-rotar-kblock-phase-transition.md round=2 pack_hash=f3315697155f7dbd models=claude-sonnet-5-6 -->
<!-- import-source: round2_blind_tier0_perplexity_2026-rotar-kblock-phase-transition.md round=2 pack_hash=f3315697155f7dbd models=Perplexity -->
<!-- import-source: round2_blind_tier1_grok-4.5_2026-rotar-kblock-phase-transition.md round=2 pack_hash=f3315697155f7dbd models=grok-4.5 -->
<!-- import-source: round2_blind_lean_perplexity_2026-rotar-kblock-phase-transition.md round=2 pack_hash=f3315697155f7dbd models=Perplexity -->
<!-- merged-external-reviews: referee_report_2026_rotar_kblock.md, referee_report_2026-rotar-kblock-phase-transition.md, round2_full_review_grok-4.5_2026-rotar-kblock-phase-transition.md -->

<!-- referee-pack-hash: f3315697155f7dbd -->
<!-- referee-model: gpt-6 -->

# Overall Verdict

**Major Revision.** The manuscript develops a coherent real-space program and contains several potentially substantial results: the \(W_1\) exponent ladder, the unconditional bilinear \(k=2\) remainder estimate, and the \(k=4\) Kolmogorov exponent \(5/8\). The central arguments are plausible and are supported by careful decomposition and auxiliary inequalities, but some sharpness claims and the arbitrary-\(m\) subadditivity argument are not yet documented at the level required for a probability journal. I did not identify a short counterexample that immediately invalidates the principal theorems; the issues below concern proof completeness, quantifier/constant transparency, and the strength of the novelty claims.

# Editor Assessment

The main contribution is not a trivial rescaling of Mattner's convolution inequality. Mattner's 2024 result gives a degree-one convolution estimate in the two Wasserstein distances, which supports the stated \(1/2\) Kolmogorov baseline after the one-block \(W_1\)-to-\(\kappa_1\) estimate. It does not by itself produce the \(W_1\) block ladder, the one-sided-regularity tiling estimate, or the \(k=4\) exponent \(5/8\). The manuscript's distinction between block-level and summand-level functionals is important and correctly prevents the block estimates from being silently advertised as summand-level estimates.

The claimed advances over the companion preprint are internally consistent with the supplied literature matrix: the latter is said to leave the \(W_1\) phase transition, the bilinear remainder estimate, the improved \(k=4\) Kolmogorov bound, and the subadditivity questions open. The manuscript should nevertheless moderate the phrase “sharp” wherever sharpness is established only in the worst-case variance-partition regime \(c_0=1/k\), rather than for every admissible fixed \(c_0\). The theorem's upper bounds hold for all stated \(c_0\), whereas the matching lower-bound examples are specifically given at \(c_0=1/k\).

The paper is a plausible fit for a specialist probability / mathematical statistics journal such as *Theory of Probability and Mathematical Statistics*, provided the proof gaps below are closed and the literature comparison is expanded beyond the supplied matrix. The bibliography includes the relevant Mattner and Jonas–Mattner papers, and the manuscript appropriately avoids using the flagged Senatov (1980) auxiliary inequality as a black box. The discussion should also distinguish more explicitly between (a) a new theorem, (b) a new proof of a known comparison, and (c) a limitation of a particular proof strategy. In particular, the lattice proposition rules out the stated class of pure-\(W_1\) bounds with total degree \(\gamma>1\); it does not rule out every conceivable Wasserstein-based method.

# Major Issues

- **M1** (`manuscript/sections/04_proofs.tex`, proof of Theorem~\ref{thm:W1_kblock_phase}, lower-bound paragraph; pack lines 528–544): The Rademacher-array sharpness argument invokes “the local limit theorem / Berry–Esseen expansion” to assert both \(\kappa_b=\Theta(\ell^{-1/2})\) and \(W_1(S_m/\sqrt m,Z)=\Theta(m^{-1/2})\), but neither implication is proved or tied to a precise theorem with hypotheses and a usable weighted-error conclusion. A uniform Berry–Esseen bound alone does not justify integrating the CDF error over the whole real line with the weight \(w(x)\), because the domain is unbounded and the weight grows linearly in the tails. The lower bound for \(W_1\) also needs a quantitative lattice/continuity-correction argument on a fixed compact interval. **Fix:** add a lemma for standardized Rademacher sums giving the two-sided weighted estimate \(\int w(x)|F_\ell(x)-\Phi_{1/k}(x)|\,dx\asymp\ell^{-1/2}\), with a proof that separates a compact interval (lattice staircase lower bound) from the tails (explicit tail/ moment control), and cite the precise local-limit or Edgeworth result used. Apply the analogous argument to the full sum.

- **M2** (`manuscript/sections/04_proofs.tex`, proof of Theorem~\ref{thm:subadditivity}(ii), final Gaussian shift/scale comparison; pack lines 721–727): The last step asserts that integrating the mean-value estimate gives
  \[
  \int_{\mathbb R}|x|\,\left|\Phi\!\left(\frac{x-\bar\mu}{\bar s}\right)-\Phi(x)\right|\,dx
  \le C''\bigl(|\bar\mu|+1-\bar s^2\bigr),
  \]
  but the argument is only sketched. This is a key step in the claimed zero-log, \(m\)-uniform Lyapunov-dominated inequality, not a cosmetic estimate. In particular, the proof needs to show explicitly how the region \(|x|\le1\) is controlled and how the stated lower bound on \(|t|\) for \(|x|\ge1\) yields an integrable Gaussian-tail majorant uniformly over \(|\bar\mu|\le1/4\), \(\bar s\in[1/\sqrt2,1]\). **Fix:** state a standalone shift/scale lemma with a displayed universal constant (or a fully justified existence proof for \(C''\)), and prove it by splitting \(|x|\le1\) and \(|x|>1\). This would also make the claim “explicit” more auditable.

- **M3** (`manuscript/sections/04_proofs.tex`, proof of Theorem~\ref{thm:W1_kblock_phase}, lower bounds; pack lines 528–544): The local-surgery lower-bound proof uses several asymptotic assertions whose uniformity in fixed \(k\) is essential: the atom mass \(p_0=\Theta(r)\), the separation of the atomic support points, the continuous-part Lipschitz constant \(\Lambda_k\), and the proper-subset remainder \(O(r^5)\). The text gives useful bounds for \(p_0\) and \(\sigma_r\), but it does not explicitly verify that the selected interval of length \(\ell_k(r)=c'_k r\) lies on the appropriate side of the jump without encountering another atom, nor does it write the constants in the \(O(r^5)\) estimate uniformly for every proper subset. **Fix:** add a short quantitative lemma for each fixed \(k\in\{1,2,3\}\), explicitly stating the separation and density bounds and the resulting lower bound \(\|F_{R_k}\|_{L^1}\ge c_k r^{k+1}\); then bound the sum of all proper-subset terms by \(C_k r^5\). This makes the claimed \(\Theta(r^{k+1})\) conclusion fully checkable.

- **M4** (`manuscript/sections/04_proofs.tex`, proof of Proposition~\ref{prop:lattice_nogo}; pack lines 627–630): The assertion \(W_1(P_h,Q_b)=\Omega(h)\) is justified only by saying that \(F_{P_h}\) is constant on each lattice interval. Constancy alone does not give a uniform lower bound on the integrated discrepancy: the Gaussian CDF could, in principle, vary very little on intervals far in the tails. The intended argument is sound on a fixed compact interval where the Gaussian density is bounded below, but that quantitative restriction is not stated. **Fix:** restrict to a fixed interval such as \([-a,a]\), choose all complete lattice cells inside it, use a positive lower bound for the Gaussian density there, and integrate the distance between a constant and the increasing Gaussian CDF on each cell. This yields a concrete \(c(a,k)h\) lower bound.

- **M5** (`manuscript/sections/04_proofs.tex`, proof of Theorem~\ref{thm:subadditivity}(ii), Bikelis step; pack lines 709–720): The use of Bikelis's non-uniform theorem is central and appears compatible with the stated independent, centered, unit-total-variance truncated array. However, the manuscript should quote the exact version being used, including its normalization and whether the bound is in \((1+|u|)^{-3}\) or \((1+|u|^3)^{-1}\), and then map every hypothesis to \(\tilde Z_j\). These two denominators are comparable up to constants but are not literally identical. The bibliography/ledger currently gives only a compressed paraphrase. **Fix:** reproduce the precise theorem statement (or a precise citation and equation number), define the constant convention, and show the normalization from the source's notation to \(\sum_j\operatorname{Var}(\tilde Z_j)=1\). Do not rely on the ledger's paraphrase as a substitute for the cited theorem.

- **M6** (`manuscript/sections/03_main_results.tex`, Theorem~\ref{thm:W1_kblock_phase}; pack lines 262–272; and abstract): The upper exponent is proved for every \(c_0\in(0,1/k]\), but the lower-bound sharpness statement fixes \(c_0=1/k\). The abstract's “matching lower bounds show that these block-level exponents cannot be improved” is defensible as a worst-case statement over the full class, but a reader could interpret it as sharpness for each fixed \(c_0\). **Fix:** explicitly say “sharp uniformly over the admissible class (already for \(c_0=1/k\))” in the abstract and theorem discussion, and avoid suggesting fixed-\(c_0\) optimality unless it is separately proved.

# Minor Issues & Notation Discrepancies

- **m1** (`manuscript/sections/04_proofs.tex`, proof of Theorem~\ref{thm:k4_kolmogorov}; pack lines 606–623): The smoothing inequality is derived with \(u=2h\) and a numerical probability difference stated to exceed \(0.90\). Give the actual value or a simple rigorous lower bound for \(\mathbb P(|Z|\le2)-\mathbb P(|Z|>2)\), and make clear that the resulting constants \(C_1,C_2\) are independent of the distribution \(F\) and of \(h\).

- **m2** (`manuscript/sections/04_proofs.tex`, Lemma~\ref{lem:proper_subsets}; pack lines 445–455): The \(L^1\) Taylor estimate uses \(\int \sup_{|t|\le1}|q''(x-t)|\,dx\le C(c_0)\). This is true for Gaussian densities, but the dependence on the variance lower bound should be displayed or referenced to a short Gaussian derivative estimate. The \(L^\infty\) and \(L^1\) constants are described as explicitly computable without actually being written down.

- **m3** (`manuscript/sections/04_proofs.tex`, proof of Theorem~\ref{thm:k2_bilinear_key}; pack lines 573–600): The tile bookkeeping is intricate. Add one sentence justifying the endpoint-overlap convention for the closed intervals and the multiplicity-three bound for the enlarged tiles \(J_l\). Also define \(\mathcal S\) before the weighted-overlap inequality or state directly that it applies to \(\mathcal S=\mathcal M\) and \(\mathcal S=\mathcal T\).

- **m4** (`manuscript/sections/02_setup.tex`, definition of \(W_1\); pack lines 185–188): The definition is stated for \(U,V\in L^1\), which is correct on the real line, but the manuscript should mention the standard identity with the optimal \(L^1\) quantile coupling when it first uses Vallender's identity. This will make the integrability requirement and the role of finite first moments transparent.

- **m5** (`docs/notation.md` versus manuscript): The notation dictionary describes \(C_{\mathrm{gauss}}\) as a supremum with \(\theta_1+\theta_2=1\), while Lemma~\ref{lem:gauss_contraction} is stated for \(\theta_1+\theta_2\le1\). These are compatible because the lemma's constant is scale-invariant and the lower-bound definition is the unit-total-variance case, but add this distinction to the dictionary.

- **m6** (`docs/proof_map.md`, claims ledger; pack lines 842–867): The status “referee-reviewed” is not a mathematical verification status and is difficult to audit without a dated review record or reviewer identifier. Consider replacing it with a neutral status such as “proof written; external review pending/received” and record the review round separately.

- **m7** (`manuscript/main.tex`, AI disclosure; pack lines 90–92): The disclosure correctly says Lean checks only seven auxiliary real-variable lemmas and does not formalize the probabilistic proofs. Keep this qualification prominent; do not describe the main theorems as Lean-verified elsewhere in the paper or its metadata.

# Typos

- **T1** (`manuscript/main.tex`, title/abstract metadata; PDF pages 1–2): The PDF extraction shows several encoding artefacts (for example, “nite”, “dier-”, and “BerryEsseen”). These appear to be extraction/font-encoding artefacts rather than source-level spelling errors, but the final production PDF should be checked for correct glyph rendering.
- **T2** (`manuscript/sections/03_main_results.tex`, Theorem~\ref{thm:subadditivity}; pack lines 351–355): Use consistent wording for “sharp Gaussian contraction constant” and “universal subadditivity constant”; \(C_{\mathrm{gauss}}\) is a lower bound on any admissible \(C_0\), not itself shown to be the optimal universal subadditivity constant.

# Verification Summary

I read the external referee pack and cross-checked the supplied 20-page PDF against the line-numbered manuscript excerpts. I inspected the setup, main theorem statements, the proof of the \(W_1\) block ladder, the one-sided interpolation lemma, the proper-subset estimate, the bilinear \(k=2\) tiling proof, the \(k=4\) smoothing/Stieltjes argument, the lattice construction, the four parts of the subadditivity theorem, the notation dictionary, proof map, literature matrix, bibliography, and the Lean sources.

The elementary weight inequalities and the algebraic exponent-balancing lemmas are represented in the supplied Lean source. The proof map correctly records that the seven zero-`sorry` Lean declarations cover auxiliary deterministic inequalities and scalar balancing steps only; `Statements.lean` is empty, and none of the probabilistic or measure-theoretic main proofs is formalized. The recorded Python checks are supporting numerical checks, not proofs.

Spot checks found the main constants and exponents internally consistent at the displayed algebraic steps: the \(k=2\) \(W_1\) exponent \(3/4\), the \(k=3\) linear remainder prefactor \(48\), the bilinear geometric-mean exponent \(1/4\), and the \(k=4\) smoothing balance \(h=\tilde\kappa_{m,\mathrm{blk}}^{5/8}\) leading to exponent \(5/8\). The \(C_{\mathrm{sub},2}=C_{\mathrm{gc}}+16<22.60\) arithmetic is consistent with the displayed \(C_{\mathrm{gc}}<6.60\). The lower-bound constant \(1.9451967\ldots\) is reproduced algebraically in the manuscript, but its limiting argument should remain clearly identified as an analytic asymptotic construction rather than a numerical proof.

The bibliography entries for Mattner (2024) and Jonas–Mattner (2025) are consistent with the journal records located during this review. The manuscript's characterization of their scope is broadly accurate: Mattner's result supplies a degree-one two-factor convolution inequality, while Jonas–Mattner concerns i.i.d. summands with moments of order \(r\in(2,3]\). I did not independently verify every bibliographic field or every theorem attribution in the bibliography. The Bikelis theorem statement should be checked directly against the original source as requested in M5.

**Recommendation:** retain the main architecture, but do not submit the current version as final until M1–M5 are addressed. The sharpness arguments and the Lyapunov-dominated subadditivity theorem are important to the paper's headline claims and need complete, source-verifiable proofs.

---

## Additional External Review (`referee_report_2026-rotar-kblock-phase-transition.md`)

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

---

## Additional External Review (`round2_full_review_grok-4.5_2026-rotar-kblock-phase-transition.md`)

<!-- referee-round: 2 -->
<!-- referee-pack-hash: f3315697155f7dbd -->
<!-- referee-model: Grok-4.5 -->

# External Referee Report — Round 2 (`Grok-4.5`)

_(Transcribed verbatim from `Phản Biện Và Lưu File Markdown.pdf`.)_

# Overall Verdict

**Minor Revision.** The manuscript is a substantial, carefully engineered advance on the companion paper, delivering the first sharp-exponent $W_1$ ladder with early linear saturation at $k = 3$, an unconditional zero-log bilinear Kolmogorov bound at $k = 2$, a genuine crossing of the $1/2$ ceiling at $k = 4$ (exponent $5/8$), and a non-trivial subadditivity theory with an explicit analytic lower bound $C_0 > 1.945$. The real-space finite-difference + reverse Hardy--Littlewood route is correctly executed and demonstrably superior to the Fourier/$L^2$-Plancherel barrier recorded in Remark 3.3. A small number of constant-tracking and measurability justifications need tightening, and the open arbitrary-$m$ lift should be more prominently flagged as a limitation; none of these issues threatens the main theorems.

# Editor Assessment

Novelty relative to the literature matrix and the companion `tran2026sharp` is genuine: the $W_1$ phase transition $\min((k+1)/4, 1)$ with matching lower bounds, the early saturation at $k = 3$ with explicit prefactor $48$, the unconditional geometric-mean bilinear bound, and the $5/8$ Kolmogorov bound at $k = 4$ are not corollaries of Mattner's convolution inequality, classical ideal-metric theory, or the Fourier smoothing used in the companion paper. The lattice no-go (Prop. 3.8) cleanly explains why pure $W_1$-chaining cannot beat exponent $1/2$. Venue fit is excellent for *Theory Probab. Math. Statist.*, *Ann. Probab.*, or *Probab. Theory Related Fields*. Overclaiming is minimal; the abstract and introduction correctly distinguish sharp exponents from sharp constants and block-level from summand-level functionals. The only mild overclaim is the implicit suggestion that the three-regime lift is close to a full solution; the unconstrained lift remains open and should be stated more bluntly.

# Major Issues

- **M1** (`sections/04_proofs.tex` / Thm. 3.2(i), $k = 3$ remainder): The constant $48$ in $\|F_{R_3}\|_{L^1} \le 48 \prod (\max(4L_b^2, 1)\kappa_b)^{1/3}$ is obtained by chaining the reverse HL inequality, the $1/4$-primitive bound, and Hölder, but the precise origin of the numerical factor $48$ is not expanded in the extracted proof fragment. Fix: insert the intermediate inequality after (6) that produces the factor $48$.
- **M2** (`sections/04_proofs.tex` / Lemma 4.1(ii) global $L^\infty$ bound): The reduction "shift the ramp toward the origin only decreases the integral" is correct for the lower bound on $\kappa$, but the argument that one may assume $-H_n \le x_n \le 0$ without losing the worst-case constant needs a short justification that the weight $w$ is radially increasing. Fix: add one sentence invoking the radial monotonicity of $w$ on $[0, \infty)$.
- **M3** (Thm. 3.9(iii)): The three-regime lift is correctly stated, yet the abstract and introduction still give the impression that the block-to-summand transfer is essentially settled. Fix: add a one-sentence open-problem paragraph flagging the unconstrained arbitrary-$m$ lift.

# Minor Issues & Notation Discrepancies

- **m1** (`sections/03_main_results.tex:29`): Add a parenthetical reminder that $L_b \le (2\pi c_0)^{-1/2}$ to help the reader track the dependence on $c_0$.
- **m2** (`sections/02_setup.tex:24` and Tonelli bound (1)): Short justification via $|F_U - F_V| \le \mathbb{P}(U > x) + \mathbb{P}(V > x)$ is correct.
- **m3** (Lean / `CoreLemmas.lean`): The seven zero-`sorry` lemmas correctly cover the weight inequalities and the five algebraic balancing steps; keep the disclosure in Acknowledgments.
- **m4** (`docs/lit_matrix.md` / Mattner 2024): Citation of Thm. 3.2 and Lem. 4.5 is precise.

# Typos

- **T1** (`sections/01_intro.tex:6`): Standardize "Bergström".
- **T2** (`sections/03_main_results.tex:table`): Table caption is accurate; $k = 3$ interval `[1/2, 3/4] (open)` could be kept compact.

# Verification Summary

Line-by-line check of Lemma 3.1, Lemma 4.1, Theorem 3.2, Theorem 3.6, Theorem 3.7, Proposition 3.8, and Theorem 3.9 completed. No missing prior work that would render the main results trivial was found. The paper is ready for publication after M1--M3 are addressed.

# Blind Proof Reconstruction Notes

### From `round2_blind_tier0_claude-sonnet-5-6_2026-rotar-kblock-phase-transition.md`

<!-- referee-round: 2 -->
<!-- referee-pack-hash: f3315697155f7dbd -->
<!-- referee-strip-version: 2 -->
<!-- blind-model: claude-sonnet-5-6 -->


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

### From `round2_blind_tier0_perplexity_2026-rotar-kblock-phase-transition.md`

<!-- referee-round: 2 -->
<!-- referee-pack-hash: f3315697155f7dbd -->
<!-- referee-strip-version: 2 -->
<!-- blind-model: Perplexity -->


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

### From `round2_blind_tier1_grok-4.5_2026-rotar-kblock-phase-transition.md`

<!-- referee-round: 2 -->
<!-- referee-pack-hash: f3315697155f7dbd -->
<!-- referee-strip-version: 2 -->
<!-- blind-model: grok-4.5 -->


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

### From `round2_blind_lean_perplexity_2026-rotar-kblock-phase-transition.md`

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
