---
name: idea-brainstorm
description: >-
  Runs an interactive, multi-agent research brainstorming workflow (Step 0) that
  combines diverse mathematical reasoning and creative thinking frameworks to
  develop a raw idea into a persisted, vetted paper blueprint under
  ideas/<yyyy-slug>/. Use when the user presents a rough research idea, wants
  agents to brainstorm and debate directions interactively, or wants to shape an
  idea before paper-bootstrap.
---

# Interactive Multi-Agent Research Brainstorming (Step 0)

Turn a raw mathematical hunch, question, or generalization idea into a vetted, publishable research blueprint persisted in `ideas/<yyyy-slug>/`, with **high user interactivity** at every round.

## Core Rules

1. **Always persist to `ideas/<yyyy-slug>/`:** Initialize an isolated idea folder via `shared/scripts/new_idea.py` before brainstorming so nothing is lost across sessions.
2. **Human-in-the-loop at every round:** Never run all rounds silently end-to-end. After each round, present a clear, intuitive summary in Vietnamese (highlighting key mathematical insights, tradeoffs, and disagreements between agents), update `brainstorm_log.md`, and **pause for user input** (questions, steering, pruning, merging, or asking a specific agent to dig deeper).
3. **Combine reasoning & creative frameworks systematically:** Consult [references/reasoning_toolbox.md](./references/reasoning_toolbox.md) and explicitly apply both creative expansion (Analogy, Mathematical SCAMPER, First-Principles, Inversion) and rigorous reasoning (Deductive, Inductive/Python toy experiments, Abductive, Reductio ad absurdum).
4. **Anti-fabrication & classical coverage:** All prior results cited by the Literature Scout must come from real API lookups (`literature-search-arxiv`, `literature-search-openalex`, **zbMATH Open** `https://api.zbmath.org/v1/document/_search`, and **Semantic Scholar** when needed), tagged `[Verified DOI/arXiv/URL]` (or `[From Memory — Needs API Check]` if recalled from memory — never invent DOIs or papers). arXiv and OpenAlex miss many classical probability/PDE theorems published in pre-1990 journals or Russian/monograph literature, so always cross-check zbMATH Open and standard textbooks (**Kallenberg**, **Petrov**, **Durrett**, **Shiryaev**, **Gut**, **Maz'ya**, **Lieb–Loss**, **Evans**). All numerical/symbolic checks by the Skeptic must be executed with `~/.venv/bin/python` and saved in `ideas/<yyyy-slug>/experiments/`.
5. **Iron-Tight / Zero-Sycophancy Standard for Internal & External Step-0 Audits:** Both internal skeptical passes (**Skeptic** & **Literature Scout** in Rounds 1–2) and external Round 3b novelty audits (`idea_novelty_pack.py`) MUST enforce:
   - Default prior **REJECT / KILL** (zero flattery, no passing `"standard / straightforward"`, no dodging flaws to `"Future work"`).
   - Mandatory **`Top 3 Kill-Shots`**, **Rename / Folklore Test** (translate author terms into 2–3 classical names in neighboring fields), **Vacuity Test** (verify the intersection of hypotheses is nonempty and nontrivial), **100% Claim-by-Claim table** (`VERIFIED / GAP / BROKEN / UNVERIFIED`), and **Quantifier Self-Check before calling any claim `BROKEN`**.
   - On Round `N >= 2` audits, explicitly run the **Anti-Band-Aid Check** (verify fixes from the prior round did not add artificial hypotheses or create new contradictions).
   - Save every internal Skeptic / Literature Scout audit report as a standalone `.md` file in `ideas/<yyyy-slug>/novelty_raw/internal/` (named `round<N>_internal_<role>_<exact-model-id>_<slug>.md` with `<!-- idea-round: N -->` and exact real model ID — never `inherit`) alongside the summary in `brainstorm_log.md`.

## Multi-Agent Roles

Launch isolated subagents via `invoke_subagent` (in parallel where appropriate) so each role argues from a distinct perspective without confirmation bias:

- **Ideator (Divergent Thinker, `TypeName: "self"` or `"research"`):** Generates 3–4 distinct research directions (ranging from safe/incremental to ambitious/breakthrough) using the creative toolbox.
- **Literature Scout (`TypeName: "self"` with literature skills):** Queries arXiv, OpenAlex, **zbMATH Open**, and **Semantic Scholar** to check novelty, map closest known theorems (including pre-1990 classical probability and standard monographs: Kallenberg, Petrov, Durrett, Shiryaev, Gut), and identify genuine research gaps.
- **Skeptic (Counterexample Hunter, `TypeName: "self"`):** Tries to break candidate conjectures via reductio ad absurdum, **triviality tests** (checking whether the result is an immediate corollary of a known theorem via standard rescaling, conditioning, or change of variables), adversarial optimization (`scipy.optimize.differential_evolution`), edge-case distributions (heavy-tailed, degenerate, strongly dependent), and quick Python scripts saved in `ideas/<yyyy-slug>/experiments/`.
- **Proof Architect (`TypeName: "research"` or `"self"`):** Sketches candidate proof architectures, decomposes core lemmas, identifies the main technical bottleneck, and estimates Lean 4 verification feasibility (Tier 1 / 2 / 3).
- **Synthesizer (Coordinator — main agent):** Orchestrates rounds, explains debates clearly in Vietnamese, logs decisions to `brainstorm_log.md`, and maintains `blueprint.md`.

## Interactive 4-Round Protocol

### Round 0 — Seed Capture & Initialization

1. Propose a concise lowercase hyphenated `slug` and initialize the idea folder:
   ```bash
   ~/.venv/bin/python shared/scripts/new_idea.py --slug "<slug>" --title "<Working Idea Title>"
   ```
2. Record the user's raw idea, intuition, constraints, and goals in `ideas/<yyyy-slug>/brief.md`.
3. If the seed idea is broad or ambiguous, ask 1–2 concise clarifying questions before launching Round 1.

### Round 1 — Divergent Expansion & Literature Grounding

1. Invoke **Ideator** and **Literature Scout** in parallel on `ideas/<yyyy-slug>/brief.md`.
2. Require explicit use of at least 3 frameworks from [references/reasoning_toolbox.md](./references/reasoning_toolbox.md) (e.g., Mathematical SCAMPER, Analogical transfer, First-Principles assumption audit).
3. Log findings to `ideas/<yyyy-slug>/brainstorm_log.md` under `## Round 1`.
4. **CHECKPOINT — Pause for user:** Present 3–4 clearly contrasted directions in Vietnamese (intuitive core, novelty vs. prior work, difficulty). Let the user ask questions, eliminate weak branches, combine ideas, or choose 1–2 directions for stress-testing.

### Round 2 — Dialectical Stress-Test & Toy Verification (Repeatable)

1. On the user-selected direction(s), invoke **Skeptic** and **Proof Architect** in parallel.
   - **Skeptic** enforces the **Zero-Sycophancy / Iron-Tight Charter**: runs a **Rename / Folklore Test** and **Triviality Test** (can the candidate theorem be deduced in 3–5 lines from a classical result or recent paper via rescaling/conjugation/conditioning?), runs a **Vacuity Test**, outputs **`Top 3 Kill-Shots`** + a **100% Claim-by-Claim table** (`VERIFIED / GAP / BROKEN / UNVERIFIED`) with an explicit **Quantifier Self-Check** before marking anything `BROKEN`, then writes and runs Python scripts in `ideas/<yyyy-slug>/experiments/` using adversarial optimization (`differential_evolution`) and interval arithmetic (`mpmath.iv`) to test sharp constants, boundary cases, or counterexamples, applying abductive reasoning to explain *why* a conjecture fails if it breaks. Save the Skeptic's unmodified report to `ideas/<yyyy-slug>/novelty_raw/internal/round2_internal_skeptic_<exact-model-id>_<slug>.md`.
   - **Proof Architect** outlines a lemma tree, flags the hardest analytical/probabilistic bottleneck, and suggests a target Lean 4 tier.
2. Log all findings, counterexamples, script paths, and proof sketches to `ideas/<yyyy-slug>/brainstorm_log.md` under `## Round 2`.
3. **CHECKPOINT — Pause for user:** Report breakage points, sharpened hypotheses, and proof bottlenecks clearly. Invite the user to:
   - Cross-examine a specific role (e.g., send a follow-up to Skeptic or Proof Architect),
   - Adjust assumptions or test a new toy example,
   - Run an additional Round 2b if needed, or proceed to Round 3.

### Round 3 — Convergence & Blueprint Approval

1. Score surviving candidate(s) on 4 criteria: **Novelty**, **Technical Depth**, **Proof Feasibility**, and **Python/Lean Verifiability**.
2. Draft the complete `ideas/<yyyy-slug>/blueprint.md` including:
   - Core research question & verified literature gap,
   - Candidate main theorem(s) and standing assumptions,
   - Preliminary proof strategy & key technical bottlenecks,
   - Summary of toy experiments / dead ends to avoid,
   - Concrete promotion settings (`slug`, working English title, target journal/documentclass, target Lean tier).
3. **Round 3b — External Multi-Family Novelty Audit (`idea_novelty_pack.py`, strongly recommended before promotion):**
   Export a ruthless, iron-tight external novelty referee pack (`full/01_hostile_novelty_editor.md` + anti-anchoring `blind/02_blind_novelty_probe.md` + Vietnamese guide `00_HUONG_DAN_GUI_PHAN_BIEN_Y_TUONG_ROUND<N>.md`) requiring each external model (e.g., Claude, GPT/o3, Perplexity, Grok) to return a self-contained `.md` file stamped with its exact model name, round number, and `idea-pack-hash`:
   ```bash
   ~/.venv/bin/python shared/scripts/idea_novelty_pack.py --idea "<yyyy-slug>" --export [--round N]
   ```
   After collecting replies from `>= 2` independent model families, validate and archive them into `ideas/<yyyy-slug>/novelty_raw/round<N>/` and `ideas/<yyyy-slug>/novelty_report.md`:
   ```bash
   ~/.venv/bin/python shared/scripts/idea_novelty_pack.py --idea "<yyyy-slug>" --import --round <N> \
     --review <editor1.md> [--review <editor2.md>] [--blind <blind.md>]
   ```
   Address every fatal flaw, overlap warning, or scope revision flagged before promoting.
4. **CHECKPOINT — Pause for user & human-expert review:** Present the finalized `blueprint.md` (and `novelty_report.md` if Round 3b was run). Before committing heavy proof/Lean effort on an ambitious direction, explicitly recommend sharing `blueprint.md` with a **human domain expert** to sanity-check novelty against folklore and monograph results. Ask whether to:
   - Refine further or run another Round 3b novelty audit,
   - Park the idea in `ideas/<yyyy-slug>/` for later, or
   - Promote immediately to a paper workspace via `paper-bootstrap`:
     ```bash
     ~/.venv/bin/python shared/scripts/new_paper.py --from-idea "<yyyy-slug>" --domain <probability|analysis> --journal amsart --lean-tier <1|2|3>
     ```
