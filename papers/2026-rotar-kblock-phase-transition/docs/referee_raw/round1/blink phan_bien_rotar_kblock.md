<!-- referee-pack-hash: 239d3fa9c0f04479 -->
<!-- referee-strip-version: 2 -->
<!-- blind-model: Claude Sonnet 5.6 -->

# Báo cáo phản biện: `2026-rotar-kblock-phase-transition`

## 0. Kết luận tổng quát

**Đề nghị: sửa nhỏ về toán (minor revision), nhưng phải sửa rõ phần công bố hình thức hóa Lean nếu bài có dựa vào nó.**

- Tôi không tìm thấy định lý chính nào sai. Các định lý đều tái dựng được, trừ những phần phụ thuộc trích dẫn ngoài (xem mục 0.3).
- Hai hằng số 48 và 8√3·192^{1/12} trong Theorem `thm:W1_kblock_phase` được tái dựng đúng khớp.
- Có lỗi trình bày cần sửa: bất đẳng thức viết ngược chiều, một cận dưới làm tròn lên thành sai, một hệ quả được phát biểu quá mạnh.
- Phần Lean **không hình thức hóa định lý chính nào**. `Statements.lean` rỗng.

### 0.1. Lỗi cần sửa

| # | Mức độ | Vị trí | Vấn đề | Đề xuất |
|---|---|---|---|---|
| E1 | Trung bình | Intro và `rem:fourier_w1_barrier` | Viết κ^{2k/(6k+1)} < κ^{1/3} và κ^{k/(3k+1)} < κ^{1/3}. Với κ∈(0,1), chiều đúng là **>**, vì số mũ nhỏ hơn cho giá trị lớn hơn. | So sánh số mũ: 2k/(6k+1) < 1/3 và k/(3k+1) < 1/3. |
| E2 | Trung bình | Abstract, intro, notation | “C₀ ≥ 1.945197” **sai**. Giá trị đúng của cận là 1.9451967314… < 1.945197. | Dùng “> 1.9451967” như trong định lý. |
| E3 | Trung bình | Abstract, `prop:lattice_nogo` | Họ lattice chỉ loại γ>1 cho cận dạng W₁^γ. Trên chính họ này W₁ ≍ κ ≍ h, không phải κ^{1/2}. Vì vậy nó không chứng tỏ số mũ Δ theo κ̃ bị chặn bởi 1/2. | Ghi rõ đây là giới hạn của **phương pháp** ghép “cận chỉ theo W₁” với W₁ ≲ κ^{1/2}. Nêu rõ lớp hàm bị loại. |
| E4 | Nhẹ | `rem:fourier_w1_barrier` | “cannot be replicated” mạnh hơn điều được lập luận. Chỉ một sơ đồ làm trơn được phân tích. | “this smoothing scheme yields only…” |
| E5 | Nhẹ | `prop:mattner_baseline` | Mệnh đề suy ra trực tiếp từ `thm:k2_bilinear_key` cộng các số hạng tập con thực sự, không cần Mattner. | Thêm nhận xét này. Nó giảm phụ thuộc vào trích dẫn ngoài. |
| E6 | Nhẹ | Notation | Nhắc tới Lemma `R2_kappa1` nhưng không có lemma này trong gói. | Đổi hoặc xóa tham chiếu. |

### 0.2. Gợi ý làm mạnh bài

- `thm:subadditivity` (i): phần dư μ₁∗μ₂ có chứng minh ngắn với hằng số tường minh: ∫w|F_{μ₁∗μ₂}| ≤ 16(κ₁+κ₂). Chứng minh nằm ở mục 2.
- `thm:k2_bilinear_key`: nên nhấn mạnh rằng **không thể** có cận C√min(κ₁,κ₂). Phản ví dụ nằm ở mục 2. Nó cho thấy dạng trung bình nhân không chỉ là hệ quả của một cận theo min mạnh hơn.

### 0.3. Giới hạn của lần phản biện này

