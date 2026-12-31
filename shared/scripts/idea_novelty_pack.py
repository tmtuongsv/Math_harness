#!/usr/bin/env python3
"""Export ruthless Step-0 idea novelty referee packs for external models and import/validate replies.

Directory layout created by ``--export``:
    ideas/<slug>/novelty_pack/round<N>/
      00_HUONG_DAN_GUI_PHAN_BIEN_Y_TUONG_ROUND<N>.md
      full/
        01_hostile_novelty_editor.md      (blueprint + literature context -> ruthless Editor audit)
      blind/
        02_blind_novelty_probe.md         (theorems & setup ONLY; author lit/claims stripped)
      manifest.json

Directory layout created by ``--import``:
    ideas/<slug>/novelty_raw/round<N>/
      <verbatim imported .md files>
      round<N>_merged.md
      round<N>_manifest.json
    ideas/<slug>/novelty_report.md        (stamped summary + full critiques)

Usage:
    ~/.venv/bin/python shared/scripts/idea_novelty_pack.py --idea <slug> --export [--round N]
    ~/.venv/bin/python shared/scripts/idea_novelty_pack.py --idea <slug> --import [--round N] \\
        --review <editor1.md> [--review <editor2.md>] [--blind <blind1.md>]
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import re
import shutil
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
IDEAS_DIR = REPO_ROOT / "ideas"

PACK_HASH_RE = re.compile(r"<!--\s*idea-pack-hash:\s*([0-9a-f]{8,64})\s*-->", re.I)
ROUND_RE = re.compile(r"<!--\s*idea-round:\s*(\d+)\s*-->", re.I)
MODEL_RE = re.compile(r"<!--\s*reviewer-model:\s*(.+?)\s*-->", re.I)
ROLE_RE = re.compile(r"<!--\s*reviewer-role:\s*(.+?)\s*-->", re.I)
ROUND_DIR_RE = re.compile(r"^round(\d+)$", re.I)

EDITOR_VERDICT_RE = re.compile(
    r"\b(GO\s+WITH\s+SCOPE\s+REVISION|GO|PIVOT|KILL)\b",
    re.I,
)
BLIND_VERDICT_RE = re.compile(
    r"\b(GENUINELY\s+NEW|PARTIALLY\s+KNOWN|LIKELY\s+FOLKLORE|SUSPECTED\s+FALSE)\b",
    re.I,
)

EDITOR_REQUIRED_HEADINGS = (
    "Overall Verdict",
    "Overlap",
    "Triviality",
    "Fatal Flaw",
    "Venue Calibration",
    "Mandatory Conditions",
)
BLIND_REQUIRED_HEADINGS = (
    "Blind Verdict",
    "Prior-Art Recognition",
    "Theorem-by-Theorem",
    "Most Surprising",
)


def _utc_now() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")


def resolve_idea_dir(idea_arg: str) -> Path:
    raw = idea_arg.strip().strip("/")
    p = Path(raw)
    if p.is_dir() and (p / "blueprint.md").is_file():
        return p.resolve()
    cand = IDEAS_DIR / raw
    if cand.is_dir():
        return cand.resolve()
    matches = sorted(d for d in IDEAS_DIR.glob(f"*{raw}*") if d.is_dir())
    if len(matches) == 1:
        return matches[0].resolve()
    raise SystemExit(f"Idea directory not found for '{idea_arg}' under {IDEAS_DIR}")


def blueprint_hash(idea_dir: Path) -> str:
    bp = idea_dir / "blueprint.md"
    if not bp.is_file():
        raise SystemExit(f"Missing {bp}. Draft Round 3 blueprint.md before exporting a novelty pack.")
    norm = bp.read_bytes().replace(b"\r\n", b"\n")
    return hashlib.sha256(norm).hexdigest()[:12]


def next_round_number(idea_dir: Path) -> int:
    max_r = 0
    for base in (idea_dir / "novelty_pack", idea_dir / "novelty_raw"):
        if base.is_dir():
            for child in base.iterdir():
                m = ROUND_DIR_RE.match(child.name)
                if m:
                    max_r = max(max_r, int(m.group(1)))
    return max_r + 1


def detect_model_family(model_name: str) -> str:
    s = model_name.lower()
    for fam, needles in (
        ("claude", ("claude", "anthropic", "sonnet", "opus", "haiku")),
        ("openai", ("gpt", "o1", "o3", "o4", "openai", "chatgpt")),
        ("gemini", ("gemini", "google", "neon", "carbon", "helium", "hydrogen")),
        ("grok", ("grok", "xai")),
        ("deepseek", ("deepseek",)),
        ("perplexity", ("perplexity", "sonar")),
        ("qwen", ("qwen",)),
        ("llama", ("llama", "meta")),
        ("mistral", ("mistral", "mixtral")),
    ):
        if any(n in s for n in needles):
            return fam
    return "other"


def extract_blind_excerpt(blueprint_text: str) -> str:
    """Extract only the mathematical setting and candidate theorems, stripping literature & author novelty claims."""
    # Prefer explicit markers if present
    m_mark = re.search(
        r"<!--\s*blind-theorems:start\s*-->(.*?)<!--\s*blind-theorems:end\s*-->",
        blueprint_text,
        re.S | re.I,
    )
    if m_mark:
        body = m_mark.group(1).strip()
    else:
        # Fallback: extract Section 3 (Target Main Theorem(s) & Standing Assumptions)
        m_sec3 = re.search(
            r"(^##\s*3\..*?)(?=^##\s*4\.|\Z)",
            blueprint_text,
            re.M | re.S,
        )
        if not m_sec3:
            raise SystemExit(
                "Could not locate `<!-- blind-theorems:start -->` or `## 3.` section in blueprint.md for blind probe."
            )
        body = m_sec3.group(1).strip()

    # Strip obvious citation/novelty leaks inside blind excerpt if any slipped in
    cleaned_lines: list[str] = []
    for line in body.splitlines():
        if re.search(r"Closest prior results|Exact research gap|Target Documentclass|Venue", line, re.I):
            continue
        cleaned_lines.append(line)
    return "\n".join(cleaned_lines).strip()


def build_hostile_editor_pack(idea_dir: Path, bp_text: str, bp_hash: str, round_num: int) -> str:
    slug = idea_dir.name
    out_fn = f"round{round_num}_novelty_editor_<model-slug>_{slug}.md"
    ex_fn = f"round{round_num}_novelty_editor_claude-opus-4-6_{slug}.md"
    bandaid_sec = ""
    if round_num >= 2:
        bandaid_sec = (
            f"\n8. `## 8. Round {round_num} Anti-Band-Aid Audit`\n"
            f"   Explicitly check whether the author's revisions after Round {round_num - 1} merely bandaged flaws by adding artificial/unrealistic hypotheses, silently weakening main theorems, or introducing new contradictions elsewhere in the blueprint."
        )

    return f"""<!-- idea-pack-slug: {slug} -->
