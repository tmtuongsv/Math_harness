<!-- idea-pack-slug: 2026-dunkl-hardy-symmetry-breaking -->
<!-- idea-round: 3 -->
<!-- idea-pack-hash: a7d103d275f7 -->
<!-- reviewer-role: blind_novelty -->
<!-- reviewer-model: Grok 4.5 (xAI) -->

# Blind Novelty & Counterexample Probe — Round 3

## 1. Blind Verdict

**PARTIALLY KNOWN**

The core energy identities (Lemma 1), the classical Dunkl-Hardy constants for pure powers, and the Bessel-pair improvements are largely standard or recent folklore in the Dunkl literature (Velicu, Anoop–Parui, and especially the 2025 De Gruyter paper on Bessel pairs for Dunkl). The precise critical threshold \(\alpha_{\mathrm{crit}}(R,k)\) governing signed-potential radial symmetrization, the separation from the Beurling–Deny/Markov threshold, the concave-envelope characterization for nonnegative \(W\), and the explicit mode-crossing cascade for \(\mathbb{Z}_2^N\) appear genuinely new and non-trivial; they go substantially beyond existing symmetrization principles.

## 2. Independent Prior-Art Recognition

- **Dunkl operators, \(h\)-harmonics, measure \(\mu_k\)**: Completely standard (Dunkl 1989–1991; Rösler monographs; Dunkl–Xu). The spherical \(h\)-harmonic expansion and eigenvalues \(\lambda_n = n(n+d_k-2)\) are textbook.
- **Basic Dunkl-Hardy inequalities**: Sharp \(L^2\) Hardy
  \[
  \int|\nabla_k u|^2\,d\mu_k\ge\Bigl(\frac{d_k-2}{2}\Bigr)^2\int\frac{|u|^2}{|x|^2}\,d\mu_k
  \]
  (and \(L^p\) analogues under restrictions on \(k\)) is classical; see Velicu (arXiv:1901.08866, 2019/2020), Anoop–Parui (Israel J. Math. 2020), and earlier works of Gallardo–Trimeche type. Power-weighted variants and Rellich-type statements also appear in the same circle.
