# Math Research Harness — Core Rules

This workspace (`Math_harness/`) is a shared research harness for **pure probability theory, functional inequalities, and partial differential equations (PDEs)** (with modular support for mathematical statistics).

## 1. Language & Scope Separation

- **Manuscripts & formal docs (`papers/*/manuscript/**/*.tex`, `papers/*/docs/notation.md`, `papers/*/docs/proof_map.md`):** Write in concise, publication-grade **English** (AMS / *Annals of Probability* / *Bernoulli* style). Global Vietnamese typography rules do **not** apply inside English `.tex` or technical English docs.
- **User communication & worklogs (`00_nhật ký làm việc/`):** Follow the user's Vietnamese language and typography rules. The worklog is the user-facing, cross-session record; per-paper mathematical notes live in `papers/<slug>/docs/research_log.md`.
- **Single Source of Truth (SSOT):** `.tex` is the sole manuscript source. Never maintain parallel `.qmd` manuscript duplicates; Vietnamese translations are derived only on explicit request after the English draft stabilizes.

## 2. Anti-Fabrication & Verification Discipline

- **Zero fabricated citations:** Every entry in `literature/references.bib` must come from verified API lookups (`literature-search-arxiv`, `literature-search-openalex`, or official DOI/publisher metadata). Never invent authors, years, venues, or DOIs.
- **Verify symbolic and numeric claims:** Never assert non-trivial algebraic simplifications, asymptotic expansions, derivatives, integrals, or concentration constants without checking them via `~/.venv/bin/python` (`sympy`, `mpmath`, `numpy`, `scipy`).
- **Rigor in proofs (domain-specific):**
  - *Probability & statistics:* Every theorem/lemma must explicitly state the probability space $(\Omega, \mathcal{F}, \mathbb{P})$, filtration $(\mathcal{F}_t)$ if applicable, measurability, integrability ($\mathbb{E}|X| < \infty$, $L^p$), $\sigma$-finiteness, and mode of convergence ($\xrightarrow{a.s.}$, $\xrightarrow{p}$, $\xrightarrow{d}$, $L^p$).
  - *Functional inequalities & PDEs (Hardy, Sobolev, Rellich, CKN, weighted $L^p$):* Explicitly state the ambient domain $\Omega \subset \mathbb{R}^N$ (regularity, boundedness, punctures), exact function spaces ($C_c^\infty(\Omega)$, $C_c^\infty(\Omega \setminus \{0\})$, $W_0^{1,p}(\Omega)$, $D^{1,p}(\mathbb{R}^N)$), density at critical exponents, explicit cutoff justification for vanishing boundary/singularity terms during integration by parts, local integrability, and distinction between sharp constants vs. attainability of extremizers.
  - Explicitly name convergence/compactness/interchange theorems (MCT, Fatou, DCT, Vitali, Fubini–Tonelli, Brezis–Lieb, Rellich–Kondrachov) whenever used.

## 3. Multi-Paper Isolation & Shared Infrastructure

- Keep pre-paper brainstorming ideas isolated under `ideas/<yyyy-slug>/` (`brief.md`, `brainstorm_log.md`, `experiments/`, `blueprint.md`) using the `idea-brainstorm` skill (Step 0) with interactive user checkpoints after each round, before promoting approved ideas to `papers/` via `new_paper.py --from-idea <yyyy-slug>`.
- Keep each paper isolated under `papers/<yyyy-slug>/` with its own `AGENTS.md`, `docs/`, `literature/references.bib`, `code/`, and `manuscript/`.
- **Do not create symlinks inside `Math_harness/`** (`/mnt/data` is `exfat`). Reference each paper's Lean module via its local `AGENTS.md` and `docs/proof_map.md`.
- **Python vs. R division of labor:**
  - Use **Python** (`~/.venv/bin/python`) for symbolic checks (`sympy`, `mpmath`), counterexample search, and edge-case numerical tests (`numpy`, `scipy`).
  - Use **R** (`Rscript`) for publication-quality figures (`ggplot2` -> `manuscript/figures/*.pdf`) and statistical experiments.