<!-- idea-round: {round_num} -->
<!-- idea-pack-hash: {bp_hash} -->
<!-- pack-type: hostile_novelty_editor -->
<!-- generated-at: {_utc_now()} -->

# RUTHLESS STEP-0 IDEA NOVELTY & RIGOR AUDIT — ROUND {round_num}

## Your Role & Non-Negotiable Standards (Zero-Sycophancy / Iron-Tight Charter)

You are a **hostile, uncompromising Senior Editor** at a top pure-mathematics journal (such as *Annals of Probability*, *Journal of Functional Analysis*, *Calc. Var. PDE*, or *J. Geom. Anal.*) conducting a **pre-manuscript desk-rejection & novelty gate** on a research blueprint BEFORE the author invests weeks writing LaTeX and Lean 4 proofs.

**Operating rules (STRICT — Guilty Until Proven Innocent):**
1. **Default prior is REJECT / KILL.** Assume every claim of "new", "sharp", "first", or "surprising" is overclaimed, folklore, or subtly broken until proven otherwise. **Zero flattery, zero diplomatic padding, zero opening praise.**
2. **Zero tolerance for hand-waving or "Future work" dodging:** Never accept `"standard"`, `"straightforward"`, `"easily seen"`, or `"similarly"` on trust. Missing hypotheses, unproved edge cases, or weak positioning are **Major / Kill-Shot flaws**, never `"Future work"`.
3. **Evidence-Locked Harshness & Quantifier Self-Check:** Every Kill-Shot or Fatal Flaw MUST specify (a) exact blueprint location/claim, (b) exact failure mechanism, and (c) minimal concrete fix. **Before declaring any candidate theorem `BROKEN` or alleging a counterexample, write down the exact quantifier order (`∀` vs. `∃`) and verify on a concrete instance that your counterexample satisfies EVERY hypothesis.**
4. **Zero fabricated citations:** If you have web/literature search access, actively search arXiv, MathSciNet/zbMATH, and major monographs. Tag EVERY external citation as `[Verified DOI/arXiv/URL]` or `[From Memory — Needs API Check]`. **Never invent DOIs, theorem numbers, or papers.**
5. **Active Falsification & 100% Coverage:** Actively construct at least 1–2 extreme boundary tests (e.g., `N = 1`, `k ≡ 0`, reducible groups, heavy tails / atomic mixtures, critical exponents, sign flips, degenerate domains) to break or collapse the claims, and rate EVERY candidate theorem/lemma in the Claim-by-Claim table (`VERIFIED` / `GAP` / `BROKEN` / `UNVERIFIED` — mark anything not checked deeply as `UNVERIFIED`, never rubber-stamp `OK`).
6. **Output format & filename (MANDATORY):** Return your entire review as a **single self-contained Markdown (`.md`) file** named:
   `{out_fn}`
   (for example: `{ex_fn}` — replace `<model-slug>` with your exact lowercase model name and version, e.g., `claude-opus-4-6`, `gpt-6`, `o3-pro`, `grok-4.5`, `perplexity-sonar-pro`).
   Your file MUST begin with this exact metadata header (replacing `<YOUR_EXACT_MODEL_NAME>` with your real model name & version — placeholders or `inherit` will be rejected by our importer):

