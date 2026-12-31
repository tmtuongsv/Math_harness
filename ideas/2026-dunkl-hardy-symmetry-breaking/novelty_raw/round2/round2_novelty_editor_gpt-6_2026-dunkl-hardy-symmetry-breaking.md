<!-- idea-pack-slug: 2026-dunkl-hardy-symmetry-breaking -->
<!-- idea-round: 2 -->
<!-- idea-pack-hash: f2e60d681153 -->
<!-- reviewer-role: novelty_editor -->
<!-- reviewer-model: GPT-6 -->

# RUTHLESS STEP-0 IDEA NOVELTY & RIGOR AUDIT — ROUND 2

## 1. Overall Verdict

PIVOT

The first-mode threshold mechanism is mathematically plausible and potentially publishable, but the blueprint is not ready for promotion: several foundational identities and domain extensions are asserted more strongly than the proof architecture supports, while the most ambitious nonnegative-potential theorem is not actually closed by the argument given. The project should be narrowed to a rigorously proved signed-potential symmetrization theorem and its spectral threshold; the Beurling–Deny classification and the universal \(W\geq0\) persistence statement should remain separate conjectural extensions until independently proved.

## 2. Overlap, Folklore & Hidden Prior-Art Audit

### 2.1 Main Theorem 1: weighted Dunkl symmetrization for signed potentials

