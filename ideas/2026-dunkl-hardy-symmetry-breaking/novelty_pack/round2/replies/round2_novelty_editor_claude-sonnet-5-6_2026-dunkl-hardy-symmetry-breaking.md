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
