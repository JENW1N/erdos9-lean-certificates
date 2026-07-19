import Mathlib.Tactic
import Mathlib.NumberTheory.Padics.PadicVal.Basic

/-!
# Algebra for the deep level-three centered-variance bridge
-/

namespace DeepLevel3CenteredVarianceBridge

/-- Reciprocal edge written as a difference of two inverse endpoints. -/
theorem reciprocalEdgeSplit
    (a d S : ℚ) (ha : a ≠ 0) (hb : a + S * d ≠ 0) (hS : S ≠ 0) :
    d / (a * (a + S * d)) =
      (1 / S) * (1 / a - 1 / (a + S * d)) := by
  field_simp [ha, hb, hS]
  <;> ring

/-- The raw two-variable reciprocal edge has Hessian determinant
`-4/(a^3 b^3)`, encoded in terms of its three displayed entries. -/
theorem reciprocalEdgeHessianDeterminant
    (a b S : ℚ) (ha : a ≠ 0) (hb : b ≠ 0) (hS : S ≠ 0) :
    (2 / S * (1 / a ^ 3 - 1 / b ^ 3)) *
          (-2 * S / b ^ 3) -
        (-2 / b ^ 3) ^ 2 =
      -4 / (a ^ 3 * b ^ 3) := by
  field_simp [ha, hb, hS]
  <;> ring

/-- After the natural source steps `(K,2)` and phase normalization
`1/(4K)`, the Hessian determinant is the unit `-1/(a^3 b^3)`. -/
theorem normalizedOddChartHessianDeterminant
    (a b S K : ℚ)
    (ha : a ≠ 0) (hb : b ≠ 0) (hS : S ≠ 0) (hK : K ≠ 0) :
    (K / 4 * (2 / S * (1 / a ^ 3 - 1 / b ^ 3))) *
          ((-2 * S / b ^ 3) / K) -
        ((1 / 2) * (-2 / b ^ 3)) ^ 2 =
      -1 / (a ^ 3 * b ^ 3) := by
  field_simp [ha, hb, hS, hK]
  <;> ring

/-- Centering the even-even and odd-odd reciprocal pairs produces the
binary norm form in equation (4.9). -/
theorem centeredSiblingFiber
    (U V r t s : ℚ) :
    r * (V * (V + 2 * s * t)) +
        t * (U * (U + 2 * s * r)) =
      t * (U + s * r) ^ 2 + r * (V + s * t) ^ 2 -
        s ^ 2 * r * t * (r + t) := by
  ring

/-- With `t = J-r`, the centered norm congruence rearranges into the
valuation-comparison identity (4.15). -/
theorem siblingNormRearrangement
    (X Y r t s J : ℤ) (ht : t = J - r) :
    t * X ^ 2 + r * Y ^ 2 - s ^ 2 * r * t * J =
      r * (Y ^ 2 - X ^ 2) - J * (s ^ 2 * r * t - X ^ 2) := by
  subst t
  ring

/-- Exact factorization of the difference of the two centered sibling
coordinates. -/
theorem siblingCoordinateDifference
    (alpha s x y r J : ℤ) :
    (alpha + s * (1 + 2 * y + J - r)) -
        (alpha + s * (2 * x + r)) =
      s * (1 + 2 * (y - x) + J - 2 * r) := by
  ring

/-- When `J` is even, the factor `W` in (4.12) is explicitly odd. -/
theorem siblingDifferenceFactorOdd
    (x y r J0 : ℤ) :
    1 + 2 * (y - x) + 2 * J0 - 2 * r =
      2 * (y - x + J0 - r) + 1 := by
  ring

/-- In the chart `alpha=2a+1`, `s=4c`, the coordinate `X` is odd. -/
theorem siblingXOddNormalForm
    (a c x r : ℤ) :
    (2 * a + 1) + 4 * c * (2 * x + r) =
      2 * (a + 2 * c * (2 * x + r)) + 1 := by
  ring

/-- In the same chart, `X+Y` is exactly two modulo four. -/
theorem siblingSumExactTwoModFour
    (a c x y r J0 : ℤ) :
    ((2 * a + 1) + 4 * c * (2 * x + r)) +
        ((2 * a + 1) + 4 * c * (1 + 2 * y + 2 * J0 - r)) =
      4 * (a + c * (2 * x + 1 + 2 * y + 2 * J0)) + 2 := by
  ring

