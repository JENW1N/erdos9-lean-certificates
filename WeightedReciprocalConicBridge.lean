import Mathlib.Tactic

/-!
# Weighted reciprocal-conic bridge: scalar inequalities
-/

namespace WeightedReciprocalConicBridge

/-- The elementary constant comparison used in weighted CD4, equation (2.6). -/
theorem directRangeConstant
    (F K R : ℝ)
    (hF : 2 ≤ F) (hK : 8 ≤ K) (hR : F ≤ R) :
    (1 + 8 * F / K) * (1 + F ^ 3 / R) ≤
      8 * (F ^ 2 + F ^ 4 / (K * R)) := by
  have hKpos : 0 < K := lt_of_lt_of_le (by norm_num) hK
  have hRpos : 0 < R := lt_of_lt_of_le (by norm_num) (hF.trans hR)
  have hFK : 8 * F / K ≤ F := by
    apply (div_le_iff₀ hKpos).2
    nlinarith
  have hF3 : F ^ 3 / R ≤ F ^ 2 := by
    apply (div_le_iff₀ hRpos).2
    nlinarith [sq_nonneg F]
  have hcross : (8 * F / K) * (F ^ 3 / R) = 8 * F ^ 4 / (K * R) := by
    field_simp
    <;> ring
  have hexpand :
      (1 + 8 * F / K) * (1 + F ^ 3 / R) =
        1 + 8 * F / K + F ^ 3 / R + 8 * F ^ 4 / (K * R) := by
    calc
      (1 + 8 * F / K) * (1 + F ^ 3 / R) =
          1 + 8 * F / K + F ^ 3 / R +
            (8 * F / K) * (F ^ 3 / R) := by ring
      _ = 1 + 8 * F / K + F ^ 3 / R + 8 * F ^ 4 / (K * R) := by
        rw [hcross]
  have hFone : 1 ≤ F ^ 2 := by nlinarith [sq_nonneg (F - 1)]
  have hFself : F ≤ F ^ 2 := by nlinarith [sq_nonneg (F - 1)]
  calc
    (1 + 8 * F / K) * (1 + F ^ 3 / R) =
        1 + 8 * F / K + F ^ 3 / R + 8 * F ^ 4 / (K * R) := hexpand
    _ ≤ 1 + F + F ^ 2 + 8 * F ^ 4 / (K * R) := by linarith
    _ ≤ 8 * (F ^ 2 + F ^ 4 / (K * R)) := by
      ring_nf
      nlinarith

/-- At the comparison modulus `q₀ = K F²`, the density term is at most
one eighth of the diagonal term. -/
theorem largeRangeConstant
    (F K : ℝ) (hF : 0 ≤ F) (hK : 8 ≤ K) :
    F ^ 2 + F ^ 4 / (K * F ^ 2) ≤ (9 / 8 : ℝ) * F ^ 2 := by
  by_cases hF0 : F = 0
  · simp [hF0]
  have hKpos : 0 < K := lt_of_lt_of_le (by norm_num) hK
  have hFpos : 0 < F := lt_of_le_of_ne hF (Ne.symm hF0)
  have hcollapse : F ^ 4 / (K * F ^ 2) = F ^ 2 / K := by
    field_simp [hF0]
    <;> ring
  rw [hcollapse]
  have hdiv : F ^ 2 / K ≤ F ^ 2 / 8 := by
    exact (div_le_div_iff_of_pos_left (sq_pos_of_pos hFpos) hKpos (by norm_num)).2 hK
  nlinarith

/-- Squared diagonal normalization from (3.9). -/
theorem diagonalNormalization
    (F E R N : ℝ)
    (hE : E ≠ 0) (hR : R ≠ 0)
    (hN : N = F ^ 4 / (4 * E ^ 2 * R)) :
    F ^ 12 = 64 * E ^ 6 * R ^ 3 * N ^ 3 := by
  rw [hN]
  field_simp [hE, hR]
  ring

/-- Natural-density normalization from (3.9). -/
theorem densityNormalization
    (F E R T N : ℝ)
    (hE : E ≠ 0) (hR : R ≠ 0) (hT : T ≠ 0)
    (hN : N = F ^ 4 / (4 * E ^ 2 * R)) :
    F ^ 8 / (E * R * T) = 16 * E ^ 3 * R * (N ^ 2 / T) := by
  rw [hN]
  field_simp [hE, hR, hT]
  ring

#print axioms directRangeConstant
#print axioms largeRangeConstant
#print axioms diagonalNormalization
#print axioms densityNormalization

end WeightedReciprocalConicBridge
