# Hướng dẫn giải thích và vận hành Math Research Harness

Tài liệu này giải thích kiến trúc tổng thể và hướng dẫn từng bước cách vận hành **harness nghiên cứu và viết bài báo khoa học lĩnh vực Xác suất – Thống kê** tại workspace `Math_harness/`.

---

## 1. Tổng quan kiến trúc: Mọi thứ nằm ở đâu và vì sao?

Do phân vùng `/mnt/data` sử dụng định dạng `exfat` (không hỗ trợ symlink và hạn chế dung lượng trống cho bộ nhớ đệm `.olean`), hệ thống được chia làm **2 vùng phối hợp chặt chẽ**:

1. **Vùng nghiên cứu và bản thảo (`Math_harness/`):**
   - [AGENTS.md](AGENTS.md): Bộ luật cốt lõi chi phối hành vi của AI agent (tách ngôn ngữ Anh cho LaTeX và Việt cho nhật ký, kỷ luật chứng minh xác suất, cấm bịa trích dẫn, quy ước Python/R/Lean).
   - [SPEC.md](SPEC.md): Đặc tả kỹ thuật gốc của toàn hệ thống.
   - [.agents/](.agents/): Chứa 8 kỹ năng chuyên môn (`skills/`), 3 hook tự động ([hooks.json](.agents/hooks.json)) và bản kê toàn vẹn `integrity.json`.
   - [shared/](shared/): Chứa 14 công cụ dòng lệnh dùng chung (`scripts/`) và khuôn mẫu chuẩn cho ý tưởng mới (`templates/idea_template/`) cùng bài báo mới (`templates/paper_template/`).
   - `ideas/` *(tự tạo khi chạy `new_idea.py`)*: Lưu trữ bền vững từng phiên brainstorm ý tưởng ở Bước 0 (`ideas/<yyyy-slug>/`), gồm `brief.md`, `brainstorm_log.md`, `experiments/` và `blueprint.md`.
   - `papers/` *(tự tạo khi chạy `new_paper.py`)*: Mỗi bài báo là một thư mục độc lập (`papers/<yyyy-slug>/`), không lẫn ký hiệu hay trích dẫn giữa các bài.
   - `00_nhật ký làm việc/` *(tự tạo khi vận hành phiên)*: Nhật ký xuyên phiên giúp khôi phục ngữ cảnh nhanh mà không tốn nhiều token.
2. **Vùng hạ tầng tính toán trên phân vùng `ext4` (cài đặt một lần trên máy làm việc):**
   - **`~/.venv`:** Môi trường Python `3.14.4` (quản lý qua `uv`), cài sẵn `sympy`, `mpmath`, `numpy`, `scipy`, `matplotlib` (được dùng bởi các script và hooks).
   - **`~/lean_workspace/`:** Workspace Lean `v4.36.0` dùng chung một kho `Mathlib` (tag `v4.36.0` kèm cache `.olean` đã tải sẵn), chứa thư viện tái sử dụng `SharedProb` và các module từng bài báo `Papers/<Module>`.

> [!NOTE]
> Nếu bạn cài mới từ bản nén khung harness, các thư mục dữ liệu (`ideas/`, `papers/`, `00_nhật ký làm việc/`) và môi trường ngoài (`~/.venv`, `~/lean_workspace/`) không nằm sẵn trong gói khung mà sẽ được tạo trong bước chuẩn bị môi trường hoặc khi chạy lệnh tạo ý tưởng/bài báo đầu tiên.

---

## 2. Giải thích cơ chế tự động hóa (Skills & Hooks)

### 2.1. Tám kỹ năng chuyên môn (`.agents/skills/`)

Bạn không cần nhớ tên kỹ năng để gọi thủ công — chỉ cần mô tả ý định, agent sẽ tự nạp đúng quy trình từ `.agents/skills/`:

