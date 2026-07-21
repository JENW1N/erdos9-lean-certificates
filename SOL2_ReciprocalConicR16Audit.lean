import Mathlib.Tactic

/-!
# Reciprocal-conic sixteenth-moment arithmetic

This file certifies the algebraic and exponent-conversion statements used in
the SOL2 audit of the `r = 16`, decoupling-`q = 2` extension.  The analytic
decoupling theorem is cited separately; no analytic inequality is encoded as
an axiom here.
-/

namespace SOL2ReciprocalConicR16Audit

/-- The reciprocal endpoint is an affine coordinate plus the conic height. -/
theorem endpointConicSplit
    {A K x : ℚ} (hA : A ≠ 0) (hAK : A + K * x ≠ 0) :
    -x / (A * (A + K * x)) =
      -x / A ^ 2 + K * (x ^ 2 / (A ^ 2 * (A + K * x))) := by
  field_simp [hA, hAK]
  ring

/-- Exact factor produced by the sixteen-endpoint horizontal detector. -/
theorem cd8FactorExpansion
    {F K R : ℚ} (hK : K ≠ 0) (hR : R ≠ 0) :
    (1 + 16 * F / K) * (1 + F ^ 7 / R) =
      1 + 16 * F / K + F ^ 7 / R + 16 * F ^ 8 / (K * R) := by
  field_simp [hK, hR]
  ring

/-- Denominator-cleared form of the shallow-band absorption. -/
theorem shallowAbsorptionIdentity (F K R : ℚ) :
    17 * (K * R * F ^ 4 + F ^ 8) -
        (K * R + 16 * F * R + K * F ^ 7 + 16 * F ^ 8) =
      K * R * (F ^ 4 - 1) +
        16 * F * R * (K * F ^ 3 - 1) +
        F ^ 7 * (F - K) := by
  ring

/-- The exact coefficient `17` in the valid band `8 ≤ K ≤ F`. -/
theorem shallowAbsorption
    {F K R : ℚ}
    (hF : 8 ≤ F) (hK : 8 ≤ K) (hKF : K ≤ F) (hR : 0 < R) :
    (1 + 16 * F / K) * (1 + F ^ 7 / R) ≤
      17 * (F ^ 4 + F ^ 8 / (K * R)) := by
  have hKpos : 0 < K := lt_of_lt_of_le (by norm_num) hK
  have hFpos : 0 < F := lt_of_lt_of_le (by norm_num) hF
  have hKRpos : 0 < K * R := mul_pos hKpos hR
  have hF1 : (1 : ℚ) ≤ F := le_trans (by norm_num) hF
  have hF4 : (1 : ℚ) ≤ F ^ 4 := by nlinarith [sq_nonneg (F ^ 2 - 1)]
  have hKF3 : (1 : ℚ) ≤ K * F ^ 3 := by
    have hF3 : (1 : ℚ) ≤ F ^ 3 := by nlinarith [sq_nonneg (F - 1), sq_nonneg F]
    nlinarith
  have h1 : 0 ≤ K * R * (F ^ 4 - 1) :=
    mul_nonneg (le_of_lt hKRpos) (sub_nonneg.mpr hF4)
  have h2 : 0 ≤ 16 * F * R * (K * F ^ 3 - 1) :=
    mul_nonneg (mul_nonneg (mul_nonneg (by norm_num) hFpos.le) hR.le)
      (sub_nonneg.mpr hKF3)
  have h3 : 0 ≤ F ^ 7 * (F - K) :=
    mul_nonneg (pow_nonneg hFpos.le 7) (sub_nonneg.mpr hKF)
  have hnum : 0 ≤ K * R * (F ^ 4 - 1) + 16 * F * R * (K * F ^ 3 - 1) +
      F ^ 7 * (F - K) := by linarith
  -- Clearing both positive denominators preserves the inequality.
  have key :
      17 * (F ^ 4 + F ^ 8 / (K * R)) - (1 + 16 * F / K) * (1 + F ^ 7 / R) =
        (K * R * (F ^ 4 - 1) + 16 * F * R * (K * F ^ 3 - 1) +
          F ^ 7 * (F - K)) / (K * R) := by
    field_simp
    ring
  have hdiff :
      0 ≤ 17 * (F ^ 4 + F ^ 8 / (K * R)) - (1 + 16 * F / K) * (1 + F ^ 7 / R) := by
    rw [key]
    exact div_nonneg hnum hKRpos.le
  linarith

