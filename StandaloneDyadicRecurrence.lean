import Mathlib

namespace Erdos10Dyadic

def pc (n : ℕ) : ℕ := n.bitIndices.length

@[simp] theorem pc_two_mul (u : ℕ) : pc (2 * u) = pc u := by
  simpa [pc, Nat.bit_false] using Nat.bitIndices_bit_false u

@[simp] theorem pc_two_mul_add_one (u : ℕ) : pc (2 * u + 1) = pc u + 1 := by
  simpa [pc, Nat.bit_true] using Nat.bitIndices_bit_true u

def ScaledRepresentable (j k N : ℕ) : Prop :=
  ∃ p u : ℕ, Nat.Prime p ∧ N = p + 2 ^ j * u ∧ pc u ≤ k

theorem scaledRepresentable_recursion {j k N : ℕ} (hk : 0 < k) :
    ScaledRepresentable j k N ↔
      ScaledRepresentable (j + 1) k N ∨
        (2 ^ j ≤ N ∧ ScaledRepresentable (j + 1) (k - 1) (N - 2 ^ j)) := by
  constructor
  · rintro ⟨p, u, hp, hN, hu⟩
    rcases Nat.even_or_odd u with heven | hodd
    · obtain ⟨v, hv⟩ := heven
      left
      refine ⟨p, v, hp, ?_, ?_⟩
      · rw [hv] at hN
        rw [pow_succ]
        have h2 : 2 ^ j * (v + v) = 2 ^ j * 2 * v := by ring
        omega
      · have hpc : pc u = pc v := by
          rw [hv]
          simpa [two_mul] using pc_two_mul v
        omega
    · obtain ⟨v, hv⟩ := hodd
      have hdecomp : 2 ^ j * u = 2 ^ j + 2 ^ (j + 1) * v := by
        rw [hv, pow_succ]
        ring
      rw [hdecomp] at hN
      right
      have hjN : 2 ^ j ≤ N := by omega
      refine ⟨hjN, p, v, hp, ?_, ?_⟩
      · omega
      · have hpc : pc u = pc v + 1 := by
          rw [hv]
          simpa [two_mul] using pc_two_mul_add_one v
        omega
  · rintro (heven | ⟨hjN, hodd⟩)
    · rcases heven with ⟨p, v, hp, hN, hv⟩
      refine ⟨p, 2 * v, hp, ?_, ?_⟩
      · rw [hN, pow_succ]
        ring
      · simpa using hv
    · rcases hodd with ⟨p, v, hp, hN, hv⟩
      refine ⟨p, 2 * v + 1, hp, ?_, ?_⟩
      · have hrestore : N = (N - 2 ^ j) + 2 ^ j :=
          (Nat.sub_add_cancel hjN).symm
        rw [hrestore, hN, pow_succ]
        ring
      · simp only [pc_two_mul_add_one]
        omega

end Erdos10Dyadic
