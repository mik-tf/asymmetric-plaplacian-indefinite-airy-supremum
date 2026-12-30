#!/usr/bin/env python3
"""Adversarial boundary-hypothesis scan (MT-425) for asymmetric concave p-Airy supremum (1 < p < inf).
Tests non-sign-changing and single-sign-change asymmetric weights, near-boundary B -> 1+,
asymmetric concave polygons with h(0)=0 and h(0)>0, extreme slope asymmetry b_L << b_R,
and non-concave step weights. Zero scipy/matplotlib dependency; safe under python3 -IB.
"""
import math
from pathlib import Path
import sys

import mpmath as mp
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_plap_airy_supremum import (
    dopri5_integrate,
    exact_p2_airy_constant,
    fem_p2_eigs,
    solve_full_interval_eigs,
    solve_half_affine_eigenvalue,
)


def solve_half_general_eigs(h_fn, p, B, lam_max=150.0, rtol=1e-8):
    """Find principal ND and DD eigenvalues for general concave h on [0, B]."""
    inv_pm1 = 1.0 / (p - 1.0)
    pm1 = p - 1.0

    def shoot(lam, bc):
        def rhs(x, y):
            u, ph = y
            du = math.copysign(abs(ph) ** inv_pm1, ph) if ph != 0.0 else 0.0
            dph = -lam * h_fn(x) * (math.copysign(abs(u) ** pm1, u) if u != 0.0 else 0.0)
            return (du, dph)

        y0 = [1.0, 0.0] if bc == "N" else [0.0, 1.0]
        _, ys = dopri5_integrate(rhs, 0.0, B, y0, rtol=rtol, atol=1e-10, max_step=min(0.03, B / 40.0), homog_p=p)
        u = ys[2 if bc == "D" else 1:, 0]
        zc = int(np.sum(np.sign(u[:-1]) * np.sign(u[1:]) < 0))
        return -1.0 if zc >= 1 else float(ys[-1, 0])

    out = {}
    for bc in ("N", "D"):
        lams = np.geomspace(0.02, lam_max, 50)
        lo, hi = None, None
        for i in range(len(lams) - 1):
            if shoot(float(lams[i]), bc) > 0 and shoot(float(lams[i + 1]), bc) <= 0:
                lo, hi = float(lams[i]), float(lams[i + 1])
                break
        assert lo is not None, f"Failed to bracket {bc} on [0, {B}]"
        for _ in range(36):
            mid = 0.5 * (lo + hi)
            if shoot(mid, bc) > 0:
                lo = mid
            else:
                hi = mid
        out[bc] = 0.5 * (lo + hi)
    return out["N"], out["D"]


