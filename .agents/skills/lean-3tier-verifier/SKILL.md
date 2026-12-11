---
name: lean-3tier-verifier
description: >-
  Formalizes and verifies probability definitions, theorem statements, and
  proofs in Lean 4 using the shared Mathlib workspace at ~/lean_workspace/.
  Supports Tier 1 (statement check), Tier 2 (selective core proof), and Tier 3
  (full zero-sorry formalization). Use when formalizing or auditing theorems in
  Lean 4.
---

# Lean 4 Three-Tier Verification

Verify mathematical statements and proofs in `~/lean_workspace/` (`leanprover/lean4:v4.36.0`, shared `Mathlib` `v4.36.0`) according to the target tier in `papers/<slug>/docs/proof_map.md`.

## Tier Definitions

- **Tier 1 (`Statements.lean` — default for all papers):** Encode objects, assumptions, and theorem signatures using `by sorry` for proof bodies. Passes when `lake build Papers.<Module>.Statements` succeeds with zero type errors, catching missing `Measurable`, `Integrable`, `SigmaFinite`, or `IsProbabilityMeasure` hypotheses.
- **Tier 2 (`CoreLemmas.lean` — selective proofs):** Prove high-risk technical lemmas, algebraic inequalities, or discrete/martingale cores completely (zero `sorry` in selected lemmas) and verify with `#print axioms <theorem_name>` that only standard axioms (`propext`, `Classical.choice`, `Quot.sound`) are used.
- **Tier 3 (Full Formalization):** Eliminate all `sorry` across `Definitions.lean`, `Statements.lean`, `CoreLemmas.lean`, and main theorem files, confirmed via `lean_audit.py`.

## Steps

1. Read `papers/<slug>/AGENTS.md` and `docs/proof_map.md` to confirm `Papers.<Module>` and each result's target tier.
2. Edit files inside `~/lean_workspace/Papers/<Module>/` (or promote reusable lemmas to `~/lean_workspace/SharedProb/`).
3. Run verification from `~/lean_workspace/` (or via `lean_audit.py`):
   ```bash
   ~/.venv/bin/python shared/scripts/lean_audit.py --paper "<slug>" --build
   ```
   The audit fails on any non-standard axiom in the real `#print axioms` output (`sorryAx` is tolerated only below Tier 3; `Lean.ofReduceBool` from `native_decide`, user `axiom`s, `unsafe`, `implemented_by`/`extern` always fail). Tier 3 requires an `AxiomAudit.lean` listing `#print axioms` for every public theorem. Use `--axioms` to re-run only the axiom audit.
   After a passing audit, update the `Status` and `Lean symbol` columns of the claims ledger in `docs/proof_map.md` (`lean-t1` / `lean-t2` / `lean-t3`) and run `claims_audit.py --paper "<slug>"`.
4. **Circuit Breaker (Max 5 Fix Loops):** If blocked for more than 5 consecutive edit-build iterations due to missing infrastructure in `Mathlib`, stop, document the exact Mathlib gap in `papers/<slug>/docs/proof_map.md`, keep the result at Tier 1 (`sorry` with explanatory comment), and ask the user whether to build custom infrastructure or rely on symbolic/referee audit.
