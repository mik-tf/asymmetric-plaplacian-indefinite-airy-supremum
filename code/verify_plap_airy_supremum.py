#!/usr/bin/env python3
"""Pure-Python + NumPy + mpmath verification for asymmetric concave p-Airy supremum (1 < p < inf).
Zero scipy/matplotlib dependency so it runs cleanly in the standard `math` venv under `python3 -IB`.
"""
import math
import numpy as np
import mpmath as mp

mp.mp.dps = 60


def dopri5_integrate(rhs, t0, t1, y0, rtol=1e-9, atol=1e-11, max_step=0.05, min_step=1e-11, homog_p=None):
    """Pure-Python Dormand-Prince RK5(4) adaptive ODE integrator on [t0, t1].
    If homog_p is given for a 2-component (p-1)-homogeneous system (u, phi), rescales
    (u, phi) -> (u/s, phi/s^(p-1)) whenever magnitude exceeds 1e6 to prevent overflow.
    """
    c2, c3, c4, c5 = 0.2, 0.3, 0.8, 8.0 / 9.0
    a21 = 0.2
    a31, a32 = 3.0 / 40.0, 9.0 / 40.0
    a41, a42, a43 = 44.0 / 45.0, -56.0 / 15.0, 32.0 / 9.0
    a51, a52, a53, a54 = 19372.0 / 6561.0, -25360.0 / 2187.0, 64448.0 / 6561.0, -212.0 / 729.0
    a61, a62, a63, a64, a65 = 9017.0 / 3168.0, -355.0 / 33.0, 46732.0 / 5247.0, 49.0 / 176.0, -5103.0 / 18656.0
    a71, a73, a74, a75, a76 = 35.0 / 384.0, 500.0 / 1113.0, 125.0 / 192.0, -2187.0 / 6784.0, 11.0 / 84.0
    e1, e3, e4, e5, e6, e7 = (
        71.0 / 57600.0, -71.0 / 16695.0, 71.0 / 1920.0, -17253.0 / 339200.0, 22.0 / 525.0, -1.0 / 40.0
    )

    dim = len(y0)
    y = [float(v) for v in y0]
    t = float(t0)
    t_end = float(t1)
    h = min(max_step, 0.02 * abs(t_end - t))
    if h == 0.0:
        return np.array([t]), np.array([y])

    ts = [t]
    ys = [list(y)]
    k1 = list(rhs(t, y))

    steps = 0
    while t < t_end - 1e-15 and steps < 200000:
        steps += 1
        if t + h > t_end:
            h = t_end - t
        if dim == 2:
            y0v, y1v = y[0], y[1]
            k10, k11 = k1[0], k1[1]
            k20, k21 = rhs(t + c2 * h, (y0v + h * a21 * k10, y1v + h * a21 * k11))
            k30, k31 = rhs(t + c3 * h, (y0v + h * (a31 * k10 + a32 * k20), y1v + h * (a31 * k11 + a32 * k21)))
            k40, k41 = rhs(t + c4 * h, (y0v + h * (a41 * k10 + a42 * k20 + a43 * k30), y1v + h * (a41 * k11 + a42 * k21 + a43 * k31)))
            k50, k51 = rhs(t + c5 * h, (y0v + h * (a51 * k10 + a52 * k20 + a53 * k30 + a54 * k40), y1v + h * (a51 * k11 + a52 * k21 + a53 * k31 + a54 * k41)))
            k60, k61 = rhs(t + h, (y0v + h * (a61 * k10 + a62 * k20 + a63 * k30 + a64 * k40 + a65 * k50), y1v + h * (a61 * k11 + a62 * k21 + a63 * k31 + a64 * k41 + a65 * k51)))
            yn0 = y0v + h * (a71 * k10 + a73 * k30 + a74 * k40 + a75 * k50 + a76 * k60)
            yn1 = y1v + h * (a71 * k11 + a73 * k31 + a74 * k41 + a75 * k51 + a76 * k61)
            if not (math.isfinite(yn0) and math.isfinite(yn1)):
                h = max(min_step, 0.25 * h)
                continue
            k70, k71 = rhs(t + h, (yn0, yn1))
            if not (math.isfinite(k70) and math.isfinite(k71)):
                h = max(min_step, 0.25 * h)
                continue
            ev0 = h * (e1 * k10 + e3 * k30 + e4 * k40 + e5 * k50 + e6 * k60 + e7 * k70)
            ev1 = h * (e1 * k11 + e3 * k31 + e4 * k41 + e5 * k51 + e6 * k61 + e7 * k71)
            sc0 = atol + rtol * max(abs(y0v), abs(yn0))
            sc1 = atol + rtol * max(abs(y1v), abs(yn1))
            err = math.sqrt(0.5 * ((ev0 / sc0) ** 2 + (ev1 / sc1) ** 2))
            if err <= 1.0 or h <= min_step:
                t = t + h
                if homog_p is not None and (abs(yn0) > 1e6 or abs(yn1) > 1e6):
                    s = max(abs(yn0), abs(yn1) ** (1.0 / (homog_p - 1.0)))
                    if s > 1e6:
                        yn0 /= s
                        yn1 /= (s ** (homog_p - 1.0))
                        k70, k71 = rhs(t, (yn0, yn1))
                y = [yn0, yn1]
                k1 = [k70, k71]
                ts.append(t)
                ys.append([yn0, yn1])
                fac = 5.0 if err == 0.0 else min(5.0, max(0.2, 0.9 * (err ** -0.2)))
                h = min(max_step, h * fac)
            else:
                h = max(min_step, h * max(0.1, min(0.5, 0.9 * (err ** -0.25))))
        else:
            y_arr = np.asarray(y, dtype=float)
            k1a = np.asarray(k1, dtype=float)
            k2 = np.asarray(rhs(t + c2 * h, y_arr + h * (a21 * k1a)), dtype=float)
            k3 = np.asarray(rhs(t + c3 * h, y_arr + h * (a31 * k1a + a32 * k2)), dtype=float)
            k4 = np.asarray(rhs(t + c4 * h, y_arr + h * (a41 * k1a + a42 * k2 + a43 * k3)), dtype=float)
            k5 = np.asarray(rhs(t + c5 * h, y_arr + h * (a51 * k1a + a52 * k2 + a53 * k3 + a54 * k4)), dtype=float)
            k6 = np.asarray(rhs(t + h, y_arr + h * (a61 * k1a + a62 * k2 + a63 * k3 + a64 * k4 + a65 * k5)), dtype=float)
            y_new = y_arr + h * (a71 * k1a + a73 * k3 + a74 * k4 + a75 * k5 + a76 * k6)
            if not np.all(np.isfinite(y_new)):
                h = max(min_step, 0.25 * h)
                continue
            k7 = np.asarray(rhs(t + h, y_new), dtype=float)
            if not np.all(np.isfinite(k7)):
                h = max(min_step, 0.25 * h)
                continue
            err_vec = h * (e1 * k1a + e3 * k3 + e4 * k4 + e5 * k5 + e6 * k6 + e7 * k7)
            scale = atol + rtol * np.maximum(np.abs(y_arr), np.abs(y_new))
            err = float(np.sqrt(np.mean((err_vec / scale) ** 2)))
            if err <= 1.0 or h <= min_step:
                t = t + h
                y = y_new.tolist()
                k1 = k7.tolist()
                ts.append(t)
                ys.append(list(y))
                fac = 5.0 if err == 0.0 else min(5.0, max(0.2, 0.9 * (err ** -0.2)))
                h = min(max_step, h * fac)
            else:
                h = max(min_step, h * max(0.1, min(0.5, 0.9 * (err ** -0.25))))
    assert t >= t_end - 1e-12, f"dopri5_integrate terminated early at t={t} < t_end={t_end}"
    return np.array(ts), np.array(ys)


