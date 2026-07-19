import Mathlib

namespace Agent4CrossDPostnikov

/-- Clearing denominators in the cross-parameter square-root difference. -/
theorem crossRootDifference
    (u P d e gd ge : ℚ) (hu : u ≠ 0)
    (hgd : gd ^ 2 = 2 * P * d / u)
    (hge : ge ^ 2 = 2 * P * e / u) :
    u * (gd - ge) * (gd + ge) = 2 * P * (d - e) := by
  calc
    u * (gd - ge) * (gd + ge) = u * (gd ^ 2 - ge ^ 2) := by ring
    _ = 2 * P * (d - e) := by rw [hgd, hge]; field_simp; ring

/-- If `gd²` and `ge²` share the same base term, their difference is the
same identity after that base cancels. -/
theorem shiftedCrossRootDifference
    (u P d e Y gd ge : ℚ) (hu : u ≠ 0)
    (hgd : gd ^ 2 = Y + 2 * P * d / u)
    (hge : ge ^ 2 = Y + 2 * P * e / u) :
    u * (gd - ge) * (gd + ge) = 2 * P * (d - e) := by
  calc
    u * (gd - ge) * (gd + ge) = u * (gd ^ 2 - ge ^ 2) := by ring
    _ = 2 * P * (d - e) := by rw [hgd, hge]; field_simp; ring

/-- Rationalized difference of two aligned normalized Postnikov slopes. -/
theorem alignedSlopeDifference
    (u P d e f gd ge : ℚ)
    (hu : u ≠ 0) (hP : P ≠ 0) (hsum : gd + ge ≠ 0)
    (hgd : gd ^ 2 = f ^ 2 + 2 * P * d / u)
    (hge : ge ^ 2 = f ^ 2 + 2 * P * e / u) :
    (f - gd) / P - (f - ge) / P =
      -2 * (d - e) / (u * (gd + ge)) := by
  have h := shiftedCrossRootDifference u P d e (f ^ 2) gd ge hu hgd hge
  field_simp
  nlinarith

/-- The normalized root displacement has an exact quadratic inverse. -/
theorem rootDisplacementQuadraticInverse
    (u P d f gd x : ℚ)
    (hu : u ≠ 0) (hP : P ≠ 0)
    (hx : x = (gd - f) / P)
    (hgd : gd ^ 2 = f ^ 2 + 2 * P * d / u) :
    d = u * f * x + u * P * x ^ 2 / 2 := by
  have hlin : gd = f + P * x := by
    field_simp [hP] at hx
    linarith
  calc
    d = (u / (2 * P)) * (gd ^ 2 - f ^ 2) := by
      rw [hgd]
      field_simp
      ring
    _ = u * f * x + u * P * x ^ 2 / 2 := by
      rw [hlin]
      field_simp
      ring

/-- On the balanced additive face, the quadratic power sum is a product. -/
theorem balancedQuadraticFactor
    (x1 x2 x3 x4 : ℚ)
    (hbal : x1 - x2 + x3 - x4 = 0) :
    x1 ^ 2 - x2 ^ 2 + x3 ^ 2 - x4 ^ 2 =
      2 * (x1 - x2) * (x2 - x3) := by
  have hx4 : x4 = x1 - x2 + x3 := by linarith
  rw [hx4]
  ring

#print axioms crossRootDifference
#print axioms shiftedCrossRootDifference
#print axioms alignedSlopeDifference
#print axioms rootDisplacementQuadraticInverse
#print axioms balancedQuadraticFactor

end Agent4CrossDPostnikov
