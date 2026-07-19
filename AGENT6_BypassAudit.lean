import Mathlib

/-!
# Agent 6: corrected signed-cubic and exposure-lens audit

This file certifies the finite algebra in AGENT6_BYPASS.md.  It introduces no
analytic moment estimate as an axiom.
-/

namespace Agent6BypassAudit

/-! ## Centered-cube algebra -/

theorem robust_centered_cubic (A ν : ℝ) (hA : 0 ≤ A) :
    A ^ 3 ≤ (A - ν) ^ 3 + 3 * ν * A ^ 2 + ν ^ 3 := by
  have h : 0 ≤ 3 * A * ν ^ 2 := by positivity
  nlinarith

theorem robust_centered_cubic_gap (A ν : ℝ) :
    (A - ν) ^ 3 + 3 * ν * A ^ 2 + ν ^ 3 - A ^ 3
      = 3 * A * ν ^ 2 := by
  ring

theorem selected_centered_cube_lower (A ν : ℝ)
    (_hν : 0 ≤ ν) (hA : 2 * ν ≤ A) :
    A ^ 3 / 8 ≤ (A - ν) ^ 3 := by
  have hlin : 0 ≤ A - 2 * ν := by linarith
  have hquad : 0 ≤ 7 * A ^ 2 - 10 * A * ν + 4 * ν ^ 2 := by
    nlinarith [sq_nonneg (7 * A - 5 * ν)]
  have hprod :
      0 ≤ (A - 2 * ν) * (7 * A ^ 2 - 10 * A * ν + 4 * ν ^ 2) :=
    mul_nonneg hlin hquad
  have hfactor :
      8 * (A - ν) ^ 3 - A ^ 3 =
        (A - 2 * ν) * (7 * A ^ 2 - 10 * A * ν + 4 * ν ^ 2) := by
    ring
  rw [← hfactor] at hprod
  linarith

theorem selected_centered_cube_upper (A ν : ℝ)
    (hν : 0 ≤ ν) (hA : 2 * ν ≤ A) :
    (A - ν) ^ 3 ≤ A ^ 3 := by
  have hA0 : 0 ≤ A := by linarith
  have hquad : 0 ≤ 3 * A ^ 2 - 3 * A * ν + ν ^ 2 := by
    nlinarith [sq_nonneg (2 * A - ν), sq_nonneg ν]
  have hprod : 0 ≤ ν * (3 * A ^ 2 - 3 * A * ν + ν ^ 2) :=
    mul_nonneg hν hquad
  have hfactor :
      A ^ 3 - (A - ν) ^ 3 =
        ν * (3 * A ^ 2 - 3 * A * ν + ν ^ 2) := by
    ring
  rw [← hfactor] at hprod
  linarith

theorem selected_centered_cube_equiv (A ν : ℝ)
    (hν : 0 ≤ ν) (hA : 2 * ν ≤ A) :
    A ^ 3 / 8 ≤ (A - ν) ^ 3 ∧ (A - ν) ^ 3 ≤ A ^ 3 :=
  ⟨selected_centered_cube_lower A ν hν hA,
   selected_centered_cube_upper A ν hν hA⟩

theorem centered_middle_term (A ν : ℝ) (hν : 0 ≤ ν) :
    2 * ν ^ 2 * A ≤ ν * A ^ 2 + ν ^ 3 := by
  have hsq : 0 ≤ ν * (A - ν) ^ 2 := mul_nonneg hν (sq_nonneg (A - ν))
  nlinarith

theorem centered_positive_difference_bound (L4 L2 L0 : ℝ)
    (h4 : 0 ≤ L4) (h2 : 0 ≤ L2) (h0 : 0 ≤ L0)
    (hmid : 2 * L2 ≤ L4 + L0) :
    |(-3 * L4 + 3 * L2 - L0)| ≤ 9 / 2 * L4 + 5 / 2 * L0 := by
  rw [abs_le]
  constructor <;> nlinarith

theorem completed_packet_spike_lower (A ν N : ℝ)
    (hν : 0 ≤ ν) (hA : 2 * ν ≤ A) (hcube : 16 * N * ν ^ 3 ≤ A ^ 3) :
    A ^ 3 / 16 ≤ (A - ν) ^ 3 - (N - 1) * ν ^ 3 := by
  have hsel := selected_centered_cube_lower A ν hν hA
  have hν3 : 0 ≤ ν ^ 3 := pow_nonneg hν 3
  nlinarith

theorem completed_packet_selected_mass_lower (C S6 ν N : ℝ)
    (hpacket : S6 / 8 - N * ν ^ 3 ≤ C)
    (hspike : 16 * N * ν ^ 3 ≤ S6) :
    S6 / 16 ≤ C := by
  nlinarith

/-! ## Rational exposure geometry -/

def D (δ : ℚ) : ℚ := 13 + 5 * δ
def u0 (δ : ℚ) : ℚ := 5 / D δ
def B (δ : ℚ) : ℚ := 30 / D δ
def beta0 : ℚ := 7 / 10
def betaL (δ : ℚ) : ℚ := beta0 - δ / 2
def betaR (δ : ℚ) : ℚ := beta0 + δ / 2
def seamU (δ : ℚ) : ℚ := 5 * (4 + 5 * δ) / (4 * D δ)

