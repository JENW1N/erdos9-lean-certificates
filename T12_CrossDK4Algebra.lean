import Mathlib.Tactic

/-!
# Exact algebra for the cross-parameter T12 stationary chart

The analytic logarithm and its finite-level isometry are recorded in the
companion ledger.  This file certifies the rational stationary
parametrization, its inverse, the unit Jacobian identity, both cleared K4
numerators, and the universal finite additive-energy count.
-/

namespace T12CrossDK4Algebra

/-- The original `m`-coordinate after writing the stationary root as `d / a`. -/
def stationaryX (S a d : ℚ) : ℚ := d ^ 2 / (a + S * d)

/-- The scalar endpoint derivative appearing after differentiating the
normalized logarithmic trace coordinate with respect to `a`. -/
def endpointM (S a d : ℚ) : ℚ := d / (a * (a + S * d))

/-- The quadratic equation defining the stationary root becomes an identity
under `m = d²/(a+Sd)` and `r=d/a`. -/
theorem stationaryRootEquation
    (S a d : ℚ) (ha : a ≠ 0) (hden : a + S * d ≠ 0) :
    (d / a) ^ 2 - S * (stationaryX S a d / a) * (d / a) -
        stationaryX S a d / a = 0 := by
  simp [stationaryX]
  field_simp
  ring

/-- The derivative rows of `(X,Λ)` have this exact determinant.  In the
2-adic application all of `a,d,a+Sd` are odd, so the right side is a unit. -/
theorem traceCoordinateJacobian
    (S a d : ℚ) (ha : a ≠ 0) (hden : a + S * d ≠ 0) :
    (-d ^ 2 / (a + S * d) ^ 2) * (1 / (a + S * d)) -
        (d * (2 * a + S * d) / (a + S * d) ^ 2) *
          (-d / (a * (a + S * d))) =
      d ^ 2 / (a * (a + S * d) ^ 2) := by
  field_simp
  ring

/-- Algebraic inverse to the stationary chart once the logarithmic coordinate
has been inverted to `r`. -/
theorem stationaryChartInverse
    (S x r : ℚ) (hx : x ≠ 0) (hr : r ≠ 0)
    (hu : 1 + S * r ≠ 0) :
    let a := x * (1 + S * r) / r ^ 2
    let d := x * (1 + S * r) / r
    d / a = r ∧ stationaryX S a d = x ∧
      (a + S * d) / a = 1 + S * r := by
  dsimp
  constructor
  · field_simp [hx, hr, hu]
    ring
  constructor
  · simp only [stationaryX]
    have hsum :
        x * (1 + S * r) / r ^ 2 +
            S * (x * (1 + S * r) / r) =
          x * (1 + S * r) ^ 2 / r ^ 2 := by
      field_simp [hr]
      ring
    rw [hsum]
    have hden : x * (1 + S * r) ^ 2 / r ^ 2 ≠ 0 :=
      div_ne_zero (mul_ne_zero hx (pow_ne_zero 2 hu)) (pow_ne_zero 2 hr)
    apply (div_eq_iff hden).2
    field_simp [hr]
    ring
  · field_simp [hx, hr, hu]
    ring

/-- The first K4 congruence after clearing its four odd denominators. -/
theorem clearFirstK4Coordinate
    (S a₁ a₂ a₃ a₄ d₁ d₂ d₃ d₄ : ℚ)
    (h₁ : a₁ + S * d₁ ≠ 0) (h₂ : a₂ + S * d₂ ≠ 0)
    (h₃ : a₃ + S * d₃ ≠ 0) (h₄ : a₄ + S * d₄ ≠ 0) :
    stationaryX S a₁ d₁ + stationaryX S a₂ d₂ -
        stationaryX S a₃ d₃ - stationaryX S a₄ d₄ =
      (d₁ ^ 2 * (a₂ + S * d₂) * (a₃ + S * d₃) *
          (a₄ + S * d₄) +
        d₂ ^ 2 * (a₁ + S * d₁) * (a₃ + S * d₃) *
          (a₄ + S * d₄) -
        d₃ ^ 2 * (a₁ + S * d₁) * (a₂ + S * d₂) *
          (a₄ + S * d₄) -
        d₄ ^ 2 * (a₁ + S * d₁) * (a₂ + S * d₂) *
          (a₃ + S * d₃)) /
        ((a₁ + S * d₁) * (a₂ + S * d₂) *
          (a₃ + S * d₃) * (a₄ + S * d₄)) := by
  simp [stationaryX]
  field_simp
  ring

