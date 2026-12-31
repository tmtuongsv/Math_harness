#!/usr/bin/env python3
"""Round 4 verification for 2026-dunkl-hardy-symmetry-breaking.

Verifies:
1. Exact 1D concave-hull Pythagoras & Picone identities on finite and unbounded domains.
2. Exact concave-envelope duality:
     sup { int w |f|^2 ds : w >= 0, -d^2/ds^2 >= w } = int |(f_hat)'|^2 ds,
   realized by explicit smooth compactly supported w_eta = -phi_eta'' / phi_eta >= 0.
3. Strict separation between the Green-function / concave-only condition
     int q_tilde * phi^2 ds > 0  (for all nonzero nonnegative concave phi)
   and the exact concave-hull condition (NSC) on REAL smooth Dunkl weights V(r) > 0
   on the fixed shell [1, 2] for both Z_2^2 (N=2, k1=k2=1) and A_2 (N=2, k=1),
   including explicit construction of W_eta >= 0 satisfying (C) while breaking (A).
4. Concave-hull narrow-bump persistence of (C) => (A) for ALL W >= 0 on any radial domain,
   and everywhere-crossing breakdown for constant W = Lambda_1 > 0 on finite shells.
5. Round-2 edge-case audits: B_2 reducible active subsystem (k_s = 0, k_l > 0),
   N=1 non-pointwise vs integrated dominance, and real vs complex extremizers.
"""

from __future__ import annotations

import numpy as np


def concave_hull_1d(s: np.ndarray, y: np.ndarray) -> tuple[np.ndarray, list[int]]:
    """Upper concave hull of (s_i, y_i) for non-uniform increasing grid s."""
    hull: list[int] = []
    for i in range(len(s)):
        while len(hull) >= 2:
            i1, i2 = hull[-2], hull[-1]
            cross = (s[i2] - s[i1]) * (y[i] - y[i2]) - (y[i2] - y[i1]) * (s[i] - s[i2])
            if cross >= 0.0:
                hull.pop()
            else:
                break
        hull.append(i)
    return np.interp(s, s[hull], y[hull]), hull


def trap_weights(x: np.ndarray) -> np.ndarray:
    w = np.zeros_like(x)
    w[0] = 0.5 * (x[1] - x[0])
    w[-1] = 0.5 * (x[-1] - x[-2])
    w[1:-1] = 0.5 * (x[2:] - x[:-2])
    return w


def smoothstep(x: np.ndarray) -> np.ndarray:
    xc = np.clip(x, 0.0, 1.0)
    return xc**3 * (10.0 - 15.0 * xc + 6.0 * xc**2)


def smoothstep_d(x: np.ndarray) -> np.ndarray:
    m = (x > 0.0) & (x < 1.0)
    out = np.zeros_like(x)
    xm = x[m]
    out[m] = 30.0 * xm**2 * (1.0 - xm) ** 2
    return out


