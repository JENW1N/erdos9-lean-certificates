import Mathlib

open scoped BigOperators

namespace SOL2DigitLiftEnergyAudit

/-- Exact mass of the nonnegative-lag triangular weights. -/
theorem sum_squares_one_to (L : ℕ) :
    (∑ j ∈ Finset.range L, (((j + 1 : ℕ) : ℚ) ^ 2)) =
      (L : ℚ) * ((L + 1 : ℕ) : ℚ) * ((2 * L + 1 : ℕ) : ℚ) / 6 := by
  induction L with
  | zero => simp
  | succ L ih =>
      rw [Finset.sum_range_succ]
      rw [ih]
      push_cast
      ring

/-- The triangular square weights have at least cubic mass. -/
theorem sum_squares_ge_third_cube (L : ℕ) :
    (L : ℚ) ^ 3 / 3 ≤
      ∑ j ∈ Finset.range L, (((j + 1 : ℕ) : ℚ) ^ 2) := by
  rw [sum_squares_one_to]
  have hL : (0 : ℚ) ≤ (L : ℚ) := by positivity
  push_cast
  nlinarith

/-- Every diagonal difference fiber contains the `B` trivial pairs. -/
theorem weighted_diagonal_lower
    (L B : ℕ) (energy : ℕ → ℚ)
    (henergy : ∀ j < L, (B : ℚ) ^ 2 ≤ energy j) :
    ((L : ℚ) ^ 3 / 3) * (B : ℚ) ^ 2 ≤
      ∑ j ∈ Finset.range L,
        (((j + 1 : ℕ) : ℚ) ^ 2) * energy j := by
  calc
    ((L : ℚ) ^ 3 / 3) * (B : ℚ) ^ 2
        ≤ (∑ j ∈ Finset.range L, (((j + 1 : ℕ) : ℚ) ^ 2)) *
            (B : ℚ) ^ 2 :=
      mul_le_mul_of_nonneg_right (sum_squares_ge_third_cube L) (sq_nonneg _)
    _ = ∑ j ∈ Finset.range L,
          (((j + 1 : ℕ) : ℚ) ^ 2) * (B : ℚ) ^ 2 := by
      rw [Finset.sum_mul]
    _ ≤ ∑ j ∈ Finset.range L,
          (((j + 1 : ℕ) : ℚ) ^ 2) * energy j := by
      apply Finset.sum_le_sum
      intro j hj
      exact mul_le_mul_of_nonneg_left
        (henergy j (Finset.mem_range.mp hj)) (sq_nonneg _)

/-- With `H = L B`, the forced lower bound is exactly `H² L / 3`. -/
theorem digit_lift_scale_identity (L B : ℕ) :
    ((L : ℚ) ^ 3 / 3) * (B : ℚ) ^ 2 =
      (1 / 3 : ℚ) * (((L * B : ℕ) : ℚ) ^ 2) * (L : ℚ) := by
  push_cast
  ring

theorem digit_lift_energy_lower
    (L B : ℕ) (energy : ℕ → ℚ)
    (henergy : ∀ j < L, (B : ℚ) ^ 2 ≤ energy j) :
    (1 / 3 : ℚ) * (((L * B : ℕ) : ℚ) ^ 2) * (L : ℚ) ≤
      ∑ j ∈ Finset.range L,
        (((j + 1 : ℕ) : ℚ) ^ 2) * energy j := by
  rw [← digit_lift_scale_identity]
  exact weighted_diagonal_lower L B energy henergy

theorem synchronized_exponents :
    (2 : ℚ) + 2 / 5 = 12 / 5 ∧
    (12 : ℚ) / 5 - 2 = 2 / 5 ∧
    (6 : ℚ) - 2 / 5 = 28 / 5 ∧
    (28 : ℚ) / 5 - 24 / 5 = 4 / 5 := by
  norm_num

end SOL2DigitLiftEnergyAudit
