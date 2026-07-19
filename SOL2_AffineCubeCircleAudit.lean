import Erdos10.QuarterFaceFourierMinorAudit
import Erdos10.QuarterFinalFiniteEndpoint
import Erdos10.LiteralAffineCube

namespace SOL2AffineCubeCircleAudit

open scoped BigOperators
open Erdos10
open Erdos10.QuarterFaceFourierMinorAudit
open Erdos10.QuarterPowerScaleProgressionFace
open Erdos10.QuarterFinalFiniteEndpoint

theorem literal_strict_statement_exact :
    (∃ k C : ℕ, ∀ N : ℕ, C < N → LiteralAffineCubeContainsPrime k N) ↔
      ErdosProblem10 := by
  exact erdosProblem10_iff_strictlyEventually_literalAffineCubeContainsPrime.symm

theorem cube_transform_product
    (q : ℕ) [NeZero q] (A : Finset ℕ) (r : ZMod q) :
    finiteNatFourier q (binaryCubeSums A) (fun _ ↦ 1) r =
      ∏ a in A, (1 + ZMod.stdAddChar (r * ((2 ^ a : ℕ) : ZMod q))) := by
  exact finiteNatFourier_binaryCubeSums_factorization q A r

theorem quarter_layer_transform_coefficient
    (q t N : ℕ) [NeZero q] (r : ZMod q) :
    finiteNatFourier q (quarterFourierOffsets t N) (fun _ ↦ 1) r =
      finiteNatChar q r (presieveOddCorrection 105 N 12 1) *
        ((∏ a ∈ quarterFourierFace t,
          (1 + Polynomial.X *
            Polynomial.C (finiteNatChar q r (2 ^ a))) : Polynomial ℂ)).coeff 12 := by
  exact quarterFace_transform_product_coefficient q t N r

theorem quarter_major_exact
    (t N : ℕ)
    (hfit : presieveOddCorrection 105 N 12 1 +
      finsetPowerSum (quarterFourierFace t) ≤ N) :
    Erdos10.PresievedVaughanAssembly.localMajor 210 48
        (oddPresievedFaceCandidates 105 N 12 1 (quarterFourierFace t)) =
      (35 / 8 : ℝ) * Nat.choose (quarterFourierFace t).card 12 := by
  exact quarterFace_localMajor_exact t N hfit

theorem quarter_l1_exact
    (q t N : ℕ) [NeZero q]
    (hspan : presieveOddCorrection 105 N 12 1 +
      finsetPowerSum (quarterFourierFace t) < q) :
    ∑ r : ZMod q,
        ‖finiteNatFourier q (quarterFourierOffsets t N) (fun _ ↦ 1) r‖ ≤
      (q : ℝ) * Real.sqrt (Nat.choose (quarterFourierFace t).card 12) := by
  exact quarterFace_exact_l1_bound q t N hspan

theorem explicit_exponent_saving :
    (12 : ℚ) - 12 / 2 = 6 ∧
      (35 : ℚ) / 8 = 4.375 ∧
      (12 : ℚ) - (4 + 12 / 2) = 2 := by
  norm_num

theorem conditional_strict_endpoint
    (h : UniformQuarterFinalFiniteConditions) :
    ∃ k C : ℕ, ∀ N : ℕ, C < N → LiteralAffineCubeContainsPrime k N := by
  exact strict_affine_cube_theorem_of_uniform_finalFinite h

end SOL2AffineCubeCircleAudit
