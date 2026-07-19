import Mathlib

namespace SOL2AdditiveConductorAudit

/-! Exact algebra used in SOL2_FINDINGS.md, Sections 23--26. -/

theorem small_frequency_target_gap :
    (29 : ℚ) / 5 - 24 / 5 = 1 := by
  norm_num

theorem small_frequency_q_form :
    (24 : ℚ) / 5 = 12 / 5 + (17 / 5 - 1) := by
  norm_num

theorem radial_cauchy_exponent :
    ((2 : ℚ) + 28 / 5) / 2 = 19 / 5 := by
  norm_num

theorem radial_target_miss :
    (19 : ℚ) / 5 - 17 / 5 = 2 / 5 := by
  norm_num

theorem eighth_energy_excess (δ : ℚ) :
    (28 : ℚ) / 5 - (24 / 5 - 2 * δ) = 4 / 5 + 2 * δ := by
  ring

theorem local_radial_improvement :
    (4 : ℚ) - 19 / 5 = 1 / 5 := by
  norm_num

theorem sum_shifted_telescopes (W : ℕ → ℚ) (n : ℕ) :
    ∑ r ∈ Finset.range n, (W (r + 1) - W (r + 2)) =
      W 1 - W (n + 1) := by
  induction n with
  | zero => simp
  | succ n ih =>
      rw [Finset.sum_range_succ]
      rw [ih]
      ring

theorem scaled_packet_difference
    (c L : ℕ → ℚ) (r : ℕ)
    (hc : c (r + 1) = c r / 2) :
    c r * (2 * L r - L (r + 1)) =
      2 * (c r * L r - c (r + 1) * L (r + 1)) := by
  rw [hc]
  ring

theorem radial_martingale_identity
    (q Wr Wr1 : ℚ) :
    4 / q * (2 * Wr - 2 * Wr1) = 8 / q * (Wr - Wr1) := by
  ring

theorem child_packet_inequality (x y : ℝ) :
    4 * |x * y| ≤ 2 * (x ^ 2 + y ^ 2) := by
  have hsq : 0 ≤ (|x| - |y|) ^ 2 := sq_nonneg (|x| - |y|)
  rw [abs_mul]
  nlinarith [sq_abs x, sq_abs y]

def ExactTwoAdicOrder (r n : ℕ) : Prop :=
  2 ^ r ∣ n ∧ ¬2 ^ (r + 1) ∣ n

theorem exact_twoAdicOrder_pow_mul_odd
    {r k : ℕ} (hk : Odd k) :
    ExactTwoAdicOrder r (2 ^ r * k) := by
  constructor
  · exact dvd_mul_right (2 ^ r) k
  · intro hdiv
    rcases hdiv with ⟨t, ht⟩
    have hp : 0 < 2 ^ r := by positivity
    have heq : k = 2 * t := by
      have hfac : 2 ^ r * k = 2 ^ r * (2 * t) := by
        simpa only [pow_succ, mul_assoc] using ht
      exact Nat.eq_of_mul_eq_mul_left hp hfac
    rcases hk with ⟨s, hs⟩
    omega

theorem distinct_exact_twoAdicOrder
    {r s n : ℕ}
    (hr : ExactTwoAdicOrder r n)
    (hs : ExactTwoAdicOrder s n) :
    r = s := by
  by_contra hne
  rcases lt_or_gt_of_ne hne with hrs | hsr
  · have hpow : 2 ^ (r + 1) ∣ 2 ^ s := by
      refine ⟨2 ^ (s - (r + 1)), ?_⟩
      calc
        2 ^ s = 2 ^ ((r + 1) + (s - (r + 1))) := by congr 1 <;> omega
        _ = 2 ^ (r + 1) * 2 ^ (s - (r + 1)) := by rw [pow_add]
    exact hr.2 (dvd_trans hpow hs.1)
  · have hpow : 2 ^ (s + 1) ∣ 2 ^ r := by
      refine ⟨2 ^ (r - (s + 1)), ?_⟩
      calc
        2 ^ r = 2 ^ ((s + 1) + (r - (s + 1))) := by congr 1 <;> omega
        _ = 2 ^ (s + 1) * 2 ^ (r - (s + 1)) := by rw [pow_add]
    exact hs.2 (dvd_trans hpow hr.1)

end SOL2AdditiveConductorAudit
