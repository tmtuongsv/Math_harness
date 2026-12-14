---
name: lean-3tier-verifier
description: >-
  Formalizes and verifies mathematical definitions, theorem statements, and
  proofs in Lean 4 using the shared Mathlib workspace at ~/lean_workspace/.
  Supports Tier 1 (statement check with mandatory back-translation), Tier 2
  (default for core inequalities and quantitative lemmas), and Tier 3 (full
  zero-sorry formalization). Use when formalizing or auditing theorems in Lean 4.
---

# Lean 4 Three-Tier Verification

Verify mathematical statements and proofs in `~/lean_workspace/` (`leanprover/lean4:v4.36.0`, shared `Mathlib` `v4.36.0`) according to the target tier in `papers/<slug>/docs/proof_map.md`.

## Tier Definitions

- **Tier 1 (`Statements.lean` — baseline for high-level theorems):** Encode objects, assumptions, and theorem signatures using `by sorry` for proof bodies. Passes when `lake build Papers.<Module>.Statements` succeeds with zero type errors, catching missing side conditions (e.g. `Measurable`, `Integrable`, `SigmaFinite`, `Continuous`, `Finite`, domain positivity). **Warning:** Tier 1 only proves type-checking, *not* equivalence with the LaTeX statement — every Tier 1 result **must** pass the independent Back-Translation Audit below before being marked `lean-t1`.
- **Tier 2 (`CoreLemmas.lean` — default for core inequalities & quantitative lemmas):** Default target for all key inequalities, algebraic/combinatorial/analytic bounds, and high-risk technical lemmas. Prove selected lemmas completely (zero `sorry`) and verify with `#print axioms <theorem_name>` that only standard axioms (`propext`, `Classical.choice`, `Quot.sound`) are used. Fall back to Tier 1 only if the 5-loop Circuit Breaker hits a documented `Mathlib` API gap.
- **Tier 3 (Full Formalization):** Eliminate all `sorry` across `Definitions.lean`, `Statements.lean`, `CoreLemmas.lean`, and main theorem files, confirmed via `lean_audit.py`.

## Steps

1. Read `papers/<slug>/AGENTS.md` and `docs/proof_map.md` to confirm `Papers.<Module>` and each result's target tier (ensuring core inequalities and quantitative lemmas are assigned Tier 2 by default).
2. Edit files inside `~/lean_workspace/Papers/<Module>/` (or promote reusable lemmas to `~/lean_workspace/SharedProb/` or shared helper modules).
3. Run verification from `~/lean_workspace/` (or via `lean_audit.py`):
   ```bash
   ~/.venv/bin/python shared/scripts/lean_audit.py --paper "<slug>" --build
   ```
   The audit fails on any non-standard axiom in the real `#print axioms` output (`sorryAx` is tolerated only below Tier 3; `Lean.ofReduceBool` from `native_decide`, user `axiom`s, `unsafe`, `implemented_by`/`extern` always fail). Tier 3 requires an `AxiomAudit.lean` listing `#print axioms` for every public theorem. Use `--axioms` to re-run only the axiom audit. The audit also stores the `#print axioms` results in the paper state, and `claims_audit.py` checks every `lean-t2`/`lean-t3` ledger row against them: the named Lean symbol must be present in the output (add `#print axioms <symbol>` to `CoreLemmas.lean` / `AxiomAudit.lean`) and free of `sorryAx`.
4. **Independent Lean-to-English Back-Translation Audit (Mandatory before `lean-t*`):**
   - To catch autoformalization drift (e.g. Lean accidentally assuming a stronger hypothesis, weakening the conclusion, or shifting a constant while still type-checking), spawn an isolated subagent (`research` or `self`) given **ONLY** the `.lean` files (`Definitions.lean`, `Statements.lean`, `CoreLemmas.lean`) — **never** `manuscript/*.tex`.
   - Ask the subagent to translate each formal definition and theorem signature back into plain mathematical English, explicitly listing every quantifier, domain, side condition, constant, and conclusion.
   - Compare the back-translation line-by-line against `manuscript/*.tex`. Fix any semantic discrepancy before accepting the formalization.
   - Once aligned, pin `-- claim-hash: <label>=<hash>` in the `.lean` file, record the back-translation verdict in `docs/proof_map.md`, update the `Status` and `Lean symbol` columns of the claims ledger (`lean-t1` / `lean-t2` / `lean-t3`), and run `claims_audit.py --paper "<slug>"`.
5. **Non-vacuity witnesses & human signoff (v3):**
   - Always name Lean non-vacuity witnesses as `theorem nonvac_<label> : ∃ ..., ...` (never anonymous `example`, which does not appear in `#print axioms`) and include `#print axioms nonvac_<label>`.
   - Every `lean-t3` claim (and any abstract claim with a `Lean symbol`) requires a human signoff via `shared/scripts/signoff.py --paper <slug> --label <label>` run by the user in an interactive terminal. Agents must never run `signoff.py` to sign or hand-edit `docs/human_signoff.json`.
6. **Circuit Breaker (Max 5 Fix Loops):** If blocked for more than 5 consecutive edit-build iterations due to missing infrastructure in `Mathlib`, stop, document the exact Mathlib gap in `papers/<slug>/docs/proof_map.md`, keep the result at Tier 1 (`sorry` with explanatory comment + back-translation verified), and ask the user whether to build custom infrastructure or rely on symbolic/referee audit.
