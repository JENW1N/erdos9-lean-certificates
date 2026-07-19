import Std

/-!
# Exact finite target-type obstruction for four powers

The seven rows correspond, in order, to q = 3, 5, 7, 11, 13, 17, 19.
`diag` is `360 / ord_q(2)`.  `inside` and `outside` are the exact maximal
ordered-quadruple fiber masses scaled by the common denominator 16796160000.
-/

namespace StandaloneK4MixedOrderObstruction

structure Row where
  diag : Nat
  inside : Nat
  outside : Nat
  deriving DecidableEq, Repr, Inhabited

def rows : Array Row := #[
  ⟨180, 5248800000, 6298560000⟩,
  ⟨90, 3346110000, 3411720000⟩,
  ⟨120, 2695680000, 2488320000⟩,
  ⟨36, 1526770944, 1528450560⟩,
  ⟨30, 1291950000, 1292760000⟩,
  ⟨45, 963646875, 1082565000⟩,
  ⟨20, 884000000, 884160000⟩
]

def diagonalCapacity (mask : Nat) : Nat :=
  (List.range rows.size).foldl
    (fun total i =>
      total + if mask.testBit i then (rows[i]!).diag else 0) 0

def quadrupleCapacity (mask : Nat) : Nat :=
  (List.range rows.size).foldl
    (fun total i =>
      total + if mask.testBit i then (rows[i]!).inside
              else (rows[i]!).outside) 0

def commonDenominator : Nat := 16796160000
def exactMaximum : Nat := 16141645944

/-- Exhaustion of all `2^7` choices of which targets lie in `<2>`. -/
theorem finite_target_type_bound :
    ∀ mask : Fin 128,
      360 ≤ diagonalCapacity mask.val →
        quadrupleCapacity mask.val ≤ exactMaximum := by
  decide

/-- The mask selecting q = 3, 7, 11, 13 attains the stored maximum. -/
theorem finite_target_type_bound_is_exact :
    360 ≤ diagonalCapacity 29 ∧
      quadrupleCapacity 29 = exactMaximum := by
  decide

theorem exactMaximum_lt_total : exactMaximum < commonDenominator := by
  decide

/-- The two union-bound consequences of a putative cover are contradictory. -/
theorem no_cover_of_diagonal_and_quadruple_bounds
    (mask : Fin 128)
    (hdiag : 360 ≤ diagonalCapacity mask.val)
    (hquad : commonDenominator ≤ quadrupleCapacity mask.val) : False := by
  have hcap := finite_target_type_bound mask hdiag
  have hle : commonDenominator ≤ exactMaximum := Nat.le_trans hquad hcap
  exact (Nat.not_lt_of_ge hle) exactMaximum_lt_total

#print axioms finite_target_type_bound
#print axioms no_cover_of_diagonal_and_quadruple_bounds

end StandaloneK4MixedOrderObstruction