/-- The balanced multiplicative coordinate after clearing the four odd base
denominators. -/
theorem clearSecondK4Coordinate
    (S a₁ a₂ a₃ a₄ d₁ d₂ d₃ d₄ : ℚ)
    (ha₁ : a₁ ≠ 0) (ha₂ : a₂ ≠ 0)
    (ha₃ : a₃ ≠ 0) (ha₄ : a₄ ≠ 0) :
    ((a₁ + S * d₁) / a₁) * ((a₂ + S * d₂) / a₂) -
        ((a₃ + S * d₃) / a₃) * ((a₄ + S * d₄) / a₄) =
      ((a₁ + S * d₁) * (a₂ + S * d₂) * a₃ * a₄ -
        (a₃ + S * d₃) * (a₄ + S * d₄) * a₁ * a₂) /
        (a₁ * a₂ * a₃ * a₄) := by
  field_simp
  ring

/-- Clearing the four odd stationary-root denominators in the literal
same-sign pair-correlation derivative. -/
theorem clearReciprocalK4Coordinate
    (a₁ a₂ a₃ a₄ d₁ d₂ d₃ d₄ : ℚ)
    (hd₁ : d₁ ≠ 0) (hd₂ : d₂ ≠ 0)
    (hd₃ : d₃ ≠ 0) (hd₄ : d₄ ≠ 0) :
    a₁ / d₁ - a₂ / d₂ - a₃ / d₃ + a₄ / d₄ =
      (a₁ * d₂ * d₃ * d₄ - a₂ * d₁ * d₃ * d₄ -
        a₃ * d₁ * d₂ * d₄ + a₄ * d₁ * d₂ * d₃) /
        (d₁ * d₂ * d₃ * d₄) := by
  field_simp
  ring

/-- A balanced additive quadruple. -/
@[ext]
structure AdditiveQuadruple (G : Type*) [Add G] where
  x₁ : G
  x₂ : G
  x₃ : G
  x₄ : G
  balance : x₁ + x₂ = x₃ + x₄

/-- Three entries determine the fourth entry of a balanced quadruple. -/
def additiveQuadrupleEquiv (G : Type*) [AddCommGroup G] :
    AdditiveQuadruple G ≃ G × (G × G) where
  toFun q := (q.x₁, (q.x₂, q.x₃))
  invFun p :=
    { x₁ := p.1
      x₂ := p.2.1
      x₃ := p.2.2
      x₄ := p.1 + p.2.1 - p.2.2
      balance := by abel }
  left_inv q := by
    ext <;> simp
    exact sub_eq_iff_eq_add.mpr (by simpa [add_comm] using q.balance)
  right_inv p := by simp

noncomputable instance additiveQuadrupleFintype
    (G : Type*) [Fintype G] [AddCommGroup G] :
    Fintype (AdditiveQuadruple G) :=
  Fintype.ofEquiv (G × (G × G)) (additiveQuadrupleEquiv G).symm

/-- The exact additive K4 energy of a full finite abelian group is cubic. -/
theorem card_additiveQuadruple
    (G : Type*) [Fintype G] [AddCommGroup G] :
    Fintype.card (AdditiveQuadruple G) = Fintype.card G ^ 3 := by
  classical
  rw [Fintype.card_congr (additiveQuadrupleEquiv G)]
  simp [Fintype.card_prod]
  ring

/-- For a full two-coordinate box the exact K4 count is the sixth power of
the one-coordinate cardinality. -/
theorem card_twoDimensionalAdditiveQuadruple
    (G : Type*) [Fintype G] [AddCommGroup G] :
    Fintype.card (AdditiveQuadruple (G × G)) = Fintype.card G ^ 6 := by
  rw [card_additiveQuadruple]
  simp [Fintype.card_prod]
  ring

/-- Arithmetic behind the exact split into the two true diagonal families
and the non-diagonal parallelograms. -/
theorem diagonalOffDiagonalSplit (N : ℤ) :
    N ^ 3 - (2 * N ^ 2 - N) = N * (N - 1) ^ 2 := by
  ring

/-- If a reduced full box has `B` points and every point has `R` lifts, the
depth-reduced K4 count `B³R⁴` satisfies the exact density identity below. -/
theorem uniformLiftEnergyIdentity (B R : ℤ) :
    B * (B ^ 3 * R ^ 4) = (B * R) ^ 4 := by
  ring

