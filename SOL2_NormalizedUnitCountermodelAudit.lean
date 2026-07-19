import Mathlib

namespace SOL2NormalizedUnitCountermodelAudit

def residues : List ℤ := [1, 3, 5, 7]

def correction (r : ℤ) (a : ℕ) : ℤ :=
  match a % 8 with
  | 0 => 0
  | 1 => 8
  | 2 => 32
  | 3 => 72 + 32 * r
  | 4 => 128
  | 5 => 200 - 64 * r
  | 6 => 32
  | _ => 136 - 32 * r

def delta2 (r : ℤ) (a : ℕ) : ℤ :=
  correction r (a + 2) - 2 * correction r (a + 1) + correction r a

def delta3 (r : ℤ) (a : ℕ) : ℤ :=
  correction r (a + 3) - 3 * correction r (a + 2) +
    3 * correction r (a + 1) - correction r a

theorem correction_periodic (r : ℤ) (a : ℕ) :
    correction r (a + 8) = correction r a := by
  simp [correction, Nat.add_mod]

theorem correction_multiple_eight :
    ∀ r ∈ residues, ∀ a < 8, correction r a % 8 = 0 := by
  native_decide

theorem cyclic_second_multiple_eight :
    ∀ r ∈ residues, ∀ a < 8, delta2 r a % 8 = 0 := by
  native_decide

theorem normalized_third_unit :
    ∀ r ∈ residues, ∀ a < 8,
      delta3 r a % 256 = (32 * (r + 4 * (a : ℤ))) % 256 := by
  native_decide

theorem correction_bounds :
    ∀ r ∈ residues, ∀ a < 8,
      (-248 : ℤ) ≤ correction r a ∧ correction r a ≤ 296 := by
  native_decide

def base (a : ℤ) : ℤ := a + 2 * a^2

theorem base_difference (a b : ℤ) :
    base a - base b = (a - b) * (1 + 2 * (a + b)) := by
  simp [base]
  ring

theorem base_second_difference (a : ℤ) :
    base (a + 2) - 2 * base (a + 1) + base a = 4 := by
  simp [base]
  ring

theorem energy_exponent (ε : ℚ) :
    (2 : ℚ) * (1 + ε / 2) = 2 + ε := by
  ring

theorem primitive_count_exponent : (12 : ℚ) / 5 - 2 = 2 / 5 := by
  norm_num

theorem eighth_moment_exponent :
    (2 : ℚ) / 5 + 8 - 12 / 5 = 6 := by
  norm_num

theorem target_loss : (6 : ℚ) - 24 / 5 = 6 / 5 := by
  norm_num

end SOL2NormalizedUnitCountermodelAudit
