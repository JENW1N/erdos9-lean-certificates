import Mathlib.Tactic

/-!
# Algebra for exact level-three centering and sibling interpolation
-/

namespace Level3CenteringInterpolation

noncomputable section

variable {G : Type*} [Fintype G] [AddCommGroup G]

/-- Unnormalized additive autocorrelation on a finite additive group. -/
def corr (f : G → ℝ) (h : G) : ℝ :=
  ∑ x : G, f x * f (x + h)

/-- Translation preserves a complete finite sum. -/
theorem sum_add_right (f : G → ℝ) (h : G) :
    (∑ x : G, f (x + h)) = ∑ x : G, f x := by
  simpa using (Equiv.sum_comp (Equiv.addRight h) f)

/-- If `delta` has zero mass, adding the constant `u` adds exactly the
constant autocorrelation `card G * u^2`. -/
theorem corr_const_add
    (δ : G → ℝ) (u : ℝ) (h : G)
    (hδ : ∑ x : G, δ x = 0) :
    corr (fun x => u + δ x) h =
      (Fintype.card G : ℝ) * u ^ 2 + corr δ h := by
  have hshift : ∑ x : G, δ (x + h) = 0 := by
    rw [sum_add_right]
    exact hδ
  unfold corr
  calc
    (∑ x : G, (u + δ x) * (u + δ (x + h))) =
        ∑ x : G, (u ^ 2 + u * δ (x + h) + u * δ x +
          δ x * δ (x + h)) := by
            apply Fintype.sum_congr
            intro x
            ring
    _ = (Fintype.card G : ℝ) * u ^ 2 +
          u * (∑ x : G, δ (x + h)) +
          u * (∑ x : G, δ x) +
          ∑ x : G, δ x * δ (x + h) := by
            simp only [Finset.sum_add_distrib, Finset.sum_const,
              Finset.card_univ, nsmul_eq_mul]
            rw [← Finset.mul_sum, ← Finset.mul_sum]
    _ = (Fintype.card G : ℝ) * u ^ 2 +
          ∑ x : G, δ x * δ (x + h) := by
            rw [hδ, hshift]
            ring

/-- Pointwise centering at the actual mean: an arbitrary shell correction
`BH` cancels together with the uniform term `U`. -/
theorem actualMeanPointwise
    (A B U N3 BH m : ℝ)
    (hm : m ≠ 0)
    (hA : A = U + B)
    (hN : N3 = m * U + BH) :
    A - N3 / m = B - BH / m := by
  rw [hA, hN]
  field_simp [hm]
  ring

/-- The exponent obtained from the sibling supremum and cross second
moment is `490/41`. -/
theorem siblingInterpolationExponent :
    6 * (68 / 41 : ℚ) + 2 = 490 / 41 := by
  norm_num

/-- The `L`-saving in the centered sixteenth scalar moment is `2/41`. -/
theorem siblingInterpolationSaving :
    (490 / 41 : ℚ) = 12 - 2 / 41 := by
  norm_num

/-- Since a flat level-three family has size on the `L^8` scale, the
occurrence exponent is `245/164`. -/
theorem levelThreeOccurrenceExponent :
    (490 / 41 : ℚ) / 8 = 245 / 164 := by
  norm_num

/-- The decrement from `3/2` is exactly `1/164`. -/
theorem levelThreeOccurrenceSaving :
    (3 / 2 : ℚ) - 245 / 164 = 1 / 164 := by
  norm_num

/-- The previously inserted exact shell mass fails in the smallest probe. -/
theorem shellMassCounterexample :
    (88 : ℤ) ^ 2 / 4 = 1936 ∧
      (1920 : ℤ) - 1936 = -16 ∧
      (1920 : ℤ) ≠ 88 ^ 2 / 4 := by
  norm_num

/-- Even indices of one reciprocal phase are the first sibling phase. -/
theorem evenSiblingConjugacy
    (α s x : ℚ) (hα : α ≠ 0) (hden : α + 2 * s * x ≠ 0) :
    -(2 * x) / (α * (α + s * (2 * x))) =
      2 * (-x / (α * (α + 2 * s * x))) := by
  rw [show α + s * (2 * x) = α + 2 * s * x by ring]
  ring

