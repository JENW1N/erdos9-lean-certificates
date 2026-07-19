import Mathlib

namespace SOL2OneCoordinateMajorantAudit

/-- An interval envelope is always at least half its width. -/
theorem max_abs_deviation_ge_half
    {x U : ℝ} (hx : 0 ≤ x) (hU : 0 ≤ U) :
    U / 2 ≤ max x |U - x| := by
  by_cases h : U / 2 ≤ x
  · exact h.trans (le_max_left _ _)
  · have hxlt : x < U / 2 := lt_of_not_ge h
    have hdiff : U / 2 < U - x := by linarith
    exact le_trans hdiff.le
      ((le_abs_self (U - x)).trans (le_max_right _ _))

/-- One prime row exceeds the local 35/8 main once its logarithmic
coefficient passes the exact 35(H-11)/4 threshold. -/
theorem one_coordinate_row_exceeds_local_main
    {Hminus C U0 U x lambda : ℝ}
    (hH : 0 ≤ Hminus)
    (hU0 : 0 < U0)
    (hC : C = U0 * Hminus)
    (hU : U0 ≤ U)
    (hx : 0 ≤ x)
    (hlambda : (35 / 4 : ℝ) * Hminus < lambda) :
    (35 / 8 : ℝ) * C < lambda * max x |U - x| := by
  have hUnonneg : 0 ≤ U := hU0.le.trans hU
  have hmax : U0 / 2 ≤ max x |U - x| := by
    have hhalf : U0 / 2 ≤ U / 2 := by linarith
    exact hhalf.trans (max_abs_deviation_ge_half hx hUnonneg)
  have hlambdaPos : 0 < lambda := by nlinarith
  have hmul :
      lambda * (U0 / 2) ≤ lambda * max x |U - x| :=
    mul_le_mul_of_nonneg_left hmax hlambdaPos.le
  have hstrict :
      (35 / 8 : ℝ) * C < lambda * (U0 / 2) := by
    rw [hC]
    nlinarith
  exact hstrict.trans_le hmul

/-- The quarter-face scale inequalities put the logarithmic coefficient
strictly past the row threshold. -/
theorem quarter_scale_crosses_threshold
    {J Hminus lambda : ℝ}
    (hJ : 0 < J)
    (hH : Hminus ≤ J / 48)
    (hlambda : 3 * J / 8 ≤ lambda) :
    (35 / 4 : ℝ) * Hminus < lambda := by
  have hleft :
      (35 / 4 : ℝ) * Hminus ≤ (35 / 4 : ℝ) * (J / 48) :=
    mul_le_mul_of_nonneg_left hH (by norm_num)
  have hconst : (35 / 4 : ℝ) * (J / 48) < 3 * J / 8 := by
    nlinarith
  exact (hleft.trans_lt hconst).trans_le hlambda

theorem exponent_and_constant_ledger :
    (11 : ℚ) + 1 = 12 ∧
    12 - 12 = 0 ∧
    (3 : ℚ) / 8 - 35 / 192 = 37 / 192 ∧
    (35 : ℚ) / 4 / 48 = 35 / 192 := by
  norm_num

end SOL2OneCoordinateMajorantAudit
