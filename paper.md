---
title: "Sharp Concave p-Airy Supremum Without Symmetry for Indefinite Sturm-Liouville Weights"
description: "For any p in (1, infinity) and any continuous, possibly asymmetric concave weight on [-1, 1] positive somewhere, the ratio of the first two positive Dirichlet p-Laplacian eigenvalues lies strictly below the p-Airy supremum (|a_{1,p}|/|a'_{1,p}|)^{p+1}, approached by steep linear tents and asymmetric tilts."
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
header_title: "Asymmetric concave p-Airy supremum"
---

Michaël Perreault, ORCID 0009-0003-0017-7658, Independent researcher.

**Abstract.** Consider the one-dimensional indefinite $p$-Laplacian Dirichlet Sturm-Liouville problem $-(|u'|^{p-2}u')' = \lambda w(x)|u|^{p-2}u$ on $(-1, 1)$ with $u(\pm 1) = 0$, where $1 < p < \infty$ and $w \in C([-1, 1])$ is concave (not necessarily even) with $\max_{[-1, 1]} w > 0$. Ordering the positive eigenvalues as $0 < \lambda_{1,p}^+(w) < \lambda_{2,p}^+(w) < \dots$, we prove the sharp strict universal bound $\lambda_{2,p}^+(w) / \lambda_{1,p}^+(w) < (|a_{1,p}| / |a'_{1,p}|)^{p+1}$ ($= 12.087474040854\dots$ at $p = 2$), where $a'_{1,p} < 0$ and $a_{1,p} < a'_{1,p}$ are the first stationary point and first zero (moving left from $t = 0$) of the recessive $p$-Airy solution $(|Y'|^{p-2}Y')' = t |Y|^{p-2} Y$ decaying as $t \to +\infty$. Equality never holds on $[-1, 1]$, while steep tents $w_b(x) = 1 - b|x|$ and asymmetric tilts $w_b(x) + \varepsilon_b x$ ($\varepsilon_b = o(b)$) exhaust the supremum as $b \to \infty$. The symmetry-free proof cuts at the unique interior zero of $u_2$, bounds $\lambda_{1,p}^+$ from below by a signed-mass floor across both half-pieces, closes an enlarged one-sided concave cone permitting infinite and singular walls, turns intercept and slope stationarity into $+,-,+$ Riccati flux constraints, kills curved weights by secant rigidity, and eliminates finite affine walls via $\partial_B \log(D/N) > 0$ at any maximizer. Without concavity, step weights with $\epsilon = o(a)$ send $\lambda_{2,p}^+/\lambda_{1,p}^+ \to \infty$.

**Keywords.** $p$-Laplacian, indefinite Sturm-Liouville problem, asymmetric concave weight, eigenvalue ratio, $p$-Airy equation, Riccati flux, variational optimization.

**MSC 2020.** 34L15 (primary); 34B24, 34L40, 47J10 (secondary).

