import Erdos10.SelectedSixthPowerWindow
import Erdos10.GrowingOddBudgetThreeVaughan
import Erdos10.PowerScaleSingletonVaughan
import Mathlib.Tactic

/-!
# SOL2 audit: diameter collapse in the selected sixth-power window

The complete budget-three face has diameter below `2^m`.  Consequently,
once the sixth-power divisor window begins above that diameter, its literal
divisibility square energy is diagonal.  Combining this with the selected
window estimate removes the entire off-diagonal correction term.
-/

open Finset
open scoped BigOperators ArithmeticFunction.Moebius
  ArithmeticFunction.vonMangoldt

namespace Erdos10.SOL2_SixthPowerDiameterCollapseAudit

open Erdos10
open Erdos10.GrowingOddBudgetThreeVaughan
open Erdos10.NarrowWindowPointwiseBound
open Erdos10.PowerScaleSingletonVaughan
open Erdos10.SelectedSixthPowerWindow

/-- Self-contained copy of the newly landed diameter fact, so this audit
depends only on already built modules. -/
theorem completeOddBudgetThreeFace_dist_lt_SOL2
    {N m x y : ℕ} (hm : 1 ≤ m) (hN : 2 ^ m ≤ N)
    (hx : x ∈ completeOddBudgetThreeFace N m)
    (hy : y ∈ completeOddBudgetThreeFace N m) :
    Nat.dist x y < 2 ^ m := by
  rcases Finset.mem_image.mp hx with ⟨s, hs, rfl⟩
  rcases Finset.mem_image.mp hy with ⟨t, ht, rfl⟩
  have hslt := evenBudgetThreeOffset_lt_two_pow hm hs
  have htlt := evenBudgetThreeOffset_lt_two_pow hm ht
  have hsN : s ≤ N := hslt.le.trans hN
  have htN : t ≤ N := htlt.le.trans hN
  rcases le_total s t with hst | hts
  · have hsub : N - t ≤ N - s := Nat.sub_le_sub_left hst N
    rw [Nat.dist_eq_sub_of_le_right hsub]
    omega
  · have hsub : N - s ≤ N - t := Nat.sub_le_sub_left hts N
    rw [Nat.dist_eq_sub_of_le hsub]
    omega

/-- If the lower endpoint of the divisor window exceeds the face diameter,
the off-diagonal quotient in the exact distance bound is zero. -/
theorem completeFace_sixthPower_energy_diagonal
    {N m L : ℕ} (hm : 1 ≤ m) (hN : 2 ^ m < N)
    (hdiameter :
      2 ^ m ≤ (L ^ 5 - L ^ 5 / 2) * L + 1) :
    let a := L ^ 5 - L ^ 5 / 2
    let H := ∑ j ∈ Finset.range 4, Nat.choose (m - 1) j
    divisibilitySquareEnergy (completeOddBudgetThreeFace N m)
        (Finset.Ioc (a * L) (L ^ 6)) ≤
      H * (N / (a * L + 1)) := by
  dsimp only
  let C := completeOddBudgetThreeFace N m
  let D := (L ^ 5 - L ^ 5 / 2) * L
  let H := ∑ j ∈ Finset.range 4, Nat.choose (m - 1) j
  have hpos : ∀ x ∈ C, 0 < x := by
    intro x hx
    have htwo := completeOddBudgetThreeFace_two_le hm hN x hx
    omega
  have hcardC : C.card = H := by
    simpa only [C, H] using card_completeOddBudgetThreeFace hm hN.le
  have hdiam : ∀ x ∈ C, ∀ y ∈ C, x ≠ y →
      Nat.dist x y ≤ 2 ^ m - 1 := by
    intro x hx y hy hxy
    have hlt := completeOddBudgetThreeFace_dist_lt_SOL2 hm hN.le hx hy
    omega
  have hupper : ∀ x ∈ C, x ≤ N := by
    intro x hx
    rcases Finset.mem_image.mp hx with ⟨s, hs, rfl⟩
    exact Nat.sub_le N s
  have hdistance := divisibilitySquareEnergy_le_card_height_diameter
    C D (L ^ 6) N (2 ^ m - 1) hpos hupper hdiam
  have hzero : (2 ^ m - 1) / (D + 1) = 0 := by
    apply Nat.div_eq_of_lt
    dsimp only [D]
    omega
  simpa only [C, D, H, hcardC, hzero, Nat.mul_zero, Nat.add_zero]
    using hdistance

