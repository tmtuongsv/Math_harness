---
name: adversarial-referee
description: >-
  Runs an independent, multi-perspective adversarial peer review of a paper
  draft using isolated subagents or run_workflow (proof rigor, counterexample
  hunting, notation/citation/Lean sync, Editor novelty check, and blind proof
  reconstruction), then stamps docs/referee_report.md with the manuscript hash.
  Use after completing a major proof or before finalizing a manuscript.
---

# Adversarial Peer Review

Evaluate the manuscript with **uncompromising, iron-tight journal-referee standards** (Zero-Sycophancy Charter: *guilty until proven innocent*) using isolated context so reviewers do not inherit author confirmation bias. **Both internal subagent rounds and external cross-model rounds MUST obey the exact same rigor charter and standalone `.md` deliverable format.**

## Zero-Sycophancy / Iron-Tight Charter (Applies to ALL Internal & External Roles)

Embed these mandatory rules in every subagent prompt (Referee A/B/C, Editor, Blind, LeanBlind):
- **Default prior is REJECT.** Zero flattery, zero diplomatic softening, zero opening praise.
- **Zero hand-waving or "Future work" dodging:** Never accept `"standard"`, `"straightforward"`, `"easily seen"`, `"similarly"`, `"by density"`, or `"integration by parts"` on trust. Any unverified jump or missing convergence/boundary/regularity justification is a **GAP (Major Issue)**, never `"Future work"`.
- **Mandatory `# Top 3 Kill-Shots`:** Every full review (and Editor / Referee A / Blind pass) MUST name the 3 sharpest desk-reject weaknesses an *Annals of Probability* / *JFA* / *Calc. Var. PDE* referee would use to reject, even under `Minor Revision`.
- **Evidence-Locked Harshness & Quantifier Self-Check:** Every Major issue / Kill-Shot MUST give `(file:line / label, failure mechanism, minimal concrete fix)`. **Before calling any claim `BROKEN` or alleging a counterexample, explicitly verify the quantifier order (`∀` vs. `∃`) and test on a concrete instance that your counterexample satisfies EVERY hypothesis.** Tag prior-art citations `[Verified DOI/arXiv/URL]` or `[From Memory — Needs API Check]` — never fabricate references.
- **Active Falsification (Pure Mathematics):** Actively attack extreme regimes (probability: degenerate/atomic/heavy-tailed/lattice/Bernoulli `p → 0`; inequalities & PDEs: `N = 1, 2`, `k ≡ 0`, reducible groups, critical exponents `p = N` or `d_k = 2`, boundary/singularity cutoffs, `W ≥ 0` vs. signed `W`) and hand-verify at least one explicit constant or critical IBP/limit-swap step.
- **100% Claim-by-Claim Audit Table (Anti-Skimming):** Every Referee A / full review MUST output a table covering EVERY `\label{thm:|lem:|prop:|cor:...}` with status `VERIFIED` / `GAP` / `BROKEN` / `UNVERIFIED` (honestly mark uninspected proofs `UNVERIFIED`; never rubber-stamp `OK`).
- **Round 2+ Anti-Band-Aid Audit:** On Round `N >= 2`, explicitly check whether Round `N - 1` fixes hid flaws behind artificial hypotheses, silently weakened main theorems, or created new contradictions elsewhere.
- **Standalone `.md` Deliverable with Real Model Name (Internal & External):** Every internal subagent MUST return/save a standalone `.md` file archived verbatim in `docs/referee_raw/round<N>/round<N>_internal_<role>_<exact-model-id>_<slug>.md` with top metadata headers `<!-- referee-round: N -->`, `<!-- referee-pack-hash: <hash> -->`, and `<!-- referee-model: <exact-model-id> -->` (or `<!-- blind-model: <exact-model-id> -->`). **Never write `inherit` or a placeholder as the model name.**

## Execution

