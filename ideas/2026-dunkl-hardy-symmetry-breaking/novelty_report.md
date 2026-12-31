<!-- blueprint-hash: d2d130725bee -->
<!-- novelty-round: 1 -->
<!-- novelty-models: editor=claude-sonnet-5-6, editor=GPT-6, editor=grok-4, blind=Claude Sonnet 5.6, blind=GPT-6, blind=grok-4.5 -->
<!-- novelty-families: claude, grok, openai -->
<!-- novelty-stamped-at: 2026-12-31T02:11:01+00:00 -->

# Step-0 Idea Novelty Audit Report — `2026-dunkl-hardy-symmetry-breaking`

- **Round:** 1
- **Blueprint hash:** `d2d130725bee`
- **Independent model families (3):** `claude, grok, openai`

## Reviewer Verdict Matrix

| File | Role | Model | Family | Verdict | SHA-256 |
| :--- | :--- | :--- | :--- | :---: | :---: |
| `round1_novelty_editor_claude-sonnet-5-6_2026-dunkl-hardy-symmetry-breaking.md` | `editor` | `claude-sonnet-5-6` | `claude` | **GO WITH SCOPE REVISION** | `c80c8d9d33cf` |
| `round1_novelty_editor_gpt-6_2026-dunkl-hardy-symmetry-breaking.md` | `editor` | `GPT-6` | `openai` | **GO WITH SCOPE REVISION** | `74ecf98de556` |
| `round1_novelty_editor_grok-4_2026-dunkl-hardy-symmetry-breaking.md` | `editor` | `grok-4` | `grok` | **GO WITH SCOPE REVISION** | `822d46fce10f` |
| `round1_blind_novelty_claude-sonnet-5-6_2026-dunkl-hardy-symmetry-breaking.md` | `blind` | `Claude Sonnet 5.6` | `claude` | **PARTIALLY KNOWN** | `dfcae19b98da` |
| `round1_blind_novelty_gpt-6_2026-dunkl-hardy-symmetry-breaking.md` | `blind` | `GPT-6` | `openai` | **PARTIALLY KNOWN** | `19db89ad00e6` |
| `round1_blind_novelty_grok-4.5_2026-dunkl-hardy-symmetry-breaking.md` | `blind` | `grok-4.5` | `grok` | **PARTIALLY KNOWN** | `6f11666a9f8a` |

## Full Archived Reviews

Verbatim files and merged bundle archived under `novelty_raw/round1/`.

# Merged Idea Novelty Reviews — `2026-dunkl-hardy-symmetry-breaking` (Round 1)

- **Blueprint hash:** `d2d130725bee`
- **Imported at:** `2026-12-31T02:11:01+00:00`
- **Model families (3):** `claude, grok, openai`

---
## Source: `round1_novelty_editor_claude-sonnet-5-6_2026-dunkl-hardy-symmetry-breaking.md` (`editor` | `claude-sonnet-5-6` | family `claude` | verdict `GO WITH SCOPE REVISION`)

<!-- idea-pack-slug: 2026-dunkl-hardy-symmetry-breaking -->
<!-- idea-round: 1 -->
<!-- idea-pack-hash: d2d130725bee -->
<!-- reviewer-role: novelty_editor -->
<!-- reviewer-model: claude-sonnet-5-6 -->

# Step-0 Novelty and Rigor Audit, Round 1

**Scope of checks.** I ran a few web searches and read the full text of Nguyen–Nguyen–Pham (ANS 2025). I had no MathSciNet or zbMATH access, and one further fetch failed. Mathematical checks below are by hand. I did not run the blueprint's scripts.

## 1. Overall Verdict

**`GO WITH SCOPE REVISION`**

I found no false theorem, and I found no prior statement of the sharp threshold α_crit. But the advertised machinery (tensor Loewner inequality, cross-root cancellation, perturbed potentials, FEM evidence) dresses up arguments of a few lines each, so this is a clean short paper, not a JFA or Calc. Var. paper.

## 2. Overlap, Folklore & Hidden Prior-Art Audit

| Result | Closest prior art | Class |
|---|---|---|
| Lemma 1(1), diagonalization | Nguyen–Nguyen–Pham (NNP), *ANS* 25 (2025), Thm 1.1, Lemma 2.1 and eq. (2.1): same h-harmonic expansion, with the reflection term bounded by sign instead of diagonalized | `CLOSE PRECEDENT` |
| Lemma 1(2), jump kernel | Velicu, arXiv:1811.11118, Lemma 3.1 (carré du champ) gives it for V = 1 and implies it for radial V (Section 3 below) | `CLOSE PRECEDENT` |
| Theorem 1, α_crit | None found. The scalars μ_χ are standard central-element eigenvalues (compare the h_c(χ) function of rational Cherednik theory) `[UNVERIFIED — CHECK]` | `VERIFIED GAP` (limited search) |
| Theorem 2, V′ ≤ 0 | NNP Thm 1.1 | `EXACT OVERLAP` |
| Theorem 2, 0 < rV′ ≤ α_crit V | None found | `VERIFIED GAP` |
| Theorem 3(1–2), V′ ≤ 0 | NNP Thm 1.2 | `EXACT OVERLAP` |
| Theorem 3, k = 0 | Duy–Lam–Lu, *J. Geom. Anal.* 32 (2022), as quoted in NNP Theorem F | `EXACT OVERLAP` |
| Theorem 3(3), W ≥ 0 | None found | `VERIFIED GAP` |
| Theorem 4(1), Beurling–Deny | Velicu, same paper: Γ(\|f\|) ≤ Γ(f) at V = 1 | `CLOSE PRECEDENT` |
| Theorem 4(2), power weights with α ≤ 0 | NNP Cor. 1.1 (α = −2ε); Velicu, arXiv:1901.08866 (α = 0) | `EXACT OVERLAP` |
| Theorem 4(2), odd or antisymmetric sectors | Hoffmann-Ostenhof–Laptev line; arXiv:2612.43311 (27 Dec 2026), sharp weighted inequalities on cones and for antisymmetric functions (seen in search excerpts only) | `CLOSE PRECEDENT` |
| Theorem 4(2), shell remainder π²/ln² | Classical one-dimensional log substitution; Gesztesy–Pang for Euclidean annuli `[UNVERIFIED — CHECK]` | `CLOSE PRECEDENT` |

Two of the blueprint's criticisms of NNP check out against the text. Theorem 1.1 assumes C¹ weights but its proof uses V″. The (C)⇒(B) step uses the square root of a spherical average without addressing its smoothness. Describe these as repairable gaps, not errors.

NNP also cites Do–Lam–Lu, *J. Geom. Anal.* 34 (2024), on symmetrization and symmetry breaking for Hardy–Rellich. Add it to the related work. arXiv:2612.43311 is four days old and must be read before submission.

## 3. Triviality & Collapse Test (Theorem-by-Theorem)