def phi_p(s, p):
    return math.copysign(abs(s) ** (p - 1.0), s) if s != 0.0 else 0.0


def phi_q(s, p):
    inv_pm1 = 1.0 / (p - 1.0)
    return math.copysign(abs(s) ** inv_pm1, s) if s != 0.0 else 0.0


def exact_p2_airy_constant():
    mp.mp.dps = 60
    a1 = abs(mp.findroot(mp.airyai, mp.mpf("-2.33810741")))
    a1p = abs(mp.findroot(lambda z: mp.airyai(z, derivative=1), mp.mpf("-1.01879297")))
    return a1, a1p, (a1 / a1p) ** 3


def shoot_half_affine_zero_count(lam, p, bc_left, B, rtol=1e-9, max_step=0.03):
    """Integrate -(|y'|^{p-2} y')' = lam (1 - x) |y|^{p-2} y on [0, B], return zero count and end value."""
    inv_pm1 = 1.0 / (p - 1.0)
    pm1 = p - 1.0

    def rhs(x, y):
        u, ph = y
        du = math.copysign(abs(ph) ** inv_pm1, ph) if ph != 0.0 else 0.0
        dph = -lam * (1.0 - x) * (math.copysign(abs(u) ** pm1, u) if u != 0.0 else 0.0)
        return (du, dph)

    y0 = [1.0, 0.0] if bc_left == "N" else [0.0, 1.0]
    ts, ys = dopri5_integrate(rhs, 0.0, B, y0, rtol=rtol, atol=1e-11, max_step=max_step, homog_p=p)
    u = ys[:, 0]
    # Skip initial index 0 for DD since u(0)=0
    start_idx = 2 if bc_left == "D" else 1
    arr = u[start_idx:]
    signs = np.sign(arr)
    zc = int(np.sum(signs[:-1] * signs[1:] < 0))
    return zc, float(u[-1]), ts, ys


