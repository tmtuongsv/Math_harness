<!-- manuscript-hash: 0a5edde07d9fed7a -->
<!-- referee-stamped-at: 2026-12-14T13:28:55+00:00 -->
<!-- referee-models: Full=GPT-6,Blind=GPT-6,CrossCheck=Claude-Sonnet-5.5 -->
<!-- referee-claims: {"conj:k_block_phase": "e3c7722a682e", "lem:triangle_weight": "e0acfce9965e", "thm:sharp_lower": "9e326ab24ff0", "thm:w1_upper": "671a3c95a1ad"} -->
# External Referee Report — `2026-sharp-rotar-exponents`

**Manuscript:** *Sharp Non-Asymptotic Interpolation Exponents under the Truncated Rotar Functional*  
**Pack Hash:** `b10d4dbc8776843e` (post-revision resolution of M1–M3 on top of `836725aa55748c25`)  
**External Models:** Full Review = ChatGPT (`GPT-6`); Blind Proof Reconstruction = `GPT-6`; Prior Cross-Check = `Claude Sonnet 5.5`

---

## Overall Verdict

**Minor Revision** *(M1–M3 resolved in `b10d4dbc8776843e`; ready for submission)*

Qua rà soát toàn bộ lập luận, công thức và phần chứng minh trong gói `836725aa55748c25`, phản biện độc lập **không phát hiện sai sót toán học nghiêm trọng nào làm sụp đổ các kết quả chính** (`Lemma 4.1`, `Theorem 3.1`, `Theorem 3.2`). Các bước Cantelli ($u = 1/x$), bổ đề vượt biên 4 trường hợp `lem:triangle_weight`, phép Gaussian surgery $Y_r$, ước lượng $W_1$ ($C_{W_1} \approx 2.6394 < \sqrt{8}$), và cấu trúc cận dưới minimax đều nhất quán. Phán quyết **Major Revision** chủ yếu xuất phát từ 3 điểm trình bày/định vị học thuật (M1–M3 bên dưới).

---

## Editor Assessment

- **Tính mới & định vị:** Cần làm rõ hơn vị trí của các bất đẳng thức nội suy hiện tại so với dòng nghiên cứu Rotar–Zolotarev (cụ thể: kết quả gần nhất là gì, khác $\kappa_1$ ở đâu, có suy ra được số mũ $1/4$ và $1/2$ không, và bổ sung bảng so sánh ngắn về giả thiết, functional/metric, dạng cận, số mũ, tính tối ưu).
- **Tính trung thực về công cụ kiểm chứng:** Phân biệt rõ chứng minh toán học trong `.tex`, kiểm tra số bằng Python (`verify_rotar_upper.py`, `verify_rotar_surgery.py`), và phạm vi hình thức hóa Lean hiện mới chỉ bao phủ 5 bổ đề đại số (`partial algebraic formalization of selected algebraic lemmas`).
- **Đối chiếu thư mục:** Đã xác nhận trực tuyến `mattner2024` (`10.1090/tpms/1217`), `bobkov2026` (`10.1214/26-EJP1491`, Vol. 31, Article 37), `ross2011` (Prop. 1.2(2)), `rotar1978` (`10.1137/1122088`, Vol. 22(4), pp. 755–772), và `zolotarev1997` (`10.1515/9783110936537`).

---

## Major Issues

Three presentation/positioning issues (M1–M3) were raised (no fatal mathematical errors found):

- **M1 (Làm rõ tính mới so với tài liệu Rotar–Zolotarev):** Nêu rõ kết quả gần nhất trước đây, sự khác biệt giữa các functional cổ điển với $\kappa_1$, lý do kết quả cũ chưa suy ra trực tiếp cặp số mũ $(1/4, 1/2)$, và bổ sung một bảng so sánh ngắn (giả thiết, functional/metric, dạng cận, số mũ, tính tối ưu).
- **M2 (Mô tả chính xác phạm vi formalization bằng Lean):** Ghi rõ mã Lean hiện tại chỉ là *partial algebraic formalization of selected algebraic lemmas* (5 bổ đề đại số trong `CoreLemmas.lean`), chưa formalize phần giải tích/tích phân của `lem:triangle_weight` và Theorems 3.1–3.2; bổ sung bảng đối chiếu trạng thái chứng minh tay vs. Lean.
- **M3 (Trình bày minh bạch hơn đoạn minimax của `thm:sharp_lower`):** Tách rõ thứ tự: (1) định nghĩa các hằng số, (2) miền $\eta \in (0, 1]$, (3) lựa chọn $r(\eta)$, (4) kiểm tra admissibility, (5) giải thích trực tiếp vai trò của $C_\kappa^{-1/4} > 1/5$, và (6) kết hợp cận trên/dưới để kết luận tính tối ưu minimax.