### Lemma 1(1): `TRIVIAL`
Integrate by parts once, use x·∇ₖu = r∂ᵣu + Sₖu, and cancel ∫V′ū∂ᵣu before expanding. This is correct and tidier than NNP, but it is a computation.

### Lemma 1(2): `TRIVIAL`
The blueprint's main technical risk does not exist. Take u real, V smooth and radial, and Γ = ½(Δₖ(u²) − 2uΔₖu). Then ΔₖV = V″ + (d_k−1)V′/r, and symmetry of Δₖ gives

∫VΓ(u) dμ = −∫V u Δₖu dμ − ∫V′ u ∂ᵣu dμ.

Comparing with the first integration by parts,

∫V|∇ₖu|² dμ = ∫VΓ(u) dμ − ∫(V′/r) u Sₖu dμ.

By G-invariance, ∫(V′/r) u Sₖu dμ = ½ Σ k(α) ∫(V′/r) |u − u∘σ_α|² dμ. Inserting Velicu's formula for Γ gives the identity. No cross-root terms need to be handled. Mollify for V ∈ AC_loc.

### Theorem 1: `TRIVIAL` as a proof, useful as a statement
P_n embeds G-equivariantly in V^{⊗n}. The reflections acting in separate tensor slots commute and have eigenvalues ±1, so I − σ^{⊗n} ≤ Σ_m (I − σ^{(m)}). Summing with weights k(α) gives Sₖ ≤ Σ_m Mₖ^{(m)} ≤ n‖Mₖ‖. Then for n ≥ 2,

λ_n/μ_χ ≥ (n+d_k−2)/‖Mₖ‖ > (d_k−1)/‖Mₖ‖.

Schur's lemma and the trace give ‖Mₖ‖ = max 2γ_ℓ/N_ℓ. The whole theorem fits in half a page. Do not sell a "Tensor Loewner inequality": it is a union bound on signs.

### Theorem 2: `TRIVIAL`
Lemma 1(1), then one-dimensional Picone on each mode, then Φ_V as a lower bound for the angular terms. The increment over NNP is the range 0 < rV′ ≤ α_crit V.

### Theorem 3(1–2): `INCREMENTAL`
This is the best headline. Sufficiency is mode-by-mode. Necessity is short: with ψ ≥ 0 supported where the first-mode potential c is negative, P = r^{d_k−1}V, and W_ε = −(Pψ′)′/(r^{d_k−1}(ψ+ε)), condition (C) holds with ground state ψ+ε, while (A) tested on the mode ψ tends to ∫cψ² r^{d_k−1}dr < 0.

### Theorem 3(3): `INCREMENTAL`
True, with a short analytic proof (Section 4, item 1).

### Theorem 4(1): `INCREMENTAL`
Sufficiency is immediate from the kernel sign, since ⟨α,x⟩² ≤ |α|²|x|². Necessity is a two-bump test. I checked that for small bumps only the root ±α changes under u ↦ |u|, apart from orthogonal roots, under which a suitably chosen bump does not change sign. The threshold α_BD = 1 is Cauchy–Schwarz.

### Theorem 4(2): `INCREMENTAL` on ℝᴺ∖{0}, `TRIVIAL` on shells
Completing the square plus the classical one-dimensional inequality. "Symmetry-breaking extremizers" means that the angular minimum moves from mode 0 to mode 1 in a separable linear problem. Nothing nonlinear bifurcates.

### Theorem 4(3): `TRIVIAL`
With K_m = k₁+…+k_m, compare f(m) = m(m+d_k−2) − 2αK_m. The difference f(m+1) − f(m) = 2m+d_k−1−2αk_{m+1} gives the thresholds at once. Demote to an example. As a check, k = (1.2, 0.7, 0.3) reproduces the blueprint's thresholds 8/3, 6, 52/3.

**Package as a whole:** `INCREMENTAL`.

## 4. Fatal Flaw, Counterexample & Hypothesis-Gap Hunt

No fatal flaw found. The following need repair.

1. **Theorem 3(3) is underspecified and unproved as written.** "A₂(1,3)" reads both as the annulus A_N with N = 2 and as the root system A₂, and R and k are not stated. A single discretized Green matrix for mode 1 is not a proof, and all modes (n,χ) must be handled. A proof that works on a shell:
   - Take V = 1 + w·η((r−r₀)/w), with η compactly supported and r₀·max η′ > α_crit. Then max rV′/V > α_crit for small w, while V → 1 uniformly and V′ → 0 in L¹.
   - Modes with λ_n/μ_χ ≥ sup rV′/V have nonnegative potential, so G_{n,χ} ≤ G₀ by the maximum principle. Finitely many modes remain.
   - For each of these, G₀ − G_{n,χ} = ∫G₀ c_{n,χ} G_{n,χ} (measure r^{d_k−1}dr). The positive part of c_{n,χ} is bounded below by a multiple of λ_n V/r², and the V′ part contributes O(w) relative to boundary distances. So G_{n,χ} ≤ G₀ for small w.
   - For W ≥ 0, the top eigenvalue of W^{1/2}G W^{1/2} is monotone in the positive kernel G, so (C) implies (A).

   This would give the statement for every (R,k) with k ≢ 0 and every shell. Verify it, including approximation of general measurable W, and drop the FEM evidence.

2. **"Universal thresholds" is wrong for α_crit.** It depends on N and k through (d_k−1)/‖Mₖ‖. Only α_BD = 1 is independent of them.

3. **Theorem 4(1) evaluates the form at |u|,** which is not in C_c^∞. State the form domain (Lipschitz with compact support is enough). "Markovian" needs a closed form, so prove closability or say "normal contraction property on Lipschitz functions".

4. **Function spaces in Theorem 4(2).** "Never attained in the finite-RHS class" does not define the class. State the completion. For N = 1, show which zero-mode functions belong to it.

5. **Regularity in Theorem 2.** Say in what sense φ solves the ODE when V ∈ C¹ and W ∈ C. In Theorem 3, W_ε is only continuous when V is C¹, so prove the downward smoothing needed for the C_c^∞ quantifier.

6. **Sharpness wording.** α_crit is sharp for the principle quantified over all signed W. It is not sharp for W ≥ 0, and for a single given weight pair symmetry may persist beyond it. Say this next to the headline claim.

Checked and found consistent: the completed-square form of C_{n,χ}; its zero set for N = 1 and N ≥ 2; T(|x|^{−2k} sgn x) = 0; α_crit = 1 exactly when N = 1 and k > 0; the lower bound 1 + (N−1)/(2γ_k); and the guard d_k > 1 for uniqueness.

## 5. Honest Significance & Venue Calibration

| Level | Venues |
|---|---|
| Reach | *J. Geom. Anal.* |
| Target | *Advanced Nonlinear Studies*, *J. Math. Anal. Appl.* |
| Safe | *Archiv der Mathematik* or *Proc. AMS*, if cut to Theorems 1 and 3 |

