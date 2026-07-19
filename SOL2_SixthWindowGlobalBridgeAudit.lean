import Erdos10.SelectedSixthPowerWindow
import Erdos10.GrowingOddBudgetThreeEndpoint
import Erdos10.SixthPowerPointwiseBound
import Mathlib.Tactic

/-!
# SOL2 audit: direct prime endpoint from one selected sixth-power window

The finite theorem isolates the extra Type-I distribution input needed to
turn the diagonal correction estimate into a prime.  The remaining theorems
audit every rational exponent in the scale comparison and an exact zero
model showing that the correction estimate alone supplies no Type-I main.
-/

open Finset
open scoped BigOperators ArithmeticFunction.vonMangoldt

namespace Erdos10.SOL2_SixthWindowGlobalBridgeAudit

open Erdos10
open Erdos10.NarrowWindowPointwiseBound
open Erdos10.PresievedVaughanAssembly

/-- A Type-I approximation to a positive main, a higher-prime-power bound,
and a strictly smaller selected correction force positive prime mass. -/
theorem primeMass_pos_of_typeI_major_and_scaled_correction
    (C : Finset ℕ) {L U R V : ℕ} {E M A B : ℝ}
    (hL : 0 < L)
    (hsplit : NarrowWindowPointwiseBound.lambdaMass C =
      NarrowWindowPointwiseBound.combinedTypeIMass C U V +
        reindexedWindowCorrection C U R V)
    (hscaled : (L : ℝ) ^ 4 *
      reindexedWindowCorrection C U R V ^ 2 ≤ E)
    (hTypeI :
      |NarrowWindowPointwiseBound.combinedTypeIMass C U V - M| ≤ A)
    (hHigher : higherPrimePowerMass C ≤ B)
    (hgap : A + B < M)
    (hdom : E < (L : ℝ) ^ 4 * (M - A - B) ^ 2) :
    0 < primeLambdaMass C := by
  let T := NarrowWindowPointwiseBound.combinedTypeIMass C U V
  let Hpp := higherPrimePowerMass C
  have hT : M - A ≤ T := by
    have h := (abs_le.mp hTypeI).1
    dsimp only [T]
    linarith
  have hpositive : 0 < T - Hpp := by
    dsimp only [Hpp]
    linarith
  have hlower : M - A - B ≤ T - Hpp := by
    dsimp only [Hpp]
    linarith
  have hlowerNonneg : 0 ≤ M - A - B := by linarith
  have hactualNonneg : 0 ≤ T - Hpp := hpositive.le
  have hsquare : (M - A - B) ^ 2 ≤ (T - Hpp) ^ 2 := by
    nlinarith
  have hLReal : (0 : ℝ) < (L : ℝ) := by exact_mod_cast hL
  have hscaledDom :
      E < (L : ℝ) ^ 4 * (T - Hpp) ^ 2 := by
    exact hdom.trans_le
      (mul_le_mul_of_nonneg_left hsquare (by positivity))
  have hcore :=
    SixthPowerPointwiseBound.primeLambdaMass_pos_of_scaled_correction
      C hL hsplit hscaled
      (show higherPrimePowerMass C <
          NarrowWindowPointwiseBound.combinedTypeIMass C U V by
        dsimp only [T, Hpp] at hpositive ⊢
        linarith)
      (by simpa only [T, Hpp] using hscaledDom)
  exact hcore

/-- Positive prime von Mangoldt mass gives a literal prime in the face. -/
theorem exists_prime_of_typeI_major_and_scaled_correction
    (C : Finset ℕ) {L U R V : ℕ} {E M A B : ℝ}
    (hL : 0 < L)
    (hsplit : NarrowWindowPointwiseBound.lambdaMass C =
      NarrowWindowPointwiseBound.combinedTypeIMass C U V +
        reindexedWindowCorrection C U R V)
    (hscaled : (L : ℝ) ^ 4 *
      reindexedWindowCorrection C U R V ^ 2 ≤ E)
    (hTypeI :
      |NarrowWindowPointwiseBound.combinedTypeIMass C U V - M| ≤ A)
    (hHigher : higherPrimePowerMass C ≤ B)
    (hgap : A + B < M)
    (hdom : E < (L : ℝ) ^ 4 * (M - A - B) ^ 2) :
    ∃ n ∈ C, Nat.Prime n := by
  have hp := primeMass_pos_of_typeI_major_and_scaled_correction
    C hL hsplit hscaled hTypeI hHigher hgap hdom
  have hcard := prime_filter_card_pos_of_primeLambdaMass_pos C hp
  obtain ⟨n, hn⟩ := Finset.card_pos.mp hcard
  exact ⟨n, (Finset.mem_filter.mp hn).1, (Finset.mem_filter.mp hn).2⟩

/-- If `a = x - floor(x/2)`, then `2a >= x`. -/
theorem le_two_mul_halfComplement (x : ℕ) :
    x ≤ 2 * (x - x / 2) := by
  have hmod := Nat.mod_lt x (by norm_num : 0 < 2)
  have hdecomp := Nat.mod_add_div x 2
  omega

