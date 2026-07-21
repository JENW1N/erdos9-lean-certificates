# FABLE_R3EPS_VERDICT — fail-closed adjudication of the R3ε strike (routes D1/D2/D3)
(2026-07-21, session b3ba2db7, adjudicator of the ε-workflow. Inputs read in full:
FABLE_R3EPS_D2.md (derivation + two appended adversarial audits), FABLE_R3EPS_D3.md
(derivation + appended adversarial audit), the two structured refuter verdicts, against
FABLE_R3_LEDGER (§0, §4–§6), FABLE_RSTRIKE_VERDICT (§1 R3, §3), FABLE_NU_MULTIPLICITY
(§2, §3(c), §4), FABLE_TIED_VERDICT, LEMMA_62S, CROSS_D_K4_FULL_BOX Thm 1/(6.17),
AGENT2_CROSSD_POSTNIKOV (1.1)–(1.13), FABLE_T1TWIST_P1 §0, FABLE_CUSP_F1 §1a.
Adjudication hygiene: ALL FIVE evaluators re-run live this session and reproduce their
claimed outputs verbatim — `r3eps_d2_check.py` (SUMMARY B–K all PASS),
`audit_r3eps_refuter.py` ((1)(3)(4) CONFIRMED; original (I)-law mismatches on exactly the
five w₂ ≥ 4 germs, corrected law on none), `refuter2_r3eps_indep.py` (T1–T8 ALL CONFIRMED,
incl. the 400-germ Δ_stat family sweep and the w₂ ≥ 2 ⟺ ρ = 1 theorem),
`r3eps_d3_check.py` (9,940 checks, 0 failures), `refuter_d3_audit.py` (6,800 identity
checks, 0 failures; [G1] divergence table reproduced: k = 2 slot differs at 100/100 e = 0,
36/40 e = 1, 24/60 e ≥ 2 = 160/200). Rule applied: FAIL-CLOSED — ε is DERIVED only if at
least two independent routes land the same row with no unrefuted fatal flaw and no
circular use of NU §3(c); numerics corroborate but never substitute; expectation is not
proof. Grades: PROVED / PROVED-numerics / CONDITIONAL / GAP / REFUTED.)

## VERDICT: R3ε NOT CLOSED. ε = 0 stands as the SOLE SURVIVING LANDING (route D2: flat legs-consumed row, PROVED consumption mechanism, PROVED-numerics rows) but the ε-BIT remains CONDITIONAL on the tower-level identification (D2 §5/B4) — whose designated discharger, route D1, NEVER DELIVERED (no file, no refuter verdict, no git trace). Route D3 is REFUTED as a derivation (its identity layer is banked). Two-route agreement is unattainable this workflow; T1-LEDGER STAYS OPEN; nothing is consumed into (CD4).

Dial: NO MOVE — b\* = 30/13 at σ = 7/10, c\* = 2/15 stand. NO PUBLISHING — vault only.

## 0. Route census (adjudication-critical)

Three routes were commissioned. The census at adjudication time:

- **D1 (direct symbolic chart): ABSENT.** No deliverable exists in the workspace under any
  name; no structured refuter verdict was returned for it; no git trace. Adjudicated
  MISSING — not failed, not refuted, simply never delivered. Fail-closed consequence: the
  two-route agreement the rubric requires for "ε DERIVED" cannot be met by this workflow,
  independent of everything below. This is the single largest fact of the adjudication.
- **D2 (exact numerics, spec-literal CROSS_D chart): DELIVERED, audited twice, SURVIVES.**
- **D3 (mechanism / no-double-spend, model-avatar chart): DELIVERED, audited, REFUTED as
  a derivation; identity layer survives and is banked.**

## 1. Item-by-item adjudication

**D2 — SURVIVES. Landing = the flat legs-consumed row (0,0,0,0,0), read as the ε = 0 arm;
the reading is CONDITIONAL on one identification.**

