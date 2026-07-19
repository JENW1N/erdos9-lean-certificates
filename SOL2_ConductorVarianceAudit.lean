import Mathlib

namespace SOL2ConductorVarianceAudit

theorem binary_cubic_increment (m d : ℝ) :
    (m + d) ^ 3 + (m - d) ^ 3 - 2 * m ^ 3 = 6 * m * d ^ 2 := by
  ring

theorem binary_square_projection
    (m d v₀ v₁ : ℝ) :
    ((m + d) ^ 2 + v₀ - ((m - d) ^ 2 + v₁)) / 2 =
      2 * m * d + (v₀ - v₁) / 2 := by
  ring

theorem binary_variance_paraproduct_split
    (m d v₀ v₁ : ℝ) :
    d * (((m + d) ^ 2 + v₀ - ((m - d) ^ 2 + v₁)) / 2) =
      ((m + d) ^ 3 + (m - d) ^ 3 - 2 * m ^ 3) / 3 +
        d * (v₀ - v₁) / 2 := by
  ring

theorem self_absorbing_rearrangement
    (M D C R : ℝ)
    (h : (M - D) / 2 = (M - C) / 3 + R / 2) :
    M = 3 * D - 2 * C + 3 * R := by
  linarith

theorem self_absorbing_upper_bound
    (M D C R : ℝ)
    (h : M = 3 * D - 2 * C + 3 * R)
    (hC : 0 ≤ C) :
    M ≤ 3 * D + 3 * |R| := by
  rw [h]
  have hR : R ≤ |R| := le_abs_self R
  linarith

theorem centered_cube_expansion (A N : ℝ) :
    (A - N) ^ 3 = A ^ 3 - 3 * N * A ^ 2 + 3 * N ^ 2 * A - N ^ 3 := by
  ring

theorem residual_centered_third_rearrangement
    (M₁ M₂ M₃ R N L : ℝ)
    (hM₁ : M₁ = L * N)
    (hres : M₃ = 3 * N * M₂ - 2 * L * N ^ 3 + 3 * R) :
    M₃ - 3 * N * M₂ + 3 * N ^ 2 * M₁ - L * N ^ 3 = 3 * R := by
  rw [hM₁, hres]
  ring

theorem sum_centered_cubes
    {ι : Type*} [DecidableEq ι]
    (s : Finset ι) (A : ι → ℝ) (N : ℝ) :
    (∑ i ∈ s, (A i - N) ^ 3) =
      (∑ i ∈ s, A i ^ 3) -
        3 * N * (∑ i ∈ s, A i ^ 2) +
        3 * N ^ 2 * (∑ i ∈ s, A i) -
        (s.card : ℝ) * N ^ 3 := by
  calc
    (∑ i ∈ s, (A i - N) ^ 3) =
        ∑ i ∈ s,
          (A i ^ 3 - 3 * N * A i ^ 2 + 3 * N ^ 2 * A i - N ^ 3) := by
            apply Finset.sum_congr rfl
            intro i hi
            ring
    _ = (∑ i ∈ s, A i ^ 3) -
          3 * N * (∑ i ∈ s, A i ^ 2) +
          3 * N ^ 2 * (∑ i ∈ s, A i) -
          (s.card : ℝ) * N ^ 3 := by
            simp only [Finset.sum_sub_distrib, Finset.sum_add_distrib,
              Finset.mul_sum, Finset.sum_const, nsmul_eq_mul]

theorem residual_eq_sum_centered_cubes
    {ι : Type*} [DecidableEq ι]
    (s : Finset ι) (A : ι → ℝ) (N R : ℝ)
    (hsum : (∑ i ∈ s, A i) = (s.card : ℝ) * N)
    (hthird : (∑ i ∈ s, A i ^ 3) =
      3 * N * (∑ i ∈ s, A i ^ 2) -
        2 * (s.card : ℝ) * N ^ 3 + 3 * R) :
    3 * R = ∑ i ∈ s, (A i - N) ^ 3 := by
  rw [sum_centered_cubes, hsum, hthird]
  ring

theorem low_packet_cap_exponent :
    (2 : ℚ) + 2 * (7 / 10) = 17 / 5 := by
  norm_num

theorem critical_fiber_exponent :
    (6 : ℚ) - 12 / 5 = 18 / 5 := by
  norm_num

theorem tightened_fiber_identity (β : ℚ) :
    6 - β = 17 / 5 - (β - 13 / 5) := by
  ring

theorem saturated_fiber_identity :
    (3 : ℚ) = 17 / 5 - 2 / 5 := by
  norm_num

theorem tightened_fiber_saving_positive
    {β : ℚ} (hβ : 13 / 5 < β) :
    0 < β - 13 / 5 := by
  linarith

end SOL2ConductorVarianceAudit
