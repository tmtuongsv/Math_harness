<!-- idea-pack-slug: 2026-dunkl-hardy-symmetry-breaking -->
<!-- idea-round: 3 -->
<!-- idea-pack-hash: a7d103d275f7 -->
<!-- reviewer-role: novelty_editor -->
<!-- reviewer-model: GPT-6 -->

# ROUND 3 — HOSTILE NOVELTY & RIGOR AUDIT
## 2026-dunkl-hardy-symmetry-breaking

**Reviewer:** GPT-6  
**Role:** Hostile novelty editor / pre-manuscript gate  
**Audit basis:** The complete 31 December 2026 blueprint supplied in `01_hostile_novelty_editor.md`, including theorem statements, proof architecture, numerical-check claims, and bibliography claims. External literature checks were performed against publisher pages and indexed records available during this audit. This is not a claim of exhaustive MathSciNet/zbMATH coverage.

---

## 1. Overall Verdict

KILL

The blueprint is not ready for promotion to `papers/`: its two headline theorems are not presently supported by a complete, auditable proof, and the advertised Main Theorem 2 is being sold as a structural breakthrough before its one-dimensional duality and its passage back to the Dunkl problem have been established at the stated level of generality. The signed-potential threshold is the strongest salvageable component, but the current package overclaims its novelty, bundles several independent papers' worth of material, and contains unverified or internally unsupported assertions that cannot be repaired by numerical checks.

**Decision meaning:** KILL the present blueprint as a submission-ready project. This is not a claim that every mathematical statement is false. A narrowed replacement project centred on the signed-potential threshold may be reconsidered after the mandatory proof and literature work below.

---

## 2. Overlap, Folklore & Hidden Prior-Art Audit

### 2.1 Direct predecessors that materially constrain the novelty claim

1. **Duy Tuan Nguyen, Phong Van Nguyen, Hien Thi Thu Pham (2025), “Hardy inequalities with Bessel pair for Dunkl operator,” Advanced Nonlinear Studies 25(4), 1127–1141, DOI 10.1515/ans-2023-0198. — CLOSE PRECEDENT, and EXACT OVERLAP for the basic symmetrization architecture.**  
   The publisher's primary page confirms the bibliographic record and states that the paper establishes a general symmetrization principle for weighted Hardy inequalities with the Dunkl operator. Its Theorem 1.2 compares the full Dunkl-gradient inequality, the radial-derivative inequality, and the radial-function inequality under the hypothesis \(V'\leq0\). Its Theorem 1.1 provides the Dunkl Bessel-pair identity and uses spherical \(h\)-harmonic expansion. Consequently:
   - The use of Bessel pairs, radial derivative, spherical \(h\)-harmonics, and a full-versus-radial symmetrization implication is not new.
   - The monotone-weight case is already covered.
   - The proposed weighted energy decomposition and its immediate use to enlarge the sufficient range must be presented as an extension of this exact predecessor, not as a new framework.
   - The proposed exact threshold for arbitrary signed \(W\) is not established by that paper as far as the inspected primary text shows; it is the plausible novelty candidate, but requires a theorem-by-theorem comparison of assumptions, domains, and function classes.

   Primary source: https://doi.org/10.1515/ans-2023-0198  
   Publisher page: https://www.degruyterbrill.com/document/doi/10.1515/ans-2023-0198/html

2. **Nguyen Tuan Duy, Nguyen Lam, Guozhen Lu (2022), “\(p\)-Bessel Pairs, Hardy’s Identities and Inequalities and Hardy–Sobolev Inequalities with Monomial Weights,” Journal of Geometric Analysis 32(4), Article 109, DOI 10.1007/s12220-021-00847-2. — CLOSE PRECEDENT.**  
   The paper establishes a general symmetrization principle for Hardy inequalities with monomial weights and the Euclidean gradient, and develops \(p\)-Bessel-pair identities. It is not a theorem for the full Dunkl gradient, but it already supplies the weighted radial reduction and the monomial-weight mechanism invoked in the blueprint. The claimed contrast “Euclidean gradient has no restriction on radial \(V\), whereas the Dunkl gradient has a sharp threshold” is potentially meaningful, but must be stated as a comparison rather than as a wholly new symmetrization principle.  
   DOI: https://doi.org/10.1007/s12220-021-00847-2

3. **Dao Nguyen Anh, Nguyen Tuan Duy, Lam Hoang Nguyen, Nguyen Van Phong (2023), “Hardy-Sobolev Inequalities with Dunkl Weights,” Acta Mathematica Vietnamica 48, 133–149, DOI 10.1007/s40306-022-00494-x. — CLOSE PRECEDENT.**  
   This work establishes Hardy identities and inequalities with Dunkl weights and is cited in the 2025 paper as a source for Euclidean-gradient/radial-derivative identities with Dunkl measure. The present blueprint must isolate what is genuinely new in using the full \(\nabla_k\), rather than relying on the effective dimension \(d_k\) and the already-known radial ODE.  
   DOI: https://doi.org/10.1007/s40306-022-00494-x

4. **Andrei Velicu (2020), “Sobolev-type inequalities for Dunkl operators,” Journal of Functional Analysis 279(7), Article 108695, DOI 10.1016/j.jfa.2020.108695. — CLOSE PRECEDENT for the carré-du-champ input; exact identity must be checked against the paper.**  
   The blueprint attributes a Dunkl carré-du-champ formula and the unweighted contraction estimate to this paper. The publisher record confirms the article and its subject, but the inspected public abstract alone does not verify the exact formula quoted in the blueprint. Do not cite the formula as verified until the relevant lemma in the primary text has been checked. More importantly, the weighted identity with a nonconstant radial \(V\) is an additional calculation; it is not automatically covered by an unweighted contraction statement.  
   DOI: https://doi.org/10.1016/j.jfa.2020.108695

5. **J. Wang (2022), “\(L^p\) Hardy's identities and inequalities for Dunkl operators,” Advanced Nonlinear Studies 22(1), 416–435, DOI 10.1515/ans-2022-0020. — CLOSE PRECEDENT.**  
   This supplies \(L^p\) Hardy identities in the Dunkl setting, including identities restricted to \(G\)-invariant functions. It does not by itself settle the present signed-potential threshold, but it further reduces the novelty of the Bessel-pair and invariant-function parts.  
   DOI: https://doi.org/10.1515/ans-2022-0020