def main():
    _, _, C_2_mp = exact_p2_airy_constant()
    C_2 = float(C_2_mp)

    # Precompute p-Airy constants
    C_p = {}
    for p in (1.5, 2.0, 2.5, 3.0):
        N_inf = solve_half_affine_eigenvalue(p, "N", B=16.0, lam_max=150.0, rtol=1e-9)
        D_inf = solve_half_affine_eigenvalue(p, "D", B=16.0, lam_max=200.0, rtol=1e-9)
        C_p[p] = D_inf / N_inf
    C_p[2.0] = C_2

    print("1. NON-SIGN-CHANGING & SINGLE-SIGN-CHANGE ASYMMETRIC CONCAVE WEIGHTS (p=1.5, 2.0, 3.0)")
    for p in (1.5, 2.0, 3.0):
        cases = [
            ("constant w=1", lambda x: 1.0),
            ("asymmetric linear 1 + 0.6*x", lambda x: 1.0 + 0.6 * x),
            ("single-zero boundary 1 + x", lambda x: 1.0 + x),
            ("single-crossing 0.2 + x", lambda x: 0.2 + x),
            ("asymmetric parabola 1 - 0.5*(x-0.3)^2", lambda x: 1.0 - 0.5 * (x - 0.3) ** 2),
        ]
        for label, wfn in cases:
            l1, l2 = solve_full_interval_eigs(wfn, p, lam_min=0.05, lam_max=600.0, rtol=1e-8, max_step=0.025)
            rat = l2 / l1
            print(f"  p={p:.1f}, {label:38s}: lam1={l1:8.4f}, lam2={l2:8.4f}, ratio={rat:8.5f} < {C_p[p]:.5f}")
            assert rat < C_p[p]

    print("\n2. NEAR-BOUNDARY B -> 1+ ON [0, B] FOR h(x) = 1 - x (p=1.5, 2.0, 3.0)")
    for p in (1.5, 2.0, 3.0):
        for B in (1.02, 1.10, 1.50, 2.50):
            N_l = solve_half_affine_eigenvalue(p, "N", B=B, lam_max=150.0, rtol=1e-9)
            D_l = solve_half_affine_eigenvalue(p, "D", B=B, lam_max=200.0, rtol=1e-9)
            rat = D_l / N_l
            print(f"  p={p:.1f}, B={B:4.2f}: N={N_l:8.5f}, D={D_l:8.5f}, D/N={rat:9.5f} < {C_p[p]:.5f}")
            assert rat < C_p[p]

    print("\n3. ASYMMETRIC CONCAVE POLYGONS WITH h(0)=0 AND h(0)>0 ON [0, B]")
    poly_h0_zero = lambda x: 2.0 * x if x <= 0.5 else 2.0 * (1.0 - x)
    poly_h0_pos = lambda x: 0.6 + 0.8 * x if x <= 0.5 else 1.0 - 2.0 * (x - 0.5)
    for p in (1.5, 2.0, 2.5):
        for label, hfn, B in [
            ("tent h(0)=0 peak at 0.5, B=3.5", poly_h0_zero, 3.5),
            ("ramp+drop h(0)=0.6, B=4.0", poly_h0_pos, 4.0),
            ("wholly pos B=1, h(x)=x", lambda x: x, 1.0),
        ]:
            N_l, D_l = solve_half_general_eigs(hfn, p, B, lam_max=250.0, rtol=1e-8)
            rat = D_l / N_l
            print(f"  p={p:.1f}, {label:32s}: D/N={rat:8.5f} < {C_p[p]:.5f}")
            assert rat < C_p[p]

    print("\n4. EXTREME SLOPE ASYMMETRY b_L << b_R AT p=2 (P1-FEM N=320)")
    for bL, bR in [(0.5, 30.0), (1.0, 60.0), (2.0, 100.0), (10.0, 50.0)]:
        wfn = lambda x, bL=bL, bR=bR: 1.0 - (bL * (-x) if x < 0 else bR * x)
        lams, _, _ = fem_p2_eigs(wfn, -1.0, 1.0, "D", "D", N=320)
        rat = lams[1] / lams[0]
        print(f"  bL={bL:4.1f}, bR={bR:5.1f}: lam1={lams[0]:9.4f}, lam2={lams[1]:10.4f}, ratio={rat:8.5f} < {C_2:.5f}")
        assert rat < C_2

    print("\n5. NON-CONCAVE STEP WEIGHTS EXCEED C_p (p=2.0 AND p=3.0)")
    for p in (2.0, 3.0):
        a = 0.04
        eps = a ** 2
        w_step = lambda x, a=a, eps=eps: 1.0 if abs(x) < a else -eps
        l1, l2 = solve_full_interval_eigs(w_step, p, lam_min=1.0, lam_max=100.0 * (1.0 / a) ** p, rtol=1e-8, max_step=0.004)
        rat = l2 / l1
        print(f"  p={p:.1f}, step a={a}, eps=a^2: lam1={l1:9.4f}, lam2={l2:10.4f}, ratio={rat:10.4f} >> C_p={C_p[p]:.4f}")
        assert rat > 2.0 * C_p[p]

    print("\nALL BOUNDARY SCAN CHECKS PASS")


if __name__ == "__main__":
    main()