def target (δ β : ℚ) : ℚ := B δ * (1 - β)
def fM (β u : ℚ) : ℚ := 6 * u * (1 - β)
def fS (δ β u : ℚ) : ℚ := 1 + u * (17 / 5 - δ - 6 * β)
def fI (β u : ℚ) : ℚ := 1 - (4 * β - 2) * u
def fG (β u : ℚ) : ℚ := 1 - 2 * (4 * β - 12 / 5) * u

def uLeft (δ β : ℚ) : ℚ :=
  (1 - target δ β) / (4 * β - 2)

def uRight (δ β : ℚ) : ℚ :=
  (1 - target δ β) / (2 * (4 * β - 12 / 5))

theorem fraction_subtract (a b c d : ℚ) (hc : c ≠ 0) (hd : d ≠ 0) :
    a / c - b / d = (a * d - b * c) / (d * c) := by
  field_simp [hc, hd]
  ring

theorem D_pos {δ : ℚ} (hδ : 0 < δ) : 0 < D δ := by
  simp only [D]
  linarith

theorem B_eq_six_u0 (δ : ℚ) : B δ = 6 * u0 δ := by
  simp only [B, u0]
  ring

theorem target_eq_fM_u0 (δ β : ℚ) :
    target δ β = fM β (u0 δ) := by
  simp only [target, fM, B_eq_six_u0]

theorem optimized_length_relation (δ : ℚ) (hD : D δ ≠ 0) :
    u0 δ * (13 / 5 + δ) = 1 := by
  simp only [u0, D] at *
  field_simp [hD]
  ring

theorem detector_play_balance (δ β u : ℚ)
    (hu : u * (13 / 5 + δ) = 1) :
    fS δ β u = fM β u := by
  simp only [fS, fM]
  calc
    1 + u * (17 / 5 - δ - 6 * β) =
        6 * u * (1 - β) + (1 - u * (13 / 5 + δ)) := by ring
    _ = 6 * u * (1 - β) := by rw [hu]; ring

theorem target_eq_fS_u0 (δ β : ℚ) (hD : D δ ≠ 0) :
    target δ β = fS δ β (u0 δ) := by
  rw [target_eq_fM_u0]
  symm
  apply detector_play_balance
  exact optimized_length_relation δ hD

theorem seam_width_identity (δ : ℚ) (hD : D δ ≠ 0) :
    seamU δ - u0 δ = 25 * δ / (4 * D δ) := by
  simp only [seamU, u0]
  field_simp [hD]
  ring

theorem seam_width_pos {δ : ℚ} (hδ : 0 < δ) :
    0 < seamU δ - u0 δ := by
  have hDpos := D_pos hδ
  have hD : D δ ≠ 0 := ne_of_gt hDpos
  rw [seam_width_identity δ hD]
  positivity

theorem subdivision_margin_identity (δ : ℚ) (hD : D δ ≠ 0) :
    5 / 12 - seamU δ = 5 * (1 - 10 * δ) / (12 * D δ) := by
  simp only [seamU, D] at *
  field_simp [hD]
  ring

theorem seamU_lt_five_twelfths {δ : ℚ}
    (hδ0 : 0 < δ) (hδ1 : δ < 1 / 10) :
    seamU δ < 5 / 12 := by
  have hDpos := D_pos hδ0
  have hD : D δ ≠ 0 := ne_of_gt hDpos
  have hnum : 0 < 1 - 10 * δ := by linarith
  have hfrac : 0 < 5 * (1 - 10 * δ) / (12 * D δ) := by positivity
  rw [← subdivision_margin_identity δ hD] at hfrac
  linarith

theorem left_width_identity (δ β : ℚ)
    (hD : D δ ≠ 0) (hden : 4 * β - 2 ≠ 0) :
    uLeft δ β - u0 δ =
      (10 * β - 7 + 5 * δ) / (D δ * (4 * β - 2)) := by
  simp only [uLeft, target, B, u0, D] at *
  field_simp [hD, hden]
  ring

theorem right_width_identity (δ β : ℚ)
    (hD : D δ ≠ 0) (hden : 2 * (4 * β - 12 / 5) ≠ 0) :
    uRight δ β - u0 δ =
      (7 + 5 * δ - 10 * β) /
        (D δ * (2 * (4 * β - 12 / 5))) := by
  unfold uRight u0
  rw [fraction_subtract
    (1 - target δ β) 5 (2 * (4 * β - 12 / 5)) (D δ) hden hD]
  have hnum :
      (1 - target δ β) * D δ -
          5 * (2 * (4 * β - 12 / 5)) =
        7 + 5 * δ - 10 * β := by
    unfold target B
    field_simp [hD]
    simp only [D] at *
    ring
  rw [hnum]

theorem left_at_betaL {δ : ℚ}
    (hδ0 : 0 < δ) (hδ1 : δ < 1 / 10) :
    uLeft δ (betaL δ) = u0 δ := by
  have hDpos := D_pos hδ0
  have hD : D δ ≠ 0 := ne_of_gt hDpos
  have hdenpos : 0 < 4 * betaL δ - 2 := by
    simp only [betaL, beta0]
    linarith
  have hden : 4 * betaL δ - 2 ≠ 0 := ne_of_gt hdenpos
  apply sub_eq_zero.mp
  rw [left_width_identity δ (betaL δ) hD hden]
  simp only [betaL, beta0, D]
  ring_nf