- **Không còn mù theo tầng.** Tôi nhận cả ba gói cùng lúc. Ghi chú Tier 0 không độc lập với Tier 1, và phần Lean không được dịch ngược trong điều kiện chưa đọc `.tex`. Nếu quy trình đòi hỏi độc lập, hãy chạy mỗi gói trong một phiên riêng.
- **Gói bị rò rỉ thông tin.** `main.tex` còn tên và đơn vị tác giả. Intro và notation còn gợi ý phương pháp chứng minh (rearrangement, tiling, Bikelis).
- **Gói Tier 0 thiếu định nghĩa.** `02_setup.tex` chỉ còn Assumption; Y_j, G_j, κ_b, R_k chỉ có trong bảng ký hiệu.
- **Chưa biên dịch Lean.** `SharedProb` không kèm mã nguồn và kết quả `#print axioms` không có.
- **Chưa đối chiếu tài liệu gốc.** Mattner Thm. 3.2 và Bikelis Thm. 1 được dùng theo nội dung tôi nhớ hoặc theo mô tả trong bài. Tôi cũng không đánh giá tính mới so với tài liệu.
- **Kiểm tra số** (Python, mẫu ngẫu nhiên hoặc lưới, không phải chứng minh): hằng số ở (iv), hai hằng số 2 và 1/4 của `lem:W_lower_bound`, và cận dùng hằng số 192.

---

## 1. Tier 0: chỉ định nghĩa và định lý chính

Các chứng minh chi tiết nằm ở mục 2.

- **Theorem `thm:W1_kblock_phase`:**
  - Strategy: coupling phân vị, sai phân bậc k, sắp xếp lại; cận dưới bằng Y_r và Rademacher.
  - Hidden assumptions: các coupling độc lập giữa các khối; κ_b ≤ Θ_b ≤ 1; L_b ≤ (2πc₀)^{-1/2}.
  - Stuck at: nếu chỉ có Tier 0, bước khó là tránh thừa số log khi k=3.
  - Confidence: high
  - Suspected false / too strong: no
- **Theorem `thm:k2_bilinear_key`:**
  - Strategy: lát khoảng đều, kết hợp D₁' ≥ −q₁.
  - Hidden assumptions: WLOG κ₁ ≤ κ₂; xử lý riêng các ô gần gốc.
  - Stuck at: none
  - Confidence: high
  - Suspected false / too strong: no
- **Theorem `thm:k4_kolmogorov`:**
  - Strategy: ‖F_{R₃}‖_{L¹} ≲ κ̃, rồi làm trơn Gauss với khối thứ tư.
  - Hidden assumptions: bất đẳng thức làm trơn áp cho F_S − Φ, không áp cho F_{R₄} (hàm có dấu).
  - Stuck at: none, khi đã có cận cho R₃
  - Confidence: high
  - Suspected false / too strong: no
- **Theorem `thm:subadditivity`:**
  - Strategy: phân tích Bergström, cắt cụt cộng Bikelis, ví dụ SkewBern.
  - Hidden assumptions: Y₁, Y₂ và các Gauss độc lập; trong (iii)(b) hằng số đổi thang phụ thuộc c₀.
  - Stuck at: none
  - Confidence: high
  - Suspected false / too strong: no (lưu ý E2 ở abstract)

---

## 2. Tier 1: tái dựng chi tiết

Ký hiệu: μ_b = P_b − Q_b, D_b = F_{μ_b}.

- **Lemma `lem:W_lower_bound`:**
  - Strategy: chia trường hợp theo |x| ≤ 1 hay > 1. Với W, giả sử |v| ≤ u rồi dùng phân tích thành tổng bình phương.
  - Hidden assumptions: none. w không lồi tại |x|=1 nên không dùng được lập luận lồi cho hằng số 2.
  - Stuck at: none
  - Confidence: high
  - Suspected false / too strong: no. Đẳng thức: w(2x)=4x²; tại v=−u/2 cả hai vế bằng 3u³/8.

- **Lemma `lem:one_sided_lip`:**
  - Strategy (i): D' ≥ −q theo nghĩa phân bố. Nếu D(x₀)=M>0 thì đi sang phải; nếu D(x₀)=−M thì đi sang trái. Từ đó A ≥ (M/2)·min(M/(2L_I), δ).
  - Strategy (ii): trên đoạn dài h=M/L, giữ nửa đầu (D ≥ M/2) và dùng min_{x₀}∫_{x₀}^{x₀+h/2}w = h³/96 (vì h ≤ √(2π)). Được κ ≥ Mh³/192, đúng hằng số 192. Sau đó W₁ ≤ 2εM + κ/ε² với ε ≤ 1.
  - Hidden assumptions: ε = (κ/M)^{1/3} ≤ 1. **Cận đuôi κ/ε² chỉ đúng khi ε ≤ 1**; trường hợp κ>M lấy ε=1. Supremum có thể không đạt nên cần xấp xỉ.
  - Stuck at: none
  - Confidence: high
  - Suspected false / too strong: no

