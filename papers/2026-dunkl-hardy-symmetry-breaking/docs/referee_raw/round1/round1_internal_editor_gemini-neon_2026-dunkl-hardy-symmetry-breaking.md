<!-- referee-round: 1 -->
<!-- referee-pack-hash: 5662a22c46b0f0c0 -->
<!-- referee-model: gemini-neon -->

# Internal Editor Report (Novelty, Rename/Folklore & Positioning) — Round 1 (`gemini-neon`)

# Overall Verdict

**Major Revision** (with a **Reject / Desk-Reject** calibration for top-tier general analysis journals such as *J. Funct. Anal.*, *Calc. Var. PDE*, or *Math. Ann.* in its current framing; **Major Revision** at strong specialist venues such as *J. Geom. Anal.*, *Adv. Nonlinear Stud.*, *Commun. Contemp. Math.*, or *Collect. Math.*).

The manuscript is **not** scooped verbatim in the Dunkl Hardy literature, and it contains three genuinely non-trivial, clean results: (i) the universal degree-$n$ spectral bound $\mu_\chi \le n\|M_k\|$ yielding the exact signed-$W$ symmetrization threshold $\alpha_{\mathrm{crit}}(R,k) = (d_k-1)/\|M_k\|$ (Lemma 2.3 + Theorem 3.1), (ii) the analytic refutation of concave-only / Green's-function sufficiency for nonnegative-potential symmetrization in every dimension $N \ge 1$ (Theorem 3.3(3)(c)), and (iii) the complete sharp power-weighted Dunkl Hardy constant $C_{\mathrm{Dunkl}}(\alpha)$ with non-attainment on $\mathbb{R}^N\setminus\{0\}$ and sign-changing non-radial shell extremizers above $\alpha_{\mathrm{crit}}(R,k)$ (Corollary 3.8). However, the manuscript suffers from **blatant Lean-scope misrepresentation** in Remark 5.3, **Rename/Folklore blindness** in its title/abstract framing of Theorem 3.3(1) (which repackages classical 1D obstacle-problem / réduite / Hilbert-projection duality without potential-theoretic or Maz'ya–Verbitsky attribution), **operational emptiness** of the $W \ge 0$ criterion (6), and **scope/padding inflation** in Proposition 3.5(2) (finite shells only), Corollary 3.7 (unacknowledged non-sharpness of $\Phi_V$), and Proposition 5.1 (a 6-row root-counting table elevated to a Proposition).

---

# Top 3 Kill-Shots

1. **Direct Misrepresentation of Lean 4 Verification Scope (`sections/05_applications.tex`, Remark 5.3 / `rem:lean_scope`).**
   Remark 5.3 explicitly claims that Lean 4 checked *"the commuting-involution bound $\mu_\chi \le n\|M_k\|$"* and *"the classical Coxeter formulas in Proposition 5.1."* Inspection of `~/lean_workspace/Papers/Y2026DunklHardySymmetryBreaking/CoreLemmas.lean` and `Statements.lean` exposes this as **false**:
   - `Statements.lean` is completely empty (zero declarations).
   - `involution_prod_union_bound` proves only the 3-line scalar list inequality $1 - \prod \varepsilon_i \le \sum(1 - \varepsilon_i)$ for $\varepsilon_i \in \{\pm 1\}$ — **zero** matrices, **zero** involutions, **zero** tensor products $(\mathbb{C}^N)^{\otimes n}$, **zero** Loewner order, **zero** group characters $\chi$, and **zero** operator $M_k$.
   - `first_mode_strict_ratio` and `acrit_gt_one_of_N_ge_two` are 10-line real-number `linarith`/`div_le_div` exercises taking $\mu \le nM$ and $M \le 2\gamma_k$ as *unproved hypotheses*.
   - `coxeter_an_ambient_acrit`, `coxeter_bn_acrit`, `coxeter_dn_acrit` formalize zero root systems and zero root counts; they are `field_simp; ring` rational-function identities for 3 of the 6 families in Table 1 (omitting $A_1$, essential $A_{N-1}$, $I_2(m)$, and $\mathbb{Z}_2^N$).
   Publishing Remark 5.3 as written in a peer-reviewed mathematics journal will immediately destroy author credibility with any referee who opens the Lean repository.

