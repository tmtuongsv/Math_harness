<!-- idea-pack-slug: 2026-dunkl-hardy-symmetry-breaking -->
<!-- idea-round: 1 -->
<!-- idea-pack-hash: d2d130725bee -->
<!-- reviewer-role: blind_novelty -->
<!-- reviewer-model: GPT-6 -->

# Round 1 Blind Novelty & Counterexample Probe
## 2026-dunkl-hardy-symmetry-breaking

**Scope.** Independent web-based prior-art search and mathematical audit of the four candidate results in the supplied blind pack. The author's bibliography and novelty framing were not used. This is a preliminary referee-style assessment, not a substitute for checking the complete proofs and the full reference lists of the cited papers.

---

## 1. Blind Verdict

PARTIALLY KNOWN

The broad Hardy/Bessel-pair framework, spherical \(h\)-harmonic separation, and a Dunkl symmetrization principle are already present in the literature, including a directly relevant 2025 paper. The potentially distinctive contribution is the proposed representation-sensitive angular threshold \(\alpha_{\mathrm{crit}}\), together with the exact weighted-energy defect, the Markov threshold, and the shell/power-weight phase diagram; these claims are not established as new by this search and require careful proof-level scrutiny.

---

## 2. Independent Prior-Art Recognition

### 2.1. Candidate Lemma 1: angular decomposition and jump-kernel identity

**Immediate prior art**

1. **Spherical \(h\)-harmonic decomposition is standard Dunkl theory.** The polar decomposition of the Dunkl Laplacian and the eigenvalue
   \[
   \lambda_n=n(n+N+2\gamma_k-2)
   \]
   are standard. The literature gives the orthogonal decomposition into spherical \(h\)-harmonics and the polar-coordinate formula for \(\Delta_k\). See Margit Rösler's lecture notes, *Dunkl Operators: Theory and Applications*, and the monograph *Analysis on \(h\)-Harmonics and Dunkl Transforms* by Dai and Xu.

2. **The group-algebra scalar is a standard representation-theoretic consequence.** Since \(k\) is \(G\)-invariant, the weighted sum of reflections is invariant under conjugation. Consequently the corresponding element of \(\mathbb C[G]\) is central, and acts by a scalar on each irreducible representation by Schur's lemma. The displayed scalar
   \[
   \mu_\chi=\sum_{\alpha\in R^+}k(\alpha)
   \left(1-\frac{\chi(\sigma_\alpha)}{\chi(1)}\right)
   \]
   is therefore natural and, by itself, is not a deep new theorem. The bounds \(0\leq\mu_\chi\leq2\gamma_k\) follow from the fact that each reflection has eigenvalues \(+1,-1\) in a real representation.

