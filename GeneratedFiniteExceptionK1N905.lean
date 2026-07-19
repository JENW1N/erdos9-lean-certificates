import StandaloneFiniteExceptionChecker

namespace GeneratedFiniteException

open StandaloneErdos10

def k : Nat := 1
def period : Nat := 280
def target : Nat := 905
def N : Nat := 905
def moduli : List Nat := [3, 5, 11, 17, 29, 113, 127]

theorem finiteException_check :
    FiniteExceptionBool k period target N moduli = true := by
  native_decide

theorem exceptional : Exceptional k N :=
  exceptional_of_finiteExceptionBool finiteException_check

end GeneratedFiniteException
