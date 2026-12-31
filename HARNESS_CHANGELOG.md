# Harness Changelog (for the agent) — read once, then follow `AGENTS.md`

This file explains what changed in the verification tooling and what to do about papers that already exist.
It does not replace `AGENTS.md`; the rules there stay authoritative.

## v2 — what changed

| Area | New behaviour | What you must do differently |
| :--- | :--- | :--- |
| Claims ledger | New column `Context hash` next to `Statement hash`. It covers definitional environments (`definition`, `assumption`, `hypothesis`, `condition`, `notation`, `convention`, `setting`, `setup`), text between `% ctx:start` and `% ctx:end`, and the macros a claim uses. | Wrap standing assumptions written as prose in `% ctx:start` ... `% ctx:end`. After editing an assumption/definition/macro, re-verify, then `claims_audit.py --paper <slug> --sync-hashes --force-sync`. |
| `py-checked` | Counts only after a recorded passing run of the *current* script. Scripts without `assert`/`raise`/`exit` are refused; a recorded failing run is an error. | Run `shared/scripts/run_py_check.py --paper <slug> --script code/python/<file>.py` after every change to a check script. |
| `lean-t2` / `lean-t3` | `lean_audit.py --build` stores the real `#print axioms` results; `claims_audit.py` checks every such ledger row against them (symbol present, no `sorryAx`). | List each claimed symbol in `CoreLemmas.lean` / `AxiomAudit.lean` with `#print axioms`, and re-run `lean_audit.py --build` after any Lean or ledger change. |
| Referee review | `--stamp-referee` refuses reports without non-empty `Overall Verdict`, `Editor Assessment`, `Major Issues`, `Blind Proof Reconstruction` headings, and stores a per-claim fingerprint snapshot. `referee-reviewed` goes stale per claim. | Write the report with those exact headings. Re-stamp after each referee round. Do not add `referee-reviewed` to claims that were not examined. |
| Stop hook | Gates only papers being worked on (git-dirty, edited via hooks, or Lean files newer than the last audit). A failing check blocks up to 3 times (`HARNESS_STOP_MAX_BLOCKS`), then the stop is allowed and the problem is logged to `stop_gate_unresolved`. | If you cannot fix a blocked check, say so plainly in your final message. Never claim the work is finished while a check is unresolved. |
| Integrity | `.agents/integrity.json` holds hashes of hooks, scripts, skills, templates, `AGENTS.md` and this file. The Stop hook blocks when they differ. | Tell the user exactly what changed and why. Run `shared/scripts/integrity.py --update` **only after the user confirms**. |
| Guard | `pre_tool_guard` asks before edits to `shared/`, `.agents/`, `AGENTS.md` and before hand-edits of `.harness_state.json` / `bib_verification.json`. | Never hand-edit those two state files; re-run the script that owns them. |
| Bibliography | `verify_bib.py` also compares volume and first page with Crossref; a mismatch is `weak`. | Fix the `.bib` or record a genuine human check with `--mark-manual KEY --note "..."`. |
| Attribution | Warns about `\cite{key}` beside "by the ... theorem" wording with no locator and no ledger row. | If a specific result is used, cite `Theorem X.Y in \cite{key}` and add a ledger row. |
| Release | `release_gate.py --paper <slug>` runs the whole pre-submission gate; `--export` stages `publicPapers/<slug>/` with `submission/` git-ignored. | Run it before any export. README / LICENSE / CITATION.cff remain the user's decision. |

## Migration checklist for papers that already exist (do once per paper, when you next touch it)

1. `claims_audit.py --paper <slug> --sync-hashes` — adds and fills `Statement hash` / `Context hash`. Review any reported mismatch before using `--force-sync`.
2. If the ledger has `lean-t2`/`lean-t3` rows: `lean_audit.py --paper <slug> --build` so the axiom results are recorded.
3. For every `py-checked` row: run `run_py_check.py` on its script.
4. Reports stamped before v2 have no per-claim snapshot and fall back to the whole-manuscript hash; re-stamp after the next referee round.
5. Optional, needs network: `verify_bib.py --paper <slug>` once, to apply the volume/page comparison to cached entries (offline checks stay valid without it).

