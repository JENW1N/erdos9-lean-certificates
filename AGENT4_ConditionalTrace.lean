import Mathlib.Tactic

/-!
# Agent 4: conditional-fiber renormalization and upper rows

Algebraic certificates for the conditional Möbius change and for the
parity-normalized fixed-upper-endpoint row.
-/

namespace Agent4ConditionalTrace

/-- Subtracting endpoint values at a fixed lower base cancels the apparent
quadratic denominator. -/
theorem conditionalEndpointDifference
    (c e e0 s : ℚ)
    (hc : c ≠ 0)
    (he : c + s * e ≠ 0)
    (he0 : c + s * e0 ≠ 0) :
    e / (c * (c + s * e)) - e0 / (c * (c + s * e0)) =
      (e - e0) / ((c + s * e) * (c + s * e0)) := by
  field_simp [hc, he, he0]
  ring

/-- The conditional base is the shifted upper endpoint. -/
theorem conditionalBaseIsUpperShift
    (c u s : ℚ) (hden : 1 - u * s * c ≠ 0) :
    c / (1 - u * s * c) =
      c + s * (u * c ^ 2 / (1 - u * s * c)) := by
  field_simp
  ring

/-- Exact renormalization of an endpoint value around the fixed unit. -/
theorem conditionalEndpointRenormalization
    (c u s R z : ℚ)
    (hden : 1 - u * s * c ≠ 0)
    (hc : c ≠ 0)
    (hupper :
      c / (1 - u * s * c) + (s * R) * z ≠ 0) :
    let B := c / (1 - u * s * c)
    let e0 := u * c ^ 2 / (1 - u * s * c)
    let e := e0 + R * z
    e / (c * (c + s * e)) =
      u + R * z / (B * (B + (s * R) * z)) := by
  dsimp
  have hbase :
      c + s * (u * c ^ 2 / (1 - u * s * c)) =
        c / (1 - u * s * c) := by
    symm
    exact conditionalBaseIsUpperShift c u s hden
  have hshift :
      c + s * (u * c ^ 2 / (1 - u * s * c) + R * z) =
        c / (1 - u * s * c) + (s * R) * z := by
    calc
      c + s * (u * c ^ 2 / (1 - u * s * c) + R * z) =
          (c + s * (u * c ^ 2 / (1 - u * s * c))) + (s * R) * z := by ring
      _ = c / (1 - u * s * c) + (s * R) * z := by rw [hbase]
  have hbase_ne :
      c + s * (u * c ^ 2 / (1 - u * s * c)) ≠ 0 := by
    rw [hbase]
    exact div_ne_zero hc hden
  have hfull :
      c + s * (u * c ^ 2 / (1 - u * s * c) + R * z) ≠ 0 := by
    rw [hshift]
    exact hupper
  have hsource :
      (u * c ^ 2 / (1 - u * s * c)) /
          (c * (c + s * (u * c ^ 2 / (1 - u * s * c)))) = u := by
    rw [hbase]
    field_simp [hc, hden]
    simp [pow_two]
  have hdiff := conditionalEndpointDifference
    c
    (u * c ^ 2 / (1 - u * s * c) + R * z)
    (u * c ^ 2 / (1 - u * s * c))
    s hc hfull hbase_ne
  calc
    (u * c ^ 2 / (1 - u * s * c) + R * z) /
        (c * (c + s * (u * c ^ 2 / (1 - u * s * c) + R * z))) =
      (u * c ^ 2 / (1 - u * s * c)) /
          (c * (c + s * (u * c ^ 2 / (1 - u * s * c)))) +
        ((u * c ^ 2 / (1 - u * s * c) + R * z) /
            (c * (c + s * (u * c ^ 2 / (1 - u * s * c) + R * z))) -
          (u * c ^ 2 / (1 - u * s * c)) /
            (c * (c + s * (u * c ^ 2 / (1 - u * s * c))))) := by ring
    _ = (u * c ^ 2 / (1 - u * s * c)) /
          (c * (c + s * (u * c ^ 2 / (1 - u * s * c)))) +
        R * z /
          ((c + s * (u * c ^ 2 / (1 - u * s * c) + R * z)) *
            (c + s * (u * c ^ 2 / (1 - u * s * c)))) := by
          rw [hdiff]
          ring
    _ = u + R * z /
          ((c + s * (u * c ^ 2 / (1 - u * s * c) + R * z)) *
            (c + s * (u * c ^ 2 / (1 - u * s * c)))) := by rw [hsource]
    _ = u + R * z /
          ((c / (1 - u * s * c)) *
            (c / (1 - u * s * c) + (s * R) * z)) := by
          rw [hshift, hbase]
          ring

