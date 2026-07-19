import Mathlib

namespace SOL2FourVariationAudit

/-! Exact scalar checks for the alternating four-product variation audit. -/

theorem primitive_normalization (q K : ℚ) (hq : q ≠ 0) :
    (2 / q) * ((q / 4) * K) = K / 2 := by
  field_simp
  ring

theorem signed_convolution_square (U TU : ℚ)
    (heven_odd : (U + TU) * (U - TU) = 0) :
    U * (U - TU) = (U - TU) ^ 2 / 2 := by
  nlinarith

theorem child_difference_square (F TF U TU L : ℚ)
    (hL : L = U - TU)
    (hchild : F - TF = U * (U - TU))
    (heven_odd : (U + TU) * (U - TU) = 0) :
    F - TF = L ^ 2 / 2 := by
  rw [hchild, hL]
  exact signed_convolution_square U TU heven_odd

theorem quadratic_model_isometry_factor (a b : ℤ) :
    (a + 2 * a ^ 2) - (b + 2 * b ^ 2) =
      (a - b) * (1 + 2 * (a + b)) := by
  ring

theorem quadratic_model_second_difference (a : ℤ) :
    ((a + 2) + 2 * (a + 2) ^ 2) -
        2 * ((a + 1) + 2 * (a + 1) ^ 2) +
        (a + 2 * a ^ 2) = 4 := by
  ring

theorem log_third_ratio_numerator (n : ℤ) :
    (n + 12) * (n + 4) ^ 3 - n * (n + 8) ^ 3 = 128 * (n + 6) := by
  ring

theorem live_shift_count_exponent :
    (4 : ℚ) - 12 / 5 = 8 / 5 := by
  norm_num

theorem raw_variation_exponent :
    (4 : ℚ) + 8 / 5 = 28 / 5 := by
  norm_num

theorem raw_variation_excess :
    (28 : ℚ) / 5 - 24 / 5 = 4 / 5 := by
  norm_num

theorem young_convolution_exponent :
    (2 : ℚ) * (1 + 2) = 6 := by
  norm_num

theorem young_convolution_miss :
    (6 : ℚ) - 24 / 5 = 6 / 5 := by
  norm_num

theorem j2_reciprocal_minimum_terms :
    max (2 : ℚ) (max (10 / 3 - 4 / 5) (4 - 6 / 5)) = 14 / 5 := by
  norm_num [max_eq_right, max_eq_left]

theorem unweighted_child_endpoint :
    (2 : ℚ) + 14 / 5 = 24 / 5 := by
  norm_num

theorem pointwise_trace_interpolation_exponent :
    (2 : ℚ) + 4 * (31 / 35) = 194 / 35 := by
  norm_num

theorem pointwise_trace_interpolation_miss :
    (194 : ℚ) / 35 - 24 / 5 = 26 / 35 := by
  norm_num

theorem subprogression_trivial_threshold (theta eta : ℚ)
    (h : theta = 2 / 5 + eta / 8) :
    8 * (1 - theta) = 24 / 5 - eta := by
  rw [h]
  ring

end SOL2FourVariationAudit