## Known limits (do not over-claim)

- `Context hash` is coarse: any assumption or definition change marks every row stale.
- A proof is linked to its claim only via `\ref` in `\begin{proof}[...]` or by directly following the claim environment.
- The integrity manifest is tamper-evident, not tamper-proof.
- `run_py_check.py` proves a script ran and could fail, not that it tests the right thing.
- Referee-report checks are structural; they cannot judge the quality of the review.

---

## v3 — what changed

| Area | New behaviour | What you must do differently |
| :--- | :--- | :--- |
| Non-vacuity & ablation (`docs/hypotheses.md`) | Two machine-checked tables: Table A (`nonvacuity`: `lean:<named_theorem>`, `py:<script>`, `n/a:<reason >= 20 chars>`) and Table B (`ablation`: per-hypothesis `needed`/`redundant`/`unknown` with counterexample or `drop`/`keep:<reason >= 20 chars>`). Required for claims in abstract `% claims:` or `lean-t3` (warnings in normal mode, errors in `--strict`). | Create `docs/hypotheses.md` (use `claims_audit.py --paper <slug> --suggest-hypotheses` for a starter Table B), name Lean non-vacuity witnesses `theorem nonvac_<label>` (never anonymous `example`), pin `# claim-hash:` in `py:` scripts, run `run_py_check.py`, and run `claims_audit.py --sync-hashes`. |
| Lean statement hash (`lean_statement.py`) | Hashes theorem/lemma type signatures (excluding proof bodies) plus all module/`SharedProb` definitions and `variable`/`universe`/`open`/`set_option` context lines. | Proof-only edits in Lean do not invalidate human signoffs, while changing a signature, `def`, or `variable` does. |
| Human signoff (`signoff.py`, `docs/human_signoff.json`) | Every `R_lean` claim (`lean-t3` or abstract claim with a `Lean symbol`) requires a human signoff matching `(statement_hash, context_hash, lean_statement_hash)`. `signoff.py` refuses non-TTY with exit code 3; `human_signoff.json` is committed and guarded by `pre_tool_guard.py`. | **Never** sign on the user's behalf or hand-edit `human_signoff.json`. Ask the user to run `shared/scripts/signoff.py --paper <slug> --label <label>` in a real terminal. |
| Abstract formal-verification lint | If the abstract mentions "formally verified" / "machine-checked" / "formalized" / "Lean" while any `R_lean` claim lacks a valid signoff, `claims_audit --strict` fails. | Do not claim formal verification in the abstract until all `R_lean` signoffs are valid. |
| Status & release gate | `paper_state.py --status` shows `signoffs=<valid>/<required>`; `release_gate.py` prints signoff statuses and checks `docs/hypotheses.md` when required claims exist. | Check `paper_state.py --status` and `release_gate.py --paper <slug>` before submission. |

### Migration checklist for existing papers (v3)

1. When you next touch a paper, create `docs/hypotheses.md` (you can run `claims_audit.py --paper <slug> --suggest-hypotheses` to seed Table A/B).
2. Run `claims_audit.py --paper <slug> --sync-hashes` to fill `Statement hash` and `Context hash` in both `proof_map.md` and `hypotheses.md`.
3. For any claim in `R_lean`, the user runs `~/.venv/bin/python shared/scripts/signoff.py --paper <slug> --label <label>` in an interactive terminal.

### Known limits (v3)

- `docs/hypotheses.md` checks that evidence exists, ran, and matches current hashes — it cannot judge whether a counterexample or non-vacuity witness is mathematically strong.
- `lean_statement.py` uses a column-0 regex/bracket heuristic, not a full Lean 4 parser; custom macros or notations outside the module/`SharedProb` may fall outside the hash.


---

## v3.1 — what changed