/-- The conditional Möbius image preserves every difference valuation. -/
theorem conditionalBaseDifference
    (c d u s : ℚ)
    (hc : 1 - u * s * c ≠ 0)
    (hd : 1 - u * s * d ≠ 0) :
    c / (1 - u * s * c) - d / (1 - u * s * d) =
      (c - d) / ((1 - u * s * c) * (1 - u * s * d)) := by
  field_simp
  ring

/-- Difference factorization for the moving gap-window center. -/
theorem conditionalGapCenterDifference
    (c d u s : ℚ)
    (hc : 1 - u * s * c ≠ 0)
    (hd : 1 - u * s * d ≠ 0) :
    u * c ^ 2 / (1 - u * s * c) -
        u * d ^ 2 / (1 - u * s * d) =
      u * (c - d) * (c + d - u * s * c * d) /
        ((1 - u * s * c) * (1 - u * s * d)) := by
  field_simp
  ring

/-- Exact second difference of the Möbius lower bases. -/
theorem conditionalBaseSecondDifference
    (c H u s : ℚ)
    (h0 : 1 - u * s * c ≠ 0)
    (hp : 1 - u * s * (c + H) ≠ 0)
    (hm : 1 - u * s * (c - H) ≠ 0) :
    (c + H) / (1 - u * s * (c + H)) -
        2 * (c / (1 - u * s * c)) +
        (c - H) / (1 - u * s * (c - H)) =
      2 * H ^ 2 * u * s /
        ((1 - u * s * c) *
          ((1 - u * s * c) ^ 2 - (u * s * H) ^ 2)) := by
  have hquad : (1 - u * s * c) ^ 2 - (u * s * H) ^ 2 ≠ 0 := by
    rw [show (1 - u * s * c) ^ 2 - (u * s * H) ^ 2 =
        (1 - u * s * (c + H)) * (1 - u * s * (c - H)) by ring]
    exact mul_ne_zero hp hm
  field_simp [h0, hp, hm, hquad]
  ring

/-- Exact second difference of the moving conditional gap centers. -/
theorem conditionalGapCenterSecondDifference
    (c H u s : ℚ)
    (h0 : 1 - u * s * c ≠ 0)
    (hp : 1 - u * s * (c + H) ≠ 0)
    (hm : 1 - u * s * (c - H) ≠ 0) :
    u * (c + H) ^ 2 / (1 - u * s * (c + H)) -
        2 * (u * c ^ 2 / (1 - u * s * c)) +
        u * (c - H) ^ 2 / (1 - u * s * (c - H)) =
      2 * H ^ 2 * u /
        ((1 - u * s * c) *
          ((1 - u * s * c) ^ 2 - (u * s * H) ^ 2)) := by
  have hquad : (1 - u * s * c) ^ 2 - (u * s * H) ^ 2 ≠ 0 := by
    rw [show (1 - u * s * c) ^ 2 - (u * s * H) ^ 2 =
        (1 - u * s * (c + H)) * (1 - u * s * (c - H)) by ring]
    exact mul_ne_zero hp hm
  field_simp [h0, hp, hm, hquad]
  ring