```markdown
<!-- idea-pack-slug: {slug} -->
<!-- idea-round: {round_num} -->
<!-- idea-pack-hash: {bp_hash} -->
<!-- reviewer-role: novelty_editor -->
<!-- reviewer-model: <YOUR_EXACT_MODEL_NAME> -->
```

## Required Sections (Include ALL Headings Verbatim)

1. `## 1. Overall Verdict`
   State exactly ONE verdict token on the first line: **`GO`** | **`GO WITH SCOPE REVISION`** | **`PIVOT`** | **`KILL`**, followed by a blunt 2–3 sentence justification (zero flattery).
2. `## 2. Top 3 Kill-Shots`
   Mandatory even under `GO` or `GO WITH SCOPE REVISION`: list the **3 sharpest desk-reject weaknesses** that a hostile senior referee would use to kill this project right now, each with `(location/claim, exact mechanism, minimal fix)`.
3. `## 3. Overlap, Folklore & Rename Test Audit`
   **Rename / Folklore Test:** Strip the author's terminology and translate each main claim into 2–3 classical names used in neighboring fields (PDE, harmonic analysis, Dirichlet forms, spectral geometry, probability). List every overlapping or dangerously close prior paper/monograph (tagged `[Verified DOI/arXiv/URL]` or `[From Memory — Needs API Check]`) and classify each as `EXACT OVERLAP`, `CLOSE PRECEDENT`, or `VERIFIED GAP`.
4. `## 4. Triviality, Vacuity & Claim-by-Claim Audit Table`
   Include a Markdown table covering **100% of candidate theorems/propositions/lemmas** with columns: `Claim | Rigor Status (VERIFIED/GAP/BROKEN/UNVERIFIED) | Depth Rating (KILL/TRIVIAL/INCREMENTAL/SOLID/BREAKTHROUGH) | Triviality & Vacuity Check`. Explicitly run a **Vacuity Test**: is the set of objects satisfying all standing hypotheses simultaneously nonempty and genuinely nontrivial?
5. `## 5. Fatal Flaw, Active Falsification & Hypothesis-Gap Hunt`
   Actively try to BREAK every theorem statement with at least 1–2 concrete extreme-regime probes (boundary regimes, singular weights, function-space completions, boundary vanishing, sign of potentials, degenerate dimensions/multiplicities, overclaimed equivalences). Include an explicit quantifier self-check before calling any claim `BROKEN`.
6. `## 6. Honest Significance, "So What?" & Cut-the-Fat Venue Calibration`
   Suppose every theorem is 100% true: does it actually clear the bar of the target journals? Give a brutally honest venue calibration (`Reach` / `Target` / `Safe` / `Unpublishable`), state which journals would desk-reject and why, identify any **bloat / filler results to cut immediately**, and name the single mathematical upgrade (if any) that would raise the paper by a full tier.
7. `## 7. Mandatory Conditions Before Writing LaTeX`
   Numbered list of concrete changes, cuts, or verifications the author MUST complete before promoting this blueprint to `papers/`.{bandaid_sec}

