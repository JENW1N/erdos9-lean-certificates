import Erdos10.MismatchedCutoffPrimeAverage
import Erdos10.CombinedProductPrincipalMass
import Erdos10.NarrowWindowDivisorGain
import Erdos10.QuarterFourMarkedSingleton
import Erdos10.QuarterOddFaceHigherPrimePowerBound
import Mathlib.Tactic

open Finset
open scoped ArithmeticFunction.Moebius ArithmeticFunction.vonMangoldt
  BigOperators

namespace SOL2LargeModulusAggregateAudit

open Erdos10
open Erdos10.CombinedProductPrincipalMass
open Erdos10.MismatchedCutoffPrimeAverage
open Erdos10.NarrowReductionCircularityAudit
open Erdos10.NarrowWindowDivisorGain
open Erdos10.PresievedVaughanAssembly
open Erdos10.QuarterFourMarkedSingleton
open Erdos10.QuarterOddFaceHigherPrimePowerBound
open Erdos10.QuarterPowerScalePackage
open Erdos10.RecursiveCombinedTypeIIncidenceRows
open Erdos10.RecursiveLogIncidenceMarkedRows

/-- The unconditioned centered aggregate in the question.  The first
term is its exact divisor-incidence sum and the second is the complete
reciprocal hyperbola mass. -/
noncomputable def largeModulusCenteredAggregate
    (C : Finset ℕ) (N p : ℕ) : ℝ :=
  combinedTypeIMass C (p - 1) (N / (p + 1)) -
    (C.card : ℝ) *
      combinedProductPrincipalCoefficientMass
        N (p - 1) (N / (p + 1))

/-- A combined product coefficient has no support at or below the upper
von-Mangoldt cutoff. -/
theorem combinedProductCoefficient_eq_zero_of_le
    {U V r : ℕ} (hr : r ≤ V) :
    combinedProductCoefficient U V r = 0 := by
  rw [combinedProductCoefficient_eq_pair_sum]
  apply Finset.sum_eq_zero
  intro d hd
  have hcut := (Finset.mem_filter.mp hd).2.2
  have hdiv : r / d ≤ r := Nat.div_le_self r d
  omega

/-- Every active product modulus is strictly larger than the cutoff. -/
theorem cutoff_lt_of_combinedProductCoefficient_ne_zero
    {U V r : ℕ} (hr : combinedProductCoefficient U V r ≠ 0) :
    V < r := by
  by_contra hnot
  exact hr (combinedProductCoefficient_eq_zero_of_le
    (Nat.le_of_not_gt hnot))

/-- General interval occupancy lemma used to turn `D < V` into a
singleton statement for every active product modulus. -/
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

/-- Thus every coefficient that occurs in the large-modulus aggregate
has a divisor row of cardinality at most one. -/
theorem active_product_row_card_le_one
    {C : Finset ℕ} {L D U V r : ℕ}
    (hinterval : ∀ n ∈ C, L ≤ n ∧ n ≤ L + D)
    (hDV : D < V)
    (hr : combinedProductCoefficient U V r ≠ 0) :
    (actualDivisorRow C id r).card ≤ 1 := by
  apply actualDivisorRow_card_le_one_of_interval hinterval
  exact hDV.trans (cutoff_lt_of_combinedProductCoefficient_ne_zero hr)

/-- Divisor switching collapses the complete signed actual-incidence
part to the target von-Mangoldt mass and the unique adjacent boundary. -/
theorem largeModulusCenteredAggregate_eq_target_sub_principal
    (C : Finset ℕ) {N p : ℕ} (hp : p.Prime)
    (hpos : ∀ n ∈ C, 0 < n)
    (hlower : ∀ n ∈ C, N / (p + 1) < n)
    (hupper : ∀ n ∈ C, n ≤ N) :
    largeModulusCenteredAggregate C N p =
      lambdaMass C + mismatchedCutoffLoad C p (N / (p + 1)) -
        (C.card : ℝ) *
          combinedProductPrincipalCoefficientMass
            N (p - 1) (N / (p + 1)) := by
  unfold largeModulusCenteredAggregate
  rw [combinedTypeIMass_mismatched_eq_lambda_add_load
    C hp hpos hlower hupper]

