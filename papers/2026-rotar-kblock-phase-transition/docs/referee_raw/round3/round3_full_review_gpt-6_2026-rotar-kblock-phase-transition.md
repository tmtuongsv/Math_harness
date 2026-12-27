<!-- referee-round: 3 -->
<!-- referee-pack-hash: c93cf18bc706b257 -->
<!-- referee-model: gpt-6 -->

# External Referee Report — Round 3 (`gpt-6`)

**Manuscript:** `2026-rotar-kblock-phase-transition`  
**Review basis:** Round 3 referee pack, manuscript source, notation dictionary, proof map/claims ledger, literature matrix, bibliography, and supplied 24-page PDF.  
**Review date:** 27 December 2026.

# Overall Verdict

**Minor Revision.**

The manuscript develops a coherent and potentially publishable collection of real-space bounds for the truncated Rotar functional. The central ideas—quantile-coupling finite differences, the weighted rearrangement estimate, the unconditional two-block Kolmogorov remainder estimate, and the recursive smoothing argument—fit together logically, and the principal exponent arithmetic is consistent on inspection. I did not find a decisive counterexample to the stated main inequalities in the supplied material. I do, however, require correction of a false asymptotic sign in the lattice construction, clarification of a few proof and scope issues, and tighter synchronization of the notation and verification claims before acceptance.

# Editor Assessment

## Novelty and relation to prior work

The paper's claimed advance is not simply another Berry–Esseen estimate. Its principal contribution is the use of the block-level functional
\[
\widetilde\kappa_{m,\mathrm{blk}}=\sum_{b=1}^k\kappa_1(U_b,G_b)
\]
to obtain a \(W_1\) exponent ladder \(\min((k+1)/4,1)\), together with an unconditional bilinear \(k=2\) Kolmogorov remainder estimate and a recursive family of Kolmogorov exponents tending to one. The manuscript also addresses the nontrivial distinction between this block-level functional and the summand-level quantity \(\widetilde\kappa_m\). This distinction is mathematically important and is generally handled responsibly: the paper does not claim an unrestricted, arbitrary-\(m\) block lift.

The cited Mattner convolution inequality is a relevant baseline, not an immediate proof of the new bilinear estimate. Mattner's published result is indeed a convolution inequality for two arbitrary laws against two Lipschitz laws, homogeneous in the relevant Wasserstein distances; the manuscript correctly distinguishes the stochastic-ordering hypothesis attached to the geometric-mean variant. See Mattner's published article and the journal's abstract:
- https://doi.org/10.1090/tpms/1217
- https://probability.knu.ua/tims/index.php?article-detail=1&num=3&volume=111

The bibliography also includes the classical Rotar, Zolotarev, Senatov, Vallender, Bikelis, and related Berry–Esseen/Stein references relevant to the stated scope. The supplied literature matrix is useful, but it is not itself an exhaustive literature review. Before submission, the authors should independently search the more recent literature on non-classical CLTs with only second moments, weak-metric convolution inequalities, and real-space normal approximation. In particular, the manuscript should avoid implying that all competing approaches require a third moment: some truncated-moment and zero-bias formulations use weaker hypotheses or alternative controls. The present text partly acknowledges this, but the comparison should be made precise.

## Triviality and rescaling check

The main \(W_1\) phase transition does not appear to be a trivial rescaling of Mattner's theorem or of a standard ideal-metric inequality. The truncated Rotar weight has mixed homogeneity, and the manuscript explicitly treats the loss of exact ideal-metric subadditivity. The \(k=2\) geometric-mean estimate and the \(k\ge4\) recursive Kolmogorov bounds require additional real-space arguments beyond the cited baseline.

The three-regime transfer theorem is appropriately narrower than an unrestricted summand-level result. The abstract and introduction should continue to make this qualification prominent.

## Venue fit and presentation

The subject is appropriate for a specialist probability/statistics journal. The manuscript is technically dense but has a recognizable structure. The paper would benefit from a short theorem-dependency diagram or a one-page proof-roadmap table, because the main conclusions depend on several different mechanisms and on the distinction between block-level and summand-level functionals.

# Major Issues

**No fatal mathematical error identified in the supplied version.** The following items should nevertheless be addressed before acceptance.

- **M1 — Scope of the main conclusions (main.tex, abstract; `sections/01_intro.tex`, lines 6 and 11–15).** The \(W_1\) and Kolmogorov phase-transition theorems are first proved in \(\widetilde\kappa_{m,\mathrm{blk}}\), not directly in \(\widetilde\kappa_m\). The manuscript does state this, but several high-level phrases such as “without ... Feller assumptions” can be read too broadly when the reader reaches the transfer results. The arbitrary-\(m\) transfer is only established in the three listed regimes; outside them, the universal lift is open. **Required fix:** retain an explicit “block-level” qualifier whenever stating the phase transitions in the abstract and introduction, and state in the abstract that the summand-level corollaries are available only in the three transfer regimes.

