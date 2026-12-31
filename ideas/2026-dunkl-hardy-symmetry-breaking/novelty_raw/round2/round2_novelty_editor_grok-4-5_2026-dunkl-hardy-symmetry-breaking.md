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
