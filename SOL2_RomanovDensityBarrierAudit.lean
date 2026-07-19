import Mathlib.Tactic

namespace SOL2RomanovDensityBarrierAudit

open scoped BigOperators

/-- The number of words of length at most twenty on a 300-symbol alphabet is
strictly smaller than the period `2^300 - 1`.  This is the finite pigeonhole
input for the periodic positive-density model in the Romanov-to-cube audit. -/
theorem twenty_word_capacity_lt_mersenne_period :
    (∑ j ∈ Finset.range 21, (300 : ℕ) ^ j) < 2 ^ (300 : ℕ) - 1 := by
  norm_num [Finset.sum_range_succ]

theorem twenty_coordinate_capacity_lt_mersenne_period :
    (∑ j ∈ Finset.range 21, (300 : ℕ) ^ j) + 1 ≤ 2 ^ (300 : ℕ) := by
  calc
    (∑ j ∈ Finset.range 21, (300 : ℕ) ^ j) + 1 ≤
        2 ^ (300 : ℕ) - 1 := by
      simpa [Nat.succ_eq_add_one] using
        Nat.succ_le_iff.mpr twenty_word_capacity_lt_mersenne_period
    _ ≤ 2 ^ (300 : ℕ) := Nat.sub_le _ _

/-- The periodic model can retain more than seven eighths of the residue
classes while deleting every twenty-coordinate binary sum from one centre
class. -/
theorem deleted_capacity_is_less_than_one_eighth :
    8 * (∑ j ∈ Finset.range 21, (300 : ℕ) ^ j) <
      2 ^ (300 : ℕ) - 1 := by
  norm_num [Finset.sum_range_succ]

end SOL2RomanovDensityBarrierAudit
