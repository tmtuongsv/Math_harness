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
