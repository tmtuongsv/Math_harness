# Research Log — Sharp Non-Asymptotic Exponents and Unified Random Rotar Central Limit Theorems

Record hypotheses, symbolic checks, counterexamples, dead ends, and breakthroughs chronologically.

## 2026-12-13 — Project Initialized

- **Goal:** Establish problem setup, assumptions, and notation.
- **Next Steps:** Populate literature matrix in `docs/lit_matrix.md` and formalize Tier 1 statements in `Papers.Y2026SharpRotarExponents.Statements`.

## 2026-12-13 — Promoted from Step 0 Idea (`ideas/2026-sharp-rotar-exponents`)

- Imported blueprint and brainstorming records from `ideas/2026-sharp-rotar-exponents/`.
- See `docs/idea_blueprint.md` and `docs/brainstorm_log.md` for candidate theorems, toy checks, and dead ends.

## Kế hoạch phiên làm việc tới (`2026-sharp-rotar-exponents`)

1. **Chứng minh chi tiết cho `thm:k_block_phase`:** Khép kín phần phân tích nhảy cục bộ--trơn cho số hạng dư $R_k = *_{b=1}^k \tilde{\delta}_b$.
2. **Giải quyết bất đẳng thức cấu trúc $\kappa_1(S_m/B_m) \le C\kappa_m$ cho $m \ge 2$** trong `thm:w1_upper`.
3. **Bổ sung tài liệu nền kinh điển** (Rotar, Zolotarev, Senatov, Bergström) vào `literature/references.bib` và `docs/lit_matrix.md`.


## 2026-12-27 — Cập nhật chuẩn thông tin UFM (Thông báo 2165/TB-ĐHTCM) & Ghi chú bắt buộc cho vòng Revision / Proof

- **Lý do:** Theo Thông báo `2165/TB-ĐHTCM` ngày 12/06/2026 của Trường Đại học Tài chính -- Marketing (áp dụng cho bài nộp từ 01/04/2025 trở đi), bài báo công bố quốc tế phải đáp ứng đủ 3 quy chuẩn để được hỗ trợ kinh phí:
  1. Tên đơn vị chính xác: `Faculty of Data Science, University of Finance -- Marketing, Vietnam` (**tuyệt đối không** ghi tên thành phố `Ho Chi Minh City`, dùng en-dash `--`).
  2. Ghi email `@ufm.edu.vn` (`tmtuong@ufm.edu.vn`) và ORCID (`0000-0002-0495-9388`).
  3. Ghi **nguyên văn** trong mục `Acknowledgement`: `This research is funded by University of Finance -- Marketing.`
- **Đã cập nhật sẵn (2026-12-27):**
  - `papers/2026-sharp-rotar-exponents/manuscript/main.tex` & `main.pdf` (không thay đổi nội dung toán học).
  - `/data/publicPapers/2026-sharp-rotar-exponents/submission/`: cập nhật sẵn `source/main.tex`, `2026-sharp-rotar-exponents.pdf`, `arxiv_2026-sharp-rotar-exponents.tar.gz`, `TPMS/tran_sharp_rotar_exponents.tex` + `.pdf`, và `TPMS/cover_letter_tpms.txt`, đồng thời tạo ghi chú `submission/README.md`.
- **LƯU Ý BẮT BUỘC KHI TẠP CHÍ TPMS PHẢN HỒI:**
  - Bản đã nộp cho TPMS (18/12/2026) và bản arXiv v1 (`arXiv:2612.31053`) **chưa** có 3 cập nhật trên (vẫn còn `Ho Chi Minh City`, chưa có ORCID, chưa có câu tài trợ UFM).
  - Khi nhận được **Major/Minor Revision** hoặc chậm nhất ở bước **Accepted / Galley Proof** của TPMS, **nhất định** nộp kèm bản đã cập nhật đủ 3 mục UFM (đã chuẩn bị sẵn trong `/data/publicPapers/2026-sharp-rotar-exponents/submission/TPMS/`), và kèm ghi chú ngắn trong response letter (*"updated affiliation, ORCID, and institutional funding acknowledgement per university policy"*).
  - Khi cập nhật `v2` trên `arXiv:2612.31053` (cùng lúc revision/accepted), dùng gói mới `arxiv_2026-sharp-rotar-exponents.tar.gz`.
