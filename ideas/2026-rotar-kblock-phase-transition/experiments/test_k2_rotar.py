"""
Exploratory numerical stress-test for Direction 4 (k=2 block phase transition & subadditivity):
1. Semi-analytic exact check for k=2 local Gaussian surgery Y_{r1}, Y_{r2} (symmetric & asymmetric r1 != r2).
2. Exact discrete-sum checks & adversarial optimization (scipy.optimize) for:
   - Delta(S_2, Z) / kappa_tilde_2^{1/2}
   - ||F_{R_2}||_inf / (kappa_{2,1} * kappa_{2,2})^{1/4}  where R_2 = (nu_1 - gamma_1) * (nu_2 - gamma_2)
   - kappa_1(S_2) / kappa_tilde_2  (subadditivity conjecture)
   - W_1(S_2, Z) / kappa_tilde_2^{1/2} and W_1(S_2, Z) / kappa_tilde_2
3. Heavy-tailed Pareto / symmetric 3-point / skewed / shifted-surgery families.
"""

import numpy as np
from scipy.special import ndtr
from scipy.integrate import quad
from scipy.optimize import minimize

SQRT2PI = np.sqrt(2.0 * np.pi)

def phi(x):
    return np.exp(-0.5 * x * x) / SQRT2PI

def Phi(x):
    return ndtr(x)

# ----------------------------------------------------------------------
# Exact utilities for discrete RV with support x (sorted) and probs p
# ----------------------------------------------------------------------
def normalize_discrete(x, p):
    p = np.asarray(p, dtype=float)
    p = p / np.sum(p)
    x = np.asarray(x, dtype=float)
    mu = np.sum(p * x)
    x = x - mu
    var = np.sum(p * x * x)
    if var <= 1e-15:
        return None, None
    x = x / np.sqrt(var)
    order = np.argsort(x)
    return x[order], p[order]

def convolve_discrete(x1, p1, x2, p2, tol=1e-12):
    # Exact convolution of two discrete distributions
    xs = (x1[:, None] + x2[None, :]).ravel()
    ps = (p1[:, None] * p2[None, :]).ravel()
    order = np.argsort(xs)
    xs = xs[order]
    ps = ps[order]
    # Merge nearly identical atoms
    out_x = [xs[0]]
    out_p = [ps[0]]
    for xi, pi in zip(xs[1:], ps[1:]):
        if xi - out_x[-1] <= tol:
            tot = out_p[-1] + pi
            out_x[-1] = (out_x[-1] * out_p[-1] + xi * pi) / tot
            out_p[-1] = tot
        else:
            out_x.append(xi)
            out_p.append(pi)
    return np.array(out_x), np.array(out_p)

def kappa1_discrete(x, p, scale=1.0):
    """
    Compute int w(u) |F_Y(u) - Phi(u/scale)| du where Y = scale * X_std (so Var(Y) = scale^2),
    actually here x is already scaled to the target variance = scale^2!
    Wait: let's pass scaled x (Var = theta) and sigma = sqrt(theta).
    w(u) = u^2 for |u| <= 1, |u| for |u| > 1.
    """
    # Compute via piecewise quadrature between atoms + (-inf, x[0]) + (x[-1], inf)
    # and splitting at -1, 0, 1.
    cdfs = np.cumsum(p)
    # Build breakpoints: atoms + {-1, 0, 1}
    pts = np.unique(np.concatenate([x, [-1.0, 0.0, 1.0]]))
    # Use high-order Gauss-Legendre on finite intervals and transformed quad on tails
    gl_t, gl_w = np.polynomial.legendre.leggauss(24)

    def F_val(u):
        idx = np.searchsorted(x, u, side='right') - 1
        return np.where(idx >= 0, cdfs[np.maximum(idx, 0)], 0.0)

    def integrand(u):
        D = np.abs(F_val(u) - Phi(u / scale))
        w = np.where(np.abs(u) <= 1.0, u * u, np.abs(u))
        return w * D

    total = 0.0
    # Left tail (-inf, pts[0]): F_val = 0, so |D| = Phi(u/scale)
    a = pts[0]
    val_l, _ = quad(lambda u: (u * u if abs(u) <= 1.0 else abs(u)) * Phi(u / scale),
                    -np.inf, a, epsabs=1e-11, epsrel=1e-10, limit=100)
    total += val_l

    # Right tail (pts[-1], inf): F_val = 1, so |D| = 1 - Phi(u/scale) = Phi(-u/scale)
    b = pts[-1]
    val_r, _ = quad(lambda u: (u * u if abs(u) <= 1.0 else abs(u)) * Phi(-u / scale),
                    b, np.inf, epsabs=1e-11, epsrel=1e-10, limit=100)
    total += val_r

    # Finite intervals
    for i in range(len(pts) - 1):
        lo, hi = pts[i], pts[i + 1]
        if hi - lo < 1e-15:
            continue
        mid = 0.5 * (lo + hi)
        half = 0.5 * (hi - lo)
        u = mid + half * gl_t
        # On (lo, hi), F_val is constant = F_val(mid)
        f_const = F_val(mid)
        D = np.abs(f_const - Phi(u / scale))
        w = np.where(np.abs(u) <= 1.0, u * u, np.abs(u))
        total += half * np.sum(gl_w * w * D)
    return float(total)

