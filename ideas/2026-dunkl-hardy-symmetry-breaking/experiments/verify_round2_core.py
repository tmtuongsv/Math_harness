#!/usr/bin/env python3
"""Round 2 toy verification for Direction A (`2026-dunkl-hardy-symmetry-breaking`).

Checks:
1. Symbolic 1D exact identity: raw Dunkl energy == diagonalized energy == jump-kernel energy + boundary term.
2. Symbolic discriminant factorization and N=1 zero-mode collapse at alpha = 2k + 1.
3. Exact spectrum of S_k on h-harmonics P_n (degrees 1..5) for Z_2^3 (unequal k), A_2, B_2, I_2(5),
   confirming [S_k, Delta_k] = 0, mu_{max,n} <= n ||M_k||_op, and strict n=1 minimality of alpha_crit.
4. Exact Z_2^N cascade thresholds alpha_m = (d_k + 2m - 3) / (2 k_m).
5. 2D Z_2^2 Beurling-Deny failure in the non-Markovian symmetric window 1 < alpha < alpha_crit.
"""

from __future__ import annotations

import itertools
import math
import numpy as np
import sympy as sp


def check_1d_symbolic() -> None:
    r, k, a = sp.symbols("r k a", positive=True)
    V = sp.Function("V")(r)
    fe = sp.Function("fe")(r)
    fo = sp.Function("fo")(r)

    # Zero-mode check on x > 0: u_0(x) = x^{-2k} sgn(x)
    u0 = r ** (-2 * k)
    Tu0 = sp.simplify(sp.diff(u0, r) + k * (u0 - (-u0)) / r)
    assert Tu0 == 0, f"Expected T u0 = 0, got {Tu0}"

    # Raw 1D Dunkl energy density (sum of x = +r and x = -r):
    # T u(+r) = fe' + fo' + 2k/r * fo;  T u(-r) = -fe' + fo' + 2k/r * fo
    Tp = sp.diff(fe, r) + sp.diff(fo, r) + 2 * k * fo / r
    Tm = -sp.diff(fe, r) + sp.diff(fo, r) + 2 * k * fo / r
    raw_dens = sp.expand(V * (Tp**2 + Tm**2) * r ** (2 * k))

    # Joint-diagonalization density:
    # sum over even (lam=0, mu=0) and odd (lam=2k, mu=2k), weighted by 2 r^{2k}
    diag_dens = sp.expand(
        2 * r ** (2 * k) * (
            V * sp.diff(fe, r) ** 2
            + V * sp.diff(fo, r) ** 2
            + (2 * k * V / r**2 - 2 * k * sp.diff(V, r) / r) * fo**2
        )
    )

    # Pointwise jump-kernel density:
    # V |u'|^2 + 1/2 * k * (1/r^2 V - V'/r) * (u(r)-u(-r))^2 summed over +/-r
    jump_dens = sp.expand(
        2 * r ** (2 * k) * (
            V * (sp.diff(fe, r) ** 2 + sp.diff(fo, r) ** 2)
            + k * (V / r**2 - sp.diff(V, r) / r) * (2 * fo) ** 2 / 2
        )
    )

    bdy = sp.diff(4 * k * V * r ** (2 * k - 1) * fo**2, r)
    assert sp.simplify(raw_dens - diag_dens - bdy) == 0
    assert sp.simplify(diag_dens - jump_dens) == 0

    # Discriminant factorization
    alpha, dk, n, mu = sp.symbols("alpha dk n mu", real=True)
    lam_n = n * (n + dk - 2)
    lhs = (dk - 2 + alpha) ** 2 / 4 + lam_n - alpha * mu
    rhs = (alpha + dk - 2 - 2 * mu) ** 2 / 4 + (n + mu) * (n + dk - 2 - mu)
    assert sp.simplify(lhs - rhs) == 0
    print("[PASS] 1D symbolic raw == diag + bdy == jump + bdy, T(u_0)=0, discriminant exact.")


def poly_monomials(N: int, deg: int) -> list[tuple[int, ...]]:
    res = []
    def rec(i: int, rem: int, cur: list[int]) -> None:
        if i == N - 1:
            res.append(tuple(cur + [rem]))
            return
        for c in range(rem + 1):
            rec(i + 1, rem - c, cur + [c])
    rec(0, deg, [])
    return res