---

## Author Blueprint Under Audit (`ideas/{slug}/blueprint.md`)

{bp_text.strip()}
"""


def build_blind_novelty_probe(idea_dir: Path, bp_text: str, bp_hash: str, round_num: int) -> str:
    slug = idea_dir.name
    blind_body = extract_blind_excerpt(bp_text)
    out_fn = f"round{round_num}_blind_novelty_<model-slug>_{slug}.md"
    ex_fn = f"round{round_num}_blind_novelty_gpt-6_{slug}.md"

    return f"""<!-- idea-pack-slug: {slug} -->
<!-- idea-round: {round_num} -->
<!-- idea-pack-hash: {bp_hash} -->
<!-- pack-type: blind_novelty_probe -->
<!-- generated-at: {_utc_now()} -->

# BLIND NOVELTY & COUNTEREXAMPLE PROBE — ROUND {round_num}

## Instructions (No Author Bibliography Shown — Anti-Anchoring & Zero-Sycophancy Protocol)

Below are **ONLY** the mathematical definitions and candidate theorems of a proposed pure-mathematics paper. The author's literature survey, novelty claims, and target journals have been **deliberately stripped** so you are not anchored by the author's framing.

**Operating rules (STRICT):**
1. **Default prior is skeptical — zero flattery.** Try to recognize known theorems in disguise (**Rename / Folklore Test**), expose 3–5 line reductions to classical literature, check for **vacuous hypotheses**, and construct explicit extreme-regime counterexamples (**Active Falsification**).
2. **Quantifier Self-Check before calling `BROKEN` / `SUSPECTED FALSE`:** Before alleging a counterexample, write down the exact quantifier order (`∀` vs. `∃`) and explicitly verify on a concrete instance that your counterexample satisfies EVERY stated hypothesis.
3. **Zero fabricated citations.** Tag every prior-art citation `[Verified DOI/arXiv/URL]` or `[From Memory — Needs API Check]`. Never invent DOIs or theorem numbers.
4. **Output format & filename (MANDATORY):** Return your response as a **single self-contained Markdown (`.md`) file** named:
   `{out_fn}`
   (for example: `{ex_fn}` — include your exact model name/version and round number).
   Your file MUST begin with this exact metadata header (replace `<YOUR_EXACT_MODEL_NAME>` with your real model name & version — never `inherit`):

```markdown
<!-- idea-pack-slug: {slug} -->
<!-- idea-round: {round_num} -->
<!-- idea-pack-hash: {bp_hash} -->
<!-- reviewer-role: blind_novelty -->
<!-- reviewer-model: <YOUR_EXACT_MODEL_NAME> -->
```

## Required Sections (Include ALL Headings Verbatim)

1. `## 1. Blind Verdict`
   State exactly ONE token on the first line: **`GENUINELY NEW`** | **`PARTIALLY KNOWN`** | **`LIKELY FOLKLORE`** | **`SUSPECTED FALSE`**, with a sharp 2–3 sentence verdict (zero flattery).
2. `## 2. Top 3 Kill-Shots (Blind)`
   List the 3 sharpest weaknesses, hidden overlaps, or suspected counterexamples you spotted without seeing the author's framing.
3. `## 3. Independent Prior-Art Recognition (Rename / Folklore Test)`
   Without seeing the author's bibliography: translate the statements into neighboring fields' terminology. Which existing theorems, papers, or monographs come to mind immediately? Tag each ref `[Verified DOI/arXiv/URL]` or `[From Memory — Needs API Check]`.
4. `## 4. Theorem-by-Theorem Triviality, Vacuity & Counterexample Audit`
   Cover **100% of candidate claims** in a table/list with status (`VERIFIED` / `GAP` / `BROKEN` / `UNVERIFIED`), inspecting each for: (i) concrete extreme-case counterexamples (with quantifier self-check), (ii) vacuity or missing side conditions, and (iii) triviality.
5. `## 5. Most Surprising vs. Weakest Claim`
   Identify (a) which single result (if true and new) carries genuine top-journal value, and (b) which claim looks weakest, most incremental, or should be cut immediately.

---

## Stripped Mathematical Statements (No Literature / No Novelty Framing)

