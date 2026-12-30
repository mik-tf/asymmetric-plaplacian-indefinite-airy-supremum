module

public import Mathlib

@[expose] public section

namespace AsymPLapAiry

/-- Two-piece signed-mass floor: nonnegative piece energies and signed-mass lower bounds
    yield a global lower bound via `min N_L N_R`, even when one piece has negative weighted mass. -/
theorem signed_two_piece_floor (E_L E_R M_L M_R N_L N_R c : ℝ)
    (hc : 0 < c) (hEL : 0 ≤ E_L) (hER : 0 ≤ E_R)
    (hNL : c ≤ N_L) (hNR : c ≤ N_R)
    (h_floor_L : N_L * M_L ≤ E_L) (h_floor_R : N_R * M_R ≤ E_R) :
    c * (M_L + M_R) ≤ E_L + E_R := by
  have hL : c * M_L ≤ E_L := by
    by_cases hML : 0 ≤ M_L
    · exact le_trans (mul_le_mul_of_nonneg_right hNL hML) h_floor_L
    · exact le_trans (mul_nonpos_of_nonneg_of_nonpos hc.le (le_of_not_ge hML)) hEL
  have hR : c * M_R ≤ E_R := by
    by_cases hMR : 0 ≤ M_R
    · exact le_trans (mul_le_mul_of_nonneg_right hNR hMR) h_floor_R
    · exact le_trans (mul_nonpos_of_nonneg_of_nonpos hc.le (le_of_not_ge hMR)) hER
  linarith

/-- Gluing the two half-pieces at the interior node of `u_2` reduces `λ₂ / λ₁` to
    the maximum of the two one-sided `D / N` ratios. -/
theorem half_ratio_glue (lam1 lam2 N_L N_R D_L D_R : ℝ)
    (_hlam1 : 0 < lam1) (hlam2 : 0 ≤ lam2)
    (hNL : 0 < N_L) (hNR : 0 < N_R)
    (h_floor : min N_L N_R ≤ lam1)
    (hDL : D_L = lam2) (hDR : D_R = lam2) :
    lam2 / lam1 ≤ max (D_L / N_L) (D_R / N_R) := by
  have h_min_pos : 0 < min N_L N_R := lt_min hNL hNR
  have h1 : lam2 / lam1 ≤ lam2 / min N_L N_R :=
    div_le_div_of_nonneg_left hlam2 h_min_pos h_floor
  rcases min_cases N_L N_R with ⟨hmin, _⟩ | ⟨hmin, _⟩
  · rw [hmin] at h1
    calc lam2 / lam1 ≤ lam2 / N_L := h1
      _ = D_L / N_L := by rw [hDL]
      _ ≤ max (D_L / N_L) (D_R / N_R) := le_max_left _ _
  · rw [hmin] at h1
    calc lam2 / lam1 ≤ lam2 / N_R := h1
      _ = D_R / N_R := by rw [hDR]
      _ ≤ max (D_L / N_L) (D_R / N_R) := le_max_right _ _

/-- Measure-space one-crossing obstruction: `∫ x f = 0` and `∫ f ≤ 0` preclude
    `(x - a) f ≤ 0` a.e. with strict negativity on a set of positive measure for `a > 0`. -/
theorem one_crossing_impossible {α : Type*} [MeasurableSpace α] (μ : MeasureTheory.Measure α)
    (x_fn f : α → ℝ) (a : ℝ) (ha : 0 < a)
    (hf_int : MeasureTheory.Integrable f μ)
    (hxf_int : MeasureTheory.Integrable (fun ω => x_fn ω * f ω) μ)
    (h_int_f : ∫ ω, f ω ∂μ ≤ 0)
    (h_int_xf : ∫ ω, x_fn ω * f ω ∂μ = 0)
    (h_nonpos : ∀ᵐ ω ∂μ, (x_fn ω - a) * f ω ≤ 0)
    (s : Set α) (_hs_meas : MeasurableSet s) (hs_pos : 0 < μ s)
    (hs_neg : ∀ ω ∈ s, (x_fn ω - a) * f ω < 0) : False := by
  let g : α → ℝ := fun ω => -((x_fn ω - a) * f ω)
  have hg_eq : g = fun ω => a * f ω - x_fn ω * f ω := by
    ext ω; dsimp [g]; ring
  have hg_int : MeasureTheory.Integrable g μ := by
    rw [hg_eq]
    exact (hf_int.const_mul a).sub hxf_int
  have hg_nonneg : 0 ≤ᵐ[μ] g := h_nonpos.mono fun ω hω => neg_nonneg.mpr hω
  have hg_int_nonneg : 0 ≤ ∫ ω, g ω ∂μ := MeasureTheory.integral_nonneg_of_ae hg_nonneg
  have hg_int_val : ∫ ω, g ω ∂μ = a * ∫ ω, f ω ∂μ := by
    rw [hg_eq, MeasureTheory.integral_sub (hf_int.const_mul a) hxf_int,
        MeasureTheory.integral_const_mul, h_int_xf, sub_zero]
  have hg_int_nonpos : ∫ ω, g ω ∂μ ≤ 0 := by
    rw [hg_int_val]
    exact mul_nonpos_of_nonneg_of_nonpos ha.le h_int_f
  have hg_int_zero : ∫ ω, g ω ∂μ = 0 := le_antisymm hg_int_nonpos hg_int_nonneg
  have hg_ae_zero : g =ᵐ[μ] 0 :=
    (MeasureTheory.integral_eq_zero_iff_of_nonneg_ae hg_nonneg hg_int).mp hg_int_zero
  have h_null : μ {ω | g ω ≠ 0} = 0 := hg_ae_zero
  have hs_sub : s ⊆ {ω | g ω ≠ 0} := fun ω hω => by
    dsimp [g]
    exact ne_of_gt (neg_pos.mpr (hs_neg ω hω))
  have hs_zero : μ s = 0 := MeasureTheory.measure_mono_null hs_sub h_null
  exact hs_pos.ne' hs_zero

