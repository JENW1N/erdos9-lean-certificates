import Mathlib.Tactic
import Mathlib.Algebra.Order.Chebyshev
import Mathlib.NumberTheory.Multiplicity

/-!
# Agent 5: algebraic certificate for the support-relative block radical

The finite Fourier identities, character orthogonality, and analytic scope are
documented in `AGENT5_BUDGET.md`, equations (6.66)--(6.91).  This file checks
the exact prefactors and endpoint exponent arithmetic only.
-/

namespace Agent5BlockRadical

/-- The channel-variance Parseval prefactor is exactly `q₁ q₂ / 4`. -/
theorem variance_prefactor
    {q₁ q₂ h Δ : ℝ}
    (hq₁ : q₁ ≠ 0)
    (hh : h = q₁ / 2)
    (hΔ : Δ = q₂ / q₁) :
    h ^ 2 * Δ = q₁ * q₂ / 4 := by
  rw [hh, hΔ]
  field_simp [hq₁]
  ring

/-- At the binding normalization, the support-relative radical has size `P₁`. -/
theorem binding_radical_gcd (P₁ : ℕ) :
    Nat.gcd P₁ (32 * P₁ ^ 2) = P₁ := by
  rw [Nat.gcd_eq_left_iff_dvd]
  exact ⟨32 * P₁, by ring⟩

/-- The two aligned rows in the threshold countermodel both sum to `A`. -/
theorem aligned_row_sums
    {n A W : ℝ}
    (hn0 : n ≠ 0)
    (hn1 : n ≠ 1) :
    W + (n - 1) * ((A - W) / (n - 1)) = A ∧
      n * (A / n) = A := by
  constructor
  · field_simp [sub_ne_zero.mpr hn1]
  · field_simp [hn0]

/-- Put `P₁=x⁴` and write the positive fourth root of two as `s`.
Both sides of the blockwise endpoint reduce to `16 s² x¹⁴`. -/
theorem block_endpoint_same_normal_form (s x : ℝ) :
    (2 * x ^ 4) * (2 * x ^ 4) * (2 * s * x ^ 3) ^ 2 =
        16 * s ^ 2 * x ^ 14 ∧
      (16 * x ^ 8) * (x ^ 4) * (s ^ 2 * x ^ 2) =
        16 * s ^ 2 * x ^ 14 := by
  constructor <;> ring

/-- The linear and joint square-root terms in (6.76), under `P₁=x⁴`. -/
theorem endpoint_bracket_normal_forms (s x : ℝ) :
    (4 * x ^ 4) * (2 * x ^ 8) = 8 * x ^ 12 ∧
      (16 * x ^ 8) * (s ^ 2 * x ^ 4) =
        16 * s ^ 2 * x ^ 12 := by
  constructor <;> ring

/-- If `u⁵=2`, the pair coefficient in (6.76) is `u¹⁴=2^(14/5)`. -/
theorem pair_coefficient_normal_form
    {u x : ℝ} (hu : u ^ 5 = 2) :
    (u ^ 9 * x ^ 4) * (2 * x ^ 8) = u ^ 14 * x ^ 12 := by
  rw [← hu]
  ring

/-- At epsilon `1/16`, the countermodel-to-target ratio has one uncancelled
power of the fourth-root parameter `M`. -/
theorem epsilon_sixteenth_growth
    {s D M : ℝ}
    (hs : s ≠ 0)
    (hD : D ≠ 0)
    (hM : M ≠ 0) :
    (16 * s ^ 2 * M ^ 14) / (s ^ 2 * M * (D * M ^ 12)) =
      16 * M / D := by
  field_simp [hs, hD, hM]
  ring

/-- A quadratic nested library that separates the `P₁²` distinct fibre
functions pays exactly `32 P₁` channels at `Δ=32 P₁³`. -/
theorem nested_channel_payment (P₁ : ℚ) :
    (32 * P₁ ^ 3) / (P₁ ^ 2) = 32 * P₁ := by
  by_cases h : P₁ = 0
  · simp [h]
  · field_simp [h]
    ring

