import Mathlib.Tactic

/-!
# Agent 4: corrected conditional fourth moment

Algebraic certificates for the two distinct conditional endpoint rows,
their cross-correlation conductor, the unique resonant row-step center,
and the exact normalization in the coarse-band identity.
-/

namespace Agent4ConditionalFourthMoment

/-- The row for values `m = u + 2 R z` has determinant `-1`. -/
theorem lowerHalfRowDeterminant
    (gamma c sprime A : ℚ)
    (hA : 1 - gamma * c = 2 * sprime * A) :
    (-gamma) * c - A * (2 * sprime) = -1 := by
  linarith

/-- The row for values `m = u + R + 2 R z` has determinant `-1`. -/
theorem upperHalfRowDeterminant
    (gamma c sprime B : ℚ)
    (hB : 1 - (gamma + sprime) * c = 2 * sprime * B) :
    (-(gamma + sprime)) * c - B * (2 * sprime) = -1 := by
  linarith

/-- Lower-left coefficient after translating the upper-half row target by
`v` and composing it with the inverse lower-half row. -/
theorem crossPairLowerLeft
    (gamma_f gamma_g sprime v : ℚ) :
    let beta_a := -gamma_f
    let beta_b := -(gamma_g + sprime)
    let Gamma := 2 * sprime
    Gamma * (beta_a + v * Gamma) - beta_b * Gamma =
      2 * sprime *
        (gamma_g - gamma_f + sprime * (1 + 2 * v)) := by
  dsimp
  ring

/-- Difference of reciprocal upper endpoints in one `K`-chart. -/
theorem reciprocalUpperDifference
    (f K i ell : ℚ)
    (hf : f + K * i ≠ 0) (hg : f + K * (i + ell) ≠ 0) :
    1 / (f + K * (i + ell)) - 1 / (f + K * i) =
      -(K * ell) /
        ((f + K * i) * (f + K * (i + ell))) := by
  field_simp
  ring

/-- On the unique resonant row-step shell, the cross-conductor bracket
is exactly `2 s' (v-v_i)`. -/
theorem criticalCenterCollapse
    (f K i ell sprime v : ℚ)
    (hs : sprime ≠ 0)
    (hf : f + K * i ≠ 0) (hg : f + K * (i + ell) ≠ 0) :
    let f_i := f + K * i
    let f_j := f + K * (i + ell)
    let v_i := (K * ell / (sprime * f_i * f_j) - 1) / 2
    1 / f_j - 1 / f_i + sprime * (1 + 2 * v) =
      2 * sprime * (v - v_i) := by
  dsimp
  field_simp
  ring

/-- The resonant center changes by `K*(i-k)` times an odd rational
factor; this is the algebra behind the normalized isometry. -/
theorem criticalCenterDifference
    (f K ell sprime i k : ℚ)
    (hs : sprime ≠ 0)
    (hi₀ : f + K * i ≠ 0) (hi₁ : f + K * (i + ell) ≠ 0)
    (hk₀ : f + K * k ≠ 0) (hk₁ : f + K * (k + ell) ≠ 0) :
    let f_i := f + K * i
    let g_i := f + K * (i + ell)
    let f_k := f + K * k
    let g_k := f + K * (k + ell)
    let v_i := (K * ell / (sprime * f_i * g_i) - 1) / 2
    let v_k := (K * ell / (sprime * f_k * g_k) - 1) / 2
    v_i - v_k =
      (K * ell / (2 * sprime)) * K * (k - i) *
        (2 * f + K * (i + k + ell)) /
          (f_i * g_i * f_k * g_k) := by
  dsimp
  field_simp
  ring

/-- Pairing the two half-period bands produces a square with the exact
factor `1/(4R)`. -/
theorem bandPairNormalization
    (R epsilon x y : ℚ) (hR : R ≠ 0) :
    (R * epsilon * x ^ 2 + R * epsilon * y ^ 2 -
        2 * R * epsilon * x * y) / (2 * R) ^ 2 =
      epsilon * (x - y) ^ 2 / (4 * R) := by
  field_simp
  ring

/-- The `L^infinity times L^1` fourth-moment conversion, including the
factor `2` coming from two nonnegative functions of equal mass. -/
theorem linftyLoneConversion
    (E S n : ℝ) (hE : E ≤ S * (2 * n ^ 2)) :
    E ≤ 2 * n ^ 2 * S := by
  nlinarith

/-- The fixed-base-pair shifted endpoint equation is a Mobius graph with
odd determinant `-a^2 c^2`, independently of the nonzero shift. -/
theorem shiftedEndpointMobiusDeterminant
    (a c s lambda : ℚ) :
    let A := s * (c - a) - lambda * s ^ 2 * a * c
    let B := c ^ 2 * (1 - lambda * s * a)
    let C := -a ^ 2 * (1 + lambda * s * c)
    let D := -lambda * a ^ 2 * c ^ 2
    B * C - A * D = -a ^ 2 * c ^ 2 := by
  dsimp
  ring

/-- The lower-left coefficient factors around one explicit critical source
displacement.  Here `U=lambda*s/K`. -/
theorem shiftedCriticalDisplacementFactor
    (a h K U : ℚ) (hden : 1 - U * K * a ≠ 0) :
    h - U * a * (a + K * h) =
      (1 - U * K * a) *
        (h - U * a ^ 2 / (1 - U * K * a)) := by
  field_simp
  ring

/-- Difference factorization for the critical source displacement
`h_*(a)=U*a^2/(1-UKa)`. -/
theorem shiftedCriticalDisplacementDifference
    (a c K U : ℚ)
    (ha : 1 - U * K * a ≠ 0) (hc : 1 - U * K * c ≠ 0) :
    U * a ^ 2 / (1 - U * K * a) -
        U * c ^ 2 / (1 - U * K * c) =
      U * (a - c) * (a + c - U * K * a * c) /
        ((1 - U * K * a) * (1 - U * K * c)) := by
  field_simp
  ring

/-- The sum of the fixed-row uniform main terms equals the exact shell
mean when `N1=F*D/2`. -/
theorem shiftedRowMainTermAssembly
    (F D Q : ℚ) (hQ : Q ≠ 0) :
    F ^ 2 * (D ^ 2 / (2 * Q)) =
      2 * (F * D / 2) ^ 2 / Q := by
  field_simp
  ring

#print axioms lowerHalfRowDeterminant
#print axioms upperHalfRowDeterminant
#print axioms crossPairLowerLeft
#print axioms reciprocalUpperDifference
#print axioms criticalCenterCollapse
#print axioms criticalCenterDifference
#print axioms bandPairNormalization
#print axioms linftyLoneConversion
#print axioms shiftedEndpointMobiusDeterminant
#print axioms shiftedCriticalDisplacementFactor
#print axioms shiftedCriticalDisplacementDifference
#print axioms shiftedRowMainTermAssembly

end Agent4ConditionalFourthMoment
