import Mathlib.Tactic

/-!
# Cross-parameter first-jet coordinates for the dyadic endpoint curve

This file certifies the algebra used in the full `(a,d)` Postnikov family.
Write the even dyadic step as `s = 2*h` and put

`m(a,d) = d / (a * (a + 2*h*d))`.

The normalized first derivative in the `a` direction is

`q(a,d) = -d * (a + h*d) / (a^2 * (a + 2*h*d)^2)`.

The two functions have an explicit rational inverse.  The derivative and
Hessian identities below are written as rational identities, so their use
over odd residue classes only needs the denominators to be units.
-/

namespace Agent4CrossParameterJet

/-- The endpoint value, with `s = 2*h`. -/
def endpointM (a d h : ℚ) : ℚ :=
  d / (a * (a + 2 * h * d))

/-- Half of the formal `a`-derivative of `endpointM`. -/
def endpointQ (a d h : ℚ) : ℚ :=
  -d * (a + h * d) / (a ^ 2 * (a + 2 * h * d) ^ 2)

/-- The first inverse reciprocal coordinate is exactly `a⁻¹`. -/
theorem jetInverseU
    (a d h : ℚ) (ha : a ≠ 0) (hd : d ≠ 0)
    (hB : a + 2 * h * d ≠ 0) :
    -endpointQ a d h / endpointM a d h + h * endpointM a d h = 1 / a := by
  simp only [endpointM, endpointQ]
  field_simp
  ring

/-- The second inverse reciprocal coordinate is exactly `(a+2hd)⁻¹`. -/
theorem jetInverseV
    (a d h : ℚ) (ha : a ≠ 0) (hd : d ≠ 0)
    (hB : a + 2 * h * d ≠ 0) :
    -endpointQ a d h / endpointM a d h - h * endpointM a d h =
      1 / (a + 2 * h * d) := by
  simp only [endpointM, endpointQ]
  field_simp
  ring

/-- The two inverse reciprocal coordinates differ by `2*h*m`. -/
theorem inverseCoordinateDifference (m q h : ℚ) :
    (-q / m + h * m) - (-q / m - h * m) = 2 * h * m := by
  ring

/-- Reconstructing `a`, the upper endpoint `B`, and `d` from `(m,q)`
automatically gives `B = a + 2*h*d`. -/
theorem inverseReconstructsEndpointCore
    (m h U V : ℚ) (hU : U ≠ 0) (hV : V ≠ 0)
    (hUV : U - V = 2 * h * m) :
    1 / V = 1 / U + 2 * h * (m / (U * V)) := by
  field_simp
  linear_combination hUV

theorem inverseReconstructsEndpoint
    (m q h : ℚ)
    (hU : -q / m + h * m ≠ 0)
    (hV : -q / m - h * m ≠ 0) :
    let U := -q / m + h * m
    let V := -q / m - h * m
    let a := 1 / U
    let B := 1 / V
    let d := m / (U * V)
    B = a + 2 * h * d := by
  dsimp
  apply inverseReconstructsEndpointCore
  · exact hU
  · exact hV
  · ring

/-- The explicit inverse recovers the prescribed endpoint value `m`. -/
theorem inverseRecoversM
    (m q h : ℚ)
    (hU : -q / m + h * m ≠ 0)
    (hV : -q / m - h * m ≠ 0) :
    let U := -q / m + h * m
    let V := -q / m - h * m
    let a := 1 / U
    let d := m / (U * V)
    endpointM a d h = m := by
  dsimp
  let U := -q / m + h * m
  let V := -q / m - h * m
  change endpointM (1 / U) (m / (U * V)) h = m
  have hrel : 1 / V = 1 / U + 2 * h * (m / (U * V)) := by
    apply inverseReconstructsEndpointCore
    · exact hU
    · exact hV
    · dsimp [U, V]
      ring
  simp only [endpointM]
  rw [show 1 / U + 2 * h * (m / (U * V)) = 1 / V by
    exact hrel.symm]
  field_simp

/-- The explicit inverse also recovers the normalized derivative `q`. -/
theorem inverseRecoversQ
    (m q h : ℚ) (hm : m ≠ 0)
    (hU : -q / m + h * m ≠ 0)
    (hV : -q / m - h * m ≠ 0) :
    let U := -q / m + h * m
    let V := -q / m - h * m
    let a := 1 / U
    let d := m / (U * V)
    endpointQ a d h = q := by
  dsimp
  let U := -q / m + h * m
  let V := -q / m - h * m
  change endpointQ (1 / U) (m / (U * V)) h = q
  have hrel : 1 / V = 1 / U + 2 * h * (m / (U * V)) := by
    apply inverseReconstructsEndpointCore
    · exact hU
    · exact hV
    · dsimp [U, V]
      ring
  have hsum : U + V = -2 * q / m := by
    dsimp [U, V]
    ring
  have hmid :
      1 / U + h * (m / (U * V)) = (1 / U + 1 / V) / 2 := by
    linarith [hrel]
  simp only [endpointQ]
  rw [show 1 / U + 2 * h * (m / (U * V)) = 1 / V by
    exact hrel.symm]
  rw [hmid]
  have hsimp :
      (-(m / (U * V)) * ((1 / U + 1 / V) / 2) /
        ((1 / U) ^ 2 * (1 / V) ^ 2)) = -m * (U + V) / 2 := by
    field_simp
    ring
  rw [hsimp, hsum]
  field_simp

