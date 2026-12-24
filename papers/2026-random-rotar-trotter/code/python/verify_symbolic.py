"""Symbolic and numerical audit for Random Rotar CLT via Trotter operator.

# claim-hash: lem:rotar_global_bound=d674c9ee3a01
# claim-hash: lem:smoothing=c35868c8cbd2
# claim-hash: thm:trotter_rate=d829494b9491
# claim-hash: thm:kolmogorov_wasserstein_rates=624a6419bdf4
"""

from __future__ import annotations

import math
import numpy as np
import sympy as sp
from scipy import integrate, stats


def verify_cutoff_polynomials() -> dict[str, float]:
    """Symbolically verify exact L_infinity derivative norms for psi_7 in Lemma 3.6
    and check Gaussian smoothing derivative bounds & smoothing inequalities."""
    u = sp.Symbol("u", real=True)

    # Degree-7 polynomial: derivatives up to order 3 vanish at 0 and 1 -> psi7 in C_B^3(R)
    coeffs = sp.symbols("a4 a5 a6 a7")
    psi7_expr = 1 + coeffs[0] * u**4 + coeffs[1] * u**5 + coeffs[2] * u**6 + coeffs[3] * u**7
    eqs = [
        psi7_expr.subs(u, 1),
        sp.diff(psi7_expr, u).subs(u, 1),
        sp.diff(psi7_expr, u, 2).subs(u, 1),
        sp.diff(psi7_expr, u, 3).subs(u, 1),
    ]
    sol = sp.solve(eqs, coeffs)
    psi7 = sp.expand(psi7_expr.subs(sol))
    assert psi7 == 1 - 35 * u**4 + 84 * u**5 - 70 * u**6 + 20 * u**7
    for k in range(1, 4):
        assert sp.diff(psi7, u, k).subs(u, 0) == 0
        assert sp.diff(psi7, u, k).subs(u, 1) == 0

    # Exact SymPy critical-point verification of ||psi7'||, ||psi7''||, ||psi7'''||
    p1 = sp.factor(sp.diff(psi7, u))
    p2 = sp.factor(sp.diff(psi7, u, 2))
    p3 = sp.factor(sp.diff(psi7, u, 3))
    p4 = sp.factor(sp.diff(psi7, u, 4))

    crit_1 = [r for r in sp.solve(p2, u) if 0 <= r <= 1]
    max_d1 = max(sp.Abs(p1.subs(u, r)) for r in crit_1)
    assert max_d1 == sp.Rational(35, 16)

    crit_2 = [r for r in sp.solve(p3, u) if r.is_real and 0 <= r <= 1]
    max_d2 = sp.simplify(max(sp.Abs(p2.subs(u, r)) for r in crit_2))
    assert sp.simplify(max_d2 - sp.Rational(84, 25) * sp.sqrt(5)) == 0
    assert float(max_d2) < 7.514

    crit_3 = [r for r in sp.solve(p4, u) if r.is_real and 0 <= r <= 1]
    max_d3 = max(sp.Abs(p3.subs(u, r)) for r in crit_3)
    assert max_d3 == sp.Rational(105, 2)

    norms = {
        "psi7_d1": float(max_d1),
        "psi7_d2": float(max_d2),
        "psi7_d3": float(max_d3),
    }
    print("Exact SymPy psi_7 cutoff norms:", {k: round(v, 6) for k, v in norms.items()})

    # Verify Gaussian convolution derivative bounds (Lemma 3.6) on 1-Lipschitz g(x) = |x|
    # g'(x) = sign(x), so g_h'(y) = 2*Phi(y/h) - 1, g_h''(y) = (2/h)*phi(y/h), g_h'''(y) = -(2y/h^3)*phi(y/h)
    h = 0.4
    ys = np.linspace(-3.0, 3.0, 2001)
    gh1 = 2.0 * stats.norm.cdf(ys / h) - 1.0
    gh2 = (2.0 / h) * stats.norm.pdf(ys / h)
    gh3 = -(2.0 * ys / (h**3)) * stats.norm.pdf(ys / h)
    assert float(np.max(np.abs(gh1))) <= 1.0 + 1e-12
    assert float(np.max(np.abs(gh2))) <= math.sqrt(2.0 / math.pi) / h + 1e-12
    assert float(np.max(np.abs(gh3))) <= 4.0 * math.exp(-0.5) / (math.sqrt(2.0 * math.pi) * h**2) + 1e-12

    # Direct non-vacuity check of (11) and (12) on W = Rademacher (±1 w.p. 1/2)
    psi7_fn = sp.lambdify(u, psi7, "numpy")

    def f0h(y: np.ndarray | float) -> np.ndarray:
        arr = np.asarray(y, dtype=float) / h
        return np.where(arr <= 0.0, 1.0, np.where(arr >= 1.0, 0.0, psi7_fn(np.clip(arr, 0.0, 1.0))))

    delta_rad = 0.5 - stats.norm.cdf(-1.0)  # exact Delta(Rademacher, N(0,1)) = Phi(1) - 0.5 ≈ 0.3413
    # d_T(W, X*; f_{0,h}) >= |E[f_{0,h}(W + t)] - E[f_{0,h}(X* + t)]| at t = 1.0
    t_grid = np.linspace(-2.5, 2.5, 101)
    dt_vals = []
    for t in t_grid:
        ew = 0.5 * (float(f0h(1.0 + t)) + float(f0h(-1.0 + t)))
        ez, _ = integrate.quad(lambda z: float(f0h(z + t)) * stats.norm.pdf(z), -8.0, 8.0, limit=150)
        dt_vals.append(abs(ew - ez))
    dt_lb = max(dt_vals)
    assert delta_rad <= dt_lb + h / math.sqrt(2 * math.pi) + 1e-4

    # W_1(Rademacher, N(0,1)) = int |F_Rad(x) - Phi(x)| dx vs (12) using g(x) = |x|
    w1_rad, _ = integrate.quad(
        lambda x: abs((0.0 if x < -1 else (0.5 if x < 1 else 1.0)) - stats.norm.cdf(x)),
        -8.0,
        8.0,
        points=[-1.0, 1.0],
        limit=200,
    )
    # Test smoothing inequality (12) with g(x) = ||x| - 1| in Lip(1):
    # E[g_h(W)] - E[g_h(X*)] for specific 1-Lip function gives a lower bound on sup_g
    # Check triangle inequality |E[g(W)-g(X*)]| <= |E[g_h(W)-g_h(X*)]| + 2h*sqrt(2/pi) for g(x) = |x|
    eg_diff = abs(1.0 - math.sqrt(2.0 / math.pi))
    egh_w = integrate.quad(lambda z: abs(1.0 + h * z) * stats.norm.pdf(z), -8.0, 8.0)[0]
    egh_z = math.sqrt(1.0 + h * h) * math.sqrt(2.0 / math.pi)
    assert eg_diff <= abs(egh_w - egh_z) + 2.0 * h * math.sqrt(2.0 / math.pi) + 1e-12
    # Ablation for lem:smoothing (E|W| < inf needed for (12)): Cauchy W has diverging int_{-M}^M |F_W - Phi| dx
    w1_cauchy_100 = 2.0 * integrate.quad(lambda x: abs(stats.cauchy.cdf(x) - stats.norm.cdf(x)), 0.0, 100.0)[0]
    w1_cauchy_1000 = 2.0 * integrate.quad(lambda x: abs(stats.cauchy.cdf(x) - stats.norm.cdf(x)), 0.0, 1000.0)[0]
    assert w1_cauchy_1000 > w1_cauchy_100 + 1.0  # diverges as (2/pi)*ln(M) -> inf
    print(f"[lem:smoothing] Rademacher Delta={delta_rad:.4f} <= d_T+h/sqrt(2pi)={dt_lb + h/math.sqrt(2*math.pi):.4f}, W1={w1_rad:.4f}")
    return norms


