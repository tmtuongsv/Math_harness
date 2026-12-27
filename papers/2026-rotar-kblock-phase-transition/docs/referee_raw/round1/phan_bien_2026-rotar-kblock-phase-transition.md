<!-- referee-pack-hash: 239d3fa9c0f04479 -->
<!-- referee-model: claude-sonnet-5-6 -->

# Overall Verdict

**Major Revision.** Tôi kiểm tra tay các chứng minh chính và không tìm thấy lỗ hổng nào làm sai Theorem 3.2, 3.5, 3.6, 3.8 hay Lemma 3.1, 4.1–4.3. Vấn đề nằm ở định vị bài, ở vài khẳng định "sharp" hoặc so sánh tài liệu chưa được chứng minh, và ở một số lỗi cụ thể dễ sửa.

# Editor Assessment

**Độ mới.**
- Đáng giá nhất là thang bậc W₁ `min((k+1)/4, 1)` có cận dưới khớp, và cận hai summand (Theorem 3.8(i)) không cần θ_min. Cả hai có chứng minh gọn.
- Theorem 3.5 chỉ cải thiện phần dư R₂ khi κ₁ ≪ κ₂. Cận tổng cho Δ còn các số hạng tuyến tính, nên bậc theo κ̃_blk vẫn là 1/2, không hơn Proposition 3.4.
- Theorem 3.6 (5/8) là hệ quả ngắn của Theorem 3.2 (k = 3), Lemma 4.1 và làm trơn Gauss. Đúng, nhưng chưa sharp (khoảng [5/8, 1] còn mở). Nên bỏ chữ "Breakthrough".

**Tầm thường hóa.** Tôi không thấy Theorem 3.2 suy ra được từ các định lý đã biết bằng đổi tỷ lệ.

**Overclaim.** Xem M2, M3, M4.

**Venue.** Sau khi sửa, bài hợp với một tạp chí xác suất chuyên ngành cỡ TPMS. Với tạp chí cao hơn, nên đóng được ít nhất một bậc Kolmogorov còn mở (k = 3 hoặc 4).

# Major Issues

- **M1** (`01_intro.tex`, danh mục tài liệu): **Không trích bản thảo trước của chính tác giả**, *Sharp Non-Asymptotic Interpolation Exponents under the Truncated Rotar Functional*. Bài đó không nằm trong pack, nhưng đã có Δ ≤ Cκ^{1/4}, W₁ ≤ Cκ^{1/2}, cận dưới bằng phép phẫu thuật Y_r, các cận k-block bằng Esseen và Conjecture 3.4.
  *Vì sao nghiêm trọng:* phần k = 1, công cụ Y_r và câu chuyện "rào cản Fourier" trùng nhau. Người phản biện hoặc biên tập viên có thể coi là tự trùng lặp hay chia nhỏ kết quả.
  *Sửa:* trích dẫn (preprint hoặc "submitted"), thêm một đoạn nói rõ kết quả nào đã có, kết quả nào mới, và bài này giải quyết Conjecture 3.4 đến đâu (nếu có liên quan).

- **M2** (`01_intro.tex:26`, Table 1; `04_proofs.tex:325`, Discussion): **Các cận dưới cho Δ được tuyên bố nhưng không được chứng minh.** Bảng ghi "1/4 (sharp)" ở k = 1. Discussion dùng trần `min(k/4, 1)` (3/4 ở k = 3, bằng 1 ở k = 4). Theorem 3.2(ii) chỉ cho W₁, còn Proposition 3.4 chỉ cho tính sharp của Δ ở k = 2.
  *Sửa (ngắn):* lấy X_b i.i.d. ~ Y_r. F_{S_k/√k} có bước nhảy cỡ `c_k p₀^k = Θ(r^k)` tại x\* ∈ {0, σ_r/√k}, do phần thuần nguyên tử. Các số hạng còn lại liên tục và Φ liên tục, nên Δ ≥ (bước nhảy)/2 ≥ c r^k = c' κ̃^{k/4}. Kết hợp với dãy Rademacher (γ ≤ 1), ta được trần `min(k/4, 1)` cho mọi k. Nên phát biểu thành một Proposition.