/-- The residual factor `s^2*r*t-X^2` is explicitly odd when `s` is
even and `X` is odd. -/
theorem siblingResidualFactorOdd
    (c z r t : ℤ) :
    (2 * c) ^ 2 * r * t - (2 * z + 1) ^ 2 =
      2 * (2 * c ^ 2 * r * t - 2 * z ^ 2 - 2 * z) - 1 := by
  ring

/-- Two nonzero integers congruent modulo `2^p`, whose two-adic
valuations lie below `p`, have equal valuations. -/
theorem equalTwoAdicValuationOfCongruent
    (A B : ℤ) (p : ℕ)
    (hA : A ≠ 0) (hB : B ≠ 0)
    (hcong : (2 : ℤ) ^ p ∣ A - B)
    (hAp : padicValInt 2 A < p)
    (hBp : padicValInt 2 B < p) :
    padicValInt 2 A = padicValInt 2 B := by
  by_contra hne
  by_cases hAB : A - B = 0
  · have : A = B := sub_eq_zero.mp hAB
    exact hne (congrArg (padicValInt 2) this)
  · have hp_le : p ≤ padicValInt 2 (A - B) :=
      (padicValInt_dvd_iff p (A - B)).mp hcong |>.resolve_left hAB
    have hqA : (A : ℚ) ≠ 0 := by exact_mod_cast hA
    have hqB : (-(B : ℚ)) ≠ 0 := neg_ne_zero.mpr (by exact_mod_cast hB)
    have hqAB : (A : ℚ) + (-(B : ℚ)) ≠ 0 := by
      exact_mod_cast hAB
    have hrat_ne : padicValRat 2 (A : ℚ) ≠ padicValRat 2 (-(B : ℚ)) := by
      simpa [padicValRat.of_int, padicValRat.neg] using hne
    have hmin := padicValRat.add_eq_min hqAB hqA hqB hrat_ne
    have hmin' : padicValRat 2 ((A - B : ℤ) : ℚ) =
        min (padicValRat 2 (A : ℚ)) (padicValRat 2 (-(B : ℚ))) := by
      convert hmin using 1 <;> push_cast <;> ring
    have hminZ : (padicValInt 2 (A - B) : ℤ) =
        min (padicValInt 2 A : ℤ) (padicValInt 2 B : ℤ) := by
      simpa only [padicValRat.of_int, padicValRat.neg] using hmin'
    have hvalAB : padicValInt 2 (A - B) =
        min (padicValInt 2 A) (padicValInt 2 B) := by
      exact_mod_cast hminZ
    rw [hvalAB] at hp_le
    omega

/-- If theta squared is minus r over t, the binary quadratic form
splits into two linear norm factors. -/
theorem splitSiblingNorm
    (X Y r t theta : ℚ) (h : t * theta ^ 2 = -r) :
    t * X ^ 2 + r * Y ^ 2 =
      t * (X - theta * Y) * (X + theta * Y) := by
  linear_combination Y ^ 2 * h

/-- The scalar consequence of finite-group Young and
`||delta||_1 <= 2N`: `4 N^2 V <= 4 C N^3` when `V <= C N`. -/
theorem centeredYoungConstant
    (N V C : ℝ) (hN : 0 ≤ N) (hV : V ≤ C * N) :
    4 * N ^ 2 * V ≤ 4 * C * N ^ 3 := by
  nlinarith [sq_nonneg N]

/-- Cubed shell comparison.  The hypothesis is the squared form of
`N3 >= N^2/(2T)`; the conclusion avoids real square roots. -/
theorem cubedShellComparison
    (N N3 T : ℝ) (hN : 0 ≤ N) (hN3 : 0 ≤ N3) (hT : 0 ≤ T)
    (h : N ^ 2 ≤ 2 * T * N3) :
    N ^ 6 ≤ 8 * T ^ 3 * N3 ^ 3 := by
  have hcube : (N ^ 2) ^ 3 ≤ (2 * T * N3) ^ 3 :=
    pow_le_pow_left₀ (sq_nonneg N) h 3
  calc
    N ^ 6 = (N ^ 2) ^ 3 := by ring
    _ ≤ (2 * T * N3) ^ 3 := hcube
    _ = 8 * T ^ 3 * N3 ^ 3 := by ring

/-- Adding the uniform term after the centered Young estimate. -/
theorem addUniformLevelThreeTerm
    (D3 N3 T center C N : ℝ)
    (hD : D3 = 2 * N3 ^ 2 / T + center)
    (hT : 0 < T)
    (hcenter : center ≤ 4 * C * N ^ 3) :
    D3 ≤ 2 * N3 ^ 2 / T + 4 * C * N ^ 3 := by
  rw [hD]
  linarith