def solve_half_affine_eigenvalue(p, bc_left, B, lam_max=150.0, rtol=1e-9):
    """Find principal ND or DD eigenvalue on [0, B] for h(x) = 1 - x."""
    def test_fn(lam):
        zc, u_end, _, _ = shoot_half_affine_zero_count(lam, p, bc_left, B, rtol=rtol)
        if zc >= 1:
            return -1.0
        return u_end  # >0 if no zero yet, <0 if crossed

    # Scan geometrically for first sign change (0 zeros -> >=1 zero or u_end <= 0)
    lams = np.geomspace(0.01, lam_max, 36)
    v_prev = test_fn(float(lams[0]))
    assert v_prev > 0, f"Initial lambda too large for p={p}, B={B}, bc={bc_left}"
    lo, hi = None, None
    for i in range(1, len(lams)):
        v_cur = test_fn(float(lams[i]))
        if v_cur <= 0:
            lo, hi = float(lams[i - 1]), float(lams[i])
            break
    assert lo is not None, f"Eigenvalue not bracketed up to {lam_max} for p={p}, B={B}, bc={bc_left}"
    for _ in range(36):
        mid = 0.5 * (lo + hi)
        if test_fn(mid) > 0:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def solve_half_affine_mode_details(p, bc_left, B, rtol=1e-10):
    """Solve eigenvalue and return normalized (lam, yp_B, ts, y_norm, phi_norm) with int h y^p = 1."""
    lam = solve_half_affine_eigenvalue(p, bc_left, B, lam_max=150.0, rtol=rtol)
    inv_pm1 = 1.0 / (p - 1.0)
    pm1 = p - 1.0

    def rhs(x, y):
        u, ph, m_int = y
        du = math.copysign(abs(ph) ** inv_pm1, ph) if ph != 0.0 else 0.0
        dph = -lam * (1.0 - x) * (math.copysign(abs(u) ** pm1, u) if u != 0.0 else 0.0)
        dm = (1.0 - x) * (abs(u) ** p)
        return (du, dph, dm)

    y0 = [1.0, 0.0, 0.0] if bc_left == "N" else [0.0, 1.0, 0.0]
    ts, ys = dopri5_integrate(rhs, 0.0, B, y0, rtol=rtol, atol=1e-12, max_step=0.015)
    m_tot = float(ys[-1, 2])
    scale = m_tot ** (1.0 / p)
    u_norm = ys[:, 0] / scale
    phi_norm = ys[:, 1] / (scale ** (p - 1.0))
    yp_B = -abs(phi_norm[-1]) ** inv_pm1
    return lam, yp_B, ts, u_norm, phi_norm


