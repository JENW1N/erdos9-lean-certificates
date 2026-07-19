import Mathlib.Tactic

/-!
# Fail-closed arithmetic certificate for the reciprocal-conic source audit

The analytic decoupling theorem is cited in the companion Markdown audit.
This file certifies only the rational identities, range absorptions, numerical
exponents, and conditional occurrence normalizations used there.
-/

namespace SOL2LatestMathReciprocalConicAudit

theorem endpointConicSplit
    {A K x : ℚ} (hA : A ≠ 0) (hAK : A + K * x ≠ 0) :
    -x / (A * (A + K * x)) =
      -x / A ^ 2 + K * (x ^ 2 / (A ^ 2 * (A + K * x))) := by
  field_simp [hA, hAK]
  ring

theorem cd8FactorExpansion
    {F K R : ℚ} (hK : K ≠ 0) (hR : R ≠ 0) :
    (1 + 16 * F / K) * (1 + F ^ 7 / R) =
      1 + 16 * F / K + F ^ 7 / R + 16 * F ^ 8 / (K * R) := by
  field_simp [hK, hR]
  ring

theorem shallowAbsorptionIdentity (F K R : ℚ) :
    17 * (K * R * F ^ 4 + F ^ 8) -
        (K * R + 16 * F * R + K * F ^ 7 + 16 * F ^ 8) =
      K * R * (F ^ 4 - 1) +
        16 * F * R * (K * F ^ 3 - 1) +
        F ^ 7 * (F - K) := by
  ring

theorem shallowAbsorption
    {F K R : ℚ}
    (hF : 8 ≤ F) (hK : 8 ≤ K) (hKF : K ≤ F) (hR : 0 < R) :
    (1 + 16 * F / K) * (1 + F ^ 7 / R) ≤
      17 * (F ^ 4 + F ^ 8 / (K * R)) := by
  have hKpos : 0 < K := by linarith
  have hKRpos : 0 < K * R := mul_pos hKpos hR
  have hF1 : 1 ≤ F := by linarith
  have hK1 : 1 ≤ K := by linarith
  have hF3 : 1 ≤ F ^ 3 := one_le_pow₀ hF1
  have hF4 : 1 ≤ F ^ 4 := one_le_pow₀ hF1
  have hKF3 : 1 ≤ K * F ^ 3 := by
    nlinarith [mul_nonneg (sub_nonneg.mpr hK1) (sub_nonneg.mpr hF3)]
  have h1 : 0 ≤ K * R * (F ^ 4 - 1) :=
    mul_nonneg (mul_nonneg (le_of_lt hKpos) (le_of_lt hR))
      (sub_nonneg.mpr hF4)
  have h2 : 0 ≤ 16 * F * R * (K * F ^ 3 - 1) := by
    exact mul_nonneg (by positivity) (sub_nonneg.mpr hKF3)
  have h3 : 0 ≤ F ^ 7 * (F - K) :=
    mul_nonneg (by positivity) (sub_nonneg.mpr hKF)
  have hbase :
      K * R + 16 * F * R + K * F ^ 7 + 16 * F ^ 8 ≤
        17 * (K * R * F ^ 4 + F ^ 8) := by
    nlinarith [shallowAbsorptionIdentity F K R]
  have hleft :
      (K * R) * ((1 + 16 * F / K) * (1 + F ^ 7 / R)) =
        K * R + 16 * F * R + K * F ^ 7 + 16 * F ^ 8 := by
    field_simp [hKpos.ne', hR.ne']
    ring
  have hright :
      (K * R) * (17 * (F ^ 4 + F ^ 8 / (K * R))) =
        17 * (K * R * F ^ 4 + F ^ 8) := by
    field_simp [hKpos.ne', hR.ne']
    ring
  apply (mul_le_mul_left hKRpos).mp
  rw [hleft, hright]
  exact hbase

theorem wcd4HighAbsorption
    {F : ℚ} (hF : 2 ≤ F) :
    (1 + F) ^ 2 ≤ (9 / 4 : ℚ) * F ^ 2 := by
  have hA : 0 ≤ F - 2 := sub_nonneg.mpr hF
  have hB : 0 ≤ 5 * F + 2 := by linarith
  have hp : 0 ≤ (F - 2) * (5 * F + 2) := mul_nonneg hA hB
  nlinarith

theorem terminalConicScale
    {F : ℚ} (hF : F ≠ 0) :
    F ^ 7 / F ^ 2 = F ^ 5 := by
  field_simp [hF]
  ring

theorem highBandFailureRatio
    {F : ℚ} (hF : F ≠ 0) :
    F ^ 5 / (F ^ 4 + F ^ 8 / (8 * F ^ 4)) = 8 * F / 9 := by
  field_simp [hF]
  ring

theorem shellLossRatio
    {F K : ℚ} (hK : K ≠ 0) :
    (16 * F ^ 14 / K) / (K * F ^ 12) = 16 * F ^ 2 / K ^ 2 := by
  by_cases hF : F = 0
  · simp [hF]
  · field_simp [hK, hF]
    ring

theorem r16NumericalExponents :
    (16 - 16 / 2 - 1 : ℚ) = 7 ∧
    (16 / 2 - 16 / 2 : ℚ) = 0 ∧
    (17 + 6 / (1 / 2) : ℚ) = 29 := by
  norm_num

theorem levelThreeChartNormalization
    {F E₁ E₂ E₃ N₃ : ℚ}
    (hN₃ : 16 * E₁ ^ 4 * E₂ ^ 2 * E₃ * N₃ = F ^ 8) :
    F ^ 24 =
      4096 * E₁ ^ 12 * E₂ ^ 6 * E₃ ^ 3 * N₃ ^ 3 := by
  calc
    F ^ 24 = (F ^ 8) ^ 3 := by ring
    _ = (16 * E₁ ^ 4 * E₂ ^ 2 * E₃ * N₃) ^ 3 := by rw [hN₃]
    _ = 4096 * E₁ ^ 12 * E₂ ^ 6 * E₃ ^ 3 * N₃ ^ 3 := by ring

theorem levelThreeDensityNormalization
    {F E₁ E₂ E₃ N₃ : ℚ}
    (hN₃ : 16 * E₁ ^ 4 * E₂ ^ 2 * E₃ * N₃ = F ^ 8) :
    F ^ 16 =
      256 * E₁ ^ 8 * E₂ ^ 4 * E₃ ^ 2 * N₃ ^ 2 := by
  calc
    F ^ 16 = (F ^ 8) ^ 2 := by ring
    _ = (16 * E₁ ^ 4 * E₂ ^ 2 * E₃ * N₃) ^ 2 := by rw [hN₃]
    _ = 256 * E₁ ^ 8 * E₂ ^ 4 * E₃ ^ 2 * N₃ ^ 2 := by ring

theorem levelThreeUniformityCounterexample :
    (88 : ℚ) ^ 2 / 4 = 1936 ∧
    (88 : ℚ) ^ 2 / 8 = 968 ∧
    (1920 : ℚ) ≠ 1936 ∧
    (944 : ℚ) ≠ 968 := by
  norm_num

#print axioms endpointConicSplit
#print axioms cd8FactorExpansion
#print axioms shallowAbsorptionIdentity
#print axioms shallowAbsorption
#print axioms wcd4HighAbsorption
#print axioms terminalConicScale
#print axioms highBandFailureRatio
#print axioms shellLossRatio
#print axioms r16NumericalExponents
#print axioms levelThreeChartNormalization
#print axioms levelThreeDensityNormalization
#print axioms levelThreeUniformityCounterexample

end SOL2LatestMathReciprocalConicAudit
