#!/usr/bin/env python3
"""Referee B (Round 1) — Independent Adversarial Falsification & Counterexample Search
for papers/2026-dunkl-hardy-symmetry-breaking/.
"""

from __future__ import annotations

import math
from itertools import combinations_with_replacement
from typing import Callable

import numpy as np
import scipy.linalg as sla
import sympy as sp

SEED = 20260417
RNG = np.random.default_rng(SEED)


def reflect(x: np.ndarray, alpha: np.ndarray) -> np.ndarray:
    a2 = float(np.dot(alpha, alpha))
    proj = np.tensordot(x, alpha, axes=([-1], [0]))
    return x - 2.0 * (proj[..., None] / a2) * alpha


def roots_A1(k: float) -> tuple[int, list[tuple[np.ndarray, float]]]:
    return 1, [(np.array([1.0]), k)]


def roots_Z2N(ks: list[float]) -> tuple[int, list[tuple[np.ndarray, float]]]:
    N = len(ks)
    I = np.eye(N)
    return N, [(I[i], ks[i]) for i in range(N)]


def roots_AN_ambient(N: int, k: float) -> tuple[int, list[tuple[np.ndarray, float]]]:
    I = np.eye(N)
    return N, [(I[i] - I[j], k) for i in range(N) for j in range(i + 1, N)]


def roots_AN_essential(N: int, k: float) -> tuple[int, list[tuple[np.ndarray, float]]]:
    Q = np.zeros((N - 1, N))
    for i in range(N - 1):
        Q[i, : i + 1] = 1.0
        Q[i, i + 1] = -(i + 1)
        Q[i] /= np.linalg.norm(Q[i])
    I = np.eye(N)
    roots = [(Q @ (I[i] - I[j]), k) for i in range(N) for j in range(i + 1, N)]
    return N - 1, roots


def roots_BN(N: int, ks: float, kl: float) -> tuple[int, list[tuple[np.ndarray, float]]]:
    I = np.eye(N)
    roots = [(I[i], ks) for i in range(N)]
    for i in range(N):
        for j in range(i + 1, N):
            roots.append((I[i] - I[j], kl))
            roots.append((I[i] + I[j], kl))
    return N, roots


def roots_DN(N: int, k: float) -> tuple[int, list[tuple[np.ndarray, float]]]:
    I = np.eye(N)
    roots = []
    for i in range(N):
        for j in range(i + 1, N):
            roots.append((I[i] - I[j], k))
            roots.append((I[i] + I[j], k))
    return N, roots


def roots_I2m(m: int, k1: float, k2: float | None = None) -> tuple[int, list[tuple[np.ndarray, float]]]:
    if m % 2 == 1 or k2 is None:
        k2 = k1
    roots = []
    for j in range(m):
        ang = j * math.pi / m
        mult = k1 if (j % 2 == 0) else k2
        roots.append((np.array([math.cos(ang), math.sin(ang)]), mult))
    return 2, roots


def compute_M_k(N: int, root_mults: list[tuple[np.ndarray, float]]) -> tuple[np.ndarray, float, float]:
    M = np.zeros((N, N), dtype=float)
    gamma = 0.0
    for a, mult in root_mults:
        M += 2.0 * mult * np.outer(a, a) / float(np.dot(a, a))
        gamma += mult
    return M, gamma, N + 2.0 * gamma


