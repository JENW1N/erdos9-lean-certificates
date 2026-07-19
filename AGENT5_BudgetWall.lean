import Mathlib.Tactic

/-!
# Agent 5: algebraic certificate for the termwise amplifier-budget audit

The analytic inputs and the logical choice to absorb a displayed upper majorant
term by term are documented in `AGENT5_BUDGET.md`.  This file certifies only their
algebraic exponent consequences.
-/

namespace Agent5BudgetWall

open scoped BigOperators

/-- The asymmetric exponent LP is capped at twelve. -/
theorem asymmetric_lp_cap
    {α lam ρ : ℚ}
    (heffective : ρ ≤ lam)
    (hpair : α + lam ≤ 8) :
    4 + α + ρ ≤ 12 := by
  linarith

/-- A usable mass bounded by `4 V^8` gives a termwise denominator bounded by
`4 V^12`. -/
theorem two_sign_twelfth_cap
    {V mass : ℝ}
    (hmass : mass ≤ 4 * V ^ 8) :
    V ^ 4 * mass ≤ 4 * V ^ 12 := by
  have hV4 : 0 ≤ V ^ 4 := by positivity
  calc
    V ^ 4 * mass ≤ V ^ 4 * (4 * V ^ 8) :=
      mul_le_mul_of_nonneg_left hmass hV4
    _ = 4 * V ^ 12 := by ring

/-- The current symmetric aggregate exponent `θ = 1/4` permits only degree
at most three. -/
theorem current_theta_degree_cap
    {d : ℚ}
    (habsorb : 2 * (1 / 4 : ℚ) * (d + 1) ≤ 2) :
    d ≤ 3 := by
  linarith

/-- General rearrangement of the symmetric aggregate absorption inequality. -/
theorem aggregate_general_degree_cap
    {θ d : ℚ}
    (hθ : 0 < θ)
    (habsorb : 2 * θ * (d + 1) ≤ 2) :
    d ≤ 1 / θ - 1 := by
  have hprod : (d + 1) * θ ≤ 1 := by
    nlinarith [habsorb]
  have hdiv : d + 1 ≤ 1 / θ := (le_div_iff₀ hθ).2 hprod
  linarith

/-- Exact symmetric-aggregate thresholds for degrees 4, 10, and 11. -/
theorem aggregate_theta_thresholds :
    2 * (1 / 5 : ℚ) * (4 + 1) = 2 ∧
    2 * (1 / 11 : ℚ) * (10 + 1) = 2 ∧
    2 * (1 / 12 : ℚ) * (11 + 1) = 2 := by
  norm_num

/-- Replacing the pointwise pair exponent by `γ` produces exponent
`1 + γ(d-1)` after setting `q₁ = V^2`, and the three target values are exact. -/
theorem pointwise_gamma_thresholds :
    1 + (1 / 3 : ℚ) * (4 - 1) = 2 ∧
    1 + (1 / 9 : ℚ) * (10 - 1) = 2 ∧
    1 + (1 / 10 : ℚ) * (11 - 1) = 2 := by
  norm_num

/-- A square-root pointwise pair estimate `γ = 1/2` again caps degree at three. -/
theorem current_gamma_degree_cap
    {d : ℚ}
    (habsorb : 1 + (1 / 2 : ℚ) * (d - 1) ≤ 2) :
    d ≤ 3 := by
  linarith

/-- General rearrangement of the pointwise completed-pair absorption inequality. -/
theorem pointwise_general_degree_cap
    {γ d : ℚ}
    (hγ : 0 < γ)
    (habsorb : 1 + γ * (d - 1) ≤ 2) :
    d ≤ 1 / γ + 1 := by
  have hprod : (d - 1) * γ ≤ 1 := by
    nlinarith [habsorb]
  have hdiv : d - 1 ≤ 1 / γ := (le_div_iff₀ hγ).2 hprod
  linarith

/-- The formal degree-four asymmetric allocation has total exponent twelve. -/
theorem formal_degree_four_allocation :
    let α : ℚ := 8 / 5
    let lam : ℚ := 32 / 5
    lam = 4 * α ∧ α + lam = 8 ∧ 4 + α + lam = 12 := by
  norm_num

/-- The 26th MW-shape cap ties `30/13`, while the 28th cap is strictly smaller
and gives dial `1/8 < 2/15`. -/
theorem dial_threshold_arithmetic :
    (2 : ℚ) + 4 / 13 = 30 / 13 ∧
    (2 : ℚ) + 4 / 14 = 16 / 7 ∧
    (16 / 7 : ℚ) < 30 / 13 ∧
    (1 : ℚ) - 2 / (16 / 7) = 1 / 8 ∧
    (1 / 8 : ℚ) < 2 / 15 := by
  norm_num

