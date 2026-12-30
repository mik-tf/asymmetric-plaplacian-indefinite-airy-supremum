#!/usr/bin/env python3
"""Draw the three Annals-style figures into ../figures as PDF and PNG.
Zero scipy dependency; safe under python3 -IB.
"""
import math
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import mpmath as mp
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_plap_airy_supremum import (
    exact_asym_tent_p2_mp,
    exact_p2_airy_constant,
    fem_p2_eigs,
    solve_full_interval_eigs,
    solve_half_affine_eigenvalue,
    solve_half_affine_mode_details,
)

OUT = Path(__file__).resolve().parent.parent / "figures"
OUT.mkdir(parents=True, exist_ok=True)

BLUE, ORANGE, GREEN, GREY = "#0072B2", "#D55E00", "#009E73", "#555555"
plt.rcParams.update({
    "font.family": "serif",
    "mathtext.fontset": "cm",
    "font.size": 9.5,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "legend.frameon": False,
    "pdf.fonttype": 42,
})


def save(fig, name: str):
    for ext in ("pdf", "png"):
        meta = {"CreationDate": None} if ext == "pdf" else None
        fig.savefig(OUT / f"{name}.{ext}", dpi=220, bbox_inches="tight", metadata=meta)
    plt.close(fig)


def fig1_asym_plap_supremum(c2: float):
    """Left: p=2 symmetric/tilted tents and off-center quadratic vs b. Right: C_p vs p."""
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(7.3, 3.1))

    bs = np.array([1.2, 2.0, 3.5, 5.0, 8.0, 12.0, 16.0, 20.0])
    r_sym = [float(exact_asym_tent_p2_mp(float(b), float(b))[2]) for b in bs]
    r_tilt = [float(exact_asym_tent_p2_mp(float(b) + 0.35, float(b) - 0.35)[2]) for b in bs]
    r_quad = []
    for b in bs:
        lams, _, _ = fem_p2_eigs(lambda x, b=b: 1.0 - float(b) * (x - 0.15) ** 2, -1.0, 1.0, "D", "D", N=400)
        r_quad.append(lams[1] / lams[0])

    ax.axhline(c2, color="black", lw=1.1, ls="--", label=r"$C_2 = (|a_1|/|a_1'|)^3$")
    ax.axhline(9.0, color=GREY, lw=0.95, ls=":", label=r"reference level $9$")
    ax.plot(bs, r_sym, color=BLUE, lw=1.7, label=r"tent $1 - b|x|$")
    ax.plot(bs, r_tilt, color=GREEN, lw=1.55, ls="-.", label=r"tilted $1 - b|x| + 0.35x$")
    ax.plot(bs, r_quad, color=ORANGE, lw=1.5, ls=":", label=r"asym quad $1 - b(x-0.15)^2$")
    ax.annotate(
        r"$C_2 \approx 12.0875$",
        xy=(14.5, c2),
        xytext=(8.2, 12.85),
        fontsize=8.2,
        arrowprops={"arrowstyle": "->", "color": "black", "lw": 0.85},
    )
    ax.set(
        xlim=(1.0, 20.5),
        ylim=(5.2, 13.7),
        xlabel=r"steepness parameter $b$",
        ylabel=r"eigenvalue ratio $\lambda_2^+ / \lambda_1^+$",
    )
    ax.legend(loc="lower right", fontsize=7.6)

    ps = [1.4, 1.6, 1.8, 2.0, 2.25, 2.5, 2.75, 3.0]
    c_p_vals = []
    r_asym_tents = []
    r_asym_quads = []
    for p in ps:
        n_inf = solve_half_affine_eigenvalue(p, "N", B=16.0, lam_max=150.0, rtol=1e-9)
        d_inf = solve_half_affine_eigenvalue(p, "D", B=16.0, lam_max=200.0, rtol=1e-9)
        c_p_vals.append(d_inf / n_inf)
        l1_t, l2_t = solve_full_interval_eigs(
            lambda x: 1.0 - (2.0 * (-x) if x < 0 else 8.0 * x),
            p, lam_min=0.05, lam_max=50.0 * (8.0 ** p), rtol=1e-8, max_step=0.015,
        )
        r_asym_tents.append(l2_t / l1_t)
        l1_q, l2_q = solve_full_interval_eigs(
            lambda x: 1.0 - 5.0 * (x - 0.15) ** 2,
            p, lam_min=0.05, lam_max=50.0 * (5.0 ** p), rtol=1e-8, max_step=0.015,
        )
        r_asym_quads.append(l2_q / l1_q)

    bx.semilogy(ps, c_p_vals, color=BLUE, lw=1.7, marker="o", ms=3.5, label=r"universal ceiling $C_p$")
    bx.semilogy(ps, r_asym_tents, color=GREEN, lw=1.55, ls="-.", marker="s", ms=3.2, label=r"asym tent ($b_L=2, b_R=8$)")
    bx.semilogy(ps, r_asym_quads, color=ORANGE, lw=1.5, ls=":", marker="^", ms=3.2, label=r"asym quad $1 - 5(x-0.15)^2$")
    bx.annotate(
        r"$p=2$: $C_2 \approx 12.09$",
        xy=(2.0, c2),
        xytext=(1.42, 42.0),
        fontsize=8.0,
        arrowprops={"arrowstyle": "->", "color": BLUE, "lw": 0.85},
    )
    bx.set(
        xlim=(1.35, 3.05),
        ylim=(2.5, 160.0),
        xlabel=r"exponent $p$",
        ylabel=r"eigenvalue ratio $\lambda_{2,p}^+ / \lambda_{1,p}^+$",
    )
    bx.legend(loc="upper left", fontsize=7.6)

    fig.tight_layout(w_pad=2.2)
    save(fig, "fig1_asym_plap_supremum")


