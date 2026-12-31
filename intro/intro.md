---
title: "Turning points without symmetry: an introduction to sharp concave p-Airy eigenvalue ratios"
description: "A plain-language introduction to the paper: how any continuous concave weight on [-1, 1] positive somewhere, even without reflection symmetry, keeps the ratio of the first two positive p-Laplacian eigenvalues strictly below the p-Airy supremum."
author: "Michaël Perreault"
date: "2026-12-31"
format: "article"
mainfont: "Latin Modern Roman"
mainfontoptions: "SmallCapsFont=Latin Modern Roman Caps"
sansfont: "Latin Modern Sans"
monofont: "Latin Modern Mono"
greekfont: "cmunrm.otf"
greekfontoptions: "BoldFont=cmunbx.otf,ItalicFont=cmunti.otf,BoldItalicFont=cmunbi.otf"
toc: false
header_footer_policy: "all"
footer: "© 2026 Michaël Perreault · CC BY 4.0"
pageof: true
date_footer: "YYYY-MM-DD"
header-includes:
  - \usepackage{float}
  - \floatplacement{figure}{H}
header_title: "Turning points without symmetry: p-Airy ratios"
---

**Abstract.** A stretched string pinned at both ends vibrates in pure modes whose frequencies depend on the local weight along the span. When the weight is uniform and positive, the ratio of the second eigenvalue to the first is 4. If the weight turns negative near the ends, creating an indefinite Sturm-Liouville problem, the negative wings lift the fundamental mode differently from the second mode and allow the ratio to climb above 4. What happens if we replace the linear string by a nonlinear $p$-Laplacian ($1 < p < \infty$) and drop all reflection symmetry, requiring only that the continuous weight be concave and somewhere positive? Even without symmetry, concavity caps the ratio of the first two positive eigenvalues strictly below a universal $p$-Airy ceiling ($12.087474\dots$ at $p = 2$), a ceiling approached by steep linear tents and asymmetric tilted tents, whereas non-concave step weights can push the ratio to infinity. It accompanies the research paper that contains the complete proofs.

**Keywords.** $p$-Laplacian; indefinite Sturm-Liouville problem; asymmetric concave weight; eigenvalue ratio; $p$-Airy function; turning point.

*Version 1.0.1, 2026-12-31. DOI: [10.5281/zenodo.25822297](https://doi.org/10.5281/zenodo.25822297). This text is licensed under CC BY 4.0.*

# From symmetric strings to asymmetric p-Laplacian weights {#sec.intro}

Think of a vibrating string across $[-1, 1]$ with pinned ends $u(-1) = u(1) = 0$. Its linear modes satisfy $-u'' = \lambda w(x) u$, and its nonlinear $p$-Laplacian generalization replaces $-u''$ by $-(|u'|^{p-2} u')'$ for $1 < p < \infty$. At $p = 2$, when $w(x)$ is positive and concave, the classical Dirichlet bound keeps the ratio of the first two eigenvalues bounded below by $4$ [Hua99]. Once $w(x)$ is allowed to change sign, however, solutions switch from oscillating where $w > 0$ to non-oscillatory convex or concave profiles where $w < 0$ [AM87; ACM02].

Earlier analyses of sign-changing weights relied heavily on even symmetry $w(-x) = w(x)$, which splits $[-1, 1]$ cleanly at $x = 0$ into a Neumann-Dirichlet problem for the ground mode and a Dirichlet-Dirichlet problem for the second mode. Without symmetry, $x = 0$ need not be a node of the second mode or a peak of the first, and reflecting half of an asymmetric concave weight across a node can violate concavity.

# How nodal cutting and Riccati flux tame asymmetry {#sec.cut}

The key is to split the interval $[-1, 1]$ at the unique interior zero $z$ of the second positive eigenfunction $u_2$. Because $w$ is concave and both halves $(-1, z)$ and $(z, 1)$ must carry positive weighted $p$-mass for $u_2$ to oscillate, $z$ always sits strictly inside the positive core where $w(z) > 0$. The second eigenvalue $\lambda_{2,p}^+(w)$ matches the Dirichlet-Dirichlet principal value on both halves, while integrating the ground-state energy against the signed weighted mass on each side bounds $\lambda_{1,p}^+(w)$ from below by the smaller of the two Neumann-Dirichlet values. This reduces the global asymmetric ratio to a one-sided problem on an enlarged half-class of concave weights.

![Left: four asymmetric concave weights on $-1 \le x \le 1$ with marked interior zeros $z$ of $u_2$ at $p = 2$, each lying strictly inside the positive region $w(z) > 0$. Right: normalized eigenvalue ratio $(\lambda_{2,p}^+/\lambda_{1,p}^+)/C_p$ versus slope asymmetry ratio $b_R/b_L$ ($b_L = 4$) across $p \in \{1.5, 2.0, 2.5\}$, remaining strictly below the normalized ceiling $1$.](../figures/fig3_asymmetric_landscape.png){width=94%}

<!-- audio-description
Figure 1 has two panels. Left panel shows four asymmetric concave weights on [-1, 1] (asymmetric tent with slopes 1.5 and 6.0 in solid blue, tilted tent 1 - 4|x| + 0.6x in dash-dotted green, off-center quadratic 1 - 3(x - 0.2)^2 in dotted orange, and single-crossing linear 0.2 + x in dashed gray), with circular markers locating the interior zero z of u_2 inside w(z) > 0 for every curve. Right panel plots asymmetry ratio b_R/b_L from 1 to 12 against normalized eigenvalue ratio (lambda_2,p+/lambda_1,p+)/C_p for p = 1.5, 2.0, and 2.5; all three curves remain strictly below the horizontal dashed ceiling at 1.
-->

Figure 1 shows this mechanism in action: even under strong slope asymmetry, the interior zero $z$ stays inside the positive core and the eigenvalue ratio stays strictly below the normalized $p$-Airy ceiling $C_p$. On the enlarged one-sided class (which admits infinite profiles and steep singular walls), intercept and slope perturbations create moment conditions for $f = n^p - u^p$, while the nonlinear Riccati flux difference $Z_u - Z_n$ reverses at a single core turning point and stays negative across the negative wing. Those two facts force $f$ into a $+,-,+$ pattern that eliminates every curved weight by secant comparison, leaving only the straight line $1 - x$. Finally, pushing the wall position $B$ outward strictly increases the ratio, driving any maximizer to the half-line $p$-Airy equation $(|Y'|^{p-2} Y')' = t |Y|^{p-2} Y$ with universal supremum $(|a_{1,p}|/|a'_{1,p}|)^{p+1}$ ($12.087474\dots$ at $p = 2$), where $a'_{1,p} < 0$ and $a_{1,p} < a'_{1,p}$ are the first stationary point and first zero (moving left from $t = 0$) of its nontrivial decaying solution ($Y = \mathrm{Ai}$ at $p = 2$).