3. **The weighted jump identity appears to be an integration-by-parts refinement of the standard Dunkl energy identity.** The unweighted identity is consistent with the usual difference-term representation of the Dunkl quadratic form. The radial \(V'\)-term is also consistent with differentiating the radial weight in the integration by parts. I did not locate this exact weighted pointwise-kernel formula in the searched sources; its novelty should be claimed narrowly, if it survives a full reference check.

**Relevant sources**

- Margit Rösler, *Dunkl Operators: Theory and Applications* (lecture notes): [PDF](https://math.uni-paderborn.de/fileadmin-eim/mathematik/AG_Harmonische_Analysis/Publications_Roesler/opsf_leuven.pdf).
- C. F. Dunkl, *Dunkl Operators and Related Special Functions*, in *Encyclopedia of Special Functions: The Askey-Bateman Project* (2020), pp. 187–216, [DOI: 10.1017/9780511777165.008](https://doi.org/10.1017/9780511777165.008).
- C. F. Dunkl, M. F. E. de Jeu and E. M. Opdam, “Singular polynomials for finite reflection groups,” *Transactions of the AMS* 346 (1994), 237–256. (Useful background on the representation theory of polynomial spaces; not a direct source for the proposed theorem.)

**Assessment.** The harmonic expansion and centrality are standard machinery. The genuinely checkable lemma-level contribution is the exact weighted energy identity and the precise way the central operator enters the radial mode energy. Avoid presenting the whole lemma as novel without distinguishing these components.

### 2.2. Candidate Theorem 1: universal first-mode spectral threshold

**Immediate prior art**

- The eigenvalue formula for spherical \(h\)-harmonics is standard.
- The scalar action of a central element on irreducibles is standard finite-group representation theory.
- The matrix \(M_k=2\sum_{\alpha\in R^+}k(\alpha)\alpha\otimes\alpha/|\alpha|^2\) is a natural reflection-covariant second-moment matrix. Its scalar form on each irreducible real Coxeter component follows from invariance and irreducibility.

I did not find, in the searched sources, the exact inequality
\[
\mu_\chi\leq n\|M_k\|_{\mathrm{op}}
\]
or the claimed universal minimization of \(\lambda_n/\mu_\chi\) at degree one. These are plausible candidates for the central new spectral statement, but the proof must establish the inequality for every nonzero \(h\)-harmonic isotypic component, not merely for arbitrary homogeneous polynomials.

**Potential proof route.** On degree one, the action of \(S_k\) is exactly the matrix \(M_k\). The claimed degree-\(n\) estimate should be proved by a precise operator/representation argument, perhaps by controlling the action of the reflection sum on the degree-\(n\) harmonic subspace. Do not infer it solely from the fact that a degree-\(n\) polynomial has \(n\) factors: the harmonic projection and the representation decomposition must be respected.

### 2.3. Candidate Theorem 2: Bessel-pair Hardy inequalities with angular defect

**Very close prior art — this is the most important overlap**

Duy Tuan Nguyen, Phong Van Nguyen and Hien Thi Thu Pham, “Hardy inequalities with Bessel pair for Dunkl operator,” *Advanced Nonlinear Studies* 25 (2025), no. 4, 1127–1141, DOI [10.1515/ans-2023-0198](https://doi.org/10.1515/ans-2023-0198).

The paper explicitly:
- develops Bessel-pair Hardy inequalities in the Dunkl setting;
- uses spherical \(h\)-harmonic expansions to handle general, not only \(G\)-invariant, functions;
- proves a general symmetrization principle for weighted Dunkl Hardy inequalities;
- gives a theorem under \(V\geq0\) and \(V'\leq0\) relating the full Dunkl-gradient inequality to radial-derivative and radial-function inequalities.

This makes the general Bessel-pair method and the general goal of Dunkl symmetrization known. The candidate's proposed \(\Phi_V\) is potentially a sharper mode-by-mode correction: it appears to retain the lowest angular defect rather than imposing the sufficient monotonicity condition \(V'\leq0\). That refinement may be new, but must be compared line-by-line with the 2025 theorem and its proof.

A related earlier paper is “\(L^p\) Hardy's identities and inequalities for Dunkl operators,” *Analysis and Mathematical Physics* (2022), DOI [10.1515/ans-2022-0020](https://doi.org/10.1515/ans-2022-0020). It develops \(p\)-Bessel pairs and Hardy identities in the Dunkl setting and reduces the radial Bessel-pair condition to the effective dimension \(d_k=N+2\gamma_k\).

**Assessment.** Theorem 2's Bessel-pair ground-state mechanism is substantially known. The possible novelty is the sharp angular-defect term \(\Phi_V\), its exact characterization by \(\alpha_{\mathrm{crit}}\), and its use for general non-\(G\)-invariant functions.

### 2.4. Candidate Theorem 3: necessary-and-sufficient symmetrization

The 2025 Nguyen–Nguyen–Pham paper already proves a Dunkl symmetrization principle under \(V'\leq0\). The candidate condition
\[
rV'(r)\leq\alpha_{\mathrm{crit}}V(r)
\]
would extend that sufficient condition because \(\alpha_{\mathrm{crit}}>0\) when \(k\not\equiv0\). The extension is plausible as a sharper threshold, but it is not simply the same theorem.

There is also classical non-Dunkl prior art: weighted Hardy symmetrization principles compare full-gradient inequalities with radial inequalities. The 2025 Dunkl paper itself cites the corresponding classical results.

The claimed distinction between arbitrary-sign \(W\) and \(W\geq0\) is mathematically meaningful. For sign-changing or unrestricted potentials, a local negative angular defect can potentially be detected by a suitably chosen test function and a potential adapted to that test. For nonnegative \(W\), the quantifier is weaker, and a localized negative angular defect need not by itself force failure of every such implication because radial kinetic energy can offset it.

**Assessment.** The broad symmetrization principle is known. The exact necessary-and-sufficient threshold and the nonnegative-potential counterexample are the potentially new parts. The latter must be stated with its precise quantifiers: “for every measurable \(W\geq0\)” is a strong assertion and should not be conflated with a single selected potential.

### 2.5. Candidate Theorem 4: Markov threshold, sharp constants, shell extremizers, and cascade

This theorem combines several distinct subjects.

1. **Beurling–Deny / Markov property.** The general principle that a Dirichlet form decreases under normal contractions is classical. For a jump form, the sign of the jump kernel is central. See the Beurling–Deny criteria and standard Dirichlet-form references such as Fukushima, Oshima and Takeda, *Dirichlet Forms and Symmetric Markov Processes*. A threshold derived from the exact Dunkl jump kernel could be a useful application, but it should be framed as a Dunkl-specific characterization, not as a new Beurling–Deny principle.

2. **Weighted Hardy constants in Dunkl settings.** Weighted Hardy and Hardy–Rellich inequalities for Dunkl operators already exist. For example, Jielin Lyu, Yongyang Jin, Shoufeng Shen and Li Tang, “Weighted Hardy–Rellich Inequality for Dunkl Operators,” *Mathematics* 11 (2023), 1487, [DOI: 10.3390/math11061487](https://doi.org/10.3390/math11061487), uses spherical \(h\)-harmonic decomposition and obtains explicit constants, optimal in some cases.

3. **Logarithmic radial transformation.** The appearance of \(\pi^2/\ln^2(r_2/r_1)\) on a shell is the ordinary first Dirichlet eigenvalue on the interval \((\ln r_1,\ln r_2)\) after the standard ground-state/conjugation transformation. This part is structurally classical. The new content, if correct, is the angular-mode minimization that selects the relevant \(n,\chi\), the equality classification, and its transition as \(\alpha\) varies.

4. **The \(\mathbb Z_2^N\) cascade.** The reduction to subsets of coordinates and the ordering of the \(k_i\) makes an exact finite sequence of crossings plausible. The threshold formula should be checked directly from the minimization over subsets and degrees; it is not established by the generic Dunkl Hardy literature found in this search.

**Assessment.** The individual ingredients are mostly classical or already present in Dunkl analysis. The strongest possible novelty is the combined exact phase diagram, especially the representation-sensitive mode selection and the \(\mathbb Z_2^N\) cascade.

---

## 3. Theorem-by-Theorem Triviality & Counterexample Audit

### 3.1. Candidate Lemma 1

#### (a) Centrality and scalar \(\mu_\chi\)

- **Likely correct under the stated assumptions.** Conjugation by \(g\in G\) permutes the reflection hyperplanes, and \(G\)-invariance of \(k\) preserves the coefficients. Thus \(\sum_{\alpha\in R^+}k(\alpha)\sigma_\alpha\) is central.
- **Check root conventions.** The sum is over positive roots, one representative per reflection hyperplane. This is harmless for a reduced root system. If the definition of “root system” permits non-reduced systems or multiple root lengths on the same line, clarify whether each reflection is counted once or with multiplicity.
- **Reality and bounds.** For real reflection representations, \(\chi(\sigma)/\chi(1)\) is real and lies in \([-1,1]\), so each summand lies in \([0,2k(\alpha)]\). State explicitly that \(\chi\) ranges over complex irreducibles and that the central element is self-adjoint in the relevant unitary representation.

#### (b) Joint diagonalization formula

- **Main issue: normalization of the angular basis.** The formula is correct only if the \(Y_{n,\chi,j}\) are orthonormal with respect to the spherical \(h_k\)-measure and the radial coefficients \(u_{n,\chi,j}\) use that normalization. State this explicitly.
- **Multiplicity notation.** Define \(m(n,\chi)\) precisely. Is it the dimension of the \(\chi\)-isotypic subspace, the multiplicity of \(\chi\), or the number of basis vectors? These are not interchangeable when \(\dim\chi>1\).
- **Complex-valued functions.** Specify the Hermitian inner product convention and whether \(|\nabla_k u|^2=\sum_j|T_ju|^2\). The formula should then use absolute squares and real \(\mu_\chi\).
- **Absolute convergence.** For \(u\in C_c^\infty(\Omega)\), absolute convergence is plausible from smooth angular spectral decay, but it needs a stated spectral estimate. For \(H_{k,0}^1\), the energy identity should first be proved on smooth functions and extended by density; do not claim pointwise coefficient identities without explaining the limiting argument.
- **Boundary regularity.** The extension assumes \(V\in C^1([r_1,r_2])\). Clarify the meaning when the shell is open and how the trace/approximation works.

#### (c) Pointwise jump-kernel identity

- The formula is an **integral identity**, not a pointwise identity. Rename it “integrated jump-kernel identity” to avoid a misleading claim.
- The coefficient
  \[
  \frac{|\alpha|^2}{\langle\alpha,x\rangle^2}V(r)-\frac{V'(r)}r
  \]
  is consistent with a one-dimensional check for \(R=\{\pm1\}\): for an odd test function, the difference between the Dunkl and ordinary gradient energies produces exactly the factor \(k(V/x^2-V'/|x|)\) after accounting for the squared reflection jump.
- **Hyperplane singularities.** The formula contains \(\langle\alpha,x\rangle^{-2}\), while the measure contains \(|\langle\alpha,x\rangle|^{2k(\alpha)}\). For small \(k(\alpha)\), the individual integral need not be absolutely integrable for arbitrary smooth \(u\) unless the jump vanishes to suitable order. But \(u(x)-u(\sigma_\alpha x)\) vanishes linearly in the normal coordinate, so its square cancels the denominator. State this cancellation and justify integrability.
- **Complex functions.** Use \(|u(x)-u(\sigma_\alpha x)|^2\), as in the candidate, and ensure the integration-by-parts proof takes real parts of cross terms.
- **No immediate counterexample found** to the displayed identity under the stated compact-support and regularity assumptions.

### 3.2. Candidate Theorem 1

#### (a) Matrix identity

The formula
\[
M_k|_{W_\ell}=\frac{2\gamma_\ell}{N_\ell}I_{W_\ell}
\]
is plausible and follows from the fact that \(M_k\) is symmetric and commutes with the irreducible orthogonal action on \(W_\ell\). A clean proof is: \(M_k\) commutes with \(G_\ell\); each eigenspace is \(G_\ell\)-invariant; irreducibility forces a single eigenvalue; take the trace, which is \(2\gamma_\ell\).

Check the decomposition if the root system is non-essential: the orthogonal complement \(V_0=(\operatorname{span}R)^\perp\) is correctly in the kernel. If \(k\) vanishes on some irreducible components, those components also have zero eigenvalue; the formula still works.

#### (b) Bound \(\mu_\chi\leq n\|M_k\|_{\mathrm{op}}\)

This is the crucial nontrivial estimate. Do not treat it as automatic from centrality. It requires a proof on each \(h\)-harmonic isotypic component. A proof based on the full homogeneous polynomial representation must explain why restriction to the harmonic subspace preserves the estimate.

#### (c) Critical ratio and strict first-mode attainment

Assuming the preceding estimate, the conclusion is algebraically plausible:
\[
\frac{\lambda_n}{\mu_\chi}
\geq \frac{n+d_k-2}{\|M_k\|_{\mathrm{op}}}.
\]
For \(n\geq2\), this is strictly larger than \((d_k-1)/\|M_k\|_{\mathrm{op}}\) whenever \(d_k>1\). Degree one realizes equality on a component attaining the largest eigenvalue of \(M_k\).

- **Edge case \(N=1\).** The separate statement \(\alpha_{\mathrm{crit}}=1\) for \(k>0\) is consistent with the \(A_1\) reflection representation: the odd degree-one mode has \(\mu=2k\), while \(\lambda_1=2k\).
- **Edge case \(k\equiv0\).** The infimum is over no positive \(\mu_\chi\), so defining \(\alpha_{\mathrm{crit}}(R,0)=+\infty\) is a convention and should be separated from the formula.
- **Lower bound.** The stated estimate
  \[
  \alpha_{\mathrm{crit}}\geq1+\frac{N-1}{2\gamma_k}
  \]
  follows if \(\|M_k\|_{\mathrm{op}}\leq2\gamma_k\). This is valid but not generally sharp. Do not replace \(\|M_k\|_{\mathrm{op}}\) by \(2\gamma_k/N\) for reducible systems with unequal component multiplicities.
- **Irreducible case.** If \(M_k=(2\gamma_k/N)I\), then the displayed closed form follows. This includes irreducible \(G\)-actions with \(G\)-invariant multiplicity.

**Potential counterexample search.** I did not find a counterexample to Theorem 1 from the stated assumptions. The estimate \(\mu_\chi\leq n\|M_k\|\) is the principal proof bottleneck.

### 3.3. Candidate Theorem 2

#### (a) Definition and continuity of \(\Phi_V\)

The assertion that \(\Phi_V\leq0\) is immediate from the degree-zero trivial representation, for which \(\lambda_0=\mu_{\mathrm{triv}}=0\). Continuity is plausible but should be proved: locally, if \(V>0\), the positive \(n^2V/r^2\) growth dominates the at-most-linear \(nV'/r\) term, so only finitely many angular degrees can minimize on a compact radial subinterval. The infimum is then locally a minimum of finitely many continuous functions.

The definition should explicitly exclude zero isotypic spaces, as the candidate does.

#### (b) Characterization \(\Phi_V\equiv0\)

Assuming Theorem 1, the equivalence
\[
\Phi_V(r)=0
\quad\Longleftrightarrow\quad
rV'(r)\leq\alpha_{\mathrm{crit}}V(r)
\]
is plausible. When \(V'\leq0\), every angular term is nonnegative and the trivial degree-zero mode gives zero. When \(V'>0\), the threshold is the infimum of \(\lambda_n/\mu_\chi\).

Be precise: this is a pointwise-in-\(r\) equivalence, and “\(\Phi_V\equiv0\)” means on the entire interval.

#### (c) Bessel-pair inequality

The ground-state identity for the radial one-dimensional Bessel pair is classical. The new step is inserting the lowest angular defect:
\[
\lambda_nV/r^2-\mu_\chi V'/r\geq\Phi_V(r).
\]
If Lemma 1 is correct, this gives the claimed inequality.

- The Bessel pair requires a positive solution \(\varphi\) of the corresponding one-dimensional equation. State the exact regularity and whether \(\varphi\) is \(C^2\), positive on the open interval, and unique only up to scaling.
- The displayed remainder involves \(\mathcal R(u/\varphi)\), the ordinary radial derivative. This is consistent because \(\varphi\) is radial.
- The assumptions \(W\in C\) and \(V\in C^1\) may be insufficient for a classical Bessel ODE unless the equation is understood weakly or \(W,V\) have additional regularity. Spell this out.

**Prior-art warning.** The general Dunkl Bessel-pair Hardy inequality is already in Nguyen–Nguyen–Pham (2025) and in the earlier \(L^p\) Dunkl Hardy-identity literature. Novelty must be attached to the sharp angular correction, not to the ground-state transform itself.

### 3.4. Candidate Theorem 3

#### (a) Equivalence for arbitrary-sign \(W\)

This is a strong assertion and needs a careful quantifier statement. The theorem appears to say that, under the threshold condition on \(V\), for each admissible \(W\), the full inequality (A), radial-derivative inequality (B), and radial-function inequality (C) are equivalent.

- The implication (A) \(\Rightarrow\) (C) is immediate by restriction to radial functions.
- For radial \(u\), \(\nabla_k u\) is not generally just the ordinary radial derivative pointwise, but the integrated radial energy relation should reduce to the radial derivative energy because reflection differences vanish.
- (B) \(\Rightarrow\) (A) follows if the angular part of the energy is nonnegative under \(rV'\leq\alpha_{\mathrm{crit}}V\).
- The difficult direction is the claimed necessity when the threshold fails. A negative angular defect at one radius must be converted into a compactly supported test function and then into a potential \(W\) for which (C) holds but (A) fails. Give this construction explicitly; a pointwise negative coefficient alone is not yet a counterexample to an integrated inequality.

The claimed equivalence among \(W\in L^1_{\mathrm{loc}}\), continuous \(W\), and smooth compactly supported \(W\) should be justified by local approximation while preserving the inequality tests. These classes are not literally equivalent as sets; the statement must mean that the universal implication holds for each of the three test classes.

#### (b) Nonnegative-\(W\) counterexample

This is plausible in principle but is the most delicate part of Theorem 3. The failure of a pointwise angular comparison does not automatically imply failure of the implication for all nonnegative potentials. On a bounded shell, radial kinetic energy can control a localized negative angular defect.

To make the counterexample convincing:
1. Specify \(R\), \(k\), and the exact smooth \(V\) on \(A_2(1,3)\).
2. Verify \(\max rV'/V>\alpha_{\mathrm{crit}}\) explicitly.
3. Prove for **every measurable \(W\geq0\)** that radial validity implies full validity. Do not demonstrate this only for one selected \(W\).
4. Clarify whether “measurable” means locally integrable and whether the integrals are allowed to take \(+\infty\).

No explicit counterexample or proof was supplied in the stripped statement, so this part remains unverified.

### 3.5. Candidate Theorem 4

#### (a) Beurling–Deny threshold \(\alpha_{\mathrm{BD}}=1\)

The integrated jump identity gives the coefficient
\[
V(r)\frac{|\alpha|^2}{\langle\alpha,x\rangle^2}-\frac{V'(r)}r.
\]
Since \(|\langle\alpha,x\rangle|\leq|\alpha|r\), the coefficient is nonnegative whenever \(rV'\leq V\). This proves sufficiency for the pointwise jump-kernel comparison and strongly suggests the Markov contraction property.

Necessity is subtler. If \(rV'>V\) somewhere, the coefficient for a root \(\alpha\) becomes negative in a conical neighborhood of the \(\alpha\)-axis. To prove failure of \(\mathcal E(|u|)\leq\mathcal E(u)\), construct a smooth test function with opposite signs on a small pair of reflected neighborhoods and control the other reflection edges. Merely observing one negative coefficient is not by itself a complete proof, because the total form sums over all roots.

Also:
- \(|u|\) need not be \(C_c^\infty\), so state the form domain in which \(\mathcal E(|u|)\) is evaluated.
- Distinguish the Markov property \(\mathcal E(|u|)\leq\mathcal E(u)\) from the full normal-contraction property of a Dirichlet form. For a closed quadratic form, the latter is the standard Dirichlet-form condition; the absolute-value inequality alone may require an additional argument.
- The \(k\not\equiv0\) condition matters. For \(k=0\), the form is the local weighted gradient form, and the absolute-value contraction holds for every positive \(V\), with no \(rV'\leq V\) restriction.

#### (b) Three regimes

The proposed separation is algebraically coherent if Theorems 1 and 4.1 hold:
- \(\alpha\leq1\): the jump-kernel coefficients are nonnegative;
- \(1<\alpha\leq\alpha_{\mathrm{crit}}\): the form is not Markovian, but the angular defect remains nonnegative;
- \(\alpha>\alpha_{\mathrm{crit}}\): some nontrivial angular mode has negative defect.

This is a useful conceptual distinction: pointwise Markovianity is governed by the universal geometric threshold \(1\), while radial symmetrization is governed by the representation-dependent threshold \(\alpha_{\mathrm{crit}}\).

Be careful at endpoints. At \(\alpha=\alpha_{\mathrm{crit}}\), the lowest angular defect vanishes in degree one; this is not symmetry-breaking. At \(\alpha=1\), the Markov condition is non-strict.

#### (c) Power-weighted constants

The expression
\[
C_{n,\chi}(\alpha)=
\frac{(d_k-2+\alpha)^2}{4}+\lambda_n-\alpha\mu_\chi
\]
is consistent with the logarithmic radial conjugation and the angular energy decomposition. The second expression is an algebraic completion of the square:
\[
C_{n,\chi}(\alpha)=
\frac{(\alpha+d_k-2-2\mu_\chi)^2}{4}
+(n+\mu_\chi)(n+d_k-2-\mu_\chi).
\]

- For \(N\geq2\), the second factor is nonnegative because \(\mu_\chi\leq2\gamma_k\), so
  \(n+d_k-2-\mu_\chi\geq n+N-2\geq0\).
- For \(N=1\), only the degree-zero trivial mode and degree-one sign mode occur under the stated convention. The two zero-constant exponents \(1-2k\) and \(1+2k\) are consistent with those two modes.
- The odd zero mode \(u_0(x)=|x|^{-2k}\operatorname{sgn}(x)\) satisfies \(Tu_0=0\) formally. It is not in the finite-RHS class on the whole punctured line at the stated critical exponents; the logarithmic divergence must be mentioned to reconcile it with “sharp but never attained.”
- The claim that the best constant is never attained on \(\mathbb R^N\setminus\{0\}\) is consistent with the logarithmic radial variable: the one-dimensional extremal profile is not compactly supported and cannot be in the finite-energy class on the full line. A proof should explicitly treat the zero-constant exceptional cases.

#### (d) Shell constant and equality cases

The additive term
\[
\frac{\pi^2}{\ln^2(r_2/r_1)}
\]
is exactly the first Dirichlet eigenvalue of the logarithmic radial interval. This is a standard one-dimensional spectral contribution, not an independent novel constant.

The equality profile is consistent with the ground-state transform:
\[
u(r,\xi)=r^{(2-\alpha-d_k)/2}
\sin\!\left(\frac{\pi}{\ln(r_2/r_1)}\ln\frac r{r_1}\right)Y(\xi).
\]
However, verify the following:
- \(Y\) is a finite linear combination of minimizing angular modes;
- the equality statement is in the stated \(H_{k,0}^1\) space, with traces zero at both radial boundaries;
- all minimizing \((n,\chi)\) are included, including multiplicities;
- “unique up to scaling” is asserted only when the minimizing angular space is one-dimensional. The degree-zero radial mode is one-dimensional, but at a crossing or in a higher-dimensional minimizing isotypic space equality is not unique.

The claims “strictly non-radial, non-\(G\)-invariant, and sign-changing” above the threshold are plausible if every minimizing mode has \(\mu_\chi>0\). Such a mode is nontrivial under \(G\), and a positive-degree spherical \(h\)-harmonic is orthogonal to constants, hence changes sign. State this argument; do not infer sign change merely from non-radiality.

#### (e) \(\mathbb Z_2^N\) cascade

For \(G=\mathbb Z_2^N\), the irreducibles are parity characters indexed by subsets \(S\subset\{1,\ldots,N\}\), and
\[
\mu_S=2\sum_{i\in S}k_i.
\]
The least degree supporting that character is \(|S|\), represented by the product of the corresponding coordinates. If the \(k_i\) are ordered decreasingly, the minimizing subset of size \(m\) consists of the first \(m\) coordinates. The competing affine functions are therefore
\[
m(m+d_k-2)-2\alpha\sum_{i=1}^m k_i.
\]
The crossing between \(m-1\) and \(m\) occurs at
\[
\alpha_m=\frac{d_k+2m-3}{2k_m},
\]
which matches the proposed formula.

This is a clean derivation, conditional on proving that no higher-degree harmonic in the same parity character can beat the minimal degree. Since \(\lambda_n\) increases with \(n\), that final step should be straightforward for \(d_k\geq1\), but write it explicitly.

**Potential edge cases**
- \(r=0\) (all multiplicities zero) is excluded by the positive \(k_1,\ldots,k_r\) convention; say so.
- If some \(k_i\) are equal, thresholds remain strictly increasing because the numerator increases by \(2\). At a threshold, two adjacent mode families tie.
- At \(\alpha=\alpha_m\), the minimizing angular space is the direct sum of the two adjacent subset-mode families; include this degeneracy in the equality classification.

---

## 4. Most Surprising vs. Weakest Claim

### (a) Most surprising / potentially highest-value result

**Theorem 1, especially the universal degree-one minimization of \(\lambda_n/\mu_\chi\), together with its use in the exact symmetry-breaking threshold.**

If the estimate
\[
\mu_\chi\leq n\|M_k\|_{\mathrm{op}}
\]
is correct for every spherical \(h\)-harmonic isotypic component, it gives a compact and representation-sensitive spectral principle. It explains why the first angular mode controls the transition for every finite Coxeter system, including reducible systems with unequal multiplicities. This is the most conceptually distinctive statement in the pack and the key input that could make the subsequent phase diagram more than a collection of special-case inequalities.

The strongest paper would make this theorem the centerpiece, prove it in a self-contained representation-theoretic way, and then derive the Hardy and shell results as consequences.

### (b) Weakest / most vulnerable claim

**Theorem 4.1's “if and only if” Beurling–Deny characterization, followed closely by Theorem 3's nonnegative-\(W\) counterexample.**

The sufficient direction \(rV'\leq V\) is strongly suggested by the jump-kernel identity. The necessity direction is more delicate because the energy is a sum over all reflections; one negative root coefficient does not, without a localization argument, automatically produce a test function for which the total contraction inequality fails. The proof must isolate a reflected pair while controlling all other reflection contributions.

The nonnegative-\(W\) counterexample is also highly exposed to a referee challenge: the statement quantifies over every measurable nonnegative potential. A concrete \(V\), plus a rigorous spectral or variational comparison on the whole shell, is required. A numerical plot or one selected \(W\) would not prove it.

### Overall publication strategy

1. **Do not sell the paper as a new Dunkl Hardy/Bessel-pair theory.** That area and a Dunkl symmetrization theorem already exist.
2. **Lead with the spectral threshold theorem.** Make the degree-one principle and the matrix \(M_k\) the main novelty claim.
3. **Present the weighted jump identity as the mechanism** connecting the spectral threshold to both radial symmetrization and Markovianity.
4. **Separate the two thresholds clearly:** \(\alpha_{\mathrm{BD}}=1\) is geometric/jump-kernel based; \(\alpha_{\mathrm{crit}}\) is representation- and multiplicity-dependent.
5. **Treat the shell extremizers and \(\mathbb Z_2^N\) cascade as exact consequences**, while acknowledging that the logarithmic Poincaré contribution itself is classical.
6. **Before submission, verify all regularity and domain statements.** In particular, justify the \(H_{k,0}^1\) extension, the singular hyperplane integrals, the Bessel ODE regularity, and the form-domain meaning of \(\mathcal E(|u|)\).

---

## Web sources checked

1. Nguyen, Duy Tuan; Nguyen, Phong Van; Pham, Hien Thi, “Hardy inequalities with Bessel pair for Dunkl operator,” *Advanced Nonlinear Studies* 25 (2025), no. 4, 1127–1141. DOI: [10.1515/ans-2023-0198](https://doi.org/10.1515/ans-2023-0198). This is the closest direct prior art for Bessel-pair inequalities and Dunkl symmetrization.
2. “\(L^p\) Hardy's identities and inequalities for Dunkl operators,” *Analysis and Mathematical Physics* (2022). DOI: [10.1515/ans-2022-0020](https://doi.org/10.1515/ans-2022-0020). Prior art for Dunkl \(p\)-Bessel pairs and Hardy identities.
3. Lyu, Jielin; Jin, Yongyang; Shen, Shoufeng; Tang, Li, “Weighted Hardy–Rellich Inequality for Dunkl Operators,” *Mathematics* 11 (2023), 1487. DOI: [10.3390/math11061487](https://doi.org/10.3390/math11061487). Prior art for weighted Dunkl inequalities using spherical \(h\)-harmonics and explicit constants.
4. Rösler, Margit, *Dunkl Operators: Theory and Applications*, lecture notes. [PDF](https://math.uni-paderborn.de/fileadmin-eim/mathematik/AG_Harmonische_Analysis/Publications_Roesler/opsf_leuven.pdf). Background on root systems, Dunkl operators, harmonic analysis and related structures.
5. Dunkl, C. F., “Dunkl Operators and Related Special Functions,” in *Encyclopedia of Special Functions: The Askey-Bateman Project* (2020), pp. 187–216. DOI: [10.1017/9780511777165.008](https://doi.org/10.1017/9780511777165.008). Standard background on finite reflection groups, Dunkl operators and \(h\)-harmonics.
6. Keller, Matthias; Lenz, Daniel; Wojciechowski, (book/lecture text), *Graphs and Discrete Dirichlet Spaces*, Appendix C, “Dirichlet Forms and Beurling–Deny Criteria.” [PDF](https://www.math.uni-potsdam.de/fileadmin/user_upload/Prof-GraphTh/Keller/KellerLenzWojciechowski_GraphsAndDiscreteDirichletSpaces_wu_version.pdf). General background for Markov/Dirichlet-form criteria.

**Search limitation.** This was a targeted web search, not an exhaustive MathSciNet, zbMATH, Zentralblatt, or citation-network review. The absence of an exact match for the matrix bound, weighted jump identity, or cascade is not proof of novelty. Before making a novelty claim, search the cited 2025 article's full bibliography and references citing it, then search the exact formulas and terminology independently.
