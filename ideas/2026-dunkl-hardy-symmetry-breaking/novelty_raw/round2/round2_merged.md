# Merged Idea Novelty Reviews — `2026-dunkl-hardy-symmetry-breaking` (Round 2)

- **Blueprint hash:** `f2e60d681153`
- **Imported at:** `2026-12-31T12:54:40+00:00`
- **Model families (3):** `claude, grok, openai`

---
## Source: `round2_novelty_editor_claude-sonnet-5-6_2026-dunkl-hardy-symmetry-breaking.md` (`editor` | `Claude Sonnet 5.6` | family `claude` | verdict `GO WITH SCOPE REVISION`)

<!-- idea-pack-slug: 2026-dunkl-hardy-symmetry-breaking -->
<!-- idea-round: 2 -->
<!-- idea-pack-hash: f2e60d681153 -->
<!-- reviewer-role: novelty_editor -->
<!-- reviewer-model: Claude Sonnet 5.6 -->

# Round 2 novelty and rigor audit

**Scope of verification.** I read the full Nguyen–Nguyen–Pham (NNP) article and the arXiv text of Velicu's Hardy paper, confirmed that arXiv:2612.43311 exists, and ran targeted web searches. I did not query MathSciNet or zbMATH, did not read the other cited papers in full, and did not run your scripts (they were not supplied). Mathematical checks below are by hand.

## 1. Overall Verdict

**`GO WITH SCOPE REVISION`**

I found no false theorem, but most of the blueprint is a short consequence of the weighted carré du champ identity and the mode decomposition. The defensible content is the sharp signed-potential threshold in the window `1 < rV'/V ≤ α_crit` (empty when `N = 1`), its necessity proof, and the `W ≥ 0` example. This is one modest paper, not two main theorems plus a "three-regime" phenomenon.

## 2. Overlap, Folklore & Hidden Prior-Art Audit

| Claim | Precedent | Class |
|---|---|---|
| Bessel pairs and symmetrization for `V' ≤ 0` | NNP (2025), Thms 1.1–1.2, on balls `B_R \ {0}` | `EXACT OVERLAP` on that range |
| Same conclusions for `rV' ≤ V` | Two lines from Prop. 1(2) plus the Dunkl-weight, Euclidean-gradient identity quoted as NNP Theorem D | `CLOSE PRECEDENT` |
| Identity (2) | Velicu's carré du champ formula integrated against `V`; `V ≡ 1` gives Velicu's `‖∇u‖ ≤ ‖∇_k u‖` | `CLOSE PRECEDENT` |
| Mode decomposition | NNP proof of Thm 1.1; Velicu, proof of Thm 5.1 | `CLOSE PRECEDENT` |
| Threshold `α_crit` with necessity | None found | `VERIFIED GAP` (within the searches above) |
| `W ≥ 0` persistence beyond `α_crit` | None found | `VERIFIED GAP` (same caveat) |
| Exact BD threshold `rV' ≤ V` | None found as a stated theorem; it is a sign test on an explicit jump kernel | Folklore-level |

**Omissions you must repair.**

- **Dao, Duy, Lam, V. P. Nguyen, "Hardy–Sobolev inequalities with Dunkl weights", *Acta Math. Vietnam.* 48 (2023), 133–149.** This is reference [50] of NNP, and NNP's Theorem D quotes its Bessel-pair identities for `∇` and `R` with weight `h_k`. It is absent from your list. I know it only through NNP's quotation.
- **Anoop, Parui, "Hardy inequality and trace Hardy inequality for Dunkl gradient", *Collect. Math.* 70 (2019), 367–398.** Also absent. I saw only the abstract and secondary descriptions `[UNVERIFIED — CHECK]`.
- **Duy–Lam–Lu (2022).** Your "`k ≡ 0`" description is too narrow. As quoted by NNP (Theorem C), it includes monomial weights, which are `Z_2^N` Dunkl weights paired with the Euclidean gradient.

**Misstatement about NNP.** Their Theorem 1.2 assumes smooth `V` and `W`, so there is no `V ∈ C^1` versus `V''` gap in it. The `V''` issue is real only for Theorem 1.1, which assumes `C^1` but differentiates `V'`. Do not advertise "repairing two gaps" (see §3 for the second).

## 3. Triviality & Collapse Test (Theorem-by-Theorem)

**Proposition 1: `TRIVIAL`.** Weighted integration of Velicu's formula plus `G`-invariance. Keep it as a lemma.

**Proposition 2: `TRIVIAL`.** `M_k` is exactly `S_k` restricted to linear functions. Schur plus trace gives its norm, the tensor bound `μ_χ ≤ n‖M_k‖` gives `λ_n/μ_χ ≥ (n+d_k−2)/‖M_k‖`, and the theorem follows. It is neat, but it is not a headline.

**Theorem 1(1), (C) ⇔ (B): `TRIVIAL`, one line, for every `V`.** For fixed `ξ`, put `v_ξ(x) = u(|x|ξ)`. It is radial and in `C_c^∞(Ω)`. Apply (C) to `v_ξ` and integrate in `ξ` against `h_k dσ`. This yields (B). No spherical harmonics, no spherical `L^2` average, and no gap to repair. (B) ⇒ (C) is immediate.

**Theorem 1(1), sufficiency: `TRIVIAL`.** Each mode satisfies `q_{n,χ} = λ_n V/r² − μ_χ V'/r ≥ 0` under (i).

**Theorem 1(1), necessity: `INCREMENTAL`.** This is a localization principle for 1D forms: if `q < 0` somewhere, some signed `W` makes `L_p − W` nonnegative and concentrated enough to detect it. Your `e^{-ng}` construction is correct. It is the real analytic content of part 1.

**Theorem 1(2): `INCREMENTAL`.** A small-`L^1`-negative-part perturbation, closed by concavity in the variable `s = ∫dr/p`. Correct and pleasant, but it is an existence example, not a threshold.

