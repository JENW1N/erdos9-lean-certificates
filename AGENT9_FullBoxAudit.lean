import Mathlib.Tactic

/-!
# Agent 9: formal algebra behind the full two-frequency audit

The analytic kernel is handled in `AGENT9_VERIFY.md`.  This file certifies the
finite reindexing that deletes one apparent dual direction, the exact pullback
energy, and the RMS lower bound forced by Parseval.
-/

namespace Agent9FullBoxAudit

/-- The change of variables `z = k₁*y` makes a two-leg multiplicative phase
depend on the product `k₁*k₂`. -/
theorem two_leg_reindex
    {G A : Type*} [Fintype G] [CommGroup G] [AddCommMonoid A]
    (f : G → G → A) (k₁ k₂ : G) :
    (∑ y : G, f (k₁ * y) (k₂ * y⁻¹)) =
      ∑ z : G, f z ((k₁ * k₂) * z⁻¹) := by
  classical
  apply Fintype.sum_equiv (Equiv.mulLeft k₁)
  intro y
  change f (k₁ * y) (k₂ * y⁻¹) =
    f (k₁ * y) ((k₁ * k₂) * (k₁ * y)⁻¹)
  congr 1
  symm
  rw [mul_inv_rev]
  calc
    (k₁ * k₂) * (y⁻¹ * k₁⁻¹) = (k₁ * k₁⁻¹) * (k₂ * y⁻¹) := by ac_rfl
    _ = k₂ * y⁻¹ := by simp

/-- Pulling a pointwise unit-modulus function back through multiplication on
`G × G` has exact squared L2 mass `|G|²`. -/
theorem multiplication_pullback_energy
    {G : Type*} [Fintype G] [Group G]
    (F : G → ℂ) (hflat : ∀ u, ‖F u‖ = 1) :
    (∑ p : G × G, ‖F (p.1 * p.2)‖ ^ 2) =
      (Fintype.card G : ℝ) ^ 2 := by
  simp only [hflat, one_pow, Finset.sum_const, Finset.card_univ,
    Fintype.card_prod, nsmul_eq_mul, Nat.cast_mul, Nat.cast_one, mul_one]
  ring

/-- An exact Parseval identity forces one Fourier coefficient to be at least
the root-mean-square size. -/
theorem exists_norm_ge_of_parseval
    {ι : Type*} [Fintype ι] [Nonempty ι]
    (T : ι → ℂ) (R : ℝ)
    (henergy : (∑ i, ‖T i‖ ^ 2) = (Fintype.card ι : ℝ) * R ^ 2) :
    ∃ i, R ≤ ‖T i‖ := by
  by_contra h
  push_neg at h
  have hsq : ∀ i : ι, ‖T i‖ ^ 2 < R ^ 2 := by
    intro i
    have hn : 0 ≤ ‖T i‖ := norm_nonneg _
    nlinarith [h i]
  have hsum : (∑ i, ‖T i‖ ^ 2) < ∑ _i : ι, R ^ 2 := by
    exact Finset.sum_lt_sum_of_nonempty Finset.univ_nonempty
      (fun i _hi ↦ hsq i)
  rw [henergy] at hsum
  simpa [Finset.sum_const, nsmul_eq_mul] using hsum

/-- With `Q²` frequency pairs and Parseval energy `Q⁴/4`, some coefficient
has size at least `Q/2`; this excludes a uniform `O(sqrt Q)` full-box bound. -/
theorem full_box_linear_peak
    {ι : Type*} [Fintype ι] [Nonempty ι]
    (T : ι → ℂ) (Q : ℝ)
    (henergy : (∑ i, ‖T i‖ ^ 2) =
      (Fintype.card ι : ℝ) * (Q / 2) ^ 2) :
    ∃ i, Q / 2 ≤ ‖T i‖ := by
  exact exists_norm_ge_of_parseval T (Q / 2) henergy

#print axioms two_leg_reindex
#print axioms multiplication_pullback_energy
#print axioms exists_norm_ge_of_parseval
#print axioms full_box_linear_peak

end Agent9FullBoxAudit
