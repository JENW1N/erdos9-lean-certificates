import StandaloneFiniteExceptionChecker

namespace GeneratedFiniteException

open StandaloneErdos10

def k : Nat := 0
def period : Nat := 2
def target : Nat := 0
def N : Nat := 9
def moduli : List Nat := [3]

theorem finiteException_check :
    FiniteExceptionBool k period target N moduli = true := by
  native_decide

theorem exceptional : Exceptional k N :=
  exceptional_of_finiteExceptionBool finiteException_check

end GeneratedFiniteException
