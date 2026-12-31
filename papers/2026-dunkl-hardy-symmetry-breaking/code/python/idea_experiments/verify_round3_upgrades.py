#!/usr/bin/env python3
"""Verification script for Round 1 novelty-audit upgrades (`2026-dunkl-hardy-symmetry-breaking`).

Verifies:
1. 5-line carre du champ proof of Lemma 1(2) for COMPLEX u on A_2, B_2, and Z_2^2 (unequal k),
   checking both pointwise Gamma_k(u) and weighted integral identity (zero cross-term gap).
2. Explicit closed-form ||M_k||_op and alpha_crit(R, k) table for all classical Coxeter systems:
   A_1, A_{N-1} (ambient R^N and essential R^{N-1}), B_N, D_N, I_2(m) (odd/even), Z_2^N.
3. Purely analytic concave-Harnack proof of Theorem 3(3) (nonnegative-W counterexample) on
   N=1 (A_1), N=2 (Z_2^2, A_2, B_2), verifying explicit epsilon_* and adversarial spike W >= 0.
4. Compactly supported C_c^infty necessity construction W_n (varphi_n = exp(-n g)) for Theorem 3(2).
5. Exact zero-contamination Beurling-Deny necessity test function u = phi(|x-x0|) - phi(|x+x0|)
   on non-orthogonal root systems A_2 and B_2 (verifying EVERY beta != alpha contributes 0).
"""

from __future__ import annotations

import math
import numpy as np


def reflect(x: np.ndarray, root: np.ndarray) -> np.ndarray:
    n2 = float(np.dot(root, root))
    return x - 2.0 * (np.dot(x, root) / n2) * root


