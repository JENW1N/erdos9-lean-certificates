import Mathlib.Tactic

/-!
# Reciprocal conic algebra

Algebraic certificates for `RECIPROCAL_CONIC_DECOUPLING.md`.
-/

namespace ReciprocalConicAlgebra

def h (A K x : ℚ) : ℚ := x ^ 2 / (A ^ 2 * (A + K * x))

def hp (A K x : ℚ) : ℚ :=
  x * (2 * A + K * x) / (A ^ 2 * (A + K * x) ^ 2)

def secant (A K x y : ℚ) : ℚ :=
  (A * (x + y) + K * x * y) /
    (A ^ 2 * (A + K * x) * (A + K * y))

def g (A K x : ℚ) : ℚ := -x / (A * (A + K * x))

/-- Exact Taylor remainder, equation (1.2). -/
theorem taylorRemainder
    (A K x z : ℚ)
    (hA : A ≠ 0)
    (hx : A + K * x ≠ 0)
    (hxz : A + K * (x + z) ≠ 0) :
    h A K (x + z) - h A K x - hp A K x * z =
      z ^ 2 / ((A + K * x) ^ 2 * (A + K * x + K * z)) := by
  simp only [h, hp]
  have hxz' : A + K * x + K * z ≠ 0 := by
    convert hxz using 1 <;> ring
  field_simp [hA, hx, hxz, hxz']
  ring

/-- Tangent translation stays in the reciprocal-conic family, (2.5). -/
theorem tangentNormalize
    (A K t z : ℚ)
    (hA : A ≠ 0)
    (ht : A + K * t ≠ 0)
    (htz : A + K * (t + z) ≠ 0) :
    h A K (t + z) - h A K t - hp A K t * z =
      h (A + K * t) K z := by
  rw [taylorRemainder A K t z hA ht htz]
  simp only [h]

/-- Parabolic rescaling stays in the reciprocal-conic family, (2.5). -/
theorem parabolicRescale
    (A K lam u : ℚ)
    (hA : A ≠ 0)
    (hlam : lam ≠ 0)
    (hden : A + K * (lam * u) ≠ 0) :
    h A K (lam * u) / lam ^ 2 = h A (K * lam) u := by
  simp only [h]
  have hden' : A + K * lam * u ≠ 0 := by
    convert hden using 1 <;> ring
  field_simp [hA, hlam, hden, hden']
  ring

/-- Exact difference of the first derivatives, equation (1.3). -/
theorem derivativeDifference
    (A K x y : ℚ)
    (hA : A ≠ 0)
    (hx : A + K * x ≠ 0)
    (hy : A + K * y ≠ 0) :
    hp A K x - hp A K y =
      (x - y) * (2 * A + K * x + K * y) /
        ((A + K * x) ^ 2 * (A + K * y) ^ 2) := by
  simp only [hp]
  field_simp [hA, hx, hy]
  ring

/-- Difference quotient for the reciprocal conic, equation (1.5). -/
theorem secantValue
    (A K x y : ℚ)
    (hA : A ≠ 0)
    (hx : A + K * x ≠ 0)
    (hy : A + K * y ≠ 0)
    (hxy : x ≠ y) :
    (h A K x - h A K y) / (x - y) = secant A K x y := by
  simp only [h, secant]
  have hsub : x - y ≠ 0 := sub_ne_zero.mpr hxy
  field_simp [hA, hx, hy, hsub]
  ring

/-- Exact two-secant transversality identity, equation (1.6). -/
theorem secantDifference
    (A K x y u v : ℚ)
    (hA : A ≠ 0)
    (hx : A + K * x ≠ 0)
    (hy : A + K * y ≠ 0)
    (hu : A + K * u ≠ 0)
    (hv : A + K * v ≠ 0) :
    secant A K x y - secant A K u v =
      (A * (x + y - u - v) + K * (x * y - u * v)) /
        ((A + K * x) * (A + K * y) *
          (A + K * u) * (A + K * v)) := by
  simp only [secant]
  field_simp [hA, hx, hy, hu, hv]
  ring

/-- The graph of `h` lies on the affine conic (1.7). -/
theorem affineConic
    (A K x : ℚ)
    (hA : A ≠ 0)
    (hx : A + K * x ≠ 0) :
    x ^ 2 - A ^ 2 * K * x * h A K x - A ^ 3 * h A K x = 0 := by
  simp only [h]
  field_simp [hA, hx]
  ring

/-- The endpoint coordinate splits into its linear and conic parts, (1.8). -/
theorem endpointSplit
    (A K x : ℚ)
    (hA : A ≠ 0)
    (hx : A + K * x ≠ 0) :
    g A K x = -(A ^ (-2 : ℤ)) * x + K * h A K x := by
  simp only [g, h]
  rw [zpow_neg, zpow_two]
  field_simp [hA, hx]
  ring

/-- Balanced sums inherit the endpoint split without losing a parameter. -/
theorem balancedEndpointSplit
    (A K x₁ x₂ x₃ x₄ x₅ x₆ x₇ x₈ : ℚ)
    (hA : A ≠ 0)
    (hx₁ : A + K * x₁ ≠ 0) (hx₂ : A + K * x₂ ≠ 0)
    (hx₃ : A + K * x₃ ≠ 0) (hx₄ : A + K * x₄ ≠ 0)
    (hx₅ : A + K * x₅ ≠ 0) (hx₆ : A + K * x₆ ≠ 0)
    (hx₇ : A + K * x₇ ≠ 0) (hx₈ : A + K * x₈ ≠ 0) :
    (g A K x₁ + g A K x₂ + g A K x₃ + g A K x₄ -
      g A K x₅ - g A K x₆ - g A K x₇ - g A K x₈) =
    -(A ^ (-2 : ℤ)) *
      (x₁ + x₂ + x₃ + x₄ - x₅ - x₆ - x₇ - x₈) +
    K *
      (h A K x₁ + h A K x₂ + h A K x₃ + h A K x₄ -
        h A K x₅ - h A K x₆ - h A K x₇ - h A K x₈) := by
  rw [endpointSplit A K x₁ hA hx₁, endpointSplit A K x₂ hA hx₂,
    endpointSplit A K x₃ hA hx₃, endpointSplit A K x₄ hA hx₄,
    endpointSplit A K x₅ hA hx₅, endpointSplit A K x₆ hA hx₆,
    endpointSplit A K x₇ hA hx₇, endpointSplit A K x₈ hA hx₈]
  ring

/-- Squared form of the first normalization in (5.12). -/
theorem diagonalNormalizationSquared
    (F E R N₂ : ℚ)
    (hE : E ≠ 0)
    (hR : R ≠ 0)
    (hN : N₂ = F ^ 4 / (4 * E ^ 2 * R)) :
    F ^ 12 = 64 * E ^ 6 * R ^ 3 * N₂ ^ 3 := by
  rw [hN]
  field_simp [hE, hR]
  ring

/-- Exact natural-density normalization in (5.12). -/
theorem densityNormalization
    (F E R T N₂ : ℚ)
    (hE : E ≠ 0) (hR : R ≠ 0) (hT : T ≠ 0)
    (hN : N₂ = F ^ 4 / (4 * E ^ 2 * R)) :
    F ^ 8 / (E * R * T) =
      16 * E ^ 3 * R * (N₂ ^ 2 / T) := by
  rw [hN]
  field_simp [hE, hR, hT]
  ring

#print axioms taylorRemainder
#print axioms tangentNormalize
#print axioms parabolicRescale
#print axioms derivativeDifference
#print axioms secantValue
#print axioms secantDifference
#print axioms affineConic
#print axioms endpointSplit
#print axioms balancedEndpointSplit
#print axioms diagonalNormalizationSquared
#print axioms densityNormalization

end ReciprocalConicAlgebra
