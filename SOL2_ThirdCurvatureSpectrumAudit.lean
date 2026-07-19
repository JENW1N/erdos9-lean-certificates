import Mathlib

namespace SOL2ThirdCurvatureSpectrumAudit

def eps (a : ℕ) : ℤ := (-1 : ℤ) ^ a

def P (a : ℕ) : ℤ := 4 + a + 2 * (a : ℤ)^2 - 4 * eps a

theorem eps_succ (a : ℕ) : eps (a + 1) = -eps a := by
  simp [eps, pow_succ]

theorem first_difference (a : ℕ) :
    P (a + 1) - P a = 4 * (a : ℤ) + 3 + 8 * eps a := by
  simp [P, eps, pow_succ]
  ring

theorem second_difference (a : ℕ) :
    P (a + 2) - 2 * P (a + 1) + P a = 4 - 16 * eps a := by
  simp [P, eps, pow_succ]
  ring

theorem third_difference (a : ℕ) :
    P (a + 3) - 3 * P (a + 2) + 3 * P (a + 1) - P a = 32 * eps a := by
  simp [P, eps, pow_succ]
  ring

theorem detector_polynomial_identity (x : ℤ) :
    (x + 12) * (x + 4)^3 - x * (x + 8)^3 = 128 * (x + 6) := by
  ring

theorem tightened_periodic_curvature_table :
    ((33 : ℤ) - 3 * 28 + 3 * 5 - 0 = 4 * (-9)) ∧
    ((32 : ℤ) - 3 * 33 + 3 * 28 - 5 = 4 * 3) ∧
    ((21 : ℤ) - 3 * 32 + 3 * 33 - 28 = 4 * (-1)) ∧
    ((12 : ℤ) - 3 * 21 + 3 * 32 - 33 = 4 * 3) ∧
    ((1 : ℤ) - 3 * 12 + 3 * 21 - 32 = 4 * (-1)) ∧
    ((0 : ℤ) - 3 * 1 + 3 * 12 - 21 = 4 * 3) ∧
    ((5 : ℤ) - 3 * 0 + 3 * 1 - 12 = 4 * (-1)) ∧
    ((28 : ℤ) - 3 * 5 + 3 * 0 - 1 = 4 * 3) := by
  norm_num

theorem tightened_eighth_constant :
    (16 : ℚ) * (9 / 4096) = 9 / 256 := by
  norm_num

theorem count_exponent : (12 : ℚ) / 5 - 2 = 2 / 5 := by
  norm_num

theorem model_eighth_exponent :
    (2 : ℚ) / 5 + 8 - 12 / 5 = 6 := by
  norm_num

theorem model_target_loss : (6 : ℚ) - 24 / 5 = 6 / 5 := by
  norm_num

theorem l2_l4_crossing :
    (17 : ℚ) / 5 - 2 * (1 / 2) = 22 / 5 - 4 * (1 / 2) := by
  norm_num

theorem l4_l6_crossing :
    (22 : ℚ) / 5 - 4 * (4 / 5) = 6 - 6 * (4 / 5) := by
  norm_num

theorem actual_eighth_exponent :
    (18 : ℚ) / 5 + 2 * (31 / 35) = 188 / 35 := by
  norm_num

theorem actual_target_miss :
    (188 : ℚ) / 35 - 24 / 5 = 4 / 7 := by
  norm_num

theorem improvement_from_six :
    (6 : ℚ) - 188 / 35 = 22 / 35 := by
  norm_num

end SOL2ThirdCurvatureSpectrumAudit