theorem right_at_betaR {δ : ℚ}
    (hδ0 : 0 < δ) (hδ1 : δ < 1 / 10) :
    uRight δ (betaR δ) = u0 δ := by
  have hDpos := D_pos hδ0
  have hD : D δ ≠ 0 := ne_of_gt hDpos
  have hdenpos : 0 < 2 * (4 * betaR δ - 12 / 5) := by
    simp only [betaR, beta0]
    linarith
  have hden : 2 * (4 * betaR δ - 12 / 5) ≠ 0 := ne_of_gt hdenpos
  apply sub_eq_zero.mp
  rw [right_width_identity δ (betaR δ) hD hden]
  simp only [betaR, beta0, D]
  ring_nf

theorem left_at_seam (δ : ℚ) (hD : D δ ≠ 0) :
    uLeft δ beta0 = seamU δ := by
  simp only [uLeft, target, B, beta0, seamU]
  field_simp [hD]
  simp only [D] at *
  ring

theorem right_at_seam (δ : ℚ) (hD : D δ ≠ 0) :
    uRight δ beta0 = seamU δ := by
  simp only [uRight, target, B, beta0, seamU]
  field_simp [hD]
  simp only [D] at *
  ring

theorem left_width_nonneg {δ β : ℚ}
    (hδ : 0 < δ) (hβlo : betaL δ ≤ β) (hβden : 1 / 2 < β) :
    u0 δ ≤ uLeft δ β := by
  have hDpos := D_pos hδ
  have hD : D δ ≠ 0 := ne_of_gt hDpos
  have hdenpos : 0 < 4 * β - 2 := by linarith
  have hden : 4 * β - 2 ≠ 0 := ne_of_gt hdenpos
  have hnum : 0 ≤ 10 * β - 7 + 5 * δ := by
    simp only [betaL, beta0] at hβlo
    linarith
  have hfrac :
      0 ≤ (10 * β - 7 + 5 * δ) / (D δ * (4 * β - 2)) := by
    positivity
  rw [← left_width_identity δ β hD hden] at hfrac
  linarith

theorem right_width_nonneg {δ β : ℚ}
    (hδ : 0 < δ) (hβhi : β ≤ betaR δ) (hβden : 3 / 5 < β) :
    u0 δ ≤ uRight δ β := by
  have hDpos := D_pos hδ
  have hD : D δ ≠ 0 := ne_of_gt hDpos
  have hdenpos : 0 < 2 * (4 * β - 12 / 5) := by linarith
  have hden : 2 * (4 * β - 12 / 5) ≠ 0 := ne_of_gt hdenpos
  have hnum : 0 ≤ 7 + 5 * δ - 10 * β := by
    simp only [betaR, beta0] at hβhi
    linarith
  have hfrac :
      0 ≤ (7 + 5 * δ - 10 * β) /
        (D δ * (2 * (4 * β - 12 / 5))) := by
    positivity
  rw [← right_width_identity δ β hD hden] at hfrac
  linarith

theorem fI_at_uLeft (δ β : ℚ) (hden : 4 * β - 2 ≠ 0) :
    fI β (uLeft δ β) = target δ β := by
  simp only [fI, uLeft]
  field_simp [hden]

theorem fG_at_uRight (δ β : ℚ)
    (hden : 2 * (4 * β - 12 / 5) ≠ 0) :
    fG β (uRight δ β) = target δ β := by
  unfold fG uRight
  rw [mul_div_cancel₀ (1 - target δ β) hden]
  ring

theorem mvt_covers {δ β u : ℚ}
    (hu : u ≤ u0 δ) (hβ : β ≤ 1) :
    fM β u ≤ target δ β := by
  rw [target_eq_fM_u0]
  simp only [fM]
  have hc : 0 ≤ 6 * (1 - β) := by linarith
  nlinarith

theorem signed_slope_neg {δ β : ℚ}
    (hδ : δ < 1 / 10) (hβ : betaL δ ≤ β) :
    17 / 5 - δ - 6 * β < 0 := by
  simp only [betaL, beta0] at hβ
  linarith

theorem fS_difference (δ β u v : ℚ) :
    fS δ β u - fS δ β v =
      (u - v) * (17 / 5 - δ - 6 * β) := by
  simp only [fS]
  ring

theorem signed_sixth_covers {δ β u : ℚ}
    (hδ0 : 0 < δ) (hδ1 : δ < 1 / 10)
    (hβ : betaL δ ≤ β) (hu : u0 δ ≤ u) :
    fS δ β u ≤ target δ β := by
  have hD : D δ ≠ 0 := ne_of_gt (D_pos hδ0)
  have hslope : 17 / 5 - δ - 6 * β ≤ 0 :=
    le_of_lt (signed_slope_neg hδ1 hβ)
  have hprod :
      (u - u0 δ) * (17 / 5 - δ - 6 * β) ≤ 0 :=
    mul_nonpos_of_nonneg_of_nonpos (sub_nonneg.mpr hu) hslope
  have hdiff := fS_difference δ β u (u0 δ)
  have heq := target_eq_fS_u0 δ β hD
  linarith