/-- The sixth-power lower window endpoint is at least one half of `L^6`. -/
theorem sixthPower_le_two_mul_windowLower_add_one (L : ℕ) :
    L ^ 6 ≤
      2 * ((L ^ 5 - L ^ 5 / 2) * L + 1) := by
  have hhalf := le_two_mul_halfComplement (L ^ 5)
  calc
    L ^ 6 = L ^ 5 * L := by ring
    _ ≤ (2 * (L ^ 5 - L ^ 5 / 2)) * L :=
      Nat.mul_le_mul_right L hhalf
    _ = 2 * ((L ^ 5 - L ^ 5 / 2) * L) := by ring
    _ ≤ 2 * ((L ^ 5 - L ^ 5 / 2) * L + 1) :=
      Nat.mul_le_mul_left 2 (Nat.le_add_right _ _)

/-! ## Exact exponent ledger -/

/-- `L=N^θ` gives the selected correction the `N` exponent
`1/2-5θ`. -/
def correctionNExponent (theta : ℚ) : ℚ :=
  1 / 2 - 5 * theta

/-- At half-log diameter and the smallest diagonal scale
`θ=(1/2)/6=1/12`, the correction loses by `N^(1/12)`. -/
theorem correction_exponent_at_minimal_halfLog_scale :
    correctionNExponent (1 / 12) = 1 / 12 := by
  norm_num [correctionNExponent]

/-- The tight scale which removes every positive power of `N` is
`θ=1/10`. -/
theorem correction_exponent_at_tenth_root_scale :
    correctionNExponent (1 / 10) = 0 := by
  norm_num [correctionNExponent]

/-- Every smaller positive scale has a positive-power loss. -/
theorem correction_exponent_pos_iff_lt_tenth (theta : ℚ) :
    0 < correctionNExponent theta ↔ theta < 1 / 10 := by
  unfold correctionNExponent
  constructor <;> intro h <;> linarith

/-- At the full sixth-root scale the correction saves `N^(-1/3)`. -/
theorem correction_exponent_at_sixth_root_scale :
    correctionNExponent (1 / 6) = -(1 / 3) := by
  norm_num [correctionNExponent]

/-- With cubic face cardinality, the tenth-root correction has logarithmic
exponent `5/2`; the parity main has exponent `3`. -/
theorem tenth_root_log_exponent_ledger :
    ((3 : ℚ) / 2 + 1 = 5 / 2) ∧
      ((3 : ℚ) - 5 / 2 = 1 / 2) ∧
      ((3 : ℚ) - 2 = 1) := by
  norm_num

/-- An uncontrolled Type-I discrepancy of the full main size has exponent
three and therefore gives zero saving against the cubic main. -/
theorem typeI_full_main_saving_zero :
    (3 : ℚ) - 3 = 0 := by
  norm_num

/-! ## Exact algebraic failure coordinate -/

/-- The split and a zero correction are compatible with zero Lambda mass
and a Type-I discrepancy exactly equal to the entire parity main `2H`. -/
theorem zero_lambda_model_hits_full_typeI_error
    {H L : ℝ} (hH : 0 < H) :
    (0 : ℝ) = 0 + 0 ∧
      L ^ 4 * 0 ^ 2 ≤ 0 ∧
      |(0 : ℝ) - 2 * H| = 2 * H ∧
      ¬ (2 * H + 0 < 2 * H) := by
  constructor
  · ring
  constructor
  · norm_num
  constructor
  · rw [zero_sub, abs_neg, abs_of_pos (by positivity)]
  · linarith

/-- Restricting to any positive-size subface leaves the same equality
obstruction: its zero Type-I mass misses its parity main by `2Hsub`. -/
theorem zero_model_persists_on_subface
    {Hsub : ℝ} (hHsub : 0 < Hsub) :
    |(0 : ℝ) - 2 * Hsub| = 2 * Hsub ∧
      (2 * Hsub - |(0 : ℝ) - 2 * Hsub| = 0) := by
  constructor
  · rw [zero_sub, abs_neg, abs_of_pos (by positivity)]
  · rw [zero_sub, abs_neg, abs_of_pos (by positivity)]
    ring

#print axioms primeMass_pos_of_typeI_major_and_scaled_correction
#print axioms exists_prime_of_typeI_major_and_scaled_correction
#print axioms sixthPower_le_two_mul_windowLower_add_one
#print axioms correction_exponent_at_minimal_halfLog_scale
#print axioms correction_exponent_at_tenth_root_scale
#print axioms correction_exponent_pos_iff_lt_tenth
#print axioms correction_exponent_at_sixth_root_scale
#print axioms tenth_root_log_exponent_ledger
#print axioms zero_lambda_model_hits_full_typeI_error
#print axioms zero_model_persists_on_subface

end Erdos10.SOL2_SixthWindowGlobalBridgeAudit
