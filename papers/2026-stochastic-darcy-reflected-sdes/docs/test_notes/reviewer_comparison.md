# Reviewer Comparison (Giai đoạn 7 — Giải mù)

## Thông tin từ tạp chí
- Tạp chí chỉ gửi quyết định **Reject** (desk-reject), **không kèm nhận xét chi tiết của reviewer**.
- Do đó, không có danh sách điểm phản biện từ reviewer thật để đối chiếu từng mục.

## Các phát hiện của harness & vòng phản biện mù (đánh giá độc lập)

| Phát hiện | Nguồn phát hiện | Có phải vấn đề thật không? | Lý do |
| :--- | :--- | :--- | :--- |
| `prop:darcy_1d_exact` (`eq:u_exact_1d`) sai tại $x=0$ trên $[0,L]$ | Blind Reconstruction, Referee A, Referee B, Editor | **Có** | Vi phạm điều kiện biên Neumann $\partial_x u(0,t,\omega)=0$; bỏ sót số hạng âm từ $dL_s^0$. Chỉ đúng trên $(-\infty, L]$. |
| Mâu thuẫn điều kiện biên $\partial D = \Gamma_D \cup \Gamma_N$ | Referee A, B, C, Editor | **Có** | Định nghĩa 3.1 & `thm:neumann_fk` bỏ qua $\Gamma_D$ dù $|\Gamma_D|>0$. |
| Công thức $D_{\mathrm{eff}}(t,H,\omega) = \frac{1}{2}\frac{d}{dt}\mathrm{Var}_{B^H}(X_t^H)$ sai | Referee A, Editor | **Có** | Sai ngay cả cho fOU không phản xạ (thiếu $+k\,\mathrm{Var}_{B^H}(Y_t)$). |
| Mục 7.2 chỉ chạy 1 mẫu quenched ($Y(\omega)=0.8$) dù tiêu đề ghi "Doubly Stochastic Ensemble Mean" | Editor, Referee A | **Có** | Chưa thực sự tính kỳ vọng tổng hợp $\mathbb{E}_\omega[u(\cdot,\omega)]$. |
| `claims_audit.py` báo `prop:darcy_1d_exact` chưa chứng minh nhưng công bố trong abstract | `claims_audit.py`, Referee C | **Có** | Bản thảo không có `\begin{proof}`. |
| `verify_bib.py` báo `berkowitz2006` (`weak`) và `gobet2000` sai năm/tập/trang | `verify_bib.py`, Referee C | **Có** | `gobet2000` thực tế xuất bản năm 2001, vol 5, pp. 261–297. |
| `claims_audit.py` báo `thm:main` dư từ file mẫu `manuscript/sections/03_main_results.tex` | `claims_audit.py` | **Không (báo nhầm do khung mẫu)** | `new_paper.py` tạo sẵn `sections/*.tex` mẫu nên khi nhập bài đơn `main.tex`, audit quét nhầm cả file mẫu. |

## Verdict (Dành cho người dùng tự điền)

*(Để trống để người dùng tự điền)*