- What is PROVED (symbolic, audit-re-derived): the spec-literal construction (c = a + sd/2,
  y = c², m_s fractional-linear — CROSS_D Thm 1/(6.17) implemented exactly); the ι-parity
  split — the ENTIRE A-character is ι-odd and goes to the branch, so the descended phase
  ψ_log = −(A′/2s)[L(y−p₊) − L(y−p₋)] is an equal-weight single-character log pair with NO
  d-borne term at any slot (NU §3(c)'s "the ι-quotient consumes the quadratic leg" as
  displayed algebra); ι-oddness of all completion twists; the flat law v₂(slot_j) = 2ρ+1
  (one-line unique-leading-term proof); the Δ_stat certification (stationary equation
  clears to the exact quadratic with Δ = s²d⁴ + 4AA′v² = NU §2's norm form at λ = sd,
  v₂ = 2ρ+4 — now family-swept on 400 random germs).
- What is PROVED-numerics (two independent implementations, zero exceptions): the (H) flat
  row at every center/germ (ρ ≤ 7, j ≤ 8, 56 germ-runs incl. 40 random); the (K) branch
  σ-row 2ρ + s₂(k) − 2k WITH constant — the σ-dual is the BRANCH presentation, refuting
  σ-as-descended; the CORRECTED (I) law (flat 2ρ+1+w₂, w₂ = v₂(A+A′)) after the first-pass
  audit REFUTED the original min-law as stated (A2; mismatch on exactly the w₂ ≥ 4 germs,
  reproduced live); the structural theorem w₂ ≥ 2 ⟺ ρ = 1 closing the apparent coverage
  gap (B2).
- ε = 1 is REFUTED AS MEASURED: its unique signature (quadratic slot 3 shallow of the tied
  cubic) is absent at every center in both charts on every germ family run (w₂ ≤ 12,
  ρ ≤ 7, random germs), and the corrected (I) law makes the absence structural on the full
  family. The flat landing is tilt- and ν′-robust (no rescaling maps it onto any
  discriminator row; exhaustive g-scan + structural argument).
- Circularity re NU §3(c): CLEAN, checked twice (A3, B5) — §3(c) is nowhere a premise; the
  split is standalone algebra; rows are measured raw; the evaluator even prints the
  apparently-adverse Block-E hit, which argues against outcome-forcing.
- The Block-E `FULL(eps=1)@log,g=2` printout: adjudicated (A5, re-verified B3/T7) a
  PRESENTATION COINCIDENCE — generic antiderivative bookkeeping (any unit-flat derivative
  y-integrates to the w_j pattern) applied to an object outside the certified tower; no
  tower object carries the FULL row in its own phase presentation. NOT a landing; becomes
  live only under the very tower-level misidentification that is the open conditional.
- **The one conditional (B4, the weakest step of the whole strike):** that the log-level
  kernel Φ = A·F − A′·F(·−v), F = (1/s)[L − L(·+sd)], F′ = m_s, is the pipeline's operative
  level-1 completed pair kernel. Evidence: the Δ_stat fingerprint (the stationary equation
  is DERIVATIVE-level and clears to the exact NU §2 quadratic; an antiderivative-level
  kernel has a transcendental stationary equation with no quadratic clearing) + the exact
  branch/m_s tower cross-lock. Real, family-swept — but an identification, NOT a
  derivation. Per B3, a single tower-level misidentification flips the identical flat data
  to the FULL/ε = 1 reading: the conditionality carries the ε-bit itself. Both audits
  assign the discharge to route D1 — which is absent.

**D3 — REFUTED AS A DERIVATION (headline "ε = 0 DERIVED at chart level" DOES NOT STAND);
identity layer PROVED and banked.**

- The three verified breaks (all reproduced live this session): (B1) the spend is silently
  substituted — the mechanism spends D₂ = 16b₁ + 64C₀²b₂ but §5 subtracts 2d; these differ
  at exactly the discriminating depth (v₂(D₂ − 2d) = ρ+4 generic), and the mechanism's true
  residual obeys a center-free law v₂(S₂) = ρ + v₂(Σ) + 4, NOT the e-stratified q_loc law
  the middle row demands (k = 2 slot differs at 160/200 germ-center pairs, 100/100 at
  e = 0); the q_loc row is imported from R3.4 at precisely the step being derived — the
  expected ε = 0 entering as input (a circularity violation, part of the refutation).
  (B2) §4 and §5 contradict each other on the full object: the new closed forms
  D₃ − 256C₀b₂ = −64dC₀³/(3u³) [ρ+6] and D₄ − 256b₂ = 128dC₀²W²/u⁴ [3ρ+11] show the tied
  cubic/quartic unit rows ARE the z³/z⁴ fold shadows of the b₂ monomial §4 declares spent;
  spent ⟹ residual profile (ρ+6, 3ρ+11, ρ+8), quintic gap 2, matching NO discriminator
  row; kept ⟹ the curvature is unspent and no-double-spend evaporates. (B3) the fold
  argument is proved only on the untwisted ι-even slice: on the selection-tuned twist class
  ξ = −D₁ the z̃-chart quadratic returns to D₂ at ρ+1 exactly — the Theorem-M failure mode.
