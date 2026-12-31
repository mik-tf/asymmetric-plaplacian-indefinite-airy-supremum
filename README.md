# Sharp Concave p-Airy Supremum Without Symmetry for Indefinite Sturm-Liouville Weights

Michaël Perreault, ORCID [0009-0003-0017-7658](https://orcid.org/0009-0003-0017-7658), Independent researcher.

Version 1.0.1, 2026-12-31. (DOI: [10.5281/zenodo.25822297](https://doi.org/10.5281/zenodo.25822297))

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25822297.svg)](https://doi.org/10.5281/zenodo.25822297)

For $1 < p < \infty$ and any continuous (not necessarily even) concave weight $w \in C([-1, 1])$ with $\max_{[-1,1]} w > 0$, this research paper proves that the ratio of the first two positive Dirichlet eigenvalues of $-(|u'|^{p-2}u')' = \lambda w(x)|u|^{p-2}u$ on $(-1, 1)$ satisfies the strict universal bound $\lambda_{2,p}^+(w)/\lambda_{1,p}^+(w) < (|a_{1,p}|/|a'_{1,p}|)^{p+1}$ ($= 12.087474040854\dots$ at $p = 2$), where $a'_{1,p} < 0$ and $a_{1,p} < a'_{1,p}$ are the first stationary point and first zero (moving left from $t = 0$) of the recessive $p$-Airy solution $(|Y'|^{p-2}Y')' = t|Y|^{p-2}Y$.

## Main results

- **Sharp asymmetric concave $p$-Airy supremum (Theorem 1).** For every $1 < p < \infty$ and every continuous concave weight $w$ on $[-1, 1]$ with $\max_{[-1, 1]} w > 0$, $\lambda_{2,p}^+(w) / \lambda_{1,p}^+(w) < (|a_{1,p}| / |a'_{1,p}|)^{p+1}$.
- **Sharpness and strictness (Theorem 2).** The bound is strict on every continuous concave weight on $[-1, 1]$ with $\max w > 0$, exhausted by steep tents $w_b(x) = 1 - b|x|$ as $b \to \infty$ as well as by genuinely asymmetric linear tilts $w_b(x) + \varepsilon_b x$ ($\varepsilon_b = o(b)$), and fails without concavity for step weights and continuous ramp smoothings with $\epsilon = o(a)$.

Non-Dirichlet boundary conditions, higher-order positive eigenvalue ratios, and higher-dimensional domains lie outside the scope of this research paper.

## Contents

| Path | What it is |
|:--|:--|
| `paper.md`, `asymmetric-plaplacian-indefinite-airy-supremum.pdf` | the research paper |
| `intro/intro.md`, `intro/intro.pdf` | an introduction for non-specialists |
| `lean/` | Lean 4 project on Mathlib v4.36.0 (including `lean/Challenge.lean`) |
| `code/` | pure-Python verification, boundary-scan, and figure scripts |
| `figures/` | the three figures, as PDF and PNG |
| `results/` | archived check outputs, Lean build log, and file checksums |
| `PROVENANCE.md` | how the paper was made and what has not been done |

## Verification

```
pip install -r code/requirements.txt
make check      # numerical verification and boundary-scan scripts
make figures    # redraws all three figures
make pdf        # builds paper and intro PDFs via mdtexpdf
make lean       # needs elan; downloads the Mathlib cache
```

The Lean 4 verification project (`lean/`) builds cleanly (`lake build`, exit 0) with zero `sorry` and zero `native_decide` in `lean/AsymPLapAiry/Core.lean`, standard axioms `[propext, Classical.choice, Quot.sound]` across all seven audited theorems in `lean/AxiomsCheck.lean` (matched against `lean/Challenge.lean`), and independent kernel replay via `leanchecker` on `AsymPLapAiry.Core`. The Python scripts use NumPy, `mpmath`, and a pure-Python Dormand-Prince RK5(4) integrator (with Matplotlib for `code/generate_figures.py`) to compute the 60-digit $p=2$ Airy constant, 90-digit working-precision Airy matching, nonlinear $p$-Airy ratios, finite-wall derivative identities, cut-and-glue bounds, and asymmetric boundary scans; they are not part of any proof.

## Cite as

Michaël Perreault, *Sharp Concave p-Airy Supremum Without Symmetry for Indefinite Sturm-Liouville Weights*, research paper, version 1.0.1, 2026. See `CITATION.cff`.

## Licenses

The text and figures are licensed under CC BY 4.0 (`LICENSE-paper.md`). The accompanying code and Lean project are licensed under the MIT License (`LICENSE`).