2. **Rename / Folklore Blindness in Theorem 3.3(1) + Non-Operational Character of Criterion (6) (`thm:concave_nsc`).**
   The title, abstract, and Introduction advertise Theorem 3.3(1) ("one-dimensional concave-envelope duality") as a primary methodological breakthrough:
   $$\sup\left\{\int_{S_-}^{S_+} w|f|^2\,\mathrm{d}s : w \ge 0,\; -\frac{d^2}{ds^2} \ge w\right\} = \int_{S_-}^{S_+} |(\widehat{|f|})'|^2\,\mathrm{d}s.$$
   Stripping the "Dunkl" and "concave-envelope" terminology reveals a **classical 1D instantiation of the obstacle problem / réduite / Hilbert-space projection theorem**:
   - Nonnegative concave functions on $I = (S_-, S_+)$ vanishing at finite endpoints are precisely **1D nonnegative superharmonic (excessive) functions** for Brownian motion killed at $\partial I$; $\widehat{|f|}$ is precisely the **obstacle-problem minimizer / least superharmonic majorant** $R_{|f|} = \arg\min_{v \ge |f|} \int_I |v'|^2\,\mathrm{d}s$.
   - The "Pythagorean identity" (4), $\int |f'|^2 - \int |(\widehat{f})'|^2 = \int |(\widehat{f}-f)'|^2$, is literally the Hilbert-space complementarity identity $\langle \widehat{f}, \widehat{f}-f\rangle_{\dot{H}^1} = 0$ of the obstacle problem (since $\mu := -\widehat{f}'' \ge 0$ is supported on $\{\widehat{f} = f\}$).
   - The duality identity (5) is the elementary 1D specialization of the general potential-theoretic identity $\sup\{\int |f|^2\,d\nu : \nu \ge 0,\; -\Delta \ge \nu\} = \inf_{v \ge |f|} \int |\nabla v|^2 = \int |\nabla R_{|f|}|^2$ (attained by the equilibrium measure $\nu = (-\Delta R_{|f|})/R_{|f|}$), directly adjacent to Maz'ya–Verbitsky capacitary characterization of $-\Delta \ge w$ (`Maz'ya & Verbitsky, Acta Math. 2002` [Verified DOI/arXiv/URL]; `Maz'ya & Verbitsky, Invent. Math. 2005` [Verified DOI/arXiv/URL]) and classical obstacle/balayage theory (`Kinderlehrer & Stampacchia 1980` [From Memory — Needs API Check]).
   - Worse, while Remark 3.4 cites Pinchover–Tintarev (2006) and Devyver–Fraas–Pinchover (2014), it completely misses the obstacle-problem / capacity / Maz'ya–Verbitsky connection. And operationally, criterion (6) in Theorem 3.3(2) trades one uncheckable universal quantifier ($\forall W \ge 0$ admissible, $\forall f$) for an equally uncheckable infinite-dimensional non-convex variational inequality over all $(n,\chi)$ and all non-concave $f \ge 0$ (which Part 3(c) itself proves cannot be reduced to concave or Green's-function tests).