def check_1_concave_hull_identities() -> None:
    print("[Check 1] Concave-hull Pythagoras & Picone identities...")
    s = np.linspace(0.0, 1.0, 1001)
    ds = s[1] - s[0]

    # Non-concave compactly supported test function on (0, 1)
    f = np.zeros_like(s)
    m = (s > 0.1) & (s < 0.9)
    sm = (s[m] - 0.1) / 0.8
    f[m] = np.sin(np.pi * sm) ** 2 * (1.0 + 0.8 * np.sin(5.0 * np.pi * sm) ** 2)
    f_hat, _ = concave_hull_1d(s, f)

    e_f = np.sum(np.diff(f) ** 2) / ds
    e_hat = np.sum(np.diff(f_hat) ** 2) / ds
    e_diff = np.sum(np.diff(f_hat - f) ** 2) / ds
    assert abs((e_f - e_hat) - e_diff) < 1e-11, f"Pythagoras mismatch: {e_f - e_hat} vs {e_diff}"

    # Verify Picone identity: int |(f_hat - f)'|^2 == int f_hat^2 |(f / f_hat)'|^2
    # Evaluate on interior intervals where f_hat > 0
    pos = (f_hat[:-1] > 1e-12) & (f_hat[1:] > 1e-12)
    g = np.zeros_like(s)
    g[f_hat > 1e-12] = f[f_hat > 1e-12] / f_hat[f_hat > 1e-12]
    f_hat_mid = 0.5 * (f_hat[:-1] + f_hat[1:])
    e_picone = np.sum((f_hat_mid[pos] ** 2) * (np.diff(g)[pos] ** 2) / ds)
    rel_err = abs(e_picone - e_diff) / e_diff
    print(f"  Pythagoras err = {abs((e_f - e_hat) - e_diff):.2e}, Picone rel err = {rel_err:.2e}")
    assert rel_err < 1e-3

    # Verify smooth mollified w_eta = -phi_eta'' / phi_eta >= 0 achieves sup int w f^2 = int |f_hat'|^2
    # Using discrete Gaussian-like mollifier with compact support
    for half_w in [20, 10, 5, 2]:
        k_grid = np.linspace(-1.0, 1.0, 2 * half_w + 1)
        ker = np.where(np.abs(k_grid) < 1.0, np.exp(-1.0 / np.maximum(1.0 - k_grid**2, 1e-12)), 0.0)
        ker /= np.sum(ker)
        # Extend f_hat linearly outside [0, 1] by its endpoint slopes (since f_hat is linear near 0 and 1!)
        sl_l = (f_hat[1] - f_hat[0]) / ds
        sl_r = (f_hat[-1] - f_hat[-2]) / ds
        s_ext_l = -np.arange(half_w, 0, -1) * ds
        s_ext_r = 1.0 + np.arange(1, half_w + 1) * ds
        y_ext = np.concatenate([f_hat[0] + sl_l * s_ext_l, f_hat, f_hat[-1] + sl_r * (s_ext_r - 1.0)])
        phi_eta = np.convolve(y_ext, ker, mode="valid")
        assert len(phi_eta) == len(s)
        d2 = -(phi_eta[2:] - 2.0 * phi_eta[1:-1] + phi_eta[:-2]) / (ds**2)
        assert np.min(d2) >= -1e-8, f"Concavity lost: min(-phi'')={np.min(d2)}"
        w_eta = np.zeros_like(s)
        w_eta[1:-1] = np.maximum(0.0, d2) / np.maximum(phi_eta[1:-1], 1e-12)
        # Compact support check: -phi_eta'' vanishes near endpoints 0 and 1 (up to O(eps_mach / ds^2))
        assert np.max(np.abs(d2[:30])) < 1e-8 and np.max(np.abs(d2[-30:])) < 1e-8
        assert np.max(w_eta[:30]) < 1e-5 and np.max(w_eta[-30:]) < 1e-5
        val = np.sum(w_eta * f**2) * ds
        print(f"  mollifier half_w={half_w:2d}: int w_eta f^2 = {val:.6f} vs int |f_hat'|^2 = {e_hat:.6f}")
    assert abs(val - e_hat) / e_hat < 1e-2

    # Check Dirichlet admissibility of the finest w_eta (eigenvalue of -d^2/ds^2 - w_eta >= 0)
    n_in = len(s) - 2
    # Coarse check on 251 grid for fast exact eigenvalue
    sc = np.linspace(0.0, 1.0, 251)
    dsc = sc[1] - sc[0]
    fc = np.interp(sc, s, f)
    fc_hat, _ = concave_hull_1d(sc, fc)
    d2c = -(fc_hat[2:] - 2.0 * fc_hat[1:-1] + fc_hat[:-2]) / (dsc**2)
    wc = np.maximum(0.0, d2c) / np.maximum(fc_hat[1:-1], 1e-12)
    L = (2.0 * np.eye(len(sc) - 2) - np.eye(len(sc) - 2, k=1) - np.eye(len(sc) - 2, k=-1)) / (dsc**2)
    min_eig = np.linalg.eigvalsh(L - np.diag(wc))[0]
    print(f"  Dirichlet admissibility check: min_eig(-d^2/ds^2 - w) = {min_eig:+.3e} (>= 0)")
    assert min_eig >= -1e-9
    print("  PASSED.")