/-- Odd indices, after removal of the first odd phase, are the second
sibling phase. -/
theorem oddSiblingConjugacy
    (α s y : ℚ)
    (hα : α ≠ 0) (hαs : α + s ≠ 0)
    (hden : α + s * (2 * y + 1) ≠ 0) :
    (-(2 * y + 1) / (α * (α + s * (2 * y + 1))) -
        (-1 / (α * (α + s)))) =
      2 * (-y / ((α + s) * (α + s + 2 * s * y))) := by
  have hrewrite : α + s * (2 * y + 1) = α + s + 2 * s * y := by ring
  rw [hrewrite]
  have hden' : α + s + 2 * s * y ≠ 0 := by
    rw [← hrewrite]
    exact hden
  field_simp [hα, hαs, hden']
  ring

/-- Exact product difference behind the zero-horizontal fiber.  The first
term is `2*s*alpha` times an odd factor; the remaining term is divisible
by `s^2`. -/
theorem zeroHorizontalProductDifference
    (α s x1 x2 y1 y2 : ℤ)
    (hD : x1 - x2 + y1 - y2 = 0) :
    (α + s * (2 * y1 + 1)) * (α + s * (2 * y2 + 1)) -
        (α + 2 * s * x1) * (α + 2 * s * x2) =
      2 * s * α * (1 + 2 * (y2 - x1)) -
        s ^ 2 * (2 * x1 - 2 * y2 - 1) * (2 * x2 + 2 * y2 + 1) := by
  have hy1 : y1 = y2 - x1 + x2 := by omega
  rw [hy1]
  ring

/-- Centering the even and odd reciprocal pairs gives the exact binary
quadratic norm form used in the nonzero sibling fibers. -/
theorem centeredSiblingNorm
    (U V r t s : ℚ) :
    r * (V * (V + 2 * s * t)) +
        t * (U * (U + 2 * s * r)) =
      t * (U + s * r) ^ 2 + r * (V + s * t) ^ 2 -
        s ^ 2 * r * t * (r + t) := by
  ring

/-- With `t = J-r`, the binary norm congruence is exactly the factored
valuation comparison `r(Y^2-X^2) = J(s^2 r t-X^2)`. -/
theorem horizontalNormRearrangement
    (X Y r J s : ℚ) :
    (J - r) * X ^ 2 + r * Y ^ 2 - s ^ 2 * r * (J - r) * J =
      r * (Y ^ 2 - X ^ 2) - J * (s ^ 2 * r * (J - r) - X ^ 2) := by
  ring

/-- The sum/difference coordinates of a sibling fiber cancel the horizontal
parameter from `Z` and put it entirely into `W`. -/
theorem siblingRootCoordinates
    (α s x y r j : ℚ) :
    let J := 2 * s * j
    let t := J - r
    let R := r - s * j
    let H := 2 * (y - x) + 1
    let A := α + s * (x + y) + s / 2
    let W := H - 2 * R
    let Z := A + j * s ^ 2
    let X := α + s * (2 * x + r)
    let Y := α + s * (1 + 2 * y + t)
    W = 1 + 2 * (y - x) + J - 2 * r ∧
      X = Z - s * W / 2 ∧ Y = Z + s * W / 2 := by
  dsimp
  constructor
  · ring
  constructor <;> ring

/-- Exact polynomial obtained after the cancellation
`r(Y^2-X^2)=J(s^2rt-X^2)` and division by `2s`. -/
theorem siblingRootPolynomial
    (A H R s j : ℚ) :
    let W := H - 2 * R
    let Z := A + j * s ^ 2
    let r := R + s * j
    let J := 2 * s * j
    let t := J - r
    let X := Z - s * W / 2
    r * W * Z - j * (s ^ 2 * r * t - X ^ 2) =
      -2 * A * R ^ 2 + H * A * R +
        j * A * (A + 2 * j * s ^ 2) + j * s ^ 2 * H ^ 2 / 4 := by
  dsimp
  ring

/-- Pulling the common valuation `d` from `R=d R0` and `j=d j0`
produces the unit-derivative Hensel polynomial. -/
theorem normalizedSiblingRootPolynomial
    (A H R0 s j0 d : ℚ) :
    -2 * A * (d * R0) ^ 2 + H * A * (d * R0) +
        (d * j0) * A * (A + 2 * (d * j0) * s ^ 2) +
          (d * j0) * s ^ 2 * H ^ 2 / 4 =
      d * (-2 * d * A * R0 ^ 2 + H * A * R0 +
        j0 * A * (A + 2 * d * j0 * s ^ 2) +
          j0 * s ^ 2 * H ^ 2 / 4) := by
  ring

/-- The normalized root polynomial is a 2-adic isometry in its root
variable: its divided difference is an odd factor under the parity
hypotheses in the report. -/
theorem siblingRootPolynomialDifference
    (A H R1 R2 d j0 s : ℚ) :
    (-2 * d * A * R1 ^ 2 + H * A * R1 +
        j0 * A * (A + 2 * d * j0 * s ^ 2) +
          j0 * s ^ 2 * H ^ 2 / 4) -
      (-2 * d * A * R2 ^ 2 + H * A * R2 +
        j0 * A * (A + 2 * d * j0 * s ^ 2) +
          j0 * s ^ 2 * H ^ 2 / 4) =
      (R1 - R2) * A * (H - 2 * d * (R1 + R2)) := by
  ring

/-- On the root locus, implicit differentiation of the sibling Hensel
polynomial gives an explicit odd-unit Hessian determinant. -/
theorem siblingRootImplicitHessian
    (A H R d j s : ℚ)
    (hA : A ≠ 0) (hroot : H - 4 * d * R ≠ 0)
    (hF : -2 * d * A * R ^ 2 + H * A * R +
        j * A * (A + 2 * d * j * s ^ 2) + j * s ^ 2 * H ^ 2 / 4 = 0) :
    let FR := A * (H - 4 * d * R)
    let FA := -2 * d * R ^ 2 + H * R + 2 * j * A + 2 * d * j ^ 2 * s ^ 2
    let FH := A * R + j * s ^ 2 * H / 2
    let rA := -FA / FR
    let rH := -FH / FR
    let rAA := -(2 * j + 2 * (H - 4 * d * R) * rA +
      (-4 * d * A) * rA ^ 2) / FR
    let rAH := -(R + (H - 4 * d * R) * rH + A * rA +
      (-4 * d * A) * rA * rH) / FR
    let rHH := -(j * s ^ 2 / 2 + 2 * A * rH +
      (-4 * d * A) * rH ^ 2) / FR
    rAA * rHH - rAH ^ 2 =
      -j ^ 2 * (4 * A ^ 2 - H ^ 2 * s ^ 2) ^ 2 *
        (A + 2 * d * j * s ^ 2) /
          (16 * A ^ 5 * (H - 4 * d * R) ^ 4) := by
  dsimp
  apply sub_eq_zero.mp
  calc
    _ = -(-2 * d * A * R ^ 2 + H * A * R +
          j * A * (A + 2 * d * j * s ^ 2) + j * s ^ 2 * H ^ 2 / 4) *
        (12 * A ^ 3 * j - 12 * A ^ 2 * H * R + 24 * A ^ 2 * R ^ 2 * d +
          32 * A ^ 2 * d * j ^ 2 * s ^ 2 + 3 * A * H ^ 2 * j * s ^ 2 -
          24 * A * H * R * d * j * s ^ 2 + 48 * A * R ^ 2 * d ^ 2 * j * s ^ 2 +
          16 * A * d ^ 2 * j ^ 3 * s ^ 4 - 2 * H ^ 2 * d * j ^ 2 * s ^ 4) /
        (4 * A ^ 5 * (H - 4 * d * R) ^ 4) := by
          field_simp [hA, hroot]
          <;> ring
    _ = 0 := by rw [hF]; ring

#print axioms sum_add_right
#print axioms corr_const_add
#print axioms actualMeanPointwise
#print axioms siblingInterpolationExponent
#print axioms siblingInterpolationSaving
#print axioms levelThreeOccurrenceExponent
#print axioms levelThreeOccurrenceSaving
#print axioms shellMassCounterexample
#print axioms evenSiblingConjugacy
#print axioms oddSiblingConjugacy
#print axioms zeroHorizontalProductDifference
#print axioms centeredSiblingNorm
#print axioms horizontalNormRearrangement
#print axioms siblingRootCoordinates
#print axioms siblingRootPolynomial
#print axioms normalizedSiblingRootPolynomial
#print axioms siblingRootPolynomialDifference
#print axioms siblingRootImplicitHessian

end

end Level3CenteringInterpolation
