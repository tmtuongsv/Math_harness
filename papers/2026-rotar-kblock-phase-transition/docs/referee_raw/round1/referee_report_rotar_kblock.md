<!-- referee-pack-hash: 239d3fa9c0f04479 -->
<!-- referee-model: gpt-6 -->

# Overall Verdict

**Major Revision.** The manuscript contains a coherent and potentially interesting real-space approach, and several central exponent balances are internally consistent. However, the current submission does not yet justify all of its strongest claims at the level expected for a probability journal: some arguments are compressed precisely where uniformity and sharpness matter, the block-to-summand comparison is not fully auditable from the stated hypotheses, and the formalization/verification ledger risks suggesting broader verification than was actually performed. I would not recommend acceptance until the proof details and scope of the claims are tightened.

# Editor Assessment

## Novelty and positioning

The most promising contribution is not the general use of a truncated difference functional, which belongs to the Rotar/non-classical CLT tradition, but the proposed **block-count-dependent Wasserstein exponent ladder** and the physical-space treatment of the signed convolution remainder. The \(k=2\) bilinear Kolmogorov estimate and the \(k=4\), \(5/8\)-exponent result are also potentially meaningful if the tiling and smoothing arguments withstand a fully quantified audit.

The manuscript appropriately distinguishes sharp exponents from sharp constants and acknowledges open Kolmogorov exponents for \(k=3,4\). That restraint should be preserved. The title/abstract nevertheless use strong language such as “complete,” “sharp,” “breakthrough,” and “improved.” These words should be tied to exactly the parameter class and notion of sharpness proved. In particular:
- The Wasserstein lower bounds establish sharpness for the stated block-level functional and specified block regimes; they do not establish sharpness of the constants.
- The \(k=4\) Kolmogorov result is an upper bound with exponent \(5/8\), not a determination of the optimal exponent.
- The block-level results do not automatically imply corresponding summand-level results without one of the additional hypotheses in Theorem 3.8(iii).

The paper is not obviously a trivial rescaling of Mattner's convolution inequality: the \(W_1\) ladder and the real-space remainder estimates use different information. However, the baseline Kolmogorov proposition is indeed a direct application of Mattner after the one-block \(W_1\)-to-\(\kappa\) estimate. The manuscript should keep that part clearly labelled as a baseline/corollary rather than presenting it as an independent novelty.

## Literature and venue fit

The cited backbone—Rotar, Zolotarev, Vallender, Lieb–Loss, Bikelis, Mattner, and Jonas–Mattner—is relevant. The literature matrix in the referee pack is useful but is not a substitute for a complete literature review. In particular, the paper should explain more carefully how its particular truncated weight compares with the “truncated difference pseudomoments” and Kantorovich/Zolotarev-type quantities in the older non-classical CLT literature. A reader should not have to infer that distinction from the bibliography.

A specialist probability/statistics journal is a plausible target only after the main proofs are made independently checkable. At present, the 15-page presentation is too compressed for several technically delicate arguments, especially the lower-bound construction, the tiling tail estimate, and the multi-summand truncation argument.

# Major Issues

- **M1 (Theorem 3.8(ii), pp. 13–14: truncation and Bikelis step).** The proof is the least transparent part of the manuscript. It truncates each \(Y_j\), controls the weighted \(L^1\) distance between the original and truncated sums, recentres and rescales, and then invokes Bikelis. Several constants and inequalities are compressed into prose/OCR-dense displays (in particular the bounds for \(\mathbb E[\bar S^2\mathbf 1_E]\), \(1-\bar\sigma^2\), and \(\sum_j\mathbb E|Z_j|^3\)). These are the exact points on which the claimed universal, \(m\)-independent constant depends. Please write each estimate separately, state the Bikelis theorem in the precise form used, verify its hypotheses for the \(Z_j\), and track all constants. Also clarify that \(\bar\sigma\) denotes the standard deviation, not the variance: the current notation alternates between \(\bar\sigma^2=\operatorname{Var}(\bar S)\) and expressions that appear to use \(\bar\sigma\) as a variance.

- **M2 (Theorem 3.8(iii)(b), p. 14: scaling in the Lyapunov-dominated block lift).** The rescaling \(U_b/\sqrt{\Theta_b}\) changes the truncated functional non-homogeneously because \(w\) has two different homogeneity regimes. The displayed comparison involving \(\tilde\kappa_b^{\rm rescaled}\), the factor \(\Theta_b^{-3/2}\), and \(\sum_{j\in I_b}\theta_j^{3/2}\) is not sufficiently unpacked to verify the final \(\Theta_b\)-dependence. Please derive the exact change-of-variables identity for each summand:
  \[
  \kappa_1(Y_j/\sqrt{\Theta_b},G_j/\sqrt{\Theta_b})
  =\Theta_b^{-1/2}\int w(x/\sqrt{\Theta_b})|D_j(x)|\,dx,
  \]
  and then show explicitly how the inequality \(w(x/\sqrt{\Theta_b})\) is compared with \(w(x)\), including the direction of the inequality and all powers of \(\Theta_b\). This is central to the advertised uniform lift.

