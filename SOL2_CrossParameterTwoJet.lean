import Mathlib.Tactic

/-!
# The full cross-parameter two-jet system

This file certifies the two simultaneous rational congruence numerators for

`m(a,d) = d / (a * (a+s*d))`

and its normalized base derivative

`q(a,d) = (1/2) * partial_a m(a,d)`.

It also certifies the exact unfolding of the two-coordinate secant relation
into the usual eight-endpoint, two-equation `k = 4` system.
-/

namespace SOL2CrossParameterTwoJet

/-- The odd endpoint denominator. -/
def endpointA (a d s : ℚ) : ℚ :=
  a * (a + s * d)

/-- The odd midpoint factor when `s` is divisible by `2`. -/
def endpointH (a d s : ℚ) : ℚ :=
  a + s * d / 2

/-- The scalar endpoint phase. -/
def endpointM (a d s : ℚ) : ℚ :=
  d / endpointA a d s

/-- Half of the formal derivative of `endpointM` in the base variable. -/
def endpointQ (a d s : ℚ) : ℚ :=
  -d * endpointH a d s / endpointA a d s ^ 2

/-- The normalized derivative formula equals half the displayed formal
derivative of the scalar endpoint phase. -/
theorem normalizedDerivativeFormula
    (a d s : ℚ) (ha : a ≠ 0) (hB : a + s * d ≠ 0) :
    endpointQ a d s =
      (-d * (2 * a + s * d) /
        (a ^ 2 * (a + s * d) ^ 2)) / 2 := by
  simp only [endpointQ, endpointH, endpointA]
  field_simp
  ring

/-- Clearing the four odd denominators in the scalar `k = 4` equation. -/
theorem fourValueJetClearDenominators
    (a1 a2 a3 a4 d1 d2 d3 d4 s : ℚ)
    (h1 : endpointA a1 d1 s ≠ 0)
    (h2 : endpointA a2 d2 s ≠ 0)
    (h3 : endpointA a3 d3 s ≠ 0)
    (h4 : endpointA a4 d4 s ≠ 0) :
    endpointM a1 d1 s - endpointM a2 d2 s -
        endpointM a3 d3 s + endpointM a4 d4 s =
      (d1 * endpointA a2 d2 s * endpointA a3 d3 s *
          endpointA a4 d4 s -
        d2 * endpointA a1 d1 s * endpointA a3 d3 s *
          endpointA a4 d4 s -
        d3 * endpointA a1 d1 s * endpointA a2 d2 s *
          endpointA a4 d4 s +
        d4 * endpointA a1 d1 s * endpointA a2 d2 s *
          endpointA a3 d3 s) /
        (endpointA a1 d1 s * endpointA a2 d2 s *
          endpointA a3 d3 s * endpointA a4 d4 s) := by
  simp only [endpointM]
  field_simp
  ring

/-- Clearing the squared odd denominators in the normalized-slope equation.
The overall minus sign comes from `q = -d*H/A^2`. -/
theorem fourSlopeJetClearDenominators
    (a1 a2 a3 a4 d1 d2 d3 d4 s : ℚ)
    (h1 : endpointA a1 d1 s ≠ 0)
    (h2 : endpointA a2 d2 s ≠ 0)
    (h3 : endpointA a3 d3 s ≠ 0)
    (h4 : endpointA a4 d4 s ≠ 0) :
    endpointQ a1 d1 s - endpointQ a2 d2 s -
        endpointQ a3 d3 s + endpointQ a4 d4 s =
      -(d1 * endpointH a1 d1 s * endpointA a2 d2 s ^ 2 *
          endpointA a3 d3 s ^ 2 * endpointA a4 d4 s ^ 2 -
        d2 * endpointH a2 d2 s * endpointA a1 d1 s ^ 2 *
          endpointA a3 d3 s ^ 2 * endpointA a4 d4 s ^ 2 -
        d3 * endpointH a3 d3 s * endpointA a1 d1 s ^ 2 *
          endpointA a2 d2 s ^ 2 * endpointA a4 d4 s ^ 2 +
        d4 * endpointH a4 d4 s * endpointA a1 d1 s ^ 2 *
          endpointA a2 d2 s ^ 2 * endpointA a3 d3 s ^ 2) /
        (endpointA a1 d1 s ^ 2 * endpointA a2 d2 s ^ 2 *
          endpointA a3 d3 s ^ 2 * endpointA a4 d4 s ^ 2) := by
  simp only [endpointQ]
  field_simp
  ring

/-- The first normalized secant-coordinate equation unfolds into the linear
eight-endpoint equation. -/
theorem secantFirstCoordinateUnfolding
    (i1 j1 i2 j2 i3 j3 i4 j4 h : ℚ) (hh : h ≠ 0) :
    (j1 - i1) / h - (j2 - i2) / h -
        (j3 - i3) / h + (j4 - i4) / h =
      -((i1 + j2 + j3 + i4) - (j1 + i2 + i3 + j4)) / h := by
  field_simp
  ring

/-- The second normalized secant-coordinate equation unfolds into the curved
eight-endpoint equation.  The variables `gi*`, `gj*` denote the corresponding
values of the reciprocal Postnikov curve `g`. -/
theorem secantSecondCoordinateUnfolding
    (gi1 gj1 gi2 gj2 gi3 gj3 gi4 gj4 h : ℚ) (hh : h ≠ 0) :
    (gi1 - gj1) / h - (gi2 - gj2) / h -
        (gi3 - gj3) / h + (gi4 - gj4) / h =
      ((gi1 + gj2 + gj3 + gi4) -
        (gj1 + gi2 + gi3 + gj4)) / h := by
  field_simp
  ring

#print axioms normalizedDerivativeFormula
#print axioms fourValueJetClearDenominators
#print axioms fourSlopeJetClearDenominators
#print axioms secantFirstCoordinateUnfolding
#print axioms secantSecondCoordinateUnfolding

end SOL2CrossParameterTwoJet