def shoot_full_interval_zero_count(lam, w_fn, p, rtol=1e-9, max_step=0.02):
    """Shoot -(|u'|^{p-2} u')' = lam w(x) |u|^{p-2} u from x=-1 with u(-1)=0, u'(-1)=1."""
    inv_pm1 = 1.0 / (p - 1.0)
    pm1 = p - 1.0

    def rhs(x, y):
        u, ph = y
        du = math.copysign(abs(ph) ** inv_pm1, ph) if ph != 0.0 else 0.0
        dph = -lam * w_fn(x) * (math.copysign(abs(u) ** pm1, u) if u != 0.0 else 0.0)
        return (du, dph)

    ts, ys = dopri5_integrate(rhs, -1.0, 1.0, [0.0, 1.0], rtol=rtol, atol=1e-11, max_step=max_step, homog_p=p)
    u = ys[:, 0]
    arr = u[2:]
    signs = np.sign(arr)
    zc = int(np.sum(signs[:-1] * signs[1:] < 0))
    return zc, float(u[-1]), ts, ys


def solve_full_interval_eigs(w_fn, p, lam_min=0.05, lam_max=600.0, rtol=1e-8, max_step=0.02):
    """Find lambda_{1,p}^+(w) and lambda_{2,p}^+(w) on [-1, 1] by shooting."""
    lams = np.geomspace(lam_min, lam_max, 36)

    def ind1(zc, u_end):
        return 1 if (zc == 0 and u_end > 0) else -1

    def ind2(zc, u_end):
        return 1 if (zc < 1 or (zc == 1 and u_end < 0)) else -1

    def refine(lo, hi, ind_fn):
        for _ in range(34):
            mid = 0.5 * (lo + hi)
            zc_m, ue_m, _, _ = shoot_full_interval_zero_count(mid, w_fn, p, rtol=rtol, max_step=max_step)
            if ind_fn(zc_m, ue_m) > 0:
                lo = mid
            else:
                hi = mid
        return 0.5 * (lo + hi)

    l1 = l2 = None
    prev_L = float(lams[0])
    zc0, ue0, _, _ = shoot_full_interval_zero_count(prev_L, w_fn, p, rtol=rtol, max_step=max_step)
    prev_i1, prev_i2 = ind1(zc0, ue0), ind2(zc0, ue0)
    for L in lams[1:]:
        cur_L = float(L)
        zc, ue, _, _ = shoot_full_interval_zero_count(cur_L, w_fn, p, rtol=rtol, max_step=max_step)
        cur_i1, cur_i2 = ind1(zc, ue), ind2(zc, ue)
        if l1 is None and prev_i1 > 0 and cur_i1 < 0:
            l1 = refine(prev_L, cur_L, ind1)
        if l2 is None and prev_i2 > 0 and cur_i2 < 0:
            l2 = refine(prev_L, cur_L, ind2)
        if l1 is not None and l2 is not None:
            return l1, l2
        prev_L, prev_i1, prev_i2 = cur_L, cur_i1, cur_i2
    raise RuntimeError(f"Could not bracket eigenvalues (l1={l1}, l2={l2}) in [{lam_min}, {lam_max}]")


