import StandalonePeriodicCoverChecker

/-!
Executable enumeration of reduced exponent cells.

`ReducedCells k period` is the finite list of all lists of length at most `k`
whose entries lie in `0, ..., period - 1`.  For `0 < period`, it enumerates the
reduction modulo `period` of every exponent list of length at most `k`.
-/

namespace StandaloneErdos10

def CellsExact (alphabet : List Nat) : Nat -> List (List Nat)
  | 0 => [[]]
  | n + 1 => alphabet.flatMap fun a =>
      (CellsExact alphabet n).map fun cell => a :: cell

def CellsUpTo (alphabet : List Nat) : Nat -> List (List Nat)
  | 0 => [[]]
  | k + 1 => CellsUpTo alphabet k ++ CellsExact alphabet (k + 1)

def ReducedCells (k period : Nat) : List (List Nat) :=
  CellsUpTo (List.range period) k

theorem cellsExact_complete {alphabet xs : List Nat} {n : Nat}
    (hlen : xs.length = n)
    (hall : forall a : Nat, a ∈ xs -> a ∈ alphabet) :
    xs ∈ CellsExact alphabet n := by
  induction xs generalizing n with
  | nil =>
      subst n
      simp [CellsExact]
  | cons a xs ih =>
      cases n with
      | zero =>
          simp at hlen
      | succ n =>
          have ha : a ∈ alphabet := hall a (by simp)
          have htail_len : xs.length = n := by
            simp at hlen
            exact hlen
          have htail_all : forall b : Nat, b ∈ xs -> b ∈ alphabet := by
            intro b hb
            exact hall b (by simp [hb])
          have htail_mem := ih htail_len htail_all
          simp [CellsExact, ha, htail_mem]

theorem cellsUpTo_complete {alphabet xs : List Nat} {k : Nat}
    (hlen : xs.length <= k)
    (hall : forall a : Nat, a ∈ xs -> a ∈ alphabet) :
    xs ∈ CellsUpTo alphabet k := by
  induction k generalizing xs with
  | zero =>
      cases xs with
      | nil =>
          simp [CellsUpTo]
      | cons a xs =>
          simp at hlen
  | succ k ih =>
      by_cases hshort : xs.length <= k
      · have hmem := ih hshort hall
        simp [CellsUpTo, hmem]
      · have hlen_eq : xs.length = k + 1 := by omega
        have hexact := cellsExact_complete hlen_eq hall
        simp [CellsUpTo, hexact]

theorem reduce_entries_in_range {period : Nat} (hperiod : 0 < period)
    (as : List Nat) :
    forall a : Nat, a ∈ ReduceExponents period as -> a ∈ List.range period := by
  intro a ha
  unfold ReduceExponents at ha
  rcases List.mem_map.mp ha with ⟨b, hb, hba⟩
  subst a
  exact List.mem_range.mpr (Nat.mod_lt b hperiod)

theorem reducedCells_enumerates {k period : Nat} (hperiod : 0 < period) :
    EnumeratesReducedCells k period (ReducedCells k period) := by
  intro as hlen
  refine ⟨ReduceExponents period as, ?_, rfl⟩
  unfold ReducedCells
  apply cellsUpTo_complete
  · unfold ReduceExponents
    simpa using hlen
  · exact reduce_entries_in_range hperiod as

theorem periodicCover_of_reducedCellsBool {k period target : Nat}
    {moduli : List Nat}
    (hperiod : 0 < period)
    (hcheck :
      PeriodicCoverCellsListBool period target moduli
        (ReducedCells k period) = true) :
    PeriodicCover k period target moduli :=
  periodicCover_of_cellsBool (reducedCells_enumerates hperiod) hcheck

theorem exceptional_of_reducedCellsBool {k period target N : Nat}
    {moduli : List Nat}
    (hperiod : 0 < period)
    (hres : ResidueClassFor target moduli N)
    (hsmall : PeriodicCoverSmallModuli k period moduli N)
    (hcheck :
      PeriodicCoverCellsListBool period target moduli
        (ReducedCells k period) = true) :
    Exceptional k N :=
  exceptional_of_periodicCover hres
    (periodicCover_of_reducedCellsBool hperiod hcheck)
    hsmall

end StandaloneErdos10