## 4. Lean 4 Three-Tier Verification (`~/lean_workspace/`)

- All Lean modules share one `Mathlib` checkout at `~/lean_workspace/` (`leanprover/lean4:v4.36.0`, `mathlib4` tag `v4.36.0`). Always run `lake` commands inside `~/lean_workspace/`.
- Check `papers/<slug>/docs/proof_map.md` for each result's target tier:
  - **Tier 1 (Statement Check — baseline for high-level theorems):** Definitions + theorem/lemma signatures with `by sorry` must type-check via `lake build Papers.<Module>.Statements`. Because type-checking alone does not prove semantic equivalence with `.tex`, every `lean-t*` claim **must** pass an independent **Lean-to-English back-translation** check (subagent reading only `.lean`, then compared against `.tex`) before pinning `-- claim-hash: <label>=<hash>`.
  - **Tier 2 (Core Proof — default for core inequalities & quantitative lemmas):** Key inequalities, algebraic/combinatorial/analytic bounds, and high-risk technical lemmas default to Tier 2 (proved without `sorry` in `CoreLemmas.lean`, checked with `#print axioms`), falling back to Tier 1 only on a documented Circuit Breaker Mathlib gap.
  - **Tier 3 (Full Formalization):** Complete zero-`sorry` formalization across `Definitions`, `CoreLemmas`, and `MainTheorem`.
- **Circuit breaker:** If blocked > 5 consecutive fix attempts on a missing Mathlib API, stop, document the gap in `docs/proof_map.md`, keep Tier 1 `sorry` annotated, and report to the user.
- **Trust surface:** A tier claim counts only after `~/.venv/bin/python shared/scripts/lean_audit.py --paper <slug> --build` passes. It parses the real `#print axioms` output: only `propext`, `Classical.choice`, `Quot.sound` are allowed (`sorryAx` only below Tier 3); `native_decide` (`Lean.ofReduceBool`), user `axiom`s, `unsafe`, `implemented_by`/`extern` are always rejected. Tier 3 modules must contain an `AxiomAudit.lean` with `#print axioms` for every public theorem.
- The Stop hook blocks while a Lean edit has no passing `lean_audit.py --build`, or while the last audit reported problems.
- `lean_audit.py --build` records the real `#print axioms` results (with the Lean hash) in the paper state. Every ledger row marked `lean-t2`/`lean-t3` is checked against them by `claims_audit.py`: each named Lean symbol must appear in the `#print axioms` output (list it in `CoreLemmas.lean` / `AxiomAudit.lean`) and may not depend on `sorryAx` or any non-standard axiom. A ledger edited after the last audit, or Lean files changed after it, make that check an error until `lean_audit.py --build` is re-run.

## 4b. Claims Ledger

- `papers/<slug>/docs/proof_map.md` contains a machine-readable claims ledger between `<!-- claims-ledger:start -->` and `<!-- claims-ledger:end -->` with columns `Label | Kind | Statement hash | Context hash | Status | Check script | Lean symbol | External sources | Notes`.
- Status tokens: `stated`, `conjecture`, `sketch`, `proved`, `cited`, `py-checked`, `lean-t1`, `lean-t2`, `lean-t3`, `referee-reviewed`.
- Every `\label{thm:|lem:|prop:|cor:|conj:|claim:...}` needs a ledger row with its normalized 12-hex `Statement hash`. Editing a theorem statement in `.tex` invalidates the hash (`STALE` error). Check scripts and Lean files pin the verified hash with `claim-hash: <label>=<hash>`.
- The `Context hash` covers what the statement hash cannot see: every definitional environment of the manuscript (`definition`, `assumption`, `hypothesis`, `condition`, `notation`, `convention`, `setting`, `setup`), any text wrapped in `% ctx:start` ... `% ctx:end` (use it for standing assumptions written as prose in the setup section), and the macros the claim uses (transitively). Changing any of them marks the row `STALE`; re-verify, then `claims_audit.py --paper <slug> --sync-hashes --force-sync`.
- `py-checked` only counts after `~/.venv/bin/python shared/scripts/run_py_check.py --paper <slug> --script code/python/<file>.py` recorded a passing run of the *current* script content. A script that contains no `assert`/`raise`/`exit` cannot fail and is refused; a recorded failing run is an error even outside `--strict`.
- The abstract must declare its claims with a `% claims: thm:a, lem:b` comment; the abstract and introduction may only announce claims whose status contains `proved`, `lean-t3`, or `cited`.
- Check with `~/.venv/bin/python shared/scripts/claims_audit.py --paper <slug>` (use `--sync-hashes` to add the hash columns and populate empty cells, and `--strict` before submission so `proved` requires `lean-t3` or a `referee-reviewed` stamp that is still valid for that claim); the Stop hook runs the audit on the pending paper.

