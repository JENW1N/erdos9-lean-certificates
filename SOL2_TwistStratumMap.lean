import Mathlib

/-!
Exact algebra used in `SOL2_TWIST_STRATUM_MAP.md`.
-/

theorem reciprocal_endpoint_recenter
    (A K c z : ℚ)
    (hA : A ≠ 0)
    (hAc : A + K * c ≠ 0)
    (hAcz : A + K * (c + z) ≠ 0) :
    -(c + z) / (A * (A + K * (c + z))) =
      -c / (A * (A + K * c)) -
      z / ((A + K * c) * ((A + K * c) + K * z)) := by
  rw [show A + K * (c + z) = A + K * c + K * z by ring] at hAcz ⊢
  field_simp
  ring

theorem reciprocal_endpoint_split
    (B K z : ℚ)
    (hB : B ≠ 0)
    (hBz : B + K * z ≠ 0) :
    -z / (B * (B + K * z)) =
      -z / B ^ 2 + K * z ^ 2 / (B ^ 2 * (B + K * z)) := by
  field_simp
  ring

theorem taylor_quotient_mod_eight_identity
    (A E δ η x : ℤ) :
    let D := 2 * E
    let v := 2 * D * η
    let P :=
      δ * (-4 * v ^ 2 * x - v ^ 2 + 8 * v * x ^ 2 + 2 * v * x
          - 4 * x ^ 3 - x ^ 2)
      + 4 * D * η ^ 2 * (-4 * A * x - A)
      + 2 * η * (4 * A * x ^ 2 + 2 * A * x)
    let R := -δ * x ^ 2 - 4 * δ * x ^ 3 + 4 * A * η * x
    P = R + 8 *
      (η * (-4 * A * E * η * x - A * E * η + A * x ^ 2
        - 8 * E ^ 2 * δ * η * x - 2 * E ^ 2 * δ * η
        + 4 * E * δ * x ^ 2 + E * δ * x)) := by
  dsimp
  ring

theorem bad_center_residue_identity
    (a d e y : ℤ) :
    let A := 2 * a + 1
    let δ := 2 * d + 1
    let η := 2 * e + 1
    let x := 4 * y + 2
    let R := -δ * x ^ 2 - 4 * δ * x ^ 3 + 4 * A * η * x
    R = 4 + 8 *
      (8 * a * e * y + 4 * a * e + 4 * a * y + 2 * a
       - 64 * d * y ^ 3 - 100 * d * y ^ 2 - 52 * d * y - 9 * d
       + 4 * e * y + 2 * e - 32 * y ^ 3 - 50 * y ^ 2 - 24 * y - 4) := by
  dsimp
  ring

theorem deep_center_residue_identity
    (a d e y : ℤ) :
    let A := 2 * a + 1
    let δ := 2 * d + 1
    let η := 2 * e + 1
    let x := 4 * y
    let R := -δ * x ^ 2 - 4 * δ * x ^ 3 + 4 * A * η * x
    ∃ q : ℤ, R = 8 * q := by
  dsimp
  refine ⟨-2 * y *
    (-4 * a * e - 2 * a + 32 * d * y ^ 2 + 2 * d * y
      - 2 * e + 16 * y ^ 2 + y - 1), ?_⟩
  ring

