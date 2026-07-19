import ObstructionCertificate

namespace Erdos10.Obstruction.GeneratedMixedRowSelfTest

/-- Mechanical mixed-row fixture; this is not level-three certificate data. -/
def coverage : Certificate where
  period := 12
  target := 0
  progression := 630
  moduli := [9, 5]

def equalityKiller : EqualityKiller where
  modulus := 7
  period := 3

theorem mixed_rows_verified : coverage.PairwiseCoprimeOddModuli := by
  native_decide

theorem composite_row_good : coverage.GoodModulus 9 := by
  native_decide

theorem composite_proper_divisor_verified : ¬ PrimeLike 45 :=
  not_primeLike_of_proper_divisor_ne
    (m := 9) (D := 45) (by decide) (by decide) (by decide) (by decide)

/-- Typecheck the generated mixed-row entry point under its two finite
certificate assumptions; no coverage assumption is fabricated here. -/
theorem generalized_api_typechecks
    (hc : coverage.ReducedFullValid)
    (hk : equalityKiller.ReducedValidFor coverage) (t : Nat) :
    (coverage.target + coverage.progression * t) % 2 = 1 ∧
      ¬ PrimePlusAtMostThree
        (coverage.target + coverage.progression * t) :=
  reduced_certified_mixed_odd_progression coverage equalityKiller
    hc mixed_rows_verified hk t

#print axioms mixed_rows_verified
#print axioms composite_proper_divisor_verified
#print axioms generalized_api_typechecks

end Erdos10.Obstruction.GeneratedMixedRowSelfTest