1. **Nguyen, Nguyen & Pham (2025), “Hardy inequalities with Bessel pair for Dunkl operator,” *Advances in Nonlinear Studies* 25(4), 1127–1141, DOI 10.1515/ans-2023-0198. — CLOSE PRECEDENT.** Their Theorem 1.2 proves the same three-way equivalence between the full Dunkl-gradient inequality, the radial-derivative inequality, and the radial-test-function inequality under \(V'\leq0\). Their Theorem 1.1 gives the Bessel-pair inequality in the same setting. This is not peripheral background: it is the direct predecessor and already contains the central symmetrization question. The proposed advance is the sharp extension from \(V'\leq0\) to \(rV'\leq\alpha_{\rm crit}V\), with signed \(W\). That is a legitimate candidate novelty if the sharp necessity proof and the exact spectral constant survive scrutiny. The claimed repairs of regularity defects in the predecessor are useful but are not, by themselves, a novelty contribution.

2. **Duy, Lam & Lu, “Hardy and Hardy–Rellich type inequalities with Bessel pairs,” *Journal of Geometric Analysis* 32 (2022), DOI 10.1007/s12220-021-00847-2. — CLOSE PRECEDENT.** The Euclidean theorem gives first-order weighted Hardy symmetrization for arbitrary radial \(V\geq0\), with no monotonicity restriction and signed \(W\). Thus the proposed Dunkl threshold is genuinely about the reflection contribution; it must not be advertised as a new general first-order symmetrization principle. The distinction \(k=0\) versus \(k\ne0\) is essential and should be emphasized.

3. **Bessel-pair / ground-state transform literature, including Ghoussoub–Moradifam and the 2025 Dunkl paper. — CLOSE PRECEDENT.** The one-dimensional radial inequality and Picone/ground-state transform are established machinery. Corollary 1 is not independently novel merely because it is written with an angular defect. The contribution, if any, is the exact Dunkl angular defect and the threshold under which it vanishes.

4. **Verdict on the claimed “exact characterization”: VERIFIED GAP (provisional).** The searched literature confirms the \(V'\leq0\) Dunkl result and the unrestricted Euclidean result. I did not locate an earlier theorem with the proposed \((d_k-1)/\|M_k\|_{\rm op}\) threshold for general Dunkl multiplicities. This is only a provisional gap, not a proof of priority. A MathSciNet/zbMATH and citation-chain search is still required before using “first” or “exact” in the title or abstract.

### 2.2 Proposition 1: carré-du-champ and integrated jump identity

1. **Velicu (2020), “A note on the Dunkl Laplacian,” *Journal of Functional Analysis* 279 (2020), 108695, arXiv:1811.11118. — CLOSE PRECEDENT.** The blueprint itself attributes the explicit Dunkl carré-du-champ formula to this work. The formula is established input, not a new theorem. The new-looking part is the radial-weight integration identity and its use to isolate the \(V'/r\) reflection correction. The manuscript must state precisely which identity is taken from Velicu and which weighted integration-by-parts step is new.

2. **Dunkl polar decomposition and spherical \(h\)-harmonic theory (Dunkl; Rösler; Dai–Xu). — CLOSE PRECEDENT.** The eigenvalues \(\lambda_n=n(n+d_k-2)\), completeness of the spherical \(h\)-harmonics, and radial separation are standard structural facts. Proposition 1(1) is consequently an identity-level result assembled from known machinery, not a standalone breakthrough.

3. **Verdict: INCREMENTAL / VERIFIED GAP.** I found no directly matching published weighted jump-kernel identity in the searched material. But this is a technical lemma supporting the main theorem, not a paper-level novelty claim. Do not oversell “zero cross-root gap” as a discovery; the absence of cross-root terms follows from the carré-du-champ representation and invariance.

### 2.3 Proposition 2: first-mode spectral threshold

1. **Finite reflection-group representation theory and Schur's lemma. — CLOSE PRECEDENT.** The scalar action of a central element on irreducible representations, together with the trace computation on irreducible reflection blocks, is standard. The formula
   \[
   M_k|_{W_\ell}=(2\gamma_\ell/N_\ell)I
   \]
   is a short consequence of invariance and trace, not a deep new spectral theorem.

2. **Tensor-power / union-bound estimate for reflections. — CLOSE PRECEDENT.** The operator inequality
   \[
   I-\sigma^{\otimes n}\preceq\sum_{j=1}^n(I-\sigma)^{(j)}
   \]
   is an elementary tensor estimate for an involution. Summing over roots gives the advertised bound. This is a clean proof device, but the proof is short once the representation embedding is justified.

3. **The exact minimization at degree one: VERIFIED GAP (provisional).** The inequality \(\mu_\chi\leq n\|M_k\|_{\rm op}\) gives
   \[
   \frac{\lambda_n}{\mu_\chi}\geq\frac{n+d_k-2}{\|M_k\|_{\rm op}},
   \]
   and degree one realizes the lower bound on a block attaining the operator norm. This appears to give the claimed strict separation for \(n\geq2\) when \(N\geq2\). I found no matching prior formula in the searches performed. The novelty is the exact constant in the symmetrization threshold, not the Schur-lemma calculation itself.

4. **Classical Coxeter table: TRIVIAL once the block formula is proved.** The listed \(A\), \(B\), \(D\), \(I_2(m)\), and \(\mathbb Z_2^N\) values are trace/eigenvalue calculations. They are useful checks and examples, not separate results.

### 2.4 Main Theorem 2: positivity preservation and Markov property

1. **Beurling–Deny theory for symmetric forms. — EXACT OVERLAP at the abstract level.** The equivalence between the first Beurling–Deny inequality and positivity preservation of the associated semigroup is classical Dirichlet-form theory. The normal-contraction criterion for Markovianity is also standard. The paper can claim a new coefficient criterion for this particular weighted Dunkl form, not a new Beurling–Deny principle.

2. **Velicu's unweighted Dunkl carré du champ. — CLOSE PRECEDENT.** At \(V\equiv1\), the contraction inequality is already available from the nonnegative jump contribution. The candidate novelty is the exact weighted condition \(rV'\leq V\).

3. **Verdict: VERIFIED GAP (provisional), but high proof risk.** The threshold is a natural consequence of the proposed jump identity: the least geometric coefficient occurs when \(x\) is parallel to a root. The necessity construction is plausible, but its “zero contamination” assertion for every other root must be proved geometrically for all finite Coxeter systems, not inferred from two numerical tests.

### 2.5 Corollary 2 and Example 1: sharp constants and mode crossings

1. **Classical logarithmic radial transform and one-dimensional Dirichlet Poincaré inequality. — EXACT OVERLAP as methods.** The shell correction \(\pi^2/\log^2(r_2/r_1)\) follows from the logarithmic coordinate and the first Dirichlet eigenvalue on an interval. It is not a new spectral phenomenon by itself.

2. **Weighted Dunkl Hardy–Rellich literature.** Tang–Chen–Shen–Jin (2022) and Lyu–Jin–Shen–Tang (2023) use spherical \(h\)-harmonic expansions to derive weighted Dunkl inequalities. These are CLOSE PRECEDENTS for the separation-of-variables method, although the proposed first-order exact mode envelope and shell extremizers are different claims.

3. **\(\mathbb Z_2^N\) parity cascade: INCREMENTAL.** Once the parity characters, minimal degrees, and affine-in-\(\alpha\) mode constants are known, the crossing thresholds are obtained by comparing adjacent modes. The explicit cascade is a useful illustration, not a standalone breakthrough.

### 2.6 Literature-search limitations

The web search confirmed the direct 2025 Dunkl symmetrization paper, the 2022 Euclidean Bessel-pair symmetrization paper, the 2020 Dunkl carré-du-champ source as cited by the blueprint, and existing weighted Dunkl Hardy–Rellich work. It did not provide authenticated access to MathSciNet or the complete zbMATH record set, and I did not independently verify every bibliographic item listed in the blueprint. In particular, the cited 2026 arXiv preprint and several 2024/2026 symmetry-breaking references require a fresh identifier/title/author check. Treat all unconfirmed entries as **[UNVERIFIED — CHECK]** and do not repeat them as verified prior art until checked.

## 3. Triviality & Collapse Test (Theorem-by-Theorem)

| Candidate result | Rating | Hostile assessment |
|---|---|---|
| Proposition 1(1), joint mode diagonalization | INCREMENTAL | Follows from polar Dunkl decomposition plus weighted integration by parts. The nontrivial point is the exact \(V'/r\) term and its sign. A complete derivation is needed, but this is unlikely to carry a paper alone. |
| Proposition 1(2), integrated jump-kernel identity | INCREMENTAL | Essentially the weighted carré-du-champ identity. Once the precise carré-du-champ formula and radial integration by parts are written correctly, the result is short. |
| Proposition 1(3), Lipschitz and \(H_{k,0}^1\) extension | KILL pending proof | The extension to the Dunkl Sobolev completion is not automatic. The blueprint asserts control of the ordinary gradient and singular jump quotients by the Dunkl \(H^1\)-norm, including \(k(\alpha)>1/2\), without proving the needed weighted Hardy/trace estimate. |
| Proposition 2(1), block formula for \(M_k\) | TRIVIAL | Schur's lemma plus trace on each irreducible active block. |
| Proposition 2(2), \(\mu_\chi\leq n\|M_k\|\) | INCREMENTAL | The tensor inequality is elementary, but the equivariant embedding of the Dunkl harmonic space into the tensor power must be stated and justified carefully. |
| Proposition 2(3), \(\alpha_{\rm crit}=(d_k-1)/\|M_k\|\) and degree-one attainment | SOLID if fully proved | This is the key spectral calculation. It is short after the preceding estimate, but it supplies the sharp constant in the main theorem. |
| Proposition 2(4), classical Coxeter values | TRIVIAL | Direct substitutions into the block formula. |
| Main Theorem 1(1), signed-\(W\) equivalence | SOLID if fully proved | Sufficiency is modewise. Necessity requires a carefully controlled concentrating radial ground state and smooth compactly supported potential approximation. This is the main publishable core. |
| Main Theorem 1(2), failure of necessity for \(W\geq0\) | KILL pending proof | The proposed concave-Harnack and absorption argument is the least secure part of the blueprint. The stated proof sketch does not yet establish a uniform estimate sufficient for all modes, all admissible \(W\), and the limiting procedure. |
| Main Theorem 2(1), exact first Beurling–Deny threshold | SOLID if necessity construction works | Sufficiency follows from the jump identity and the scalar contraction inequality. Necessity is plausible by localization near a root direction, but “all other roots contribute identically zero” needs a general geometric proof. |
| Main Theorem 2(2), closed-form Markov characterization | KILL pending domain proof | The normal-contraction property on the closed form domain requires a rigorous composition/closure argument. It cannot be concluded solely from a formal identity on smooth compactly supported functions. |
| Main Theorem 2(3), three power-weight regimes | TRIVIAL conditional corollary | Once the two thresholds are proved, the regime diagram is immediate. Do not count it as an independent theorem. |
| Corollary 1, angular-defect Bessel-pair inequality | INCREMENTAL | Standard one-dimensional ground-state/Picone identity plus the modewise lower envelope. Novelty lies only in the exact \(\Phi_V\) formula and its vanishing criterion. |
| Corollary 2(1), punctured-space sharp constant | INCREMENTAL | Logarithmic conjugation and minimization over angular modes. The equality/nonattainment discussion needs endpoint-integrability checks, especially in rank one. |
| Corollary 2(2), shell constant and extremizers | INCREMENTAL | The \(\pi^2/\log^2\) term is ordinary one-dimensional Poincaré theory after conjugation. The Dunkl contribution is the mode minimizing set. |
| Example 1, \(\mathbb Z_2^N\) cascade | TRIVIAL | Adjacent affine mode crossings yield the formula. It is an effective example, not a central novelty claim. |

### 3.1 What collapses immediately

- The Coxeter constants collapse to trace calculations.
- The three-regime power-weight picture collapses to comparing the already-defined numbers \(1\) and \(\alpha_{\rm crit}\).
- The shell gap collapses to the first Dirichlet eigenvalue in logarithmic radius.
- The Bessel-pair corollary collapses to the standard one-dimensional ground-state identity once the angular defect lower bound is known.

The manuscript should therefore have one central theorem: the exact signed-potential symmetrization threshold. The remaining statements should be positioned as supporting lemmas or corollaries, not presented as a collection of equally novel main results.

## 4. Fatal Flaw, Counterexample & Hypothesis-Gap Hunt

### 4.1 Proposition 1: weighted identities

1. **Check the coefficient and normalization root by root.** The jump term has a factor \(1/2\), and the reflection sum is over one positive root per reflection hyperplane. A change of root normalization must leave \(|\alpha|^2/\langle\alpha,x\rangle^2\) invariant. The manuscript should derive the identity directly from the stated definition of \(T_j\), not rely on a convention-dependent citation.

2. **The \(H_{k,0}^1\) extension is not justified.** The blueprint says the ordinary gradient and every singular jump quotient are controlled by the Dunkl \(H^1\)-norm, even for multiplicities above \(1/2\). This is a substantial weighted-Sobolev assertion. The weight \(h_k\) degenerates on reflection hyperplanes, and standard \(A_2\)-weight arguments do not cover arbitrary \(k\geq0\). Supply a rootwise estimate with the exact hypotheses, or remove the claim and formulate the identity only on smooth/Lipschitz functions where the integrals are directly meaningful.

3. **The Lipschitz extension needs a precise definition.** A compactly supported Lipschitz function on \(\Omega\) need not be smooth across reflection hyperplanes. State the representative, the a.e. meaning of the ordinary gradient, and prove convergence of both sides under the chosen approximation.

4. **Absolute convergence of the three mode sums is asserted, not shown.** Give a spectral-tail estimate using smoothness of \(u\) on the sphere and the growth of \(\lambda_n\). Do not infer absolute convergence merely from Parseval.

### 4.2 Proposition 2: representation theory and edge cases

1. **Prove the representation embedding.** The line \(\mathcal P_n\simeq\mathcal H_n(k)\hookrightarrow\operatorname{Sym}^n(\mathbb R^N)\) needs a precise equivariant isomorphism, including the convention for complexification and the nonessential case where the active roots span a proper subspace.

2. **Handle \(N=1\) separately throughout.** The sphere is \(\mathbb S^0\), only degrees 0 and 1 occur, and the “strict for all \(n\geq2\)” statement is vacuous. The formulas for \(A_1\), the odd formal zero mode, and the two zero values of the Hardy constant must be checked directly.

3. **The claim \(\alpha_{\rm crit}=1\iff N=1\) for \(k\ne0\) needs its assumptions stated.** The inequality \(\|M_k\|\leq2\gamma_k\) gives the advertised lower bound, but equality conditions should be explicit. In particular, distinguish reducible active subsystems and inactive Euclidean directions.

4. **The term “uniquely attained” is ambiguous.** The infimum is attained at degree one, but potentially on several irreducible blocks if the maximal values \(2\gamma_\ell/N_\ell\) tie. Say “attained only in degree one” rather than “uniquely attained” unless uniqueness of the angular subspace is separately imposed.

5. **Classical tables require convention checks.** The \(A_{N-1}\) ambient and essential-space formulas use different ambient dimensions. The paper must not switch between them without explicitly tracking \(d_k\), the radial measure, and the degree-one representation.

### 4.3 Main Theorem 1: signed potentials

1. **The necessity construction is the bottleneck.** The test \(u_n(r,\xi)=\chi(r)e^{-ng(r)}Y_1(\xi)\) must be inserted into the exact mode identity. Show explicitly that the radial ground-state residual is exponentially small while the negative angular defect is of order \(n^{-1/2}\), including all constants and the effect of smoothing \(W_n\).

2. **The smooth minorant step is underexplained.** From \(W_n\in C\) one needs a \(C_c^\infty\) function \(\widetilde W_n\leq W_n\) with a quantitatively controlled error. State a lemma and prove it. The phrase “smooth downward minorant” is not a proof.

3. **Do not conflate the four quantifier classes.** The equivalence between “for every \(W\in L^1_{\rm loc}\),” “for every continuous \(W\),” and “for every smooth compactly supported \(W\)” is a statement about universal quantification over classes, not pointwise equivalence for a fixed \(W\). State the logic explicitly.

4. **Check the radial-test class when \(r_1=0\) or \(r_2=\infty\).** Compact support avoids endpoint terms, but the function-space notation and smoothness at the puncture must be consistent.

### 4.4 Main Theorem 1(2): nonnegative \(W\)

This part should be removed from the current theorem until a complete proof exists.

1. **The concavity argument is not enough as written.** A positive concave function in the transformed coordinate does give interior comparison bounds under suitable endpoint geometry, but the blueprint must specify the boundary-value problem, the interval on which the maximum \(M\) is taken, and constants uniform in \(W,\theta,\varepsilon\). “Universal Harnack bound” is not self-explanatory.

2. **The Lax–Milgram coercivity must be written out.** The radial inequality (C) gives a nonnegative quadratic form, while the \((1-\theta)\) factor is intended to make it coercive. Prove the coercivity on the exact Dirichlet space, with the correct weighted measure and boundary conditions. If \(W\) is merely measurable, first establish the result for bounded truncations.

3. **The absorption estimate is the decisive missing lemma.** The claim that an integral over the shrinking interval \(I_\varepsilon\) can be absorbed by one-dimensional FTC and Cauchy–Schwarz must include the dependence on \(\varepsilon\), the Harnack constants, and the mode parameters. It must be uniform over the finite set of modes with \(\lambda_n/\mu_\chi<A\). Show the inequality, not just its strategy.

4. **The perturbation \(V_\varepsilon\) needs quantitative control.** Verify positivity, smoothness on the closed shell, the exact maximum of \(rV_\varepsilon'/V_\varepsilon\), and uniform upper/lower bounds. Explain why the chosen profile still permits the desired radial inequality for every \(W\) under consideration.

5. **The \(W_M\uparrow W\) limit needs a domain argument.** Monotone convergence on the right side is valid only after the inequalities are established for every truncation and the left side is fixed. Address the case where the limiting right side is infinite.

Without these steps, the universal assertion “for every measurable nonnegative potential \(W\)” is far stronger than the proof provided.

### 4.5 Main Theorem 2: Beurling–Deny and Markovianity

1. **The local coefficient test is plausible but the necessity construction must be made uniform.** For a selected root \(\alpha\), localize near \(x_0=r_0\alpha/|\alpha|\). For every other root \(\beta\), prove either orthogonality or positive separation of reflected supports. Include the case of parallel roots and the chosen reduced-root convention.

2. **The sign comparison must use the correct difference.** The local gradient terms for \(u\) and \(|u|\) agree a.e.; the jump terms do not. Write the exact expression for \(\mathcal E(u)-\mathcal E(|u|)\), with the factor \(2k(\alpha)\), before taking the localization limit.

3. **First Beurling–Deny is not the same statement as Markovianity.** The first inequality controls absolute values/positivity preservation. Normal contractions are the stronger Markov property. The proof of part (2) must establish all normal contractions, not merely \(T(t)=|t|\).

4. **The closed-form statement requires domain invariance.** Prove \(T\circ u\in H_{k,0}^1\) for every normal contraction and prove the energy inequality after approximation. A formal pointwise inequality on \(C_c^\infty\) does not automatically extend to the closure.

5. **Boundary values at \(r_1,r_2\).** The condition is stated on \([r_1,r_2]\) in part (2) but on the open interval in part (1). Explain why endpoint values are relevant for the closed shell form and whether continuity makes the two conditions equivalent.

### 4.6 Corollary 1 and Corollary 2

1. **\(\Phi_V\) definition.** Prove local finiteness of the minimizing modes uniformly on compact radial intervals. The growth estimate must account for \(\mu_\chi\leq n\|M_k\|\), and the \(k=0\) convention must be handled separately.

2. **Bessel-pair regularity.** The definition assumes \(\varphi\in C^1\) and \(p\varphi'\in C^1\). State positivity of \(\varphi\) and enough local integrability of \(W\) to justify Picone integration by parts. If \(W\) is only continuous, this is manageable but should be explicit.

3. **Nonattainment on the punctured space.** Prove the claim for every \(\alpha\), including critical exponents and the rank-one odd formal zero mode. “Logarithmic divergence at both endpoints” should be computed in the relevant weighted measure, not asserted generically.

4. **Shell equality.** Establish that the equality class lies in \(H_{k,0}^1\), and that no other angular modes can tie except those in \(\mathcal M(\alpha)\). Explain the complex-valued versus real-valued formulation.

5. **Sign-changing conclusion.** Orthogonality to constants implies zero weighted spherical mean, hence a nonzero real-valued eigenfunction changes sign. For complex-valued combinations, “sign-changing” is not defined; state the real-valued version or use “not of one sign.”

6. **Rank-one exception.** The statement “for \(d_k>1\), below threshold the radial minimizer is unique” should be checked against the \(N=1\) two-mode decomposition and the critical crossing at \(\alpha=1\).

### 4.7 Concrete counterexample tests the author must run

- \(N=1\), \(A_1\), \(k>0\): test every claimed equivalence and both Hardy zero exponents directly from \(T f=f'+k(f(x)-f(-x))/x\).
- \(N=2\), \(A_2\) and \(B_2\): choose a root direction and verify the Beurling–Deny localization against every other reflection.
- Reducible \(R=R_1\sqcup R_2\) with unequal \(2\gamma_\ell/N_\ell\): verify that the maximal block alone determines the threshold.
- Reducible \(R\) with a tie \(2\gamma_1/N_1=2\gamma_2/N_2\): verify the wording and multiplicity of degree-one minimizers.
- \(k\to0^+\): check that \(\alpha_{\rm crit}\to\infty\) and that the \(k=0\) Euclidean case is recovered without a discontinuous logical gap.
- \(V(r)=r^\alpha\) with \(\alpha=1\), \(\alpha=\alpha_{\rm crit}\), and values just above each threshold.
- Multiplicities on both sides of \(1/2\): test the claimed \(H_{k,0}^1\) control near a reflection hyperplane.
- A potential \(W\geq0\) with narrow high spikes and a sequence of bounded truncations: test every uniformity claim in Main Theorem 1(2).

## 5. Honest Significance & Venue Calibration

### 5.1 Reach / Target / Safe

- **Reach: Journal of Functional Analysis / Journal of Geometric Analysis — currently unrealistic.** The paper presently combines a sharp threshold, a nonnegative-potential persistence theorem, a form-theoretic classification, exact constants, and a mode-crossing cascade. But the key domain and uniform-absorption arguments are still sketches. A JFA/JGA referee will not accept “verified numerically” as a substitute for the weighted Sobolev and form-domain proofs.
- **Target: Advances in Nonlinear Studies / Journal of Mathematical Analysis and Applications — plausible after substantial narrowing and proof completion.** The direct predecessor is in *Advances in Nonlinear Studies*, so a genuinely sharp extension with a complete necessity argument could be a reasonable target. JMAA is plausible for a technically sound functional-inequality paper, but not with unresolved core lemmas.
- **Communications in Contemporary Mathematics — ambitious.** The result would need a clear conceptual advance beyond a sharp coefficient computation, likely a robust structural theorem explaining the separation between angular symmetrization and Markovianity.
- **Safe: Proceedings of the AMS / Archiv der Mathematik — possible only for a sharply focused and fully correct core.** Do not treat these as automatic fallback venues; the main theorem must still be complete and the novelty over the 2025 Dunkl paper unmistakable.
- **Unpublishable in current form.** This is a blueprint with asserted proof closure, not a submission-ready proof. The claims involving the closed form and universal nonnegative \(W\) are currently unsupported at the level required for publication.

### 5.2 What would raise the paper by one tier?

The single most valuable upgrade is a complete, sharp theorem proving the signed-\(W\) symmetrization equivalence with the exact constant \((d_k-1)/\|M_k\|_{\rm op}\), including a fully quantified necessity construction and a clean treatment of reducible root systems. This is the core result. The Markovianity comparison can then be a short second theorem if its form-domain proof is rigorous. The \(W\geq0\) persistence result should not be used to inflate the paper unless its uniform Harnack/absorption lemma is independently established.

## 6. Mandatory Conditions Before Writing LaTeX

1. **Freeze the main claim.** Make Main Theorem 1(1), the signed-potential sharp threshold, the sole central theorem. Do not promote the current full bundle unchanged.
2. **Prove Proposition 1(2) from the definitions.** Include all constants, the radial integration-by-parts identity, and the exact regularity required of \(V\).
3. **Resolve Proposition 1(3).** Either prove the ordinary-gradient and jump-term estimates in \(H_{k,0}^1\) for all stated multiplicities, or remove the extension and formulate only what is justified.
4. **Write a standalone representation lemma for Proposition 2.** Establish the equivariant realization of \(\mathcal P_n\), the tensor inequality, the central action, and the exact degree-one equality cases.
5. **Replace “uniquely attained” with precise language.** Account for ties between distinct active irreducible blocks.
6. **Prove the signed-potential necessity lemma in full.** Quantify the Gaussian concentration, cutoff error, negative angular contribution, and smooth minorant construction.
7. **Separate the four universal quantifier classes logically.** Prove the equivalence of the \(L^1_{\rm loc}\), continuous, and smooth compactly supported test-potential formulations without silently changing the test class.
8. **Quarantine Main Theorem 1(2).** Do not state the universal measurable \(W\geq0\) result as a theorem until the boundary-value problem, uniform Harnack estimate, finite-mode absorption, and monotone-limit argument are complete.
9. **Prove the Beurling–Deny necessity localization for arbitrary Coxeter systems.** Give a root-geometric separation lemma covering all other roots, including parallel-root conventions.
10. **Prove the Markov property on the closed form domain.** Establish normal-contraction stability of \(H_{k,0}^1\) and pass the energy inequality through the closure.
11. **Make endpoint hypotheses consistent.** Distinguish open annuli, finite shells, punctured balls, and the whole punctured space. State which results need \(V\in C^1([r_1,r_2])\), which need only \(C^1_{\rm loc}\), and where endpoint traces enter.
12. **Recheck every rank-one formula directly.** Include the two critical exponents and the nonattainment argument.
13. **Audit the shell extremizers.** Verify equality in the transformed one-dimensional problem and all angular multiplicities; distinguish real and complex-valued functions.
14. **Verify the classical Coxeter table independently.** Record the root-length and multiplicity conventions for \(A\), \(B\), \(D\), and \(I_2(m)\).
15. **Run the weighted-hyperplane tests analytically.** Numerical checks at a few systems do not prove the \(H^1\) extension or root-support separation.
16. **Authenticate the bibliography.** Check every DOI, arXiv identifier, journal volume, page range, and theorem number against publisher/arXiv/MathSciNet/zbMATH records. Mark unverified references as such; remove any reference that cannot be authenticated.
17. **Do not claim novelty from symbolic verification.** The scripts are sanity checks. They do not verify functional-analytic closure, density, uniform estimates, or theorem-level quantifiers.
18. **Only after items 1–10 are closed, promote the core theorem to `papers/`.** Treat the remaining corollaries as optional appendices or follow-up work.

---

## Sources consulted

- D. T. Nguyen, P. V. Nguyen & H. T. T. Pham, “Hardy inequalities with Bessel pair for Dunkl operator,” *Advances in Nonlinear Studies* 25(4) (2025), 1127–1141. DOI: 10.1515/ans-2023-0198. Publisher page: https://www.degruyterbrill.com/document/doi/10.1515/ans-2023-0198/html
- J. Wang, “Lp Hardy's identities and inequalities for Dunkl operators,” *Advances in Nonlinear Studies* 22(1) (2022), 416–435. DOI: 10.1515/ans-2022-0020. Publisher page: https://www.degruyterbrill.com/document/doi/10.1515/ans-2022-0020/html
- J. Lyu, Y. Jin, S. Shen & L. Tang, “Weighted Hardy–Rellich Inequality for Dunkl Operators,” *Mathematics* 11(6) (2023), 1487. DOI: 10.3390/math11061487. https://www.mdpi.com/2227-7390/11/6/1487
- A. Velicu, “A note on the Dunkl Laplacian,” *Journal of Functional Analysis* 279 (2020), 108695. DOI: 10.1016/j.jfa.2020.108695; arXiv:1811.11118. Bibliographic details are taken from the blueprint and should be rechecked against the publisher record.
- N. T. Duy, N. Lam & G. Lu, “Hardy and Hardy–Rellich type inequalities with Bessel pairs,” *Journal of Geometric Analysis* 32 (2022), Paper 109. DOI: 10.1007/s12220-021-00847-2. Bibliographic details are taken from the blueprint; the 2025 Dunkl paper reproduces the relevant Euclidean symmetrization theorem.
- Standard Beurling–Deny / Dirichlet-form theory: the first Beurling–Deny criterion characterizes positivity preservation of the associated symmetric semigroup; the Markov property is characterized by normal contractions. These are classical background results, not claimed as new here.

**Search caveat:** This is a targeted web audit, not a certified exhaustive MathSciNet/zbMATH novelty search. No priority claim should be made until those databases and the cited papers' reference chains have been checked.