### 2.2 Adjacent symmetry-breaking literature

6. **Anh Xuan Do, Nguyen Lam, Guozhen Lu (2024), “A New Approach to Weighted Hardy-Rellich Inequalities: Improvements, Symmetrization Principle and Symmetry Breaking,” Journal of Geometric Analysis 34(12), Article 363, DOI 10.1007/s12220-024-01812-5. — CLOSE PRECEDENT, but not an exact first-order Dunkl overlap.**  
   The paper studies necessary and sufficient weight conditions for Hardy–Rellich inequalities and symmetry/symmetry breaking. It concerns higher-order Euclidean inequalities, not the first-order Dunkl reflection form. It is relevant to venue positioning and the language of symmetry breaking, but should not be represented as an earlier proof of the proposed Dunkl theorem.  
   DOI: https://doi.org/10.1007/s12220-024-01812-5

7. **Cristian Cazacu, Irina Fidel (2024), “Weighted Hardy–Rellich Type Inequalities: Improved Best Constants and Symmetry Breaking,” Revue Roumaine de Mathématiques Pures et Appliquées 69 (3–4), 397–413, DOI 10.59277/RRMPA.2024.397.413. — CLOSE PRECEDENT for symmetry-breaking methodology, not exact overlap.**  
   This paper compares full-gradient and radial-derivative constants and identifies nonradial extremals in a weighted Hardy–Rellich setting. The proposed first-order Dunkl result is structurally different, but the blueprint should explain the precise distinction rather than claim that weighted symmetry-breaking thresholds are a new theme.  
   DOI: https://doi.org/10.59277/RRMPA.2024.397.413

8. **L. Tang, H. Chen, S. Shen, Y. Jin (2022), “Weighted Hardy–Rellich Inequality for Dunkl Operators,” and J. Lyu, Y. Jin, S. Shen, L. Tang (2023), Mathematics 11(6), 1487. — CLOSE PRECEDENT for Dunkl angular-mode estimates.**  
   These papers concern second-order weighted Dunkl Hardy–Rellich inequalities and spherical \(h\)-harmonics. They do not settle the first-order threshold, but they make the general use of Dunkl spherical harmonics and coarse reflection estimates established technology. The proposed paper must not count “using \(h\)-harmonics” itself as a novelty claim.  
   2023 article: https://www.mdpi.com/2227-7390/11/6/1487

### 2.3 General one-dimensional and Dirichlet-form theory

9. **Ghoussoub–Moradifam Bessel-pair/Hardy theory and standard Sturm–Liouville ground-state transforms. — CLOSE PRECEDENT.**  
   The radial part of the blueprint is a one-dimensional Sturm–Liouville form after the substitution \(p(r)=r^{d_k-1}V(r)\). Ground-state representations, Picone identities, and Bessel-pair criteria are standard tools. Any contribution must lie in the exact optimization over admissible nonnegative potentials and the coupling to the Dunkl angular modes, not in the change of variables or Picone identity alone.

