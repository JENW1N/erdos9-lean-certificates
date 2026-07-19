import Mathlib.Tactic

/-!
# Agent 2: cross-parameter Postnikov jet identities

Algebraic certificates for the full varying-`d` coordinate change and its
Hessian/jet determinants.
-/

namespace Agent2CrossDPostnikov

open scoped BigOperators

/-- Reciprocal endpoint difference equals the Postnikov parameter. -/
theorem reciprocalDifference
    (a d s : ℚ) (ha : a ≠ 0) (hB : a + s * d ≠ 0) (hs : s ≠ 0) :
    (1 / a - 1 / (a + s * d)) / s = d / (a * (a + s * d)) := by
  field_simp
  ring

/-- Inverse formula for the full `(m,p)` jet coordinates. -/
theorem jetInverseDifference
    (m p s : ℚ)
    (hs : s ≠ 0)
    (hu : p + s * m / 2 ≠ 0)
    (hv : p - s * m / 2 ≠ 0) :
    (1 / (p - s * m / 2) - 1 / (p + s * m / 2)) / s =
      m / (p ^ 2 - (s * m / 2) ^ 2) := by
  let x := p + s * m / 2
  let y := p - s * m / 2
  have hx : x ≠ 0 := hu
  have hy : y ≠ 0 := hv
  have hfactor : p ^ 2 - (s * m / 2) ^ 2 = x * y := by
    dsimp [x, y]
    ring
  have hdiff : 1 / y - 1 / x = s * m / (x * y) := by
    field_simp [hx, hy]
    dsimp [x, y]
    ring
  change (1 / y - 1 / x) / s = m / (p ^ 2 - (s * m / 2) ^ 2)
  rw [hdiff, hfactor]
  field_simp [hs, hx, hy]
  ring

/-- The inverse formulas satisfy `B - a = s d`. -/
theorem jetInverseEndpoint
    (m p s : ℚ)
    (hu : p + s * m / 2 ≠ 0)
    (hv : p - s * m / 2 ≠ 0) :
    1 / (p - s * m / 2) - 1 / (p + s * m / 2) =
      s * (m / (p ^ 2 - (s * m / 2) ^ 2)) := by
  let x := p + s * m / 2
  let y := p - s * m / 2
  have hx : x ≠ 0 := hu
  have hy : y ≠ 0 := hv
  have hfactor : p ^ 2 - (s * m / 2) ^ 2 = x * y := by
    dsimp [x, y]
    ring
  have hdiff : 1 / y - 1 / x = s * m / (x * y) := by
    field_simp [hx, hy]
    dsimp [x, y]
    ring
  change 1 / y - 1 / x = s * (m / (p ^ 2 - (s * m / 2) ^ 2))
  rw [hdiff, hfactor]
  ring

/-- Polynomial identity behind the Hessian determinant. -/
theorem hessianNumeratorCollapse (a d s : ℚ) :
    a ^ 3 + s * d * (3 * a ^ 2 + 3 * a * s * d + s ^ 2 * d ^ 2) =
      (a + s * d) ^ 3 := by
  ring

/-- Exact determinant of the two-variable Hessian. -/
theorem hessianDeterminant
    (a d s : ℚ) (ha : a ≠ 0) (hB : a + s * d ≠ 0) :
    (2 * d * (3 * a ^ 2 + 3 * a * s * d + s ^ 2 * d ^ 2) /
        (a ^ 3 * (a + s * d) ^ 3)) *
        (-2 * s / (a + s * d) ^ 3) -
      (-2 / (a + s * d) ^ 3) ^ 2 =
        -4 / (a ^ 3 * (a + s * d) ^ 3) := by
  field_simp
  ring

/-- Exact determinant of `(m,p)` with respect to `(a,d)`, written using
the derivative formulas from the report. -/
theorem jetJacobian
    (a d s : ℚ) (ha : a ≠ 0) (hB : a + s * d ≠ 0) :
    (-d * (2 * a + s * d) / (a ^ 2 * (a + s * d) ^ 2)) *
        (-s / (2 * (a + s * d) ^ 2)) -
      (1 / (a + s * d) ^ 2) *
        (-(1 / a ^ 2 + 1 / (a + s * d) ^ 2) / 2) =
      1 / (a ^ 2 * (a + s * d) ^ 2) := by
  field_simp
  ring