*Version 1.0.1, 2026-12-31. DOI: [10.5281/zenodo.25822297](https://doi.org/10.5281/zenodo.25822297). Research paper. The text is licensed under CC BY 4.0; the accompanying code is MIT-licensed.*

```{=latex}
\newtheorem{proposition}[theorem]{Proposition}
\theoremstyle{remark}
\newtheorem{remark}[theorem]{Remark}
```

# Introduction {#sec.intro}

## Problem and main results {#sec.problem}

Consider the one-dimensional indefinite $p$-Laplacian Dirichlet eigenvalue problem on $(-1, 1)$,
$$-\bigl(|u'|^{p-2} u'\bigr)' = \lambda w(x) |u|^{p-2} u \quad \text{on } (-1, 1), \qquad u(-1) = u(1) = 0, \tag{1}$$
where $1 < p < \infty$ and the weight $w \in C([-1, 1])$ is concave (not necessarily even) with $\max_{[-1, 1]} w > 0$, either sign-changing or nonnegative. For $p \neq 2$, the indefinite $p$-Laplacian nodal theory of Anane, Chakrone, and Moussa [ACM02, Theorem 1, Corollary 1, and Lemma 3] (covering bounded weights positive on a set of positive measure, doubling the excluded unit weight $w \equiv 1$ to $w \equiv 2$ since constant $1/2$ is admitted directly and doubling rescales eigenvalues, together with the principal-eigenvalue uniqueness of Cuesta [Cue01] and Sturm-Liouville theory of Binding and Drábek [BD03]) shows that the positive eigenvalues of (1) form a discrete, strictly increasing sequence of simple eigenvalues
$$0 < \lambda_{1,p}^+(w) < \lambda_{2,p}^+(w) < \lambda_{3,p}^+(w) < \dots \to +\infty,$$
and any eigenfunction $u_k$ associated with $\lambda_{k,p}^+(w)$ possesses exactly $k - 1$ simple zeros inside $(-1, 1)$; for $p = 2$, Lemma \ref{lem:cut} establishes the same spectral ordering, simplicity, and single interior zero of $u_2$ directly for bounded weights positive on an open interval (including both continuous concave weights and the piecewise-constant step weights of Theorem \ref{thm:sharp}(2)). This paper establishes the exact sharp upper bound across all continuous (possibly asymmetric) concave weights with $\max_{[-1, 1]} w > 0$ for every $1 < p < \infty$.

For definite problems with nonnegative weights or potentials, classical eigenvalue ratio bounds yield contrasting comparisons: at $p = 2$, Min-Jei Huang [Hua99, Theorem 4.1] proved $\lambda_2/\lambda_1 \ge 4$ for fixed Dirichlet strings with nonnegative concave densities (and upper bounds for symmetric single-well densities in Theorem 3.1), while Ashbaugh and Benguria [AB89] and Huang and Law [HL96] obtained sharp ratio bounds for nonnegative potentials and definite Sturm-Liouville systems using modified Prüfer phase arguments. In the nonlinear setting $1 < p < \infty$, Ahrami, El Allali, and Ounejma [AEO25] studied eigenvalue ratio minimization for definite $p$-Laplacian weights under Robin boundary conditions. Once $w$ is allowed to change sign, however, negative wings alter the balance between the first two modes and can push $\lambda_{2,p}^+(w)/\lambda_{1,p}^+(w)$ far above definite values.

```{=latex}
\begin{theorem}[Sharp asymmetric concave $p$-Airy supremum]\label{thm:main}
```

Let $1 < p < \infty$, and let $w \in C([-1, 1])$ be concave (not necessarily even) with $\max_{[-1, 1]} w > 0$ (whether sign-changing or nonnegative). Then the first two positive Dirichlet eigenvalues of (1) satisfy the strict universal bound
$$\frac{\lambda_{2,p}^+(w)}{\lambda_{1,p}^+(w)} < \left(\frac{|a_{1,p}|}{|a'_{1,p}|}\right)^{p+1}, \tag{2}$$
where $a'_{1,p} < 0$ and $a_{1,p} < a'_{1,p}$ are the first stationary point and first zero (moving left from $t = 0$) of any nontrivial decaying solution $Y(t)$ of the $p$-Airy equation
$$\bigl(|Y'|^{p-2} Y'\bigr)' = t |Y|^{p-2} Y \quad \text{on } \mathbb{R}, \qquad \lim_{t \to +\infty} Y(t) = 0.$$
At $p = 2$, $Y$ is a nonzero scalar multiple of $\mathrm{Ai}$ ([OLBC10, Section 9.9]) and $(|a_{1,2}|/|a'_{1,2}|)^3 = (|a_1|/|a_1'|)^3 = 12.0874740408540777\dots$ (rounded to sixteen decimal places).

```{=latex}
\end{theorem}
```

<!-- statement
id: thm.main
label: PROVED
-->

In the symmetric linear case $p = 2$, the even-odd parity decomposition splits $[-1, 1]$ at $x = 0$ and allows the first two eigenvalues to be read directly from Neumann-Dirichlet (`ND`) and Dirichlet-Dirichlet (`DD`) problems on $[0, 1]$. Without evenness, $x = 0$ need not be either a node of $u_2$ or a stationary point of $u_1$, and reflecting an asymmetric half-interval across a node need not preserve concavity. Theorem \ref{thm:main} overcomes this without symmetry by decoupling the two sides of the interior zero $z$ of $u_2$ through a signed-mass energy floor and proving the universal ratio bound independently on an enlarged one-sided concave half-class.

```{=latex}
\begin{theorem}[Sharpness, asymmetric exhaustion, and necessity of concavity]\label{thm:sharp}
```

Let $1 < p < \infty$ and write $C_p := (|a_{1,p}| / |a'_{1,p}|)^{p+1}$.
1. *Strictness and exhaustion.* Equality never occurs in (2) for any continuous concave weight $w$ on $[-1, 1]$ with $\max_{[-1, 1]} w > 0$. The constant $C_p$ is sharp: the linear tent family $w_b(x) = 1 - b|x|$ satisfies
   $$\lim_{b \to \infty} \frac{\lambda_{2,p}^+(w_b)}{\lambda_{1,p}^+(w_b)} = C_p,$$
   and for every tilt sequence $\varepsilon_b \neq 0$ with $\varepsilon_b = o(b)$ as $b \to \infty$, the genuinely asymmetric weights $w_{b,\varepsilon_b}(x) = 1 - b|x| + \varepsilon_b x$ also satisfy $\lim_{b \to \infty} \lambda_{2,p}^+(w_{b,\varepsilon_b}) / \lambda_{1,p}^+(w_{b,\varepsilon_b}) = C_p$.
2. *Necessity of concavity.* For $0 < a < 1$ and $\epsilon > 0$, set $w_{a,\epsilon}(x) = 1$ on $|x| < a$ and $w_{a,\epsilon}(x) = -\epsilon$ on $a \le |x| \le 1$. Whenever $\epsilon = o(a)$ as $a \to 0^+$, $\lambda_{1,p}^+(w_{a,\epsilon}) \le (1 + o(1))/a$ while $\lambda_{2,p}^+(w_{a,\epsilon}) \ge (\pi_p / (2a))^p$ (where $\pi_p = 2\pi(p-1)^{1/p}/(p\sin(\pi/p))$), so $\lambda_{2,p}^+(w_{a,\epsilon})/\lambda_{1,p}^+(w_{a,\epsilon}) \to +\infty$ as $a \to 0^+$. Moreover, for each $\epsilon = \epsilon(a) = o(a)$, there exists $\delta = \delta(a) \in (0, a)$ such that the continuous piecewise-linear smoothing $w_{a,\epsilon,\delta} \in C([-1, 1])$ equal to $w_{a,\epsilon}$ outside $(-a, -a+\delta) \cup (a-\delta, a)$ preserves divergence to $+\infty$.

```{=latex}
\end{theorem}
```

<!-- statement
id: thm.sharp
label: PROVED
-->

Figure \ref{fig:supremum} illustrates the asymptotic convergence of symmetric and tilted linear tents toward $C_2 \approx 12.0875$ at $p = 2$ (alongside off-center quadratics numerically observed near $9$), together with the nonlinear $p$-Airy ceiling $C_p$ dominating asymmetric tents and quadratics across $p \in [1.4, 3.0]$.

![Left: eigenvalue ratio $\lambda_2^+/\lambda_1^+$ at $p = 2$ versus steepness $b$ for symmetric tents $1 - b|x|$ and genuinely asymmetric tilted tents $1 - b|x| + 0.35x$ approaching $C_2 = (|a_1|/|a_1'|)^3 \approx 12.0875$, compared with off-center quadratics $1 - b(x-0.15)^2$ near the reference level $9$. Right: universal $p$-Airy ceiling $C_p = (|a_{1,p}|/|a'_{1,p}|)^{p+1}$ (logarithmic vertical axis) above asymmetric tents ($b_L = 2, b_R = 8$) and off-center quadratics $1 - 5(x-0.15)^2$ across $1.4 \le p \le 3.0$.\label{fig:supremum}](figures/fig1_asym_plap_supremum.png){width=94%}

<!-- audio-description
Figure 1 has two panels. Left panel plots steepness b from 1.0 to 20.5 on the horizontal axis against eigenvalue ratio lambda_2+/lambda_1+ from 5.2 to 13.7 on the vertical axis at p = 2. Solid blue (tent 1 - b|x|) and dash-dotted green (tilted tent 1 - b|x| + 0.35x) curves rise monotonically toward the black dashed horizontal ceiling C_2 = 12.0875, while dotted orange (asymmetric quadratic 1 - b(x - 0.15)^2) stays lower toward the dotted gray reference line 9. Right panel plots exponent p from 1.35 to 3.05 against eigenvalue ratio on a logarithmic vertical scale from 2.5 to 160. The solid blue curve for the universal ceiling C_p rises steeply from below 5 near p = 1.4 through 12.09 at p = 2.0 to over 100 at p = 3.0, staying strictly above the dash-dotted green asymmetric tent (b_L = 2, b_R = 8) and dotted orange off-center quadratic curves across the full range.
-->

The gap below $C_p$ in both panels illustrates Theorem \ref{thm:sharp}(1): every finite-domain concave weight remains strictly below $C_p$, while steep symmetric and tilted tents approach the infinite-wall $p$-Airy limit as $b \to \infty$.

## Prior art and eight-step proof architecture {#sec.prior}

Indefinite Sturm-Liouville operators and their nonlinear $p$-Laplacian generalizations have an extensive spectral theory. For $p = 2$, Atkinson and Mingarelli [AM87] established high-eigenvalue Weyl asymptotics, and Binding and Volkmer [BV96] studied two-parameter eigencurves $(\lambda, \mu)$ for indefinite weights. For $1 < p < \infty$, Cuesta [Cue01] proved simplicity and monotonicity of the principal positive eigenvalue, Anane, Chakrone, and Moussa [ACM02] established the complete positive and negative nodal sequence with $k - 1$ simple zeros for the $k$-th eigenfunction, and Binding and Drábek [BD03] developed generalized Prüfer theory for the $p$-Laplacian. On the ratio-optimization side, Ashbaugh and Benguria [AB89], Huang and Law [HL96], Huang [Hua99], and Ahrami, El Allali, and Ounejma [AEO25] obtained sharp bounds for definite nonnegative weights and potentials, where modified Prüfer phases remain monotone. None of these works derives a sharp upper bound on $\lambda_{2,p}^+(w)/\lambda_{1,p}^+(w)$ for concave sign-changing weights, either with or without symmetry.

To drop evenness and handle all $1 < p < \infty$ simultaneously, we replace reflection symmetry and linear Wronskians with an eight-step variational and Riccati-flux mechanism:

1. **Cut at the interior zero and signed-mass floor (Section \ref{sec.cut}).** Splitting $[-1, 1]$ at the unique interior node $z$ of $u_2$ yields $D_L = D_R = \lambda_{2,p}^+(w)$ and $E_i \ge N_i M_i$ on each half even if one signed mass $M_i$ is negative, giving $\lambda_{1,p}^+(w) \ge \min(N_L, N_R)$ and reducing the global bound to bounding $D/N$ on a single outward half-piece.
2. **Enlarged compactified half-class (Section \ref{sec.class}).** Rescaling each half-piece normalizes the positive core to $(0, 1)$ with supremum $1$, closing the class $\mathcal{H}$ by admitting $h(0) \ge 0$, wholly positive pieces ($B = 1$), infinite walls ($B = \infty$), and finite singular walls ($h(x) \to -\infty$ as $x \to B^-$ with zero trace and finite negative weighted mass).
3. **Attainment without fixed knots (Section \ref{sec.attain}).** Uniform core-mass estimates, diagonal extraction on rationals, local equicontinuity, Fatou's lemma on negative tails, and boundary/tail cutoff approximation show that both $N$ and $D$ converge along maximizing sequences and $D/N$ attains its supremum on $\mathcal{H}$.
4. **Two-variation moment constraints (Section \ref{sec.moments}).** Normalizing $\int h n^p = \int h u^p = 1$ and writing $f = n^p - u^p$, varying in the directions $g \in \{1, x, h\}$ and rescaling yields $\int x f = 0$, $\int f \le 0$, $h(0)\int f = 0$, and $\int h f = 0$.
5. **Riccati flux shape forcing $+,-,+$ (Section \ref{sec.riccati}).** On positivity intervals, $Z_y = |y'/y|^{p-2}(y'/y)$ solves $Z' = -\lambda h - (p-1)|Z|^q$ ($q = p/(p-1)$); integrating the difference $Z_u - Z_n$ on $(0, 1)$ and identifying $-Z(t)$ on $[1, B)$ as a strictly monotone tail energy minimum forces $Z_u - Z_n$ to cross zero at most once on $(0, 1)$ and stay negative on $[1, B)$, which together with the moment conditions forces $f$ to have the exact sign pattern $+,-,+$ with zeros $0 < a < b < B$.
6. **Secant rigidity and $B = 1$ exclusion (Section \ref{sec.secant}).** Backwards integration of $Z_u - Z_n$ from the common Dirichlet end $x = 1$ rules out $B = 1$, while comparing $h$ against the secant $L(x) = A + Cx$ through $(a, h(a))$ and $(b, h(b))$ gives $(h - L)f \le 0$ pointwise yet $\int (h - L)f = -A\int f \ge 0$, forcing $h = L = 1 - x$ throughout.
7. **Finite-wall monotonicity (Section \ref{sec.wall}).** For $h_B(x) = 1 - x$ on $[0, B]$ ($1 < B < \infty$), rescaling and integrating the Pohozaev-type energy identity yields $\partial_B \log(D/N) = (p-1)(|n'(B)|^p/N - |u'(B)|^p/D)$; at any critical wall $B_0$, the zero moments trigger the terminal positive lobe of $f$ to force $|n'(B_0)| \ge |u'(B_0)| > 0$ and $\partial_B \log(D/N) > 0$, whence Darboux's theorem and Proposition \ref{prop:attain} yield global positivity on $(1, \infty)$ and rule out every finite wall $B < \infty$.
8. **Recessive $p$-Airy scaling and Theorem \ref{thm:sharp} (Section \ref{sec.airy}).** Changing variables $t = \lambda^{1/(p+1)}(x - 1)$ identifies the $B = \infty$ maximizer with the recessive $p$-Airy branch, while secant rigidity and finite-wall monotonicity prove strictness on every finite interval and tilted tents and step smoothings establish Theorem \ref{thm:sharp}.

We execute Steps 1-3 in Section \ref{sec.reduction}, Steps 4-6 in Section \ref{sec.rigidity}, and Steps 7-8 in Section \ref{sec.wall_airy}.

# Nodal cutting and compactified half-class {#sec.reduction}

## Interior node cutting and signed-mass floor {#sec.cut}

Let $1 < p < \infty$ and let $w \in L^\infty(-1, 1)$ be positive on an open subinterval $I_0 \subset (-1, 1)$ (covering every continuous concave weight with $\max_{[-1, 1]} w > 0$, as well as the piecewise-constant step weights of Theorem \ref{thm:sharp}(2)). For $p \neq 2$, [ACM02, Theorem 1, Corollary 1, and Lemma 3] (covering $w \equiv 1$ after doubling $w$, since constant $1/2$ is admitted directly and doubling rescales eigenvalues) and [Cue01] (uniqueness of the eigenvalue admitting a nonnegative eigenfunction) give the discrete ordered simple positive eigenvalues $0 < \lambda_{1,p}^+(w) < \lambda_{2,p}^+(w) < \dots$ and the unique interior zero $z \in (-1, 1)$ of $u_2$. For $p = 2$, the proof of Lemma \ref{lem:cut} establishes all of these properties directly via compact self-adjoint spectral theory, Picone's identity, and Courant's nodal argument. Throughout, let $u_1 \in W_0^{1,p}(-1, 1)$ be the positive principal eigenfunction normalized by $\int_{-1}^1 w u_1^p\,dx = 1$, and let $u_2 \in W_0^{1,p}(-1, 1)$ be an eigenfunction for $\lambda_{2,p}^+(w)$.

```{=latex}
\begin{lemma}[Cut-and-relax signed-mass floor]\label{lem:cut}
```

Let $1 < p < \infty$ and let $w \in C([-1, 1])$ be concave with $\max_{[-1, 1]} w > 0$. Then $\lambda_{1,p}^+(w)$ and $\lambda_{2,p}^+(w)$ exist and are simple with $0 < \lambda_{1,p}^+(w) < \lambda_{2,p}^+(w)$, $u_2$ has a unique interior zero $z \in (-1, 1)$, and $w(z) > 0$. Splitting $[-1, 1]$ into $I_L = (-1, z)$ and $I_R = (z, 1)$, denote by $D_i$ and $N_i$ ($i \in \{L, R\}$) the principal positive eigenvalues of $-(|v'|^{p-2}v')' = \lambda w |v|^{p-2}v$ on $I_i$ with Dirichlet (`DD`, $v(\partial I_i) = 0$) and mixed Neumann-Dirichlet (`ND`, $v$ free at $z$ and $v = 0$ at the outer endpoint $\pm 1$) boundary conditions, respectively. Then $0 < N_i < D_i = \lambda_{2,p}^+(w)$ for $i \in \{L, R\}$, $\lambda_{1,p}^+(w) \ge \min(N_L, N_R)$, and
$$\frac{\lambda_{2,p}^+(w)}{\lambda_{1,p}^+(w)} \le \max\left(\frac{D_L}{N_L}, \frac{D_R}{N_R}\right). \tag{3}$$

```{=latex}
\end{lemma}
```

<!-- statement
id: lem.cut
label: PROVED
-->

*Proof.* We first supply the self-contained argument for $p = 2$ for any $w \in L^\infty(-1, 1)$ positive on an open subinterval $I_0 \subset (-1, 1)$ (covering both continuous concave weights with $\max w > 0$ and the piecewise-constant step weights $w_{a,\epsilon}$). Endow $H_0^1(-1, 1)$ with the inner product $\langle u, v \rangle = \int_{-1}^1 u' v'\,dx$ and define the bounded self-adjoint operator $K_w$ by $\langle K_w u, v \rangle = \int_{-1}^1 w u v\,dx$. By compact embedding $H_0^1(-1, 1) \hookrightarrow L^2(-1, 1)$, $K_w$ is compact. Given any $m \ge 1$, testing smooth bumps supported on $m$ disjoint open subintervals of $I_0$ yields an $m$-dimensional subspace on which $\langle K_w v, v \rangle > 0$, so $K_w$ admits infinitely many positive eigenvalues $\mu_1 \ge \mu_2 \ge \dots \to 0^+$, giving $\lambda_{k,2}^+(w) = \mu_k^{-1} \to +\infty$. Every positive eigenvalue $\lambda$ is simple because two solutions $u, v \in H_0^1(-1, 1)$ of $-y'' = \lambda w y$ have absolutely continuous first derivatives (fluxes), so $(u' v - u v')' = 0$ a.e. with zero trace at $x = -1$ forces $u' v - u v' \equiv 0$, yielding linear dependence across any jump of $w$ via the double-zero contraction bound in Lemma \ref{lem:bounds} at $x = -1$ ($u'(-1) \neq 0$); thus $0 < \lambda_{1,2}^+(w) < \lambda_{2,2}^+(w)$. Replacing $u_1$ by $|u_1| \in H_0^1(-1, 1)$ preserves $\int |u_1'|^2$ and $\int w |u_1|^2$, so $|u_1|$ is also a nonnegative eigenfunction and hence strictly positive on $(-1, 1)$ by the double-zero contraction bound.

Next, suppose for contradiction that $u_2$ stays one-signed on $(-1, 1)$; replacing $u_2$ by $-u_2$, double-zero contraction forces $u_2 > 0$ on $(-1, 1)$. For every $v \in C_c^\infty((-1, 1))$, testing $-u_2'' = \lambda_{2,2}^+(w) w u_2$ against $v^2 / u_2 \in H_0^1(-1, 1)$ and completing the square (Picone's identity) gives
$$\int_{-1}^1 |v'|^2\,dx - \lambda_{2,2}^+(w) \int_{-1}^1 w v^2\,dx = \int_{-1}^1 \left|v' - v \frac{u_2'}{u_2}\right|^2\,dx \ge 0.$$
Approximating $u_1$ in $H_0^1(-1, 1)$ by $v_k \in C_c^\infty((-1, 1))$ yields $\lambda_{1,2}^+(w) = \int_{-1}^1 |u_1'|^2\,dx \ge \lambda_{2,2}^+(w) \int_{-1}^1 w u_1^2\,dx = \lambda_{2,2}^+(w)$, contradicting $\lambda_{1,2}^+(w) < \lambda_{2,2}^+(w)$. Thus $u_2$ changes sign in $(-1, 1)$. If $u_2$ had at least two interior zeros, partitioning $(-1, 1)$ at its zeros yields at least three open nodal components $J_1, J_2, J_3$ with $u_2|_{J_j} \in H_0^1(J_j)$ satisfying $\int_{J_j} (u_2')^2\,dx = \lambda_{2,2}^+(w) \int_{J_j} w u_2^2\,dx > 0$. Extending $\chi_j = u_2|_{J_j}$ by zero to $(-1, 1)$, choose $(c_1, c_2) \neq (0, 0)$ such that $\psi := c_1 \chi_1 + c_2 \chi_2$ satisfies $\langle u_1, \psi \rangle = 0$; then $\int_{-1}^1 (\psi')^2\,dx = \lambda_{2,2}^+(w) \int_{-1}^1 w \psi^2\,dx$, so $\psi$ attains the Courant-Fischer maximum $\mu_2 = \sup_{v \perp u_1} \langle K_w v, v \rangle / \|v\|_{H_0^1}^2$ and hence solves $-\psi'' = \lambda_{2,2}^+(w) w \psi$ weakly on $(-1, 1)$. Since $\psi \equiv 0$ on $J_3$, the double-zero contraction argument at an endpoint of $J_3$ forces $\psi \equiv 0$ everywhere, a contradiction. Therefore $u_2$ has a unique interior zero $z \in (-1, 1)$ for all $1 < p < \infty$ (with $u_2'(z) \neq 0$ by applying double-zero contraction on each side).

Returning to general $1 < p < \infty$ for concave $w \in C([-1, 1])$ with $\max_{[-1, 1]} w > 0$, $u_2$ maintains opposite constant signs on $I_L = (-1, z)$ and $I_R = (z, 1)$. Testing (1) on $I_i$ against $u_2|_{I_i} \in W_0^{1,p}(I_i)$ gives
$$\int_{I_i} |u_2'|^p\,dx = \lambda_{2,p}^+(w) \int_{I_i} w |u_2|^p\,dx > 0 \qquad (i \in \{L, R\}).$$
Consequently, $w$ must be strictly positive somewhere in $I_L$ and somewhere in $I_R$. When $w$ is nonnegative and $\max_{[-1, 1]} w > 0$, concavity immediately implies $w > 0$ on $(-1, 1)$, so $w(z) > 0$. When $w$ changes sign, concavity still makes $\{x \in (-1, 1) : w(x) > 0\}$ an open convex interval containing points of both $I_L$ and $I_R$; hence $w(z) > 0$ in all cases.

Because $I_i \cap \{w > 0\} \neq \emptyset$, the variational problems
$$\frac{1}{D_i} = \sup_{\substack{v \in W_0^{1,p}(I_i) \\ \int_{I_i} |v'|^p = 1}} \int_{I_i} w |v|^p\,dx, \qquad \frac{1}{N_i} = \sup_{\substack{v \in W_{\mathrm{ND}}^{1,p}(I_i) \\ \int_{I_i} |v'|^p = 1}} \int_{I_i} w |v|^p\,dx$$
(where $W_{\mathrm{ND}}^{1,p}(I_L) = \{v \in W^{1,p}(I_L) : v(-1) = 0\}$ and $W_{\mathrm{ND}}^{1,p}(I_R) = \{v \in W^{1,p}(I_R) : v(1) = 0\}$) admit strictly positive finite values $0 < N_i \le D_i < \infty$, with strict inequality $N_i < D_i$ because the `ND` optimizer is positive at $z$ by the double-zero ODE contraction bound proved in Lemma \ref{lem:bounds}, putting it outside $W_0^{1,p}(I_i)$. Since $u_2|_{I_i} \in W_0^{1,p}(I_i)$ is a one-signed `DD` eigenfunction on $I_i$ with eigenvalue $\lambda_{2,p}^+(w)$, uniqueness of the eigenvalue admitting a nonnegative eigenfunction ([Cue01] for $p \neq 2$, and the Picone inequality $\int_{I_i} |v'|^2\,dx \ge \lambda_{2,2}^+(w) \int_{I_i} w v^2\,dx$ for all $v \in H_0^1(I_i)$ when $p = 2$) gives $D_L = D_R = \lambda_{2,p}^+(w)$.

Now set $E_i = \int_{I_i} |u_1'|^p\,dx \ge 0$ and $M_i = \int_{I_i} w u_1^p\,dx$ for $i \in \{L, R\}$, so $M_L + M_R = 1$ and $E_L + E_R = \lambda_{1,p}^+(w)$. Since $u_1|_{I_i} \in W_{\mathrm{ND}}^{1,p}(I_i)$, the variational definition of $N_i$ gives $E_i \ge N_i M_i$ (trivially true when $M_i < 0$, since $E_i \ge 0 > N_i M_i$). Writing $c := \min(N_L, N_R) > 0$, we obtain $E_i \ge c M_i$ for both $i \in \{L, R\}$ regardless of the sign of $M_i$ (when $M_i \ge 0$, $E_i \ge N_i M_i \ge c M_i$; when $M_i < 0$, $E_i \ge 0 > c M_i$). Summing $i = L, R$ gives
$$\lambda_{1,p}^+(w) = E_L + E_R \ge c(M_L + M_R) = c = \min(N_L, N_R),$$
and dividing $\lambda_{2,p}^+(w)$ by $\lambda_{1,p}^+(w)$ yields (3). $\square$

## Enlarged compactified half-class {#sec.class}

Direct each half-piece $I_i$ outward from $z$ via $t = |x - z| / L_i$, where $L_i$ is the distance from $z$ to the unique zero of $w$ in $I_i$ if $w$ changes sign on $\overline{I_i}$, or $L_i = |I_i|$ if $w \ge 0$ on $\overline{I_i}$, and normalize the weight by $h(t) = w(x) / m_i$ where $m_i := \max_{\overline{I_i}} w > 0$. Since rescaling space by $L_i$ and weight by $m_i$ multiplies both $D_i$ and $N_i$ by $m_i L_i^p$, the ratio $D_i / N_i$ is invariant. Each normalized piece therefore lies in the following enlarged compactified half-class $\mathcal{H}$.

A concave function $h : [0, B) \to \mathbb{R}$ with $B \in [1, \infty]$ belongs to $\mathcal{H}$ if:
1. $h$ is continuous at $0$ ($h(0) = \lim_{x \to 0^+} h(x) \ge 0$), $h > 0$ on $(0, 1)$, and $\sup_{(0, 1)} h = 1$;
2. if $B > 1$, then $h(1) = 0$ (and hence $h(x) \le 1 - x$ on $[1, B)$ by concavity from a supremum point in $[0, 1)$);
3. if $B = 1$, then $h$ extends continuously to $[0, 1]$ with $h(1) := h(1^-) \ge 0$;
4. if $1 < B < \infty$, $h$ is continuous on $[0, B)$ and either $h(B^-) > -\infty$ (so $h$ extends continuously to $[0, B]$) or $h(x) \to -\infty$ as $x \to B^-$ (singular finite wall).

For any $h \in \mathcal{H}$, define the admissible spaces
$$\mathcal{V}_{\mathrm{ND}}(h) := \left\{ v \in W^{1,p}_{\mathrm{loc}}([0, B)) : \int_0^B \bigl(|v'|^p + |h| |v|^p\bigr)\,dx < \infty,\; v(B^-) = 0 \right\},$$
$$\mathcal{V}_{\mathrm{DD}}(h) := \left\{ v \in \mathcal{V}_{\mathrm{ND}}(h) : v(0) = 0 \right\},$$
where $v(B^-) = 0$ is the trace condition when $B < \infty$ (for $B = \infty$, finiteness of $\int_1^\infty |h| |v|^p\,dx$ with $|h(x)| \ge x - 1$ and $\int_0^\infty |v'|^p < \infty$ already forces $\lim_{x \to \infty} v(x) = 0$). Set
$$\frac{1}{N(h)} := \sup_{v \in \mathcal{V}_{\mathrm{ND}}(h) \setminus \{0\}} \frac{\int_0^B h |v|^p\,dx}{\int_0^B |v'|^p\,dx}, \qquad \frac{1}{D(h)} := \sup_{v \in \mathcal{V}_{\mathrm{DD}}(h) \setminus \{0\}} \frac{\int_0^B h |v|^p\,dx}{\int_0^B |v'|^p\,dx}. \tag{4}$$

## Attainment without fixed knots {#sec.attain}

We now show that $N(h)$ and $D(h)$ are attained by positive simple principal modes for every $h \in \mathcal{H}$, and that $D(h)/N(h)$ attains its supremum over $\mathcal{H}$.

```{=latex}
\begin{lemma}[Principal simplicity and uniform bounds on $\mathcal{H}$]\label{lem:bounds}
```

For every $h \in \mathcal{H}$, the suprema in (4) are attained by positive solutions $n \in \mathcal{V}_{\mathrm{ND}}(h)$ and $u \in \mathcal{V}_{\mathrm{DD}}(h)$, unique up to positive scalar multiples, satisfying $0 < N(h) < D(h) < \infty$. Moreover, there exist constants $0 < c_0 < C_0 < \infty$ independent of $h \in \mathcal{H}$ such that
$$c_0 \le \frac{1}{D(h)} < \frac{1}{N(h)} \le C_0,$$
and every unit-energy competitor $v \in \mathcal{V}_{\mathrm{ND}}(h)$ with $\int_0^B |v'|^p\,dx = 1$ and $\int_0^B h |v|^p\,dx \ge 0$ satisfies $\max_{[0, 1]} |v| \le S_0 := \max(5^{1-1/p}, 5^{1-1/p}/(1 - 4^{-1/p}))$ and $\int_1^B |h| |v|^p\,dx \le S_0^p$.

```{=latex}
\end{lemma}
```

<!-- statement
id: lem.bounds
label: PROVED
-->

*Proof.* Since $h$ is concave on $[0, 1]$ with $h \ge 0$ and $\sup_{(0, 1)} h = 1$, taking secants from points where $h(x_k) \to 1$ to $0$ and $1$ gives $h(x) \ge \min(x, 1 - x)$ on $[0, 1]$. Testing a fixed nonzero $\phi \in C_c^\infty((1/4, 3/4)) \subset \mathcal{V}_{\mathrm{DD}}(h)$ in (4) therefore gives a uniform lower bound $1/N(h) \ge 1/D(h) \ge c_0 > 0$.

Next, let $v \in \mathcal{V}_{\mathrm{ND}}(h)$ satisfy $\int_0^B |v'|^p\,dx = 1$ and $\int_0^B h |v|^p\,dx \ge 0$, and set $S := \max_{[0, 1]} |v|$. Since $h \le 1$ on $[0, 1]$ and $h \le 0$ on $[1, B)$, we have
$$\int_1^B |h| |v|^p\,dx \le \int_0^1 h |v|^p\,dx \le S^p.$$
If $B \le 5$, then $v(B^-) = 0$ and Hölder's inequality give $S \le \int_0^B |v'|\,dx \le B^{1 - 1/p} \le 5^{1 - 1/p}$. If $B > 5$, then $h(x) \le 1 - x \le -2$ on $[3, 5]$, so $2 \int_3^5 |v|^p\,dx \le \int_1^B |h| |v|^p\,dx \le S^p$ and hence $\min_{y \in [3, 5]} |v(y)| \le (S^p / 4)^{1/p} = S / 4^{1/p}$. Choosing $y \in [3, 5]$ attaining this minimum and $x_* \in [0, 1]$ attaining $S = |v(x_*)|$, Hölder's inequality on $[x_*, y]$ yields
$$S \le |v(y)| + \int_{x_*}^y |v'|\,dx \le \frac{S}{4^{1/p}} + 5^{1 - 1/p},$$
so $S \le S_0 := 5^{1 - 1/p}/(1 - 4^{-1/p})$. In both cases $\int_0^B h |v|^p\,dx \le S_0^p =: C_0$ and $\int_1^B |h| |v|^p\,dx \le S_0^p$.

For fixed $h \in \mathcal{H}$, take a maximizing sequence $(v_k)$ in $\mathcal{V}_{\mathrm{ND}}(h)$ (respectively $\mathcal{V}_{\mathrm{DD}}(h)$) with $\int_0^B |v_k'|^p = 1$, replacing $v_k$ by $|v_k|$. Passing to a subsequence with $v_k \rightharpoonup v$ weakly in $W^{1,p}_{\mathrm{loc}}([0, B))$ and uniformly on compact subsets of $[0, B)$, dominated convergence on $[0, 1]$, Fatou's lemma on $\int_1^B |h| |v|^p\,dx$, and weak lower semicontinuity of $\int_0^B |v'|^p\,dx$ give $\int_0^B |v'|^p \le 1$ and $\int_0^B h |v|^p \ge \limsup \int_0^B h |v_k|^p > 0$ (and zero trace at finite $B$ by compact trace or uniform bound on $(B - \delta, B)$). Rescaling $v$ to unit energy shows attainment, and $v \ge 0$ solves the Euler-Lagrange equation $-(|v'|^{p-2}v')' = \lambda h v^{p-1}$ on $(0, B)$.

By the double-zero ODE contraction bound on $F(x) := |v'(x)|^{p-2}v'(x)$, any solution $v \ge 0$ on $(0, B)$ (and $v \in C^1([0, B))$ because $F' = -\lambda h v^{p-1}$ is continuous on $[0, B)$) cannot satisfy $v(x_0) = v'(x_0) = 0$ at any $x_0 \in [0, B)$: fixing $\delta > 0$ with $[x_0, x_0 + \delta] \subset [0, B)$ and setting $M_\delta := \lambda \sup_{[x_0, x_0 + \delta]} |h| < \infty$ and $V(r) := \max_{[x_0, x_0 + r]} |v|$ ($0 < r \le \delta$), integrating $|F'| \le M_\delta V(r)^{p-1}$ from $x_0$ gives $|v'(x)| = |F(x)|^{1/(p-1)} \le (M_\delta r)^{1/(p-1)} V(r)$ on $[x_0, x_0 + r]$, and integrating $v'$ once more yields $V(r) \le M_\delta^{1/(p-1)} r^q V(r)$ with $q = p/(p-1) > 1$. Choosing $r > 0$ so small that $M_\delta^{1/(p-1)} r^q < 1/2$ forces $V(r) = 0$ (hence $v \equiv 0$ everywhere by continuation, contradicting $\int_0^B |v'|^p = 1$). Thus any nonnegative optimizer satisfies $v > 0$ on $(0, B)$, $n(0) > 0$ in the `ND` case (since $n'(0) = 0$), and $u'(0) > 0$ in the `DD` case (since $u(0) = 0$). To check simplicity, let $v_1, v_2 > 0$ on $(0, B)$ be two optimizers for the same boundary condition with $\int_0^B |v_i'|^p = 1$, and test $w_0 := ((v_1^p + v_2^p)/2)^{1/p}$. Writing $a_i = v_i^{p-1}$ and $b_i = v_i'$, Hölder's inequality with exponents $p$ and $q = p/(p-1)$ gives $|a_1 b_1 + a_2 b_2|^p \le (a_1^q + a_2^q)^{p/q}(|b_1|^p + |b_2|^p) = (v_1^p + v_2^p)^{p-1}(|v_1'|^p + |v_2'|^p)$, so
$$|w_0'|^p = \frac{|v_1^{p-1} v_1' + v_2^{p-1} v_2'|^p}{2 (v_1^p + v_2^p)^{p-1}} \le \frac{|v_1'|^p + |v_2'|^p}{2},$$
with equality a.e. if and only if $v_1'/v_1 = v_2'/v_2$ a.e. Hence $\int_0^B |w_0'|^p \le 1$ and $\int_0^B h w_0^p = \frac{1}{2}(\int h v_1^p + \int h v_2^p)$, forcing equality and proportionality $v_1 = v_2$. Since $n(0) > 0$, $n \notin \mathcal{V}_{\mathrm{DD}}(h)$, so $N(h) < D(h)$. $\square$

```{=latex}
\begin{proposition}[Compactness and attainment on $\mathcal{H}$]\label{prop:attain}
```

The supremum $\Lambda_p^* := \sup_{h \in \mathcal{H}} D(h) / N(h)$ is finite and attained by some $h_* \in \mathcal{H}$.

```{=latex}
\end{proposition}
```

<!-- statement
id: prop.attain
label: PROVED
-->

*Proof.* Let $(h_k)$ be a maximizing sequence in $\mathcal{H}$ with wall locations $B_k \in [1, \infty]$. Extending each $h_k$ by $-\infty$ on $(B_k, \infty)$ (and at $B_k$ whenever $B_k > 1$), extract a subsequence along which $B_k \to B_\infty \in [1, \infty]$ and $h_k(q) \to \tilde{h}(q) \in [-\infty, 1]$ for every rational $q \in (0, \infty)$. Setting $B := \inf\{q \in \mathbb{Q} \cap (1, \infty) : \tilde{h}(q) = -\infty\} \in [1, B_\infty]$, concavity implies that $\tilde{h}(q) > -\infty$ on $\mathbb{Q} \cap (0, B)$ and $\tilde{h}(q) = -\infty$ on $\mathbb{Q} \cap (B, \infty)$. On every compact interval $[c, d] \subset (0, B)$, $h_k$ is uniformly bounded above by $1$ and uniformly bounded below by interior secants from $[0, c]$ and $[d, d'] \subset (0, B)$, so concavity makes $(h_k)$ uniformly Lipschitz on $[c, d]$ and yields local uniform convergence $h_k \to h$ on $(0, B)$. Extending $h$ continuously to $0$ via $h(0) := \lim_{x \to 0^+} h(x) \ge 0$ (and setting $h(1) := \lim_{x \to 1^-} h(x) \ge 0$ when $B = 1$) gives $\sup_{(0, 1)} h = 1$ (since any peak $x_k \to 0$ or $1$ still leaves $\sup_{(0, 1)} h = 1$ by concavity chords), $h(1) = 0$ if $B > 1$, and $h_k \to -\infty$ uniformly on compact subsets of $(B, B_\infty)$ if $B < B_\infty$. Thus $h \in \mathcal{H}$.

Now let $v_k$ be a unit-energy optimizer for $1/N(h_k)$ (or $1/D(h_k)$). By Lemma \ref{lem:bounds}, $(v_k)$ is uniformly bounded in $W^{1,p}_{\mathrm{loc}}([0, B_\infty))$ and $\int_1^{B_k} |h_k| |v_k|^p \le S_0^p$. Passing to a subsequence with $v_k \rightharpoonup v$ weakly in $W^{1,p}_{\mathrm{loc}}([0, B_\infty))$ and locally uniformly on $[0, B_\infty)$, Fatou's lemma on $(B, B_\infty)$ where $h_k \to -\infty$ forces $v \equiv 0$ on $(B, B_\infty)$ and zero trace $v(B^-) = 0$ when $B < \infty$ (if $B = B_\infty < \infty$, the uniform boundary modulus $|v_k(x)| \le (B_k - x)^{1 - 1/p}$ preserves $v(B^-) = 0$); Fatou's lemma on $\int_1^B |h| |v|^p$ and $\int_0^B |v'|^p \le 1$, together with dominated convergence on $[0, 1]$, yields $v \in \mathcal{V}_{\mathrm{ND}}(h)$ (or $\mathcal{V}_{\mathrm{DD}}(h)$) and
$$\limsup_{k \to \infty} \frac{1}{N(h_k)} \le \frac{1}{N(h)}, \qquad \limsup_{k \to \infty} \frac{1}{D(h_k)} \le \frac{1}{D(h)}.$$

To establish the reverse inequalities, let $v$ be the unit-energy optimizer for $h$ on $[0, B)$, and cut off $v$ smoothly near $B$ only (in the `DD` case $v(0) = 0$ is already preserved for every $h_k$):
- If $B < \infty$, let $\eta_\delta \in C^\infty([0, B])$ ($\delta \in (0, 1/4)$) equal $1$ on $[0, B - 2\delta]$ and $0$ on $[B - \delta, B]$ with $|\eta_\delta'| \le 2/\delta$. Since $v(B^-) = 0$, Hölder's inequality on $(B - 2\delta, B)$ gives $\int_{B-2\delta}^B |v/\delta|^p\,dx \le 2^p \int_{B-2\delta}^B |v'|^p\,dx \to 0$ as $\delta \to 0^+$, so $v_\delta := \eta_\delta v$ satisfies $\int_0^B |v_\delta'|^p \to 1$ and $\int_0^B h |v_\delta|^p \to \int_0^B h |v|^p$.
- If $B = \infty$, let $\eta_R$ ($R \ge 2$) equal $1$ on $[0, R]$ and $0$ on $[2R, \infty)$ with $|\eta_R'| \le 2/R$. Because $|h(x)| \ge x - 1 \ge R/2$ on $[R, 2R]$, we have $\int_R^{2R} (|v|/R)^p\,dx \le \frac{2}{R^{p+1}} \int_R^{2R} |h| |v|^p\,dx \to 0$ as $R \to \infty$, so $v_R := \eta_R v$ converges in energy and weighted $L^p$.

Testing the compactly supported cutoff $v_\delta$ (or $v_R$) in $h_k$ for large $k$ gives $\liminf 1/N(h_k) \ge 1/N(h)$ and $\liminf 1/D(h_k) \ge 1/D(h)$. Thus $N(h_k) \to N(h)$ and $D(h_k) \to D(h)$, proving $D(h)/N(h) = \Lambda_p^*$. $\square$

# Moment stationarity, Riccati flux, and secant rigidity {#sec.rigidity}

## Two-variation moment constraints {#sec.moments}

Let $h \in \mathcal{H}$ be a maximizer of $D/N$ on $\mathcal{H}$ from Proposition \ref{prop:attain}, with positive principal modes $n \in \mathcal{V}_{\mathrm{ND}}(h)$ for $N = N(h)$ and $u \in \mathcal{V}_{\mathrm{DD}}(h)$ for $D = D(h)$, normalized by
$$\int_0^B h n^p\,dx = 1, \qquad \int_0^B h u^p\,dx = 1, \qquad f(x) := n(x)^p - u(x)^p. \tag{5}$$
Because $\int_0^B |n'|^p = N$ and $\int_0^B |u'|^p = D$ with $\int_0^B |h| n^p < \infty$ and $\int_0^B |h| u^p < \infty$, the function $f$ is integrable on $(0, B)$ (when $B = \infty$, $n^p, u^p \in L^1((0, \infty))$ and $x n^p, x u^p \in L^1((0, \infty))$ because $|h(x)| \ge x - 1$ for $x \ge 1$).

```{=latex}
\begin{lemma}[Stationarity moments of a maximizer]\label{lem:moments}
```

At any maximizer $h \in \mathcal{H}$ of $D/N$ with wall $B \in [1, \infty]$, the normalized density difference $f = n^p - u^p$ satisfies
$$\begin{aligned}
\int_0^B x f(x)\,dx &= 0, & \int_0^B f(x)\,dx &\le 0, \\
h(0)\int_0^B f(x)\,dx &= 0, & \int_0^B h(x) f(x)\,dx &= 0.
\end{aligned} \tag{6}$$

```{=latex}
\end{lemma}
```

<!-- statement
id: lem.moments
label: PROVED
-->

*Proof.* The identity $\int_0^B h f\,dx = 0$ is immediate from (5). For any perturbation $g \in \{1, x\}$ and $\varepsilon \in \mathbb{R}$ such that the rescaled form of $h_\varepsilon := h + \varepsilon g$ remains in $\mathcal{H}$, consider the eigenvalue response of $N(h_\varepsilon)$ and $D(h_\varepsilon)$. Writing $v_0 = N^{-1/p} n$ (unit energy for $h$) and $v_\varepsilon$ for the unit-energy optimizer of $h_\varepsilon$, the variational characterization (4) gives
$$\frac{1}{N(h)} + \frac{\varepsilon}{N(h)} \int_0^B g n^p\,dx \le \frac{1}{N(h_\varepsilon)} = \int_0^B h_\varepsilon |v_\varepsilon|^p\,dx \le \frac{1}{N(h)} + \varepsilon \int_0^B g |v_\varepsilon|^p\,dx.$$
When $B < \infty$ (including singular walls, since $g$ is bounded on $[0, B]$), Lemma \ref{lem:bounds} and uniqueness of $v_0$ give $N(h_\varepsilon) \to N(h)$ and $v_\varepsilon \to v_0$ uniformly on $[0, B]$ (and in $L^p$). When $B = \infty$ and $|\varepsilon| \le 1/2$, we have $h_\varepsilon(x) \le 3/2$ on $[0, 1]$ (since $h \le 1$ and $\varepsilon g \le 1/2$) and $h_\varepsilon(x) \le (1 - x) + \frac{1}{2}x = 1 - \frac{1}{2}x \le \frac{3}{2} - \frac{1}{2}x$ on $[1, \infty)$ (since $h(x) \le 1 - x$ and $\varepsilon g(x) \le x/2$); thus $h_\varepsilon \le 3/2$ on $[0, 3]$, $h_\varepsilon \le 0$ on $[3, \infty)$, $h_\varepsilon \le -5/2$ on $[8, 16]$, and on $[6, \infty)$ both $|h_\varepsilon(x)| \ge \frac{1}{2}x - \frac{3}{2} \ge \frac{1}{4}x$ and $|h_\varepsilon(x) - h(x)| \le \frac{1}{2}x \le |h(x)|$ (making the weighted spaces equivalent to that of $h$). Setting $S_\varepsilon := \max_{[0, 3]} |v_\varepsilon|$ for a nonnegative unit-energy optimizer $v_\varepsilon \ge 0$, the positive part satisfies $\int_0^3 (h_\varepsilon)_+ v_\varepsilon^p\,dx \le \frac{9}{2} S_\varepsilon^p$, forcing $\int_8^{16} v_\varepsilon^p\,dx \le \frac{9}{5} S_\varepsilon^p$ and hence $\min_{[8, 16]} v_\varepsilon \le (9/40)^{1/p} S_\varepsilon < 4^{-1/p} S_\varepsilon$. Adding the unit-energy bound $\int_0^{16} |v_\varepsilon'|^p\,dx \le 1$ yields $S_\varepsilon \le (9/40)^{1/p} S_\varepsilon + 16^{1 - 1/p}$, bounding $S_\varepsilon$, $\int_3^\infty |h_\varepsilon| v_\varepsilon^p\,dx \le \frac{9}{2} S_\varepsilon^p$, and $\int_0^\infty (1 + x)v_\varepsilon^p\,dx$ uniformly for $|\varepsilon| \le 1/2$. Therefore the variational squeeze yields value convergence $1/N(h_\varepsilon) = 1/N(h) + O(\varepsilon) \to 1/N(h)$. Passing along a subsequence to a weak $W^{1,p}_{\mathrm{loc}}([0, \infty))$ limit $v_\varepsilon \rightharpoonup v \ge 0$, weak lower semicontinuity and Fatou's lemma give $\int_0^\infty |v'|^p \le 1$ and $\int_0^\infty h v^p \ge 1/N(h)$ (hence $v = v_0$ by uniqueness of the nonnegative optimizer, giving local uniform convergence $v_\varepsilon \to v_0$). Matching local and total weighted integrals gives
$$\int_3^\infty |h| |v_\varepsilon|^p\,dx = \int_0^3 h |v_\varepsilon|^p\,dx - \frac{1}{N(h_\varepsilon)} + O(\varepsilon) \to \int_0^3 h v_0^p\,dx - \frac{1}{N(h)} = \int_3^\infty |h| v_0^p\,dx.$$
Combining convergence of $\int_3^\infty |h| |v_\varepsilon|^p\,dx$ with local uniform convergence on $[3, R]$ for every $R \ge 3$ forces $\lim_{R \to \infty} \limsup_{\varepsilon \to 0} \int_R^\infty |h| |v_\varepsilon|^p\,dx = 0$. Since $|h(x)| \ge x - 1 \ge x/2$ on $[3, \infty)$, both tails $\int_R^\infty |v_\varepsilon|^p\,dx$ and $\int_R^\infty x |v_\varepsilon|^p\,dx$ vanish uniformly as $R \to \infty$, proving $\int_0^\infty g |v_\varepsilon|^p \to \int_0^\infty g v_0^p = \frac{1}{N(h)} \int_0^\infty g n^p$ for $g \in \{1, x\}$. Dividing by $\varepsilon$ and letting $\varepsilon \to 0$ yields
$$\left.\frac{d}{d\varepsilon}\right|_{\varepsilon=0} \log N(h_\varepsilon) = -\int_0^B g n^p\,dx, \qquad \left.\frac{d}{d\varepsilon}\right|_{\varepsilon=0} \log D(h_\varepsilon) = -\int_0^B g u^p\,dx,$$
and therefore
$$\left.\frac{d}{d\varepsilon}\right|_{\varepsilon=0} \log \frac{D(h_\varepsilon)}{N(h_\varepsilon)} = \int_0^B g(x)\bigl(n(x)^p - u(x)^p\bigr)\,dx = \int_0^B g(x) f(x)\,dx.$$

We now verify admissibility of the perturbations (after horizontal and vertical rescaling, which preserves $D/N$):
- For $g(x) = x$, $h + \varepsilon x$ remains concave for every $\varepsilon \in \mathbb{R}$, satisfies $(h + \varepsilon x)(0) = h(0) \ge 0$, remains strictly positive on a core neighborhood for $|\varepsilon|$ small, stays strictly negative near $B$ (if $B > 1$, or keeps positivity on $(0, 1]$ when $B = 1$ and $h(1) > 0$, while if $B = 1$ and $h(1) = 0$ then $\varepsilon > 0$ preserves positivity on $(0, 1]$ and $\varepsilon < 0$ creates a small negative wing near $1$), and satisfies $h + \varepsilon x \le 1 - (1 - |\varepsilon|)x \to -\infty$ when $B = \infty$ and $|\varepsilon| < 1/2$. Because both signs $\varepsilon > 0$ and $\varepsilon < 0$ are admissible regardless of $h(0)$ or $B$, maximality forces $\int_0^B x f\,dx = 0$.
- For $g(x) = 1$, $h + \varepsilon$ remains concave with $(h + \varepsilon)(0) = h(0) + \varepsilon > 0$ for every $\varepsilon > 0$, stays positive on $(0, 1)$, and remains negative near $B$ for sufficiently small $\varepsilon > 0$ when $B > 1$ (since $h(x) \le 1 - x$ on $[1, B)$). Maximality under $\varepsilon \to 0^+$ therefore forces $\int_0^B f\,dx \le 0$. Whenever $h(0) > 0$, small negative shifts $\varepsilon \in (-h(0), 0)$ also preserve $(h + \varepsilon)(0) > 0$ and positivity near a core supremum point, giving $\int_0^B f\,dx = 0$. Combining both cases gives $h(0) \int_0^B f\,dx = 0$. $\square$

The four moment constraints in (6) now combine with the differential equations to determine the global sign profile of $f$.

## Riccati flux shape {#sec.riccati}

Because $n, u > 0$ on $(0, B)$, define for $x \in (0, B)$ the nonlinear Riccati flux quotients
$$Z_n(x) := \left|\frac{n'(x)}{n(x)}\right|^{p-2} \frac{n'(x)}{n(x)}, \qquad Z_u(x) := \left|\frac{u'(x)}{u(x)}\right|^{p-2} \frac{u'(x)}{u(x)}. \tag{7}$$
Notice that $n$ and $u$ are $C^1$ on $(0, B)$ (since their fluxes $F_y := |y'|^{p-2}y'$ satisfy $F_y' = -\lambda h y^{p-1} \in C((0, B))$, giving $F_y \in C^1((0, B))$ and $y' = |F_y|^{q-2}F_y \in C((0, B))$) with $y > 0$ on $(0, B)$, so $Z_y = F_y / y^{p-1} \in W^{1,1}_{\mathrm{loc}}(0, B)$ satisfies the Riccati equation
$$Z_y'(x) = -\lambda h(x) - (p - 1)|Z_y(x)|^q, \qquad q := \frac{p}{p - 1} > 1, \tag{8}$$
almost everywhere on $(0, B)$, for $(y, \lambda) = (n, N)$ and $(u, D)$. Subtracting (8) for $n$ from (8) for $u$ gives
$$(Z_u - Z_n)'(x) = -(D - N) h(x) - c(x)\bigl(Z_u(x) - Z_n(x)\bigr), \tag{9}$$
where $c(x) := \int_0^1 \phi'\bigl((1 - \theta)Z_n(x) + \theta Z_u(x)\bigr)\,d\theta$ and $\phi(z) := (p-1)|z|^q \in C^1(\mathbb{R})$ has derivative $\phi'(z) = p |z|^{q-2} z$.

```{=latex}
\begin{lemma}[Riccati flux reversal and $+,-,+$ sign pattern]\label{lem:flux}
```

Let $h \in \mathcal{H}$ with $B > 1$ satisfy $\int_0^B h f\,dx = 0$, $\int_0^B x f\,dx = 0$, and $\int_0^B f\,dx \le 0$ for its normalized eigenmodes $f = n^p - u^p$ from (5) (in particular, any maximizer of $D/N$ on $\mathcal{H}$ by Lemma \ref{lem:moments}). Then:
1. For every $t \in [1, B)$, minimizing over $v \in W^{1,p}_{\mathrm{loc}}([t, B))$ with $v(t) = 1$, $v(B^-) = 0$, and $\int_t^B (|v'|^p + \lambda |h| |v|^p)\,dx < \infty$ gives
   $$-Z_y(t) = J_\lambda(y / y(t); t) := \inf_{\substack{v(t)=1,\, v(B^-)=0 \\ \int_t^B (|v'|^p + \lambda |h| |v|^p)\,dx < \infty}} \int_t^B \bigl(|v'|^p + \lambda |h| |v|^p\bigr)\,dx, \tag{10}$$
   and consequently $Z_u(t) < Z_n(t)$ for all $t \in [1, B)$.
2. There is a unique turning point $c \in (0, 1)$ where $Z_u(c) = Z_n(c)$, with $Z_u > Z_n$ on $(0, c)$ and $Z_u < Z_n$ on $(c, B)$. Hence $u/n$ is strictly increasing on $(0, c)$ and strictly decreasing on $(c, B)$.
3. The density difference $f = n^p - u^p$ has exactly two sign changes on $(0, B)$, at points $0 < a < b < B$, with $f > 0$ on $(0, a)$, $f < 0$ on $(a, b)$, and $f > 0$ on $(b, B)$.

```{=latex}
\end{lemma}
```

<!-- statement
id: lem.flux
label: PROVED
-->

*Proof of Lemma \ref{lem:flux}.* (1) Fix $t \in [1, B)$. On $[t, B)$, $h(x) \le 1 - x < 0$ for $x > 1$, so the flux $F_{\tilde{y}} := |\tilde{y}'|^{p-2}\tilde{y}'$ of $\tilde{y}(x) := y(x)/y(t)$ satisfies $F_{\tilde{y}}' = \lambda |h| \tilde{y}^{p-1} > 0$ on $(1, B)$. Because $\tilde{y} > 0$ on $[t, B)$ and $\tilde{y}(B^-) = 0$, $\tilde{y}'$ must be strictly negative on $[t, B)$ (if $\tilde{y}'(x_0) \ge 0$ at some $x_0 \in [t, B)$, $F_{\tilde{y}}' > 0$ forces $\tilde{y}' > 0$ on $(x_0, B)$, contradicting $\tilde{y}(B^-) = 0$). Hence $F_{\tilde{y}}$ is strictly increasing and negative on $[t, B)$, so $|F_{\tilde{y}}(R)| \le -Z_y(t) < \infty$ for all $R \in [t, B)$. Integrating the Euler-Lagrange equation for $\tilde{y}$ against $\tilde{y}$ on $[t, R]$ gives
$$\int_t^R \bigl(|\tilde{y}'|^p + \lambda |h| \tilde{y}^p\bigr)\,dx = -Z_y(t) + \tilde{y}(R) F_{\tilde{y}}(R).$$
Since $\tilde{y}(R) \to 0$ as $R \uparrow B$ while $F_{\tilde{y}}(R)$ remains uniformly bounded by $-Z_y(t)$, we have $\tilde{y}(R) F_{\tilde{y}}(R) \to 0$ as $R \uparrow B$, and letting $R \uparrow B$ yields $J_\lambda(\tilde{y}; t) = -Z_y(t)$.

To prove optimality of $\tilde{y}$ for (10), let $v \in W^{1,p}_{\mathrm{loc}}([t, B))$ be any admissible competitor with $v(t) = 1$, $v(B^-) = 0$, and finite energy. Cutting off $|v|$ near $B$ as in Proposition \ref{prop:attain} produces compactly supported competitors $v_\delta$ supported in $[t, R]$ ($R < B$) whose energies converge to $\int_t^B (|v'|^p + \lambda |h| |v|^p)\,dx$. For each such $R \in (t, B)$, let $v_R \in W^{1,p}([t, R])$ be the unique nonnegative minimizer of $\int_t^R (|\varphi'|^p + \lambda |h| |\varphi|^p)\,dx$ subject to $\varphi(t) = 1$ and $\varphi(R) = 0$. Since $(v_R - \tilde{y})_+ \in W_0^{1,p}(t, R)$ (note $v_R(R) = 0 < \tilde{y}(R)$), testing the weak Euler-Lagrange equations for $v_R$ and $\tilde{y}$ against $(v_R - \tilde{y})_+$ and subtracting yields
$$\int_{\{v_R > \tilde{y}\}} \Bigl(\bigl(|v_R'|^{p-2}v_R' - |\tilde{y}'|^{p-2}\tilde{y}'\bigr)(v_R' - \tilde{y}') + \lambda |h| (v_R^{p-1} - \tilde{y}^{p-1})(v_R - \tilde{y})\Bigr)\,dx = 0,$$
forcing $v_R \le \tilde{y}$ on $[t, R]$. As $v_R(t) = \tilde{y}(t) = 1$, this implies $v_R'(t) \le \tilde{y}'(t) < 0$, and integrating the equation for $v_R$ on $[t, R]$ gives $\int_t^R (|\varphi'|^p + \lambda |h| |\varphi|^p)\,dx \ge \int_t^R (|v_R'|^p + \lambda |h| v_R^p)\,dx = -|v_R'(t)|^{p-2}v_R'(t) \ge -Z_y(t)$ for $\varphi = v_\delta$. Letting $\delta \to 0^+$ establishes $\int_t^B (|v'|^p + \lambda |h| |v|^p)\,dx \ge -Z_y(t)$, proving (10). Testing $\tilde{u} = u/u(t)$ in the $N$-functional then yields
$$-Z_n(t) \le \int_t^B \bigl(|\tilde{u}'|^p + N |h| \tilde{u}^p\bigr)\,dx = -Z_u(t) - (D - N)\int_t^B |h| \tilde{u}^p\,dx < -Z_u(t)$$
because $D > N$, $|h| > 0$ on $(1, B)$, and $\tilde{u} > 0$ on $[t, B)$. Thus $Z_u(t) < Z_n(t)$ for all $t \in [1, B)$.

(2) On $(0, 1)$, let $I(x) := \exp(\int_{1/2}^x c(s)\,ds) > 0$, where $c \in L^1_{\mathrm{loc}}(0, 1)$ satisfies $I'(x) = c(x) I(x)$. By (9),
$$\bigl(I(x)(Z_u(x) - Z_n(x))\bigr)' = -(D - N) I(x) h(x) < 0 \qquad \text{on } (0, 1),$$
so $I(Z_u - Z_n)$ is strictly decreasing on $(0, 1)$. As $x \to 0^+$, $n'(0) = 0$ gives $Z_n(x) \to 0$, whereas $u(0) = 0$ and $u'(0) > 0$ (if $u'(0) = 0$, local energy uniqueness forces $u \equiv 0$) give $Z_u(x) \to +\infty$. Since $Z_u(1) - Z_n(1) < 0$ by part (1), $Z_u - Z_n$ vanishes at a unique $c \in (0, 1)$, staying positive on $(0, c)$ and negative on $(c, B)$. Because $(u/n)' = (u/n)(u'/u - n'/n)$ shares the sign of $Z_u - Z_n$, $u/n$ strictly increases on $(0, c)$ and strictly decreases on $(c, B)$.

(3) Since $u(0) = 0 < n(0)$, $f(0) = n(0)^p > 0$. By monotonicity of $u/n$, $f = n^p(1 - (u/n)^p)$ can change sign at most twice on $(0, B)$:
- If $f$ never changes sign, then $f \ge 0$ on $(0, B)$ with $f(0) > 0$, contradicting $\int_0^B f \le 0$ assumed in Lemma \ref{lem:flux}.
- If $f$ changes sign exactly once at $a \in (0, B)$, then $(x - a)f(x) \le 0$ on $(0, B)$ and $(x - a)f(x) < 0$ on $(0, a)$. Yet the moment hypotheses $\int_0^B x f\,dx = 0$ and $\int_0^B f\,dx \le 0$ give
  $$\int_0^B (x - a)f(x)\,dx = \int_0^B x f(x)\,dx - a \int_0^B f(x)\,dx = -a \int_0^B f(x)\,dx \ge 0,$$
  a contradiction.
Hence $f$ changes sign twice at $0 < a < b < B$, with $f > 0$ on $(0, a)$, $f < 0$ on $(a, b)$, and $f > 0$ on $(b, B)$. $\square$

Figure \ref{fig:riccati} (left panel) illustrates Lemma \ref{lem:flux} directly for $h(x) = 1 - x$ at $p = 1.5, 2.0, 2.5$: $Z_u - Z_n$ crosses zero once inside the positive core $(0, 1)$ and remains strictly negative across the entire negative wing $[1, B)$.

![Left: Riccati flux difference $Z_u(x) - Z_n(x)$ on $[0.22, B - 0.08]$ ($B = 2.4$, $h(x) = 1 - x$) for $p = 1.5, 2.0, 2.5$, crossing zero uniquely inside $(0, 1)$ and remaining negative throughout $[1, B)$. Right: finite-wall monotonicity $\partial_B \log(D/N) = (p-1)(|n'(B)|^p/N - |u'(B)|^p/D) > 0$ versus wall position $B$ (curves) matching centered finite differences (open circles) across $p = 1.5, 2.0, 2.5$.\label{fig:riccati}](figures/fig2_riccati_wall_gain.png){width=94%}

<!-- audio-description
Figure 2 has two panels. Left panel shows the Riccati flux difference Z_u(x) - Z_n(x) on [0.22, 2.32] for B = 2.4 and p = 1.5 (dash-dotted green), 2.0 (solid blue), and 2.5 (dashed orange). The positive core (0, 1) is shaded light blue and the negative wing (1, 2.32) is shaded light orange, separated by a vertical dotted line at x = 1. All three curves cross zero once inside (0, 1) and stay strictly negative on [1, B). Right panel plots wall position B from 1.2 to 3.05 against the wall-extension derivative d_B log(D/N) from 0 to 0.92. All three curves remain strictly positive for all finite B, with open circle centered finite-difference markers lying directly on the analytical curves.
-->

The right panel of Figure \ref{fig:riccati} confirms the wall-extension derivative identity derived in Section \ref{sec.wall}, showing close agreement between the analytical boundary derivative and centered finite differences (within $3.2 \times 10^{-6}$ relative error at the benchmark points of Table \ref{tab:checks} for step $2 \times 10^{-3}$, and within $5 \times 10^{-5}$ across the plotted grid of Figure \ref{fig:riccati} for step $3 \times 10^{-3}$).

## Secant rigidity and $B = 1$ exclusion {#sec.secant}

We now show that any maximizer $h \in \mathcal{H}$ must equal the pure affine profile $1 - x$ on $[0, B]$ with $B > 1$.

```{=latex}
\begin{lemma}[Secant rigidity and $B = 1$ exclusion]\label{lem:secant}
```

At any maximizer $h \in \mathcal{H}$ of $D/N$, we have $B > 1$ and $h(x) = 1 - x$ for all $x \in [0, B)$. In particular, no finite singular wall or curved concave profile can maximize $D/N$.

```{=latex}
\end{lemma}
```

<!-- statement
id: lem.secant
label: PROVED
-->

*Proof.* First suppose $B = 1$, so $h \ge 0$ on $[0, 1]$ with $h > 0$ on $(0, 1)$. Near $x = 1$, both $n$ and $u$ vanish at $1$ with strictly negative derivatives $n'(1) = -\alpha_n < 0$ and $u'(1) = -\alpha_u < 0$ (since $(|y'|^{p-2}y')' = -\lambda h y^{p-1} \le 0$ on $(0, 1)$ and $y > 0$ on $(0, 1)$, $|y'|^{p-2}y'$ is nonincreasing and cannot stay nonnegative near $1$). Integrating $(|y'|^{p-2}y')' = -\lambda h y^{p-1} = O((1 - x)^{p-1})$ from $x$ to $1$ gives $|y'(x)|^{p-2}y'(x) = -\alpha_y^{p-1} + O((1 - x)^p)$, whence $y'(x) = -\alpha_y + O((1 - x)^p)$ and $y(x) = \alpha_y(1 - x) + O((1 - x)^{p+1})$. Dividing yields
$$\frac{y'(x)}{y(x)} = -\frac{1}{1 - x} + O\bigl((1 - x)^{p-1}\bigr), \qquad Z_y(x) = -\frac{1}{(1 - x)^{p-1}} + O(1) \qquad (x \to 1^-).$$
Thus $Z_u(x) - Z_n(x) = O(1)$ as $x \to 1^-$, while the integrand $c(s)$ in (9) satisfies
$$c(s) = -p\left(\frac{1}{(1-s)^{p-1}}\right)^{\frac{1}{p-1}}\bigl(1 + O\bigl((1-s)^{p-1}\bigr)\bigr) = -\frac{p}{1 - s} + O\bigl((1-s)^{p-2}\bigr).$$
Because $p > 1$, the remainder $(1 - s)^{p-2}$ is integrable on $[1/2, 1]$, so $I(x) = \exp(\int_{1/2}^x c(s)\,ds) = \kappa(1 - x)^p(1 + o(1))$ as $x \to 1^-$ for a constant $\kappa > 0$. Consequently $\lim_{x \to 1^-} I(x)(Z_u(x) - Z_n(x)) = 0$. Integrating $(I(Z_u - Z_n))' = -(D - N) I h < 0$ from $x$ to $1$ gives
$$I(x)\bigl(Z_u(x) - Z_n(x)\bigr) = (D - N) \int_x^1 I(s) h(s)\,ds > 0 \qquad \forall x \in (0, 1).$$
Hence $u/n$ is strictly increasing on all of $(0, 1)$, so $f = n^p - u^p$ can change sign at most once on $(0, 1)$, contradicting Lemma \ref{lem:moments} exactly as in the proof of Lemma \ref{lem:flux}(3). Thus $B > 1$.

With $B > 1$, Lemma \ref{lem:flux}(3) provides the two sign-change points $0 < a < b < B$ of $f$ ($+,-,+)$. Let $L(x) := A + C x$ be the unique affine secant line interpolating $h$ at $a$ and $b$, i.e., $L(a) = h(a)$ and $L(b) = h(b)$. By concavity of $h$ on $[0, B)$:

- $h(x) \le L(x)$ on $[0, a]$ (so $A = L(0) \ge h(0) \ge 0$), $h(x) \ge L(x)$ on $[a, b]$, and $h(x) \le L(x)$ on $[b, B)$;
- since $f > 0$ on $(0, a)$, $f < 0$ on $(a, b)$, and $f > 0$ on $(b, B)$, the product $(h(x) - L(x)) f(x) \le 0$ holds pointwise for all $x \in (0, B)$.

On the other hand, Lemma \ref{lem:moments} yields
$$\int_0^B \bigl(h(x) - L(x)\bigr) f(x)\,dx = \int_0^B h f\,dx - A \int_0^B f\,dx - C \int_0^B x f\,dx = -A \int_0^B f\,dx \ge 0,$$
because $A \ge 0$ and $\int_0^B f\,dx \le 0$. Since $(h - L)f \le 0$ everywhere on $(0, B)$ and its integral is $\ge 0$, we must have $(h - L)f = 0$ almost everywhere on $(0, B)$ and $A \int_0^B f\,dx = 0$. Because $f(x) \neq 0$ on $(0, a) \cup (a, b) \cup (b, B)$ and $h, L$ are continuous on $[0, B)$ (with $h(0) = \lim_{x \to 0^+} h(x)$ by definition of $\mathcal{H}$), $h(x) = L(x) = A + C x$ holds for every $x \in [0, B)$, including $x = 0$. In particular, $h(0) = A$, $\sup_{(0, 1)} h = 1$ with $h(1) = 0$ and $h > 0$ on $(0, 1)$ forces $A = 1$ and $C = -1$, so $h(x) = 1 - x$ on $[0, B)$. $\square$

# Finite-wall monotonicity and the recessive $p$-Airy limit {#sec.wall_airy}

## Elimination of finite affine walls {#sec.wall}

By Lemma \ref{lem:secant}, the only candidate maximizers in $\mathcal{H}$ are the affine profiles $h_B(x) = 1 - x$ on $[0, B]$ with $1 < B \le \infty$. We now eliminate every finite wall $1 < B < \infty$.

```{=latex}
\begin{lemma}[Finite-wall derivative and global positivity]\label{lem:wall}
```

For $h_B(x) = 1 - x$ on $[0, B]$ with $1 < B < \infty$, let $n$ and $u$ be the positive `ND` and `DD` principal eigenfunctions for $N(B) = N(h_B)$ and $D(B) = D(h_B)$ normalized by $\int_0^B (1 - x) n^p\,dx = \int_0^B (1 - x) u^p\,dx = 1$. Then $B \mapsto N(B)$ and $B \mapsto D(B)$ are differentiable on $(1, \infty)$ with
$$\frac{d}{dB} \log \frac{D(B)}{N(B)} = (p - 1)\left(\frac{|n'(B)|^p}{N(B)} - \frac{|u'(B)|^p}{D(B)}\right) > 0 \qquad \forall B \in (1, \infty). \tag{11}$$
In particular, no finite affine wall $h_B$ ($1 < B < \infty$) can maximize $D/N$ in $\mathcal{H}$.

```{=latex}
\end{lemma}
```

<!-- statement
id: lem.wall
label: PROVED
-->

*Proof.* Rescale $[0, B]$ to the fixed interval $[0, 1]$ via $x = B t$, setting $\tilde{h}_B(t) := 1 - B t$. Then $N(B) = B^{-p} N(\tilde{h}_B)$ and $D(B) = B^{-p} D(\tilde{h}_B)$, so $\log(D(B)/N(B)) = \log(D(\tilde{h}_B)/N(\tilde{h}_B))$. Varying $B$ to $B + \varepsilon$ changes $\tilde{h}_B(t)$ by $-\varepsilon t$; applying the exact variational squeeze argument of Lemma \ref{lem:moments} on $[0, 1]$ yields
$$\frac{d}{dB} \log N(B) = -\frac{p}{B} + \int_0^1 t \tilde{n}(t)^p\,dt = -\frac{p}{B} + \frac{1}{B} \int_0^B x n(x)^p\,dx, \qquad \frac{d}{dB} \log D(B) = -\frac{p}{B} + \frac{1}{B} \int_0^B x u(x)^p\,dx,$$
where $\tilde{n}, \tilde{u}$ satisfy $\int_0^1 \tilde{h}_B \tilde{y}^p\,dt = 1$, i.e., $\tilde{y}(t) = B^{1/p} y(B t)$.

To evaluate $\int_0^B x y(x)^p\,dx$ for any solution $y \in \{n, u\}$ of $-(|y'|^{p-2}y')' = \lambda (1 - x) y^{p-1}$ with $\int_0^B (1 - x) y^p\,dx = 1$, note that multiplying the ODE by $y'$ gives the flux-energy identity
$$\frac{d}{dx}\left(\frac{p - 1}{p} |y'(x)|^p + \frac{\lambda}{p} (1 - x) y(x)^p\right) = -\frac{\lambda}{p} y(x)^p.$$
Multiplying by $x$ and integrating by parts on $[0, B]$, using $y(B) = 0$ and the boundary term $[x \cdot \frac{p-1}{p}|y'|^p]_0^B = B \frac{p-1}{p} |y'(B)|^p$, we obtain
$$B \frac{p - 1}{p} |y'(B)|^p - \int_0^B \left(\frac{p - 1}{p} |y'|^p + \frac{\lambda}{p} (1 - x) y^p\right)\,dx = -\frac{\lambda}{p} \int_0^B x y^p\,dx.$$
Since $\int_0^B |y'|^p\,dx = \lambda \int_0^B (1 - x) y^p\,dx = \lambda$, the middle integral simplifies to $\int_0^B (\frac{p-1}{p}|y'|^p + \frac{\lambda}{p}(1-x)y^p)\,dx = \lambda$. Dividing by $-\lambda B / p$ gives
$$\frac{1}{B} \int_0^B x y(x)^p\,dx = \frac{p}{B} - \frac{p - 1}{\lambda} |y'(B)|^p.$$
Thus $\frac{d}{dB} \log N(B) = -\frac{p-1}{N(B)} |n'(B)|^p$ and $\frac{d}{dB} \log D(B) = -\frac{p-1}{D(B)} |u'(B)|^p$; subtracting the first from the second cancels the $p/B$ term and yields the derivative formula in (11):
$$\frac{d}{dB} \log \frac{D(B)}{N(B)} = \frac{1}{B} \int_0^B x \bigl(u(x)^p - n(x)^p\bigr)\,dx = -\frac{1}{B} \int_0^B x f(x)\,dx = (p - 1)\left(\frac{|n'(B)|^p}{N(B)} - \frac{|u'(B)|^p}{D(B)}\right).$$

To prove that this derivative is strictly positive for all $B \in (1, \infty)$, suppose first that $B_0 \in (1, \infty)$ is a critical point of $R(B) := \log(D(B)/N(B))$, so $R'(B_0) = 0$. The formula above immediately forces $\int_0^{B_0} x f(x)\,dx = 0$, and adding to $\int_0^{B_0} (1 - x) f(x)\,dx = 0$ yields $\int_0^{B_0} f(x)\,dx = 0$ as well. Consequently, $h_{B_0}$ satisfies all hypotheses of Lemma \ref{lem:flux}, forcing $f = n^p - u^p > 0$ on a terminal interval $(b, B_0)$. Applying the double-zero contraction argument of Lemma \ref{lem:bounds} reflected from $B_0$ to $(|u'|^{p-2}u')' = D(B_0)(x - 1) u^{p-1}$ shows $u'(B_0) \neq 0$, hence $|n'(B_0)| = \lim_{x \to B_0^-} n(x)/(B_0 - x) \ge \lim_{x \to B_0^-} u(x)/(B_0 - x) = |u'(B_0)| > 0$. Since $0 < N(B_0) < D(B_0)$ and $p > 1$, (11) gives $R'(B_0) > 0$, contradicting $R'(B_0) = 0$.

Therefore $R'(B)$ never vanishes on $(1, \infty)$. By Darboux's theorem (the intermediate value property for derivatives), $R'(B)$ maintains a constant strict sign on all of $(1, \infty)$. If $R'(B) < 0$ everywhere on $(1, \infty)$, then $R(B) < \lim_{s \downarrow 1^+} R(s) = \log(D(h_1)/N(h_1))$ for every $B \in (1, \infty)$ (by Proposition \ref{prop:attain} applied to $h_s \to h_1$ as $s \downarrow 1^+$) and likewise $\lim_{B \to \infty} R(B) < \log(D(h_1)/N(h_1))$, implying that $h_1$ strictly beats every $h_B$ ($1 < B \le \infty$) and contradicting Proposition \ref{prop:attain} together with Lemma \ref{lem:secant} (which excludes $B = 1$ as a maximizer in $\mathcal{H}$). Hence $R'(B) > 0$ globally on $(1, \infty)$, and no finite wall $h_B$ can maximize $D/N$. $\square$

## Recessive $p$-Airy limit and proofs of Theorems \ref{thm:main} and \ref{thm:sharp} {#sec.airy}

*Proof of Theorem \ref{thm:main}.* By Lemma \ref{lem:cut}, Proposition \ref{prop:attain}, Lemma \ref{lem:secant}, and Lemma \ref{lem:wall}, the unique maximizer of $D/N$ on $\mathcal{H}$ is the infinite affine profile $h_\infty(x) = 1 - x$ on $[0, \infty)$. For $y \in \{n, u\}$ solving $-(|y'|^{p-2}y')' = \lambda (1 - x) y^{p-1}$ on $(0, \infty)$ with $y \in \mathcal{V}_{\mathrm{ND}}(h_\infty)$ (or $\mathcal{V}_{\mathrm{DD}}(h_\infty)$), set $t := \lambda^{1/(p+1)}(x - 1)$ and $Y(t) := y(1 + \lambda^{-1/(p+1)} t)$. Since $Y'(t) = \lambda^{-1/(p+1)} y'(x)$ and $(|Y'|^{p-2}Y')'(t) = \lambda^{-p/(p+1)} (|y'|^{p-2}y')'(x) = \lambda^{-p/(p+1)} (-\lambda(1-x)y^{p-1})$, $Y$ solves the $p$-Airy equation
$$\bigl(|Y'|^{p-2} Y'\bigr)' = t |Y|^{p-2} Y \quad \text{on } (-\lambda^{1/(p+1)}, +\infty), \qquad \lim_{t \to +\infty} Y(t) = 0,$$
with $\int_0^\infty (|Y'|^p + t |Y|^p)\,dt < \infty$.

To verify uniqueness and global continuation of the recessive branch, let $Y$ be any nontrivial decaying solution of $(|Y'|^{p-2}Y')' = t |Y|^{p-2}Y$ on $[0, \infty)$ with $\lim_{t \to +\infty} Y(t) = 0$. Then $Y$ cannot vanish on $[0, \infty)$: if $Y(t_0) = 0$ at some $t_0 \ge 0$, nontriviality and the double-zero contraction bound of Lemma \ref{lem:bounds} force $Y'(t_0) \neq 0$, and after replacing $Y$ by $-Y$ so $Y'(t_0) > 0$, we have $F(t_0) > 0$ and $F'(t) = t Y(t)^{p-1} > 0$ while $Y > 0$, keeping $Y'(t) > Y'(t_0) > 0$ for all $t > t_0$ and forcing $Y(t) \to +\infty$, contradicting decay. Orienting $Y > 0$ on $[0, \infty)$, the same outgoing sign argument forces $Y'(t) < 0$ everywhere on $[0, \infty)$ (if $Y'(t_0) \ge 0$ at any $t_0 \ge 0$, then $F > 0$ and $Y' > 0$ on $(t_0, \infty)$). Thus $F(t) < 0$ increases strictly on $(0, \infty)$ and stays uniformly bounded ($F(0) \le F(t) < 0$), so $Y(R) F(R) \to 0$ as $R \to +\infty$; integrating $(Y F)' = |Y'|^p + t |Y|^p$ on $[0, R]$ and letting $R \to +\infty$ yields $\int_0^\infty (|Y'|^p + t |Y|^p)\,dt = -Y(0)F(0) < \infty$. Normalizing $Y(0) = 1$, applying the variational argument of Lemma \ref{lem:flux}(1) in the translated variable $x = 1 + t$ with $\lambda = 1$ and $h(x) = 1 - x$ (so $t = 0$ corresponds to $x = 1$) shows that $Y|_{[0, \infty)}$ is the unique minimizer of the strictly convex coercive tail functional $\int_0^\infty (|v'|^p + t|v|^p)\,dt$ subject to $v(0) = 1$ with finite weighted energy. In the first-order system
$$Y' = |F|^{q-2}F, \qquad F' = t |Y|^{p-2}Y \qquad \left(F := |Y'|^{p-2}Y',\; q := \frac{p}{p-1}\right),$$
the energy $E(t) := |Y(t)|^p + |F(t)|^q$ satisfies $|(|Y|^p)'| = p|Y|^{p-1}|F|^{q-1} \le (p-1)|Y|^p + |F|^q$ and $|(|F|^q)'| = q|t||F|^{q-1}|Y|^{p-1} \le |t|\bigl((q-1)|F|^q + |Y|^p\bigr)$ a.e. by Young's inequality, giving a linear Gronwall bound on every $[-T, 0]$ and global existence on $(-\infty, 0]$. Uniqueness across $(-\infty, 0]$ follows locally at every $(Y_0, F_0) \neq (0, 0)$ because: wherever $Y \neq 0$, $Z := F / (|Y|^{p-2}Y)$ satisfies the locally Lipschitz Riccati ODE $Z' = t - (p-1)|Z|^q$ and recovers $Y'/Y = |Z|^{q-2}Z$; wherever $F \neq 0$, $r := Y / (|F|^{q-2}F)$ satisfies the locally Lipschitz ODE $r' = 1 - \frac{t}{p-1}|r|^p$ (since $p > 1$) and recovers $F'/F = t|r|^{p-2}r$; and double zeros $(Y, F) = (0, 0)$ are excluded by Lemma \ref{lem:bounds}. Hence every nontrivial decaying solution on $[0, \infty)$ is unique up to a nonzero scalar multiple, and every positive eigenmode $y \in \mathcal{V}_{\mathrm{ND}}(h_\infty) \cup \mathcal{V}_{\mathrm{DD}}(h_\infty)$ is a positive scalar multiple of this unique canonical recessive branch $Y$ normalized by $Y(0) = 1$ (at $p = 2$, $Y(t) = \mathrm{Ai}(t)/\mathrm{Ai}(0)$). On $(-\infty, 0)$, $(|Y'|^{p-2}Y')' = t |Y|^{p-2} Y < 0$ while $Y > 0$ implies that as $t$ decreases leftward from $0$ (starting with $Y'(0) < 0$), $|Y'|^{p-2}Y'$ increases strictly toward zero, reaching the first stationary point $Y'(a'_{1,p}) = 0$ at a finite $t = a'_{1,p} < 0$ (otherwise $Y$ stays concave and decreasing on $(-\infty, 0)$ with $F$ increasing past $0$, impossible). To the left of $a'_{1,p}$, $Y'(t) > 0$ on $(a_{1,p}, a'_{1,p})$ and $F$ continues increasing, forcing $Y(t)$ to decrease strictly to its first zero $Y(a_{1,p}) = 0$ at $a_{1,p} < a'_{1,p} < 0$. Thus $|a_{1,p}| = -a_{1,p} > |a'_{1,p}| = -a'_{1,p} > 0$, and matching $t(0) = -\lambda^{1/(p+1)}$ gives:

- for the `ND` boundary condition $n'(0) = 0$ ($Y'(-\lambda^{1/(p+1)}) = 0$ with $n > 0$ on $[0, \infty)$), $N(h_\infty)^{1/(p+1)} = |a'_{1,p}|$, i.e., $N(h_\infty) = |a'_{1,p}|^{p+1}$;
- for the `DD` boundary condition $u(0) = 0$ ($Y(-\lambda^{1/(p+1)}) = 0$ with $u > 0$ on $(0, \infty)$), $D(h_\infty)^{1/(p+1)} = |a_{1,p}|$, i.e., $D(h_\infty) = |a_{1,p}|^{p+1}$.

Hence
$$\Lambda_p^* = \frac{D(h_\infty)}{N(h_\infty)} = \left(\frac{|a_{1,p}|}{|a'_{1,p}|}\right)^{p+1} = C_p.$$
At $p = 2$, $(|Y'|^{p-2}Y')' = Y'' = t Y$ is the classical Airy differential equation, whose decaying solutions are scalar multiples of $\mathrm{Ai}(t)$ on $(0, \infty)$ (yielding $Y(t) = \mathrm{Ai}(t)/\mathrm{Ai}(0)$ when normalized by $Y(0) = 1$), giving $C_2 = (|a_1|/|a_1'|)^3 = 12.0874740408540777\dots$ (rounded to sixteen decimal places).

Finally, to prove strict inequality $\lambda_{2,p}^+(w)/\lambda_{1,p}^+(w) < C_p$ for every continuous concave weight $w$ on $[-1, 1]$ with $\max_{[-1, 1]} w > 0$, apply Lemma \ref{lem:cut}: on each normalized half-piece $h_i \in \mathcal{H}$ ($i \in \{L, R\}$), the wall $B_i$ is finite ($B_i = |I_i| / L_i < \infty$, with bounded weight $h_i(B_i) > -\infty$). By Lemma \ref{lem:secant} and Lemma \ref{lem:wall}, no element of $\mathcal{H}$ with finite wall $B_i < \infty$ can attain $\Lambda_p^* = C_p$, so $D_i / N_i < C_p$ for both $i \in \{L, R\}$, and (3) gives $\lambda_{2,p}^+(w)/\lambda_{1,p}^+(w) < C_p$. $\square$

*Proof of Theorem \ref{thm:sharp}.* (1) Strictness on $[-1, 1]$ was just proved. For exhaustion, let $w_b(x) = 1 - b|x|$ ($b > 1$). By evenness of $w_b$, $\lambda_{1,p}^+(w_b)$ and $\lambda_{2,p}^+(w_b)$ coincide with the `ND` and `DD` principal eigenvalues on $[0, 1]$, which rescale by $t = b x$ to $N(h_b)$ and $D(h_b)$ on $[0, b]$ for $h_b(t) = 1 - t$ (multiplied by $b^p$). By the convergence proof of Proposition \ref{prop:attain} applied to $h_b$ as $b \to \infty$, $N(h_b) \to N(h_\infty)$ and $D(h_b) \to D(h_\infty)$, so $\lambda_{2,p}^+(w_b)/\lambda_{1,p}^+(w_b) \to D(h_\infty)/N(h_\infty) = C_p$.

Now let $\varepsilon_b \neq 0$ satisfy $\varepsilon_b = o(b)$ as $b \to \infty$, and set $w_{b,\varepsilon_b}(x) = 1 - b|x| + \varepsilon_b x$. In the rescaled coordinate $t = b x$ on $(-b, b)$, $b^{-p} \lambda_{k,p}^+(w_{b,\varepsilon_b})$ ($k = 1, 2$) are the first two positive Dirichlet eigenvalues of $-(|v'|^{p-2}v')' = \Lambda (1 - |t| + (\varepsilon_b/b) t) |v|^{p-2} v$ on $(-b, b)$. For any $\eta \in (0, 1/2)$ and all sufficiently large $b$, the pointwise weight sandwich
$$1 - (1 + \eta)|t| \le 1 - |t| + \frac{\varepsilon_b}{b} t \le 1 - (1 - \eta)|t| \qquad (t \in [-b, b])$$
holds everywhere on $[-b, b]$. For any two weights $W_1, W_2 \in L^\infty(-b, b)$ positive on sets of positive measure with $W_1 \le W_2$ a.e. on $(-b, b)$, every $v \in W_0^{1,p}(-b, b)$ with $\int W_1 |v|^p > 0$ satisfies $\int |v'|^p / \int W_2 |v|^p \le \int |v'|^p / \int W_1 |v|^p$; taking the reciprocal infimum for $\lambda_{1,p}^+$ and the Ljusternik-Schnirelmann minimax (or Courant-Fischer min-max at $p = 2$) for $\lambda_{2,p}^+$ ([ACM02, Lemma 1 and Corollary 1; Cue01]) gives $\lambda_{k,p}^+(W_2) \le \lambda_{k,p}^+(W_1)$ ($k = 1, 2$). Rescaling $s = (1 \pm \eta) t$ maps $(-b, b)$ to $(-(1 \pm \eta)b, (1 \pm \eta)b)$ and multiplies eigenvalues by $(1 \pm \eta)^p$, giving
$$(1 - \eta)^p N(h_{(1-\eta)b}) \le b^{-p} \lambda_{1,p}^+(w_{b,\varepsilon_b}) \le (1 + \eta)^p N(h_{(1+\eta)b})$$
and the corresponding two-sided bound with $D$ in place of $N$. Letting $b \to \infty$ first and then $\eta \to 0^+$ yields $\lim_{b \to \infty} b^{-p} \lambda_{1,p}^+(w_{b,\varepsilon_b}) = N(h_\infty)$ and $\lim_{b \to \infty} b^{-p} \lambda_{2,p}^+(w_{b,\varepsilon_b}) = D(h_\infty)$, so $\lambda_{2,p}^+(w_{b,\varepsilon_b})/\lambda_{1,p}^+(w_{b,\varepsilon_b}) \to C_p$ along genuinely asymmetric weights.

(2) For $w_{a,\epsilon}(x) = 1$ on $|x| < a$ and $-\epsilon$ on $a \le |x| \le 1$, test the even function $v_a(x) = 1$ on $|x| \le a$ and $v_a(x) = (1 - |x|)/(1 - a)$ on $a \le |x| \le 1$ in the Rayleigh quotient for $\lambda_{1,p}^+(w_{a,\epsilon})$. Then
$$\int_{-1}^1 |v_a'|^p\,dx = \frac{2}{(1 - a)^{p-1}}, \qquad \int_{-1}^1 w_{a,\epsilon} |v_a|^p\,dx = 2a - \frac{2\epsilon(1 - a)}{p + 1}.$$
Whenever $\epsilon = o(a)$ as $a \to 0^+$, the denominator is $2a(1 - o(1)) > 0$, giving $\lambda_{1,p}^+(w_{a,\epsilon}) \le (1 + o(1))/a$. Meanwhile, by simplicity of $\lambda_{2,p}^+(w_{a,\epsilon})$ ([ACM02, Theorem 1] for $p \neq 2$, Lemma \ref{lem:cut} for $p = 2$) and evenness of $w_{a,\epsilon}$, the eigenfunction $u_2$ satisfies $u_2(-x) = \pm u_2(x)$ and has a unique interior zero, forcing $u_2$ to be odd with $u_2(0) = u_2(1) = 0$ and $u_2 > 0$ on $(0, 1)$. On $(a, 1)$, $(|u_2'|^{p-2}u_2')' = \lambda_{2,p}^+ \epsilon u_2^{p-1} > 0$, so $u_2'$ cannot vanish on $[a, 1)$ (otherwise $u_2' > 0$ on $(x_0, 1)$, contradicting $u_2(1) = 0$). Hence $u_2'(a) < 0$, and the unique maximum of $u_2$ on $(0, 1)$ occurs at some $c \in (0, a)$, where $u_2(0) = 0$ and $u_2'(c) = 0$. On $(0, c)$, $w_{a,\epsilon} \equiv 1$ and $u_2$ satisfies $(p - 1)|u_2'|^p + \lambda_{2,p}^+ u_2^p = \lambda_{2,p}^+ u_2(c)^p$, separating variables to give $c = (\lambda_{2,p}^+)^{-1/p}(p - 1)^{1/p} \int_0^1 (1 - s^p)^{-1/p}\,ds = (\lambda_{2,p}^+)^{-1/p} \frac{(p-1)^{1/p}}{p} B(1/p, 1 - 1/p) = (\lambda_{2,p}^+)^{-1/p} \pi_p / 2$, where $\pi_p = 2\pi(p-1)^{1/p}/(p\sin(\pi/p))$. Thus $\lambda_{2,p}^+(w_{a,\epsilon}) = (\pi_p / (2c))^p \ge (\pi_p / (2a))^p$, and therefore
$$\frac{\lambda_{2,p}^+(w_{a,\epsilon})}{\lambda_{1,p}^+(w_{a,\epsilon})} \ge \frac{(\pi_p / 2)^p}{1 + o(1)}\, a^{-(p-1)} \to +\infty \qquad (a \to 0^+).$$
Finally, choosing $\delta = a^2 \in (0, a)$, the continuous ramp smoothing $w_{a,\epsilon,\delta}$ (linearly interpolating from $1$ at $|x| = a - \delta$ to $-\epsilon$ at $|x| = a$) satisfies the pointwise sandwich across both junctions $|x| = a - \delta$ and $|x| = a$:
$$w_{a-\delta,\epsilon}(x) \le w_{a,\epsilon,\delta}(x) \le w_{a,\epsilon}(x) \qquad \forall x \in [-1, 1].$$
By the weight monotonicity for bounded weights in part (1), $\lambda_{1,p}^+(w_{a,\epsilon,\delta}) \le \lambda_{1,p}^+(w_{a-\delta,\epsilon}) \le (1 + o(1))/(a - a^2) = (1 + o(1))/a$ and $\lambda_{2,p}^+(w_{a,\epsilon,\delta}) \ge \lambda_{2,p}^+(w_{a,\epsilon}) \ge (\pi_p / (2a))^p$, preserving divergence to $+\infty$. $\square$

# Formal verification and numerical checks {#sec.checks}

## Machine-checked structural lemmas {#sec.lean}

Seven core structural and real-analytic lemmas of the symmetry-free $1 < p < \infty$ proof are formalized in Lean 4 on Mathlib (`v4.36.0`) with zero `sorry` and zero `native_decide` in `lean/AsymPLapAiry/Core.lean`, standard axioms `[propext, Classical.choice, Quot.sound]` only, and independent kernel replay via `leanchecker`, matched against the compact statement-only file `lean/Challenge.lean`:

- `signed_two_piece_floor` and `half_ratio_glue`: the signed-mass energy floor $c(M_L + M_R) \le E_L + E_R$ across mixed-sign pieces and the reduction of $\lambda_{2,p}^+/\lambda_{1,p}^+$ to $\max(D_L/N_L, D_R/N_R)$ (Lemma \ref{lem:cut});
- `one_crossing_impossible` and `secant_defect_zero`: measure-space moment obstructions eliminating single-crossing profiles and forcing $(h - (A + Cx))f = 0$ a.e. and $A\int f = 0$ (Lemmas \ref{lem:flux} and \ref{lem:secant});
- `flux_difference_turn` and `tail_min_strict`: strict antitonicity of the integrated Riccati flux difference $I(Z_D - Z_N)$ on $(0, 1)$ and strict monotonicity $-Z_n(t) < -Z_u(t)$ on $[1, B)$ (Lemma \ref{lem:flux});
- `wall_gain_rpow`: nonlinear $p$-Laplacian wall-extension positivity $(p - 1)(s_N^p/N - s_D^p/D) > 0$ for all $p > 1$ (Lemma \ref{lem:wall}).

The Sobolev compactness, $p$-Laplacian nodal enumeration, variational differentiation, and recessive $p$-Airy scaling arguments (Lemmas \ref{lem:cut}-\ref{lem:wall} and Theorems \ref{thm:main}-\ref{thm:sharp}) are proved analytically in Sections \ref{sec.reduction}-\ref{sec.wall_airy}.

## Numerical verification and boundary scan {#sec.table}

The pure-Python verification scripts (`code/verify_plap_airy_supremum.py` and `code/verify_boundary_scan.py`) use NumPy, `mpmath` (60-digit $C_2$ benchmark and 90-digit working precision with 220 bisection steps for tilted-tent matching), and a custom adaptive Dormand-Prince RK5(4) integrator (with dense symmetric linear finite-element discretization via `numpy.linalg.eigh` for $p = 2$ cut-and-glue checks) without external ODE libraries. Figure \ref{fig:landscape} displays four asymmetric concave weights with their interior zeros $z$ inside $\{w > 0\}$ and the normalized slope-asymmetry sweep $(\lambda_{2,p}^+/\lambda_{1,p}^+)/C_p < 1$ across $p \in \{1.5, 2.0, 2.5\}$.

![Left: four asymmetric concave weights on $[-1, 1]$ with marked interior zeros $z$ of $u_2$ at $p = 2$, all satisfying $w(z) > 0$. Right: normalized ratio $(\lambda_{2,p}^+/\lambda_{1,p}^+)/C_p$ versus slope asymmetry ratio $b_R/b_L$ ($b_L = 4$) across $p \in \{1.5, 2.0, 2.5\}$, remaining strictly below the normalized ceiling $1$.\label{fig:landscape}](figures/fig3_asymmetric_landscape.png){width=94%}

<!-- audio-description
Figure 3 has two panels. Left panel shows four asymmetric concave weights on [-1, 1] (asymmetric tent with slopes 1.5 and 6.0 in solid blue, tilted tent 1 - 4|x| + 0.6x in dash-dotted green, off-center quadratic 1 - 3(x - 0.2)^2 in dotted orange, and single-crossing linear 0.2 + x in dashed gray), with circular markers locating the interior zero z of u_2 strictly inside the positive region w(z) > 0 for every curve. Right panel plots asymmetry ratio b_R/b_L from 1 to 12 (with b_L = 4) against normalized ratio (lambda_2,p+/lambda_1,p+)/C_p for p = 1.5 (dash-dotted green), p = 2.0 (solid blue), and p = 2.5 (dashed orange); all three curves remain strictly below the horizontal dashed ceiling at 1.
-->

Table \ref{tab:checks} summarizes the 60-digit Airy constant benchmark, nonlinear $p$-Airy shooting constants, finite-wall derivative identities, asymmetric cut-and-glue bounds, 90-digit working-precision tilted-tent matching, and adversarial boundary scans.

| Check | Scope tested | Verified result |
|:-------------------|:---------------------------------|:----------------------------------|
| Exact $p=2$ Airy | 60-digit `mpmath` root finding | $C_2 = 12.087474040854\dots$ |
| $p$-Airy $C_p$ | $p \in \{1.5, 2.0, 2.5, 3.0, 4.0\}$ | $4.7501$, $12.0875$, $33.9081$, $103.392$, $1180.27$ |
| Wall gain $\partial_B \log(D/N)$ | $p \in \{1.5, 2.0, 2.5, 3.0\}$, $B \in \{1.4, 2.0\}$ | $\mathrm{rel\_err} \le 3.2 \times 10^{-6}$ vs FD ($h = 0.002$) |
| Cut-and-glue ($p=2$) | 5 asymmetric concave weights | $w(z) > 0$; $\lambda_2^+/\lambda_1^+ \le \max(D/N) < C_2$ |
| Tilted tents ($p=2$) | 90-digit working precision, $b \in [10, 100]$ | Strictly $< C_2$; gap $\to 0$ |
| Asymmetric $p$-Laplacian | $p \in \{1.5, 2.5, 3.0\}$, tilted & curved | All ratios strictly $< C_p$ |
| Boundary scan | $w \ge 0$, $B \to 1^+$, $b_L \ll b_R$, steps | Concave $< C_p$; step $a = 0.04 \gg C_p$ |

: Summary of 60-digit $C_2$ computation, 90-digit working-precision matching, adaptive Dormand-Prince shooting, cut-and-glue checks, and boundary scans. All checks passed under isolated `python3 -IB` execution.\label{tab:checks}

These finite-precision computations corroborate the analytical proofs without entering any proof step.

# Concluding remarks {#sec.concluding}

Theorem \ref{thm:main} establishes the universal strict upper bound $\lambda_{2,p}^+(w)/\lambda_{1,p}^+(w) < (|a_{1,p}|/|a'_{1,p}|)^{p+1}$ for all $1 < p < \infty$ and every continuous concave weight $w$ on $[-1, 1]$ with $\max_{[-1, 1]} w > 0$, without requiring reflection symmetry. Theorem \ref{thm:sharp} confirms that the supremum is strict on $[-1, 1]$, asymptotically exhausted by both symmetric linear tents and genuinely asymmetric linear tilts, and lost when concavity fails. Cutting at the interior zero of $u_2$ and bounding the ground eigenvalue by a signed-mass energy floor reduces the global problem to a one-sided compactified cone where Riccati flux comparison, secant rigidity, and finite-wall monotonicity isolate the recessive $p$-Airy limit.

This work is restricted to one-dimensional regular Dirichlet problems $-(|u'|^{p-2}u')' = \lambda w(x)|u|^{p-2}u$ on $(-1, 1)$ with $1 < p < \infty$ and continuous concave weights satisfying $\max_{[-1, 1]} w > 0$; non-Dirichlet boundary conditions, higher-order positive eigenvalue ratios $\lambda_{k,p}^+/\lambda_{1,p}^+$ ($k \ge 3$), and higher-dimensional domains lie outside the scope of this study.

# Code and data {#sec.code}

This archive holds the Lean 4 project (`lean/`, with statement file `lean/Challenge.lean`, verified library `lean/AsymPLapAiry/Core.lean`, and axiom audit `lean/AxiomsCheck.lean`), pure-Python verification and figure scripts (`code/`), archived verification and Lean build outputs (`results/`), figures (`figures/`), and an introduction (`intro/`).

The code and data are archived at https://github.com/mik-tf/asymmetric-plaplacian-indefinite-airy-supremum (DOI: 10.5281/zenodo.25822297).

# Acknowledgements {#sec.ack .unnumbered}

We are grateful to A. Anane, O. Chakrone, and M. Moussa, whose indefinite nodal theory in *Spectrum of one dimensional p-Laplacian Operator with indefinite weight*, Electron. J. Qual. Theory Differ. Equ. **17** [ACM02], and to Min-Jei Huang, whose eigenvalue-ratio analysis in *On the eigenvalue ratio for vibrating strings*, Proc. Amer. Math. Soc. **127** [Hua99], led us to the asymmetric nonlinear concave supremum problem studied here.

# Use of AI {#sec.ai .unnumbered}

Gemini (Google), ChatGPT (OpenAI), Grok (xAI) and Qwen (Alibaba) were used in December 2026, under the author's direction, for exploratory computation, derivations, code, checks, literature search and drafting.

# References {#sec.refs .unnumbered}

- **[AB89]** M. S. Ashbaugh, R. D. Benguria, *Optimal bounds for ratios of eigenvalues of one-dimensional Schrödinger operators with Dirichlet boundary conditions and positive potentials*, Comm. Math. Phys. **124** (1989), no. 3, 403-415, doi:10.1007/BF01219657.
- **[ACM02]** A. Anane, O. Chakrone, M. Moussa, *Spectrum of one dimensional p-Laplacian Operator with indefinite weight*, Electron. J. Qual. Theory Differ. Equ. **2002**, no. 17, 1-11.
- **[AEO25]** M. Ahrami, Z. El Allali, J. Ounejma, *Minimizing the Eigenvalue Ratio for the $p$-Laplacian Operator*, J. Nonlinear Model. Anal. **7** (2025).
- **[AM87]** F. V. Atkinson, A. B. Mingarelli, *Asymptotics of the number of zeros and of the eigenvalues of general weighted Sturm-Liouville problems*, J. Reine Angew. Math. **375/376** (1987), 380-393.
- **[BD03]** P. Binding, P. Drábek, *Sturm-Liouville theory for the p-Laplacian*, Studia Sci. Math. Hungar. **40** (2003), no. 4, 373-396, doi:10.1556/sscmath.40.2003.4.1.
- **[BV96]** P. Binding, H. Volkmer, *Eigencurves for two-parameter Sturm-Liouville equations*, SIAM Rev. **38** (1996), no. 1, 27-48, doi:10.1137/1038002.
- **[Cue01]** M. Cuesta, *Eigenvalue problems for the p-Laplacian with indefinite weights*, Electron. J. Differential Equations **2001**, no. 33, 1-9.
- **[HL96]** Y.-L. Huang, C.-K. Law, *Eigenvalue ratios for the regular Sturm-Liouville system*, Proc. Amer. Math. Soc. **124** (1996), no. 5, 1427-1436, doi:10.1090/S0002-9939-96-03396-5.
- **[Hua99]** M.-J. Huang, *On the eigenvalue ratio for vibrating strings*, Proc. Amer. Math. Soc. **127** (1999), no. 6, 1805-1813, doi:10.1090/S0002-9939-99-05015-7.
- **[OLBC10]** F. W. J. Olver, D. W. Lozier, R. F. Boisvert, C. W. Clark (eds.), *NIST Handbook of Mathematical Functions*, Cambridge University Press, 2010.