def fig2_riccati_wall_gain():
    """Left: Riccati flux difference Z_u - Z_n on [0, B]. Right: finite-wall gain d_B log(D/N)."""
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(7.3, 3.1))

    B_show = 2.4
    for p, col, ls in [(1.5, GREEN, "-."), (2.0, BLUE, "-"), (2.5, ORANGE, "--")]:
        _, _, ts_n, y_n, ph_n = solve_half_affine_mode_details(p, "N", B_show, rtol=1e-9)
        _, _, ts_u, y_u, ph_u = solve_half_affine_mode_details(p, "D", B_show, rtol=1e-9)
        xs = np.linspace(0.22, B_show - 0.08, 220)
        yn_i = np.interp(xs, ts_n, y_n)
        phn_i = np.interp(xs, ts_n, ph_n)
        yu_i = np.interp(xs, ts_u, y_u)
        phu_i = np.interp(xs, ts_u, ph_u)
        zn = phn_i / (np.abs(yn_i) ** (p - 1.0))
        zu = phu_i / (np.abs(yu_i) ** (p - 1.0))
        diff = np.clip(zu - zn, -8.0, 12.0)
        ax.plot(xs, diff, color=col, lw=1.6, ls=ls, label=rf"$p = {p:.1f}$")

    ax.axvspan(0.22, 1.0, color=BLUE, alpha=0.07)
    ax.axvspan(1.0, B_show - 0.08, color=ORANGE, alpha=0.07)
    ax.axvline(1.0, color=GREY, lw=0.9, ls=":")
    ax.axhline(0.0, color="black", lw=0.8)
    ax.annotate(
        r"turning point $x = 1$",
        xy=(1.0, -0.5),
        xytext=(1.18, 4.2),
        fontsize=8.0,
        arrowprops={"arrowstyle": "->", "color": GREY, "lw": 0.85},
    )
    ax.set(
        xlim=(0.22, B_show - 0.08),
        ylim=(-6.0, 10.5),
        xlabel=r"normalized coordinate $x$",
        ylabel=r"flux difference $Z_u(x) - Z_n(x)$",
    )
    ax.legend(loc="upper right", fontsize=8.0)

    Bs = np.linspace(1.25, 3.0, 10)
    for p, col, ls in [(1.5, GREEN, "-."), (2.0, BLUE, "-"), (2.5, ORANGE, "--")]:
        gains_form = []
        gains_fd = []
        for B in Bs:
            N_l, npB, _, _, _ = solve_half_affine_mode_details(p, "N", float(B), rtol=1e-9)
            D_l, upB, _, _, _ = solve_half_affine_mode_details(p, "D", float(B), rtol=1e-9)
            gains_form.append((p - 1.0) * (abs(npB) ** p / N_l - abs(upB) ** p / D_l))
            eps = 3e-3
            Np = solve_half_affine_eigenvalue(p, "N", float(B) + eps, rtol=1e-9)
            Nm = solve_half_affine_eigenvalue(p, "N", float(B) - eps, rtol=1e-9)
            Dp = solve_half_affine_eigenvalue(p, "D", float(B) + eps, rtol=1e-9)
            Dm = solve_half_affine_eigenvalue(p, "D", float(B) - eps, rtol=1e-9)
            gains_fd.append((math.log(Dp / Np) - math.log(Dm / Nm)) / (2.0 * eps))
        bx.plot(Bs, gains_form, color=col, lw=1.6, ls=ls, label=rf"$p = {p:.1f}$ formula")
        bx.plot(Bs[::2], gains_fd[::2], "o", color=col, mfc="none", ms=4.5)

    bx.axhline(0.0, color="black", lw=0.8)
    bx.set(
        xlim=(1.2, 3.05),
        ylim=(0.0, 0.92),
        xlabel=r"wall position $B$",
        ylabel=r"$\partial_B \log(D/N) > 0$",
    )
    bx.legend(loc="upper right", fontsize=7.8)

    fig.tight_layout(w_pad=2.2)
    save(fig, "fig2_riccati_wall_gain")