def exact_tent_p2_half_mp(b):
    """Exact 90-digit ND and DD eigenvalues on [0, 1] for w(x) = 1 - b*x at p=2."""
    mp.mp.dps = 90
    b_m = mp.mpf(b)

    def f_nd(s):
        z0 = -s / (b_m ** (mp.mpf(2) / 3))
        z1 = s * (b_m ** (mp.mpf(1) / 3)) * (1 - 1 / b_m)
        if z1 > 1:
            return mp.airyai(z0, derivative=1) - mp.airybi(z0, derivative=1) * (mp.airyai(z1) / mp.airybi(z1))
        return mp.airyai(z0, derivative=1) * mp.airybi(z1) - mp.airybi(z0, derivative=1) * mp.airyai(z1)

    def f_dd(s):
        z0 = -s / (b_m ** (mp.mpf(2) / 3))
        z1 = s * (b_m ** (mp.mpf(1) / 3)) * (1 - 1 / b_m)
        if z1 > 1:
            return mp.airyai(z0) - mp.airybi(z0) * (mp.airyai(z1) / mp.airybi(z1))
        return mp.airyai(z0) * mp.airybi(z1) - mp.airybi(z0) * mp.airyai(z1)

    def first_root_s(fn, s_start, s_step, s_max):
        ps = mp.mpf(s_start)
        pf = fn(ps)
        s = ps + s_step
        while s <= s_max:
            cf = fn(s)
            if pf * cf <= 0:
                lo, hi, flo = ps, s, pf
                for _ in range(220):
                    mid = (lo + hi) / 2
                    fmid = fn(mid)
                    if fmid == 0:
                        return mid
                    if flo * fmid < 0:
                        hi = mid
                    else:
                        lo, flo = mid, fmid
                return (lo + hi) / 2
            ps, pf = s, cf
            s += s_step
        raise RuntimeError(f"Root not found for b={b}")

    scale = b_m ** (mp.mpf(2) / 3)
    step = mp.mpf("0.15") * (scale if b > 1 else 1)
    s_nd = first_root_s(f_nd, mp.mpf("0.2") * (scale if b > 1 else 1), step, 5 * scale + 10)
    s_dd = first_root_s(f_dd, mp.mpf("0.5") * (scale if b > 1 else 1), step, 8 * scale + 15)
    return s_nd ** 3, s_dd ** 3


def exact_asym_tent_p2_mp(bL, bR):
    """Exact 90-digit Airy matching for asymmetric tent w(x) = 1 - bL*(-x)_+ - bR*(x)_+ at p=2."""
    mp.mp.dps = 90
    bL_m, bR_m = mp.mpf(bL), mp.mpf(bR)
    ndL, ddL = exact_tent_p2_half_mp(bL)
    ndR, ddR = exact_tent_p2_half_mp(bR)
    if bL == bR:
        return ndL, ddL, ddL / ndL

    def half_log_deriv(b_m, lam_m):
        z0 = -(lam_m ** (mp.mpf(1) / 3)) / (b_m ** (mp.mpf(2) / 3))
        z1 = (lam_m ** (mp.mpf(1) / 3)) * (b_m - 1) / (b_m ** (mp.mpf(2) / 3))
        scale = (lam_m * b_m) ** (mp.mpf(1) / 3)
        if z1 > 1:
            r = mp.airyai(z1) / mp.airybi(z1)
            num = mp.airyai(z0, derivative=1) - r * mp.airybi(z0, derivative=1)
            den = mp.airyai(z0) - r * mp.airybi(z0)
        else:
            num = mp.airybi(z1) * mp.airyai(z0, derivative=1) - mp.airyai(z1) * mp.airybi(z0, derivative=1)
            den = mp.airybi(z1) * mp.airyai(z0) - mp.airyai(z1) * mp.airybi(z0)
        return scale * (num / den)

    def disp(lam_m):
        return half_log_deriv(bL_m, lam_m) + half_log_deriv(bR_m, lam_m)

    def bisect_root_mp(lo, hi, n_iter=220):
        flo = disp(lo)
        for _ in range(n_iter):
            mid = (lo + hi) / 2
            fmid = disp(mid)
            if fmid == 0:
                return mid
            if flo * fmid < 0:
                hi = mid
            else:
                lo, flo = mid, fmid
        return (lo + hi) / 2

    # lambda_1 lies strictly in [min(ndL, ndR), max(ndL, ndR)]
    lam1 = bisect_root_mp(min(ndL, ndR), max(ndL, ndR))
    # lambda_2 lies strictly between the two poles min(ddL, ddR) and max(ddL, ddR)
    dd_lo, dd_hi = min(ddL, ddR), max(ddL, ddR)
    pad = (dd_hi - dd_lo) * mp.mpf("1e-6")
    lam2 = bisect_root_mp(dd_lo + pad, dd_hi - pad)
    return lam1, lam2, lam2 / lam1