/-- Arithmetic equality attained by the symmetric-window odd-frequency
completion family: weighted Cauchy has no spare constant or power. -/
theorem oddWeightedCauchySaturation (L B : ℚ) :
    (L * B / 2) ^ 2 = (B / 4) * (L ^ 2 * B - 0) := by
  ring

/-- Cauchy--Schwarz is an equality when the completed coefficient vector is
proportional to the completion-weight vector. -/
theorem proportionalCauchyEquality
    {ι : Type*} [Fintype ι] (c : ι → ℚ) (L : ℚ) :
    (∑ i, c i * (L * c i)) ^ 2 =
      (∑ i, c i ^ 2) * (∑ i, (L * c i) ^ 2) := by
  have h₁ : (∑ i, c i * (L * c i)) = L * ∑ i, c i ^ 2 := by
    calc
      (∑ i, c i * (L * c i)) = ∑ i, L * c i ^ 2 := by
        apply Finset.sum_congr rfl
        intro i hi
        ring
      _ = L * ∑ i, c i ^ 2 := by rw [Finset.mul_sum]
  have h₂ : (∑ i, (L * c i) ^ 2) = L ^ 2 * ∑ i, c i ^ 2 := by
    calc
      (∑ i, (L * c i) ^ 2) = ∑ i, L ^ 2 * c i ^ 2 := by
        apply Finset.sum_congr rfl
        intro i hi
        ring
      _ = L ^ 2 * ∑ i, c i ^ 2 := by rw [Finset.mul_sum]
  rw [h₁, h₂]
  ring

/-- An antiperiodic function has half-period correlation equal to the
negative of its zero-shift energy. -/
theorem antiPeriodicHalfCorrelation
    {G : Type*} [Fintype G] [AddCommGroup G]
    (F : G → ℂ) (H : G) (hanti : ∀ x, F (x - H) = -F x) :
    (∑ x, F x * starRingEnd ℂ (F (x - H))) =
      -(∑ x, F x * starRingEnd ℂ (F x)) := by
  simp_rw [hanti, map_neg, mul_neg, Finset.sum_neg_distrib]

/-- The branch-matrix version: antiperiodicity of the second branch negates
every cross-correlation entry at the half-period. -/
theorem antiPeriodicCrossCorrelation
    {G : Type*} [Fintype G] [AddCommGroup G]
    (F₁ F₂ : G → ℂ) (H : G) (hanti₂ : ∀ x, F₂ (x - H) = -F₂ x) :
    (∑ x, F₁ x * starRingEnd ℂ (F₂ (x - H))) =
      -(∑ x, F₁ x * starRingEnd ℂ (F₂ x)) := by
  simp_rw [hanti₂, map_neg, mul_neg, Finset.sum_neg_distrib]

/-- The two concrete coefficient choices used in the lift-fibre family
split the real and imaginary energy without loss. -/
theorem realImagEnergySplit (x y : ℝ) :
    (2 * x) ^ 2 + (-2 * y) ^ 2 = 4 * (x ^ 2 + y ^ 2) := by
  ring

/-- Exact exponent and lift-cardinality arithmetic for the first literal
character family: n = 33, n₁ = 10, η = 1. -/
theorem literalLiftNumericLedger :
    (33 - 10 - 1 : ℕ) = 22 ∧
    (33 - 3 * 10 : ℕ) = 3 ∧
    (2 * 10 - 1 + 1 : ℕ) = 20 ∧
    (2 * 10 - 1 : ℕ) = 19 ∧
    (10 + 1 - 2 : ℕ) = 9 ∧
    (2 ^ 9 : ℕ) * 2 ^ 19 = 2 ^ 28 := by
  norm_num

#print axioms stationaryRootEquation
#print axioms traceCoordinateJacobian
#print axioms stationaryChartInverse
#print axioms clearFirstK4Coordinate
#print axioms clearSecondK4Coordinate
#print axioms clearReciprocalK4Coordinate
#print axioms card_additiveQuadruple
#print axioms card_twoDimensionalAdditiveQuadruple
#print axioms diagonalOffDiagonalSplit
#print axioms uniformLiftEnergyIdentity
#print axioms oddWeightedCauchySaturation
#print axioms proportionalCauchyEquality
#print axioms antiPeriodicHalfCorrelation
#print axioms antiPeriodicCrossCorrelation
#print axioms realImagEnergySplit
#print axioms literalLiftNumericLedger

end T12CrossDK4Algebra