/-- The selected Vaughan correction inherits the diagonal energy bound.
This is the exact finite inequality; no asymptotic estimate is used. -/
theorem firstWindow_correction_diagonal
    {N m L : ℕ} (hm : 1 ≤ m) (hN : 2 ^ m < N)
    (hL : 2 ≤ L)
    (hupper : ∀ n ∈ completeOddBudgetThreeFace N m, n ≤ N)
    (hnear : ∀ n ∈ completeOddBudgetThreeFace N m,
      N / (((L ^ 5 - L ^ 5 / 2) * L) + 1) < n)
    (hdiameter :
      2 ^ m ≤ (L ^ 5 - L ^ 5 / 2) * L + 1) :
    let C := completeOddBudgetThreeFace N m
    let q := L ^ 5 / 2
    let a := L ^ 5 - q
    let j := firstSixthPowerWindow C hL
      (fun n hn ↦ by
        have htwo := completeOddBudgetThreeFace_two_le hm hN n hn
        omega)
      hupper hnear
    let U := (a + j) * L
    let R := U + L
    let V := N / (R + 1)
    let H := ∑ i ∈ Finset.range 4, Nat.choose (m - 1) i
    (L : ℝ) ^ 4 * reindexedWindowCorrection C U R V ^ 2 ≤
      3 * Real.log (N : ℝ) ^ 2 *
        ((H * (N / (a * L + 1)) : ℕ) : ℝ) := by
  dsimp only
  let C := completeOddBudgetThreeFace N m
  let q := L ^ 5 / 2
  let a := L ^ 5 - q
  have hpos : ∀ n ∈ C, 0 < n := by
    intro n hn
    have htwo := completeOddBudgetThreeFace_two_le hm hN n hn
    omega
  obtain ⟨_split, hcorrection, _lower, _window⟩ :=
    firstSixthPowerWindow_global_correction C hL hpos hupper hnear
  have henergy := completeFace_sixthPower_energy_diagonal
    hm hN hdiameter
  dsimp only at henergy
  have henergyReal :
      (divisibilitySquareEnergy C
        (Finset.Ioc (a * L) (L ^ 6)) : ℝ) ≤
      ((
        (∑ i ∈ Finset.range 4, Nat.choose (m - 1) i) *
          (N / (a * L + 1)) : ℕ) : ℝ) := by
    exact_mod_cast henergy
  exact hcorrection.trans
    (mul_le_mul_of_nonneg_left henergyReal (by positivity))

