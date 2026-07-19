import Mathlib.Tactic

/-!
# Agent 4: conditional-fiber renormalization

Algebraic certificates for the endpoint coordinate
`m(c,e)=e/(c(c+se))`, its exact source lift, the renormalized target graph,
and the conjugacy which returns that graph to the physical endpoint coordinate.
-/

namespace Agent4ConditionalRenormalization

/-- Subtracting two endpoint values with the base fixed cancels the apparent
quadratic denominator. -/
theorem endpointDifference
    (c e e₀ s : ℚ)
    (hc : c ≠ 0) (he : c + s * e ≠ 0) (he₀ : c + s * e₀ ≠ 0) :
    e / (c * (c + s * e)) - e₀ / (c * (c + s * e₀)) =
      (e - e₀) / ((c + s * e) * (c + s * e₀)) := by
  field_simp
  ring

/-- The rational lift `e_u(c)` has endpoint value exactly `u`. -/
theorem sourceLiftValue
    (u c s : ℚ)
    (hc : c ≠ 0) (hden : 1 - u * s * c ≠ 0) :
    let e₀ := u * c ^ 2 / (1 - u * s * c)
    e₀ / (c * (c + s * e₀)) = u := by
  dsimp
  have hupper :
      c + s * (u * c ^ 2 / (1 - u * s * c)) =
        c / (1 - u * s * c) := by
    field_simp [hden]
    ring
  rw [hupper]
  field_simp [hc, hden]
  simp [pow_two]

/-- The upper denominator at the source lift is the isometric base coordinate. -/
theorem sourceLiftUpperDenominator
    (u c s : ℚ) (hden : 1 - u * s * c ≠ 0) :
    let e₀ := u * c ^ 2 / (1 - u * s * c)
    let B := c / (1 - u * s * c)
    c + s * e₀ = B := by
  dsimp
  field_simp
  ring

/-- Renormalization with the source lift and upper denominator supplied as
hypotheses. -/
theorem conditionalRenormalizationCore
    (u c e₀ B s R z : ℚ)
    (hc : c ≠ 0) (hR : R ≠ 0) (hB : B ≠ 0)
    (hshift : B + s * R * z ≠ 0)
    (hsource : e₀ / (c * (c + s * e₀)) = u)
    (hupper : c + s * e₀ = B) :
    ((e₀ + R * z) / (c * (c + s * (e₀ + R * z))) - u) / R =
      z / (B * (B + s * R * z)) := by
  have he₀ : c + s * e₀ ≠ 0 := by simpa [hupper] using hB
  have heshift : c + s * (e₀ + R * z) ≠ 0 := by
    have heq : c + s * (e₀ + R * z) = B + s * R * z := by
      rw [← hupper]
      ring
    simpa [heq] using hshift
  rw [← hsource]
  rw [endpointDifference c (e₀ + R * z) e₀ s hc heshift he₀]
  rw [hupper]
  have heq : c + s * (e₀ + R * z) = B + s * R * z := by
    rw [← hupper]
    ring
  rw [heq]
  field_simp [hR, hB, hshift]
  ring

/-- Exact conditional-fiber renormalization.  The scale `R` is `2^r`. -/
theorem conditionalRenormalization
    (u c s R z : ℚ)
    (hc : c ≠ 0) (hR : R ≠ 0)
    (hden : 1 - u * s * c ≠ 0)
    (hshift : c / (1 - u * s * c) + s * R * z ≠ 0) :
    let e₀ := u * c ^ 2 / (1 - u * s * c)
    let B := c / (1 - u * s * c)
    ((e₀ + R * z) / (c * (c + s * (e₀ + R * z))) - u) / R =
      z / (B * (B + s * R * z)) := by
  dsimp
  apply conditionalRenormalizationCore
  · exact hc
  · exact hR
  · exact div_ne_zero hc hden
  · exact hshift
  · exact sourceLiftValue u c s hc hden
  · exact sourceLiftUpperDenominator u c s hden

/-- Difference factorization for `B_u(c)=c/(1-usc)`. -/
theorem conditionalBaseDifference
    (u c d s : ℚ)
    (hc : 1 - u * s * c ≠ 0) (hd : 1 - u * s * d ≠ 0) :
    c / (1 - u * s * c) - d / (1 - u * s * d) =
      (c - d) / ((1 - u * s * c) * (1 - u * s * d)) := by
  field_simp
  ring