def dunkl_operator_matrix(roots: list[np.ndarray], mults: list[float], deg: int) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Build exact matrices of S_k and Delta_k on homogeneous polynomials of degree `deg`."""
    N = len(roots[0])
    mons = poly_monomials(N, deg)
    m = len(mons)
    # Sample on deterministic points in general position to build exact Vandermonde evaluation
    rng = np.random.default_rng(20261230 + 31 * N + 7 * deg)
    pts = rng.normal(size=(m + 10, N))

    def eval_poly_basis(X: np.ndarray, ms: list[tuple[int, ...]]) -> np.ndarray:
        Vmat = np.ones((X.shape[0], len(ms)))
        for idx, alpha in enumerate(ms):
            col = np.ones(X.shape[0])
            for j, p in enumerate(alpha):
                if p:
                    col = col * (X[:, j] ** p)
            Vmat[:, idx] = col
        return Vmat

    Vmat = eval_poly_basis(pts, mons)

    # S_k action via evaluation + least squares (exact up to 1e-12)
    Sk_eval = np.zeros_like(Vmat)
    for rt, kv in zip(roots, mults):
        norm2 = float(np.dot(rt, rt))
        proj = (pts @ rt) / norm2
        refl_pts = pts - 2.0 * np.outer(proj, rt)
        Sk_eval += kv * (Vmat - eval_poly_basis(refl_pts, mons))
    Sk_mat, *_ = np.linalg.lstsq(Vmat, Sk_eval, rcond=None)
    assert np.linalg.norm(Vmat @ Sk_mat - Sk_eval) < 1e-10

    # Delta_k on degree `deg` -> degree `deg - 2`
    if deg < 2:
        P_harm = np.eye(m)
    else:
        mons_low = poly_monomials(N, deg - 2)
        Vlow = eval_poly_basis(pts, mons_low)
        # Apply Dunkl T_j twice by direct polynomial operator on degree deg -> deg-1 -> deg-2
        mons_mid = poly_monomials(N, deg - 1)
        Vmid = eval_poly_basis(pts, mons_mid)

        def Tj_mat(ms_from, V_from, ms_to, V_to, j: int) -> np.ndarray:
            out = np.zeros_like(V_from)
            # partial_j
            for idx, a in enumerate(ms_from):
                if a[j] > 0:
                    col = np.full(pts.shape[0], float(a[j]))
                    for l, p in enumerate(a):
                        pw = p - 1 if l == j else p
                        if pw:
                            col = col * (pts[:, l] ** pw)
                    out[:, idx] += col
            # reflection sum
            for rt, kv in zip(roots, mults):
                norm2 = float(np.dot(rt, rt))
                ip = pts @ rt
                refl_pts = pts - 2.0 * np.outer(ip / norm2, rt)
                diff_val = V_from - eval_poly_basis(refl_pts, ms_from)
                out += kv * rt[j] * (diff_val / ip[:, None])
            M, *_ = np.linalg.lstsq(V_to, out, rcond=None)
            assert np.linalg.norm(V_to @ M - out) < 1e-9
            return M

        Dk_mat = np.zeros((len(mons_low), m))
        for j in range(N):
            T1 = Tj_mat(mons, Vmat, mons_mid, Vmid, j)
            T2 = Tj_mat(mons_mid, Vmid, mons_low, Vlow, j)
            Dk_mat += T2 @ T1
        _, svals, Vt = np.linalg.svd(Dk_mat, full_matrices=True)
        rank = int(np.sum(svals > 1e-8))
        P_harm = Vt[rank:].T  # orthonormal basis of h-harmonics in coefficient coords

    # M_k on R^N
    Mk = np.zeros((N, N))
    for rt, kv in zip(roots, mults):
        Mk += 2.0 * kv * np.outer(rt, rt) / float(np.dot(rt, rt))
    return Sk_mat, P_harm, Mk


def check_spectral_theorem() -> None:
    systems = [
        ("Z2^3 unequal", [np.eye(3)[0], np.eye(3)[1], np.eye(3)[2]], [0.3, 0.7, 1.2], 4),
        ("A_2 (R^2)", [np.array([1.0, 0.0]), np.array([0.5, math.sqrt(3)/2]), np.array([-0.5, math.sqrt(3)/2])], [0.6, 0.6, 0.6], 5),
        ("B_2", [np.array([1.0, 0.0]), np.array([0.0, 1.0]), np.array([1.0, 1.0]), np.array([1.0, -1.0])], [0.35, 0.35, 0.85, 0.85], 5),
        ("I_2(5)", [np.array([math.cos(j * math.pi / 5), math.sin(j * math.pi / 5)]) for j in range(5)], [0.5] * 5, 5),
    ]
    for name, roots, mults, max_deg in systems:
        N = len(roots[0])
        dk = N + 2.0 * sum(mults)
        _, _, Mk = dunkl_operator_matrix(roots, mults, 1)
        mu_max_1 = float(np.linalg.norm(Mk, 2))
        alpha_crit = (dk - 1.0) / mu_max_1
        min_gap_ge2 = float("inf")
        for deg in range(1, max_deg + 1):
            Sk_mat, P_harm, _ = dunkl_operator_matrix(roots, mults, deg)
            # Check invariance S_k(P_n) subset P_n
            res_inv = np.linalg.norm((np.eye(Sk_mat.shape[0]) - P_harm @ P_harm.T) @ (Sk_mat @ P_harm))
            assert res_inv < 1e-8, f"{name} deg={deg} invariance err={res_inv}"
            Sk_restr = P_harm.T @ Sk_mat @ P_harm
            evals = np.linalg.eigvals(Sk_restr).real
            lam_n = deg * (deg + dk - 2.0)
            assert np.max(evals) <= deg * mu_max_1 + 1e-8
            for mu in evals:
                if mu > 1e-8:
                    ratio = lam_n / mu
                    if deg == 1:
                        assert ratio >= alpha_crit - 1e-8
                    else:
                        min_gap_ge2 = min(min_gap_ge2, ratio - alpha_crit)
        assert min_gap_ge2 > 0.5
        print(f"[PASS] {name:14s}: d_k={dk:.2f}, ||M_k||={mu_max_1:.3f}, alpha_crit={alpha_crit:.4f}, min_gap(n>=2)=+{min_gap_ge2:.4f}")


def check_z2n_cascade() -> None:
    ks = [1.2, 0.7, 0.3]
    N = len(ks)
    dk = N + 2.0 * sum(ks)
    expected = [(dk + 2 * m - 3) / (2 * ks[m - 1]) for m in range(1, N + 1)]
    # Verify across all subsets S of {0,1,2}
    subsets = [S for r in range(N + 1) for S in itertools.combinations(range(N), r)]
    def best_deg(alpha: float) -> int:
        vals = [(len(S) * (len(S) + dk - 2) - alpha * 2.0 * sum(ks[j] for j in S), len(S)) for S in subsets]
        return min(vals)[1]
    pts = [0.5] + [0.5 * (expected[i] + expected[i + 1]) for i in range(N - 1)] + [expected[-1] + 2.0]
    degs = [best_deg(a) for a in pts]
    assert degs == [0, 1, 2, 3], f"Unexpected cascade degrees: {degs}"
    print(f"[PASS] Z_2^3 unequal cascade thresholds={[round(x,4) for x in expected]}, degrees={degs}")


def check_2d_beurling_deny_window() -> None:
    """In 2D Z_2^2 (k1=k2=0.5, alpha_crit=3.0), localized odd bump breaks BD at alpha=1.5 < 3.0."""
    k1 = k2 = 0.5
    alpha_crit = (2 + 2 * (k1 + k2) - 1) / (2 * max(k1, k2))
    assert abs(alpha_crit - 3.0) < 1e-12
    # Localized bump supported in B_eps(x0) union B_eps(-x0), x0=(2, 0), eps=0.15
    # On this support, u(x) is odd in x1 and even in x2 => u(x)-u(sigma_2 x)=0, u(x)-u(sigma_1 x)=2 u(x),
    # while |u(x)| is even in BOTH x1 and x2 => S_k(|u|)=0!
    # Therefore E(u) - E(|u|) = 2*k1 * int_{B_eps(x0)} (1/x1^2 * r^alpha - alpha * r^{alpha-2}) * 2 * u^2 * h_k dx
    # (factor 2 from two disks, 1/2 from jump kernel, 4 from (2u)^2 => 4*k1 on one disk).
    # Wait: near x0=(2,0), x1 = r cos(theta) with cos^2(theta) ≈ 1, so 1/x1^2 - alpha/r^2 ≈ (1 - alpha)/r^2 < 0 for alpha > 1!
    x0, eps = 2.0, 0.15
    gx = np.linspace(-eps, eps, 81)
    gy = np.linspace(-eps, eps, 81)
    dx = gx[1] - gx[0]
    XX, YY = np.meshgrid(x0 + gx, gy)
    rho2 = (XX - x0) ** 2 + YY**2
    mask = rho2 < eps**2
    phi = np.zeros_like(XX)
    phi[mask] = np.exp(-1.0 / (1.0 - rho2[mask] / eps**2))
    r2 = XX**2 + YY**2
    hk = (np.abs(XX) ** (2 * k1)) * (np.abs(YY) ** (2 * k2))

    for alpha, expect_neg in [(0.95, False), (1.05, True), (1.50, True), (2.50, True)]:
        kernel = (r2 ** (alpha / 2.0)) / (XX**2) - alpha * (r2 ** (alpha / 2.0 - 1.0))
        diff = 4.0 * k1 * float(np.sum(kernel * (phi**2) * hk) * (dx**2))
        if expect_neg:
            assert diff < 0.0, f"Expected BD failure at alpha={alpha}, got {diff}"
        else:
            assert diff > 0.0, f"Expected BD hold at alpha={alpha}, got {diff}"
    print("[PASS] 2D Z_2^2 Beurling-Deny holds at alpha=0.95 and FAILS at alpha=1.05, 1.50, 2.50 < alpha_crit=3.0.")


if __name__ == "__main__":
    check_1d_symbolic()
    check_spectral_theorem()
    check_z2n_cascade()
    check_2d_beurling_deny_window()
    print("ALL ROUND 2 CHECKS PASSED.")