/-- At `E=32P₁`, `Δ=P₁²E`, and `h=2P₁`, the masked-Gauss
Parseval coefficient `h²E/2` is exactly `2Δ`. -/
theorem masked_gauss_parseval_coefficient (P₁ : ℚ) :
    ((2 * P₁) ^ 2 * (32 * P₁)) / 2 =
      2 * (32 * P₁ ^ 3) := by
  ring

/-- The isolated one-term packet has size `h³P₁/2=q/64` in the
binding normalization `h=2P₁`, `q=256P₁⁴`. -/
theorem isolated_packet_binding_size (P₁ : ℚ) :
    ((2 * P₁) ^ 3 * P₁) / 2 =
      (256 * P₁ ^ 4) / 64 := by
  ring

/-- The collision modulus `4D` equals `q₂/P₁²` when
`D=32P₁²` and `q₂=128P₁⁴`. -/
theorem sampled_collision_modulus (P₁ : ℚ) :
    4 * (32 * P₁ ^ 2) = (128 * P₁ ^ 4) / (P₁ ^ 2) := by
  by_cases h : P₁ = 0
  · simp [h]
  · field_simp [h]
    ring

/-- At the fifth raised core, the intermediate residue fibre has exact
size (q₁/2)⁴=q₁⁴/16. -/
theorem fivefold_fibre_size (q₁ : ℚ) :
    (q₁ / 2) ^ 4 = q₁ ^ 4 / 16 := by
  ring

/-- The fractional positive interpolation candidate (m,r)=(6,6/5)
has binding decay exponent exactly 58/5. -/
theorem fractional_raised_core_exponent :
    (10 : ℚ) + 2 * 6 / 3 - 2 * (6 / 5) = 58 / 5 := by
  norm_num

/-- The explicit cited pointwise exponent 27/164 lies strictly above
the binding derivative threshold 1/8. -/
theorem explicit_pointwise_above_eighth :
    (1 / 8 : ℚ) < 27 / 164 := by
  norm_num

/-- Below the twelfth moment, every positive raised-core interpolation
has binding exponent at most twelve. -/
theorem lower_moment_positive_ceiling
    {m r : ℝ} (hm : m ≤ 6) (hr : 1 ≤ r) :
    10 + 2 * m / 3 - 2 * r ≤ 12 := by
  linarith

/-- Above the twelfth moment, a pointwise exponent at least 1/8
makes the positive interpolation exponent no larger than twelve. -/
theorem upper_moment_positive_ceiling
    {m r θ : ℝ} (hm : 6 ≤ m) (hr : 1 ≤ r) (hθ : 1 / 8 ≤ θ) :
    2 * m - 2 * (r - 1) - 16 * θ * (m - 6) ≤ 12 := by
  have hp : 0 ≤ (θ - 1 / 8) * (m - 6) :=
    mul_nonneg (sub_nonneg.mpr hθ) (sub_nonneg.mpr hm)
  nlinarith

/-- The exact diagonal-frame inequalities S₁₀ ≤ S₂⁵ ≤ card⁴ S₁₀
for arbitrary nonnegative squared magnitudes. -/
theorem fifth_moment_frame_bounds
    {ι : Type*} (s : Finset ι) (f : ι → ℝ)
    (hf : ∀ i ∈ s, 0 ≤ f i) :
    (∑ i ∈ s, f i ^ 5) ≤ (∑ i ∈ s, f i) ^ 5 ∧
      (∑ i ∈ s, f i) ^ 5 ≤
        (s.card : ℝ) ^ 4 * ∑ i ∈ s, f i ^ 5 := by
  classical
  constructor
  · induction s using Finset.induction_on with
    | empty => simp
    | @insert a s ha ih =>
        rw [Finset.sum_insert ha, Finset.sum_insert ha]
        have hfa : 0 ≤ f a := hf a (Finset.mem_insert_self a s)
        have hfs : ∀ i ∈ s, 0 ≤ f i :=
          fun i hi => hf i (Finset.mem_insert_of_mem hi)
        calc
          f a ^ 5 + ∑ i ∈ s, f i ^ 5
              ≤ f a ^ 5 + (∑ i ∈ s, f i) ^ 5 :=
                add_le_add_left (ih hfs) _
          _ ≤ (f a + ∑ i ∈ s, f i) ^ 5 :=
                pow_add_pow_le hfa (Finset.sum_nonneg hfs) (by norm_num)
  · simpa using (_root_.pow_sum_le_card_mul_sum_pow hf 4)

