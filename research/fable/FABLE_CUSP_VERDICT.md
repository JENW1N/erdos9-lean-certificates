# FABLE_CUSP_VERDICT — adjudication of the T1-twist cusp repair (§78 workflow, final)
(2026-07-18, session b3ba2db7. Adjudicated inputs, read in full: FABLE_CUSP_F1.md (route (a)
bookkeeping), FABLE_CUSP_F2.md (route (b) ℓ²-consumption), FABLE_CUSP_F3.md (decisive
numerics on the renormalized-block model), against FABLE_T1TWIST_VERDICT, FABLE_TIED_VERDICT,
FABLE_DETGRAM_ATTEMPT. Rule applied: FAIL-CLOSED — CLOSES only if (a) or (b) is PROVED, not
plausible, with F3 numerics concurring. Grades: PROVED / PROVED-numerics / CONDITIONAL / GAP
/ REFUTED.)

## VERDICT: PARTIAL. Winning route: MERGED (b)-frame + (a)-refined. Transfer GAPPED, NOT BLOCKED.

Neither route is PROVED, so under the fail-closed rule this workflow does NOT close the
tied→pipeline transfer. But the cusp obstruction has been transformed from a live refutation
threat into a finite, enumerated lemma list, every item of which is affirmatively supported
by exact numerics with an identified proof mechanism and no counter-evidence. No step on the
critical path is REFUTED. Dial: NO MOVE — b* = 30/13 at σ = 7/10, c* = 2/15 stand.

## 1. Reconciliation of the three reports (they are consistent)