| Area | New behaviour | What you must do differently |
| :--- | :--- | :--- |
| Two-tier lifecycle checklist (`checklist.py`, `docs/checklist.md`) | Live 10-step Tier 1 machine-verified audit (`T1`–`T10`, never self-ticked) + 6-step Tier 2 human milestones (`H1`–`H6`: author read-through, target venue, `--export`, arXiv, journal submission, post-submission revision) + canonical single `NEXT STEP`. Also accessible via `paper_state.py --checklist` and `checklist.py --all`. | Run `checklist.py --paper <slug> --init --sync` on existing papers (created automatically for new papers via `new_paper.py`). **Never** check off `H1`–`H6` without explicit human confirmation. |
| Referee history & multi-family rigor (`T9`) | `paper_state.py --stamp-referee` and `referee_pack.py --import` append timestamped entries to `referee_history` in `.harness_state.json`. `checklist.py` checks distinct model families (`claude`, `openai`, `gemini`, `deepseek`, etc.) and flags `WARN` if fewer than 2 independent model families reviewed the paper. | Always pass accurate `--models "..."` when stamping and run cross-model external reviews via `referee_pack.py` on at least 2 distinct model families before submission. |
| Two-level release gate (`release_gate.py --level submit`) | Default `--level draft` preserves existing strict technical checks and prints a 1-line lifecycle summary; `--level submit` additionally enforces `>= 2` independent model families, clean git tree for `papers/<slug>/`, and human checkbox `H1` checked in `docs/checklist.md`. | Use `release_gate.py --paper <slug> --level submit` before final arXiv/journal export. |

---

## v3.2 — what changed

| Area | New behaviour | What you must do differently |
| :--- | :--- | :--- |
| Iron-Tight / Zero-Sycophancy Review Charter (`referee_pack.py`, `idea_novelty_pack.py`, `adversarial-referee`, `idea-brainstorm`, `referee_rubric.md`) | Unifies both Step-0 idea novelty audits and full-manuscript refereeing (external AND internal subagents) under a single uncompromising charter: default prior `Reject`/`Kill`, zero flattery, zero tolerance for `"standard/straightforward/by density"` hand-waving or `"Future work"` dodging, mandatory **`# Top 3 Kill-Shots`**, **100% Claim-by-Claim Audit Table** (`VERIFIED`/`GAP`/`BROKEN`/`UNVERIFIED`), **Active Falsification** on pure-math extreme regimes (probability + functional inequalities/PDEs), **Evidence-Locked Quantifier Self-Check** before declaring any claim `BROKEN`, `[Verified DOI/arXiv/URL]` vs. `[From Memory — Needs API Check]` citation tags, **Rename/Folklore & Vacuity tests**, and **Lean Scope Fidelity** check. | Always embed the v3.2 charter in every internal subagent prompt (`Referee A/B/C`, `Editor`, `Blind`, `LeanBlind`, `Skeptic`, `Literature Scout`) and use the refreshed exported packs for external models. |
| Round 2+ Anti-Band-Aid Audit | Both `referee_pack.py --export --round N` and `idea_novelty_pack.py --export --round N` automatically inject `# Round N Anti-Band-Aid Audit` whenever `N >= 2` to catch artificial hypotheses, silent theorem weakenings, or new contradictions introduced by Round `N - 1` patches. | Always pass `--round N` on revision rounds; `--import` emits loud `WARNING`s (non-blocking for backward compatibility) if Kill-Shots, Claim Audit Table statuses, or Round 2+ Anti-Band-Aid sections are missing. |
| Uniform standalone `.md` archiving with real model IDs | Rejects `inherit` as a model placeholder in both `referee_pack.py --import` and `idea_novelty_pack.py --import`. Internal subagents MUST also archive verbatim standalone `.md` files (`round<N>_internal_<role>_<exact-model-id>_<slug>.md`) under `docs/referee_raw/round<N>/` or `ideas/<slug>/novelty_raw/internal/`. | Never write `inherit` in `referee-model`, `blind-model`, or `reviewer-model` headers; archive every internal subagent report alongside external reports. |
