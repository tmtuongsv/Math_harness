<!-- blueprint-hash: a7d103d275f7 -->
<!-- novelty-round: 3 -->
<!-- novelty-models: editor=GPT-6, editor=perplexity, blind=GPT-6, blind=Grok 4.5 (xAI) -->
<!-- novelty-families: grok, openai, perplexity -->
<!-- novelty-stamped-at: 2026-12-31T14:00:51+00:00 -->

# Step-0 Idea Novelty Audit Report — `2026-dunkl-hardy-symmetry-breaking`

- **Round:** 3
- **Blueprint hash:** `a7d103d275f7`
- **Independent model families (3):** `grok, openai, perplexity`

## Reviewer Verdict Matrix

| File | Role | Model | Family | Verdict | SHA-256 |
| :--- | :--- | :--- | :--- | :---: | :---: |
| `round3_novelty_editor_gpt-6_2026-dunkl-hardy-symmetry-breaking.md` | `editor` | `GPT-6` | `openai` | **KILL** | `6d213b4a539e` |
| `round3_novelty_editor_perplexity_2026-dunkl-hardy-symmetry-breaking.md` | `editor` | `perplexity` | `perplexity` | **GO WITH SCOPE REVISION** | `f7bc8352a990` |
| `round3_blind_novelty_gpt-6_2026-dunkl-hardy-symmetry-breaking.md` | `blind` | `GPT-6` | `openai` | **PARTIALLY KNOWN** | `e15b73ef6945` |
| `round3_blind_novelty_grok-4-5_2026-dunkl-hardy-symmetry-breaking.md` | `blind` | `Grok 4.5 (xAI)` | `grok` | **PARTIALLY KNOWN** | `975fd121b7a0` |

## Full Archived Reviews

Verbatim files and merged bundle archived under `novelty_raw/round3/`.

# Merged Idea Novelty Reviews — `2026-dunkl-hardy-symmetry-breaking` (Round 3)

- **Blueprint hash:** `a7d103d275f7`
- **Imported at:** `2026-12-31T14:00:51+00:00`
- **Model families (3):** `grok, openai, perplexity`

---
## Source: `round3_novelty_editor_gpt-6_2026-dunkl-hardy-symmetry-breaking.md` (`editor` | `GPT-6` | family `openai` | verdict `KILL`)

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

---
## Source: `round3_novelty_editor_perplexity_2026-dunkl-hardy-symmetry-breaking.md` (`editor` | `perplexity` | family `perplexity` | verdict `GO WITH SCOPE REVISION`)

<!-- idea-pack-slug: 2026-dunkl-hardy-symmetry-breaking -->
<!-- idea-round: 3 -->
<!-- idea-pack-hash: a7d103d275f7 -->
<!-- reviewer-role: novelty_editor -->
<!-- reviewer-model: perplexity -->

# Round 3 Novelty & Rigor Audit: Weighted Dunkl Hardy Symmetrization Thresholds

Scope: the blueprint `ideas/2026-dunkl-hardy-symmetry-breaking/blueprint.md`. Prior-art checks were run on 2026-12-31 with live web search. Only a few items could be confirmed from abstracts or reference lists. Everything else is marked `[UNVERIFIED — CHECK]`. I checked the algebra of every displayed formula by hand. I did not re-run the author's Python scripts.

## 1. Overall Verdict

**GO WITH SCOPE REVISION**

The one defensible contribution is Main Theorem 1 with Lemma 2. They give the sharp slope threshold $rV' \le \alpha_{\mathrm{crit}}(R,k)V$ for signed-$W$ symmetrization, including the necessity direction. Main Theorem 2 is a re-expression of the Allegretto–Piepenbrink/Picone principle in one dimension. It is billed as a "structural breakthrough" and is not one. Its only non-routine part, the strict separation from the Green's-function test (3c), is argued numerically and by a verbal sketch. Proposition 1 and Corollary 1 are routine once the weighted carré du champ identity is written down. The paper must be re-scoped as a short, honest threshold paper. The "breakthrough" framing, the venue claims and the "verified gap" claims must go.

## 2. Overlap, Folklore & Hidden Prior-Art Audit

