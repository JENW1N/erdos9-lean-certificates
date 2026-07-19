import Erdos10.QuarterPrimeAveragedSignedEndpoint
import Mathlib.Tactic

/-!
# SOL2 audit of the complete signed residual mean

This file keeps the complete first moment signed.  Combining the local
centered/principal decomposition with the exact prime-label reindexing shows
that its constant mode is precisely the von Mangoldt mass, the nonnegative
diagonal boundary, and the principal-coefficient error.
-/

open Finset
open scoped BigOperators ArithmeticFunction.vonMangoldt

namespace Erdos10.SOL2_SignedResidualMeanAudit

open Erdos10
open Erdos10.GoodMarkedPrimeSet
open Erdos10.QuarterPowerScalePackage
open Erdos10.QuarterFourMarkedSingleton
open Erdos10.QuarterFourMarkedAnalyticReduction
open Erdos10.QuarterPrimeAveragedVaughan
open Erdos10.QuarterPrimeAveragedTypeIReindex
open Erdos10.QuarterPrimeAveragedEnergyBarrier
open Erdos10.QuarterPrimeAveragedSignedEndpoint
open Erdos10.QuarterPrincipalCoefficientBound
open Erdos10.PresievedVaughanAssembly

/-- Exact constant-mode identity for the centered-row sum. -/
theorem centeredRowSum_eq_lambda_diagonal_principal
    {N : ℕ} (data : PackageData N) :
    quarterGoodPrimeCenteredRowSum data =
      ((quarterGoodPrimePool data).card : ℝ) * lambdaMass data.C +
        quarterDiagonalMass data -
        ((quarterGoodPrimePool data).card : ℝ) *
          localMajor 210 48 data.C -
        (data.C.card : ℝ) * quarterGoodPrimePrincipalErrorSum data := by
  have hdecomp := quarterGoodPrimeTypeINumerator_sub_repeatedMajor data
  have hreindex :=
    quarterGoodPrimeTypeINumerator_eq_principal_add_diagonal data
  linarith

/-- After inserting the exact local major, the live `-7/4` centered target
is equivalent to a lower bound for the von Mangoldt constant mode. -/
theorem centeredTarget_iff_lambdaConstantMode
    {N : ℕ} (data : PackageData N) :
    -(7 / 4 : ℝ) *
          (((quarterGoodPrimePool data).card : ℝ) * (data.C.card : ℝ)) <
        quarterGoodPrimeCenteredRowSum data ↔
      (21 / 8 : ℝ) *
          (((quarterGoodPrimePool data).card : ℝ) * (data.C.card : ℝ)) <
        ((quarterGoodPrimePool data).card : ℝ) * lambdaMass data.C +
          quarterDiagonalMass data -
          (data.C.card : ℝ) * quarterGoodPrimePrincipalErrorSum data := by
  rw [centeredRowSum_eq_lambda_diagonal_principal]
  rw [data.localMajor_exact, ← data.candidate_card_exact]
  constructor <;> intro h <;> nlinarith

/-- The theorem's `-(2/5) PM` formulation is literally the `-7/4 PC`
formulation used by the signed-mean audit. -/
theorem centeredTwoFifths_iff_sevenFourths
    {N : ℕ} (data : PackageData N) :
    -(2 / 5 : ℝ) *
          (((quarterGoodPrimePool data).card : ℝ) *
            localMajor 210 48 data.C) <
        quarterGoodPrimeCenteredRowSum data ↔
      -(7 / 4 : ℝ) *
          (((quarterGoodPrimePool data).card : ℝ) * (data.C.card : ℝ)) <
        quarterGoodPrimeCenteredRowSum data := by
  rw [data.localMajor_exact, ← data.candidate_card_exact]
  constructor <;> intro h <;> nlinarith

