import Mathlib

namespace SOL2PhysicalFiberAudit

/-! Algebraic identities behind the physical alternating-fiber reduction. -/

theorem product_difference_split
    (m₁ m₂ m₃ n₁ n₂ n₃ : ℤ) :
    m₁ * m₂ * m₃ - n₁ * n₂ * n₃ =
      (m₁ - n₁) * (m₂ * m₃) + n₁ * (m₂ * m₃ - n₂ * n₃) := by
  ring

theorem descended_kernel_factorization
    (m₁ n₁ X Y R d B : ℤ)
    (hm : m₁ = n₁ + R * d)
    (hX : X = Y + R * B) :
    m₁ * X - n₁ * Y = R * (d * X + n₁ * B) := by
  rw [hm, hX]
  ring

theorem fiber_parameter_linearization
    (m₁ n₁ m₂ X₀ B₀ R d t : ℤ)
    (hm : m₁ = n₁ + R * d) :
    d * (X₀ + 2 * R * m₂ * t) +
        n₁ * (B₀ + 2 * m₂ * t) =
      d * X₀ + n₁ * B₀ + 2 * m₁ * m₂ * t := by
  rw [hm]
  ring

theorem mobius_determinant
    (B₀ n X₀ R d : ℚ) :
    B₀ * (n + R * d) - 2 * ((d * X₀ + n * B₀) / 2) =
      d * (R * B₀ - X₀) := by
  ring

theorem mobius_determinant_as_product
    (B₀ n X₀ Y R d : ℚ)
    (hY : Y = X₀ - R * B₀) :
    B₀ * (n + R * d) - 2 * ((d * X₀ + n * B₀) / 2) = -d * Y := by
  rw [hY]
  ring

theorem mobius_difference
    (B C D μ k k' : ℚ)
    (hk : D + 2 * k ≠ 0)
    (hk' : D + 2 * k' ≠ 0) :
    -μ * (C + B * k') / (D + 2 * k') -
        (-μ * (C + B * k) / (D + 2 * k)) =
      -μ * (B * D - 2 * C) * (k' - k) /
        ((D + 2 * k) * (D + 2 * k')) := by
  field_simp
  ring

theorem mixed_phase_matrix_determinant
    (R S m a : ℚ) :
    (2 * R * m) * (2 * m) - (2 * R * S * m) * (2 * a) =
      4 * R * m * (m - S * a) := by
  ring

theorem direct_fiber_miss :
    (18 : ℚ) / 5 - 17 / 5 = 1 / 5 := by
  norm_num

theorem lemmaQ_counterfactual_miss :
    (22 : ℚ) / 5 - 17 / 5 = 1 := by
  norm_num

theorem unique_residue_interval_ratio :
    (1 : ℚ) - 12 / 5 = -7 / 5 := by
  norm_num

theorem live_packet_target :
    (3 : ℚ) + 1 / 5 = 16 / 5 := by
  norm_num

theorem live_two_A_gap :
    (132 : ℚ) / 35 - 16 / 5 = 4 / 7 := by
  norm_num

theorem wrapping_mean_residue_fiber_exponent :
    (4 : ℚ) - 12 / 5 = 8 / 5 := by
  norm_num

theorem restricted_off_diagonal_target :
    (2 : ℚ) - 1 / 5 = 9 / 5 := by
  norm_num

end SOL2PhysicalFiberAudit
