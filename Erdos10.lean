import Mathlib

/-!
# Erdős Problem 10: formal statement

This file copies the mathematical content of the authoritative
`formal-conjectures` statement and proves that its global formulation is
equivalent to the usual "every sufficiently large integer" formulation.
-/

namespace Erdos10

/-- Naturals expressible as a prime plus at most `k` powers of two. -/
abbrev sumPrimeAndTwoPows (k : ℕ) : Set ℕ :=
  {p + (pows.map (2 ^ ·)).sum |
    (p : ℕ) (pows : Multiset ℕ) (_ : p.Prime) (_ : pows.card ≤ k)}

/-- The literal eventual formulation of Erdős Problem 10. -/
def EventuallyRepresentable : Prop :=
  ∃ k N : ℕ, ∀ n : ℕ, N ≤ n → n ∈ sumPrimeAndTwoPows k

/-- The `formal-conjectures` formulation, with the two impossible naturals removed. -/
def AllNontrivialRepresentable : Prop :=
  ∃ k : ℕ, sumPrimeAndTwoPows k = Set.univ \ {0, 1}

theorem sumPrimeAndTwoPows_mono {k K : ℕ} (hkK : k ≤ K) :
    sumPrimeAndTwoPows k ⊆ sumPrimeAndTwoPows K := by
  rintro n ⟨p, pows, hp, hcard, rfl⟩
  exact ⟨p, pows, hp, hcard.trans hkK, rfl⟩

theorem mem_sumPrimeAndTwoPows_of_two_le {n K : ℕ}
    (hn : 2 ≤ n) (hcard : n - 2 ≤ K) :
    n ∈ sumPrimeAndTwoPows K := by
  refine ⟨2, Multiset.replicate (n - 2) 0, Nat.prime_two, ?_, ?_⟩
  · simpa using hcard
  · simp [Nat.add_sub_of_le hn]

theorem two_le_of_mem_sumPrimeAndTwoPows {n k : ℕ}
    (hn : n ∈ sumPrimeAndTwoPows k) : 2 ≤ n := by
  rcases hn with ⟨p, pows, hp, hcard, rfl⟩
  exact hp.two_le.trans (Nat.le_add_right p _)

/-- Allowing `2^0 = 1` lets one absorb every finite exceptional segment by
increasing the uniform number of summands. -/
theorem eventuallyRepresentable_iff_allNontrivialRepresentable :
    EventuallyRepresentable ↔ AllNontrivialRepresentable := by
  constructor
  · rintro ⟨k, N, h⟩
    refine ⟨max k N, Set.ext ?_⟩
    intro n
    constructor
    · intro hn
      have hn2 : 2 ≤ n := two_le_of_mem_sumPrimeAndTwoPows hn
      simp only [Set.mem_diff, Set.mem_univ, Set.mem_insert_iff,
        Set.mem_singleton_iff, true_and]
      omega
    · intro hn
      simp only [Set.mem_diff, Set.mem_univ, Set.mem_insert_iff,
        Set.mem_singleton_iff, true_and] at hn
      have hn2 : 2 ≤ n := by omega
      by_cases hN : N ≤ n
      · exact sumPrimeAndTwoPows_mono (Nat.le_max_left k N) (h n hN)
      · apply mem_sumPrimeAndTwoPows_of_two_le hn2
        omega
  · rintro ⟨k, hk⟩
    refine ⟨k, 2, ?_⟩
    intro n hn
    rw [hk]
    simp only [Set.mem_diff, Set.mem_univ, Set.mem_insert_iff,
      Set.mem_singleton_iff, true_and]
    omega

end Erdos10
