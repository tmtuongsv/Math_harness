# Research Log — Trotter-Operator Proof and Convergence Rates for the Random Rotar Central Limit Theorem

Record hypotheses, symbolic checks, counterexamples, dead ends, and breakthroughs chronologically.

## 2026-11-28 — Project Initialized & Mathematical Audit

- **Goal:** Establish a pure Trotter-operator proof (without characteristic functions) and rigorous convergence rates for the Random Rotar CLT.
- **Technical Gaps Found in Prior Preprints (`arXiv:2309.13988`):**
  1. Scaling factor in the Rotar integral was written as $B_n^{-1}$ instead of the dimensionally consistent $B_n^{-2}$.
  2. Theorems 3.2 and 3.3 assumed $\sum_{j=1}^n (\mathbb{E}|X_j| + \mathbb{E}|X_j^*| + 2\sigma_j^2) \le M_1 < \infty$ uniformly in $n$, contradicting $B_n^2 = \sum_{j=1}^n \sigma_j^2 \to \infty$.
- **Breakthrough (Integration-by-Parts Trotter Identity):**
  - Subtracting the 2nd-order Taylor expansion of $g \in C_B^2(\mathbb{R})$ and integrating by parts once on $[-R, R]$ (boundary terms vanish via $R^2 \mathbb{P}(|Y| \ge R) \to 0$) yields the exact integrand $(g'(t+x) - g'(t) - g''(t)x)(F_Y(x) - F_{Y^*}(x))$.
  - Combined with the global Tonelli bound $\int_{\mathbb{R}} |u|\,|F_j(u) - \Phi_j(u)|\,du \le \sigma_j^2$, summing over $j = 1, \dots, m$ yields $\sum_{j=1}^m \sigma_j^2 / B_m^2 = 1$, completely eliminating any uniform bound on $\sum \sigma_j^2$.
  - Defining $\kappa_m := B_m^{-2} \sum_{j=1}^m \int_{\mathbb{R}} |u|\min(|u|/B_m, 1)|F_j(u)-\Phi_j(u)|\,du$ yields a parameter-free characteristic equivalent to $\forall \varepsilon > 0,\;\mathcal{R}_{\nu_n}^{\mathrm{rand}}(\varepsilon) \to 0$.
- **Symbolic & Numerical Checks (`code/python/verify_symbolic.py`):**
  - Verified exact cutoff norms for degree-7 $C_B^3(\mathbb{R})$ cutoff $\psi_7(u) = 1 - 35u^4 + 84u^5 - 70u^6 + 20u^7$ (`\|\psi_7'\|_\infty = 35/16`, `\|\psi_7''\|_\infty \approx 7.5132`, `\|\psi_7'''\|_\infty = 52.5`).
  - Verified $\int |u||F-\Phi| du \le \sigma^2$ on `Exp(1)-1` (`0.3466`) and `t(3)/sqrt(3)` (`0.3007`).
  - Verified non-Feller Gaussian-mixture example ($\sigma_j^2 = 2^{j-2}$ for $j \ge 2$, Feller ratio $= 0.5$ a.s., $\delta_j = 1/(2j)$, $\nu_n = n + \mathrm{Poisson}(n)$): $\mathbb{E}[\kappa_{\nu_n}] \to 0$ and empirical KS distance $\approx 0.0029$.

## 2026-12-16 — MSTA Preliminary Evaluation Revision & HARNESS v2/v3 Migration

- **MSTA Preliminary Evaluation (`docs/journal_referee_round1.md`):**
  - `E1-1` (Role of $|F_j - \Phi_j|$ proximity vs. Lemma 3.1): Added **Remark 3.2** (`rem:role_of_proximity`) immediately after Lemma 3.1 and reinforced the distinction in the Abstract and Section 1 (Lemma 3.1 is strictly auxiliary for the bulk $L^1$-budget $\sum_j \sigma_j^2/B_m^2 = 1$ and IBP integrability; $\mathcal{R}_m(\varepsilon)$, $\kappa_m$, $\rho_j^*$ retain the exact difference $|F_j - \Phi_j|$ throughout, whereas tail-sum replacement collapses back to Lindeberg/Feller).
  - `E1-2` (Abstract): Condensed to ~128 words with zero mathematical formulas.
  - `E1-3` (Length $\le 25$ pages): Shortened manuscript from 27 pages to **20 pages** (`amsart` 11pt, `Errors: 0 | Undef citations: 0 | Undef refs: 0 | Overfull hbox: 0`).
