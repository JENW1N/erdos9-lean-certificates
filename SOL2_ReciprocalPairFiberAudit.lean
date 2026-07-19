import Mathlib.Tactic

/-!
# Reciprocal pair-fibre algebra

Polynomial certificates for the cross-multiplication identity, the exceptional
`K = 2` antidiagonal family, and the regular dyadic conic reduction.
-/

namespace SOL2ReciprocalPairFiberAudit

/-- The numerator obtained by cross-multiplying two reciprocal pair sums. -/
def crossNumerator (A K s p T Q : ℤ) : ℤ :=
  A ^ 2 * (s - T) + 2 * A * K * (p - Q) + K ^ 2 * (p * T - Q * s)

/-- Direct cross multiplication of the two symmetric reciprocal sums. -/
theorem crossMultiplicationIdentity (A K s p T Q : ℤ) :
    (A * s + 2 * K * p) * (A ^ 2 + A * K * T + K ^ 2 * Q) -
        (A * T + 2 * K * Q) * (A ^ 2 + A * K * s + K ^ 2 * p) =
      A * crossNumerator A K s p T Q := by
  simp only [crossNumerator]
  ring

/-- The cross numerator separates into sum and product differences. -/
theorem crossNumeratorRegroup (A K s p T Q : ℤ) :
    crossNumerator A K s p T Q =
      (A ^ 2 - K ^ 2 * Q) * (s - T) +
        K * (2 * A + K * T) * (p - Q) := by
  simp only [crossNumerator]
  ring

/-- Product completion for the fixed pair-fibre equation. -/
theorem fixedFiberProductIdentity (A K z x y : ℤ) :
    let U := A * (1 + z * A * K)
    let V := K * (2 + z * A * K)
    (V * x + U) * (V * y + U) - A ^ 2 =
      V * (V * x * y + U * (x + y) + z * A ^ 3) := by
  dsimp
  ring

/-! ## The exceptional `K = 2` family -/

def counterF (r : ℤ) : ℤ := 8 * r
def counterQ (r : ℤ) : ℤ := (counterF r) ^ 2
def counterA (r : ℤ) : ℤ := 8 * r ^ 2 - 8 * r + 1
def counterT (r : ℤ) : ℤ := 8 * r - 1

/-- The selected base point and antidiagonal add to one eighth of `q`. -/
theorem counterBaseAntidiagonal (r : ℤ) :
    counterA r + counterT r = 8 * r ^ 2 := by
  simp only [counterA, counterT]
  ring

/-- The family has an odd base point. -/
theorem counterBaseOdd (r : ℤ) : Odd (counterA r) := by
  refine ⟨4 * r ^ 2 - 4 * r, ?_⟩
  simp only [counterA]
  ring

/-- For `r >= 1`, all displayed length and base parameters are positive. -/
theorem counterParametersPositive {r : ℤ} (hr : 1 ≤ r) :
    0 < counterF r ∧ 0 < counterA r ∧ 0 < counterT r := by
  simp only [counterF, counterA, counterT]
  constructor
  · nlinarith
  constructor <;> nlinarith [sq_nonneg (r - 1)]

/-- With `K = 2`, the product-difference coefficient equals `q/2`. -/
theorem counterCoefficientTwice (r : ℤ) :
    2 * (2 * (2 * counterA r + 2 * counterT r)) = counterQ r := by
  simp only [counterA, counterT, counterQ, counterF]
  ring

/-- Every even product difference is killed modulo `q`. -/
theorem counterCoefficientCollapse (r j : ℤ) :
    2 * (2 * counterA r + 2 * counterT r) * (2 * j) =
      counterQ r * j := by
  simp only [counterA, counterT, counterQ, counterF]
  ring

/-- The complete cross numerator on the antidiagonal is a multiple of `q`. -/
theorem counterCrossNumeratorCollapse (r j : ℤ) :
    crossNumerator (counterA r) 2 (counterT r) (2 * j)
        (counterT r) 0 = counterQ r * j := by
  rw [crossNumeratorRegroup]
  simp only [sub_self, mul_zero, zero_add, sub_zero]
  exact counterCoefficientCollapse r j