/-- With the already stated canonical principal premise, the live signed
target forces average von Mangoldt mass greater than `393/160` per
candidate.  The constants are exact: `21/8 - 1/8 - 7/160 = 393/160`.
-/
theorem centeredTarget_forces_lambdaMass_gt
    {N : ℕ} (data : PackageData N)
    (hcanonical : ∀ p ∈ quarterGoodPrimePool data,
      QuarterCanonicalPrincipalRemainingPremise data p)
    (hcenter :
      -(2 / 5 : ℝ) *
          (((quarterGoodPrimePool data).card : ℝ) *
            localMajor 210 48 data.C) <
        quarterGoodPrimeCenteredRowSum data) :
    (393 / 160 : ℝ) * (data.C.card : ℝ) < lambdaMass data.C := by
  let P : ℝ := (quarterGoodPrimePool data).card
  let C : ℝ := data.C.card
  let M : ℝ := localMajor 210 48 data.C
  let L : ℝ := lambdaMass data.C
  let D : ℝ := quarterDiagonalMass data
  let E : ℝ := quarterGoodPrimePrincipalErrorSum data
  have hPnat : (2 ^ data.t) ^ 9 ≤ (quarterGoodPrimePool data).card := by
    exact ninth_le_card_goodMarkedPrimeSet
      ((by norm_num : 10 ≤ 72).trans data.scale_ge_seventyTwo)
      data.A (package_exponentFace_subset_ambientRange data)
  have hP : 0 < P := by
    dsimp only [P]
    exact_mod_cast (lt_of_lt_of_le (by positivity) hPnat)
  have hM : 0 < M := by
    simpa only [M] using package_localMajor_pos data
  have hexact : M = (35 / 8 : ℝ) * C := by
    simpa only [M, C, ← data.candidate_card_exact] using data.localMajor_exact
  have hidentity :
      quarterGoodPrimeCenteredRowSum data = P * L + D - P * M - C * E := by
    simpa only [P, C, M, L, D, E] using
      centeredRowSum_eq_lambda_diagonal_principal data
  have hprincipal :=
    principalErrorSum_mul_card_ge_neg_one_thirtyFifth data hcanonical
  have hprincipal' : -(P * M / 35) ≤ C * E := by
    simpa only [P, C, M, E] using hprincipal
  have hdiagonal : 100 * D < P * M := by
    simpa only [P, M, D] using
      hundred_mul_diagonalMass_lt_pool_mul_major data
  have hcenter' : -(2 / 5 : ℝ) * (P * M) <
      quarterGoodPrimeCenteredRowSum data := by
    simpa only [P, M] using hcenter
  change (393 / 160 : ℝ) * C < L
  nlinarith [mul_pos hP hM]

/-- Subtracting the explicit higher-prime-power budget shows that the same
signed target forces prime von Mangoldt mass greater than `193/80` per
candidate. -/
theorem centeredTarget_forces_primeLambdaMass_gt
    {N : ℕ} (data : PackageData N)
    (hcanonical : ∀ p ∈ quarterGoodPrimePool data,
      QuarterCanonicalPrincipalRemainingPremise data p)
    (hcenter :
      -(2 / 5 : ℝ) *
          (((quarterGoodPrimePool data).card : ℝ) *
            localMajor 210 48 data.C) <
        quarterGoodPrimeCenteredRowSum data) :
    (193 / 80 : ℝ) * (data.C.card : ℝ) < primeLambdaMass data.C := by
  have hlambda := centeredTarget_forces_lambdaMass_gt data hcanonical hcenter
  have hhigher :=
    Erdos10.QuarterExplicitErrorMargins.hundred_mul_higherPrimePowerMass_lt_localMajor
      data
  have hmajor :
      localMajor 210 48 data.C = (35 / 8 : ℝ) * (data.C.card : ℝ) := by
    simpa only [← data.candidate_card_exact] using data.localMajor_exact
  have hsplit := lambdaMass_eq_prime_add_higher data.C
  nlinarith

