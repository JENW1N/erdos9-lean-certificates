import Mathlib

namespace SOL2

theorem eighth_live_excess (delta : ℚ) :
    28 / 5 - (24 / 5 - 2 * delta) = 4 / 5 + 2 * delta := by
  ring

theorem eighth_tightened_scale
    (beta delta : ℚ)
    (hbeta : 16 / 5 + 2 * delta ≤ beta) :
    8 - beta ≤ 24 / 5 - 2 * delta := by
  linarith

theorem eighth_constant_branch
    (delta : ℚ)
    (hdelta : delta ≤ 2 / 5) :
    4 ≤ 24 / 5 - 2 * delta := by
  linarith

theorem two_trace_interpolation :
    (62 / 35 : ℚ) + 18 / 5 = 188 / 35 := by
  norm_num

theorem two_trace_miss :
    (188 / 35 : ℚ) - 24 / 5 = 4 / 7 := by
  norm_num

theorem two_trace_gain :
    (28 / 5 : ℚ) - 188 / 35 = 8 / 35 := by
  norm_num

theorem centered_fourth_expansion (A N : ℚ) :
    A ^ 4 =
      (A - N) ^ 4 +
      4 * N * (A - N) ^ 3 +
      6 * N ^ 2 * (A - N) ^ 2 +
      4 * N ^ 3 * (A - N) +
      N ^ 4 := by
  ring

theorem centered_nonquartic_exponent :
    max (1 + (18 / 5 : ℚ)) (max (2 + 2) 4) = 23 / 5 := by
  norm_num [max_eq_left, max_eq_right]

theorem centered_gap
    (delta : ℚ)
    (hdelta : delta < 1 / 10) :
    23 / 5 < 24 / 5 - 2 * delta := by
  linarith

theorem eighth_tail_first
    (rho delta : ℚ)
    (hrho : 4 / 5 + 2 * delta ≤ rho) :
    28 / 5 - rho ≤ 24 / 5 - 2 * delta := by
  linarith

theorem eighth_tail_second
    (rho delta : ℚ)
    (hrho : 4 / 5 + 2 * delta ≤ rho)
    (hdelta : 0 ≤ delta) :
    6 - 2 * rho ≤ 24 / 5 - 2 * delta := by
  linarith

theorem eighth_tail_third
    (delta : ℚ)
    (hdelta : delta ≤ 3 / 5) :
    18 / 5 ≤ 24 / 5 - 2 * delta := by
  linarith

theorem cross_trace_offDiagonal_exponent :
    (7 / 2 : ℚ) * (19 / 35) + 29 / 35 = 191 / 70 := by
  norm_num

theorem cross_trace_diagonal_exponent :
    (24 / 35 : ℚ) + 76 / 35 = 200 / 70 := by
  norm_num

theorem cross_trace_averaged_saving :
    (200 / 70 : ℚ) - 191 / 70 = 9 / 70 := by
  norm_num

theorem cross_trace_trivial_exponent :
    (48 / 35 : ℚ) + 76 / 35 = 248 / 70 := by
  norm_num

theorem cross_trace_gram_saving :
    (248 / 70 : ℚ) - 200 / 70 = 24 / 35 := by
  norm_num

theorem cross_trace_squareRoot_saving :
    (24 / 35 : ℚ) / 2 = 12 / 35 := by
  norm_num

/-! This subtraction is only the discarded scratch comparison: the exact
second A-process diagonal, audited in SOL2_CrossTraceOrthogonalityAudit,
prevents interpreting it as a character-sum gain. -/
theorem discarded_cross_trace_formal_difference :
    (13 / 35 : ℚ) - 12 / 35 = 1 / 35 := by
  norm_num

theorem cross_trace_incomplete_l2_exponent :
    (10 / 7 : ℚ) + 1 / 2 - 19 / 35 = 97 / 70 := by
  norm_num

theorem cross_trace_separate_l1_exponent :
    (24 / 35 : ℚ) + 19 / 35 = 86 / 70 := by
  norm_num

theorem cross_trace_incomplete_loss :
    (97 / 70 : ℚ) - 86 / 70 = 11 / 70 := by
  norm_num

theorem cross_trace_weighted_target :
    ((24 / 35 : ℚ) + 38 / 35) / 2 = 31 / 35 := by
  norm_num

end SOL2
