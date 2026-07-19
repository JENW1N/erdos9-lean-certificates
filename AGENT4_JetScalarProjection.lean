import Mathlib.Tactic

/-!
# Cross-parameter jet inverse and scalar-projection arithmetic

Rational-identity certificates for the closed-form inverse of
`(m,m_a/2)` and for the exact centered product loss.
-/

namespace Agent4JetScalarProjection

open scoped BigOperators

/-- Unnormalized additive autocorrelation. -/
def correlation {G : Type*} [Fintype G] [Add G]
    (f : G → ℚ) (h : G) : ℚ :=
  ∑ x, f x * f (x + h)

/-- A product jet window has a product two-coordinate correlation. -/
theorem productCorrelation
    {G H : Type*} [Fintype G] [Fintype H] [Add G] [Add H]
    (f : G → ℚ) (g : H → ℚ) (u : G) (v : H) :
    correlation (fun p : G × H => f p.1 * g p.2) (u, v) =
      correlation f u * correlation g v := by
  simp only [correlation, Prod.fst_add, Prod.snd_add,
    Fintype.sum_prod_type]
  rw [Finset.sum_mul]
  apply Finset.sum_congr rfl
  intro x hx
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro y hy
  ring

/-- Scalar projection sums the forgotten jet coordinate. -/
def projectFirst {G H : Type*} [Fintype H]
    (ν : G × H → ℚ) (x : G) : ℚ :=
  ∑ y, ν (x, y)

/-- Projection of a product jet window multiplies its scalar factor by the
total mass in the forgotten coordinate. -/
theorem projectFirstProduct
    {G H : Type*} [Fintype H]
    (f : G → ℚ) (g : H → ℚ) (x : G) :
    projectFirst (fun p : G × H => f p.1 * g p.2) x =
      f x * ∑ y, g y := by
  simp only [projectFirst]
  rw [Finset.mul_sum]

/-- The projected product correlation has the square of the forgotten mass. -/
theorem projectedProductCorrelation
    {G H : Type*} [Fintype G] [Fintype H] [Add G]
    (f : G → ℚ) (g : H → ℚ) (u : G) :
    correlation
        (projectFirst (fun p : G × H => f p.1 * g p.2)) u =
      (∑ y, g y) ^ 2 * correlation f u := by
  simp only [projectFirstProduct, correlation]
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro x hx
  ring

/-- Closed form for the lower endpoint in value--slope coordinates. -/
theorem inverseLowerClosedForm
    (y z s : ℚ) (hy : y ≠ 0)
    (hU : -z / y + s * y / 2 ≠ 0) :
    1 / (-z / y + s * y / 2) =
      y / (-z + s * y ^ 2 / 2) := by
  field_simp
  ring

/-- Closed form for the upper endpoint in value--slope coordinates. -/
theorem inverseUpperClosedForm
    (y z s : ℚ) (hy : y ≠ 0)
    (hV : -z / y - s * y / 2 ≠ 0) :
    1 / (-z / y - s * y / 2) =
      y / (-z - s * y ^ 2 / 2) := by
  field_simp
  ring

/-- Closed form for the gap in value--slope coordinates. -/
theorem inverseGapClosedForm
    (y z s : ℚ) (hy : y ≠ 0)
    (hUV : (-z / y + s * y / 2) *
        (-z / y - s * y / 2) ≠ 0) :
    y / ((-z / y + s * y / 2) *
        (-z / y - s * y / 2)) =
      y ^ 3 / (z ^ 2 - s ^ 2 * y ^ 4 / 4) := by
  field_simp
  ring

/-- The endpoint difference reconstructed from the inverse is `s*d`. -/
theorem inverseEndpointDifference
    (y z s : ℚ) (hy : y ≠ 0)
    (hU : -z / y + s * y / 2 ≠ 0)
    (hV : -z / y - s * y / 2 ≠ 0) :
    1 / (-z / y - s * y / 2) -
        1 / (-z / y + s * y / 2) =
      s * (y / ((-z / y + s * y / 2) *
        (-z / y - s * y / 2))) := by
  let U : ℚ := -z / y + s * y / 2
  let V : ℚ := -z / y - s * y / 2
  change 1 / V - 1 / U = s * (y / (U * V))
  have hU' : U ≠ 0 := by
    exact hU
  have hV' : V ≠ 0 := by
    exact hV
  have hrecip : 1 / V - 1 / U = (U - V) / (U * V) := by
    field_simp [hU', hV']
    exact Or.inl (mul_comm U V)
  have hdiff : U - V = s * y := by
    dsimp [U, V]
    ring
  rw [hrecip, hdiff]
  ring

/-- The jet determinant in inverse coordinates is `-y*(U*V)^2`. -/
theorem determinantInInverseCoordinates
    (y U V : ℚ) (hU : U ≠ 0) (hV : V ≠ 0) :
    -(y / (U * V)) / ((1 / U) ^ 3 * (1 / V) ^ 3) =
      -y * (U * V) ^ 2 := by
  field_simp
  ring

/-- Exact factor lost by projecting a centered product correlation. -/
theorem centeredProductProjectionLoss (D V : ℚ) :
    D ^ 4 * V = D * (D ^ 3 * V) := by
  ring

/-- Centered shell variance of the explicit two-point scalar set. -/
theorem twoPointShellVariance (q : ℚ) (hq : q ≠ 0) :
    2 * (1 - 2 / q) ^ 2 + (q - 2) * (2 / q) ^ 2 =
      2 - 4 / q := by
  field_simp
  ring

/-- Projected and unprojected energies in the explicit product family. -/
theorem explicitProductProjectionLoss (D q : ℚ) :
    D ^ 4 * (2 - 4 / q) =
      D * (D ^ 3 * (2 - 4 / q)) := by
  ring

#print axioms inverseLowerClosedForm
#print axioms productCorrelation
#print axioms projectFirstProduct
#print axioms projectedProductCorrelation
#print axioms inverseUpperClosedForm
#print axioms inverseGapClosedForm
#print axioms inverseEndpointDifference
#print axioms determinantInInverseCoordinates
#print axioms centeredProductProjectionLoss
#print axioms twoPointShellVariance
#print axioms explicitProductProjectionLoss

end Agent4JetScalarProjection
