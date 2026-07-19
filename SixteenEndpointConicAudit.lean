import Mathlib.Tactic

/-!
# Sixteen-endpoint reciprocal-conic arithmetic

The analytic input is the `(r,q) = (16,2)` reciprocal-conic estimate.
This file certifies its scalar constant comparisons and the complete
level-three normalization in denominator-free form.
-/

namespace SixteenEndpointConicAudit

def sibling0 (A s x : ℚ) : ℚ := -x / (A * (A + 2 * s * x))

def sibling1 (A s y : ℚ) : ℚ :=
  -y / ((A + s) * (A + s + 2 * s * y))

def compressedEndpoint (A s n : ℚ) : ℚ := -n / (A * (A + s * n))

/-- The even sibling is the even restriction of one reciprocal endpoint. -/
theorem compressedEven
    (A s x : ℚ) :
    compressedEndpoint A s (2 * x) = 2 * sibling0 A s x := by
  simp only [compressedEndpoint, sibling0]
  ring

/-- After subtracting its base value, the odd sibling is the odd restriction
of the same reciprocal endpoint. -/
theorem compressedOdd
    (A s y : ℚ)
    (hA : A ≠ 0) (hAs : A + s ≠ 0)
    (hAy : A + s * (2 * y + 1) ≠ 0) :
    compressedEndpoint A s (2 * y + 1) - compressedEndpoint A s 1 =
      2 * sibling1 A s y := by
  simp only [compressedEndpoint, sibling1]
  have hAy' : A + s + 2 * s * y ≠ 0 := by
    convert hAy using 1 <;> ring
  field_simp [hA, hAs, hAy, hAy']
  ring

/-- The horizontal-fiber factor retains the actual modulus in the range
`F ≤ R ≤ F²`. -/
theorem shallowFiberConstant
    (F K R : ℝ)
    (hF : 1 ≤ F) (hK : 0 < K) (hKF : K ≤ F) (hR : 0 < R) :
    (1 + 16 * F / K) * (1 + F ^ 7 / R) ≤
      17 * (F / K + F ^ 8 / (K * R)) := by
  have hFK : 1 ≤ F / K := by
    apply (le_div_iff₀ hK).2
    simpa only [one_mul] using hKF
  have hZ : 1 + 16 * F / K ≤ 17 * F / K := by
    calc
      1 + 16 * F / K ≤ F / K + 16 * F / K :=
        add_le_add_right hFK (16 * F / K)
      _ = 17 * F / K := by ring
  have hp : 0 ≤ 1 + F ^ 7 / R := by positivity
  calc
    (1 + 16 * F / K) * (1 + F ^ 7 / R) ≤
        (17 * F / K) * (1 + F ^ 7 / R) :=
      mul_le_mul_of_nonneg_right hZ hp
    _ = 17 * (F / K + F ^ 8 / (K * R)) := by ring

/-- At cap scale `F²`, the sixteenth moment has coefficient at most
`34 F⁶/K`. -/
theorem deepFiberConstant
    (F K : ℝ)
    (hF : 1 ≤ F) (hK : 0 < K) (hKF : K ≤ F) :
    (1 + 16 * F / K) * (1 + F ^ 5) ≤ 34 * F ^ 6 / K := by
  have hFK : 1 ≤ F / K := by
    apply (le_div_iff₀ hK).2
    simpa only [one_mul] using hKF
  have hZ : 1 + 16 * F / K ≤ 17 * F / K := by
    calc
      1 + 16 * F / K ≤ F / K + 16 * F / K :=
        add_le_add_right hFK (16 * F / K)
      _ = 17 * F / K := by ring
  have hF5 : 1 ≤ F ^ 5 := one_le_pow₀ hF
  have hp : 0 ≤ 1 + F ^ 5 := by positivity
  calc
    (1 + 16 * F / K) * (1 + F ^ 5) ≤
        (17 * F / K) * (1 + F ^ 5) :=
      mul_le_mul_of_nonneg_right hZ hp
    _ ≤ (17 * F / K) * (2 * F ^ 5) := by
      exact mul_le_mul_of_nonneg_left (by linarith) (by positivity)
    _ = 34 * F ^ 6 / K := by ring

/-- `E=2^ell`, `U=2^r`, `V=2^s`: exact full-cell level-three count. -/
theorem levelThreeCardinality
    (F E U V N2 N3 : ℝ)
    (hN2 : 4 * E ^ 2 * U * N2 = F ^ 4)
    (hN3 : V * N3 = N2 ^ 2) :
    16 * E ^ 4 * U ^ 2 * V * N3 = F ^ 8 := by
  calc
    16 * E ^ 4 * U ^ 2 * V * N3 =
        (4 * E ^ 2 * U) ^ 2 * (V * N3) := by ring
    _ = (4 * E ^ 2 * U) ^ 2 * N2 ^ 2 := by rw [hN3]
    _ = (4 * E ^ 2 * U * N2) ^ 2 := by ring
    _ = (F ^ 4) ^ 2 := by rw [hN2]
    _ = F ^ 8 := by ring

/-- Squared shallow diagonal conversion.  The hypotheses encode
`Dsh = F^9/K` and the exact value of `N3`. -/
theorem shallowDiagonalNormalizationSquared
    (F E U V K N3 Dsh : ℝ)
    (hN3 : 16 * E ^ 4 * U ^ 2 * V * N3 = F ^ 8)
    (hD : K * Dsh = F ^ 9) :
    K ^ 2 * F ^ 6 * Dsh ^ 2 =
      4096 * E ^ 12 * U ^ 6 * V ^ 3 * N3 ^ 3 := by
  calc
    K ^ 2 * F ^ 6 * Dsh ^ 2 = F ^ 6 * (K * Dsh) ^ 2 := by ring
    _ = F ^ 24 := by rw [hD]; ring
    _ = (16 * E ^ 4 * U ^ 2 * V * N3) ^ 3 := by rw [hN3]; ring
    _ = 4096 * E ^ 12 * U ^ 6 * V ^ 3 * N3 ^ 3 := by ring

/-- Squared deep diagonal conversion.  Its extra factor relative to the
shallow target is exactly `F⁴/K²`, hence `F²/K` before squaring. -/
theorem deepDiagonalNormalizationSquared
    (F E U V K N3 Ddeep : ℝ)
    (hN3 : 16 * E ^ 4 * U ^ 2 * V * N3 = F ^ 8)
    (hD : K * Ddeep = F ^ 14) :
    K ^ 2 * Ddeep ^ 2 =
      4096 * E ^ 12 * U ^ 6 * V ^ 3 * F ^ 4 * N3 ^ 3 := by
  calc
    K ^ 2 * Ddeep ^ 2 = (K * Ddeep) ^ 2 := by ring
    _ = F ^ 28 := by rw [hD]; ring
    _ = F ^ 4 * (16 * E ^ 4 * U ^ 2 * V * N3) ^ 3 := by rw [hN3]; ring
    _ = 4096 * E ^ 12 * U ^ 6 * V ^ 3 * F ^ 4 * N3 ^ 3 := by ring

/-- Denominator-free density conversion.  Dividing by `E U V T` gives
`F^16/(EUVT) = 256 E^7 U^3 V N3^2/T`. -/
theorem densityNormalization
    (F E U V N3 : ℝ)
    (hN3 : 16 * E ^ 4 * U ^ 2 * V * N3 = F ^ 8) :
    F ^ 16 = 256 * E ^ 8 * U ^ 4 * V ^ 2 * N3 ^ 2 := by
  calc
    F ^ 16 = (F ^ 8) ^ 2 := by ring
    _ = (16 * E ^ 4 * U ^ 2 * V * N3) ^ 2 := by rw [hN3]
    _ = 256 * E ^ 8 * U ^ 4 * V ^ 2 * N3 ^ 2 := by ring

#print axioms shallowFiberConstant
#print axioms deepFiberConstant
#print axioms levelThreeCardinality
#print axioms shallowDiagonalNormalizationSquared
#print axioms deepDiagonalNormalizationSquared
#print axioms densityNormalization
#print axioms compressedEven
#print axioms compressedOdd

end SixteenEndpointConicAudit