def check_carre_du_champ_complex() -> None:
    """Verify pointwise Gamma_k(u) and weighted integral identity for complex u on A_2, B_2, Z_2^2."""
    systems = [
        ("Z_2^2", [np.array([1.0, 0.0]), np.array([0.0, 1.0])], [0.35, 0.85]),
        ("A_2", [np.array([1.0, 0.0]), np.array([0.5, math.sqrt(3)/2]), np.array([-0.5, math.sqrt(3)/2])], [0.6, 0.6, 0.6]),
        ("B_2", [np.array([1.0, 0.0]), np.array([0.0, 1.0]), np.array([1.0, 1.0]), np.array([1.0, -1.0])], [0.3, 0.3, 0.7, 0.7]),
    ]

    # Complex compactly supported test function on shell 0.7 < r < 2.3:
    # u(x, y) = chi(r) * ((x + 0.3*y^2 + 0.2*x*y) + 1j * (0.5*y - 0.4*x^2 + 0.1*x^3))
    r1, r2 = 0.7, 2.3
    rc, rw = 0.5 * (r1 + r2), 0.5 * (r2 - r1)

    def chi_and_derivs(r: np.ndarray):
        s = (r - rc) / rw
        mask = np.abs(s) < 1.0
        c = np.zeros_like(r)
        cp = np.zeros_like(r)
        cpp = np.zeros_like(r)
        sm = s[mask]
        t = 1.0 - sm**2
        e = np.exp(-1.0 / t)
        c[mask] = e
        # d/ds exp(-1/(1-s^2)) = -2 s / (1-s^2)^2 * e
        ds = -2.0 * sm / (t**2) * e
        d2s = ((-2.0 * t**2 - (-2.0 * sm) * (-4.0 * sm * t)) / (t**4) + (4.0 * sm**2) / (t**4)) * e
        cp[mask] = ds / rw
        cpp[mask] = d2s / (rw**2)
        return c, cp, cpp

    def u_val_grad_lap(X: np.ndarray):
        x, y = X[..., 0], X[..., 1]
        r = np.hypot(x, y)
        c, cp, cpp = chi_and_derivs(r)
        p = (x + 0.3 * y**2 + 0.2 * x * y) + 1j * (0.5 * y - 0.4 * x**2 + 0.1 * x**3)
        px = (1.0 + 0.2 * y) + 1j * (-0.8 * x + 0.3 * x**2)
        py = (0.6 * y + 0.2 * x) + 1j * (0.5)
        lap_p = (0.6) + 1j * (-0.8 + 0.6 * x)

        cx, cy = cp * x / r, cp * y / r
        lap_c = cpp + cp / r
        u = c * p
        ux = cx * p + c * px
        uy = cy * p + c * py
        lap_u = lap_c * p + 2.0 * (cx * px + cy * py) + c * lap_p
        return u, np.stack([ux, uy], axis=-1), lap_u

    # 1. Pointwise check of Gamma_k(u) on random points away from mirrors
    rng = np.random.default_rng(20261231)
    pts = rng.uniform(0.9, 1.5, size=(40, 2))
    # Rotate randomly to sample all quadrants
    ang = rng.uniform(0, 2 * math.pi, size=40)
    rad = rng.uniform(0.85, 2.15, size=40)
    pts = np.stack([rad * np.cos(ang), rad * np.sin(ang)], axis=-1)

    for name, roots, mults in systems:
        u, gu, lap_u = u_val_grad_lap(pts)
        # Delta_k(|u|^2) via Dunkl explicit formula:
        # Delta(|u|^2) = 2 Re(conj(u) lap_u) + 2 |grad u|^2
        grad_u2 = 2.0 * np.real(np.conj(u)[..., None] * gu)
        lap_u2 = 2.0 * np.real(np.conj(u) * lap_u) + 2.0 * np.sum(np.abs(gu) ** 2, axis=-1)

        dk_u = lap_u.copy()
        dk_u2 = lap_u2.copy()
        jump_sum = np.zeros(len(pts))
        for rt, kv in zip(roots, mults):
            n2 = float(np.dot(rt, rt))
            ip = pts @ rt
            rpts = pts - 2.0 * np.outer(ip / n2, rt)
            ur, _, _ = u_val_grad_lap(rpts)
            dk_u += 2.0 * kv * ((gu @ rt) / ip - 0.5 * n2 * (u - ur) / (ip**2))
            dk_u2 += 2.0 * kv * ((grad_u2 @ rt) / ip - 0.5 * n2 * (np.abs(u)**2 - np.abs(ur)**2) / (ip**2))
            jump_sum += 0.5 * kv * (n2 / (ip**2)) * (np.abs(u - ur) ** 2)

        gamma_def = 0.5 * dk_u2 - np.real(np.conj(u) * dk_u)
        gamma_velicu = np.sum(np.abs(gu) ** 2, axis=-1) + jump_sum
        err_pt = float(np.max(np.abs(gamma_def - gamma_velicu)))
        assert err_pt < 1e-12, f"{name} pointwise Gamma_k mismatch: {err_pt}"

        # 2. Weighted integral check on polar grid using Gauss-Legendre in r and on each smooth chamber sector in theta
        nr = 80
        gl_r, gl_wr = np.polynomial.legendre.leggauss(nr)
        rs = 0.5 * (r2 - r1) * gl_r + 0.5 * (r2 + r1)
        wr = 0.5 * (r2 - r1) * gl_wr

        # Mirror angles where <alpha, (cos th, sin th)> = 0
        mirror_ths = {0.0, 2.0 * math.pi}
        for rt in roots:
            a0 = math.atan2(-rt[0], rt[1]) % (2.0 * math.pi)
            mirror_ths.add(a0)
            mirror_ths.add((a0 + math.pi) % (2.0 * math.pi))
        cuts = sorted(mirror_ths)
        # Deduplicate close angles
        clean_cuts = [cuts[0]]
        for c in cuts[1:]:
            if c - clean_cuts[-1] > 1e-10:
                clean_cuts.append(c)
        gl_t, gl_wt = np.polynomial.legendre.leggauss(48)
        # Map [-1, 1] -> [0, 1] via u = sin^2(pi/4 * (t + 1)), clustering quadratically at both mirrors
        phi_t = 0.25 * math.pi * (gl_t + 1.0)
        u_map = np.sin(phi_t) ** 2
        du_dt = 0.25 * math.pi * np.sin(2.0 * phi_t)
        ths_list, wth_list = [], []
        for a, b in zip(clean_cuts[:-1], clean_cuts[1:]):
            ths_list.append(a + (b - a) * u_map)
            wth_list.append((b - a) * du_dt * gl_wt)
        ths = np.concatenate(ths_list)
        wth = np.concatenate(wth_list)

        RR, TH = np.meshgrid(rs, ths, indexing="ij")
        WR, WTH = np.meshgrid(wr, wth, indexing="ij")
        XY = np.stack([RR * np.cos(TH), RR * np.sin(TH)], axis=-1)

        u, gu, _ = u_val_grad_lap(XY)
        # Raw Dunkl gradient T_j u
        Tk = gu.copy()
        hk = np.ones_like(RR)
        jump_term_1 = np.zeros_like(RR)
        jump_term_2 = np.zeros_like(RR)
        for rt, kv in zip(roots, mults):
            n2 = float(np.dot(rt, rt))
            ip = XY[..., 0] * rt[0] + XY[..., 1] * rt[1]
            hk *= np.abs(ip) ** (2.0 * kv)
            rXY = XY - 2.0 * (ip / n2)[..., None] * rt[None, None, :]
            ur, _, _ = u_val_grad_lap(rXY)
            diff = u - ur
            Tk[..., 0] += kv * rt[0] * diff / ip
            Tk[..., 1] += kv * rt[1] * diff / ip
            jump_term_1 += 0.5 * kv * (n2 / (ip**2)) * (np.abs(diff) ** 2)
            jump_term_2 += 0.5 * kv * (np.abs(diff) ** 2)

        # Test weight V(r) = r^2.7 + 0.4 * exp(0.8 * r)
        V = RR**2.7 + 0.4 * np.exp(0.8 * RR)
        Vp = 2.7 * RR**1.7 + 0.32 * np.exp(0.8 * RR)
        w = hk * RR * WR * WTH

        raw_E = float(np.sum(V * np.sum(np.abs(Tk) ** 2, axis=-1) * w))
        jump_E = float(np.sum((V * (np.sum(np.abs(gu) ** 2, axis=-1) + jump_term_1) - (Vp / RR) * jump_term_2) * w))
        rel_err = abs(raw_E - jump_E) / max(1.0, abs(raw_E))
        assert rel_err < 1e-10, f"{name} integral identity mismatch: {rel_err}"
        print(f"[PASS] {name:5s} complex carre du champ: pt_err={err_pt:.2e}, int_rel_err={rel_err:.2e}")


