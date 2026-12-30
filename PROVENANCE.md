# Provenance

Author model family: Gemini (Google)
Referee model family: ChatGPT (OpenAI), Grok (xAI), Qwen (Alibaba)
Priority auditor model family: ChatGPT (OpenAI)

This file records how the paper was made. The numerical checks and figures can be reproduced from `code/`, and the formal verification from `lean/`.

## Timeline

| Date | Step |
|:--|:--|
| 30 December 2026 | Formulated and proved the sharp asymmetric concave p-Airy supremum theorem for all 1 < p < infinity without reflection symmetry via nodal cutting, signed-mass relaxation, enlarged half-class compactness, two-variation moment constraints, Riccati flux comparison, secant rigidity, finite-wall monotonicity, and recessive p-Airy scaling, together with asymmetric tilt exhaustion and non-concave step blowup. |
| 30 December 2026 | Formalized seven core structural lemmas in Lean 4 (`lean/AsymPLapAiry/Core.lean`, statement file `lean/Challenge.lean`) verified with `leanchecker` and `lean-challenge-check`, and ran pure-Python checks (60-digit Airy constant, 90-digit working-precision Airy matching, Dormand-Prince shooting, and boundary-scan checks in `code/verify_plap_airy_supremum.py` and `code/verify_boundary_scan.py`). |
| 30 December 2026 | Completed six rounds of cross-family mathematical refereeing (latest independent audit: 9.7/10, ACCEPT, CONVERGING: yes) and independent MT-45 writing review (ACCEPT, CONVERGING: yes); finalized `paper.md` and `intro/intro.md` at version 1.0. |

## Not done

- No human referee has examined the proof.
- The numerical checks in `code/` cover finite parameter grids only and are not part of any proof.
- OpenAlex returned HTTP 429 rate-limit errors during the automated API check, while subscription MathSciNet and zbMATH Open were not queried directly (arXiv, Crossref, Zenodo, GitHub, Hexagon, the Lean Zulip archive, and Google web searches were searched with no prior proof found).
- Independent local kernel replay on a workstation requires fetching the Lake Mathlib build cache (`results/lean_build.txt` records kernel verification from a remote build server).
- The Lean 4 project formalizes the two-piece signed-mass floor, half-ratio gluing, measure-space one-crossing obstruction, secant defect rigidity, Riccati flux antitonicity, tail-energy comparison, and nonlinear wall-extension positivity; the Sobolev compactness, p-Laplacian nodal enumeration, variational differentiation, and recessive p-Airy ODE identifications are proved analytically in `paper.md`.

## Authorship

- Idea and mathematical direction: Michaël Perreault.
- AI assistance: disclosed in the paper's `Use of AI` section using canonical product-family names.

## Unformalized-Prose Lemma Inventory

| Lemma / Result | Status (new or cited) | Why not in Lean/C99 | Checked by independent referee family |
|---|---|---|---|
| Lemma 1 (Nodal cut at z, w(z) > 0, and signed-mass relaxation for 1 < p < infinity) | new (uses cited [ACM02], [Cue01], [BD03]) | Self-contained p=2 compact operator + Picone identity + Courant nodal count, p != 2 nodal enumeration, and W_0^{1,p} uniqueness outside Lean | ChatGPT (OpenAI) |
| Lemma 2 & Proposition 3 (Compactified half-class H, double-zero uniqueness, and attainment) | new | W^{1,p}_loc weak compactness, Hardy/tail cutoffs, and local F-contraction uniqueness outside Lean | ChatGPT (OpenAI) |
| Lemma 3 (Two-variation moment constraints at a maximizer) | new | Uniform [0, 3]/[8, 16] core-tail bounds, value convergence, and negative-mass matching outside Lean | ChatGPT (OpenAI) |
| Lemma 4 (Riccati ODE flux reversal, tail-energy characterization, and +,-,+ profile) | new | Local C^1 regularity, Riccati ODE integration, and comparison principle on [t, R] outside Lean | ChatGPT (OpenAI) |
| Lemma 5 (B = 1 backwards flux exclusion and secant rigidity h = 1 - x) | new | Boundary asymptotic expansion as x -> 1^- and continuity convention at 0 and 1 outside Lean | ChatGPT (OpenAI) |
| Lemma 6 (Global finite-wall derivative identity and positivity on (1, infinity)) | new | Fixed-domain rescaling with -p/B term, Pohozaev flux-energy identity, and Darboux sign argument outside Lean | ChatGPT (OpenAI) |
| Theorem 1 & Theorem 2 (Recessive p-Airy limit, strictness, tilted exhaustion, step blowup) | new (uses cited [ACM02], [Cue01], [OLBC10]) | Recessive p-Airy Riccati/r-coordinate uniqueness, Young/Gronwall continuation, weight monotonicity, and pointwise step sandwich outside Lean | ChatGPT (OpenAI) |

## Cross-Family Adversarial Priority Audit

- Auditor model family: ChatGPT (OpenAI)
- Adjacent works audited (proof bodies and intermediate estimates of main theorems checked beyond title/abstract keyword searches):
  - `[ACM02]` (Electron. J. Qual. Theory Differ. Equ. 2002, No. 17, Theorem 1): establishes positive and negative eigenvalue sequences, simplicity, and k - 1 interior zeros for the 1D indefinite Dirichlet p-Laplacian with p != 2 without sharp concave ratio bounds.
  - `[BD03]` (`doi:10.1556/sscmath.40.2003.4.1`) and `[Cue01]` (Electron. J. Differential Equations 2001, No. 33): develop general 1D p-Laplacian Prufer theory and principal eigenvalue simplicity/monotonicity for indefinite weights without eigenvalue-ratio optimization.
  - `[AEO25]` (J. Nonlinear Model. Anal. 7, 2025): studies eigenvalue-ratio minimization for definite p-Laplacian weights under Robin boundary conditions rather than sign-changing concave Dirichlet weights.
  - `[Hua99]` (`doi:10.1090/S0002-9939-99-05015-7`, Theorems 3.1 & 4.1), `[HL96]` (`doi:10.1090/S0002-9939-96-03396-5`), and `[AB89]` (`doi:10.1007/BF01219657`): address p = 2 definite nonnegative weights and potentials via modified Prufer phase comparison, which breaks down on sign-changing weights.
  - `[AM87]` (J. Reine Angew. Math. 375/376, 1987, Theorem 2.1) and `[BV96]` (`doi:10.1137/1038002`, Section 3): establish Weyl asymptotics and two-parameter eigencurves for p = 2 indefinite weights without concave ratio bounds.
  - `[OLBC10]` (NIST Handbook of Mathematical Functions, 2010, Chapter 9): supplies standard Airy function zeros a_1, a_1' and positive-argument tail asymptotics.
- Coverage note: Searches completed on arXiv, Crossref, Zenodo, GitHub, Hexagon, the Lean Zulip archive, and Google web searches; OpenAlex returned HTTP 429 rate-limit errors, and MathSciNet (subscription) / zbMATH Open were not queried directly.
- Verdict: CLEAR within the searched public sources and cited p-Laplacian / Sturm-Liouville literature (no counterexample or prior proof of the asymmetric concave p-Airy supremum (|a_{1,p}|/|a'_{1,p}|)^{p+1} for 1 < p < infinity was found).