/-- At the largest scale allowed by `beta ≥ 1/2`, the curvature term is
`F^5`, not `F^4`. -/
theorem terminalConicScale
    {F : ℚ} (hF : F ≠ 0) : F ^ 7 / F ^ 2 = F ^ 5 := by
  field_simp [hF]
  ring

/-- With `K = 8` and a much deeper modulus `R = F^4`, the ratio between
the inherited `F^5` term and the desired diagonal coefficient grows exactly
as `8F/9`.  This is the explicit high-band failure coordinate. -/
theorem highBandFailureRatio
    {F : ℚ} (hF : F ≠ 0) :
    F ^ 5 / (F ^ 4 + F ^ 8 / (8 * F ^ 4)) = 8 * F / 9 := by
  field_simp [hF]
  ring

/-- Exact physical terminal-conductor ratio. -/
theorem terminalConductorRatio
    {Q K V s H : ℚ}
    (hK : K ≠ 0) (hV : V ≠ 0) (hs : s ≠ 0) (hH : H ≠ 0) :
    (Q / (16 * V * s * K)) / (H / K) ^ 2 =
      Q * K / (16 * V * s * H ^ 2) := by
  field_simp [hK, hV, hs, hH]
  ring

/-- Squared form of the level-three diagonal normalization.  The hypothesis
is intentionally explicit: it is valid only after the actual shell census
has established the displayed formula for `N₃`, and the shell cardinalities
`E₁`, `E₂`, `E₃` appearing as divisors are nonzero. -/
theorem levelThreeDiagonalNormalization
    {F E₁ E₂ E₃ N₃ : ℚ}
    (hE₁ : E₁ ≠ 0) (hE₂ : E₂ ≠ 0) (hE₃ : E₃ ≠ 0)
    (hN₃ : N₃ = F ^ 8 / (E₁ ^ 4 * E₂ ^ 2 * E₃)) :
    F ^ 24 = E₁ ^ 12 * E₂ ^ 6 * E₃ ^ 3 * N₃ ^ 3 := by
  rw [hN₃]
  field_simp
  ring

/-- Exact density-term normalization, again conditional on the actual shell
cardinality identity rather than inferred from the shell definition. -/
theorem levelThreeDensityNormalization
    {F E₁ E₂ E₃ T N₃ : ℚ}
    (hE₁ : E₁ ≠ 0) (hE₂ : E₂ ≠ 0) (hE₃ : E₃ ≠ 0)
    (hT : T ≠ 0)
    (hN₃ : N₃ = F ^ 8 / (E₁ ^ 4 * E₂ ^ 2 * E₃)) :
    F ^ 16 / (E₁ * E₂ * E₃ * T) =
      E₁ ^ 7 * E₂ ^ 3 * E₃ * (N₃ ^ 2 / T) := by
  rw [hN₃]
  field_simp [hE₁, hE₂, hE₃, hT]
  ring

/-- Exact numerical exponent gaps in the high band: two powers at fixed
`K`, and one power when `K` has the same exponent as `F`. -/
theorem highBandExponentGaps : (14 : ℚ) - 12 = 2 ∧ (13 : ℚ) - 12 = 1 := by
  norm_num

#print axioms endpointConicSplit
#print axioms cd8FactorExpansion
#print axioms shallowAbsorptionIdentity
#print axioms shallowAbsorption
#print axioms terminalConicScale
#print axioms highBandFailureRatio
#print axioms terminalConductorRatio
#print axioms levelThreeDiagonalNormalization
#print axioms levelThreeDensityNormalization
#print axioms highBandExponentGaps

end SOL2ReciprocalConicR16Audit