| Kỹ năng | Vai trò chính | Khi nào được kích hoạt |
| :--- | :--- | :--- |
| `idea-brainstorm` | Brainstorm đa agent tương tác theo vòng (kết hợp tư duy sáng tạo & suy luận chặt), lưu kết quả tại `ideas/` | Khi bạn có ý tưởng thô và muốn cùng các agent mài giũa thành đề cương bài báo |
| `paper-bootstrap` | Tạo khung bài báo mới (từ đầu hoặc kế thừa từ `ideas/<slug>/`) và đăng ký module Lean tương ứng | Khi bạn yêu cầu mở một đề tài/bài báo mới |
| `lit-radar-bibtex` | Tìm bài báo thật qua arXiv/OpenAlex, lập ma trận tổng quan và tạo `.bib` chuẩn | Khi tổng quan tài liệu, kiểm tra giả thiết trước đây, thêm trích dẫn |
| `proof-discovery-audit` | Tách bổ đề, kiểm tra giải tích bằng `SymPy`, săn phản ví dụ bằng `Python`, rà checklist độ đo | Khi xây dựng chứng minh mới, kiểm tra bất đẳng thức hoặc tìm lỗ hổng |
| `lean-3tier-verifier` | Kiểm chứng Lean 4 theo 3 cấp độ trong `~/lean_workspace/` | Khi formal hóa định nghĩa, phát biểu định lý hoặc chứng minh bổ đề |
| `latex-paper-authoring` | Soạn LaTeX tiếng Anh theo `docs/notation.md`, nhúng hình R/Python, biên dịch PDF sạch lỗi | Khi viết bài, sửa chứng minh, thêm hình hoặc xuất PDF |
| `adversarial-referee` | Tạo hội đồng gồm 3 phản biện độc lập (Logic, Phản ví dụ, Ký hiệu/Trích dẫn), 1 biên tập viên và bước dựng lại chứng minh "mù" | Khi hoàn thành chứng minh lớn hoặc chuẩn bị hoàn thiện bản thảo |
| `referee-revision-response` | Tổ chức vòng chỉnh sửa theo báo cáo phản biện tạp chí, chạy kiểm chứng lại và soạn thư trả lời point-by-point | Khi nhận báo cáo phản biện thật từ tạp chí và cần viết rebuttal / bản thảo sửa lại |

### 2.2. Ba cổng kiểm soát tự động (`.agents/hooks.json`)

Hệ thống hooks chạy ngầm tự động theo vòng đời của agent:

1. **Bảo vệ hạ tầng (`PreToolUse` — [pre_tool_guard.py](.agents/hooks/pre_tool_guard.py)):** Nếu đã có bài báo trong `papers/` mà agent định sửa `shared/templates/`, `shared/scripts/`, `.agents/` hoặc `AGENTS.md` (đường dẫn được chuẩn hóa nên đường dẫn tương đối cũng bị bắt), hệ thống hỏi xác nhận. Việc tự sửa tay `.harness_state.json` hoặc `bib_verification.json` cũng bị hỏi, vì hai tệp này do script ghi.
2. **Kiểm tra ngay sau khi sửa (`PostToolUse` — [post_edit_verify.py](.agents/hooks/post_edit_verify.py)):** Mỗi khi sửa tệp `.tex` hoặc `.bib`, hook kiểm tra sự khớp giữa `\cite{...}` và `references.bib`, cân bằng `\begin{...}`/`\end{...}`; sửa `.lean` cũng được ghi nhận. Bài vừa sửa được đăng ký vào danh sách `active_papers` trong `.agents/.last_check.json`.
3. **Cổng nhắc trước khi kết thúc lượt (`Stop` — [stop_gate.py](.agents/hooks/stop_gate.py)):** Hook kiểm tra (theo thứ tự) tính toàn vẹn của hạ tầng so với `integrity.json`, rồi với từng bài đang làm việc: citation/môi trường LaTeX, độ mới của bản dịch LaTeX, độ mới và kết quả audit Lean, claims ledger, attribution ledger và xác thực tài liệu tham khảo (offline). Một lỗi được chặn tối đa `HARNESS_STOP_MAX_BLOCKS` lần liên tiếp (mặc định 3); sau đó hook cho dừng nhưng ghi lỗi vào `stop_gate_unresolved` để agent phải báo rõ cho bạn là còn tồn đọng.

---

## 3. Quy trình vận hành chuẩn cho một bài báo mới

Dưới đây là luồng làm việc 8 bước khuyến nghị (từ Bước 0 đến Bước 7) từ lúc chỉ mới có ý tưởng thô đến khi hoàn thiện bản thảo và xử lý phản biện tạp chí.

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