- Additionally: the §6 "exit ramps" are vacuous (stratum-forced closed forms — the 9,940
  checks verify true identities with ZERO discriminating power on the consumption claims),
  and §4's content identity is a stratum-guaranteed valuation coincidence with the odd
  cofactors unidentified — a consistency lock, exactly its pre-existing R3_LEDGER §4/§6
  status, enriched but not upgraded.
- What SURVIVES (audit-confirmed, banked): D3.1 polarization split (φ_d ι-even / φ_Σ ι-odd,
  Σ-parity law); D3.2 exact row laws v₂(D_k) = ρ+2(k−1)−v₂(k), v₂(S_k) = ρ+v₂(Σ)+2k with
  slack ≥ 3 (second, independent ball-wise σ-exclusion mechanism); D3.3 fold identities
  8C₀b₁ = D₁ (identity of rationals), 16b₁ at ρ+1, 64C₀²b₂ at ρ+2, D₂ = 16b₁ + 64C₀²b₂;
  plus the audit's closed forms above — the per-ball tied w₃ = w₄ structure IS the b₂
  fold-shadow system, a genuinely new structural fact.
- Post-refutation, D3's landing is UNDETERMINED; ε = 1 is NOT established by it either;
  the σ-dual stays depth-excluded ball-wise. Chart caveat recorded for the D1 re-run: D3
  quotients a model-AVATAR involution (C ↦ −C, identifying sd ↔ −4v), not the spec's
  CROSS_D ι(a) = −sd−a; D2's chart is the spec-literal one.

**Rubric application.**

- Two independent routes on the same row: NOT MET — one surviving route. ⟹ ε NOT DERIVED.
- "D2 alone = PROVED-numerics": OVERRIDDEN to CONDITIONAL, fail-closed, for a displayed
  reason — the accepted second-pass audit (B3/B4) proves the numerics pin the ROW while
  the BIT additionally rides the undischarged tower-level identification; grading the bit
  PROVED-numerics would misrepresent the residual as "symbolic write-up of verified
  numerics" when it is "identification of WHICH object the numerics measured." Layered
  grading: consumption mechanism PROVED (on the certified tower); landing row
  PROVED-numerics + one-line proof; ε-bit CONDITIONAL on B4. Net: **ε = 0, CONDITIONAL.**
- Disagreement between surviving routes: NONE (one survivor; D3's post-audit state is
  "undetermined, expected 0," consistent). No route landed ε = 1 or σ-dual.
  **contradictionFlag: EMPTY.** The tied wall (NU §4) is untouched and unthreatened.

## 2. Cross-consistency

- The two structured refuter verdicts match the audits appended to the deliverables
  item-for-item (checked line by line); the live re-runs match both.
- D2 and D3 surviving layers are mutually consistent (different charts, different
  involutions; D2's descended-phase d-freeness and D3's φ_d/φ_Σ attribution describe
  different pairings and do not collide; D3's y-profile carries no landing weight
  post-refutation).
- ν′: D2 legitimately sidesteps it (content normalization; landing proved tilt-robust), so
  T1-ledger's "ν′ ≤ 3" clause STILL has no derivation on file; D3's ν′ = 4 pin rides its
  refuted attachment. Convention reconciliation remains open (flagged, small).
- Status motion vs the prior ledgers: R3_LEDGER §6 graded ε = 0 CONDITIONAL
  (consistency-locked assertion). After this strike it is CONDITIONAL
  (mechanism-exhibited, family-swept, tower-conditional) — strictly enriched, not closed.
  FABLE_RSTRIKE_VERDICT §3's Stage-α item R3ε remains the sole (CD4) critical-path item.

## 3. Banked by this workflow (permanent additions)

1. The spec-literal ι-orbit quotient construction + PROVED parity split: A-character
   entirely ι-odd; descended phase ψ_log equal-weight single-character, d-term-free;
   completion twists ι-odd (D2 §1–§2, twice audited).