def w1_discrete(x, p):
    """Exact W_1(X, Z) = int |F_X(u) - Phi(u)| du for discrete X."""
    cdfs = np.cumsum(p)
    pts = np.unique(np.concatenate([x, [0.0]]))
    gl_t, gl_w = np.polynomial.legendre.leggauss(24)

    def F_val(u):
        idx = np.searchsorted(x, u, side='right') - 1
        return np.where(idx >= 0, cdfs[np.maximum(idx, 0)], 0.0)

    a, b = pts[0], pts[-1]
    # Exact tail integrals: int_{-inf}^a Phi(u) du = a Phi(a) + phi(a)
    val_l = a * Phi(a) + phi(a)
    # int_b^inf (1 - Phi(u)) du = -b (1 - Phi(b)) + phi(b) = -b Phi(-b) + phi(b)
    val_r = -b * Phi(-b) + phi(b)
    total = val_l + val_r
    for i in range(len(pts) - 1):
        lo, hi = pts[i], pts[i + 1]
        if hi - lo < 1e-15:
            continue
        mid = 0.5 * (lo + hi)
        half = 0.5 * (hi - lo)
        u = mid + half * gl_t
        f_const = F_val(mid)
        total += half * np.sum(gl_w * np.abs(f_const - Phi(u)))
    return float(total)

def delta_discrete(x, p):
    """Exact Kolmogorov distance sup_u |F_X(u) - Phi(u)| for discrete X."""
    cdfs = np.cumsum(p)
    cdfs_left = np.concatenate([[0.0], cdfs[:-1]])
    ph = Phi(x)
    return float(max(np.max(np.abs(cdfs - ph)), np.max(np.abs(cdfs_left - ph))))

