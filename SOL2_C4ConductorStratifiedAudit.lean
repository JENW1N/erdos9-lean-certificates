import Mathlib

/-!
Exact exponent arithmetic from `SOL2_C4_CONDUCTOR_STRATIFIED_AUDIT.md`.
-/

theorem c4_floor_room :
    (5 : ℚ) / 12 - 2 / 15 = 17 / 60 := by
  norm_num

theorem c4_low_slice_margin
    (i j s ρ δ c : ℚ)
    (hi : i ≤ ρ)
    (hj : 2 / 15 + ρ + δ ≤ j)
    (hs : c ≤ s) :
    2 - (30 / 13) * (1 + i - j - s) ≥ (30 / 13) * (δ + c) := by
  norm_num at *
  linarith

theorem c4_high_slice_margin
    (i j s c : ℚ)
    (hc : 0 ≤ c)
    (hi : i ≤ j)
    (hs : c ≤ s) :
    2 - (2 + c / 2) * (1 + i - j - s) ≥ 3 * c / 2 + c ^ 2 / 2 := by
  have ha : 1 + i - j - s ≤ 1 - c := by linarith
  have hb : 0 ≤ 2 + c / 2 := by linarith
  calc
    2 - (2 + c / 2) * (1 + i - j - s)
        ≥ 2 - (2 + c / 2) * (1 - c) := by nlinarith
    _ = 3 * c / 2 + c ^ 2 / 2 := by ring

theorem c4_power_octave_margin
    (c : ℚ) (hc1 : c < 1) :
    (2 + c / 2) / 2 < 3 / 2 := by
  linarith

theorem c4_unconditional_octave_margin :
    (30 / 13 : ℚ) / 2 < 3 / 2 := by
  norm_num

theorem c4_boundary_ratio :
    (1 : ℚ) + 1 / 2 - 2 = -(1 / 2) := by
  norm_num

theorem c4_floor_exists
    (ρ : ℚ) (hρ : ρ < 17 / 60) :
    ∃ δ : ℚ, 0 < δ ∧ 2 / 15 + ρ + δ < 5 / 12 := by
  refine ⟨(17 / 60 - ρ) / 2, ?_, ?_⟩
  · linarith
  · norm_num at *
    linarith

theorem c4_floor_forces_range
    (ρ δ : ℚ)
    (hδ : 0 < δ)
    (hfloor : 2 / 15 + ρ + δ < 5 / 12) :
    ρ < 17 / 60 := by
  norm_num at *
  linarith

theorem c4_theta_complements :
    1 - (5 : ℚ) / 12 = 7 / 12 ∧
    1 + (5 : ℚ) / 12 = 17 / 12 := by
  norm_num

theorem c4_xfree_forward
    (ρ logX logq logD : ℚ)
    (hρ : 0 ≤ ρ)
    (hD : logD ≤ (17 / 12) * logX)
    (hq : ρ * logX ≤ logq) :
    (12 * ρ / 17) * logD ≤ logq := by
  have hm : 0 ≤ ρ * ((17 / 12) * logX - logD) :=
    mul_nonneg hρ (sub_nonneg.mpr hD)
  nlinarith

theorem c4_xfree_reverse
    (κ logX logq logT : ℚ)
    (hκ : 0 ≤ κ)
    (hpower : κ * (logq + logT) ≤ logq)
    (hT : (7 / 12) * logX ≤ logT) :
    (7 * κ / 12) * logX ≤ (1 - κ) * logq := by
  have hm : 0 ≤ κ * (logT - (7 / 12) * logX) :=
    mul_nonneg hκ (sub_nonneg.mpr hT)
  nlinarith
