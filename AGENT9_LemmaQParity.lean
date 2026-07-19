import Mathlib.Tactic

/-!
# Agent 9: parity repair for the completed square in Lemma Q

The false branch in the paper calculation treats the discriminant valuation
as variable.  On the stated odd inputs and with `w ≥ 3`, its unit factor is
always odd.  We certify the stronger integral identity `D = 8*z + 4`.
-/

namespace Agent9LemmaQParity

/-- The algebraic completed-square identity, with `A = 2^w` in the
application. -/
theorem completed_square_identity (h d A : ℤ) :
    (2 * h + A * d) ^ 2 =
      4 * (h * (h + A * d)) + A ^ 2 * d ^ 2 := by
  ring

/-- A positive power of two with nonzero exponent is even over the integers. -/
lemma even_two_pow_of_pos (e : ℕ) (he : 0 < e) : Even ((2 : ℤ) ^ e) := by
  exact even_two.pow_of_ne_zero (Nat.ne_of_gt he)

/-- Exact parity statement behind `v₂(D)=2`: the discriminant is four modulo
eight, uniformly in every odd input. -/
theorem discriminant_eq_eight_mul_add_four
    (d rhoBar epsBar : ℤ) (w : ℕ)
    (hd : Odd d) (hrho : Odd rhoBar) (heps : Odd epsBar)
    (hw : 3 ≤ w) :
    ∃ z : ℤ,
      4 * d * (rhoBar * epsBar + (2 : ℤ) ^ (2 * w - 2) * d) =
        8 * z + 4 := by
  have hexp : 0 < 2 * w - 2 := by omega
  have hpow : Even ((2 : ℤ) ^ (2 * w - 2)) :=
    even_two_pow_of_pos (2 * w - 2) hexp
  have htail : Even ((2 : ℤ) ^ (2 * w - 2) * d) :=
    hpow.mul_right d
  have hunit : Odd (rhoBar * epsBar + (2 : ℤ) ^ (2 * w - 2) * d) :=
    (hrho.mul heps).add_even htail
  have hproduct : Odd (d *
      (rhoBar * epsBar + (2 : ℤ) ^ (2 * w - 2) * d)) :=
    hd.mul hunit
  rcases hproduct with ⟨z, hz⟩
  refine ⟨z, ?_⟩
  calc
    4 * d * (rhoBar * epsBar + (2 : ℤ) ^ (2 * w - 2) * d) =
        4 * (d * (rhoBar * epsBar + (2 : ℤ) ^ (2 * w - 2) * d)) := by ring
    _ = 4 * (2 * z + 1) := by rw [hz]
    _ = 8 * z + 4 := by ring

/-- Therefore four divides the discriminant. -/
theorem four_dvd_discriminant
    (d rhoBar epsBar : ℤ) (w : ℕ) :
    (4 : ℤ) ∣ 4 * d *
      (rhoBar * epsBar + (2 : ℤ) ^ (2 * w - 2) * d) := by
  refine ⟨d * (rhoBar * epsBar + (2 : ℤ) ^ (2 * w - 2) * d), ?_⟩
  ring

/-- Therefore eight does not divide the discriminant. -/
theorem eight_not_dvd_discriminant
    (d rhoBar epsBar : ℤ) (w : ℕ)
    (hd : Odd d) (hrho : Odd rhoBar) (heps : Odd epsBar)
    (hw : 3 ≤ w) :
    ¬ (8 : ℤ) ∣ 4 * d *
      (rhoBar * epsBar + (2 : ℤ) ^ (2 * w - 2) * d) := by
  obtain ⟨z, hz⟩ :=
    discriminant_eq_eight_mul_add_four d rhoBar epsBar w hd hrho heps hw
  intro hdiv
  rcases hdiv with ⟨k, hk⟩
  rw [hz] at hk
  omega

#print axioms completed_square_identity
#print axioms discriminant_eq_eight_mul_add_four
#print axioms four_dvd_discriminant
#print axioms eight_not_dvd_discriminant

end Agent9LemmaQParity
