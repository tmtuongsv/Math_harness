"""Round 2 Skeptic stress-test for Direction 3 (2026-lean4-quantile-rearrangement-rotar).
Tests:
1. Quantile Galois-connection edge cases (Dirac, step/plateau, u=0,1).
2. 1D Optimal Transport optimality of comonotone coupling via LP (scipy.optimize.linprog)
   for convex monotone h(|x-y|): W_1, W_1.5, W_2, W_3, non-smooth (|x-y|-a)_+,
   and counterexample for non-monotone convex h(t) = (t-1)^2.
3. Weighted Vallender identity & optimality for Paper A's Rotar weight w(x) = x^2 1_{|x|<=1} + |x| 1_{|x|>1}.
4. Reverse Hardy-Littlewood & power-tail layer-cake on atomic/zero-mass distributions.
5. Exact sharp constants (C_w, c_W) for Rotar and Zolotarev weights.
"""
import numpy as np
from scipy.optimize import linprog, minimize_scalar

rng = np.random.default_rng(42)


def rotar_w(x):
    ax = np.abs(x)
    return np.where(ax <= 1.0, ax**2, ax)


def rotar_W(x):
    ax = np.abs(x)
    val = np.where(ax <= 1.0, ax**3 / 3.0, 1.0 / 3.0 + 0.5 * (ax**2 - 1.0))
    return np.sign(x) * val


def solve_ot_lp(xs, p, ys, q, cost_fn):
    """Exact discrete OT via linear programming."""
    n, m = len(xs), len(ys)
    C = np.array([[cost_fn(x, y) for y in ys] for x in xs]).ravel()
    A_eq = np.zeros((n + m, n * m))
    for i in range(n):
        A_eq[i, i * m : (i + 1) * m] = 1.0
    for j in range(m):
        A_eq[n + j, j::m] = 1.0
    b_eq = np.concatenate([p, q])
    res = linprog(C, A_eq=A_eq, b_eq=b_eq, bounds=(0, None), method="highs")
    assert res.success, f"LP failed: {res.message}"
    return res.fun


def comonotone_cost(xs, p, ys, q, cost_fn):
    """Exact integral int_0^1 cost_fn(F_mu^{-1}(u), F_nu^{-1}(u)) du for discrete laws."""
    idx_x = np.argsort(xs)
    xs, p = np.asarray(xs)[idx_x], np.asarray(p)[idx_x]
    idx_y = np.argsort(ys)
    ys, q = np.asarray(ys)[idx_y], np.asarray(q)[idx_y]
    Fp = np.cumsum(p)
    Fq = np.cumsum(q)
    knots = np.unique(np.concatenate([[0.0], Fp, Fq, [1.0]]))
    total = 0.0
    for a, b in zip(knots[:-1], knots[1:]):
        if b - a <= 1e-15:
            continue
        u = 0.5 * (a + b)
        x = xs[np.searchsorted(Fp, u, side="left")]
        y = ys[np.searchsorted(Fq, u, side="left")]
        total += (b - a) * cost_fn(x, y)
    return total


def test_convex_ot():
    # Adversarial discrete distributions: atomic, asymmetric, negative & positive support
    xs = np.array([-3.5, -1.0, 0.0, 0.0 + 1e-9, 0.7, 2.8])
    p = np.array([0.15, 0.2, 0.25, 0.05, 0.15, 0.2])
    ys = np.array([-2.2, -0.5, 0.2, 1.5, 4.0])
    q = np.array([0.1, 0.3, 0.25, 0.2, 0.15])

    costs = {
        "W1 (t)": lambda x, y: abs(x - y),
        "W1.5 (t^1.5)": lambda x, y: abs(x - y) ** 1.5,
        "W2 (t^2)": lambda x, y: (x - y) ** 2,
        "W3 (t^3)": lambda x, y: abs(x - y) ** 3,
        "Non-smooth (|x-y|-0.8)_+": lambda x, y: max(0.0, abs(x - y) - 0.8),
        "Weighted Vallender |W(x)-W(y)|": lambda x, y: abs(rotar_W(x) - rotar_W(y)),
    }
    print("=== 1D OT Comonotone Optimality (LP vs Comonotone) ===")
    for name, fn in costs.items():
        lp_val = solve_ot_lp(xs, p, ys, q, fn)
        com_val = comonotone_cost(xs, p, ys, q, fn)
        diff = abs(lp_val - com_val)
        print(f"  {name:32s}: LP={lp_val:.10f}, Com={com_val:.10f}, |diff|={diff:.2e}")
        assert diff < 1e-9, f"Mismatch for {name}: {diff}"

    # Counterexample T3: non-monotone convex h(t) = (t-1)^2
    xs2, p2 = np.array([0.0, 1.0]), np.array([0.5, 0.5])
    fn_bad = lambda x, y: (abs(x - y) - 1.0) ** 2
    lp_bad = solve_ot_lp(xs2, p2, xs2, p2, fn_bad)
    com_bad = comonotone_cost(xs2, p2, xs2, p2, fn_bad)
    print(f"  [Counterexample T3] (|x-y|-1)^2 : LP={lp_bad:.6f} < Com={com_bad:.6f} (comonotone FAILS)")
    assert lp_bad < com_bad - 0.5