def verify_rotar_global_bound() -> None:
    """Verify int |u| |F(u) - Phi_sigma(u)| du <= sigma^2 on asymmetric & heavy-tailed laws."""
    # Example 1: shifted asymmetric exponential (mean 0, var 1): X = E - 1, E ~ Exp(1)
    def integrand_exp(u: float) -> float:
        f_val = 0.0 if u < -1.0 else 1.0 - math.exp(-(u + 1.0))
        return abs(u) * abs(f_val - stats.norm.cdf(u))

    val_exp = (
        integrate.quad(integrand_exp, -np.inf, -1.0, limit=200)[0]
        + integrate.quad(integrand_exp, -1.0, 0.0, limit=200)[0]
        + integrate.quad(integrand_exp, 0.0, np.inf, limit=200)[0]
    )
    print(f"Exp(1)-1 (var=1): int |u||F-Phi| du = {val_exp:.6f} <= 1.0")
    assert 0.34 < val_exp <= 1.0

    # Example 2: heavy-tailed Student-t(df=3) scaled to var=1: T / sqrt(3) (E|X|^3 = inf)
    scale = math.sqrt(3.0)

    def integrand_t3(u: float) -> float:
        return abs(u) * abs(stats.t.cdf(u * scale, df=3) - stats.norm.cdf(u))

    val_t3 = (
        integrate.quad(integrand_t3, -np.inf, 0.0, limit=200)[0]
        + integrate.quad(integrand_t3, 0.0, np.inf, limit=200)[0]
    )
    print(f"t(3)/sqrt(3) (var=1, E|X|^3=inf): int |u||F-Phi| du = {val_t3:.6f} <= 1.0")
    assert 0.30 < val_t3 <= 1.0