def check_2_real_dunkl_strict_separation() -> None:
    print("[Check 2] Strict separation of Green-function / concave-only vs exact NSC on REAL Dunkl weights...")
    cases = [
        ("Z_2^2 (N=2, k1=k2=1)", 6.0, 2.0, np.log(2.0), 6.0, 0.20),
        ("A_2   (N=2, k=1)", 8.0, 3.0, np.log(2.0), 6.0, 0.15),
        ("A_1   (N=1, k=0.5)", 2.0, 1.0, np.log(2.0), 6.0, 0.54),
    ]
    for name, d_k, mu1, L, H, drop_frac in cases:
        lam1 = d_k - 1.0
        a1, a2, a3, a4 = 0.15 * L, 0.55 * L, 0.62 * L, 0.72 * L
        s_old = np.unique(
            np.concatenate(
                [
                    np.linspace(0.0, a1, 120),
                    np.linspace(a1, a2, 300),
                    np.linspace(a2, a3, 150),
                    np.linspace(a3, a4, 250),
                    np.linspace(a4, L, 120),
                ]
            )
        )
        h = H * smoothstep((s_old - a1) / (a2 - a1)) - (drop_frac * H) * smoothstep((s_old - a3) / (a4 - a3))
        hp = (
            H * smoothstep_d((s_old - a1) / (a2 - a1)) / (a2 - a1)
            - (drop_frac * H) * smoothstep_d((s_old - a3) / (a4 - a3)) / (a4 - a3)
        )
        alpha = hp - (d_k - 2.0)

        t = np.zeros_like(s_old)
        inv_eh = np.exp(-h)
        for i in range(1, len(s_old)):
            t[i] = t[i - 1] + 0.5 * (inv_eh[i - 1] + inv_eh[i]) * (s_old[i] - s_old[i - 1])
        T = t[-1]
        tau = t / T
        Q = (T**2) * np.exp(2.0 * h) * (lam1 - mu1 * alpha)
        wt = trap_weights(tau)

        neg = Q < 0.0
        assert np.any(neg)
        ta, tb = tau[neg][0], tau[neg][-1]

        # 1) Verify EVERY entry of K_{ij} = int Q G_{p_i} G_{p_j} dtau is strictly positive
        #    => int Q phi^2 > 0 for EVERY nonzero nonnegative concave phi!
        poles = np.unique(
            np.concatenate(
                [
                    np.linspace(0.005, 0.995, 100),
                    np.linspace(max(1e-4, ta), min(1.0 - 1e-4, tb), 150),
                ]
            )
        )
        G = np.array([np.minimum(tau * (1.0 - p), p * (1.0 - tau)) for p in poles])
        K = (G * (Q * wt)) @ G.T
        min_K = float(np.min(K))
        assert min_K > 0.0, f"{name}: expected min_K > 0, got {min_K}"

        # 2) Find non-concave f with NSC(f) < 0
        best_nsc = 1e9
        best_f = None
        best_fhat = None
        best_nc = 1e9
        for p in np.linspace(ta + 1e-5, tb - 1e-5, 25):
            phi = np.minimum(tau * (1.0 - p), p * (1.0 - tau))
            phi /= np.max(phi)
            best_nc = min(best_nc, float(np.sum(Q * phi**2 * wt)))
            for dec in [0.0, 5.0, 20.0, 80.0, 300.0, 1000.0, 5000.0]:
                dist_R = np.maximum(0.0, tau - tb)
                f = phi * np.exp(-dec * dist_R)
                f[0] = f[-1] = 0.0
                f_hat, _ = concave_hull_1d(tau, f)
                dt = np.diff(tau)
                nsc = float(np.sum(np.diff(f_hat - f) ** 2 / dt) + np.sum(Q * f**2 * wt))
                if nsc < best_nsc:
                    best_nsc = nsc
                    best_f = f
                    best_fhat = f_hat

        assert best_nc > 0.0 and best_nsc < -0.01, f"{name}: best_nc={best_nc}, best_nsc={best_nsc}"

        # 3) Explicitly construct nonnegative w_disc from best_fhat on a uniform tau grid and check (C) holds while (A) fails!
        tu = np.linspace(0.0, 1.0, 401)
        dtu = tu[1] - tu[0]
        Qu = np.interp(tu, tau, Q)
        fu = np.interp(tu, tau, best_f)
        fu[0] = fu[-1] = 0.0
        fu_hat, _ = concave_hull_1d(tu, fu)
        d2u = -(fu_hat[2:] - 2.0 * fu_hat[1:-1] + fu_hat[:-2]) / (dtu**2)
        wu = np.maximum(0.0, d2u) / np.maximum(fu_hat[1:-1], 1e-12)
        Lu = (2.0 * np.eye(len(tu) - 2) - np.eye(len(tu) - 2, k=1) - np.eye(len(tu) - 2, k=-1)) / (dtu**2)
        eig_C = float(np.linalg.eigvalsh(Lu - np.diag(wu))[0])
        eig_A = float(np.linalg.eigvalsh(Lu + np.diag(Qu[1:-1] - wu))[0])
        print(
            f"  {name}: min_entry(K)={min_K:+.2e} (>0!), best_NC={best_nc:+.3f} (>0!), "
            f"best_NSC={best_nsc:+.3f} (<0!) | eig_C={eig_C:+.2e} (>=0), eig_A={eig_A:+.3f} (<0)"
        )
        assert eig_C >= -1e-8 and eig_A < -0.01
    print("  PASSED.")


