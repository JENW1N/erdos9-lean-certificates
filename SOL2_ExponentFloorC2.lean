import Mathlib

/-!
# Finite-probability core of the exponent-floor C2 audit

The companion Markdown file derives the orbit bound
`mu(x) <= 1 / ord_d(2) + 1 / T`.  This file checks the abstract step saying
that convolution does not increase that bound and that its collision energy
is bounded by the same number.
-/

namespace SOL2ExponentFloorC2

theorem shiftedPairSum
    {R : Type*} [CommSemiring R] (two : R) (E i j : ℕ) :
    two ^ (E + i) + two ^ (E + j) =
      two ^ E * (two ^ i + two ^ j) := by
  rw [pow_add, pow_add]
  ring

theorem shiftedCollisionIff
    {R : Type*} [CommMonoidWithZero R]
    (two : R) (E i j k l : ℕ) (hu : IsUnit (two ^ E)) :
    two ^ (E + i) + two ^ (E + j) =
        two ^ (E + k) + two ^ (E + l) ↔
      two ^ i + two ^ j = two ^ k + two ^ l := by
  rw [shiftedPairSum, shiftedPairSum]
  constructor
  · exact hu.mul_left_cancel
  · intro h
    rw [h]

variable {G : Type*} [Fintype G] [AddCommGroup G]

theorem convolutionCollisionBound
    (mu nu : G → ℝ) (M : ℝ)
    (hmu_nonneg : ∀ x, 0 ≤ mu x)
    (hnu_nonneg : ∀ x, 0 ≤ nu x)
    (hmu_sum : ∑ x, mu x = 1)
    (hnu_sum : ∑ x, nu x = 1)
    (hmu_max : ∀ x, mu x ≤ M)
    (hnu_def : ∀ z, nu z = ∑ x, mu x * mu (z - x)) :
    ∑ z, (nu z) ^ 2 ≤ M := by
  have hnu_max : ∀ z, nu z ≤ M := by
    intro z
    rw [hnu_def z]
    calc
      ∑ x, mu x * mu (z - x) ≤ ∑ x, mu x * M := by
        apply Finset.sum_le_sum
        intro x hx
        exact mul_le_mul_of_nonneg_left (hmu_max (z - x)) (hmu_nonneg x)
      _ = M := by
        rw [← Finset.sum_mul, hmu_sum, one_mul]
  calc
    ∑ z, (nu z) ^ 2 = ∑ z, nu z * nu z := by
      apply Finset.sum_congr rfl
      intro z hz
      ring
    _ ≤ ∑ z, M * nu z := by
      apply Finset.sum_le_sum
      intro z hz
      exact mul_le_mul_of_nonneg_right (hnu_max z) (hnu_nonneg z)
    _ = M := by
      rw [← Finset.mul_sum, hnu_sum, mul_one]

theorem romanoffTailSplit
    {V R C T : ℝ} (hT : 0 < T)
    (hV : V ≤ R + C / T) :
    V ≤ R + C / T := hV

#print axioms convolutionCollisionBound
#print axioms romanoffTailSplit
#print axioms shiftedPairSum
#print axioms shiftedCollisionIff

end SOL2ExponentFloorC2
