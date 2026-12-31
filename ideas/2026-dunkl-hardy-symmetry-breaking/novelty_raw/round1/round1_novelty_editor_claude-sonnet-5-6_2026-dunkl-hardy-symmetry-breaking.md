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
