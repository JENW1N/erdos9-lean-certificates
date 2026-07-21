import Mathlib.Tactic

/-!
# SOL2: prime-modulus aggregate obstruction

The definitions below are independent of the pre-existing Erdos10 library.
They formalize the prime-modulus portion of the one-prime Hardy coefficient
after a finite tuple family is aggregated first.
-/

open Finset
open scoped BigOperators

namespace SOL2FreshSwarmFKMCrossreadAudit

/-- The one-prime Ramanujan coefficient at a prime modulus. -/
noncomputable def primeLocalCoefficient (p r : ℕ) : ℚ :=
  if p ∣ r then -1 else 1 / ((p - 1 : ℕ) : ℚ)

/-- The number of residuals in the zero fiber modulo `p`. -/
def primeZeroFiberCard
    {ι : Type*} [DecidableEq ι]
    (p : ℕ) (F : Finset ι) (residual : ι → ℕ) : ℕ :=
  (F.filter fun x ↦ p ∣ residual x).card

/-- The prime-modulus aggregate of a finite residual family. -/
noncomputable def primeLocalAggregate
    {ι : Type*} [DecidableEq ι]
    (p : ℕ) (F : Finset ι) (residual : ι → ℕ) : ℚ :=
  ∑ x in F, primeLocalCoefficient p (residual x)

/-- If every positive residual is less than the prime modulus, every local
coefficient has the same positive sign, and the aggregate is explicit. -/
theorem primeLocalAggregate_eq_card_div_of_residual_lt
    {ι : Type*} [DecidableEq ι]
    {p : ℕ} (hp : Nat.Prime p)
    (F : Finset ι) (residual : ι → ℕ)
    (hpositive : ∀ x ∈ F, 0 < residual x)
    (hlt : ∀ x ∈ F, residual x < p) :
    primeLocalAggregate p F residual =
      (F.card : ℚ) / ((p - 1 : ℕ) : ℚ) := by
  classical
  unfold primeLocalAggregate
  calc
    (∑ x in F, primeLocalCoefficient p (residual x)) =
        ∑ x in F, 1 / ((p - 1 : ℕ) : ℚ) := by
      apply Finset.sum_congr rfl
      intro x hx
      unfold primeLocalCoefficient
      have hnot : ¬ p ∣ residual x := by
        intro hdiv
        have hle : p ≤ residual x :=
          Nat.le_of_dvd (hpositive x hx) hdiv
        exact (not_le_of_gt (hlt x hx)) hle
      simp [hnot]
    _ = (F.card : ℚ) / ((p - 1 : ℕ) : ℚ) := by
      rw [Finset.sum_const, nsmul_eq_mul, mul_one_div]

/-- The displayed aggregate is strictly positive. -/
theorem primeLocalAggregate_pos_of_residual_lt
    {ι : Type*} [DecidableEq ι]
    {p : ℕ} (hp : Nat.Prime p)
    (F : Finset ι) (residual : ι → ℕ)
    (hF : F.Nonempty)
    (hpositive : ∀ x ∈ F, 0 < residual x)
    (hlt : ∀ x ∈ F, residual x < p) :
    0 < primeLocalAggregate p F residual := by
  rw [primeLocalAggregate_eq_card_div_of_residual_lt hp F residual
    hpositive hlt]
  have hcard : 0 < (F.card : ℚ) := by
    exact_mod_cast Finset.card_pos.mpr hF
  have hden : 0 < ((p - 1 : ℕ) : ℚ) := by
    exact_mod_cast Nat.sub_pos_of_lt hp.one_lt
  positivity

#print axioms primeLocalAggregate_eq_card_div_of_residual_lt
#print axioms primeLocalAggregate_pos_of_residual_lt

end SOL2FreshSwarmFKMCrossreadAudit
