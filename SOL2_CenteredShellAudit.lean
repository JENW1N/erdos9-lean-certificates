import Mathlib

namespace SOL2CenteredShellAudit

theorem dyadic_pair_identity (x y : ℝ) :
    2 * (x ^ 2 + y ^ 2) - (x + y) ^ 2 = (x - y) ^ 2 := by
  ring

theorem dyadic_pair_nonnegative (x y : ℝ) :
    0 ≤ 2 * (x ^ 2 + y ^ 2) - (x + y) ^ 2 := by
  rw [dyadic_pair_identity]
  positivity

theorem dyadic_energy_identity {ι : Type*} (s : Finset ι)
    (x y : ι → ℝ) :
    2 * s.sum (fun i => (x i) ^ 2 + (y i) ^ 2) -
        s.sum (fun i => (x i + y i) ^ 2) =
      s.sum (fun i => (x i - y i) ^ 2) := by
  rw [Finset.mul_sum, ← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro i hi
  ring

theorem centered_sixth_exponent :
    (1 : ℚ) + 3 * (5 / 12) = 9 / 4 := by
  norm_num

theorem centered_fourth_exponent :
    (1 : ℚ) + 2 * (5 / 12) = 11 / 6 := by
  norm_num

theorem centered_interpolation :
    ((3 : ℚ) / 5) * (11 / 6) + (2 / 5) * (9 / 4) = 2 := by
  norm_num

theorem sixth_threshold_exponent :
    ((5 : ℚ) / 12) * (7 / 10) * 6 = 7 / 4 := by
  norm_num

theorem relaxed_sixth_exponent (ρ : ℚ) :
    1 + (5 / 12) * (3 + ρ) = 9 / 4 + 5 * ρ / 12 := by
  ring

theorem relaxed_count_exponent (ρ : ℚ) :
    (9 / 4 + 5 * ρ / 12) - 7 / 4 = 1 / 2 + 5 * ρ / 12 := by
  ring

theorem window_saving (ρ : ℚ) :
    2 / 3 - (1 / 2 + 5 * ρ / 12) = (2 - 5 * ρ) / 12 := by
  ring

theorem window_saving_positive_iff (ρ : ℚ) :
    0 < (2 - 5 * ρ) / 12 ↔ ρ < 2 / 5 := by
  constructor <;> intro h <;> linarith

theorem relaxed_global_exponent (ρ : ℚ) :
    1 + (12 / 13) * ((1 / 2 + 5 * ρ / 12) - 1) =
      (7 + 5 * ρ) / 13 := by
  ring

theorem relaxed_global_saving (ρ : ℚ) :
    9 / 13 - (7 + 5 * ρ) / 13 = (2 - 5 * ρ) / 13 := by
  ring

theorem absolute_shell_endpoint :
    ((5 : ℚ) / 12) * (3 + 3 / 5) = 3 / 2 := by
  norm_num

theorem useful_shell_endpoint :
    ((5 : ℚ) / 12) * (3 + 2 / 5) = 17 / 12 := by
  norm_num

theorem minimum_recovery :
    (3 : ℚ) / 2 - 17 / 12 = 1 / 12 := by
  norm_num

theorem full_shell_global_saving :
    (2 - 5 * (0 : ℚ)) / 13 = 2 / 13 := by
  norm_num

theorem pointwise_route_rho (δ : ℚ) :
    4 - 2 * δ = 3 + (1 - 2 * δ) := by
  ring

theorem pointwise_route_threshold (δ : ℚ) :
    1 - 2 * δ < 2 / 5 ↔ 3 / 10 < δ := by
  constructor <;> intro h <;> linarith

theorem banks_constant_threshold (ξ : ℚ) :
    3 / 10 < 25 * ξ / 144 ↔ 216 / 125 < ξ := by
  constructor <;> intro h <;> linarith

theorem shift_count_exponent :
    (5 : ℚ) / 4 - 1 = 1 / 4 := by
  norm_num

theorem shift_count_in_product_scale :
    ((1 : ℚ) / 4) / (5 / 4) = 1 / 5 := by
  norm_num

theorem lag_route_rho (σ : ℚ) :
    (3 / 5) * ((1 + σ) / 2) = 3 * (1 + σ) / 10 := by
  ring

theorem lag_route_threshold (σ : ℚ) :
    3 * (1 + σ) / 10 < 2 / 5 ↔ σ < 1 / 3 := by
  constructor <;> intro h <;> linarith

theorem lag_count_exponent (σ : ℚ) :
    1 / 2 + 5 * (3 * (1 + σ) / 10) / 12 = (5 + σ) / 8 := by
  ring

theorem lag_window_saving (σ : ℚ) :
    2 / 3 - (5 + σ) / 8 = (1 - 3 * σ) / 24 := by
  ring

theorem lag_global_exponent (σ : ℚ) :
    (7 + 5 * (3 * (1 + σ) / 10)) / 13 = (17 + 3 * σ) / 26 := by
  ring

theorem lag_global_saving (σ : ℚ) :
    9 / 13 - (17 + 3 * σ) / 26 = (1 - 3 * σ) / 26 := by
  ring

theorem lag_sigma_zero_shell_exponent :
    (5 : ℚ) / 4 + 1 / 8 = 11 / 8 := by
  norm_num

theorem lag_sigma_zero_count_exponent :
    ((5 : ℚ) + 0) / 8 = 5 / 8 := by
  norm_num

theorem lag_sigma_zero_global_exponent :
    ((17 : ℚ) + 3 * 0) / 26 = 17 / 26 := by
  norm_num

theorem block_recovery_exponent :
    (1 : ℚ) / 4 - 1 / 6 = 1 / 12 := by
  norm_num

theorem rebased_local_exponent (β ρ : ℚ) :
    1 + (5 / 12) * (3 + ρ - 6 * β) =
      9 / 4 - 5 * β / 2 + 5 * ρ / 12 := by
  ring

theorem rebased_global_exponent (β ρ : ℚ) :
    1 / 13 + (12 / 13) * (9 / 4 - 5 * β / 2 + 5 * ρ / 12) =
      (28 - 30 * β + 5 * ρ) / 13 := by
  ring

theorem rebased_dh_excess (β ρ : ℚ) :
    (28 - 30 * β + 5 * ρ) / 13 - 2 * (1 - β) =
      (2 - 4 * β + 5 * ρ) / 13 := by
  ring

theorem residual_left_endpoint (ρ : ℚ) :
    (2 - 4 * (3 / 4) + 5 * ρ) / 13 ≤ 0 ↔ ρ ≤ 1 / 5 := by
  constructor <;> intro h <;> linarith

theorem residual_right_endpoint (ρ : ℚ) :
    (2 - 4 * (25 / 32) + 5 * ρ) / 13 ≤ 0 ↔ ρ ≤ 9 / 40 := by
  constructor <;> intro h <;> linarith

theorem residual_lag_threshold (σ : ℚ) :
    3 * (1 + σ) / 10 ≤ 1 / 5 ↔ σ ≤ -1 / 3 := by
  constructor <;> intro h <;> linarith

theorem residual_sigma_zero_left_miss :
    (2 - 4 * (3 / 4) + 5 * (3 / 10)) / 13 = 1 / 26 := by
  norm_num

theorem residual_sigma_zero_right_miss :
    (2 - 4 * (25 / 32) + 5 * (3 / 10)) / 13 = 3 / 104 := by
  norm_num

theorem scale_loss_at_gm (σ : ℚ) :
    ((3 * (5 / 12) - 1) * (1 + σ)) / (2 * (5 / 12)) =
      3 * (1 + σ) / 10 := by
  ring

theorem scale_loss_at_afe (σ : ℚ) :
    ((3 * (1 / 2) - 1) * (1 + σ)) / (2 * (1 / 2)) =
      (1 + σ) / 2 := by
  ring

theorem coincidence_product_not_divisible
    {H d n : ℕ} (hd_pos : 0 < d) (hd_lt : d < H)
    (hcop : Nat.Coprime H n) :
    ¬ H ∣ d * n := by
  intro hdiv
  have hHd : H ∣ d := by
    exact (Nat.Coprime.dvd_mul_left hcop).mp
      (by simpa [Nat.mul_comm] using hdiv)
  have hle : H ≤ d := Nat.le_of_dvd hd_pos hHd
  omega

theorem coincidence_zero_resonance_impossible
    {H d n : ℕ} (hd_pos : 0 < d) (hd_lt : d < H)
    (hcop : Nat.Coprime H n) :
    ¬ d * n ≡ 0 [MOD 2 * H] := by
  intro hmod
  have hmodH : d * n ≡ 0 [MOD H] :=
    hmod.of_dvd ⟨2, by omega⟩
  exact coincidence_product_not_divisible hd_pos hd_lt hcop
    (Nat.modEq_zero_iff_dvd.mp hmodH)

theorem coincidence_half_resonance_impossible
    {H d n : ℕ} (hd_pos : 0 < d) (hd_lt : d < H)
    (hcop : Nat.Coprime H n) :
    ¬ d * n ≡ H [MOD 2 * H] := by
  intro hmod
  have hmodH : d * n ≡ H [MOD H] :=
    hmod.of_dvd ⟨2, by omega⟩
  have hH0 : H ≡ 0 [MOD H] :=
    Nat.modEq_zero_iff_dvd.mpr (dvd_refl H)
  have hdn0 : d * n ≡ 0 [MOD H] := hmodH.trans hH0
  exact coincidence_product_not_divisible hd_pos hd_lt hcop
    (Nat.modEq_zero_iff_dvd.mp hdn0)

theorem stratum_branch_iff
    (R a₀ ν s w M : ℕ) (hR : R ≠ 0) :
    (R * a₀ * ν + s ≡ s + R * w [MOD R * M]) ↔
      (a₀ * ν ≡ w [MOD M]) := by
  constructor
  · intro h
    have hscaled : R * (a₀ * ν) ≡ R * w [MOD R * M] := by
      apply Nat.ModEq.add_left_cancel' s
      simpa [mul_assoc, add_comm] using h
    exact Nat.ModEq.mul_left_cancel' hR hscaled
  · intro h
    have hscaled : R * (a₀ * ν) ≡ R * w [MOD R * M] :=
      h.mul_left' R
    have hadd := hscaled.add_left s
    simpa [mul_assoc, add_comm] using hadd

theorem stratum_zero_branch_iff
    (R a₀ ν s t Hr : ℕ) (hR : R ≠ 0) :
    (R * a₀ * ν + s ≡ s + R * t [MOD R * (2 * Hr)]) ↔
      (a₀ * ν ≡ t [MOD 2 * Hr]) := by
  exact stratum_branch_iff R a₀ ν s t (2 * Hr) hR

theorem stratum_half_branch_iff
    (R a₀ ν s t Hr : ℕ) (hR : R ≠ 0) :
    (R * a₀ * ν + s ≡ s + R * (t + Hr) [MOD R * (2 * Hr)]) ↔
      (a₀ * ν ≡ t + Hr [MOD 2 * Hr]) := by
  exact stratum_branch_iff R a₀ ν s (t + Hr) (2 * Hr) hR

theorem int_stratum_scale_iff
    (R x y M : ℤ) (hR : R ≠ 0) :
    (R * x ≡ R * y [ZMOD R * M]) ↔
      (x ≡ y [ZMOD M]) := by
  simp only [Int.modEq_iff_dvd, ← mul_sub]
  constructor
  · exact Int.dvd_of_mul_dvd_mul_left hR
  · exact fun h => Int.mul_dvd_mul_left R h

theorem int_stratum_branch_iff
    (R a₀ ν s w M : ℤ) (hR : R ≠ 0) :
    (R * a₀ * ν + s ≡ s + R * w [ZMOD R * M]) ↔
      (a₀ * ν ≡ w [ZMOD M]) := by
  constructor
  · intro h
    have hscaled : R * (a₀ * ν) ≡ R * w [ZMOD R * M] := by
      apply Int.ModEq.add_left_cancel' s
      simpa [mul_assoc, add_comm] using h
    exact (int_stratum_scale_iff R (a₀ * ν) w M hR).mp hscaled
  · intro h
    have hscaled : R * (a₀ * ν) ≡ R * w [ZMOD R * M] :=
      (int_stratum_scale_iff R (a₀ * ν) w M hR).mpr h
    have hadd := hscaled.add_left s
    simpa [mul_assoc, add_comm] using hadd

theorem int_stratum_zero_branch_iff
    (R a₀ ν s t Hr : ℤ) (hR : R ≠ 0) :
    (R * a₀ * ν + s ≡ s + R * t [ZMOD R * (2 * Hr)]) ↔
      (a₀ * ν ≡ t [ZMOD 2 * Hr]) := by
  exact int_stratum_branch_iff R a₀ ν s t (2 * Hr) hR

theorem int_stratum_half_branch_iff
    (R a₀ ν s t Hr : ℤ) (hR : R ≠ 0) :
    (R * a₀ * ν + s ≡ s + R * (t + Hr) [ZMOD R * (2 * Hr)]) ↔
      (a₀ * ν ≡ t + Hr [ZMOD 2 * Hr]) := by
  exact int_stratum_branch_iff R a₀ ν s (t + Hr) (2 * Hr) hR

theorem odd_line_square_root_exponent (θ : ℚ) :
    (3 / 5 - θ) / 2 = 3 / 10 - θ / 2 := by
  ring

theorem product_centering_identity (a ah b bh : ℂ) :
    a * b - ah * bh = (a - ah) * b + ah * (b - bh) := by
  ring

theorem shallow_pair_energy_endpoint :
    (4 : ℚ) + 2 / 5 - 12 / 5 = 2 := by
  norm_num

theorem shallow_norm_consumption_miss :
    (4 : ℚ) - 17 / 5 = 3 / 5 := by
  norm_num

end SOL2CenteredShellAudit