- **Lemma `lem:proper_subsets`:**
  - Strategy: D_b có ∫D=0 và ∫yD=0. Khai triển Taylor q(x−y) − q(x) + yq'(x), phần dư được chặn bởi w(y). Các thừa số μ còn lại có biến phân toàn phần ≤ 2.
  - Hidden assumptions: phương sai của γ_{A^c} ≥ c₀.
  - Stuck at: none
  - Confidence: high
  - Suspected false / too strong: no

- **Lemma `lem:gauss_contraction`:**
  - Strategy: đặt s=√θ₂. Với |y|<s, dùng phần dư Taylor bậc hai: ∫w|rem| ≤ Cy². Với |y|≥s, chặn từng số hạng bằng Cw(y).
  - Hidden assumptions: θ₂ ≤ 1. Chỉ dùng w(x+y) ≤ 2(w(x)+w(y)) là **chưa đủ**, vì còn lại θ₂‖D₁‖₁, không tuyến tính theo κ₁.
  - Stuck at: none
  - Confidence: high
  - Suspected false / too strong: no

- **Theorem `thm:W1_kblock_phase`:**
  - Strategy:
    1. k=1 là `lem:one_sided_lip` (ii).
    2. F_{R_k}(x) = E[Δ_k], với (U_b,V_b) là coupling phân vị. Do đó ‖F_{R₂}‖₁ ≤ 2E min|δ_b| và ‖F_{R₃}‖₁ ≤ 4E min|δ_b|.
    3. κ_b = E|W(U_b)−W(V_b)| ≥ ¼E[|δ_b|w(V_b)]. Hardy–Littlewood ngược cho ∫₀¹f_b(s)s²ds ≤ 4M_bκ_b, với M_b = max(4L_b²,1).
    4. Đặt s_b(t)=P(|δ_b|>t). Khi đó E min = ∫∏s_b ≤ ∏(∫s_b³)^{1/3} và ∫s_b³ = 3∫f_bs². Suy ra E min ≤ 12∏(M_bκ_b)^{1/3}, tức hằng số **48**.
    5. k=2: E min ≤ ∏(2∫f_bs)^{1/2}, và ∫fs ≤ (∫fs²)^{1/2}(∫f)^{1/2} với ∫f = W₁. Ra đúng **8√3·192^{1/12}**.
    6. k≥4: nhân thêm ‖μ_b‖_TV ≤ 2. Ghép với `lem:proper_subsets` và κ̃ ≤ 1.
    7. Cận dưới: với Y_r, D ≍ r trên bề rộng r, nên κ≍r⁴; μ^{∗k} cho W₁≍r^{k+1}. Số hạng tập con thực sự là O(r⁵), không lấn át khi k≤3. Rademacher cho W₁≍κ̃≍m^{-1/2}.
  - Hidden assumptions: κ_b ≤ Θ_b ≤ 1; các coupling độc lập.
  - Stuck at: none
  - Cạm bẫy nên ghi trong bài: cách Hölder trực tiếp E|δ|^{1/3} ≲ κ^{1/3} không dùng được, vì E w(V)^{-1/2} = ∞. Phải dùng Hölder trên hàm sống sót như bước 4.
  - Confidence: high
  - Suspected false / too strong: no. Với k≥4, Y_r chỉ cho r⁵, nên việc dùng Rademacher ở đó là cần thiết và bài đã phát biểu đúng.

- **Remark `rem:fourier_w1_barrier`** (không bắt buộc):
  - Strategy: cân bằng h với κ^k h^{-(6k−1)/2} cho h=κ^{2k/(6k+1)}. Phép tính đúng.
  - Suspected false / too strong: yes, ở chiều bất đẳng thức (E1) và cách diễn đạt (E4).

- **Proposition `prop:mattner_baseline`:**
  - Strategy: theo Mattner, hoặc trực tiếp ‖F_{R_k}‖_∞ ≤ 2^{k−2}‖F_{R₂}‖_∞ ≤ C(κ₁κ₂)^{1/4} ≤ Cκ̃^{1/2}.
  - Hidden assumptions: κ̃ ≤ 1.
  - Stuck at: none theo đường trực tiếp; đường qua Mattner chưa đối chiếu nguồn.
  - Confidence: high
  - Suspected false / too strong: no. Tính sắc ở k=2: Y_r^{⊗2} cho Δ≍r²=κ^{1/2}.

