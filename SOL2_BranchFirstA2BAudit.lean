import Mathlib

namespace SOL2BranchFirstA2BAudit

/-!
Exact rational-exponent audit for the branch-first two-A calculation.
The analytic inequalities themselves are recorded in
`SOL2_BRANCH_FIRST_A2B_AUDIT.md`; this file verifies every exponent comparison
used there.
-/

def A (z : ℚ × ℚ) : ℚ × ℚ :=
  (z.1 / (2 * (z.1 + 1)),
    (z.1 + z.2 + 1) / (2 * (z.1 + 1)))

def B (z : ℚ × ℚ) : ℚ × ℚ :=
  (z.2 - 1 / 2, z.1 + 1 / 2)

theorem a2b_pair : A (A (B (0, 1))) = (1 / 14, 11 / 14) := by
  norm_num [A, B]

/-- With `H₂ = Q (u h₁)^(-1/3)`, each of the two balanced terms
has exponents `Q^(1/2) (u h₁)^(1/6)` after taking a square root. -/
theorem inner_balance :
    (1 : ℚ) - 1 / 2 = 1 / 2 ∧
    (1 : ℚ) / 4 + 1 / 4 = 1 / 2 ∧
    (1 : ℚ) / 4 - 1 / 12 = 1 / 6 := by
  norm_num

/-- With `H₁ = Q^(3/7) u^(-1/7)`, the outer balanced square has
exponents `Q^(11/7) u^(1/7)`. -/
theorem outer_balance :
    (2 : ℚ) - 3 / 7 = 11 / 7 ∧
    (3 : ℚ) / 2 + (3 / 7) / 6 = 11 / 7 ∧
    (1 : ℚ) / 6 - (1 / 7) / 6 = 1 / 7 := by
  norm_num

theorem square_root_main_exponents :
    (11 : ℚ) / 7 / 2 = 11 / 14 ∧
    (1 : ℚ) / 7 / 2 = 1 / 14 := by
  norm_num

/-- The second-stage completion floor `Q^(3/2)` enters the first
correlation as `Q^(3/4)` and the original sum as `Q^(7/8)`. -/
theorem floor_exponents :
    (3 : ℚ) / 2 / 2 = 3 / 4 ∧
    ((1 : ℚ) + 3 / 4) / 2 = 7 / 8 := by
  norm_num

/-- Exact crossing of the main A²B term with the target. -/
theorem main_target_threshold :
    ((11 : ℚ) / 14 - 1 / 2) /
        (1 / 4 - 1 / 14) = 8 / 5 := by
  norm_num

/-- The floor is absorbed already at `u = Q^(3/2)`, hence throughout
the main range `u >= Q^(8/5)`. -/
theorem floor_target_threshold :
    ((7 : ℚ) / 8 - 1 / 2) / (1 / 4) = 3 / 2 ∧
    (3 : ℚ) / 2 < 8 / 5 := by
  norm_num

/-- In the relevant strip `8/5 <= tau <= 2`, the two shift lengths
have positive exponents.  At the largest outer shift,
`H₂ = Q^(6/7) u^(-2/7)`. -/
theorem shift_range_at_endpoints :
    (3 : ℚ) / 7 - (2 : ℚ) / 7 = 1 / 7 ∧
    (3 : ℚ) / 7 - ((8 : ℚ) / 5) / 7 = 1 / 5 ∧
    (6 : ℚ) / 7 - 2 * ((8 : ℚ) / 5) / 7 = 2 / 5 ∧
    (6 : ℚ) / 7 - 2 * (2 : ℚ) / 7 = 2 / 7 := by
  norm_num

/-- Directly weighting the pure p-adic A²B estimate by partial
summation pays `u^1`, not the needed `u^(1/14)`. -/
theorem direct_weight_exponent_gap :
    (1 : ℚ) - 1 / 14 = 13 / 14 ∧
    (1 : ℚ) / 14 < 1 := by
  norm_num

end SOL2BranchFirstA2BAudit