/-! ## Formal derivative expressions and determinants -/

def mA (a d s : ℚ) : ℚ :=
  -d * (2 * a + s * d) / (a ^ 2 * (a + s * d) ^ 2)

def mD (a d s : ℚ) : ℚ :=
  1 / (a + s * d) ^ 2

def mAA (a d s : ℚ) : ℚ :=
  2 * d * (3 * a ^ 2 + 3 * a * s * d + s ^ 2 * d ^ 2) /
    (a ^ 3 * (a + s * d) ^ 3)

def mAD (a d s : ℚ) : ℚ :=
  -2 / (a + s * d) ^ 3

def mDD (a d s : ℚ) : ℚ :=
  -2 * s / (a + s * d) ^ 3

/-- The full two-variable Hessian is uniformly nondegenerate after the
fixed factor `4` is removed. -/
theorem endpointHessianDeterminant
    (a d s : ℚ) (ha : a ≠ 0) (hB : a + s * d ≠ 0) :
    mAA a d s * mDD a d s - mAD a d s ^ 2 =
      -4 / (a ^ 3 * (a + s * d) ^ 3) := by
  simp only [mAA, mDD, mAD]
  field_simp
  ring

/-- The Jacobian determinant of `(m, m_a/2)` is a unit times `d`.
This is the cross-parameter transversality identity. -/
theorem endpointJetDeterminant
    (a d s : ℚ) (ha : a ≠ 0) (hB : a + s * d ≠ 0) :
    mA a d s * (mAD a d s / 2) -
        mD a d s * (mAA a d s / 2) =
      -d / (a ^ 3 * (a + s * d) ^ 3) := by
  simp only [mA, mD, mAD, mAA]
  field_simp
  ring

/-! ## Full four-edge level-two wrapper -/

def endpointA (a d s : ℚ) : ℚ := a * (a + s * d)

/-- Clearing all four odd denominators keeps all eight endpoint variables. -/
theorem fullCrossParameterWrapper
    (a₁ a₂ a₃ a₄ d₁ d₂ d₃ d₄ s : ℚ)
    (h₁ : endpointA a₁ d₁ s ≠ 0)
    (h₂ : endpointA a₂ d₂ s ≠ 0)
    (h₃ : endpointA a₃ d₃ s ≠ 0)
    (h₄ : endpointA a₄ d₄ s ≠ 0) :
    d₁ / endpointA a₁ d₁ s - d₂ / endpointA a₂ d₂ s -
        d₃ / endpointA a₃ d₃ s + d₄ / endpointA a₄ d₄ s =
      ((d₁ * endpointA a₂ d₂ s - d₂ * endpointA a₁ d₁ s) *
          endpointA a₃ d₃ s * endpointA a₄ d₄ s -
        (d₃ * endpointA a₄ d₄ s - d₄ * endpointA a₃ d₃ s) *
          endpointA a₁ d₁ s * endpointA a₂ d₂ s) /
        (endpointA a₁ d₁ s * endpointA a₂ d₂ s *
          endpointA a₃ d₃ s * endpointA a₄ d₄ s) := by
  field_simp
  ring

/-- Fixing three endpoint values and the fourth gap leaves one odd-square
congruence after completing the square. -/
theorem prescribedValueSquareCompletion (a d s U : ℚ) :
    a * (a + s * d) = d / U ↔
      (a + s * d / 2) ^ 2 = d / U + s ^ 2 * d ^ 2 / 4 := by
  constructor <;> intro h
  · rw [← h]
    ring
  · nlinarith [h]

/-! ## Arithmetic of the complete cross-gap saturation model -/

/-- With `B=F` and `L=F/8`, the complete four-point count is `F^7/512`. -/
theorem completeCrossGapCountArithmetic (F : ℚ) :
    F ^ 4 * (F / 8) ^ 3 = F ^ 7 / 512 := by
  ring

/-- The exact level-two count in the same model is `F^7/1024`. -/
theorem levelTwoCrossGapCountArithmetic (F : ℚ) :
    F ^ 4 * (F / 8) ^ 3 / 2 = F ^ 7 / 1024 := by
  ring

/-- The level-two count is exactly its natural-density term. -/
theorem crossGapNaturalDensityArithmetic (F : ℚ) :
    let N₂ := F ^ 4 / 128
    let twoPowT := F / 8
    F ^ 7 / 1024 = 2 * N₂ ^ 2 / twoPowT := by
  dsimp
  by_cases hF : F = 0
  · simp [hF]
  · field_simp
    ring

/-- At exact valuation four, the level-two count is `F^7/2048`. -/
theorem levelTwoR4CrossGapCountArithmetic (F : ℚ) :
    F ^ 4 * (F / 8) ^ 3 / 4 = F ^ 7 / 2048 := by
  ring

/-- The exact-valuation-four count is again precisely the natural-density
term, with `N₂=F⁴/256` and `2^t=F/16`. -/
theorem crossGapR4NaturalDensityArithmetic (F : ℚ) :
    let N₂ := F ^ 4 / 256
    let twoPowT := F / 16
    F ^ 7 / 2048 = 2 * N₂ ^ 2 / twoPowT := by
  dsimp
  by_cases hF : F = 0
  · simp [hF]
  · field_simp
    ring

end Agent4CrossParameterJet