theorem ingham_covers {δ β u : ℚ}
    (hβ : 1 / 2 < β) (hu : uLeft δ β ≤ u) :
    fI β u ≤ target δ β := by
  have hcoef : 0 < 4 * β - 2 := by linarith
  have hden : 4 * β - 2 ≠ 0 := ne_of_gt hcoef
  have hprod : 0 ≤ (4 * β - 2) * (u - uLeft δ β) :=
    mul_nonneg (le_of_lt hcoef) (sub_nonneg.mpr hu)
  have heq := fI_at_uLeft δ β hden
  simp only [fI] at *
  nlinarith

theorem gm2_covers {δ β u : ℚ}
    (hβ : 3 / 5 < β) (hu : uRight δ β ≤ u) :
    fG β u ≤ target δ β := by
  have hcoef : 0 < 2 * (4 * β - 12 / 5) := by linarith
  have hden : 2 * (4 * β - 12 / 5) ≠ 0 := ne_of_gt hcoef
  have hprod :
      0 ≤ 2 * (4 * β - 12 / 5) * (u - uRight δ β) :=
    mul_nonneg (le_of_lt hcoef) (sub_nonneg.mpr hu)
  have heq := fG_at_uRight δ β hden
  simp only [fG] at *
  nlinarith

theorem left_cusp_intersection (δ : ℚ) :
    3 / (2 - betaL δ) = B δ := by
  have hden : 2 - betaL δ = D δ / 10 := by
    simp only [betaL, beta0, D]
    ring
  rw [hden]
  simp only [B]
  by_cases h : D δ = 0
  · simp [h]
  · field_simp [h]
    ring

theorem right_cusp_intersection (δ : ℚ) :
    15 / (5 * betaR δ + 3) = B δ := by
  have hden : 5 * betaR δ + 3 = D δ / 2 := by
    simp only [betaR, beta0, D]
    ring
  rw [hden]
  simp only [B]
  by_cases h : D δ = 0
  · simp [h]
  · field_simp [h]
    ring

def cNew (δ : ℚ) : ℚ := 2 / 15 - δ / 3

theorem dial_identity (δ : ℚ) :
    1 - 2 / B δ = cNew δ := by
  simp only [B, D, cNew]
  by_cases h : 13 + 5 * δ = 0
  · have hδ : δ = -13 / 5 := by linarith
    rw [hδ]
    norm_num
  · field_simp [h]
    ring

theorem dial_decrement (δ : ℚ) :
    2 / 15 - cNew δ = δ / 3 := by
  simp only [cNew]
  ring

theorem peak_strict {δ : ℚ} (hδ : 0 < δ) :
    B δ < 30 / 13 := by
  have hDpos := D_pos hδ
  simp only [B]
  rw [div_lt_div_iff₀ hDpos (by norm_num : (0 : ℚ) < 13)]
  simp only [D]
  nlinarith

theorem positive_consumer_seam (c : ℚ) :
    (1 - c) * (30 / 13) * (3 / 10) - 2 * (3 / 10) =
      (9 / 13) * (2 / 15 - c) := by
  ring

theorem lower_term_gap (δ : ℚ) :
    17 / 5 - δ - 3 = 2 / 5 - δ := by
  ring

theorem lower_terms_fit {δ : ℚ} (hδ : δ < 2 / 5) :
    3 < 17 / 5 - δ := by
  linarith

theorem shallow_shell_miss (δ : ℚ) :
    18 / 5 - (17 / 5 - δ) = 1 / 5 + δ := by
  ring

/-! ## Restricted fractional-moment consumer -/

noncomputable def rfS : ℝ := Real.sqrt 6
noncomputable def rfP : ℝ := 2 * rfS
noncomputable def rfFA (β u : ℝ) : ℝ := 1 - 2 * rfS * (β - 1 / 2) * u
noncomputable def rfFB (β u : ℝ) : ℝ := 2 * rfS * (1 - β) * u
noncomputable def rfTau (β : ℝ) : ℝ := 9 / 4 * (1 - β)

theorem rfS_nonneg : 0 ≤ rfS := by
  exact Real.sqrt_nonneg 6

theorem rfS_sq : rfS ^ 2 = 6 := by
  simp [rfS]

theorem rfS_pos : 0 < rfS := by
  exact Real.sqrt_pos.2 (by norm_num)

theorem rfS_lt_three : rfS < 3 := by
  nlinarith [rfS_sq, rfS_nonneg]

theorem rfS_gt_two : 2 < rfS := by
  nlinarith [rfS_sq, rfS_nonneg]

theorem seven_rfS_gt_sixteen : 16 < 7 * rfS := by
  nlinarith [rfS_sq, rfS_nonneg]

theorem thirteen_rfS_lt_thirtytwo : 13 * rfS < 32 := by
  nlinarith [rfS_sq, rfS_nonneg]

theorem six_rfS_gt_thirteen : 13 < 6 * rfS := by
  nlinarith [rfS_sq, rfS_nonneg]

theorem rf_gap_identity (β u : ℝ) :
    rfFA β u - rfFB β u = 1 - rfS * u := by
  simp only [rfFA, rfFB]
  ring