/-- Fixing an upper endpoint and writing c=cf+2*s'*n gives one
fractional-linear normalized-target row. -/
theorem conditionalFixedUpperRhoRow
    (cf gamma s' A n : ℚ)
    (hrelation : 1 - gamma * cf = s' * A)
    (hs : s' ≠ 0)
    (hden : cf + 2 * s' * n ≠ 0) :
    ((cf + 2 * s' * n)⁻¹ - gamma) / s' =
      (A - 2 * gamma * n) / (cf + 2 * s' * n) := by
  have hnum :
      1 - gamma * (cf + 2 * s' * n) =
        s' * (A - 2 * gamma * n) := by
    linear_combination hrelation
  calc
    ((cf + 2 * s' * n)⁻¹ - gamma) / s' =
        (1 - gamma * (cf + 2 * s' * n)) /
          (s' * (cf + 2 * s' * n)) := by
            field_simp [hs, hden]
            ring
    _ = (s' * (A - 2 * gamma * n)) /
          (s' * (cf + 2 * s' * n)) := by rw [hnum]
    _ = (A - 2 * gamma * n) / (cf + 2 * s' * n) := by
          field_simp [hs, hden]
          ring

/-- Passing from the odd target rho to y=(rho-1)/2 gives the physical
row used for Fourier overlap. -/
theorem conditionalFixedUpperPhysicalRow
    (cf gamma s' A n : ℚ)
    (hden : cf + 2 * s' * n ≠ 0) :
    ((A - 2 * gamma * n) / (cf + 2 * s' * n) - 1) / 2 =
      ((A - cf) / 2 - (gamma + s') * n) /
        (cf + 2 * s' * n) := by
  field_simp
  ring

/-- At refined modulus 2R, fixing the residue U gives the row
(A-gamma*n)/(cf+2*s'*n) without the odd-coordinate halving. -/
theorem conditionalRefinedFixedUpperRow
    (cf gamma s' A n : ℚ)
    (hs : s' ≠ 0) (hden : cf + 2 * s' * n ≠ 0)
    (hrelation : 1 - gamma * cf = 2 * s' * A) :
    (1 - gamma * (cf + 2 * s' * n)) /
        (2 * s' * (cf + 2 * s' * n)) =
      (A - gamma * n) / (cf + 2 * s' * n) := by
  have hnum :
      1 - gamma * (cf + 2 * s' * n) =
        2 * s' * (A - gamma * n) := by
    linear_combination hrelation
  rw [hnum]
  field_simp [hs, hden]
  ring

/-- The refined fixed-upper row also has determinant exactly -1. -/
theorem conditionalRefinedFixedUpperDeterminant
    (cf gamma s' A : ℚ)
    (hrelation : 1 - gamma * cf = 2 * s' * A) :
    (-gamma) * cf - A * (2 * s') = -1 := by
  linear_combination hrelation

/-- The physical fixed-upper row has determinant exactly -1. -/
theorem conditionalFixedUpperDeterminant
    (cf gamma s' A : ℚ)
    (hrelation : 1 - gamma * cf = s' * A) :
    (-(gamma + s')) * cf - ((A - cf) / 2) * (2 * s') = -1 := by
  calc
    (-(gamma + s')) * cf - ((A - cf) / 2) * (2 * s') =
        -(gamma * cf + s' * A) := by ring
    _ = -1 := by linear_combination hrelation

/-- Mixed coefficient in the composition of two physical rows. -/
theorem conditionalPairMixedCoefficient
    (gamma_f gamma_g s' : ℚ) :
    (-(gamma_f + s')) * (2 * s') -
        (-(gamma_g + s')) * (2 * s') =
      2 * s' * (gamma_g - gamma_f) := by
  ring

/-- Translating one physical target by `v` adds the exact `2*s'*v`
term inside the pair conductor. -/
theorem conditionalShiftedPairMixedCoefficient
    (gamma_f gamma_g s' v : ℚ) :
    (-(gamma_f + s') + v * (2 * s')) * (2 * s') -
        (-(gamma_g + s')) * (2 * s') =
      2 * s' * (gamma_g - gamma_f + 2 * s' * v) := by
  ring

/-- Cross-family coefficient for residues u and u+R.  The common
u*s term cancels, while (u+R)*s contributes s'; a target
translation contributes 2*s'*v. -/
theorem conditionalCrossPairMixedCoefficient
    (fInv gInv us s' v : ℚ) :
    (-(fInv + us) + v * (2 * s')) * (2 * s') -
        (-(gInv + us + s')) * (2 * s') =
      2 * s' * (gInv - fInv + s' * (1 + 2 * v)) := by
  ring

/-- The constant conditional shift cancels from upper-row unit differences. -/
theorem conditionalUpperUnitDifference
    (f g u s : ℚ) (hf : f ≠ 0) (hg : g ≠ 0) :
    (f⁻¹ + u * s) - (g⁻¹ + u * s) = (g - f) / (f * g) := by
  field_simp
  ring

/-- The pointwise step in the direct fourth-moment cap: a nonnegative
cross-correlation bounded by `B*n` satisfies `G^2 <= B*n*G`. -/
theorem crossCorrelationPointwiseCap
    (G B n : ℝ) (hG : 0 ≤ G) (hcap : G ≤ B * n) :
    G ^ 2 ≤ B * n * G := by
  nlinarith

/-- Algebraic centering identity used after summing a cross-correlation of
total mass `n^2` over `q` shifts. -/
theorem centeredFourthMomentAlgebra
    (S2 n q : ℚ) (hq : q ≠ 0) :
    S2 - 2 * (n ^ 2 / q) * n ^ 2 + q * (n ^ 2 / q) ^ 2 =
      S2 - n ^ 4 / q := by
  field_simp [hq]
  ring

/-- Exact factorization of the changing odd denominator in a finite source
step.  In the application `x-y = -K*(h-k)`. -/
theorem sourceStepDenominatorFactorization
    (C x y L : ℚ) :
    C * x ^ 2 * (x + L) ^ 2 - C * y ^ 2 * (y + L) ^ 2 =
      C * (x - y) * (x + y + L) *
        (x * (x + L) + y * (y + L)) := by
  ring

/-- Difference quotient for a normalized source step with changing
denominators. -/
theorem sourceStepNormalizedDifferenceQuotient
    (Hh Hk Dh Dk h k : ℚ)
    (hDh : Dh ≠ 0) (hDk : Dk ≠ 0) (hhk : h - k ≠ 0) :
    (Hh / Dh - Hk / Dk) / (h - k) =
      (Dk * ((Hh - Hk) / (h - k)) +
          Hk * ((Dk - Dh) / (h - k))) /
        (Dh * Dk) := by
  field_simp [hDh, hDk, hhk]
  ring

/-- Modulo two, an odd main difference quotient plus an even denominator
variation is odd. -/
theorem sourceStepNormalizedDifferenceOdd
    (Dk Hk Hquot Dquot : ZMod 2)
    (hDk : Dk = 1) (hHquot : Hquot = 1) (hDquot : Dquot = 0) :
    Dk * Hquot + Hk * Dquot = 1 := by
  simp [hDk, hHquot, hDquot]

#print axioms conditionalBaseIsUpperShift
#print axioms conditionalEndpointDifference
#print axioms conditionalEndpointRenormalization
#print axioms conditionalBaseDifference
#print axioms conditionalGapCenterDifference
#print axioms conditionalBaseSecondDifference
#print axioms conditionalGapCenterSecondDifference
#print axioms conditionalFixedUpperRhoRow
#print axioms conditionalFixedUpperPhysicalRow
#print axioms conditionalRefinedFixedUpperRow
#print axioms conditionalRefinedFixedUpperDeterminant
#print axioms conditionalFixedUpperDeterminant
#print axioms conditionalPairMixedCoefficient
#print axioms conditionalShiftedPairMixedCoefficient
#print axioms conditionalCrossPairMixedCoefficient
#print axioms conditionalUpperUnitDifference
#print axioms crossCorrelationPointwiseCap
#print axioms centeredFourthMomentAlgebra
#print axioms sourceStepDenominatorFactorization
#print axioms sourceStepNormalizedDifferenceQuotient
#print axioms sourceStepNormalizedDifferenceOdd

end Agent4ConditionalTrace
