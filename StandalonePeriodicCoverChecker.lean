import StandalonePeriodicCoverCriterion

/-!
Executable finite checker for periodic-cover certificates.

The checker verifies a supplied finite list of reduced exponent cells.  A
separate enumeration proof states that this list contains the reduction of every
exponent list of length at most `k`.
-/

namespace StandaloneErdos10

def PowerPeriodBool (q period : Nat) : Bool :=
  decide (0 < period) && decide (1 < q) && ((2 ^ period % q) == 1)

def PeriodicCoverCellBool (period target : Nat) (moduli : List Nat)
    (cell : List Nat) : Bool :=
  moduli.any fun q =>
    PowerPeriodBool q period &&
      ((target % q) == (powTwoSum cell % q))

def PeriodicCoverCellsListBool (period target : Nat) (moduli : List Nat)
    (cells : List (List Nat)) : Bool :=
  cells.all fun cell => PeriodicCoverCellBool period target moduli cell

def EnumeratesReducedCells (k period : Nat) (cells : List (List Nat)) : Prop :=
  forall as : List Nat,
    as.length <= k ->
      Exists fun cell : List Nat =>
        cell ∈ cells /\ cell = ReduceExponents period as

theorem powerPeriod_of_bool {q period : Nat}
    (h : PowerPeriodBool q period = true) :
    PowerPeriod q period := by
  unfold PowerPeriodBool at h
  rw [Bool.and_eq_true] at h
  rcases h with ⟨hleft, hpow⟩
  rw [Bool.and_eq_true] at hleft
  rcases hleft with ⟨hperiod, hq⟩
  rw [decide_eq_true_eq] at hperiod
  rw [decide_eq_true_eq] at hq
  rw [beq_iff_eq] at hpow
  exact ⟨hperiod, hq, hpow⟩

theorem periodicCoverCell_of_bool {period target : Nat} {moduli cell : List Nat}
    (h : PeriodicCoverCellBool period target moduli cell = true) :
    Exists fun q : Nat =>
      q ∈ moduli /\
        PowerPeriod q period /\
          target % q = powTwoSum cell % q := by
  unfold PeriodicCoverCellBool at h
  rw [List.any_eq_true] at h
  rcases h with ⟨q, hqmem, hq⟩
  rw [Bool.and_eq_true] at hq
  rcases hq with ⟨hperiod, htarget⟩
  rw [beq_iff_eq] at htarget
  exact ⟨q, hqmem, powerPeriod_of_bool hperiod, htarget⟩

theorem periodicCover_of_cellsBool {k period target : Nat}
    {moduli : List Nat} {cells : List (List Nat)}
    (henum : EnumeratesReducedCells k period cells)
    (hcheck : PeriodicCoverCellsListBool period target moduli cells = true) :
    PeriodicCover k period target moduli := by
  intro as hlen
  rcases henum as hlen with ⟨cell, hcellmem, hcell⟩
  unfold PeriodicCoverCellsListBool at hcheck
  rw [List.all_eq_true] at hcheck
  have hcellCover := hcheck cell hcellmem
  rcases periodicCoverCell_of_bool hcellCover with
    ⟨q, hqmem, hp, htarget⟩
  refine ⟨q, hqmem, hp, ?_⟩
  simpa [hcell] using htarget

end StandaloneErdos10
