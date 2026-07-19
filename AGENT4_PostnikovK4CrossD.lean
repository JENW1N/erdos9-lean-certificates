import Mathlib.Tactic

/-!
# Agent 4: exact cross-parameter Postnikov algebra at k = 4

Algebraic certificates for the reciprocal stationary root, the dyadic
`2^(delta-1)` normalization, conductor descent between two normalized gap
parameters, and elimination of a balanced four-root stationary equation.
-/

namespace Agent4PostnikovK4CrossD

/-- If `R^2 = m + c^2 m^2`, the two stationary roots
`c*m ± R` have reciprocals `-c ± R/m`. -/
theorem stationaryRootReciprocal
    (m c R : ℚ) (hm : m ≠ 0) (hplus : c * m + R ≠ 0)
    (hR : R ^ 2 = m + c ^ 2 * m ^ 2) :
    1 / (c * m + R) = -c + R / m := by
  field_simp
  nlinarith

/-- The `2^(delta-1)`-normalized difference of two compatible square
roots rationalizes to a unit-scale cross-gap phase. -/
theorem normalizedRootDifference
    (u P d f g : ℚ)
    (hu : u ≠ 0) (hP : P ≠ 0) (hfg : f + g ≠ 0)
    (hsq : g ^ 2 - f ^ 2 = 2 * P * d / u) :
    (f - g) / P = -(2 * d) / (u * (f + g)) := by
  field_simp [hu, hP, hfg] at hsq ⊢
  linear_combination -hsq

/-- Changing the normalized odd gap from `d` to `e` introduces exactly
the deeper pair factor `2^lambda`; this is the algebraic conductor drop. -/
theorem crossParameterConductorDrop
    (Fa Fd Fe P L : ℚ) (hP : P ≠ 0) (hL : L ≠ 0) :
    (Fa - Fd) / P - (Fa - Fe) / P =
      L * ((Fe - Fd) / (P * L)) := by
  field_simp
  ring

/-- After the deeper conductor drop, the derivative of the cross-parameter
phase is again one normalized square-root difference. -/
theorem crossParameterDerivative
    (u P L eta f g : ℚ)
    (hu : u ≠ 0) (hP : P ≠ 0) (hL : L ≠ 0)
    (hfg : f + g ≠ 0)
    (hsq : g ^ 2 - f ^ 2 = 2 * P * L * eta / u) :
    (g - f) / (P * L) = (2 * eta) / (u * (f + g)) := by
  field_simp [hu, hP, hL, hfg] at hsq ⊢
  linear_combination hsq

/-- A common base phase cancels from the balanced fourth product. -/
theorem balancedFourPhase
    (Fa F1 F2 F3 F4 P : ℚ) (hP : P ≠ 0) :
    (Fa - F1) / P - (Fa - F2) / P +
        (Fa - F3) / P - (Fa - F4) / P =
      (-F1 + F2 - F3 + F4) / P := by
  field_simp
  ring

/-- If four selected roots satisfy the balanced signed equation, then
their squares satisfy the radical-elimination polynomial. -/
theorem balancedFourRootElimination
    (r1 r2 r3 r4 x1 x2 x3 x4 : ℚ)
    (h1 : r1 ^ 2 = x1) (h2 : r2 ^ 2 = x2)
    (h3 : r3 ^ 2 = x3) (h4 : r4 ^ 2 = x4)
    (hbal : r1 + r3 = r2 + r4) :
    (4 * (x1 * x3 + x2 * x4) -
        (x1 + x3 - x2 - x4) ^ 2) ^ 2 =
      64 * x1 * x2 * x3 * x4 := by
  subst x1
  subst x2
  subst x3
  subst x4
  have hr4 : r4 = r1 + r3 - r2 := by linarith
  rw [hr4]
  ring

/-- Translating both entries of the second pair by `2*h` leaves its
first power difference fixed and changes its second power difference by
the exact odd-slope term `4*h*(d3-d4)`. -/
theorem translatedSecondPowerSum
    (d1 d2 d3 d4 h : ℚ) :
    d1 ^ 2 - d2 ^ 2 + (d3 + 2 * h) ^ 2 - (d4 + 2 * h) ^ 2 =
      (d1 ^ 2 - d2 ^ 2 + d3 ^ 2 - d4 ^ 2) +
        4 * h * (d3 - d4) := by
  ring