def fem_p2_eigs(w_fn, a=-1.0, b=1.0, bc_a="D", bc_b="D", N=300):
    """Exact dense symmetric P1-FEM for -u'' = lam w(x) u on [a, b] (zero scipy)."""
    x = np.linspace(a, b, N + 1)
    h = (b - a) / N
    s_idx = 1 if bc_a == "D" else 0
    e_idx = N - 1 if bc_b == "D" else N
    dim = e_idx - s_idx + 1
    K = np.zeros((dim, dim))
    M = np.zeros((dim, dim))
    gp = np.array([-math.sqrt(3.0 / 5.0), 0.0, math.sqrt(3.0 / 5.0)])
    gw = np.array([5.0 / 9.0, 8.0 / 9.0, 5.0 / 9.0])
    for e in range(N):
        xa, xb = x[e], x[e + 1]
        mid, half = 0.5 * (xa + xb), 0.5 * h
        for qx, qw in zip(gp, gw):
            xq = mid + half * qx
            wt = qw * half
            wq = w_fn(xq)
            phi = ((xb - xq) / h, (xq - xa) / h)
            dphi = (-1.0 / h, 1.0 / h)
            idx = (e - s_idx, e + 1 - s_idx)
            for i in range(2):
                gi = idx[i]
                if 0 <= gi < dim:
                    for j in range(2):
                        gj = idx[j]
                        if 0 <= gj < dim:
                            K[gi, gj] += wt * dphi[i] * dphi[j]
                            M[gi, gj] += wt * wq * phi[i] * phi[j]
    L = np.linalg.cholesky(K)
    Linv = np.linalg.inv(L)
    Bmat = 0.5 * (Linv @ M @ Linv.T + (Linv @ M @ Linv.T).T)
    evals, evecs = np.linalg.eigh(Bmat)
    # Positive eigenvalues in decreasing order of mu = 1/lam
    pos_idx = np.where(evals > 1e-12)[0][::-1]
    lams = [1.0 / float(evals[i]) for i in pos_idx]
    modes = []
    for i in pos_idx[:2]:
        v = Linv.T @ evecs[:, i]
        u = np.zeros(N + 1)
        u[s_idx:e_idx + 1] = v
        modes.append(u)
    return lams, modes, x


