import Mathlib.Tactic

/-!
# Agent 5: algebraic certificates for the multistage amplifier LP

The analytic input `(q₁ * Q)^(1/4) ≤ V^2` is documented separately in
`AGENT5_MULTISTAGE_LP.md`.  This file checks its exact algebraic consumers.
-/

namespace Agent5MultistageLP

/-- The exponent LP has objective at most twelve, without a power-law
relation between the two conductor exponents. -/
theorem asymmetric_exponent_cap
    {α lam ρ : ℝ}
    (heffective : ρ ≤ lam)
    (habsorb : α + lam ≤ 8) :
    4 + α + ρ ≤ 12 := by
  linarith

/-- Once pair absorption caps total effective mass by `V^8`, the separate
threshold factor `V^4` gives at most `V^12`. -/
theorem threshold_mass_cap
    {V mass : ℝ}
    (hmass : mass ≤ V ^ 8) :
    V ^ 4 * mass ≤ V ^ 12 := by
  have hV4 : 0 ≤ V ^ 4 := by positivity
  calc
    V ^ 4 * mass ≤ V ^ 4 * V ^ 8 :=
      mul_le_mul_of_nonneg_left hmass hV4
    _ = V ^ 12 := by ring

/-- The same cap after restricting to one of `D` conductor cosets: only the
quotient conductor `Q / D` remains usable. -/
theorem subdivided_mass_cap
    {V q₁ Q D : ℝ}
    (habsorb : q₁ * (Q / D) ≤ V ^ 8) :
    V ^ 4 * (q₁ * (Q / D)) ≤ V ^ 12 := by
  exact threshold_mass_cap habsorb

/-- The loss `D` from summing square-root block errors cancels the `D`
cosets in the final conductor average. -/
theorem coset_loss_cancels
    {Q D : ℝ}
    (hQ : Q ≠ 0) :
    D / Q = 1 / (Q / D) := by
  field_simp

/-- A literal degree-four allocation exists in the relaxed coordinate LP,
but its total mass exponent is still eight and its output exponent twelve. -/
theorem formal_degree_four_is_still_twelve :
    let α : ℚ := 8 / 5
    let lam : ℚ := 32 / 5
    lam = 4 * α ∧ α + lam = 8 ∧ 4 + α + lam = 12 := by
  norm_num

#print axioms asymmetric_exponent_cap
#print axioms threshold_mass_cap
#print axioms subdivided_mass_cap
#print axioms coset_loss_cancels
#print axioms formal_degree_four_is_still_twelve

end Agent5MultistageLP