- **Cấp 1 — Statement Check (Nền tối thiểu cho định lý tầng cao):** Viết định nghĩa và phát biểu định lý trong `Statements.lean` với phần chứng minh là `by sorry`. Vì type-check không chứng minh phát biểu Lean trùng ngữ nghĩa với `.tex`, mọi kết quả `lean-t*` **bắt buộc** qua một bước **dịch ngược độc lập Lean $\to$ tiếng Anh** (subagent chỉ đọc `.lean`, rồi đối chiếu từng giả thiết/hằng số/lượng từ với `.tex`) trước khi ghim `-- claim-hash`.
- **Cấp 2 — Core Proof (Mặc định cho bất đẳng thức & bổ đề định lượng then chốt):** Mọi bất đẳng thức then chốt và bổ đề kỹ thuật dễ nhầm dấu/hệ số mặc định nhắm Cấp 2 (chứng minh hoàn chỉnh không còn `sorry` trong `CoreLemmas.lean`, sạch `#print axioms`, chỉ hạ xuống Cấp 1 khi đụng Circuit Breaker thiếu API Mathlib).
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
- Mỗi dòng có cột `Statement hash` (12 ký tự SHA-256 của phát biểu `.tex` đã chuẩn hóa) và `Context hash` (các môi trường `definition`/`assumption`/..., đoạn nằm giữa `% ctx:start` và `% ctx:end`, cùng các macro mà định lý dùng). Sửa định lý hoặc giả thiết/định nghĩa/macro liên quan sẽ báo `STALE` ngay. Script kiểm và tệp Lean gắn hash bằng dòng comment `claim-hash: <label>=<hash>`.
- `py-checked` chỉ có giá trị sau khi chạy `run_py_check.py` thành công với đúng nội dung script hiện tại (script không có `assert`/`raise`/`exit` bị từ chối); `lean-t2`/`lean-t3` phải có symbol xuất hiện trong kết quả `#print axioms` đã ghi và không phụ thuộc `sorryAx`. `py-checked` phải kèm script tồn tại thật; `lean-t*` phải kèm tên Lean; `cited` phải kèm nguồn ngoài.

```bash
~/.venv/bin/python shared/scripts/claims_audit.py --paper "<yyyy-ten-bai-bao>"
# Thêm và điền các cột Statement hash / Context hash còn trống (không ghi đè hash lệch trừ khi thêm --force-sync):
~/.venv/bin/python shared/scripts/claims_audit.py --paper "<yyyy-ten-bai-bao>" --sync-hashes
# Chế độ nghiêm ngặt trước khi nộp (buộc có hash, pin trong script/Lean, và `proved` có `lean-t3` hoặc `referee-reviewed` mới):
~/.venv/bin/python shared/scripts/claims_audit.py --paper "<yyyy-ten-bai-bao>" --strict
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

### Bước 6: Phản biện nội bộ độc lập & phản biện chéo bằng model ngoài

Khi bản thảo tương đối hoàn chỉnh, bạn có 2 cách triển khai `adversarial-referee`:

1. **Chạy trực tiếp trong harness:** Yêu cầu agent *"Chạy phản biện nội bộ (`adversarial-referee`) cho bài báo `<yyyy-ten-bai-bao>`"*. Ba tác nhân phản biện độc lập sẽ kiểm tra chéo từ góc độ logic chứng minh, phản ví dụ, và đồng bộ ký hiệu/trích dẫn; thêm biên tập viên đánh giá tính mới và bước dựng lại chứng minh "mù". Báo cáo cuối được xuất tại `docs/referee_report.md` theo mức độ `Major / Minor / Typo`.
2. **Xuất gói sang model/agent khác họ (khuyến nghị để tránh điểm mù chung):**

```bash
# Xuất 2 gói tự chứa vào papers/<slug>/docs/referee_pack/ (thêm --include-lean nếu muốn kiểm luôn Lean):
~/.venv/bin/python shared/scripts/referee_pack.py --paper "<yyyy-ten-bai-bao>" --export