3. **Artificial Scope Restrictions & Padding Across Secondary Results (`thm:signed_symmetrization`, `prop:markov_threshold`, `cor:bessel_defect`, `prop:coxeter_table`).**
   - **Signed vs. nonnegative $W$ tension:** Theorem 3.1's pointwise necessity $rV' \le \alpha_{\mathrm{crit}} V$ relies critically on constructing wildly **sign-changing** potentials $\widetilde{W}_T$ that are exponentially negative outside a tiny interval to force localization. In almost all weighted Hardy applications (`Velicu 2021 CCM` [Verified DOI/arXiv/URL], `Wang 2022 ANS` [Verified DOI/arXiv/URL], `Nguyen–Nguyen–Pham 2025` Thm 1.1 [Verified DOI/arXiv/URL]), $W$ is nonnegative; hence Theorem 3.1's sharp necessity answers the literal statement of `NguyenNguyenPham2025` Theorem 1.2, but has far narrower operational relevance than the abstract suggests.
   - **Finite-shell-only Dirichlet form (`prop:markov_threshold`(2)):** Part (1) ($rV' \le V$) is an immediate consequence of the off-diagonal sign of the jump kernel in Lemma 2.2(2) via textbook Beurling–Deny theory. Part (2) restricts Markovianity/Dirichlet-form closure exclusively to bounded shells $A_N(r_1,r_2)$ with $0 < c_V \le V \le C_V < \infty$, where closability is trivial, completely sidestepping the natural singular Dunkl domains $\mathbb{R}^N\setminus\{0\}$ and $B_R\setminus\{0\}$ (and omitting `Velicu 2022 EJP` [Verified DOI/arXiv/URL: DOI 10.1214/22-EJP810], which studies weighted Dunkl carré du champ / log-Sobolev / Markov semigroups!).
   - **Unacknowledged non-sharpness of $\Phi_V$ (`cor:bessel_defect`):** Subtracting $\Phi_V(r) = \inf_{n,\chi}(\lambda_n V/r^2 - \mu_\chi V'/r) \le 0$ penalizes ALL modes (including the radial mode $n=0$, which has zero angular defect), making Corollary 3.7 crudely non-sharp for non-power weights above $\alpha_{\mathrm{crit}}$.
   - **Padding (`prop:coxeter_table`):** Promoting 6 elementary root-counting trace evaluations to a numbered Proposition (while also omitting it from `% claims:` in `main.tex`) inflates the apparent theorem count.

---

# Editor Assessment

## 1. Independent Literature Search (Queries Executed & Verified Findings)

The following independent `search_web` queries were executed (without relying on `docs/lit_matrix.md`):
1. `"Dunkl" "Hardy inequality" weighted OR symmetrization OR "symmetry breaking"`
2. `"Dunkl" "Hardy" Ruzhansky OR Yessirkegenov OR Shaimerdenov OR Velicu OR "Nguyen" "Bessel pair"`
3. `site:arxiv.org "Dunkl" "Hardy" weighted OR power OR Bessel`
4. `site:arxiv.org "Dunkl" "symmetrization" OR "symmetry breaking" OR "radial" Hardy`
5. `"Shaimerdenov" "Yessirkegenov" "Zhangirbayev"`
6. `"Hardy inequalities with Bessel pair for Dunkl operator" Nguyen Pham`
7. `"Van Phong Nguyen" "Dunkl" "Hardy" 2024 OR 2025 OR 2026`
8. `"symmetrization" "Dunkl" "Hardy" 2024 OR 2025 OR 2026`
9. `"Hardy-type inequalities for Dunkl operators with applications to many-particle Hardy inequalities" Velicu power OR weighted OR radial` and `"arXiv:1901.08866" Velicu Hardy Dunkl power OR alpha OR weight`
10. `"Velicu" "Dunkl" 2021 OR 2022 OR 2023 OR 2024 OR 2025 OR 2026` and `"Logarithmic Sobolev inequalities for Dunkl operators" Velicu "carre du champ" OR "weighted" OR "Dirichlet"`
11. `"Weighted Hardy-Rellich inequality for Dunkl operators" Lyu Jin Shen Tang`
12. `"A new approach to weighted Hardy-Rellich inequalities: improvements, symmetrization principle and symmetry breaking"`
13. `"Hardy-Rellich" "antisymmetric" Dao Do Duy`
14. `"least concave majorant" "Hardy" OR "Dirichlet" OR "Sturm-Liouville" OR "Picard" OR "Picone"`
15. `site:arxiv.org "concave majorant" "Hardy" OR "Dirichlet" OR "Sobolev"`
16. `"concave envelope" OR "concave majorant" "int |f'|^2" OR "W^{1,2}" OR "H_0^1" "potential" OR "Schrodinger"`
17. `"superharmonic majorant" OR "obstacle problem" "Hardy" "sup" "potential" OR "Schrodinger"`
18. `"obstacle problem" "least superharmonic majorant" "Dirichlet energy" OR "capacity"`
19. `"Maz'ya" "Verbitsky" "Inventiones" OR "Acta" "Schrodinger" "nonnegative" "potential" "capacity"`
20. `"Dirichlet form" "Dunkl" "Beurling-Deny" OR "weighted" OR "Markov"` and `"weighted" "Dunkl" "Dirichlet form" OR "carre du champ" OR "Markov"`
21. `"1 - \prod" OR "tensor power" "reflection" "eigenvalue" "Coxeter" OR "Dunkl" "spherical h-harmonics"`

**Literature Clearance Verdict:**
- **No direct scoop found in Dunkl Hardy literature (2019–2026).**
  - **Nguyen, Nguyen, Pham (2025)**, *Hardy inequalities with Bessel pair for Dunkl operator*, *Adv. Nonlinear Stud.* 25(4), 1127–1141 `[Verified DOI/arXiv/URL: 10.1515/ans-2023-0198]`: confirmed as the exact direct predecessor; indeed stops at $V' \le 0$.
  - **Nguyen, Pham, Nguyen, Nguyen (2025)**, *Hardy Inequalities Involving High-Potential Dunkl Operators*, *HCMC Univ. Educ. J. Sci.* (2025) `[Verified DOI/arXiv/URL: search_web confirmed via sti.gov.vn/ResearchGate]`: treats high-potential Dunkl Hardy inequalities via $h$-harmonics; no sharp symmetrization threshold $\alpha_{\mathrm{crit}}$ or symmetry-breaking analysis.
  - **Velicu (2021)**, *Hardy-type inequalities for Dunkl operators with applications to many-particle Hardy inequalities*, *Commun. Contemp. Math.* 23(6), 2050024 (`arXiv:1901.08866`) `[Verified DOI/arXiv/URL: DOI 10.1142/S0219199720500248, arXiv:1901.08866]`: treats unweighted sharp Dunkl Hardy ($\alpha=0$) and CKN-type bounds; does not derive the full sharp power-weighted spectrum $C_{\mathrm{Dunkl}}(\alpha)$ or shell symmetry breaking above $\alpha_{\mathrm{crit}}$.
  - **Velicu (2022)**, *Logarithmic Sobolev inequalities for Dunkl operators with applications to functional inequalities for singular Boltzmann-Gibbs measures*, *Electron. J. Probab.* 27, paper 81 (`arXiv:1910.06857`) `[Verified DOI/arXiv/URL: DOI 10.1214/22-EJP810, arXiv:1910.06857]`: **MISSING from the manuscript's bibliography!** Directly relevant to weighted Dunkl carré du champ and Markov/Dirichlet-form energy estimates (`prop:markov_threshold`, `lem:weighted_identities`).
  - **Wang (2022)**, *$L^p$ Hardy's identities and inequalities for Dunkl operators*, *Adv. Nonlinear Stud.* 22(1), 416–435 `[Verified DOI/arXiv/URL: 10.1515/ans-2022-0020]`: restricted to $G$-invariant functions (where reflection jumps vanish).
  - **Lyu, Jin, Shen, Tang (2023)**, *Weighted Hardy–Rellich Inequality for Dunkl Operators*, *Mathematics* 11(6), 1487 `[Verified DOI/arXiv/URL: DOI 10.3390/math11061487]`: second-order Dunkl Hardy–Rellich; does not isolate the central operator $S_k$ or $\alpha_{\mathrm{crit}}$.
  - **Do, Lam, Lu (2024)**, *A new approach to weighted Hardy-Rellich inequalities: improvements, symmetrization principle and symmetry breaking*, *J. Geom. Anal.* 34(12), 363 `[Verified DOI/arXiv/URL: DOI 10.1007/s12220-024-01812-5]` and **Dao, Do, Duy (2026)**, *Sharp Hardy-Rellich inequalities with remainder terms on cones and for antisymmetric functions*, arXiv Dec 2026 (`2612.43311`) `[Verified DOI/arXiv/URL: search_web confirmed arXiv Dec 2026]`: Euclidean higher-order Hardy–Rellich; no Dunkl operator.
  - **Shaimerdenov, Yessirkegenov, Zhangirbayev** `[Verified DOI/arXiv/URL: search_web confirmed arXiv preprints]` and **Ruzhansky, Yessirkegenov** `[Verified DOI/arXiv/URL: search_web confirmed]`: weighted Hardy/Rellich/CKN for subelliptic (Baouendi–Grushin) and Lie-group operators, not Dunkl symmetrization thresholds.

## 2. Rename / Folklore Audit

Stripping the "Dunkl" terminology and translating each main mechanism into neighboring fields reveals a stark split between genuinely novel Coxeter/variational ideas and well-known folklore repackaged in new words:

| Manuscript Mechanism | Stripped Translation to Neighboring Field | Folklore / Precedent Verdict |
| :--- | :--- | :--- |
| **Theorem 3.3(1): Concave-envelope duality** $\sup\{\int w\|f\|^2 : w\ge 0, -d^2/ds^2 \ge w\} = \int \|(\widehat{\|f\|})'\|^2$ | **1D Obstacle Problem / Potential Theory / Balayage:** $\widehat{\|f\|}$ is the unique obstacle-problem minimizer $R_{\|f\|} = \arg\min_{v \ge \|f\|} \int \|v'\|^2$ (the réduite / least nonnegative superharmonic majorant). Eq. (4) is Hilbert-space orthogonality $\langle \widehat{f}, \widehat{f}-f\rangle_{\dot{H}^1} = 0$. Eq. (5) is the 1D case of $\sup\{\int \|f\|^2 d\nu : \nu \ge 0,\; -\Delta \ge \nu\} = \int \|\nabla R_{\|f\|}\|^2$, attained by the equilibrium measure $\nu = (-\Delta R_{\|f\|})/R_{\|f\|}$. | **HIGH RENAME/FOLKLORE RISK.** The individual pieces (obstacle problem = least superharmonic majorant; Allegretto–Piepenbrink positivity $-\Delta \ge -\Delta\varphi/\varphi$; Maz'ya–Verbitsky capacitary characterization of $-\Delta \ge w$ in *Acta Math.* 2002 & *Invent. Math.* 2005 `[Verified DOI/arXiv/URL]`; Opic–Kufner 1D weighted Hardy theory `[From Memory — Needs API Check]`) are standard potential theory. The exact *packaging* and *application* to $W \ge 0$ Hardy symmetrization (esp. 3(c)) are new, but presenting Part (1) as an isolated "concave-envelope duality" without naming the obstacle problem / réduite / capacity duality looks naive and overclaims originality. |
| **Proposition 3.5: Markovianity / Beurling–Deny threshold** $rV' \le V$ | **Nonlocal Dirichlet Forms:** A symmetric form $\int V\|\nabla u\|^2 + \frac{1}{2}\iint K(x,y)(u(x)-u(y))^2$ satisfies $\mathcal{E}(\|u\|) \le \mathcal{E}(u)$ iff $K(x,y) \ge 0$ off-diagonal (`Fukushima–Oshima–Takeda 2011` `[From Memory — Needs API Check]`; `Silverstein` / `Chen–Fukushima` `[From Memory — Needs API Check]`). Here $K_\alpha(x) \ge 0 \iff rV'(r) \le V(r)$. | **MODERATE FOLKLORE.** Once Lemma 2.2(2) exhibits the explicit jump kernel $K_\alpha(x)$, necessity and sufficiency of $K_\alpha \ge 0$ for $\mathcal{E}(\|u\|) \le \mathcal{E}(u)$ is textbook Beurling–Deny. The geometric separation $1 = \alpha_{\mathrm{BD}} < \alpha_{\mathrm{crit}}(R,k)$ for $N \ge 2$ is a genuine observation, not a deep theorem. |
| **Lemma 2.2(1)–(2): Weighted mode diagonalization & jump-kernel identity** | Integration by parts of a radial weight $V(r)$ against a self-adjoint differential-reflection operator, splitting $\Gamma_k(u)$ (Velicu 2020 Lemma 3.1) plus $-V'/r\,\operatorname{Re}(\bar{u}S_k u)$. | **INCREMENTAL.** A 10-line weighted variation of Velicu (2020) Lemma 3.1 and Dai–Xu (2015) Ch. 5. The new observation is keeping $S_k \in Z(\mathbb{R}[G])$ exact as $\mu_\chi$ instead of discarding it via $V' \le 0$. |
| **Lemma 2.3(1): $M_k|_{W_\ell} = \frac{2\gamma_\ell}{N_\ell}I_{W_\ell}$** | Schur's lemma + trace on irreducible orthogonal representations of finite Coxeter groups. | **TEXTBOOK / FOLKLORE** (5-line exercise; standard in root-system geometry). |
| **Lemma 2.3(2): $\mu_\chi \le n\|M_k\|$** | Subadditivity of the Hamming/reflection-defect operator $I - \sigma_\alpha^{\otimes n} \preceq \sum_{m=1}^n (I - \sigma_\alpha^{(m)})$ on $(\mathbb{C}^N)^{\otimes n}$. | **GENUINELY CLEAN & NON-TRIVIAL.** Elementary (10 lines) but sharp at $n=1$, avoiding case-by-case Coxeter representation theory; no direct precedent found in Dunkl Hardy literature. |

## 3. Triviality / Collapse Audit

- **What survives ruthless compression:**
  1. **Lemma 2.3(2)–(3) + Theorem 3.1** (exact $\alpha_{\mathrm{crit}}(R,k) = (d_k-1)/\|M_k\|$ and signed-$W$ equivalence): Genuinely sharp, clean, and directly closes the gap left by `NguyenNguyenPham2025` Theorem 1.2 ($V' \le 0 \to rV' \le \alpha_{\mathrm{crit}} V$). Note, however, that once Lemmas 2.2–2.3 are proved, Theorem 3.1's sufficiency is 3 lines and necessity is standard exponential Picone localization ($\varphi_T = e^{T\psi}$).
  2. **Theorem 3.3(3)(c)** (analytic construction for every $N \ge 1, k \not\equiv 0$ showing concave-only / Green's-function tests are strictly weaker than the full $W \ge 0$ symmetrization criterion): The single deepest analytic construction in the paper.
  3. **Corollary 3.8** (complete sharp constant $C_{\mathrm{Dunkl}}(\alpha)$ for all $\alpha \in \mathbb{R}$, exact zero classification including the $N=1$ anomaly $\alpha = 1 + 2k$, non-attainment on $\mathbb{R}^N\setminus\{0\}$, and attained sign-changing non-radial shell extremizers for $\alpha > \alpha_{\mathrm{crit}}$) + **Example 5.2** ($\mathbb{Z}_2^N$ discrete-convex $r$-step cascade).
- **What collapses or is padded:**
  - **Proposition 5.1 (`prop:coxeter_table`)** is a 6-row arithmetic table of root counts, not a theorem/proposition.
  - **Corollary 3.7 (`cor:bessel_defect`)** is a 10-line corollary whose angular defect $\Phi_V$ is non-sharp when $rV' > \alpha_{\mathrm{crit}} V$.
  - **Proposition 3.5(2)** dodges all hard Dirichlet-form issues (closability near $r=0$ or $\infty$) by restricting to bounded shells where $V$ is uniformly bounded above and below.
  - **Theorem 3.3(3)(a)** is a 6-line Sturm–Liouville principal-eigenvalue check.

## 4. Lean-Scope Overclaiming Check

A line-by-line audit of `CoreLemmas.lean` (242 lines) and `Statements.lean` (10 lines, empty) against the manuscript (`main.tex`, `sections/05_applications.tex`, `docs/proof_map.md`):
- **Abstract (`main.tex`):** Clean — does not mention Lean (complies with formal-verification lint).
- **AI Disclosure (`main.tex`, line 29):** States *"auxiliary Lean 4 verification of selected finite-dimensional algebraic and spectral lemmas."* **Overstates** slightly: none of the Lean lemmas actually involve finite-dimensional vector spaces, linear operators, matrices, or spectra—only scalar real/integer arithmetic and 1D real concavity!
- **Remark 5.3 (`sections/05_applications.tex`, lines 58–62):** **DIRECT OVERCLAIM.** Claims Lean checked *"the commuting-involution bound $\mu_\chi \le n\|M_k\|$"* and *"the classical Coxeter formulas in Proposition 5.1."* Neither $\mu_\chi \le n\|M_k\|$ nor any Coxeter root system is formalized in `CoreLemmas.lean`.
- **`docs/proof_map.md`:** Lists `lem:spectral_threshold`, `cor:power_weights`, and `prop:coxeter_table` as `lean-t2`, and describes `thm:concave_nsc` as `Tier 2 (Harnack core)`. In reality, `CoreLemmas.lean` only verifies tiny scalar algebraic fragments (`ring`, `field_simp`, `linarith`, and a 1D chord inequality).

## 5. Brutal Venue Calibration

- **Tier-1 General Analysis / PDE Journals** (*Ann. of Math.*, *J. Funct. Anal.*, *Calc. Var. PDE*, *Math. Ann.*, *Adv. Math.*, *Comm. PDE*): **Reject.** The core machinery is elementary (10-line tensor-power involution bound, 1D obstacle-problem duality, radial $h$-harmonic diagonalization, standard logarithmic change of variables on shells). The problem—sharpening a 2025 *Adv. Nonlinear Stud.* theorem on Dunkl Bessel-pair symmetrization—is too specialized for top-tier general PDE journals, and the non-operational $W \ge 0$ criterion (6) plus finite-shell-only Dirichlet-form result do not meet *JFA*/*Calc. Var.* depth thresholds.
- **Tier-2 Specialist Analysis / Functional Inequalities Journals** (*J. Geom. Anal.*, *Adv. Nonlinear Stud.*, *Commun. Contemp. Math.*, *Collect. Math.*, *Potential Anal.*, *J. Differential Equations*): **Strong candidate AFTER Major Revision.** Specifically, *Adv. Nonlinear Stud.* (which published both `Wang2022ANS` and `NguyenNguyenPham2025`) or *J. Geom. Anal.* (which published `DuyLamLu2022` and `DoLamLu2024`) or *Commun. Contemp. Math.* (which published `Velicu2021CCM`) are the exact natural homes—provided the Lean overclaim is fixed, the obstacle-problem / potential-theory context of Theorem 3.3(1) is honestly credited, and padding is tightened.

---

# Major Issues

1. **Remove or Radically Correct the False Lean 4 Scope Claim (Remark 5.3 & AI Disclosure).**
   Do **not** claim Lean 4 verified *"the commuting-involution bound $\mu_\chi \le n\|M_k\|$"* or *"the classical Coxeter formulas in Proposition 5.1."* Either:
   - (a) genuinely formalize finite-dimensional commuting involutions / Loewner order on tensor powers and root-system matrix traces in Lean 4, **or**
   - (b) delete Remark 5.3 from the manuscript altogether (preferable for a pure analysis journal where verifying `ring` and 1D chord inequalities in Lean looks trivial) and edit the AI Disclosure to state honestly *"auxiliary Lean 4 checks of selected elementary scalar algebraic inequalities and a 1D concavity chord estimate."*
2. **Reposition Theorem 3.3(1) Honestly Within Obstacle-Problem, Balayage, and Maz'ya–Verbitsky Capacity Theory.**
   - Explicitly state in Section 1 and Remark 3.4 that $\widehat{|f|}$ is the **1D obstacle-problem minimizer / least superharmonic majorant (réduite)** for $-d^2/ds^2$, that eq. (4) is the obstacle-problem Hilbert-space orthogonality $\langle \widehat{f}, \widehat{f}-f\rangle_{\dot{H}^1} = 0$, and that eq. (5) is the 1D concrete realization of the superharmonic/capacitary duality $\sup\{\int |f|^2\,d\nu : \nu \ge 0,\; -\Delta \ge \nu\} = \inf_{v \ge |f|} \int |\nabla v|^2$.
   - Cite `Maz'ya & Verbitsky (2002, Acta Math.)` `[Verified DOI/arXiv/URL]` and `Maz'ya & Verbitsky (2005, Invent. Math.)` `[Verified DOI/arXiv/URL]` (and standard obstacle-problem / potential-theory monographs) so PDE/potential-theory referees see you understand the exact landscape rather than renaming known potential theory.
   - Tone down the title/abstract if needed so Theorem 3.3(1) is framed as a sharp, self-contained 1D tool tailored to $W \ge 0$ Hardy symmetrization, with **Part 3(c)** (strict insufficiency of concave/Green's-function tests) highlighted as the genuinely surprising analytical result.
3. **Acknowledge the Operational Limitations of Theorem 3.3(2) and Narrow the Gap Between 3(a) and 3(b).**
   - Explicitly discuss that criterion (6) is an infinite-dimensional non-convex variational condition over all $(n,\chi)$ and non-concave $f \ge 0$ (and does *not* even reduce to $n=1$ in general when $rV' > \alpha_{\mathrm{crit}} V$).
   - Explain clearly how Theorem 3.3(3)(a) behaves on unbounded domains ($\mathbb{R}^N\setminus\{0\}$, $B_R\setminus\{0\}$): for example, for $V(r)=r^\alpha$ with $\alpha > \alpha_{\mathrm{crit}}(R,k) \ge 1$, the nonnegative Hardy potential $W(r) = C_{0,1}(\alpha) r^{\alpha-2} > 0$ already breaks symmetrization on every radial domain. State whether there is an explicit sufficient condition for $W \ge 0$ symmetrization failure on unbounded domains or an explicit quantitative smallness threshold for survival in 3(b).
4. **Address Missing Literature (`Velicu 2022 EJP`) and the Finite-Shell Limitation of Proposition 3.5(2).**
   - Cite `Velicu (2022, Electron. J. Probab., DOI: 10.1214/22-EJP810)` `[Verified DOI/arXiv/URL]` when discussing weighted Dunkl carré du champ / Markov / Dirichlet forms.
   - Clearly explain in Remark 3.6 why Proposition 3.5(2) is restricted to bounded shells $A_N(r_1,r_2)$ and what fails or remains open for closability/Markovianity of $\mathcal{E}_{V,k}$ on $\mathbb{R}^N\setminus\{0\}$ and $B_R\setminus\{0\}$ when $V(r)=r^\alpha$ ($\alpha \le 1$) degenerates or blows up at $0/\infty$.
5. **Demote Padding and Disclose Non-Sharpness of $\Phi_V$.**
   - Demote `prop:coxeter_table` (Proposition 5.1) to a Table + Remark/Computation (or enrich Section 5 with the exceptional Coxeter systems $E_6, E_7, E_8, F_4, H_3, H_4$ — trivial from Lemma 2.3(3) — so Table 1 actually covers *all* irreducible finite Coxeter groups, not just classical ones).
   - Explicitly note after Corollary 3.7 (`cor:bessel_defect`) that subtracting the uniform pointwise defect $\Phi_V(r)$ from all modes is generally non-sharp for non-power weights when $rV' > \alpha_{\mathrm{crit}} V$.

---

# Claim-by-Claim Audit Table (Novelty, Positioning & Scope)

| Claim Label | Title / Content | Audit Status | Novelty & Positioning Assessment |
| :--- | :--- | :--- | :--- |
| `lem:weighted_identities` | Weighted mode diag, jump-kernel identity, $\Lipc$ & $H_{k,0}^1$ closure | **GAP** | Mathematically standard weighted extension of `Velicu2020JFA` Lemma 3.1 & `DaiXu2015` Ch. 5. Positioning gap: omits `Velicu 2022 EJP` (`10.1214/22-EJP810`) on weighted Dunkl carré du champ/Dirichlet forms; closure restricted to non-singular finite shells. |
| `lem:spectral_threshold` | $\mu_\chi \le n\|M_k\|$, degree-1 attainment, $\alpha_{\mathrm{crit}} \ge 1 + \frac{N-1}{2\gamma_k}$ | **GAP** | **Genuine core contribution** (Part (2) is slick and unscooped; Part (1) is standard Schur's lemma). **Major Lean-scope GAP:** Remark 5.3 falsely claims Lean 4 checked $\mu_\chi \le n\|M_k\|$, when Lean only checked the scalar sign-list inequality (eq. (14)) and a real-number ratio taking $\mu \le nM$ as an assumption. |
| `thm:signed_symmetrization` | Exact signed-$W$ symmetrization threshold $rV' \le \alpha_{\mathrm{crit}} V$ | **VERIFIED** | **Genuine, sharp, unscooped** improvement of `NguyenNguyenPham2025` Theorem 1.2 from $V' \le 0$ to $rV' \le \alpha_{\mathrm{crit}} V$. Positioning caveat (minor/moderate): should state more transparently in the Introduction that pointwise necessity relies on wildly sign-changing potentials $\widetilde{W}_T$. |
| `thm:concave_nsc` | Concave-envelope duality, exact $W \ge 0$ NSC, dichotomy, analytic 3(c) | **GAP** | **Mixed:** Part (3)(c) is genuinely original and strong; Part (2) and (3)(b) are clean. **Major Rename/Folklore GAP:** Part (1) repackages classical 1D obstacle-problem / réduite / Hilbert-projection duality without naming the obstacle problem or citing `Maz'ya–Verbitsky (2002, 2005)`; also fails to disclose the non-operational character of criterion (6) and its failure to reduce to $n=1$. |
| `prop:markov_threshold` | Exact Beurling–Deny / Markov threshold $rV' \le V$ | **GAP** | Part (1) is a direct textbook Beurling–Deny consequence of Lemma 2.2(2); the threshold separation $1 < \alpha_{\mathrm{crit}}$ ($N \ge 2$) is a nice observation. **Scope GAP:** Part (2) restricts to finite shells (dodging singular domains $B_R\setminus\{0\}, \mathbb{R}^N\setminus\{0\}$) without explaining the closability obstruction, and omits `Velicu 2022 EJP`. |
| `cor:bessel_defect` | Bessel-pair Dunkl Hardy with angular defect $\Phi_V$ | **GAP** | Straightforward 10-line corollary extending `NguyenNguyenPham2025` Theorem 1.1 to $rV' \le \alpha_{\mathrm{crit}} V$. **Positioning GAP:** fails to note that $W + \Phi_V$ is non-sharp for non-power weights when $rV' > \alpha_{\mathrm{crit}} V$ because $\Phi_V$ penalizes the radial mode $n=0$. |
| `cor:power_weights` | Sharp power constants $C_{\mathrm{Dunkl}}(\alpha)$, non-attainment, shell extremizers | **GAP** | **Genuine, complete, unscooped** extension of `Velicu2021CCM` ($\alpha=0$) and `GesztesyPang2025` (Euclidean shells) to all $\alpha \in \mathbb{R}$ and arbitrary Coxeter systems. **Lean-scope GAP:** tagged `lean-t2` in `proof_map.md` based solely on a 1-line `ring` completed-square identity. |
| `prop:coxeter_table` | Explicit thresholds for classical Coxeter systems (Table 1) | **GAP** | **Padding + Lean-scope GAP + Abstract Ledger Mismatch:** 6 elementary trace evaluations promoted to a Proposition; omitted from `% claims:` in `main.tex` despite being announced in the abstract; Remark 5.3 falsely claims Lean verified "the classical Coxeter formulas" when `CoreLemmas.lean` only verifies `field_simp; ring` on 3 of the 6 expressions without formalizing any root system. |

---

# Minor Issues

1. **Abstract `% claims:` header mismatch (`manuscript/main.tex`, line 16):** The abstract explicitly announces *"explicit thresholds for all classical Coxeter systems"*, yet `prop:coxeter_table` is missing from `% claims: lem:weighted_identities, lem:spectral_threshold, thm:signed_symmetrization, thm:concave_nsc, prop:markov_threshold, cor:bessel_defect, cor:power_weights`.
2. **Terminology in Table 1 / Abstract:** $\mathbb{Z}_2^N = A_1^N$ is a *reducible* Coxeter system, not an irreducible "classical" Coxeter system, while the exceptional irreducible systems ($E_6, E_7, E_8, F_4, H_3, H_4$) are absent despite being one-line consequences of Lemma 2.3(3) (e.g., for single-multiplicity $E_6, E_7, E_8, H_3, H_4$, $\alpha_{\mathrm{crit}} = N(1 + \frac{N-1}{2|R^+|k})$).
3. **Redundant phrasing in Introduction (a)–(b):** The Introduction commendably includes an upfront transparency block (a)–(b) explaining why $rV' \le V$ is immediate, which is good scientific hygiene; extend the same transparency to (i) why Proposition 3.5(1) is immediate from Lemma 2.2(2), and (ii) why Theorem 3.3(1) is the 1D obstacle-problem duality.
4. **Bibliography hygiene:** Add `Velicu2022EJP` (`10.1214/22-EJP810`) `[Verified DOI/arXiv/URL]` and `Maz'ya–Verbitsky` (`Acta Math. 2002`, `Invent. Math. 2005`) `[Verified DOI/arXiv/URL]`. Also verify the exact bibliographic status of `DaoDoDuy2026` (`arXiv:2612.43311`) before journal submission if it has since received a journal DOI.
5. **Minor phrasing in Abstract:** The abstract states *"for every $N \ge 1$ and $k \not\equiv 0$ showing that testing only on nonnegative concave functions (including Dirichlet Green's functions) is strictly insufficient"* — clarify in the abstract that this counterexample lives on a finite shell $A_N(r_1, r_2)$ (since on $\mathbb{R}^N\setminus\{0\}$ with $S_\pm = \pm\infty$, nonconstant nonnegative concave functions do not even exist!).
