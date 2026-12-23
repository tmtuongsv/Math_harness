# Research Idea Brief: Formalizing Quantile Couplings, Reverse Hardy–Littlewood Rearrangement, and Non-Classical Rotar Convolution Bounds in Lean 4

- **Idea Slug:** `2026-lean4-quantile-rearrangement-rotar`
- **Created:** `2026-12-23`
- **Status:** `parked` (`exploring` | `blueprint-ready` | `promoted` | `parked`) — *Saved for follow-up / tomorrow after Paper A (`2026-rotar-kblock-phase-transition`) stabilizes.*

---

## 1. Raw Seed Idea (User Input & Context)

> Companion **Formalized Mathematics / Interactive Theorem Proving** paper (Paper B) upgrading our pure-probability Paper A (`2026-rotar-kblock-phase-transition`, Lean Tier 2) to a full **Lean 4 Tier 3 (zero-`sorry`)** formalization, while contributing reusable general-purpose probability infrastructure missing from `Mathlib4` (`v4.36.0`).

- **Why this is a distinct publishable paper (not a duplicate of Paper A):**
  - Paper A targets a Q1 pure probability journal (*EJP*, *Bernoulli*, *SPA*, *TPMS*) and proves the mathematical theorems using lightweight Lean Tier 2 for algebraic/combinatorial cores only.
  - Paper B targets **CPP** (*Certified Programs and Proofs*, ACM), **ITP** (*Interactive Theorem Proving*), or **JAR** (*Journal of Automated Reasoning*, Q1), plus upstream **Mathlib4 PRs**. Its scientific contribution is the reusable formalization architecture and missing measure-theoretic probability libraries in Lean 4.

- **Three Core Reusable Mathlib4 Infrastructure Modules to Build:**
  1. **Generalized Inverse CDF, Comonotone (Quantile) Coupling & Vallender's Identity:**
     - Generalized quantile function $F^{-1}(u) := \inf\{x \in \mathbb{R} : F(x) \ge u\}$ on $(0,1)$, measurability and pushforward $\mathrm{Leb}_{(0,1)} \circ (F^{-1})^{-1} = \mu$.
     - Comonotone coupling $(U, V) = (F_\mu^{-1}(\xi), F_\nu^{-1}(\xi))$ and exact **Vallender / Kantorovich–Rubinstein identity**:
       $$W_1(\mu, \nu) = \int_{\mathbb{R}} |F_\mu(x) - F_\nu(x)|\,dx = \mathbb{E}|U - V|, \qquad \int_{\mathbb{R}} w(x)|F_\mu(x) - F_\nu(x)|\,dx = \mathbb{E}|W(U) - W(V)|.$$
  2. **Decreasing/Increasing Rearrangement & Reverse Hardy–Littlewood Inequality for Random Variables:**
     - Equimeasurable decreasing rearrangement $f^*(u)$ and increasing rearrangement $g_*(u)$ on $(0,1)$, layer-cake identity $\int_0^\infty \mathbb{P}(|X| > t)^k\,dt = \int_0^1 k u^{k-1} f^*(u)\,du$.
     - **Reverse Hardy–Littlewood inequality:** $\mathbb{E}[|X|\,Y] \ge \int_0^1 |X|^*(u)\,Y_*(u)\,du$ for nonnegative random variables $X, Y$.
  3. **Signed-Measure Convolution, Lebesgue–Stieltjes Integration by Parts & Tier 3 Proof of Paper A's Main Theorems:**
     - Zero-`sorry` Lean 4 formalization (only `[propext, Classical.choice, Quot.sound]` via `AxiomAudit.lean`) of:
       - The $W_1$ $k$-block phase-transition theorem $\beta^*(k) = \min((k+1)/4, 1)$ (early linear saturation at $k = 3$),
       - The zero-log $k = 2$ bilinear remainder bound $\|F_{R_2}\|_\infty \le C(c_0)(\kappa_1\kappa_2)^{1/4}$,
       - Universal $m = 2$ (and $m$-independent, if closed in Paper A) subadditivity $\kappa_1(S_m/B_m) \le C_0 \tilde{\kappa}_m$.

## 2. Scope, Preferences & Constraints

- **Subfield / Setting:** Formalized mathematics, Interactive Theorem Proving (Lean 4 / Mathlib4), probability theory & optimal transport in 1D.
- **Desired Outcome:** Publishable in **CPP / ITP / JAR** + upstream PRs to **Mathlib4**.
- **Target Verification Level:** **Lean 4 Tier 3** (`sorry = 0` across `Definitions`, `CoreLemmas`, `MainTheorem`, `AxiomAudit.lean`, with full human signoff).
- **Dependency:** Wait for Paper A (`2026-rotar-kblock-phase-transition`) theorem statements to stabilize before starting full Tier 3 formalization so we do not formalize moving targets.