theorem rf_fb_le_fa {β u : ℝ} (hu : u ≤ 13 / 32) :
    rfFB β u ≤ rfFA β u := by
  have hmul : rfS * u ≤ rfS * (13 / 32) :=
    mul_le_mul_of_nonneg_left hu rfS_nonneg
  have hstrict : rfS * (13 / 32) < 1 := by
    nlinarith [thirteen_rfS_lt_thirtytwo]
  have hgap := rf_gap_identity β u
  linarith

theorem rf_endpoint_gap :
    rfFA (11 / 15) (3 / 8) - rfTau (11 / 15) =
      (16 - 7 * rfS) / 40 := by
  simp only [rfFA, rfTau]
  ring

theorem rf_endpoint_strict :
    rfFA (11 / 15) (3 / 8) < rfTau (11 / 15) := by
  have hgap := rf_endpoint_gap
  nlinarith [seven_rfS_gt_sixteen]

theorem rf_fa_at_u0_covers {β : ℝ} (hβ : β ≤ 11 / 15) :
    rfFA β (3 / 8) ≤ rfTau β := by
  have hthree : 0 ≤ 3 - rfS := by linarith [rfS_lt_three]
  have hcoef : 0 ≤ (3 / 4 : ℝ) * (3 - rfS) := by
    exact mul_nonneg (by norm_num) hthree
  have hβgap : 0 ≤ (11 / 15 : ℝ) - β := by linarith
  have hprod :
      0 ≤ ((3 / 4 : ℝ) * (3 - rfS)) * ((11 / 15 : ℝ) - β) :=
    mul_nonneg hcoef hβgap
  have hid :
      (rfFA (11 / 15) (3 / 8) - rfTau (11 / 15)) -
          (rfFA β (3 / 8) - rfTau β) =
        ((3 / 4 : ℝ) * (3 - rfS)) * ((11 / 15 : ℝ) - β) := by
    simp only [rfFA, rfTau]
    ring
  nlinarith [rf_endpoint_strict]

theorem rf_fa_lens_covers {β u : ℝ}
    (hβlow : 2 / 3 ≤ β) (hβhigh : β ≤ 11 / 15) (hu : 3 / 8 ≤ u) :
    rfFA β u ≤ rfTau β := by
  have hβhalf : 0 ≤ β - 1 / 2 := by linarith
  have hugap : 0 ≤ u - 3 / 8 := by linarith
  have hprod :
      0 ≤ 2 * rfS * (β - 1 / 2) * (u - 3 / 8) := by
    exact mul_nonneg (mul_nonneg (mul_nonneg (by norm_num) rfS_nonneg) hβhalf) hugap
  have hid :
      rfFA β (3 / 8) - rfFA β u =
        2 * rfS * (β - 1 / 2) * (u - 3 / 8) := by
    simp only [rfFA]
    ring
  have hbase := rf_fa_at_u0_covers hβhigh
  linarith

theorem rf_lens_covers {β u : ℝ}
    (hβlow : 2 / 3 ≤ β) (hβhigh : β ≤ 11 / 15)
    (hulow : 3 / 8 ≤ u) (huhigh : u ≤ 13 / 32) :
    max (rfFA β u) (rfFB β u) ≤ rfTau β := by
  rw [max_eq_left (rf_fb_le_fa huhigh)]
  exact rf_fa_lens_covers hβlow hβhigh hulow

theorem rf_delta_constants :
    D (1 / 15) = 40 / 3 ∧ u0 (1 / 15) = 3 / 8 ∧
      B (1 / 15) = 9 / 4 ∧ seamU (1 / 15) = 13 / 32 ∧
      betaL (1 / 15) = 2 / 3 ∧ betaR (1 / 15) = 11 / 15 := by
  norm_num [D, u0, B, seamU, betaL, betaR, beta0]

theorem rf_dial_and_decrement :
    1 - 2 / (9 / 4 : ℚ) = 1 / 9 ∧ 2 / 15 - 1 / 9 = 1 / 45 := by
  norm_num

theorem rf_cap_countermodel_excess :
    0 < (27 + 21 * rfS) / 40 - (40 + 15 * rfS) / 40 := by
  nlinarith [six_rfS_gt_thirteen]

theorem rf_interpolation_miss : 0 < (rfS - 2) / 8 := by
  nlinarith [rfS_gt_two]

theorem rf_sm6_threshold_exceeds_lens :
    (1 / 10 : ℝ) < 2 / 5 * (rfS - 2) := by
  nlinarith [rfS_sq, rfS_nonneg]

/-! ## Optimized 24/5 restricted-moment consumer -/

def rfDeltaMid (p : ℚ) : ℚ := 2 * (p - 4) / (5 * (8 - p))
def rfDeltaSub (p : ℚ) : ℚ := 4 * (26 - 5 * p) / (5 * (5 * p - 8))
def rf24FA (β u : ℚ) : ℚ := 1 - (24 / 5) * (β - 1 / 2) * u
def rf24FB (β u : ℚ) : ℚ := (24 / 5) * (1 - β) * u

theorem rf_constraint_factor (p : ℚ) :
    5 * p ^ 2 - 104 * p + 384 = (5 * p - 24) * (p - 16) := by
  ring

