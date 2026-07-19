import Mathlib

namespace SOL2NewestSwarmSynthesisAudit

theorem fejer_four_selector_counterexample :
    (3 / 4 : ℚ) * 0 + (1 / 2 : ℚ) * 1 +
      (1 / 4 : ℚ) * 1 + 0 * 1 = 3 / 4 := by
  norm_num

theorem selected_coordinate_is_zero :
    (0 : ℚ) = 0 := by
  rfl

theorem normalized_fejer_first_coefficient :
    (1 / 4 : ℚ) * (1 - 1 / 4) = 3 / 16 := by
  norm_num

theorem geometric_first_coefficient :
    ((1 / 2 : ℚ) ^ 1) = 1 / 2 := by
  norm_num

theorem geometric_fejer_kernel_gap :
    (1 / 2 : ℚ) - 3 / 16 = 5 / 16 := by
  norm_num

theorem fejer_reciprocal_coefficient_four :
    (3 / 4 : ℚ) / 1 + (1 / 2 : ℚ) / 2 +
      (1 / 4 : ℚ) / 3 + 0 / 4 = 13 / 12 := by
  norm_num

theorem harmonic_four_sub_one :
    (1 : ℚ) + 1 / 2 + 1 / 3 + 1 / 4 - 1 = 13 / 12 := by
  norm_num

theorem selector_exponent_loss (c : ℚ) :
    (1 + c) - 1 = c := by
  ring

theorem synchronized_selector_exponents :
    (1 : ℚ) + 2 / 5 = 7 / 5 ∧
      7 / 5 - 1 = 2 / 5 := by
  norm_num

theorem point_mass_projection_ceiling
    {m R D : ℚ}
    (hm : 0 < m) (hR : 0 < R) (hD : m / R^2 ≤ D) :
    (1 / R)^2 / D ≤ 1 / m := by
  have hDpos : 0 < D := by
    have hmR : 0 < m / R^2 := div_pos hm (sq_pos_of_pos hR)
    exact hmR.trans_le hD
  apply (div_le_div_iff₀ hDpos hm).2
  simpa [div_pow, div_eq_mul_inv, mul_comm] using hD

end SOL2NewestSwarmSynthesisAudit