/-! ## Implicit Hessian of the root-polynomial chart -/

/-- The polynomial whose zero locus defines the root coordinate `R`. -/
def rootPolynomial (E j0 s A H R : ℚ) : ℚ :=
  -2 * E * A * R ^ 2 + H * A * R +
    j0 * A * (A + 2 * E * j0 * s ^ 2) + j0 * s ^ 2 * H ^ 2 / 4

/-- Substitution of `r=s*j+E*R`, `t=s*j-E*R`, `j=E*j0` into the
binary norm defect produces exactly `2*E*s` times the root polynomial. -/
theorem siblingRootPolynomialReduction
    (E j0 s A H R : ℚ) :
    let j := E * j0
    let r := s * j + E * R
    let t := s * j - E * R
    let J := 2 * s * j
    let X := A + s ^ 2 * j + s * E * R - s * H / 2
    let Y := A + s ^ 2 * j - s * E * R + s * H / 2
    t * X ^ 2 + r * Y ^ 2 - s ^ 2 * r * t * J =
      2 * E * s * rootPolynomial E j0 s A H R := by
  dsimp
  unfold rootPolynomial
  ring

/-- The root polynomial is an exact two-adic isometry in its root
coordinate when `A` and `H` are odd. -/
theorem rootPolynomialDifference
    (E j0 s A H R₁ R₂ : ℚ) :
    rootPolynomial E j0 s A H R₁ - rootPolynomial E j0 s A H R₂ =
      A * (R₁ - R₂) * (H - 2 * E * (R₁ + R₂)) := by
  unfold rootPolynomial
  ring

/-- The affine chart `(x,y) -> (A,H)` has determinant `4s`; dividing
the phase by `4s` leaves its Hessian determinant unchanged. -/
theorem normalizedRootChartHessianDeterminant
    (s hAA hAH hHH : ℚ) (hs : s ≠ 0) :
    ((s ^ 2 * hAA - 4 * s * hAH + 4 * hHH) / (4 * s)) *
          ((s ^ 2 * hAA + 4 * s * hAH + 4 * hHH) / (4 * s)) -
        ((s ^ 2 * hAA - 4 * hHH) / (4 * s)) ^ 2 =
      hAA * hHH - hAH ^ 2 := by
  field_simp [hs]
  ring

/-- For odd `A,H` and `s=4c`, the discriminant factor in the implicit
Hessian is four times an explicitly odd integer. -/
theorem rootDiscriminantFourTimesOdd
    (a h c : ℤ) :
    4 * (2 * a + 1) ^ 2 - (2 * h + 1) ^ 2 * (4 * c) ^ 2 =
      4 * (2 * (2 * a ^ 2 + 2 * a - 2 * c ^ 2 * (2 * h + 1) ^ 2) + 1) := by
  ring

/-- The implicit root slope is explicitly odd. -/
theorem rootSlopeOddNormalForm
    (h E R : ℤ) :
    (2 * h + 1) - 4 * E * R = 2 * (h - 2 * E * R) + 1 := by
  ring

/-- The final numerator factor of the implicit Hessian is explicitly
odd when `A` is odd. -/
theorem rootFinalFactorOddNormalForm
    (a E j0 s : ℤ) :
    (2 * a + 1) + 2 * E * j0 * s ^ 2 =
      2 * (a + E * j0 * s ^ 2) + 1 := by
  ring

/-- The implicit first derivative `R_A`. -/
def rootRA (E j0 s A H R : ℚ) : ℚ :=
  -(2 * A * j0 - 2 * E * R ^ 2 + 2 * E * j0 ^ 2 * s ^ 2 + H * R) /
    (A * (H - 4 * E * R))

/-- The implicit first derivative `R_H`. -/
def rootRH (E j0 s A H R : ℚ) : ℚ :=
  -(A * R + j0 * s ^ 2 * H / 2) / (A * (H - 4 * E * R))

/-- The implicit second derivative `R_AA`. -/
def rootRAA (E j0 s A H R : ℚ) : ℚ :=
  -(2 * j0 + 2 * (H - 4 * E * R) * rootRA E j0 s A H R -
      4 * E * A * (rootRA E j0 s A H R) ^ 2) /
    (A * (H - 4 * E * R))

