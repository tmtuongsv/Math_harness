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