/-- Exact failure coordinate: under the canonical principal premise and
zero prime von Mangoldt mass, the centered mean is below `-333/80` per
prime-candidate pair.  The requested `-7/4` threshold is therefore separated
from the no-prime regime by exactly `193/80` at main exponent `21`. -/
theorem centeredRowSum_lt_neg_threeThirtyThree_eightieths_of_primeMass_zero
    {N : ℕ} (data : PackageData N)
    (hcanonical : ∀ p ∈ quarterGoodPrimePool data,
      QuarterCanonicalPrincipalRemainingPremise data p)
    (hprime : primeLambdaMass data.C = 0) :
    quarterGoodPrimeCenteredRowSum data <
      -(333 / 80 : ℝ) *
        (((quarterGoodPrimePool data).card : ℝ) * (data.C.card : ℝ)) := by
  let P : ℝ := (quarterGoodPrimePool data).card
  let C : ℝ := data.C.card
  let M : ℝ := localMajor 210 48 data.C
  let L : ℝ := lambdaMass data.C
  let H : ℝ := higherPrimePowerMass data.C
  let D : ℝ := quarterDiagonalMass data
  let E : ℝ := quarterGoodPrimePrincipalErrorSum data
  have hPnat : (2 ^ data.t) ^ 9 ≤ (quarterGoodPrimePool data).card := by
    exact ninth_le_card_goodMarkedPrimeSet
      ((by norm_num : 10 ≤ 72).trans data.scale_ge_seventyTwo)
      data.A (package_exponentFace_subset_ambientRange data)
  have hP : 0 < P := by
    dsimp only [P]
    exact_mod_cast (lt_of_lt_of_le (by positivity) hPnat)
  have hM : 0 < M := by
    simpa only [M] using package_localMajor_pos data
  have hexact : M = (35 / 8 : ℝ) * C := by
    simpa only [M, C, ← data.candidate_card_exact] using data.localMajor_exact
  have hidentity :
      quarterGoodPrimeCenteredRowSum data = P * L + D - P * M - C * E := by
    simpa only [P, C, M, L, D, E] using
      centeredRowSum_eq_lambda_diagonal_principal data
  have hsplit := lambdaMass_eq_prime_add_higher data.C
  have hlambda : L = H := by
    simpa only [L, H] using (show lambdaMass data.C =
      primeLambdaMass data.C + higherPrimePowerMass data.C from hsplit)
      |>.trans (by rw [hprime]; ring)
  have hhigher : 100 * H < M := by
    simpa only [H, M] using
      Erdos10.QuarterExplicitErrorMargins.hundred_mul_higherPrimePowerMass_lt_localMajor
        data
  have hdiagonal : 100 * D < P * M := by
    simpa only [P, M, D] using
      hundred_mul_diagonalMass_lt_pool_mul_major data
  have hprincipal :=
    principalErrorSum_mul_card_ge_neg_one_thirtyFifth data hcanonical
  have hprincipal' : -(P * M / 35) ≤ C * E := by
    simpa only [P, C, M, E] using hprincipal
  change quarterGoodPrimeCenteredRowSum data < -(333 / 80 : ℝ) * (P * C)
  nlinarith [mul_pos hP hM]

/-- Prime von Mangoldt mass is at most `2J` times the number of prime
candidates, using the package logarithm bound. -/
theorem primeLambdaMass_le_twoJ_mul_primeCard
    {N : ℕ} (data : PackageData N) :
    primeLambdaMass data.C ≤
      ((2 * 2 ^ data.t : ℕ) : ℝ) *
        ((data.C.filter Nat.Prime).card : ℝ) := by
  have hpoint : ∀ n ∈ data.C,
      (if n.Prime then Λ n else 0) ≤
        if n.Prime then ((2 * 2 ^ data.t : ℕ) : ℝ) else 0 := by
    intro n hn
    by_cases hp : n.Prime
    · simp only [hp, if_true]
      calc
        Λ n ≤ Real.log (n : ℝ) := ArithmeticFunction.vonMangoldt_le_log
        _ ≤ Real.log (N : ℝ) := by
          apply Real.log_le_log
          · exact_mod_cast hp.pos
          · exact_mod_cast (data.candidate_between_two_and_target n hn).2
        _ ≤ ((2 * 2 ^ data.t : ℕ) : ℝ) :=
          Erdos10.QuarterFourMarkedSingleton.package_log_target_le_two_mul_ambient
            data
    · simp [hp]
  unfold primeLambdaMass
  calc
    (∑ n ∈ data.C, if n.Prime then Λ n else 0) ≤
        ∑ n ∈ data.C,
          if n.Prime then ((2 * 2 ^ data.t : ℕ) : ℝ) else 0 :=
      Finset.sum_le_sum hpoint
    _ = ((2 * 2 ^ data.t : ℕ) : ℝ) *
      ((data.C.filter Nat.Prime).card : ℝ) := by
      rw [← Finset.sum_filter]
      simp [mul_comm]