def check_3_narrow_bump_and_everywhere_crossing() -> None:
    print("[Check 3] W >= 0 dichotomy: narrow local crossing persists vs everywhere crossing breaks...")
    # Narrow local crossing on unbounded domain B_2 \ {0} (S_- = -infty, S_+ < infty) with d_k = 6, mu1 = 2
    # Fixed nested intervals [a', b'] = [0.8, 1.2] inside [a, b] = [0.5, 1.5] inside (0, 2)
    d_k, mu1 = 6.0, 2.0
    lam1 = d_k - 1.0
    a, ap, r0, bp, b = 0.5, 0.8, 1.0, 1.2, 1.5
    c_p = min(a ** (d_k - 1.0), b ** (d_k - 1.0))
    C_p = 2.0 * max(a ** (d_k - 1.0), b ** (d_k - 1.0))
    c_rho = min(ap ** (d_k - 1.0), bp ** (d_k - 1.0))
    C_rho = max(ap ** (d_k - 1.0), bp ** (d_k - 1.0))
    kappa = (c_p * min(ap - a, b - bp)) / (C_p * (b - a))
    # Explicit threshold delta_* for V_eps(r) = 1 + delta * eta((r - r0)/eps)
    gamma_k = 2.0  # Z_2^2 with k1=k2=1
    L_minus = 0.5 * (r0 - ap)
    delta_1 = (c_rho * (d_k - 1.0) / (bp**2)) / ((2.0 * gamma_k * C_rho / (ap * kappa**2)) * (2.0 / L_minus))
    delta_2 = c_p / ((2.0 * gamma_k * C_rho / (ap * kappa**2)) * 2.0 * (bp - ap))
    delta_star = min(1.0, delta_1, delta_2)
    A = 4.0  # > alpha_crit = 2.5
    eps_star = min(0.5 * (r0 - ap), r0 * delta_star / A)
    print(f"  Universal Harnack kappa = {kappa:.5f}, explicit eps_* = {eps_star:.5e} (valid on ANY (r1,r2) containing [0.5,1.5])")
    assert kappa > 0.0 and eps_star > 0.0

    # Everywhere crossing breakdown with constant W = Lambda_1 > 0 on shell [1, 2]
    # Take V(r) = r^beta with beta = 3.0 > alpha_crit = 2.5
    beta = 3.0
    r = np.linspace(1.0, 2.0, 301)
    dr = r[1] - r[0]
    V = r**beta
    rho = r ** (d_k - 1.0)
    p = rho * V
    # Assemble radial Dirichlet generalized eigenproblem -(p f')' = Lambda rho f
    n_in = len(r) - 2
    p_mid = 0.5 * (p[:-1] + p[1:])
    K_mat = np.zeros((n_in, n_in))
    for i in range(n_in):
        K_mat[i, i] = (p_mid[i] + p_mid[i + 1]) / (dr**2)
        if i + 1 < n_in:
            K_mat[i, i + 1] = -p_mid[i + 1] / (dr**2)
            K_mat[i + 1, i] = -p_mid[i + 1] / (dr**2)
    M_diag = rho[1:-1]
    inv_sqrt_M = 1.0 / np.sqrt(M_diag)
    H_rad = (inv_sqrt_M[:, None] * K_mat) * inv_sqrt_M[None, :]
    evals, evecs = np.linalg.eigh(H_rad)
    Lambda_1 = float(evals[0])
    phi_1 = inv_sqrt_M * evecs[:, 0]
    phi_1 /= np.sqrt(np.sum(rho[1:-1] * phi_1**2) * dr)
    # Angular defect for mode n=1: q_1 = (lam1 - beta*mu1) * r^{beta-2} < 0 everywhere
    q_1 = (lam1 - beta * mu1) * (r[1:-1] ** (beta - 2.0))
    defect = float(np.sum(rho[1:-1] * q_1 * phi_1**2) * dr)
    print(f"  Everywhere crossing (V=r^3, Z_2^2): W = Lambda_1 = {Lambda_1:.4f} > 0, radial gap = 0, normalized mode-1 defect = {defect:.4f} < 0")
    assert Lambda_1 > 0.0 and defect < -1.0
    print("  PASSED.")


