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