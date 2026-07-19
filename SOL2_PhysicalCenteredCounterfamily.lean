import Mathlib

/-!
# Physical centered endpoint counterfamily

This file certifies the modular collapse and the exact energy arithmetic
for the family `K=8`, `D=8`, `s=F`, endpoint modulus `16`, and `16 ∣ F`.
-/

namespace SOL2PhysicalCenteredCounterfamily

def lowerEndpoint (F i : ℤ) : ZMod 16 :=
  (8 * F + 1 + 8 * i : ℤ)

def step (F : ℤ) : ZMod 16 :=
  (F : ℤ)

/-- Every forward denominator is one modulo sixteen. -/
theorem denominator_eq_one (F i : ℤ) (hF : 16 ∣ F) :
    lowerEndpoint F i * (lowerEndpoint F i + step F) = 1 := by
  rcases hF with ⟨t, rfl⟩
  simp only [lowerEndpoint, step]
  push_cast
  norm_num
  ring

/-- The forward endpoint value is the residue one. -/
theorem endpoint_value_eq_gap (F i d : ℤ) (hF : 16 ∣ F) :
    (d : ZMod 16) / (lowerEndpoint F i * (lowerEndpoint F i + step F * d)) = d := by
  have hden : lowerEndpoint F i * (lowerEndpoint F i + step F * d) = 1 := by
    rcases hF with ⟨t, rfl⟩
    simp only [lowerEndpoint, step]
    push_cast
    norm_num
    ring
  rw [hden]
  norm_num

/-- The eight gap atoms have weights `7F/8,5F/8,3F/8,F/8`, each twice. -/
theorem raw_energy_identity (F : ℚ) :
    2 * ((7 * F / 8) ^ 2 + (5 * F / 8) ^ 2 +
      (3 * F / 8) ^ 2 + (F / 8) ^ 2) = 21 * F ^ 2 / 8 := by
  ring

/-- Here `N1=4F`, so the odd-uniform baseline is `2F^2`. -/
theorem uniform_baseline_identity (F : ℚ) :
    2 * (4 * F) ^ 2 / 16 = 2 * F ^ 2 := by
  ring

/-- Exact centered energy of the physical counterfamily. -/
theorem centered_energy_identity (F : ℚ) :
    21 * F ^ 2 / 8 - 2 * (4 * F) ^ 2 / 16 = 5 * F ^ 2 / 8 := by
  ring

/-- With `s=F`, `V=1`, and endpoint modulus `16`, the campaign
relation `2^M=Q/(16Vs)` gives `Q=256F`. -/
theorem global_conductor_identity (F : ℚ) :
    16 * F * 16 = 256 * F := by
  ring

/-- Once `5F > 32C`, the centered quadratic family exceeds `C N1`
with `N1=4F`. -/
theorem centered_exceeds_linear (C F : ℝ)
    (hC : 0 ≤ C) (hF : 0 < F) (hgrowth : 32 * C < 5 * F) :
    C * (4 * F) < 5 * F ^ 2 / 8 := by
  nlinarith

#print axioms denominator_eq_one
#print axioms endpoint_value_eq_gap
#print axioms raw_energy_identity
#print axioms uniform_baseline_identity
#print axioms centered_energy_identity
#print axioms global_conductor_identity
#print axioms centered_exceeds_linear

end SOL2PhysicalCenteredCounterfamily