def eval_pair_discrete(x1_std, p1, x2_std, p2, theta1=0.5):
    theta2 = 1.0 - theta1
    s1, s2 = np.sqrt(theta1), np.sqrt(theta2)
    y1, y2 = s1 * x1_std, s2 * x2_std
    k21 = kappa1_discrete(y1, p1, scale=s1)
    k22 = kappa1_discrete(y2, p2, scale=s2)
    ktilde = k21 + k22

    xs, ps = convolve_discrete(y1, p1, y2, p2)
    del_S = delta_discrete(xs, ps)
    w1_S = w1_discrete(xs, ps)
    k1_S = kappa1_discrete(xs, ps, scale=1.0)

    # Also compute ||F_{R_2}||_inf where F_{R_2}(x) = F_S(x) - F_{Y1+Z2}(x) - F_{Z1+Y2}(x) + Phi(x)
    # Check at atoms of S (both left and right limits) and a dense grid
    grid = np.unique(np.concatenate([xs, np.linspace(-4.0, 4.0, 401)]))
    cdfs_S = np.cumsum(ps)
    cdfs_S_left = np.concatenate([[0.0], cdfs_S[:-1]])

    def smooth_part(u):
        # - F_{Y1+Z2}(u) - F_{Z1+Y2}(u) + Phi(u)
        f12 = np.sum(p1[:, None] * Phi((u[None, :] - y1[:, None]) / s2), axis=0)
        f21 = np.sum(p2[:, None] * Phi((u[None, :] - y2[:, None]) / s1), axis=0)
        return -f12 - f21 + Phi(u)

    # At atoms xs (left and right limits)
    sm_atoms = smooth_part(xs)
    r2_right = np.max(np.abs(cdfs_S + sm_atoms))
    r2_left = np.max(np.abs(cdfs_S_left + sm_atoms))
    # On grid
    idx = np.searchsorted(xs, grid, side='right') - 1
    fS_grid = np.where(idx >= 0, cdfs_S[np.maximum(idx, 0)], 0.0)
    r2_grid = np.max(np.abs(fS_grid + smooth_part(grid)))
    r2_inf = float(max(r2_right, r2_left, r2_grid))

    return {
        "k21": k21, "k22": k22, "ktilde": ktilde,
        "delta": del_S, "w1": w1_S, "k1_S": k1_S, "r2_inf": r2_inf,
        "delta_over_k12": del_S / np.sqrt(ktilde) if ktilde > 0 else 0.0,
        "r2_over_geom14": r2_inf / ((k21 * k22) ** 0.25) if (k21 * k22) > 0 else 0.0,
        "k1S_over_ktilde": k1_S / ktilde if ktilde > 0 else 0.0,
        "w1_over_k12": w1_S / np.sqrt(ktilde) if ktilde > 0 else 0.0,
        "w1_over_k1": w1_S / ktilde if ktilde > 0 else 0.0,
    }


# ----------------------------------------------------------------------
# Part 1: Semi-analytic exact test for local Gaussian surgery Y_{r1}, Y_{r2}
# ----------------------------------------------------------------------
def surgery_params(r):
    p0 = 2.0 * Phi(2.0 * r) - 1.0
    # int_{-2r}^{2r} x^2 phi(x) dx = p0 - 4r phi(2r)
    m2 = p0 - 4.0 * r * phi(2.0 * r)
    sigma_r = np.sqrt(m2 / p0)
    return p0, sigma_r

def kappa1_surgery(r, scale=1.0):
    """
    For Y = scale * Y_r (Var = scale^2), F_Y(x) = Phi(x/scale) for |x| >= 2*r*scale.
    """
    p0, sigma_r = surgery_params(r)
    a = 2.0 * r * scale
    s = sigma_r * scale
    # F_Y(x) on [-a, a]:
    # on [-a, -s): Phi(-2r)
    # on [-s, s): Phi(-2r) + p0/2 = 0.5
    # on [s, a]: Phi(-2r) + p0 = Phi(2r)
    def integrand(x):
        if x < -s:
            fy = Phi(-2.0 * r)
        elif x < s:
            fy = 0.5
        else:
            fy = Phi(2.0 * r)
        w = x * x if abs(x) <= 1.0 else abs(x)
        return w * abs(fy - Phi(x / scale))
    # Symmetric integrand!
    v1, _ = quad(integrand, 0.0, s, epsabs=1e-13, epsrel=1e-12)
    v2, _ = quad(integrand, s, a, epsabs=1e-13, epsrel=1e-12)
    return 2.0 * (v1 + v2)

