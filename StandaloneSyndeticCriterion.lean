import StandaloneErdos10Core

/-!
Standalone positive-side bridge for Erdős #10.

If represented integers are eventually backward-syndetic with bounded gap `L`,
then every sufficiently large integer is represented with at most `L` additional
copies of `2^0 = 1`.
-/

namespace StandaloneErdos10

def BackwardSyndeticRepresentable (k L N : Nat) : Prop :=
  forall n : Nat,
    N <= n ->
      Exists fun m : Nat =>
        m <= n /\ n <= m + L /\ Representable k m

theorem powTwoSum_replicate_zero (t : Nat) :
    powTwoSum (List.replicate t 0) = t := by
  induction t with
  | zero =>
      simp [powTwoSum]
  | succ t ih =>
      rw [List.replicate_succ, powTwoSum]
      rw [ih]
      omega

theorem powTwoSum_append (as bs : List Nat) :
    powTwoSum (as ++ bs) = powTwoSum as + powTwoSum bs := by
  induction as with
  | nil =>
      simp [powTwoSum]
  | cons a as ih =>
      simp [powTwoSum, ih, Nat.add_assoc]

theorem representable_add_ones {k L m t : Nat}
    (hm : Representable k m) (ht : t <= L) :
    Representable (k + L) (m + t) := by
  rcases hm with ⟨p, as, hp, hlen, hEq⟩
  refine ⟨p, as ++ List.replicate t 0, hp, ?_, ?_⟩
  · rw [List.length_append, List.length_replicate]
    omega
  · rw [powTwoSum_append, powTwoSum_replicate_zero, hEq]
    omega

theorem erdosProblem10_of_backwardSyndeticRepresentable {k L N : Nat}
    (h : BackwardSyndeticRepresentable k L N) :
    ErdosProblem10 := by
  refine ⟨k + L, N, ?_⟩
  intro n hn
  rcases h n hn with ⟨m, hmn, hgap, hm⟩
  have ht : n - m <= L := by omega
  have hnEq : n = m + (n - m) := by omega
  rw [hnEq]
  exact representable_add_ones hm ht

theorem erdosProblem10_iff_eventually_backwardSyndetic :
    ErdosProblem10 <->
      Exists fun k : Nat =>
        Exists fun L : Nat =>
          Exists fun N : Nat =>
            BackwardSyndeticRepresentable k L N := by
  constructor
  · intro h
    rcases h with ⟨k, N, hrep⟩
    exact ⟨k, 0, N, fun n hn => ⟨n, Nat.le_refl n, by omega, hrep n hn⟩⟩
  · intro h
    rcases h with ⟨k, L, N, hs⟩
    exact erdosProblem10_of_backwardSyndeticRepresentable hs

end StandaloneErdos10