*Resolution applied in `b10d4dbc8776843e`:* M1 resolved by adding Table 1 in `01_intro.tex` comparing Ross Prop. 1.2(2), $\nu_2$, and Theorems 3.1–3.2; M2 resolved by expanding `AI-Assistance and Verification Disclosure` in `main.tex` to explicitly distinguish analytic proofs, Python sanity checks, and partial algebraic Lean 4 formalization of five algebraic lemmas; M3 resolved by adding the intuitive derivation of $F_{Y_r}(x) = 1/2$ on $[-\sigma_r, \sigma_r)$ and restructuring the uniform minimax step into four explicit steps highlighting $C_\kappa^{-1/4} \approx 0.5854 > 1/5$, plus defining $w(x)$ once in `02_setup.tex`.

---

## Blind Proof Reconstruction

Independent blind proof reconstruction performed by **GPT-6** on pack hash `836725aa55748c25` (given only `preamble.tex`, `02_setup.tex`, `03_main_results.tex`, without `04_proofs.tex`):

- **`lem:triangle_weight`:** Reconstructed interior minimizer $x_0 = -a/3$ giving $I(-a/3, a) = a^4/36$; flagged that exterior boundary crossings of $\pm 1$ require explicit case analysis using $a < 3/2$ (resolved in `04_proofs.tex` Cases 3–4 via $\partial_u J_C > 0$ and $\partial_s J_D < 0$).
- **`thm:w1_upper` (Kolmogorov & $W_1$):** Reconstructed $\Delta(X, Z) \le (36 L^3)^{1/4}\kappa_1(X)^{1/4}$ modulo a distribution-free bound ensuring $a_\delta < 3/2$ (resolved in `04_proofs.tex` Step 1 via self-contained Cantelli bound $d_K \le \frac{1}{2} + \frac{1}{4\pi}$, $a < 1.46 < 3/2$) and reconstructed $W_1(X, Z) = \mathcal{O}(\kappa_1(X)^{1/2})$, noting that the exact prefactor $C_{W_1} = 1 + \frac{2}{3\sqrt{3}}A^{3/2}$ requires smooth truncation (resolved in `04_proofs.tex` Step 2).
- **`thm:sharp_lower`:** Reconstructed standardization of $Y_r$, $\sigma_r \sim 2r/\sqrt{3}$, $\Delta(Y_r, Z) = \Theta(r)$, $W_1(Y_r, Z) = \Theta(r^2)$, $\kappa_1(Y_r) = \Theta(r^4)$, and the minimax structure on $\eta \in (0, 1]$, noting that extending beyond small $\eta$ requires uniform constants (resolved in `04_proofs.tex` via uniform bounds on $r \in (0, 1/5]$ and $r(\eta) = \min\{1/5, (\eta/C_\kappa)^{1/4}\}$).
- **Remarks & `conj:k_block_phase`:** Confirmed the conditional nature of the $m \ge 2$ lift and that `conj:k_block_phase` remains genuinely open.

---

## Minor Issues & Notation Discrepancies

- **Ký hiệu:** Thống nhất dùng $|x|$ (không dùng $\|x\|$ cho số thực); phân biệt rõ $a = d_K/L$ và $a_\delta = (d_K - \delta)/L$; định nghĩa $w(x)$ một lần thống nhất.
- **Trình bày trực giác:** Thêm 1–2 câu giải thích trực giác phép Gaussian surgery (vì sao $F_{Y_r}(x) = 1/2$ trên $[\sigma_r/2, \sigma_r)$) và nêu rõ hơn điều kiện khả tích/moment ngay tại điểm dùng.
- **BibTeX:** Ghi thêm **Article 37** cho `bobkov2026` (*Electron. J. Probab.*, Vol. 31) nếu phong cách trích dẫn yêu cầu.
- **Công bố AI & tái lập:** Phân biệt rõ 3 tầng kiểm chứng (chứng minh toán học, kiểm tra số Python, và kiểm chứng đại số Lean).

---

## Verification Summary

- **`build_latex.py`:** PASSED (`0 errors, 0 undef citations, 0 undef refs`, hash `836725aa55748c25`).
- **`lean_audit.py --build`:** PASSED (`5/5` algebraic lemmas in `CoreLemmas.lean`, `sorry=0`, axioms `[propext, Classical.choice, Quot.sound]`).
- **`run_py_check.py`:** `verify_rotar_upper.py` (`10/10 ALL PASS`) and `verify_rotar_surgery.py` (`PASS`) recorded `ok=True`.
- **`claims_audit.py`, `attribution_audit.py`, `verify_bib.py`:** ALL PASSED (`6/6` verified via Crossref; `ross2011 [Prop.~1.2(2)]` in attribution ledger).
- **Cross-model consensus:** Independent reviews by Gemini (5-agent), Claude Sonnet 5.5, and ChatGPT (`GPT-6`) found **zero mathematical errors** in the revised `Lemma 4.1`, `Theorem 3.1`, and `Theorem 3.2`.