- **M3** (`01_intro.tex:8`): **Hai khẳng định so sánh sai hoặc chưa được chứng minh.**
  1. Câu nói các cầu nối Stein dựa trên đại lượng Lyapunov không triệt tiêu trên summand Gauss là không đúng nói chung. Zero-bias cho `‖F_W − Φ‖₁ ≤ 2 Σ θ_j ‖L(Y_j*) − L(Y_j)‖₁` (Goldstein, *Ann. Probab.* 38 (2010) 1672–1689). Vế phải bằng 0 khi mọi Y_j là Gauss, và không cần giả thiết block. Với moment bậc ba hữu hạn, từ đồng nhất thức `θ(F_{Y*} − Φ_θ)(x) = ∫_{−∞}^x (x − 2y) D(y) dy` còn suy ra được `W₁(S_m/B_m, Z) ≤ 4 Σ ∫ y²|D_j| dy + 2 Σ θ_j W₁(Y_j, G_j)`. Bài phải so sánh với hướng này. Lợi thế thật sự của Theorem 3.2 là chỉ cần moment bậc hai.
  2. Câu "cận thuần W₁ không bắt được suy giảm trung bình nhân song tuyến tính nếu không có thứ tự ngẫu nhiên" không được Proposition 3.7 chứng minh. `√(W₁(P₁,Q₁) W₁(P₂,Q₂))` có tổng bậc đúng bằng 1, nên ví dụ lưới không loại trừ nó. Nếu bất đẳng thức đó đúng vô điều kiện thì Theorem 3.5 là hệ quả ngay của Lemma 4.1.
  *Sửa:* hạ câu này thành câu hỏi mở. Gợi ý thử: phân tích F_b − H_b thành hai phần có thứ tự ngẫu nhiên. Các số hạng cùng chiều xử lý được bằng Mattner Lem. 4.5 (và phản xạ). Chỉ còn các số hạng trái chiều, và tôi chưa chứng minh được chúng.

- **M4** (Abstract; `02_setup.tex`; Theorem 3.2, 3.5, 3.6): **Cấu trúc "block" không được dùng trong các chứng minh.** Chỉ có luật của U_b tham gia, nên ba định lý này thực chất nói về tổng của k biến độc lập (mỗi block là một summand).
  *Hệ quả:* với mảng m lớn, κ_b = κ₁(U_b, γ_b) chính là sai số CLT của block, thường là đại lượng chưa biết. Việc hạ xuống mức summand (κ̃_m) chỉ làm được trong ba chế độ của Theorem 3.8(iii), còn trường hợp tổng quát vẫn mở. Cụm "for sums of independent random variables" trong abstract dễ khiến người đọc tưởng đây là cận theo summand.
  *Sửa:* phát biểu các định lý cho k biến độc lập trước, rồi đưa block thành hệ quả. Trong abstract ghi rõ giới hạn của block lift.

# Minor Issues & Notation Discrepancies