**Theorem 2(1)–(2): `TRIVIAL`.** The jump kernel is `|α|²V/⟨α,x⟩² − V'/|x|`, whose infimum over each sphere is `(V − rV')/r²`, attained on the root direction. Markovianity iff this is nonnegative is the Beurling–Deny criterion. The odd two-bump test is clean.

**Theorem 2(3): `TRIVIAL`, and oversold.** Positivity preservation is a condition on the jump kernel; symmetrization is a condition on the modes `n ≥ 1`. That their thresholds differ is a comparison of two formulas. For `N = 1` they coincide. "Pointwise/rearrangement tools fail but symmetrization persists" should be a remark.

**Corollary 1: `TRIVIAL`.** Replace each `q_{n,χ}` by its infimum `Φ_V`, then apply 1D Picone.

**Corollary 2: `INCREMENTAL`.** Log substitution and a sine series. The explicit non-radial extremizers on shells are the most readable output.

**Example 1: `TRIVIAL`.** Minimization of a discrete convex sequence.

**The collapse that matters most.** For `rV' ≤ V`, identity (2) gives `E_{V,k}(u) ≥ ∫V|∇u|² dμ_k ≥ ∫V|Ru|² dμ_k`, and the known Euclidean-gradient Bessel-pair identity finishes. So NNP already extends from `V' ≤ 0` to `rV' ≤ V` with no new idea. Your new range is only `V < rV' ≤ α_crit V`. State this yourself before a referee does.

## 4. Fatal Flaw, Counterexample & Hypothesis-Gap Hunt

### What survived

- **Proposition 2.** The bound, strictness for `n ≥ 2`, and every entry of the Coxeter table check out, including both `A_{N−1}` normalizations.
- **Theorem 2 necessity.** For `β ≠ α`, either `σ_β` fixes `x_0` or the reflected supports are disjoint. The sign and the constant `2k(α)` are right.
- **Theorem 1 necessity.** The cutoff energy is exponentially small and the angular defect is of order `n^{-1/2}`.
- **Theorem 1(2).** The weak maximum principle and the concave Harnack bound are uniform in `W`, `θ` and `ε`.
- **Corollary 2 and Example 1.** Both forms of `C_{n,χ}`, the `N = 1` zero modes and the thresholds `α_m` are correct.

### Gaps to close

1. **Normal contractions on `H^1_{k,0}`.** Show `Lip_c ⊂ H^1_{k,0}` (mollification, with the difference quotients bounded), then use lower semicontinuity to get `T∘u` into the domain. Uniform bounds on `V` alone do not do this.
2. **Corollary 2(1) is not proved.** Your architecture proves the shell case. It gives no argument for optimality or non-attainment on `R^N \ {0}`, and `H^1_{k,loc}` is never defined, which matters for `k(α) ≥ 1/2`.
3. **"Sign-changing".** This is meaningful only for real extremizers, while the setting is complex-valued.
4. **Bump in Theorem 1(2).** Specify `ζ ∈ C_c^∞`, `0 ≤ ζ ≤ 1`, `max ζ = 1`, and `[r_0 − ε, r_0 + ε]` inside the shell. Otherwise `max rV'/V = A` does not follow.
5. **Scope of Theorem 1(2).** It covers finite shells and one constructed family. Do not phrase it as a general failure of necessity for nonnegative potentials.

### A missing statement that you should add

Theorem 1(2) invites the question of whether the `W ≥ 0` principle can fail at all. It can, and the proof is short.

> **Claim.** On a finite shell with `k ≢ 0`, if `rV' > α_crit V` on all of `[r_1, r_2]`, there is a constant `W = E > 0` for which (C) holds and (A) fails.

*Proof.* Let `p = r^{d_k−1}V`, and let `(E, φ)` be the first Dirichlet eigenpair of `−(pφ')' = E r^{d_k−1} φ`. Then (C) holds with `W = E`. Take `Y` in a maximizing subspace of `P_1`. The form in (A), minus `E‖u‖²`, evaluated at `φY` (normalized in angle), equals `∫ q_1 φ² r^{d_k−1} dr`, which is negative since `q_1 < 0` everywhere. Density in `H^1_0` finishes. ∎

So `α_crit` cannot be crossed *everywhere* even for `W ≥ 0`, but it can be crossed locally. This frames Theorem 1(2) properly.

## 5. Honest Significance & Venue Calibration

- **Unrealistic:** *Annals of Probability* (no probabilistic result beyond a kernel sign test), *JFA* and *Calc. Var. PDE* (the reductions are too short and the problem is linear, radial and first order).
- **Reach:** *J. Geom. Anal.* Expect rejection as incremental unless the upgrade below is done.
- **Target:** *J. Math. Anal. Appl.* or *Adv. Nonlinear Stud.* Plausible for a tight paper of about 12–15 pages (my estimate).
- **Safe:** *Arch. Math.* or *Proc. AMS*, as a short note: threshold, necessity, `W ≥ 0` dichotomy, BD remark.
- **Unpublishable as framed:** any version that leads with "gap repair", "three regimes", or the Coxeter table as main results.

**Single upgrade worth a tier:** characterize all `V` for which (C) ⇒ (A) for every `W ≥ 0`. A necessary condition comes from concentrating `W` at one radius `t`: `∫ q_1 G_t² r^{d_k−1} dr ≥ 0`, where `G_t` is the Dirichlet Green function of `−(pφ')'` with pole at `t`. I have not proved that this, or any version of it, is sufficient, and I do not know whether the full characterization is tractable.

## 6. Mandatory Conditions Before Writing LaTeX