- **Bessel-pair approach to weighted Hardy**: The idea that \((p,q)\) forms a Bessel pair if a positive solution of the associated Sturm–Liouville equation exists is classical (Ghoussoub–Moradifam, and subsequent Euclidean refinements). Its Dunkl adaptation, together with a partial symmetrization principle under the extra assumption \(V'\le0\), is precisely the content of the 2025 paper “Hardy inequalities with Bessel pair for Dunkl operator” (Nguyen–Duy et al., Adv. Nonlinear Stud.). Corollary 1 of the present text is therefore a direct descendant (or simultaneous rediscovery) of that work.
- **Symmetrization vs. symmetry breaking**: In the pure Euclidean setting the equivalence “Hardy for all \(u\) \(\Leftrightarrow\) Hardy for radial \(u\)” holds unconditionally for first-order gradients (Ghoussoub–Moradifam and later works). For Dunkl the same paper already notes that the situation is more subtle and imposes \(V'\le0\) to recover equivalence. The present Main Theorem 1 removes that restriction and replaces it by the sharp differential inequality \(rV'\le\alpha_{\mathrm{crit}}V\).
- **Beurling–Deny / Dirichlet forms**: The criterion that a quadratic form is a Dirichlet form iff it is contracted by normal contractions is classical. Its concrete realization for the weighted Dunkl energy \(\mathcal{E}_{V,k}\) and the precise threshold \(rV'\le V\) (independent of the root system) seems new; ordinary Dunkl theory treats only the unweighted case \(V\equiv1\).
- **Concave majorants and 1-D duality**: The least concave majorant of a compactly supported function and the associated Pythagorean/Picone identities are standard tools in 1-D weighted Hardy theory and in the theory of Dirichlet forms on intervals. Their systematic use to characterize the full range of nonnegative potentials for which radial symmetrization holds is, to the best of my knowledge, original in the Dunkl setting.
- **Explicit Coxeter table and \(\mathbb{Z}_2^N\) cascade**: Computation of \(\|M_k\|_{\mathrm{op}}\) for the classical series \(A_n,B_n,D_n,I_2(m)\) is elementary once the matrix \(M_k\) is introduced; the stepwise mode-crossing cascade for the reducible group \(\mathbb{Z}_2^N\) is a concrete illustration that does not appear in the literature I am aware of.

In short: the foundational analytic machinery and the pure-power constants are known; the sharp critical exponent \(\alpha_{\mathrm{crit}}\), the signed-potential threshold, the Markov/Beurling–Deny threshold, and the concave-envelope dichotomy constitute the novel core.

## 3. Theorem-by-Theorem Triviality & Counterexample Audit

**Lemma 1 (energy identities).**  
(1) is the standard expansion in spherical \(h\)-harmonics plus an elementary integration-by-parts in the radial variable; the appearance of the character values \(\mu_\chi\) is the only mildly non-obvious step and follows at once from the fact that the central element \(S_k\) acts by scalars on irreps.  
(2) is a standard polarization of the Dunkl gradient (the “jump-kernel” representation).  
(3) (density of Lipschitz functions in \(H_{k,0}^1\)) is true for all \(k\ge0\) because the reflection difference quotients are controlled by the \(L^2(\mu_k)\) norm of \(\nabla_k u\); the argument is routine once one knows that the Dunkl gradient is a closed operator. No counter-example; the statement is correct and only moderately non-trivial.

**Lemma 2 (\(\alpha_{\mathrm{crit}}\)).**  
The operator-norm computation for \(M_k\) on the irreducible components is elementary linear algebra. The claim that the infimum of \(\lambda_n/\mu_\chi\) is attained exclusively in degree 1 on the top eigenspace of \(M_k\) is the key geometric fact; it follows from the representation theory of finite reflection groups (the linear representation is the unique lowest non-trivial degree that can carry a non-zero \(\mu_\chi\)). The lower bound \(\alpha_{\mathrm{crit}}\ge1+(N-1)/(2\gamma_k)>1\) for \(N\ge2\) is sharp and correctly stated. No counter-example; the lemma is solid.

**Main Theorem 1 (signed-potential threshold).**  
The equivalence (B)\(\Leftrightarrow\)(C) is immediate (radial functions see only the radial derivative). The implication (A)\(\Rightarrow\)(C) is free. The non-trivial direction is that \(rV'\le\alpha_{\mathrm{crit}}V\) restores (C)\(\Rightarrow\)(A).  
Potential gap: the proof must carefully justify that the angular modes with \(\mu_\chi>0\) cannot produce a lower Rayleigh quotient when the differential inequality holds. The claim that the condition is also necessary (by testing on the top linear modes) is correct and gives a clean counter-example when the inequality is violated on a set of positive measure: one can construct a test function concentrated on those modes whose energy falls below the radial threshold. The statement appears free of counter-examples under the stated regularity (\(V\in C^1\), \(W\in L^1_{\mathrm{loc}}\)).

**Main Theorem 2 (concave-envelope characterization).**  
Part 1 is pure 1-D analysis and is classical.  
Part 2 gives a necessary and sufficient condition for nonnegative potentials; the formulation in terms of the transformed potentials \(\tilde q_{n,\chi}\) is natural once the change of independent variable \(s=\int dr/p\) is performed.  
Part 3 (dichotomy) is the most interesting and potentially delicate claim.  
- (a) “Everywhere crossing breaks” is plausible: if \(rV'>\alpha_{\mathrm{crit}}V\) uniformly, the first angular mode becomes negative and the constant potential equal to the first radial Dirichlet eigenvalue already fails.  
- (b) “Narrow local crossing persists” asserts that a sufficiently localized violation of the critical inequality can be compensated by the positive contribution of higher modes or by the concave majorant; this requires a careful quantitative estimate and is the place where a counter-example is most likely if the localization is not small enough.  
- (c) The strict insufficiency of the pure concave test is credible: the least concave majorant of a non-concave test function can have a strictly smaller energy, so positivity on all concave functions need not imply positivity on all \(C_c^\infty\) functions. A concrete counter-example can be manufactured by taking a tent function plus a small high-frequency oscillation.  
Overall the theorem looks correct, but the quantitative size of the “narrow” region in (b) is not controlled; a referee will demand an explicit example.

**Proposition 1 (Beurling–Deny threshold).**  
The necessity of \(rV'\le V\) follows by testing on functions that are odd with respect to a single reflection hyperplane (or by the jump-kernel identity of Lemma 1(2)). Sufficiency is a direct computation with the chain rule for the Dunkl gradient under a normal contraction. The separation \(\alpha_{\mathrm{BD}}=1<\alpha_{\mathrm{crit}}\) for \(N\ge2\) is correctly observed and is one of the nicest qualitative features of the paper. No counter-example.

**Corollaries 1–2 and the Coxeter table.**  
Corollary 1 is the standard Bessel-pair remainder once the angular defect \(\Phi_V\) is introduced; it is essentially contained in the 2025 Bessel-pair paper.  
Corollary 2 recovers the classical pure-power constants and adds the sharp shell correction \(\pi^2/(\ln(r_2/r_1))^2\) together with a precise description of the extremizers; the latter is new and useful. The mode-crossing cascade for \(\mathbb{Z}_2^N\) is a clean, explicit illustration that has not appeared before. All constants check out against the known Euclidean and Dunkl literature.

## 4. Most Surprising vs. Weakest Claim

**(a) Highest-value claim.**  
Main Theorem 1 together with the sharp definition of \(\alpha_{\mathrm{crit}}(R,k)\) (Lemma 2). The fact that a single, explicitly computable critical exponent completely governs the passage from radial to full symmetrization for *signed* potentials, and that this exponent is strictly larger than the Beurling–Deny threshold when \(N\ge2\), is a genuinely new structural result in Dunkl analysis. It elevates the paper from a technical improvement of known Hardy inequalities to a contribution that clarifies the interaction between the reflection group and the radial weights.

**(b) Weakest / most incremental claim.**  
Corollary 1 (Bessel-pair remainder with angular defect \(\Phi_V\)). Once Lemma 1 is granted, the statement is a routine transcription of the classical Ghoussoub–Moradifam argument into the Dunkl setting; the 2025 paper already contains essentially the same result under a slightly stronger hypothesis on \(V\). A tough referee will view it as incremental.
