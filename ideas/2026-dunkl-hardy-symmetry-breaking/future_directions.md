# Future Research Directions Parked from `2026-dunkl-hardy-symmetry-breaking`

Updated on `2026-12-31` after Round-1 external novelty audit (6 reviews across Claude, OpenAI, Grok) confirmed that **Direction A** should be published first as a focused, sharp first-order paper, while **Direction C (Hướng 2)** is the top-priority sequel designed to jump a full journal tier (*J. Geom. Anal.* / *Calc. Var. PDE* / *J. Funct. Anal.*) once Paper 1 is complete.

---

## 1. Top-Priority Next Paper (Hướng 2 — Launch Immediately After Completing Paper 1)

### Direction C (Paper 2): *Sharp Symmetrization Thresholds and Symmetry Breaking for Weighted Second-Order Dunkl Hardy–Rellich and Dunkl Rellich Inequalities*
- **Why this is the flagship Paper 2 (flagged independently by Claude & GPT-6 in Round 1):**
  Unlike first-order weighted Dunkl Hardy (which decouples completely into 1D radial Sturm–Liouville problems once the reflection spectrum $\mu_\chi$ is diagonalized), second-order weighted Dunkl Hardy–Rellich
  $$\int_\Omega V(|x|)\,|\Delta_k u|^2\,d\mu_k \ge \int_\Omega W(|x|)\,|\nabla_k u|^2\,d\mu_k \qquad\text{and}\qquad \int_\Omega V(|x|)\,|\Delta_k u|^2\,d\mu_k \ge \int_\Omega W(|x|)\,|u|^2\,d\mu_k$$
  genuinely couples radial and angular modes (the differential-difference cross terms and fourth-order radial operators do not collapse trivially), making it genuine *Calc. Var. PDE* / *J. Funct. Anal.* / *J. Geom. Anal.* material.
- **Verified Literature Anchor & Gap (checked through Dec 2026):**
  1. **A. X. Do, N. Lam, G. Lu (2024)**, *J. Geom. Anal.* 34(12), Paper No. 363 (`10.1007/s12220-024-01812-5`, `arXiv:2310.06637`): Proved Euclidean Hardy–Rellich symmetrization ($N \ge 5$) and symmetry breaking ($N \le 4$) via Bessel pairs.
  2. **C. Cazacu, I. Fidel (2024)**, *Rev. Roumaine Math. Pures Appl.* 69(3–4), 397–413 (`10.59277/rrmpa.2024.397.413`, `arXiv:2406.15792`): Weighted Euclidean Hardy–Rellich best constants and symmetry breaking.
  3. **N. A. Dao, A. X. Do, N. T. Duy (Dec 2026)**, `arXiv:2612.43311`: Sharp Euclidean Hardy–Rellich inequalities with remainder terms on cones and for antisymmetric functions (no Dunkl operator).
  4. **L. Tang, H. Chen, S. Shen, Y. Jin (2022)**, *Chin. Ann. Math. Ser. B* 43, 281–294 (`10.1007/s11401-022-0317-6`) & **J. Lyu, Y. Jin, S. Shen, L. Tang (2023)**, *Mathematics* 11(6), 1487 (`10.3390/math11061487`): Studied weighted Dunkl Hardy–Rellich only with the crude Cauchy–Schwarz bound $2\gamma_k$ on the reflection defect (forcing artificial $N \ge 5 + 2\gamma_k$) and zero symmetrization/symmetry-breaking characterization.
  5. **Paper 1 (`2026-dunkl-hardy-symmetry-breaking`, ours):** Provides the exact weighted first-order Dunkl energy identity (Proposition 1) and the sharp reflection spectral bound $\mu_\chi \le n\|M_k\|_{\mathrm{op}}$ (Proposition 2) as direct upstream tools!
- **Core Discovery & Target Theorems (from Round 1 preliminary Mellin check):**
  1. In $\int |\Delta_k u|^2 d\mu_k \ge C \int |x|^{-2}|\nabla_k u|^2 d\mu_k$, the RHS weight $W(r) = r^{-2}$ has $W' < 0$, which flips the reflection defect sign to **$+2\mu_\chi$** on the RHS!
  2. Preliminary Mellin analysis at $n = 1, \xi = 0$ indicates **unweighted Dunkl Hardy–Rellich breaks radial symmetry in EVERY dimension $N \ge 5$** whenever $\mu_{\max,1} = \|M_k\|_{\mathrm{op}} > \frac{d_k - 5}{2} + \frac{2}{d_k^2}$ (e.g., $\mathbb{Z}_2^N$ with a single $k_1 > (N-5)/2$), shattering Euclidean $N \ge 5$ rigidity!
  3. Replacing the crude $2\gamma_k$ bound by exact $\mu_\chi$ strictly sharpens Tang–Chen–Shen–Jin (2022) and Lyu–Jin–Shen–Tang (2023) for all Coxeter groups, and yields the sharp necessary-and-sufficient symmetrization threshold for weighted Dunkl Hardy–Rellich (and Dunkl Rellich, where absence of reflection defect suggests $d_k \ge 3$ prevents symmetry breaking even in $N = 1, 2$).