def verify_nonclassical_random_rotar_example() -> None:
    """Stress-test Example 3.12 (non-Feller, non-Lindeberg random sum) with hard assertions."""
    def unit_rotar_l1(delta: float) -> float:
        s = math.sqrt(1.0 - delta**2)

        def f_mix(v: float) -> float:
            return 0.5 * stats.norm.cdf((v - delta) / s) + 0.5 * stats.norm.cdf((v + delta) / s)

        res, _ = integrate.quad(lambda v: abs(v) * abs(f_mix(v) - stats.norm.cdf(v)), -10.0, 10.0, limit=200)
        return float(res)

    m_max = 18
    deltas = [0.5 / j for j in range(1, m_max + 1)]
    unit_ints = [unit_rotar_l1(d) for d in deltas]
    sigmas2 = [1.0] + [float(2 ** (j - 2)) for j in range(2, m_max + 1)]

    prev_ub = 1.0
    for m in [2, 4, 6, 8, 10, 12, 15, 18]:
        b_m2 = sum(sigmas2[:m])
        kappa_ub = sum(sigmas2[j] * unit_ints[j] for j in range(m)) / b_m2
        feller_ratio = max(sigmas2[:m]) / b_m2
        assert abs(feller_ratio - 0.5) < 1e-12
        assert 0.0 < kappa_ub < prev_ub
        prev_ub = kappa_ub

    # Monte Carlo check for random index nu_n ~ n + Poisson(n)
    rng = np.random.default_rng(12345)
    n_mc = 40000
    for n in [4, 8, 12]:
        nu = n + rng.poisson(n, size=n_mc)
        max_k = int(np.max(nu))
        d_arr = np.array([0.5 / j for j in range(1, max_k + 1)])
        s2_arr = np.array([1.0] + [float(2 ** (j - 2)) for j in range(2, max_k + 1)])
        b2_cum = np.cumsum(s2_arr)
        sd_arr = np.sqrt(s2_arr)

        z = rng.standard_normal((n_mc, max_k))
        r = rng.choice([-1.0, 1.0], size=(n_mc, max_k))
        x = sd_arr * (np.sqrt(1.0 - d_arr**2) * z + d_arr * r)
        mask = np.arange(1, max_k + 1)[None, :] <= nu[:, None]
        w = np.sum(x * mask, axis=1) / np.sqrt(b2_cum[nu - 1])

        w_sorted = np.sort(w)
        ecdf = np.arange(1, n_mc + 1) / n_mc
        ks_dist = float(np.max(np.abs(ecdf - stats.norm.cdf(w_sorted))))

        unit_full = np.array([unit_rotar_l1(0.5 / j) for j in range(1, max_k + 1)])
        kappa_ub_per_m = np.cumsum(s2_arr * unit_full) / b2_cum
        mean_kappa_ub = float(np.mean(kappa_ub_per_m[nu - 1]))
        bound_201 = 2.01 * (mean_kappa_ub**0.25)
        print(f"  Random sum (n={n:2d}): KS_emp={ks_dist:.5f}, E[kappa_ub]={mean_kappa_ub:.6f}, bound={bound_201:.5f}")
        assert ks_dist < 0.015
        assert ks_dist <= bound_201 + 0.01  # accounting for O(n_mc^{-1/2}) MC noise


if __name__ == "__main__":
    verify_cutoff_polynomials()
    verify_rotar_global_bound()
    verify_nonclassical_random_rotar_example()
    print("ALL SYMBOLIC CHECKS PASSED.")