# Scope {#sec.scope}

The theorems prove strict inequality $\lambda_{2,p}^+(w)/\lambda_{1,p}^+(w) < (|a_{1,p}|/|a'_{1,p}|)^{p+1}$ (with $a_{1,p} < a'_{1,p} < 0$ as above) for all $1 < p < \infty$ and every continuous concave weight on $[-1, 1]$ with $\max w > 0$, asymptotic sharpness along steep tents and small asymmetric tilts, and blowup when concavity is dropped for step weights with $\epsilon = o(a)$. Non-Dirichlet boundary conditions, higher eigenvalue ratios, and higher-dimensional domains lie outside the scope of this work.

# How the work is checked {#sec.check}

The proofs of the main theorems are presented in full in the accompanying research paper, while seven core structural lemmas of the symmetry-free $1 < p < \infty$ argument (the signed-mass floor, half-ratio gluing, measure-space one-crossing obstruction, secant defect rigidity, Riccati flux antitonicity, tail-energy monotonicity, and nonlinear wall-extension positivity) are formalized in Lean 4 (`lean/AsymPLapAiry/Core.lean`, with zero `sorry`, standard axioms only, `leanchecker` kernel replay, and statement placeholders in `lean/Challenge.lean`). Pure-Python scripts in `code/` independently check high-precision Airy roots, adaptive Dormand-Prince $p$-Airy shooting across $p \in [1.5, 4.0]$, finite-wall derivative identities, asymmetric cut-and-glue bounds, and adversarial boundary scans.

# Acknowledgements {#sec.ack .unnumbered}

We are grateful to A. Anane, O. Chakrone, and M. Moussa, whose indefinite nodal theory in *Spectrum of one dimensional p-Laplacian Operator with indefinite weight*, Electron. J. Qual. Theory Differ. Equ. **17** [ACM02], and to Min-Jei Huang, whose eigenvalue-ratio analysis in *On the eigenvalue ratio for vibrating strings*, Proc. Amer. Math. Soc. **127** [Hua99], led us to the asymmetric nonlinear concave problem on which the paper is built.

# Use of AI {#sec.ai .unnumbered}

Gemini (Google), ChatGPT (OpenAI), Grok (xAI) and Qwen (Alibaba) were used in December 2026, under the author's direction, for drafting, figures and checks.

# Read the research paper {#sec.read .unnumbered}

*Sharp Concave p-Airy Supremum Without Symmetry for Indefinite Sturm-Liouville Weights*, Michaël Perreault. Research paper, version 1.0, 2026-12-30 (in the same archive as this text). It contains the full statements, proofs, Lean 4 formalization, verification scripts, and figures.

# References {#sec.refs .unnumbered}

- **[ACM02]** A. Anane, O. Chakrone, M. Moussa, *Spectrum of one dimensional p-Laplacian Operator with indefinite weight*, Electron. J. Qual. Theory Differ. Equ. **2002**, no. 17, 1-11.
- **[AM87]** F. V. Atkinson, A. B. Mingarelli, *Asymptotics of the number of zeros and of the eigenvalues of general weighted Sturm-Liouville problems*, J. Reine Angew. Math. **375/376** (1987), 380-393.
- **[Hua99]** M.-J. Huang, *On the eigenvalue ratio for vibrating strings*, Proc. Amer. Math. Soc. **127** (1999), no. 6, 1805-1813, doi:10.1090/S0002-9939-99-05015-7.
