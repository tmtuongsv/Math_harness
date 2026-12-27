<!-- referee-pack-hash: 239d3fa9c0f04479 -->
<!-- referee-model: grok-4 -->

# Overall Verdict
Minor Revision. The manuscript delivers a clean, sharp-exponent theory for the truncated Rotar functional under pure second-moment assumptions, with early linear saturation of \(W_1\) at \(k=3\), a genuine Kolmogorov breakthrough past the Mattner \(1/2\) ceiling at \(k=4\), and a carefully computed subadditivity lower bound that cleanly separates \(\kappa_1\) from ideal metrics. The real-space rearrangement and one-sided Lipschitz arguments are self-contained and largely free of the usual Fourier \(1/3\) barrier; the Lean Tier-2 formalization of the core algebraic lemmas and the matching lower-bound constructions give high confidence. A few constants remain slightly loose and a handful of measure-theoretic justifications (boundary terms in Stieltjes integration by parts, uniform integrability in the surgery lower bound) would benefit from one extra sentence each.

# Editor Assessment
The work is novel relative to the supplied literature matrix and to the broader non-classical CLT literature. Mattner’s 2024 convolution inequality supplies the natural \(1/2\) baseline for Kolmogorov distance, but the paper systematically exceeds it (bilinear geometric mean at \(k=2\), \(5/8\) at \(k=4\)) while simultaneously resolving the full \(W_1\) phase-transition ladder that pure \(W_1\)-chaining cannot reach (Proposition 3.7). The results are not trivial rescalings of known ideal-metric or Lyapunov bounds: the mixed homogeneity of \(w\) forces genuinely new subadditivity constants, and the early saturation at three blocks is unexpected. Overclaiming is modest and honest—open gaps at \(k=3,4\) for Kolmogorov are explicitly flagged. Venue fit is strong for *Annals of Probability*, *Probability Theory and Related Fields*, or *Theory of Probability and its Applications*; the combination of sharp exponents, explicit constants, and Lean-checked core lemmas makes the paper competitive at the top probability journals.

# Major Issues
None found.

# Minor Issues & Notation Discrepancies
- **m1** (`sections/04_proofs.tex` / Proof of Theorem 3.6): The Lebesgue–Stieltjes integration-by-parts identity \(((P_4-Q_4)*q_h')=D_4*q_h'\) is invoked for possibly atomic \(P_4\). While the boundary terms \(D_4(\pm R)q_h(y\mp R)\) vanish under the second-moment assumption, a one-line justification (dominated convergence or explicit tail control via \(\kappa_4\le\Theta_4\)) would remove any residual doubt.
- **m2** (`sections/04_proofs.tex` / Proof of Theorem 3.2(ii)): In the surgery lower bound the continuous part of \(F_{R_k}\) is claimed to have Lipschitz constant \(O(r^{k-1})\). The Young estimate is correct, but recording the precise constant (or at least that it is independent of the particular realization of the atomic masses) would make the comparison \(r^{k+1}\gg r^5\) fully transparent for \(k=3\).
- **m3** (`sections/03_main_results.tex` / Theorem 3.2): The constant \(48\) in the \(k=3\) remainder is explicit but arises from a chain of rather crude estimates (\(2^{k-1}\), AM-GM, \(\max(4L_b^2,1)\)). A short remark that the constant is not claimed to be optimal, or a numerical illustration for the Gaussian-surgery case, would help the reader.
- **m4** (`docs/notation.md` vs. manuscript): The symbol \(\tilde{\kappa}_{m,\mathrm{blk}}\) is consistently defined, but the manuscript occasionally writes \(\tilde{\kappa}_{m,(b)}\) in the Fourier-barrier remark; a single global definition list in the preamble would eliminate the minor drift.
- **m5** (`literature/references.bib` / `bobkov2026`): The 2026 Electron. J. Probab. entry is correctly listed, yet the text never uses the quantitative Cramér–Wold result; either cite it for context or drop the entry to keep the bibliography tight.

# Typos
- **T1** (`sections/01_intro.tex:8`): “Jonas and Mattner [jonas2025]” — the year is correct, but the journal volume citation in the bibliography already contains the DOI; no action needed beyond consistency.
- **T2** (`sections/04_proofs.tex` / Lemma 4.1 proof): “\(36\sqrt{2\pi}\approx 90.24<192\)” is numerically accurate; the subsequent comparison with \((192)^{1/6}(2\pi)^{-1/4}\approx1.517\) is likewise correct.
- **T3** (`sections/03_main_results.tex` / Theorem 3.8(iv)): The displayed lower bound ends with “\(>1.9451967\)”; the more precise value \(1.945197\) used in the abstract is fine, but the two expressions should match to the same number of digits.

# Verification Summary
- Line-by-line reading of all four manuscript sections, the full proof of Lemma 3.1 (five exhaustive cases), the one-sided Lipschitz argument, the rearrangement/Hölder steps for \(k=2,3\), the uniform-tiling argument for the bilinear bound, the Gaussian-smoothing balance yielding \(5/8\), the lattice no-go construction, and the three-regime subadditivity proof.
- Spot-checks of the algebraic identities in the primitive lower bound (equality at \(v=-u/2\)) and the weight subadditivity (equality on \((0,1/2]\)) against the Lean statements `rotarPrim_lower_bound` and `rotarWeight_subadditive` (both 0-sorry).
- Confirmation that the Python verification script is recorded as PASS and that the seven Lean declarations listed in the export header are free of `sorryAx`.
- Cross-check of the claims ledger against every `\label` appearing in the manuscript; all entries are marked “proved / referee-reviewed”.
- Independent recomputation of the Gaussian-contraction integral lower bound \(1+2\int_0^\infty w(x)x\phi(x)\,dx\) yields a numerical value consistent with the claimed \(>1.9451967\).
- Literature matrix and attribution ledger are consistent with the citations actually used; no missing prior work that would render the main theorems corollaries was identified.