- **M2 — Global ramp localization in the one-sided interpolation lemma (04_proofs.tex, proof of Lemma `one_sided_lip`, part (ii)).** The proof uses the assertion that the one-sided ramp integral can be reduced, by translation toward the origin and reflection, to a ramp starting in \([-H,H]\), and then minimizes a quadratic integral on the normalized interval \(a\in[-1,0]\). This reduction is plausible, but the current wording does not explicitly cover the cases where the ramp interval is wholly to the right of the origin or wholly to the left before reflection. Since the lemma is used in the \(W_1\) bound, the reduction should be written as a short separate argument. **Required fix:** for a rightward ramp \([a,a+H]\), distinguish \(a>0\), \(a<-H\), and \(-H\le a\le0\); use evenness/reflection in the first case and translate the second case right until its right endpoint is zero. Then state explicitly that the weighted ramp integral cannot increase under these operations because \(w\) is nondecreasing in \(|x|\). This makes the minimization step auditable.

- **M3 — Independent verification of the recursive smoothing argument (04_proofs.tex, proof of Theorem `thm:k4_kolmogorov`, equations `rk_smooth` and `rk_induction`).** The induction is structurally sound: the proper-subset terms are linear in the total block functional, the smoothed full remainder is controlled by the \(L^1\) bound for \(R_3\), the induction hypothesis for \(R'_{j-3}\), and \(\|g_h'\|_1\asymp h^{-1}\); balancing gives \(e_j=(1+e_{j-3})/2\). However, this argument is one of the paper's most delicate points. **Required fix:** state explicitly that the induction hypothesis applies to the subcollection \(U_4,\ldots,U_j\), whose variances still lie in \([c_0,1]\) and whose total variance is at most one; also spell out the zero-total-mass Stieltjes integration-by-parts identity and the boundary limit in a standalone displayed lemma. This is especially important because \(F_{R'_{j-3}}\) is the CDF of a signed measure, not a probability distribution function.

# Minor Issues & Notation Discrepancies

- **m1 — Sheppard-correction sign (`04_proofs.tex`, proof of Proposition `prop:lattice_nogo`, line 329).** The text says that rounding a Gaussian onto \(h\mathbb Z\) “increases the variance” by \(+h^2/12+O(h^4)\), and consequently writes
  \[
  \sigma_h^2=\frac1k-\frac{h^2}{12}+O(h^4).
  \]
  For nearest-cell rounding of a smooth density, the usual Sheppard correction has the opposite sign for the rounded variance:
  \[
  \operatorname{Var}(\operatorname{round}_h X)
  =\sigma^2-\frac{h^2}{12}+o(h^2)
  \]
  (under the usual smoothness/decay conditions). Thus matching the rounded variance to \(1/k\) requires \(\sigma_h^2=1/k+h^2/12+o(h^2)\), not the displayed minus sign. The argument only needs \(\sigma_h^2=1/k+O(h^2)\), so the construction and the \(O(h)\) conclusions appear repairable without changing the proposition. Correct the sign and cite or derive the applicable expansion.

- **m2 — Definition of the \(C_{\mathrm{gauss}}\) lower-bound sequence (`sections/02_setup.tex` and `04_proofs.tex`, part (iv)).** The construction uses an iterated limit \(q\to0\) followed by \(\varepsilon\to0\). The order of limits is correctly stated in the proof and should also be mentioned when summarizing the numerical lower bound \(1.9451967\). It is a limiting lower bound for the supremum, not a maximizer known to be attained by a fixed pair of laws.

- **m3 — Lyapunov-dominated regime in the notation dictionary (`docs/notation.md`).** The dictionary summarizes \(K_{\mathrm{Lyap}}\) using a global-looking inequality \(\sum\theta_j^{3/2}\le K_{\mathrm{Lyap}}\sum\kappa_1\), whereas Theorem `thm:subadditivity`(iii)(b) requires the condition block by block:
  \[
  \sum_{j\in I_b}\theta_j^{3/2}
  \le K_{\mathrm{Lyap}}\sum_{j\in I_b}\kappa_1(Y_j,G_j)
  \quad\text{for each }b.
  \]
  Record the blockwise condition in the dictionary to avoid accidentally weakening the hypothesis.

- **m4 — Terminology “Feller sub-block” (`sections/03_main_results.tex`, Theorem `thm:subadditivity`(iii)(c), and proof).** The manuscript uses “Feller sub-block” for a subcollection with a positive lower bound on its aggregate variance and a Lyapunov-domination condition. Since “Feller” often refers to a maximal-summand negligibility condition, define the term locally or replace it with “Lyapunov-dominated sub-block” to avoid confusion.

- **m5 — Numerical Gaussian contraction constant (`04_proofs.tex`, Lemma `lem:gauss_contraction`).** The proof reports \(C_{\mathrm{gc},1}\approx3.1524\) and \(C_{\mathrm{gc}}<6.60\). Since the theorem uses an explicit universal constant, provide a reproducible analytic upper estimate for the integral defining \(C_{\mathrm{gc},1}\), or clearly label the decimal as a numerical evaluation and give a simple rigorous bound sufficient to establish \(C_{\mathrm{gc},1}<6.60\).