/-- Difference factorization for the source-dependent physical window center. -/
theorem sourceLiftDifference
    (u c d s : ℚ)
    (hc : 1 - u * s * c ≠ 0) (hd : 1 - u * s * d ≠ 0) :
    u * c ^ 2 / (1 - u * s * c) -
        u * d ^ 2 / (1 - u * s * d) =
      u * (c - d) * (c + d - u * s * c * d) /
        ((1 - u * s * c) * (1 - u * s * d)) := by
  field_simp
  ring

/-- Solving `v=z/(B(B+Tz))` for `z` gives the normalized inverse graph. -/
theorem inverseGapGraph
    (v B T z : ℚ)
    (hB : B ≠ 0) (hz : B + T * z ≠ 0)
    (hden : 1 - v * T * B ≠ 0) :
    v = z / (B * (B + T * z)) ↔
      z = v * B ^ 2 / (1 - v * T * B) := by
  constructor
  · intro h
    have hh := (eq_div_iff (mul_ne_zero hB hz)).mp h
    apply (eq_div_iff hden).mpr
    nlinarith [hh]
  · intro h
    have hh := (eq_div_iff hden).mp h
    apply (eq_div_iff (mul_ne_zero hB hz)).mpr
    nlinarith [hh]

/-- Difference factorization for the normalized inverse graph. -/
theorem inverseGapGraphDifference
    (v B C T : ℚ)
    (hB : 1 - v * T * B ≠ 0) (hC : 1 - v * T * C ≠ 0) :
    v * B ^ 2 / (1 - v * T * B) -
        v * C ^ 2 / (1 - v * T * C) =
      v * (B - C) * (B + C - v * T * B * C) /
        ((1 - v * T * B) * (1 - v * T * C)) := by
  field_simp
  ring

/-- The normalized graph, translated by its moving physical window center,
is exactly the original endpoint lift at target `u+Rv`. -/
theorem movingWindowConjugacy
    (u v c s R : ℚ)
    (hu : 1 - u * s * c ≠ 0)
    (huv : 1 - (u + R * v) * s * c ≠ 0) :
    let e₀ := u * c ^ 2 / (1 - u * s * c)
    let B := c / (1 - u * s * c)
    e₀ + R * (v * B ^ 2 / (1 - v * s * R * B)) =
      (u + R * v) * c ^ 2 / (1 - (u + R * v) * s * c) := by
  dsimp
  have hg :
      1 - v * s * R * (c / (1 - u * s * c)) =
        (1 - (u + R * v) * s * c) / (1 - u * s * c) := by
    field_simp [hu]
    ring
  rw [hg]
  field_simp [hu, huv]
  ring

/-- Conjugating two normalized rows gives an odd-determinant Mobius map.
The coefficient carrying the conductor is `T B C (B-C)`. -/
theorem normalizedRowConjugacy
    (z B C T : ℚ)
    (hB : B ≠ 0) (hz : B + T * z ≠ 0)
    (hden : B ^ 2 + T * (B - C) * z ≠ 0) :
    (z / (B * (B + T * z))) * C ^ 2 /
        (1 - (z / (B * (B + T * z))) * T * C) =
      C ^ 2 * z / (B ^ 2 + T * (B - C) * z) := by
  have hrel :
      1 - (z / (B * (B + T * z))) * T * C =
        (B ^ 2 + T * (B - C) * z) / (B * (B + T * z)) := by
    field_simp [hB, hz]
    ring
  rw [hrel]
  field_simp [hB, hz, hden]
  ring

/-- Direct conjugacy in the physical gap coordinate. -/
theorem physicalEndpointConjugacy
    (e c d s : ℚ)
    (hc : c ≠ 0) (hce : c + s * e ≠ 0)
    (hden : c ^ 2 + s * (c - d) * e ≠ 0) :
    (e / (c * (c + s * e))) * d ^ 2 /
        (1 - (e / (c * (c + s * e))) * s * d) =
      d ^ 2 * e / (c ^ 2 + s * (c - d) * e) := by
  have hrel :
      1 - (e / (c * (c + s * e))) * s * d =
        (c ^ 2 + s * (c - d) * e) / (c * (c + s * e)) := by
    field_simp [hc, hce]
    ring
  rw [hrel]
  field_simp [hc, hce, hden]
  ring

/-- In the upper-endpoint chart `f=c+se`, the conditional numerator is
linear in the lower endpoint. -/
theorem upperEndpointConditionalIdentity
    (u c e f s : ℚ)
    (hc : c ≠ 0) (hf : f ≠ 0) (hs : s ≠ 0)
    (hupper : f = c + s * e) :
    e / (c * (c + s * e)) - u =
      (1 - (1 / f + u * s) * c) / (s * c) := by
  subst f
  field_simp [hc, hs, hf]
  ring

