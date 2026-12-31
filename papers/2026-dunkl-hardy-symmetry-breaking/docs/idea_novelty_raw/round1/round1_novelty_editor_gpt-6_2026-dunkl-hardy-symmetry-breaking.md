<!-- idea-pack-slug: 2026-dunkl-hardy-symmetry-breaking -->
<!-- idea-round: 1 -->
<!-- idea-pack-hash: d2d130725bee -->
<!-- reviewer-role: novelty_editor -->
<!-- reviewer-model: GPT-6 -->

# Round-1 Hostile Novelty & Rigor Audit
## Symmetry Breaking, Sharp Symmetrization Thresholds, and Extremizers for Weighted Dunkl Hardy Inequalities

**Audit date:** 2026-12-31  
**Source audited:** `01_hostile_novelty_editor.md` (blueprint embedded in the source pack)  
**Scope:** Literature-level screening plus internal mathematical consistency review. This is not a substitute for a complete proof verification or a MathSciNet/zbMATH institutional search.  
**Evidence labels:** `VERIFIED` means directly checked against an accessible primary source or an elementary derivation; `PROVISIONAL` means plausible but not fully established in this audit; `UNVERIFIED — CHECK` means the claim needs independent checking before submission.

---

## 1. Overall Verdict

GO WITH SCOPE REVISION

There is a plausible and potentially publishable gap in extending the Dunkl symmetrization principle from nonincreasing radial weights to increasing weights, with a sharp threshold governed by angular reflection data. But the blueprint currently packages several results of very different significance, treats a collection of elementary reductions as a single major theorem, and makes exactness/necessity claims whose proof obligations are substantially larger than the stated strategy suggests. Do not promote the current blueprint unchanged.

**Editorial disposition:** retain the project, but narrow the first paper around (i) a rigorously established spectral threshold and (ii) the necessary-and-sufficient symmetrization theorem; make the Markov/Beurling–Deny criterion and the full shell/cascade classification conditional appendices or separate follow-up work until their proofs are complete.

### Executive assessment

| Component | Preliminary assessment | Editorial action |
|---|---|---|
| Exact weighted energy decomposition | Potentially central; must be proved without relying on numerical cancellation | Prove first, independently |
| First-mode spectral threshold | Likely correct; much of the argument is representation-theoretic and short once the setup is correct | Keep, but do not oversell depth |
| Bessel-pair remainder | Mostly a one-dimensional ground-state transform after the angular decomposition | Keep as a corollary/application |
| Necessary-and-sufficient symmetrization | Strongest candidate contribution | Make this the paper's main theorem |
| Beurling–Deny threshold | Interesting and plausibly exact; requires a careful form-domain statement | Keep only after full necessity proof |
| Shell constants/extremizers | Largely a logarithmic-coordinate Wirtinger calculation once separation is established | Application, not independent headline |
| Full \(\mathbb Z_2^N\) cascade | Explicit but specialized; appears combinatorial after the spectral formula | Move to a focused section or sequel |
| Nonnegative-\(W\) counterexample | Potentially valuable, but the asserted Green-kernel comparison is not a proof | Do not claim until analytic construction is complete |

---

## 2. Overlap, Folklore & Hidden Prior-Art Audit

### 2.1 Directly overlapping Dunkl literature

#### A. Nguyen, Nguyen & Pham (2025), *Hardy inequalities with Bessel pair for Dunkl operator*