# Sau khi gửi 01_full_review_pack.md và 02_blind_reconstruction_pack.md cho model ngoài và lưu câu trả lời:
~/.venv/bin/python shared/scripts/referee_pack.py --paper "<yyyy-ten-bai-bao>" --import \
  --review <path/to/full_review.md> --blind <path/to/blind_notes.md>
```

Lệnh `--import` tự đối chiếu `manuscript_hash` để cảnh báo nếu bản thảo đã đổi giữa chừng, kiểm tra đủ 4 tiêu đề rubric rồi lưu vào `docs/referee_report.md` để agent trong harness xử lý từng lỗi `Major` (`M1, M2, ...`), chạy lại toàn bộ audit và đóng dấu `--stamp-referee --models "..."`.

### Bước 7: Xử lý phản biện tạp chí và viết thư trả lời (`referee-revision-response`)

Khi nhận được báo cáo phản biện thật từ tạp chí sau khi nộp bài, hãy yêu cầu agent kích hoạt `referee-revision-response`. Agent sẽ tách từng nhận xét thành mã theo dõi (`R1-1`, `R1-2`, ...) trong `docs/journal_referee_round<N>.md`, thống nhất phương án cho các ý kiến `Major`, chạy lại toàn bộ bộ kiểm chứng (`build_latex.py`, `lean_audit.py`, `claims_audit.py`, `attribution_audit.py`, `verify_bib.py`, `notation_audit.py`), và soạn thư trả lời point-by-point tại `docs/response_to_referees_round<N>.md`.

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
| Kiểm tra sổ theo dõi kết quả (claims ledger) | `~/.venv/bin/python shared/scripts/claims_audit.py --paper "<paper>"` (thêm `--suggest-hypotheses` để in khung `docs/hypotheses.md`) |
| Ký xác nhận phát biểu Lean (người dùng chạy trên terminal thật) | `~/.venv/bin/python shared/scripts/signoff.py --paper "<paper>" --label "<label>"` (hoặc `--list` / `--revoke <label>`) |
| Xác thực tài liệu tham khảo (Crossref, arXiv, zbMATH) | `~/.venv/bin/python shared/scripts/verify_bib.py --paper "<paper>"` |
| Kiểm tra gán nguồn định lý (attribution ledger) | `~/.venv/bin/python shared/scripts/attribution_audit.py --paper "<paper>"` |
| Chạy script kiểm Python và ghi kết quả (cần cho `py-checked`) | `~/.venv/bin/python shared/scripts/run_py_check.py --paper "<paper>" --script code/python/<file>.py` |
| Cổng trước khi nộp bài (chạy toàn bộ audit nghiêm ngặt) | `~/.venv/bin/python shared/scripts/release_gate.py --paper "<paper>"` (thêm `--export` để dựng thư mục `publicPapers/<slug>/`) |
| Duyệt thay đổi hạ tầng harness sau khi đã xem xét | `~/.venv/bin/python shared/scripts/integrity.py --update` |
| Xem trạng thái hash tất cả bài báo | `~/.venv/bin/python shared/scripts/paper_state.py --status` |
| Đóng dấu hash bản thảo vào `referee_report.md` | `~/.venv/bin/python shared/scripts/paper_state.py --paper "<paper>" --stamp-referee --models "..."` |
| Xuất gói phản biện cho model ngoài / nhập báo cáo về | `~/.venv/bin/python shared/scripts/referee_pack.py --paper "<paper>" --export` (và `--import --review ... --blind ...`) |
| Kiểm tra macro & tính nhất quán ký hiệu (`notation.md`) | `~/.venv/bin/python shared/scripts/notation_audit.py --paper "<paper>"` |
| Chạy script Python (`sympy`, `numpy`...) | `~/.venv/bin/python papers/<paper>/code/python/<script>.py` |
| Chạy script R vẽ đồ thị (`ggplot2`) | `Rscript papers/<paper>/code/r/<script>.R` |

---

## 5. Bảo trì và lưu ý vận hành thực tế

1. **Không tạo symlink trong `Math_harness/`:** Vì `/mnt/data` là `exfat`, mọi ánh xạ tới module Lean phải khai báo bằng văn bản trong `papers/<slug>/AGENTS.md` và `docs/proof_map.md`.
2. **Không sửa nhầm khuôn mẫu chung:** Chỉ sửa `shared/templates/paper_template/` khi bạn muốn áp dụng thay đổi cho *mọi bài báo tương lai*; nếu `PreToolUse` hook hỏi xác nhận khi sửa templates, hãy kiểm tra kỹ đường dẫn trước khi đồng ý.
3. **Dọn bài mẫu kiểm thử (nếu có):** Nếu bạn đã tạo bài mẫu kiểm thử `papers/2026-smoke-test/` trong Pha 4, bạn có thể giữ làm tham khảo hoặc xóa bất cứ lúc nào bằng cách xóa `papers/2026-smoke-test/` cùng `~/lean_workspace/Papers/Y2026SmokeTest*`.
4. **Dịch sang tiếng Việt khi cần:** Khi bản `.tex` tiếng Anh đã ổn định, chỉ cần yêu cầu agent dịch từng mục hoặc toàn bài sang tiếng Việt vào một thư mục ghi chú riêng (không ghi đè nguồn `.tex` tiếng Anh).
5. **Mở rộng sang Thống kê sau này:** Khi bắt đầu nghiên cứu Thống kê toán hoặc ứng dụng, chỉ cần bổ sung thêm các kỹ năng như `mc-simulation-rigor` (mô phỏng Monte Carlo, MCSE) và `real-data-reproducibility` vào `.agents/skills/` mà không cần thay đổi cấu trúc hiện tại.
6. **Việc cần làm trước khi tuyên bố `formally verified` (v3):** Trước khi ghi *"formally verified"*, *"machine-checked"* hoặc *"Lean"* trong abstract, cần hoàn tất `docs/hypotheses.md` (bảng không rỗng & bảng cắt giả thiết) và **chính người dùng** mở terminal thật chạy `~/.venv/bin/python shared/scripts/signoff.py --paper "<paper>" --label "<label>"` để đọc đối chiếu `.tex`–Lean và gõ mã xác nhận 8 ký tự cho mọi claim thuộc `R_lean` (agent không thể tự ký).

---

## 6. Lưu ý khi chuyển `Math_harness` sang máy Linux khác

Toàn bộ script lõi trong `shared/scripts/` và `.agents/hooks/` đều dùng đường dẫn tương đối theo gốc repo (`REPO_ROOT`) hoặc tương đối theo thư mục `$HOME` (`~`), nên việc chép `Math_harness/` sang máy Linux mới rất đơn giản. Chỉ cần lưu ý **3 đường dẫn ngoài repo**:

1. **Môi trường Python (`~/.venv/bin/python`):** Đã dùng `~` nên chỉ cần tạo lại môi trường ảo tại `~/.venv` trên máy mới (cài các gói khai báo trong `pyproject.toml`) là toàn bộ hook và script chạy ngay.
2. **Thư mục Lean 4 dùng chung (`~/lean_workspace/`):** Đã dùng `~` nên chỉ cần khởi tạo lại `~/lean_workspace/` (Lean `v4.36.0` + `mathlib4` tag `v4.36.0`, chạy `lake exe cache get`) và chép các module bài báo trong `~/lean_workspace/Papers/` sang máy mới.
3. **Thư mục phát hành công khai (`publicPapers/`):**
   - Hiện là **đường dẫn tuyệt đối duy nhất trong code**: [release_gate.py](shared/scripts/release_gate.py) mặc định đọc biến môi trường `HARNESS_PUBLIC_ROOT`, nếu không đặt thì rơi về `/mnt/data/publicPapers`.
   - **Không nên đưa `publicPapers/` vào bên trong `Math_harness/`** để tránh lồng hai kho git (`nested git repos`) và tránh đẩy nhầm tài liệu nội bộ/nháp lên repo công khai; nên đặt **ngang hàng** với `Math_harness/` (ví dụ `../publicPapers`).
   - Khi chuyển sang máy Linux mới không có `/mnt/data`, chỉ cần đặt biến môi trường `export HARNESS_PUBLIC_ROOT="<đường-dẫn-tới>/publicPapers"` hoặc cập nhật mặc định trong `shared/scripts/release_gate.py` sang `REPO_ROOT.parent / "publicPapers"` (rồi chạy `integrity.py --update`).