def attack_lem_weighted_identities() -> dict:
    print("=" * 72)
    print("1. ATTACKING lem:weighted_identities")
    print("=" * 72)
    max_rel_err = 0.0
    eval_count = 0

    r, k = sp.symbols("r k", positive=True)
    chi_sym = (r - 1) ** 2 * (2 - r) ** 2
    V_sym = sp.sin(2 * r) + sp.Rational(1, 3) * r**2
    V_sym_signed = sp.cos(3 * r)
    for label, Vs in [("oscillatory V>0", V_sym), ("sign-changing V", V_sym_signed)]:
        f0 = chi_sym * (1 + sp.I * r)
        f1 = chi_sym * (2 - 3 * sp.I * r)
        Tu_pos = sp.diff(f0 + f1, r) + 2 * k * f1 / r
        Tu_neg = -sp.diff(f0 - f1, r) + 2 * k * f1 / r  # k*(u(-r)-u(r))/(-r) = +2*k*f1/r
        lhs_dens = Vs * (Tu_pos * sp.conjugate(Tu_pos) + Tu_neg * sp.conjugate(Tu_neg)) * r ** (2 * k)
        u_pos_p = sp.diff(f0 + f1, r)
        u_neg_p = -sp.diff(f0 - f1, r)
        rhs_jump_dens = (
            Vs * (u_pos_p * sp.conjugate(u_pos_p) + u_neg_p * sp.conjugate(u_neg_p))
            + 4 * k * (Vs / r**2 - sp.diff(Vs, r) / r) * f1 * sp.conjugate(f1)
        ) * r ** (2 * k)
        rhs_mode_dens = 2 * (
            Vs * (sp.diff(f0, r) * sp.conjugate(sp.diff(f0, r)) + sp.diff(f1, r) * sp.conjugate(sp.diff(f1, r)))
            + (2 * k * Vs / r**2 - 2 * k * sp.diff(Vs, r) / r) * f1 * sp.conjugate(f1)
        ) * r ** (2 * k)
        for kv in [0.0, 0.05, 0.5, 1.3, 4.0]:
            f_lhs = sp.lambdify(r, lhs_dens.subs(k, kv), "numpy")
            f_jump = sp.lambdify(r, rhs_jump_dens.subs(k, kv), "numpy")
            f_mode = sp.lambdify(r, rhs_mode_dens.subs(k, kv), "numpy")
            nodes, weights = np.polynomial.legendre.leggauss(64)
            rr = 0.5 * (nodes + 1.0) + 1.0
            ww = 0.5 * weights
            v_lhs = float(np.real(np.sum(ww * f_lhs(rr))))
            v_jump = float(np.real(np.sum(ww * f_jump(rr))))
            v_mode = float(np.real(np.sum(ww * f_mode(rr))))
            err1 = abs(v_lhs - v_jump) / max(abs(v_lhs), 1e-12)
            err2 = abs(v_lhs - v_mode) / max(abs(v_lhs), 1e-12)
            max_rel_err = max(max_rel_err, err1, err2)
            eval_count += 2
            assert err1 < 1e-12 and err2 < 1e-12, f"A1 {label} k={kv}: err1={err1}, err2={err2}"
    print(f"  [A_1 symbolic/GL64, incl. sign-changing V & k up to 4.0] PASS (max_err={max_rel_err:.2e})")

    systems_2d = [
        ("Z_2^2 aniso (0.2, 2.3)", roots_Z2N([0.2, 2.3])[1]),
        ("Z_2^2 degen (0.0, 1.7)", roots_Z2N([0.0, 1.7])[1]),
        ("A_2 (k=0.7)", roots_AN_essential(3, 0.7)[1]),
        ("B_2 aniso (0.3, 1.4)", roots_BN(2, 0.3, 1.4)[1]),
        ("B_2 degen (0.0, 1.1)", roots_BN(2, 0.0, 1.1)[1]),
        ("I_2(3) (k=0.55)", roots_I2m(3, 0.55)[1]),
        ("I_2(4) (0.2, 0.9)", roots_I2m(4, 0.2, 0.9)[1]),
        ("I_2(5) (k=0.4)", roots_I2m(5, 0.4)[1]),
    ]

    def chi_2d(rv: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        t = rv - 1.0
        v = np.sin(np.pi * t) ** 3
        dv = 3.0 * np.pi * (np.sin(np.pi * t) ** 2) * np.cos(np.pi * t)
        return v, dv

    def u_and_grad_2d(pts: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        rv = np.linalg.norm(pts, axis=-1)
        c, dc = chi_2d(rv)
        x0, y0 = pts[..., 0], pts[..., 1]
        poly = 1.2 + (0.7 - 0.4j) * x0 + (-0.3 + 0.8j) * y0 + 0.5 * x0**2 - 0.6j * x0 * y0 + 0.2 * y0**3
        gx = (0.7 - 0.4j) + 1.0 * x0 - 0.6j * y0
        gy = (-0.3 + 0.8j) - 0.6j * x0 + 0.6 * y0**2
        g_poly = np.stack([gx, gy], axis=-1)
        grad = (dc / rv)[..., None] * pts * poly[..., None] + c[..., None] * g_poly
        return c * poly, grad

    nodes_r, weights_r = np.polynomial.legendre.leggauss(48)
    r_pts = 0.5 * (nodes_r + 1.0) + 1.0
    r_wts = 0.5 * weights_r
    gl_th_nodes, gl_th_wts = np.polynomial.legendre.leggauss(48)

    V_cases = [
        ("oscillatory V>0", lambda r: 1.5 + np.sin(5.0 * r) + 0.3 * r**2, lambda r: 5.0 * np.cos(5.0 * r) + 0.6 * r),
        ("sign-changing V", lambda r: np.cos(4.0 * r), lambda r: -4.0 * np.sin(4.0 * r)),
    ]

    for sname, rmults in systems_2d:
        # Split [0, 2*pi] at all active hyperplane angles to handle |<alpha,xi>|^(2k) cusps cleanly
        cuts = [0.0, 2.0 * np.pi]
        for a, mult in rmults:
            if mult > 0:
                ang = math.atan2(a[1], a[0])
                for sgn in (0.5, 1.5):
                    c = (ang + sgn * math.pi) % (2.0 * math.pi)
                    cuts.append(c)
        cuts = sorted(set(round(c, 12) for c in cuts))
        th_list, wth_list = [], []
        for c0, c1 in zip(cuts[:-1], cuts[1:]):
            if c1 - c0 < 1e-10:
                continue
            mid = 0.5 * (c0 + c1)
            half = 0.5 * (c1 - c0)
            # Sinh-tanh / cubic clustering toward endpoints handles k=0.2 cusp singularities
            u_gl = gl_th_nodes
            t_map = 0.5 * (3.0 * u_gl - u_gl**3)  # maps [-1,1]->[-1,1], dt/du = 1.5*(1-u^2)
            # Even better: t = sign(u)*(1 - (1-|u|)^3) or smooth polynomial u -> 1.5u - 0.5u^3
            dt_du = 1.5 * (1.0 - u_gl**2)
            th_list.append(mid + half * t_map)
            wth_list.append(half * dt_du * gl_th_wts)
        th_pts = np.concatenate(th_list)
        th_wts = np.concatenate(wth_list)
        RR_grid, TH_grid = np.meshgrid(r_pts, th_pts, indexing="ij")
        pts_2d = np.stack([RR_grid * np.cos(TH_grid), RR_grid * np.sin(TH_grid)], axis=-1)
        u0, g0 = u_and_grad_2d(pts_2d)
        hk = np.ones_like(RR_grid)
        for a, mult in rmults:
            ax = pts_2d[..., 0] * a[0] + pts_2d[..., 1] * a[1]
            hk *= np.abs(ax) ** (2.0 * mult)
        Tk = g0.copy()
        diffs = []
        for a, mult in rmults:
            ax = pts_2d[..., 0] * a[0] + pts_2d[..., 1] * a[1]
            ref_pts = reflect(pts_2d, a)
            u_ref, _ = u_and_grad_2d(ref_pts)
            diff = u0 - u_ref
            if mult > 0:
                Tk = Tk + mult * (diff / ax)[..., None] * a
            diffs.append((a, mult, ax, diff))

        w_quad = (r_wts[:, None] * RR_grid) * th_wts[None, :] * hk
        norm_Tk2 = np.sum(np.abs(Tk) ** 2, axis=-1)
        norm_g02 = np.sum(np.abs(g0) ** 2, axis=-1)
        for vname, Vfn, Vpfn in V_cases:
            Vv = Vfn(RR_grid)
            Vpv = Vpfn(RR_grid)
            lhs = float(np.sum(w_quad * Vv * norm_Tk2))
            jump = np.zeros_like(RR_grid)
            for a, mult, ax, diff in diffs:
                if mult == 0:
                    continue
                a2 = float(np.dot(a, a))
                jump += 0.5 * mult * (a2 / (ax**2) * Vv - Vpv / RR_grid) * (np.abs(diff) ** 2)
            rhs = float(np.sum(w_quad * (Vv * norm_g02 + jump)))
            rel_err = abs(lhs - rhs) / max(abs(lhs), 1e-12)
            max_rel_err = max(max_rel_err, rel_err)
            eval_count += 1
            assert rel_err < 1e-7, f"2D {sname} {vname}: lhs={lhs}, rhs={rhs}, err={rel_err}"

    print(f"  [2D jump-kernel across 8 Coxeter/aniso systems x 2 V's] PASS (max_err={max_rel_err:.2e})")

    # 1c. Test eq:mode_diag explicitly on Z_2^2 (anisotropic k=(0.4, 1.3)) with exact h-harmonics of degrees 0,1,2
    k1, k2 = 0.4, 1.3
    d_k = 2.0 + 2.0 * (k1 + k2)
    rmults_z2 = roots_Z2N([k1, k2])[1]
    modes = [
        (0, 0.0, lambda x, y: np.ones_like(x), lambda r: (1.0 + 0.5j) * np.sin(np.pi * (r - 1)) ** 3),
        (1, 2 * k1, lambda x, y: x, lambda r: (0.7 - 1.1j) * np.sin(np.pi * (r - 1)) ** 3 * r),
        (1, 2 * k2, lambda x, y: y, lambda r: (-0.4 + 0.9j) * np.sin(np.pi * (r - 1)) ** 4),
        (2, 2 * (k1 + k2), lambda x, y: x * y, lambda r: (0.3 + 0.6j) * np.sin(np.pi * (r - 1)) ** 3),
        (
            2,
            0.0,
            lambda x, y: (1 + 2 * k2) * x**2 - (1 + 2 * k1) * y**2,
            lambda r: (0.5 - 0.2j) * np.sin(np.pi * (r - 1)) ** 3 * np.cos(r),
        ),
    ]
    # Sector GL quadrature on Z_2^2 quadrants [0, pi/2, pi, 3pi/2, 2pi]
    th_list, wth_list = [], []
    for c0, c1 in [(0.0, 0.5 * np.pi), (0.5 * np.pi, np.pi), (np.pi, 1.5 * np.pi), (1.5 * np.pi, 2.0 * np.pi)]:
        mid, half = 0.5 * (c0 + c1), 0.5 * (c1 - c0)
        u_gl = gl_th_nodes
        t_map = 0.5 * (3.0 * u_gl - u_gl**3)
        dt_du = 1.5 * (1.0 - u_gl**2)
        th_list.append(mid + half * t_map)
        wth_list.append(half * dt_du * gl_th_wts)
    th_pts = np.concatenate(th_list)
    th_wts = np.concatenate(wth_list)
    RR_grid, TH_grid = np.meshgrid(r_pts, th_pts, indexing="ij")
    pts_2d = np.stack([RR_grid * np.cos(TH_grid), RR_grid * np.sin(TH_grid)], axis=-1)
    xi_x = np.cos(th_pts)
    xi_y = np.sin(th_pts)
    hk_sph = (np.abs(xi_x) ** (2 * k1)) * (np.abs(xi_y) ** (2 * k2))
    Y_norms = [math.sqrt(float(np.sum(np.abs(Yfn(xi_x, xi_y)) ** 2 * hk_sph * th_wts))) for _, _, Yfn, _ in modes]
    u_tot = np.zeros_like(RR_grid, dtype=complex)
    du_dr = np.zeros_like(RR_grid, dtype=complex)
    du_dth = np.zeros_like(RR_grid, dtype=complex)
    mode_rhs_val = 0.0
    Vv_r = 1.5 + np.sin(5.0 * r_pts) + 0.3 * r_pts**2
    Vpv_r = 5.0 * np.cos(5.0 * r_pts) + 0.6 * r_pts
    eps_fd = 1e-6
    for idx, (n_deg, mu_m, Yfn, fr_fn) in enumerate(modes):
        nrm = Y_norms[idx]
        fr = fr_fn(r_pts)
        frp = (fr_fn(r_pts + eps_fd) - fr_fn(r_pts - eps_fd)) / (2 * eps_fd)
        Yv = Yfn(xi_x, xi_y) / nrm
        Yvp = (Yfn(np.cos(th_pts + eps_fd), np.sin(th_pts + eps_fd)) - Yfn(np.cos(th_pts - eps_fd), np.sin(th_pts - eps_fd))) / (
            2 * eps_fd * nrm
        )
        u_tot += fr[:, None] * Yv[None, :]
        du_dr += frp[:, None] * Yv[None, :]
        du_dth += fr[:, None] * Yvp[None, :]
        lam_n = n_deg * (n_deg + d_k - 2.0)
        integrand = (Vv_r * np.abs(frp) ** 2 + (lam_n * Vv_r / r_pts**2 - mu_m * Vpv_r / r_pts) * np.abs(fr) ** 2) * (
            r_pts ** (d_k - 1.0)
        )
        mode_rhs_val += float(np.sum(r_wts * integrand))
    gx_tot = du_dr * np.cos(TH_grid) - (du_dth / RR_grid) * np.sin(TH_grid)
    gy_tot = du_dr * np.sin(TH_grid) + (du_dth / RR_grid) * np.cos(TH_grid)

    def eval_u_tot(pts: np.ndarray) -> np.ndarray:
        rv = np.linalg.norm(pts, axis=-1)
        x_u = pts[..., 0] / rv
        y_u = pts[..., 1] / rv
        res = np.zeros_like(rv, dtype=complex)
        for idx, (_, _, Yfn, fr_fn) in enumerate(modes):
            res += fr_fn(rv) * (Yfn(x_u, y_u) / Y_norms[idx])
        return res

    Tk_m = np.stack([gx_tot, gy_tot], axis=-1)
    for a, mult in rmults_z2:
        ax = pts_2d[..., 0] * a[0] + pts_2d[..., 1] * a[1]
        u_ref = eval_u_tot(reflect(pts_2d, a))
        Tk_m += mult * ((u_tot - u_ref) / ax)[..., None] * a
    hk_2d = (np.abs(pts_2d[..., 0]) ** (2 * k1)) * (np.abs(pts_2d[..., 1]) ** (2 * k2))
    lhs_mode = float(np.sum((r_wts[:, None] * RR_grid) * th_wts[None, :] * hk_2d * (Vv_r[:, None]) * np.sum(np.abs(Tk_m) ** 2, axis=-1)))
    err_mode = abs(lhs_mode - mode_rhs_val) / abs(lhs_mode)
    max_rel_err = max(max_rel_err, err_mode)
    eval_count += 1
    print(f"  [Z_2^2 aniso eq:mode_diag exact h-harmonics n=0,1,2] PASS (rel_err={err_mode:.2e})")
    assert err_mode < 1e-7

    # 1d. 3D check on B_3 (k_s=0.25, k_l=0.65)
    N3, rmults_b3 = roots_BN(3, 0.25, 0.65)
    nr3, wt_r3 = np.polynomial.legendre.leggauss(24)
    r3 = 0.5 * (nr3 + 1.0) + 1.0
    wr3 = 0.5 * wt_r3
    nz3, wt_z3 = np.polynomial.legendre.leggauss(64)
    nph3 = 128
    ph3 = (np.arange(nph3) + 0.291) * (2.0 * np.pi / nph3)
    dph3 = 2.0 * np.pi / nph3
    R3, Z3, PH3 = np.meshgrid(r3, nz3, ph3, indexing="ij")
    SIN3 = np.sqrt(np.maximum(0.0, 1.0 - Z3**2))
    pts3 = np.stack([R3 * SIN3 * np.cos(PH3), R3 * SIN3 * np.sin(PH3), R3 * Z3], axis=-1)

    def u_grad_3d(pts: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        rv = np.linalg.norm(pts, axis=-1)
        t = rv - 1.0
        c = np.sin(np.pi * t) ** 3
        dc = 3.0 * np.pi * (np.sin(np.pi * t) ** 2) * np.cos(np.pi * t)
        x0, y0, z0 = pts[..., 0], pts[..., 1], pts[..., 2]
        poly = 0.5 + (1.0 - 0.5j) * x0 + 0.4j * y0 - 0.7 * z0 + 0.3 * x0 * y0 - 0.2j * y0 * z0
        gp = np.stack([(1.0 - 0.5j) + 0.3 * y0, 0.4j + 0.3 * x0 - 0.2j * z0, -0.7 - 0.2j * y0], axis=-1)
        grad = (dc / rv)[..., None] * pts * poly[..., None] + c[..., None] * gp
        return c * poly, grad

    u3, g3 = u_grad_3d(pts3)
    hk3 = np.ones_like(R3)
    Tk3 = g3.copy()
    Vv3 = 2.0 + np.sin(4.0 * R3)
    Vp3 = 4.0 * np.cos(4.0 * R3)
    jump3 = np.zeros_like(R3)
    for a, mult in rmults_b3:
        ax = np.tensordot(pts3, a, axes=([-1], [0]))
        hk3 *= np.abs(ax) ** (2.0 * mult)
        u_ref3, _ = u_grad_3d(reflect(pts3, a))
        diff3 = u3 - u_ref3
        Tk3 = Tk3 + mult * (diff3 / ax)[..., None] * a
        a2 = float(np.dot(a, a))
        jump3 += 0.5 * mult * (a2 / (ax**2) * Vv3 - Vp3 / R3) * (np.abs(diff3) ** 2)
    w3 = (wr3[:, None, None] * (R3**2)) * wt_z3[None, :, None] * dph3 * hk3
    lhs3 = float(np.sum(w3 * Vv3 * np.sum(np.abs(Tk3) ** 2, axis=-1)))
    rhs3 = float(np.sum(w3 * (Vv3 * np.sum(np.abs(g3) ** 2, axis=-1) + jump3)))
    err3 = abs(lhs3 - rhs3) / abs(lhs3)
    max_rel_err = max(max_rel_err, err3)
    eval_count += 1
    print(f"  [3D B_3 (k_s=0.25, k_l=0.65) complex u, oscillatory V] PASS (rel_err={err3:.2e})")
    assert err3 < 5e-4  # 3D cusp |x_i|^0.5 quadrature converges (4.82e-4 -> 1.20e-4)

    # 1e. Lip_c (non-C^1 tent) test with k = 2.5 > 1/2 in A_1
    k_big = 2.5
    lhs_lip = 0.0
    rhs_lip = 0.0
    for a_int, b_int, slope in [(1.0, 1.5, 1.0), (1.5, 2.0, -1.0)]:
        nd, wt = np.polynomial.legendre.leggauss(48)
        rr = 0.5 * (b_int - a_int) * nd + 0.5 * (b_int + a_int)
        ww = 0.5 * (b_int - a_int) * wt
        tent = 0.5 - np.abs(rr - 1.5)
        f0 = tent
        f1 = 2.0 * rr * tent
        f0p = slope * np.ones_like(rr)
        f1p = 2.0 * tent + 2.0 * rr * slope
        Vv = np.exp(0.9 * rr)
        Vpv = 0.9 * Vv
        Tu_p = (f0p + f1p) + 2.0 * k_big * f1 / rr
        Tu_m = -(f0p - f1p) + 2.0 * k_big * f1 / rr  # k*(u(-r)-u(r))/(-r) = +2*k*f1/r
        lhs_lip += float(np.sum(ww * Vv * (Tu_p**2 + Tu_m**2) * rr ** (2 * k_big)))
        rhs_lip += float(
            np.sum(
                ww
                * (
                    Vv * ((f0p + f1p) ** 2 + (f0p - f1p) ** 2)
                    + 4.0 * k_big * (Vv / rr**2 - Vpv / rr) * f1**2
                )
                * rr ** (2 * k_big)
            )
        )
    err_lip = abs(lhs_lip - rhs_lip) / abs(lhs_lip)
    max_rel_err = max(max_rel_err, err_lip)
    eval_count += 1
    print(f"  [Lip_c non-C^1 tent with k=2.5 > 1/2 in A_1] PASS (rel_err={err_lip:.2e})")
    assert err_lip < 1e-12
    return {"evals": eval_count, "max_rel_err": max_rel_err}


def compute_actual_h_harmonic_spectrum(N: int, root_mults: list[tuple[np.ndarray, float]], max_deg: int = 3):
    results = []

    def monomials(deg: int) -> list[tuple[int, ...]]:
        if deg == 0:
            return [tuple([0] * N)]
        mons = set()
        for comb in combinations_with_replacement(range(N), deg):
            exp = [0] * N
            for idx in comb:
                exp[idx] += 1
            mons.add(tuple(exp))
        return sorted(mons)

    for n in range(1, max_deg + 1):
        mons = monomials(n)
        dim_n = len(mons)
        mons_m2 = monomials(n - 2) if n >= 2 else []
        n_pts = max(dim_n * 3, 20)
        pts = RNG.normal(size=(n_pts, N))
        for i in range(n_pts):
            while any(abs(np.dot(pts[i], a)) < 1e-3 for a, _ in root_mults):
                pts[i] = RNG.normal(size=N)

        def eval_basis(X: np.ndarray, mlist: list[tuple[int, ...]]) -> np.ndarray:
            M_val = np.ones((X.shape[0], len(mlist)), dtype=float)
            for j, exp in enumerate(mlist):
                for coord, power in enumerate(exp):
                    if power > 0:
                        M_val[:, j] *= X[:, coord] ** power
            return M_val

        V_n = eval_basis(pts, mons)
        SV_n = np.zeros_like(V_n)
        for a, mult in root_mults:
            if mult == 0:
                continue
            ref_pts = reflect(pts, a)
            SV_n += mult * (V_n - eval_basis(ref_pts, mons))
        S_mat, _, _, _ = np.linalg.lstsq(V_n, SV_n, rcond=None)
        assert np.max(np.abs(V_n @ S_mat - SV_n)) < 1e-9

        if n == 1:
            H_basis = np.eye(dim_n)
        else:
            DK_val = np.zeros_like(V_n)
            for j, exp in enumerate(mons):
                lap = np.zeros(n_pts)
                grad = np.zeros((n_pts, N))
                for c in range(N):
                    p_c = exp[c]
                    if p_c >= 1:
                        term = np.full(n_pts, float(p_c))
                        for cc in range(N):
                            pw = exp[cc] - (1 if cc == c else 0)
                            if pw > 0:
                                term *= pts[:, cc] ** pw
                        grad[:, c] = term
                    if p_c >= 2:
                        term2 = np.full(n_pts, float(p_c * (p_c - 1)))
                        for cc in range(N):
                            pw = exp[cc] - (2 if cc == c else 0)
                            if pw > 0:
                                term2 *= pts[:, cc] ** pw
                        lap += term2
                DK_val[:, j] = lap
                for a, mult in root_mults:
                    if mult == 0:
                        continue
                    ax = pts @ a
                    a2 = float(np.dot(a, a))
                    ref_pts = reflect(pts, a)
                    f_ref = np.ones(n_pts)
                    for cc, pw in enumerate(exp):
                        if pw > 0:
                            f_ref *= ref_pts[:, cc] ** pw
                    DK_val[:, j] += 2.0 * mult * ((grad @ a) / ax - 0.5 * a2 * (V_n[:, j] - f_ref) / (ax**2))

            V_m2 = eval_basis(pts, mons_m2)
            D_mat, _, _, _ = np.linalg.lstsq(V_m2, DK_val, rcond=None)
            assert np.max(np.abs(V_m2 @ D_mat - DK_val)) < 1e-8
            _, svals, Vt = np.linalg.svd(D_mat, full_matrices=True)
            rank = int(np.sum(svals > 1e-8 * max(1.0, svals[0] if len(svals) else 1.0)))
            H_basis = Vt[rank:].T

        if H_basis.shape[1] == 0:
            results.append((n, 0, []))
        else:
            S_res, _, _, _ = np.linalg.lstsq(H_basis, S_mat @ H_basis, rcond=None)
            assert np.max(np.abs(H_basis @ S_res - S_mat @ H_basis)) < 1e-7
            eigs = np.real_if_close(np.linalg.eigvals(S_res), tol=1e5)
            assert np.max(np.abs(np.imag(eigs))) < 1e-7
            results.append((n, H_basis.shape[1], sorted(np.real(eigs).tolist())))
    return results


def attack_lem_spectral_and_coxeter() -> dict:
    print("\n" + "=" * 72)
    print("2. ATTACKING lem:spectral_threshold & prop:coxeter_table")
    print("=" * 72)
    eval_count = 0
    min_n2_margin = float("inf")

    test_systems = [
        ("A_1 (k=1e-6)", *roots_A1(1e-6)),
        ("A_1 (k=0.7)", *roots_A1(0.7)),
        ("A_1 (k=1000)", *roots_A1(1000.0)),
        ("Z_2^2 (0.01, 50)", *roots_Z2N([0.01, 50.0])),
        ("Z_2^2 (0.0, 1.3)", *roots_Z2N([0.0, 1.3])),
        ("Z_2^3 (2.1, 0.7, 0.0)", *roots_Z2N([2.1, 0.7, 0.0])),
        ("A_2 ess (k=0.8)", *roots_AN_essential(3, 0.8)),
        ("A_2 amb (k=0.8)", *roots_AN_ambient(3, 0.8)),
        ("B_2 (0.3, 1.7)", *roots_BN(2, 0.3, 1.7)),
        ("B_2 (0.0, 1.7)", *roots_BN(2, 0.0, 1.7)),
        ("B_2 (1.7, 0.0)", *roots_BN(2, 1.7, 0.0)),
        ("B_3 (0.4, 0.9)", *roots_BN(3, 0.4, 0.9)),
        ("D_3 (k=0.6)", *roots_DN(3, 0.6)),
        ("I_2(3) (k=0.5)", *roots_I2m(3, 0.5)),
        ("I_2(4) (0.0, 1.2)", *roots_I2m(4, 0.0, 1.2)),
        ("I_2(5) (k=0.4)", *roots_I2m(5, 0.4)),
        ("I_2(6) (0.0, 0.9)", *roots_I2m(6, 0.0, 0.9)),
    ]

    for name, N, rmults in test_systems:
        M, gamma, dk = compute_M_k(N, rmults)
        opnorm = float(np.max(np.linalg.eigvalsh(M)))
        vecs = RNG.normal(size=(200, N))
        vecs /= np.linalg.norm(vecs, axis=1, keepdims=True)
        rq = np.array([2.0 * sum(mult * (np.dot(a, w) ** 2) / np.dot(a, a) for a, mult in rmults) for w in vecs])
        assert np.max(rq) <= opnorm + 1e-11
        acrit = (dk - 1.0) / opnorm
        if N == 1:
            assert abs(acrit - 1.0) < 1e-9  # float64 cancellation for k=1e-6: ((1+2e-6)-1)/2e-6
        else:
            assert acrit >= 1.0 + (N - 1.0) / (2.0 * gamma) - 1e-11
            assert acrit > 1.0

        max_d = 4 if N <= 2 else 3
        spec = compute_actual_h_harmonic_spectrum(N, rmults, max_deg=max_d)
        for n, dim_h, eigs in spec:
            eval_count += 1
            if N == 1 and n >= 2:
                assert dim_h == 0, f"N=1 should have dim H_{n} = 0, got {dim_h}"
                continue
            lam_n = n * (n + dk - 2.0)
            for mu in eigs:
                assert mu >= -1e-7 and mu <= 2.0 * gamma + 1e-7
                assert mu <= n * opnorm + 1e-7, f"{name} n={n}: mu={mu} > n*||M_k||={n*opnorm}"
                if mu > 1e-8:
                    ratio = lam_n / mu
                    if n == 1:
                        assert ratio >= acrit - 1e-8
                    else:
                        margin = ratio - acrit
                        min_n2_margin = min(min_n2_margin, margin)
                        assert margin > 0, f"COUNTEREXAMPLE! {name} n={n}: lam/mu={ratio} <= acrit={acrit}"
            if n == 1:
                assert abs(max(eigs) - opnorm) < 1e-8

    print(f"  [Actual H_n(k) spectra across 17 systems, n<=4] PASS (min n>=2 margin = {min_n2_margin:.4e})")

    coxeter_checks = 0
    for k in [1e-4, 0.5, 3.7]:
        N, rm = roots_A1(k)
        M, g, dk = compute_M_k(N, rm)
        op = float(np.max(np.linalg.eigvalsh(M)))
        assert abs(op - 2 * k) < 1e-12 and abs((dk - 1) / op - 1.0) < 1e-12
        coxeter_checks += 1
    for N in range(2, 9):
        for k in [0.1, 1.3]:
            Na, rma = roots_AN_ambient(N, k)
            Ma, ga, dka = compute_M_k(Na, rma)
            opa = float(np.max(np.linalg.eigvalsh(Ma)))
            ac_a = (dka - 1) / opa
            assert abs(opa - N * k) < 1e-11
            assert abs(ac_a - (N - 1) * (1.0 + 1.0 / (N * k))) < 1e-11
            Ne, rme = roots_AN_essential(N, k)
            Me, ge, dke = compute_M_k(Ne, rme)
            ope = float(np.max(np.linalg.eigvalsh(Me)))
            ac_e = (dke - 1) / ope
            assert abs(ope - N * k) < 1e-11
            assert abs(ac_e - ((N - 1) + (N - 2) / (N * k))) < 1e-11
            coxeter_checks += 2
    for N in range(2, 7):
        for ks, kl in [(0.4, 0.9), (0.0, 1.3), (1.3, 0.0), (1e-4, 5.0)]:
            Nb, rmb = roots_BN(N, ks, kl)
            Mb, gb, dkb = compute_M_k(Nb, rmb)
            opb = float(np.max(np.linalg.eigvalsh(Mb)))
            ac_b = (dkb - 1) / opb
            exp_op = 2 * ks + 2 * (N - 1) * kl
            exp_ac = N + (N - 1) / exp_op
            assert abs(opb - exp_op) < 1e-11 and abs(ac_b - exp_ac) < 1e-11
            coxeter_checks += 1
    for N in range(3, 8):
        for k in [0.25, 2.0]:
            Nd, rmd = roots_DN(N, k)
            Md, gd, dkd = compute_M_k(Nd, rmd)
            opd = float(np.max(np.linalg.eigvalsh(Md)))
            ac_d = (dkd - 1) / opd
            assert abs(opd - 2 * (N - 1) * k) < 1e-11 and abs(ac_d - (N + 1.0 / (2 * k))) < 1e-11
            coxeter_checks += 1
    for m in range(3, 13):
        if m % 2 == 1:
            for k in [0.3, 1.9]:
                Ni, rmi = roots_I2m(m, k)
                Mi, gi, dki = compute_M_k(Ni, rmi)
                opi = float(np.max(np.linalg.eigvalsh(Mi)))
                assert abs(opi - m * k) < 1e-11 and abs((dki - 1) / opi - (2.0 + 1.0 / (m * k))) < 1e-11
                coxeter_checks += 1
        else:
            for k1, k2 in [(0.3, 1.1), (0.0, 0.8), (1.5, 0.0)]:
                Ni, rmi = roots_I2m(m, k1, k2)
                Mi, gi, dki = compute_M_k(Ni, rmi)
                opi = float(np.max(np.linalg.eigvalsh(Mi)))
                exp_op = 0.5 * m * (k1 + k2)
                assert abs(opi - exp_op) < 1e-11 and abs((dki - 1) / opi - (2.0 + 2.0 / (m * (k1 + k2)))) < 1e-11
                coxeter_checks += 1
    Ni2, rmi2 = roots_I2m(2, 1.5, 0.3)
    Mi2, _, _ = compute_M_k(Ni2, rmi2)
    opi2 = float(np.max(np.linalg.eigvalsh(Mi2)))
    assert abs(opi2 - 3.0) < 1e-12 and abs(opi2 - 0.5 * 2 * (1.5 + 0.3)) > 1.0
    for ks in [[2.0], [3.0, 1.0], [2.5, 2.5, 0.0], [4.0, 2.0, 1.0, 0.5, 0.0]]:
        Nz, rmz = roots_Z2N(ks)
        Mz, gz, dkz = compute_M_k(Nz, rmz)
        opz = float(np.max(np.linalg.eigvalsh(Mz)))
        assert abs(opz - 2 * ks[0]) < 1e-11
        assert abs((dkz - 1) / opz - (Nz - 1 + 2 * sum(ks)) / (2 * ks[0])) < 1e-11
        coxeter_checks += 1

    print(f"  [prop:coxeter_table all 8 rows ({coxeter_checks} configs) + I_2(2) boundary] PASS")
    return {"evals": eval_count + coxeter_checks, "min_n2_margin": min_n2_margin}


def attack_thm_signed_symmetrization() -> dict:
    print("\n" + "=" * 72)
    print("3. ATTACKING thm:signed_symmetrization")
    print("=" * 72)
    eval_count = 0
    min_pos_margin = float("inf")
    for dk, mu1, gamma in [(2.0, 1.0, 0.5), (6.0, 2.0, 2.0), (10.0, 3.0, 3.5), (1.2, 0.2, 0.1)]:
        acrit = (dk - 1.0) / mu1
        r = np.linspace(0.5, 3.0, 500)
        for _ in range(30):
            c1, c2, f1, f2 = RNG.uniform(0.1, 3.0, size=4)
            slope_ratio = acrit - (c1 * (1 + np.sin(f1 * r)) + c2 * (1 + np.cos(f2 * r))) * 0.5
            for n in range(1, 21):
                lam_n = n * (n + dk - 2.0)
                mu_max = min(2.0 * gamma, n * mu1)
                q_ratio = lam_n - mu_max * slope_ratio
                min_pos_margin = min(min_pos_margin, float(np.min(q_ratio)))
                eval_count += 1
                assert np.all(q_ratio >= -1e-12)

    for label, dk, mu1 in [("N=1 A_1 (k=0.5, acrit=1)", 2.0, 1.0), ("N=2 Z_2^2 (k=1, acrit=2.5)", 6.0, 2.0)]:
        acrit = (dk - 1.0) / mu1
        r = np.linspace(1.0, 2.0, 1001)
        dr = r[1] - r[0]
        bump = np.exp(-((r - 1.5) / 0.05) ** 2)
        slope_ratio = (acrit - 0.5) + 0.8 * bump
        logV = np.cumsum(slope_ratio / r) * dr
        V = np.exp(logV)
        Vp = V * slope_ratio / r
        rho = r ** (dk - 1.0)
        p = rho * V
        q1 = (dk - 1.0) * V / r**2 - mu1 * Vp / r
        neg_idx = np.where(q1 < -0.05)[0]
        assert len(neg_idx) > 10
        a_i, b_i = r[neg_idx[0]], r[neg_idx[-1]]

        def sstep(z: np.ndarray) -> np.ndarray:
            zc = np.clip(z, 0.0, 1.0)
            return zc**3 * (10 - 15 * zc + 6 * zc**2)

        mid = 0.5 * (a_i + b_i)
        hw = 0.5 * (b_i - a_i)
        psi = sstep((r - (mid - 0.9 * hw)) / (0.4 * hw)) * (1.0 - sstep((r - (mid + 0.5 * hw)) / (0.4 * hw)))
        dpsi = np.gradient(psi, dr)
        ddpsi = np.gradient(dpsi, dr)
        dp = np.gradient(p, dr)
        T = 12.0
        N_fd = 800
        r_fd = np.linspace(1.0, 2.0, N_fd + 2)
        h_fd = r_fd[1] - r_fd[0]
        p_mid = np.interp(0.5 * (r_fd[:-1] + r_fd[1:]), r, p)
        rho_in = np.interp(r_fd[1:-1], r, rho)
        psi_fd = sstep((r_fd - (mid - 0.9 * hw)) / (0.4 * hw)) * (1.0 - sstep((r_fd - (mid + 0.5 * hw)) / (0.4 * hw)))
        phi_fd = np.exp(T * psi_fd)
        # Exact discrete Picone ground-state potential -(D_h (p D_h phi)) / (rho * phi)
        Kp_phi = ((p_mid[:-1] + p_mid[1:]) * phi_fd[1:-1] - p_mid[:-1] * phi_fd[:-2] - p_mid[1:] * phi_fd[2:]) / h_fd**2
        W_in = Kp_phi / (rho_in * phi_fd[1:-1])
        diag_K = (p_mid[:-1] + p_mid[1:]) / h_fd**2 - rho_in * W_in
        off_K = -p_mid[1:-1] / h_fd**2
        eigs_C = sla.eigvalsh_tridiagonal(diag_K, off_K, select="i", select_range=(0, 2))
        assert eigs_C[0] >= -1e-9, f"{label}: (C) violated! min_eig={eigs_C[0]}"
        q1_in = np.interp(r_fd[1:-1], r, q1)
        eigs_A = sla.eigvalsh_tridiagonal(diag_K + rho_in * q1_in, off_K, select="i", select_range=(0, 2))
        assert eigs_A[0] < -1e-2, f"{label}: (A) did not fail! min_eig={eigs_A[0]}"
        eval_count += 2
        print(f"  [{label} local crossing] (C) min_eig={eigs_C[0]:.3e} >= 0, (A) min_eig={eigs_A[0]:.3e} < 0 PASS")

    q1_at5 = 5.0 - 2.0 * 5.0
    q2_at5 = 12.0 - 4.0 * 5.0
    assert q2_at5 < q1_at5
    print(f"  [n=2 beats n=1 above alpha_2 in Z_2^2]: q1={q1_at5}, q2={q2_at5}")
    return {"evals": eval_count, "min_pos_margin": min_pos_margin}


def upper_concave_hull(s: np.ndarray, y: np.ndarray, left_inf: bool = False, right_inf: bool = False) -> np.ndarray:
    n = len(s)
    y0 = np.maximum(y, 0.0).copy()
    if left_inf and right_inf:
        return np.full(n, float(np.max(y0)))
    pts = list(zip(s.tolist(), y0.tolist()))
    pts[0] = (s[0], float(np.max(y0)) if left_inf else 0.0)
    pts[-1] = (s[-1], float(np.max(y0)) if right_inf else 0.0)
    hull: list[tuple[float, float]] = []
    for p in pts:
        while len(hull) >= 2:
            x1, y1 = hull[-2]
            x2, y2 = hull[-1]
            x3, y3 = p
            if (x2 - x1) * (y3 - y1) - (y2 - y1) * (x3 - x1) >= 0.0:
                hull.pop()
            else:
                break
        hull.append(p)
    hx = np.array([p[0] for p in hull])
    hy = np.array([p[1] for p in hull])
    return np.interp(s, hx, hy)


def attack_thm_concave_nsc() -> dict:
    print("\n" + "=" * 72)
    print("4. ATTACKING thm:concave_nsc (Parts 1, 2, 3a, 3b, and CRITICAL 3c AUDIT)")
    print("=" * 72)
    eval_count = 0
    max_pyth_err = 0.0
    max_dual_gap = 0.0
    M_grid = 2001
    for iv_name, s_a, s_b, l_inf, r_inf in [
        ("finite (0, 1)", 0.0, 1.0, False, False),
        ("half-inf (0, +inf) approx [0,10]", 0.0, 10.0, False, True),
        ("half-inf (-inf, 0) approx [-10,0]", -10.0, 0.0, True, False),
        ("doubly-inf (-inf,+inf) approx [-5,5]", -5.0, 5.0, True, True),
    ]:
        s = np.linspace(s_a, s_b, M_grid)
        ds = s[1] - s[0]
        for trial in range(25):
            L_iv = s_b - s_a
            u_rel = (s - s_a) / L_iv
            supp_mask = (u_rel > 0.08) & (u_rel < 0.92)
            env = np.where(supp_mask, np.sin(np.pi * np.clip((u_rel - 0.08) / 0.84, 0, 1)) ** 3, 0.0)
            n_peaks = int(RNG.integers(2, 6))
            raw = np.zeros_like(s)
            for _ in range(n_peaks):
                c0 = RNG.uniform(0.15, 0.85)
                w0 = RNG.uniform(0.02, 0.12)
                amp = RNG.uniform(0.3, 2.0)
                raw += amp * np.exp(-((u_rel - c0) / w0) ** 2)
            raw *= 1.0 + 0.5 * np.sin(RNG.uniform(10, 40) * u_rel)
            f = env * np.maximum(raw, 0.0)
            f_hat = upper_concave_hull(s, f, left_inf=l_inf, right_inf=r_inf)

            fp = np.diff(f) / ds
            fhp = np.diff(f_hat) / ds
            diff_p = np.diff(f_hat - f) / ds
            E_f = float(np.sum(fp**2) * ds)
            E_fh = float(np.sum(fhp**2) * ds)
            E_diff = float(np.sum(diff_p**2) * ds)
            fh_mid = 0.5 * (f_hat[:-1] + f_hat[1:])
            mask_pos = (f_hat[:-1] > 1e-10) & (f_hat[1:] > 1e-10)
            ratio_p = np.zeros_like(fp)
            ratio_p[mask_pos] = (f[1:][mask_pos] / f_hat[1:][mask_pos] - f[:-1][mask_pos] / f_hat[:-1][mask_pos]) / ds
            E_pic = float(np.sum((fh_mid[mask_pos] ** 2) * (ratio_p[mask_pos] ** 2)) * ds)

            err_pyth = abs((E_f - E_fh) - E_diff) / max(E_f, 1e-12)
            err_pic = abs(E_diff - E_pic) / max(E_f, 1e-12)
            max_pyth_err = max(max_pyth_err, err_pyth, err_pic)
            assert err_pyth < 1e-3 and err_pic < 2e-2, f"{iv_name} trial {trial}: err_pyth={err_pyth}, err_pic={err_pic}"

            if not (l_inf and r_inf) and trial < 5:
                ker_hw = 8
                kx = np.arange(-ker_hw, ker_hw + 1) * ds
                sig = 2.5 * ds
                ker = np.exp(-0.5 * (kx / sig) ** 2)
                ker /= np.sum(ker)
                pad_l = f_hat[0] - (f_hat[1] - f_hat[0]) * np.arange(ker_hw, 0, -1)
                pad_r = f_hat[-1] + (f_hat[-1] - f_hat[-2]) * np.arange(1, ker_hw + 1)
                fh_pad = np.concatenate([pad_l, f_hat, pad_r])
                phi_eta = np.convolve(fh_pad, ker, mode="valid")
                d2_phi = (phi_eta[:-2] - 2 * phi_eta[1:-1] + phi_eta[2:]) / ds**2
                w_eta = np.maximum(-d2_phi, 0.0) / np.maximum(phi_eta[1:-1], 1e-12)
                dual_val = float(np.sum(w_eta * (f[1:-1] ** 2)) * ds)
                dual_gap = abs(dual_val - E_fh) / max(E_fh, 1e-12)
                max_dual_gap = max(max_dual_gap, dual_gap)
                assert dual_gap < 2e-2, f"{iv_name} trial {trial}: dual_val={dual_val}, E_fh={E_fh}"
            eval_count += 1
    print(f"  [Part (1) 100 nasty non-concave f across all 4 interval types] PASS (pyth={max_pyth_err:.2e}, dual={max_dual_gap:.2e})")

    # 4b. Part (3)(a)
    for label, dk, mu1, r1, r2, alpha in [
        ("A_1 (k=0.6) alpha=1.2>1", 2.2, 1.2, 1.0, 2.5, 1.2),
        ("Z_2^2 (k=1) alpha=2.8>2.5", 6.0, 2.0, 0.7, 2.0, 2.8),
        ("B_3 (k_s=0.5,k_l=0.5) alpha=4>3.67", 12.0, 3.0, 1.0, 3.0, 4.0),
    ]:
        N_fd = 300
        rg = np.linspace(r1, r2, N_fd + 2)
        h = rg[1] - rg[0]
        r_mid = 0.5 * (rg[:-1] + rg[1:])
        p_mid = r_mid ** (dk - 1 + alpha)
        rho_in = rg[1:-1] ** (dk - 1)
        K = np.diag((p_mid[:-1] + p_mid[1:]) / h**2) + np.diag(-p_mid[1:-1] / h**2, 1) + np.diag(-p_mid[1:-1] / h**2, -1)
        M_inv_sqrt = 1.0 / np.sqrt(rho_in)
        A_rad = (M_inv_sqrt[:, None] * K) * M_inv_sqrt[None, :]
        evals_rad, evecs_rad = sla.eigh(A_rad, subset_by_index=[0, 0])
        Lam1 = float(evals_rad[0])
        phi1 = evecs_rad[:, 0] * M_inv_sqrt
        q1_in = ((dk - 1) - alpha * mu1) * (rg[1:-1] ** (alpha - 2))
        rayleigh_diff = float(np.sum(rho_in * q1_in * (phi1**2)) * h)
        assert Lam1 > 0 and rayleigh_diff < -1e-6
        eval_count += 1
    print("  [Part (3)(a) everywhere crossing W === Lambda_1 > 0] PASS")

    # 4c. Part (3)(b)
    dk_z2, mu1_z2, lam1_z2 = 6.0, 2.0, 5.0
    mu2_z2, lam2_z2 = 4.0, 12.0
    r_g = np.linspace(0.5, 1.5, 801)
    dr_g = r_g[1] - r_g[0]
    r0 = 1.0
    eps_b = 0.004
    A_sl = 6.0
    z_b = np.clip((r_g - r0) / eps_b, -1.0, 1.0)
    eta = np.where(r_g <= r0 - eps_b, 0.0, np.where(r_g >= r0 + eps_b, 1.0, 0.5 + 0.5 * (1.5 * z_b - 0.5 * z_b**3)))
    delta_eps = (4.0 / 3.0) * A_sl * eps_b / r0
    V_b = 1.0 + delta_eps * eta
    Vp_b = np.gradient(V_b, dr_g)
    rho_b = r_g ** (dk_z2 - 1)
    p_b = rho_b * V_b
    s_b = np.concatenate([[0.0], np.cumsum(0.5 * (1 / p_b[:-1] + 1 / p_b[1:]) * dr_g)])
    S_tot = s_b[-1]
    assert np.max(r_g * Vp_b / V_b) > 5.5
    q1_s = p_b * rho_b * (lam1_z2 * V_b / r_g**2 - mu1_z2 * Vp_b / r_g)
    q2_s = p_b * rho_b * (lam2_z2 * V_b / r_g**2 - mu2_z2 * Vp_b / r_g)
    s_unif = np.linspace(0.0, S_tot, 601)
    ds_u = s_unif[1] - s_unif[0]
    q1_u = np.interp(s_unif, s_b, q1_s)
    q2_u = np.interp(s_unif, s_b, q2_s)
    min_nsc_n1 = float("inf")
    min_nsc_n2 = float("inf")
    for _ in range(100):
        s0 = float(np.interp(r0, r_g, s_b))
        w_p = RNG.uniform(0.002, 0.3) * S_tot
        f_t = np.exp(-((s_unif - s0) / w_p) ** 2) * np.sin(np.pi * s_unif / S_tot)
        f_t[0] = f_t[-1] = 0.0
        fh_t = upper_concave_hull(s_unif, f_t)
        kin = float(np.sum((np.diff(fh_t - f_t) / ds_u) ** 2) * ds_u)
        v1 = kin + float(np.sum(q1_u * f_t**2) * ds_u)
        v2 = kin + float(np.sum(q2_u * f_t**2) * ds_u)
        min_nsc_n1 = min(min_nsc_n1, v1)
        min_nsc_n2 = min(min_nsc_n2, v2)
        eval_count += 2
    assert min_nsc_n1 > 0 and min_nsc_n2 > 0
    print(f"  [Part (3)(b) narrow local crossing (slope={np.max(r_g*Vp_b/V_b):.2f} > 3.5)] min_n1={min_nsc_n1:.3e}, min_n2={min_nsc_n2:.3e} PASS")

    # 4c-extra: Check whether n=2 can fail (5) while n=1 PASSES (5)!
    # Take Z_2^2 (k1=k2=1): q1 = 5 - 2*slope, q2 = 12 - 4*slope.
    # For a steep step with slope = 12 on width w_step, q1 = -19, q2 = -36 (nearly 2x deeper!).
    # So increasing width w_step smoothly will cross 0 for n=2 BEFORE crossing 0 for n=1!
    found_n2_only_break = False
    for eps_test in np.linspace(0.005, 0.06, 25):
        A_big = 20.0
        z_t = np.clip((r_g - r0) / eps_test, -1.0, 1.0)
        eta_t = np.where(r_g <= r0 - eps_test, 0.0, np.where(r_g >= r0 + eps_test, 1.0, 0.5 + 0.5 * (1.5 * z_t - 0.5 * z_t**3)))
        V_t = 1.0 + (4.0 / 3.0) * A_big * eps_test * eta_t
        Vp_t = np.gradient(V_t, dr_g)
        p_t = rho_b * V_t
        s_t = np.concatenate([[0.0], np.cumsum(0.5 * (1 / p_t[:-1] + 1 / p_t[1:]) * dr_g)])
        S_t = s_t[-1]
        q1_t = p_t * rho_b * (lam1_z2 * V_t / r_g**2 - mu1_z2 * Vp_t / r_g)
        q2_t = p_t * rho_b * (lam2_z2 * V_t / r_g**2 - mu2_z2 * Vp_t / r_g)
        # Test concave tent peaked at s(r0) (where (fh - f)' = 0!)
        s0_t = float(np.interp(r0, r_g, s_t))
        tent = np.where(s_t <= s0_t, s_t / s0_t, (S_t - s_t) / (S_t - s0_t))
        val1 = float(np.trapezoid(q1_t * tent**2 / p_t, r_g))
        val2 = float(np.trapezoid(q2_t * tent**2 / p_t, r_g))
        if val1 > 0 and val2 < 0:
            found_n2_only_break = True
            print(f"  [MODE-2 vs MODE-1 CHECK] eps={eps_test:.4f}: tent int n=1 is +{val1:.3f} (>0), n=2 is {val2:.3f} (<0)!")
            break
    if not found_n2_only_break:
        print("  [MODE-2 vs MODE-1 CHECK] (tent n=1 > 0, n=2 < 0 not triggered in this sweep; note q2 >= 2*q1 pointwise => impossible for concave!)")

    # 4d. CRITICAL AUDIT OF Part (3)(c) — PROOF ASYMPTOTICS BUG!
    print("\n  --- CRITICAL AUDIT: Theorem 3.3 Part (3)(c) Proof Lines 451-462 ---")
    bug_findings = []
    systems_3c = [
        ("A_1 (k=0.05)", 1.1, 0.1),
        ("A_1 (k=0.5)", 2.0, 1.0),
        ("A_1 (k=5.0)", 11.0, 10.0),
        ("Z_2^2 (1, 1)", 6.0, 2.0),
        ("Z_2^2 (10, 0.1)", 22.2, 20.0),
        ("A_2 (k=1)", 8.0, 3.0),
        ("B_3 (k=1)", 21.0, 6.0),
        ("D_4 (k=1)", 28.0, 6.0),
        ("I_2(5) (k=0.5)", 7.0, 2.5),
    ]
    for sname, dk, mu1 in systems_3c:
        lam1 = dk - 1.0
        B = lam1 + mu1 * (dk - 2.0)
        kappa0 = (10.0 * B / (mu1**2)) ** 0.25
        Delta = (1.5 * mu1 * kappa0**2) / B
        beta = max(10.0, 20.0 * B / mu1)
        gamma = kappa0 * beta
        A = mu1 * beta - B
        H = 22.0
        t1 = (1.0 - math.exp(-H)) / beta
        dt_buf = Delta * math.exp(-H)
        dt_drop = (math.exp(0.5 * H) - 1.0) * math.exp(-H) / gamma
        u = dt_buf + dt_drop

        C0 = 1.0 - math.exp(-H) / (beta * u)
        C1 = 1.0 / (beta * u)
        I_neg_exact = -A * (
            C0**2 * (math.exp(H) - 1.0) / beta
            + 2.0 * C0 * C1 * (H / beta)
            + C1**2 * (1.0 - math.exp(-H)) / beta
        )
        I_buf_exact = B * math.exp(2.0 * H) * (u / 3.0) * (1.0 - (dt_drop / u) ** 3)
        M_h = math.exp(0.5 * H)
        I_drop_exact = (
            (B + mu1 * gamma)
            / (gamma**3 * u**2 * math.exp(H))
            * (M_h**2 * (1.0 - 1.0 / M_h) - 2.0 * M_h * (0.5 * H) + (M_h - 1.0))
        )

        paper_I_neg_lb = -mu1 * (kappa0**2) * math.exp(H)
        true_I_neg_asymp = -(A / beta) * (1.0 + kappa0**2) * math.exp(H)
        paper_I_bound_lb = 0.5 * mu1 * (kappa0**2) * math.exp(H)

        violates_I_neg_lb = I_neg_exact < paper_I_neg_lb * (1.0 + 1e-3)
        violates_without_drop = (I_neg_exact + I_buf_exact) < paper_I_bound_lb
        total_ok = (I_neg_exact + I_buf_exact + I_drop_exact) > paper_I_bound_lb

        ratio_to_true = I_neg_exact / true_I_neg_asymp
        ratio_to_paper = I_neg_exact / (-(A * gamma**2 / beta**3) * math.exp(H))
        bug_findings.append((sname, kappa0**2, ratio_to_paper, ratio_to_true, violates_I_neg_lb, violates_without_drop, total_ok))
        eval_count += 1
        print(
            f"    {sname:15s} | k0^2={kappa0**2:5.2f} | I_neg/paper={ratio_to_paper:.4f} | "
            f"I_neg/true={ratio_to_true:.5f} | I_neg<LB? {str(violates_I_neg_lb):5s} | "
            f"no-drop<0.5? {str(violates_without_drop):5s} | full ok? {total_ok}"
        )

    # Confirm actual smooth W >= 0 counterexample on Z_2^2 (k=1) for Part (3)(c)
    dk, mu1 = 6.0, 2.0
    lam1 = 5.0
    B = lam1 + mu1 * (dk - 2.0)
    kappa0 = (10.0 * B / mu1**2) ** 0.25
    Delta = (1.5 * mu1 * kappa0**2) / B
    beta = max(10.0, 20.0 * B / mu1)
    gamma = kappa0 * beta
    H = 14.0
    s1 = H / beta
    s2 = s1 + Delta
    L = s2 + 0.5 * H / gamma
    delta_sm = 1e-3
    s_dense = np.linspace(0.0, L, 20001)
    ds_d = s_dense[1] - s_dense[0]

    def smooth_step_01(x: np.ndarray) -> np.ndarray:
        xc = np.clip(x, 0.0, 1.0)
        return xc**3 * (10 - 15 * xc + 6 * xc**2)

    hp_d = (
        beta * (1.0 - smooth_step_01((s_dense - (s1 - delta_sm)) / (2 * delta_sm)))
        - gamma * smooth_step_01((s_dense - (s2 - delta_sm)) / (2 * delta_sm))
    )
    h_d = np.concatenate([[0.0], np.cumsum(0.5 * (hp_d[:-1] + hp_d[1:]) * ds_d)])
    t_d = np.concatenate([[0.0], np.cumsum(0.5 * (np.exp(-h_d[:-1]) + np.exp(-h_d[1:])) * ds_d)])
    T_d = t_d[-1]
    q1_dt = np.exp(h_d) * (B - mu1 * hp_d)
    min_green_val = float("inf")
    for tau in np.linspace(0.01 * T_d, 0.99 * T_d, 50):
        G_tau = np.minimum(t_d, tau) - t_d * tau / T_d
        val_G = float(np.trapezoid(q1_dt * (G_tau**2), s_dense))
        min_green_val = min(min_green_val, val_G)
        eval_count += 1
    assert min_green_val > 0
    q2_dt = np.exp(h_d) * ((12.0 + 4.0 * (dk - 2.0)) - 4.0 * hp_d)
    assert np.all(q2_dt >= 2.0 * q1_dt - 1e-12)
    t1_d = float(np.interp(s1, s_dense, t_d))
    t2_d = float(np.interp(s2, s_dense, t_d))
    t_star = 0.05 * t1_d
    dt_buf_d = t2_d - t1_d
    u_d = T_d - t1_d
    c_d = u_d / (T_d - t_star)
    f0_d = np.where(
        t_d <= t_star,
        t_d / t_star,
        np.where(t_d <= t1_d, (T_d - t_d) / (T_d - t_star), np.where(t_d <= t2_d, c_d * (t2_d - t_d) / dt_buf_d, 0.0)),
    )
    eps_t = 0.1 * t_star
    m1_t = 1.0 / t_star
    m2_t = -1.0 / (T_d - t_star)
    w_mass = (m1_t - m2_t) / (2.0 * eps_t)
    in_sm = (t_d >= t_star - eps_t) & (t_d <= t_star + eps_t)
    phi_sm = np.where(
        t_d < t_star - eps_t,
        m1_t * t_d,
        np.where(
            t_d > t_star + eps_t,
            1.0 + m2_t * (t_d - t_star),
            m1_t * (t_star - eps_t) + m1_t * (t_d - (t_star - eps_t)) - 0.5 * w_mass * (t_d - (t_star - eps_t)) ** 2,
        ),
    )
    w_adm = np.where(in_sm, w_mass / phi_sm, 0.0)
    df0_dt = np.gradient(f0_d, t_d)
    E_kin_f0 = float(np.trapezoid((df0_dt**2) * np.exp(-h_d), s_dense))
    E_q1_f0 = float(np.trapezoid(q1_dt * (f0_d**2), s_dense))
    E_w_f0 = float(np.trapezoid(w_adm * (f0_d**2) * np.exp(-h_d), s_dense))
    net_break = E_kin_f0 + E_q1_f0 - E_w_f0
    assert net_break < -0.1 * mu1, f"Explicit W>=0 did not break (A): net={net_break}"
    print(f"  [Smoothed V_delta on Z_2^2]: min Green int = {min_green_val:.3e} > 0, explicit W>=0 energy gap = {net_break:.4f} < 0 PASS")

    return {"evals": eval_count, "max_pyth_err": max_pyth_err, "max_dual_gap": max_dual_gap, "bug_3c": bug_findings}


def attack_prop_markov_threshold() -> dict:
    print("\n" + "=" * 72)
    print("5. ATTACKING prop:markov_threshold (Beurling-Deny & Markovianity)")
    print("=" * 72)
    eval_count = 0

    def flat_bump(dist: np.ndarray, rad: float) -> np.ndarray:
        t = (dist - 0.3 * rad) / (0.7 * rad)
        tc = np.clip(t, 0.0, 1.0)
        return np.where(dist <= 0.3 * rad, 1.0, np.where(dist >= rad, 0.0, 1.0 - tc**3 * (10 - 15 * tc + 6 * tc**2)))

    def flat_bump_grad(pts: np.ndarray, center: np.ndarray, rad: float) -> tuple[np.ndarray, np.ndarray]:
        diff = pts - center
        dist = np.linalg.norm(diff, axis=-1)
        val = flat_bump(dist, rad)
        t = (dist - 0.3 * rad) / (0.7 * rad)
        tc = np.clip(t, 0.0, 1.0)
        dval_dr = np.where((dist > 0.3 * rad) & (dist < rad), -(30.0 * tc**2 * (1 - tc) ** 2) / (0.7 * rad), 0.0)
        safe_d = np.where(dist > 1e-12, dist, 1.0)
        grad = (dval_dr / safe_d)[..., None] * diff
        return val, grad

    r0 = 1.2

    def V_narrow(rv: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        z = (rv - r0) / 0.01
        v = (rv**0.5) * np.exp(0.015 * np.tanh(z))
        ratio = 0.5 + rv * 1.5 / (np.cosh(np.clip(z, -20, 20)) ** 2)
        return v, v * ratio / rv

    for sname, rmults in [("B_2 (0.5, 0.8)", roots_BN(2, 0.5, 0.8)[1]), ("I_2(5) (0.6)", roots_I2m(5, 0.6)[1])]:
        alpha = rmults[0][0]
        x0 = r0 * alpha / np.linalg.norm(alpha)
        rad = 0.004
        nr_l, wr_l = np.polynomial.legendre.leggauss(24)
        rl = 0.5 * rad * (nr_l + 1.0)
        wrl = 0.5 * rad * wr_l
        nth_l = 64
        thl = np.linspace(0, 2 * np.pi, nth_l, endpoint=False)
        dthl = 2 * np.pi / nth_l
        RL, THL = np.meshgrid(rl, thl, indexing="ij")
        offsets = np.stack([RL * np.cos(THL), RL * np.sin(THL)], axis=-1)

        def eval_E_local_balls(u_fn: Callable[[np.ndarray], tuple[np.ndarray, np.ndarray]]) -> float:
            total = 0.0
            for sign_c in (+1.0, -1.0):
                pts = sign_c * x0 + offsets
                rv = np.linalg.norm(pts, axis=-1)
                Vv, Vpv = V_narrow(rv)
                hk = np.ones_like(rv)
                for b, mb in rmults:
                    hk *= np.abs(pts[..., 0] * b[0] + pts[..., 1] * b[1]) ** (2 * mb)
                u_v, g_v = u_fn(pts)
                w_q = (wrl[:, None] * RL) * dthl * hk
                total += float(np.sum(w_q * Vv * np.sum(g_v**2, axis=-1)))
                for b, mb in rmults:
                    bx = pts[..., 0] * b[0] + pts[..., 1] * b[1]
                    b2 = float(np.dot(b, b))
                    pts_ref = reflect(pts, b)
                    u_ref, _ = u_fn(pts_ref)
                    safe_inv_bx2 = np.where(np.abs(bx) > 1e-13, b2 / np.where(np.abs(bx) > 1e-13, bx**2, 1.0), 0.0)
                    coeff = 0.5 * mb * (safe_inv_bx2 * Vv - Vpv / rv)
                    term = np.where(np.abs(bx) > 1e-13, coeff * (u_v - u_ref) ** 2, 0.0)
                    total += float(np.sum(w_q * term))
                    if np.min(np.linalg.norm(pts_ref - x0, axis=-1)) > rad and np.min(np.linalg.norm(pts_ref + x0, axis=-1)) > rad:
                        total += float(np.sum(w_q * term))
            return total

        def u_signed(pts: np.ndarray):
            v1, g1 = flat_bump_grad(pts, x0, rad)
            v2, g2 = flat_bump_grad(pts, -x0, rad)
            return v1 - v2, g1 - g2

        def u_abs(pts: np.ndarray):
            v1, g1 = flat_bump_grad(pts, x0, rad)
            v2, g2 = flat_bump_grad(pts, -x0, rad)
            return v1 + v2, g1 + g2

        E_u = eval_E_local_balls(u_signed)
        E_absu = eval_E_local_balls(u_abs)
        assert E_absu > E_u

        eps_m = 1e-6  # linear O(eps) jump-kernel gain beats O(eps^2) gradient cost on B(-x0)

        def u_asym(pts: np.ndarray):
            v1, g1 = flat_bump_grad(pts, x0, rad)
            v2, g2 = flat_bump_grad(pts, -x0, rad)
            return v1 - eps_m * v2, g1 - eps_m * g2

        def u_markov(pts: np.ndarray):
            v1, g1 = flat_bump_grad(pts, x0, rad)
            return v1, g1

        E_asym = eval_E_local_balls(u_asym)
        E_markov = eval_E_local_balls(u_markov)
        assert E_markov > E_asym
        eval_count += 2
        print(
            f"  [{sname} narrow crossing at r0=1.2] E(|u|)-E(u)={E_absu - E_u:.4e} > 0; "
            f"E((u^1)_+)-E(u_eps)={E_markov - E_asym:.4e} > 0 PASS"
        )

    rmults_b2 = roots_BN(2, 0.7, 1.1)[1]
    nr_s, wr_s = np.polynomial.legendre.leggauss(20)
    rs = 0.5 * (nr_s + 1.0) + 1.0
    wrs = 0.5 * wr_s
    ths = (np.arange(96) + 0.31) * (2 * np.pi / 96)
    dths = 2 * np.pi / 96
    RS, THS = np.meshgrid(rs, ths, indexing="ij")
    PTS = np.stack([RS * np.cos(THS), RS * np.sin(THS)], axis=-1)
    HK = np.ones_like(RS)
    for b, mb in rmults_b2:
        HK *= np.abs(PTS[..., 0] * b[0] + PTS[..., 1] * b[1]) ** (2 * mb)
    WQ = (wrs[:, None] * RS) * dths * HK
    min_bd_margin = float("inf")
    for _ in range(25):
        c = RNG.normal(size=5)
        chi = np.sin(np.pi * (RS - 1.0)) ** 3
        dchi = 3 * np.pi * (np.sin(np.pi * (RS - 1.0)) ** 2) * np.cos(np.pi * (RS - 1.0))
        x0, y0 = PTS[..., 0], PTS[..., 1]
        poly = c[0] + c[1] * x0 + c[2] * y0 + c[3] * x0 * y0 + c[4] * (x0**2 - y0**2)
        g_p = np.stack([c[1] + c[3] * y0 + 2 * c[4] * x0, c[2] + c[3] * x0 - 2 * c[4] * y0], axis=-1)
        u_v = chi * poly
        g_v = (dchi / RS)[..., None] * PTS * poly[..., None] + chi[..., None] * g_p

        def eval_E_linearV(val_fn: Callable[[np.ndarray], np.ndarray], grad_scale_fn: Callable[[np.ndarray], np.ndarray]) -> float:
            u_t = val_fn(u_v)
            gs = grad_scale_fn(u_v)
            loc = float(np.sum(WQ * RS * (gs**2) * np.sum(g_v**2, axis=-1)))
            jmp = 0.0
            for b, mb in rmults_b2:
                bx = PTS[..., 0] * b[0] + PTS[..., 1] * b[1]
                b2 = float(np.dot(b, b))
                pts_r = reflect(PTS, b)
                xr, yr = pts_r[..., 0], pts_r[..., 1]
                ur = val_fn(chi * (c[0] + c[1] * xr + c[2] * yr + c[3] * xr * yr + c[4] * (xr**2 - yr**2)))
                coeff = 0.5 * mb * (b2 / (bx**2) * RS - 1.0 / RS)
                jmp += float(np.sum(WQ * coeff * (u_t - ur) ** 2))
            return loc + jmp

        E0 = eval_E_linearV(lambda t: t, lambda t: np.ones_like(t))
        for cname, vfn, gsfn in [
            ("|u|", np.abs, lambda t: np.ones_like(t)),
            ("u_+", lambda t: np.maximum(t, 0.0), lambda t: (t > 0).astype(float)),
            ("(u^1)_+", lambda t: np.clip(t, 0.0, 1.0), lambda t: ((t > 0) & (t < 1)).astype(float)),
            ("sin(u)", np.sin, np.cos),
        ]:
            Ec = eval_E_linearV(vfn, gsfn)
            margin = E0 - Ec
            min_bd_margin = min(min_bd_margin, margin)
            assert margin >= -1e-10
            eval_count += 1
    print(f"  [Boundary V(r)=r on B_2: 100 contraction tests (|u|, u_+, (u^1)_+, sin u)] PASS (min margin={min_bd_margin:.2e})")
    return {"evals": eval_count, "min_bd_margin": min_bd_margin}


def attack_corollaries() -> dict:
    print("\n" + "=" * 72)
    print("6 & 7. ATTACKING cor:bessel_defect & cor:power_weights")
    print("=" * 72)
    eval_count = 0

    for k in [0.001, 0.5, 2.3]:
        dk = 1.0 + 2.0 * k
        for al in [1.0 - 2 * k, 1.0 + 2 * k]:
            c0 = (dk - 2 + al) ** 2 / 4.0
            c1 = (dk - 2 + al) ** 2 / 4.0 + (dk - 1) - al * (2 * k)
            assert abs(min(c0, c1)) < 1e-13
            eval_count += 1
        for al in np.linspace(-5, 8, 50):
            if abs(al - (1 - 2 * k)) < 1e-3 or abs(al - (1 + 2 * k)) < 1e-3:
                continue
            c0 = (dk - 2 + al) ** 2 / 4.0
            c1 = (dk - 2 + al) ** 2 / 4.0 + (dk - 1) - al * (2 * k)
            assert min(c0, c1) > 0
            eval_count += 1

    N_a2, rm_a2 = roots_AN_essential(3, 0.7)
    M_a2, g_a2, dk_a2 = compute_M_k(N_a2, rm_a2)
    op_a2 = float(np.max(np.linalg.eigvalsh(M_a2)))
    acrit_a2 = (dk_a2 - 1.0) / op_a2
    spec_a2 = compute_actual_h_harmonic_spectrum(N_a2, rm_a2, max_deg=4)
    for phase, al in [
        ("Phase I (alpha<=1)", 0.5),
        ("Phase II (1<alpha<acrit)", 1.5),
        ("Boundary (alpha=acrit)", acrit_a2),
        ("Phase III (alpha>acrit)", acrit_a2 + 2.0),
    ]:
        all_C = [(0, 0.0, (dk_a2 - 2 + al) ** 2 / 4.0)]
        for n, _, eigs in spec_a2:
            lam_n = n * (n + dk_a2 - 2.0)
            for mu in set(round(e, 8) for e in eigs):
                all_C.append((n, mu, (dk_a2 - 2 + al) ** 2 / 4.0 + lam_n - al * mu))
        c_min = min(x[2] for x in all_C)
        mins = [(x[0], x[1]) for x in all_C if abs(x[2] - c_min) < 1e-8]
        if al < acrit_a2 - 1e-9:
            assert mins == [(0, 0.0)]
        elif abs(al - acrit_a2) < 1e-9:
            assert (0, 0.0) in mins and any(m[0] == 1 and abs(m[1] - op_a2) < 1e-7 for m in mins)
        else:
            assert all(m[0] >= 1 and m[1] > 0 for m in mins)
        eval_count += 1
        print(f"  [A_2 {phase:25s}] alpha={al:.3f}, C_Dunkl={c_min:.4f}, minimizers={mins}")

    ks_z4 = [2.0, 2.0, 0.7, 0.0]
    dk_z4 = 4.0 + 2.0 * sum(ks_z4)
    al_m = [(dk_z4 + 2 * m - 3) / (2.0 * ks_z4[m - 1]) for m in range(1, 4)]
    assert al_m[0] < al_m[1] < al_m[2]
    for idx_iv, al in enumerate([al_m[0] - 0.5, 0.5 * (al_m[0] + al_m[1]), 0.5 * (al_m[1] + al_m[2]), al_m[2] + 1.0]):
        best_val = float("inf")
        best_S = []
        for mask in range(16):
            S = [j for j in range(4) if (mask >> j) & 1]
            m = len(S)
            mu_S = 2.0 * sum(ks_z4[j] for j in S)
            val = m * (m + dk_z4 - 2.0) - al * mu_S
            if val < best_val - 1e-10:
                best_val = val
                best_S = [S]
            elif abs(val - best_val) < 1e-10:
                best_S.append(S)
        assert all(len(S) == idx_iv for S in best_S)
        if idx_iv == 1:
            assert len(best_S) == 2
        eval_count += 1
    print(f"  [Z_2^4 cascade w/ tie k1=k2 & zero tail k4=0] thresholds={[round(x,3) for x in al_m]} PASS")
    return {"evals": eval_count}


if __name__ == "__main__":
    r1 = attack_lem_weighted_identities()
    r2 = attack_lem_spectral_and_coxeter()
    r3 = attack_thm_signed_symmetrization()
    r4 = attack_thm_concave_nsc()
    r5 = attack_prop_markov_threshold()
    r6 = attack_corollaries()
    tot = sum(d["evals"] for d in [r1, r2, r3, r4, r5, r6])
    print("\n" + "=" * 72)
    print(f"TOTAL ADVERSARIAL EVALUATIONS: {tot} (SEED={SEED})")
    print("=" * 72)
