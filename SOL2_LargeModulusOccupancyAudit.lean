import Erdos10.QuarterPowerScalePackage
import Erdos10.RecursiveLogIncidenceMarkedRows
import Erdos10.NarrowWindowDivisorGain
import Mathlib.Tactic

open Finset

namespace SOL2LargeModulusOccupancyAudit

open Erdos10.NarrowWindowDivisorGain
open Erdos10.QuarterOddFaceHigherPrimePowerBound
open Erdos10.QuarterPowerScalePackage
open Erdos10.RecursiveLogIncidenceMarkedRows

/-- A divisor row inside an interval of diameter `D` has at most one
member as soon as the divisor is larger than `D`. -/
theorem actualDivisorRow_card_le_one_of_interval
    {C : Finset ℕ} {L D r : ℕ}
    (hinterval : ∀ n ∈ C, L ≤ n ∧ n ≤ L + D)
    (hr : D < r) :
    (actualDivisorRow C id r).card ≤ 1 := by
  apply Finset.card_le_one.mpr
  intro x hx y hy
  simp only [actualDivisorRow, Finset.mem_filter, id_eq] at hx hy
  have hxInterval := hinterval x hx.1
  have hyInterval := hinterval y hy.1
  have hdistLe : Nat.dist x y ≤ D := by
    rcases le_total x y with hxy | hyx
    · rw [Nat.dist_eq_sub_of_le hxy]
      omega
    · rw [Nat.dist_eq_sub_of_le_right hyx]
      omega
  by_contra hxy
  have hdistPos : 0 < Nat.dist x y := Nat.dist_pos_of_ne hxy
  have hdistDvd : r ∣ Nat.dist x y :=
    dvd_distance_of_dvd_both hx.2.2 hy.2.2
  have hrLe : r ≤ Nat.dist x y := Nat.le_of_dvd hdistPos hdistDvd
  omega

/-- A finite subset of an integer interval of diameter `D` has at most
`D+1` members, and hence at most `r` members when `D<r`. -/
theorem card_le_modulus_of_interval_and_span_lt
    {C : Finset ℕ} {L D r : ℕ}
    (hinterval : ∀ n ∈ C, L ≤ n ∧ n ≤ L + D)
    (hr : D < r) :
    C.card ≤ r := by
  have hsubset : C ⊆ Finset.Icc L (L + D) := by
    intro n hn
    exact Finset.mem_Icc.mpr (hinterval n hn)
  have hcard : C.card ≤ (Finset.Icc L (L + D)).card :=
    Finset.card_le_card hsubset
  have hintervalCard : (Finset.Icc L (L + D)).card = D + 1 := by
    simp only [Nat.card_Icc]
    omega
  rw [hintervalCard] at hcard
  omega

/-- On the packaged quarter odd face, every modulus larger than the
literal face span occupies at most one candidate. -/
theorem quarter_actualDivisorRow_card_le_one_of_span_lt
    {N r : ℕ} (data : PackageData N)
    (hr : quarterOddFaceSpan data.t N < r) :
    (actualDivisorRow data.C id r).card ≤ 1 := by
  exact actualDivisorRow_card_le_one_of_interval
    data.candidate_exact_interval hr

/-- The same interval count shows that every modulus beyond the face span
also dominates the total candidate count. -/
theorem quarter_candidate_card_le_modulus_of_span_lt
    {N r : ℕ} (data : PackageData N)
    (hr : quarterOddFaceSpan data.t N < r) :
    data.C.card ≤ r := by
  exact card_le_modulus_of_interval_and_span_lt
    data.candidate_exact_interval hr

/-- A centered real row with occupancy in `[0,1]` is bounded by `1+x`
around every nonnegative center `x`. -/
theorem abs_sub_le_one_add_of_mem_unit_interval
    {m x : ℝ} (hm0 : 0 ≤ m) (hm1 : m ≤ 1) (hx : 0 ≤ x) :
    |m - x| ≤ 1 + x := by
  rw [abs_le]
  constructor <;> linarith

/-- Large-modulus occupancy converts the centered divisor row to the
explicit envelope `1 + |C|/r`. -/
theorem abs_centered_quarter_actualDivisorRow_le_one_add
    {N r : ℕ} (data : PackageData N)
    (hr : quarterOddFaceSpan data.t N < r) :
    |((actualDivisorRow data.C id r).card : ℝ) -
        (data.C.card : ℝ) / r| ≤
      1 + (data.C.card : ℝ) / r := by
  apply abs_sub_le_one_add_of_mem_unit_interval
  · positivity
  · exact_mod_cast
      quarter_actualDivisorRow_card_le_one_of_span_lt data hr
  · positivity

/-- If the modulus also dominates the candidate count, the centered row
has the uniform numerical bound two. -/
theorem abs_centered_quarter_actualDivisorRow_le_two
    {N r : ℕ} (data : PackageData N)
    (hr : quarterOddFaceSpan data.t N < r) :
    |((actualDivisorRow data.C id r).card : ℝ) -
        (data.C.card : ℝ) / r| ≤ 2 := by
  have hrPos : (0 : ℝ) < r := by
    exact_mod_cast (lt_of_le_of_lt (Nat.zero_le _) hr)
  have hratio : (data.C.card : ℝ) / r ≤ 1 := by
    apply (div_le_one hrPos).2
    exact_mod_cast quarter_candidate_card_le_modulus_of_span_lt data hr
  exact (abs_centered_quarter_actualDivisorRow_le_one_add data hr).trans
    (by linarith)

/-- A nonnegative coefficient bounded by `J` contributes at most `2J`
on one such large row. -/
theorem weighted_centered_quarter_actualDivisorRow_le_two_mul
    {N r : ℕ} (data : PackageData N)
    (hr : quarterOddFaceSpan data.t N < r)
    {coefficient J : ℝ}
    (hcoefficient0 : 0 ≤ coefficient)
    (hcoefficientJ : coefficient ≤ J) :
    coefficient *
        |((actualDivisorRow data.C id r).card : ℝ) -
          (data.C.card : ℝ) / r| ≤
      2 * J := by
  calc
    coefficient *
          |((actualDivisorRow data.C id r).card : ℝ) -
            (data.C.card : ℝ) / r|
        ≤ coefficient * 2 :=
      mul_le_mul_of_nonneg_left
        (abs_centered_quarter_actualDivisorRow_le_two data hr)
        hcoefficient0
    _ ≤ J * 2 := mul_le_mul_of_nonneg_right hcoefficientJ (by norm_num)
    _ = 2 * J := by ring

/-- The resulting single-row power is `J^1`, so the explicit saving
against a `J^12` quarter-face main term is eleven powers of `J`. -/
theorem single_large_row_exponent_ledger :
    (1 : ℚ) + 0 = 1 ∧
    12 - 1 = 11 := by
  norm_num

end SOL2LargeModulusOccupancyAudit