- **HARNESS v2/v3 Verification & Adversarial Review (Round 3):**
  - Completed blind Lean-to-English back-translation (caught and removed unused legacy `stdSum_tendsto` field in `RotarSetup` in `Definitions.lean` so Lean matches Assumptions 1–2 verbatim); pinned all 6 `-- claim-hash:` lines in `Statements.lean`; rebuilt `lean_audit.py --build` (`6483 jobs`, `sorry=0`, clean axioms).
  - Added `% ctx:start..end` markers in `02_setup.tex`, upgraded `verify_symbolic.py`, added `verify_lower_bounds_and_examples.py`, ran both via `run_py_check.py`.
  - Migrated `docs/proof_map.md` (with `Statement hash`, `Context hash`, `Back-translated?`), created `docs/hypotheses.md` (Table A non-vacuity + Table B ablation), and ran a 4-subagent adversarial referee + blind proof reconstruction round (fixing intermediate constant `\frac{4}{3}(3A_1)^{1/4}` in Appendix A.1, circular `\Lambda_{\nu_n}^{\mathrm{rand}}` notation, variance-deficit step in `prop:lower_bounds`(a), quantifier slip in `lem:equiv_char`, and tightness phrasing in `thm:trotter_rate`/`thm:anscombe_rotar`).
  - Stamped `docs/referee_report.md` and drafted point-by-point MSTA cover letter in `docs/response_to_referees_round1.md`.


## 2026-12-24 — Multi-Family External Referee Rounds (Rounds 1–2), Sharpness Upgrade & Future Constant-Sharpening Notes

- **External Round 1 (`docs/referee_pack/round1/`: `claude-sonnet-5-6` Full Review, `grok-4.5` Blind Lean Back-Translation, Blind Tier 0/1):**
  - **M1 (Sharp single-variable lower bounds):** Replaced global rescaling $X_r$ ($\kappa_1 \asymp r^3$, barriers $1/3$ and $2/3$) in Proposition~\ref{prop:lower_bounds}(b) with the local variance-matched Gaussian surgery $Y_r = Z\mathbf{1}_{\{|Z|>r\}} + a_r\xi\mathbf{1}_{\{|Z|\le r\}}$ ($a_r^2 = \mathbb{E}[Z^2 \mid |Z|\le r]$), giving $\kappa_1(Y_r) = \frac{15 - 4\sqrt{3}}{54\sqrt{2\pi}} r^4 + O(r^6)$, $\Delta(Y_r, Z)/\kappa_1(Y_r)^{1/4} \to 0.4661$, $W_1(Y_r, Z)/\kappa_1(Y_r)^{1/2} \to 0.8364$. This proves minimax sharpness of the Kolmogorov exponent $1/4$ in Theorem~\ref{thm:kolmogorov_wasserstein_rates}(a) and tightens the $W_1$ barrier to $1/2$.
  - **M2 (Global constant tightening in LaTeX, Figure 1, Python, and Lean 4):** Retained the exact $\max(\frac{4.375}{h}+\frac{7.514}{h^2}, \frac{26.25}{h^3})$ bound from Lemma~\ref{lem:ibp_trotter}(b) (since $4.375h^2+7.514h \le 26.25$ for $0 < h \le 1.7369$) to tighten the global Kolmogorov constant from $4.12$ (and redundant small-$\kappa$ branch $2.19$) to **$2.01$ globally**, and tightened the global $W_1$ constant from $2.79$ to **$2.72$** (using $h=0.38$ on $(0.059, 0.291]$). Updated `CoreLemmas.lean`, `MainTheorems.lean`, `Statements.lean`, added concrete non-vacuity witness `nonvac_rotarSetup` (product Gaussian space $\bigotimes_{j\in\mathbb{N}} \mathcal{N}(0,1)$ with $\nu_n \equiv \max(1,n)$), passed blind Lean-to-English back-translation, rebuilt `lean_audit.py --build` (`6625 jobs`, 22 axiom-clean declarations, `sorry = 0`), and obtained human re-signoff (`signoffs=6/6`).
  - **M3 & Literature:** Cross-cited companion paper `tuong2026sharp` (`arXiv:2612.31053`) with explicit scope division, and added 6 verified classical references (`blum1963central`, `rychlik1976central`, `rychlik1976rates`, `gnedenko1996random`, `rotar1978nonclassical`, `formanov2002stein`).
  - **Verification of Blind Tier 0/1 comment on `prop:proximity_separation`(b):** Confirmed that the manuscript's Gaussian contribution $\frac{\sigma_j^2}{B_m^2}\mathbb{E}[(Z^2 - \varepsilon^2 B_m^2/\sigma_j^2)_+]$ is exact because $\mathcal{R}_m^{\mathrm{sum}}(\varepsilon)$ sums both the $F_j$ and $\Phi_j$ tails ($\frac{1}{2}+\frac{1}{2}=1$); clarified this explicitly in the proof.
  - **Minor/Typos (`m1`–`m8`, `T1`–`T3`):** Corrected Example 3.12 ratio range to $[0.039, 0.125]$, updated Abstract, added $m \in \mathcal{M}$ remark in Example 3.13(ii), simplified tightness via Chebyshev, removed symbol collisions ($h \to f_0$, $R \to K$, Rademacher $R_j \to \xi_j$), fixed `\date{December 24, 2026}`, and cleaned `docs/notation.md`.