I expect a desk rejection from *J. Funct. Anal.* and *Calc. Var. PDE*: the problem separates completely into one-dimensional inequalities, and the one new spectral fact has a three-line proof. *J. Differential Equations* is a poor fit because there is no differential-equation theory here beyond Sturm–Liouville.

The positive case is real. A sharp, explicit threshold extending a 2025 symmetrization principle from V′ ≤ 0 to rV′ ≤ α_crit V, with necessity, is a clear and quotable theorem.

**The single upgrade worth a tier:** obtain the sharp symmetrization threshold for the second-order Dunkl Hardy–Rellich inequality (your Direction C). There the radial and angular parts interact, so the mode-by-mode collapse is no longer automatic. I have not checked that it is feasible.

## 6. Mandatory Conditions Before Writing LaTeX

1. Retitle and lead with one theorem: the necessary and sufficient condition rV′ ≤ α_crit V, stating that it concerns signed W.
2. State NNP Theorems 1.1 and 1.2 explicitly and mark V′ ≤ 0 as known.
3. Replace the tensor inequality framing with a short spectral lemma.
4. Replace the planned cross-root proof of Lemma 1(2) with the carré du champ derivation, and credit Velicu.
5. Restate Theorem 3(3) with explicit N, R, k and domain, then prove it analytically.
6. Move the shell inequality and the ℤ₂ᴺ cascade to corollaries or examples. Remove them from the novelty claims.
7. Drop "universal" for α_crit, and drop "bifurcation" unless you say it means an eigenvalue crossing.
8. Fix the form domain, closability and completion issues in items 3 and 4 of Section 4.
9. Read arXiv:2612.43311 and Do–Lam–Lu (2024) in full. Search MathSciNet and zbMATH for the bound μ_χ ≤ n‖Mₖ‖ in Cherednik-algebra language.
10. Re-verify every DOI and theorem number in the blueprint's literature list. I checked the NNP statements directly, not the whole list.
11. Cut the Lean plan to the spectral lemma and the necessity argument. Formalizing completed squares adds no credibility.

---
## Source: `round1_novelty_editor_gpt-6_2026-dunkl-hardy-symmetry-breaking.md` (`editor` | `GPT-6` | family `openai` | verdict `GO WITH SCOPE REVISION`)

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

---
## Source: `round1_novelty_editor_grok-4_2026-dunkl-hardy-symmetry-breaking.md` (`editor` | `grok-4` | family `grok` | verdict `GO WITH SCOPE REVISION`)

<!-- idea-pack-slug: 2026-dunkl-hardy-symmetry-breaking -->
<!-- idea-round: 1 -->
<!-- idea-pack-hash: d2d130725bee -->
<!-- reviewer-role: novelty_editor -->
<!-- reviewer-model: grok-4 -->

# RUTHLESS STEP-0 IDEA NOVELTY & RIGOR AUDIT — ROUND 1

## 1. Overall Verdict

**GO WITH SCOPE REVISION**

The core claim—that weighted first-order L² Dunkl Hardy inequalities exhibit a genuine three-regime phase diagram (Markovian / non-Markovian-but-symmetric / symmetry-breaking) controlled by the sharp thresholds α_BD = 1 and α_crit(R,k) = (d_k-1)/‖M_k‖_op when V is increasing—is not folklore and is not covered by the 2025 Nguyen–Nguyen–Pham paper (which forces V' ≤ 0) nor by Wang 2022 (G-invariant only) nor by Velicu 2021 (non-sharp, no spectrum of S_k). The jump-kernel identity, the first-mode spectral theorem via Tensor Loewner, the shell extremizers, and the Z₂^N cascade are non-trivial and appear new. However, several statements over-claim uniqueness/attainment, the nonnegative-W counter-example is only sketched, and the technical bottleneck on cross-terms for non-orthogonal roots must be written out cleanly or the whole jump-kernel identity collapses. With the listed cuts and verifications the paper is publishable in a strong analysis journal; without them it is incremental at best.

## 2. Overlap, Folklore & Hidden Prior-Art Audit

- **Nguyen–Nguyen–Pham, Adv. Nonlinear Stud. 25(4) (2025), 1127–1141 (DOI 10.1515/ans-2023-0198)**  
  Exact setting of Bessel-pair Dunkl Hardy + symmetrization principle, but **strictly under the hypothesis V' ≤ 0**. Their Theorem 1.2 is the precise analogue of Candidate Theorem 3 restricted to the decreasing case. Classification: **CLOSE PRECEDENT** (the V' > 0 regime and the phase diagram are the claimed gap).

- **Wang, Adv. Nonlinear Stud. 22(1) (2022), 416–435 (DOI 10.1515/ans-2022-0020)**  
  p-Bessel-pair identities for Dunkl, but **only for G-invariant functions**. No symmetry breaking possible by construction. Classification: **CLOSE PRECEDENT** (radial reduction only).

- **Velicu, Commun. Contemp. Math. 23(6) (2021), 2050024 (arXiv:1901.08866)**  
  Sharp unweighted Dunkl Hardy + non-sharp weighted Dunkl–CKN via Young. No reflection-operator spectrum, no α_crit, no symmetry breaking. Classification: **CLOSE PRECEDENT** (baseline unweighted constants recovered as special cases).

- **Duy–Lam–Lu, J. Geom. Anal. 32(4) (2022), 109**  
  Classical Euclidean gradient: first-order weighted Hardy **never** breaks radial symmetry. Classification: **VERIFIED GAP** (the Dunkl reflection terms are precisely what create the new thresholds).

- **Tang–Chen–Shen–Jin / Lyu–Jin–Shen–Tang (2022–2023)**  
  Second-order Dunkl Hardy–Rellich with crude 2γ_k bound on the reflection defect; never compute the exact spectrum of S_k on P_n and never treat first-order lower bounds for α > 0. Classification: **CLOSE PRECEDENT** (second-order only).

- **Gesztesy–Pang, Bull. London Math. Soc. 57(6) (2025)**  
  Sharp power-weighted Hardy/Birman–Hardy–Rellich on Euclidean annuli (k ≡ 0). Classification: **VERIFIED GAP** (zero Dunkl content).

- **Folklore / classical radial Hardy + Bessel pairs (Ghoussoub–Moradifam and subsequent works)**  
  The 1-D Bessel-pair identity and the log-substitution + Wirtinger argument for shells are standard once the angular defect is controlled. Classification: **CLOSE PRECEDENT** (the novelty is the control of the angular defect via μ_χ and α_crit).

No earlier paper computes the operator norm of M_k, proves the first-mode minimizer property via Tensor Loewner, or exhibits the three-regime diagram with explicit α_BD = 1 < α_crit. The gap is real.

## 3. Triviality & Collapse Test (Theorem-by-Theorem)

- **Lemma 1 (joint diagonalization + pointwise jump-kernel)**  
  The diagonalization is a routine spherical h-harmonic expansion once one knows S_k acts by scalars μ_χ on isotypics (standard representation theory of Coxeter groups). The jump-kernel identity requires a non-trivial cancellation of cross-terms for non-orthogonal roots; if that cancellation is clean it is **SOLID**, otherwise the whole lemma collapses. Rate: **SOLID** (conditional on the algebraic identity).

