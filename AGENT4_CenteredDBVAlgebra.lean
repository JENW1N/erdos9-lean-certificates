import Mathlib.Tactic

/-!
# Agent 4: centered DBV row algebra

Algebraic certificates for the translated conic, the upper-endpoint row
coordinate, its pair-row Mobius determinant, and the exact row slope.
-/

namespace Agent4CenteredDBVAlgebra

/-- The translated endpoint numerator in centered square coordinates. -/
theorem translatedCenteredNumerator (a c d e s : ℚ) :
    d * c * (c + s * e) - e * a * (a + s * d) =
      d * (c + s * e / 2) ^ 2 - e * (a + s * d / 2) ^ 2 -
        s ^ 2 * d * e * (e - d) / 4 := by
  ring

/-- Fixing a source edge and using upper-endpoint displacement `h` and
gap displacement `p` makes the translated numerator linear in `p`. -/
theorem translatedUpperRowNumerator (a d h p K s : ℚ) :
    let b := a + s * d
    let f := b - K * h
    let e := d + 2 * K * p
    let c := f - s * e
    let E := b ^ 2 - s * K * d * h
    let G := d * h * ((a + b) / 2 - K * h / 2)
    d * c * f - e * a * b = -2 * K * (E * p + G) := by
  dsimp
  ring

/-- The odd row denominator `C_h` collapses to the product of the three
physical endpoints. -/
theorem rowDenominatorProduct (a d h K s : ℚ) :
    let b := a + s * d
    let f := b - K * h
    let E := b ^ 2 - s * K * d * h
    let G := d * h * ((a + b) / 2 - K * h / 2)
    (a - K * h) * E + 2 * s * K * G = a * b * f := by
  dsimp
  ring

/-- The row energy factor is symmetric in the three physical endpoints. -/
theorem rowEnergyThreeEndpoint (a b f s d K h : ℚ)
    (hb : b = a + s * d) (hf : f = b - K * h) :
    b ^ 2 - s * K * d * h = a * b + b * f - a * f := by
  subst b
  subst f
  ring

/-- Substitution of `p=(lambda*z-G)/E` into the partner lower endpoint. -/
theorem rowPartnerLowerEndpoint
    (a h p z E G C lambda K s : ℚ)
    (hE : E ≠ 0)
    (hp : p = (lambda * z - G) / E)
    (hC : C = (a - K * h) * E + 2 * s * K * G) :
    a - K * h - 2 * s * K * p =
      (C - 2 * s * K * lambda * z) / E := by
  subst p
  subst C
  field_simp
  ring

/-- Clearing equality of two row Mobius maps gives the exact bilinear
pair-row equation. -/
theorem pairRowBilinearNumerator
    (u u' c c' T z z' : ℚ) :
    u * z * (c' - T * z') - u' * z' * (c - T * z) =
      T * (u' - u) * z * z' + u * c' * z - u' * c * z' := by
  ring

/-- The determinant of the pair-row fractional graph is `u*u'*c*c'`. -/
theorem pairRowMobiusDeterminant (u u' c c' T : ℚ) :
    (u * c') * (u' * c) - 0 * (-T * (u' - u)) =
      u * u' * c * c' := by
  ring

/-- Difference factorization for the raw row slope
`alpha(f)=-(ab+bf-af)/(a^2 b^2 f^2)`. -/
theorem rowSlopeDifference
    (a b f g : ℚ)
    (ha : a ≠ 0) (hb : b ≠ 0) (hf : f ≠ 0) (hg : g ≠ 0) :
    -(a * b + b * f - a * f) / (a ^ 2 * b ^ 2 * f ^ 2) -
        (-(a * b + b * g - a * g) / (a ^ 2 * b ^ 2 * g ^ 2)) =
      (f - g) * (a * b * (f + g) + (b - a) * f * g) /
        (a ^ 2 * b ^ 2 * f ^ 2 * g ^ 2) := by
  field_simp
  ring

/-- The physical affine slope is `-u^2` because the row interval step
multiplies the raw slope by `E`. -/
theorem physicalRowSlope (E C : ℚ) :
    E * (-E / C ^ 2) = -(E / C) ^ 2 := by
  ring

#print axioms translatedCenteredNumerator
#print axioms translatedUpperRowNumerator
#print axioms rowDenominatorProduct
#print axioms rowEnergyThreeEndpoint
#print axioms rowPartnerLowerEndpoint
#print axioms pairRowBilinearNumerator
#print axioms pairRowMobiusDeterminant
#print axioms rowSlopeDifference
#print axioms physicalRowSlope

end Agent4CenteredDBVAlgebra