## 4c. Bibliography Verification & Attribution

- Every cited BibTeX entry must be verified by `~/.venv/bin/python shared/scripts/verify_bib.py --paper <slug>` (Crossref / arXiv / DataCite / zbMATH Open; cache in `literature/bib_verification.json`). The check compares title, the first two authors, year and, when both sides have them, volume and first page (a mismatch is `weak`, because theorem locators depend on pages). Accepted statuses: `verified`, `verified-search`, `manual-verified`. `--mark-manual KEY --note "..."` is only allowed after a genuine check of the source.
- Every theorem-level citation (`\cite[Thm~X]{key}`, `Theorem~X in~\cite{key}`) needs a row in the attribution ledger of `docs/lit_matrix.md` (exact statement with page; `Use` = `used` / `comparison` / `background`; for `used`, a hypothesis-by-hypothesis check in our setting). Check with `attribution_audit.py --paper <slug>` (it also warns about `\cite{key}` placed next to "by the ... theorem" wording with no locator and no ledger row).
- The Stop hook enforces both (bibliography from the cache only, no network).

## 4d. Per-Paper Hash State & Adversarial Referee

- Per-paper verification state is stored in `papers/<slug>/.harness_state.json` (git-ignored) and keyed by content hashes via `shared/scripts/paper_state.py`. Any edit to `.tex`, `.bib`, or `.lean` — including edits made via shell commands — invalidates the corresponding hash and triggers the Stop hook without overwriting other papers' state.
- Check all papers at once with `~/.venv/bin/python shared/scripts/paper_state.py --status`.
- Every claim has a dependency-closed *fingerprint* (statement + context + its proof + everything it `\ref`s, transitively). `--stamp-referee` stores the fingerprints in the report, so `referee-reviewed` goes stale **per claim** (a typo elsewhere no longer invalidates the review). The stamp refuses a report without non-empty `Overall Verdict` (Accept / Minor Revision / Major Revision / Reject), `Editor Assessment`, `Major Issues` and `Blind Proof Reconstruction` headings or with TODO/TBD placeholders.
- The Stop hook gates only papers being worked on (git-dirty, edited through the hooks, or with Lean files newer than the last audit) and blocks up to `HARNESS_STOP_MAX_BLOCKS` (default 3) consecutive times for the same problem; after that it allows the stop, logs the problem to `stop_gate_unresolved` in `.agents/.last_check.json`, and you must say in your final message that the check is unresolved.
- Harness infrastructure (`.agents/`, `shared/scripts/`, `shared/templates/`, this file) is tamper-evident: `.agents/integrity.json` holds its hashes and the Stop hook blocks until the user approves a change (`shared/scripts/integrity.py --update`, only after the user confirms). Never hand-edit `.harness_state.json` or `literature/bib_verification.json`; the scripts own them.
- After an `adversarial-referee` round (Referees A/B/C + Editor + blind proof reconstruction for main theorems), stamp `docs/referee_report.md` with:
  `~/.venv/bin/python shared/scripts/paper_state.py --paper <slug> --stamp-referee --models "A=...,B=...,C=...,Editor=...,Blind=..."`.