- **Theorem 1 (Universal First-Mode Spectral Theorem)**  
  ‖M_k‖_op via Schur on irreducible blocks is elementary. The Tensor Loewner inequality on V^{\otimes n} and the transfer to P_n via polarization is the only non-trivial step; once written it is a clean linear-algebra argument. The strict attainment at n=1 is new. Rate: **SOLID**.

- **Theorem 2 (Sharp Bessel-pair + modified remainder Φ_V)**  
  Once Lemma 1 is available this is a 1-D Bessel-pair identity plus the definition of Φ_V. Rate: **INCREMENTAL**.

- **Theorem 3 (Necessary & sufficient symmetrization + nonnegative-W counter-example)**  
  Equivalence (1)⇔(2) is the natural extension of Nguyen et al. 2025 to V'>0; the necessity argument via smooth perturbation is standard. The nonnegative-W counter-example (explicit bump + Sturm–Liouville comparison) is the only genuinely new piece and is currently only numerically verified. Rate: **SOLID** if the analytic comparison is completed; otherwise **INCREMENTAL**.

- **Theorem 4 (Three-regime phase diagram, constants, shell extremizers, Z₂^N cascade)**  
  Beurling–Deny characterization from the jump-kernel is immediate. Power-weighted constants on R^N\{0} recover known formulae; the shell constants + explicit extremizers via log-substitution + Wirtinger are standard once the angular spectrum is known. The Z₂^N cascade via square-free monomials is clean and new. Rate: **SOLID** (the phase diagram itself is the main contribution).

Overall the package does not collapse to a 5-line corollary of existing work.

## 4. Fatal Flaw, Counterexample & Hypothesis-Gap Hunt

1. **Cross-term cancellation in jump-kernel (Lemma 1(2))**  
   For non-orthogonal roots (A₂, B₂, \ldots) the expansion of |E_k u|^{2} produces cross terms ∑_{α≠β}. These must cancel identically against the integration-by-parts contributions coming from 2∇u·E_k u. The blueprint claims numerical verification to 10^{-14} but no algebraic identity is written. If the cancellation fails even for one pair of roots the pointwise identity is false and the Beurling–Deny characterization collapses. **Fatal if not proved cleanly.**

2. **Boundary terms for AC_loc weights and for infinite intervals**  
   The radial Euler cancellation is claimed to remove ±∫V'ū∂_r u before expansion, but for V only AC_loc the product V|u|^{2} may not have classical derivatives. Density of C_c^\infty in H_{k,0}^1 on shells is fine, but the passage to the whole space or to punctured balls requires careful cut-offs near 0 and ∞; the blueprint is silent on the precise function-space completion when r_1=0 or r_2=\infty.

3. **Sign of V and of W**  
   Lemma 1 allows arbitrary real V, but Theorems 2–4 force V>0. The phase diagram is stated only for power weights r^\alpha. For general increasing V the threshold α_crit is replaced by the pointwise condition rV'/V ≤ α_crit; the blueprint correctly identifies this but does not discuss whether the extremizers remain the same.

4. **N=1 zero-mode**  
   The odd function |x|^{-2k}sgn(x) is correctly identified as a zero mode of T when α=1+2k. The statement “C_Dunkl(α)=0 iff α\in{1-2k,1+2k}” is sharp, but the corresponding statement for shells needs the log-substitution to be checked carefully because the weight r^{d_k-1}=r^{2k} becomes singular.

5. **Nonnegative-W counter-example**  
   Currently only a numerical Green’s-function comparison on A_2(1,3). An analytic proof (explicit piecewise-constant or elementary comparison) is required; otherwise the claim that the sign-changing quantifier is sharp remains incomplete.

6. **Over-claimed uniqueness of extremizers**  
   On shells the extremizers are unique up to scaling only inside each isotypic component; the blueprint correctly writes the direct sum over M(α), but the language “unique and strictly positive radial for α<α_crit” must be qualified by the multiplicity of the ground state.

No outright false statement was found, but the algebraic gap in the jump-kernel and the incomplete analytic counter-example are the two places where the paper can still die.

## 5. Honest Significance & Venue Calibration

- **Reach**: J. Funct. Anal., Calc. Var. PDE — possible only if the jump-kernel identity is written with full algebraic transparency and the nonnegative-W counter-example is analytic.  
- **Target**: J. Geom. Anal., Adv. Nonlinear Stud., J. Differential Equations, Comm. Contemp. Math. — realistic once the two gaps above are closed.  
- **Safe**: lower-tier nonlinear-analysis journals.  
- **Unpublishable**: if the cross-term cancellation is left as “numerically verified” or if the phase diagram is stated without the precise operator-norm formula for M_k.

Single upgrade that raises the paper a full tier: a clean, self-contained algebraic proof of the cross-term cancellation that works for arbitrary finite Coxeter systems (not just orthogonal or rank-2). That identity, once written, becomes a useful lemma in its own right.

## 6. Mandatory Conditions Before Writing LaTeX

1. Write the complete algebraic identity that shows the cross-terms ∑_{α≠β} vanish identically in the expansion of |∇_k u|^{2} - |∇u|^{2} - (1/2)∑_\alpha k(\alpha)(|α|^{2}/⟨α,x⟩^{2})|u-u(σ_\alpha x)|^{2}. Do not rely on numerical checks.
2. Convert the nonnegative-W counter-example from FEM/Green-matrix numerics into a purely analytic Sturm–Liouville comparison (or an explicit piecewise-constant V).
3. Add precise statements of the function spaces (completion of C_c^\infty under the full H_k^{1}-norm, density, and the treatment of the singular endpoints 0 and ∞).
4. Qualify all uniqueness claims for extremizers by the multiplicity of the minimizing eigenspace M(α).
5. Insert the explicit formula for ‖M_k‖_op on every classical irreducible root system (A_{N-1}, B_N, D_N, \ldots) so that α_crit is concrete.
6. Cut any language that claims “first”, “sharp”, or “surprising” without an immediate citation or a one-line comparison to Nguyen–Nguyen–Pham 2025 and Velicu 2021.
7. Keep the Z₂^N cascade and the three-regime diagram; they are the strongest parts of the blueprint.
8. After the above, re-run the full numerical verification suite on A₂ and B₂ with the algebraic identity in hand; only then promote to papers/.

Once these eight items are satisfied the manuscript is ready for a strong target journal. Until then it remains a promising but incomplete blueprint.

---
## Source: `round1_blind_novelty_claude-sonnet-5-6_2026-dunkl-hardy-symmetry-breaking.md` (`blind` | `Claude Sonnet 5.6` | family `claude` | verdict `PARTIALLY KNOWN`)