/-- Hence the live signed target forces a quantitative prime count; this
is the cleared-denominator form of `#primes > (193/160)|C|/J`. -/
theorem centeredTarget_forces_primeCard
    {N : ℕ} (data : PackageData N)
    (hcanonical : ∀ p ∈ quarterGoodPrimePool data,
      QuarterCanonicalPrincipalRemainingPremise data p)
    (hcenter :
      -(2 / 5 : ℝ) *
          (((quarterGoodPrimePool data).card : ℝ) *
            localMajor 210 48 data.C) <
        quarterGoodPrimeCenteredRowSum data) :
    (193 / 80 : ℝ) * (data.C.card : ℝ) <
      ((2 * 2 ^ data.t : ℕ) : ℝ) *
        ((data.C.filter Nat.Prime).card : ℝ) := by
  exact (centeredTarget_forces_primeLambdaMass_gt data hcanonical hcenter).trans_le
    (primeLambdaMass_le_twoJ_mul_primeCard data)

/-- Divided form of the same quantitative prime-count consequence. -/
theorem centeredTarget_forces_primeCard_normalized
    {N : ℕ} (data : PackageData N)
    (hcanonical : ∀ p ∈ quarterGoodPrimePool data,
      QuarterCanonicalPrincipalRemainingPremise data p)
    (hcenter :
      -(2 / 5 : ℝ) *
          (((quarterGoodPrimePool data).card : ℝ) *
            localMajor 210 48 data.C) <
        quarterGoodPrimeCenteredRowSum data) :
    (193 / 160 : ℝ) * (data.C.card : ℝ) /
        ((2 ^ data.t : ℕ) : ℝ) <
      ((data.C.filter Nat.Prime).card : ℝ) := by
  let J : ℝ := ((2 ^ data.t : ℕ) : ℝ)
  have hJ : 0 < J := by positivity
  have hcleared := centeredTarget_forces_primeCard data hcanonical hcenter
  have hcast : ((2 * 2 ^ data.t : ℕ) : ℝ) = 2 * J := by
    norm_num [J]
  rw [hcast] at hcleared
  change (193 / 160 : ℝ) * (data.C.card : ℝ) / J <
    ((data.C.filter Nat.Prime).card : ℝ)
  apply (div_lt_iff₀ hJ).2
  nlinarith

namespace ExponentLedger

def centeredThresholdPerCandidate : ℚ := 7 / 4
def lambdaMassForcedPerCandidate : ℚ := 393 / 160
def higherPowerMaximumPerCandidate : ℚ := 7 / 160
def primeLambdaForcedPerCandidate : ℚ := 193 / 80
def averagedMainExponent : ℚ := 21
def diagonalAmplitudeExponent : ℚ := 14
def diagonalSavingExponent : ℚ :=
  averagedMainExponent - diagonalAmplitudeExponent
def noPrimeCenteredCeiling : ℚ := -(333 / 80)
def targetSeparationFromNoPrime : ℚ :=
  -centeredThresholdPerCandidate - noPrimeCenteredCeiling

theorem signed_constant_mode_ledger :
    21 / 8 - 1 / 8 - 7 / 160 = lambdaMassForcedPerCandidate ∧
    lambdaMassForcedPerCandidate - higherPowerMaximumPerCandidate =
      primeLambdaForcedPerCandidate ∧
    centeredThresholdPerCandidate = 7 / 4 ∧
    diagonalSavingExponent = 7 ∧
    noPrimeCenteredCeiling = -(333 / 80) ∧
    targetSeparationFromNoPrime = 193 / 80 := by
  norm_num [centeredThresholdPerCandidate, lambdaMassForcedPerCandidate,
    higherPowerMaximumPerCandidate, primeLambdaForcedPerCandidate,
    averagedMainExponent, diagonalAmplitudeExponent,
    diagonalSavingExponent, noPrimeCenteredCeiling,
    targetSeparationFromNoPrime]

end ExponentLedger

end Erdos10.SOL2_SignedResidualMeanAudit