- **Iron-Tight / Zero-Sycophancy Review Standard (v3.2 — Internal & External, Step 0 & Manuscript):** Every review round — whether Step-0 idea novelty (`idea-brainstorm`, `idea_novelty_pack.py`) or manuscript peer review (`adversarial-referee`, `referee_pack.py`), internal subagent or external cross-model — MUST enforce the Zero-Sycophancy Charter (*default prior Reject/Kill, zero flattery, no passing `"standard/straightforward"` without verification, no dodging gaps to `"Future work"`*), include **`# Top 3 Kill-Shots`**, a **100% Claim-by-Claim Audit Table** (`VERIFIED`/`GAP`/`BROKEN`/`UNVERIFIED`), **Active Falsification** on extreme regimes, **Evidence-Locked Quantifier Self-Check** before declaring any claim `BROKEN`, `[Verified DOI/arXiv/URL]` vs `[From Memory — Needs API Check]` citation tags, **Round 2+ Anti-Band-Aid Audit**, and archive each reviewer's output as a standalone `.md` file stamped with the exact review round and real model ID (never `inherit`) under `docs/referee_raw/round<N>/` or `ideas/<slug>/novelty_raw/`.
- Commit git milestones locally after clean builds and after each resolved referee round (never push unless requested).

## 4e. Hypotheses & Human Signoff (v3)

- **`docs/hypotheses.md` (Non-vacuity & ablation):** For every required claim (in the abstract `% claims:` or `lean-t3`), maintain Table A (`<!-- nonvacuity:start -->` ... `<!-- nonvacuity:end -->` with `lean:<named_theorem>`, `py:<script>`, or `n/a:<reason >= 20 chars>`) and Table B (`<!-- ablation:start -->` ... `<!-- ablation:end -->` with one row per assumption `\ref{ass:|hyp:|cond:|assump:...}` or `inline:<name>`, `Verdict` in `needed`/`redundant`/`unknown`, and matching evidence or `Decision`). In Lean, always use a **named** theorem (`theorem nonvac_<label>`) rather than an anonymous `example` so `#print axioms` records it. Sync hashes with `claims_audit.py --paper <slug> --sync-hashes`.
- **Human signoff (`docs/human_signoff.json` & `shared/scripts/signoff.py`):** Every claim in `R_lean` (`lean-t3`, or an abstract claim with a non-empty `Lean symbol`) requires a human signoff matching its `(statement_hash, context_hash, lean_statement_hash)`. **Agents must never run `signoff.py` to sign on the user's behalf or hand-edit `human_signoff.json`** (TTY is enforced with exit code 3 and `pre_tool_guard.py` guards `human_signoff.json`).
- **Abstract formal-verification lint:** Never write "formally verified", "machine-checked", "formalized", or "Lean" in the abstract until every `R_lean` claim carries a valid human signoff (enforced under `--strict` / `release_gate.py`).

## 4f. Two-Tier Lifecycle Checklist (`docs/checklist.md` & `checklist.py`)

- Every paper tracks its end-to-end progress in `docs/checklist.md` via `~/.venv/bin/python shared/scripts/checklist.py --paper <slug> [--init] [--sync]` (or `paper_state.py --paper <slug> --checklist`; use `checklist.py --all` for a workspace dashboard):
  - **Tier 1 (`T1`–`T10`, machine-verified):** Computed live from disk and `.harness_state.json` (LaTeX, bibliography/attribution, Python checks, Lean axioms, human signoffs, strict claims/hypotheses, notation/metadata, referee stamp, **multi-family referee rigor** requiring `>= 2` independent model families, and git clean tree). Refreshed automatically inside `<!-- checklist-auto:start --> ... <!-- checklist-auto:end -->`.
  - **Tier 2 (`H1`–`H6`, human-owned):** Author read-through (`H1`), target venue (`H2`), `--export` staging (`H3`), arXiv (`H4`), journal submission (`H5`), and post-submission revisions (`H6`). **Agents must never check off `H1`–`H6` without explicit user confirmation.**