theorem rf24_constraint_values :
    rfDeltaMid (24 / 5) = 1 / 10 ∧ rfDeltaSub (24 / 5) = 1 / 10 := by
  norm_num [rfDeltaMid, rfDeltaSub]

theorem rf24_gap_identity (β u : ℚ) :
    rf24FA β u - rf24FB β u = 1 - (12 / 5) * u := by
  simp only [rf24FA, rf24FB]
  ring

theorem rf24_fb_le_fa {δ β u : ℚ}
    (hδ0 : 0 < δ) (hδ1 : δ < 1 / 10) (hu : u ≤ seamU δ) :
    rf24FB β u ≤ rf24FA β u := by
  have hseam := seamU_lt_five_twelfths hδ0 hδ1
  have hu' : u < 5 / 12 := lt_of_le_of_lt hu hseam
  have hgap := rf24_gap_identity β u
  linarith

theorem rf24_endpoint_gap (δ : ℚ) (hD : D δ ≠ 0) :
    rf24FA (betaR δ) (u0 δ) - target δ (betaR δ) =
      (-4 / 5 + 8 * δ) / D δ := by
  simp only [rf24FA, betaR, beta0, u0, target, B, D] at *
  field_simp [hD]
  ring

theorem rf24_endpoint_strict {δ : ℚ}
    (hδ0 : 0 < δ) (hδ1 : δ < 1 / 10) :
    rf24FA (betaR δ) (u0 δ) < target δ (betaR δ) := by
  have hDpos := D_pos hδ0
  have hD : D δ ≠ 0 := ne_of_gt hDpos
  have hfrac : (-4 / 5 + 8 * δ) / D δ < 0 :=
    div_neg_of_neg_of_pos (by linarith) hDpos
  have hgap := rf24_endpoint_gap δ hD
  linarith

theorem rf24_at_u0_covers {δ β : ℚ}
    (hδ0 : 0 < δ) (hδ1 : δ < 1 / 10) (hβ : β ≤ betaR δ) :
    rf24FA β (u0 δ) ≤ target δ β := by
  have hDpos := D_pos hδ0
  have hu0pos : 0 < u0 δ := by
    simp only [u0]
    positivity
  have hcoef : 0 ≤ (6 / 5 : ℚ) * u0 δ := by positivity
  have hβgap : 0 ≤ betaR δ - β := by linarith
  have hprod :
      0 ≤ ((6 / 5 : ℚ) * u0 δ) * (betaR δ - β) :=
    mul_nonneg hcoef hβgap
  have hid :
      (rf24FA (betaR δ) (u0 δ) - target δ (betaR δ)) -
          (rf24FA β (u0 δ) - target δ β) =
        ((6 / 5 : ℚ) * u0 δ) * (betaR δ - β) := by
    simp only [rf24FA, target]
    rw [B_eq_six_u0]
    ring
  nlinarith [rf24_endpoint_strict hδ0 hδ1]

theorem rf24_fa_lens_covers {δ β u : ℚ}
    (hδ0 : 0 < δ) (hδ1 : δ < 1 / 10)
    (hβlow : betaL δ ≤ β) (hβhigh : β ≤ betaR δ)
    (hu : u0 δ ≤ u) :
    rf24FA β u ≤ target δ β := by
  have hβhalf : 0 ≤ β - 1 / 2 := by
    simp only [betaL, beta0] at hβlow
    linarith
  have hugap : 0 ≤ u - u0 δ := by linarith
  have hprod :
      0 ≤ (24 / 5 : ℚ) * (β - 1 / 2) * (u - u0 δ) := by
    positivity
  have hid :
      rf24FA β (u0 δ) - rf24FA β u =
        (24 / 5 : ℚ) * (β - 1 / 2) * (u - u0 δ) := by
    simp only [rf24FA]
    ring
  have hbase := rf24_at_u0_covers hδ0 hδ1 hβhigh
  linarith

theorem rf24_lens_covers {δ β u : ℚ}
    (hδ0 : 0 < δ) (hδ1 : δ < 1 / 10)
    (hβlow : betaL δ ≤ β) (hβhigh : β ≤ betaR δ)
    (hulow : u0 δ ≤ u) (huhigh : u ≤ seamU δ) :
    max (rf24FA β u) (rf24FB β u) ≤ target δ β := by
  rw [max_eq_left (rf24_fb_le_fa hδ0 hδ1 huhigh)]
  exact rf24_fa_lens_covers hδ0 hδ1 hβlow hβhigh hulow

theorem rf24_endpoint_gap_formula (δ : ℚ) (hD : D δ ≠ 0) :
    B δ - 20 / 9 = 10 * (1 - 10 * δ) / (9 * D δ) := by
  simp only [B, D] at *
  field_simp [hD]
  ring

theorem rf24_B_above_endpoint {δ : ℚ}
    (hδ0 : 0 < δ) (hδ1 : δ < 1 / 10) :
    20 / 9 < B δ := by
  have hDpos := D_pos hδ0
  have hD : D δ ≠ 0 := ne_of_gt hDpos
  have hnumpos : 0 < 10 * (1 - 10 * δ) := by nlinarith
  have hdenpos : 0 < 9 * D δ := mul_pos (by norm_num) hDpos
  have hnum : 0 < 10 * (1 - 10 * δ) / (9 * D δ) :=
    div_pos hnumpos hdenpos
  rw [← rf24_endpoint_gap_formula δ hD] at hnum
  linarith

