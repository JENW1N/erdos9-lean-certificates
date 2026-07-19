import Mathlib

namespace SOL2ExponentAudit

theorem progression_global_exponent :
    (1 : ℚ) - (203 / 500) * (10 / 13) = 447 / 650 := by
  norm_num

theorem progression_global_saving :
    (9 : ℚ) / 13 - 447 / 650 = 3 / 650 := by
  norm_num

theorem detector_global_exponent :
    (1 : ℚ) - (2 / 5) * (12 / 13) = 41 / 65 := by
  norm_num

theorem detector_global_saving :
    (9 : ℚ) / 13 - 41 / 65 = 4 / 65 := by
  norm_num

theorem detector_scale_square :
    (5 : ℚ) / 12 * 2 = 5 / 6 := by
  norm_num

theorem restricted_moment_threshold :
    ((7 : ℚ) / 10) * (24 / 5) * (5 / 12) = 7 / 5 := by
  norm_num

theorem restricted_moment_count :
    (2 : ℚ) - 7 / 5 = 3 / 5 := by
  norm_num

theorem vandehey_first_saving :
    (1 : ℚ) / 14 - (2 / 7) * (1 / 3) = -(1 / 42) := by
  norm_num

theorem vandehey_second_saving :
    -(83 : ℚ) / 1176 + 203 / 16800 = -(2293 / 39200) := by
  norm_num

theorem vandehey_second_is_stronger :
    (1 : ℚ) / 42 < 2293 / 39200 := by
  norm_num

theorem discrepancy_main_below_one_third :
    (103 : ℚ) / 600 < 1 / 3 := by
  norm_num

theorem discrepancy_error_below_one_third :
    (197 : ℚ) / 600 < 1 / 3 := by
  norm_num

theorem integer_moment_envelope (k : ℕ) :
    max ((1 : ℚ) - (k : ℚ) / 6) ((k : ℚ) / 4) ≥ 2 / 3 := by
  by_cases hk : k ≤ 2
  · interval_cases k <;> norm_num
  · have hk3 : 3 ≤ k := by omega
    have hk3q : (3 : ℚ) ≤ (k : ℚ) := by exact_mod_cast hk3
    have h : (2 : ℚ) / 3 ≤ (k : ℚ) / 4 := by linarith
    exact h.trans (le_max_right _ _)

theorem integer_moment_envelope_attained :
    max ((1 : ℚ) - 2 / 6) ((2 : ℚ) / 4) = 2 / 3 := by
  norm_num

theorem fractional_optimizer :
    (1 : ℚ) - (12 / 5) / 6 = (12 / 5) / 4 := by
  norm_num

theorem fractional_optimizer_value :
    (1 : ℚ) - (12 / 5) / 6 = 3 / 5 := by
  norm_num

theorem coupled_edge
    {α ξ : ℚ}
    (upper : ξ ≤ 2 * (1 - α) / 3)
    (lower : (5 - 6 * α) / 2 ≤ ξ) :
    11 / 14 ≤ α := by
  linarith

end SOL2ExponentAudit