- **Reference:** Duy Tuan Nguyen, Phong Van Nguyen, Hien Thi Thu Pham, *Advanced Nonlinear Studies* 25 (2025), 1127–1141. DOI: [10.1515/ans-2023-0198](https://doi.org/10.1515/ans-2023-0198).
- **Verified content:** The paper proves Bessel-pair Hardy inequalities for Dunkl operators and a general symmetrization principle. Its Theorem 1.2 assumes \(V'\leq 0\) and states equivalence between the full Dunkl-gradient inequality, the radial-derivative inequality, and the radial-function inequality. The proof uses a sign estimate for the reflection contribution under \(V'\leq0\).
- **Classification:** `EXACT OVERLAP` for the decreasing-weight symmetrization theorem and Bessel-pair framework; `CLOSE PRECEDENT` for the proposed extension to increasing weights.
- **Implication:** The paper cannot be presented as discovering Dunkl symmetrization, Bessel-pair identities, or the equivalence of the three formulations. The defensible novelty is the sharp extension beyond \(V'\leq0\), if the claimed threshold is correct.
- **Technical note:** The published proof differentiates \(V'\) and uses \(V''\) in its derivation while the theorem's stated regularity should be checked carefully against the actual proof. This is a legitimate point to discuss, but it is not itself a novelty result.

#### B. Wang (2022), *Lp Hardy's identities and inequalities for Dunkl operators*

- **Reference:** J. Wang, *Advanced Nonlinear Studies* 22 (2022), 416–435. DOI: [10.1515/ans-2022-0020](https://doi.org/10.1515/ans-2022-0020).
- **Verified content:** Establishes \(p\)-Bessel-pair Hardy identities and inequalities in the Dunkl setting, with the principal identity stated for \(G\)-invariant functions.
- **Classification:** `EXACT OVERLAP` for the Bessel-pair/ground-state-transform framework on invariant functions; `CLOSE PRECEDENT` for weighted Dunkl Hardy inequalities.
- **Implication:** The manuscript must distinguish its general-function angular decomposition from the invariant-function identity. Merely writing a new Bessel-pair remainder is not enough.

#### C. Tang, Chen, Shen & Jin (2022); Lyu, Jin, Shen & Tang (2023)

- **References:**  
  - *Hardy-Rellich Type Inequalities Associated with Dunkl Operators*, *Chinese Annals of Mathematics, Series B* 43 (2022), 281–294. DOI: [10.1007/s11401-022-0317-6](https://doi.org/10.1007/s11401-022-0317-6).  
  - *Weighted Hardy–Rellich Inequality for Dunkl Operators*, *Mathematics* 11 (2023), 1487. DOI: [10.3390/math11061487](https://doi.org/10.3390/math11061487).
- **Verified content:** These works concern weighted Hardy–Rellich inequalities and spherical \(h\)-harmonic methods. They are not the same first-order theorem, but they overlap in the Dunkl angular decomposition and weighted inequality setting.
- **Classification:** `CLOSE PRECEDENT`.
- **Implication:** The paper must explain precisely what the first-order reflection-spectrum calculation adds beyond the angular decomposition already standard in this literature. Do not characterize the prior works as having “no spectral information” unless their full proofs have been checked, not just their abstracts.

### 2.2 Euclidean Hardy and annulus precedents

#### D. Duy, Lam & Lu — Euclidean first-order symmetrization

- **Reference:** Theorem F is quoted and discussed in Nguyen–Nguyen–Pham (2025); the exact original bibliographic record should be recovered from that paper's reference list before submission. **[UNVERIFIED — CHECK full bibliographic details.]**
- **Verified content:** In the Euclidean first-order setting, the full-gradient Hardy inequality with radial \(V\) and arbitrary-sign radial \(W\) is equivalent to its radial-function restriction. The Dunkl paper explicitly contrasts its own result with this Euclidean theorem.
- **Classification:** `CLOSE PRECEDENT`.
- **Implication:** The proposed phenomenon is specifically caused by the reflection/difference part of the Dunkl gradient. The manuscript should make that mechanism explicit rather than merely say “unlike Euclidean Hardy.”

#### E. Gesztesy & Pang (2025), power-weighted Hardy inequalities on intervals and annuli

- **Reference:** Fritz Gesztesy and Michael M. H. Pang, *Optimal power-weighted Birman–Hardy–Rellich-type Inequalities on Finite Intervals and Annuli*, *Bulletin of the London Mathematical Society* 57 (2025), 1819–1840. DOI: [10.1112/blms.70063](https://doi.org/10.1112/blms.70063); preprint [arXiv:2408.01884](https://arxiv.org/abs/2408.01884).
- **Verified content:** Establishes optimal power-weighted Hardy inequalities on finite intervals and Euclidean annuli, including differential-form inequalities and higher-order iterations.
- **Classification:** `CLOSE PRECEDENT`.
- **Implication:** The one-dimensional radial interval problem and annulus improvement are not new. The novelty, if any, is the Dunkl angular-mode minimization and the resulting nonradial extremizers, not the logarithmic annulus sine profile by itself.

### 2.3 Foundational Dunkl and \(h\)-harmonic theory

#### F. Dunkl theory and spherical \(h\)-harmonics

- **Reference:** C. F. Dunkl, “Dunkl Operators and Related Special Functions,” in *Encyclopedia of Special Functions: The Askey–Bateman Project* (2020), pp. 187–216. DOI: [10.1017/9780511777165.008](https://doi.org/10.1017/9780511777165.008).
- **Verified content:** Standard construction of Dunkl operators, reflection groups, Dunkl Laplacian, harmonic polynomials, spherical \(h\)-harmonics, and the associated orthogonal decomposition.
- **Classification:** `EXACT OVERLAP` for the foundational harmonic-analysis machinery; `CLOSE PRECEDENT` for any use of the decomposition in a new weighted quadratic-form identity.
- **Implication:** Completeness of spherical \(h\)-harmonics and the polar decomposition are established tools, not new theorems of this project.

#### G. Xu (2000), harmonic polynomials associated with reflection groups

- **Reference:** Yuan Xu, “Harmonic Polynomials Associated With Reflection Groups,” *Canadian Mathematical Bulletin* 43 (2000), 496–507.
- **Classification:** `CLOSE PRECEDENT`.
- **Implication:** The embedding/polarization of \(h\)-harmonic polynomial spaces into homogeneous polynomial representations must be cited as established structure. The manuscript should not imply that the representation-theoretic realization itself is new.

### 2.4 What remains a plausible gap

1. A full general-function energy decomposition in which the radial derivative of \(V\) couples to the central reflection element \(S_k\), with a rigorous domain statement: `VERIFIED GAP` only provisionally.
2. A sharp threshold for symmetrization determined by the minimum ratio \(\lambda_n/\mu_\chi\), and a proof that this minimum is attained in degree one: `VERIFIED GAP` only provisionally.
3. An exact Beurling–Deny/Markov property threshold for the weighted Dunkl quadratic form: `VERIFIED GAP` only provisionally.
4. Exact shell extremizers whose angular mode changes as the power weight varies: `CLOSE PRECEDENT` for the radial annulus part, potentially `VERIFIED GAP` for the Dunkl angular selection.
5. A multi-step cascade for unequal coordinate multiplicities in \(\mathbb Z_2^N\): potentially new as an explicit classification, but likely a direct consequence of the mode formula and a finite lower-envelope calculation.

**Important limitation:** A web search does not establish a global literature gap. Before submission, search MathSciNet, zbMATH Open, Crossref, arXiv, and citation chains under variants such as “Dunkl Dirichlet form,” “reflection jump form,” “radial weight Dunkl gradient,” “symmetry breaking Hardy,” and “spherical h-harmonic spectrum.” The phrase “15 papers checked” in the blueprint is not independently reproducible from the uploaded pack.

---

## 3. Triviality & Collapse Test (Theorem-by-Theorem)

### Candidate Lemma 1 — Exact joint diagonalization and pointwise jump-kernel identity

**Rating: SOLID if correct; otherwise KILL for the current paper's architecture.**

**What is standard/reducible**
- The polar decomposition of \(\Delta_k\), the eigenvalues \(\lambda_n=n(n+d_k-2)\), and Parseval decomposition into spherical \(h\)-harmonics are standard.
- Once the quadratic form is diagonal in angular modes, the radial coefficient
  \[
  \lambda_n V(r)/r^2-\mu_\chi V'(r)/r
  \]
  is the natural outcome of the weighted integration-by-parts calculation.
- The centrality of \(\sum_{\alpha\in R^+}k(\alpha)(1-\sigma_\alpha)\) follows from conjugacy invariance of the multiplicity function. Its scalar on an irreducible representation is the standard character formula.

**What is not allowed to be hand-waved**
- The equality between the harmonic-mode expression and the pointwise jump-kernel identity is the technical hinge of the project. “Cross terms cancel numerically” is not a proof.
- The claimed identity must be checked with the exact normalization of the Dunkl operators, root lengths, positive roots, and the measure \(h_k(x)\,dx\).
- The pointwise factor \(|\alpha|^2/\langle\alpha,x\rangle^2\) is singular on reflection hyperplanes. The quotient multiplied by \(|u(x)-u(\sigma_\alpha x)|^2\) should be shown locally integrable for smooth \(u\), and the extension to the completed form domain must be justified.
- The \(AC_{\mathrm{loc}}\) regularity claim needs an approximation argument that controls the weighted integrals and does not silently require \(V''\).
- “All three series converge absolutely” needs an explicit estimate, not just formal Parseval.

**Collapse test:** The harmonic diagonalization is not a standalone breakthrough if it follows from a correct integration-by-parts identity and the standard \(h\)-harmonic expansion. The jump-kernel formula is the potentially substantive lemma.

**Mandatory proof check:** Derive the formula first for a single reflection in one dimension, then for a general root system with all cross terms written explicitly. Do not cite \([T_i,T_j]=0\) as a substitute for an algebraic cancellation unless the implication is actually shown.

### Candidate Theorem 1 — Universal first-mode spectral theorem

**Rating: INCREMENTAL.**

**Likely proof in a few steps**
1. Since \(M_k\) is symmetric and commutes with the orthogonal \(G\)-action, it is scalar on each irreducible real reflection block.
2. Taking traces on \(W_\ell\) gives \(M_k|_{W_\ell}=(2\gamma_\ell/N_\ell)I\).
3. On the degree-\(n\) homogeneous polynomial representation, each reflection acts as a tensor power of its action on \(V\).
4. For commuting tensor factors, the elementary inequality
   \[
   I-U^{\otimes n}\preceq \sum_{j=1}^n
   I^{\otimes(j-1)}\otimes(I-U)\otimes I^{\otimes(n-j)}
   \]
   gives the bound \(\mu_\chi\le n\|M_k\|_{\mathrm{op}}\).
5. Since \(\lambda_n=n(n+d_k-2)\), the ratio is bounded below by \((n+d_k-2)/\|M_k\|_{\mathrm{op}}\), which is strictly larger for \(n\ge2\) when \(N\ge2\).

**Why it is not a major theorem by itself**
- The tensor Loewner inequality is elementary for orthogonal involutions.
- The scalar form of \(M_k\) is a standard application of Schur's lemma plus a trace.
- The degree-one minimizer then follows from the quadratic growth of \(\lambda_n\) versus the linear upper bound on \(\mu_\chi\).

**Issues to settle**
- State carefully the \(G\)-equivariant realization of \(\mathcal P_n\) inside \(\operatorname{Sym}^n(V)\). A dimension count or an unexplained “canonical polarization” is not enough.
- Confirm that the relevant representation is orthogonal with the chosen inner product and that the tensor inequality survives restriction to the harmonic subspace.
- Treat reducible root systems, zero multiplicities on components, and the trivial representation explicitly.
- The statement “\(\alpha_{\rm crit}=1\) iff \(N=1\)” assumes \(k\not\equiv0\); keep that qualification adjacent to the assertion.
- For \(k\equiv0\), the infimum defining the threshold has an empty admissible set; defining it as \(+\infty\) is a convention and should be stated as such.

**Editorial judgment:** This is a useful technical engine, not a BREAKTHROUGH. Its value is that it gives an explicit sharp threshold for the main symmetrization theorem.

### Candidate Theorem 2 — Sharp Bessel-pair inequality with modified remainder

**Rating: TRIVIAL once Lemma 1 and the one-dimensional ground-state identity are established.**

The Bessel-pair identity is a standard ground-state transform in one radial variable. The only Dunkl-specific contribution is the angular defect. If
\[
\Phi_V(r)=\inf_{n,\chi}\left(\lambda_n V(r)/r^2-\mu_\chi V'(r)/r\right),
\]
then every angular coefficient is at least \(\Phi_V(r)\). Subtracting \(\Phi_V\) and applying the one-dimensional Bessel-pair identity gives the displayed inequality.

**Necessary checks**
- Prove the infimum is finite and locally attained. The growth \(\lambda_n\sim n^2\) and a linear bound on \(\mu_\chi\) should imply local finiteness when \(V>0\), but write this down.
- Establish continuity of \(\Phi_V\); an infimum of continuous functions is not automatically continuous without the local finite-reduction argument.
- Clarify the Bessel-pair convention for \(W\) of arbitrary sign and the exact regularity required of its positive solution \(\varphi\).
- The “if and only if” \(\Phi_V\equiv0\) versus \(rV'\le\alpha_{\rm crit}V\) relies on the threshold being attained by an admissible degree-one mode. Cite Theorem 1 and prove both directions.

**Editorial judgment:** Keep this theorem as a corollary, not as a separate novelty headline.

### Candidate Theorem 3 — Necessary-and-sufficient symmetrization and nonnegative-\(W\) counterexample

**Rating: SOLID if all quantifiers and the counterexample are proved; presently INCREMENTAL-to-SOLID.**

This is the strongest candidate theorem. The 2025 paper proves the analogous equivalence under \(V'\le0\). A sharp criterion for general \(V\), particularly for increasing \(V\), would be a real extension.

**Collapse test**
- Sufficiency follows immediately from the mode decomposition if every angular coefficient is nonnegative.
- Necessity should follow by selecting a degree-one angular mode and a radial test function supported near a radius where the angular coefficient is negative.
- Thus the equivalence itself may reduce to a short spectral argument after Lemma 1 and Theorem 1. Its significance is the exact sharp criterion, not proof length.

**Quantifier and formulation problems**
- The theorem says “for every \(W\in L^1_{\rm loc}\)” and then calls this “equivalently every \(W\in C\)” and “equivalently every \(W\in C_c^\infty\).” These are not literally the same quantified class. State three separate versions and prove the approximation/regularization implications needed.
- The potential \(W\) must be interpreted so that the right-hand integral is well-defined for the test functions under consideration.
- The radial class in (C) must be specified consistently on a shell and on a punctured ball.
- The equivalence should be stated as: for each admissible \(W\), (A), (B), and (C) are equivalent under the threshold condition. Do not let the wording suggest that (A), (B), and (C) are themselves universal statements independent of \(W\).

**Nonnegative-\(W\) counterexample**
- This is not established by a numerical Green-matrix comparison. A finite-dimensional discretization or sampled kernel inequality is evidence for a conjecture, not proof of an entrywise continuum Green-function comparison.
- Specify the boundary conditions, the Sturm–Liouville operators, the Green kernels, the measure, and the exact comparison theorem.
- Prove the claimed implication for every measurable \(W\ge0\), including the integrability assumptions. As written, “every measurable \(W\ge0\)” is too broad unless the inequality is interpreted in the extended-real sense and the admissible class is specified.
- If the result only holds for smooth compactly supported \(W\ge0\), say so. Do not claim a stronger measurable-potential result.

### Candidate Theorem 4.1 — Beurling–Deny/Markovianity threshold

**Rating: SOLID if the quadratic-form domain is corrected and necessity is rigorous.**

The sufficiency is a direct consequence of the jump-kernel representation and
\[
\bigl||a|-|b|\bigr|\le |a-b|.
\]
The coefficient is nonnegative if \(rV'(r)\le V(r)\), because
\[
\frac{|\alpha|^2}{\langle\alpha,x\rangle^2}\ge \frac1{|x|^2}.
\]

**Critical formulation defect**
- \(|u|\) is generally not in \(C_c^\infty(\Omega)\), even when \(u\in C_c^\infty(\Omega)\). Therefore the displayed assertion \(\mathcal E(|u|)\le\mathcal E(u)\) is not literally an assertion within the stated smooth test-function class.
- Define the quadratic form on a lattice-stable form domain, or state the inequality for \(u\) whose absolute value belongs to the form domain, and prove the required closure property.
- Distinguish the Markov property of a Dirichlet form from the Beurling–Deny criterion unless the form is shown to satisfy the relevant hypotheses.

**Necessity**
- The proposed localized odd-bump construction is plausible but must isolate one reflection without introducing uncontrolled contributions from other reflections.
- A point \(x_0\parallel\alpha\) makes the geometric coefficient attain its lower bound, but the support and reflected support must be chosen so all other reflection pairs are handled.
- Prove the \(O(\varepsilon^2)\) estimate uniformly on the support and control the radial variation of \(V\).

**Editorial judgment:** This is an interesting second result, but it should not be called a “Markovianity characterization” until the form-theoretic statement is precise.

### Candidate Theorem 4.2 — Power-weighted constants and shell extremizers

**Rating: INCREMENTAL.**

The radial one-dimensional calculation is standard after logarithmic substitution. On a finite shell, the transformed radial interval has length \(\log(r_2/r_1)\), and the first Dirichlet eigenvalue contributes \(\pi^2/\log^2(r_2/r_1)\). The sine profile is the expected equality case.

**What may be new**
- The angular minimum over \((n,\chi)\) and the mode changes as \(\alpha\) varies.
- Nonradial and sign-changing minimizers after the first angular threshold.
- The exact one-dimensional exceptional zero modes.

**Required checks**
- Verify the displayed factorization of \(C_{n,\chi}(\alpha)\) algebraically for all \(N\), including \(N=1\), and state separately the cases where \(\mathcal P_n=\{0\}\).
- Prove \(C_{n,\chi}(\alpha)\ge0\) in the claimed dimensions from a proved bound on \(\mu_\chi\). Do not rely on numerical scans.
- Distinguish “sharp constant on \(C_c^\infty(\mathbb R^N\setminus\{0\})\)” from “attained on the shell form domain.” These are different variational problems.
- Establish that the proposed equality functions belong to \(H_{k,0}^1(A_N)\), including the behavior near reflection hyperplanes.
- Prove the equality characterization, not merely that the displayed functions attain equality.
- The claim that the nonradial minimizer is non-\(G\)-invariant requires the selected representation to have no trivial component; establish this for every minimizing angular mode.
- “Unique up to scaling” should be qualified by the dimension of the minimizing angular eigenspace. A radial minimizer is unique up to scalar, but the full equality space at a mode crossing is not.

**Potential overstatement:** The annulus sine extremizer is not itself a new Hardy phenomenon. The new content would be the exact Dunkl mode selection and the resulting symmetry change.

### Candidate Theorem 4.3 — Exact \(\mathbb Z_2^N\) cascade

**Rating: INCREMENTAL.**

For sign-change groups, square-free monomials indexed by subsets are natural joint eigenvectors. Their degrees and reflection eigenvalues make the thresholds
\[
\alpha_m=\frac{d_k+2m-3}{2k_m}
\]
a direct comparison of adjacent candidate modes, assuming the proposed mode list actually exhausts the minimizers.

**Required checks**
- Prove the square-free monomials are \(h\)-harmonic for the stated multiplicity vector.
- Prove no other degree-\(m\) harmonic representation has a smaller value of \(C_{n,\chi}(\alpha)\).
- Prove the lower envelope is exactly the sequence \(m=0,1,\ldots,r\); checking adjacent crossings alone does not rule out a nonadjacent mode undercutting the envelope.
- Strict increase of the thresholds follows from \(k_1\ge\cdots\ge k_r>0\) and the increasing numerator, but state the argument.
- Handle equal multiplicities: several modes may cross with multiplicity at the same threshold; “exact \(r\)-step” should not imply a simple one-dimensional eigenspace.

**Editorial judgment:** This is a nice explicit classification, but it is a specialized corollary of the general spectral formula, not a separate breakthrough.

---

## 4. Fatal Flaw, Counterexample & Hypothesis-Gap Hunt

### 4.1 Issues that must be fixed before any LaTeX drafting

1. **Form-domain error in the Markov statement.** The energy inequality is written for \(u\in C_c^\infty\), but \(|u|\notin C_c^\infty\) in general. Define the closed form domain and prove stability under normal contractions, or state the claim on a suitable Lipschitz/Sobolev core.

2. **Theorem 3's “equivalently” quantifiers are not justified.** \(L^1_{\rm loc}\), continuous, and compactly supported smooth potentials are different classes. A density/approximation lemma with control of the quadratic forms is required.

3. **The pointwise jump-kernel identity is the central unproved bottleneck.** The blueprint itself admits that cancellation of cross-root terms was checked numerically and still needs a clean algebraic proof. Until this is proved, Theorems 2–4 are not established.

4. **The nonnegative-potential counterexample is only numerical at present.** The claimed exact Green-function comparison must be proved analytically. A matrix comparison from a discretization is not a continuum theorem.

5. **The domain statements are inconsistent.** The opening problem permits \(r_1=0\) and \(r_2=\infty\), but the defined completed space \(H_{k,0}^1\) is only introduced for finite shells \(0<r_1<r_2<\infty\). Keep the shell theorem on finite shells unless the other domains receive precise form-domain definitions.

### 4.2 Boundary and degeneracy checks

- **\(N=1\):** The sphere is \(\mathbb S^0\), and only degrees 0 and 1 occur. Treat it separately throughout; do not use arguments that assume an infinite sequence of nonzero harmonic spaces.
- **\(N=1,k=0\):** There is no reflection contribution and no finite critical ratio. The convention \(\alpha_{\rm crit}=+\infty\) must be used consistently.
- **\(N\ge2,k=0\):** The Dunkl problem reduces to the Euclidean problem. The claimed formula must recover no symmetry breaking and the usual radial symmetrization behavior.
- **Reducible groups:** The largest block value \(2\gamma_\ell/N_\ell\) controls the operator norm. Verify all statements when some components have zero multiplicity.
- **Nonessential root systems:** If \(\operatorname{span}R\ne\mathbb R^N\), the orthogonal complement contributes zero to \(M_k\). Make sure the degree-one maximizing subspace is correctly identified.
- **Multiplicity zero on selected root orbits:** The central element and all thresholds must depend only on active reflections, not on inactive roots.
- **Root normalization:** The formula for \(M_k\) is scale-invariant in each root, but every jump-kernel formula must preserve the same normalization.
- **Reflection hyperplanes:** Show that the difference quotient is integrable and that no hidden boundary term appears across a mirror.
- **Complex-valued functions:** If complex functions are retained in Lemma 1, use conjugates in every integration-by-parts calculation. The Markov statement is real-valued and should be separated.
- **Sign of \(V'\):** The sign is unrestricted in the proposed main theorem. All inequalities involving \(\Phi_V\), local minima, and the Markov property must preserve this distinction.
- **Sign of \(W\):** The all-sign \(W\) theorem and the nonnegative-\(W\) counterexample are different assertions. Do not conflate them.
- **Shell boundary conditions:** The sine profile vanishes at both radii, but the weighted form closure and trace interpretation must be established for the Dunkl measure.
- **Sharpness versus attainment:** The whole-space sharp constant is expected to be nonattained, while the finite-shell improved constant is attained. State the admissible class for each claim.
- **Extremizer uniqueness:** At threshold crossings, the minimizing eigenspace can have dimension greater than one. Avoid unqualified uniqueness language.
- **Power-weighted zero constants:** Re-derive the \(N=1\) exceptional exponents directly from the factorization. Do not infer them by continuity from \(N\ge2\).

### 4.3 A specific logical danger in the claimed phase diagram

The three-regime picture is plausible for power weights:
- \(0<\alpha\le1\): the jump form is Markovian and the angular defect is nonnegative;
- \(1<\alpha\le\alpha_{\rm crit}\): the Markov property fails while the angular defect remains nonnegative;
- \(\alpha>\alpha_{\rm crit}\): a degree-one angular mode has negative defect.

But the last bullet establishes failure of the full-vs-radial inequality only after constructing a radial test profile supported where the coefficient is negative. The Markov threshold and symmetrization threshold are logically different tests. Prove each independently; do not infer one from the other.

Also, the phrase “both Markovianity and radial symmetrization fail” should be read as failure of the corresponding universal properties, not failure for every individual test function or every potential \(W\).

### 4.4 What the toy experiments do and do not establish

The reported SymPy and numerical checks are useful for detecting sign and normalization errors. They do **not** establish:
- the pointwise identity for every root system;
- convergence of the harmonic series;
- the operator-norm bound for all degrees;
- the exact lower envelope over all modes;
- the continuum Green-function comparison;
- the form-domain Markov property.

Keep the experiments as supplementary verification. Do not use “ALL ROUND 2 CHECKS PASSED” as mathematical evidence in the proof.

---

## 5. Honest Significance & Venue Calibration

### Reach

- *Journal of Functional Analysis*
- *Calculus of Variations and Partial Differential Equations*

**Current assessment:** Not realistic in the present bundled form. These venues would expect a genuinely strong theorem with a clean conceptual mechanism, complete functional-analytic treatment, and a substantial advance beyond the existing Dunkl Hardy/symmetrization literature. A degree-one tensor estimate plus one-dimensional ground-state transforms will not carry the paper by themselves.

### Target

- *Journal of Geometric Analysis*
- *Journal of Differential Equations*

**Current assessment:** Plausible only if the sharp symmetrization threshold is proved in full generality, the jump-kernel identity is correct, and the paper gives a coherent theorem rather than a catalogue of consequences. The Markov criterion could strengthen the paper if handled as a genuine closed-form result.

### Safe

- *Advanced Nonlinear Studies*
- A specialist inequalities/analysis journal of comparable scope

**Current assessment:** More realistic for a technically correct paper centered on the extension of the 2025 Dunkl symmetrization theorem, with explicit power-weighted consequences. This is not a guarantee of acceptance; novelty and proof quality still matter.

### Unpublishable in current form

The blueprint itself is not publishable. It contains proposed results, proof sketches, numerical checks, and unverified claims, not complete proofs. The following claims would be particularly vulnerable to desk rejection:
- “new pointwise jump-kernel identity” while the cross-root cancellation remains unproved;
- “exact necessary-and-sufficient” statements with unqualified potential classes;
- “Markovianity characterization” stated on a smooth core not stable under absolute value;
- “explicit Perron–Frobenius counterexample” supported only by a Green-matrix computation;
- “breakthrough” framing for a theorem whose core spectral inequality is elementary once the representation embedding is established.

### Single upgrade that could raise the paper by a full tier

Prove a **closed, exact quadratic-form decomposition** for arbitrary radial \(V\) on the natural Dunkl Sobolev form domain, with the reflection operator \(S_k\) diagonalized simultaneously with the spherical Dunkl Laplacian. Then derive, from that one theorem, the sharp necessary-and-sufficient symmetrization threshold and the exact Markov criterion as distinct corollaries.

That would turn the project from a list of Hardy inequalities into a structural theorem about weighted Dunkl quadratic forms. It is the most valuable possible upgrade because it makes the main result conceptually unified and removes the current dependence on a collection of formal calculations.

---

## 6. Mandatory Conditions Before Writing LaTeX

1. **Freeze the main claim.** Make the first paper about the exact general-function energy decomposition and the sharp symmetrization threshold. Move the \(\mathbb Z_2^N\) cascade and the nonnegative-\(W\) counterexample out of the abstract until proved.

2. **Prove the jump-kernel identity on paper.** Expand the Dunkl gradient, perform the weighted integration by parts, and display every cross-root term. A numerical check is not sufficient.

3. **Prove the mode decomposition independently.** Establish the polar Dunkl Laplacian, the \(h\)-harmonic Parseval identity, and the action of \(S_k\) on every isotypic component with precise normalization.

4. **Write a standalone representation-theory lemma.** Prove the equivariant embedding of degree-\(n\) \(h\)-harmonics into \(\operatorname{Sym}^n(V)\), then prove the tensor Loewner inequality and its restriction to the harmonic subspace.

5. **Check all equality cases in Theorem 1.** In particular, prove degree-one attainment, strictness for \(n\ge2\), and the reducible-group maximizing-subspace statement.

6. **Repair Theorem 3's quantifiers.** State separate versions for \(W\in L^1_{\rm loc}\), \(W\in C\), and \(W\in C_c^\infty\), or choose one natural class and prove the extension to the others.

7. **Construct the necessity test explicitly.** If \(rV'(r)>\alpha_{\rm crit}V(r)\) at \(r=r_0\), choose a maximizing degree-one angular mode and a radial bump supported in a sufficiently small neighborhood of \(r_0\). Calculate the resulting negative angular contribution and show the radial contribution does not erase it.

8. **Define the function spaces for every domain.** Separate finite shells, punctured balls, and the punctured whole space. State the closures, traces, and admissible weights for each.

9. **Reformulate the Beurling–Deny theorem.** Define the closed quadratic form and its domain. Prove \(|u|\) belongs to that domain and that the contraction inequality holds. Then prove necessity with a fully controlled localized construction.

10. **Do not use “Perron–Frobenius” as a label for numerical evidence.** Supply an analytic Green-kernel comparison with exact boundary conditions and estimates, or remove the counterexample from Round 1.

11. **Re-derive the whole-space sharp constants.** Check the factorization, the nonattainment claim, and all zero-constant cases, particularly \(N=1\).

12. **Prove the shell equality classification.** Show the equality profile belongs to the form domain and that equality forces the angular component to lie in the minimizing eigenspace.

13. **Prove the \(\mathbb Z_2^N\) lower-envelope claim.** Checking adjacent crossings is insufficient unless you also rule out every other mode and every nonadjacent crossing.

14. **Replace the novelty table's self-scores.** The existing 5/5 novelty and feasibility scores are author assessments, not evidence. Re-score only after the theorem statements and proofs have been independently checked.

15. **Complete a reproducible literature audit.** Record search terms, databases, dates, and exact references. Recover the original full bibliographic details for the Duy–Lam–Lu Euclidean theorem from the 2025 paper's reference list.

16. **Separate theorem from application.** The Bessel-pair remainder, shell sine profile, and coordinate cascade should be presented as consequences of the structural decomposition, not as three unrelated headline discoveries.

17. **Run a final edge-case checklist.** Include \(k=0\), \(N=1\), reducible \(G\), nonessential \(R\), zero multiplicities, root rescaling, complex-valued \(u\), reflection-hyperplane behavior, and threshold equality.

18. **Only then promote to `papers/`.** The current status “ready for Round 3b” is premature until the exact identity, form-domain statement, and counterexample status are resolved.

---

## References checked in this audit

1. Nguyen, D. T., Nguyen, P. V., & Pham, H. T. T. (2025). “Hardy inequalities with Bessel pair for Dunkl operator.” *Advanced Nonlinear Studies*, 25(4), 1127–1141. https://doi.org/10.1515/ans-2023-0198
2. Wang, J. (2022). “Lp Hardy's identities and inequalities for Dunkl operators.” *Advanced Nonlinear Studies*, 22(1), 416–435. https://doi.org/10.1515/ans-2022-0020
3. Tang, L., Chen, H., Shen, S., & Jin, Y. (2022). “Hardy-Rellich Type Inequalities Associated with Dunkl Operators.” *Chinese Annals of Mathematics, Series B*, 43, 281–294. https://doi.org/10.1007/s11401-022-0317-6
4. Lyu, J., Jin, Y., Shen, S., & Tang, L. (2023). “Weighted Hardy–Rellich Inequality for Dunkl Operators.” *Mathematics*, 11(6), 1487. https://doi.org/10.3390/math11061487
5. Gesztesy, F., & Pang, M. M. H. (2025). “Optimal Power-Weighted Birman–Hardy–Rellich-type Inequalities on Finite Intervals and Annuli.” *Bulletin of the London Mathematical Society*, 57(6), 1819–1840. https://doi.org/10.1112/blms.70063
6. Dunkl, C. F. (2020). “Dunkl Operators and Related Special Functions.” In *Encyclopedia of Special Functions: The Askey–Bateman Project*, 187–216. https://doi.org/10.1017/9780511777165.008
7. Xu, Y. (2000). “Harmonic Polynomials Associated With Reflection Groups.” *Canadian Mathematical Bulletin*, 43(4), 496–507.
8. Cazacu, C., & Fidel, I. (2024). “Weighted Hardy-Rellich type inequalities: improved best constants and symmetry breaking.” arXiv:2406.15792. https://arxiv.org/abs/2406.15792

**Final editorial note:** The project should proceed, but the paper should be built around one structural theorem. At present the most defensible contribution is a sharp increasing-weight extension of Dunkl symmetrization, conditional on the exact quadratic-form identity. The broader phase diagram is a consequence package, not yet a demonstrated collection of independent breakthroughs.