**Confirmed by search today**
- Nguyen–Nguyen–Pham, *Hardy inequalities with Bessel pair for Dunkl operator*, Adv. Nonlinear Stud. 25(4), 1127–1141 (published Sept 2025, DOI 10.1515/ans-2023-0198) [Walter de Gruyter page](https://www.degruyterbrill.com/document/doi/10.1515/ans-2023-0198/pdf). The abstract promises Bessel-pair Hardy inequalities and a "general symmetrization principle ... in the situation that the standard Schwarz symmetrization is not applicable". The blueprint states the hypotheses as $V\in C^1$, $V'\le 0$. I only saw the abstract, so that detail is `[UNVERIFIED — CHECK]`. If it is right, Main Theorem 1 is a direct extension and is `CLOSE PRECEDENT` for the method.
- Velicu, *Hardy-type inequalities for Dunkl operators with applications to many-particle Hardy inequalities*, arXiv:1901.08866. The page confirms the Dunkl weight $w_k$ and a weighted 1D Hardy lemma. The carré du champ formula (Lemma 3.1) is in a different Velicu paper (J. Funct. Anal. 2020), which I did not retrieve `[UNVERIFIED — CHECK]`.
- Wang, *$L^p$ Hardy's identities and inequalities for Dunkl operators*, Adv. Nonlinear Stud. 22 (2022), DOI 10.1515/ans-2022-0020. The abstract mentions the Duy–Lam–Lu symmetrization principle.
- Do–Lam–Lu, *A new approach to weighted Hardy–Rellich inequalities: improvements, symmetrization principle and symmetry breaking*, arXiv:2310.06637. This is the Euclidean template.
- A neighbouring arXiv paper, 2603.02381 ("Sharp remainder formulae for general weighted Hardy and Rellich type inequalities for $1<p<\infty$"), cites Nguyen–Nguyen–Pham. It may contain remainder or Picone identities that overlap Corollary 1 for Dunkl-type weights. `[UNVERIFIED — CHECK]`: read it before claiming a gap.
- arXiv:2612.43311 exists and is titled "Sharp Hardy–Rellich inequalities with remainder terms on ...". The blueprint's author attribution (Dao–Do–Duy) and its description as "no Dunkl operator" are `[UNVERIFIED — CHECK]`.

**Overlap classification per result**

| Result | Closest prior art | Class |
|---|---|---|
| Lemma 1(1)–(2) weighted mode and jump-kernel identities | Velicu's $\Gamma_k$ formula, $V\equiv1$ `[UNVERIFIED — CHECK]`. Nguyen–Nguyen–Pham's mode computation. Weighting by radial $V$ is a one-step integration by parts. | CLOSE PRECEDENT |
| Lemma 2, $\alpha_{\mathrm{crit}}=(d_k-1)/\lVert M_k\rVert$ | No match found. Related: Dunkl harmonic and spectral analysis (Dunkl 1989, Rösler 2003, Dai–Xu 2015). I know of no earlier eigenvalue bound $\mu_\chi\le n\lVert M_k\rVert$ for the central element $\sum k_\alpha(1-\sigma_\alpha)$. | VERIFIED GAP (modest) |
| Main Thm 1 sufficiency ($rV'\le\alpha_{\mathrm{crit}}V$) | Nguyen–Nguyen–Pham, same mode-by-mode argument with $V'\le0$ replaced by a spectral bound. | CLOSE PRECEDENT |
| Main Thm 1 necessity | No match found. Euclidean analogue: Catrina–Wang and Felli–Schneider symmetry breaking for weighted Hardy and CKN inequalities (I am confident these exist). | VERIFIED GAP (modest) |
| MT2 Part 1 duality identity | Allegretto–Piepenbrink/Agmon positivity (a positive supersolution exists iff the form is nonnegative). In 1D this makes admissible nonnegative $w$ exactly those with $w\le -\varphi''/\varphi$ for some positive concave $\varphi$. Related: Pinchover–Tintarev criticality theory, Devyver–Pinchover optimal Hardy weights, Muckenhoupt/Maz'ya 1D weight characterizations `[UNVERIFIED — CHECK]` for exact references. | CLOSE PRECEDENT, folklore in content |
| MT2 Part 2 criterion (iii) | Part 1 substituted into Lemma 1(1). No independent content. | CLOSE PRECEDENT (self-derived) |
| Prop 1 Beurling–Deny threshold | Positivity of the Dunkl heat semigroup (Rösler 1998; Rösler–Voit 1998) and Velicu's $\Gamma_k(|u|)\le\Gamma_k(u)$ at $V\equiv1$. | CLOSE PRECEDENT |
| Cor 2 power-weight constants | 1D weighted Hardy constant plus mode minimization. Unweighted Dunkl Hardy: Anoop–Parui, Velicu. Euclidean monomial-weight versions: Duy–Lam–Lu. | CLOSE PRECEDENT |
| Coxeter table, $\mathbb Z_2^N$ cascade | Arithmetic on Lemma 2 (checked below). | EXACT OVERLAP with Lemma 2 |

**Citation hygiene.** The blueprint says "verified via Crossref, OpenAlex, arXiv, zbMATH through Dec 2026", but I could confirm only some of those items from abstracts or reference lists. Zbl numbers, Gesztesy–Pang (BLMS 57(6)), the Chin. Ann. Math. and *Mathematics* items, and the Dao–Do–Duy authorship all remain `[UNVERIFIED — CHECK]`. Remove the word "verified" from the blueprint wherever the full text was not read.

## 3. Triviality & Collapse Test (Theorem-by-Theorem)

I re-derived the load-bearing formulas independently.
- Lemma 1(1) follows from $T_j(Vu)=VT_ju+\partial_jV\,u$ and $x_jT_ju=r\partial_ru+S_ku$. The $-\mu_\chi V'/r$ term is correct.
- Lemma 2 passes: $S_k$ acts on linear forms as $M_k$, and the tensor-involution bound $1-\prod\varepsilon_m\le\sum(1-\varepsilon_m)$ is valid. Eigenvalues of $S_k$ do not depend on the choice of $G$-invariant inner product.
- The table values for $A_{N-1}$, $B_N$, $D_N$, $I_2(m)$ and $\mathbb Z_2^N$ reproduce from $\alpha_{\mathrm{crit}}=(d_k-1)/\lVert M_k\rVert$.
- The identity $C_{n,\chi}(\alpha)=\tfrac{(\alpha+d_k-2-2\mu)^2}{4}+(n+\mu)(n+d_k-2-\mu)$ is correct.
- The cascade thresholds $\alpha_m=(d_k+2m-3)/(2k_m)$ come from $\lambda_m-\lambda_{m-1}=2m+d_k-3$, and convexity in $m$ gives sequential crossing.

| Item | Rating | Why |
|---|---|---|
| Lemma 1(1)–(2) | INCREMENTAL | About 10 lines given Velicu's formula and the $x_jT_j$ identity. |
| Lemma 1(3) ($\mathrm{Lip}_c$, $H^1_{k,0}$ closure) | INCREMENTAL | Technical hygiene. Needed, not a result. |
| Lemma 2 | SOLID | The only genuinely new algebraic input. Small but correct. |
| MT1: (A)⇒(C), (B)⇔(C) | TRIVIAL | Radial slicing and $\nabla_kv=\nabla v$ for radial $v$. The author admits "3 lines". |
| MT1: (i)⇒(ii) | TRIVIAL | $\mu_\chi V'/r\le n\lVert M\rVert\alpha_{\mathrm{crit}}V/r^2=n(d_k-1)V/r^2\le\lambda_nV/r^2$ for $V'>0$. Three lines from Lemmas 1 and 2. |
| MT1: (iii)⇒(i) | INCREMENTAL | Exponential ground-state test $e^{T\psi}$ is standard. The energy bookkeeping ($T^2e^T$ against $e^{3T/2}$) is correct. |
| MT2 Part 1 | TRIVIAL | Picone plus the elementary fact that the least concave majorant has a measure $-\hat f''$ supported on the contact set. About one page. |
| MT2 Part 2 | TRIVIAL | Part 1 inserted into Lemma 1(1). Criterion (iii) is just $\int|f'|^2+\int\tilde q f^2\ge\sup_w\int wf^2$. |
| MT2 Part 3(a) | TRIVIAL | If $rV'>\alpha_{\mathrm{crit}}V$ everywhere then $q_1<0$ pointwise, so $\varphi_1Y_1$ is a counterexample. This is the same mechanism as MT1 necessity. |
| MT2 Part 3(b) | INCREMENTAL | Existence statement only. The proof is a sketch (see §4). |
| MT2 Part 3(c) | KILL as written | No proof, only a verbal recipe and floating-point evidence. Reinstate only with a proof. |
| Prop 1 sufficiency | TRIVIAL | Coefficient $|\alpha|^2V/\langle\alpha,x\rangle^2-V'/r\ge(V-rV')/r^2\ge0$. |
| Prop 1 necessity | INCREMENTAL | Antisymmetric bump at $x_0=r_0\alpha/|\alpha|$. The argument is correct for reduced systems. |
| Cor 1 | TRIVIAL | Bessel-pair Picone plus the pointwise infimum over modes. |
| Cor 2 | INCREMENTAL | 1D Hardy constant plus mode minimization. Part (2) adds $\pi^2/\ln^2(r_2/r_1)$ via $t=\ln r$. |
| Coxeter table, cascade | TRIVIAL | Arithmetic. |

For power weights $V=r^\alpha$, Main Theorem 1 collapses onto Corollary 2. The statement "radial $\Leftrightarrow$ $C_{0}(\alpha)\le C_{n,\chi}(\alpha)$ for all modes" is exactly $\alpha\le\alpha_{\mathrm{crit}}$. Generalizing to non-power $V$ is the only added value.

## 4. Fatal Flaw, Counterexample & Hypothesis-Gap Hunt

I found no fatal counterexample to Lemma 2, MT1 or Prop 1. The weak points:

1. **MT2 is a quantifier swap.** (C)⇒(A) for all $W\ge0$ is converted into a condition quantified over all $f\ge0$ and all modes $(n,\chi)$, and it involves the nonlocal operator $f\mapsto\hat f$. For a given $V$ this is no easier to check than the original statement. The word "exact" is accurate, but "characterization" is oversold. There is no explicit criterion on $V$.
2. **MT2 3(b) proof does not close as written.** The Harnack constant $\kappa$ is stated in terms of $M$, but concavity of $\hat f$ is only used on $[s(a),s(b)]$, so $M$ must be the maximum of $\hat f$ over that subinterval, not the global maximum. The absorption argument needs $\int|(\hat f-f)'|^2\gtrsim M^2$ whenever $f$ is small on $[a',b']$. That is a Poincaré inequality on gaps $(a_j,b_j)$ of the contact set, and it degenerates when a gap reaches an infinite endpoint ($\hat f$ constant there, so $\hat f-f$ need not vanish). The text claims uniformity "independent of $r_1,r_2$" for unbounded $\Omega$. That needs an explicit lemma.
3. **MT2 3(c) is unproven and the numerics are fragile.** The reported margins are $\min K=+3.1\times10^{-7}$, $+3.4\times10^{-6}$ and $+6.6\times10^{-6}$. Their $K$ matrix comes from a discretization of the author's Green-function condition. Margins at that scale are within plausible discretization and conditioning error. The $A_1$ case reports $\texttt{eig\_A}=-889.5$ against NSC defect $-0.013$. Those scales are not comparable and suggest the test potential is extremely stiff. A computer-assisted proof with interval arithmetic would be needed.
4. **The "Green's-function condition" is a strawman.** The author invented it as a necessary condition and then proves it is not sufficient. Nobody has claimed it is. Also, positivity on the individual Green functions $G_t$ does not even give the condition on convex combinations, because $\varphi^2$ introduces cross terms. The blueprint's formulation, "for every concave $\varphi$", is correct but is not a Green-function test.
5. **No dichotomy in MT2 3.** Part (a) (crossing everywhere) and (b) (some narrow crossing, existence only) leave all intermediate crossing lengths undescribed. Calling this a "complete $W\ge0$ dichotomy" is false.
6. **Reduction to Lipschitz modes in MT2 (ii)⇒(iii).** The argument uses $|u_{n,\chi,j}|$, which is only Lipschitz, while (iii) is stated for $C_c^\infty$ $f$. The extension by density is valid because the lower semicontinuity runs in the right direction ($\int|\hat f'|^2\le\liminf$), but it must be written down.
7. **Regularity of $p\rho$.** $V\in C^1$ gives $p\rho\in C^1$ only. The replacement by "an arbitrarily close smooth upper bound" to get $W\in C_c^\infty$ needs a stated approximation lemma, with the direction of the inequality tracked.
8. **$N=1$ and degenerate multiplicities.** For $N=1$, $\alpha_{\mathrm{crit}}=1$ and the new sufficiency window is empty. MT1 therefore reduces to Prop 1's threshold, and the abstract must say so up front. For $k(\alpha)=0$ on some roots the active-subsystem reduction is correct, but MT1 (i) is vacuous if $k\equiv0$. State both explicitly.
9. **Over-broad hypotheses.** MT1 allows $W\in L^1_{\mathrm{loc}}$ and complex $u$, while (C) is stated for real radial test functions. State once that the real and imaginary parts of a complex mode satisfy the 1D inequality separately.
10. **Corollary 2(1) non-attainment on $\mathbb R^N\setminus\{0\}$.** Equality forces each mode to be $c\,r^{(2-\alpha-d_k)/2}$, but $L^2$-integrability fails logarithmically at both ends. The cutoff argument is standard. Check that $\mathcal M(\alpha)$ may have several elements, so the Euler–Lagrange argument is mode by mode and a finite-energy sum of modes cannot cancel the divergence.

Minor points: the title and slug advertise "symmetry breaking", but the paper proves threshold statements only. The phrase "all Round-2 bottlenecks closed analytically" is not accurate for MT2 3(b)–(c).

## 5. Honest Significance & Venue Calibration

- **Lemma 2 plus MT1 plus Cor 2 (the real paper): Target (modest).** This is a clean, correct, short result: a Coxeter-dependent sharp threshold that is strictly larger than the Markov threshold, with explicit constants for all Coxeter types. The proofs are essentially algebraic once Lemma 1 is available.
- **Realistic venues:** *J. Math. Anal. Appl.*, *Adv. Nonlinear Stud.*, *Commun. Contemp. Math.*, *Collect. Math.*, *Potential Anal.*, *Integral Transforms Spec. Funct.*, *Proc. AMS* (only if shortened to MT1 plus Lemma 2). *Proc. AMS* or *Arch. Math.* is the safest home for a trimmed paper.
- **Desk-reject:** *J. Funct. Anal.*, *J. Geom. Anal.* and *Calc. Var. PDE* would desk-reject on novelty and depth. The blueprint's "Reach" claim for *J. Geom. Anal.* and *Calc. Var.* is overoptimistic. MT2 is a 1D reformulation, Prop 1 and Cor 1 are routine, and the core is a mode-wise argument already present in Nguyen–Nguyen–Pham. *Annals of Probability* is irrelevant.
- **One upgrade that would move it a tier:** an explicit, checkable criterion on $V$ for the $W\ge0$ problem, for example a Muckenhoupt/Maz'ya-type condition on $(p,\tilde q_{1,\chi})$ equivalent to criterion (iii). Another route is a genuinely new application, such as stability or existence of extremizers for $W\ge0$ below the threshold. The reformulation as stated does not do this.

## 6. Mandatory Conditions Before Writing LaTeX

1. Rewrite the claimed novelty. Main Theorem 1 is an extension of Nguyen–Nguyen–Pham beyond $V'\le0$ with a sharp spectral threshold. Drop "main structural breakthrough" and the "exact characterization" framing for MT2.
2. Demote MT2 to a proposition titled as a reformulation (Allegretto–Piepenbrink in the scale coordinate), or cut it. Cite the criticality-theory literature properly after verifying exact references.
3. Remove MT2 3(c) unless a rigorous proof is supplied (an explicit $V$, analytic bounds, or interval arithmetic). The numerical margins of order $10^{-6}$ are not evidence.
4. Either write a full proof of MT2 3(b), including the Harnack constant, the gap Poincaré inequality, unbounded gaps, and uniformity in $n$, or delete the "persists on every domain" claim.
5. Delete the "complete $W\ge0$ dichotomy" and "strict insufficiency of the Green's-function condition" phrases. Do not present a self-invented necessary condition as a competing literature criterion.
6. Fetch and read Nguyen–Nguyen–Pham in full. Record the exact hypotheses of its Theorems 1.1 and 1.2 and compare them with Lemma 1(1). Also read arXiv:2603.02381 and arXiv:2612.43311 for overlap with Corollary 1 and the remainder identities.
7. Verify every `[UNVERIFIED — CHECK]` reference (Zbl numbers, journal volumes and pages, authorship of 2612.43311, Velicu's Lemma 3.1) before the bibliography is frozen. Delete the word "verified" where the text was not read.
8. State the $N=1$ collapse ($\alpha_{\mathrm{crit}}=1$, empty sufficiency window) and the $k\equiv0$ vacuity in the abstract and in Theorem 1.
9. Add the approximation lemmas that the proofs use silently: $C^1$ weights give $p\rho\in C^1$, extension of criterion (iii) to Lipschitz $f$, and complex versus real modes.
10. Add a remark that for $V=r^\alpha$ Main Theorem 1 and Corollary 2 coincide. Present MT1 as the extension to non-power weights.
11. Replace the Lean plan by a minimal one (Lemma 2 inequality and the Coxeter table only), or drop Lean for this paper. Analytic claims stay in LaTeX.
12. Cut Corollary 1 and the $\mathbb Z_2^N$ cascade to short remarks. Keep the Coxeter table because it is checkable and useful.

---
## Source: `round3_blind_novelty_gpt-6_2026-dunkl-hardy-symmetry-breaking.md` (`blind` | `GPT-6` | family `openai` | verdict `PARTIALLY KNOWN`)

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

---
## Source: `round3_blind_novelty_grok-4-5_2026-dunkl-hardy-symmetry-breaking.md` (`blind` | `Grok 4.5 (xAI)` | family `grok` | verdict `PARTIALLY KNOWN`)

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