- **M3 (Theorem 3.5, pp. 10–11: outer-tile estimate).** The bilinear bound depends on a uniform summation over infinitely many tiles. The proof uses both a mid-range estimate based on \(\sum_l w_l A_l\le 3\kappa_1\) and a tail estimate based on Gaussian unimodality. The overlap count, the exact lower bounds on \(w_l\), and the estimate for \(\sum_{l\in\mathcal T}L_1(l)\) should be stated with endpoint conventions and a separate derivation for positive and negative tiles. As written, the proof is plausible but not sufficiently robust to audit the “zero-log” claim. In particular, the displayed tile family \(l\ge2\) and \(l\le-3\) should be reconciled explicitly with the core interval and the three-tile enlargement used in \(A_l\).

- **M4 (Theorem 3.2(ii), pp. 9–10: matching lower bound).** The local-surgery construction is ingenious, but the proof that the atomic jump survives the continuous terms needs a more formal signed-measure decomposition. The statement that every \(j\ge1\) term has density bounded by \(p_0^{k-1}L_1\) should account explicitly for the binomial coefficients and the sum over \(j\); these do not change the order, but they do change the constants. More importantly, the assertion that the continuous part has Lipschitz constant \(O(r^{k-1})\) and hence leaves an interval of length \(\Theta(r)\) on which the remainder CDF stays above \(a_k/4\) should be written as a lemma with constants uniform over the fixed values \(k=1,2,3\). The present \(\Theta\)-notation hides the exact separation needed to rule out cancellation by the continuous part.

- **M5 (Theorem 3.2(i), pp. 8–9: rearrangement argument and quantifiers).** The quantile-coupling/reverse-rearrangement route is the core of the paper. The proof should explicitly establish that the quantile couplings can be chosen independently on an enlarged product probability space, that the relevant rearrangements are measurable, and that all layer-cake identities are valid even when the coupling difference has atoms or a non-strict distribution. Tonelli handles nonnegative integrands, but the existence and properties of the equimeasurable rearrangement \(f_b\) should be stated rather than assumed. Also distinguish clearly the integer \(k\) used as the number of blocks from the exponent \(k\) in the general layer-cake identity.

- **M6 (Lean alignment / proof ledger, referee pack pp. 1–2 and Lean listing).** The export records seven Lean declarations without `sorryAx`, but these are algebraic/parameter-balancing core lemmas. They do **not** formalize the main probability arguments: quantile coupling, reverse Hardy–Littlewood rearrangement, the \(k\)-fold remainder estimate, the bilinear tiling argument, Gaussian smoothing, Bikelis truncation, or the lower-bound constructions. The proof map does say that the full Tier 3 formalization is deferred, but phrases such as “Blind Pass,” “proved,” and “Lean alignment” could still be read too broadly. Please label the Lean result consistently as verification of selected Tier 2 scalar lemmas only, and do not let it function as evidence that the main analytic theorems have been formally verified.

- **M7 (Theorem 3.8(iv), pp. 14: lower bound for the universal subadditivity constant).** The two-limit construction and its tail decomposition are delicate. The proof invokes DCT on a moving interval \((-\infty,M_q]\), then separately controls the positive tail. Please provide a single explicit dominating function (or a compact truncation plus a uniform tail lemma) and make the order of limits \(q\to0\), then \(\varepsilon\to0\), unambiguous throughout. Also check the displayed Gaussian integral identity for the numerical value \(1.9451967\) at full precision and state whether the decimal is rounded down. The current argument may be correct, but the uniform-integrability justification is too compressed for a claimed analytic lower bound.

# Minor Issues & Notation Discrepancies

