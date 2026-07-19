import StandaloneFiniteExceptionChecker

namespace GeneratedDirectFiniteException

open StandaloneErdos10

def k : Nat := 2
def target : Nat := 906
def N : Nat := 906
def moduli : List Nat := [3, 5, 7, 11, 17, 19, 29, 97, 109, 113, 181, 193, 197, 293, 317, 373, 389, 419, 421, 433, 443, 449]

theorem directFiniteException_check :
    DirectFiniteExceptionBool k target N moduli = true := by
  native_decide

theorem exceptional : Exceptional k N :=
  exceptional_of_directFiniteExceptionBool directFiniteException_check

end GeneratedDirectFiniteException