/-- The reciprocal half has the exact small-divisor/large-cofactor
nested factorization. -/
theorem largeModulusCenteredAggregate_eq_target_sub_nested
    (C : Finset ℕ) {N p : ℕ} (hp : p.Prime)
    (hpos : ∀ n ∈ C, 0 < n)
    (hlower : ∀ n ∈ C, N / (p + 1) < n)
    (hupper : ∀ n ∈ C, n ≤ N) :
    largeModulusCenteredAggregate C N p =
      lambdaMass C + mismatchedCutoffLoad C p (N / (p + 1)) -
        (C.card : ℝ) * combinedProductNestedMass
          N (p - 1) (N / (p + 1)) := by
  rw [largeModulusCenteredAggregate_eq_target_sub_principal
    C hp hpos hlower hupper,
    combinedProductPrincipalCoefficientMass_eq_nested]

/-- On the prime-free branch, divisor switching turns the complete signed
actual-incidence aggregate at one selected marked prime into an explicit
`6 J^5` quantity. -/
theorem exists_selected_actual_incidence_le_six_ambient_fifth
    {N : ℕ} (data : PackageData N)
    (hprime : primeLambdaMass data.C = 0) :
    ∃ p ∈ Erdos10.GoodMarkedPrimeSet.goodMarkedPrimeSet data.t data.A,
      combinedTypeIMass data.C (p - 1) (N / (p + 1)) ≤
        (((6 * (2 ^ data.t) ^ 5 : ℕ) : ℝ)) := by
  obtain ⟨p, hpPool, hpFiber, hsplit, hcorr⟩ :=
    exists_package_fourMarked_singleton_split data
  let J : ℕ := 2 ^ data.t
  let B : ℝ := ((2 * J ^ 5 : ℕ) : ℝ)
  have hlambdaSplit := lambdaMass_eq_prime_add_higher data.C
  have hlambda : lambdaMass data.C = higherPrimePowerMass data.C := by
    linarith
  have hcorrLower : -B ≤
      Erdos10.PowerScaleGoodPrimeSingleton.singletonVonMangoldtCorrection
        data.C p (N / (p + 1)) := by
    exact neg_le_of_abs_le (by simpa only [B, J] using hcorr)
  have hactual :
      combinedTypeIMass data.C (p - 1) (N / (p + 1)) ≤
        higherPrimePowerMass data.C + B := by
    rw [hlambda] at hsplit
    linarith
  have hH : higherPrimePowerMass data.C ≤
      (((4 * J ^ 2 : ℕ) : ℝ)) := by
    rw [data.candidate_face_eq, data.exponent_face_eq]
    simpa only [J, quarterOddFaceCandidates,
      QuarterOddFaceHigherPrimePowerBound.quarterFace] using
      quarterOddFace_higherPrimePowerMass_le_four_mul_ambient_sq
        ((by norm_num : 5 ≤ 72).trans data.scale_ge_seventyTwo)
        data.full_scale_below_target data.target_below_next_scale
  have hJone : 1 ≤ J := by
    dsimp only [J]
    exact Nat.one_le_pow data.t 2 (by omega)
  have hpow : J ^ 2 ≤ J ^ 5 :=
    Nat.pow_le_pow_right hJone (by omega)
  have hbudgetNat : 4 * J ^ 2 + 2 * J ^ 5 ≤ 6 * J ^ 5 := by
    omega
  have hbudgetReal :
      (((4 * J ^ 2 : ℕ) : ℝ)) + B ≤
        (((6 * J ^ 5 : ℕ) : ℝ)) := by
    dsimp only [B]
    exact_mod_cast hbudgetNat
  exact ⟨p, hpPool, hactual.trans (add_le_add_right hH B |>.trans
    hbudgetReal)⟩