- **F1 vs F3 on recentering twists — same fact, two charts.** F1 (GL1)–(GL2) proves
  recentering is an exact family self-map with ZERO twist *relative to the translated
  family* (retiring FABLE_TIED_TRANSFER §1's adversarial-recentering mechanism). F3
  computes the linear coefficient ξ_loc(x₀) *relative to the fixed model germ* — the chart
  in which the banked T-theorems (C = 8 excised bound, class map, Airy law) are stated.
  Both are exact; no contradiction.
- **Stratum concordance (strong cross-check).** F1 §1d's internal fingerprint puts the cusp
  class exactly on the even branch x ≡ 2 (mod 4) of the germ's own derivative range; F3 §2's
  exhaustive valuation law (4 germs × 2^20 centers, zero exceptions) finds cusp hits exactly
  on v₂(x₀) = 1. Identical stratum, derived independently.
- **F1 (a2)-refutation vs F3 (a2)-holds — different completions.** F1's single-full-weight-
  mode overshoot lives in the Dirichlet/window completion (Shape-2 of F2 §1.3), where the
  mode h = ξ* is present with O(1) weight. F3's defusing lives on the per-ball recentering
  completion (Shape-1), where the actual twists ξ_loc never reach ξ* (proximity capped at
  v₂(ξ_loc − ξ*) = 4) and every cusp hit lands on the proved-zero branch. Which completion
  DET-GRAM's h_ν actually are is unpinned (R4 below) — that single fact selects which report
  governs.

## 2. Route (a) — cusp avoidance + depth: NOT PROVED (refined form: PROVED-numerics)

- Literal (a1) is **REFUTED** (F1 §2, exact): sharp-cutoff completion support is exactly
  {0} ∪ {v₂(ξ) < N − v₂(ℓ)}; every window decomposition has a piece carrying the whole cusp
  class; on dominant bounded-ρ shells the cusp integers 2^{ρ+2}·odd ≤ Δ are genuine modes.
  Avoidance-as-stated is structurally impossible. (Partial bank: on deep shells
  ρ ≥ ε·log₂X + O(1), avoidance is **PROVED verbatim** and gate (ii) closes there with the
  banked excised C = 8 theorem alone.)
- The refined route — avoidance-by-branch-vanishing + alignment + absorbed edge
  multiplicity (F3 §5) — closes **numerically at model level**: cusp hits confined to
  v₂(x₀) = 1 centers; aligned balls (length ≥ 4) produce zero hits; adversarial windows put
  hits only on length-≤2 edge balls (multiplicity ≤ 2 vs threshold 35.9–143.7, ≥ 35× slack,
  so (a2) holds where it matters); and every hit is an exact zero of T (480/480) via the
  branch parity k₁ + τ_loc ≡ 2 (mod 4).
- **Why not PROVED:** (i) the branch-parity lemma is verified 4/4 germs symbolically-assisted
  and 480/480 dynamically but not proved in general (one-page 2-adic residue computation,
  P1 §0 machinery — the single remaining model-level lemma); (ii) everything lives on the
  closest-faithful model (per-ball recentering of Φ = A·H₂(x) − A′·H₂(x−v)) because the
  exact ι-quotient chart of the true renormalized block is unpinned — T1-ledger, unchanged.

## 3. Route (b) — ℓ²-averaged transfer: NOT PROVED (frame PROVED, closure CONDITIONAL)

- **Banked, PROVED (the real yield of F2):** the Gram/duality step permits ℓ²-normalized
  consumption over completion modes at fixed character pair; absolute values are taken once
  at pair level, no downstream step squares over ν or touches the character index, so the
  F2-fence (C6), the (26a) projection loss, and bent saturation do NOT fire. The ℓ²
  consumption frame is a legal move (DET-GRAM-C clause (c) legitimized). Also banked:
  Lemma F2.1 (cusp-class counting-measure ℓ² ≤ flat share × 2^{3/2}, pure Parseval).
- **Why it does not close alone:** Parseval bounds the class ℓ² in counting measure, but the
  consumption integrates against the Dirichlet/Mellin weight measure, and nothing banked
  prevents weight–mass alignment at the single Airy point ξ*. Fail-closed adversary retains
  excess Q^{1/6}·2^{−7ρ/6} (granting the numeric cusp ceiling; Q^{1/4}·2^{−5ρ/4} banked-only)
  — the ℓ² average buys exactly the class-density discount 2^{−ρ−3}, never a Q-power.
  Unconditional absorption needs q ≥ M^{12(1−σ)/5}; at the conductor floor q ≍ X^{2/15}
  this forces σ ≥ 8/9 > 25/32: **no part of the strip is covered at the floor.** The cusp
  must be LOCATED, not averaged.
- Conditional closure: under (W-flat) (fair class share + top-weight avoidance of the Airy
  sub-class), cusp contribution is SUB-target by 2^{−ρ−3/2}, κ_eff = O(ε) ≤ 1/15 with the
  whole budget untouched, and (CD4) survives verbatim. (W-flat) is a strictly weaker target
  than (a1) and is exactly what F3's numerics support (proximity cap + branch zeros) —
  but it is not proved, and it presupposes the missing DETGRAM §5 sub-lemma lands in
  Shape-2 (in Shape-1, ℓ² ≡ sup up to X^ε and route (b) is structurally empty).

## 4. The modified DET-GRAM statement (recorded for the next strike; NOT yet available)

Since (b) did not close, no P′_tw replacement is asserted. For the record, the statement the
merged route would install, once its conditions are proved, is:

  **(CD4-ℓ²):** in the Gram off-diagonal bound, replace the sup-normalized insertion
  |B_ij| ≤ (Σ_ν|ω_ν|)·sup_ν|C∘| by the hybrid
  |B_ij| ≤ Σ_{ν: h_ν∉𝒞}|ω_ν|·8·2^{(N+ρ)/2} + (Σ_{ν: h_ν∈𝒞}|ω_ν|)^{1/2}·(Σ_{ν∈𝒞}|ω_ν||C∘|²)^{1/2},
  with the second addend ≤ X^ε·2^{(N−ρ−3)/2} under (W-flat) — sub-target at every depth,
  leaving (CD4) E₄ ≪ polylog·(F⁶ + F⁸·2^{−L}) verbatim. Admissibility of this insertion is
  PROVED (F2 §1); its hypotheses are not.

## 5. Transfer status: GAPPED, NOT BLOCKED

Blocked would mean some required step is refuted or some route provably cannot supply the
need. Not the case: the only REFUTED item is literal (a1) on dominant shells, and the
workflow replaced it with a strictly weaker sufficient target ((W-flat), or model-level
branch-vanishing) that the exact numerics affirmatively satisfy with large slack. The
remaining gap is a finite lemma list, each with an identified mechanism:

- **R1 (model-level closer of route (a)):** prove k₁ + τ_loc ≡ 2 (mod 4) for every resonant
  germ (one-page 2-adic residue computation, P1 §0 genre). Closes refined (a) on the model.
- **R2 (near-mechanical):** write out F3 §2's term-domination valuation law as a lemma
  (min-valuation comparisons + one tie-parity check; graded PROVED once written).
- **R3 (the load-bearing gate, unchanged):** T1-ledger — pin the ι-quotient chart of the
  renormalized block against the model. NEW sharper target from F3 §4(4): ball-wise normal
  form a₀ + ξ_loc z + q_loc z² + (unit)z³ + (unit)z⁴ + 2^{≥4}-tail with v₂(q_loc) = ρ+1
  (NOT the bare a₂ = 0 germ); the q_loc shield independently restores the terminal lemma's
  K₃-rung parity on e ≥ 2 centers.
- **R4 (structural fork, cheap to settle):** pin which completion DET-GRAM's h_ν are.
  Per-ball recentering (Shape-1) ⟹ route (a) refined alone pays (CD4) once R1–R3 land, and
  (b) is unnecessary. Dirichlet full-window completion (Shape-2) ⟹ (b)'s frame must carry
  the cusp and R5 activates.
- **R5 (only if Shape-2):** (W-flat) for the actual weight measure — make F3's Airy-proximity
  cap v₂(ξ_loc − ξ*) ≤ 4 symbolic and germ-uniform; plus inherited debts D2 (symbolic cusp
  ceiling sup_𝒞|T| ≤ C·2^{(2N+ρ)/3}, currently numeric) and D3 (fallback + excised-class
  transfer to the operative phase — subsumed by R3).
- **R6 (inherited precondition, untouched):** the MISSING SUB-LEMMA of DETGRAM §5 itself.

Priority order: R4 (one reading pass, decides the wiring) → R1 + R2 (one page, closes the
model) → R3 (the genuine gate) → R5 as dictated by R4's outcome.

## 6. Banked by this workflow (permanent, cross-verified)

1. Deep-shell avoidance theorem (F1 §2b): gate (ii) closes verbatim on ρ ≥ ε·log₂X + O(1)
   with C = 8 and the banked excised theorem — PROVED.
2. Zero-twist recentering group law (GL1)–(GL2) + uniform derivative valuation ρ−4 +
   even-branch cusp fingerprint — PROVED; retires TIED_TRANSFER §1's recentering adversary.
3. Chart identity v₂(v_mod) = κ + v₂(v_phys) − 2, renorm-invariant; ρ = δ + κ − 4; ρ = r
   exactly conditional on T1-ledger — PROVED as chart identities.
4. Exact completion-support law {0} ∪ {v₂(ξ) < N − v₂(ℓ)} — PROVED.
5. Fence-exemption theorem for ℓ²-in-ν consumption + Lemma F2.1 + the exact residual
   Q^{1/6}·2^{−7ρ/6} / Q^{1/4}·2^{−5ρ/4} + absorption criterion V² ≥ 2X^ε M²Q^{−5/6} with
   the floor impossibility σ ≥ 8/9 — PROVED (bookkeeping/adversary constructions).
6. ξ_loc valuation law, cusp-hit stratum v₂(x₀) = 1, aligned-ball zero-hit, edge-ball
   absorption at ≥ 35× slack, branch zeros 480/480, proximity cap 4, q_loc shield
   v₂ = ρ+1 — PROVED-numerics (exact arithmetic, fresh evaluator, model-level).
7. Banked salvage of FABLE_T1TWIST_VERDICT independently re-verified (witness ladder to
   N = 24 at ratio 11.31; off-cusp sharp constant 4.0000 ≤ 8; Parseval flat 1.000000;
   support exactly 2^ρZ; ℓ²-mean exactly 2^{N+ρ}; fallback 5× slack; P2 certificate).
8. Flagged, ungraded: positive-count spectral-surgery majorant (ŵ ≡ 0 on v₂ = ρ+2 at cost
   O(2^{−ρ−2})) — usable only under a nonnegative count; check DET-GRAM §1 positivity first.

## 7. Fail-closed bottom line

CLOSES: no. REFUTED: no (nothing new is refuted; the T1-twist refutation stands as priced).
PARTIAL: yes — the transfer's gate (ii) is now closed on deep shells (proved), closed on the
model's dominant shells up to one one-page residue lemma (numerics 480/480), and reduced
elsewhere to the enumerated list R1–R6 with the ℓ² consumption frame proved admissible and
waiting. P1 §6.3 (T1-grade) is NO LONGER load-bearing on the primary path (R1's branch-
vanishing replaces the graded bound; the proximity cap removes the deep-proximity regime) —
it remains relevant only to the conditional window-regime salvage of F1 §3c. Dial: b* =
30/13, c* = 2/15, UNMOVED. NO PUBLISHING — vault only.
