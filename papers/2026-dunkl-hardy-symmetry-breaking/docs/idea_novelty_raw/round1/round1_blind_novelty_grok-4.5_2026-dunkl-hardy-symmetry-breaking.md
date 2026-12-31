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