- **Theorem `thm:k2_bilinear_key`:**
  - Strategy: F_{R₂}(x)=∫D₁(x−y)μ₂(dy). Giả sử κ₁≤κ₂, chia thành các ô dài δ=κ₂^{1/4} theo biến x−y. Mỗi ô có |μ₂| ≤ 2L₂δ+2‖D₂‖_∞ ≲ κ₂^{1/4}.
    - Các ô gần gốc (số lượng hữu hạn): sup|D₁| ≲ κ₁^{1/4}. Đóng góp ≲ (κ₁κ₂)^{1/4}.
    - Các ô xa: `lem:one_sided_lip` (i) cùng Cauchy–Schwarz có trọng w cho Σ sup|D₁| ≲ √κ₁/δ. Đóng góp ≲ √κ₁ ≤ (κ₁κ₂)^{1/4}.
  - Hidden assumptions: đối xứng để WLOG κ₁≤κ₂; δ≤1; độ chồng lấp của I_± bị chặn; đuôi Gauss của L_I khi |x|>1.
  - Stuck at: none
  - Confidence: high
  - Suspected false / too strong: no
  - **Cảnh báo cho phần chứng minh trong bản thảo:** không thể chặn toàn bộ F_{R₂} bằng C√κ₁. Phản ví dụ: P₁ = luật của √Θ₁·Y_r, P₂ = Rademacher ±√Θ₂. Khi đó κ₂≍1 còn ‖F_{R₂}‖_∞ ≍ r ≍ κ₁^{1/4} ≫ κ₁^{1/2}. Hãy kiểm tra rằng các ô gần gốc được xử lý riêng.

- **Theorem `thm:k4_kolmogorov`:**
  - Strategy: Δ ≤ C‖(F_S−Φ)∗q_h‖_∞ + Ch. Các số hạng tập con thực sự ≲ κ̃. Còn ‖F_{R₄}∗q_h‖_∞ ≤ ‖F_{R₃}‖₁·‖D₄∗q_h'‖_∞ ≲ κ̃·κ̃^{1/4}/h. Lấy h=κ̃^{5/8}.
  - Hidden assumptions: F_S đơn điệu và Φ Lipschitz.
  - Stuck at: none
  - Confidence: high
  - Suspected false / too strong: no

- **Proposition `prop:lattice_nogo`:**
  - Strategy: Gauss rời rạc trên hℤ, chỉnh phương sai. Poisson cho W₁≍h. Trong R_k chỉ P^{∗k} có nguyên tử (cỡ h), nên ‖F_{R_k}‖_∞ ≥ một nửa bước nhảy. Berry–Esseen lattice cho cận trên O(h).
  - Hidden assumptions: chỉnh được đồng thời trung bình và phương sai mà vẫn giữ P_b≥0.
  - Stuck at: none
  - Confidence: high cho phần chính
  - Suspected false / too strong: yes, ở mệnh đề “Consequently…” về việc ghép (E3).

- **Theorem `thm:subadditivity`:**
  - Strategy (i): P₁∗P₂ − Q₁∗Q₂ = μ₁∗Q₂ + Q₁∗μ₂ + μ₁∗μ₂. Hai số hạng đầu theo `lem:gauss_contraction`. Với số hạng cuối, giả sử |δ₁| ≤ |δ₂| và đặt M_j = w(U_j)∨w(V_j):
    - ∫w|Δ₂| ≤ 4|δ_min|(M₁+M₂) ≤ 4(|δ₁|M₁+|δ₂|M₂);
    - E[|δ_j|M_j] ≤ 4κ_j;
    - tổng ≤ 16(κ₁+κ₂), không cần cận dưới nào cho θ.
  - Strategy (ii): đặt ε = κ̃_m+Σθ_j^{3/2}. Nếu ε≥ε₀ thì hiển nhiên, vì vế trái ≤1. Nếu ε nhỏ:
    - cắt tại |Y_j|≤1 và định tâm: T_j;
    - E[Y_j²1_{|Y_j|>1}] và E[|Y_j|³1_{|Y_j|≤1}] đều ≲ κ_j+θ_j^{3/2};
    - áp Bikelis cho ΣT_j, rồi ∫|x|(1+|x|)^{-3}dx<∞;
    - số hạng chéo E|S−S'||S'| phải xử lý bằng leave-one-out. Cauchy–Schwarz chỉ cho √ε.
  - Strategy (iii): (a) lặp (i); (b) áp (ii) cho khối chuẩn hóa, đổi thang với hằng số phụ thuộc c₀; (c) ghép (a) và (b) bằng (i).
  - Strategy (iv): Y₁'=√ε·SkewBern(q), ghép với Gauss phương sai 1−ε. Cho q→0 rồi ε→0: κ₁≈ε/2; tử số ≈ ε/2 (phần đuôi xa) + ε∫₀^∞wxφ. Tỷ số → 1+2∫₀^∞wxφ. Phần ζ_{2,3}: thay g' bằng g'(x)−g'(0)−g''(0)x, bị chặn bởi 2w(x).
  - Hidden assumptions: độc lập; E g(U) hữu hạn nhờ moment bậc hai.
  - Stuck at: none
  - Confidence: high
  - Suspected false / too strong: no. Trong (iv), Y₁ và Y₂ bị đổi vai so với định nghĩa C_gauss; nên thống nhất.