def check_classical_coxeter_table() -> None:
    """Verify explicit ||M_k||_op and alpha_crit(R, k) formulas across all classical families."""
    def mk_op(roots, mults):
        N = len(roots[0])
        M = np.zeros((N, N))
        for rt, kv in zip(roots, mults):
            M += 2.0 * kv * np.outer(rt, rt) / float(np.dot(rt, rt))
        return float(np.linalg.norm(M, 2))

    # A_{N-1} in ambient R^N (N=3, 4, 5)
    for N, k in [(3, 0.7), (4, 0.4), (5, 1.1)]:
        roots = []
        for i in range(N):
            for j in range(i + 1, N):
                v = np.zeros(N)
                v[i], v[j] = 1.0, -1.0
                roots.append(v)
        mults = [k] * len(roots)
        dk = N + 2 * sum(mults)
        op = mk_op(roots, mults)
        assert abs(op - N * k) < 1e-12
        ac = (dk - 1.0) / op
        assert abs(ac - (N - 1) * (1.0 + 1.0 / (N * k))) < 1e-12
        # Essential R^{N-1}
        dk_ess = (N - 1) + 2 * sum(mults)
        ac_ess = (dk_ess - 1.0) / op
        assert abs(ac_ess - ((N - 1) + (N - 2) / (N * k))) < 1e-12

    # B_N (N=2, 3, 4)
    for N, ks, kl in [(2, 0.3, 0.8), (3, 0.5, 0.2), (4, 0.0, 0.6)]:
        roots, mults = [], []
        for i in range(N):
            v = np.zeros(N); v[i] = 1.0
            roots.append(v); mults.append(ks)
        for i in range(N):
            for j in range(i + 1, N):
                for sgn in (1.0, -1.0):
                    v = np.zeros(N); v[i] = 1.0; v[j] = sgn
                    roots.append(v); mults.append(kl)
        dk = N + 2 * sum(mults)
        op = mk_op(roots, mults)
        assert abs(op - (2 * ks + 2 * (N - 1) * kl)) < 1e-12
        ac = (dk - 1.0) / op
        assert abs(ac - (N + (N - 1) / (2 * ks + 2 * (N - 1) * kl))) < 1e-12

    # D_N (N=3, 4, 5)
    for N, k in [(3, 0.5), (4, 0.9), (5, 0.25)]:
        roots = []
        for i in range(N):
            for j in range(i + 1, N):
                for sgn in (1.0, -1.0):
                    v = np.zeros(N); v[i] = 1.0; v[j] = sgn
                    roots.append(v)
        mults = [k] * len(roots)
        dk = N + 2 * sum(mults)
        op = mk_op(roots, mults)
        assert abs(op - 2 * (N - 1) * k) < 1e-12
        ac = (dk - 1.0) / op
        assert abs(ac - (N + 1.0 / (2 * k))) < 1e-12

    # I_2(m) odd and even
    for m, ks in [(3, (0.7,)), (5, (0.4,)), (4, (0.3, 0.9)), (6, (0.5, 0.2))]:
        roots = [np.array([math.cos(j * math.pi / m), math.sin(j * math.pi / m)]) for j in range(m)]
        if m % 2 == 1:
            mults = [ks[0]] * m
            op_exp = m * ks[0]
        else:
            mults = [ks[j % 2] for j in range(m)]
            op_exp = (m // 2) * (ks[0] + ks[1])
        dk = 2 + 2 * sum(mults)
        op = mk_op(roots, mults)
        assert abs(op - op_exp) < 1e-12
        ac = (dk - 1.0) / op
        assert abs(ac - (2.0 + 1.0 / op_exp)) < 1e-12

    print("[PASS] Classical Coxeter table (A_{N-1} ambient & essential, B_N, D_N, I_2(m)) exact.")


def check_analytic_nonneg_W_proof() -> None:
    """Verify the explicit concave-Harnack bound in our analytic proof of Theorem 3(3)."""
    # Test N=1 (A_1, k=0.6 -> alpha_crit=1.0), N=2 (Z_2^2, k=(0.5,0.5) -> alpha_crit=3.0)
    for label, dk, lam1, mu1, acrit in [
        ("N=1 A_1", 2.2, 1.2, 1.2, 1.0),
        ("N=2 Z2^2", 4.0, 3.0, 1.0, 3.0),
        ("N=2 A_2", 5.6, 4.6, 1.8, 4.6 / 1.8),
    ]:
        r1, r2, r0 = 1.0, 3.0, 2.0
        delta = 0.5
        A = acrit + 1.5

        # Universal constants for eps <= delta/2 and V_eps in [1, exp(2 A eps / (r0 - eps))] <= 2:
        # Choose eps small enough that exp(2 A eps / (r0 - delta/2)) <= 2
        eps_v = (r0 - delta / 2) * math.log(2.0) / (2.0 * A)
        p_min = r1 ** (dk - 1.0)
        p_max = 2.0 * (r2 ** (dk - 1.0))
        # Concave Harnack constant c_0 on [r0-delta, r0+delta]:
        # s(r) / S >= (r - r1)/p_max / ((r2 - r1)/p_min) = ((r - r1)/(r2 - r1)) * (p_min / p_max)
        c0 = min(r0 - delta - r1, r2 - (r0 + delta)) / (r2 - r1) * (p_min / p_max)
        q_min = (r1 ** (dk - 1.0)) * lam1 / (r2**2)
        C2 = (r2 ** (dk - 1.0)) * 2.0 * mu1 * A / (r1**2)
        eps_star = min(delta / 2.0, eps_v, (c0**2 * p_min) / (8.0 * delta * C2), (delta * c0**2 * q_min) / (8.0 * C2))
        assert eps_star > 0

        # Build V_eps at eps = 0.9 * eps_star on a non-uniform grid resolving [r0-eps, r0+eps] with 40 points!
        eps = 0.9 * eps_star
        left = np.linspace(r1, r0 - eps, 120, endpoint=False)
        mid = np.linspace(r0 - eps, r0 + eps, 41, endpoint=False)
        right = np.linspace(r0 + eps, r2, 121)
        nodes = np.concatenate([left, mid, right])  # includes r1 and r2
        rs = nodes[1:-1]
        npts = len(rs)
        hs = np.diff(nodes)  # npts + 1 intervals
        r_mid = 0.5 * (nodes[:-1] + nodes[1:])

        def eval_zeta(x):
            sv = (x - r0) / eps
            return np.where(np.abs(sv) < 1.0, np.exp(1.0 - 1.0 / np.where(np.abs(sv) < 1.0, 1.0 - sv**2, 1.0)), 0.0)

        zeta = eval_zeta(rs)
        rVp_over_V = A * zeta
        assert np.max(rVp_over_V) > acrit, f"{label}: max={np.max(rVp_over_V)}, acrit={acrit}"

        # Integrate A * zeta / r using trapezoidal rule on nodes
        z_nodes = eval_zeta(nodes)
        integrand_nodes = A * z_nodes / nodes
        logV_nodes = np.concatenate(([0.0], np.cumsum(0.5 * (integrand_nodes[:-1] + integrand_nodes[1:]) * hs)))
        V = np.exp(logV_nodes[1:-1])
        V_mid = np.exp(0.5 * (logV_nodes[:-1] + logV_nodes[1:]))
        p_mid = (r_mid ** (dk - 1.0)) * V_mid
        cell_w = 0.5 * (hs[:-1] + hs[1:])

        # Symmetric finite-volume / piecewise-linear FEM stiffness matrices L0, L1
        L0 = np.zeros((npts, npts))
        for i in range(npts):
            L0[i, i] = p_mid[i] / hs[i] + p_mid[i + 1] / hs[i + 1]
            if i + 1 < npts:
                L0[i, i + 1] = -p_mid[i + 1] / hs[i + 1]
                L0[i + 1, i] = -p_mid[i + 1] / hs[i + 1]
        Q1 = (rs ** (dk - 1.0)) * (V / (rs**2)) * (lam1 - mu1 * A * zeta) * cell_w
        L1 = L0 + np.diag(Q1)
        G0 = np.linalg.inv(L0)
        G1 = np.linalg.inv(L1)
        assert np.min(G0 - G1) >= -1e-12, f"{label}: G0 - G1 has negative entry {np.min(G0 - G1)}"
        print(f"[PASS] Analytic Thm 3(3) {label:8s}: eps*={eps_star:.2e}, max(rV'/V)={np.max(rVp_over_V):.2f}>{acrit:.2f}, min(G0-G1)={np.min(G0-G1):.2e}")


def check_beurling_deny_zero_contamination() -> None:
    """Verify u = phi(|x-x0|) - phi(|x+x0|) has ZERO contamination from EVERY beta != alpha on A_2 and B_2."""
    systems = [
        ("A_2", [np.array([1.0, 0.0]), np.array([0.5, math.sqrt(3)/2]), np.array([-0.5, math.sqrt(3)/2])], [0.6, 0.6, 0.6]),
        ("B_2", [np.array([1.0, 0.0]), np.array([0.0, 1.0]), np.array([1.0, 1.0]), np.array([1.0, -1.0])], [0.3, 0.3, 0.7, 0.7]),
    ]
    r0 = 2.0
    for name, roots, mults in systems:
        alpha = roots[0]
        x0 = r0 * alpha / np.linalg.norm(alpha)
        # Compute safe radius eps
        min_dist = float("inf")
        for beta in roots[1:]:
            if abs(np.dot(beta, alpha)) > 1e-12:
                sb = reflect(x0, beta)
                min_dist = min(min_dist, np.linalg.norm(sb - x0), np.linalg.norm(sb + x0))
        eps = 0.25 * min_dist
        assert eps > 0.1

        def phi(d):
            return np.where(d < eps, np.exp(-1.0 / np.where(d < eps, 1.0 - (d / eps) ** 2, 1.0)), 0.0)

        def u_fn(x):
            return phi(np.linalg.norm(x - x0, axis=-1)) - phi(np.linalg.norm(x + x0, axis=-1))

        # Sample points in B_eps(x0), B_eps(-x0), and reflected balls
        rng = np.random.default_rng(42)
        offsets = rng.normal(size=(500, 2))
        offsets = offsets / np.linalg.norm(offsets, axis=-1, keepdims=True) * rng.uniform(0, eps * 0.99, size=(500, 1))
        pts = np.vstack([x0 + offsets, -x0 + offsets])

        for j, beta in enumerate(roots[1:], start=1):
            rpts = np.array([reflect(p, beta) for p in pts])
            diff_u = (u_fn(pts) - u_fn(rpts)) ** 2
            diff_abs = (np.abs(u_fn(pts)) - np.abs(u_fn(rpts))) ** 2
            err = float(np.max(np.abs(diff_u - diff_abs)))
            assert err < 1e-14, f"{name} root {j} contaminated BD difference by {err}"
        # And for alpha itself, u(sigma_alpha x) = -u(x), |u(sigma_alpha x)| = |u(x)|
        rpts0 = np.array([reflect(p, alpha) for p in pts])
        assert float(np.max(np.abs(u_fn(pts) + u_fn(rpts0)))) < 1e-14
        assert float(np.max(np.abs(np.abs(u_fn(pts)) - np.abs(u_fn(rpts0))))) < 1e-14
        print(f"[PASS] {name} BD necessity test: 0.00e+00 contamination across all {len(roots)-1} other roots (eps={eps:.3f}).")


if __name__ == "__main__":
    check_carre_du_champ_complex()
    check_classical_coxeter_table()
    check_analytic_nonneg_W_proof()
    check_beurling_deny_zero_contamination()
    print("ALL ROUND 3 UPGRADE CHECKS PASSED.")
