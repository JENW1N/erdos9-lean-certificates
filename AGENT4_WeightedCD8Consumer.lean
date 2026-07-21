import Mathlib.Tactic

/-!
# Arithmetic for the weighted CD4/CD8 endpoint consumers

The analytic decoupling input is stated in the companion report.  This file
checks the rational expansions, the shallow-range constants, the deep-range
loss, and the terminal-scale threshold.
-/

namespace WeightedCD8Consumer

/-- Expansion after the exact eight-endpoint scalar-fiber detector. -/
theorem cd4FactorExpansion
    (F K R : ℚ) (hK : K ≠ 0) (hR : R ≠ 0) :
    (1 + 8 * F / K) * (1 + F ^ 3 / R) =
      1 + 8 * F / K + F ^ 3 / R + 8 * F ^ 4 / (K * R) := by
  field_simp [hK, hR]
  ring

/-- Expansion after the exact sixteen-endpoint scalar-fiber detector. -/
theorem cd8FactorExpansion
    (F K R : ℚ) (hK : K ≠ 0) (hR : R ≠ 0) :
    (1 + 16 * F / K) * (1 + F ^ 7 / R) =
      1 + 16 * F / K + F ^ 7 / R + 16 * F ^ 8 / (K * R) := by
  field_simp [hK, hR]
  ring

/-- Expansion for the twelfth-moment route followed by the supremum fourth power. -/
theorem cd6ToCD8FactorExpansion
    (F K R : ℚ) (hK : K ≠ 0) (hR : R ≠ 0) :
    F ^ 2 * (1 + 12 * F / K) * (1 + F ^ 5 / R) =
      F ^ 2 + 12 * F ^ 3 / K + F ^ 7 / R +
        12 * F ^ 8 / (K * R) := by
  field_simp [hK, hR]
  ring

/-- At the largest admissible conic scale R0 = F², the r = 16
joint curvature term is F⁵. -/
theorem deepScaleCurvature16 (F : ℚ) (hF : F ≠ 0) :
    F ^ 7 / F ^ 2 = F ^ 5 := by
  field_simp [hF]
  ring

/-- At the largest admissible conic scale R0 = F², the r = 12
joint curvature term is F³. -/
theorem deepScaleCurvature12 (F : ℚ) (hF : F ≠ 0) :
    F ^ 5 / F ^ 2 = F ^ 3 := by
  field_simp [hF]
  ring

/-- Exact terminal-scale ratio R/F². -/
theorem terminalScaleRatio
    (Q K s H V : ℚ)
    (hK : K ≠ 0) (hs : s ≠ 0) (hH : H ≠ 0) (hV : V ≠ 0) :
    (Q / (16 * V * s * K)) / (H / K) ^ 2 =
      Q * K / (16 * V * s * H ^ 2) := by
  field_simp [hK, hs, hH, hV]
  ring

/-- The diagonal endpoint target conversion for a level-three occurrence family. -/
theorem levelThreeDiagonalNormalization
    (F E₁ E₂ E₃ N₃ : ℚ)
    (hE₁ : E₁ ≠ 0) (hE₂ : E₂ ≠ 0) (hE₃ : E₃ ≠ 0)
    (hN : N₃ = F ^ 8 / (E₁ ^ 4 * E₂ ^ 2 * E₃)) :
    F ^ 24 =
      E₁ ^ 12 * E₂ ^ 6 * E₃ ^ 3 * N₃ ^ 3 := by
  rw [hN]
  have hne : (E₁ ^ 4 * E₂ ^ 2 * E₃) ^ 3 ≠ 0 :=
    pow_ne_zero 3 (mul_ne_zero (mul_ne_zero (pow_ne_zero 4 hE₁) (pow_ne_zero 2 hE₂)) hE₃)
  rw [div_pow, ← mul_div_assoc, eq_div_iff hne]
  ring

/-- The density endpoint target conversion. -/
theorem levelThreeDensityNormalization
    (F E₁ E₂ E₃ T N₃ : ℚ)
    (hE₁ : E₁ ≠ 0) (hE₂ : E₂ ≠ 0) (hE₃ : E₃ ≠ 0)
    (hT : T ≠ 0)
    (hN : N₃ = F ^ 8 / (E₁ ^ 4 * E₂ ^ 2 * E₃)) :
    F ^ 16 / (E₁ * E₂ * E₃ * T) =
      E₁ ^ 7 * E₂ ^ 3 * E₃ * (N₃ ^ 2 / T) := by
  rw [hN]
  field_simp [hE₁, hE₂, hE₃, hT]
  ring

/-- Exact squared diagonal conversion with the four chart factor in (6.27). -/
theorem levelThreeExactDiagonalSquared
    (F E₁ E₂ E₃ N₃ : ℚ)
    (hE₁ : E₁ ≠ 0) (hE₂ : E₂ ≠ 0) (hE₃ : E₃ ≠ 0)
    (hN : N₃ = F ^ 8 / (16 * E₁ ^ 4 * E₂ ^ 2 * E₃)) :
    F ^ 24 =
      4096 * E₁ ^ 12 * E₂ ^ 6 * E₃ ^ 3 * N₃ ^ 3 := by
  rw [hN]
  have hne : ((16 : ℚ) * E₁ ^ 4 * E₂ ^ 2 * E₃) ^ 3 ≠ 0 :=
    pow_ne_zero 3
      (mul_ne_zero
        (mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero 4 hE₁)) (pow_ne_zero 2 hE₂)) hE₃)
  rw [div_pow, ← mul_div_assoc, eq_div_iff hne]
  ring

/-- Exact second-term conversion with the four chart factor in (6.27). -/
theorem levelThreeExactDensity
    (F E₁ E₂ E₃ T N₃ : ℚ)
    (hE₁ : E₁ ≠ 0) (hE₂ : E₂ ≠ 0) (hE₃ : E₃ ≠ 0)
    (hT : T ≠ 0)
    (hN : N₃ = F ^ 8 / (16 * E₁ ^ 4 * E₂ ^ 2 * E₃)) :
    F ^ 16 / (E₁ * E₂ * E₃ * T) =
      256 * E₁ ^ 7 * E₂ ^ 3 * E₃ * (N₃ ^ 2 / T) := by
  rw [hN]
  field_simp [hE₁, hE₂, hE₃, hT]
  ring

#print axioms cd4FactorExpansion
#print axioms cd8FactorExpansion
#print axioms cd6ToCD8FactorExpansion
#print axioms deepScaleCurvature16
#print axioms deepScaleCurvature12
#print axioms terminalScaleRatio
#print axioms levelThreeDiagonalNormalization
#print axioms levelThreeDensityNormalization
#print axioms levelThreeExactDiagonalSquared
#print axioms levelThreeExactDensity

end WeightedCD8Consumer
