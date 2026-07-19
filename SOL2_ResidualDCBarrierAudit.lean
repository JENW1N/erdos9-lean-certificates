import Mathlib

namespace SOL2ResidualDCBarrierAudit

open Finset
open scoped BigOperators

def strictDCValue : ℚ := -(167 / 40)

def strictDCRow {P C : Type*} (_p : P) (_n : C) : ℚ :=
  strictDCValue

theorem barrier_square :
    (333 / 80 : ℚ) ^ 2 = 110889 / 6400 := by
  norm_num

theorem strict_dc_gap :
    (167 / 40 : ℚ) - 333 / 80 = 1 / 80 := by
  norm_num

theorem strict_dc_below_barrier :
    strictDCValue < -(333 / 80 : ℚ) := by
  norm_num [strictDCValue]

theorem strict_dc_square :
    strictDCValue ^ 2 = 27889 / 1600 := by
  norm_num [strictDCValue]

theorem strict_energy_clearance :
    (27889 / 1600 : ℚ) - 110889 / 6400 = 667 / 6400 := by
  norm_num

theorem current_window_width :
    (25 / 32 : ℚ) - 3 / 4 = 1 / 32 := by
  norm_num

theorem window_contraction :
    (11 / 14 : ℚ) - 25 / 32 = 1 / 224 := by
  norm_num

theorem strict_dc_sum
    {P C : Type*} [Fintype C] (p : P) :
    (∑ n : C, strictDCRow p n) =
      strictDCValue * (Fintype.card C : ℚ) := by
  simp [strictDCRow, mul_comm]

theorem strict_dc_energy
    {P C : Type*} [Fintype C] (p : P) :
    (∑ n : C, strictDCRow p n ^ 2) =
      (27889 / 1600 : ℚ) * (Fintype.card C : ℚ) := by
  simp [strictDCRow, strict_dc_square, mul_comm]

theorem strict_dc_cross_gram
    {P C : Type*} [Fintype C] (p p' : P) :
    (∑ n : C, strictDCRow p n * strictDCRow p' n) =
      (27889 / 1600 : ℚ) * (Fintype.card C : ℚ) := by
  simp [strictDCRow, strictDCValue]
  ring

theorem strict_dc_transverse_zero
    {P C : Type*} [Fintype C] (p : P) :
    (∑ n : C,
      (strictDCRow p n - strictDCValue) ^ 2) = 0 := by
  simp [strictDCRow]

theorem strict_dc_pooled_energy
    {P C : Type*} [Fintype P] [Fintype C] :
    (∑ n : C, (∑ p : P, strictDCRow p n) ^ 2) =
      (27889 / 1600 : ℚ) * (Fintype.card P : ℚ) ^ 2 *
        (Fintype.card C : ℚ) := by
  simp [strictDCRow, strictDCValue]
  ring

theorem rank_one_quadratic_form_nonneg
    {P C : Type*} [Fintype P] [Fintype C]
    (a : P → ℚ) :
    0 ≤ (27889 / 1600 : ℚ) * (Fintype.card C : ℚ) *
      (∑ p : P, a p) ^ 2 := by
  positivity

theorem normalized_cross_correlation_one :
    (27889 / 1600 : ℚ) /
      Real.sqrt ((27889 / 1600 : ℚ) * (27889 / 1600 : ℚ)) = 1 := by
  norm_num

end SOL2ResidualDCBarrierAudit