- **External Round 2 (`docs/referee_pack/round2/`: `claude-sonnet-5-6` Blind Reconstruction, `grok-4.5` Blind Lean Back-Translation, `deepseek-v4-pro` Full Review):**
  - `claude-sonnet-5-6` (Blind Reconstruction): **0 mathematical errors** across all 9 lemmas/propositions/theorems (`Minor Revision`). Applied all 3 presentation polishes: added *"and variance-clock stability"* to the Abstract, moved the Example 3.12 ratio note cleanly next to the Kolmogorov sharpness discussion in `rem:sharpness_tradeoff`, and clarified the theorem mapping in `rem:formal_verification`.
  - `grok-4.5` (Blind Lean Back-Translation): 100% consistent across all core lemmas, Trotter lemmas, and `nonvac_rotarSetup`.
  - `deepseek-v4-pro` (Full Review): Audited all 6 Major items and documented mathematically that M1, M2, M3, and M6 were referee errors (M1 miscomputed $(1/\sqrt{3})^3 = 1/\sqrt{3}$ and $(1/\sqrt{3})^4 = 1/3$ instead of $1/(3\sqrt{3})$ and $1/9$; M2 reversed $\kappa^\alpha$ as $\kappa \to 0^+$ by claiming $\alpha < 1/4$ instead of $\alpha > 1/4$; M3 forgot the $a^3 = m^{3/2}$ denominator in Lemma 3.4(c); M6 rounded $0.291^{1/3} = 0.66267$ down to $0.662$). Incorporated its valid exposition clarifications (1-line derivation of $\mathbb{E}|Z^2-1| = 4\phi(1)$ via $(z\phi)'=(1-z^2)\phi$, explicit $(j-1)O(m^{-3/2}) = O(m^{-1/2})$ count in Prop 3.9(a), and $\pi$--$\lambda$ / algebra-approximation citation in Thm 3.10).

- **Deferred Future Improvement Note (Optional Constant-Sharpening Idea from Round 2 — recorded for potential future revision / MSTA round):**
  - Does **not** alter any convergence exponent ($1/4$ for Kolmogorov, $1/3$ for $W_1$) or theorem structure, and would require editing both `lem:smoothing` and `thm:kolmogorov_wasserstein_rates` in LaTeX + Lean 4 plus re-signing two Lean claims; therefore deferred while `VMSTA2612-014` is under review at MSTA:
    1. *Kolmogorov constant ($2.01 \to \approx 1.22$, $2.00 \to \approx 1.19$):* Because $-\psi_7'$ is the symmetric $\mathrm{Beta}(4,4)$ density on $[0,1]$ (mean $1/2$), $\mathbb{E}[\psi_7((X^*-x)/h)] = \mathbb{E}[\Phi(x+hU)] \le \Phi(x) + \frac{h}{2\sqrt{2\pi}}$, halving the smoothing penalty in~\eqref{eq:smooth_kolm} from $h/\sqrt{2\pi}$ to $h/(2\sqrt{2\pi})$; combined with Cantelli's bound $\Delta \le 0.541$ for mean-$0$, variance-$1$ laws, this tightens the constants to $\approx 1.22$ ($\kappa$) and $\approx 1.19$ ($\Lambda$).
    2. *Wasserstein-$1$ constant ($2.72 \to \approx 2.22$):* Using $W_1 \le W_2 \le \sqrt{2}$ for large $\kappa$ and the exact Gaussian convolution scaling $X^* + hZ \stackrel{d}{=} \sqrt{1+h^2}\,X^*$ (reducing the Gaussian-side smoothing error to $\sqrt{2/\pi}(\sqrt{1+h^2}-1) \le h^2/\sqrt{2\pi}$) tightens the global $W_1$ constant from $2.72$ to $\approx 2.22$.
    3. *Direct $m=1$ $W_1$ corollary:* For a single variable ($m=1$), splitting $\int |F-\Phi|$ at $r = \kappa_1^{1/4}$ gives $W_1 \le 2r\Delta + \kappa_1/r^2 \le (2\cdot 2.01 + 1)\kappa_1^{1/2} = 5.02\,\kappa_1^{1/2}$ directly from Theorem 3.7(a) (cf. companion paper `tuong2026sharp`, which obtains the sharper constant $\sqrt{8}$).


## 2026-12-27 — Cập nhật chuẩn thông tin UFM (Thông báo 2165/TB-ĐHTCM) & Ghi chú bắt buộc cho vòng Revision / Proof

- **Lý do:** Theo Thông báo `2165/TB-ĐHTCM` ngày 12/06/2026 của Trường Đại học Tài chính -- Marketing (áp dụng cho bài nộp từ 01/04/2025 trở đi), bài báo công bố quốc tế phải đáp ứng đủ 3 quy chuẩn để được hỗ trợ kinh phí:
  1. Tên đơn vị chính xác: `Faculty of Data Science, University of Finance -- Marketing, Vietnam` (**tuyệt đối không** ghi tên thành phố `Ho Chi Minh City`).
  2. Ghi email `@ufm.edu.vn` (`tmtuong@ufm.edu.vn`) và ORCID (`0000-0002-0495-9388`).
  3. Ghi **nguyên văn** trong mục `Acknowledgement`: `This research is funded by University of Finance -- Marketing.`
- **Đã cập nhật sẵn (2026-12-27):**
  - `papers/2026-random-rotar-trotter/manuscript/main.tex` & `main.pdf` (không thay đổi nội dung toán học, giữ nguyên `6/6` chữ ký Lean 4).
  - `/data/publicPapers/2026-random-rotar-trotter/submission/mới cập nhật sau resubmit cho VMSTA/` (bản chuẩn bị cho vòng revision tiếp theo của MSTA).
  - `/data/publicPapers/2026-random-rotar-trotter/submission/arxiv_v2/` (`arxiv_2026-random-rotar-trotter_v2.tar.gz`, PDF, metadata kèm ORCID).
- **LƯU Ý BẮT BUỘC KHI TẠP CHÍ MSTA (`VMSTA2612-014`) PHẢN HỒI:**
  - Bản đã nộp ngày 18/12/2026 (`submission/VMSTA_resubmit/`) và bản arXiv v1 (`arXiv:2612.13046`) **chưa** có 3 cập nhật trên (vẫn còn `Ho Chi Minh City`, chưa có ORCID, và mục `\begin{funding}` đang ghi *"no specific external funding"*).
  - Khi có **Major/Minor Revision** hoặc chậm nhất ở bước **Accepted / Galley Proof** của MSTA, **nhất định** cập nhật file `vmsta2.cls`:
    - `\address[a]{\institution{Faculty of Data Science, University of Finance -- Marketing}, \cny{Vietnam}}` (bỏ `Ho Chi Minh City`),
    - Bổ sung ORCID `0000-0002-0495-9388`,
    - Ghi nguyên văn `This research is funded by University of Finance -- Marketing.` vào `\begin{acknowledgement}` (và đồng bộ mục `\begin{funding}`), kèm ghi chú ngắn trong response letter (*"updated affiliation, ORCID, and institutional funding acknowledgement per university policy"*).
  - Khi phát hành **GitHub v2** (`tmtpapers/random--rotar-trotter`), nhớ bỏ `Ho Chi Minh City` và thêm ORCID trong `README.md` & `CITATION.cff`.