2. Flat law (H): v₂(ψ_log slot_j) = 2ρ+1, j ≤ 8, no exceptional centers (v₂(p±) = 2ρ+2).
3. Corrected (I) law: flat 2ρ+1+w₂ with pair sub-rows flat ρ+1 (leads A²v, A′²v); the
   original min-law REFUTED-as-stated; theorem w₂ ≥ 2 ⟺ ρ = 1.
4. (K): the σ-row 2ρ+s₂(k)−2k lives EXACTLY on the branch — σ-dual = branch presentation.
5. Δ_stat fingerprint certification upgraded to a 400-germ family theorem-by-sweep, with
   Vieta ι-defect c₊+c₋ = −2Av/d and the square-class census.
6. Tilt/frame robustness of the flat landing + the Block-E adjudication (antiderivative
   bookkeeping ≠ tower landing); tower-internal frame-freeness.
7. D3 identity layer: polarization split, exact D_k/S_k row laws (slack ≥ 3, second σ
   exclusion), fold identities (i)–(iii), and the audit closed forms exhibiting the tied
   cubic/quartic rows as b₂ fold shadows.
8. Audit hygiene: the vacuous-exit-ramp finding (stratum-forced identities carry zero
   discriminating power on consumption claims) — a reusable refuter lens; the e-strata
   invisibility asymmetry (absence of ε = 1 signature decisive at unit centers vs absence
   of tail strata expected).

## 4. What closure would mean — PENDING, explicitly NOT triggered today

If (and only if) ε = 0 reaches PROVED: T1-ledger CLOSES; R1 + R2 + R3.1–R3.4 transport
verbatim to the true renormalized block; refined route (a) alone pays gate (ii); (CD4) =
E₄ ≪ polylog(F⁶ + F⁸2^{−L}) lands and J-iter is paid; the DIAL QUESTION REOPENS — and even
then the dial does not move in that verdict but via the 6-gate. NONE of this fires now.

## 5. The remaining item, exactly

**R3ε ≡ the B4 tower-level identification.** Re-run route D1 with the sharpened spec: the
one-page L-3-genre symbolic derivation must (i) produce the §2 parity split, (ii) reproduce
(H)/(K) and the CORRECTED (I), and (iii) PIN THE TOWER LEVEL of the pipeline's operative
level-1 phase — the designated attack being the fingerprint dichotomy (derivative-level
stationary equation clears to the exact Δ_stat quadratic; antiderivative-level is
transcendental), now to be turned from certification into derivation from the pipeline's
own construction (NU §2 ← R4 Shape-1 wiring). Equivalent alternative (D3-audit's exit
ramp): an OPERATIONAL per-ball evaluation — an actual completed sum computed two ways,
twist included — in which the w₂-leg consumption is a computational step, deriving
spend = 2d with residual obeying the q_loc law. Until one of these lands, ε = 0 is not
consumable into (CD4). Stage β's POL-FRAME is untouched by this strike and remains the
other open transfer item.

## 6. Fail-closed bottom line

CLOSES R3ε: **NO** (one surviving route; the designated discharging route absent;
conditionality is not closure). REFUTED: D3-as-derivation (its identity layer banked);
the original (I) display (corrected); ε = 1 as measured on the constructed tower; σ-dual
as the descended presentation. SURVIVES: D2 + both its audits, in full, live-reproduced.
ABSENT: D1. ε: **0, CONDITIONAL** — the strongest state it has ever held (exhibited
consumption mechanism, family-swept numerics, no contradiction anywhere), and still not a
theorem. T1-ledger: **OPEN.** No transport, no gate (ii) payment, no (CD4), no dial-question
reopening on today's evidence.

**Dial: b\* = 30/13 at σ = 7/10, c\* = 2/15 — UNMOVED. NO PUBLISHING — vault only.**

Deliverables adjudicated: FABLE_R3EPS_D2.md, FABLE_R3EPS_D3.md (FABLE_R3EPS_D1.md:
nonexistent). Evaluators (session scratchpad
/private/tmp/claude-501/-Users-john-arc/b3ba2db7-c59e-4af1-861e-81f8e4888f7c/scratchpad/):
r3eps_d2_check.py, audit_r3eps_refuter.py, refuter2_r3eps_indep.py, r3eps_d3_check.py,
refuter_d3_audit.py — all re-run live this session, all outputs reproduced.
