import Mathlib.Tactic

/-!
# Exact scalar-projection loss for the cross-parameter jet

The value--slope jet `(m, m_a / 2)` has a unit Jacobian on odd dyadic
points.  The endpoint occurrence problem nevertheless keeps only the value
coordinate.  This file certifies the algebraic core of the resulting sharp
factor: a product family with `D` identical centered fibres has projected
variance `D^4 V`, full two-coordinate variance `D^3 V`, and therefore exact
ratio `D`.
-/

namespace Agent4CrossDDecouplingObstruction

open scoped BigOperators

/-- The inverse difference attached to an oriented endpoint edge. -/
def endpointM (a d s : ℚ) : ℚ :=
  d / (a * (a + s * d))

/-- Centered variance over a finite set, with a supplied center. -/
def centeredVariance {α : Type*} [DecidableEq α]
    (Λ : Finset α) (C : α → ℚ) (mean : ℚ) : ℚ :=
  ∑ x in Λ, (C x - mean) ^ 2

/-- Multiplying every correlation and its center by `D^2` multiplies the
centered variance by `D^4`. -/
theorem projectedVarianceScale {α : Type*} [DecidableEq α]
    (Λ : Finset α) (C : α → ℚ) (mean D : ℚ) :
    centeredVariance Λ (fun x => D ^ 2 * C x) (D ^ 2 * mean) =
      D ^ 4 * centeredVariance Λ C mean := by
  simp only [centeredVariance]
  calc
    ∑ x in Λ, (D ^ 2 * C x - D ^ 2 * mean) ^ 2 =
        ∑ x in Λ, D ^ 4 * (C x - mean) ^ 2 := by
          apply Finset.sum_congr rfl
          intro x hx
          ring
    _ = D ^ 4 * ∑ x in Λ, (C x - mean) ^ 2 := by
          rw [Finset.mul_sum]

/-- The full two-coordinate variance of `|B|=D` identical fibres is
`D^3` times the base variance. -/
theorem fullVarianceScale {α β : Type*} [DecidableEq α] [DecidableEq β]
    (Λ : Finset α) (B : Finset β) (C : α → ℚ) (mean D : ℚ)
    (hB : (B.card : ℚ) = D) :
    (∑ _b in B, centeredVariance Λ (fun x => D * C x) (D * mean)) =
      D ^ 3 * centeredVariance Λ C mean := by
  have hfibre :
      centeredVariance Λ (fun x => D * C x) (D * mean) =
        D ^ 2 * centeredVariance Λ C mean := by
    simp only [centeredVariance]
    calc
      ∑ x in Λ, (D * C x - D * mean) ^ 2 =
          ∑ x in Λ, D ^ 2 * (C x - mean) ^ 2 := by
            apply Finset.sum_congr rfl
            intro x hx
            ring
      _ = D ^ 2 * ∑ x in Λ, (C x - mean) ^ 2 := by
            rw [Finset.mul_sum]
  rw [hfibre]
  simp only [Finset.sum_const, nsmul_eq_mul]
  rw [hB]
  ring

/-- Sharpness of Cauchy in the forgotten coordinate: the projected
variance equals `D` times the full two-coordinate variance. -/
theorem exactForgottenCoordinateFactor {α β : Type*}
    [DecidableEq α] [DecidableEq β]
    (Λ : Finset α) (B : Finset β) (C : α → ℚ) (mean D : ℚ)
    (hB : (B.card : ℚ) = D) :
    centeredVariance Λ (fun x => D ^ 2 * C x) (D ^ 2 * mean) =
      D * (∑ _b in B,
        centeredVariance Λ (fun x => D * C x) (D * mean)) := by
  rw [projectedVarianceScale, fullVarianceScale Λ B C mean D hB]
  ring

/-- The explicit two-point shell variance used in the product family. -/
theorem explicitTwoPointShellVariance (q : ℚ) (hq : q ≠ 0) :
    2 * (1 - 2 / q) ^ 2 + (q - 2) * (2 / q) ^ 2 = 2 - 4 / q := by
  field_simp
  ring

/-- The explicit two-point shell variance is strictly positive for `q>2`. -/
theorem explicitTwoPointShellVariancePositive (q : ℚ) (hq : 2 < q) :
    0 < 2 - 4 / q := by
  have hq0 : 0 < q := lt_trans (by norm_num) hq
  have hdiv : 4 / q < 2 := by
    apply (div_lt_iff₀ hq0).2
    linarith
  linarith

/-- A fully numerical centered witness: q=D=8 gives base variance
3/2, full jet variance 768, and projected variance 6144. -/
theorem concreteProjectionWitness :
    (2 - 4 / (8 : ℚ) = 3 / 2) ∧
    ((8 : ℚ) ^ 3 * (2 - 4 / 8) = 768) ∧
    ((8 : ℚ) ^ 4 * (2 - 4 / 8) = 6144) ∧
    ((6144 : ℚ) = 8 * 768) := by
  norm_num

/-- Reversing an oriented endpoint edge negates its inverse difference. -/
theorem endpointReversal (a d s : ℚ)
    (ha : a ≠ 0) (hB : a + s * d ≠ 0) :
    endpointM (a + s * d) (-d) s = -endpointM a d s := by
  simp only [endpointM]
  rw [show a + s * d + s * -d = a by ring]
  rw [mul_comm (a + s * d) a]
  ring

#print axioms projectedVarianceScale
#print axioms fullVarianceScale
#print axioms exactForgottenCoordinateFactor
#print axioms explicitTwoPointShellVariance
#print axioms explicitTwoPointShellVariancePositive
#print axioms concreteProjectionWitness
#print axioms endpointReversal

end Agent4CrossDDecouplingObstruction