10. **Fukushima–Oshima–Takeda, *Dirichlet Forms and Symmetric Markov Processes*, 2nd ed. (2011), and classical Beurling–Deny theory. — EXACT OVERLAP for the abstract normal-contraction criterion; potentially new only for the explicit Dunkl-weighted threshold.**  
    The abstract statement that a closed symmetric form is Markovian exactly when it is stable under normal contractions is foundational. The new content, if correct, is the explicit computation of the threshold \(rV'\leq V\) for this particular weighted Dunkl form. The manuscript must not advertise “Markovianity characterization” as a new general principle.

11. **Optimal Hardy-weight and criticality theory for Sturm–Liouville/Schrödinger operators. — CLOSE PRECEDENT for the potential-optimization viewpoint.**  
    The proposed supremum over all nonnegative \(w\) satisfying \(-d^2/ds^2\geq w\) is related to the general theory of optimal Hardy weights and quadratic-form domination. A literature section must compare the claimed concave-envelope formula with one-dimensional Hardy-weight/criticality theory, not only with Dunkl papers. The searches performed here did not identify an exact prior statement of the particular least-concave-majorant formula; that absence is **not** enough to certify a verified gap.

### 2.4 Audit of the claimed “verified literature gap”

The blueprint says the literature was verified through Crossref, OpenAlex, arXiv, zbMATH Open, and primary PDFs through December 2026. That statement is not auditable from the supplied pack: no search log, database export, exact query set, or comparison table is included. One listed item, `arXiv:2612.43311`, was not independently located in the searches available for this review and must be marked **[UNVERIFIED — CHECK]** until its existence, title, authors, version, and relevance are confirmed. Do not reproduce its alleged result as established prior art before verification.

**Overlap classification summary**

| Candidate contribution | Classification | Editorial assessment |
|---|---|---|
| Dunkl Bessel-pair identities / radial ODE | EXACT OVERLAP in framework; CLOSE PRECEDENT in stated generality | Already present in the 2023/2025 Dunkl literature. |
| Symmetrization for \(V'\leq0\) | EXACT OVERLAP | Theorem 1.2 of Nguyen–Nguyen–Pham (2025). |
| Sufficiency for \(rV'\leq V\) | CLOSE PRECEDENT / near-immediate extension | Follows from the proposed weighted jump identity plus the Euclidean-gradient/radial comparison; not a headline theorem. |
| Exact signed-\(W\) threshold \(\alpha_{\rm crit}\) | VERIFIED GAP **not yet established**; plausible new result | No exact overlap identified in the checked sources, but the proof and exhaustive search are incomplete. |
| First-degree spectral optimization via \(M_k\) | CLOSE PRECEDENT in representation-theoretic method; possibly new computation | The tensor involution bound is elementary; the exact equality/attainment statement needs proof. |
| Concave-envelope duality | VERIFIED GAP **not certified**; plausible 1D lemma | No exact matching formula found in the searched sources. Must be compared with optimal Hardy-weight and obstacle/concave-envelope theory. |
| Green-function test is strictly insufficient | VERIFIED GAP **not certified** | A computational claim is not a proof of a strict separation example. |
| Markov threshold \(rV'\leq V\) | CLOSE PRECEDENT | Abstract Beurling–Deny theory is classical; explicit Dunkl computation may be new. |
| Power-weight constants / shell extremizers | CLOSE PRECEDENT / largely calculational | Must be separated from the genuinely new threshold results. |
| Coxeter table and \(\mathbb Z_2^N\) cascade | INCREMENTAL | Mostly finite-dimensional representation and affine-line comparison calculations. |

---

## 3. Triviality & Collapse Test (Theorem-by-Theorem)

### 3.1 Lemma 1 — weighted energy identities and \(H_{k,0}^1\) extension

**Rating: INCREMENTAL** for the identities; **KILL pending proof** for the asserted full-domain extension.

- The identity for \(V\equiv1\) is the Dunkl carré-du-champ / reflection-jump decomposition. The radial \(V\) correction follows from weighted integration by parts and the radial derivative of \(V\). This is a short calculation once the correct carré-du-champ formula is available.
- The mode decomposition follows from polar \(\Delta_k\), the eigenvalue \(\lambda_n=n(n+d_k-2)\), and diagonalization of the central group-algebra element \(S_k\). It is not a deep independent theorem.
- The claim that \(S_k\) is central is plausible because the multiplicity is \(G\)-invariant and reflections are conjugated by \(G\). The scalar on an isotypic component follows from Schur's lemma. These steps should be written with the correct real/complex representation conventions.
- The absolute convergence claim for the three mode sums is plausible for smooth compactly supported \(u\), but the proof must account for the angular \(h\)-Sobolev scale and the \(V'\)-term. “Repeated integration by parts” is not a substitute for a quantified summability argument.
- The `Lip_c` mollification argument has a geometric gap as written: the segment from \(x\) to \(\sigma_\alpha x\) need not remain in the annulus. It can be repaired by extending a compactly supported Lipschitz function by zero to all of \(\mathbb R^N\), but this extension and its Lipschitz constant must be stated. A naive local-domain mollification does not justify the claimed global estimate.
- The \(H_{k,0}^1\) extension is not fully proved merely by showing that \(\nabla u_m\) is Cauchy away from the reflection hyperplanes. One must identify the limiting weak gradient globally in the weighted space, identify the difference-quotient limits across reflection orbits, and prove that the identity has no hidden contribution concentrated on the hyperplanes. Since those hyperplanes have \(\mu_k\)-measure zero, this is likely manageable, but the supplied paragraph is not a complete proof for arbitrary \(k(\alpha)>1/2\).
- The blueprint's claim that the weighted form is closed on finite shells is straightforward from equivalence of weighted and unweighted form norms when \(V\) is bounded above and below. It does not, by itself, establish every asserted representation identity on the completed domain.

**Collapse test:** the smooth-core identities are essentially a few integrations by parts plus spectral expansion. They cannot carry the novelty claim.

### 3.2 Lemma 2 — first-mode spectral threshold

**Rating: INCREMENTAL**, with a potentially useful sharp equality statement.

- The identity
  \[
  M_k|_{W_\ell}=\frac{2\gamma_\ell}{N_\ell}I
  \]
  follows from invariance and trace on an irreducible active block. This is standard Schur-lemma bookkeeping.
- The tensor inequality
  \[
  I-\sigma_\alpha^{\otimes n}
  \preceq \sum_{m=1}^n (I-\sigma_\alpha)^{(m)}
  \]
  is an elementary eigenvalue inequality for commuting involutions. Summing over roots gives \(\mu_\chi\leq n\|M_k\|_{\rm op}\). This is not a breakthrough.
- The strict ratio for \(n\geq2\) follows from
  \[
  \frac{\lambda_n}{\mu_\chi}
  \geq \frac{n+d_k-2}{\|M_k\|_{\rm op}}
  >\frac{d_k-1}{\|M_k\|_{\rm op}}.
  \]
  The algebra is short once the operator bound is established.
- The “attained exclusively in degree one” assertion requires care. The equality case in the tensor inequality and the passage from \(\mathcal P_n\) into \(\operatorname{Sym}^n(\mathbb C^N)\) must be shown to exclude all degree-\(n\geq2\) equality cases. The displayed strict lower bound does this if the operator inequality is correct and \(\mu_\chi>0\), but the representation embedding and invariant inner product must be stated precisely.
- The formula \(\mu_\chi=\sum_\alpha k(\alpha)(1-\chi(\sigma_\alpha)/\chi(1))\) is valid only after fixing the convention for irreducible complex characters and the central group-algebra element. It is real because each reflection is an involution, but this should be explained.
- The bound \(\alpha_{\rm crit}\geq1+(N-1)/(2\gamma_k)\) is an immediate estimate from \(\|M_k\|_{\rm op}\leq2\gamma_k\), not a separate result.

**Collapse test:** a representation-theoretic lemma with a short proof. Useful as a technical input, not as a stand-alone headline contribution.

### 3.3 Main Theorem 1 — exact signed-potential threshold

**Rating: SOLID if fully proved; otherwise KILL. This is the best candidate for the paper's central theorem.**

- Sufficiency is immediate from Lemma 1 and the spectral inequality \(\lambda_n V/r^2-\mu_\chi V'/r\geq0\). This is a short corollary once the exact mode formula is rigorously established.
- The equivalence (B)\(\Leftrightarrow\)(C) is radial slicing and Fubini. It is elementary, although the admissible test-function class must be checked carefully.
- The nontrivial part is necessity from the assumption that radial tests pass for every smooth compactly supported signed \(W\). The exponential localization construction is plausible: a negative angular coefficient in a first mode is amplified relative to the radial cutoff cost. But the current proof sketch has a serious unclosed step.
- In particular, \(W_T=-(p\varphi_T')'/(\rho\varphi_T)\) is only as regular as \(p\), hence generally only continuous when \(V\in C^1\). The assertion that one can replace it by a smooth compactly supported **downward minorant** while keeping the weighted error negligible relative to the exponentially large test is not justified. A uniform approximation error \(\delta_T\) must be chosen after tracking the factor \(\varphi_T^2\rho\), and the support/size of the correction bump must be controlled. This is repairable but not automatic.
- The test function \(u_T=\theta(\psi)\varphi_TY_1\) is compactly supported because \(\theta(0)=0\), but the transition region must be explicitly chosen so that all radial cutoff energy is indeed confined to the region where the exponential factor is sufficiently small. The claimed \(O(T^2e^T)\) versus \(e^{3T/2}\) comparison requires uniform bounds on \(p,\rho,q_1,\psi'\), and the cutoff derivative. These constants are not supplied.
- The construction uses a degree-one eigenvector in the top eigenspace of \(M_k\). It must be verified that the selected \(Y_1\) is a valid real-valued spherical \(h\)-harmonic with the desired \(\mu_\chi=\|M_k\|_{\rm op}\) in reducible systems, not merely in the irreducible case.
- The result's scope is wider than the cited predecessor: arbitrary radial annuli/shells, \(V\in C^1\), and exact signed-potential necessity. This is the credible novelty. It is not yet “proved” by the proof architecture as written.

**Collapse test:** sufficiency collapses to a corollary; necessity does not. The novelty is the exact necessity construction, not the mode decomposition itself.

### 3.4 Main Theorem 2, Part 1 — concave-envelope Pythagoras/Picone/duality

**Rating: KILL pending a complete independent proof; potentially SOLID if repaired.**

The underlying one-dimensional statement is plausible, but it is the most ambitious and least audited part of the blueprint.

- The Pythagorean identity is plausible for the least concave majorant: on the contact set the derivatives agree almost everywhere, and on each noncontact component the majorant is affine. The orthogonality argument must handle infinitely many components and finite/infinite endpoints, not just a finite union of gaps.
- The Picone identity requires careful treatment of points where \(f=0\), where \(\widehat f=0\), and where the ratio \(f/\widehat f\) is not classically defined. A regularized formulation or an almost-everywhere statement with a limiting argument is required.
- The duality
  \[
  \sup_{w\geq0,\ -d^2/ds^2\geq w}
  \int w f^2
  =\int |(\widehat{|f|})'|^2
  \]
  is the actual mathematical engine. The upper bound via approximation of the concave majorant and Fatou is not enough unless the approximants lie in the operator form domain and the Hardy domination passes to them.
- The lower bound via \(w_\eta=-\varphi_\eta''/\varphi_\eta\) needs proof that \(\varphi_\eta>0\) on the support of its curvature, that \(w_\eta\) is smooth and compactly supported, that it is nonnegative, and that the Picone inequality proves the operator domination for every compactly supported test function. These assertions are plausible but are not “immediate”.
- The claimed compact support of \(\mu=-\widehat f''\) and the claim that its support lies where \(\widehat f\geq m_0>0\) need a careful endpoint analysis on finite, half-infinite, and whole-line scale intervals.
- The blueprint states equality for real nonnegative \(f\) and an inequality for complex \(f\). This distinction should be formalized; it is not merely a parenthetical detail.
- The term “exact Pythagorean and Picone identities” should not be used until all endpoint and zero-set cases have been proved.

**Collapse test:** if the 1D lemma is established, the application to each Dunkl mode is mostly a change of variables and a supremum argument. Thus the genuine difficulty is concentrated in a self-contained one-dimensional theorem, which must be isolated and proved before claiming the Dunkl characterization.

### 3.5 Main Theorem 2, Part 2 — exact NSC criterion for \(W\geq0\)

**Rating: INCREMENTAL conditional on Part 1; KILL until the regularity transfer is repaired.**

- The scale change \(ds=dr/p(r)\) correctly transforms the radial energy to \(\int|f'|^2ds\), and the angular term to \(\int\widetilde q_{n,\chi}|f|^2ds\), provided the Jacobian factors are exactly as stated.
- The claimed criterion is a natural consequence of the 1D duality: for each mode, the worst admissible nonnegative radial potential is measured by the concave-envelope energy. This is a valid proof strategy, not an independent breakthrough beyond the duality.
- The passage from measurable \(w\) to smooth compactly supported \(W\) is not a one-line approximation. The product \(p\rho\) has only \(C^1\) regularity under the stated assumptions, and \(W=w/(p\rho)\) need not be smooth. The “smooth upper bound” device must preserve nonnegativity, compact support, the required domination direction, and convergence of the tested integral. It must be written with quantitative inequalities.
- The theorem's quantifier “every measurable \(W:(r_1,r_2)\to[0,\infty]\)” needs a precise convention for integrals with infinite values and for potentials defined only almost everywhere. The equivalence with smooth compactly supported \(W\) is not formal without a truncation/approximation argument.
- The mode-by-mode condition must include all nonzero \(\mathcal P_{n,\chi}\), including the \(n=0\) mode, and explain why complex-valued modes reduce to real nonnegative tests by diamagnetism.

### 3.6 Main Theorem 2, Part 3(a) — everywhere crossing and constant-potential failure

**Rating: INCREMENTAL.**

On a finite regular shell, the first radial Dirichlet eigenvalue gives the radial inequality for \(W=\Lambda_1\). If the first angular mode has strictly negative added angular potential throughout the shell, the nonradial test lowers the full energy. This is a standard Sturm–Liouville/eigenfunction argument. It is a useful corollary of the exact mode decomposition, not a separate major theorem. The proof must use approximation of the Dirichlet eigenfunction by compactly supported smooth functions in the correct form norm.

### 3.7 Main Theorem 2, Part 3(b) — narrow local crossing on arbitrary radial domains

**Rating: KILL pending proof.**

This is a highly nontrivial uniform statement, not a routine bump construction.

- The proposed bump \(V_\varepsilon=1+(A\varepsilon/r_0)\eta((r-r_0)/\varepsilon)\) can indeed have small amplitude and a large derivative. But that observation alone does not prove the universal inequality for every test \(f\), every mode, and every radial domain.
- The claimed universal Harnack estimate for every nonnegative concave majorant must be proved with exact dependence on the chosen nested intervals and the scale map \(s(r)\). The blueprint's displayed \(\kappa\) depends on \(c_p,C_p\) and interval geometry; the claim of independence from \(\varepsilon,r_1,r_2\) must be stated with the fixed compact subinterval data held explicit.
- The FTC/Cauchy–Schwarz absorption is only sketched. It must show that the negative contribution from the narrow crossing is controlled uniformly for all modes. The estimate \(\mu_\chi\leq2\gamma_k\) alone does not automatically control the full \(\widetilde q_{n,\chi}\) term or its positive compensation away from the bump.
- The proof must distinguish a local negative well in the angular coefficient from the transformed scale-coordinate measure, since the bump also changes \(p\), \(s\), and \(\widetilde q\).
- The quantifier “on any radial domain” includes finite shells, punctured balls, half-infinite intervals, and the whole punctured space. A construction localized in a compact subinterval may work, but the uniform estimates must not silently depend on endpoint behavior.

Do not retain Part 3(b) as a theorem until a complete proof with constants is available.

### 3.8 Main Theorem 2, Part 3(c) — strict insufficiency of the Green/concave-only test

**Rating: KILL in its present form.**

The blueprint gives a qualitative “well plus wall” construction and reports numerical eigenvalue checks, but it does not provide an explicit analytic \(V\), exact parameters, or rigorous inequalities proving both sides of the claimed separation.

- A finite grid showing \(\min K_{ij}>0\) is not a proof that the integral is positive for every nonzero nonnegative concave \(\varphi\in H_0^1(0,S)\).
- The numerical assertion `best_NC > 0` must be connected to a mathematically valid compactness/coercivity argument over an infinite-dimensional cone. Discretizing concave functions does not automatically certify the continuum infimum.
- The reported `best_NSC < 0` must be accompanied by an explicit smooth compactly supported \(f\), a rigorously bounded defect term, and a rigorous negative upper bound for the total expression.
- The text says “there exist smooth weights” and lists several root systems, but no formula, parameter values, interval bounds, or proof certificate appears in the supplied blueprint. The construction paragraph is not enough to reproduce the example.
- The condition in the claim uses strict positivity for every nonzero concave \(\varphi\). Strict positivity pointwise in \(\varphi\) does not imply a positive uniform lower bound on the unit sphere of the concave cone. The proof needs coercivity or a compactness argument that excludes a sequence with integral tending to zero.

This is one of the most eye-catching claims and currently one of the least defensible. Delete it from the headline until a human-checkable analytic example is supplied.

### 3.9 Proposition 1 — Beurling–Deny / Markovianity threshold

**Rating: SOLID if the localized necessity proof and form-domain argument are completed; not a high-tier novelty by itself.**

- Sufficiency for \(rV'\leq V\) follows from the weighted jump identity, the geometric inequality
  \[
  \frac{|\alpha|^2}{\langle\alpha,x\rangle^2}\geq\frac1{|x|^2},
  \]
  and the contraction property of \(T\). This is a short consequence.
- The abstract equivalence between normal-contraction stability and the Dirichlet-form property is classical Beurling–Deny theory.
- The potentially new point is necessity of the exact coefficient threshold for every reduced root system. The localization near \(x_0=r_0\alpha/|\alpha|\) is plausible, but the asserted exact cancellation of all other roots must be checked for the full support geometry and every root orbit. The construction should explicitly verify that the chosen bump and its reflected supports have the claimed disjointness/invariance properties.
- The closed-form part requires the normal-contraction map to preserve the form domain and the lower-semicontinuity argument to be applied to the closed weighted form. The current argument is plausible, but the proof must not conflate a bounded sequence in the form norm with strong convergence in the form norm.
- The phrase “positivity preservation” is potentially imprecise: the inequality \(E(|u|)\leq E(u)\) is the first Beurling–Deny criterion; positivity preservation of the associated semigroup/resolvent is a consequence under the usual closed-form hypotheses. State which notion is being characterized.

### 3.10 Corollary 1 — angular-defect Bessel pairs

**Rating: TRIVIAL / INCREMENTAL.**

Once the mode identity is known, defining \(\Phi_V\) as the infimum of the angular coefficients and applying the one-dimensional Bessel-pair identity is a standard bookkeeping consequence. The local finiteness argument is routine because \(\lambda_n\) grows quadratically and \(\mu_\chi\) at most linearly. This belongs in applications, not among the main contributions.

### 3.11 Corollary 2 — exact power-weighted constants and shell extremizers

**Rating: INCREMENTAL; several assertions need separate checks.**

- The formula for \(C_{n,\chi}(\alpha)\) is an algebraic completion of the square after the logarithmic radial substitution. It is not a deep new inequality.
- The shell correction \(\pi^2/\ln^2(r_2/r_1)\) is the first Dirichlet eigenvalue on the logarithmic interval. This is standard one-dimensional spectral theory.
- The equality characterization must specify real versus complex extremizers and the multiplicity of the minimizing isotypic components.
- The assertion that every minimizer for \(\alpha>\alpha_{\rm crit}\) is non-\(G\)-invariant needs an explicit proof that no \(\mu_\chi=0\) mode can minimize in that regime. It is plausible from the affine dependence on \(\alpha\), but the blueprint merely asserts it.
- The whole-space nonattainment proof invokes radial logarithmic cutoffs. The claimed cutoff energy tending to zero must be checked in every borderline exponent and for each mode; a formal ground-state equation is not enough to justify equality in the original inequality.
- In \(N=1\), the odd formal zero mode and its logarithmic divergence are special cases that should be isolated, not buried in a parenthesis.

### 3.12 Coxeter thresholds and \(\mathbb Z_2^N\) cascade

**Rating: TRIVIAL / INCREMENTAL.**

The listed matrix norms follow from root counts, symmetry, and traces. The \(\mathbb Z_2^N\) cascade follows by minimizing finitely many affine functions indexed by subsets. These are useful explicit examples, but they do not independently support a high-tier novelty claim. Every entry should be checked against the chosen normalization of positive roots and multiplicities; in particular, the ambient versus essential representation for \(A_{N-1}\) must be clearly distinguished.

### 3.13 Overall collapse table

| Item | Rating | Reason |
|---|---|---|
| Lemma 1(1)–(2) | INCREMENTAL | Weighted integration by parts and known carré-du-champ structure. |
| Lemma 1(3) | KILL pending proof | Density/weak-gradient identification across reflection hyperplanes is not fully closed. |
| Lemma 2 | INCREMENTAL | Schur's lemma plus elementary tensor involution inequality. |
| Main Theorem 1 sufficiency | TRIVIAL | Immediate from the mode decomposition and spectral bound. |
| Main Theorem 1 necessity | SOLID candidate | The only genuinely hard part of the signed-\(W\) theorem; current approximation/localization estimates incomplete. |
| Main Theorem 2 Part 1 | KILL pending proof | Central 1D duality needs a fully rigorous endpoint/zero-set/form-domain treatment. |
| Main Theorem 2 Part 2 | INCREMENTAL conditional on Part 1 | Change of variables and modewise application; regularity transfer unresolved. |
| Main Theorem 2 Part 3(a) | INCREMENTAL | First Dirichlet eigenfunction argument. |
| Main Theorem 2 Part 3(b) | KILL pending proof | Uniform all-test/all-mode absorption is only sketched. |
| Main Theorem 2 Part 3(c) | KILL | Numerical/discretized evidence is not an analytic strict-separation proof. |
| Proposition 1 | SOLID candidate | Explicit weighted Dunkl jump-form threshold may be new; abstract framework is classical. |
| Corollary 1 | TRIVIAL | Direct angular-defect/Bessel-pair consequence. |
| Corollary 2 | INCREMENTAL | Logarithmic 1D spectral calculation; several equality/nonattainment details remain. |
| Coxeter table / cascade | TRIVIAL | Finite-dimensional calculation and affine-line minimization. |

---

## 4. Fatal Flaw, Counterexample & Hypothesis-Gap Hunt

### 4.1 The headline “exact concave-envelope characterization” is not yet a theorem at the advertised level

The blueprint moves too quickly from a plausible one-dimensional variational identity to an exact equivalence for all measurable nonnegative potentials on every radial domain. The following points must be settled in the proof, not delegated to “standard approximation”:

1. **Finite, half-infinite, and whole-line scale intervals.** The scale interval \((S_-,S_+)\) can have any of these forms. The least nonnegative concave majorant has different endpoint behavior in each case. The proof must explicitly establish its existence, local absolute continuity, finite Dirichlet energy, and the stated endpoint limits/constant tails.
2. **Zero sets of the obstacle and majorant.** The ratio \(f/\widehat f\) is undefined where \(\widehat f=0\). A Picone identity involving this ratio requires a regularization and a limit argument.
3. **Infinitely many noncontact components.** The proof sketch treats the open set \(\{f<\widehat f\}\) componentwise. It must justify summing the orthogonality identities over countably many components and controlling endpoint terms.
4. **Admissibility of the majorant in the form inequality.** The majorant need not be compactly supported or smooth. Approximation by compactly supported smooth functions must preserve the required energy convergence and allow Fatou without silently assuming integrability of \(w\widehat f^2\).
5. **Attainment by smooth \(w\).** The mollification construction must establish \(w_\eta\in C_c^\infty\), \(w_\eta\geq0\), and \(-d^2/ds^2\geq w_\eta\) on the exact test domain. It must also prove convergence of \(\int w_\eta f^2\), not just convergence of the measures.
6. **Pullback regularity.** Since \(V\in C^1\), the coefficient \(p\rho\) is generally \(C^1\), not smooth. The approximation used to create a smooth radial \(W\) must preserve the inequality in the correct direction.
7. **Measurable potentials with infinite values.** The theorem needs a precise extended-integral formulation and a proof that the measurable class and smooth compactly supported class give the same implication.

Any one of these may be repairable. Collectively, they mean the claimed exact characterization has not yet been established.

### 4.2 Main Theorem 1: missing quantitative details in the necessity construction

The exponential test is the right kind of idea, but the proof is not complete as written.

- The smooth minorant \(\widetilde W_T\) must be constructed with an error small relative to the exponentially weighted integral. “Mollify and subtract a small bump” does not prove this.
- The cutoff \(\theta(\psi)\) must be chosen with an explicit transition interval, and all terms involving \(\theta'\), \(\psi'\), \(p\), and \(\rho\) must be estimated uniformly in \(T\).
- The negative angular contribution must be bounded below in magnitude on a set of positive measure where \(\psi\) is bounded away from its transition region.
- If \(V'\) is only continuous, every occurrence of \(W_T\) and its approximation must be interpreted at that regularity.
- The construction must work for the top eigenspace in reducible root systems and for the one-dimensional \(A_1\) case. The statement that the new sufficiency window is empty in \(N=1\) does not remove the need to prove sharp necessity there.

### 4.3 Function spaces, boundaries, and singular weights

- **\(r_1=0\):** The annulus is punctured at the origin. The test space is compactly supported away from zero, so local arguments are available, but no conclusion about a completed space at \(r=0\) follows without a separate closure argument.
- **\(r_2=\infty\):** Scale coordinates may have finite or infinite endpoints depending on \(p\). Do not assume a whole-line scale interval.
- **Finite shell:** The regular Sturm–Liouville eigenvalue argument requires \(p,\rho\) to be bounded and uniformly positive on the closed shell. This is satisfied when \(r_1>0\) and \(V\in C^1([r_1,r_2])\), but not on arbitrary domains without additional endpoint hypotheses.
- **\(N=1\):** The sphere is \(\mathbb S^0\), and the two components of the punctured line must be handled consistently. The degree-one sign mode is real and nontrivial, but the angular decomposition should be written explicitly.
- **\(k\equiv0\):** The group/reflection contribution vanishes. The convention \(\alpha_{\rm crit}=+\infty\) is reasonable, but statements involving a “top eigenspace” or a minimizing reflection character must be excluded in this case.
- **Inactive roots:** Roots with \(k(\alpha)=0\) must be omitted from all quotient and localization arguments. Do not divide by their multiplicities.
- **High multiplicity \(k(\alpha)>1/2\):** The completion argument must not rely on unweighted traces across the reflection hyperplanes. The proposed weighted \(L^2\) difference-quotient argument may work, but it must explicitly identify the limiting quotient.
- **Potential sign:** Main Theorem 1 is for arbitrary signed \(W\), whereas Main Theorem 2 is for \(W\geq0\). These are genuinely different quantifier classes; no conclusion should be transferred between them without proof.
- **Boundary terms:** All integration-by-parts identities are initially on compactly supported smooth functions. Any extension to \(H_{k,0}^1\), Lipschitz functions, or noncompact domains must state the relevant density and trace facts.
- **Complex-valued functions:** The quadratic forms are naturally Hermitian. The proof of positivity contraction uses real-valued functions; the signed and nonnegative potential statements allow complex tests. The real/complex reductions need to be explicit.

### 4.4 Check of the numerical evidence

The supplied blueprint reports:
- `ALL ROUND 2 CHECKS PASSED`;
- `ALL ROUND 3 UPGRADE CHECKS PASSED`;
- `ALL ROUND 4 CONCAVE-ENVELOPE & EDGE-CASE CHECKS PASSED`;
- floating-point residuals, sampled matrix minima, and discretized eigenvalue signs.

None of the scripts or data files named in the blueprint were supplied for this audit. Therefore the numerical claims are **not independently reproducible here**. Even if every numerical computation is correct, it cannot prove:
- positivity for every concave function in an infinite-dimensional cone;
- the exact all-domain narrow-crossing assertion;
- the exact supremum identity over all admissible measurable potentials;
- the absence of counterexamples between grid points;
- a theorem for all reduced Coxeter systems and all nonnegative multiplicities.

Numerics can discover examples and test formulas. They cannot replace the analytic certificates required for Parts 3(b) and 3(c).

### 4.5 Claims that should be removed or downgraded immediately

1. “Main structural breakthrough” for the concave-envelope theorem: premature until the 1D lemma and pullback are fully proved.
2. “All Round-2 bottlenecks closed analytically”: unsupported by the supplied proof sketches; replace with a precise list of proved lemmas and remaining gaps.
3. “Verified literature gap”: not demonstrated without a reproducible search log and exact prior-art comparison.
4. “Strict insufficiency” of the Green-function condition: remove until an explicit analytic counterexample is provided.
5. “On any radial domain” for the narrow-crossing result: remove until uniform constants and endpoint cases are rigorously handled.
6. “Exact positivity-preservation/Markovianity threshold”: distinguish the explicit Dunkl computation from the classical abstract Beurling–Deny theorem.

---

## 5. Honest Significance & Venue Calibration

### Verdict on significance

The project currently contains one plausible substantial theorem (the exact signed-potential threshold), one potentially interesting but unverified one-dimensional variational theorem (the concave-envelope duality), one useful explicit Markovianity computation, and a large amount of routine spectral and Hardy-inequality bookkeeping.

The blueprint tries to sell all of these as a single high-impact structural package. That is not credible at present. The most likely referee response is that the manuscript has one real theorem hidden inside an overgrown collection of consequences, with the headline nonnegative-potential theorem insufficiently justified.

### Venue calibration

| Level | Venue | Current assessment |
|---|---|---|
| Reach | *Journal of Functional Analysis* | Desk-reject risk is high. The current package does not yet establish a sufficiently deep, fully rigorous functional-analytic advance, and the key concave-envelope theorem is not proved at the stated generality. |
| Reach | *Calculus of Variations and PDE* | Desk-reject risk is high. The paper needs a complete variational theorem and robust analysis of the form domain; numerical separation is not enough. |
| Target | *Journal of Geometric Analysis* | Possible only after substantial narrowing and rigorous proof of the exact signed threshold, with a clear geometric/representation-theoretic payoff. |
| Target | *Communications in Contemporary Mathematics* | Possible for a coherent, fully proved first-order Dunkl theorem; the present multi-claim blueprint is too diffuse. |
| Target | *Journal of Mathematical Analysis and Applications* | Realistic if the signed threshold and one additional solid result are proved cleanly and the literature comparison is honest. |
| Target | *Advances in Nonlinear Studies* | Plausible, especially given the direct predecessor, but the manuscript must explain precisely what is beyond the 2025 result. |
| Safe | *Proceedings of the AMS* | Only if reduced to a concise, self-contained theorem with a sharp proof and no speculative add-ons. |
| Safe | *Archiv der Mathematik* | Possible for a narrower result after proof completion; not a safe destination for the current overclaimed package. |
| Unpublishable | Current blueprint as submitted | The present document is not a manuscript and several headline claims remain proof sketches or numerical assertions. |

### What would raise the project by a full tier?

**Prove a genuinely sharp signed-\(W\) threshold theorem with a complete necessity argument under the weakest natural regularity, and establish that the threshold is attained only in degree one for every reduced finite Coxeter system, including reducible systems and all degenerate multiplicity patterns.**

That would create a clean, distinctive theorem beyond the monotone-\(V\) predecessor. A complete, elegant proof of the concave-envelope duality could then be a separate paper or a second main theorem, but it should not be used to inflate the current novelty claim before it is independently secure.

---

## 6. Mandatory Conditions Before Writing LaTeX

1. **Freeze the claim set.** Split the project into (A) signed-potential exact threshold, (B) nonnegative-potential concave-envelope characterization, and (C) Markovianity/power-weight applications. Do not treat every corollary as a main contribution.
2. **Build a reproducible prior-art table.** For each theorem, record exact theorem numbers, hypotheses, domains, function classes, and the precise statement not covered by the predecessor. Include the full text of Nguyen–Nguyen–Pham (2025) Theorem 1.2 and the relevant results of Duy–Lam–Lu (2022), Dao et al. (2023), Wang (2022), and Velicu (2020).
3. **Verify every bibliographic item.** In particular, independently verify `arXiv:2612.43311`; until then mark it `[UNVERIFIED — CHECK]` and do not rely on it. Check author names, title, publication status, DOI, and whether each cited result is actually relevant.
4. **Write Lemma 1 from scratch.** Derive the weighted reflection-jump identity with all constants and signs. Then derive the mode decomposition. Do not cite an unverified carré-du-champ formula as a black box.
5. **Close the Lipschitz approximation.** Extend compactly supported Lipschitz functions by zero to the ambient space before mollification; prove the reflection-difference quotient bound; state the compact-support and domain-distance conditions.
6. **Close the \(H_{k,0}^1\) extension.** Prove the weak-gradient identification off the hyperplanes, identify each difference-quotient limit, and justify that no singular contribution on the hyperplanes is missed. Treat arbitrary multiplicities explicitly.
7. **Prove Lemma 2 with equality cases.** Give a complete proof of the tensor involution inequality, the equivariant embedding of \(h\)-harmonics, the central-character scalar, and strictness for every degree \(n\geq2\). Handle reducible active subsystems and \(N=1\) separately.
8. **Repair Main Theorem 1 necessity quantitatively.** Construct \(\widetilde W_T\in C_c^\infty\) as a true downward minorant of \(W_T\); quantify its weighted error; quantify the cutoff energy; and prove the negative angular term dominates with explicit constants. The proof must work for every allowed radial interval and every reduced root system.
9. **Prove the one-dimensional concave-envelope theorem as a stand-alone proposition.** State the function space, endpoint conditions, definition and existence of the least concave majorant, zero-set conventions, countably many noncontact components, Pythagorean identity, Picone identity, and the exact supremum over admissible potentials.
10. **Do not assume smooth attainment.** Prove that the mollified curvature construction produces admissible \(w_\eta\in C_c^\infty\), with \(w_\eta\geq0\), and that the quadratic-form domination and objective converge.
11. **Repair the pullback from scale space.** Since \(p\rho\) is only \(C^1\), give a rigorous approximation that yields smooth nonnegative compactly supported \(W\) while preserving the direction of the radial inequality.
12. **Clarify measurable-potential quantifiers.** Define extended integrals for \(W\in[0,\infty]\), specify almost-everywhere equivalence, and prove equivalence with the smooth compactly supported class.
13. **Delete Part 3(b) unless the uniform absorption proof is complete.** Supply the exact Harnack constant, its dependence on the fixed compact intervals, and estimates uniform in all angular modes and in \(\varepsilon\).
14. **Delete Part 3(c) unless an analytic counterexample is supplied.** Give an explicit smooth \(V\), explicit parameters, a proof of strict positivity for every nonzero nonnegative concave test, and an explicit nonconcave test with a rigorous negative bound. A grid search is not sufficient.
15. **Separate classical Dirichlet-form theory from the new computation.** State the abstract Beurling–Deny criterion as known and prove only the explicit Dunkl weighted coefficient threshold as the new proposition.
16. **Recheck every power-weight formula independently.** Verify \(C_{n,\chi}(\alpha)\), the minimizing-mode transitions, the shell eigenvalue correction, the equality cases, and nonattainment on the whole punctured space. Include separate treatments of \(N=1\) and \(k\equiv0\).
17. **Demote routine applications.** Keep the Coxeter table, \(\mathbb Z_2^N\) cascade, angular-defect Bessel pair, and shell extremizers in a compact applications section after the main proofs. Do not count them as independent novelty.
18. **Make all computational claims reproducible.** Supply the actual scripts, parameter files, exact rational/interval certificates where possible, and a clear statement of which computations are exploratory versus rigorous.
19. **Remove promotional language.** Replace “breakthrough,” “all bottlenecks closed,” and “verified gap” with precise theorem statements and proof status.
20. **Only then promote to `papers/`.** Until items 1–19 are satisfied, the current blueprint should remain out of the manuscript pipeline.

---

## Sources checked during this audit

- Nguyen, D. T., Nguyen, P. V., Pham, H. T. T. (2025), *Hardy inequalities with Bessel pair for Dunkl operator*, Advanced Nonlinear Studies 25(4), 1127–1141. https://doi.org/10.1515/ans-2023-0198
- Duy, N. T., Lam, N., Lu, G. (2022), *\(p\)-Bessel Pairs, Hardy’s Identities and Inequalities and Hardy–Sobolev Inequalities with Monomial Weights*, Journal of Geometric Analysis 32, Article 109. https://doi.org/10.1007/s12220-021-00847-2
- Dao, N. A., Duy, N. T., Lam, N., Phong, N. V. (2023), *Hardy-Sobolev Inequalities with Dunkl Weights*, Acta Mathematica Vietnamica 48, 133–149. https://doi.org/10.1007/s40306-022-00494-x
- Velicu, A. (2020), *Sobolev-type inequalities for Dunkl operators*, Journal of Functional Analysis 279(7), Article 108695. https://doi.org/10.1016/j.jfa.2020.108695
- Wang, J. (2022), *\(L^p\) Hardy's identities and inequalities for Dunkl operators*, Advanced Nonlinear Studies 22(1), 416–435. https://doi.org/10.1515/ans-2022-0020
- Do, A. X., Lam, N., Lu, G. (2024), *A New Approach to Weighted Hardy-Rellich Inequalities: Improvements, Symmetrization Principle and Symmetry Breaking*, Journal of Geometric Analysis 34, Article 363. https://doi.org/10.1007/s12220-024-01812-5
- Cazacu, C., Fidel, I. (2024), *Weighted Hardy–Rellich Type Inequalities: Improved Best Constants and Symmetry Breaking*, Revue Roumaine de Mathématiques Pures et Appliquées 69(3–4), 397–413. https://doi.org/10.59277/RRMPA.2024.397.413
- Fukushima, M., Oshima, Y., Takeda, M. (2011), *Dirichlet Forms and Symmetric Markov Processes*, 2nd ed., de Gruyter.

**Final editorial instruction:** Do not write the manuscript from the current blueprint. First extract and prove the signed-potential threshold as a self-contained theorem. Treat the concave-envelope programme as a separate research project until its one-dimensional duality and strict-separation examples have survived an independent proof audit.
