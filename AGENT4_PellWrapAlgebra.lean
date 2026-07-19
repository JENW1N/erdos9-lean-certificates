import Mathlib.Tactic

/-!
# Agent 4: algebraic certificates for the fixed-edge Pell--wrap reduction

These identities certify the exact centered conic, its quadratic norm form,
the square-ratio zero fiber, and the terminal wrap substitution used in
`AGENT4_PELL_WRAP.md`.
-/

namespace Agent4PellWrapAlgebra

/-- Centering both endpoint denominators turns the collision numerator into
one diagonal binary quadratic plus its constant correction. -/
theorem fixedEdgeCenteredIdentity (a c d e s : ℚ) :
    let x := a + s * d / 2
    let y := c + s * e / 2
    d * y ^ 2 - e * x ^ 2 =
      d * c * (c + s * e) - e * a * (a + s * d) +
        s ^ 2 * d * e * (e - d) / 4 := by
  dsimp
  ring

/-- Multiplying the centered conic by `-e` gives the norm form with
discriminant `d*e`. -/
theorem fixedEdgeNormIdentity
    (x y d e R : ℚ) (hR : d * y ^ 2 - e * x ^ 2 = R) :
    (e * x) ^ 2 - (d * e) * y ^ 2 = -e * R := by
  linear_combination -e * hR

/-- On the zero-norm square-ratio fiber, the binary quadratic splits into
the two rational lines used in the exceptional-fiber count. -/
theorem squareRatioLineFactorization
    (sigma g r t x y : ℚ) :
    (sigma * g * r ^ 2) * y ^ 2 -
        (sigma * g * t ^ 2) * x ^ 2 =
      sigma * g * (r * y - t * x) * (r * y + t * x) := by
  ring

/-- Exact numerator after writing compatible differences as
`c=a-K*h` and `e=d+2*K*q`. -/
theorem compatibleDifferenceNumerator
    (a d K s h q : ℚ) :
    d * (a - K * h) * (a - K * h + s * (d + 2 * K * q)) -
        (d + 2 * K * q) * a * (a + s * d) =
      -2 * K *
        (q * (a ^ 2 + K * s * d * h) +
          d * h * (a + (s * d - K * h) / 2)) := by
  ring

/-- Terminal substitution for the strengthened fixed-edge wrap ratio. -/
theorem terminalFixedEdgeWrapIdentity
    (H Q V s : ℚ) (hQ : Q ≠ 0) (hs : s ≠ 0) :
    (16 * H ^ 3 / (s * (Q / (16 * V * s)))) / s =
      256 * V * H ^ 3 / (s * Q) := by
  field_simp
  ring

/-- Algebraic lift of the mixed-period Möbius graph to an ordinary
Kloosterman phase: after `x=d+K*z`, multiplying the graph value by `K`
produces a constant plus the reciprocal term `(K*c+a*d)/x`. -/
theorem mixedMobiusKloostermanLift
    (K a c d z : ℚ) (hden : d + K * z ≠ 0) :
    K * ((c - a * z) / (d + K * z)) =
      -a + (K * c + a * d) / (d + K * z) := by
  field_simp
  ring

/-- The upper-endpoint trace graph becomes an exact divisor equation on each
integer wrap.  Here `x = C-A*h` and `L = A*B-k*C`; the polynomial on the
left before factorization is `q*(C-A*h) + d*h*(B-k*h)`. -/
theorem upperTraceHyperbolaFactorization
    (A B C d h k q m X : ℚ)
    (hwrap : q * (C - A * h) + d * h * (B - k * h) = m * X) :
    let x := C - A * h
    let L := A * B - k * C
    x * (A ^ 2 * q - d * k * x + d * (C * k - L)) =
      m * A ^ 2 * X - d * C * L := by
  dsimp
  linear_combination A ^ 2 * hwrap

/-- Once the product graph forces `Z = z₀ + K*z`, subtracting its
mod-`K` value and dividing by `K` produces the reduced bilinear graph. -/
theorem forcedResidueGraphDescent
    (u₀ z₀ K W z L : ℚ) :
    (u₀ + K * W) * (z₀ + K * z) - (u₀ * z₀ + K * L) =
      K * (u₀ * z + z₀ * W + K * W * z - L) := by
  ring

/-- The numerator/denominator matrix of
`W = (L-u₀*z)/(z₀+K*z)` has determinant equal to the negative of
the original odd product value. -/
theorem forcedResidueMobiusDeterminant
    (u₀ z₀ K L lambda : ℚ)
    (hlambda : lambda = u₀ * z₀ + K * L) :
    (-u₀) * z₀ - L * K = -lambda := by
  rw [hlambda]
  ring

/-- The determinant upgrade `J=K*Y` and the reduced conductor
`q=R/K` preserve the identity `J*q=X` when `R*Y=X`. -/
theorem reducedConductorProduct
    (K Y R X : ℚ) (hK : K ≠ 0) (hRY : R * Y = X) :
    (K * Y) * (R / K) = X := by
  calc
    (K * Y) * (R / K) = R * Y := by
      field_simp
      ring
    _ = X := hRY

#print axioms fixedEdgeCenteredIdentity
#print axioms fixedEdgeNormIdentity
#print axioms squareRatioLineFactorization
#print axioms compatibleDifferenceNumerator
#print axioms terminalFixedEdgeWrapIdentity
#print axioms mixedMobiusKloostermanLift
#print axioms upperTraceHyperbolaFactorization
#print axioms forcedResidueGraphDescent
#print axioms forcedResidueMobiusDeterminant
#print axioms reducedConductorProduct

end Agent4PellWrapAlgebra