{blind_body}
"""


def build_vietnamese_guide(
    idea_dir: Path,
    out_dir: Path,
    round_num: int,
    bp_hash: str,
) -> str:
    slug = idea_dir.name
    anti_band_aid_clause = (
        f" (5) `Round {round_num} Anti-Band-Aid Audit` kiểm tra xem các bản sửa từ vòng trước có che lỗ hổng bằng giả thiết gượng ép hay làm suy yếu định lý chính không,"
        if round_num >= 2
        else ""
    )
    return f"""# Hướng Dẫn Gửi Phản Biện Tính Mới Vòng Ý Tưởng — Round {round_num}

- **Ý tưởng:** `{slug}`
- **Mã băm `blueprint.md`:** `{bp_hash}`
- **Quy tắc vàng:** **1 phiên chat mới hoàn toàn = 1 tệp `.md` trả về**, dùng tối thiểu **2 họ mô hình độc lập** (ví dụ: **Claude** + **GPT/o3** hoặc **Perplexity** + **Grok**).

---

## 1. Gửi Phản Biện Đầy Đủ (*Hostile Novelty Editor*)

- **Đính kèm duy nhất:** `full/01_hostile_novelty_editor.md`
- **Gợi ý mô hình:**
  - **Chat 1 (Claude Opus/Sonnet hoặc GPT/o3):** Thẩm định sâu cấu trúc toán học, phản ví dụ, Rename/Folklore Test và Vacuity Test.
  - **Chat 2 (Perplexity / mô hình có tìm kiếm web — khuyên dùng để quét tài liệu 2023–2026):** Gửi cùng tệp `full/01_hostile_novelty_editor.md` để quét trùng lặp trực tiếp trên arXiv / MathSciNet / tạp chí.
- **Câu prompt copy-paste sẵn:**

```text
Hãy đóng vai Tổng biên tập phản biện tính mới gay gắt nhất (Hostile Novelty Editor, Round {round_num}, hash `{bp_hash}`) và thực hiện đúng toàn bộ hướng dẫn trong tệp đính kèm. Cấm khen xã giao, mặc định giả định từ chối (KILL) cho đến khi kiểm chứng; bắt buộc có đủ: (1) `# Top 3 Kill-Shots`, (2) Rename/Folklore Test dịch sang ngôn ngữ các nhánh lân cận để săn trùng lặp tài liệu, (3) Vacuity & Triviality Test + Active Falsification trên các miền biên cực trị (tự kiểm tra thứ tự lượng từ `∀` vs `∃` trước khi gọi bất kỳ phát biểu nào là `BROKEN`), (4) Bảng kiểm phủ 100% toàn bộ định lý đề xuất (`VERIFIED`/`GAP`/`BROKEN`/`UNVERIFIED`),{anti_band_aid_clause} và gắn thẻ trích dẫn `[Verified DOI/arXiv/URL]` hoặc `[From Memory — Needs API Check]`. Giữ nguyên đầy đủ các thẻ metadata ở đầu file (`<!-- idea-pack-slug: {slug} -->`, `<!-- idea-round: {round_num} -->`, `<!-- idea-pack-hash: {bp_hash} -->`, `<!-- reviewer-role: novelty_editor -->`, `<!-- reviewer-model: <tên-mô-hình-thật-của-bạn> -->`), xuất đúng 1 tệp Markdown tên `round{round_num}_novelty_editor_<model-slug>_{slug}.md`.
```

- **Lưu file trả về** (đặt ngay vào `ideas/{slug}/novelty_pack/round{round_num}/replies/`):
  - `round{round_num}_novelty_editor_<model-slug>_{slug}.md`

## 2. Gửi Phản Biện Mù Tài Liệu (*Blind Novelty Probe* — Chống Thiên Kiến Neo)

- **Đính kèm duy nhất:** `blind/02_blind_novelty_probe.md` *(đã cắt sạch danh sách tài liệu & lời tự đánh giá tính mới của tác giả)*
- **Quan trọng:** Mở **một phiên chat hoàn toàn mới** (tốt nhất ở họ mô hình khác) và **CHỈ** gửi tệp `blind/02_blind_novelty_probe.md`, tuyệt đối không gửi kèm `blueprint.md` hay tệp ở mục 1.
- **Câu prompt copy-paste sẵn:**

```text
Hãy thực hiện kiểm tra tính mới mù tài liệu (Blind Novelty Probe, Round {round_num}, hash `{bp_hash}`) theo đúng hướng dẫn trong tệp đính kèm. Đừng tin mặc định bất kỳ phát biểu nào là mới hay đúng; bắt buộc có đủ: (1) `## 1. Blind Verdict` (`GENUINELY NEW` | `PARTIALLY KNOWN` | `LIKELY FOLKLORE` | `SUSPECTED FALSE`), (2) `## 2. Top 3 Kill-Shots (Blind)`, (3) `## 3. Independent Prior-Art Recognition (Rename / Folklore Test)` (gắn thẻ `[Verified DOI/arXiv/URL]` hoặc `[From Memory — Needs API Check]`), (4) `## 4. Theorem-by-Theorem Triviality, Vacuity & Counterexample Audit` phủ 100% định lý (tự kiểm tra lượng từ trước khi gọi `BROKEN`), và (5) `## 5. Most Surprising vs. Weakest Claim`. Giữ nguyên đầy đủ các thẻ metadata đầu file (`<!-- idea-pack-slug: {slug} -->`, `<!-- idea-round: {round_num} -->`, `<!-- idea-pack-hash: {bp_hash} -->`, `<!-- reviewer-role: blind_novelty -->`, `<!-- reviewer-model: <tên-mô-hình-thật-của-bạn> -->`), xuất đúng 1 tệp Markdown tên `round{round_num}_blind_novelty_<model-slug>_{slug}.md`.
```

- **Lưu file trả về:**
  - `round{round_num}_blind_novelty_<model-slug>_{slug}.md`

---

## 3. Nhập & Kiểm Chứng Kết Quả Vào Harness

Sau khi lưu các tệp `.md` trả về, chạy lệnh:

```bash
~/.venv/bin/python shared/scripts/idea_novelty_pack.py --idea {slug} --import --round {round_num} \\
  --review <duong_dan_editor_1.md> \\
  --review <duong_dan_editor_2.md> \\
  --blind <duong_dan_blind.md>