def fig3_asymmetric_landscape():
    """Left: asymmetric concave weights & interior zero z of u_2. Right: normalized ratio vs b_R/b_L."""
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(7.3, 3.1))

    xs = np.linspace(-1.0, 1.0, 401)
    weights = [
        (r"asym tent ($1.5, 6.0$)", lambda x: 1.0 - (1.5 * (-x) if x < 0 else 6.0 * x), BLUE, "-"),
        (r"tilted $1 - 4|x| + 0.6x$", lambda x: 1.0 - 4.0 * abs(x) + 0.6 * x, GREEN, "-."),
        (r"quad $1 - 3(x-0.2)^2$", lambda x: 1.0 - 3.0 * (x - 0.2) ** 2, ORANGE, ":"),
        (r"single-crossing $0.2 + x$", lambda x: 0.2 + x, GREY, "--"),
    ]
    for label, wfn, col, ls in weights:
        ys = np.array([wfn(float(x)) for x in xs])
        ax.plot(xs, ys, color=col, lw=1.55, ls=ls, label=label)
        _, modes, xm = fem_p2_eigs(wfn, -1.0, 1.0, "D", "D", N=300)
        u2 = modes[1]
        i_max, i_min = int(np.argmax(u2)), int(np.argmin(u2))
        i_lo, i_hi = min(i_max, i_min), max(i_max, i_min)
        sub = u2[i_lo:i_hi + 1]
        zc_idx = i_lo + int(np.where(sub[:-1] * sub[1:] <= 0)[0][0])
        t_f = u2[zc_idx] / (u2[zc_idx] - u2[zc_idx + 1])
        z = float(xm[zc_idx] + t_f * (xm[zc_idx + 1] - xm[zc_idx]))
        ax.plot([z], [wfn(z)], "o", color=col, ms=4.5, zorder=5)

    ax.axhline(0.0, color="black", lw=0.8)
    ax.annotate(
        r"dots: nodes $z$ ($w(z) > 0$)",
        xy=(-0.17, 0.76),
        xytext=(-0.95, 1.22),
        fontsize=7.8,
        arrowprops={"arrowstyle": "->", "color": GREY, "lw": 0.85},
    )
    ax.set(
        xlim=(-1.0, 1.0),
        ylim=(-5.3, 1.65),
        xlabel=r"coordinate $x$",
        ylabel=r"concave weight $w(x)$",
    )
    ax.legend(loc="lower left", fontsize=7.3)

    ratios_lr = np.array([1.0, 1.5, 2.0, 3.0, 5.0, 8.0, 12.0])
    bL = 4.0
    for p, col, ls in [(1.5, GREEN, "-."), (2.0, BLUE, "-"), (2.5, ORANGE, "--")]:
        n_inf = solve_half_affine_eigenvalue(p, "N", B=16.0, lam_max=150.0, rtol=1e-9)
        d_inf = solve_half_affine_eigenvalue(p, "D", B=16.0, lam_max=200.0, rtol=1e-9)
        cp = d_inf / n_inf
        norm_vals = []
        for r_asym in ratios_lr:
            bR = bL * float(r_asym)
            wfn = lambda x, bL=bL, bR=bR: 1.0 - (bL * (-x) if x < 0 else bR * x)
            l1, l2 = solve_full_interval_eigs(
                wfn, p, lam_min=0.05, lam_max=60.0 * (bR ** p), rtol=1e-8, max_step=min(0.02, 0.3 / bR)
            )
            norm_vals.append((l2 / l1) / cp)
        bx.plot(ratios_lr, norm_vals, color=col, lw=1.6, ls=ls, marker="o", ms=3.3, label=rf"$p = {p:.1f}$")

    bx.axhline(1.0, color="black", lw=1.05, ls="--", label=r"normalized ceiling $1$")
    bx.set(
        xlim=(0.8, 12.3),
        ylim=(0.55, 1.04),
        xlabel=r"asymmetry ratio $b_R / b_L$ ($b_L = 4$)",
        ylabel=r"normalized ratio $(\lambda_{2,p}^+/\lambda_{1,p}^+) / C_p$",
    )
    bx.legend(loc="lower left", fontsize=7.8)

    fig.tight_layout(w_pad=2.2)
    save(fig, "fig3_asymmetric_landscape")


def main():
    _, _, c2_mp = exact_p2_airy_constant()
    c2 = float(c2_mp)
    fig1_asym_plap_supremum(c2)
    fig2_riccati_wall_gain()
    fig3_asymmetric_landscape()
    print("Generated 3 figures in", OUT)


if __name__ == "__main__":
    main()