/-- After choosing `c₀` with `1-γc₀=s'A`, every exact conditional row
has the displayed fractional coordinate. -/
theorem upperConditionalRow
    (gamma c₀ sprime A n : ℚ)
    (hc : c₀ + 2 * sprime * n ≠ 0) (hs : sprime ≠ 0)
    (hA : 1 - gamma * c₀ = sprime * A) :
    (1 - gamma * (c₀ + 2 * sprime * n)) /
        (sprime * (c₀ + 2 * sprime * n)) =
      (A - 2 * gamma * n) / (c₀ + 2 * sprime * n) := by
  have hnum :
      1 - gamma * (c₀ + 2 * sprime * n) =
        sprime * (A - 2 * gamma * n) := by
    linear_combination hA
  rw [hnum]
  field_simp [hc, hs]
  ring

/-- Passing from the odd row target `rho` to `y=(rho-1)/2`. -/
theorem upperConditionalOddCoordinate
    (gamma c₀ sprime A n : ℚ)
    (hc : c₀ + 2 * sprime * n ≠ 0) :
    ((A - 2 * gamma * n) / (c₀ + 2 * sprime * n) - 1) / 2 =
      ((A - c₀) / 2 - (gamma + sprime) * n) /
        (c₀ + 2 * sprime * n) := by
  field_simp [hc]
  ring

/-- Exact difference factorization for an upper conditional row. -/
theorem upperConditionalRowDifference
    (P Q c sprime n m : ℚ)
    (hn : c + 2 * sprime * n ≠ 0)
    (hm : c + 2 * sprime * m ≠ 0) :
    (P - Q * n) / (c + 2 * sprime * n) -
        (P - Q * m) / (c + 2 * sprime * m) =
      -(n - m) * (Q * c + 2 * sprime * P) /
        ((c + 2 * sprime * n) * (c + 2 * sprime * m)) := by
  field_simp [hn, hm]
  ring

/-- The lower-left entry of the transition between two conditional rows. -/
theorem upperConditionalPairLowerLeft
    (gamma_f gamma_g sprime : ℚ) :
    (-2 * sprime) * (-(gamma_f + sprime)) +
        (-(gamma_g + sprime)) * (2 * sprime) =
      2 * sprime * (gamma_f - gamma_g) := by
  ring

/-- The physical fixed-upper conditional row has determinant exactly `-1`. -/
theorem upperConditionalDeterminant
    (gamma c sprime A : ℚ)
    (hrelation : 1 - gamma * c = sprime * A) :
    (-(gamma + sprime)) * c - ((A - c) / 2) * (2 * sprime) = -1 := by
  calc
    (-(gamma + sprime)) * c - ((A - c) / 2) * (2 * sprime) =
        -(gamma * c + sprime * A) := by ring
    _ = -1 := by linarith [hrelation]

/-- The upper-endpoint base parameter `gamma_f=f⁻¹+us` is an isometry. -/
theorem upperGammaDifference
    (f g u s : ℚ) (hf : f ≠ 0) (hg : g ≠ 0) :
    (1 / f + u * s) - (1 / g + u * s) =
      (g - f) / (f * g) := by
  field_simp [hf, hg]
  ring

/-- For a fixed full target, solving for the lower endpoint is an
odd-determinant fractional map of the upper endpoint. -/
theorem fixedTargetUpperBaseDifference
    (f g A : ℚ)
    (hf : 1 + A * f ≠ 0) (hg : 1 + A * g ≠ 0) :
    f / (1 + A * f) - g / (1 + A * g) =
      (f - g) / ((1 + A * f) * (1 + A * g)) := by
  field_simp [hf, hg]
  ring

#print axioms endpointDifference
#print axioms sourceLiftValue
#print axioms sourceLiftUpperDenominator
#print axioms conditionalRenormalizationCore
#print axioms conditionalRenormalization
#print axioms conditionalBaseDifference
#print axioms sourceLiftDifference
#print axioms inverseGapGraph
#print axioms inverseGapGraphDifference
#print axioms movingWindowConjugacy
#print axioms normalizedRowConjugacy
#print axioms physicalEndpointConjugacy
#print axioms upperEndpointConditionalIdentity
#print axioms upperConditionalRow
#print axioms upperConditionalOddCoordinate
#print axioms upperConditionalRowDifference
#print axioms upperConditionalPairLowerLeft
#print axioms upperConditionalDeterminant
#print axioms upperGammaDifference
#print axioms fixedTargetUpperBaseDifference

end Agent4ConditionalRenormalization
