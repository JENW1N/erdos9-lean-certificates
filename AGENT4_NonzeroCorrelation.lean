import Mathlib.Tactic

/-!
# Exact-shell averaging obstruction to a uniform nonzero correlation cap
-/

namespace Agent4NonzeroCorrelation

/-- Dividing the exact shell mass N^2/R by its Q/(2R) shifts leaves
the density coefficient 2N^2/Q, independently of R. -/
theorem exactShellAverage
    (N R Q : ℚ) (hR : R ≠ 0) (hQ : Q ≠ 0) :
    (N ^ 2 / R) / (Q / (2 * R)) = 2 * N ^ 2 / Q := by
  field_simp [hR, hQ]
  ring

/-- Terminal substitution for the forced exact-shell coefficient. -/
theorem terminalDensityCoefficient
    (H K Q V : ℚ) (hK : K ≠ 0) (hQ : Q ≠ 0) :
    2 * (H ^ 2 / (2 * K)) / (Q / (16 * V)) =
      16 * V * H ^ 2 / (K * Q) := by
  field_simp [hK, hQ]
  ring

/-- In the explicit residual cell, the shell average exceeds K^2*N1
by the exact factor 2^39. -/
theorem residualCountercellRatio :
    (2 : ℕ) ^ 162 = (2 : ℕ) ^ 39 * (2 : ℕ) ^ 123 := by
  norm_num [pow_add]

/-- Even assigning the proposed cap to every exact-r shift cannot
account for the exact shell mass in the explicit cell. -/
theorem residualShellMassContradiction :
    (2 : ℕ) ^ 68 * (2 : ℕ) ^ 123 < (2 : ℕ) ^ 230 := by
  norm_num [pow_add]

#print axioms exactShellAverage
#print axioms terminalDensityCoefficient
#print axioms residualCountercellRatio
#print axioms residualShellMassContradiction

end Agent4NonzeroCorrelation