/-- The value/normalized-slope jet determinant is a unit multiple of `d`. -/
theorem slopeJetDeterminant
    (a d s : ℚ) (ha : a ≠ 0) (hB : a + s * d ≠ 0) :
    (-d * (2 * a + s * d) / (a ^ 2 * (a + s * d) ^ 2)) *
        (-1 / (a + s * d) ^ 3) -
      (1 / (a + s * d) ^ 2) *
        (d * (3 * a ^ 2 + 3 * a * s * d + s ^ 2 * d ^ 2) /
          (a ^ 3 * (a + s * d) ^ 3)) =
      -d / (a ^ 3 * (a + s * d) ^ 3) := by
  field_simp
  ring

/-- The fixed-`d` normalized slope is `-m p`. -/
theorem normalizedSlopeConjugacy
    (a d s : ℚ) (ha : a ≠ 0) (hB : a + s * d ≠ 0) :
    (-d * (2 * a + s * d) / (2 * a ^ 2 * (a + s * d) ^ 2)) =
      -(d / (a * (a + s * d))) *
        ((1 / a + 1 / (a + s * d)) / 2) := by
  field_simp
  ring

/-- With s = 2h, the first value/slope inverse coordinate is a⁻¹. -/
theorem valueSlopeInverseLeft
    (a d h : ℚ) (ha : a ≠ 0) (hd : d ≠ 0)
    (hB : a + 2 * h * d ≠ 0) :
    -(-d * (a + h * d) /
          (a ^ 2 * (a + 2 * h * d) ^ 2)) /
        (d / (a * (a + 2 * h * d))) +
      h * (d / (a * (a + 2 * h * d))) =
        1 / a := by
  field_simp
  ring

/-- With s = 2h, the second value/slope inverse coordinate is
(a + 2hd)⁻¹. -/
theorem valueSlopeInverseRight
    (a d h : ℚ) (ha : a ≠ 0) (hd : d ≠ 0)
    (hB : a + 2 * h * d ≠ 0) :
    -(-d * (a + h * d) /
          (a ^ 2 * (a + 2 * h * d) ^ 2)) /
        (d / (a * (a + 2 * h * d))) -
      h * (d / (a * (a + 2 * h * d))) =
        1 / (a + 2 * h * d) := by
  field_simp
  ring

/-- The direct inverse U = -q/m + hm, V = -q/m - hm,
a = U⁻¹, B = V⁻¹, d = m/(UV) satisfies B-a = 2hd. -/
theorem valueSlopeInverseEndpoint
    (m q h : ℚ)
    (hU : -q / m + h * m ≠ 0)
    (hV : -q / m - h * m ≠ 0) :
    1 / (-q / m - h * m) - 1 / (-q / m + h * m) =
      2 * h *
        (m / ((-q / m + h * m) * (-q / m - h * m))) := by
  let U := -q / m + h * m
  let V := -q / m - h * m
  change 1 / V - 1 / U = 2 * h * (m / (U * V))
  have hU' : U ≠ 0 := hU
  have hV' : V ≠ 0 := hV
  field_simp [hU', hV']
  dsimp [U, V]
  ring

/-- Cross-multiplied certificate for the fixed-a Möbius inverse
d = u a²/(1-sau). -/
theorem fixedValueInverseCross
    (a s u : ℚ) (hden : 1 - s * a * u ≠ 0) :
    u * a ^ 2 / (1 - s * a * u) =
      u * a *
        (a + s * (u * a ^ 2 / (1 - s * a * u))) := by
  field_simp
  ring

/-- The inverse endpoint simplifies to a/(1-sau). -/
theorem fixedValueInverseEndpoint
    (a s u : ℚ) (hden : 1 - s * a * u ≠ 0) :
    a + s * (u * a ^ 2 / (1 - s * a * u)) =
      a / (1 - s * a * u) := by
  field_simp
  ring