1. **Multi-model & isolated dispatch:** Run `run_workflow` (or parallel `invoke_subagent` calls with `TypeName: "research"` or `"self"`) using the rubric in [references/referee_rubric.md](./references/referee_rubric.md). Whenever multiple models are available, assign distinct model tiers (`pro` vs `inherit`/`flash`) AND for submission rigor use **at least one genuinely independent model family** (e.g., Claude / OpenAI / DeepSeek alongside Gemini — a different tier inside the same family is *not* a different family). Record exact model IDs for the report stamp.
   - **Referee A (Proof Rigor & Post-Blind Diff):** Audits `manuscript/`, `docs/proof_map.md`, and `docs/hypotheses.md` line-by-line for logical leaps, missing convergence/measurability/integrability conditions, quantifier errors, and flags any hypothesis lacking a counterexample (Table B) or any main claim lacking a non-vacuity witness (Table A). After the Blind Prover finishes, Referee A compares the blind sticking points and hidden assumptions against `04_proofs.tex` (sequential unblinding).
   - **Referee B (Assumptions & Counterexamples):** Attempts to break theorem claims using Python scripts in `code/python/` (saved with fixed seeds so they are reproducible) and checks for redundant assumptions. Always state explicitly that failure to find a counterexample applies only within the searched domain, not as a proof of correctness.
   - **Referee C (Notation, Citations & Lean Sync):** Cross-checks `docs/notation.md`, `literature/references.bib` (`check_citations.py`, `verify_bib.py`), the attribution ledger in `docs/lit_matrix.md` (`attribution_audit.py`; spot-check quoted statements against source PDFs), `lean_audit.py` status, and the claims ledger (`claims_audit.py`). **Does NOT perform the blind Lean back-translation itself** — receives the structured output from the isolated Lean Back-Translator subagent below and compares it against `.tex`.
   - **Editor (Novelty, Significance & Positioning):** Reads `manuscript/main.tex` (abstract), `01_intro.tex` (contribution statement), `03_main_results.tex`, and `docs/lit_matrix.md`, **and performs an independent literature search** (not relying solely on the author's `lit_matrix.md`) to catch omitted prior work. Flags overclaiming and assesses venue fit. (An AI Editor complements but never replaces a human domain expert's judgment on novelty.)
2. **Two-Tier Blind Proof Reconstruction & Isolated Lean Back-Translation:**
   - First run `~/.venv/bin/python shared/scripts/referee_pack.py --paper "<slug>" --export [--with-canary]` so all blind inputs are stripped consistently (comments, `\iffalse`, nested/`proof*`/custom proof envs removed; `leak_scan` warnings checked; `strip_version` stamped).
   - **Blind Proof Prover (two separate isolated sessions, zero `.tex` workspace access):** Run **Tier 0** (`blind/02_blind_tier0_pack.md`, definitions + headline theorems only) in its own fresh session first, save its output, and **then** run **Tier 1** (`blind/02_blind_reconstruction_pack.md`) in a second fresh session so Tier 1 is not anchored by Tier 0. Require structured 5-field output (`Strategy`, `Hidden assumptions`, `Stuck at`, `Confidence`, `Suspected false / too strong`) for **every** `\label{...}` present in that pack. Comparing Tier 0 vs. Tier 1 isolates the genuinely creative lemmas. Prefer an independent model family for Blind (and ideally Referee A); avoid the cheapest tier (`flash`) for Referee C's Lean comparison.
   - **Blind Lean Back-Translator (isolated session, Lean-only):** For every `lean-t*` claim, give **only** `docs/referee_pack/blind/03_lean_backtranslation_pack.md` (docstrings and comments stripped, zero `.tex`). Require structured output (`Quantifiers & domains`, `Hypotheses`, `Conclusion`, `Coercions / junk-value risks`, `Vacuity witness`, `Axioms / sorry`). Pass that output to Referee C for comparison against `.tex`.
3. **Archive EVERY internal role's standalone `.md` & log sessions:** Save each internal subagent's unmodified `.md` reply verbatim in `docs/referee_raw/round<N>/round<N>_internal_<role>_<exact-model-id>_<slug>.md` (stamped with `<!-- referee-round: N -->`, `<!-- referee-pack-hash: <hash> -->`, and the exact real model ID — never `inherit`) and log every internal session to `docs/referee_events.jsonl`:
   ```bash
   ~/.venv/bin/python shared/scripts/paper_state.py --paper "<slug>" --record-event \
     --role <A|B|C|Editor|Blind|LeanBlind> --model-id <exact-model-id> [--session-id <id>] [--canary hit|miss|none]
   ```
   Referee B records its searched parameter domain, evaluation count, and minimum safety margin; Editor records independent search queries and any prior work absent from `docs/lit_matrix.md`.