/-- The actual RF leak converts from the global scale to the detector and
natural-window scales with exponents `7/75` and `7/180`. -/
theorem selected_moment_gain_conversions :
    (7 / 200 : ℚ) / (3 / 8) = 7 / 75 ∧
      (7 / 200 : ℚ) / (9 / 10) = 7 / 180 := by
  norm_num

/-- On the even-valuation subsequence write `Λ=x²`.  Then the optimized
collision conductor is exactly four times the detector length `x¹⁰`. -/
theorem optimized_collision_conductor (x : ℚ) (hx : x ≠ 0) :
    (4 * x ^ 24) / ((x ^ 7) ^ 2) = 4 * x ^ 10 := by
  field_simp
  ring

/-- The three exact rows of the RF shell-localization ledger. -/
theorem rf_shell_endpoint_ledger :
    ((12 + 6 * (13 / 20 : ℚ)) / 5,
      (7 - 6 * (13 / 20 : ℚ)) / 5,
      18 / 5 - (12 + 6 * (13 / 20 : ℚ)) / 5) =
        (159 / 50, 31 / 50, 21 / 50) ∧
    ((12 + 6 * (7 / 10 : ℚ)) / 5,
      (7 - 6 * (7 / 10 : ℚ)) / 5,
      18 / 5 - (12 + 6 * (7 / 10 : ℚ)) / 5) =
        (81 / 25, 14 / 25, 9 / 25) ∧
    ((12 + 6 * (3 / 4 : ℚ)) / 5,
      (7 - 6 * (3 / 4 : ℚ)) / 5,
      18 / 5 - (12 + 6 * (3 / 4 : ℚ)) / 5) =
        (33 / 10, 1 / 2, 3 / 10) := by
  norm_num

/-- The first radial exponent equals the RF target exponent, while the
second and diagonal exponents have the displayed uniform margins. -/
theorem rf_shell_uniform_gaps
    {β : ℝ} (hβlo : 13 / 20 ≤ β) (hβhi : β ≤ 3 / 4) :
    19 / 5 - (7 - 6 * β) / 5 = (12 + 6 * β) / 5 ∧
      (12 + 6 * β) / 5 -
          (4 - (3 / 2) * ((7 - 6 * β) / 5)) ≥ 1 / 20 ∧
      (12 + 6 * β) / 5 - 3 ≥ 9 / 50 := by
  constructor
  · ring
  constructor <;> linarith

/-- The endpoint trace coordinate and its quadratic trace displacement. -/
theorem endpoint_trace_coordinate
    {P Q s δ : ℚ} (hP : P ≠ 0) (hQ : Q ≠ 0)
    (hgap : Q = P + s * δ) :
    1 - (δ / (P * Q)) * s * P = P / Q ∧
      P / Q + Q / P - 2 = (P - Q) ^ 2 / (P * Q) ∧
      (δ / (P * Q)) * s ^ 2 * δ = (P - Q) ^ 2 / (P * Q) := by
  constructor
  · field_simp [hP, hQ]
    rw [hgap]
    ring
  constructor
  · field_simp [hP, hQ]
    ring
  · field_simp [hP, hQ]
    rw [hgap]
    ring

