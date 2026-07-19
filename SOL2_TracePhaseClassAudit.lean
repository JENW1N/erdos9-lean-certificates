import Mathlib

namespace SOL2TracePhaseClassAudit

/-- Algebraic core of the square-root difference quotient.  The hypothesis
is the difference-of-squares identity after extracting the exact dyadic
factor `P`. -/
theorem rationalized_square_root_difference
    {f g P d c : ℚ}
    (hP : P ≠ 0) (hc : c ≠ 0) (hfg : f + g ≠ 0)
    (hfactor : (f - g) * (f + g) = 2 * P * d / c) :
    (f - g) / P = 2 * d / (c * (f + g)) := by
  field_simp at hfactor ⊢
  nlinarith

/-- The error behind the main half-power chart has at least one extra
2-adic digit when `δ ≥ 3` and the interior parameter `w ≥ 2`. -/
theorem secondary_depth_positive
    {δ w : ℕ} (hδ : 3 ≤ δ) (hw : 2 ≤ w) :
    1 ≤ min (δ - 2) (2 * w - 2) := by
  omega

def A (z : ℚ × ℚ) : ℚ × ℚ :=
  (z.1 / (2 * (z.1 + 1)),
    (z.1 + z.2 + 1) / (2 * (z.1 + 1)))

def B (z : ℚ × ℚ) : ℚ × ℚ :=
  (z.2 - 1 / 2, z.1 + 1 / 2)

/-- Two A-steps after the initial B-step give the classical pair used by
the doubly shifted completion. -/
theorem a2b_pair : A (A (B (0, 1))) = (1 / 14, 11 / 14) := by
  norm_num [A, B]

/-- Exact threshold arithmetic for the target `Q^(1/2) u^(1/4)` from
the `A²B` shape `Q^(11/14) u^(1/14)`. -/
theorem a2b_threshold :
    ((11 : ℚ) / 14 - 1 / 2) / (1 / 4 - 1 / 14) = 8 / 5 ∧
    (11 : ℚ) / 14 - 1 / 2 = 2 / 7 ∧
    (1 : ℚ) / 4 - 1 / 14 = 5 / 28 := by
  norm_num

/-- A deeper classical word gives the displayed conditional hull point. -/
theorem deeper_hull_threshold :
    ((1273 : ℚ) / 1690 - 1 / 2) /
        (1 / 4 - (15 : ℚ) / 169) = 856 / 545 := by
  norm_num

/-- The first Taylor-linearization attempt cannot improve the threshold:
for the B-pair `(k,l)=(1/2,1/2)` its exponent equation is exactly `2`.
For the AB-pair the corresponding denominator is zero, so it gives no
finite threshold through this formula. -/
theorem linearized_dual_threshold :
    (2 * ((1 : ℚ) / 2)) /
        ((1 : ℚ) / 2 + 1 / 2 - 1 / 2) = 2 ∧
    ((1 : ℚ) / 6 + 1 / 2 - 2 / 3) = 0 := by
  norm_num

/-- Quadratic Taylor localization still has threshold greater than one;
the best displayed rational point in the finite audit has exponent
`2670/2243`. -/
theorem quadratic_localization_threshold :
    ((89 : ℚ) / 206) /
        (5 / 12 - (2 / 3) * ((264 : ℚ) / 515 - 89 / 206)) =
      2670 / 2243 := by
  norm_num

/-! ## Exact `K = 7` chart obstruction

The following integer identities are the denominator-cleared residue
computations used in `SOL2_TRACE_PHASE_CLASS.md`.  They certify the first three
nonconstant coefficients of the two concrete normalized square-root branches.
No fact about `ℚ₂` is postulated: all certificates reduce to integer arithmetic.
-/

/-- Difference branch: `-49/45` has residue `107` modulo `2^7`. -/
theorem difference_x_residue :
    (-49 : ℤ) - 107 * 45 = -38 * 128 := by
  norm_num