/-! ## Regular conic and product normal forms -/

/-- Once `δα = C + δKT`, the divided pair equation is one conic. -/
theorem regularConicIdentity
    (C δ α K T t d₀ e : ℤ)
    (hα : δ * α = C + δ * K * T) :
    C * t + δ * (K * T * t - d₀ * e + K ^ 2 * t ^ 2 - e ^ 2) =
      δ * (t * (α + K ^ 2 * t) - e * (e + d₀)) := by
  calc
    C * t + δ * (K * T * t - d₀ * e + K ^ 2 * t ^ 2 - e ^ 2) =
        (C + δ * K * T) * t + δ * (K ^ 2 * t ^ 2 - e ^ 2 - d₀ * e) := by ring
    _ = δ * α * t + δ * (K ^ 2 * t ^ 2 - e ^ 2 - d₀ * e) := by rw [hα]
    _ = δ * (t * (α + K ^ 2 * t) - e * (e + d₀)) := by ring

/-- Square completion of the regular conic. -/
theorem regularConicSquareIdentity (α K t d₀ e : ℤ) :
    (2 * e + d₀) ^ 2 -
        (d₀ ^ 2 + 4 * α * t + 4 * K ^ 2 * t ^ 2) =
      4 * (e * (e + d₀) - t * (α + K ^ 2 * t)) := by
  ring

/-- Difference-of-squares product completion at modulus `4 K^2 R`. -/
theorem regularConicProductIdentity (α K t d₀ e : ℤ) :
    (α + 2 * K ^ 2 * t - K * (2 * e + d₀)) *
          (α + 2 * K ^ 2 * t + K * (2 * e + d₀)) -
        (α ^ 2 - K ^ 2 * d₀ ^ 2) =
      -4 * K ^ 2 * (e * (e + d₀) - t * (α + K ^ 2 * t)) := by
  ring

/-- The sharper antidiagonal factorization; its residual coefficient is `β`. -/
theorem regularAntidiagonalFactorization
    (α β K t d₀ e : ℤ) (hβ : α = β + K * d₀) :
    (e - K * t) * (e + d₀ + K * t) - β * t =
      e * (e + d₀) - t * (α + K ^ 2 * t) := by
  rw [hβ]
  ring

/-- In the reciprocal parametrization, the antidiagonal coefficient has
the odd-square numerator `(A + K v)^2`. -/
theorem antidiagonalCoefficientNumerator
    (A K u v δ α : ℤ)
    (hδ : 2 * δ = 2 * A + K * (u + v))
    (hα : δ * α =
      (A ^ 2 - K ^ 2 * (u * v)) + δ * K * (u + v)) :
    δ * (α - K * (u - v)) = (A + K * v) ^ 2 := by
  calc
    δ * (α - K * (u - v)) =
        δ * α - δ * K * (u - v) := by ring
    _ = (A ^ 2 - K ^ 2 * (u * v)) +
        δ * K * (u + v) - δ * K * (u - v) := by rw [hα]
    _ = A ^ 2 - K ^ 2 * (u * v) + (2 * δ) * K * v := by ring
    _ = A ^ 2 - K ^ 2 * (u * v) +
        (2 * A + K * (u + v)) * K * v := by rw [hδ]
    _ = (A + K * v) ^ 2 := by ring

#print axioms crossMultiplicationIdentity
#print axioms crossNumeratorRegroup
#print axioms fixedFiberProductIdentity
#print axioms counterCrossNumeratorCollapse
#print axioms regularConicIdentity
#print axioms regularConicSquareIdentity
#print axioms regularConicProductIdentity
#print axioms regularAntidiagonalFactorization
#print axioms antidiagonalCoefficientNumerator

end SOL2ReciprocalPairFiberAudit
