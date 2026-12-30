# Lean 4 Formalization

This Lean 4 project (`Mathlib` `v4.36.0`) formalizes seven core structural and real-analytic lemmas of the symmetry-free `1 < p < \infty` proof:

- `signed_two_piece_floor`: signed-mass two-piece lower bound `c * (M_L + M_R) <= E_L + E_R`.
- `half_ratio_glue`: reduction of `lambda_2 / lambda_1` at the interior zero of `u_2` to `max (D_L / N_L) (D_R / N_R)`.
- `one_crossing_impossible`: measure-space obstruction ruling out one sign change of `f` under `int x f = 0` and `int f <= 0`.
- `secant_defect_zero`: measure-space secant rigidity forcing `(h - (A + C x)) f = 0` a.e. and `A int f = 0`.
- `flux_difference_turn`: strict antitonicity of the Riccati flux difference `I (Z_D - Z_N)` on positivity intervals.
- `tail_min_strict`: strict tail-energy comparison `-Z_n(t) < -Z_u(t)` on the negative wing.
- `wall_gain_rpow`: nonlinear `p`-Laplacian wall-extension positivity `(p - 1) * (s_N ^ p / N - s_D ^ p / D) > 0`.

The compact statement-only file `Challenge.lean` contains the exact theorem declarations (with `sorry` placeholders). `AxiomsCheck.lean` audits `#print axioms` across all seven theorems in `AsymPLapAiry`, while `lean-challenge-check` compiles a transient `_ChallengeMatch.lean` to verify signature equality against `Challenge.lean`, and `leanchecker` replays the compiled kernel objects.

## Build and verify

```bash
lake exe cache get
lake build
lake env lean AxiomsCheck.lean
lake env leanchecker AsymPLapAiry.Core
```
