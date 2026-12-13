# Adaptations made to the original paper to fit the harness

Every change to the source, however small. The original files stay untouched outside the repo.

| # | File | Change (old -> new) | Why the harness needed it | Could the tooling have done it automatically? |
| :--- | :--- | :--- | :--- | :--- |
| 1 | | | | |

### Bảng ánh xạ file (Giai đoạn 1)

| Nguồn (`_inbox/paper_source/`) | Đích (`papers/2026-stochastic-darcy-reflected-sdes/`) | Ghi chú | Máy có thể tự làm không |
| :--- | :--- | :--- | :--- |
| `main_detailed.tex` | `manuscript/main.tex` | Giữ nguyên `\documentclass[preprint,12pt,authoryear]{elsarticle}`, preamble và nội dung. | Có |
| *(không có file `.bib`)* | `literature/references.bib` (giữ mẫu trống) | Bài gốc dùng `\begin{thebibliography}{00}` nội tuyến (dòng 546–629). Chưa tách sang `.bib` ở Giai đoạn 1. | Một phần (cần script trích xuất `thebibliography` nếu muốn dùng `verify_bib.py`) |
| *(không có file hình)* | `manuscript/` | `main.tex` tham chiếu `darcy_numerical_results.pdf` (dòng 490) và `darcy_2d_heatmaps.pdf` (dòng 502) nhưng không có trong `_inbox/paper_source/`. | Không (thiếu file nguồn) |

### Thay đổi ở Giai đoạn 2

- Tách 16 mục `\bibitem` từ `\begin{thebibliography}{00}` trong `manuscript/main.tex` sang `literature/references.bib`, và thay bằng `\bibliography{../literature/references}` (máy tự làm được nếu có parser `\bibitem`).

### Thay đổi ở Giai đoạn 3

- Thêm dòng `% claims: thm:neumann_fk, prop:darcy_1d_exact` vào `\begin{abstract}` trong `manuscript/main.tex` (máy có thể tự làm nếu đọc từ `proof_map.md`).
- Không cần đổi nhãn định lý nào vì cả 2 môi trường đều đã có nhãn đúng chuẩn (`thm:neumann_fk`, `prop:darcy_1d_exact`).
