import StandaloneFiniteExceptionChecker

/-!
Finite checker for positive representation on an interval.

This is a standalone, proof-producing endpoint for computations of the form:
for every `n` in a finite interval, find a prime `p` and at most `k` powers of
two whose sum is `n - p`.
-/

namespace StandaloneErdos10

def PrimeBool (p : Nat) : Bool :=
  decide (2 <= p) &&
    (List.range (p + 1)).all fun d =>
      decide (d < 2 \/ p < d * d \/ p % d ≠ 0)

def RepresentationWitnessBool (k n p : Nat) (as : List Nat) : Bool :=
  PrimeBool p &&
    decide (as.length <= k) &&
      ((p + powTwoSum as) == n)

def RepresentationSearchBool (k n : Nat) : Bool :=
  (List.range (n + 1)).any fun p =>
    (CellsUpTo (List.range (n + 1)) k).any fun as =>
      RepresentationWitnessBool k n p as

def RepresentableIntervalBool (k start count : Nat) : Bool :=
  (List.range count).all fun i => RepresentationSearchBool k (start + i)

def WitnessesIntervalBool (k start : Nat) (witnesses : List (Nat × List Nat)) :
    Bool :=
  (List.range witnesses.length).all fun i =>
    match witnesses[i]? with
    | none => false
    | some witness =>
        RepresentationWitnessBool k (start + i) witness.1 witness.2

theorem le_self_mul_of_pos_right {a b : Nat} (hb : 0 < b) :
    a <= a * b := by
  cases b with
  | zero => omega
  | succ b =>
      simp only [Nat.mul_succ]
      rw [Nat.add_comm]
      exact Nat.le_add_right a (a * b)

theorem le_mul_self_of_pos_left {a b : Nat} (ha : 0 < a) :
    b <= a * b := by
  rw [Nat.mul_comm]
  exact le_self_mul_of_pos_right ha

theorem factors_le_of_eq_mul {p a b : Nat}
    (hp : 2 <= p) (h : p = a * b) : a <= p /\ b <= p := by
  have hp0 : 0 < p := by omega
  have ha0 : 0 < a := by
    cases a with
    | zero => omega
    | succ a => omega
  have hb0 : 0 < b := by
    cases b with
    | zero => omega
    | succ b => omega
  constructor
  · rw [h]
    exact le_self_mul_of_pos_right hb0
  · rw [h]
    exact le_mul_self_of_pos_left ha0

theorem prime_of_primeBool {p : Nat} (h : PrimeBool p = true) : Prime p := by
  unfold PrimeBool at h
  rw [Bool.and_eq_true] at h
  rcases h with ⟨hpBool, hall⟩
  rw [decide_eq_true_eq] at hpBool
  refine ⟨hpBool, ?_⟩
  intro a b hab
  by_cases ha1 : a = 1
  · exact Or.inl ha1
  by_cases hb1 : b = 1
  · exact Or.inr hb1
  have hle := factors_le_of_eq_mul hpBool hab
  have ha2 : 2 <= a := by
    cases a with
    | zero => omega
    | succ a =>
        cases a with
        | zero => omega
        | succ a => omega
  have hb2 : 2 <= b := by
    cases b with
    | zero => omega
    | succ b =>
        cases b with
        | zero => omega
        | succ b => omega
  rw [List.all_eq_true] at hall
  by_cases hab_le : a <= b
  · have haMem : a ∈ List.range (p + 1) := List.mem_range.mpr (by omega)
    have hasq : a * a <= p := by
      rw [hab]
      exact Nat.mul_le_mul_left a hab_le
    have hmod : p % a = 0 := by
      rw [hab]
      rw [Nat.mul_comm]
      exact Nat.mul_mod_left b a
    have haAll := hall a haMem
    rw [decide_eq_true_eq] at haAll
    rcases haAll with hdSmall | hsquare | hnotDiv
    · omega
    · omega
    · exact False.elim (hnotDiv hmod)
  · have hba : b <= a := by omega
    have hbMem : b ∈ List.range (p + 1) := List.mem_range.mpr (by omega)
    have hbsq : b * b <= p := by
      rw [hab]
      exact Nat.mul_le_mul_right b hba
    have hmod : p % b = 0 := by
      rw [hab]
      exact Nat.mul_mod_left a b
    have hbAll := hall b hbMem
    rw [decide_eq_true_eq] at hbAll
    rcases hbAll with hdSmall | hsquare | hnotDiv
    · omega
    · omega
    · exact False.elim (hnotDiv hmod)

theorem representationWitness_of_bool {k n p : Nat} {as : List Nat}
    (h : RepresentationWitnessBool k n p as = true) :
    Representable k n := by
  unfold RepresentationWitnessBool at h
  repeat rw [Bool.and_eq_true] at h
  rcases h with ⟨⟨hp, hlen⟩, hsum⟩
  rw [decide_eq_true_eq] at hlen
  rw [beq_iff_eq] at hsum
  exact ⟨p, as, prime_of_primeBool hp, hlen, hsum.symm⟩

theorem representable_of_searchBool {k n : Nat}
    (h : RepresentationSearchBool k n = true) :
    Representable k n := by
  unfold RepresentationSearchBool at h
  rw [List.any_eq_true] at h
  rcases h with ⟨p, _hpMem, hp⟩
  rw [List.any_eq_true] at hp
  rcases hp with ⟨as, _hasMem, has⟩
  exact representationWitness_of_bool has

theorem representable_of_intervalBool {k start count n : Nat}
    (h : RepresentableIntervalBool k start count = true)
    (hnLower : start <= n) (hnUpper : n < start + count) :
    Representable k n := by
  unfold RepresentableIntervalBool at h
  rw [List.all_eq_true] at h
  let i := n - start
  have hiMem : i ∈ List.range count := by
    apply List.mem_range.mpr
    simp only [i]
    omega
  have hnEq : start + i = n := by
    simp only [i]
    omega
  have hi := h i hiMem
  rw [hnEq] at hi
  exact representable_of_searchBool hi

theorem representable_of_witnessesIntervalBool {k start n : Nat}
    {witnesses : List (Nat × List Nat)}
    (h : WitnessesIntervalBool k start witnesses = true)
    (hnLower : start <= n) (hnUpper : n < start + witnesses.length) :
    Representable k n := by
  unfold WitnessesIntervalBool at h
  rw [List.all_eq_true] at h
  let i := n - start
  have hiMem : i ∈ List.range witnesses.length := by
    apply List.mem_range.mpr
    simp only [i]
    omega
  have hnEq : start + i = n := by
    simp only [i]
    omega
  have hi := h i hiMem
  have hiLt : i < witnesses.length := List.mem_range.mp hiMem
  have hwitness : witnesses[i]? = some witnesses[i] :=
    List.getElem?_eq_getElem hiLt
  rw [hwitness] at hi
  rw [hnEq] at hi
  exact representationWitness_of_bool hi

end StandaloneErdos10
