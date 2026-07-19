import Mathlib

namespace SOL2CrossTraceOrthogonalityAudit

/-! Exact algebra and rational-exponent checks for the cross-trace calculation. -/

theorem cross_phase_invariant_identity
    (A A' B b b' c c' E γ : ℤ)
    (hγ : A - A' = E * γ) :
    A * (B * b + c) - A' * (B * b' + c') =
      A * (B * (b - b') + (c - c')) + E * γ * (B * b' + c') := by
  rw [← hγ]
  ring

theorem product_difference_identity
    (b b' c c' E γ : ℤ)
    (hγ : b * c - b' * c' = E * γ) :
    E * γ = b * (c - c') + c' * (b - b') := by
  rw [← hγ]
  ring

theorem morse_rational_identity
    (γ s z : ℚ) (hs : s ≠ 0) (hz : 1 + z ≠ 0) :
    -γ / (s * (1 + z)) ^ 2 + (2 * γ * s / 3) / (s * (1 + z)) ^ 3 -
        (-γ / s ^ 2 + (2 * γ * s / 3) / s ^ 3) =
      γ / s ^ 2 * z ^ 2 * (3 + z) / (3 * (1 + z) ^ 3) := by
  field_simp
  ring

theorem original_parameter_exponent :
    (8 : ℚ) / 35 + 16 / 35 = 24 / 35 := by
  norm_num

theorem original_reduced_modulus_exponent :
    (12 : ℚ) / 5 - (1 - 8 / 35) - (1 - 16 / 35) = 38 / 35 := by
  norm_num

theorem original_phase_square_constraint :
    (2 : ℚ) * (1 - 16 / 35) = 38 / 35 := by
  norm_num

theorem original_log_constraint :
    (1 - (8 : ℚ) / 35) + (1 - 16 / 35) - 38 / 35 = 8 / 35 := by
  norm_num

theorem individual_cross_coherence_saving :
    (19 : ℚ) / 70 - 5 / 70 = 1 / 5 := by
  norm_num

theorem exceptional_weight_exponent :
    (2 : ℚ) * (24 / 35) - 19 / 35 = 29 / 35 := by
  norm_num

theorem cross_off_diagonal_exponent :
    (7 : ℚ) / 2 * (19 / 35) + 29 / 35 = 191 / 70 := by
  norm_num

theorem cross_diagonal_exponent :
    (24 : ℚ) / 35 + 2 * (38 / 35) = 200 / 70 := by
  norm_num

theorem averaged_cross_margin :
    (200 : ℚ) / 70 - 191 / 70 = 9 / 70 := by
  norm_num

theorem complete_gram_square_root_saving :
    ((248 : ℚ) / 70 - 200 / 70) / 2 = 12 / 35 := by
  norm_num

theorem averaged_second_A_diagonal :
    (8 : ℚ) / 35 + 19 / 35 + 1 = 62 / 35 := by
  norm_num

theorem ideal_trace_term_exponent :
    (19 : ℚ) / 35 +
        ((8 / 35 + 16 / 35 + 38 / 35) / 2) = 50 / 35 := by
  norm_num

theorem ideal_trace_below_diagonal :
    (62 : ℚ) / 35 - 50 / 35 = 12 / 35 := by
  norm_num

theorem averaged_outer_exponent :
    (1 : ℚ) - (8 / 35) / 2 + (62 / 35) / 2 = 62 / 35 := by
  norm_num

theorem general_reduced_modulus_exponent (b c : ℚ) :
    12 / 5 - (1 - b) - (1 - c) = 2 / 5 + b + c := by
  ring

theorem general_ideal_vector_exponent (b c : ℚ) :
    (b + c + (2 / 5 + b + c)) / 2 = 1 / 5 + b + c := by
  ring

theorem general_second_A_diagonal_exponent (b c : ℚ) :
    b + (1 - c) + 1 = 2 + b - c := by
  ring

theorem general_trace_exponent (b c : ℚ) :
    (1 - c) + (1 / 5 + b + c) = 6 / 5 + b := by
  ring

theorem general_diagonal_trace_difference (c : ℚ) :
    (2 + c - c) - (6 / 5 + c) = 4 / 5 - c := by
  ring

theorem general_outer_second_term_exponent (b c : ℚ) :
    1 - b / 2 + (2 + b - c) / 2 = 2 - c / 2 := by
  ring

theorem general_optimum_lower_bound
    (b c : ℚ)
    (hphase : 2 * max b c + b + c ≤ 8 / 5) :
    62 / 35 ≤ max (2 - b) (2 - c / 2) := by
  by_cases hb : (62 : ℚ) / 35 ≤ 2 - b
  · exact hb.trans (le_max_left _ _)
  · have hb' : (8 : ℚ) / 35 < b := by
      linarith
    have hcmax : c ≤ max b c := le_max_right _ _
    have hc : c < (16 : ℚ) / 35 := by
      linarith
    have hs : (62 : ℚ) / 35 ≤ 2 - c / 2 := by
      linarith
    exact hs.trans (le_max_right _ _)

theorem optimum_phase_constraint :
    2 * max ((8 : ℚ) / 35) (16 / 35) + 8 / 35 + 16 / 35 = 8 / 5 := by
  norm_num [max_eq_right]

theorem optimum_attains_lower_bound :
    max (2 - (8 : ℚ) / 35) (2 - (16 / 35) / 2) = 62 / 35 := by
  norm_num [max_eq_left]

theorem optimum_character_sum_exponent :
    ((62 : ℚ) / 35) / 2 = 31 / 35 := by
  norm_num

theorem reversed_sector_value :
    (2 : ℚ) - ((2 / 5) / 2) = 9 / 5 := by
  norm_num

end SOL2CrossTraceOrthogonalityAudit