- **m1** (`01_intro.tex:6`; `03_main_results.tex:38`): **Bất đẳng thức viết ngược.** Với 0 < κ < 1 và số mũ nhỏ hơn 1/3, ta có κ^{2k/(6k+1)} **>** κ^{1/3}, tương tự với κ^{k/(3k+1)}. Ý muốn nói là *số mũ* nhỏ hơn 1/3. Lỗi này nằm ngay đoạn động cơ của bài.
- **m2** (Abstract; `01_intro.tex:15`; `lit_matrix.md`): **Hằng số bị làm tròn lên.** Giá trị chứng minh được là 1.9451967314…, nhỏ hơn 1.945197. Vì vậy "C₀ ≥ 1.945197" mạnh hơn điều đã chứng minh. Sửa thành 1.945196 hoặc "> 1.9451967".
- **m3** (`04_proofs.tex:225`): **Trích sai để có cận trên.** Proposition 3.4 chỉ cho Δ = O(h^{1/2}) trong ví dụ lưới (κ_b = Θ(h)), và nó nói về Δ chứ không phải ‖F_{R_k}‖∞. Sửa: ‖D_b‖∞ = O(h) và Young cho ‖F_{R_k}‖∞ ≤ 2^{k−1}‖D₁‖∞ = O(h).
- **m4** (`04_proofs.tex:225`): **Sai dấu hiệu chỉnh Sheppard.** Làm tròn cộng thêm h²/12 vào phương sai, nên σ_h² = 1/k **−** h²/12 + …. Kiểm tra số (k = 2): h = 0.4 cho σ² − 1/2 = −0.013333; h = 0.2 cho −0.003333.
- **m5** (`lit_matrix.md`, attribution ledger, mattner2024 Thm 3.2): **Phát biểu trong ledger không khớp bản arXiv 2210.04060v4.** Định lý cho P₁, P₂ tùy ý, chỉ cần các luật so sánh Q₁, Q₂ có CDF Lipschitz. Nó dùng `|||f||| = ½(‖f‖₁ + |∫f|)`. Khi trung bình bằng nhau, mỗi W₁ được nhân ½, nên C_Mat trong Proposition 3.4 giảm được một nửa. Phép áp dụng trong bài vẫn hợp lệ. Hãy đối chiếu thêm với bản in TPMS.
- **m6** (`01_intro.tex:8`, comparison Lem 4.5): Nên ghi đầy đủ: khi P_i ≤st Q_i, `‖R₂‖_K ≤ 2√(‖Q₁‖_L ‖Q₂‖_L W₁(1) W₁(2))`. Trong trường hợp này Theorem 3.5 có ngay, với hằng số tường minh.
- **m7** (`03_main_results.tex:38`, Remark 3.3): "cannot be replicated" là một heuristic, không phải định lý. Cận đã cho trên δ_b không kiểm soát δ_b′, trong khi phép tính dùng Ĝ′. "≍" nên là "≲", và cả đoạn nên viết là "this standard route yields only…".
- **m8** (`04_proofs.tex:125`, lieb2001): Theo tôi nhớ, Lieb–Loss Ch. 3 không phát biểu dạng *đảo* của Hardy–Littlewood (cần tác giả kiểm tra lại). Có thể tự chứng minh trong ba dòng: ∫fg = ∬P(f > s, g > t) ds dt ≥ ∬(P(f > s) + P(g > t) − 1)₊ ds dt.
- **m9** (Theorem 3.8): Nên ghi hằng số tường minh đã có trong chứng minh: C_gc ≈ 6.596, C_sub,2 ≤ C_gc + 16 ≈ 22.6, do đó 1.9451967 < C_gauss ≤ 6.60.
- **m10** (Theorem 3.8(iv)): Sự tồn tại của C₀ độc lập với m còn mở. Nên viết "if such a universal C₀ exists, then…".
- **m11** (`04_proofs.tex:325–326`, Discussion): 𝓡_m chưa được định nghĩa. Số 0.971 (m tới 1024) không có mô tả thí nghiệm hay mã trong pack. Câu "this reduces to controlling the outer-tile sum" chưa được chứng minh. Nên định nghĩa và công bố mã, hoặc bỏ.
- **m12** (ký hiệu): U_b vừa là tổng block vừa là biến trong coupling. M dùng cho nhiều nghĩa (chặn cỡ block, ‖D‖∞, M_b, M_q, M_k, miền giữa). Δ vừa là khoảng cách Kolmogorov vừa xuất hiện trong Δ_kA. Z_j dễ lẫn với Z ~ N(0,1).
- **m13** (`lit_matrix.md`; `CoreLemmas.lean:226, 252, 262`): Còn nhãn cũ ("Theorem 1", "Theorem 3(i)/(ii)", `lem:R2_kappa1`, `lem:rearrangement_holder`, `lem:tiling_cs_balance`) không có trong bản thảo.
- **m14** (`proof_map.md`; câu AI disclosure): Lean chỉ hình thức hóa Lemma 3.1 (hai bất đẳng thức) và các bước đại số. `Statements.lean` rỗng. Không định lý chính nào được kiểm chứng hình thức, nên đừng để trạng thái "lean-t2" bị hiểu là đã kiểm chứng.

# Typos

Ngoài m1, m2 và m4, tôi không thấy lỗi đánh máy đáng kể. Lưu ý tôi không rà riêng chính tả.

# Verification Summary

**Đã kiểm tra tay, khớp:**
- Lemma 3.1: cả năm miền của (3).
- Lemma 4.1: hằng số 1/36, 192, 3(192)^{1/6}.
- Lemma 4.2, 4.3.
- Theorem 3.2: rearrangement, layer-cake, các hằng số 48, 16 và 8√3·192^{1/12}; cận dưới với Y_r.
- Theorem 3.5: phủ tile, Cauchy–Schwarz cho π√(L₁κ₁)/δ\*, phần đuôi.
- Theorem 3.6: bất đẳng thức làm trơn, cân bằng h = κ̃^{5/8}.
- Theorem 3.8 (i)–(iv).

**Kiểm tra số (script riêng của tôi):**
- 1 + 2∫₀^∞ w x φ = 1.9451967314.
- C₁ trong Lemma 4.3 = 3.15237.
- Tỷ số trong Lemma 3.1 trên 2·10⁶ cặp ngẫu nhiên có min 0.2500.
- Dấu Sheppard (m4).
- Đồng nhất thức zero-bias ở M3, thử với Rademacher.

**Đối chiếu tài liệu:** Mattner Thm 3.2 và Lem 4.5 (arXiv v4); phát biểu L¹ của Goldstein; nhận xét về Senatov (1980) trong Jonas–Mattner (arXiv 2503.06653). Chưa đối chiếu Bikelis (1966), Vallender (1974) và Lieb–Loss với bản gốc.

**Lean:** `rotarWeight_subadditive` và `rotarPrim_lower_bound` khớp Lemma 3.1 (không gồm tính sharp). Các định lý còn lại chỉ là bước đại số. Tôi không biên dịch Lean và không chạy `verify_core_lemmas.py` (mã không có trong pack).

**Thứ tự sửa đề nghị:**
1. M1.
2. m1–m4 (sửa nhanh).
3. M2 (thêm một Proposition).
4. M3.
5. M4.
6. Phần còn lại.
