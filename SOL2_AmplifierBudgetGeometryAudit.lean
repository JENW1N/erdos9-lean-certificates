import Mathlib.Tactic

/-!
# SOL2: geometry-free mass cap in the MW pair-display ledger

This file proves only the algebraic consequence of the displayed absorption
inequality.  The analytic provenance of that inequality is cited separately
in `RUNG14.md:54-64`.
-/

namespace SOL2AmplifierBudgetGeometryAudit

/-- Equivalently, after the threshold contributes `V^4`, the complete
mass-and-threshold gain is at most `V^12`. -/
theorem threshold_times_total_mass_le_twelfth_power
    {V q₁ Q : ℝ}
    (hV : 0 ≤ V)
    (habsorb : q₁ * Q ≤ V ^ 8) :
    V ^ 4 * (q₁ * Q) ≤ V ^ 12 := by
  have hV4 : 0 ≤ V ^ 4 := by positivity
  calc
    V ^ 4 * (q₁ * Q) ≤ V ^ 4 * V ^ 8 :=
      mul_le_mul_of_nonneg_left habsorb hV4
    _ = V ^ 12 := by ring

/-- A finite multi-stage amplifier enters the final pair display through its
single total mass `Q`; once that final display supplies `q₁ * Q ≤ V^8`, the
same twelfth-power cap holds without any condition on the number of stages. -/
theorem multistage_total_mass_cap
    {V q₁ Q₁ Q₂ Q₃ : ℝ}
    (hV : 0 ≤ V)
    (hfinal : q₁ * (Q₁ * Q₂ * Q₃) ≤ V ^ 8) :
    V ^ 4 * (q₁ * (Q₁ * Q₂ * Q₃)) ≤ V ^ 12 := by
  exact threshold_times_total_mass_le_twelfth_power hV hfinal

#print axioms threshold_times_total_mass_le_twelfth_power
#print axioms multistage_total_mass_cap

end SOL2AmplifierBudgetGeometryAudit
