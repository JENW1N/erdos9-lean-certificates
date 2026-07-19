import Mathlib

/-!
# Algebra for the scalar sibling saving

This file checks the rational sibling identities and every rational exponent
used in `SOL2_SCALAR_SIBLING_SAVING.md`.  The cited p-adic exponent-pair
estimate is an external analytic theorem and is not reimplemented here.
-/

namespace SOL2ScalarSiblingSaving

/-- The normalized reciprocal coordinate on one sibling. -/
def siblingU (alpha s x : ℚ) : ℚ :=
  -x / (alpha * (alpha + 2 * s * x))

/-- The scalar endpoint on an edge of signed odd gap d. -/
def edgeM (a s d : ℚ) : ℚ :=
  d / (a * (a + s * d))

/-- Exact subtraction formula for the normalized reciprocal coordinate. -/
theorem siblingDifference
    (alpha s x y : ℚ)
    (ha : alpha ≠ 0)
    (hx : alpha + 2 * s * x ≠ 0)
    (hy : alpha + 2 * s * y ≠ 0) :
    siblingU alpha s x - siblingU alpha s y =
      (y - x) / ((alpha + 2 * s * x) * (alpha + 2 * s * y)) := by
  simp only [siblingU]
  field_simp
  ring

/-- The formal derivative numerator collapses to a constant square. -/
theorem siblingDerivativeNumerator (alpha s x : ℚ) :
    -(alpha * (alpha + 2 * s * x)) + 2 * s * alpha * x =
      -alpha ^ 2 := by
  ring

/-- Exact same-gap subtraction before taking the 2-adic valuation. -/
theorem sameGapDifference
    (ai aj s d : ℚ)
    (hai : ai ≠ 0) (hai' : ai + s * d ≠ 0)
    (haj : aj ≠ 0) (haj' : aj + s * d ≠ 0) :
    edgeM ai s d - edgeM aj s d =
      d * (aj - ai) * (ai + aj + s * d) /
        (ai * (ai + s * d) * aj * (aj + s * d)) := by
  simp only [edgeM]
  field_simp
  ring

/-- Polynomial witness for the endpoint denominator congruence modulo 2K. -/
theorem endpointDenominatorCongruenceWitness
    (A H i q d : ℤ) :
    let K := 2 * H
    (A + K * i) * (A + K * i + K * q * d) - A * (A + K * q * d) =
      2 * K * (A * i + H * i * (i + q * d)) := by
  dsimp
  ring

/-- The exceptional-prime split depth is at most one and reaches κ_F ≥ 3. -/
theorem splitDepthAudit (w : ℕ) (hw : 1 ≤ w) :
    let h := 2 - w
    h ≤ 1 ∧ 3 ≤ w + 1 + h := by
  omega

/-- The B process changes the initial (κ₀, λ₀)=(2,1) to (3,1). -/
theorem firstBThreshold :
    max (1 + 2) (max 2 (1 + 1)) = 3 := by
  norm_num

/-- Every later A or B threshold maximum stays equal to three. -/
theorem laterABThreshold :
    max 3 (max 3 (max (1 + 2) (1 + 2))) = 3 := by
  norm_num

/-- The maximum conductor capacity is 2^(u-1-2h) L^2. -/
theorem conductorCapacityExponent
    (kappa f ell u h : ℤ) :
    (kappa + 2 * f - ell + u - 1) - (kappa + ell) - 2 * h - 2 =
      2 * (f - ell - 1) + u - 1 - 2 * h := by
  ring

/-- The block regime has exponent 57/82. -/
theorem blockRegimeExponent :
    (1 : ℚ) + ((57 : ℚ) / 82 - 1) = 57 / 82 := by
  norm_num

/-- The p-adic exponent pair used in the proof has sum `34/41`. -/
theorem padicPairSum :
    (11 : ℚ) / 82 + 57 / 82 = 34 / 41 := by
  norm_num

/-- Sibling Parseval plus the pointwise estimate gives exponent `109/41`. -/
theorem endpointSecondMomentExponent :
    2 * ((34 : ℚ) / 41) + 1 = 109 / 41 := by
  norm_num

/-- The centered variance has exponent `245/41` in the half-length `L`. -/
theorem centeredVarianceLExponent :
    6 * ((34 : ℚ) / 41) + 1 = 245 / 41 := by
  norm_num

/-- Since `N₂` has `L`-exponent four, its variance exponent is `245/164`. -/
theorem centeredVarianceN2Exponent :
    ((245 : ℚ) / 41) / 4 = 245 / 164 := by
  norm_num

/-- The strict saving against the exponent `3/2` is exactly `1/164`. -/
theorem strictSaving :
    (3 : ℚ) / 2 - 245 / 164 = 1 / 164 := by
  norm_num

/-- In particular, the new exponent is strictly below `3/2`. -/
theorem exponentStrictlyBelow :
    (245 : ℚ) / 164 < 3 / 2 := by
  norm_num

/-- The level-three norm obtained without cross-sibling energy is 517/41. -/
theorem levelThreeRawExponent :
    6 * ((68 : ℚ) / 41) + 109 / 41 = 517 / 41 := by
  norm_num

/-- This raw level-three exponent exceeds the critical L-exponent 12 by 25/41. -/
theorem levelThreeRawDeficit :
    (517 : ℚ) / 41 - 12 = 25 / 41 := by
  norm_num

/-- Replacing the sibling second moment by CE4 gives 490/41. -/
theorem levelThreeWithCE4 :
    6 * ((68 : ℚ) / 41) + 2 = 490 / 41 := by
  norm_num

/-- The level-three CE4 exponent converts to the same 245/164 saving. -/
theorem levelThreeCE4Conversion :
    ((490 : ℚ) / 41) / 8 = 245 / 164 := by
  norm_num

/-- The balanced edge and exact-shell masses in terms of `q`, `L`, `kappa`. -/
theorem balancedMassIdentity
    (q L twoKappa : ℤ) (hK : twoKappa ≠ 0) :
    ((2 * q * L ^ 2) ^ 2) / twoKappa =
      4 * q ^ 2 * L ^ 4 / twoKappa := by
  ring

#print axioms siblingDifference
#print axioms siblingDerivativeNumerator
#print axioms sameGapDifference
#print axioms endpointDenominatorCongruenceWitness
#print axioms splitDepthAudit
#print axioms firstBThreshold
#print axioms laterABThreshold
#print axioms conductorCapacityExponent
#print axioms blockRegimeExponent
#print axioms padicPairSum
#print axioms endpointSecondMomentExponent
#print axioms centeredVarianceLExponent
#print axioms centeredVarianceN2Exponent
#print axioms strictSaving
#print axioms exponentStrictlyBelow
#print axioms levelThreeRawExponent
#print axioms levelThreeRawDeficit
#print axioms levelThreeWithCE4
#print axioms levelThreeCE4Conversion
#print axioms balancedMassIdentity

end SOL2ScalarSiblingSaving