/-- Secant rigidity on a measure space: `h(0) ≥ 0`, `A ≥ h(0)`, moment stationarity,
    and `(h - (A + C x)) f ≤ 0` a.e. force `(h - (A + C x)) f = 0` a.e. and `A ∫ f = 0`. -/
theorem secant_defect_zero {α : Type*} [MeasurableSpace α] (μ : MeasureTheory.Measure α)
    (x_fn h f : α → ℝ) (A C h0 : ℝ)
    (hh0 : 0 ≤ h0) (hA : h0 ≤ A)
    (hf_int : MeasureTheory.Integrable f μ)
    (hxf_int : MeasureTheory.Integrable (fun ω => x_fn ω * f ω) μ)
    (hhf_int : MeasureTheory.Integrable (fun ω => h ω * f ω) μ)
    (hf_le : ∫ ω, f ω ∂μ ≤ 0)
    (_hh0_f : h0 * ∫ ω, f ω ∂μ = 0)
    (hxf_eq : ∫ ω, x_fn ω * f ω ∂μ = 0)
    (hhf_eq : ∫ ω, h ω * f ω ∂μ = 0)
    (h_conc : ∀ᵐ ω ∂μ, (h ω - (A + C * x_fn ω)) * f ω ≤ 0) :
    (∀ᵐ ω ∂μ, (h ω - (A + C * x_fn ω)) * f ω = 0) ∧ A * ∫ ω, f ω ∂μ = 0 := by
  let g : α → ℝ := fun ω => -((h ω - (A + C * x_fn ω)) * f ω)
  have hg_eq : g = fun ω => (A * f ω + C * (x_fn ω * f ω)) - h ω * f ω := by
    ext ω; dsimp [g]; ring
  have hg_int : MeasureTheory.Integrable g μ := by
    rw [hg_eq]
    exact ((hf_int.const_mul A).add (hxf_int.const_mul C)).sub hhf_int
  have hg_nonneg : 0 ≤ᵐ[μ] g := h_conc.mono fun ω hω => neg_nonneg.mpr hω
  have hg_int_nonneg : 0 ≤ ∫ ω, g ω ∂μ := MeasureTheory.integral_nonneg_of_ae hg_nonneg
  have hg_int_val : ∫ ω, g ω ∂μ = A * ∫ ω, f ω ∂μ := by
    have h_sub := MeasureTheory.integral_sub ((hf_int.const_mul A).add (hxf_int.const_mul C)) hhf_int
    have h_add := MeasureTheory.integral_add (hf_int.const_mul A) (hxf_int.const_mul C)
    have h_c1 : ∫ ω, A * f ω ∂μ = A * ∫ ω, f ω ∂μ := MeasureTheory.integral_const_mul A f
    have h_c2 : ∫ ω, C * (x_fn ω * f ω) ∂μ = C * ∫ ω, x_fn ω * f ω ∂μ :=
      MeasureTheory.integral_const_mul C (fun ω => x_fn ω * f ω)
    simp only [Pi.add_apply] at h_sub
    rw [hg_eq, h_sub, h_add, h_c1, h_c2, hxf_eq, hhf_eq, mul_zero, add_zero, sub_zero]
  have hA_nonneg : 0 ≤ A := hh0.trans hA
  have hg_int_nonpos : ∫ ω, g ω ∂μ ≤ 0 := by
    rw [hg_int_val]
    exact mul_nonpos_of_nonneg_of_nonpos hA_nonneg hf_le
  have hg_int_zero : ∫ ω, g ω ∂μ = 0 := le_antisymm hg_int_nonpos hg_int_nonneg
  have hAf_zero : A * ∫ ω, f ω ∂μ = 0 := by
    rw [← hg_int_val]
    exact hg_int_zero
  have hg_ae_zero : g =ᵐ[μ] 0 :=
    (MeasureTheory.integral_eq_zero_iff_of_nonneg_ae hg_nonneg hg_int).mp hg_int_zero
  refine ⟨hg_ae_zero.mono fun ω hω => ?_, hAf_zero⟩
  dsimp [g] at hω
  exact neg_eq_zero.mp hω