---

## 3. Dịch ngược Lean

**Định nghĩa.**
- `rotarWeight x`: bằng x² nếu |x|≤1, ngược lại |x|.
- `rotarPrim x`: hàm lẻ, bằng x³/3 trên [0,1] và x²/2−1/6 khi x>1.
- Hai hàm khớp w và W của bài. Không có khai báo nào chứng minh `rotarPrim` là tích phân của `rotarWeight`.

**Chung cho mọi khai báo.** Mọi biến thuộc ℝ; không có giả thiết typeclass ẩn; không có ép kiểu ℕ→ℝ. Không thấy `sorry` hay `axiom` trong văn bản. Tiên đề thực tế chưa được kiểm chứng. Bổ đề `private rotarPrim_lower_bound_canon` không thuộc giao diện công khai.

- **Lean declaration `rotarWeight_nonneg`:**
  - Quantifiers & domains: ∀x∈ℝ.
  - Hypotheses: none.
  - Conclusion: 0 ≤ w(x).
  - Coercions / junk-value risks: none.
  - Vacuity witness: x=0.
  - Axioms / sorry: không thấy sorry.
- **Lean declaration `rotarWeight_neg`:**
  - Quantifiers & domains: ∀x.
  - Hypotheses: none.
  - Conclusion: w(−x)=w(x).
  - Coercions / junk-value risks: none.
  - Vacuity witness: x=1.
  - Axioms / sorry: không thấy sorry.
- **Lean declaration `rotarWeight_abs`:**
  - Quantifiers & domains: ∀x.
  - Hypotheses: none.
  - Conclusion: w(|x|)=w(x).
  - Coercions / junk-value risks: none.
  - Vacuity witness: x=−2.
  - Axioms / sorry: không thấy sorry.
- **Lean declaration `rotarWeight_mono`:**
  - Quantifiers & domains: ∀x y.
  - Hypotheses: 0≤x, x≤y.
  - Conclusion: w(x) ≤ w(y).
  - Coercions / junk-value risks: none.
  - Vacuity witness: x=0, y=1.
  - Axioms / sorry: không thấy sorry.
- **Lean declaration `rotarWeight_subadditive`:**
  - Quantifiers & domains: ∀x y.
  - Hypotheses: none.
  - Conclusion: w(x+y) ≤ 2(w(x)+w(y)).
  - Coercions / junk-value risks: none. Tính sắc của hằng số 2 **không** được hình thức hóa.
  - Vacuity witness: x=y=1/2 (đạt đẳng thức).
  - Axioms / sorry: không thấy sorry.
- **Lean declaration `rotarPrim_neg`:**
  - Quantifiers & domains: ∀x.
  - Hypotheses: none.
  - Conclusion: W(−x)=−W(x).
  - Coercions / junk-value risks: none.
  - Vacuity witness: x=1.
  - Axioms / sorry: không thấy sorry.
- **Lean declaration `rotarPrim_lower_bound`:**
  - Quantifiers & domains: ∀u v.
  - Hypotheses: none.
  - Conclusion: ¼|u−v|·max(w u, w v) ≤ |W u − W v|.
  - Coercions / junk-value risks: none. Trường hợp đẳng thức không được hình thức hóa.
  - Vacuity witness: u=1, v=−1/2.
  - Axioms / sorry: không thấy sorry.