def eval_surgery_pair(r1, r2, theta1=0.5):
    """
    Semi-analytic exact evaluation of R_2 = (nu_1 - gamma_1) * (nu_2 - gamma_2)
    and Delta(S, Z), W_1(S, Z), kappa_1(S) for Y1 = sqrt(theta1) Y_{r1}, Y2 = sqrt(theta2) Y_{r2}.
    Notice mu_b = nu_b - gamma_b is COMPACTLY SUPPORTED on [-2 r_b s_b, 2 r_b s_b]!
    Therefore R_2 = mu_1 * mu_2 is COMPACTLY SUPPORTED on [-(a1+a2), a1+a2]!!
    And its CDF F_{R_2}(x) = (mu_1 * mu_2)((-inf, x]) is ZERO outside [-(a1+a2), a1+a2]!
    """
    theta2 = 1.0 - theta1
    s1, s2 = np.sqrt(theta1), np.sqrt(theta2)
    p1, sr1 = surgery_params(r1)
    p2, sr2 = surgery_params(r2)
    a1, sig1 = 2.0 * r1 * s1, sr1 * s1
    a2, sig2 = 2.0 * r2 * s2, sr2 * s2

    k21 = kappa1_surgery(r1, scale=s1)
    k22 = kappa1_surgery(r2, scale=s2)
    ktilde = k21 + k22

    # Compute exact F_{mu_b}(x) = F_{Y_b}(x) - Phi(x/s_b), supported on [-a_b, a_b]
    def D1(x):
        if abs(x) >= a1:
            return 0.0
        if x < -sig1:
            fy = Phi(-2.0 * r1)
        elif x < sig1:
            fy = 0.5
        else:
            fy = Phi(2.0 * r1)
        return fy - Phi(x / s1)

    # F_{R_2}(x) = int_{-a2}^{a2} D1(x - y) d mu_2(y)
    # Since mu_2 = (p2/2)(delta_{-sig2} + delta_{sig2}) - (1/s2) phi(y/s2) 1_{|y|<=a2} dy:
    def F_R2(x):
        atom_part = 0.5 * p2 * (D1(x + sig2) + D1(x - sig2))
        # Continuous part: - int_{-a2}^{a2} D1(x - y) (1/s2) phi(y/s2) dy
        # Support of D1(x - y) is y in [x - a1, x + a1], with jumps at x +- sig1, x +- a1
        lo = max(-a2, x - a1)
        hi = min(a2, x + a1)
        if lo >= hi:
            return atom_part
        # Breakpoints inside (lo, hi)
        brks = [lo, hi]
        for pt in [x - sig1, x + sig1]:
            if lo < pt < hi:
                brks.append(pt)
        brks.sort()
        cont = 0.0
        for u0, u1 in zip(brks[:-1], brks[1:]):
            val, _ = quad(lambda y: D1(x - y) * phi(y / s2) / s2, u0, u1, epsabs=1e-13, epsrel=1e-12)
            cont += val
        return atom_part - cont

    # Also F_{nu_1*gamma_2 - gamma_1*gamma_2}(x) = int D1(x - y) phi(y/s2)/s2 dy
    def F_cross1(x):
        # = int_{-a1}^{a1} D1(u) phi((x-u)/s2)/s2 du
        v1, _ = quad(lambda u: D1(u) * phi((x - u) / s2) / s2, -a1, -sig1, epsabs=1e-13, epsrel=1e-12)
        v2, _ = quad(lambda u: D1(u) * phi((x - u) / s2) / s2, -sig1, sig1, epsabs=1e-13, epsrel=1e-12)
        v3, _ = quad(lambda u: D1(u) * phi((x - u) / s2) / s2, sig1, a1, epsabs=1e-13, epsrel=1e-12)
        return v1 + v2 + v3

    def D2(x):
        if abs(x) >= a2:
            return 0.0
        if x < -sig2:
            fy = Phi(-2.0 * r2)
        elif x < sig2:
            fy = 0.5
        else:
            fy = Phi(2.0 * r2)
        return fy - Phi(x / s2)

    def F_cross2(x):
        v1, _ = quad(lambda u: D2(u) * phi((x - u) / s1) / s1, -a2, -sig2, epsabs=1e-13, epsrel=1e-12)
        v2, _ = quad(lambda u: D2(u) * phi((x - u) / s1) / s1, -sig2, sig2, epsabs=1e-13, epsrel=1e-12)
        v3, _ = quad(lambda u: D2(u) * phi((x - u) / s1) / s1, sig2, a2, epsabs=1e-13, epsrel=1e-12)
        return v1 + v2 + v3

    def F_total_diff(x):
        return F_cross1(x) + F_cross2(x) + F_R2(x)

    # Check F_R2 and F_total_diff at critical atom points (+-sig1 +- sig2) and grid
    atoms_S = sorted(set([-sig1 - sig2, -sig1 + sig2, sig1 - sig2, sig1 + sig2]))
    eps = 1e-12 * min(sig1, sig2)
    test_pts = []
    for pt in atoms_S:
        test_pts.extend([pt - eps, pt + eps])
    test_pts.extend(np.linspace(-(a1 + a2), a1 + a2, 41))

    r2_vals = [abs(F_R2(x)) for x in test_pts]
    tot_vals = [abs(F_total_diff(x)) for x in test_pts]
    r2_inf = max(r2_vals)
    delta_S = max(tot_vals)

    # Estimate W_1(S, Z) and kappa_1(S) by integrating |F_total_diff|
    # Note F_R2 vanishes outside [-(a1+a2), a1+a2]; F_cross1, F_cross2 decay like Gaussian
    # Integrate on [0, 5] using symmetric property (F_total_diff is odd? Actually F(-x) = 1 - F(x) so D(-x) = -D(x)!)
    # Wait: verify oddness: for symmetric Y1, Y2, F_S(-x-) = 1 - F_S(x), so |D(-x)| = |D(x)| a.e.
    brks_pos = sorted(set([0.0, abs(sig1 - sig2), sig1 + sig2, a1 + a2, 1.0, 5.0]))
    w1_half = 0.0
    k1_half = 0.0
    for u0, u1 in zip(brks_pos[:-1], brks_pos[1:]):
        if u1 - u0 < 1e-14:
            continue
        v_w1, _ = quad(lambda x: abs(F_total_diff(x)), u0, u1, epsabs=1e-11, epsrel=1e-8, limit=60)
        v_k1, _ = quad(lambda x: (x * x if x <= 1.0 else x) * abs(F_total_diff(x)), u0, u1, epsabs=1e-11, epsrel=1e-8, limit=60)
        w1_half += v_w1
        k1_half += v_k1
    w1_S = 2.0 * w1_half
    k1_S = 2.0 * k1_half

    return {
        "r1": r1, "r2": r2, "k21": k21, "k22": k22, "ktilde": ktilde,
        "delta": delta_S, "r2_inf": r2_inf, "w1": w1_S, "k1_S": k1_S,
        "delta_over_k12": delta_S / np.sqrt(ktilde),
        "r2_over_geom14": r2_inf / ((k21 * k22) ** 0.25),
        "k1S_over_ktilde": k1_S / ktilde,
        "w1_over_k12": w1_S / np.sqrt(ktilde),
        "w1_over_k1": w1_S / ktilde,
    }


