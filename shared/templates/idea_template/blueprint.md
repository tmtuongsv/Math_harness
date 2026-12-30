# Paper Blueprint: {{IDEA_TITLE}}

- **Idea Slug:** `{{IDEA_SLUG}}`
- **Last Updated:** `{{DATE}}`
- **Status:** `draft` (`draft` | `approved` | `promoted`)

---

## 1. Core Research Question & Verified Literature Gap

- **Problem statement:** ...
- **Closest prior results (verified via arXiv/OpenAlex):** ...
- **Exact research gap & novelty claim:** ...

## 2. Comparative Evaluation of Candidate Directions

| Direction | Novelty (1–5) | Technical Depth (1–5) | Proof Feasibility (1–5) | Python/Lean Verifiability (1–5) | Verdict |
| :--- | :---: | :---: | :---: | :---: | :--- |
| Option A | - | - | - | - | Selected / Backup / Dropped |

<!-- blind-theorems:start -->
## 3. Target Main Theorem(s) & Standing Assumptions

- **Ambient setting & objects:** (e.g., probability space $(\Omega, \mathcal{F}, \mathbb{P})$ or domain $\Omega \subset \mathbb{R}^N$, operators, function spaces)
- **Standing assumptions `(A1)–(Ak)`:**
  - `(A1)` ...
- **Candidate Theorem 1:** ...
- **Candidate Theorem 2 / Sharpness / Lower Bound (optional):** ...
<!-- blind-theorems:end -->

## 4. Preliminary Proof Strategy & Technical Bottlenecks

- **High-level proof architecture:** ...
- **Core lemma skeleton:**
  1. Lemma 1: ...
  2. Lemma 2: ...
- **Main technical risks & mitigation:** ...

## 5. Toy Experiments & Verified Boundary Checks

- List scripts in `experiments/` and summarize empirical/symbolic takeaways.

## 6. Promotion Plan for Step 1 (`paper-bootstrap`)

- **Suggested Paper Slug:** `{{IDEA_SLUG}}`
- **Working English Title:** `{{IDEA_TITLE}}`
- **Domain:** `probability` (`probability` | `analysis`)
- **Target Documentclass / Journal:** `amsart` (target journal: ...)
- **Recommended Lean 4 Tier:** `2` (`1` | `2` | `3`)
- **Step-0 External Novelty Audit:** Run `idea_novelty_pack.py --idea "{{IDEA_SLUG}}" --export` before promoting.
- **Promote Command:**
  ```bash
  ~/.venv/bin/python shared/scripts/new_paper.py --from-idea "{{IDEA_SLUG}}" --domain probability --journal amsart --lean-tier 2
  ```