/-- Exponent bookkeeping in the complete-family orbit-moment bridge. -/
theorem orbit_bridge_exponent_bookkeeping
    {r : ℚ} (hr : r ≠ 0) :
    (1 - 1 / r) + (1 + 1 / r) = 2 ∧
    -(1 + 1 / r) + 1 / r = -1 ∧
    -(1 - 1 / r) - 1 / r = -1 ∧
    -2 + (-2 * r) / r = -4 ∧
    (1 + 1 / r) + (-1 + 1 / r) - 2 / r = 0 := by
  constructor
  · field_simp [hr]
    ring
  constructor
  · field_simp [hr]
  constructor
  · field_simp [hr]
  constructor
  · field_simp [hr]
    ring
  · field_simp [hr]
    ring

/-- A degree-eleven `V^-28` specialization inside a primitive-preserving
twist fibre is confined to `β ≤ 1/22`, where `V = q^β`. -/
theorem degree_eleven_conductor_range
    {α lam β : ℚ}
    (hq1 : α ≤ 2 * β)
    (hq2 : lam ≤ 1)
    (hmass : 24 * β ≤ α + lam) :
    β ≤ 1 / 22 := by
  linarith

/-- The digit-resolution inequality has the stated equivalent linear form. -/
theorem digit_budget_equiv
    {n n1 n2 : ℚ} :
    (n2 - n1) / 2 ≤ n - n2 ↔ 3 * n2 ≤ 2 * n + n1 := by
  constructor <;> intro h <;> linarith

/-- At the binding exponent `n1 = n/4`, the digit budget caps `n2` at
`3n/4`. -/
theorem binding_digit_degree_cap
    {n n2 : ℚ}
    (hbudget : (n2 - n / 4) / 2 ≤ n - n2) :
    n2 ≤ 3 * n / 4 := by
  linarith

/-- Exact surplus at the maximal conductor-preserving endpoint `n2=n-1`. -/
theorem endpoint_digit_surplus (n : ℚ) :
    (((n - 1) - n / 4) / 2) - (n - (n - 1)) = 3 * n / 8 - 3 / 2 := by
  ring

/-- Formal degree four paired with the second-moment core yields order fourteen. -/
theorem endpoint_fourteenth_order :
    2 * (4 : ℚ) + 6 = 14 := by
  norm_num

/-- Blockwise estimation of the radical-free detector loses the `q₁` factor;
degree eleven then supplies order twenty-six, which ties the current cap. -/
theorem block_chirp_degree_eleven_tie :
    2 * (11 : ℚ) + 4 = 26 ∧
    (2 : ℚ) + 4 / 13 = 30 / 13 := by
  norm_num

/-- Finite centered-cubic reconstruction used in equation (6.48). -/
theorem centered_cubic_identity
    {ι : Type*} (s : Finset ι) (C : ι → ℝ) (S : ℝ)
    (hmean : (∑ x ∈ s, C x) = (s.card : ℝ) * S) :
    (∑ x ∈ s, (C x) ^ 3) =
      (∑ x ∈ s, (C x - S) ^ 3) +
        3 * S * (∑ x ∈ s, (C x) ^ 2) -
        2 * (s.card : ℝ) * S ^ 3 := by
  calc
    (∑ x ∈ s, (C x) ^ 3) =
        ∑ x ∈ s,
          ((C x - S) ^ 3 + 3 * S * (C x) ^ 2 -
            3 * S ^ 2 * C x + S ^ 3) := by
      apply Finset.sum_congr rfl
      intro x hx
      ring
    _ = (∑ x ∈ s, (C x - S) ^ 3) +
          3 * S * (∑ x ∈ s, (C x) ^ 2) -
          3 * S ^ 2 * (∑ x ∈ s, C x) +
          (s.card : ℝ) * S ^ 3 := by
      simp only [Finset.sum_add_distrib, Finset.sum_sub_distrib]
      simp only [← Finset.mul_sum, Finset.sum_const, nsmul_eq_mul]
    _ = (∑ x ∈ s, (C x - S) ^ 3) +
          3 * S * (∑ x ∈ s, (C x) ^ 2) -
          2 * (s.card : ℝ) * S ^ 3 := by
      rw [hmean]
      ring

/-- Endpoint specialization of the positive-mean cubic price in (6.48g). -/
theorem endpoint_cubic_jensen_constant
    {V : ℝ} (hV : V ≠ 0) :
    4 * (V ^ 8) ^ 4 /
      (((V ^ 8 / 2) ^ 2) * (V ^ 2) ^ 2 * V ^ 12) = 16 := by
  field_simp [hV]
  ring

#print axioms asymmetric_lp_cap
#print axioms two_sign_twelfth_cap
#print axioms current_theta_degree_cap
#print axioms aggregate_general_degree_cap
#print axioms aggregate_theta_thresholds
#print axioms pointwise_gamma_thresholds
#print axioms current_gamma_degree_cap
#print axioms pointwise_general_degree_cap
#print axioms formal_degree_four_allocation
#print axioms dial_threshold_arithmetic
#print axioms orbit_bridge_exponent_bookkeeping
#print axioms degree_eleven_conductor_range
#print axioms digit_budget_equiv
#print axioms binding_digit_degree_cap
#print axioms endpoint_digit_surplus
#print axioms endpoint_fourteenth_order
#print axioms block_chirp_degree_eleven_tie
#print axioms centered_cubic_identity
#print axioms endpoint_cubic_jensen_constant

end Agent5BudgetWall