- **Next Action when starting Paper 2:** Initialize `ideas/2026-dunkl-hardy-rellich-symmetry-breaking/` via `new_idea.py`, read `arXiv:2612.43311` and Do–Lam–Lu (2024) in full, run Skeptic + Proof Architect stress tests on the exact Mellin symbol for $(V, W) = (r^\beta, r^{\beta-2})$ and general Bessel-pair weights, and audit novelty before promotion.
- **Target venues:** *Calc. Var. PDE*, *J. Funct. Anal.*, *J. Geom. Anal.*, *J. Differential Equations*.

---

## 2. Other Follow-ups to Paper 1 (Lower Priority)

### Direction B: *Exact Nonnegative-$W$ Symmetrization Characterization, Non-Radial $G$-Invariant Weights, and Full Coxeter Phase Envelopes*
- **Open questions highlighted by Round-1 reviewers:**
  1. Find the **exact** necessary and sufficient condition on $V$ for (C) $\Rightarrow$ (A) when $W$ is restricted to $W \ge 0$ (Paper 1 proves $rV' \le \alpha_{\mathrm{crit}} V$ is no longer necessary, leaving the exact nonlocal spectral characterization open).
  2. Extend weighted Dunkl Hardy symmetrization to **$G$-invariant non-radial weights** or **$L^p$ ($p \neq 2$)** Dunkl Hardy / Caffarelli–Kohn–Nirenberg inequalities (where separation of variables is unavailable).
  3. Compute the full lower convex hull of $\{(\mu_\chi, b(\chi)(b(\chi)+d_k-2))\}$ for $A_{N-1}, B_N, D_N, I_2(m)$ using fake degrees and Frobenius character formulas, plus quantitative stability on shells.
- **Target venues:** *J. Funct. Anal.*, *Trans. AMS*, *J. Spectr. Theory*, *IMRN*.

### Direction D: *Improved Weighted Dunkl Hardy (Brezis–Vázquez / Logarithmic), Uncertainty Principles, and Linearized Dunkl–CKN Instability*
- **Core problems:** Extend Brezis–Vázquez & logarithmic Dunkl Hardy inequalities into the increasing-weight subcritical regime $0 < \alpha \le \alpha_{\mathrm{crit}}$; investigate symmetry breaking in weighted Dunkl Heisenberg–Pauli–Weyl uncertainty principles and Dunkl–Felli–Schneider instability for nonlinear Dunkl–CKN inequalities.
- **Target venues:** *Nonlinearity*, *Adv. Nonlinear Stud.*, *JMAA*.

---

## 3. Adjacent Ideas from Seed Papers 2 & 3 (`tmp/`)

### Idea 3 (From Gesztesy–Pang 2025): *Optimal $L^p$ Power-Weighted Hardy Inequalities on Finite Intervals and Spherical Shells*
- **Note:** Gesztesy–Pang (*Bull. London Math. Soc.* 57(6), 2025, `10.1112/blms.70063`) already completed Euclidean $L^2$ Birman–Hardy–Rellich on intervals and annuli. Remaining open angles: (i) sharp **$L^p$ ($1 < p < \infty$)** power-weighted Hardy constants on $(a, b)$ and $A_N(r_1, r_2)$ via $t = \ln(x/a)$ (damped $p$-Laplacian eigenvalue problem; exact closed constant $(p-1)(\pi_p/\ln(b/a))^p$ at critical $\alpha = p - 1$ attained by $\sin_p$), and (ii) the critical $\alpha = 1$ integral-form endpoint $\frac{\pi^2}{4\ln^2(b/a)}$. (Check Gadjev `arXiv:2310.00281` carefully for $L^p$ overlap before starting.)
- **Target venues:** *JMAA*, *Proc. AMS*, *Math. Nachr.*, *Math. Inequal. Appl.*

### Idea 4 (From Anoop–Parui, MIA 2021): *Critical, Supercritical, and Weighted (CKN-Type) Improved Fractional Dunkl Hardy Inequalities*
- **Gap:** Anoop–Parui (2021) treat only subcritical $ps < d_k$ (bounded $\Omega$) and $ps < 1$ (half-space $\mathbb{R}^N_+$) with non-explicit $C(\Omega)$. Open directions: critical logarithmic fractional Dunkl Hardy ($ps = d_k$ and $ps = 1$), supercritical case ($ps > d_k$ on $\Omega\setminus\{0\}$ and $ps > 1$ on $\mathbb{R}^N_+$), and weighted fractional Dunkl CKN / explicit remainder constants.
- **Target venues:** *Potential Anal.*, *JMAA*, *Nonlinear Anal.*, *Math. Inequal. Appl.*
