<!-- idea-pack-slug: 2026-dunkl-hardy-symmetry-breaking -->
<!-- idea-round: 3 -->
<!-- idea-pack-hash: a7d103d275f7 -->
<!-- reviewer-role: blind_novelty -->
<!-- reviewer-model: GPT-6 -->

# Round 3 — Blind novelty and counterexample audit

## 1. Blind Verdict

PARTIALLY KNOWN

The broad programme—weighted Hardy inequalities for Dunkl operators, spherical \(h\)-harmonic separation, Bessel-pair identities, and radial/nonradial symmetrization—is already established, including a directly relevant 2025 paper whose Theorem 1.2 proves a Dunkl symmetrization principle for nonincreasing radial weights. The proposed work is not therefore new at the level of its headline theme; its plausible novelty lies in the sharper signed-potential threshold governed by the first angular mode, the representation-theoretic formula for that threshold, and the much more ambitious concave-envelope criterion. Those sharper claims are potentially substantial, but the supplied statements alone do not establish them: several require nontrivial proofs, and the concave-envelope duality and the global “every radial domain” dichotomy are the most vulnerable parts.

## 2. Independent Prior-Art Recognition

### 2.1 Immediate and close prior art

1. **Nguyen, Nguyen and Pham, “Hardy inequalities with Bessel pair for Dunkl operator,” *Advanced Nonlinear Studies* 25 (2025), no. 4, 1127–1141, DOI: [10.1515/ans-2023-0198](https://doi.org/10.1515/ans-2023-0198).**  
   This is the closest prior-art hit. Its abstract explicitly announces both Bessel-pair Hardy inequalities in the Dunkl setting and a “general symmetrization principle” for weighted Hardy inequalities. Its Theorem 1.1 uses spherical \(h\)-harmonic expansion to treat general functions; its Theorem 1.2 states equivalence between the full Dunkl-gradient inequality, the radial-derivative inequality, and the radial-test inequality under \(V'\leq0\). This overlaps directly with the *form* of Main Theorem 1 and with Corollary 1. The proposed statement is stronger if correct: it replaces the sufficient monotonicity condition \(V'\leq0\) by the mode-dependent pointwise condition \(rV'\leq\alpha_{\rm crit}V\), and claims a necessary-and-sufficient universal criterion. The earlier theorem does not, from the displayed statement, contain that sharp threshold. It must be cited and explicitly compared, not presented as though Dunkl symmetrization were being introduced here.

2. **Nguyen, Nguyen and Pham (2025), same paper, Theorem 1.1 and its proof.**  
   The paper already uses the polar decomposition
   \[
   \Delta_k=\partial_r^2+\frac{d_k-1}{r}\partial_r+\frac1{r^2}\Delta_{k,0},
   \qquad -\Delta_{k,0}Y=\lambda_nY,
   \]
   and the \(h\)-harmonic expansion to obtain weighted Dunkl Hardy inequalities. It also gives Bessel-pair identities and examples of weighted Hardy inequalities. Thus the use of \(d_k=N+2\gamma_k\), \(\lambda_n=n(n+d_k-2)\), radial ODEs, and Bessel-pair ground-state identities is established machinery, not novelty by itself.

3. **Lyu, Jin, Shen and Tang, “Weighted Hardy–Rellich Inequality for Dunkl Operators,” *Mathematics* 11 (2023), 1487, DOI: [10.3390/math11061487](https://doi.org/10.3390/math11061487).**  
   The paper explicitly derives weighted Dunkl inequalities using spherical \(h\)-harmonic decomposition and sharp constants in some cases. It is relevant prior art for the weighted homogeneous inequalities and mode-by-mode constant optimization in Corollary 2. It is not, on the evidence inspected, the same theorem as the proposed exact shell-extremizer and symmetry-breaking classification.

4. **Duy, Lam and Lu, “\(L^p\) Hardy’s identities and inequalities for Dunkl operators,” *Analysis and Mathematical Physics* (2022), DOI: [10.1515/ans-2022-0020](https://doi.org/10.1515/ans-2022-0020).**  
   This is part of the established Dunkl Hardy-identity literature. The later 2025 paper identifies earlier Dunkl Bessel-pair identities and distinguishes results for \(G\)-invariant functions from results for general functions. It reinforces that a Bessel-pair formulation or a ground-state identity is not, alone, a new contribution.

5. **Duy, Lam and Lu, “A new approach to weighted Hardy–Rellich inequalities: improvements, symmetrization principle and symmetry breaking,” *Journal of Geometric Analysis* 34 (2024), DOI: [10.1007/s12220-024-01812-5](https://doi.org/10.1007/s12220-024-01812-5).**  
   This is relevant for the broader symmetry-breaking vocabulary and for the distinction between sufficient criteria and sharp criteria. It concerns weighted Hardy–Rellich inequalities, not the exact first-order Dunkl statement here.

6. **Classical Beurling–Deny theory.**  
   The characterization of symmetric Dirichlet forms by contraction properties is standard. The general principle that a closed symmetric form is Markovian precisely when it decreases under normal contractions is not a new abstract theorem. Any novelty in Proposition 1 must be in the exact coefficient condition \(rV'\leq V\) for this particular Dunkl form, including the sharp necessity argument.

### 2.2 Recognition by statement

| Proposed result | Immediate recognition | Novelty assessment |
|---|---|---|
| Lemma 1: polar/mode energy identity | Standard Dunkl polar decomposition and \(h\)-harmonic expansion; compare the 2025 Nguyen–Nguyen–Pham paper, Theorem 1.1 and proof | The exact \(-\mu_\chi V'/r\) correction, central-character diagonalization, jump-kernel identity and full \(H^1_{k,0}\) extension may be useful refinements. The underlying separation of variables is known. |
| Lemma 2: \(\alpha_{\rm crit}\) | Schur's lemma for a central group-algebra element; isotropy of a quadratic tensor on irreducible reflection modules; elementary degree comparison | The representation-theoretic packaging and exact degree-one attainment may be new as a collected theorem, but much of the proof appears short once the correct operator estimate is established. |
| Main Theorem 1 | Direct extension of the 2025 Dunkl symmetrization theorem, which assumes \(V'\leq0\) | Potentially the central new result: sharp signed-\(W\) criterion with threshold \(\alpha_{\rm crit}\), including necessity. |
| Main Theorem 2(1) | One-dimensional obstacle/concave-envelope theory and optimal Hardy-weight duality | Potentially interesting, but it needs a careful functional-analytic proof and precise conventions for \(\dot H^1\), endpoints and measurable weights. |
| Main Theorem 2(2) | Mode decomposition plus the one-dimensional optimal Hardy-weight problem | A natural exact reformulation if (1) is valid. It may be a powerful theorem, but it is structurally downstream of (1) and Lemma 1. |
| Main Theorem 2(3) | Localized perturbation and separation between a cone test and a full variational test | The claimed examples are potentially surprising and need explicit constructions, not merely an existence assertion. |
| Proposition 1 | Beurling–Deny / normal-contraction characterization for a jump-plus-local form | The abstract principle is standard; the exact threshold and its sharpness are the contribution. |
| Corollaries 1–2 and tables | Bessel-pair ground-state identity; logarithmic radial change of variables; finite-dimensional minimization | Mostly consequences and explicit bookkeeping once the main mode identity is proved. |

### 2.3 The three-line reductions a referee will demand

- **Lemma 2(1):** \(M_k\) commutes with the reflection representation. On each irreducible active real summand, a symmetric commuting operator is scalar. Taking the trace gives \(2\gamma_\ell/N_\ell\). This is Schur's lemma plus trace, not a deep new theorem.
- **Lemma 2(3):** Given \(\mu_\chi\leq n\|M_k\|_{\rm op}\),
  \[
  \frac{\lambda_n}{\mu_\chi}
  \geq \frac{n(n+d_k-2)}{n\|M_k\|_{\rm op}}
  =\frac{n+d_k-2}{\|M_k\|_{\rm op}}.
  \]
  For \(n\geq2\) and \(d_k>1\), this is strictly larger than the degree-one lower bound. The delicate part is equality and attainability in degree one, not the degree comparison.
- **Corollary 2 shell constant:** Set \(t=\log r\), then conjugate away the first-order radial term. The interval in \(t\) has length \(\log(r_2/r_1)\), so the Dirichlet spectral gap contributes \(\pi^2/\log^2(r_2/r_1)\). This is the ordinary one-dimensional Dirichlet Poincaré constant after a ground-state transform. The new content is the Dunkl angular minimum and its mode-crossing interpretation, not the \(\pi^2/L^2\) term.

## 3. Theorem-by-Theorem Triviality & Counterexample Audit

### 3.1 Standing assumptions and notation

**(a) Root-system conventions need tightening.**  
The text says “a reduced finite Coxeter root system” and “one root per reflection hyperplane.” A standard reduced root system contains both \(\alpha\) and \(-\alpha\); the positive subsystem contains one representative from each pair. The definition is understandable, but the paper should say explicitly that \(R\) is the full \(\pm\)-stable root system and \(R^+\) contains one representative from each pair. Otherwise “one root per reflection hyperplane” can be read as a nonstandard definition of \(R\).

**(b) Isotypic notation is not fully precise.**  
For a complex irreducible character \(\chi\), \(\mathcal P_{n,\chi}\) is an isotypic component, not generally an irreducible subspace. This is harmless if stated. Also, the scalar formula for \(\mu_\chi\) uses the fact that the weighted reflection sum is central. The proof should show that \(k\) is constant on conjugacy classes of reflections and that the sum is independent of the choice of positive roots.

**(c) \(H^1_{k,\mathrm{loc}}\) is defined in a nonstandard, potentially circular way.**  
The definition mixes a weak gradient off the reflection hyperplanes, reflection difference quotients, and a radial-cutoff condition involving \(H^1_{k,0}\) on shells. The meaning of “for every radial \(\chi\)” and the quantification over shells \(A_N(a,b)\Subset U\) should be made exact. This matters because Corollary 2 uses this space to state a nonattainment result. A standard completion/local-form definition would be safer.

**(d) Complex versus real form conventions.**  
The form is written with \(|\nabla_k u|^2\), while Proposition 1 is real-valued and uses normal contractions. The paper should consistently distinguish the real Dirichlet form from its complexification.

### 3.2 Lemma 1 — weighted energy identities and extension

**Joint mode diagonalization.**  
The formula is plausible and has the correct structural origin: the radial derivative contributes \(V|u'|^2\), the angular eigenvalue contributes \(\lambda_nV/r^2\), and integration by parts in the radial weight creates the reflection correction \(-\mu_\chi V'/r\). It is a natural refinement of the known \(h\)-harmonic expansion. But the proof must not simply assume that the full Dunkl gradient is diagonal in the spherical \(h\)-harmonic basis; it must derive the weighted energy identity first and then use the central operator \(S_k\).

**Specific checks:**

1. The scalar \(\mu_\chi\) is real and nonnegative only after using that each reflection is an involution and the relevant finite Coxeter representations have real character values. State or prove this.
2. The term involving \(V'\) is not pointwise nonnegative. Absolute convergence must be justified using compact radial support, \(V'\in L^1_{\rm loc}\), and boundedness of the angular operator \(S_k\) on the finite-measure sphere.
3. The formula should specify whether the angular \(L^2\) basis is normalized with \(h_k(\xi)d\sigma\) and whether the radial polar constant is suppressed on both sides. It appears consistently suppressed, but say so.

**Integrated jump-kernel identity.**  
This is consistent with the usual Dunkl integration-by-parts formula and the reflection change of variables. The coefficient
\[
\frac12 k(\alpha)\left(\frac{|\alpha|^2V}{\langle\alpha,x\rangle^2}-\frac{V'}r\right)
\]
is the key structural term. It is not a pointwise comparison between \(|\nabla_k u|^2\) and \(|\nabla u|^2\); it is an integrated identity. The paper must emphasize that the coefficient can have either sign when \(V\) grows rapidly.

**Lipschitz and \(H^1_{k,0}\) extension.**  
This is a technically important claim, especially for arbitrary multiplicities \(k\geq0\). The assertion that every compactly supported Lipschitz function belongs to the completion \(H^1_{k,0}\), and that both the ordinary weak gradient and all reflection quotients are square-integrable, needs a real approximation proof. A plausible route is:
- first establish the identity for Lipschitz functions by truncating away from reflection hyperplanes and using \(|u(x)-u(\sigma_\alpha x)|\leq C|\langle\alpha,x\rangle|\);
- approximate Lipschitz functions by smooth functions in the weighted local Sobolev norm;
- use the \(V=1\) identity and completeness to identify the limiting weak gradient and jump quotients.

Do not invoke an unweighted \(H^1\) density theorem without checking the degenerating weight \(h_k\) along the reflecting hyperplanes. The stated conclusion may be true, but it is not automatic from ordinary Sobolev density.

**Verdict on Lemma 1:** mathematically plausible and foundational, but largely an identity/regularity lemma. It is not, by itself, a top-journal novelty claim. The full extension for all \(k\), particularly \(k(\alpha)>1/2\), is the part requiring the most careful functional-analytic proof.

### 3.3 Lemma 2 — first-mode threshold

**Part (1): tensor isotropy.**  
The formula
\[
M_k|_{W_\ell}=\frac{2\gamma_\ell}{N_\ell}I
\]
follows from invariance and irreducibility, followed by taking traces. Check that the active root set really is a root subsystem and that its irreducible components are mutually orthogonal under the stated assumptions. Because \(k\) is \(G\)-invariant, the active set is a union of reflection conjugacy classes; this should be the argument.

**Part (2): the estimate \(\mu_\chi\leq n\|M_k\|\).**  
This is the key algebraic estimate. It is not proved by merely observing that \(S_k\) is central. One needs a degree-\(n\) representation estimate for the sum of reflections on homogeneous polynomials, or a suitable tensor-power argument. The paper should identify the exact space on which the operator norm is estimated and explain why restriction to the \(h\)-harmonic subspace does not worsen the bound.

**Part (3): attainment and strictness.**  
Once part (2) holds, the strict degree comparison for \(n\geq2\) is straightforward when \(N\geq2\), since \(d_k>1\). The degree-one identification is also transparent:
\[
S_k(a\cdot x)=(M_ka)\cdot x.
\]
Thus the minimum is attained on the top eigenspace of \(M_k\) in \(\mathcal P_1\). The lower bound \(\alpha_{\rm crit}\geq1+(N-1)/(2\gamma_k)\) follows from \(\|M_k\|\leq2\gamma_k\). In the irreducible case, \(\|M_k\|=2\gamma_k/N\), giving the stated formula.

**Potential edge cases:**

- \(k\equiv0\): the infimum defining \(\alpha_{\rm crit}\) is over an empty set; the convention \(+\infty\) is appropriate, but it must be kept separate from formulas with division by \(\|M_k\|\).
- \(N=1\): only degrees 0 and 1 occur, so the “strict for \(n\geq2\)” clause must explicitly be omitted, as the statement does.
- If the active system has a nontrivial fixed space \(V_0\), its eigenvalue is zero and it cannot contribute to the positive minimum. The wording “top eigenspace” should mean the eigenspace for the largest positive eigenvalue, not the entire degree-one space.

**Verdict on Lemma 2:** likely correct if the operator estimate in part (2) is supplied. The claimed exact threshold is a useful organizing invariant, but the proof seems to reduce to finite-group representation theory and a degree estimate. Do not oversell it as a deep independent theorem without a stronger consequence.

### 3.4 Main Theorem 1 — exact signed-potential symmetrization

This is the strongest candidate for a genuinely new theorem.

The unconditional implications are straightforward:
- (A) implies (C) by restriction to radial test functions;
- for radial \(u\), \(u\circ\sigma_\alpha=u\), so \(\nabla_ku=\nabla u=\mathcal Ru\,x/r\);
- (B) and (C) are equivalent because (B) is a one-dimensional radial inequality applied independently to the radial profile along each ray.

The nontrivial statement is the equivalence between the pointwise slope bound and the universal implication from radial tests to all tests.

**Why the proposed threshold is structurally right.**  
For a mode \((n,\chi)\), the extra angular potential is
\[
q_{n,\chi}(r)=\lambda_n\frac{V(r)}{r^2}
-\mu_\chi\frac{V'(r)}r.
\]
It is nonnegative for every nonconstant mode exactly when
\[
\frac{rV'}V\leq\inf_{\mu_\chi>0}\frac{\lambda_n}{\mu_\chi}
=\alpha_{\rm crit}.
\]
This gives sufficiency by mode decomposition. Necessity should be obtained by selecting a degree-one top-eigenspace mode and localizing its radial profile near a point where the strict reverse inequality holds. This is a clean and convincing mechanism.

**Referee-level gaps:**

1. The theorem assumes only \(V\in C^1\), not \(C^2\). The proof should use the integrated energy identity, not a formal second-order integration by parts requiring \(V''\).
2. The universal quantifier over every \(W\in L^1_{\rm loc}\) is stronger than needed for the local counterexample. To establish necessity from (iii), one must construct a smooth compactly supported nonnegative or signed \(W\) as appropriate and verify the radial inequality for *all* radial tests, not just for the selected profile.
3. The phrase “for every \(W\in C_c^\infty\)” in (iii) is ambiguous about sign. The theorem says arbitrary \(W\in L^1_{\rm loc}\) in (ii), but does not explicitly say whether the smooth test class in (iii) is signed. This matters: the statement is designed for signed potentials, and the quantifier must say so.
4. If the failure point is only a strict inequality at one radius, continuity gives an interval of strict failure. The localized mode construction should be written out with support inside that interval.
5. At \(k=0\), \(\alpha_{\rm crit}=+\infty\) and the angular correction vanishes. The theorem is then classical and should be stated as a separate trivial case.

**Prior-art comparison.**  
The 2025 Nguyen–Nguyen–Pham Theorem 1.2 already proves the same three-way symmetrization equivalence under \(V'\leq0\). The proposed theorem's meaningful advance is the sharp enlarged range \(rV'\leq\alpha_{\rm crit}V\), including some increasing weights. This comparison is mandatory. The result should be positioned as a sharp refinement of that theorem, not as the first Dunkl symmetrization principle.

**Verdict on Main Theorem 1:** potentially new and strong, conditional on a complete necessity proof and a precise signed-\(W\) quantifier.

### 3.5 Main Theorem 2(1) — concave-envelope duality

This is the most delicate analytical assertion in the package.

The expected mechanism is an obstacle problem: the least concave majorant \(g=\widehat{|f|}\) is the energy-minimizing concave majorant, and the variational inequality gives
\[
\int |f'|^2-\int |g'|^2
=\int |(g-|f|)'|^2
\]
for real nonnegative \(f\), with the corresponding inequality for complex \(f\) because \(|(|f|)'|\leq|f'|\). The Picone expression is a ground-state rewriting on \(\{g>0\}\).

**But the statement needs substantial precision.**

1. **Define \(\dot H^1\).** On intervals with infinite endpoints, \(g\) is asserted to be constant near an infinite endpoint. Such a function need not be in ordinary \(L^2\). The notation \(\dot H^1\) must specify whether it means locally absolutely continuous functions with derivative in \(L^2\), or a completion modulo constants. These are not interchangeable without an endpoint convention.
2. **Prove existence of a least nonnegative concave majorant.** The pointwise infimum of concave functions is not generally concave. The concave envelope is a standard construction, but the proof must identify the correct envelope with the nonnegative constraint and establish the asserted endpoint behavior.
3. **State the endpoint conditions.** On a finite interval, the claim that the envelope tends to zero at both endpoints is plausible for compactly supported \(f\), but it is a substantive property of the least nonnegative majorant. On a half-line or the whole line, the constant-tail statement should be proved.
4. **Justify the Picone identity at contact points and free boundaries.** The quotient \(f/g\) is only defined on \(\{g>0\}\), and \(g\) may have corners. A weak-derivative argument is required.
5. **The dual supremum is not an elementary corollary.** It is a constrained optimization over all measurable \(w\geq0\) for which multiplication by \(w\) is form-bounded by the Dirichlet energy. The equality with \(\int|g'|^2\) requires a duality/separation theorem and an approximation argument. The assertion that the same supremum is obtained using smooth compactly supported \(w\) requires an additional regularization argument preserving the Hardy constraint.
6. **The class of test functions in the Hardy constraint should be explicit.** Is the inequality required for real \(g\), complex \(g\), or both? Is \(w\) locally integrable? If \(w\) is merely measurable, \(\int wg^2\) is an extended integral. These choices should be fixed.

**A useful sanity check, not a counterexample:** On the whole line, every globally concave nonnegative function is constant. Thus the least majorant of a compactly supported nonnegative \(f\) is the constant \(\|f\|_\infty\), and the claimed supremum is zero. This is consistent with the fact that no nonzero nonnegative potential on all of \(\mathbb R\) can be dominated by the homogeneous one-dimensional Dirichlet energy for every compactly supported test function: arbitrarily long plateaus make the energy arbitrarily small. This check supports the proposed endpoint convention but also shows why the definition of \(\dot H^1\) cannot be left implicit.

**Verdict on Main Theorem 2(1):** potentially original and conceptually attractive, but not safe to accept without a complete obstacle-problem and duality proof. It is the most technically exposed statement.

### 3.6 Main Theorem 2(2) — exact criterion for nonnegative \(W\)

The mode reduction is natural. After the scale change
\[
s'(r)=\frac1{p(r)},\qquad p(r)=r^{d_k-1}V(r),
\]
the radial energy becomes \(\int|f'|^2ds\), and the angular correction becomes \(\int\widetilde q_{n,\chi}f^2ds\). If the duality in part (1) is correct, the criterion in (iii) is exactly the condition that every admissible radial Hardy potential remains controlled after adding the angular mode term.

**Checks and gaps:**

- Verify the Jacobian carefully: \(dr=p(r)\,ds\), so the transformed potential must be \(p(r)\rho(r)q_{n,\chi}(r)\). The displayed definition has this factor and is dimensionally consistent.
- The scale interval \((S_-,S_+)\) can be finite, half-infinite, or all of \(\mathbb R\). The proof must cover all three endpoint types, not just a finite shell.
- The quantifier “every measurable \(W:(r_1,r_2)\to[0,\infty]\)” includes functions taking \(+\infty\). The extended-integral convention makes the implication vacuous whenever the radial inequality cannot hold, but the paper should spell this out or restrict to finite a.e. \(W\).
- The passage from smooth compactly supported \(W\) to arbitrary measurable \(W\) requires monotone approximation or a form-theoretic argument. It does not follow merely from density of smooth functions.
- The radial inequality is the same for every angular direction because the radial measure factor is constant on the sphere; this should be used explicitly in the equivalence.

**Verdict on Main Theorem 2(2):** plausible as a theorem conditional on part (1), but it is not independent novelty if it is obtained by a standard mode decomposition plus the duality lemma.

### 3.7 Main Theorem 2(3) — dichotomy and insufficiency of concave-only tests

This section contains the boldest claims and the ones most likely to attract a hostile referee.

**(a) Everywhere-crossing failure on a finite shell.**  
If \(rV'>\alpha_{\rm crit}V\) throughout the closed shell, a degree-one top mode has strictly negative angular correction. The radial first Dirichlet eigenfunction supplies the radial test at \(\Lambda_1\), while the same radial profile multiplied by the angular mode lowers the full energy. This is a credible construction. However:
- \(V\in C^1([r_1,r_2])\) and strict inequality on the closed interval give a uniform margin, which should be used;
- the first radial eigenfunction is generally not compactly supported in the open interval, so one must approximate it by \(C_c^\infty\) functions while preserving the strict energy gap;
- the normalization of \(\Lambda_1\) must specify the weighted Sturm–Liouville problem and its Dirichlet domain.

**(b) Narrow local crossing on every radial domain.**  
This is a highly nontrivial construction. It claims a smooth \(V\), globally between 1 and 2, whose logarithmic derivative exceeds the critical threshold somewhere, yet for which the full criterion (iii) holds for every mode and every nonnegative compactly supported \(f\).

A narrow high-slope bump is intuitively possible: the amplitude of \(V\) can remain small while \(V'/V\) is large on a tiny interval. But that intuition is not a proof. The perturbation enters \(\widetilde q\) through \(V'\), and the criterion is tested against arbitrary \(f\), including profiles concentrated on the bump. The proof needs a uniform estimate controlling the negative contribution by the obstacle penalty and/or the positive baseline angular term, uniformly over all modes and over the possibly unbounded scale interval. The statement “on any radial domain” includes domains with very different scale geometry, including \(r_1=0\), \(r_2=\infty\), and finite annuli. One construction cannot be asserted to work uniformly without addressing these cases.

**(c) Strict insufficiency of concave-only tests.**  
The logical direction is right: (iii) tested on concave \(f\) gives the concave-only necessary condition because \(\widehat f=f\). The strict separation claim is much stronger. To prove it, one needs:
- a concrete smooth \(q\) (or a concrete smooth \(V\) producing it);
- a uniform positive lower bound for \(\int q\varphi^2\) over all nonzero nonnegative concave \(\varphi\in H_0^1\), after fixing a normalization such as \(\|\varphi'\|_2=1\);
- a nonconcave \(f\) for which the obstacle-gap penalty plus \(\int qf^2\) is negative;
- a verification that the resulting \(q\) is actually generated by the Dunkl radial data \(V\), rather than chosen freely.

The phrase “strictly positive for every nonzero concave \(\varphi\)” is not a uniform positivity statement unless a normalization is imposed. Compactness of a normalized cone may help on a finite interval, but the topology and normalization must be specified.

**Verdict on Main Theorem 2(3):** (a) looks credible; (b) and (c) are high-risk and need explicit constructions. They are not consequences of the earlier mode calculations.

### 3.8 Proposition 1 — positivity preservation and Markovianity

The jump-kernel identity makes the threshold transparent. For real \(u\), the local gradient contribution is unchanged by \(u\mapsto|u|\) almost everywhere, while
\[
\bigl||u(x)|-|u(\sigma_\alpha x)|\bigr|
\leq |u(x)-u(\sigma_\alpha x)|.
\]
Thus the energy decreases if every jump coefficient is nonnegative. Since
\[
\frac{|\alpha|^2}{\langle\alpha,x\rangle^2}\geq\frac1{|x|^2},
\]
the condition \(rV'\leq V\) is sufficient.

**Necessity is the key point.**  
If \(r_0V'(r_0)>V(r_0)\), choose \(x_0\) on the line spanned by an active root \(\alpha\), with \(|x_0|=r_0\). Then the coefficient for that reflection is negative at \(x_0\). A test function supported in small neighborhoods of \(x_0\) and \(\sigma_\alpha x_0\), with opposite signs on the two neighborhoods, should isolate the negative jump contribution. For every other reflection, choose the neighborhoods so that its reflected image misses the support; those terms then have identical squared differences before and after absolute value and do not affect the energy difference. This gives a plausible sharp necessity argument. The construction must handle possible stabilizers and coincident orbit points; choosing a generic point on the \(\alpha\)-axis may not be generic for the full group, so the geometry needs checking.

**Part 2.**  
The abstract equivalence between normal-contraction stability and a symmetric Dirichlet form is standard Beurling–Deny theory. The novelty is the exact coefficient threshold for this form. The extension from \(\operatorname{Lip}_c\) to \(H^1_{k,0}\) depends on the density/extension result in Lemma 1 and should be stated as such.

**Potential issue:** A “normal contraction” is usually required to satisfy \(T(0)=0\) and \(|T(a)-T(b)|\leq|a-b|\). The text says “1-Lipschitz normal contraction,” which is fine, but the exact definition should be included. If only \(T(0)=0\) and a Lipschitz bound are assumed, the energy inequality follows from the local and jump representations once the jump coefficients are nonnegative.

**Verdict on Proposition 1:** likely correct and clean once Lemma 1 is established. The abstract Markovianity conclusion is classical; the sharp \(rV'\leq V\) criterion is the specific result.

### 3.9 Corollary 1 — Bessel-pair inequality with angular defect

The basic ground-state identity is standard Bessel-pair technology. The genuinely Dunkl-specific part is the defect
\[
\Phi_V(r)=\inf_{n,\chi}\left(\lambda_n\frac{V}{r^2}-\mu_\chi\frac{V'}r\right).
\]
The finiteness/continuity assertion is plausible because \(\lambda_n\) grows quadratically while \(\mu_\chi\) grows at most linearly in \(n\), so only finitely many degrees can minimize on a compact radial interval.

**Checks:**
- The definition includes the constant mode, so \(\Phi_V\leq0\).
- \(\Phi_V\equiv0\) is equivalent to nonnegativity of every angular correction, hence to \(rV'\leq\alpha_{\rm crit}V\), provided \(k\not\equiv0\). If \(k=0\), the statement should be checked separately; then all \(\mu_\chi=0\) and \(\Phi_V=0\) regardless of \(V'\).
- The displayed statement does not explicitly exclude \(k=0\), while the equivalence \(\Phi_V\equiv0\iff rV'\leq\alpha_{\rm crit}V\) uses \(\alpha_{\rm crit}=+\infty\), so it is formally vacuous and consistent if the extended-real convention is accepted.
- The Bessel-pair assumptions and regularity of the positive solution should be matched to the exact ground-state identity; the stated \(C^1\) plus \(p\varphi'\in C^1\) is a reasonable weak-ODE formulation.

**Verdict:** useful corollary, but largely an application of the established Dunkl Bessel-pair literature plus the new angular defect.

### 3.10 Corollary 2 — power weights and shell extremizers

The power-weight constant is consistent with the one-dimensional logarithmic transform:
\[
C_{n,\chi}(\alpha)
=\frac{(d_k-2+\alpha)^2}{4}+\lambda_n-\alpha\mu_\chi.
\]
The completed-square expression is an algebraic identity. The shell correction \(\pi^2/\log^2(r_2/r_1)\) is the first Dirichlet eigenvalue on the logarithmic interval.

**Checks:**

1. **Nonnegativity of the completed-square term.** For \(n\geq1\), the factor \(n+d_k-2-\mu_\chi\) is nonnegative under the stated bound \(\mu_\chi\leq2\gamma_k=d_k-N\). For \(n=0\), \(\mu=0\), so the formula is also nonnegative.
2. **Sharpness on the punctured space.** The infimum is the bottom of a constant-coefficient one-dimensional operator on the full logarithmic line. It is generally not attained because the minimizing profile is constant in the transformed coordinate and is not square-integrable. The nonattainment statement is plausible, but the exact assumptions on the weighted \(L^2\) integral and on the weak mode decomposition must be used.
3. **The \(N=1\) zero cases.** The two formal zero values \(\alpha=1-2k\) and \(1+2k\) should be checked separately against the even and odd modes. The odd formal zero-mode \(r^{-2k}\operatorname{sgn}x\) is not admissible at both ends because of logarithmic divergence; this is a good and necessary caveat.
4. **Shell equality.** The radial sine in \(\log r\) is the first Dirichlet eigenfunction. Equality requires that the angular component lie entirely in the minimizing eigenspaces. The claim that equality holds “iff” this form should specify complex-valued \(Y\) or real-valued \(Y\), and allow arbitrary linear combinations within the minimizing angular eigenspace.
5. **Symmetry-breaking classification.** For \(\alpha>\alpha_{\rm crit}\), the radial mode is no longer minimizing. Any minimizing mode has \(\mu_\chi>0\), hence is orthogonal to the trivial representation under the spherical measure. A nonzero real-valued continuous function orthogonal to constants changes sign. This reasoning is sound provided the minimizing set is nonempty and the minimum is attained; the quadratic growth in \(n\) gives attainment.

**Verdict:** mathematically plausible and attractive as an explicit application, but much of the radial spectral calculation is standard. The mode-crossing classification is the more interesting part.

### 3.11 Coxeter tables and the \(\mathbb Z_2^N\) cascade

The displayed formulas pass the elementary trace checks:

- \(A_{N-1}\) in the ambient \(\mathbb R^N\): \(M_k=k(NI-J)\), so \(\|M_k\|=Nk\).
- \(B_N\): symmetry forces \(M_k\) to be scalar, with scalar \(2k_s+2(N-1)k_\ell\).
- \(D_N\): scalar \(2(N-1)k\).
- \(I_2(m)\): the scalar is \(\gamma_k\), with the two conjugacy classes distinguished when \(m\) is even.
- \(\mathbb Z_2^N\): \(M_k=\operatorname{diag}(2k_1,\ldots,2k_N)\).

For \(\mathbb Z_2^N\), the parity character indexed by \(S\) has \(\mu_S=2\sum_{j\in S}k_j\), and its first possible polynomial degree is \(|S|\), realized by \(\prod_{j\in S}x_j\). The difference between the degree-\((m-1)\) and degree-\(m\) candidate constants gives
\[
\alpha_m=\frac{d_k+2m-3}{2k_m}.
\]
Since \(k_m\) is nonincreasing and the numerator strictly increases, the thresholds are strictly increasing. This part looks like a correct finite-dimensional minimization, not a deep independent theorem.

**Potential edge cases:**
- For \(A_{N-1}\), distinguish \(N=2\) and the essential one-dimensional representation; the ambient fixed line changes \(d_k\) and the interpretation of the threshold.
- For \(D_N\), \(D_3\cong A_3\); the formula is still consistent but the low-rank coincidence should be noted.
- For \(B_N\), if one multiplicity vanishes, the active subsystem changes type. The matrix formula remains valid, but the text should not call the active subsystem irreducible unless it is.
- For \(\mathbb Z_2^N\), equal \(k_j\)'s produce degeneracy within a degree, while the degree-crossing thresholds remain distinct. The text says this correctly.

## 4. Most Surprising vs. Weakest Claim

### (a) Single result with the highest potential value

**Main Theorem 1: the exact signed-potential Dunkl symmetrization threshold**
\[
rV'(r)\leq\alpha_{\rm crit}(R,k)V(r),
\qquad
\alpha_{\rm crit}(R,k)=\inf_{n,\chi:\,\mu_\chi>0}\frac{\lambda_n}{\mu_\chi}.
\]

This is the most compelling theorem because it identifies the exact obstruction to radial symmetrization through the first angular mode and a computable Coxeter-representation invariant. It improves the known 2025 result under \(V'\leq0\), and it predicts a genuine interval of increasing weights for which signed-potential symmetrization persists when \(N\geq2\). If the necessity direction is proved at the stated \(C^1\) regularity, this is a clean, sharp theorem with a credible audience in analysis and Dunkl harmonic analysis.

### (b) Weakest / most vulnerable claim

**Main Theorem 2(3)(b): the “narrow local crossing persists on every domain” assertion.**

It is the least supported by the surrounding structure. A narrow interval of large \(V'/V\) is not automatically harmless: the test function in the criterion can concentrate on precisely that interval, and the transformed potential contains the derivative \(V'\) itself. The claim must control all such concentrating profiles, every angular mode, and all possible scale-interval geometries while keeping \(1\leq V\leq2\). Without an explicit construction and a uniform estimate, this reads as a speculative existence statement rather than a theorem. The related strict-separation assertion in 2(3)(c) is almost as vulnerable because it requires a carefully engineered potential and a uniform positivity estimate over an entire cone of concave functions.

## Overall referee recommendation

**Do not submit this package as a single undifferentiated novelty claim.** Separate it into a sharp symmetrization paper and a one-dimensional variational/concave-envelope paper, unless the latter is genuinely the conceptual engine and can be proved at a level that makes the combined story coherent.

Minimum requirements before a serious submission:

1. State and prove the degree estimate \(\mu_\chi\leq n\|M_k\|_{\rm op}\) in full.
2. Give a complete \(H^1_{k,0}\) density/extension proof for Lemma 1, including arbitrary multiplicities.
3. Compare explicitly with Nguyen–Nguyen–Pham (2025), Theorem 1.2, and explain that the new threshold sharpens their \(V'\leq0\) hypothesis.
4. Give a rigorous localized-mode proof of necessity in Main Theorem 1, including the signed-\(W\) quantifier.
5. State the precise definition of \(\dot H^1\) on finite, half-infinite and infinite intervals, and prove the concave-envelope duality rather than citing it informally.
6. Supply explicit constructions for Main Theorem 2(3)(b) and (c). These are not acceptable as bare existence claims.
7. Treat \(k=0\), \(N=1\), active reducible systems, and finite versus infinite radial endpoints as separate cases wherever the proof changes.

**Final assessment:** there is a plausible publishable core, but the novelty is concentrated in Main Theorem 1 and the genuinely proved parts of Main Theorem 2. Lemma 1, most of Lemma 2, the Bessel-pair corollary, the power-weight calculation, and the Coxeter tables are mostly established machinery or transparent consequences. The strongest claim is promising; the most ambitious concave-envelope assertions are not yet referee-proof on the information supplied.

---

## References checked

1. D. T. Nguyen, P. V. Nguyen and H. T. T. Pham, “Hardy inequalities with Bessel pair for Dunkl operator,” *Advanced Nonlinear Studies* 25 (2025), no. 4, 1127–1141. DOI: [10.1515/ans-2023-0198](https://doi.org/10.1515/ans-2023-0198).  
   Particularly Theorems 1.1 and 1.2.

2. J. Lyu, Y. Jin, S. Shen and L. Tang, “Weighted Hardy–Rellich Inequality for Dunkl Operators,” *Mathematics* 11 (2023), 1487. DOI: [10.3390/math11061487](https://doi.org/10.3390/math11061487).

3. D. T. Nguyen, P. V. Nguyen and H. T. T. Pham, “\(L^p\) Hardy’s identities and inequalities for Dunkl operators,” *Analysis and Mathematical Physics* (2022). DOI: [10.1515/ans-2022-0020](https://doi.org/10.1515/ans-2022-0020).

4. A. X. Do, N. Lam and G. Lu, “A new approach to weighted Hardy–Rellich inequalities: improvements, symmetrization principle and symmetry breaking,” *Journal of Geometric Analysis* 34 (2024). DOI: [10.1007/s12220-024-01812-5](https://doi.org/10.1007/s12220-024-01812-5).

5. Beurling–Deny theory of Dirichlet forms and normal contractions; see, for example, the standard account in the theory of symmetric Dirichlet forms. The abstract Markovianity criterion is classical and should not be claimed as new.

*Scope note:* The prior-art check above is targeted, not an exhaustive MathSciNet/zbMATH/Google Scholar search. No unverified theorem numbers or DOIs have been supplied. A final novelty claim should include a systematic search of the references and citing papers of the 2025 Dunkl symmetrization article.
