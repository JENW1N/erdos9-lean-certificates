import Mathlib

/-!
# Algebraic certificate for the corrected joint census

The CRT input in the companion Markdown identifies a joint orbit with a
product of local orbit pairs when the local orders are pairwise coprime.
This file certifies the resulting finite-average factorization, the local
floor inequality, and positivity of every fixed omitted-prime term.
-/

namespace SOL2JointCensusAlgebra

theorem sumProductFactorization
    {A B : Type*} [Fintype A] [Fintype B]
    (f : A → ℚ) (g : B → ℚ) :
    (∑ z : A × B, f z.1 * g z.2) =
      (∑ a : A, f a) * (∑ b : B, g b) := by
  rw [Finset.sum_mul_sum, Fintype.sum_prod_type]

theorem averageProductFactorization
    {A B : Type*} [Fintype A] [Fintype B]
    (f : A → ℚ) (g : B → ℚ) :
    (∑ z : A × B, f z.1 * g z.2) /
        ((Fintype.card A : ℚ) * Fintype.card B) =
      ((∑ a : A, f a) / Fintype.card A) *
      ((∑ b : B, g b) / Fintype.card B) := by
  rw [sumProductFactorization]
  simp only [div_eq_mul_inv]
  ring

theorem localJointFloor
    {p d nu : ℚ}
    (hp : 1 < p) (hd : 1 ≤ d) (hnu : nu ≤ d) :
    p / (p - 1) * (1 - nu / d ^ 2) ≥
      p / (p - 1) * (1 - 1 / d) := by
  have hpden : 0 < p - 1 := sub_pos.mpr hp
  have hppos : 0 ≤ p / (p - 1) := by positivity
  have hdpos : 0 < d := lt_of_lt_of_le (by norm_num) hd
  have hd2pos : 0 < d ^ 2 := sq_pos_of_pos hdpos
  have hfrac : nu / d ^ 2 ≤ 1 / d := by
    rw [div_le_div_iff₀ hd2pos hdpos]
    nlinarith
  exact mul_le_mul_of_nonneg_left (sub_le_sub_left hfrac 1) hppos

theorem localJointFloorPositive
    {p d : ℚ} (hp : 1 < p) (hd : 1 < d) :
    0 < p / (p - 1) * (1 - 1 / d) := by
  have hpden : 0 < p - 1 := sub_pos.mpr hp
  have hdpos : 0 < d := lt_trans (by norm_num) hd
  have hone : 0 < 1 - 1 / d := by
    rw [sub_pos]
    exact (div_lt_one hdpos).2 hd
  exact mul_pos (div_pos (lt_trans (by norm_num) hp) hpden) hone

theorem fixedOmittedPrimePositive
    {p d : ℚ} (hp : 2 < p) (hd : 0 < d) :
    0 < 1 / ((p - 2) * d ^ 2) := by
  have h2 : 0 < p - 2 := sub_pos.mpr hp
  have hd2 : 0 < d ^ 2 := by positivity
  exact div_pos one_pos (mul_pos h2 hd2)

theorem fermatRatio :
    ((20643525 : ℚ) / 33554432) /
      ((65535 : ℚ) / 524288) = 315 / 64 := by
  norm_num

#print axioms sumProductFactorization
#print axioms averageProductFactorization
#print axioms localJointFloor
#print axioms localJointFloorPositive
#print axioms fixedOmittedPrimePositive
#print axioms fermatRatio

end SOL2JointCensusAlgebra