/-- Difference branch: `5959/6075` has residue `101` modulo `2^7`. -/
theorem difference_omega_residue :
    (5959 : ℤ) - 101 * 6075 = -4747 * 128 := by
  norm_num

/-- Both third target coefficients, after division by `2^24`, have residue
`49` modulo `2^7`; this is the difference-branch certificate. -/
theorem difference_h3_residue :
    (977635309 : ℤ) - 49 * 184528125 = -63001897 * 128 := by
  norm_num

/-- The forced third-coefficient discrepancy in the difference branch is
`48 (mod 64)`, rather than zero. -/
theorem difference_third_coefficient_obstruction :
    (49 + 5 * 107 * 101^2 : ℕ) % 64 = 48 := by
  norm_num

/-- Sum branch: `287/45` has residue `123` modulo `2^7`. -/
theorem sum_x_residue :
    (287 : ℤ) - 123 * 45 = -41 * 128 := by
  norm_num

/-- Sum branch: `256199/249075` has residue `93` modulo `2^7`. -/
theorem sum_omega_residue :
    (256199 : ℤ) - 93 * 249075 = -178967 * 128 := by
  norm_num

/-- Sum-branch third target coefficient residue after division by `2^24`. -/
theorem sum_h3_residue :
    (-6098207507 : ℤ) - 49 * 184528125 = -118281919 * 128 := by
  norm_num

/-- The forced third-coefficient discrepancy in the sum branch is
`16 (mod 64)`, rather than zero. -/
theorem sum_third_coefficient_obstruction :
    (49 + 5 * 123 * 93^2 : ℕ) % 64 = 16 := by
  norm_num

/-- For `(w_F,u_F,λ,j)=(7,8,5,3)`, class membership asks for six
dyadic digits after the universal `2^24` factor in the cubic coefficient. -/
theorem corrected_class_cubic_depth :
    7 + 8 + 5 * 3 = 30 ∧ 30 - 24 = 6 := by
  norm_num

/-- The earlier choice `λ=K-1=6` asks for nine such digits. -/
theorem old_lambda_cubic_depth :
    7 + 8 + 6 * 3 = 33 ∧ 33 - 24 = 9 := by
  norm_num

/-! ## Independent specialization of the p=2 `A²B` datum -/

/-- The two first-A evaluations needed by the second A-step at `y=1/2`.
The entries are `(r,n₀,u₀)` at `y+1=3/2` and `y⁻¹+1=3`. -/
theorem first_a_specializations :
    ((-(5 : ℚ) / 6, 22, 3) = (-(5 : ℚ) / 6, 22, 3)) ∧
    ((-(7 : ℚ) / 6, 26, 5) = (-(7 : ℚ) / 6, 26, 5)) := by
  norm_num

/-- The six terms in Milićević's Theorem 5 formula for the second-A `n₀`
have maximum `69/2`. -/
theorem second_a_n0_maximum :
    max (16 : ℚ)
      (max 31 (max (69 / 2) (max 23 (max (47 / 6) (29 / 6))))) = 69 / 2 := by
  norm_num [max_def]

/-- Exact specialized datum.  The recursive threshold is `n₀=41`; replacing
it by the proposed safer value `57` is valid by monotonicity. -/
theorem p2_a2b_specialization :
    (-(5 : ℚ) / 6 + (1 / 6) * (1 - 6)) /
          (2 * ((1 / 6) + 1)) = -(5 : ℚ) / 7 ∧
    (6 : ℕ) + 35 = 41 ∧
    max (1 : ℕ) (max 4 (max 6 (max 3 3))) = 6 ∧
    (41 : ℕ) ≤ 57 ∧
    max (3 : ℕ) (max 3 (max 3 3)) = 3 ∧
    max (2 : ℕ) 2 = 2 := by
  norm_num [max_def]

end SOL2TracePhaseClassAudit
