# Phản biện Research Blueprint (Step 0): k-block dưới truncated Rotar functional

Đối tượng: `external_blueprint_review_pack.md`. Ngày: 23/12/2026.

## 0. Phán quyết

**`Revise Blueprint First`.** Không tìm được lỗi FATAL ở Định lý 1, 2 và 3.1–3.2. Vấn đề lớn nhất là định vị: blueprint bỏ lỡ một hệ quả rất mạnh của Mattner (2024).

## 1. Danh sách vấn đề

| # | Mức | Vấn đề | Cách sửa |
|---|---|---|---|
| M1 | MAJOR | Δ ≲ κ̃^{1/2} (k ≥ 2) suy ra gần như trực tiếp từ Mattner; blueprint không nêu | Thêm hệ quả, đổi headline |
| M2 | MAJOR | Định lý 3.3 không có chứng minh; (iii) có khả năng sinh log | Bổ sung lemma hoặc bỏ (iii) |
| M3 | MAJOR | Định lý 1.3 (Fourier obstruction) không có chứng minh, phát biểu chưa định nghĩa rõ | Hạ xuống Remark |
| M4 | MAJOR | Lattice no-go phát biểu lệch so với điều ví dụ chứng minh được | Phát biểu lại |
| S1 | Lỗi proof, sửa được | Sketch 2: sai chỉ số ở mid-range với l âm | Lấy tổng trên l ≥ 2 và l ≤ −3 |
| S2 | Lỗi proof, sửa được | Sketch 2: “w(u) ≥ 1” ở tail là sai | Tách trường hợp δ* > 1/4 |
| S3 | Lỗi hằng | Sketch 3: bất đẳng thức smoothing với hệ số 1 không đúng nói chung | Dùng C₁, C₂ |
| S4 | Thiếu bước | Sketch 4: thiếu quy tâm, chuẩn hóa và sai số mean/scale | Viết bổ sung |
| m1 | MINOR | ζ_{2,3} và C_gauss chưa định nghĩa | Định nghĩa |
| m2 | MINOR | Hằng 1/6 trong `lem:W_lower_bound` chưa tối ưu | Thử chứng minh 1/4 |

## 2. Các vấn đề MAJOR

### M1. Số mũ 1/2 cho k ≥ 2

Định lý 3.2 của Mattner (arXiv:2210.04060; TPMS 111, 2024):

‖F₁⋆F₂ − H₁⋆H₂‖∞ ≤ ( √(‖H₂‖_Lip · W₁(F₁,H₁)) + √(‖H₁‖_Lip · W₁(F₂,H₂)) )².

**Suy ra hệ quả.**

1. Gộp k ≥ 2 block thành hai nhóm I, II; Hᵢ là CDF Gauss tương ứng, có phương sai ≥ c₀ nên ‖Hᵢ‖_Lip ≤ (2πc₀)^{-1/2}.
2. Với mỗi block, W₁(P_b,Q_b) ≤ C(c₀)√κ_b. Lý do: D_b′ ≥ −L_b cho sup|D_b| ≤ Cκ_b^{1/4}. Tách miền tại |x| = η = κ_b^{1/4}:
   W₁ ≤ 2η·sup|D_b| + η^{-2}κ_b ≤ C√κ_b.
3. W₁ dưới cộng tính qua tích chập, nên W₁ của mỗi nhóm không vượt tổng W₁ của các block.
4. Do đó **Δ(S_m/B_m, Z) ≤ C(k,c₀) · κ̃_blk^{1/2}**.

**Hệ quả cho bài.**

- Số mũ 1/2 sharp ở k = 2. Trên Y_r^{⊗2} có Δ ≍ r² ≍ κ̃^{1/2} (xem kiểm số ở mục 6).
- Chặn κ̃^{k/(3k+1)} trong bản thảo `2026-sharp-rotar-exponents` yếu hơn hẳn với mọi k ≥ 2. Nên sửa trước khi referee phát hiện.
- Định lý 2a không nên làm headline cho Δ. Phần có thể mới là chặn bilinear (κ₁κ₂)^{1/4}. Cần đối chiếu với Lemma 4.5 của Mattner, vốn đã cho dạng √(L₁L₂W₁W₂) khi có thứ tự ngẫu nhiên Pᵢ ≤ Rᵢ.

### M2. Định lý 3.3

- **(i)** Cần phát biểu `lem:gauss_contraction` cho θ₁+θ₂ ≤ 1 (chứng minh hiện tại dùng được), rồi quy nạp theo cỡ block.
- **(ii)** Cần viết rõ phép scale theo Θ_b ≥ c₀; hằng phụ thuộc c₀.
- **(iii)** Sub-block Feller có thể có phương sai Θ_F rất nhỏ. κ₁ không bất biến theo tỉ lệ, và áp Bikelis bậc 3 sau khi chuẩn hóa sinh ra log(1/Θ_F). Cần bất đẳng thức non-uniform mạnh hơn (ví dụ kiểu Nagaev, có phần đuôi riêng cho từng summand), hoặc bỏ (iii).

### M3. Định lý 1.3

“Any Fourier/Plancherel L²-smoothing bound” là một mệnh đề về cả một lớp phương pháp, nhưng lớp đó chưa được định nghĩa và không có sketch. Nên viết thành Remark về một phương pháp cụ thể.

### M4. Lattice no-go

Ví dụ lattice cho W₁ ≍ h và ‖F_{R_k}‖∞ ≍ h, tức tổng bậc theo W₁ không vượt 1. Con số 1/2 theo κ chỉ xuất hiện khi ghép với W₁ ≲ √κ. Cần phát biểu đúng như vậy, và chỉnh lattice để giữ đúng mean 0, phương sai Θ_b.