- **m6 — “Sharp” terminology.** The paper correctly distinguishes sharp exponent from sharp constant, but the word “sharp” in headings and the abstract should consistently refer to the exponent, not the prefactor. The \(k=1\) \(W_1\) exponent is recalled from the companion paper, while the new block-level lower-bound constructions establish sharpness for the stated block class.

- **m7 — Lean alignment.** The proof map correctly says that `Statements.lean` is empty and that the ten Lean declarations concern auxiliary real-variable or algebraic lemmas. The main probability/measure-theoretic proofs are not formalized. Keep this limitation adjacent to any claim that the Lean module has “zero problems”; the latter is not a formal verification of the main theorems.

# Typos

- **T1 (`sections/02_setup.tex`, definition of \(\overline\Phi\)).** The prose calls \(\overline\Phi\) the “upper tail”; use the conventional notation consistently in all later formulas and ensure no occurrence is accidentally typeset as \(\Phi\).
- **T2 (`sections/03_main_results.tex`, Theorem `thm:k4_kolmogorov`).** The sequence lists \(e_5=e_6=3/4\), \(e_7=13/16\), \(e_8=e_9=7/8\). The abstract lists \(e_8=7/8\) and omits \(e_9\); this is not an error, but a consistent sample sequence would improve readability.
- **T3 (PDF typography).** The extracted PDF text shows encoding artefacts in some symbols and hyphenation. Inspect the rendered PDF to ensure the final distributed version has correct mathematical glyphs and no broken ligatures.

# Verification Summary

## Mathematical checks performed

1. Checked the standing assumptions: independent, centered summands with strictly positive finite variances; normalization; the \(k\)-block variance lower bound; and the finite-second-moment integrability used for \(\kappa_1\), \(W_1\), and the CDF-difference integrals.
2. Checked the primitive \(W\), its piecewise formula, the weight inequality, and the sharp \(1/4\) lower bound at the stated equality configuration.
3. Checked the quantile-coupling finite-difference representation for the signed remainder and the use of Tonelli and Hölder in the survival-function estimate. The layer-cake identity \(\int_0^\infty p_b(t)^r\,dt=r\int_0^1u^{r-1}f_b(u)\,du\) is consistent.
4. Checked the exponent arithmetic in the \(W_1\) ladder: \(k=2\) gives \(3/4\), and \(k\ge3\) gives linear saturation. The AM–GM conversion from blockwise products to the sum of block functionals is consistent.
5. Checked the stated recursive Kolmogorov exponents:
   \[
   e_1=\tfrac14,\quad e_2=e_3=\tfrac12,\quad
   e_k=\frac{1+e_{k-3}}2,
   \]
   giving \(e_4=5/8\), \(e_5=e_6=3/4\), \(e_7=13/16\), and \(e_8=e_9=7/8\).
6. Checked the two-summand subadditivity decomposition and the constants \(C_{\mathrm{sub},2}=C_{\mathrm{gc}}+16<22.60\), conditional on the stated Gaussian contraction estimate.
7. Checked the scale factors in the block lift: the rescaling inequality \(w(x/\sqrt{\Theta})\le\Theta^{-1}w(x)\) for \(0<\Theta\le1\) yields the displayed \(\Theta^{-3/2}\) factor for the rescaled functional.
8. Checked the limiting ratio used for the lower bound on \(C_{\mathrm{gauss}}\). The iterated-limit structure and the final expression \(1+2\int_0^\infty w(x)x\phi(x)\,dx\) are consistent with the displayed numerator and denominator expansions.
9. Checked the lattice argument's jump mechanism and its use to rule out a uniform pure-\(W_1\) convolution inequality of total degree greater than one. The Sheppard-correction sign should be corrected, but the required \(O(h^2)\) variance matching remains available.

## Citations, ledgers, and formalization

- The bibliography entries used most centrally—Mattner (2024), Bikelis (1966), Vallender (1974), and the companion preprint—are represented in the attribution ledger.
- The proof map is unusually candid about formalization scope. The ten zero-`sorryAx` Lean declarations prove auxiliary deterministic facts and balancing identities; they do not formalize the probabilistic theorems.
- The claims ledger marks the principal results as proved and referee-reviewed. That status should be understood as a project-ledger status, not as a substitute for the present independent review or for formal verification of the measure-theoretic arguments.
- The supplied material does not include the actual Python script or its execution environment, so the recorded `PASS` status could not be independently reproduced here. Likewise, the full external source texts for every bibliographic entry were not supplied; this report checks the manuscript's stated attributions and the principal Mattner reference, not every theorem locator against every publisher PDF.

## Final recommendation

**Minor Revision.** The core results are promising and the principal proof architecture is coherent. Correct the Sheppard-correction sign, make the ramp-localization and signed-measure smoothing steps fully explicit, and synchronize the regime terminology and notation dictionary. Subject to those revisions and a final literature/attribution pass, the manuscript would be suitable for a positive editorial decision.