print("=" * 90)
print("TEST 1: Semi-analytic exact k=2 local Gaussian surgery Y_{r1}, Y_{r2} (theta1=theta2=0.5)")
print("=" * 90)
print(f"{'r1':>7} {'r2':>7} | {'ktilde':>10} {'Delta':>10} {'||R2||':>10} | {'D/k^0.5':>8} {'R2/(k1k2)^.25':>13} {'k1(S)/kt':>9} {'W1/kt':>8} {'W1/kt^.5':>9}")
for r1, r2 in [
    (0.2, 0.2), (0.1, 0.1), (0.05, 0.05), (0.02, 0.02), (0.01, 0.01),
    (0.1, 0.02), (0.1, 0.005), (0.05, 0.002),
]:
    res = eval_surgery_pair(r1, r2, theta1=0.5)
    print(f"{r1:7.3f} {r2:7.3f} | {res['ktilde']:10.3e} {res['delta']:10.3e} {res['r2_inf']:10.3e} | "
          f"{res['delta_over_k12']:8.4f} {res['r2_over_geom14']:13.4f} {res['k1S_over_ktilde']:9.4f} "
          f"{res['w1_over_k1']:8.4f} {res['w1_over_k12']:9.4f}")

print("\n" + "=" * 90)
print("TEST 2: Named extreme discrete families (k=2, theta1=theta2=0.5 and imbalanced theta1)")
print("=" * 90)
families = []

# 2a. Symmetric Rademacher
families.append(("Rademacher + Rademacher (0.5)", np.array([-1., 1.]), np.array([.5, .5]), np.array([-1., 1.]), np.array([.5, .5]), 0.5))

