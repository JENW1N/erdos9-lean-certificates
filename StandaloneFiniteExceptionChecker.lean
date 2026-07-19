import StandaloneReducedCells

/-!
Finite checker for one exceptional integer.

For fixed `k` and `N`, any exponent occurring in a representation of `N` is
less than `N`.  This file checks all exponent lists over `0, ..., N - 1` of
length at most `k`, and proves that a successful Boolean check implies
`Exceptional k N`.
-/

namespace StandaloneErdos10

def ActualCells (k N : Nat) : List (List Nat) :=
  (CellsUpTo (List.range N) k).filter fun as => powTwoSum as < N

def FiniteExceptionCellBool (period target N : Nat) (moduli : List Nat)
    (as : List Nat) : Bool :=
  moduli.any fun q =>
    PowerPeriodBool q period &&
      ((N % q) == (target % q)) &&
        ((target % q) == (powTwoSum (ReduceExponents period as) % q)) &&
          decide (q < N - powTwoSum as)

def FiniteExceptionBool (k period target N : Nat) (moduli : List Nat) : Bool :=
  (ActualCells k N).all fun as =>
    FiniteExceptionCellBool period target N moduli as

def DirectFiniteExceptionCellBool (target N : Nat) (moduli : List Nat)
    (as : List Nat) : Bool :=
  moduli.any fun q =>
    decide (1 < q) &&
      ((N % q) == (target % q)) &&
        ((target % q) == (powTwoSum as % q)) &&
          decide (q < N - powTwoSum as)

def DirectFiniteExceptionBool (k target N : Nat) (moduli : List Nat) : Bool :=
  (ActualCells k N).all fun as =>
    DirectFiniteExceptionCellBool target N moduli as

theorem powTwoSum_le_of_mem {a : Nat} {as : List Nat}
    (ha : a ∈ as) : 2 ^ a <= powTwoSum as := by
  induction as with
  | nil =>
      simp at ha
  | cons b bs ih =>
      simp [powTwoSum] at ha ⊢
      rcases ha with hEq | hmem
      · subst b
        omega
      · have htail := ih hmem
        exact Nat.le_trans htail (Nat.le_add_left _ _)

theorem exponent_lt_of_mem_sum_lt {a N : Nat} {as : List Nat}
    (ha : a ∈ as) (hsum : powTwoSum as < N) : a < N := by
  have hpow : 2 ^ a <= powTwoSum as := powTwoSum_le_of_mem ha
  have ha_lt_pow : a < 2 ^ a := Nat.lt_two_pow_self
  omega

theorem actualCells_complete {k N : Nat} {as : List Nat}
    (hlen : as.length <= k) (hsum : powTwoSum as < N) :
    as ∈ ActualCells k N := by
  unfold ActualCells
  rw [List.mem_filter]
  constructor
  · apply cellsUpTo_complete hlen
    intro a ha
    exact List.mem_range.mpr (exponent_lt_of_mem_sum_lt ha hsum)
  · exact decide_eq_true hsum

theorem finiteExceptionCell_of_bool {period target N : Nat}
    {moduli as : List Nat}
    (h : FiniteExceptionCellBool period target N moduli as = true) :
    Exists fun q : Nat =>
      q ∈ moduli /\
        PowerPeriod q period /\
          N % q = target % q /\
            target % q = powTwoSum (ReduceExponents period as) % q /\
              q < N - powTwoSum as := by
  unfold FiniteExceptionCellBool at h
  rw [List.any_eq_true] at h
  rcases h with ⟨q, hqmem, hq⟩
  repeat rw [Bool.and_eq_true] at hq
  rcases hq with ⟨⟨⟨hperiod, hres⟩, htarget⟩, hsmall⟩
  rw [beq_iff_eq] at hres
  rw [beq_iff_eq] at htarget
  rw [decide_eq_true_eq] at hsmall
  exact ⟨q, hqmem, powerPeriod_of_bool hperiod, hres, htarget, hsmall⟩