1. Add Dao–Duy–Lam–Nguyen (2023) and Anoop–Parui (2019). Read both in full and reclassify every row of §2 that they affect.
2. State that the range `rV' ≤ V` follows from identity (2) and the known Euclidean-gradient results. Claim novelty only for `V < rV' ≤ α_crit V` and for necessity.
3. Delete the claim of repairing NNP's `U(r)` step as a contribution, and replace (C) ⇒ (B) by the slicing argument. Restrict any regularity remark to NNP Theorem 1.1.
4. Merge into **one** main theorem: the signed-`W` threshold, with the `W ≥ 0` dichotomy (claim in §4 plus your Theorem 1(2)).
5. Demote Theorem 2 to a proposition with a remark. Drop "non-Markovian intermediate regime" from the abstract and title.
6. Demote Proposition 2 to a lemma. Move the Coxeter table and Example 1 to a short examples section.
7. Close gaps 1–4 of §4. Either prove Corollary 2(1) in full or cut its non-attainment clause.
8. State in the introduction that for `N = 1` the two thresholds coincide and the new window is empty.
9. Cut iterated equivalences (iii) and (iv) to one line: necessity already holds with `W ∈ C_c^∞`.
10. Change the status line from "ready for promotion" to "needs scope revision". Retitle, for example: *Sharp symmetrization thresholds for weighted Dunkl Hardy inequalities*.
11. Do not let Lean formalization delay the revision. Finite-dimensional inequalities and Coxeter formulas do not test the steps a referee will question (domains, density, non-attainment).

---
## Source: `round2_novelty_editor_gpt-6_2026-dunkl-hardy-symmetry-breaking.md` (`editor` | `GPT-6` | family `openai` | verdict `PIVOT`)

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

---
## Source: `round2_novelty_editor_grok-4-5_2026-dunkl-hardy-symmetry-breaking.md` (`editor` | `Grok 4.5` | family `grok` | verdict `GO WITH SCOPE REVISION`)

<!-- idea-pack-slug: 2026-dunkl-hardy-symmetry-breaking -->
<!-- idea-round: 2 -->
<!-- idea-pack-hash: f2e60d681153 -->
<!-- reviewer-role: novelty_editor -->
<!-- reviewer-model: Grok 4.5 -->

# RUTHLESS STEP-0 IDEA NOVELTY & RIGOR AUDIT — ROUND 2

## 1. Overall Verdict

**GO WITH SCOPE REVISION**