/-- On a genuine half-logarithmic face, `2^(m+1) ≤ N` supplies both the
candidate-height and near-target hypotheses automatically.  Thus the
diameter condition is the only additional scale inequality. -/
theorem firstWindow_correction_diagonal_halfLog
    {N m L : ℕ} (hm : 1 ≤ m) (hhalf : 2 ^ (m + 1) ≤ N)
    (hL : 2 ≤ L)
    (hdiameter :
      2 ^ m ≤ (L ^ 5 - L ^ 5 / 2) * L + 1) :
    let C := completeOddBudgetThreeFace N m
    let q := L ^ 5 / 2
    let a := L ^ 5 - q
    let hN : 2 ^ m < N := by
      rw [pow_succ] at hhalf
      have hpowPos : 0 < 2 ^ m := pow_pos (by omega) m
      omega
    let hupper : ∀ n ∈ C, n ≤ N := by
      intro n hn
      rcases Finset.mem_image.mp hn with ⟨s, hs, rfl⟩
      exact Nat.sub_le N s
    let hnear : ∀ n ∈ C, N / (a * L + 1) < n := by
      intro n hn
      rcases Finset.mem_image.mp hn with ⟨s, hs, rfl⟩
      have hslt := evenBudgetThreeOffset_lt_two_pow hm hs
      have hpowTwo : 2 ≤ 2 ^ m := by
        have := Nat.pow_le_pow_right (by omega : 0 < 2) hm
        simpa using this
      have htwoDen : 2 ≤ a * L + 1 :=
        hpowTwo.trans hdiameter
      have hquot : N / (a * L + 1) ≤ N / 2 :=
        Nat.div_le_div_left htwoDen (by omega)
      have hdouble : 2 ^ m * 2 ≤ N := by
        simpa [pow_succ] using hhalf
      have hsN : s ≤ N := hslt.le.trans (by omega)
      omega
    let j := firstSixthPowerWindow C hL
      (fun n hn ↦ by
        have htwo := completeOddBudgetThreeFace_two_le hm hN n hn
        omega)
      hupper hnear
    let U := (a + j) * L
    let R := U + L
    let V := N / (R + 1)
    let H := ∑ i ∈ Finset.range 4, Nat.choose (m - 1) i
    (L : ℝ) ^ 4 * reindexedWindowCorrection C U R V ^ 2 ≤
      3 * Real.log (N : ℝ) ^ 2 *
        ((H * (N / (a * L + 1)) : ℕ) : ℝ) := by
  dsimp only
  have hN : 2 ^ m < N := by
    rw [pow_succ] at hhalf
    have hpowPos : 0 < 2 ^ m := pow_pos (by omega) m
    omega
  let C := completeOddBudgetThreeFace N m
  have hupper : ∀ n ∈ C, n ≤ N := by
    intro n hn
    rcases Finset.mem_image.mp hn with ⟨s, hs, rfl⟩
    exact Nat.sub_le N s
  have hnear : ∀ n ∈ C,
      N / (((L ^ 5 - L ^ 5 / 2) * L) + 1) < n := by
    intro n hn
    rcases Finset.mem_image.mp hn with ⟨s, hs, rfl⟩
    have hslt := evenBudgetThreeOffset_lt_two_pow hm hs
    have hpowTwo : 2 ≤ 2 ^ m := by
      have := Nat.pow_le_pow_right (by omega : 0 < 2) hm
      simpa using this
    have htwoDen : 2 ≤ (L ^ 5 - L ^ 5 / 2) * L + 1 :=
      hpowTwo.trans hdiameter
    have hquot :
        N / ((L ^ 5 - L ^ 5 / 2) * L + 1) ≤ N / 2 :=
      Nat.div_le_div_left htwoDen (by omega)
    have hdouble : 2 ^ m * 2 ≤ N := by
      simpa [pow_succ] using hhalf
    have hsN : s ≤ N := hslt.le.trans (by omega)
    omega
  exact firstWindow_correction_diagonal hm hN hL hupper hnear hdiameter

/-- At the scale `L^6 = N`, the factor `N / L^(6+4)` in the
correction-square bound has exact `N`-exponent `-2/3`. -/
theorem correction_square_N_exponent :
    (1 : ℚ) - (6 + 4) / 6 = -(2 / 3) := by
  norm_num

/-- Taking the square root gives an exact `N^(-1/3)` correction saving. -/
theorem correction_N_exponent :
    (-(2 / 3) : ℚ) / 2 = -(1 / 3) := by
  norm_num

/-- If the face cardinality has logarithmic exponent `3`, then the
correction has logarithmic exponent `(3+2)/2 = 5/2`, one half below the
cubic main term. -/
theorem correction_relative_log_exponent :
    ((3 + 2 : ℚ) / 2) - 3 = -(1 / 2) := by
  norm_num

#print axioms completeFace_sixthPower_energy_diagonal
#print axioms firstWindow_correction_diagonal
#print axioms firstWindow_correction_diagonal_halfLog
#print axioms correction_square_N_exponent
#print axioms correction_N_exponent
#print axioms correction_relative_log_exponent

end Erdos10.SOL2_SixthPowerDiameterCollapseAudit