## 3. Audit từng proof sketch

| Mục | Kết quả |
|---|---|
| `lem:W_lower_bound` | Đúng, kể cả u, v trái dấu và qua mốc 1 |
| Định lý 1 (W₁) | Đúng: support, Hölder, layer-cake, rearrangement, tập con thực sự |
| Định lý 2a | Kết luận đúng, kể cả κ₁ ≪ κ₂; có hai bất đẳng thức sai (S1, S2) |
| Định lý 2b (5/8) | Đúng sau khi sửa hằng smoothing (S3) |
| Gaussian contraction, m = 2 | Đúng, θ₂ triệt tiêu |
| Lyapunov (Bikelis) | Đúng hướng, thiếu bước (S4) |
| C₀ ≥ 1.945197 | Đúng cả lập luận giới hạn lẫn số |

### S1. Mid-range, l âm

Với l = −n, hợp I_{l−1} ∪ I_l ∪ I_{l+1} là [(−n−1)δ*, (−n+2)δ*]. Khoảng cách nhỏ nhất tới 0 là (n−2)δ*, không phải (n−1)δ*. Tại l = −2, w chạm 0.

Đoạn I_{−2} đã nằm trong core |u| ≤ 2δ*. Lấy tổng trên l ≥ 2 và l ≤ −3, ta có

Σ 1/min w = δ*^{-2} ( Σ_{n≥2} (n−1)^{-2} + Σ_{n≥3} (n−2)^{-2} ) = π² / (3δ*²),

nên hằng π trong blueprint vẫn giữ được.

### S2. Tail

Với |l| > 1/δ*, khoảng ba đoạn lân cận có thể vào sâu trong [−1, 1]; khi δ* = 1/2, w có thể bằng 0. Xử lý δ* > 1/4 bằng lập luận tầm thường như trường hợp δ* > 1/2. Khi δ* ≤ 1/4 thì |u| ≥ 1/2, nên w ≥ 1/4. Hằng số thay đổi, số mũ không đổi.

### S3. Smoothing

Thay Δ ≤ ‖(F−Φ)∗γ_h‖∞ + Ch bằng Δ ≤ C₁‖(F−Φ)∗γ_h‖∞ + C₂h.

### S4. Phần Lyapunov

Cần bổ sung:

- Bikelis áp cho Ȳ_j − EȲ_j, chia cho σ̄³.
- σ̄ bị chặn dưới khi L_m đủ nhỏ; khi L_m không nhỏ thì kết luận tầm thường.
- Sai số đổi mean/scale: ∫w(x)|Φ((x−μ̄)/σ̄) − Φ(x)|dx ≤ C(|μ̄| + |1−σ̄²|) ≤ C′L_m.

## 4. Novelty và phản ví dụ

- Không dựng được phản ví dụ cho Định lý 1 và 2 (xét skewed, atomic/lattice, κ₁ ≪ κ₂).
- Phần Δ ở k ≥ 2 với số mũ ≤ 1/2 không còn mới (M1). Mức 5/8 ở k = 4 vượt qua hệ quả đó.
- Chưa thấy tiền lệ cho bão hòa W₁ tại k = 3. Đây là kết quả tra nhanh, chưa rà trường phái Nga trước 1990 và chưa đối chiếu đầy đủ các tài liệu nêu trong prompt.

## 5. Đánh giá Q1 và cách đóng khung

Theo đánh giá chủ quan, bản hiện tại có cửa ở JTP hoặc SPA; EJP/Bernoulli thì yếu. Nên lấy **chuyển pha W₁** làm định lý chính, kèm bảng cho Δ:

| k | Số mũ Δ | Trạng thái |
|---|---|---|
| 1 | 1/4 | Sharp (bài trước) |
| 2 | 1/2 | Sharp (cận trên nhờ Mattner) |
| 3 | trong [1/2, 3/4] | Mở |
| 4 | trong [5/8, 1] | Mở |

**Lemma đáng săn nhất:** ‖F_{R₃}‖∞ ≤ Cκ̃^{3/4}. Nó đóng trọn trường hợp k = 3. Hướng thử: mở rộng kỹ thuật tiling sang F_{R₂} ∗ (P₃−Q₃). Đây là đề xuất, chưa được kiểm chứng.

## 6. Kiểm số đã chạy

- `lem:W_lower_bound`: trên lưới 2401 điểm trong [−6, 6], tỉ số |W(u)−W(v)| / (|u−v|·max(w(u),w(v))) nhỏ nhất ≈ 0.25 (blueprint dùng 1/6). Nếu chứng minh được 1/4 thì hằng 72 giảm còn 48.
- C_gauss = 1.9451967.
- Sharpness k = 2:

| r | Δ(S₂,Z) / r² | κ₁(Y_r,Z) / r⁴ |
|---|---|---|
| 0.2 | 0.604 | 0.912 |
| 0.1 | 0.628 | 0.943 |
| 0.05 | 0.635 | 0.951 |
| 0.025 | 0.636 | 0.953 |

Kiểm số chỉ hỗ trợ, không thay chứng minh.

## 7. Việc nên làm trước khi viết bản thảo

1. Thêm hệ quả Mattner và viết lại phần định vị.
2. Sửa Sketch 2 (S1, S2), sau đó mới formalize Lean phần 2a.
3. Sửa Sketch 3 và 4.
4. Quyết định giữ hay bỏ Định lý 1.3 và 3.3(iii).
