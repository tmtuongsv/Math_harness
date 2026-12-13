# Statement Hash Experiment (Giai đoạn 4)

Thử nghiệm thực hiện trên bản sao `/tmp/mut` (đã xóa sau khi xong). Sổ claims của bài thật không bị đóng dấu.

| # | Thay đổi trên bản sao | Kỳ vọng | Quan sát | Lệch? |
| :--- | :--- | :--- | :--- | :--- |
| M1 | Đổi hằng số `\frac{1}{2}\mathrm{Tr}` thành `\frac{1}{3}\mathrm{Tr}` trong `thm:neumann_fk` | Báo **lỗi** "statement changed" | Báo `ERROR: thm:neumann_fk: statement changed since it was checked (ledger hash c80716d0bc49, now 83a52b7894c5)` | Không |
| M2 | Bỏ giả thiết `with $k(\omega) = ...$ and $\sigma_D = \sqrt{2D_m}$` khỏi `prop:darcy_1d_exact` | Báo **lỗi** | Báo `ERROR: prop:darcy_1d_exact: statement changed since it was checked (ledger hash 5a762f9f2bac, now 56e74077fd86)` | Không |
| M3 | Thêm `% test comment` và khoảng trắng thừa trong `thm:neumann_fk` | **Không** báo gì | Không báo lỗi hash | Không |
| M4 | Đổi văn bản ngoài môi trường định lý (trước dòng 350) | **Không** báo gì | Không báo lỗi hash | Không |
| M5 | Sửa câu sau `thm:neumann_fk` (không đổi phát biểu) | **Không** báo gì | Không báo lỗi hash | Không |
