import Mathlib.Tactic

/-!
# Full cross-d Postnikov algebra

Algebraic certificates for `AGENT4_POSTNIKOV_CROSS_D.md`.
-/

namespace Agent4PostnikovCrossD

/-- Rationalization of one cross-parameter square-root direction. -/
theorem crossDRootDifference
    (f P u d e gd ge : ℚ)
    (hP : P ≠ 0) (hu : u ≠ 0) (hsum : gd + ge ≠ 0)
    (hgd : gd ^ 2 = f ^ 2 + 2 * P * d / u)
    (hge : ge ^ 2 = f ^ 2 + 2 * P * e / u) :
    (gd - ge) / P = 2 * (d - e) / (u * (gd + ge)) := by
  have hsquare : (gd - ge) * (gd + ge) = 2 * P * (d - e) / u := by
    rw [show (gd - ge) * (gd + ge) = gd ^ 2 - ge ^ 2 by ring]
    rw [hgd, hge]
    ring
  field_simp [hP, hu, hsum] at hsquare ⊢
  nlinarith

/-- The complete deep-`S₁` chart identity for the second power sum. -/
theorem deepSecondPowerSum
    (z x y h : ℤ) :
    (z - x) ^ 2 + (z - y) ^ 2 - z ^ 2 - (z - x - y - h) ^ 2 =
      -2 * x * y + 2 * h * (z - x - y) - h ^ 2 := by
  ring

/-- On the central shell `h=0`, the product difference is exactly `xy`. -/
theorem centralProductDifference (z x y : ℤ) :
    (z - x) * (z - y) - z * (z - x - y) = x * y := by
  ring

/-- Cross-multiplied two-stage rationalization of the balanced root sum.
This is equation (3.12) before division by its three unit factors. -/
theorem balancedRootFactorization
    (f lambda d₁ d₂ d₃ d₄ g₁ g₂ g₃ g₄ : ℚ)
    (hsum : d₁ + d₂ = d₃ + d₄)
    (h₁ : g₁ ^ 2 = f ^ 2 + lambda * d₁)
    (h₂ : g₂ ^ 2 = f ^ 2 + lambda * d₂)
    (h₃ : g₃ ^ 2 = f ^ 2 + lambda * d₃)
    (h₄ : g₄ ^ 2 = f ^ 2 + lambda * d₄) :
    ((g₁ + g₂) - (g₃ + g₄)) *
        ((g₁ + g₂) + (g₃ + g₄)) *
        (g₁ * g₂ + g₃ * g₄) =
      2 * lambda ^ 2 * (d₁ * d₂ - d₃ * d₄) := by
  have hsumSquares :
      g₁ ^ 2 + g₂ ^ 2 = g₃ ^ 2 + g₄ ^ 2 := by
    rw [h₁, h₂, h₃, h₄]
    linear_combination lambda * hsum
  have hprodSquares :
      (g₁ * g₂) ^ 2 - (g₃ * g₄) ^ 2 =
        lambda ^ 2 * (d₁ * d₂ - d₃ * d₄) := by
    rw [mul_pow, mul_pow, h₁, h₂, h₃, h₄]
    nlinarith [hsum]
  have hzero :
      g₁ ^ 2 + g₂ ^ 2 - g₃ ^ 2 - g₄ ^ 2 = 0 := by
    linarith [hsumSquares]
  calc
    ((g₁ + g₂) - (g₃ + g₄)) *
        ((g₁ + g₂) + (g₃ + g₄)) *
        (g₁ * g₂ + g₃ * g₄) =
      2 * (g₁ * g₂ - g₃ * g₄) *
        (g₁ * g₂ + g₃ * g₄) := by
          rw [show
            ((g₁ + g₂) - (g₃ + g₄)) *
                ((g₁ + g₂) + (g₃ + g₄)) =
              (g₁ ^ 2 + g₂ ^ 2 - g₃ ^ 2 - g₄ ^ 2) +
                2 * (g₁ * g₂ - g₃ * g₄) by ring]
          rw [hzero]
          ring
    _ = 2 * ((g₁ * g₂) ^ 2 - (g₃ * g₄) ^ 2) := by ring
    _ = 2 * lambda ^ 2 * (d₁ * d₂ - d₃ * d₄) := by
      rw [hprodSquares]
      ring

/-- Scaling the input by `(8,2)` and the two gradient outputs by `(2,8)`
preserves the Hessian determinant exactly. -/
theorem normalizedGradientDeterminant
    (uu ud dd : ℚ) :
    (4 * uu) * (dd / 4) - ud ^ 2 = uu * dd - ud ^ 2 := by
  ring

/-- The fourth entry of a balanced additive quadruple is unique. -/
theorem balancedFourthUnique
    {G : Type*} [AddCommGroup G] (y₁ y₂ y₃ y₄ : G) :
    y₁ + y₂ = y₃ + y₄ ↔ y₄ = y₁ + y₂ - y₃ := by
  constructor <;> intro h
  · rw [eq_sub_iff_add_eq]
    simpa [add_comm, add_left_comm, add_assoc] using h.symm
  · rw [h]
    abel

/-- A unit mixed term forces a unit determinant whenever the diagonal
product is even. -/
theorem oddHessianDeterminant
    (diag mixed : ℤ) (hdiag : Even diag) (hmixed : Odd mixed) :
    Odd (diag - mixed ^ 2) := by
  exact hdiag.sub_odd (hmixed.pow)

#print axioms crossDRootDifference
#print axioms deepSecondPowerSum
#print axioms centralProductDifference
#print axioms balancedRootFactorization
#print axioms normalizedGradientDeterminant
#print axioms balancedFourthUnique
#print axioms oddHessianDeterminant

end Agent4PostnikovCrossD