- `release_gate.py --paper <slug> --level submit` additionally enforces `>= 2` independent referee model families, a clean git tree for `papers/<slug>/`, and human checkbox `H1` checked.

## 5. LaTeX Build Standard & UFM Author Metadata (Notice 2165/TB-ĐHTCM)

- Compile paper manuscripts using `~/.venv/bin/python shared/scripts/build_latex.py --paper <slug>` (`pdflatex` + `bibtex`) and ensure zero errors, zero undefined citations, and zero undefined references before concluding.
- Check custom macros and notation consistency with `~/.venv/bin/python shared/scripts/notation_audit.py --paper <slug>`, and complete the Pre-Submission Checklist in `latex-paper-authoring` (MSC 2020, keywords, AI disclosure, reproducibility) before exporting to `/mnt/data/publicPapers/`; `~/.venv/bin/python shared/scripts/release_gate.py --paper <slug>` runs that whole gate. For journal revision rounds, use the `referee-revision-response` skill.
- **Standard Author & Institutional Metadata (UFM Notice 2165/TB-ĐHTCM, 2026-06-12 — mandatory for all papers unless co-authors/external funding modify it):**
  - **Author:** `Tran Manh Tuong`
  - **Affiliation:** `Faculty of Data Science, University of Finance -- Marketing, Vietnam` (**exact** institution name `University of Finance -- Marketing`; **never** include campus city names such as `Ho Chi Minh City` or `Hue City`).
  - **Email & ORCID:** `tmtuong@ufm.edu.vn` (`@ufm.edu.vn` required) and ORCID `0000-0002-0495-9388` (`\urladdr{https://orcid.org/0000-0002-0495-9388}`).
  - **Acknowledgement (verbatim funding sentence):** Include `This research is funded by University of Finance -- Marketing.` in the `Acknowledgement` section (or `This research is partly funded by University of Finance -- Marketing.` if partially funded; for double-anonymous journal submissions, place the verbatim sentence in the separate Title Page and anonymize in the blind manuscript).

## 6. Public Release & Submission Separation (`/mnt/data/publicPapers/`)

- Keep `Math_harness` strictly for mathematical research and verification (original `.tex` manuscripts, Python/R verification scripts, Lean 4 proofs, bibliography, and referee reports).
- Perform all **public reproducibility releases** (GitHub/Zenodo: `README.md`, `LICENSE`, `CITATION.cff`, clean Lean/R code) and **submission packaging** (arXiv `.tar.gz`, journal templates such as `VMSTA/`, `cover_letter`, `.zip`/`.tar.gz` archives) inside `/mnt/data/publicPapers/<slug>/`.
- Place journal and arXiv submission artifacts inside `/mnt/data/publicPapers/<slug>/submission/` and ensure `submission/` is listed in `/mnt/data/publicPapers/<slug>/.gitignore` so submission files are never accidentally pushed to the public GitHub/Zenodo repository. `release_gate.py --paper <slug> --export` stages that folder (with the `.gitignore` line) only after every gate passes; README, LICENSE and CITATION.cff remain a human decision.

## 7. Harness Changelog

- Read `HARNESS_CHANGELOG.md` once: it lists what changed in the verification tooling (v2: context hashes, per-claim referee freshness, `run_py_check.py`, Stop-hook retries, integrity manifest, `release_gate.py`; v3: `docs/hypotheses.md` non-vacuity/ablation, `lean_statement.py`, interactive `signoff.py`, abstract formal-verification lint; v3.1: two-tier lifecycle checklist `checklist.py`, `referee_history`, multi-family referee rigor, `release_gate.py --level submit`; v3.2: Iron-Tight / Zero-Sycophancy review charter, Top 3 Kill-Shots, 100% Claim Audit Table, Active Falsification + Quantifier Self-Check, Round 2+ Anti-Band-Aid Audit, and mandatory standalone `.md` archiving with real model IDs across both internal and external Step-0 & manuscript rounds) and the one-time migration steps for existing papers.