def main():
    a1, a1p, C_Ai = exact_p2_airy_constant()
    print("1. EXACT p=2 AIRY CONSTANT (60-digit mpmath)")
    print(f"  |a1|  = {mp.nstr(a1, 30)}")
    print(f"  |a1'| = {mp.nstr(a1p, 30)}")
    print(f"  C_2   = (|a1|/|a1'|)^3 = {mp.nstr(C_Ai, 24)}")
    C_Ai_f = float(C_Ai)

    print("\n2. p-AIRY INFINITE-WALL CONSTANTS C_p = D_{inf,p} / N_{inf,p} (B=16.0, DOPRI5)", flush=True)
    p_airy_table = {}
    for p in [1.5, 2.0, 2.5, 3.0, 4.0]:
        N_inf = solve_half_affine_eigenvalue(p, "N", B=16.0, lam_max=150.0, rtol=1e-10)
        D_inf = solve_half_affine_eigenvalue(p, "D", B=16.0, lam_max=200.0, rtol=1e-10)
        ratio = D_inf / N_inf
        p_airy_table[p] = (N_inf, D_inf, ratio)
        print(f"  p={p:.1f}: N_inf={N_inf:10.6f}, D_inf={D_inf:10.6f}, C_p={ratio:11.6f}", flush=True)
    assert abs(p_airy_table[2.0][2] - C_Ai_f) < 1e-6

    print("\n3. FINITE-WALL MONOTONICITY IDENTITY d/dB log(D/N) = (p-1)(|n'(B)|^p/N - |u'(B)|^p/D)", flush=True)
    for p in [1.5, 2.0, 2.5, 3.0]:
        for B in [1.4, 2.0]:
            N_l, npB, _, _, _ = solve_half_affine_mode_details(p, "N", B, rtol=1e-9)
            D_l, upB, _, _, _ = solve_half_affine_mode_details(p, "D", B, rtol=1e-9)
            eps = 2e-3
            Np = solve_half_affine_eigenvalue(p, "N", B + eps, rtol=1e-9)
            Nm = solve_half_affine_eigenvalue(p, "N", B - eps, rtol=1e-9)
            Dp = solve_half_affine_eigenvalue(p, "D", B + eps, rtol=1e-9)
            Dm = solve_half_affine_eigenvalue(p, "D", B - eps, rtol=1e-9)
            fd_val = (math.log(Dp / Np) - math.log(Dm / Nm)) / (2.0 * eps)
            form_val = (p - 1.0) * (abs(npB) ** p / N_l - abs(upB) ** p / D_l)
            rel_err = abs(fd_val - form_val) / max(1e-12, abs(fd_val))
            print(
                f"  p={p:.1f}, B={B:.1f}: D/N={D_l/N_l:8.5f}, "
                f"FD={fd_val:.6f}, formula={form_val:.6f}, rel_err={rel_err:.2e}",
                flush=True,
            )
            assert form_val > 0 and rel_err < 5e-4

    print("\n4. ASYMMETRIC CONCAVE FAMILIES AT p=2 (P1-FEM N=350 + CUT-AND-GLUE CHECK)", flush=True)
    asym_p2_cases = [
        ("asym tent (bL=1.5, bR=6.0)", lambda x: 1.0 - (1.5 * (-x) if x < 0 else 6.0 * x)),
        ("asym tent (bL=2.0, bR=12.0)", lambda x: 1.0 - (2.0 * (-x) if x < 0 else 12.0 * x)),
        ("asym tilted tent (b=3.5, eps=0.5)", lambda x: 1.0 - 3.5 * abs(x) + 0.5 * x),
        ("off-center quadratic 1 - 6*(x-0.2)^2", lambda x: 1.0 - 6.0 * (x - 0.2) ** 2),
        ("single-crossing linear 0.2 + x", lambda x: 0.2 + x),
    ]
    for name, wfn in asym_p2_cases:
        lams, modes, xs = fem_p2_eigs(wfn, -1.0, 1.0, "D", "D", N=350)
        l1, l2 = lams[0], lams[1]
        u2 = modes[1]
        i_max = int(np.argmax(u2))
        i_min = int(np.argmin(u2))
        i_lo, i_hi = min(i_max, i_min), max(i_max, i_min)
        sub = u2[i_lo:i_hi + 1]
        rel = np.where(sub[:-1] * sub[1:] <= 0)[0]
        zc_idx = i_lo + int(rel[0])
        t_frac = u2[zc_idx] / (u2[zc_idx] - u2[zc_idx + 1])
        z = float(xs[zc_idx] + t_frac * (xs[zc_idx + 1] - xs[zc_idx]))
        lams_L, _, _ = fem_p2_eigs(wfn, -1.0, z, "D", "N", N=200)
        lams_R, _, _ = fem_p2_eigs(wfn, z, 1.0, "N", "D", N=200)
        NL, NR = lams_L[0], lams_R[0]
        lams_DL, _, _ = fem_p2_eigs(wfn, -1.0, z, "D", "D", N=200)
        lams_DR, _, _ = fem_p2_eigs(wfn, z, 1.0, "D", "D", N=200)
        DL, DR = lams_DL[0], lams_DR[0]
        ratio = l2 / l1
        bound_half = max(DL / NL, DR / NR)
        print(
            f"  {name:36s}: z={z:+.4f}, w(z)={wfn(z):+.4f}, "
            f"l2/l1={ratio:8.5f} <= max(D/N)={bound_half:8.5f} < {C_Ai_f:.5f}",
            flush=True,
        )
        assert wfn(z) > 0
        assert ratio <= bound_half + 5e-3
        assert ratio < C_Ai_f

    print("\n4b. EXACT 90-DIGIT AIRY MATCHING FOR SYMMETRIC & ASYMMETRIC TILTED TENTS AT p=2")
    for b, eps in [(10.0, 0.5), (20.0, 0.0), (25.0, 0.4), (50.0, 0.2), (100.0, 0.1)]:
        l1_m, l2_m, rat_m = exact_asym_tent_p2_mp(b + eps, b - eps)
        gap_m = C_Ai - rat_m
        print(
            f"  b={b:5.1f}, eps={eps:.2f} (bL={b+eps:5.1f}, bR={b-eps:5.1f}): "
            f"ratio={mp.nstr(rat_m, 16)} < C_2 (gap={mp.nstr(gap_m, 4)})"
        )
        assert rat_m < C_Ai

    print("\n5. NONLINEAR p-LAPLACIAN ASYMMETRIC FAMILIES (p=1.5, 2.5, 3.0)")
    for p in [1.5, 2.5, 3.0]:
        C_p = p_airy_table[p][2]
        for label, wfn in [
            ("asym tent (bL=2, bR=8)", lambda x: 1.0 - (2.0 * (-x) if x < 0 else 8.0 * x)),
            ("tilted tent (b=12, eps=0.5)", lambda x: 1.0 - 12.0 * abs(x) + 0.5 * x),
            ("off-center quad 1-5(x-0.15)^2", lambda x: 1.0 - 5.0 * (x - 0.15) ** 2),
        ]:
            l1, l2 = solve_full_interval_eigs(wfn, p, lam_min=0.05, lam_max=50.0 * (12.0 ** p), rtol=1e-8, max_step=0.01)
            rat = l2 / l1
            print(f"  p={p:.1f}, {label:30s}: lam1={l1:9.4f}, lam2={l2:10.4f}, ratio={rat:9.5f} < C_p={C_p:9.5f}")
            assert rat < C_p

    print("\n6. SYMMETRIC & ASYMMETRIC TILTED TENT EXHAUSTION (p=1.5, 2.0, 3.0)")
    for p in [1.5, 2.0, 3.0]:
        C_p = p_airy_table[p][2]
        for b in [5.0, 12.0, 25.0]:
            eps = 0.3 / b
            wfn = lambda x, b=b, eps=eps: 1.0 - b * abs(x) + eps * x
            l1, l2 = solve_full_interval_eigs(
                wfn, p, lam_min=0.05 * (b ** p), lam_max=60.0 * (b ** p), rtol=1e-8, max_step=min(0.02, 0.25 / b)
            )
            rat = l2 / l1
            print(f"  p={p:.1f}, b={b:4.1f}, eps={eps:.4f}: ratio={rat:10.6f} (gap={C_p - rat:+.3e})")
            assert rat < C_p

    print("\nALL VERIFICATION CHECKS PASS")


if __name__ == "__main__":
    main()
