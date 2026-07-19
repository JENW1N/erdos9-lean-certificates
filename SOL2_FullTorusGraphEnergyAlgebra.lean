import Mathlib.Tactic

/-!
Algebraic identities used in the full-torus energy calculation for
`m(a,d) = d / (a(a+8d))`.  The finite fiber counts are proved in the
accompanying markdown; this file machine-checks every rational normal-form
identity and the final polynomial summations.
-/

namespace SOL2FullTorusGraphEnergy

def m (a d : ℚ) : ℚ := d / (a * (a + 8 * d))

def F (C z : ℚ) : ℚ := 1 / z + 1 / (2 * C - z)

theorem eight_pair_identity
    (A D a d : ℚ)
    (ha : a ≠ 0)
    (hab : 2 * A - a ≠ 0)
    (had : a + 8 * d ≠ 0)
    (hbd : 2 * (A + 8 * D) - (a + 8 * d) ≠ 0) :
    8 * (m a d + m (2 * A - a) (2 * D - d)) =
      F A a - F (A + 8 * D) (a + 8 * d) := by
  unfold m F
  field_simp
  ring

theorem reciprocal_pair_difference
    (C u v : ℚ)
    (hu : u ≠ 0) (hCu : 2 * C - u ≠ 0)
    (hv : v ≠ 0) (hCv : 2 * C - v ≠ 0) :
    F C u - F C v =
      2 * C * (v - u) * (2 * C - u - v) /
        (u * (2 * C - u) * v * (2 * C - v)) := by
  unfold F
  field_simp
  ring

theorem centered_reciprocal_pair
    (C z : ℚ)
    (hC : C ≠ 0)
    (hplus : C + 2 * z ≠ 0)
    (hminus : C - 2 * z ≠ 0) :
    F C (C + 2 * z) =
      2 / C + 8 / C * ((z / C) ^ 2 / (1 - 4 * (z / C) ^ 2)) := by
  unfold F
  field_simp
  ring

theorem square_straightening
    (C z X : ℚ)
    (hC : C ≠ 0)
    (hden : 1 - 4 * (z / C) ^ 2 ≠ 0)
    (hX : X ^ 2 = (z / C) ^ 2 / (1 - 4 * (z / C) ^ 2)) :
    2 / C + 8 / C * ((z / C) ^ 2 / (1 - 4 * (z / C) ^ 2)) =
      2 / C + 8 / C * X ^ 2 := by
  rw [hX]

theorem special_quadratic_identity
    (A B D X Y : ℚ)
    (hA : A ≠ 0) (hB : B ≠ 0)
    (hBA : B = A + 8 * D) :
    (A⁻¹ * X ^ 2 - B⁻¹ * (X + 8 * Y) ^ 2) / 8 =
      D / (A * B) * X ^ 2 - 2 * B⁻¹ * X * Y - 8 * B⁻¹ * Y ^ 2 := by
  subst B
  field_simp
  ring

theorem normalize_cross_coefficient
    (c d U Y : ℚ) :
    (U + (1 - c) * Y) ^ 2 +
        2 * c * (U + (1 - c) * Y) * Y + 8 * d * Y ^ 2 =
      U ^ 2 + 2 * U * Y + 8 * (d + (1 - c ^ 2) / 8) * Y ^ 2 := by
  ring

theorem quadratic_factorization
    (e U Y δ : ℚ)
    (hδ : δ ^ 2 = 1 - 8 * e) :
    U ^ 2 + 2 * U * Y + 8 * e * Y ^ 2 =
      (U + (1 - δ) * Y) * (U + (1 + δ) * Y) := by
  rw [show 8 * e = 1 - δ ^ 2 by linarith]
  ring

theorem quadratic_to_standard
    (U Y δ : ℚ) :
    (U + (1 - δ) * Y) * (U + (1 + δ) * Y) =
      (U + (1 - δ) * Y) *
        ((U + (1 - δ) * Y) + 2 * (δ * Y)) := by
  ring

theorem generic_cell_sum
    (n tail : ℕ)
    (htail : tail = 4 * n) :
    4 * n ^ 2 * 2 - tail = 8 * n ^ 2 - 4 * n := by
  omega

theorem coefficient_sum_substitution (n : ℕ) :
    (8 * n ^ 2 - 16 * n) + (n ^ 2 - 8 * n) =
      9 * n ^ 2 - 24 * n := by
  omega

theorem special_energy_rescale (R n : ℕ) (hn : n = 4 * R) :
    256 * (2 * R ^ 3 - 2 * R ^ 2) = 8 * n ^ 3 - 32 * n ^ 2 := by
  subst n
  ring

theorem global_energy_rescale (n : ℕ) :
    n ^ 3 * (9 * n ^ 2 - 24 * n) = 9 * n ^ 5 - 24 * n ^ 4 := by
  ring

end SOL2FullTorusGraphEnergy