- **Lean declaration `one_sided_lip_peak_bound`:**
  - Quantifiers & domains: M, L, δ, A ∈ ℝ.
  - Hypotheses: M≥0, L>0, δ>0, A≥0, (M/2)·min(M/(2L),δ) ≤ A.
  - Conclusion: M ≤ √(4LA)+(2/δ)A.
  - Coercions / junk-value risks: các mẫu số đều dương.
  - Vacuity witness: M=1, L=1, δ=1, A=1/4.
  - Axioms / sorry: không thấy sorry.
  - Ghi chú: đây chỉ là đại số. Bất đẳng thức diện tích (nội dung giải tích của `lem:one_sided_lip`) được **giả thiết**.
- **Lean declaration `w1_from_kappa1_balance`:**
  - Quantifiers & domains: W₁, D, κ ∈ ℝ.
  - Hypotheses: D>0, κ>0, **∀ε>0**: W₁ ≤ 2εD+κ/ε².
  - Conclusion: W₁ ≤ 3D^{2/3}κ^{1/3}.
  - Coercions / junk-value risks: `rpow` với cơ số dương, an toàn.
  - Vacuity witness: W₁=0, D=1, κ=1.
  - Axioms / sorry: không thấy sorry.
  - **Lệch so với bài:** trong ứng dụng, cận này chỉ có với ε≤1. Khi ε>1 đuôi chỉ bị chặn bởi κ/ε, nên nói chung không cung cấp được giả thiết ∀ε>0. Nhánh max(…,κ) cũng thiếu. Nên đổi giả thiết thành 0<ε≤1, thêm κ≤D, và chứng minh riêng trường hợp κ>D.
- **Lean declaration `k2_rearrangement_exponent`:**
  - Quantifiers & domains: M, N, c₁, c₂, κ ∈ ℝ.
  - Hypotheses: N, c₁, c₂, κ ≥ 0; M ≤ c₁κ^{1/2}; N ≤ c₂κ.
  - Conclusion: 2√(MN) ≤ 2√(c₁c₂)κ^{3/4}.
  - Coercions / junk-value risks: M có thể âm, khi đó `sqrt` của số âm trả 0. Kết luận vẫn đúng.
  - Vacuity witness: tất cả bằng 1.
  - Axioms / sorry: không thấy sorry.
  - Ghi chú: tên gợi ý sắp xếp lại nhưng nội dung không có sắp xếp lại.
- **Lean declaration `k4_smoothing_balance`:**
  - Quantifiers & domains: C₁, C₂, κ ∈ ℝ.
  - Hypotheses: κ>0.
  - Conclusion: C₁κ^{5/4}/κ^{5/8}+C₂κ^{5/8} = (C₁+C₂)κ^{5/8}.
  - Coercions / junk-value risks: mẫu số dương.
  - Vacuity witness: C₁=C₂=κ=1.
  - Axioms / sorry: không thấy sorry.
  - Ghi chú: đồng nhất thức lũy thừa; không có bất đẳng thức làm trơn.
- **Lean declaration `tiling_delta_cancel`:**
  - Quantifiers & domains: L₁, L₂, κ₁, κ₂, δ ∈ ℝ.
  - Hypotheses: L₁, L₂, κ₁ ≥ 0; κ₁≤κ₂; δ>0.
  - Conclusion: 6(L₂δ)(π√(L₁κ₁)/δ) ≤ 6πL₂√L₁(κ₁κ₂)^{1/4}.
  - Coercions / junk-value risks: an toàn.
  - Vacuity witness: tất cả bằng 1 (đạt đẳng thức).
  - Axioms / sorry: không thấy sorry.
  - Ghi chú: chỉ ứng với đóng góp kiểu “ô xa”. Không bao gồm ô gần gốc, nên không chứng nhận `thm:k2_bilinear_key`.

### 3.1. Độ phủ hình thức hóa

| Phát biểu trong bài | Trạng thái Lean |
|---|---|
| `lem:W_lower_bound` (hai bất đẳng thức) | Có đầy đủ, trừ tính sắc |
| `lem:one_sided_lip` | Chỉ bước đại số |
| `thm:W1_kblock_phase`, `thm:k2_bilinear_key`, `thm:k4_kolmogorov` | Chỉ vài đồng nhất thức hoặc bất đẳng thức số mũ |
| `thm:subadditivity`, các mệnh đề và lemma còn lại | Không có |

Nếu bài nhắc tới “proof-checking files”, cần nói rõ chúng chỉ kiểm tra các bất đẳng thức trọng số và đại số phụ trợ.