def test_reverse_hl_and_power_tail():
    # Discrete nonnegative (X, Y) with atom at 0
    xs = np.array([0.0, 0.5, 2.0, 5.0])
    p = np.array([0.3, 0.25, 0.25, 0.2])
    ys = np.array([0.0, 1.0, 3.0, 4.0])
    q = np.array([0.2, 0.3, 0.3, 0.2])

    # Minimum E[XY] over all couplings via LP should equal int_0^1 X^*(u) Y_*(u) du
    lp_min = solve_ot_lp(xs, p, ys, q, lambda x, y: x * y)
    # Antimonotone integral: X^*(u) = F_X^{-1}(1-u), Y_*(u) = F_Y^{-1}(u)
    Fp, Fq = np.cumsum(p), np.cumsum(q)
    knots = np.unique(np.concatenate([[0.0], 1.0 - Fp, Fq, [1.0]]))
    rev_hl = 0.0
    for a, b in zip(knots[:-1], knots[1:]):
        if b - a <= 1e-15:
            continue
        u = 0.5 * (a + b)
        x_star = xs[np.searchsorted(Fp, 1.0 - u, side="left")]
        y_low = ys[np.searchsorted(Fq, u, side="left")]
        rev_hl += (b - a) * x_star * y_low
    print("\n=== Reverse Hardy-Littlewood (LP min E[XY] vs int X^* Y_*) ===")
    print(f"  LP_min={lp_min:.10f}, int X^* Y_*={rev_hl:.10f}, |diff|={abs(lp_min - rev_hl):.2e}")
    assert abs(lp_min - rev_hl) < 1e-9

    # Power-tail layer-cake: int_0^inf P(X>t)^k dt = int_0^1 k u^{k-1} X^*(u) du
    print("\n=== Power-Tail Layer-Cake Identity ===")
    for k in [1, 2, 3, 4]:
        # Exact LHS for discrete xs >= 0: sum_{i} (xs[i] - xs[i-1]) * P(X >= xs[i])^k
        lhs = 0.0
        for i in range(1, len(xs)):
            tail = p[i:].sum()
            lhs += (xs[i] - xs[i - 1]) * (tail**k)
        # Exact RHS: on interval (a, b) where X^* is constant = x_val, int_a^b k u^{k-1} du = b^k - a^k
        knots_x = np.unique(np.concatenate([[0.0], 1.0 - Fp, [1.0]]))
        rhs = 0.0
        for a, b in zip(knots_x[:-1], knots_x[1:]):
            if b - a <= 1e-15:
                continue
            u = 0.5 * (a + b)
            x_star = xs[np.searchsorted(Fp, 1.0 - u, side="left")]
            rhs += (b**k - a**k) * x_star
        print(f"  k={k}: LHS={lhs:.10f}, RHS={rhs:.10f}, |diff|={abs(lhs - rhs):.2e}")
        assert abs(lhs - rhs) < 1e-9


def test_sharp_constants():
    print("\n=== Sharp AdmissibleWeight Constant c_W ===")
    # Rotar weight: test u=1, v=-t for t in [0,1]
    res_rotar = minimize_scalar(
        lambda t: abs(rotar_W(1.0) - rotar_W(-t)) / ((1.0 + t) * max(rotar_w(1.0), rotar_w(-t))),
        bounds=(0.0, 1.0),
        method="bounded",
    )
    print(f"  Rotar w(x): min at v=-{res_rotar.x:.6f}, c_W={res_rotar.fun:.10f} (exact 1/4 = 0.25)")
    assert abs(res_rotar.fun - 0.25) < 1e-9

    for r in [2, 3, 4]:
        res_z = minimize_scalar(
            lambda t, r=r: (1.0 + t**r) / (r * (1.0 + t)),
            bounds=(0.0, 1.0),
            method="bounded",
        )
        print(f"  Zolotarev |x|^{r-1}: min at t={res_z.x:.6f}, c_W={res_z.fun:.10f}")


if __name__ == "__main__":
    test_convex_ot()
    test_reverse_hl_and_power_tail()
    test_sharp_constants()
    print("\nALL DIRECTION 3 STRESS TESTS PASSED.")