<!-- idea-pack-slug: 2026-dunkl-hardy-symmetry-breaking -->
<!-- idea-round: 1 -->
<!-- idea-pack-hash: d2d130725bee -->
<!-- reviewer-role: blind_novelty -->
<!-- reviewer-model: Claude Sonnet 5.6 -->

## 1. Blind Verdict

**`PARTIALLY KNOWN`**

I found no false theorem, but Theorem 2 and the equivalence in Theorem 3 are already published under the stronger hypothesis $V'\le 0$, and most of the rest follows in a few lines from standard $h$-harmonic analysis. The apparently new content is the threshold $rV'\le\alpha_{\rm crit}V$ with $\alpha_{\rm crit}=(d_k-1)/\|M_k\|_{\rm op}$, its separation from the positivity threshold $rV'\le V$, and possibly Theorem 3(3); these are neat, but not deep.

*Method note:* the author's bibliography was not shown to me. The prior art below comes from memory and from a few web searches of my own. "Not located" means only that those searches did not find it.

## 2. Independent Prior-Art Recognition

### 2.1 The closest paper (read in full)

D. T. Nguyen, P. V. Nguyen, H. T. T. Pham, *Hardy inequalities with Bessel pair for Dunkl operator*, Adv. Nonlinear Stud. **25** (2025), 1127–1141, doi:10.1515/ans-2023-0198 (open access).

| Their result | Candidate counterpart | What the candidate adds |
|---|---|---|
| Theorem 1.1: Bessel pair $(r^{d_k-1}V,r^{d_k-1}W)$ gives $\int V\lvert\nabla_k u\rvert^2-\int W\lvert u\rvert^2\ge\int V\lvert\varphi\,\mathcal R(u/\varphi)\rvert^2$ on $B_R\setminus\{0\}$ if $V'\le0$ | Theorem 2 | Allows $rV'\le\alpha_{\rm crit}V$; adds the defect term $\Phi_V$; shells |
| Theorem 1.2: (A) $\Leftrightarrow$ (B) $\Leftrightarrow$ (C) if $V'\le0$, with $W$ of either sign | Theorem 3(1)⇒(2) | Weakens $V'\le0$ to $rV'\le\alpha_{\rm crit}V$ and proves the converse |
| Inequality (2.1) and Lemma 2.1 in the proofs | Lemma 1 | Exact identity instead of a one-sided bound |

This paper must be cited and compared line by line. Any presentation of the Bessel-pair inequality or of the symmetrization principle as new would be rejected. The honest claim is: *"we replace $V'\le0$ by the optimal condition $rV'\le\alpha_{\rm crit}V$."*

### 2.2 Other prior art

- **A. Velicu**, *Hardy-type inequalities for Dunkl operators…*, arXiv:1901.08866 (Commun. Contemp. Math.). Sharp unweighted Dunkl–Hardy inequality and $h$-harmonic improvements. Covers $\alpha=0$ in Theorem 4(2).
- **J. Wang**, *$L^p$ Hardy's identities and inequalities for Dunkl operators*, Adv. Nonlinear Stud. **22** (2022), 416–435. Bessel-pair identities for $G$-invariant $u$ (as reported in the 2025 paper above).
- **Dao, Duy, Lam, Nguyen**, *Hardy–Sobolev inequalities with Dunkl weights*, Acta Math. Vietnam. **48** (2023). Identities for $\nabla$ and $\mathcal R$ with weight $h_k$ (same source).
- **Duy, Lam, Lu**, J. Geom. Anal. **32** (2022), on $p$-Bessel pairs. Symmetrization principle for the ordinary gradient with monomial weights.
- **Ghoussoub–Moradifam**, Math. Ann. **349** (2011). Bessel pairs.
- **Anoop–Parui**, Collect. Math. **70** (2019). Hardy inequality for the Dunkl gradient.
- *Sharp Hardy–Rellich type inequalities associated with Dunkl operators*, arXiv:2001.00857. Uses the same spherical decomposition.
- **Dai–Xu**, *Analysis on h-harmonics and Dunkl transforms*; **Dunkl** (1989); **Rösler**'s lecture notes on Dunkl operators. Polar form of $\Delta_k$ and $\lambda_n=n(n+d_k-2)$.
- The $V\equiv1$ identity $\int\lvert\nabla_k u\rvert^2=\int\lvert\nabla u\rvert^2+\text{(nonnegative reflection jumps)}$ and the Markov property of the Dunkl heat semigroup are classical (Rösler–Voit on Dunkl–Markov processes; Velicu on Dunkl Sobolev inequalities) `[UNVERIFIED — CHECK exact statements]`.

### 2.3 Statement by statement

| Statement | Status |
|---|---|
| Lemma 1 | Standard computation; a sharpening of (2.1) in the 2025 paper |
| Theorem 1 | Not located as stated; elementary representation theory |
| Theorem 2 | Known for $V'\le0$; the extension is immediate from Lemma 1 |
| Theorem 3(1)–(2) | Sufficiency known for $V'\le0$; sharp condition and converse not located |
| Theorem 3(3) | Not located |
| Theorem 4(1) | Not located for general $V$; elementary |
| Theorem 4(2) | $\alpha=0$ known; general $\alpha$ is separation of variables plus 1D Hardy/Poincaré |
| Theorem 4(3) | Explicit computation for the product group |

## 3. Theorem-by-Theorem Triviality & Counterexample Audit

### Lemma 1: correct; a three-line proof exists