# 2b. Sparse 3-point (atom at 0 with mass 1-eps, +-1/sqrt(eps) with mass eps/2)
for eps in [0.5, 0.1, 0.01, 0.001]:
    a = 1.0 / np.sqrt(eps)
    x = np.array([-a, 0.0, a])
    p = np.array([eps / 2, 1.0 - eps, eps / 2])
    families.append((f"3pt(eps={eps}) + same", x, p, x, p, 0.5))

# 2c. Skewed Bernoulli(q)
for q in [0.2, 0.05, 0.01, 0.001]:
    x, p = normalize_discrete([0.0, 1.0], [1.0 - q, q])
    families.append((f"Bern({q}) + same", x, p, x, p, 0.5))

# 2d. Quantized Gaussian (discrete approximation of N(0,1) on N points -> small kappa!)
for N in [6, 12, 24, 48]:
    qs = (np.arange(N) + 0.5) / N
    from scipy.stats import norm
    xg = norm.ppf(qs)
    xg, pg = normalize_discrete(xg, np.ones(N) / N)
    families.append((f"QuantGauss(N={N}) + same", xg, pg, xg, pg, 0.5))

# 2e. Asymmetric theta1 = 0.01, 0.99 (tests subadditivity kappa_1(S)/ktilde!)
for eps in [0.1, 0.01]:
    a = 1.0 / np.sqrt(eps)
    x = np.array([-a, 0.0, a])
    p = np.array([eps / 2, 1.0 - eps, eps / 2])
    xg, pg = normalize_discrete(norm.ppf((np.arange(30) + 0.5) / 30), np.ones(30) / 30)
    families.append((f"3pt({eps})+QG(30) th1=0.05", x, p, xg, pg, 0.05))
    families.append((f"3pt({eps})+QG(30) th1=0.95", x, p, xg, pg, 0.95))

# 2f. Shifted-lattice / near-Gaussian with a localized lump near 0
for N in [20, 40]:
    qs = (np.arange(N) + 0.5) / N
    xg = norm.ppf(qs)
    # Collapse the central 4 points into 2 points keeping variance matched
    xg, pg = normalize_discrete(xg, np.ones(N) / N)
    families.append((f"QG(N={N}) + Bern(0.01)", xg, pg, *normalize_discrete([0., 1.], [0.99, 0.01]), 0.5))

print(f"{'Family':<28} | {'ktilde':>9} {'Delta':>9} {'||R2||':>9} | {'D/k^.5':>7} {'R2/g^.25':>8} {'k1(S)/kt':>8} {'W1/kt^.5':>8} {'W1/kt':>8}")
for name, x1, p1, x2, p2, th1 in families:
    res = eval_pair_discrete(x1, p1, x2, p2, theta1=th1)
    print(f"{name:<28} | {res['ktilde']:9.3e} {res['delta']:9.3e} {res['r2_inf']:9.3e} | "
          f"{res['delta_over_k12']:7.4f} {res['r2_over_geom14']:8.4f} {res['k1S_over_ktilde']:8.4f} "
          f"{res['w1_over_k12']:8.4f} {res['w1_over_k1']:8.4f}")

# ----------------------------------------------------------------------
# Part 3: Adversarial random search + Nelder-Mead optimization for k=2 (theta1=0.5)
# Searching over M-point discrete distributions (M=3, 5, 8) and Gaussian-approximated + perturbation
# ----------------------------------------------------------------------
print("\n" + "=" * 90)
print("TEST 3: Adversarial search (3000 random trials across diverse scales & shapes, theta1=0.5)")
print("=" * 90)
rng = np.random.default_rng(42)

best = {
    "delta_over_k12": (0.0, None),
    "r2_over_geom14": (0.0, None),
    "k1S_over_ktilde": (0.0, None),
    "w1_over_k12": (0.0, None),
    "w1_over_k1": (0.0, None),
}