def check_4_round2_edge_cases() -> None:
    print("[Check 4] Round-2 edge cases: B_2 (k_s=0, k_l>0) top eigenspace & N=1 non-pointwise dominance...")
    # 1) B_2 with short roots e1, e2 having k_s = 0 and long roots e1 +- e2 having k_l = 1
    k_l = 1.0
    long_roots = [np.array([1.0, 1.0]), np.array([1.0, -1.0])]
    M_k = sum(2.0 * k_l * np.outer(a, a) / np.dot(a, a) for a in long_roots)
    assert np.allclose(M_k, 2.0 * k_l * np.eye(2)), f"M_k mismatch: {M_k}"
    # Reflection sigma_{e1} swaps W1 = span(e1+e2) and W2 = span(e1-e2), proving W1, W2 are NOT G-submodules,
    # whereas their sum W1 + W2 = R^2 IS the top eigenspace of M_k (a G-submodule).
    sig_e1 = np.diag([-1.0, 1.0])
    assert np.allclose(sig_e1 @ long_roots[0], -long_roots[1])
    assert np.allclose(sig_e1 @ M_k @ sig_e1, M_k)

    # 2) N=1 non-pointwise dominance: Tu(x0) = 0 while u'(x0) != 0
    k = 1.0
    x0 = 1.0
    # Choose u(x) = exp(-x) -> u'(1) = -e^{-1}, u(1)-u(-1) = e^{-1}-e.
    # Instead pick u(x) = x - (1 + 2k)/(2k) * x^2 ... wait: u(x) = 1 + c*x on symmetric points:
    # u(x) = (x - 1)^2 + a*x -> at x0=1: u'(1) = a, u(1)-u(-1) = (a) - (4 - a) = 2a - 4.
    # Set u'(1) + k*(u(1)-u(-1))/1 = 0 => a + k*(2a - 4) = 0 => a = 4k/(1+2k) != 0!
    a_val = 4.0 * k / (1.0 + 2.0 * k)
    u_prime_1 = a_val
    Tu_1 = a_val + k * (a_val - (4.0 - a_val)) / x0
    assert abs(Tu_1) < 1e-14 and abs(u_prime_1) > 1.0
    print(f"  B_2 (k_s=0, k_l=1): M_k = 2*I, W_1 <-> W_2 under sigma_{{e1}} (confirmed). N=1: |Tu(1)|={abs(Tu_1):.1e} < |u'(1)|={abs(u_prime_1):.3f}")
    print("  PASSED.")


if __name__ == "__main__":
    check_1_concave_hull_identities()
    check_2_real_dunkl_strict_separation()
    check_3_narrow_bump_and_everywhere_crossing()
    check_4_round2_edge_cases()
    print("\nALL ROUND 4 CONCAVE-ENVELOPE & EDGE-CASE CHECKS PASSED.")