theorem rf24_endpoint_dial :
    1 - 2 / (20 / 9 : ℚ) = 1 / 10 := by
  norm_num

theorem rf24_uniform_endpoint (b : ℚ)
    (h : ∀ δ : ℚ, 0 < δ → δ < 1 / 10 → b ≤ B δ) :
    b ≤ 20 / 9 := by
  by_contra hnot
  have hb : 20 / 9 < b := lt_of_not_ge hnot
  have hbase := h (1 / 20) (by norm_num) (by norm_num)
  norm_num [B, D] at hbase
  let ε : ℚ := b - 20 / 9
  let δ : ℚ := 1 / 10 - ε / 100
  have hε0 : 0 < ε := by
    dsimp [ε]
    linarith
  have hε1 : ε < 1 := by
    dsimp [ε]
    linarith
  have hδ0 : 0 < δ := by
    have hsmall : ε / 100 < 1 / 10 := by
      rw [div_lt_iff₀ (by norm_num : (0 : ℚ) < 100)]
      convert (lt_trans hε1 (by norm_num : (1 : ℚ) < 10)) using 1
      all_goals norm_num
    dsimp [δ]
    linarith
  have hδ1 : δ < 1 / 10 := by
    have hquot : 0 < ε / 100 := div_pos hε0 (by norm_num)
    dsimp [δ]
    linarith
  have hDpos := D_pos hδ0
  have hD : D δ ≠ 0 := ne_of_gt hDpos
  have hnum : 10 * (1 - 10 * δ) = ε := by
    dsimp [δ]
    ring
  have hgap := rf24_endpoint_gap_formula δ hD
  rw [hnum] at hgap
  have hdenpos : 0 < 9 * D δ := mul_pos (by norm_num) hDpos
  have hdenone : 1 < 9 * D δ := by
    simp only [D]
    nlinarith
  have hmul : ε < ε * (9 * D δ) := by
    have := mul_lt_mul_of_pos_left hdenone hε0
    simpa using this
  have hfrac : ε / (9 * D δ) < ε := by
    rw [div_lt_iff₀ hdenpos]
    exact hmul
  have hBlt : B δ < b := by
    dsimp [ε] at hgap hfrac
    linarith
  have := h δ hδ0 hδ1
  linarith

theorem rf24_cap_exponents :
    27 / 40 + (24 / 5) * (21 / 80) = (387 / 200 : ℚ) ∧
      1 + (3 / 8) * (12 / 5) = (19 / 10 : ℚ) ∧
      387 / 200 - 19 / 10 = (7 / 200 : ℚ) := by
  norm_num

theorem rf24_interpolation_miss :
    (39 / 20 : ℚ) - 19 / 10 = 1 / 20 := by
  norm_num

theorem rf24_sm6_threshold :
    (4 / 25 : ℚ) > 1 / 10 := by
  norm_num

/-! ## Abstract packet-relaxation scale -/

theorem packet_relaxation_dominance {L : ℝ} (hL : 64 ≤ L) :
    1024 * L ^ 8 * (L ^ 5 / 2) ^ 4 ≤ (L ^ 5 / 2) ^ 6 := by
  have hL0 : 0 ≤ L := by linarith
  have hsq : 4096 ≤ L ^ 2 := by nlinarith
  have hpow : 0 ≤ L ^ 28 := pow_nonneg hL0 28
  have hmul := mul_le_mul_of_nonneg_left hsq hpow
  nlinarith

theorem packet_relaxation_margin (N L : ℝ) (hL : 0 < L)
    (hdom : 1024 * L ^ 8 * N ^ 4 ≤ N ^ 6) :
    N ^ 6 / (1024 * L ^ 8) ≤
      N ^ 6 / (512 * L ^ 8) - N ^ 4 := by
  have hden : 0 < 1024 * L ^ 8 := by positivity
  have hN4 : N ^ 4 ≤ N ^ 6 / (1024 * L ^ 8) := by
    rw [le_div_iff₀ hden]
    nlinarith
  have hdouble :
      N ^ 6 / (512 * L ^ 8) =
        2 * (N ^ 6 / (1024 * L ^ 8)) := by
    field_simp [ne_of_gt hL]
    ring
  rw [hdouble]
  linarith

theorem packet_relaxation_scale (L : ℝ) (hL : L ≠ 0) :
    (L ^ 5 / 2) ^ 6 / (1024 * L ^ 8) = L ^ 22 / 65536 := by
  field_simp [hL]
  ring

theorem packet_relaxation_replication (q L : ℝ) (hL : L ≠ 0) :
    (q / (2 * L ^ 5)) * (L ^ 22 / 65536) =
      q * L ^ 17 / 131072 := by
  field_simp [hL]
  ring

/-! ## Primitive-twist obstruction algebra -/

theorem twist_expansion (N q : ℝ) :
    (N ^ 2 - N) ^ 3 - (q / 4 - 1) * N ^ 3 =
      N ^ 3 * ((N - 1) ^ 3 - (q / 4 - 1)) := by
  ring

theorem half_cube_lower {N : ℝ} (hN : 2 ≤ N) :
    N ^ 3 / 8 ≤ (N - 1) ^ 3 := by
  exact selected_centered_cube_lower N 1 (by norm_num) (by linarith)