/-- Complete constant layers cancel from the difference of two translated
correlations. -/
theorem correlationConstantCancellation
    {α : Type*} [Fintype α]
    (σ τ : Equiv.Perm α) (c : ℚ) (B : α → ℚ) :
    (∑ u, (c + B u) * (c + B (σ u))) -
        (∑ u, (c + B u) * (c + B (τ u))) =
      (∑ u, B u * B (σ u)) - (∑ u, B u * B (τ u)) := by
  have hσ : (∑ u, B (σ u)) = ∑ u, B u := Equiv.sum_comp σ B
  have hτ : (∑ u, B (τ u)) = ∑ u, B u := Equiv.sum_comp τ B
  have hσ' : (∑ u, c * B (σ u)) = ∑ u, c * B u := by
    rw [← Finset.mul_sum, hσ, Finset.mul_sum]
  have hτ' : (∑ u, c * B (τ u)) = ∑ u, c * B u := by
    rw [← Finset.mul_sum, hτ, Finset.mul_sum]
  simp only [add_mul, mul_add, Finset.sum_add_distrib]
  rw [hσ', hτ']
  ring

/-- If a boundary histogram has mass F*R and pointwise height at most F,
each translated boundary correlation is at most F²R. -/
theorem correlationBoundaryBound
    {α : Type*} [Fintype α]
    (σ : Equiv.Perm α) (B : α → ℚ) (F R : ℚ)
    (hB0 : ∀ u, 0 ≤ B u) (hBF : ∀ u, B u ≤ F)
    (hsum : (∑ u, B u) = F * R) :
    (∑ u, B u * B (σ u)) ≤ F ^ 2 * R := by
  calc
    (∑ u, B u * B (σ u)) ≤ ∑ u, B u * F := by
      apply Finset.sum_le_sum
      intro u hu
      exact mul_le_mul_of_nonneg_left (hBF (σ u)) (hB0 u)
    _ = (∑ u, B u) * F := by rw [Finset.sum_mul]
    _ = F ^ 2 * R := by rw [hsum]; ring

/-- Subtracting the average of a nonnegative family cannot enlarge an
individual member beyond a common upper bound.  Applied to translated
boundary correlations, this is the pointwise centered estimate (7.6). -/
theorem correlationDeviationBound
    {α β : Type*} [Fintype α] [Fintype β] [Nonempty β]
    (σ : β → Equiv.Perm α) (B : α → ℚ) (F R : ℚ)
    (hB0 : ∀ u, 0 ≤ B u) (hBF : ∀ u, B u ≤ F)
    (hsum : (∑ u, B u) = F * R) (b : β) :
    let corr : β → ℚ := fun v => ∑ u, B u * B (σ v u)
    corr b - (∑ v, corr v) / Fintype.card β ≤ F ^ 2 * R := by
  dsimp
  have hcorr0 : ∀ v : β, 0 ≤ ∑ u, B u * B (σ v u) := by
    intro v
    apply Finset.sum_nonneg
    intro u hu
    exact mul_nonneg (hB0 u) (hB0 (σ v u))
  have havg0 :
      0 ≤ (∑ v : β, ∑ u, B u * B (σ v u)) / Fintype.card β := by
    exact div_nonneg (Finset.sum_nonneg fun v hv => hcorr0 v)
      (Nat.cast_nonneg _)
  have hbound := correlationBoundaryBound (σ b) B F R hB0 hBF hsum
  linarith

/-- Exact centered-square reduction and its pointwise consequence. -/
theorem centeredSquareBound
    {α : Type*} [Fintype α]
    (C : α → ℚ) (avg Δ : ℚ)
    (hC0 : ∀ u, 0 ≤ C u)
    (hcenter : (∑ u, (C u - avg)) = 0)
    (hdev : ∀ u, C u - avg ≤ Δ) :
    (∑ u, (C u - avg) ^ 2) ≤ Δ * ∑ u, C u := by
  calc
    (∑ u, (C u - avg) ^ 2) =
        ∑ u, (C u * (C u - avg) - avg * (C u - avg)) := by
          apply Finset.sum_congr rfl
          intro u hu
          ring
    _ = (∑ u, C u * (C u - avg)) - avg * ∑ u, (C u - avg) := by
          rw [Finset.sum_sub_distrib, Finset.mul_sum]
    _ = ∑ u, C u * (C u - avg) := by rw [hcenter]; ring
    _ ≤ ∑ u, C u * Δ := by
          apply Finset.sum_le_sum
          intro u hu
          exact mul_le_mul_of_nonneg_left (hdev u) (hC0 u)
    _ = (∑ u, C u) * Δ := by
          exact (Finset.sum_mul Finset.univ C Δ).symm
    _ = Δ * ∑ u, C u := by ring

end Agent2CrossDPostnikov
