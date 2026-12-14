# Nhật ký Làm việc Dự án (Phiên Hiện Hành)

Tệp này tự động lưu vết 5–7 phiên làm việc gần nhất để tối ưu hóa bộ nhớ ngữ cảnh.  
*Tác giả cấu hình:* T.M.Tường & Antigravity

---

## [2026-12-14 20:28] Hoàn thiện kiểm chứng thực tế harness v2, cấu hình thông tin tác giả và đưa `2026-sharp-rotar-exponents` qua `release_gate`

- **Môi trường:** Linux — nhánh `main` (`/mnt/data/Harness/Math_harness`)
- **Tệp liên quan:** [HARNESS_CHANGELOG.md](file:///mnt/data/Harness/Math_harness/HARNESS_CHANGELOG.md), [pre_tool_guard.py](file:///mnt/data/Harness/Math_harness/.agents/hooks/pre_tool_guard.py), [integrity.py](file:///mnt/data/Harness/Math_harness/shared/scripts/integrity.py), [HUONG_DAN_VAN_HANH.md](file:///mnt/data/Harness/Math_harness/HUONG_DAN_VAN_HANH.md), [main.tex](file:///mnt/data/Harness/Math_harness/shared/templates/paper_template/manuscript/main.tex), [main.tex](file:///mnt/data/Harness/Math_harness/papers/2026-sharp-rotar-exponents/manuscript/main.tex), [04_proofs.tex](file:///mnt/data/Harness/Math_harness/papers/2026-sharp-rotar-exponents/manuscript/sections/04_proofs.tex), [verify_rotar_upper.py](file:///mnt/data/Harness/Math_harness/papers/2026-sharp-rotar-exponents/code/python/verify_rotar_upper.py), [referee_report.md](file:///mnt/data/Harness/Math_harness/papers/2026-sharp-rotar-exponents/docs/referee_report.md), [CoreLemmas.lean](file:///home/tmt/lean_workspace/Papers/Y2026SharpRotarExponents/CoreLemmas.lean)
- **Mục tiêu phiên:** Gộp chọn lọc phần còn thiếu của bản vá v2, kiểm chứng thực tế các hook trên Antigravity runtime (Bước 6), chạy bộ test đã cô lập (`27/27` và `53/53`), chuyển đổi và phản biện chéo đa họ mô hình cho bài `2026-sharp-rotar-exponents`, lưu thông tin tác giả mặc định và đẩy lên GitHub.
- **Nội dung đã hoàn thành:**

  - Gộp chọn lọc `HARNESS_CHANGELOG.md`, mục 7 của `AGENTS.md`, `INCLUDE` trong `integrity.py`, `.agents/hook_payloads.jsonl` trong `.gitignore`; nâng `pre_tool_guard.py` từ `ask` sang `force_ask`; bổ sung Mục 6 hướng dẫn chuyển máy Linux vào `HUONG_DAN_VAN_HANH.md` và dọn sạch `tmp/`.
  - Kiểm chứng thực tế trên Antigravity runtime: xác nhận `Stop` hook + `integrity.py` và bộ đếm `continuationActive` (`attempt 1/3 -> 2/3 -> 3/3 -> nhả stop`) khớp 100%, xác nhận payload `PreToolUse` dùng đúng `toolCall.name` (`edit_file`/`write_file`) và `toolCall.args.Path`; bộ test mới đạt **27/27** và **53/53**.
  - Áp harness v2 và chạy phản biện chéo 3 họ mô hình độc lập (**Gemini** 5 tác nhân, **Claude Sonnet 5.5**, **ChatGPT / GPT-6**) cho `2026-sharp-rotar-exponents`: sửa lỗi cắt đuôi $\kappa_m \to \tilde{\kappa}_m$, thay chứng minh gãy Case 2 của `thm:w1_upper` bằng chứng minh tự chứa (Cantelli $u=1/x$ + cận giải tích $\frac{1}{2}+\frac{1}{4\pi}$ + `lem:triangle_weight` 4 trường hợp + cắt mượt $(1-x^2/\rho^2)_+$ cho $C_{W_1} \approx 2.6394 \le \sqrt{8}$), chuẩn hóa minimax trên $(0, 1]$ với $c_1, c_3$ đồng nhất, hạ `thm:k_block_phase` thành `conj:k_block_phase`, thêm bảng so sánh Rotar–Zolotarev–Ross (`Table 1`), bổ sung `verify_rotar_upper.py` (`10/10 ALL PASS`), cập nhật 5 bổ đề đại số trong `CoreLemmas.lean` (`sorry=0`), và xác thực `6/6` mục BibTeX qua Crossref.
  - Lưu thông tin tác giả mặc định (`Tran Manh Tuong`, `Faculty of Data Science, University of Finance - Marketing, Ho Chi Minh City, Vietnam`, `tmtuong@ufm.edu.vn`) vào `papers/2026-sharp-rotar-exponents/manuscript/main.tex` và `shared/templates/paper_template/manuscript/main.tex`, chốt `.agents/integrity.json` (50 tệp) và đạt **`Release gate PASSED`** cho `2026-sharp-rotar-exponents` (hash `0a5edde07d9fed7a`, `latex=fresh lean=fresh referee=fresh`).

- **Tồn đọng & Bước tiếp theo:**

  - Khi sẵn sàng nộp hoặc phát hành công khai `2026-sharp-rotar-exponents`, chạy `release_gate.py --paper 2026-sharp-rotar-exponents --export` để dựng gói trong `/mnt/data/publicPapers/2026-sharp-rotar-exponents/`.
  - Khi mở lại các bài cũ (`2026-random-rotar-trotter`, `2026-stochastic-darcy-reflected-sdes`), chạy `claims_audit.py --paper <slug> --sync-hashes` để chuyển sang v2.

## [2026-12-14 07:49] Nâng cấp harness v2 toàn diện, đồng bộ `SPEC.md` và bổ sung `referee_pack.py` cho phản biện đa họ mô hình

- **Môi trường:** Linux — nhánh `main` (`/mnt/data/Harness/Math_harness`)
- **Tệp liên quan:** [stop_gate.py](file:///mnt/data/Harness/Math_harness/.agents/hooks/stop_gate.py), [post_edit_verify.py](file:///mnt/data/Harness/Math_harness/.agents/hooks/post_edit_verify.py), [pre_tool_guard.py](file:///mnt/data/Harness/Math_harness/.agents/hooks/pre_tool_guard.py), [hooks.json](file:///mnt/data/Harness/Math_harness/.agents/hooks.json), [integrity.py](file:///mnt/data/Harness/Math_harness/shared/scripts/integrity.py), [release_gate.py](file:///mnt/data/Harness/Math_harness/shared/scripts/release_gate.py), [referee_pack.py](file:///mnt/data/Harness/Math_harness/shared/scripts/referee_pack.py), [claims_audit.py](file:///mnt/data/Harness/Math_harness/shared/scripts/claims_audit.py), [paper_state.py](file:///mnt/data/Harness/Math_harness/shared/scripts/paper_state.py), [SPEC.md](file:///mnt/data/Harness/Math_harness/SPEC.md), [HUONG_DAN_VAN_HANH.md](file:///mnt/data/Harness/Math_harness/HUONG_DAN_VAN_HANH.md), [AGENTS.md](file:///mnt/data/Harness/Math_harness/AGENTS.md)
- **Mục tiêu phiên:** Rà soát và áp dụng bản vá harness v2 giải quyết toàn bộ các lỗi hồi quy và lỗ hổng kiểm chứng, đồng bộ đặc tả `SPEC.md` với code thực tế, bổ sung cơ chế xuất/nhập gói phản biện chéo sang model ngoài (`referee_pack.py`), dọn `tmp/`, lưu nhật ký và đẩy lên GitHub.
- **Nội dung đã hoàn thành:**

  - Áp dụng bản vá `v2_cumulative` lên 21 tệp hạ tầng (sửa lỗi hồi quy cổng Lean khi git sạch bằng `active_papers` + `lean_modified_since_check`; thêm `Context hash` phủ định nghĩa/giả thiết/`% ctx:start..end`/macro; per-claim referee fingerprint; ngân sách chặn 3 lần ở `stop_gate.py`; `integrity.py` + `.agents/integrity.json` chống sửa lén hạ tầng; `release_gate.py` tự động hóa cổng nộp bài; `verify_bib.py` lọc `and others` và so `volume`/trang đầu; `run_py_check.py` cấm script không có `assert`/`raise`/`exit` và thêm timeout; tái dùng `parse_ledger` + `lean_claim_problems` trong cả `lean_audit.py` và `claims_audit.py`). Kiểm thử đạt **80/80** (`verify_patches.py` 27/27, `verify_patches_2.py` 53/53).
  - Phát hiện và sửa lệch timeout trong [hooks.json](file:///mnt/data/Harness/Math_harness/.agents/hooks.json) (nâng `math-stop-gate` từ `10s` lên `30s`), đồng bộ toàn bộ [SPEC.md](file:///mnt/data/Harness/Math_harness/SPEC.md), [HUONG_DAN_VAN_HANH.md](file:///mnt/data/Harness/Math_harness/HUONG_DAN_VAN_HANH.md) (giữ link `SPEC.md`, cập nhật 14 script) và dọn [.gitignore](file:///mnt/data/Harness/Math_harness/.gitignore).
  - Xây dựng [referee_pack.py](file:///mnt/data/Harness/Math_harness/shared/scripts/referee_pack.py) (`--export [--include-lean]` xuất `01_full_review_pack.md` đánh số dòng + `02_blind_reconstruction_pack.md` tự động cắt chứng minh + PDF; `--import` đối chiếu `manuscript_hash`, kiểm rubric và gộp vào `docs/referee_report.md`), cập nhật [adversarial-referee/SKILL.md](file:///mnt/data/Harness/Math_harness/.agents/skills/adversarial-referee/SKILL.md) và kiểm thử round-trip thành công trên `2026-sharp-rotar-exponents`.
  - Cập nhật bản kê toàn vẹn `.agents/integrity.json` (49 tệp khớp 100%), dọn sạch `tmp/`, lưu trữ 2 phiên ngày `2026-12-08` sang [2026-12_nhat_ky.md](file:///mnt/data/Harness/Math_harness/00_nhật%20ký%20làm%20việc/2026-12_nhat_ky.md), commit và push lên `origin/main`.

- **Tồn đọng & Bước tiếp theo:**

  - Chuyển sang sử dụng thực chiến trên các bài báo (`2026-sharp-rotar-exponents`, `2026-stochastic-darcy-reflected-sdes`); khi mở lại từng bài cũ, chạy `claims_audit.py --paper <slug> --sync-hashes` để bổ sung cột `Context hash`.
  - Dùng `referee_pack.py --paper 2026-sharp-rotar-exponents --export --include-lean` khi muốn gửi phản biện chéo sang model khác họ.

## [2026-12-12 12:19] Lập hướng dẫn di chuyển harness sang máy Ubuntu mới, đồng bộ GitHub và lưu nhật ký

- **Môi trường:** Linux — nhánh `main` (`/mnt/data/Harness/Math_harness`)
- **Tệp liên quan:** [pyproject.toml](file:///mnt/data/Harness/Math_harness/pyproject.toml), [hooks.json](file:///mnt/data/Harness/Math_harness/.agents/hooks.json), [AGENTS.md](file:///mnt/data/Harness/Math_harness/AGENTS.md), [lakefile.toml](file:///home/tmt/lean_workspace/lakefile.toml), [00_nhat_ky_hien_hanh.md](file:///mnt/data/Harness/Math_harness/00_nhật%20ký%20làm%20việc/00_nhat_ky_hien_hanh.md), [2026-12_nhat_ky.md](file:///mnt/data/Harness/Math_harness/00_nhật%20ký%20làm%20việc/2026-12_nhat_ky.md)
- **Mục tiêu phiên:** Khảo sát đầy đủ các thành phần phụ thuộc của `Math_harness` để lập quy trình di chuyển sang một máy Ubuntu mới cài, đồng thời lưu nhật ký, commit toàn bộ thay đổi mới nhất (Bước 1–2 lộ trình 9 bước + `ideas/2026-sharp-rotar-exponents/`) và push lên GitHub.
- **Nội dung đã hoàn thành:**

  - Kiểm tra toàn bộ toolchain thực tế trên máy (`~/.venv` dùng `uv` với `sympy/mpmath/numpy/scipy/matplotlib`, TeX Live, `Rscript` + `ggplot2`, Lean 4 `v4.36.0` + Mathlib tại `~/lean_workspace/`, plugin `scientific-literature` của Antigravity) và xác nhận không có đường dẫn hardcode `/home/tmt` hay `/mnt/data` trong `shared/scripts/` và `.agents/hooks*`.
  - Lập hướng dẫn di chuyển 6 bước đầy đủ sang máy Ubuntu mới (gồm nén `~/lean_workspace/` bỏ `.lake/` và dùng `lake exe cache get`).
  - Lưu trữ phiên `2026-12-07 18:13` sang [2026-12_nhat_ky.md](file:///mnt/data/Harness/Math_harness/00_nhật%20ký%20làm%20việc/2026-12_nhat_ky.md) để giữ cửa sổ trượt 7 phiên, cập nhật [00_muc_luc.md](file:///mnt/data/Harness/Math_harness/00_nhật%20ký%20làm%20việc/00_muc_luc.md).
  - Commit toàn bộ thay đổi Bước 1–2 lộ trình nâng cấp harness cùng thư mục ý tưởng `ideas/2026-sharp-rotar-exponents/` (loại trừ `tmp/` và `tmp.zip`) và push lên `origin/main`.

- **Tồn đọng & Bước tiếp theo:**

  - Trên máy mới (hoặc tiếp tục trên máy này): thực hiện **Bước 3** của lộ trình 9 bước nâng cấp harness (chứng chỉ JSON cho script kiểm chứng & yêu cầu Referee đọc mã nguồn script).
  - Nếu chuyển máy: nhớ sao lưu riêng `~/lean_workspace/` (trừ `.lake/`) vì thư mục này chưa gắn git remote.

## [2026-12-11 21:52] Đồng bộ tài liệu harness và lập lộ trình 9 bước nâng cấp độ tin cậy & chất lượng học thuật

- **Môi trường:** Linux — nhánh `main` (`/mnt/data/Harness/Math_harness`)
- **Tệp liên quan:** [SPEC.md](file:///mnt/data/Harness/Math_harness/SPEC.md), [HUONG_DAN_VAN_HANH.md](file:///mnt/data/Harness/Math_harness/HUONG_DAN_VAN_HANH.md), [AGENTS.md](file:///mnt/data/Harness/Math_harness/AGENTS.md), [claims_audit.py](file:///mnt/data/Harness/Math_harness/shared/scripts/claims_audit.py)
- **Mục tiêu phiên:** Kiểm tra và sửa các điểm lệch tài liệu (dung lượng `AGENTS.md`, số lượng 8 skills / 10 scripts, chuẩn hóa tên `Math_harness/`, bỏ link `file://` cứng), đồng thời lập lộ trình 9 bước nâng cấp harness theo hướng **mở rộng dần ra nhiều lĩnh vực toán học (không chỉ riêng xác suất)** và triển khai từng bước một.
- **Nội dung đã hoàn thành:**
  - Xác minh 5 nhận xét kỹ thuật: xác nhận `./hooks/...py` trong `.agents/hooks.json` hoạt động đúng chuẩn Antigravity (cwd = `.agents/`), đồng bộ lại [SPEC.md](file:///mnt/data/Harness/Math_harness/SPEC.md), [HUONG_DAN_VAN_HANH.md](file:///mnt/data/Harness/Math_harness/HUONG_DAN_VAN_HANH.md) và [AGENTS.md](file:///mnt/data/Harness/Math_harness/AGENTS.md).
- **Lộ trình 9 bước nâng cấp harness (làm từng bước, đánh dấu khi xong; thiết kế tổng quát cho nhiều nhánh toán học):**
  - [x] **Bước 1:** Gắn hash phát biểu định lý vào sổ claims ([claims_audit.py](file:///mnt/data/Harness/Math_harness/shared/scripts/claims_audit.py), [proof_map.md](file:///mnt/data/Harness/Math_harness/shared/templates/paper_template/docs/proof_map.md), [AGENTS.md](file:///mnt/data/Harness/Math_harness/AGENTS.md), [HUONG_DAN_VAN_HANH.md](file:///mnt/data/Harness/Math_harness/HUONG_DAN_VAN_HANH.md)); chuẩn hóa body `.tex` (bỏ comment, `\label`, khoảng trắng thừa) ra 12-hex SHA-256; báo lỗi `STALE` khi phát biểu `.tex` đổi; hỗ trợ ghim `claim-hash: <label>=<hash>` trong script/Lean; thêm `--sync-hashes` (an toàn, không tự ghi đè lệch trừ `--force-sync`) và `--strict` (buộc `proved` có `lean-t3` hoặc `referee-reviewed` khớp hash); kiểm thử đạt 6/6 tình huống biên và chạy sạch trên `2026-smoke-test`, `2026-random-rotar-trotter`.
  - [x] **Bước 2:** Bổ sung bước **dịch ngược độc lập Lean $\to$ tiếng Anh** (subagent chỉ đọc `.lean`, so từng giả thiết/lượng từ/hằng số với `.tex` trước khi ghim `-- claim-hash`) vào [lean-3tier-verifier/SKILL.md](file:///mnt/data/Harness/Math_harness/.agents/skills/lean-3tier-verifier/SKILL.md), [adversarial-referee/SKILL.md](file:///mnt/data/Harness/Math_harness/.agents/skills/adversarial-referee/SKILL.md) (Referee C) và [referee_rubric.md](file:///mnt/data/Harness/Math_harness/.agents/skills/adversarial-referee/references/referee_rubric.md) (mở rộng phạm vi chung Toán & Thống kê); nâng mặc định lên **Cấp 2** cho mọi bất đẳng thức và bổ đề định lượng then chốt trên [AGENTS.md](file:///mnt/data/Harness/Math_harness/AGENTS.md), [SPEC.md](file:///mnt/data/Harness/Math_harness/SPEC.md), [HUONG_DAN_VAN_HANH.md](file:///mnt/data/Harness/Math_harness/HUONG_DAN_VAN_HANH.md) và thêm cột `Back-translated?` trong [proof_map.md](file:///mnt/data/Harness/Math_harness/shared/templates/paper_template/docs/proof_map.md).
  - [ ] **Bước 3:** Chuẩn hóa chứng chỉ JSON cho script kiểm chứng (`code/python/certificates/<label>.json`) gắn với `statement_hash` và yêu cầu Referee đọc mã nguồn script.
  - [ ] **Bước 4:** Nâng cấp `attribution_audit.py` kiểm trích dẫn nguồn với trạng thái `source-verified` (đối chiếu arXiv `.tex`/PDF) và `needs-human-check` (sách in / bài cũ).
  - [ ] **Bước 5:** Nâng cấp `idea-brainstorm`: truy vết trích dẫn xuôi (forward citation qua OpenAlex), agent chấm điểm Vòng 3 độc lập có ngưỡng loại cứng, và hiệu chỉnh mức kỳ vọng bằng 5 bài gần nhất của tạp chí mục tiêu.
  - [ ] **Bước 6:** Thêm bảng "độ cần thiết của giả thiết & tính sắc nét" (*Sharpness / Necessity*) vào `idea_template/blueprint.md` và `paper_template/docs/proof_map.md`.
  - [ ] **Bước 7:** Tăng tính đối kháng cho `adversarial-referee`: khuyến nghị đa họ mô hình, vai rejection-advocate, blind counterexample, và grep các cụm từ lướt bước (`clearly`, `it follows`, `standard`...).
  - [ ] **Bước 8:** Tạo bộ benchmark gài lỗi có chủ đích (ví dụ `shared/benchmarks/referee_calibration/`) để đo độ nhạy của hội đồng referee.
  - [ ] **Bước 9:** Nâng chất lượng trình bày trong `latex-paper-authoring`: lượt đọc "người đọc ngoài ngành", quy tắc *proof idea* + ví dụ không tầm thường cho mỗi định lý chính, và lượt biên tập văn phong tiếng Anh riêng.
- **Tồn đọng & Bước tiếp theo:** Bắt đầu **Bước 3** (chứng chỉ JSON cho script kiểm chứng & Referee đọc mã nguồn script).

## [2026-12-11 21:29] Gia cố toàn diện Math Research Harness (6 bước) và xuất bản sao sang `tmp/`

- **Môi trường:** Linux — nhánh `main` (`/mnt/data/Harness/Math_harness`)
- **Tệp liên quan:** [lean_audit.py](file:///mnt/data/Harness/Math_harness/shared/scripts/lean_audit.py), [claims_audit.py](file:///mnt/data/Harness/Math_harness/shared/scripts/claims_audit.py), [verify_bib.py](file:///mnt/data/Harness/Math_harness/shared/scripts/verify_bib.py), [attribution_audit.py](file:///mnt/data/Harness/Math_harness/shared/scripts/attribution_audit.py), [paper_state.py](file:///mnt/data/Harness/Math_harness/shared/scripts/paper_state.py), [notation_audit.py](file:///mnt/data/Harness/Math_harness/shared/scripts/notation_audit.py), [stop_gate.py](file:///mnt/data/Harness/Math_harness/.agents/hooks/stop_gate.py), [post_edit_verify.py](file:///mnt/data/Harness/Math_harness/.agents/hooks/post_edit_verify.py), [AGENTS.md](file:///mnt/data/Harness/Math_harness/AGENTS.md), [HUONG_DAN_VAN_HANH.md](file:///mnt/data/Harness/Math_harness/HUONG_DAN_VAN_HANH.md)
- **Mục tiêu phiên:** Kiểm tra chéo và triển khai trọn bộ 6 bước nâng cấp harness dựa trên đánh giá phản biện kỹ thuật (chống bịa trích dẫn, kiểm axiom Lean thật, claims ledger, trạng thái hash theo bài, phản biện đối kháng có Editor/chứng minh mù, săn phản ví dụ tối ưu đối kháng, và công cụ viết/sửa bài).
- **Nội dung đã hoàn thành:**
  - **Lean & claims ledger (`976b9f4`):** nâng cấp `lean_audit.py` đọc output `#print axioms` thật (bắt `sorryAx`, `native_decide`, `axiom`, `unsafe`, `implemented_by`); viết `claims_audit.py` kiểm sổ theo dõi kết quả trong `docs/proof_map.md` và chặn abstract/intro công bố kết quả chưa `proved`/`lean-t3`/`cited`; chuyển `proof_map.md` của 2 bài sang định dạng ledger.
  - **Xác thực trích dẫn & gán nguồn (`1fc6ec5`, `94f4ae5`):** viết `verify_bib.py` (Crossref/DataCite/arXiv/zbMATH Open, cache theo hash entry, `--mark-manual`); viết `attribution_audit.py` đối chiếu trích dẫn cấp định lý với bảng attribution trong `docs/lit_matrix.md` (điền 5 dòng cho `2026-random-rotar-trotter`, giữ nguyên `rotar1975generalization` với `manual-verified` theo quyết định người dùng).
  - **Trạng thái hash theo từng bài & phản biện đối kháng (`1231734`):** viết `paper_state.py` lưu `papers/<slug>/.harness_state.json` (git-ignored) theo hash nội dung, nối vào `build_latex.py`, `lean_audit.py`, `post_edit_verify.py` và `stop_gate.py` để bắt cả sửa file qua shell và chạy song song nhiều bài; nâng cấp `adversarial-referee` thêm vai **Editor**, đa mô hình, **tái dựng chứng minh mù** và đóng dấu hash bản thảo (`--stamp-referee`).
  - **Săn phản ví dụ, brainstorm & quy trình nộp/sửa bài (`13b0549`):** bổ sung tối ưu đối kháng (`differential_evolution`) + `mpmath.iv` vào `proof-discovery-audit` và template `verify_symbolic.py`; thêm **zbMATH Open**, **Semantic Scholar**, sách xác suất cổ điển và **Triviality Test** vào `idea-brainstorm`; viết `notation_audit.py`; bổ sung hướng dẫn Introduction/Contribution + Pre-Submission Checklist vào `latex-paper-authoring`; tạo skill mới `referee-revision-response`.
  - **Xuất bản sao harness sạch:** copy toàn bộ bộ harness mới nhất (loại `__pycache__` và `.last_check.json`) vào `tmp/` theo yêu cầu người dùng; đồng thời lưu trữ 3 phiên tháng 11/2026 sang [2026-11_nhat_ky.md](file:///mnt/data/Harness/Math_harness/00_nhật%20ký%20làm%20việc/2026-11_nhat_ky.md) để giữ cửa sổ trượt gọn.
- **Tồn đọng & Bước tiếp theo:**
  - Các commit gia cố harness (`976b9f4`..`13b0549`) hiện ở local nhánh `main`, chưa push lên `origin`.
  - Bài `2026-random-rotar-trotter`: cân nhắc viết script kiểm riêng cho `prop:lower_bounds` nếu muốn gắn `py-checked`, và bổ sung `\ind` vào `docs/notation.md`.
  - Sẵn sàng quay lại tiếp tục **Vòng 2** brainstorm cho `ideas/2026-sharp-rotar-exponents/` (đang dừng ở Checkpoint 1).

## [2026-12-10 23:33] Khởi chạy Bước 0 (`idea-brainstorm`) — Vòng 0 & Vòng 1 cho bài báo Q1 tiếp nối (`2026-sharp-rotar-exponents`)

- **Môi trường:** Linux (`/mnt/data/Harness/Math_harness`)
- **Tệp liên quan:** [brief.md](file:///mnt/data/Harness/Math_harness/ideas/2026-sharp-rotar-exponents/brief.md), [brainstorm_log.md](file:///mnt/data/Harness/Math_harness/ideas/2026-sharp-rotar-exponents/brainstorm_log.md), [04_proofs.tex](file:///mnt/data/Harness/Math_harness/papers/2026-random-rotar-trotter/manuscript/sections/04_proofs.tex)
- **Mục tiêu phiên:** Xác định lại ý tưởng nâng tầm Q1 đã tách ra từ bài báo nộp VMSTA (`2026-random-rotar-trotter`) và khởi chạy Bước 0 (`idea-brainstorm`) để lưu vết đầy đủ, chuẩn bị cho Vòng 2 phản biện đối kháng.
- **Nội dung đã hoàn thành:**
  - Đối chiếu lại bài báo nộp VMSTA (`2026-random-rotar-trotter`) và nhật ký trao đổi ngày 07/12 để chốt đúng ý tưởng Q1: **đóng khoảng cách số mũ làm trơn trong lớp Rotar** ($\Delta: \kappa^{1/4} \leftrightarrow \kappa^{1/3}$; $W_1: \kappa^{1/3} \leftrightarrow \kappa^{2/3}$) cùng các hướng mở rộng về chỉ số phụ thuộc và chiều cần.
  - Khởi tạo thư mục ý tưởng bền vững `ideas/2026-sharp-rotar-exponents/` bằng `new_idea.py` và hoàn thiện [brief.md](file:///mnt/data/Harness/Math_harness/ideas/2026-sharp-rotar-exponents/brief.md) (Vòng 0).
  - Hoàn tất **Vòng 1** (Ideator + rà soát tài liệu thực tế qua OpenAlex API) và lưu toàn bộ vào [brainstorm_log.md](file:///mnt/data/Harness/Math_harness/ideas/2026-sharp-rotar-exponents/brainstorm_log.md):
    - **Phát hiện nổi bật (Hướng 1):** Phép *phẫu thuật khớp phương sai cục bộ* $Y_r$ loại bỏ rò phương sai ở Mệnh đề 3.8(b), cho $\kappa_1(Y_r) = \Theta(r^4)$, $\Delta(Y_r, Z) = \Theta(\kappa_1^{1/4})$ và $W_1(Y_r, Z) = \Theta(\kappa_1^{1/2})$ — chứng tỏ $\alpha^* = 1/4$ **đã sắc nét** ở lớp tổng quát ($m=1$), còn $W_1$ có thể nâng từ $\kappa^{1/3}$ lên sắc nét $\kappa^{1/2}$.
    - **Phát hiện đột phá Q1 (Hướng 2):** Giả thuyết **chuyển pha bậc thang lượng tử hóa** $\alpha^*(k) = \min(k/4, 1)$ theo số khối phương sai $k$ qua khai triển tích chập Bergström (đạt tốc độ tuyến tính $O(\kappa_m)$ ngay khi $\max_j \sigma_j^2/B_m^2 \le 1/4$ dù vẫn phi-Feller).
    - **Định vị tài liệu (OpenAlex):** Xác định công trình gần nhất là **Lutz Mattner (2024)** (*TPMS*, `doi:10.1090/tpms/1217`) nối tiếp Ul'yanov (1976) & Senatov (1998) nhưng chỉ xét trường hợp i.i.d. với chuẩn Zolotarev $\zeta_s$ không cắt cụt; khoảng trống cho mảng phi-Feller, đặc trưng Rotar cắt cụt $\kappa_m$ và tổng ngẫu nhiên vẫn còn mở hoàn toàn.
- **Tồn đọng & Bước tiếp theo (phiên kế tiếp):**
  - Đang dừng ở **Checkpoint 1** trong [brainstorm_log.md](file:///mnt/data/Harness/Math_harness/ideas/2026-sharp-rotar-exponents/brainstorm_log.md).
  - Ngày mai bắt đầu ngay **Vòng 2** (chọn hướng — đề xuất ghép **Hướng 1 + Hướng 2**, tùy chọn thêm Hướng 4): chạy **Skeptic** (viết script Python trong `ideas/2026-sharp-rotar-exponents/experiments/` kiểm chứng $Y_r$, tích chập $k=1,2,3,4$ và săn phản ví dụ cho cận Bergström $k$-khối + $W_1 \lesssim \kappa_m^{1/2}$) song song với **Proof Architect** (dựng cây bổ đề và kiểm tra nút thắt chứng minh).

## [2026-12-10 00:06] Bổ sung Bước 0 (`idea-brainstorm`) và luồng lưu trữ/kế thừa ý tưởng (`ideas/` $\to$ `papers/`)

- **Môi trường:** Linux (`/mnt/data/Harness/Math_harness`)
- **Tệp liên quan:** [SKILL.md](file:///mnt/data/Harness/Math_harness/.agents/skills/idea-brainstorm/SKILL.md), [reasoning_toolbox.md](file:///mnt/data/Harness/Math_harness/.agents/skills/idea-brainstorm/references/reasoning_toolbox.md), [new_idea.py](file:///mnt/data/Harness/Math_harness/shared/scripts/new_idea.py), [new_paper.py](file:///mnt/data/Harness/Math_harness/shared/scripts/new_paper.py), [AGENTS.md](file:///mnt/data/Harness/Math_harness/AGENTS.md), [SPEC.md](file:///mnt/data/Harness/Math_harness/SPEC.md), [HUONG_DAN_VAN_HANH.md](file:///mnt/data/Harness/Math_harness/HUONG_DAN_VAN_HANH.md)
- **Mục tiêu phiên:** Tích hợp Bước 0 brainstorming đa agent tương tác theo từng vòng (kết hợp tư duy sáng tạo và suy luận toán học chặt chẽ), lưu trữ bền vững ý tưởng tại `ideas/<yyyy-slug>/` và hỗ trợ chuyển tiếp tự động sang Bước 1 (`paper-bootstrap`).
- **Nội dung đã hoàn thành:**
  - Tạo skill mới `idea-brainstorm` ([SKILL.md](file:///mnt/data/Harness/Math_harness/.agents/skills/idea-brainstorm/SKILL.md)) cùng tài liệu công cụ suy luận & sáng tạo ([reasoning_toolbox.md](file:///mnt/data/Harness/Math_harness/.agents/skills/idea-brainstorm/references/reasoning_toolbox.md)), quy định 5 vai trò agent (`Ideator`, `Literature Scout`, `Skeptic`, `Proof Architect`, `Synthesizer`) và quy trình 4 vòng có điểm dừng tương tác với người dùng.
  - Tạo khuôn mẫu `shared/templates/idea_template/` (`brief.md`, `brainstorm_log.md`, `blueprint.md`, `experiments/`), thư mục `ideas/` và script [new_idea.py](file:///mnt/data/Harness/Math_harness/shared/scripts/new_idea.py).
  - Nâng cấp [new_paper.py](file:///mnt/data/Harness/Math_harness/shared/scripts/new_paper.py) thêm tùy chọn `--from-idea <yyyy-slug>` để tự động chép `blueprint.md`, `brainstorm_log.md`, các script thử nghiệm trong `experiments/` và ghi nhận vào `research_log.md` của bài báo mới; kiểm thử thông suốt cả chu trình `new_idea.py` $\to$ `new_paper.py --from-idea`.
  - Cập nhật đồng bộ [paper-bootstrap/SKILL.md](file:///mnt/data/Harness/Math_harness/.agents/skills/paper-bootstrap/SKILL.md), [AGENTS.md](file:///mnt/data/Harness/Math_harness/AGENTS.md), [SPEC.md](file:///mnt/data/Harness/Math_harness/SPEC.md) và [HUONG_DAN_VAN_HANH.md](file:///mnt/data/Harness/Math_harness/HUONG_DAN_VAN_HANH.md).
- **Tồn đọng & Bước tiếp theo:** Sẵn sàng khởi chạy phiên brainstorm Bước 0 đầu tiên bất cứ khi nào người dùng đưa ra ý tưởng thô.

---

## 2026-12-13 — Thử nghiệm harness (Pha 1–3) trên bài `2026-stochastic-darcy-reflected-sdes`

- **Mục tiêu:** Chạy thử nghiệm mù harness (`HUONG_DAN_THU_NGHIEM.md`, Giai đoạn 0–8) trên bản thảo `main_detailed.tex`.
- **Đã thực hiện:**
  - **Giai đoạn 0–1:** Giải nén `tmp/harness_test_kit.zip`, chạy 4 bộ test (`test_claims_audit_packs.py`, `test_phase2.py`, `test_phase3.py`, `test_collect_report.py` — tất cả OK), khởi tạo `papers/2026-stochastic-darcy-reflected-sdes` (`theory`, `probability`).
  - **Giai đoạn 2–3:** Tách 16 mục `\bibitem` sang `literature/references.bib`; `check_citations.py` PASSED; `verify_bib.py` xác minh 14/16 mục (`berkowitz2006` bị `weak`, `oksendal2003` `not-found`); `build_latex.py` lỗi do máy thiếu `elsarticle.cls`. Kiểm kê 2 claim (`thm:neumann_fk` là `cited`, `prop:darcy_1d_exact` là `stated`).
  - **Giai đoạn 4–5:** Thử `Stmt hash` trên `/tmp/mut` (M1–M5 khớp 100% kỳ vọng). Trong lúc cài debug hook, `.agents/hook_payloads.jsonl` không xuất hiện; sau khi khôi phục `.agents/hooks.json` gốc ở Giai đoạn 8, `Stop` hook đã hoạt động và chặn lượt khi `build_latex.py` chưa pass.
  - **Giai đoạn 6–8:** Chạy `adversarial-referee` (5 subagent độc lập) phát hiện `prop:darcy_1d_exact` (`eq:u_exact_1d`) sai tại $x=0$ trên $[0,L]$, mâu thuẫn điều kiện biên $\Gamma_D/\Gamma_N$, và công thức $D_{\mathrm{eff}}$ sai. Đóng dấu `referee=fresh` (`fbf68f5d6f3e548e`), ghi nhận desk-reject vào `reviewer_comparison.md`, và xuất báo cáo tại `test_reports/2026-stochastic-darcy-reflected-sdes-20261213-152857.zip` (kèm nguồn LaTeX).

- **Kiểm tra thực chất bài báo & Lean 4 (sau khi hoàn tất test harness):**
  - Xử lý tương thích `article`/`plainnat` và placeholder cho 2 hình thiếu để `build_latex.py` **PASSED**.
  - Kiểm chứng bằng số (Monte Carlo) và Lean 4 (**Tier 1, Tier 2, Tier 3** với `AxiomAudit.lean`, `sorry=0`, chỉ dùng `[propext, Classical.choice, Quot.sound]`):
    - Chứng minh `darcy_1d_neumann_violation_at_zero`: `prop:darcy_1d_exact` (`eq:u_exact_1d`) vi phạm điều kiện biên Neumann tại $x=0$ trên $[0,L]$ (chỉ đúng trên $(-\infty, L]$).
  - Tạo bản sửa có đánh dấu `% [REVISED]` tại `papers/2026-stochastic-darcy-reflected-sdes/manuscript/main_revised.tex` và render `main_revised.pdf` (17 trang) để đối chiếu với `main.tex` / `main.pdf`.

- **Khám phá ý tưởng mới & Khởi tạo bài báo (`2026-12-13` tối):**
  - Tạo ý tưởng `ideas/2026-meshfree-feynman-kac-darcy-uq/` (Round 0–3, chốt `blueprint.md` hướng tới CAMWA: kết hợp Hướng 2 biên hỗn hợp/chặn $\Delta_{\mathrm{LT}}$ + Hướng 4 nâng Markov $H \in (1/2, 1)$, kèm thiết kế thí nghiệm đối chứng FEM và Lean Tier 3 cho phần đại số).
  - Hoàn tất Round 2–3 cho `ideas/2026-sharp-rotar-exponents/` (kiểm chứng $Y_r$ bằng Python, phát hiện ngưỡng $c_0 = 1/7$ và nút thắt $R_k$), rồi khởi tạo thành công bài báo mới `papers/2026-sharp-rotar-exponents/` (`amsart`, `lean-tier: 2`, mục tiêu EJP/Bernoulli).
  - Viết `02_setup.tex`, `03_main_results.tex`, `04_proofs.tex` (chứng minh đầy đủ `thm:sharp_lower` và `thm:w1_upper`, phác thảo `sketch` cho `thm:k_block_phase`), hình thức hóa 2 bổ đề `Y_r` trong Lean 4 (`CoreLemmas.lean`, 0 `sorry`), và xác minh `build_latex.py`, `claims_audit.py`, `verify_bib.py`, `lean_audit.py --build` đều **PASSED**.
  - Chạy vòng phản biện đối kháng `adversarial-referee` (5 subagent độc lập) cho `2026-sharp-rotar-exponents` (`referee_report.md`), sau đó sửa triệt để các lỗi Major: định nghĩa $\kappa_1$ cắt cụt, $\kappa_m$ trong `02_setup.tex`, nâng hằng số `thm:w1_upper` xuống $\sqrt{8}$, bổ sung cận dưới $\Omega(r^4)$ cho `thm:sharp_lower` trong `04_proofs.tex`. Tất cả cổng (`build_latex.py`, `claims_audit.py`, `verify_bib.py`, `lean_audit.py --build`) đều **PASSED**.

- **Vá lỗ hổng logic của bộ harness (`2026-12-13` tối muộn):**
  - Gỡ bỏ bộ nâng cấp `multidomain`, khôi phục harness gốc và dọn sạch 5 file `.pyc` thừa.
  - Sửa `paper_state.py` (thêm `SharedProb` vào `lean_hash`, thêm `record_py_check`, kiểm tra rubric khi `--stamp-referee`), `lean_audit.py` (kiểm tier & symbol `#print axioms` theo từng claim `lean-t2`/`lean-t3`), `claims_audit.py` + `run_py_check.py` (ghi nhận kết quả chạy Python), `stop_gate.py` (fail-closed, `-uall`, chỉ xét bài đang làm), `pre_tool_guard.py` (bảo vệ thêm `shared/scripts/` và `.agents/`), `verify_bib.py` (so 2 tác giả đầu, `year_tol=15` cho sách).
  - Cập nhật bản sao sạch tại `tmp/harness_backup/` (kèm `.gitignore`, không kèm `.last_check.json`).