theorem primitive_twist_lower (N q : ℝ)
    (hN : 0 ≤ N)
    (hhalf : N ^ 3 / 8 ≤ (N - 1) ^ 3)
    (hq : q / 4 ≤ N ^ 3 / 16) :
    N ^ 6 / 16 ≤
      N ^ 3 * ((N - 1) ^ 3 - (q / 4 - 1)) := by
  have hq' : q / 4 - 1 ≤ N ^ 3 / 16 := by linarith
  have hinner :
      N ^ 3 / 16 ≤ (N - 1) ^ 3 - (q / 4 - 1) := by
    linarith
  have hN3 : 0 ≤ N ^ 3 := pow_nonneg hN 3
  have hmul := mul_le_mul_of_nonneg_left hinner hN3
  nlinarith

theorem primitive_twist_bound (N q : ℝ)
    (hN : 2 ≤ N) (hq : q / 4 ≤ N ^ 3 / 16) :
    N ^ 6 / 16 ≤
      (N ^ 2 - N) ^ 3 - (q / 4 - 1) * N ^ 3 := by
  rw [twist_expansion]
  apply primitive_twist_lower N q (by linarith) (half_cube_lower hN) hq

theorem packet_spike_identity (N : ℝ) :
    (N ^ 2 - N) ^ 3 + (N - 1) * (-N) ^ 3 =
      N ^ 4 * (N - 1) * (N - 2) := by
  ring

theorem twist_scale_identity (L : ℝ) :
    ((L ^ 5 / 2) ^ 6) / 16 =
      (L ^ 12) * (L ^ 18) / 1024 := by
  ring

theorem spike_band_cube_constant :
    (7 / 10 : ℚ) ≤ (29 / 32) ^ 3 := by
  norm_num

theorem spike_band_total_margin (N : ℝ) :
    N ^ 6 / 2 ≤ (7 / 10) * N ^ 6 - N ^ 6 / 16 := by
  have hN : 0 ≤ N ^ 6 := by positivity
  nlinarith

theorem integrated_twist_scale_identity (L : ℝ) :
    ((L ^ 5 / 2) ^ 6) / 4 =
      (L ^ 12) * (L ^ 18) / 256 := by
  ring

theorem global_twist_target_gap (δ u : ℚ) :
    6 - (1 / u + 17 / 5 - δ) = 13 / 5 + δ - 1 / u := by
  ring

theorem global_negative_floor_gap (u : ℚ) :
    6 - (1 / u + 3) = 3 - 1 / u := by
  ring

theorem above_u0_target_gap {δ u : ℚ}
    (hδ : 0 < δ) (hu : u0 δ < u) :
    0 < 13 / 5 + δ - 1 / u := by
  have ha : 0 < 13 / 5 + δ := by linarith
  have hDpos := D_pos hδ
  have hD : D δ ≠ 0 := ne_of_gt hDpos
  have hu0pos : 0 < u0 δ := by
    simp only [u0]
    positivity
  have hupos : 0 < u := lt_trans hu0pos hu
  have hbalance := optimized_length_relation δ hD
  have hmul := mul_lt_mul_of_pos_right hu ha
  have hone : 1 < u * (13 / 5 + δ) := by
    rw [hbalance] at hmul
    exact hmul
  have hinv : 1 / u < 13 / 5 + δ := by
    rw [div_lt_iff₀ hupos]
    nlinarith
  linarith

theorem above_u0_negative_floor_gap {δ u : ℚ}
    (hδ0 : 0 < δ) (hδ1 : δ < 1 / 10) (hu : u0 δ < u) :
    0 < 3 - 1 / u := by
  have hDpos := D_pos hδ0
  have hu0pos : 0 < u0 δ := by
    simp only [u0]
    positivity
  have hu0third : 1 / 3 < u0 δ := by
    simp only [u0]
    rw [div_lt_div_iff₀ (by norm_num : (0 : ℚ) < 3) hDpos]
    simp only [D]
    linarith
  have huthird : 1 / 3 < u := lt_trans hu0third hu
  have hupos : 0 < u := lt_trans (by norm_num) huthird
  have hinv : 1 / u < 3 := by
    rw [div_lt_iff₀ hupos]
    nlinarith
  linarith

#print axioms robust_centered_cubic
#print axioms selected_centered_cube_equiv
#print axioms centered_positive_difference_bound
#print axioms completed_packet_spike_lower
#print axioms completed_packet_selected_mass_lower
#print axioms seam_width_pos
#print axioms signed_sixth_covers
#print axioms ingham_covers
#print axioms gm2_covers
#print axioms rf_lens_covers
#print axioms rf_delta_constants
#print axioms rf_cap_countermodel_excess
#print axioms rf24_constraint_values
#print axioms rf24_lens_covers
#print axioms rf24_B_above_endpoint
#print axioms rf24_uniform_endpoint
#print axioms rf24_cap_exponents
#print axioms packet_relaxation_dominance
#print axioms packet_relaxation_margin
#print axioms packet_relaxation_scale
#print axioms packet_relaxation_replication
#print axioms primitive_twist_bound
#print axioms spike_band_total_margin

end Agent6BypassAudit