For $G$-invariant $V$ one has $T_j(Vf)=VT_jf+(\partial_jV)f$. The Euler identity is $\sum_j x_jT_j=r\partial_r+S_k$. Integrating by parts,
$$\int V\lvert\nabla_ku\rvert^2d\mu_k=-\int V\bar u\,\Delta_ku\,d\mu_k-\int\frac{V'}{r}\,\bar u\,(r\partial_r+S_k)u\,d\mu_k .$$
The polar form of $\Delta_k$ and one radial integration by parts give the joint diagonalization. The jump formula is the same identity written with $\langle(1-\sigma_\alpha)u,u\rangle=\tfrac12\lVert u-u\circ\sigma_\alpha\rVert^2$. A referee who sees this will not accept Lemma 1 as a main result.

I checked the $N=1$ odd mode by hand: the angular coefficient is $2k(V/r^2-V'/r)$, as predicted.

Side conditions:
- For $k_\alpha>\tfrac12$, elements of $H^1_{k,0}$ may jump across the mirror $\alpha^\perp$. Define $\nabla u$ there as the gradient off the mirrors and say why the splitting survives completion. It does, since both pieces are controlled by the Dunkl norm.
- For $V\in AC_{\rm loc}$, justify absolute convergence by the uniform bound in $r$ on $\sum\lambda_n\lvert u_{n,\chi,j}(r)\rvert^2$.

### Theorem 1: correct; essentially trivial

- Part 1 is Schur's lemma plus a trace.
- Part 2 has a very short proof. $\mathcal P_n$ sits inside the degree-$n$ polynomials, hence inside the $G$-module $(\mathbb R^N)^{\otimes n}$. For commuting signs, $1-\prod_i\varepsilon_i\le\sum_i(1-\varepsilon_i)$. So
$$1-\sigma_\alpha^{\otimes n}\le\sum_{i=1}^n(1-\sigma_\alpha)^{(i)},\qquad S_k\big|_{(\mathbb R^N)^{\otimes n}}\le\sum_{i=1}^n M_k^{(i)}\le n\lVert M_k\rVert_{\rm op}.$$
- Part 3 follows from $\lambda_n/n=n+d_k-2$, which is strictly increasing, with equality attained on linear functions.

No counterexample. The edge cases $N=1$, $V_0\ne\{0\}$ and reducible $R$ are consistent. Irreducibility is not needed for the main formula. This is a good proposition, not a "Universal Spectral Theorem".

### Theorem 2: correct; incremental

- $\Phi_V\equiv0\iff rV'\le\alpha_{\rm crit}V$ is the definition of $\alpha_{\rm crit}$ rewritten.
- State the Bessel-pair convention, i.e. $(r^{d_k-1}V\varphi')'+r^{d_k-1}W\varphi=0$.
- **"Sharp" is not supported.** No optimality is asserted. $\Phi_V$ takes the worst mode separately at each $r$, so when the minimizing mode changes with $r$ the bound need not be optimal. The sharp criterion is the family of mode-wise 1D inequalities.

### Theorem 3(1)–(2): correct, including the $C_c^\infty$ quantifier

(B) $\Leftrightarrow$ (C) always holds, mode by mode. The only content is (C) $\Rightarrow$ (A). For necessity, the paper needs an explicit $W$. One construction: let $p=r^{d_k-1}V$, let $g\ge0$ be smooth, with a single nondegenerate zero at a bad point $r_0$ and $g\equiv1$ outside a compact set, and put $\varphi_n=e^{-ng}$. Then
$$W_n=-\frac{(p\varphi_n')'}{p\,\varphi_n}=\frac{n(pg')'}{p}-n^2g'^2\in C_c((r_1,r_2)).$$
The radial inequality holds by Picone. A cut-off of $\varphi_n$ violates the bad-mode inequality for large $n$. Since $V$ is only $C^1$, replace $W_n$ by a $C_c^\infty$ minorant that is uniformly close to it.

A compactly supported $W$ is not automatic here, so do not leave this step to "choose a suitable $W$".

### Theorem 3(3): true by my argument, but badly stated

**Defects.**
1. $R$ and $k$ are not quantified. For $k\equiv0$ no weight can violate (1).
2. "violating $\max(rV'/V)>\alpha_{\rm crit}$" says the opposite of what is meant. Read literally it means $\max\le\alpha_{\rm crit}$, and the claim becomes vacuous. Write "violating (1), that is, $\max rV'/V>\alpha_{\rm crit}$".

**Proof sketch** (works for any $R$, $k\not\equiv0$, $N\ge2$ and any shell).
- Take $rV'/V=\eta$, a smooth bump of height $A>\alpha_{\rm crit}$ and width $\varepsilon$. Then $V\to1$ uniformly as $\varepsilon\to0$.
- Only finitely many modes have $Q_{n,\chi}=V(\lambda_n-\mu_\chi\eta)/r^2$ negative anywhere, and $\int(Q_{n,\chi})_-=O(\varepsilon)$.
- If $W\ge0$ satisfies (C), there is a positive supersolution $\varphi$. Because $(p\varphi')'\le-pW\varphi\le0$, $\varphi$ is concave in $s=\int dr/p$. It therefore has a Harnack constant on compact sets that does not depend on $W$.
- Write $f=\varphi g$. The radial deficit is at least $\int p\,\varphi^2\lvert g'\rvert^2$. A 1D Sobolev estimate, using $Q>0$ on a fixed set outside the bump, absorbs $\int Q_-r^{d_k-1}f^2$ when $\varepsilon$ is small.

This is the least routine point in the package. It also shows that for $W\ge0$ the exact condition on $V$ is **not identified**. The claim is only an existence statement and should not be called "sharpness" of anything beyond the quantifier.

### Theorem 4(1): correct; elementary

Sufficiency: the jump kernel is nonnegative because $\lvert\alpha\rvert^2/\langle\alpha,x\rangle^2\ge r^{-2}$. Necessity: take $k_\alpha>0$, $x_0=r_0\alpha/\lvert\alpha\rvert$, and bumps of opposite sign near $\pm x_0$. Only $\sigma_{\pm\alpha}$ couples the two bumps with opposite signs, so the other roots contribute nothing to $\mathcal E(\lvert u\rvert)-\mathcal E(u)$. The paper should say this explicitly.

Side conditions:
- $\lvert u\rvert\notin C_c^\infty$, so define $\mathcal E$ on Lipschitz functions or on the closure.
- $\mathcal E(\lvert u\rvert)\le\mathcal E(u)$ is the first Beurling–Deny criterion (positivity preservation). "Markovian" also needs the unit contraction and a specified closed form. Both follow from a nonnegative kernel, but must be stated.
- In Regime I, $\mathcal E_{r^\alpha,0}$ reads as Lebesgue measure with $k=0$. Presumably the local part $\int r^\alpha\lvert\nabla u\rvert^2d\mu_k$ is meant. Rename it.
- "Regime III" symmetry breaking is genuine at the level of sharp constants, by comparing the $n=0$ and $n=1$ modes.

### Theorem 4(2): correct; routine

I checked the second expression for $C_{n,\chi}$, the nonnegativity ($\mu_\chi\le 2\gamma_k\le n+d_k-2$ for $N\ge2$; direct for $N=1$), the zero set of $C_{\rm Dunkl}$, the zero mode $\lvert x\rvert^{-2k}\operatorname{sgn}x$, and the shell reduction via $f=r^{-(d_k-2+\alpha)/2}g$, $t=\ln r$. The extremizer claims hold: for $\alpha>\alpha_{\rm crit}$ all minimizing modes are non-trivial isotypic types, so $Y$ has zero $h_k$-mean and changes sign.

Missing:
- "finite-RHS class" is undefined. Specify the function space, since non-attainment depends on it.
- At $C_{\rm Dunkl}=0$ with $d_k-2+\alpha=0$, the homogeneous completion is not a function space. Avoid phrasing that presumes it is.

### Theorem 4(3): correct; an exercise

The minimal degree carrying a parity set $E$ is $\lvert E\rvert$, realized by $\prod_{i\in E}x_i$. Hence
$$C_m(\alpha)-C_{m-1}(\alpha)=d_k+2m-3-2\alpha k_m,$$
and the thresholds follow. At each $\alpha_m$ two degrees tie, and equal $k_i$ give several minimizing sets. Say so.

## 4. Most Surprising vs. Weakest Claim

### (a) Most valuable

**The gap between positivity and symmetry: Theorem 4(1) together with Theorem 1.** Positivity preservation fails exactly past $rV'=V$. Radial reduction survives up to $rV'=\alpha_{\rm crit}V$, which is strictly larger for $N\ge2$. So symmetrization persists where pointwise and rearrangement-type arguments are unavailable. The closed formula $\alpha_{\rm crit}=(d_k-1)/\lVert M_k\rVert_{\rm op}$, attained only on linear modes, makes this clean for every reflection group.

I do **not** think it carries top-journal value: each half has a proof of a few lines. It could support a tidy specialist article whose stated advance over the 2025 paper is the optimal weight condition.

### (b) Weakest

- **Most exposed:** Theorem 2, because a published version covers $V'\le0$ with the same method. The word "Sharp" adds risk.
- **Most incremental:** Theorem 4(3), and Theorem 4(2) as a headline result.
- **Most likely to draw a correction:** the wording of Theorem 3(3).

### What I would change

1. Lead with one theorem: for $V\in C^1$, $V>0$, the symmetrization principle holds for all signed $W$ **iff** $rV'\le\alpha_{\rm crit}V$. Theorem 1 becomes its key lemma.
2. Demote Lemma 1, Theorem 2 and Theorem 4(2)–(3) to lemmas, corollaries and examples.
3. State openly that Theorems 1.1 and 1.2 of Nguyen–Nguyen–Pham are the $V'\le0$ case.
4. To raise the level, attack something separation of variables does not give: a necessary and sufficient condition for $W\ge0$; $G$-invariant non-radial weights; or the $L^p$, Rellich or Caffarelli–Kohn–Nirenberg analogues with $p\ne2$. I have not checked that any of these is open.

---
## Source: `round1_blind_novelty_gpt-6_2026-dunkl-hardy-symmetry-breaking.md` (`blind` | `GPT-6` | family `openai` | verdict `PARTIALLY KNOWN`)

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

---
## Source: `round1_blind_novelty_grok-4.5_2026-dunkl-hardy-symmetry-breaking.md` (`blind` | `grok-4.5` | family `grok` | verdict `PARTIALLY KNOWN`)

<!-- idea-pack-slug: 2026-dunkl-hardy-symmetry-breaking -->
<!-- idea-round: 1 -->
<!-- idea-pack-hash: d2d130725bee -->
<!-- reviewer-role: blind_novelty -->
<!-- reviewer-model: grok-4.5 -->

# BLIND NOVELTY & COUNTEREXAMPLE PROBE — ROUND 1 REVIEW

## 1. Blind Verdict

**PARTIALLY KNOWN**

Core technical ingredients (joint diagonalization via spherical $h$-harmonics, Bessel-pair identities for Dunkl gradients, and basic radial symmetrization under a sign condition on $V'$) are already present in the Dunkl–Hardy literature (Velicu 2019/2020, Anh–Duy–Nguyen et al., and especially the 2025 Advanced Nonlinear Studies paper of Nguyen–Nguyen–Pham on Bessel pairs). The genuinely distinctive contribution is the precise first-mode critical exponent $\alpha_{\mathrm{crit}}(R,k)$, the three-regime phase diagram separating Markovianity ($\alpha_{\mathrm{BD}}=1$) from radial symmetry from full symmetry breaking, the exact shell extremizers that bifurcate at $\alpha_{\mathrm{crit}}$, and the $\mathbb{Z}_2^N$ cascade. These appear new and of independent interest, but several quantifiers and boundary statements need tightening before they can be claimed as sharp.

## 2. Independent Prior-Art Recognition

- **Spherical $h$-harmonics, eigenvalues $\lambda_n=n(n+d_k-2)$, Dunkl Laplacian $\Delta_k$, weight $h_k$, measure $\mu_k$**: Standard (Dunkl’s original papers, Rösler, Dunkl–Xu monographs, and every subsequent paper on Dunkl analysis). The central reflection operator $S_k$ and the matrix $M_k$ are natural and appear (often implicitly) when one expands $|\nabla_k u|^2$ via the reflection terms.
- **Classical Hardy inequality for $\nabla_k$**:
  $$
  \int_{\mathbb{R}^N}|\nabla_k u|^2\,d\mu_k\ge\Bigl(\frac{d_k-2}{2}\Bigr)^2\int\frac{|u|^2}{|x|^2}\,d\mu_k
  $$
  (sharp, never attained) is Theorem 3.1 of Velicu (arXiv:1901.08866, 2019; published 2020). Improved versions via spherical $h$-harmonics, $L^p$ variants, Rellich, and Caffarelli–Kohn–Nirenberg analogues are also in that paper and in subsequent works (Anoop–Parui, Tang–Chen–Shen–Jin, etc.).
- **Bessel-pair approach for Dunkl Hardy**: Explicitly developed in Wang (ANS 2022) and, more completely, in Nguyen–Nguyen–Pham (ANS 2025, “Hardy inequalities with Bessel pair for Dunkl operator”). The latter already contains a general symmetrization principle and the equivalence of the full, radial, and pure-radial inequalities under the hypothesis $V'\le0$. The candidate Lemma 1 (joint diagonalization + jump-kernel identity) and Theorem 2 are therefore close relatives of results already in the literature; the novelty lies in the precise angular defect $\Phi_V$ controlled by $\alpha_{\mathrm{crit}}$.
- **Beurling–Deny / Markovianity for weighted Dunkl forms**: The first Beurling–Deny criterion $\mathcal{E}(|u|)\le\mathcal{E}(u)$ is classical for Dirichlet forms; its precise characterisation for the weighted Dunkl energy $\int V(|x|)|\nabla_k u|^2\,d\mu_k$ appears to be new in this form. Related criticality theory for forms satisfying Beurling–Deny appears in Schmidt (arXiv:2108.11681).
- **Symmetry breaking for Hardy-type inequalities**: Known for higher-order (Rellich) inequalities in the Euclidean setting (Ghoussoub–Moradifam and later works); the 2025 Dunkl Bessel-pair paper already notes that symmetry breaking does *not* occur for the first-order Dunkl gradient under $V'\le0$. The three-regime diagram and the explicit bifurcation of shell extremizers at $\alpha_{\mathrm{crit}}$ therefore go beyond the existing literature.
- **$\mathbb{Z}_2^N$ multiplicity cascade**: Specific to the product group; I am not aware of an exact $r$-step cascade statement of this form, though the underlying representation theory of $\mathbb{Z}_2^N$ is elementary.

In short: the basic Hardy inequality, the spherical-harmonic expansion, and the Bessel-pair formalism are known; the critical exponent $\alpha_{\mathrm{crit}}$, the Beurling–Deny threshold $\alpha_{\mathrm{BD}}=1$, the three-regime phase portrait, and the precise description of symmetry-breaking extremizers on shells appear to be new.

## 3. Theorem-by-Theorem Triviality & Counterexample Audit

**Candidate Lemma 1 (joint diagonalization + jump-kernel identity).**  
The expansion in spherical $h$-harmonics is standard and the series converge absolutely for $C_c^\infty$ test functions. The identity involving $V(|x|)$ and the first-order term $V'$ is a natural integration-by-parts / product-rule consequence of the definition of $T_j$. Potential issues:
- When $r_1=0$ or $r_2=\infty$ the boundary terms at $0$ and $\infty$ must be controlled; the statement restricts the $H_{k,0}^1$ claim to finite shells, which is prudent.
- The scalar $\mu_\chi$ is correctly the eigenvalue of $S_k$ on the isotypic component; the range $[0,2\gamma_k]$ is immediate.
- For $N=1$ the only non-trivial harmonics are degree $0$ and $1$; the formulae reduce to elementary one-dimensional calculations and remain valid.
No counter-example is apparent; the lemma looks correct and only moderately novel (the precise form with $V$ is useful but not deep).

**Candidate Theorem 1 (universal first-mode spectral theorem).**  
The claim that $M_k$ acts as $\frac{2\gamma_\ell}{N_\ell}I$ on each irreducible component is standard representation theory of Coxeter groups (the operator is $G$-equivariant and the only invariants are multiples of the identity on irreducibles). The inequality $\mu_\chi\le n\|M_k\|_{\mathrm{op}}$ for degree-$n$ harmonics follows from the fact that the linear polynomials realise the maximal ratio. The resulting $\alpha_{\mathrm{crit}}=(d_k-1)/\|M_k\|_{\mathrm{op}}$ and the strict attainment only at degree $1$ appear correct.  
Possible gaps:
- When some $\gamma_\ell=0$ the corresponding component contributes nothing; the definition with $\max\emptyset=0$ is fine.
- For reducible systems the formula is correctly the maximum over the irreducible summands.
- Edge case $k\equiv0$: $\alpha_{\mathrm{crit}}=+\infty$ is conventional and consistent.
No counter-example found; the result is clean and useful.

**Candidate Theorem 2 (Bessel-pair inequalities with angular defect).**  
This is a direct consequence of Lemma 1 once $\Phi_V$ is defined as the infimum of the angular terms. The condition $\Phi_V\equiv0$ iff $rV'\le\alpha_{\mathrm{crit}}V$ is tautological given Theorem 1. The remainder term with $\varphi\,\mathcal{R}(u/\varphi)$ is the standard Bessel-pair remainder.  
Potential weakness: the definition of $\Phi_V$ takes the infimum over *all* modes; for a fixed $V$ one might obtain a better (less negative) defect by restricting to the modes that actually appear. The statement is nevertheless correct as written. When $rV'\le\alpha_{\mathrm{crit}}V$ one recovers the unmodified Bessel-pair inequality, recovering the known results under the stronger hypothesis $V'\le0$.

**Candidate Theorem 3 (necessary & sufficient symmetrization).**  
The equivalence (1) $\Leftrightarrow$ (2) under the full class of (possibly sign-changing) $W$ is the natural counterpart of the classical Ghoussoub–Moradifam symmetrization principle, adapted to the Dunkl setting via the critical ratio $\alpha_{\mathrm{crit}}$. The claim that non-negativity of $W$ destroys necessity is plausible: one can construct $V$ that violate the differential inequality on a small set while still dominating all non-negative potentials via a large positive contribution elsewhere. The concrete counter-example on $A_2(1,3)$ is asserted but not exhibited; a referee will demand an explicit $V$. No immediate counter-example to the equivalence itself appears.

**Candidate Theorem 4 (three-regime phase diagram).**  
1. Beurling–Deny characterisation $\mathcal{E}_{V,k}(|u|)\le\mathcal{E}_{V,k}(u)$ iff $rV'\le V$ is the most elegant single statement. For pure powers it yields the universal threshold $\alpha_{\mathrm{BD}}=1$ independent of the root system and of $k$. The three regimes are then a clean organising principle.  
2. The constants $C_{n,\chi}(\alpha)$ are the exact eigenvalues of the radial ODE after the $h$-harmonic expansion; the minimum $C_{\mathrm{Dunkl}}(\alpha)$ is therefore sharp. Non-attainment on $\mathbb{R}^N\setminus\{0\}$ is classical. On finite shells the extra $\pi^2/\ln^2(r_2/r_1)$ term and the explicit sinusoidal extremizers are standard one-dimensional Sturm–Liouville facts. The bifurcation statement (radial for $\alpha<\alpha_{\mathrm{crit}}$, non-radial for $\alpha>\alpha_{\mathrm{crit}}$) follows at once from the location of the minimising mode.  
3. The $\mathbb{Z}_2^N$ cascade with thresholds $\alpha_m=(d_k+2m-3)/(2k_m)$ is a concrete illustration of the general theory and appears new.  

Possible technical issues:
- When $d_k\le1$ some constants vanish or change sign; the statements correctly isolate the cases $N=1$ and $d_k>1$.
- Attainment on shells requires the precise function space $H_{k,0}^1$; the claim is carefully formulated.
- For $\alpha=\alpha_{\mathrm{crit}}$ the minimising space may be larger than a single isotypic component; uniqueness “up to scaling” needs a short justification.

Overall the theorems are free of obvious counter-examples, but several statements (especially the concrete counter-example in Theorem 3 and the precise uniqueness claims in Theorem 4) will require additional verification or explicit constructions under a tough referee.

## 4. Most Surprising vs. Weakest Claim

**(a) Highest-value claim.**  
The three-regime phase diagram of Theorem 4 together with the exact first-mode critical exponent $\alpha_{\mathrm{crit}}(R,k)$ of Theorem 1. The clean separation  
- Markovian ($\alpha\le1$),  
- non-Markovian yet radially symmetric ($1<\alpha\le\alpha_{\mathrm{crit}}$),  
- fully symmetry-breaking ($\alpha>\alpha_{\mathrm{crit}}$)  
with explicit shell extremizers that bifurcate at $\alpha_{\mathrm{crit}}$ is a genuinely new organising principle for weighted Dunkl–Hardy inequalities. If the proofs are solid, this is top-journal material (or at least strong specialty-journal material).

**(b) Weakest / most incremental claim.**  
The bulk of Theorem 2 and the “if” direction of the symmetrization principle in Theorem 3 are essentially the Bessel-pair technology already developed for Dunkl operators in 2022–2025, only re-packaged with the sharper angular defect $\Phi_V$. The concrete non-negative-$W$ counter-example asserted in Theorem 3 is also the weakest point: it is claimed without an explicit formula, and a referee can reasonably demand a fully written example (or a general construction). If that example fails, the necessity statement loses its sharpness and the paper becomes more incremental.

---

**Summary recommendation.**  
The paper contains a solid core of new results (critical exponent, Beurling–Deny threshold, three-regime diagram, shell bifurcation, $\mathbb{Z}_2^N$ cascade) built on a known technical foundation. After cleaning the boundary cases, supplying the missing counter-example, and carefully comparing with the 2025 Bessel-pair paper, the work should be publishable; the phase-diagram insight is the part that most clearly elevates it above existing Dunkl–Hardy literature.