4. **Track structured findings & compute assurance (`R6`, `R3`, `R8`):**
   - Record every finding in `docs/referee_findings.json` via `referee_findings.py --paper "<slug>" --init|--add|--set-status` and run `--audit` (must have zero open `major` findings before verdict `Accept`/`Minor Revision` or submission).
   - Generate the residual-risk and `L0–L4` table (plus top-10 Human Escalation Shortlist) via `referee_assurance.py --paper "<slug>"`.
   - Aggregate findings and tables into `papers/<slug>/docs/referee_report.md` following `references/referee_rubric.md`.
5. Address every `Major` issue, re-run `build_latex.py`, `lean_audit.py --build`, `claims_audit.py`, `attribution_audit.py`, `verify_bib.py --offline`, and `referee_findings.py --audit`.
6. **Stamp the report** so staleness is machine-detectable. The stamp refuses a report without non-empty `Overall Verdict` (Accept / Minor Revision / Major Revision / Reject), `Editor Assessment`, `Major Issues` and `Blind Proof Reconstruction` headings, or with TODO/TBD placeholders. It stores the current manuscript hash and a per-claim fingerprint snapshot (statement, context, proof and dependencies):
   ```bash
   ~/.venv/bin/python shared/scripts/paper_state.py --paper "<slug>" --stamp-referee --models "A=<model>,B=<model>,C=<model>,Editor=<model>,Blind=<model>"
   ```
   Add `referee-reviewed` to a claims-ledger row in `docs/proof_map.md` only for claims actually examined in this round. For `--level submit`, record human novelty confirmation in `docs/novelty_signoff.json` (`reviewer`, `date`, `scope`, `verdict`).

## Cross-Model / External Refereeing (`referee_pack.py`)

When you want an external model family (e.g., Claude, GPT, o3, DeepSeek in another UI or CLI) to review the draft without sharing context with the authoring agent:

1. **Export separated `full/` and `blind/` packs with explicit review round number** (`--round N`; auto-increments to `docs/referee_pack/round<N>/` when omitted. `full/` holds `01_full_review_pack.md` + `<slug>.pdf`; `blind/` holds **only** proof-stripped `02_blind_reconstruction_pack.md`, `02_blind_tier0_pack.md`, and `03_lean_backtranslation_pack.md` if Lean files exist; optional `--with-canary` writes `canary_key.json` strictly outside `blind/`. Every exported prompt embeds `<!-- referee-round: N -->` and requires the external model to save its reply as `round<N>_<role>_<model-slug>_<slug>.md` with the exact round number and model name):
   ```bash
   ~/.venv/bin/python shared/scripts/referee_pack.py --paper "<slug>" --export --round <N> [--include-lean] [--with-canary]
   ```
2. Send `round<N>/full/01_full_review_pack.md` to one or more external models and send **only** `round<N>/blind/` to an isolated session; save their `.md` replies (named `round<N>_<role>_<model-slug>_<slug>.md`).
3. **Import and validate** the external report(s) into `docs/referee_report.md` (blocks on missing/mismatched `referee-pack-hash`, round mismatch when `--round <N>` is passed, missing/placeholder model headers, missing `\label{...}` coverage in blind notes, or missing rubric headings; automatically archives every verbatim source `.md`, `round<N>_merged.md`, and `round<N>_manifest.json` in git-tracked `docs/referee_raw/round<N>/`, and records `round`, `pack_hash`, `import_hash`, `strip_version`, and `canary` in hash-chained `docs/referee_events.jsonl`):
   ```bash
   ~/.venv/bin/python shared/scripts/referee_pack.py --paper "<slug>" --import --round <N> --review <full_review.md> --blind <blind_notes.md> [--canary hit|miss]
   ```
4. Address all `Major` issues (`M1, M2, ...`), re-run the full audit suite, and stamp `docs/referee_report.md` with the exact external model names (`--models "A=...,Blind=..."`).