```

Script sẽ tự động:
1. Kiểm tra khớp `idea-pack-hash = {bp_hash}`, khớp số vòng `Round {round_num}`, tên mô hình thật (chặn placeholder), đủ các mục bắt buộc và phán quyết rõ ràng.
2. Lưu nguyên văn toàn bộ phản hồi vào `ideas/{slug}/novelty_raw/round{round_num}/` (theo dõi Git).
3. Sinh bản tổng hợp **`ideas/{slug}/novelty_report.md`** (sẽ tự động được copy sang `papers/<slug>/docs/` khi chạy `new_paper.py --from-idea {slug}`).
"""


def do_export(idea_dir: Path, round_num: int | None) -> int:
    bp_path = idea_dir / "blueprint.md"
    bp_text = bp_path.read_text(encoding="utf-8")
    bp_hash = blueprint_hash(idea_dir)
    rnum = round_num if round_num is not None else next_round_number(idea_dir)

    out_dir = idea_dir / "novelty_pack" / f"round{rnum}"
    full_dir = out_dir / "full"
    blind_dir = out_dir / "blind"
    (out_dir / "replies").mkdir(parents=True, exist_ok=True)
    full_dir.mkdir(parents=True, exist_ok=True)
    blind_dir.mkdir(parents=True, exist_ok=True)

    editor_md = build_hostile_editor_pack(idea_dir, bp_text, bp_hash, rnum)
    blind_md = build_blind_novelty_probe(idea_dir, bp_text, bp_hash, rnum)
    guide_md = build_vietnamese_guide(idea_dir, out_dir, rnum, bp_hash)

    editor_path = full_dir / "01_hostile_novelty_editor.md"
    blind_path = blind_dir / "02_blind_novelty_probe.md"
    guide_path = out_dir / f"00_HUONG_DAN_GUI_PHAN_BIEN_Y_TUONG_ROUND{rnum}.md"

    editor_path.write_text(editor_md, encoding="utf-8", newline="\n")
    blind_path.write_text(blind_md, encoding="utf-8", newline="\n")
    guide_path.write_text(guide_md, encoding="utf-8", newline="\n")

    manifest = {
        "idea": idea_dir.name,
        "round": rnum,
        "blueprint_hash": bp_hash,
        "created_at": _utc_now(),
        "files": {
            "editor": str(editor_path.relative_to(out_dir)),
            "blind": str(blind_path.relative_to(out_dir)),
            "guide": str(guide_path.relative_to(out_dir)),
        },
    }
    (out_dir / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8", newline="\n")

    print(f"Exported idea novelty pack: {out_dir}")
    print(f"  blueprint_hash: {bp_hash}")
    print(f"  guide:          {guide_path}")
    print(f"  editor pack:    {editor_path}")
    print(f"  blind pack:     {blind_path}")
    return 0


def validate_reply(path: Path, expected_hash: str, expected_round: int, role_kind: str) -> dict:
    if not path.is_file():
        raise SystemExit(f"Reply file not found: {path}")
    text = path.read_text(encoding="utf-8")
    errors: list[str] = []

    mh = PACK_HASH_RE.search(text)
    if not mh:
        errors.append("missing `<!-- idea-pack-hash: ... -->` header")
    elif mh.group(1).lower() != expected_hash.lower():
        errors.append(f"idea-pack-hash mismatch: got {mh.group(1)}, expected {expected_hash}")

    mr = ROUND_RE.search(text)
    if not mr:
        errors.append("missing `<!-- idea-round: N -->` header")
    elif int(mr.group(1)) != expected_round:
        errors.append(f"idea-round mismatch: got {mr.group(1)}, expected {expected_round}")

    mm = MODEL_RE.search(text)
    model_name = mm.group(1).strip() if mm else ""
    if (
        not model_name
        or "<" in model_name
        or "YOUR_" in model_name.upper()
        or model_name.upper() in ("MODEL", "INHERIT")
    ):
        errors.append(f"missing or placeholder `<!-- reviewer-model: ... -->` header (got {model_name!r})")

    req_headings = EDITOR_REQUIRED_HEADINGS if role_kind == "editor" else BLIND_REQUIRED_HEADINGS
    for h in req_headings:
        if not re.search(rf"^#+\s+.*{re.escape(h)}", text, re.M | re.I):
            errors.append(f"missing required section heading containing '{h}'")

    # Soft rigor warnings (v3.2 iron-tight charter; non-blocking for backward compatibility)
    if not re.search(r"^#+\s+.*kill[\s-]*shots?", text, re.M | re.I):
        print(f"WARNING (v3.2 rigor): {path.name}: missing `Top 3 Kill-Shots` section", file=sys.stderr)
    if role_kind == "editor" and not re.search(r"\b(VERIFIED|GAP|BROKEN|UNVERIFIED)\b", text):
        print(f"WARNING (v3.2 rigor): {path.name}: missing Claim Audit Table statuses (`VERIFIED`/`GAP`/`BROKEN`/`UNVERIFIED`)", file=sys.stderr)
    if role_kind == "editor" and expected_round >= 2 and not re.search(r"anti[\s-]*band[\s-]*aid", text, re.I):
        print(f"WARNING (v3.2 rigor): {path.name}: Round {expected_round} reply missing Anti-Band-Aid Audit section", file=sys.stderr)

    verdict_re = EDITOR_VERDICT_RE if role_kind == "editor" else BLIND_VERDICT_RE
    # Look inside section 1
    sec1_m = re.search(r"^##\s*1\..*?(?=^##\s*2\.|\Z)", text, re.M | re.S)
    sec1_text = sec1_m.group(0) if sec1_m else text[:800]
    mv = verdict_re.search(sec1_text)
    verdict = re.sub(r"\s+", " ", mv.group(1).upper()) if mv else ""
    if not verdict:
        errors.append(f"missing valid verdict token in Section 1 for role '{role_kind}'")

    if errors:
        raise SystemExit(
            f"Validation FAILED for {path.name}:\n  - " + "\n  - ".join(errors)
        )

    return {
        "file": path.name,
        "role": role_kind,
        "model": model_name,
        "family": detect_model_family(model_name),
        "verdict": verdict,
        "sha256": hashlib.sha256(text.encode("utf-8")).hexdigest()[:12],
        "text": text,
    }


def do_import(idea_dir: Path, round_num: int, reviews: list[Path], blinds: list[Path]) -> int:
    if not reviews and not blinds:
        raise SystemExit("Provide at least one --review or --blind file to import.")
    bp_hash = blueprint_hash(idea_dir)

    validated: list[dict] = []
    for p in reviews:
        validated.append(validate_reply(p, bp_hash, round_num, "editor"))
    for p in blinds:
        validated.append(validate_reply(p, bp_hash, round_num, "blind"))

    raw_dir = idea_dir / "novelty_raw" / f"round{round_num}"
    raw_dir.mkdir(parents=True, exist_ok=True)

    for src in list(reviews) + list(blinds):
        dst = raw_dir / src.name
        if src.resolve() != dst.resolve():
            shutil.copy2(src, dst)

    families = sorted({v["family"] for v in validated})
    models_str = ", ".join(f"{v['role']}={v['model']}" for v in validated)

    merged_parts = [
        f"# Merged Idea Novelty Reviews — `{idea_dir.name}` (Round {round_num})",
        "",
        f"- **Blueprint hash:** `{bp_hash}`",
        f"- **Imported at:** `{_utc_now()}`",
        f"- **Model families ({len(families)}):** `{', '.join(families)}`",
        "",
    ]
    for v in validated:
        merged_parts.extend([
            "---",
            f"## Source: `{v['file']}` (`{v['role']}` | `{v['model']}` | family `{v['family']}` | verdict `{v['verdict']}`)",
            "",
            v["text"].strip(),
            "",
        ])
    merged_text = "\n".join(merged_parts)
    (raw_dir / f"round{round_num}_merged.md").write_text(merged_text, encoding="utf-8", newline="\n")

    manifest = {
        "idea": idea_dir.name,
        "round": round_num,
        "blueprint_hash": bp_hash,
        "imported_at": _utc_now(),
        "families": families,
        "reviews": [
            {k: v[k] for k in ("file", "role", "model", "family", "verdict", "sha256")}
            for v in validated
        ],
    }
    (raw_dir / f"round{round_num}_manifest.json").write_text(
        json.dumps(manifest, indent=2) + "\n", encoding="utf-8", newline="\n"
    )

    # Write stamped novelty_report.md
    report_lines = [
        f"<!-- blueprint-hash: {bp_hash} -->",
        f"<!-- novelty-round: {round_num} -->",
        f"<!-- novelty-models: {models_str} -->",
        f"<!-- novelty-families: {', '.join(families)} -->",
        f"<!-- novelty-stamped-at: {_utc_now()} -->",
        "",
        f"# Step-0 Idea Novelty Audit Report — `{idea_dir.name}`",
        "",
        f"- **Round:** {round_num}",
        f"- **Blueprint hash:** `{bp_hash}`",
        f"- **Independent model families ({len(families)}):** `{', '.join(families)}`",
        "",
        "## Reviewer Verdict Matrix",
        "",
        "| File | Role | Model | Family | Verdict | SHA-256 |",
        "| :--- | :--- | :--- | :--- | :---: | :---: |",
    ]
    for v in validated:
        report_lines.append(
            f"| `{v['file']}` | `{v['role']}` | `{v['model']}` | `{v['family']}` | **{v['verdict']}** | `{v['sha256']}` |"
        )
    report_lines.extend([
        "",
        "## Full Archived Reviews",
        "",
        f"Verbatim files and merged bundle archived under `novelty_raw/round{round_num}/`.",
        "",
        merged_text,
    ])
    report_path = idea_dir / "novelty_report.md"
    report_path.write_text("\n".join(report_lines), encoding="utf-8", newline="\n")

    print(f"Imported {len(validated)} idea novelty review(s) for {idea_dir.name} (Round {round_num})")
    print(f"  families ({len(families)}): {', '.join(families)}")
    print(f"  report:   {report_path}")
    print(f"  archive:  {raw_dir}")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Export/import ruthless Step-0 idea novelty referee packs.")
    ap.add_argument("--idea", required=True, help="Idea slug under ideas/ (e.g. 2026-dunkl-hardy-symmetry-breaking)")
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument("--export", action="store_true", help="Export Round N hostile editor + blind novelty packs")
    mode.add_argument("--import", dest="do_import_flag", action="store_true", help="Validate & import external replies")
    ap.add_argument("--round", type=int, default=None, help="Review round number (auto-increments on --export if omitted)")
    ap.add_argument("--review", action="append", default=[], help="Path to external hostile novelty editor .md reply")
    ap.add_argument("--blind", action="append", default=[], help="Path to external blind novelty probe .md reply")
    args = ap.parse_args()

    idea_dir = resolve_idea_dir(args.idea)
    if args.export:
        return do_export(idea_dir, args.round)
    if args.round is None:
        raise SystemExit("--round N is required with --import.")
    return do_import(
        idea_dir,
        args.round,
        [Path(p) for p in args.review],
        [Path(p) for p in args.blind],
    )


if __name__ == "__main__":
    raise SystemExit(main())