- **m1 (Setup, p. 3):** The condition \(\mathbb E[U^2]=\mathbb E[V^2]=\theta\) should be accompanied by the already assumed centering \(\mathbb E U=\mathbb E V=0\), or the derivation of the weighted integral bound should be stated in its general form. Equal second moments alone do not imply the displayed bound with the stated interpretation if the means are not controlled.
- **m2 (Lemma 4.1, p. 7):** The local peak lemma is first stated with \(A=\int_{I^\pm}|D|\), but the proof should specify whether the endpoints of the intervals matter when \(D\) has jumps. Supremum versus essential supremum should also be fixed consistently.
- **m3 (Theorem 3.5, p. 11):** The notation \(L_1(l)\) is used for a local Gaussian density supremum, while \(L_1\) is the global peak. Use a visibly distinct symbol, e.g. \(L_{1,l}\).
- **m4 (Theorem 3.6, p. 11):** The smoothing kernel notation alternates between \(\gamma_h=\mathcal N(0,h^2)\) and \(q_h=q_{h^2}\). State once that \(h\) is the standard deviation and keep that convention throughout.
- **m5 (Theorem 3.8, p. 6):** Part (iv) calls \(C_0\) a “universal subadditivity constant,” but the inequality is for the summand-level functional \(\tilde\kappa_m\), whereas parts (i)–(iii) concern block-level or Lyapunov-dominated comparisons. Explicitly separate these constants and statements.
- **m6 (Introduction, p. 2):** “The Fourier \(1/3\) barrier” is a barrier for the specific characteristic-function estimate and smoothing scheme described, not a universal impossibility theorem. Use “the standard Fourier-smoothing route considered here.”
- **m7 (Abstract/Introduction):** Avoid “complete” without immediately qualifying “complete sharp-exponent ladder for \(W_1\) under Assumption 1.” The Kolmogorov exponents for \(k=3,4\) remain open, as the discussion correctly acknowledges.
- **m8 (Notation):** The same symbol \(k\) denotes block count, the order in the layer-cake formula, and sometimes a summation index in the lower-bound expansion. Rename the latter indices (e.g. \(r\) or \(j\)) where possible.
- **m9 (Proof map):** The pack describes Theorem 3.2 as “Tier 2 (exponents)” and notes that full Tier 3 is deferred. This qualification should be repeated next to every Lean status summary, not just in a notes column.
- **m10 (Lemma 3.1):** The equality case for the weight subadditivity constant should be stated with \(x=y\in(0,1/2]\) and the corresponding negative cases if claiming all equality cases. The current wording only gives examples, not a classification.

# Typos

- **T1 (p. 4, Lemma 3.1):** The displayed proof should use absolute values \(|W(u)-W(v)|\) and \(|u-v|\) consistently; avoid norm bars for real scalars.
- **T2 (p. 7, Lemma 4.1):** The statement \(D'_b\ge-q_b\) is distributional/a.e. in the appropriate sense, not a pointwise classical derivative statement for arbitrary atomic \(P_b\). Say explicitly that \(D_b(x)+\Phi_{\Theta_b}(x)\) is nondecreasing, or formulate the one-sided increment inequality.
- **T3 (p. 14):** Clarify the notation for \(\bar\sigma\): use \(\bar s^2=\operatorname{Var}(\bar S)\) and reserve \(\bar s\) for its positive square root.
- **T4 (bibliography):** Standardize capitalization of titles (e.g. “Berry–Esseen,” “Kolmogorov,” “Wasserstein”) and journal abbreviations. This is stylistic but should be consistent.

# Verification Summary

I reviewed the 15-page manuscript against the supplied 1,312-line external referee pack, including the statements and the displayed proofs of Lemma 3.1, Lemmas 4.1–4.3, Theorems 3.2, 3.5, 3.6, 3.8, Proposition 3.7, and the concluding discussion. I also checked the pack's proof-map/literature-matrix excerpts and the supplied Lean declarations.

Checks that appear internally consistent:
- The primitive \(W\) is the correct integral of the stated piecewise weight.
- The \(1/4\) primitive lower bound has the right equality example \(v=-u/2\) for \(0<u\le1\).
- The layer-cake identity \(\int_0^\infty p(t)^k\,dt=\int_0^1 ku^{k-1}f(u)\,du\) is correct.
- The exponent balances \(3/4\) for the \(k=2\) Wasserstein remainder and \(5/8\) for the \(k=4\) smoothed Kolmogorov bound are algebraically consistent with the displayed estimates.
- The Gaussian smoothing balance \(h+\tilde\kappa^{5/4}/h\) gives \(\tilde\kappa^{5/8}\).
- The lattice-jump idea in Proposition 3.7 is sound in principle: continuous proper-subset terms cannot remove an atom's jump.

Limitations of this review:
- The referee pack is an exported snapshot. It contains a selected Lean source listing and status summary, not the complete Lean project, full `proof_map.md`, `notation.md`, `lit_matrix.md`, repository history, or Python script contents. I therefore cannot certify those external artifacts or independently rerun Lean/Python.
- The bibliography was checked for internal relevance and consistency against the claims visible in the pack, not independently verified against publisher records.
- The major issues above are requests for proof completion and auditability; they should not be read as a claim that every affected theorem is false. I found no decisive counterexample to the principal exponent statements from the material supplied, but the current presentation does not yet support an unconditional “accept” recommendation.
