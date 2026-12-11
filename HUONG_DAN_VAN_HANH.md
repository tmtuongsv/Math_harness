# Hướng dẫn giải thích và vận hành Math Research Harness

Tài liệu này giải thích kiến trúc tổng thể và hướng dẫn từng bước cách vận hành **harness nghiên cứu và viết bài báo khoa học lĩnh vực Xác suất – Thống kê** tại [Math](file:///home/tmt/data/Harness/Math).

---

## 1. Tổng quan kiến trúc: Mọi thứ nằm ở đâu và vì sao?

Do phân vùng `/mnt/data` sử dụng định dạng `exfat` (không hỗ trợ symlink và hạn chế dung lượng trống cho bộ nhớ đệm `.olean`), hệ thống được chia làm **2 vùng phối hợp chặt chẽ**:

1. **Vùng nghiên cứu và bản thảo ([Math](file:///home/tmt/data/Harness/Math)):**
   - [AGENTS.md](file:///home/tmt/data/Harness/Math/AGENTS.md): Bộ luật cốt lõi chi phối hành vi của AI agent (tách ngôn ngữ Anh cho LaTeX và Việt cho nhật ký, kỷ luật chứng minh xác suất, cấm bịa trích dẫn, quy ước Python/R/Lean).
   - [SPEC.md](file:///home/tmt/data/Harness/Math/SPEC.md): Đặc tả kỹ thuật gốc của toàn hệ thống.
   - [.agents/](file:///mnt/data/Harness/Math_harness/.agents): Chứa 7 kỹ năng chuyên môn (`skills/`) và 3 cổng kiểm tra tự động ([hooks.json](file:///mnt/data/Harness/Math_harness/.agents/hooks.json)).
   - [shared/](file:///mnt/data/Harness/Math_harness/shared): Chứa 5 công cụ dòng lệnh dùng chung (`scripts/`) và khuôn mẫu chuẩn cho ý tưởng mới (`templates/idea_template/`) cùng bài báo mới (`templates/paper_template/`).
   - [ideas/](file:///mnt/data/Harness/Math_harness/ideas): Lưu trữ bền vững từng phiên brainstorm ý tưởng ở Bước 0 (`ideas/<yyyy-slug>/`), gồm `brief.md`, `brainstorm_log.md`, `experiments/` và `blueprint.md`.
   - [papers/](file:///mnt/data/Harness/Math_harness/papers): Mỗi bài báo là một thư mục độc lập (`papers/<yyyy-slug>/`), không lẫn ký hiệu hay trích dẫn giữa các bài.
   - [00_nhật ký làm việc/](file:///home/tmt/data/Harness/Math/00_nhật%20ký%20làm%20việc): Nhật ký xuyên phiên giúp khôi phục ngữ cảnh nhanh mà không tốn nhiều token.
2. **Vùng hạ tầng tính toán trên phân vùng `ext4`:**
   - **`~/.venv`:** Môi trường Python `3.14.4` (quản lý qua `uv`), cài sẵn `sympy`, `mpmath`, `numpy`, `scipy`, `matplotlib`.
   - **`~/lean_workspace/`:** Workspace Lean `v4.36.0` dùng chung một kho `Mathlib` (tag `v4.36.0` kèm cache `.olean` đã tải sẵn), chứa thư viện tái sử dụng `SharedProb` và các module từng bài báo `Papers/<Module>`.

---

## 2. Giải thích cơ chế tự động hóa (Skills & Hooks)

### 2.1. Bảy kỹ năng chuyên môn (`.agents/skills/`)

Bạn không cần nhớ tên kỹ năng để gọi thủ công — chỉ cần mô tả ý định, agent sẽ tự nạp đúng quy trình từ `.agents/skills/`:

| Kỹ năng | Vai trò chính | Khi nào được kích hoạt |
| :--- | :--- | :--- |
| `idea-brainstorm` | Brainstorm đa agent tương tác theo vòng (kết hợp tư duy sáng tạo & suy luận chặt), lưu kết quả tại `ideas/` | Khi bạn có ý tưởng thô và muốn cùng các agent mài giũa thành đề cương bài báo |
| `paper-bootstrap` | Tạo khung bài báo mới (từ đầu hoặc kế thừa từ `ideas/<slug>/`) và đăng ký module Lean tương ứng | Khi bạn yêu cầu mở một đề tài/bài báo mới |
| `lit-radar-bibtex` | Tìm bài báo thật qua arXiv/OpenAlex, lập ma trận tổng quan và tạo `.bib` chuẩn | Khi tổng quan tài liệu, kiểm tra giả thiết trước đây, thêm trích dẫn |
| `proof-discovery-audit` | Tách bổ đề, kiểm tra giải tích bằng `SymPy`, săn phản ví dụ bằng `Python`, rà checklist độ đo | Khi xây dựng chứng minh mới, kiểm tra bất đẳng thức hoặc tìm lỗ hổng |
| `lean-3tier-verifier` | Kiểm chứng Lean 4 theo 3 cấp độ trong `~/lean_workspace/` | Khi formal hóa định nghĩa, phát biểu định lý hoặc chứng minh bổ đề |
| `latex-paper-authoring` | Soạn LaTeX tiếng Anh theo `docs/notation.md`, nhúng hình R/Python, biên dịch PDF sạch lỗi | Khi viết bài, sửa chứng minh, thêm hình hoặc xuất PDF |
| `adversarial-referee` | Tạo hội đồng 3 phản biện độc lập (Logic, Phản ví dụ, Ký hiệu/Trích dẫn) | Khi hoàn thành chứng minh lớn hoặc chuẩn bị hoàn thiện bản thảo |

### 2.2. Ba cổng kiểm soát tự động (`.agents/hooks.json`)

Hệ thống hooks chạy ngầm tự động theo vòng đời của agent:

1. **Bảo vệ khuôn mẫu (`PreToolUse` — [pre_tool_guard.py](file:///home/tmt/data/Harness/Math/.agents/hooks/pre_tool_guard.py)):** Nếu đã có bài báo trong `papers/` mà agent định sửa vào `shared/templates/`, hệ thống sẽ hỏi xác nhận để tránh làm hỏng mẫu gốc.
2. **Kiểm tra ngay sau khi sửa (`PostToolUse` — [post_edit_verify.py](file:///home/tmt/data/Harness/Math/.agents/hooks/post_edit_verify.py)):** Mỗi khi sửa tệp `.tex` hoặc `.bib`, hook tự động kiểm tra sự khớp nhau giữa `\cite{...}` và `references.bib`, kiểm tra cân bằng `\begin{...}`/`\end{...}`, rồi lưu trạng thái vào `.agents/.last_check.json`.
3. **Cổng nhắc trước khi kết thúc lượt (`Stop` — [stop_gate.py](file:///home/tmt/data/Harness/Math/.agents/hooks/stop_gate.py)):** Nếu bản thảo `.tex` vừa sửa vẫn còn lỗi citation hoặc chưa biên dịch lại bằng `build_latex.py`, hook sẽ yêu cầu agent biên dịch và xử lý sạch trước khi bàn giao.

---

## 3. Quy trình vận hành chuẩn cho một bài báo mới

Dưới đây là luồng làm việc 7 bước khuyến nghị (từ Bước 0 đến Bước 6) từ lúc chỉ mới có ý tưởng thô đến khi hoàn thiện bản thảo.

### Bước 0: Brainstorm và mài giũa ý tưởng đa agent (`idea-brainstorm`)

Khi bạn chỉ mới có một trực giác, một câu hỏi mở, hoặc một định lý muốn tổng quát hóa, hãy nói trực tiếp với agent (ví dụ: *"Mình có ý tưởng thô về ..., mở phiên brainstorm ở Bước 0 để cùng phân tích nhé"*). Hệ thống sẽ:

1. **Khởi tạo kho lưu trữ ý tưởng:** Tạo thư mục `ideas/<yyyy-slug>/` (hoặc chạy tay `~/.venv/bin/python shared/scripts/new_idea.py --slug "<slug>" --title "<Working Title>"`) gồm `brief.md`, `brainstorm_log.md`, `experiments/`, và `blueprint.md`.
2. **Vòng 1 — Phân kỳ sáng tạo & đối chiếu tài liệu:** Hai agent `Ideator` (dùng SCAMPER toán học, tư duy tương tự, nguyên lý gốc) và `Literature Scout` (tra cứu arXiv/OpenAlex) đề xuất 3–4 hướng phát triển, sau đó **dừng lại để trao đổi với bạn** (hỏi sâu, loại bớt hoặc ghép hướng).
3. **Vòng 2 — Phản biện & thử lửa (có thể lặp nhiều vòng):** Hai agent `Skeptic` (phản chứng, săn phản ví dụ biên bằng script Python lưu tại `experiments/`, suy luận abductive tìm nguyên nhân) và `Proof Architect` (phác khung bổ đề, chỉ ra nút thắt kỹ thuật và cấp Lean dự kiến) kiểm tra các hướng bạn chọn, rồi **dừng để bạn chất vấn từng agent hoặc điều chỉnh giả thiết**.
4. **Vòng 3 — Hội tụ & chốt bản thiết kế:** Chấm điểm theo 4 tiêu chí (*Độ mới, Độ sâu kỹ thuật, Tính khả thi chứng minh, Khả năng kiểm chứng Python/Lean*) và hoàn thiện `ideas/<yyyy-slug>/blueprint.md` chờ bạn duyệt.

Ý tưởng chưa làm ngay vẫn được lưu trọn vẹn trong `ideas/<yyyy-slug>/` để mở lại bất cứ lúc nào.

### Bước 1: Khởi tạo bài báo mới

Bạn có thể yêu cầu trực tiếp agent (*"Chuyển ý tưởng `<yyyy-slug>` sang Bước 1"* hoặc *"Khởi tạo bài báo mới về ... với slug ..."*) hoặc chạy tay bằng lệnh:

```bash
# Cách A: Kế thừa trực tiếp từ bản thiết kế Bước 0 (tự chép blueprint, brainstorm_log và experiments)
~/.venv/bin/python shared/scripts/new_paper.py \
  --from-idea "<yyyy-ten-y-tuong>" \
  --journal amsart \
  --lean-tier 1

# Cách B: Khởi tạo mới hoàn toàn không qua Bước 0
~/.venv/bin/python shared/scripts/new_paper.py \
  --slug "ten-bai-bao" \
  --title "Working English Title of the Paper" \
  --journal amsart \
  --lean-tier 1
```

Lệnh này tạo thư mục `papers/<yyyy-ten-bai-bao>/` cùng bộ khung tài liệu và sinh module `Papers.Y<yyyy><TenBaiBao>` trong `~/lean_workspace/Papers/`.

Sau khi tạo xong, hãy cập nhật ngay các giả thiết nền và tạp chí mục tiêu trong `papers/<yyyy-ten-bai-bao>/AGENTS.md` và bảng ký hiệu ở `docs/notation.md`.

### Bước 2: Tổng quan tài liệu và chuẩn hóa trích dẫn

Yêu cầu agent tổng quan các hướng liên quan (ví dụ: *"Tìm các bài báo trên arXiv và OpenAlex về ... và điền vào `docs/lit_matrix.md`"*). Agent sẽ:

- Gọi các công cụ tra cứu thật để lấy metadata chính xác (không tự bịa DOI/năm).
- Ghi bảng so sánh giả thiết – kỹ thuật chứng minh – khoảng trống vào `docs/lit_matrix.md`.
- Lưu các mục BibTeX vào `literature/references.bib`.

Kiểm tra thủ công bất kỳ lúc nào bằng:

```bash
~/.venv/bin/python shared/scripts/check_citations.py --paper "<yyyy-ten-bai-bao>"
```

`check_citations.py` chỉ kiểm key có trong `.bib`. Để biết bài được trích có thật và đúng thông tin hay không, chạy thêm:

```bash
~/.venv/bin/python shared/scripts/verify_bib.py --paper "<yyyy-ten-bai-bao>"
~/.venv/bin/python shared/scripts/attribution_audit.py --paper "<yyyy-ten-bai-bao>"
```

- `verify_bib.py` tra DOI qua Crossref/DataCite, mã arXiv, hoặc tìm trên zbMATH Open và Crossref khi entry không có mã định danh, rồi so tiêu đề, tác giả và năm. Kết quả được lưu vào `literature/bib_verification.json`. Trạng thái `mismatch` nghĩa là DOI hoặc mã arXiv trỏ sang bài khác; `weak` thường do tiêu đề dịch hoặc bản gốc tiếng Nga khác bản dịch, cần người kiểm rồi ghi lại bằng `--mark-manual KEY --note "..."`.
- `attribution_audit.py` yêu cầu mỗi lần trích "Theorem X in \cite{key}" phải có một dòng trong bảng attribution của `docs/lit_matrix.md`, gồm phát biểu chính xác kèm trang, mục đích sử dụng, và (nếu dùng trong chứng minh) phần kiểm từng giả thiết trong bối cảnh bài mình.

### Bước 3: Khám phá chứng minh và săn phản ví dụ

Trước khi viết chứng minh dài hay đưa vào Lean, hãy yêu cầu agent kiểm chứng bằng tính toán:

- Phân rã định lý thành các bổ đề trong `docs/proof_map.md`.
- Viết script Python trong `code/python/` dùng `sympy`/`mpmath` kiểm tra hằng số, khai triển, đạo hàm, tích phân.
- Viết script sinh hàng nghìn trường hợp biên (phân phối suy biến, đuôi nặng, biến phụ thuộc) để thử xem phát biểu có bị sụp đổ nếu thiếu giả thiết nào không.
- Ghi lại cả nhánh thử nghiệm thất bại vào `docs/research_log.md` để giữ trí nhớ dự án.

### Bước 4: Kiểm chứng hình thức với Lean 4 ba cấp độ

Trong `docs/proof_map.md`, mỗi kết quả được gán một cấp độ kiểm chứng:

- **Cấp 1 — Statement Check (Mặc định):** Viết định nghĩa và phát biểu định lý trong `Statements.lean` với phần chứng minh là `by sorry`. Nếu `lake build` thông qua, bạn đã loại trừ được lỗi quên giả thiết `Measurable`, `Integrable`, `SigmaFinite`, hoặc nhầm kiểu không gian.
- **Cấp 2 — Selective Core Proof:** Chọn những bổ đề xương sống hoặc bất đẳng thức dễ nhầm dấu/hệ số để chứng minh hoàn chỉnh không còn `sorry` trong `CoreLemmas.lean`, đồng thời kiểm tra `#print axioms` (chỉ dùng `[propext, Classical.choice, Quot.sound]`).
- **Cấp 3 — Full Formalization:** Xóa sạch toàn bộ `sorry` cho cả bài báo khi phạm vi Mathlib đáp ứng tốt.

Lệnh kiểm tra trạng thái và biên dịch Lean cho bài báo:

```bash
~/.venv/bin/python shared/scripts/lean_audit.py --paper "<yyyy-ten-bai-bao>" --build
```

Script này đọc output thật của `#print axioms` sau khi build, không chỉ đếm chữ `sorry`. Audit sẽ thất bại nếu gặp `native_decide` (`Lean.ofReduceBool`), `axiom` tự khai báo, `unsafe`, `implemented_by`/`extern`, hoặc `sorryAx` ở Cấp 3. Bài nhắm Cấp 3 cần có file `AxiomAudit.lean` chứa `#print axioms` cho mọi định lý công khai. Khi audit chưa qua, Stop hook sẽ chặn agent kết thúc phiên.

### Sổ theo dõi kết quả (claims ledger)

Trong `docs/proof_map.md` có một bảng máy đọc được, nằm giữa `<!-- claims-ledger:start -->` và `<!-- claims-ledger:end -->`. Mỗi `\label{thm:...}`, `lem:`, `prop:`, `cor:`, `conj:`, `claim:` trong bản thảo phải có một dòng, với trạng thái lấy từ danh sách `stated`, `conjecture`, `sketch`, `proved`, `cited`, `py-checked`, `lean-t1`, `lean-t2`, `lean-t3`, `referee-reviewed`.

- Abstract khai báo các kết quả nó công bố bằng một dòng comment `% claims: thm:a, lem:b`.
- Abstract và phần mở đầu chỉ được công bố kết quả có trạng thái `proved`, `lean-t3` hoặc `cited`.
- `py-checked` phải kèm script tồn tại thật; `lean-t*` phải kèm tên Lean; `cited` phải kèm nguồn ngoài.

```bash
~/.venv/bin/python shared/scripts/claims_audit.py --paper "<yyyy-ten-bai-bao>"
```

> [!TIP]
> Nếu một bổ đề bị kẹt quá **5 lần sửa liên tiếp** do thiếu API nền trong Mathlib, quy tắc **Circuit Breaker** sẽ yêu cầu agent dừng lại, ghi rõ khoảng trống vào `docs/proof_map.md` và hỏi ý kiến bạn trước khi đi tiếp.

### Bước 5: Vẽ hình minh họa và soạn thảo bản thảo LaTeX

- Hình vẽ minh họa xuất từ R (`code/r/`, dùng `Rscript`) hoặc Python được lưu trực tiếp dưới dạng PDF vào `manuscript/figures/` và nhúng bằng `\includegraphics{figures/...}`.
- Nội dung bản thảo tiếng Anh chia nhỏ trong `manuscript/sections/` (`01_intro.tex`, `02_setup.tex`, `03_main_results.tex`, `04_proofs.tex`).
- Biên dịch và kiểm tra toàn diện log bằng:

```bash
~/.venv/bin/python shared/scripts/build_latex.py --paper "<yyyy-ten-bai-bao>"
```

### Bước 6: Phản biện nội bộ độc lập

Khi bản thảo tương đối hoàn chỉnh, hãy yêu cầu agent *"Chạy phản biện nội bộ (`adversarial-referee`) cho bài báo `<yyyy-ten-bai-bao>`"*. Ba tác nhân phản biện độc lập sẽ kiểm tra chéo từ góc độ logic chứng minh, phản ví dụ, và đồng bộ ký hiệu/trích dẫn, sau đó xuất báo cáo tại `docs/referee_report.md` theo mức độ `Major / Minor / Typo`.

---

## 4. Bảng tra cứu nhanh các lệnh thường dùng

| Mục đích | Lệnh thực thi (tại gốc workspace `Math_harness/`) |
| :--- | :--- |
| Tạo phiên brainstorm ý tưởng (Bước 0) | `~/.venv/bin/python shared/scripts/new_idea.py --slug "<slug>" --title "<Title>"` |
| Chuyển ý tưởng Bước 0 thành bài báo | `~/.venv/bin/python shared/scripts/new_paper.py --from-idea "<yyyy-slug>" --lean-tier 1` |
| Tạo bài báo mới từ đầu | `~/.venv/bin/python shared/scripts/new_paper.py --slug "<slug>" --title "<Title>" --lean-tier 1` |
| Kiểm tra trích dẫn & môi trường LaTeX | `~/.venv/bin/python shared/scripts/check_citations.py --paper "<paper>"` |
| Biên dịch PDF LaTeX + BibTeX | `~/.venv/bin/python shared/scripts/build_latex.py --paper "<paper>"` |
| Kiểm tra Lean (`sorry`, axioms, build) | `~/.venv/bin/python shared/scripts/lean_audit.py --paper "<paper>" --build` |
| Kiểm tra sổ theo dõi kết quả (claims ledger) | `~/.venv/bin/python shared/scripts/claims_audit.py --paper "<paper>"` |
| Xác thực tài liệu tham khảo (Crossref, arXiv, zbMATH) | `~/.venv/bin/python shared/scripts/verify_bib.py --paper "<paper>"` |
| Kiểm tra gán nguồn định lý (attribution ledger) | `~/.venv/bin/python shared/scripts/attribution_audit.py --paper "<paper>"` |
| Xem trạng thái hash tất cả bài báo | `~/.venv/bin/python shared/scripts/paper_state.py --status` |
| Đóng dấu hash bản thảo vào `referee_report.md` | `~/.venv/bin/python shared/scripts/paper_state.py --paper "<paper>" --stamp-referee --models "..."` |
| Kiểm tra macro & tính nhất quán ký hiệu (`notation.md`) | `~/.venv/bin/python shared/scripts/notation_audit.py --paper "<paper>"` |
| Chạy script Python (`sympy`, `numpy`...) | `~/.venv/bin/python papers/<paper>/code/python/<script>.py` |
| Chạy script R vẽ đồ thị (`ggplot2`) | `Rscript papers/<paper>/code/r/<script>.R` |

---

## 5. Bảo trì và lưu ý vận hành thực tế

1. **Không tạo symlink trong `Math/`:** Vì `/mnt/data` là `exfat`, mọi ánh xạ tới module Lean phải khai báo bằng văn bản trong `papers/<slug>/AGENTS.md` và `docs/proof_map.md`.
2. **Không sửa nhầm khuôn mẫu chung:** Chỉ sửa `shared/templates/paper_template/` khi bạn muốn áp dụng thay đổi cho *mọi bài báo tương lai*; nếu `PreToolUse` hook hỏi xác nhận khi sửa templates, hãy kiểm tra kỹ đường dẫn trước khi đồng ý.
3. **Dọn bài mẫu kiểm thử (tùy chọn):** Bài mẫu [2026-smoke-test](file:///home/tmt/data/Harness/Math/papers/2026-smoke-test) dùng để kiểm thử hệ thống; bạn có thể giữ làm tham khảo hoặc xóa bất cứ lúc nào bằng cách xóa `papers/2026-smoke-test/` cùng `~/lean_workspace/Papers/Y2026SmokeTest*`.
4. **Dịch sang tiếng Việt khi cần:** Khi bản `.tex` tiếng Anh đã ổn định, chỉ cần yêu cầu agent dịch từng mục hoặc toàn bài sang tiếng Việt vào một thư mục ghi chú riêng (không ghi đè nguồn `.tex` tiếng Anh).
5. **Mở rộng sang Thống kê sau này:** Khi bắt đầu nghiên cứu Thống kê toán hoặc ứng dụng, chỉ cần bổ sung thêm các kỹ năng như `mc-simulation-rigor` (mô phỏng Monte Carlo, MCSE) và `real-data-reproducibility` vào `.agents/skills/` mà không cần thay đổi cấu trúc hiện tại.