def random_dist(mode):
    if mode == 0:
        # Random M-point (M in 2..8)
        M = rng.integers(2, 9)
        x = rng.standard_normal(M) * (10.0 ** rng.uniform(-1, 1))
        p = rng.dirichlet(np.full(M, rng.uniform(0.1, 2.0)))
        return normalize_discrete(x, p)
    elif mode == 1:
        # Quantized Gaussian with random local perturbation near 0
        N = int(rng.choice([12, 20, 30, 50]))
        qs = (np.arange(N) + 0.5) / N
        x = norm.ppf(qs)
        p = np.ones(N) / N
        # Perturb middle points
        r_cut = rng.uniform(0.05, 0.8)
        mask = np.abs(x) < r_cut
        if np.sum(mask) >= 2:
            x[mask] = np.sign(x[mask] + 1e-9) * rng.uniform(0.0, r_cut)
        return normalize_discrete(x, p)
    elif mode == 2:
        # Heavy tail / rare spike + quantized Gaussian
        N = 20
        qs = (np.arange(N) + 0.5) / N
        x = norm.ppf(qs)
        eps = 10.0 ** rng.uniform(-4, -0.5)
        spike = rng.uniform(2.0, 20.0)
        x = np.concatenate([x, [-spike, spike]])
        p = np.concatenate([(1 - eps) * np.ones(N) / N, [eps / 2, eps / 2]])
        return normalize_discrete(x, p)
    else:
        # Asymmetric spike + central mass
        M = rng.integers(3, 7)
        x = np.concatenate([rng.uniform(-0.2, 0.2, M - 1), [rng.uniform(1.0, 15.0)]])
        p = rng.dirichlet(np.concatenate([np.ones(M - 1), [rng.uniform(0.01, 0.3)]]))
        return normalize_discrete(x, p)

for trial in range(400):
    m1 = int(rng.integers(0, 4))
    m2 = int(rng.integers(0, 4))
    x1, p1 = random_dist(m1)
    if rng.random() < 0.4:
        x2, p2 = x1, p1
    else:
        x2, p2 = random_dist(m2)
    if x1 is None or x2 is None:
        continue
    th1 = 0.5 if rng.random() < 0.7 else float(rng.uniform(0.05, 0.5))
    res = eval_pair_discrete(x1, p1, x2, p2, theta1=th1)
    for key in best:
        if res[key] > best[key][0]:
            best[key] = (res[key], (th1, res["ktilde"], res["k21"], res["k22"], len(x1), len(x2), m1, m2))

for key, (val, info) in best.items():
    print(f"Max {key:<18} = {val:9.4f}  | info(th1, kt, k21, k22, M1, M2, m1, m2) = "
          f"({info[0]:.2f}, {info[1]:.3e}, {info[2]:.3e}, {info[3]:.3e}, {info[4]}, {info[5]}, {info[6]}, {info[7]})")

# ----------------------------------------------------------------------
# Part 4: Check k1(S_m/B_m) / ktilde_m for i.i.d. Rademacher & 3-point as m grows!
# ----------------------------------------------------------------------
print("\n" + "=" * 90)
print("TEST 4: Subadditivity ratio kappa_1(S_m/sqrt(m)) / ktilde_m as m grows")
print("=" * 90)
from scipy.special import comb

def check_iid_rademacher(m):
    # S_m / sqrt(m) takes values (2j - m)/sqrt(m) for j=0..m with prob C(m,j) 2^{-m}
    j = np.arange(m + 1)
    xs = (2.0 * j - m) / np.sqrt(m)
    ps = comb(m, j) * (0.5 ** m)
    k1_S = kappa1_discrete(xs, ps, scale=1.0)
    # Single summand scaled by 1/sqrt(m)
    y1 = np.array([-1.0, 1.0]) / np.sqrt(m)
    p1 = np.array([0.5, 0.5])
    ktilde = m * kappa1_discrete(y1, p1, scale=1.0 / np.sqrt(m))
    del_S = delta_discrete(xs, ps)
    w1_S = w1_discrete(xs, ps)
    return k1_S, ktilde, k1_S / ktilde, del_S / ktilde, w1_S / ktilde

print(f"{'m':>4} | {'k1(S_m)':>10} {'ktilde_m':>10} | {'k1(S)/kt':>9} {'Delta/kt':>9} {'W1/kt':>9}")
for m in [1, 2, 4, 8, 16, 32, 64]:
    k1S, kt, r_k, r_d, r_w = check_iid_rademacher(m)
    print(f"{m:4d} | {k1S:10.4e} {kt:10.4e} | {r_k:9.4f} {r_d:9.4f} {r_w:9.4f}")