The core novelty—exact necessary-and-sufficient threshold \(\alpha_{\mathrm{crit}}(R,k)\) for signed-potential symmetrization of the weighted Dunkl energy, plus the strict gap to the universal Beurling–Deny threshold \(\alpha_{\mathrm{BD}}=1\)—is real and cleanly scoped relative to Nguyen–Nguyen–Pham 2025 (which stops at the sufficient condition \(V'\le0\)). The analytic necessity argument for signed \(W\) and the Harnack-based persistence for \(W\ge0\) on shells are non-trivial. However, the paper remains an incremental sharpening of a 2025 result in a specialized corner of Dunkl analysis; the spectral computation of \(\alpha_{\mathrm{crit}}\) is essentially representation-theoretic bookkeeping, and the three-regime story, while clean, does not yet reach the depth or breadth expected by top-tier venues. Cut the more routine corollaries, tighten the \(W\ge0\) statement, and the manuscript is publishable in a solid mid-tier journal.

## 2. Overlap, Folklore & Hidden Prior-Art Audit

- **Nguyen–Nguyen–Pham, Adv. Nonlinear Stud. 25 (2025), 1127–1141 (DOI 10.1515/ans-2023-0198)**: Theorem 1.2 is precisely the symmetrization principle under the sufficient condition \(V'\le0\). The Bessel-pair identity under the same hypothesis is their Theorem 1.1. **CLOSE PRECEDENT** (the \(V'\le0\) case of the present Main Theorem 1 / Corollary 1 is already published; the authors correctly flag the regularity gaps they repair).

- **Velicu, J. Funct. Anal. 279 (2020) and Commun. Contemp. Math. 23 (2021)**: Explicit Dunkl carré-du-champ formula and the unweighted positivity contraction \(\Gamma_k(|u|)\le\Gamma_k(u)\). **CLOSE PRECEDENT** for the unweighted special case of Main Theorem 2; the weighted extension and the sharp threshold \(rV'\le V\) appear new.

- **Duy–Lam–Lu, J. Geom. Anal. 32 (2022)**: Euclidean (\(k\equiv0\)) weighted Hardy symmetrization holds for every radial \(V\ge0\) with no restriction on \(V'\). **VERIFIED GAP** (the Dunkl jump terms destroy this universality; the present work quantifies exactly how much).

- **Do–Lam–Lu, J. Geom. Anal. 34 (2024) and Dao–Do–Duy arXiv:2612.43311**: Symmetrization / symmetry-breaking for Euclidean second-order Hardy–Rellich. **VERIFIED GAP** (no Dunkl operators, no first-order reflection jumps).

- **Wang, Adv. Nonlinear Stud. 22 (2022); Tang–Chen–Shen–Jin and Lyu–Jin–Shen–Tang (2022–23)**: \(L^p\) or second-order Dunkl Hardy–Rellich identities restricted to \(G\)-invariant functions or using only the crude \(2\gamma_k\) bound. **CLOSE PRECEDENT** for the radial restriction, but no optimal angular threshold or positivity gap.

- **Gesztesy–Pang, Bull. London Math. Soc. 57 (2025)**: Optimal power-weighted Birman–Hardy–Rellich on Euclidean intervals/annuli. **VERIFIED GAP**.

- Classical Dunkl theory (Dunkl, Rösler, Dai–Xu): spherical \(h\)-harmonics, joint diagonalization of \(\Delta_{k,0}\) and the central element \(S_k\). **FOLKLORE** (the matrix \(M_k\) and the bound \(\mu_\chi\le n\|M_k\|_{\mathrm{op}}\) are standard representation theory; the explicit first-mode attainment of \(\alpha_{\mathrm{crit}}\) is a short calculation).

No earlier source was located that characterises the precise critical slope \(\alpha_{\mathrm{crit}}(R,k)\) for Dunkl symmetrization of signed potentials, nor that isolates the strict inequality \(\alpha_{\mathrm{BD}}=1<\alpha_{\mathrm{crit}}\) for \(N\ge2\). The three-regime dichotomy therefore appears to be a genuine gap.

## 3. Triviality & Collapse Test (Theorem-by-Theorem)

- **Proposition 1 (energy identities)**: **SOLID**. The five-line carré-du-champ argument is clean and repairs the non-smooth average and implicit \(V''\) issues in NNP. Not folklore; the integrated jump-kernel form with the precise coefficient of \(V'\) is useful.

- **Proposition 2 (\(\alpha_{\mathrm{crit}}\))**: **INCREMENTAL**. Real Schur + tensor-power bound on reflections is standard; the unique attainment at degree 1 and the explicit Coxeter table are short calculations once the representation theory is written down. Useful but not deep.

- **Main Theorem 1 (signed-W equivalence)**: **SOLID**. Sufficiency is mode-by-mode from Prop. 1; necessity via concentrating test functions with exponentially small cutoff error is the right argument and is non-trivial. The analytic \(W\ge0\) persistence on shells via concave Harnack is the most original technical step.

- **Main Theorem 2 (Beurling–Deny threshold)**: **SOLID**. The necessity construction that isolates a single root and kills all other contributions is clever and short; the Markov property on finite shells follows at once.

- **Corollary 1 (Bessel pair with angular defect)**: **INCREMENTAL**. Once Prop. 1 is available it is immediate; the extension beyond \(V'\le0\) is the only new content.

- **Corollary 2 (power weights, shell extremizers)**: **INCREMENTAL**. Standard 1-D Fourier / log-substitution once the spectral threshold is known; the mode-crossing description is clean but expected.

- **Example 1 (\(\mathbb{Z}_2^N\) cascade)**: **TRIVIAL**. Explicit arithmetic once the multiplicities are ordered.

Overall depth is that of a well-executed sharpening paper, not a breakthrough.

## 4. Fatal Flaw, Counterexample & Hypothesis-Gap Hunt

- The necessity argument for signed \(W\) requires a non-degenerate local minimum of the phase \(g\) and a downward minorant; the construction works for \(C^1\) weights, but the quantitative exponential-versus-\(n^{-1/2}\) competition should be written with explicit constants to rule out boundary-layer interference near \(r_1\) or \(r_2\).

- On infinite intervals (\(r_1=0\) or \(r_2=\infty\)) the concentrating sequence may lose \(L^2\)-control; the authors correctly restrict the sharp necessity failure to finite shells, but the statement of Main Theorem 1(1) is written for general \((r_1,r_2)\). Clarify the precise domains on which necessity holds.

- The \(W\ge0\) persistence relies on a uniform Harnack constant independent of \(W\) and \(\theta\). The change-of-variable argument produces a concave function, but the dependence of the Harnack constant on the local oscillation of \(V_\varepsilon\) must be tracked carefully when \(\varepsilon\to0\); a uniform lower bound on the density of the measure near \(r_0\) is needed.

- When some \(k(\alpha)=0\) the active root system is reducible; the formula for \(\|M_k\|_{\mathrm{op}}\) already accounts for this, but the isolation argument in the Beurling–Deny necessity proof must still select an active root. Edge case \(k\equiv0\) is correctly declared \(\alpha_{\mathrm{crit}}=+\infty\).

- Complex-valued functions are handled, but the absolute-value contraction is stated only for real \(u\). The passage from real to complex via real/imaginary parts is routine, yet should be explicit.

- No counter-example found that kills the main claims under the stated hypotheses. The most delicate point remains the uniformity of the Harnack constant in the \(W\ge0\) argument.

## 5. Honest Significance & Venue Calibration

**Target**: *Adv. Nonlinear Stud.*, *J. Math. Anal. Appl.*, *Commun. Contemp. Math.*, *Arch. Math.*  
**Reach**: *J. Geom. Anal.* (possible if the \(W\ge0\) analysis and the three-regime discussion are polished and the exposition is tightened).  
**Safe**: *Proc. Amer. Math. Soc.*, *Math. Nachr.*  
**Unpublishable as-is at**: *J. Funct. Anal.*, *Calc. Var. PDE*, *Ann. Probab.*, *Duke*, *Inventiones* — the result is too specialised and the novelty too incremental for those venues.

A single upgrade that would raise the paper one full tier is a quantitative stability statement: how much the best constant deteriorates once \(rV'/V\) exceeds \(\alpha_{\mathrm{crit}}\) by a fixed amount, or an explicit description of the first non-radial eigenfunction that becomes negative. Without that, the work remains a solid mid-tier contribution.

## 6. Mandatory Conditions Before Writing LaTeX

1. Explicitly restrict the necessity claim of Main Theorem 1(1) to the cases where the concentrating sequence remains admissible (finite shells or weights with sufficient decay at 0/∞); state the precise domain hypotheses.

2. Write the quantitative exponential-versus-polynomial competition in the necessity proof with explicit constants; verify that the cutoff error is dominated uniformly for all \(C^1\) weights satisfying the local slope condition.

3. Supply a self-contained, fully rigorous proof of the uniform Harnack bound for the concave functions arising in the \(W\ge0\) argument, including the dependence on the local \(C^1\)-norm of \(V_\varepsilon\).

4. Delete or drastically shorten Corollary 1 and Example 1; they are routine once the main theorems are proved and dilute the novelty signal.

5. Move all explicit Coxeter-table computations to an appendix; the main text needs only the abstract formula \(\alpha_{\mathrm{crit}}=(d_k-1)/\|M_k\|_{\mathrm{op}}\) and the unique attainment at degree 1.

6. Add a short subsection comparing the Dunkl threshold with the Euclidean \(k\equiv0\) case (where \(\alpha_{\mathrm{crit}}=+\infty\)) and with the pure radial case, so that the three-regime picture is visible at a glance.

7. Verify that the closed-form domain \(H_{k,0}^1\) coincides with the form domain of the weighted Dunkl energy for the full range of multiplicities \(k(\alpha)\ge0\) (including \(k(\alpha)>1/2\)); cite or reproduce the necessary density result.

8. Re-run the symbolic/numeric checks after any change to the statements and archive the notebooks with the paper.

---
## Source: `round2_blind_novelty_claude-sonnet-5-6_2026-dunkl-hardy-symmetry-breaking.md` (`blind` | `Claude Sonnet 5.6` | family `claude` | verdict `PARTIALLY KNOWN`)

<!-- idea-pack-slug: 2026-dunkl-hardy-symmetry-breaking -->
<!-- idea-round: 2 -->
<!-- idea-pack-hash: f2e60d681153 -->
<!-- reviewer-role: blind_novelty -->
<!-- reviewer-model: Claude Sonnet 5.6 -->

## 1. Blind Verdict

**PARTIALLY KNOWN**

I found no counterexample to any main formula or threshold, but the mode-by-mode energy identity, the Bessel-pair corollary and the case V′ ≤ 0 are known or routine. The candidate new content is the sharp condition rV′ ≤ α_crit·V for signed-W symmetrization, the failure of necessity for W ≥ 0, and the separate positivity threshold rV′ ≤ V; each has a short proof once the identity is written down.

**Disclosures.**
- The pack is not fully blind: Corollary 1 names “Nguyen–Nguyen–Pham 2025, Thm 1.1”. Remove this before further blind rounds.
- I searched the web to check prior art, including that paper. My recognition of it was therefore prompted by the pack.
- The search was short. “I found nothing” below is not proof of novelty.
- The audit is by hand, with no numerical checks.

## 2. Independent Prior-Art Recognition

**Sources checked online**
- D. T. Nguyen, P. V. Nguyen, H. T. T. Pham, *Hardy inequalities with Bessel pair for Dunkl operator*, Adv. Nonlinear Stud. 25 (2025), 1127–1141, doi:10.1515/ans-2023-0198. **This is the closest work.**
  - Theorem 1.1 gives the Bessel-pair inequality with radial remainder on balls when V′ ≤ 0, and an identity with spherical terms when V′ = 0 or u is G-invariant.
  - Theorem 1.2 gives (A) ⇔ (B) ⇔ (C) for signed smooth W when V′ ≤ 0.
  - It already uses the h-harmonic reduction and symmetrization by spherical L² averages.
- J. Wang, *Lᵖ Hardy’s identities and inequalities for Dunkl operators*, Adv. Nonlinear Stud. 22 (2022), 416–435, doi:10.1515/ans-2022-0020. Bessel-pair identities, including for G-invariant functions.
- A. Velicu, *Hardy-type inequalities for Dunkl operators with applications to many-particle Hardy inequalities*, arXiv:1901.08866 (Commun. Contemp. Math.). Unweighted Dunkl Hardy inequality and h-harmonic methods.

**Background**
- N. Ghoussoub, A. Moradifam, *Bessel pairs and optimal Hardy and Hardy–Rellich inequalities*, Math. Ann. 349 (2011). Bessel pairs.
- N. T. Duy, N. Lam, G. Lu, J. Geom. Anal. 32 (2022). As quoted in the Nguyen–Nguyen–Pham paper, it gives the k = 0 symmetrization principle for radial V with no monotonicity condition. This matches α_crit(R,0) = +∞.
- C. Dunkl, Y. Xu, *Orthogonal Polynomials of Several Variables*; F. Dai, Y. Xu, *Analysis on h-Harmonics and Dunkl Transforms*. h-harmonics and the splitting of Δ_k.
- M. Fukushima, Y. Oshima, M. Takeda, *Dirichlet Forms and Symmetric Markov Processes*. Beurling–Deny theory, where a negative jump kernel obstructs contraction.
- M. Rösler, M. Voit, work on Markov processes related to Dunkl operators (1998) [UNVERIFIED — CHECK]. Relevant to positivity at V ≡ 1.
- Allegretto–Piepenbrink theory. Positive supersolutions for nonnegative Sturm–Liouville forms.

**Status by statement**

| Statement | Assessment |
|---|---|
| Proposition 1 | V = 1 identity is standard. The radial-weight version is a direct integration by parts. |
| Proposition 2 | Elementary representation theory (Schur lemma and a tensor-power bound). |
| Theorem 1(1) | Sufficiency beyond V′ ≤ 0 is a refinement of Nguyen–Nguyen–Pham. I found no prior statement of the sharp equivalence. |
| Theorem 1(2) | I found no prior statement. |
| Theorem 2 | Standard Beurling–Deny mechanism. I found no prior statement of the threshold rV′ ≤ V. |
| Corollary 1 | Routine extension of the 2025 theorem. |
| Corollary 2 | Standard Emden–Fowler and h-harmonic computation. The explicit formulas may be new. |
| Example 1 | Elementary discrete convexity. |

## 3. Theorem-by-Theorem Triviality & Counterexample Audit

### Proposition 1

- **Correctness.** I checked (1) against (2) on odd functions for N = 1, and the signs and factors agree.
- **Side conditions.** For V ∈ AC_loc, local integrability of the V′ term follows from polar coordinates, since Ω avoids 0. State this. In (3), say that ∇u is a weak gradient on the complement of the hyperplanes.
- **Triviality.** The identity is a lemma, not a theorem to headline.

### Proposition 2

- **Formulas.** The bound μ_χ ≤ n‖M_k‖ follows from 1 − ∏εᵢ ≤ Σ(1 − εᵢ) for εᵢ = ±1, applied to the commuting reflections on tensor factors. The listed values for A, B, D, I₂(m) and Z₂ᴺ check out, including D₃ = A₃.
- **Wording error.** The spaces W_ℓ need not be G-submodules. Take G = B₂ with short multiplicity 0 and long multiplicity k > 0. Then R_act is A₁ × A₁, with W₁ = span(e₁+e₂) and W₂ = span(e₁−e₂), and the inactive reflection σ_{e₁} swaps them. M_k = 2k·I and all numerical claims remain true. Replace “submodules W_ℓ” with “the top eigenspace of M_k, which is the sum of the maximizing W_ℓ”.
- **Hypotheses.** The inequality d_k > 1 (from N ≥ 2, or from k ≢ 0) is what makes λ₁ positive. It is used correctly.

### Theorem 1(1): true

- (B) ⇔ (C) holds for **every** V, by applying the radial inequality along each ray. (A) ⇒ (C) is trivial. The only content is (C) ⇒ (A). State this, or a referee will.
- (i) ⇒ (ii): under (i), every mode potential λ_nV/r² − μ_χV′/r is nonnegative.
- (iv) ⇒ (i) has a short proof. Put ρ = r^{d_k−1}, p = ρV, q = λ₁V/r² − μV′/r with μ = ‖M_k‖. If (i) fails, then q < −ε on an interval I. Take 0 ≤ ψ ∈ C_c^∞(I) with max ψ = 1, φ = e^{Tψ} and W = −(pφ′)′/(ρφ).
  - The radial form minus W equals ∫pφ²|(u/φ)′|² ≥ 0.
  - Take v = θ(ψ)φ, where θ is a smooth cutoff, 0 below 1/4 and 1 above 1/2. In the first mode, the cutoff costs O(e^{T}) while the negative term is at least c·e^{3T/2}. So (A) fails for large T.
  - W is only continuous, because V ∈ C¹. Mollify it and subtract a small fixed bump to get a C_c^∞ minorant of W. This keeps (C) and the strict negativity.
- **Edge cases.** The argument needs no criticality assumption and covers r₁ = 0, r₂ = ∞ and N = 1.

### Theorem 1(2): true, and stronger than stated

**Finite shells are not needed.** The argument below works for any (r₁, r₂).

1. Fix J = [a,b] inside (r₁,r₂). Let V = 1 + δ·η((r − c)/(Mδ)), with η a smooth increasing step from 0 to 1, and let I ⊂ J be the transition interval. A small fixed M violates (i), and 1 ≤ V ≤ 2 for δ ≤ 1.
2. If (C) holds with W ≥ 0, then W ∈ L¹_loc and there is a positive radial solution of (pφ′)′ + ρWφ = 0.
3. In the variable ds = dr/p, φ is positive and concave. Hence max_J φ / min_J φ is bounded, uniformly in W and δ.
4. Write a mode coefficient as φg. For n ≥ 1, q_{n,χ} ≥ (d_k−1)/r² outside I, and its negative part is at most 2γ_k V′/r, with ∫_I V′ dr = δ.
5. The inequality sup_J |g|² ≤ C(∫_J |g′|² + ∫_{J∖I} |g|²) then absorbs the negative part for small δ.

So the statement follows from a soft perturbation argument. The real open question is the sharp condition on V for the class W ≥ 0. The theorem does not answer it, and “can persist” is all it shows.

### Theorem 2: true

- **(1) Sufficiency.** The jump coefficient is nonnegative, because min over x of |α|²r²/⟨α,x⟩² is 1.
- **(1) Necessity.** The minimum is attained at x = ±r α/|α|. Take an active α (k(α) > 0) and u = f − f∘σ_α, with f a small bump near a bad point there. No other reflection couples the two supports in a way that changes under u → |u|. Those fixing the point are handled by taking f radial about it. So E(|u|) > E(u). Write this out, since the cross-terms from other roots are where a referee will look.
- **(2)** Check that T∘u ∈ H¹_{k,0}. Mollify Lipschitz functions with a radial (hence G-equivariant) kernel, then use lower semicontinuity of the closed form.
- **(3) Misnomer.** E ≥ E^loc is **not pointwise**. For N = 1, pick u′(x₀) = −k(u(x₀) − u(−x₀))/x₀ ≠ 0. Then Tu(x₀) = 0 < |u′(x₀)|. Say “integrated dominance”.
- **(3)** For N = 1, Regime II is empty. The three-regime claim needs N ≥ 2.

### Corollary 1: true, routine

The proof is Parseval in modes, the pointwise bound by Φ_V, then one-dimensional Picone. Compared with the 2025 theorem, the gain is that V′ ≤ 0 is replaced by rV′ ≤ α_crit·V (and Φ_V handles the rest), on annuli as well as balls. Say exactly that.

### Corollary 2: true as far as checked

- The two expressions for C_{n,χ} agree. Nonnegativity follows from μ_χ ≤ 2γ_k ≤ n + d_k − 2 for n ≥ 1.
- The zero set, including α = 1 ± 2k for N = 1, is correct. So is the failure of u₀ to be admissible.
- **Missing definition.** H¹_{k,loc} is not defined. The non-attainment proof also needs the logarithmic cutoff step that extends the identity to finite-energy functions.
- **Wording.** “Sign-changing” should be restricted to real-valued extremizers.
- The case d_k = 1 is correctly excluded from the uniqueness claim.

### Example 1: true

The increment is f(m) − f(m−1) = 2m + d_k − 3 − 2αk_m, which gives α_m. The phrase on ties is imprecise. If k_m = k_{m+1}, the thresholds α_m and α_{m+1} remain distinct. The extra degeneracy is among the choices of S of size m, for α in (α_m, α_{m+1}).

## 4. Most Surprising vs. Weakest Claim

**(a) Most valuable.** Theorem 1(1) and 1(2) taken together: the threshold α_crit is sharp for signed potentials but not for nonnegative ones. Theorem 2 sharpens the picture with a second, different threshold at 1. This is a coherent and attractive paper. I do not see top-general-journal value, because the proofs are short and the setting is specialized. My judgment is that a solid analysis journal is a realistic target. A characterization of the admissible V for W ≥ 0 would raise the level substantially.

**(b) Weakest.** Corollary 1 is the most incremental, and Example 1 is close behind. Present both as applications. The items most open to referee attack are:
- the “submodules W_ℓ” wording in Proposition 2;
- “pointwise dominance” in Theorem 2(3);
- any claim of novelty for the h-harmonic reduction or for symmetrization itself;
- the unnecessary finite-shell restriction and purely existential form of Theorem 1(2).

---
## Source: `round2_blind_novelty_grok-4.5_2026-dunkl-hardy-symmetry-breaking.md` (`blind` | `Grok 4.5 (xAI)` | family `grok` | verdict `PARTIALLY KNOWN`)

<!-- idea-pack-slug: 2026-dunkl-hardy-symmetry-breaking -->
<!-- idea-round: 2 -->
<!-- idea-pack-hash: f2e60d681153 -->
<!-- reviewer-role: blind_novelty -->
<!-- reviewer-model: Grok 4.5 (xAI) -->

## 1. Blind Verdict

**PARTIALLY KNOWN**

The core energy identities (joint diagonalization of Dunkl gradient via spherical h-harmonics + integrated jump terms) and the resulting power-weighted Hardy constants via Bessel pairs are standard or near-standard consequences of the Dunkl–Cherednik theory and classical one-dimensional reduction; the explicit first-mode threshold \(\alpha_{\mathrm{crit}}\) and the clean three-regime separation (Markov / radial-symmetrization / symmetry-breaking) for the weight \(V(r)=r^\alpha\) appear to be the only genuinely new organizational contribution. The necessity claim for signed potentials is plausible but the failure-of-necessity construction for nonnegative \(W\) is the weakest link and most susceptible to a short counter-example or a literature reduction.

## 2. Independent Prior-Art Recognition

- Dunkl operators \(T_j\), weight \(h_k\), measure \(d\mu_k\), Laplacian \(\Delta_k\), and spherical h-harmonics \(\mathcal{P}_n\) with eigenvalues \(\lambda_n=n(n+d_k-2)\) are classical (Dunkl 1989–1991, Dunkl–Xu monograph, Rösler, etc.). The central element \(S_k\) and its eigenvalues \(\mu_\chi\) on isotypic components are standard representation-theoretic facts for the Dunkl–Cherednik algebra.
- The quadratic-form identity that expresses \(\int V|\nabla_k u|^2\,d\mu_k\) as a sum of radial kinetic terms plus angular/jump corrections is the natural polar-coordinate expansion already used in many Dunkl-Hardy papers (e.g., works of Anker–Orsted, Rösler–Voit, and more recent Dunkl-Hardy literature of the last decade). The precise integrated jump-kernel form (Prop. 1(2)) is a routine polarization of the known difference operators.
- Power-weighted Dunkl–Hardy inequalities
  \[
  \int_{\mathbb{R}^N\setminus\{0\}}|x|^\alpha|\nabla_k u|^2\,d\mu_k\ge C\int |x|^{\alpha-2}|u|^2\,d\mu_k
  \]
  with the constant expressed via the lowest eigenvalue of the spherical Dunkl–Laplace–Beltrami operator are folklore reductions to one-dimensional Bessel equations; the explicit formula \(C_{n,\chi}(\alpha)\) is essentially the same as the classical Hardy constant after the substitution that absorbs \(\mu_\chi\). The non-attainment statement on the whole space is the usual consequence of the logarithmic divergence at 0 and \(\infty\).
- Beurling–Deny criteria for Dirichlet forms generated by Dunkl operators (or more generally by reflection-invariant Dirichlet forms) have been studied; the threshold \(rV'\le V\) for positivity preservation is the natural radial counterpart of the classical condition for weighted Euclidean forms and is unlikely to be new in spirit.
- The matrix \(M_k\) and its operator norm on the irreducible components of the reflection representation are elementary linear-algebra facts about the Dunkl Laplacian; the resulting first-mode critical value \(\alpha_{\mathrm{crit}}=(d_k-1)/\|M_k\|_{\mathrm{op}}\) is a clean but essentially computational observation once the joint diagonalization is written down.
- The three-regime picture (Markovian / still radially symmetrizable / symmetry broken) for power weights is the only structural claim that does not immediately reduce to a one-line consequence of the classical theory; even here the numerical values for the classical series \(A_n,B_n,D_n,I_2(m)\) are straightforward specializations.

No single statement appears to be a verbatim reprint of a famous theorem, but the bulk of the analytic machinery is a systematic re-packaging of known Dunkl polar-coordinate calculus.

## 3. Theorem-by-Theorem Triviality & Counterexample Audit

**Proposition 1 (energy identities).**  
Joint diagonalization is the standard expansion of a \(G\)-invariant quadratic form in the orthogonal basis of spherical h-harmonics; absolute convergence for \(C_c^\infty\) is immediate from finite-dimensionality of each \(\mathcal{P}_n\). The jump-kernel identity follows by writing each Dunkl derivative \(T_j\) as ordinary derivative plus difference terms and integrating by parts (or by polarization of the known formula for \(\|\nabla_k u\|_{L^2(\mu_k)}^2\)). Extension to \(\mathrm{Lip}_c\) and to the form domain \(H_{k,0}^1\) on a finite shell is routine density + Fatou; the only mild point is the claim that the ordinary gradient \(\nabla u\) remains well-defined \(\mu_k\)-a.e. even for \(k(\alpha)>1/2\), which is true because the reflection hyperplanes have measure zero and the form controls the jumps. No counter-example; the identities are correct but not deep.

**Proposition 2 (\(\alpha_{\mathrm{crit}}\)).**  
The spectral claim \(\mu_\chi\le n\|M_k\|_{\mathrm{op}}\) for degree-\(n\) harmonics is a representation-theoretic bound that follows from the fact that the linear action of the reflections generates the degree-1 module and higher harmonics are obtained by multiplication. The explicit operator-norm computation on each irreducible component \(W_\ell\) is elementary linear algebra. The uniqueness of the minimizer at degree 1 is correct for \(N\ge2\). The listed values for classical Coxeter systems are accurate specializations. The only possible gap is the claim that \(\alpha_{\mathrm{crit}}=1\) if and only if \(N=1\); this holds under the standing assumption that \(k\not\equiv0\). No counter-example found; the proposition is a clean computation once the setup is fixed.

**Main Theorem 1 (symmetrization principle).**  
The implication “\(rV'\le\alpha_{\mathrm{crit}}V\) \(\Rightarrow\) radial symmetrization for every signed \(W\)” is a direct consequence of the joint diagonalization: the angular contribution is nonnegative precisely when the coefficient of each \(|u_{n,\chi,j}|^2\) stays nonnegative, i.e., when \(\lambda_n V/r^2-\mu_\chi V'/r\ge0\) for all modes, which is controlled by the worst (first) mode. The converse (necessity of the differential inequality for signed \(W\)) is also standard once one can choose test functions concentrated on a single maximizing mode.  

The failure-of-necessity statement for nonnegative \(W\) is more delicate. On a finite shell one can certainly construct a weight \(V\) that violates \(rV'\le\alpha_{\mathrm{crit}}V\) on a small interval while the first-mode contribution remains non-negative after the radial Hardy constant is taken into account; whether this works for every nonnegative \(W\) (including those that are very large where \(V'\) is large) needs a careful capacity or test-function argument. A possible counter-example would be a highly oscillatory nonnegative \(W\) concentrated exactly where the angular defect is negative; the claim that no such \(W\) exists is the weakest point of the paper and requires a detailed proof that is not supplied in the stripped statements.

**Main Theorem 2 (Beurling–Deny / three regimes).**  
The characterization \(rV'\le V\) for positivity preservation \(\mathcal{E}_{V,k}(|u|)\le\mathcal{E}_{V,k}(u)\) follows at once from the jump-kernel identity: the difference terms produce a non-negative contribution if and only if the coefficient of each \(|u-u\circ\sigma_\alpha|^2\) is non-negative, which reduces to \(rV'\le V\) after a short computation. The same threshold governs the Markov property of the closed form on a finite shell. The three-regime separation for pure powers is then an immediate corollary of the two distinct thresholds \(\alpha_{\mathrm{BD}}=1<\alpha_{\mathrm{crit}}(R,k)\) (valid for \(N\ge2\)). The statement is correct and cleanly organized; its novelty lies only in the explicit comparison of the two thresholds.

**Corollary 1 (Bessel-pair with angular defect).**  
This is the standard one-dimensional Bessel-pair inequality applied mode-by-mode, with the angular defect \(\Phi_V\) collecting the worst lower-order term. When \(\Phi_V\equiv0\) one recovers the classical unmodified Bessel-pair form. The claim that this extends a 2025 result of Nguyen–Nguyen–Pham is plausible but cannot be verified without the reference; the underlying ODE technique is classical.

**Corollary 2 (exact constants and shell extremizers).**  
The whole-space constant \(C_{\mathrm{Dunkl}}(\alpha)\) is the minimum over the quadratic polynomials \(C_{n,\chi}(\alpha)\); optimality follows by testing with the corresponding spherical harmonics times a radial cut-off that approximates the formal ground state. Non-attainment is the usual logarithmic divergence. On a finite shell the extra \(\pi^2/\ln^2(r_2/r_1)\) term is the classical one-dimensional Poincaré constant on an interval in logarithmic coordinates; the characterization of equality cases (radial when \(\alpha<\alpha_{\mathrm{crit}}\), mixed at equality, purely non-radial when \(\alpha>\alpha_{\mathrm{crit}}\)) is a direct consequence of which modes achieve the minimum. All statements appear correct.

**Example 1 (\(\mathbb{Z}_2^N\) cascade).**  
The successive crossing thresholds \(\alpha_m=(d_k+2m-3)/(2k_m)\) are elementary computations with the explicit eigenvalues \(\mu_S=2\sum_{j\in S}k_j\). The cascade is a concrete illustration of the general mode-crossing phenomenon and contains no additional analytic difficulty.

**Missing side conditions / edge cases.**  
- When some \(k(\alpha)=0\) the root system is effectively reduced; the statements correctly set \(\alpha_{\mathrm{crit}}=+\infty\) for \(k\equiv0\).  
- For \(N=1\) the spherical harmonics terminate after degree 1 and \(\alpha_{\mathrm{crit}}=1\), so the intermediate regime II collapses; the statements are careful about this.  
- At the singular value \(\alpha=2-d_k\) the constant vanishes and the formal extremizer is the constant function (or the odd function in \(N=1\)); the \(L^2\) membership fails by logarithmic divergence, as claimed.  
- The form domain \(H_{k,0}^1\) on a finite shell is well-defined for any \(k\ge0\); no additional restrictions appear necessary.

## 4. Most Surprising vs. Weakest Claim

**(a) Most surprising / highest-value claim (if true and new).**  
The clean three-regime separation for power weights (Main Theorem 2 + Corollary 2): the Markov threshold \(\alpha=1\) is strictly smaller than the radial-symmetrization threshold \(\alpha_{\mathrm{crit}}(R,k)>1\) (for \(N\ge2\)), and the equality cases on finite shells change from radial to genuinely non-radial precisely at \(\alpha_{\mathrm{crit}}\). This gives a sharp, representation-theoretic explanation of when Dunkl-Hardy inequalities “break symmetry” and is the only statement that feels like a genuine structural contribution rather than a systematic re-working of known polar-coordinate calculus.

**(b) Weakest / most vulnerable claim.**  
The failure-of-necessity statement in Main Theorem 1(2): the existence of a single smooth weight \(V\) that violates \(rV'\le\alpha_{\mathrm{crit}}V\) yet still satisfies “\((C)\Rightarrow(A)\) for every nonnegative measurable \(W\)”. A referee can reasonably demand either an explicit counter-example (a nonnegative \(W\) that breaks the implication) or a short capacity argument showing why no such \(W\) exists. Until that argument is supplied, the claim remains the softest part of the paper and the most likely to be weakened or removed.