theorem directFiniteExceptionCell_of_bool {target N : Nat}
    {moduli as : List Nat}
    (h : DirectFiniteExceptionCellBool target N moduli as = true) :
    Exists fun q : Nat =>
      q ∈ moduli /\
        1 < q /\
          N % q = target % q /\
            target % q = powTwoSum as % q /\
              q < N - powTwoSum as := by
  unfold DirectFiniteExceptionCellBool at h
  rw [List.any_eq_true] at h
  rcases h with ⟨q, hqmem, hq⟩
  repeat rw [Bool.and_eq_true] at hq
  rcases hq with ⟨⟨⟨hqgt, hres⟩, htarget⟩, hsmall⟩
  rw [decide_eq_true_eq] at hqgt
  rw [beq_iff_eq] at hres
  rw [beq_iff_eq] at htarget
  rw [decide_eq_true_eq] at hsmall
  exact ⟨q, hqmem, hqgt, hres, htarget, hsmall⟩

theorem exceptional_of_finiteExceptionBool {k period target N : Nat}
    {moduli : List Nat}
    (hcheck : FiniteExceptionBool k period target N moduli = true) :
    Exceptional k N := by
  intro hrep
  rcases hrep with ⟨p, as, hp, hlen, hEq⟩
  have hp2 : 2 <= p := hp.1
  have hsum : powTwoSum as < N := by omega
  have hasMem : as ∈ ActualCells k N := actualCells_complete hlen hsum
  unfold FiniteExceptionBool at hcheck
  rw [List.all_eq_true] at hcheck
  have hcell := hcheck as hasMem
  rcases finiteExceptionCell_of_bool hcell with
    ⟨q, _hqmem, hpperiod, hres, htarget, hsmall⟩
  have hmod : N % q = powTwoSum as % q := by
    calc
      N % q = target % q := hres
      _ = powTwoSum (ReduceExponents period as) % q := htarget
      _ = powTwoSum as % q := (powTwoSum_mod_periodic hpperiod as).symm
  have hdiv := dvd_sub_of_mod_eq hmod
  have hpEq : p = N - powTwoSum as := by omega
  exact not_prime_of_proper_divisor
    (by
      refine ⟨hpperiod.2.1, ?_, ?_⟩
      · simpa [hpEq] using hsmall
      · simpa [hpEq] using hdiv)
    hp

theorem exceptional_of_directFiniteExceptionBool {k target N : Nat}
    {moduli : List Nat}
    (hcheck : DirectFiniteExceptionBool k target N moduli = true) :
    Exceptional k N := by
  intro hrep
  rcases hrep with ⟨p, as, hp, hlen, hEq⟩
  have hp2 : 2 <= p := hp.1
  have hsum : powTwoSum as < N := by omega
  have hasMem : as ∈ ActualCells k N := actualCells_complete hlen hsum
  unfold DirectFiniteExceptionBool at hcheck
  rw [List.all_eq_true] at hcheck
  have hcell := hcheck as hasMem
  rcases directFiniteExceptionCell_of_bool hcell with
    ⟨q, _hqmem, hqgt, hres, htarget, hsmall⟩
  have hmod : N % q = powTwoSum as % q := by
    calc
      N % q = target % q := hres
      _ = powTwoSum as % q := htarget
  have hdiv := dvd_sub_of_mod_eq hmod
  have hpEq : p = N - powTwoSum as := by omega
  exact not_prime_of_proper_divisor
    (by
      refine ⟨hqgt, ?_, ?_⟩
      · simpa [hpEq] using hsmall
      · simpa [hpEq] using hdiv)
    hp

theorem unbounded_exceptions_of_unbounded_directFiniteExceptionBool {k : Nat}
    (h :
      forall N0 : Nat,
        Exists fun N : Nat =>
          N0 <= N /\
            Exists fun target : Nat =>
              Exists fun moduli : List Nat =>
                DirectFiniteExceptionBool k target N moduli = true) :
    UnboundedExceptions k := by
  intro N0
  rcases h N0 with ⟨N, hN0, target, moduli, hcheck⟩
  exact ⟨N, hN0, exceptional_of_directFiniteExceptionBool hcheck⟩

theorem not_erdosProblem10_of_unbounded_directFiniteExceptionBool
    (h :
      forall k N0 : Nat,
        Exists fun N : Nat =>
          N0 <= N /\
            Exists fun target : Nat =>
              Exists fun moduli : List Nat =>
                DirectFiniteExceptionBool k target N moduli = true) :
    Not ErdosProblem10 := by
  apply not_erdosProblem10_of_unbounded_exceptions
  intro k
  exact unbounded_exceptions_of_unbounded_directFiniteExceptionBool (h k)

end StandaloneErdos10