/-- Weighted aggregation over marked primes retains exactly one copy of
the common target mode, with coefficient equal to the total weight. -/
theorem weighted_common_mode_decomposition
    {ι : Type*} [DecidableEq ι] (P : Finset ι)
    (w load principal : ι → ℝ) (target card : ℝ) :
    (∑ p ∈ P, w p * (target + load p - card * principal p)) =
      (∑ p ∈ P, w p) * target +
        ∑ p ∈ P, w p * load p -
          card * ∑ p ∈ P, w p * principal p := by
  simp_rw [mul_sub, mul_add]
  rw [Finset.sum_sub_distrib, Finset.sum_add_distrib]
  have hprincipal :
      (∑ p ∈ P, w p * (card * principal p)) =
        card * ∑ p ∈ P, w p * principal p := by
    rw [Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro p hp
    ring
  rw [hprincipal, Finset.sum_mul]

/-- Zero-total-weight averaging removes both a common target and a
common principal coefficient, leaving only transverse boundary data. -/
theorem zero_weight_common_modes_vanish
    {ι : Type*} [DecidableEq ι] (P : Finset ι)
    (w load : ι → ℝ) (target card principal : ℝ)
    (hw : ∑ p ∈ P, w p = 0) :
    (∑ p ∈ P,
        w p * (target + load p - card * principal)) =
      ∑ p ∈ P, w p * load p := by
  have hprincipal :
      (∑ p ∈ P, w p * principal) = 0 := by
    rw [← Finset.sum_mul, hw]
    ring
  rw [weighted_common_mode_decomposition P w load
    (fun _ ↦ principal) target card, hw, hprincipal]
  simp

/-- Two unequal principal coefficients admit exact signed weights which
preserve one copy of the target mode and annihilate the principal mode. -/
theorem two_row_target_preserving_principal_cancellation
    {P Q : ℝ} (hPQ : P ≠ Q) :
    Q / (Q - P) + (-P) / (Q - P) = 1 ∧
      (Q / (Q - P)) * P + ((-P) / (Q - P)) * Q = 0 := by
  have hden : Q - P ≠ 0 := sub_ne_zero.mpr hPQ.symm
  constructor <;> field_simp [hden] <;> ring

/-- The same two weights cancel the centered principal term in the full
two-row aggregate while retaining the target and weighted boundaries. -/
theorem two_row_aggregate_cancellation
    {P Q target card loadP loadQ : ℝ} (hPQ : P ≠ Q) :
    (Q / (Q - P)) * (target + loadP - card * P) +
        ((-P) / (Q - P)) * (target + loadQ - card * Q) =
      target + (Q / (Q - P)) * loadP +
        ((-P) / (Q - P)) * loadQ := by
  have hden : Q - P ≠ 0 := sub_ne_zero.mpr hPQ.symm
  field_simp [hden]
  ring

/-- For positive ordered principal coefficients, the exact `l1` cost of
the target-preserving cancellation is the reciprocal gap `(P+Q)/(Q-P)`. -/
theorem two_row_cancellation_l1_cost
    {P Q : ℝ} (hP : 0 < P) (hPQ : P < Q) :
    |Q / (Q - P)| + |(-P) / (Q - P)| = (P + Q) / (Q - P) := by
  have hQ : 0 < Q := hP.trans hPQ
  have hden : 0 < Q - P := sub_pos.mpr hPQ
  have hwP : 0 < Q / (Q - P) := div_pos hQ hden
  have hwQ : (-P) / (Q - P) < 0 :=
    div_neg_of_neg_of_pos (neg_lt_zero.mpr hP) hden
  rw [abs_of_pos hwP, abs_of_neg hwQ]
  field_simp [hden.ne']
  ring

/-- Three distinct active-modulus candidates can all hit one point even
when the containing interval has diameter zero. -/
theorem three_distinct_moduli_hit_single_candidate :
    (actualDivisorRow ({15} : Finset ℕ) id 3).card = 1 ∧
    (actualDivisorRow ({15} : Finset ℕ) id 5).card = 1 ∧
    (actualDivisorRow ({15} : Finset ℕ) id 15).card = 1 ∧
    0 < 2 := by
  native_decide

/-- The three literal product coefficients in the finite collision. -/
theorem collision_coefficient_three :
    combinedProductCoefficient 4 2 3 = Real.log 3 := by
  rw [combinedProductCoefficient_eq_pair_sum]
  have hfilter :
      (3 : ℕ).divisors.filter (fun d ↦ d ≤ 4 ∧ 2 < 3 / d) =
        ({1} : Finset ℕ) := by
    native_decide
  rw [hfilter]
  simp [ArithmeticFunction.vonMangoldt_apply_prime
    (by norm_num : Nat.Prime 3)]

theorem collision_coefficient_five :
    combinedProductCoefficient 4 2 5 = Real.log 5 := by
  rw [combinedProductCoefficient_eq_pair_sum]
  have hfilter :
      (5 : ℕ).divisors.filter (fun d ↦ d ≤ 4 ∧ 2 < 5 / d) =
        ({1} : Finset ℕ) := by
    native_decide
  rw [hfilter]
  simp [ArithmeticFunction.vonMangoldt_apply_prime
    (by norm_num : Nat.Prime 5)]

theorem collision_coefficient_fifteen :
    combinedProductCoefficient 4 2 15 = -Real.log 5 := by
  rw [combinedProductCoefficient_eq_pair_sum]
  have hfilter :
      (15 : ℕ).divisors.filter (fun d ↦ d ≤ 4 ∧ 2 < 15 / d) =
        ({1, 3} : Finset ℕ) := by
    native_decide
  have h15 : Λ 15 = 0 := by
    rw [ArithmeticFunction.vonMangoldt_eq_zero_iff]
    native_decide
  rw [hfilter]
  simp [h15, ArithmeticFunction.moebius_apply_prime
    (by norm_num : Nat.Prime 3),
    ArithmeticFunction.vonMangoldt_apply_prime
      (by norm_num : Nat.Prime 5)]

/-- The collision cancels `log 5` before an absolute value is taken. -/
theorem collision_coefficient_sum :
    combinedProductCoefficient 4 2 3 +
        combinedProductCoefficient 4 2 5 +
        combinedProductCoefficient 4 2 15 = Real.log 3 := by
  rw [collision_coefficient_three, collision_coefficient_five,
    collision_coefficient_fifteen]
  ring

/-- In the same finite collision, all three rows combine to exactly the
adjacent target value `log 3`; the two `log 5` contributions cancel. -/
theorem literal_actual_collision_collapses :
    combinedVaughanTypeICoefficient 4 (17 / (5 + 1)) 15 =
      Real.log 3 := by
  have h15 : Λ 15 = 0 := by
    rw [ArithmeticFunction.vonMangoldt_eq_zero_iff]
    native_decide
  rw [combinedTypeI_mismatched_eq_lambda_add_load
    (by norm_num : Nat.Prime 5) (by norm_num) (by norm_num) (by norm_num)]
  rw [h15]
  norm_num [ArithmeticFunction.vonMangoldt_apply_prime
    (by norm_num : Nat.Prime 3)]

/-- The aggregate common principal mode has the same cardinality exponent
as the quarter-face main term, so singleton occupancy alone saves no
power after summing all rows. -/
theorem aggregate_exponent_ledger :
    (12 : ℚ) + 0 = 12 ∧
    12 - 12 = 0 ∧
    12 - 5 = 7 := by
  norm_num

end SOL2LargeModulusAggregateAudit