/-- Riccati flux comparison: with positive integrating factor `I' = c I`,
    `(Z_D - Z_N)' = -(D - N) h - c (Z_D - Z_N)` makes `I (Z_D - Z_N)` strictly antitone
    on any open interval where `D > N` and `h > 0`. -/
theorem flux_difference_turn (a b D N : ℝ) (_hab : a < b)
    (Z_D Z_N I h c : ℝ → ℝ)
    (hI_pos : ∀ x ∈ Set.Ioo a b, 0 < I x)
    (hI_deriv : ∀ x ∈ Set.Ioo a b, HasDerivAt I (c x * I x) x)
    (hZ_deriv : ∀ x ∈ Set.Ioo a b,
      HasDerivAt (fun t => Z_D t - Z_N t) (-(D - N) * h x - c x * (Z_D x - Z_N x)) x)
    (hDN : N < D) (hh_pos : ∀ x ∈ Set.Ioo a b, 0 < h x) :
    StrictAntiOn (fun x => I x * (Z_D x - Z_N x)) (Set.Ioo a b) := by
  have h_prod : ∀ x ∈ Set.Ioo a b,
      HasDerivAt (fun t => I t * (Z_D t - Z_N t)) (-(D - N) * I x * h x) x := by
    intro x hx
    have hd := (hI_deriv x hx).mul (hZ_deriv x hx)
    have h_simp : (c x * I x) * (Z_D x - Z_N x) +
        I x * (-(D - N) * h x - c x * (Z_D x - Z_N x)) = -(D - N) * I x * h x := by ring
    rwa [h_simp] at hd
  have h_cont : ContinuousOn (fun x => I x * (Z_D x - Z_N x)) (Set.Ioo a b) :=
    fun x hx => (h_prod x hx).continuousAt.continuousWithinAt
  refine strictAntiOn_of_deriv_neg (convex_Ioo a b) h_cont fun x hx => ?_
  rw [interior_Ioo] at hx
  rw [(h_prod x hx).deriv]
  have h1 : 0 < (D - N) * I x * h x :=
    mul_pos (mul_pos (sub_pos.mpr hDN) (hI_pos x hx)) (hh_pos x hx)
  linarith

/-- Tail energy minimum comparison: testing the `D`-minimizer with strictly positive
    tail mass `M_u > 0` in the `N`-functional gives `J_N < J_D` whenever `N < D`. -/
theorem tail_min_strict (K_u M_u N D J_N J_D : ℝ)
    (hND : N < D) (hM : 0 < M_u)
    (hJN : J_N ≤ K_u + N * M_u) (hJD : J_D = K_u + D * M_u) :
    J_N < J_D := by
  have h_step : K_u + N * M_u < K_u + D * M_u := by
    linarith [mul_lt_mul_of_pos_right hND hM]
  linarith

/-- Nonlinear `p`-Laplacian wall-extension positivity (`1 < p`):
    `(p - 1) (s_N ^ p / N - s_D ^ p / D) > 0` when `0 < N < D` and `0 < s_D ≤ s_N`. -/
theorem wall_gain_rpow (p N D s_N s_D : ℝ)
    (hp : 1 < p) (hN : 0 < N) (hND : N < D) (hsD : 0 < s_D) (hs : s_D ≤ s_N) :
    0 < (p - 1) * (s_N ^ p / N - s_D ^ p / D) := by
  have hp_pos : 0 < p := zero_lt_one.trans hp
  have hp1_pos : 0 < p - 1 := sub_pos.mpr hp
  have hD : 0 < D := hN.trans hND
  have hsDp_pos : 0 < s_D ^ p := Real.rpow_pos_of_pos hsD p
  have hs_pow : s_D ^ p ≤ s_N ^ p := Real.rpow_le_rpow hsD.le hs hp_pos.le
  have h_div1 : s_D ^ p / D < s_D ^ p / N := div_lt_div_of_pos_left hsDp_pos hN hND
  have h_div2 : s_D ^ p / N ≤ s_N ^ p / N := div_le_div_of_nonneg_right hs_pow hN.le
  have h_diff : 0 < s_N ^ p / N - s_D ^ p / D := sub_pos.mpr (lt_of_lt_of_le h_div1 h_div2)
  exact mul_pos hp1_pos h_diff

end AsymPLapAiry