/-- The second reduced-conductor identity for two principal-unit traces. -/
theorem fivefold_reduced_conductor_identity
    {P Q P' Q' C i j : ℚ}
    (hP : P = Q * (1 + C * i))
    (hP' : P' = Q' * (1 + C * j)) :
    C * (Q * P' * i - P * Q' * j) = P * Q' - Q * P' := by
  rw [hP, hP']
  ring

/-- Clearing two equal endpoint values gives Agent 4's completed conic. -/
theorem fivefold_endpoint_conic
    {P Q P' Q' s δ ε : ℚ}
    (hQ : Q = P + s * δ)
    (hQ' : Q' = P' + s * ε)
    (hu : δ * P' * Q' = ε * P * Q) :
    δ * ((P' + Q') / 2) ^ 2 - ε * ((P + Q) / 2) ^ 2 =
      s ^ 2 * δ * ε * (ε - δ) / 4 := by
  rw [hQ, hQ'] at hu ⊢
  linear_combination hu

/-- The exact dyadic LTE core used by the logarithmic shell isometry. -/
theorem five_pow_sub_one_padicValNat
    {n : ℕ} (hn : n ≠ 0) (heven : Even n) :
    padicValNat 2 (5 ^ n - 1) = 2 + padicValNat 2 n := by
  have h := padicValNat.pow_two_sub_pow
    (x := 5) (y := 1) (by norm_num) (by norm_num) (by norm_num) hn heven
  have h6 : padicValNat 2 6 = 1 := by native_decide
  have h4 : padicValNat 2 4 = 2 := by native_decide
  rw [h6, h4] at h
  have h' : 1 + padicValNat 2 (5 ^ n - 1) =
      1 + (2 + padicValNat 2 n) := by
    calc
      1 + padicValNat 2 (5 ^ n - 1) = padicValNat 2 n + 3 := by
        simpa [Nat.add_assoc, Nat.add_comm, Nat.add_left_comm] using h
      _ = 1 + (2 + padicValNat 2 n) := by ring
  exact Nat.add_left_cancel h'

/-- In the model `A=s^6`, `K=s^κ`, the balanced reduced-conductor term
has exponent `7/4-5κ/4`, which is at least `1/2` throughout the admissible
subprogression range `κ≤1`. -/
theorem weighted_endpoint_subprogression_floor
    {κ : ℝ} (hκ : κ ≤ 1) :
    1 / 2 ≤ 7 / 4 - 5 * κ / 4 := by
  linarith

/-- At the tightest admissible subprogression `K=s`, the three normalized
weighted endpoint exponents are exactly `-3/2`, `-2`, and `1/2`. -/
theorem weighted_endpoint_tight_exponents :
    (-1 - (1 : ℚ) / 2,
      1 / 2 - 5 * (1 : ℚ) / 2,
      7 / 4 - 5 * (1 : ℚ) / 4) =
        (-3 / 2, -2, 1 / 2) := by
  norm_num

/-- Once the odd-unit constant mode is split off, a centered endpoint
estimate plus its exact density term implies the weighted energy target,
with the normalization factor two coming from `|U(2^M)|=2^(M-1)`. -/
theorem centered_endpoint_target_implies_energy
    {energy variance zeroMode l2 density K : ℝ}
    (hK : 1 ≤ K)
    (hdensity : 0 ≤ density)
    (hsplit : energy = zeroMode + variance)
    (hzero : zeroMode ≤ 2 * density)
    (hvar : variance ≤ K ^ 2 * l2) :
    energy ≤ K ^ 2 * (l2 + 2 * density) := by
  have hK2 : 1 ≤ K ^ 2 := by nlinarith [sq_nonneg (K - 1)]
  rw [hsplit]
  calc
    zeroMode + variance ≤ 2 * density + K ^ 2 * l2 :=
      add_le_add hzero hvar
    _ ≤ K ^ 2 * (l2 + 2 * density) := by
      nlinarith

/-- Exact wrap exponents at the three RF threshold cells:
hard-band gap, required effective wrap power, required saving, and the
residual after square-root wrap cancellation. -/
theorem hard_band_wrap_endpoint_ledger :
    ((6 * (1 - (13 / 20 : ℚ)) / 5),
      2 * (13 / 20 : ℚ) - 1,
      2 * (1 - (13 / 20 : ℚ)),
      6 * (1 - (13 / 20 : ℚ)) / 5 - 3 / 10) =
        (21 / 50, 3 / 10, 7 / 10, 3 / 25) ∧
    ((6 * (1 - (7 / 10 : ℚ)) / 5),
      2 * (7 / 10 : ℚ) - 1,
      2 * (1 - (7 / 10 : ℚ)),
      6 * (1 - (7 / 10 : ℚ)) / 5 - 3 / 10) =
        (9 / 25, 2 / 5, 3 / 5, 3 / 50) ∧
    ((6 * (1 - (3 / 4 : ℚ)) / 5),
      2 * (3 / 4 : ℚ) - 1,
      2 * (1 - (3 / 4 : ℚ)),
      6 * (1 - (3 / 4 : ℚ)) / 5 - 3 / 10) =
        (3 / 10, 1 / 2, 1 / 2, 0) := by
  norm_num

/-- The one-sided physical row-length bound leaves the completion/trivial
comparison exponent `1/5 + alpha/2`, uniformly on nonnegative depths. -/
theorem translation_completion_row_deficit
    {α : ℝ} (hα : 0 ≤ α) :
    1 / 5 ≤ 1 / 5 + α / 2 := by
  linarith

/-- At the physical RF scale the reduced endpoint modulus is shallower
than the tuple width by the fixed exponent `23/5`, independently of the
subprogression exponent. -/
theorem physical_endpoint_scale_gap (κ : ℚ) :
    (7 / 5 - κ) - (6 - κ) = -23 / 5 := by
  ring

/-- The one-chart and Cauchy-recombined physical endpoint exponents at
the tight subprogression `κ=1`. -/
theorem physical_endpoint_tight_exponents :
    ((43 / 5 : ℚ) - 2 * 1,
      (43 / 5 : ℚ) - 1) = (33 / 5, 38 / 5) := by
  norm_num

/-- Exact shallow uniformity puts a flat weight entirely in the constant
endpoint mode: its fibre energy equals its normalized zero mode. -/
theorem flat_fiber_energy_is_zero_mode
    {F D q : ℚ} (hq : q ≠ 0) :
    q * (F * D / (2 * q)) ^ 2 = (F * D / 2) ^ 2 / q := by
  field_simp [hq]
  ring

/-- Interpolating the fourth and sixth moments at exponent `24/5` gives
the exact exponent `66/25`, whose gap above `12/5` is `6/25`. -/
theorem convex_moment_endpoint_ledger :
    (3 / 5 : ℚ) * 2 + (2 / 5 : ℚ) * (18 / 5) = 66 / 25 ∧
      (66 / 25 : ℚ) - 12 / 5 = 6 / 25 := by
  norm_num

/-- Throughout the selected RF threshold interval the interpolated-moment
exponent increases with the auxiliary moment order by at least `1/20`. -/
theorem convex_moment_derivative_gap
    {β : ℝ} (hβ : β ≤ 3 / 4) :
    1 / 20 ≤ 4 / 5 - β := by
  linarith

/-- Consequently `s=24/5` minimizes the current fourth--sixth convexity
family on every interval `s≥24/5` in the RF threshold range. -/
theorem convex_moment_endpoint_minimizes
    {β s : ℝ} (hβ : β ≤ 3 / 4) (hs : 24 / 5 ≤ s) :
    66 / 25 ≤
      (4 * s - 6) / 5 - (s - 24 / 5) * β := by
  have hp : 0 ≤ (s - 24 / 5) * (4 / 5 - β) :=
    mul_nonneg (sub_nonneg.mpr hs) (sub_nonneg.mpr (by linarith))
  nlinarith

/-- The endpoint attached to a pair `(P,Q=P+sδ)` is the scaled
difference of their reciprocal coordinates. -/
theorem endpoint_is_reciprocal_difference
    {P Q s : ℚ} (hP : P ≠ 0) (hQ : Q ≠ 0) (hs : s ≠ 0) :
    (Q - P) / (s * P * Q) = (1 / P - 1 / Q) / s := by
  have hSPQ : s * P * Q ≠ 0 := mul_ne_zero (mul_ne_zero hs hP) hQ
  rw [div_eq_iff hSPQ]
  field_simp [hP, hQ, hs]
  ring
  all_goals simp

/-- Exact physical exponents for the reciprocal-transform factorization:
the `L¹` exponent, its trivial comparator and saving, the energy exponent,
and the margin of the diagonal-sized variance target. -/
theorem reciprocal_endpoint_exponent_ledger :
    ((7 / 5 : ℚ) + 18 / 5 - 1,
      (7 / 5 : ℚ) + 4,
      ((7 / 5 : ℚ) + 4) - ((7 / 5 : ℚ) + 18 / 5 - 1),
      2 * ((7 / 5 : ℚ) + 18 / 5 - 1) - 7 / 5,
      2 - (7 / 5 : ℚ)) =
        (4, 27 / 5, 7 / 5, 33 / 5, 3 / 5) := by
  norm_num

/-- At `A=s^6` and `L=s^(12/5)`, the divisor-variance length exponent is
`5/2`, lying `3/2` below the lower endpoint `4` for the cited `k=5` range. -/
theorem reciprocal_divisor_variance_range_gap :
    (6 : ℚ) / (12 / 5) = 5 / 2 ∧
      (4 : ℚ) - 5 / 2 = 3 / 2 := by
  norm_num

#print axioms variance_prefactor
#print axioms binding_radical_gcd
#print axioms aligned_row_sums
#print axioms block_endpoint_same_normal_form
#print axioms endpoint_bracket_normal_forms
#print axioms pair_coefficient_normal_form
#print axioms epsilon_sixteenth_growth
#print axioms nested_channel_payment
#print axioms masked_gauss_parseval_coefficient
#print axioms isolated_packet_binding_size
#print axioms sampled_collision_modulus
#print axioms fivefold_fibre_size
#print axioms fractional_raised_core_exponent
#print axioms explicit_pointwise_above_eighth
#print axioms lower_moment_positive_ceiling
#print axioms upper_moment_positive_ceiling
#print axioms fifth_moment_frame_bounds
#print axioms selected_moment_gain_conversions
#print axioms optimized_collision_conductor
#print axioms rf_shell_endpoint_ledger
#print axioms rf_shell_uniform_gaps
#print axioms endpoint_trace_coordinate
#print axioms fivefold_reduced_conductor_identity
#print axioms fivefold_endpoint_conic
#print axioms five_pow_sub_one_padicValNat
#print axioms weighted_endpoint_subprogression_floor
#print axioms weighted_endpoint_tight_exponents
#print axioms centered_endpoint_target_implies_energy
#print axioms hard_band_wrap_endpoint_ledger
#print axioms translation_completion_row_deficit
#print axioms physical_endpoint_scale_gap
#print axioms physical_endpoint_tight_exponents
#print axioms flat_fiber_energy_is_zero_mode
#print axioms convex_moment_endpoint_ledger
#print axioms convex_moment_derivative_gap
#print axioms convex_moment_endpoint_minimizes
#print axioms endpoint_is_reciprocal_difference
#print axioms reciprocal_endpoint_exponent_ledger
#print axioms reciprocal_divisor_variance_range_gap

end Agent5BlockRadical