/-- The implicit mixed derivative `R_AH`. -/
def rootRAH (E j0 s A H R : ℚ) : ℚ :=
  -(R + (H - 4 * E * R) * rootRH E j0 s A H R +
      A * rootRA E j0 s A H R -
      4 * E * A * rootRA E j0 s A H R * rootRH E j0 s A H R) /
    (A * (H - 4 * E * R))

/-- The implicit second derivative `R_HH`. -/
def rootRHH (E j0 s A H R : ℚ) : ℚ :=
  -(j0 * s ^ 2 / 2 + 2 * A * rootRH E j0 s A H R -
      4 * E * A * (rootRH E j0 s A H R) ^ 2) /
    (A * (H - 4 * E * R))

/-- Exact factorization of the error in the proposed implicit Hessian
determinant.  The first factor on the right is `4 * rootPolynomial`. -/
theorem rootImplicitHessianDefectFactorization
    (E j0 s A H R : ℚ) (hA : A ≠ 0) (hSlope : H - 4 * E * R ≠ 0) :
    rootRAA E j0 s A H R * rootRHH E j0 s A H R -
          (rootRAH E j0 s A H R) ^ 2 -
        (-j0 ^ 2 * (4 * A ^ 2 - H ^ 2 * s ^ 2) ^ 2 *
          (A + 2 * E * j0 * s ^ 2) /
          (16 * A ^ 5 * (H - 4 * E * R) ^ 4)) =
      -(4 * rootPolynomial E j0 s A H R) *
        (12 * A ^ 3 * j0 + 24 * A ^ 2 * E * R ^ 2 +
          32 * A ^ 2 * E * j0 ^ 2 * s ^ 2 - 12 * A ^ 2 * H * R +
          48 * A * E ^ 2 * R ^ 2 * j0 * s ^ 2 +
          16 * A * E ^ 2 * j0 ^ 3 * s ^ 4 -
          24 * A * E * H * R * j0 * s ^ 2 +
          3 * A * H ^ 2 * j0 * s ^ 2 -
          2 * E * H ^ 2 * j0 ^ 2 * s ^ 4) /
        (16 * A ^ 5 * (H - 4 * E * R) ^ 4) := by
  unfold rootRAA rootRAH rootRHH rootRA rootRH rootPolynomial
  field_simp [hA, hSlope]
  <;> ring

/-- On the root-polynomial zero locus, the implicit Hessian determinant
has the asserted closed form. -/
theorem rootImplicitHessianDeterminant
    (E j0 s A H R : ℚ) (hA : A ≠ 0) (hSlope : H - 4 * E * R ≠ 0)
    (hF : rootPolynomial E j0 s A H R = 0) :
    rootRAA E j0 s A H R * rootRHH E j0 s A H R -
        (rootRAH E j0 s A H R) ^ 2 =
      -j0 ^ 2 * (4 * A ^ 2 - H ^ 2 * s ^ 2) ^ 2 *
        (A + 2 * E * j0 * s ^ 2) /
        (16 * A ^ 5 * (H - 4 * E * R) ^ 4) := by
  have hfactor :=
    rootImplicitHessianDefectFactorization E j0 s A H R hA hSlope
  rw [hF] at hfactor
  norm_num at hfactor
  convert sub_eq_zero.mp hfactor using 1 <;> ring

#print axioms reciprocalEdgeSplit
#print axioms reciprocalEdgeHessianDeterminant
#print axioms normalizedOddChartHessianDeterminant
#print axioms centeredSiblingFiber
#print axioms siblingNormRearrangement
#print axioms siblingCoordinateDifference
#print axioms siblingDifferenceFactorOdd
#print axioms siblingXOddNormalForm
#print axioms siblingSumExactTwoModFour
#print axioms siblingResidualFactorOdd
#print axioms equalTwoAdicValuationOfCongruent
#print axioms splitSiblingNorm
#print axioms centeredYoungConstant
#print axioms cubedShellComparison
#print axioms addUniformLevelThreeTerm
#print axioms siblingRootPolynomialReduction
#print axioms rootPolynomialDifference
#print axioms normalizedRootChartHessianDeterminant
#print axioms rootDiscriminantFourTimesOdd
#print axioms rootSlopeOddNormalForm
#print axioms rootFinalFactorOddNormalForm
#print axioms rootImplicitHessianDefectFactorization
#print axioms rootImplicitHessianDeterminant

end DeepLevel3CenteredVarianceBridge
