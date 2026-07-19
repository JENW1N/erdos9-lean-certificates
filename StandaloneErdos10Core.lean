/-!
Standalone core formalization for Erdős Problem 10.

This file avoids Mathlib and checks directly with:

  lean StandaloneErdos10Core.lean
-/

namespace StandaloneErdos10

def Prime (p : Nat) : Prop :=
  2 <= p /\ forall a b : Nat, p = a * b -> a = 1 \/ b = 1

def powTwoSum : List Nat -> Nat
  | [] => 0
  | a :: as => 2 ^ a + powTwoSum as

def Representable (k n : Nat) : Prop :=
  Exists fun p : Nat =>
    Exists fun as : List Nat =>
      Prime p /\ as.length <= k /\ n = p + powTwoSum as

def Odd (n : Nat) : Prop :=
  n % 2 = 1

def ErdosProblem10 : Prop :=
  Exists fun k : Nat =>
    Exists fun N : Nat =>
      forall n : Nat, N <= n -> Representable k n

def OddEventuallyRepresentable (k N : Nat) : Prop :=
  forall n : Nat, N <= n -> Odd n -> Representable k n

theorem powTwoSum_cons_zero (as : List Nat) :
    powTwoSum (0 :: as) = 1 + powTwoSum as := by
  simp [powTwoSum]

theorem representable_mono {j k n : Nat} (hjk : j <= k)
    (hn : Representable j n) : Representable k n := by
  rcases hn with ⟨p, as, hp, hlen, hEq⟩
  exact ⟨p, as, hp, Nat.le_trans hlen hjk, hEq⟩

theorem representable_add_one {k n : Nat}
    (hn : Representable k n) : Representable (k + 1) (n + 1) := by
  rcases hn with ⟨p, as, hp, hlen, hEq⟩
  refine ⟨p, 0 :: as, hp, ?_, ?_⟩
  · exact Nat.succ_le_succ hlen
  · simp [powTwoSum, hEq, Nat.add_assoc, Nat.add_left_comm, Nat.add_comm]

theorem odd_pred_of_even {n : Nat} (hn2 : 1 <= n) (heven : n % 2 = 0) :
    Odd (n - 1) := by
  unfold Odd
  omega

theorem odd_or_even (n : Nat) : Odd n \/ n % 2 = 0 := by
  unfold Odd
  have hlt : n % 2 < 2 := Nat.mod_lt n (by decide)
  omega

theorem erdosProblem10_of_oddEventuallyRepresentable {k N : Nat}
    (hodd : OddEventuallyRepresentable k N) :
    ErdosProblem10 := by
  refine ⟨k + 1, Nat.max (N + 1) 1, ?_⟩
  intro n hn
  have hNsucc : N + 1 <= n :=
    Nat.le_trans (Nat.le_max_left (N + 1) 1) hn
  have hnN : N <= n := Nat.le_trans (Nat.le_succ N) hNsucc
  have hn1 : 1 <= n := Nat.le_trans (Nat.le_max_right (N + 1) 1) hn
  rcases odd_or_even n with hnOdd | hnEven
  · exact representable_mono (Nat.le_succ k) (hodd n hnN hnOdd)
  · have hpredOdd : Odd (n - 1) := odd_pred_of_even hn1 hnEven
    have hpredN : N <= n - 1 := by
      have hlt : N < n := Nat.lt_of_succ_le hNsucc
      omega
    have hpredRep : Representable k (n - 1) := hodd (n - 1) hpredN hpredOdd
    have hsum : n = (n - 1) + 1 := by omega
    rw [hsum]
    exact representable_add_one hpredRep

theorem erdosProblem10_iff_odd_eventual :
    ErdosProblem10 <->
      Exists fun k : Nat =>
        Exists fun N : Nat =>
          OddEventuallyRepresentable k N := by
  constructor
  · intro h
    rcases h with ⟨k, N, hrep⟩
    exact ⟨k, N, fun n hn _ => hrep n hn⟩
  · intro h
    rcases h with ⟨k, N, hodd⟩
    exact erdosProblem10_of_oddEventuallyRepresentable hodd

end StandaloneErdos10
