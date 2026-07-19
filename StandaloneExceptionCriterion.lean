import StandaloneErdos10Core

/-!
Standalone logical criterion for resolving Erdős Problem 10 negatively.

This file checks directly with:

  lean StandaloneExceptionCriterion.lean
-/

namespace StandaloneErdos10

def Exceptional (k n : Nat) : Prop :=
  Not (Representable k n)

def UnboundedExceptions (k : Nat) : Prop :=
  forall N : Nat, Exists fun n : Nat => N <= n /\ Exceptional k n

theorem not_erdosProblem10_of_unbounded_exceptions
    (h : forall k : Nat, UnboundedExceptions k) :
    Not ErdosProblem10 := by
  intro hE
  rcases hE with ⟨k, N, hrep⟩
  rcases h k N with ⟨n, hnN, hnEx⟩
  exact hnEx (hrep n hnN)

theorem unbounded_exceptions_of_not_erdosProblem10
    (h : Not ErdosProblem10) :
    forall k : Nat, UnboundedExceptions k := by
  classical
  intro k N
  exact Classical.byContradiction fun hNo =>
    h ⟨k, N, fun n hnN =>
      Classical.byContradiction fun hnRep =>
        hNo ⟨n, hnN, hnRep⟩⟩

theorem not_erdosProblem10_iff_unbounded_exceptions :
    Not ErdosProblem10 <->
      forall k : Nat, UnboundedExceptions k := by
  constructor
  · exact unbounded_exceptions_of_not_erdosProblem10
  · exact not_erdosProblem10_of_unbounded_exceptions

end StandaloneErdos10