/-- Exact rational identity behind the full four-root cross-parameter
isometry.  The four roots in each column undergo the same square shift,
while `q` is the fixed gap inside a column. -/
theorem fourRootCommonTranslationDifference
    (P beta q h k xh xk yh yk : ℚ)
    (hP : P ≠ 0)
    (hxh : xh + yh ≠ 0) (hxk : xk + yk ≠ 0)
    (hxx : xh + xk ≠ 0) (hyy : yh + yk ≠ 0)
    (hgap_h : xh ^ 2 - yh ^ 2 = beta * q)
    (hgap_k : xk ^ 2 - yk ^ 2 = beta * q)
    (hshift_x : xh ^ 2 - xk ^ 2 = 2 * beta * (h - k))
    (hshift_y : yh ^ 2 - yk ^ 2 = 2 * beta * (h - k)) :
    ((xh - yh) - (xk - yk)) / P =
      -(2 * beta ^ 2 * q * (h - k) * (xh + xk + yh + yk)) /
        (P * (xh + yh) * (xk + yk) * (xh + xk) * (yh + yk)) := by
  have hgap_h_mul : (xh - yh) * (xh + yh) = beta * q := by
    calc
      (xh - yh) * (xh + yh) = xh ^ 2 - yh ^ 2 := by ring
      _ = beta * q := hgap_h
  have hgap_k_mul : (xk - yk) * (xk + yk) = beta * q := by
    calc
      (xk - yk) * (xk + yk) = xk ^ 2 - yk ^ 2 := by ring
      _ = beta * q := hgap_k
  have hshift_x_mul : (xh - xk) * (xh + xk) = 2 * beta * (h - k) := by
    calc
      (xh - xk) * (xh + xk) = xh ^ 2 - xk ^ 2 := by ring
      _ = 2 * beta * (h - k) := hshift_x
  have hshift_y_mul : (yh - yk) * (yh + yk) = 2 * beta * (h - k) := by
    calc
      (yh - yk) * (yh + yk) = yh ^ 2 - yk ^ 2 := by ring
      _ = 2 * beta * (h - k) := hshift_y
  have hgap_difference :
      (xh - yh) - (xk - yk) =
        beta * q * ((xk + yk) - (xh + yh)) /
          ((xh + yh) * (xk + yk)) := by
    field_simp [hxh, hxk]
    linear_combination
      hgap_h_mul * (xk + yk) - hgap_k_mul * (xh + yh)
  have hsum_difference :
      (xk + yk) - (xh + yh) =
        -(2 * beta * (h - k) * (xh + xk + yh + yk)) /
          ((xh + xk) * (yh + yk)) := by
    field_simp [hxx, hyy]
    linear_combination
      -(yh + yk) * hshift_x_mul - (xh + xk) * hshift_y_mul
  rw [hgap_difference, hsum_difference]
  field_simp [hP, hxh, hxk, hxx, hyy]
  ring

/-- Probability Haar measure on the two Fourier variables, four factors
of `Q^(-1/2)`, and two orthogonality sums leave `Q^(-2)`. -/
theorem normalizedFourthMomentScalar
    (Q : ℚ) (hQ : Q ≠ 0) :
    (1 / Q ^ 2) * (1 / Q ^ 2) * Q ^ 2 = 1 / Q ^ 2 := by
  field_simp

/-- The factor-16 chart rescales the diagonal Hessian entries by 4
and 1/4 while leaving the mixed entry fixed, so its determinant is
exactly the determinant of the original cross-parameter Hessian. -/
theorem normalizedChartHessianDeterminant
    (a b c : ℚ) :
    (4 * a) * (c / 4) - b ^ 2 = a * c - b ^ 2 := by
  ring

/-- The primitive-shell fourth-moment constant is 1 + 16/2 = 9. -/
theorem k4EnergyConstant : (1 : ℚ) + 16 / 2 = 9 := by
  norm_num

/-- In an additive fourth collision, the fourth image is uniquely
determined by the first three. -/
theorem balancedFourthUnique
    {G : Type*} [AddCommGroup G] (y₁ y₂ y₃ y₄ : G) :
    y₁ - y₂ + y₃ - y₄ = 0 ↔ y₄ = y₁ - y₂ + y₃ := by
  constructor <;> intro h
  · rw [sub_eq_zero] at h
    exact h.symm
  · rw [h]
    abel

#print axioms stationaryRootReciprocal
#print axioms normalizedRootDifference
#print axioms crossParameterConductorDrop
#print axioms crossParameterDerivative
#print axioms balancedFourPhase
#print axioms balancedFourRootElimination
#print axioms translatedSecondPowerSum
#print axioms fourRootCommonTranslationDifference
#print axioms normalizedFourthMomentScalar
#print axioms normalizedChartHessianDeterminant
#print axioms k4EnergyConstant
#print axioms balancedFourthUnique

end Agent4PostnikovK4CrossD
