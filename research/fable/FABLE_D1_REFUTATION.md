# FABLE_D1_REFUTATION — adversarial refutation pass on the assembled D1 discharge
(2026-07-21, session b3ba2db7, ADVERSARIAL REFUTER of the D1-discharge workflow. Targets read
in full: FABLE_D1_PART1.md, FABLE_D1_PART2.md, FABLE_D1_PART3.md, FABLE_D1_OPERATIONAL.md.
Sources read for citation-checking: MATH_NOTES §104, §87; FABLE_R3EPS_VERDICT.md;
FABLE_R3EPS_D2.md; FABLE_R3EPS_D3.md (+ audit); FABLE_R3_LEDGER.md; FABLE_NU_MULTIPLICITY.md;
CROSS_D_K4_FULL_BOX.md; AGENT2_CROSSD_POSTNIKOV.md. Own recomputation scripts (exact
arithmetic only, written from the deliverables' STATEMENTS, not their code):
`refut_symbolic.py`, `refut_rows.py`, `refut_opsum.py` in the session scratchpad
/private/tmp/claude-501/-Users-john-arc/b3ba2db7-c59e-4af1-861e-81f8e4888f7c/scratchpad/.
Default skeptical; grades fail-closed: PROVED / PROVED-numerics / CONDITIONAL / GAP / REFUTED.
Dial does not move on anything in this file. NO PUBLISHING — vault only.)

## 0. Mission and priority targets (from the commission)

(1) Part (iii)'s tower-level pin — genuine derivation from the pipeline's construction, or
fingerprint/flat-row leakage (the §94 failure mode)? Check every citation.
(2) Part (i)'s parity split — recompute two displays by hand.
(3) The operational route — tuned-class coverage; is the "two ways" computation genuinely
independent of the identification it is meant to discharge?
(4) Cross-consistency of the four deliverables.
At least three load-bearing displays recomputed with independent scripts.

Findings are numbered R-1, R-2, … with severity FATAL / SERIOUS / MINOR / CLEAN.

## 1. Citation audit (priority target 1: did fingerprint/flat-row data leak into Part (iii)?)

Every load-bearing citation in the four deliverables was checked against the source file,
line by line. Results:

**1.1 Part 3 §3 (Trace II, the decisive pin) — quotes VERIFIED VERBATIM.** All seven steps
(S1)–(S7) are literal quotations of FABLE_NU_MULTIPLICITY §2: "the two stationary points r±
of AF′(r)=A′F′(r−v)" (S1); "ι(a) = −sd−a fixes a(a+sd), hence m_s" (S2); "are ι-conjugate,
separated by √Δ_stat" (S3); "Δ_stat = d²λ²+4AA′v²; … the norm form (dλ)² + AA′(2v)²;
AA′ ≡ 1 (8) so −AA′ ≡ 7 (8) is a 2-adic NONSQUARE" (S4); "v₂(Δ) = 2+2v₂(v) below the cap"
(S5); "det B ~ √Δ·unit ⟹ v₂(det B) = 1+v₂(v) capped … G(v)=v (unit derivative), ν = 1"
(S6); "exactly LEMMA_62S Thm 6₂-S⁰/6₂-S, already PROVED" (S7). None of these displays
mentions the chart rows, (H)/(I)/(K), or the D2 sweep. **Premise-set check: CLEAN** — the
flat-row measurements, the Δ_stat family sweep, and the branch/m_s cross-lock appear
nowhere in §1–§3 of Part 3 as premises; where the (A1) algebra coincides with algebra D2
performed, the inference direction is genuinely reversed (from NU's own displayed proof
steps to the structure those steps require), which is textual well-formedness analysis, not
invariant-matching. The §94 failure mode (fingerprint-as-identification) is NOT present in
Trace II.

**1.2 Part 3 §2 (Trace I) — quotes verified; the dictionary step is the real weakness, and
Part 3's own flag understates one aspect.** The TIED_VERDICT display
Σ e_{2^N}(A·H(x) − A′·H(x−v)), the "incomplete-window boundary … per-ball completion
generates an additive-twist family" sentence, R3_LEDGER §0's "log ledger = Taylor
valuations of the dyadic Postnikov phase ℓ (character log)", AGENT2 (1.2)/(3.3)/(6.1)/
(6.2)/§8, CROSS_D (0.1)/(6.17): all verified verbatim. BUT: R3_LEDGER §5(1) — the spec
Trace I quotes for the model↔edge dictionary — does NOT itself display the log-level
kernel F or any phase at all: it specifies only the CHART (c = a+sd/2, y = c², m_s
fractional-linear in y) and says "write the level-1 completed pair kernel on it". The
choice of the log level within that chart was historically made by D2 §1 VIA THE Δ_stat
FINGERPRINT ("the corpus's own Δ_stat fingerprint decides between them" — D2's words). So
Trace I's edge-frame conclusion is dictionary-mediated in a stronger sense than Part 3's
weakest-step paragraph states: the dictionary source it cites never made the level choice
it is being cited for. Trace I therefore reduces, at the decisive step, to Trace II (NU
§2's own F′-notation + named m_s) plus frame-invariance of the level statement. Part 3
concedes the two-route independence within the file degrades if the dictionary is
rejected; this finding says the degradation is the DEFAULT reading, not the skeptical one.
Severity: MINOR-to-SERIOUS for Part 3's "two independent routes" phrasing; NOT fatal to
the pin itself, which stands on Trace II + R4's wiring.

**1.3 The R4/RSTRIKE wiring quotes (T1)** — "(CD4) is fed exclusively by the ν = 2
determinantal / K4 / J-iter chain"; committed completion = per-ball recentering, Shape-1,
with the three fences — consistent with FABLE_RSTRIKE_VERDICT §1 R4 and MATH_NOTES §87 as
read (R4 CLOSED as stage-split bookkeeping). The pin's attachment "NU §2's level-1 object
= the (CD4) chain's level-1 object" is carried by NU's own task line ("compute ν for OUR
completed pair kernel") + §87's text ("the level-1 √Δ_stat gain the ν = 1 criterion
already spends"). Committed, not smuggled.

**1.4 Two MINOR errata found in Part 3 (neither affects the pin):**
- (a) **Theorem A(A3) drops the squares of L.** L(x) = ½log(x²), so exponentiating
  A[L(r)−L(r+sd)] = A′[L(r−v)−L(r−v+sd)] on the domain where log inverts gives
  r^{2A}(r−v+sd)^{2A′} = (r+sd)^{2A}(r−v)^{2A′}, degree 2(A+A′), difference-polynomial
  degree 2(A+A′)−1 with next-coefficient gap 2sd·d — not A+A′−1 / sd·d as displayed. The
  conclusion (germ-DEPENDENT unbounded degree, no fixed quadratic, no germ-uniform √Δ) is
  unchanged; the displayed constants are off by the factor 2. Part 3's "secondary
  weakness" flag pointed at exactly this bookkeeping; the erratum confirms the flag.
- (b) **NU's λ-slot is interpreted, not quoted.** NU §2 displays Δ_stat = d²λ²+4AA′v²
  without defining λ in the displayed text (NU's header even uses a different involution
  ι(x) = −d−x than its own §2's −sd−a). The identification λ = sd is forced by (S2)'s
  named value map m_s = d/(a(a+sd)) (gap sd), and the structural steps (S3)/(S5)/(S6)
  that Theorem B actually consumes are λ-value-independent — but the verbatim-match claim
  for (S4) should carry this one-line caveat.

**1.5 Parts 1 and 2 citation check: CLEAN.** AGENT2 (1.1)–(1.13) quotes ((1.2) boxed
m_s = (u−v)/s; (1.8) q_s = −mp; (1.12) d = m/(UV)) verified; CROSS_D Thm 1/(6.17)
verified (Part 1 §1.3 correctly labels its use of (6.17) as a TRANSPORT of the argument
from 1+Kℤ to the full odd torsor, re-proved inline — accurate, not an over-citation).
Part 2's banked-consumables usage (D2 §1–§3 + A2-corrected (I) + B2 theorem) matches the
verdict's banked list exactly. Part 1 §2.5's twist-class boundary flag (CUSP_F1 §2 linear
phases only) is honest and correct.

## 2. Findings on the OPERATIONAL route (priority target 3)

**R-1 [SERIOUS — FATAL to the file's §8 headline]: the operational route's measurements
cannot carry the ε-bit even in principle, because the value of T_N is
PRESENTATION-INDEPENDENT while ε is a presentation bit; and the route's claim to need
"no tower-level identification anywhere" is substantively false — CHOOSING WHICH
KERNEL'S COMPLETED SUM TO MEASURE IS the identification.** In detail:
(a) ε distinguishes two READINGS of the same renormalized object (which normal form the
per-ball restriction is consumed in downstream); every partition of T_N into fibers or
balls re-sums to the same exact element of ℤ[ζ], so no λ-valuation of T_N at any twist
can separate the spend-2d from the spend-D₂ attribution, nor the flat-row from the
FULL-row reading — those differ in bookkeeping of the SAME number. The genuinely
different object in the ε = 1 danger scenario is the n = 2 kernel (B3), which is a
DIFFERENT FUNCTION with a different completed sum; the file never computes it. Measuring
Φ's sum and calling it "the pipeline's own displayed level-1 kernel" imports NU §2's
naming — i.e. exactly the premise of Part 3's Trace II. The operational route is
therefore NOT independent of the tower-level pin; it is downstream of it. Its §8 claim
that "two independent routes now land ε = 0: D2 … ; this file … (no tower-level
identification consumed)" does not stand: D2 + OPERATIONAL share the B4 premise, and
the pair (D2, OPERATIONAL) cannot satisfy the two-route rule unless Part 3's pin is
accepted — in which case Part 3, not this file, is doing the discharging.
(b) The pre-registered P-TWO (a stacked gain visible in m(N)) operationalizes a scenario
— an extra per-ball Gauss gain in Φ's OWN completed sum — that no corpus document
commits to as the meaning of ε = 1; its measured absence is a real consistency check of
the one-spend accounting (banked, valuable) but not a refutation of the committed ε = 1
scenario (R3_LEDGER §4's per-ball twist-tuned Gauss on the downstream block, which
lives in the per-ball twisted FAMILY — each ball at its own recentering twist,
TIED_VERDICT §2(1) — never computed here).
(c) The tuned-class handling is thereby nominal: the global tuned ξ = −Φ′(a₀) sits on
the measured plateau (my recomputation confirms it exactly), but the B3 regeneration is
a statement about the per-ball z̃-chart of the downstream object, and the file's L = 6
ball display has "phase below ball resolution" — coherence there is automatic and
carries no information about per-ball quadratic structure at the critical scale.
(d) Decision-rule item (iii) of the file's own §2 pre-registration ("stage-2 residual …
e-stratified per q_loc with the tuned twist class INCLUDED and still landing q_loc") is
never measured — it is discharged by citation to PROVED R3.2/R3.4 plus the §6
accounting inference the file itself names as its weakest step. By the file's own
fail-closed rule ("Ambiguous ⟹ GAP, no upgrade"), the §6/§7 grade "DERIVED
operationally" and the §8 two-route claim DO NOT STAND.
What survives (and is valuable, banked): the selection law A1, the budget family law §5,
plateau constancy incl. the tuned class, the fiber displays §4, the exact-zero
structure, F1's width discrimination — all PROVED-numerics (my independent
recomputation reproduces every value tested, §3 below) — as CORROBORATION of the ε = 0
arm on the pinned object, plus a genuine consistency lock (the budget contains the
√Δ_stat energy once). The route is a corroborating measurement conditional on the pin,
not an independent landing of the ε-bit.

**R-2 [SERIOUS]: F2's "spend = D₂ REFUTED" is a non sequitur as displayed.** The
D3-audit's S₂-law (v₂(S₂) = ρ + v₂(Σ) + 4) is a per-ball Taylor-residual statement. The
file infers its refutation from the Σ-INVARIANCE of the TOTAL λ-profile (G1 vs G1b
identical), but displays no derivation linking the per-ball residual law to any
Σ-dependence of the total budget — and both "spends" are accounting decompositions of
the SAME measured number T_N, which cannot discriminate bookkeeping conventions by its
value alone. (The D₂-spend reading was already REFUTED as a derivation by the D3 audit
on its own grounds, so nothing reopens; but F2's claimed evidential force is spurious
and should not be cited as a measured refutation.)

**R-3 [MINOR]: the "two ways" of §0 are one way regrouped.** Way 2 is an exact partition
of Way 1 (the file says so); the exit ramp's "computed two ways" plausibly intended
raw-vs-renormalized-route agreement as a computation of the CONSUMPTION, which is
delivered only as the §4 negative display (kill is quotient-level selection; fiber layer
innocent) — real content, but the w₂-leg consumption itself is nowhere a step of a
computation; it survives only as the §6 composition (measured budget + PROVED identities
+ accounting). Consistent with R-1.

## 3. Independent recomputation (own scripts, own formulas — five load-bearing displays)

All scripts written from the deliverables' theorem STATEMENTS, no code reuse from any
prior evaluator; exact arithmetic only.

**3.1 `refut_symbolic.py` (sympy, fully symbolic) — ALL PASS:**
- Part 1 §1.6 / Part 3 (A1): bracket clearing A(r−v)(r−v+sd) − A′r(r+sd) =
  −dr² − (sd²+2Av)r + Av(v−sd); Δ = s²d⁴ + 4AA′v²; Vieta c₊+c₋ = −2Av/d — all exact
  symbolic identities. CONFIRMED.
- Part 3 (A2): the cleared quintic has degree exactly 5 with leading coefficient −2d
  (symbolic). CONFIRMED.
- Part 3 (A3): the displayed difference polynomial has degree A+A′−1 with
  next-coefficient gap sd·d (4 germs); the L = ½log(x²)-corrected (squared) equation has
  degree 2(A+A′)−1, gap 2sd·d — erratum 1.4(a) confirmed, conclusion (germ-dependent
  degree, no fixed quadratic) robust under both forms. CONFIRMED with erratum.
- Part 1 Thm 2.4: even(Φ′) = R(c²) and odd(Φ′) = 2c·ψ_log′(c²) as exact rational-function
  identities (the parity split at derivative level). CONFIRMED.
- Part 2 §3 Step 1 + Step 2: all four pole-shift identities (within-pair −2Avs, −2A′vs;
  cross-pair v(v∓sd)(A+A′)/d) and the exact factorization N = A²Q_{A′} − A′²Q_A =
  (A+A′)·G with the displayed G; ψ̃′ = v[A²/Q_A − A′²/Q_{A′}]. CONFIRMED — the crux of
  corrected (I) is genuinely an exact identity, not a leading-order statement.

**3.2 `refut_rows.py` (exact Fractions, independent implementation of the three laws) —
0 FAILURES** on 13 germs (incl. w₂ = 5, 9, 10, 11, 12; ρ = 1..6; s ∈ {8, 16, 24, 40} with
two non-2-powers; fresh ρ = 5, 6 germs no prior script ran), 11 centers incl. a 23-bit
tail, j/k = 1..8:
- (H): v₂(slot_j ψ_log) = 2ρ+1 exactly, lead A′dv·unit; v₂(p±) = 2ρ+2, sep 2ρ+w+2.
- Corrected (I): sum rows flat 2ρ+1+w₂ with lead −(A+A′)dv·unit; pair sub-rows flat ρ+1
  with unit-normalized leads A²v, A′²v; residual after removing the Piece1 slot at depth
  ≥ 2ρ+3+w₂+v₂(j+1) at every tested point (the audit-flagged correction-stratum lower
  bound: PROBED, holds).
- w₂ ≥ 2 ⟺ ρ = 1: 12,000 (A, d) pairs, no exception (and the two-line proof is checked:
  v₂(2A+d) with d ≡ 0 mod 4 vs d ≡ 2 mod 4).
- (K): v₂(branch slot_κ) = 2ρ + s₂(κ) − 2κ with the constant, at 8 odd-square centers per
  germ, via an independent convolution route (partial-fraction r_m + Fraction binomial
  series; r_m flat at 2ρ with r₀/d² a unit — Step 1 confirmed for all m ≤ 8).
Part (i)'s two by-hand recomputations (commission item 2) are subsumed: §1.6 (quad, Δ,
Vieta, g₀) and §2.1–§2.3 (four-log split, orbit bookkeeping incl. the ½-halving, exact
slot factorization j·slot_j = (−1)^j A′vd·u₊u₋·Σ_j) were re-derived by hand before
scripting; both check.

**3.3 `refut_opsum.py` (exact ℤ[ζ_{2^N}] completed sums, independent implementation
incl. an independent λ-valuation algorithm) — EVERY tested operational measurement
REPRODUCES EXACTLY:**
- G1 (243,245,4)@8: ξ = 0 exact zero; selection coset ≡ 20 mod 2⁵ with off-coset
  perturbations 2^j (j ≤ 4) EXACT ZEROS; budget digits 97/16 (N = 9), 209/32 (N = 10),
  449/64 (N = 11) — slope 1/2 and the 2^{(2ρ+2)−(N−1)} sub-leading term confirmed;
  plateau constancy incl. tuned ξ = −Φ′(a₀), a₀ ∈ {1, 9}.
- G1b (239,241,4)@8 at N = 10: profile IDENTICAL to G1 (209/32, same coset, same
  plateau) — F2's raw Σ-invariance datum confirmed (the INFERENCE from it is R-2).
- G2 (241,245,8)@8: coset ≡ 80 mod 2⁷; digits 61/8 at N = 10.
- G3 (237,245,16)@8, ρ = 3, N = 12: selecting coset rep 320 mod 2⁹; digits 77/8;
  off-coset ξ+2^j EXACT ZERO for j = 6, 7, 8 (exactly where the pointwise-quadratic
  width-(2ρ+1) alternative demands survivors); in-coset ξ+2⁹ on the plateau 77/8 —
  F1's sharpest discriminator holds at ρ = 3.
The operational DATA is therefore fully solid; findings R-1/R-2/R-3 concern only the
inferential chain built on it.

## 4. Verdicts on the four deliverables

**FABLE_D1_PART1 (parity split): SURVIVES — no error found.** Every PROVED item
recomputed or hand-checked confirms; citations accurate; the fail-closed boundaries
(twist class in Thm 2.5; the §2.4(4) parity-flip scholium; no level claim) are exactly
right and prevent over-consumption. The one soft spot the file itself names (provenance
reading of AGENT2 (1.2) in §1.5) is correctly not load-bearing. Grade of the file's
grades: ACCURATE.

**FABLE_D1_PART2 ((H)/(I)/(K) symbolic): SURVIVES — no error found.** The three laws are
genuine one-page symbolic derivations from the constructed kernel; the crux
(A+A′)-factorization is an exact identity (recomputed symbolically and numerically); the
audit-flagged weakest step (Piece2 h-congruence lower bound) was probed numerically on
germs incl. ρ = 5, 6 and holds at every tested point. The upgrade PROVED-numerics →
PROVED as theorems ABOUT THE CONSTRUCTED TOWER is correct, with the file's own boundary
(item (iii) untouched) correctly stated. One nit: §3's Piece2/Piece3 congruence
bookkeeping is the only part graded on an argument my scripts corroborate but did not
fully re-derive symbolically (the h_k congruences); the flat laws themselves do not
depend on it, exactly as the file says. Grade of the file's grades: ACCURATE.

**FABLE_D1_PART3 (tower-level pin): SURVIVES AS A PIN, with the caveats of §1.2/§1.4
above.** Priority-target finding: NO fingerprint or flat-row leakage into the premise
set (checked citation by citation — §1.1). Trace II (Theorem B) is a genuine
well-formedness derivation on NU §2's own displayed proof steps, and my symbolic
recomputation confirms the trichotomy it applies (quadratic-with-norm-form-Δ at n = 1;
germ-uniform quintic at n = 0; germ-dependent degree at n = 2). Trace I is weaker than
its billing (§1.2): its dictionary source (R3_LEDGER §5(1)) never made the level choice,
so within-file two-route independence should be read as Trace II + corroborating
wiring narrative, not two derivations. The pin's real logical shape:
  [NU §2's displayed level-1 spend is the (CD4) chain's committed level-1 spend
   — R4/RSTRIKE + §87, PROVED-level wiring]
  + [NU §2's proof steps parse at exactly n = 1 — Theorem B, PROVED given the quotes,
     which I verified verbatim]
  ⟹ the operative level-1 kernel is the antiderivative presentation.
That is a derivation from the pipeline's own construction in the sense the sharpened
spec demanded ("the fingerprint dichotomy … turned from certification into derivation
from the pipeline's own construction (NU §2 ← R4 Shape-1 wiring)"). I could not break
it. Residual exposure, honestly stated: (i) it is textual-wiring-grade, not
chart-computation-grade — it inherits the corpus's committed-display discipline (if NU
§2's display were itself model-infidel, the pin names the wrong object; that is the
germ-content clause, which Part 3 correctly leaves GAP/transverse, and B3's
level-vs-content distinction genuinely makes it transverse to the ε-bit); (ii) errata
1.4(a)/(b), both MINOR, neither load-bearing.

**FABLE_D1_OPERATIONAL: HEADLINE REFUTED; measurements banked.** Per R-1/R-2/R-3: "ε = 0
landed by the OPERATIONAL route" and "the two-route rule … is met" do not stand; the
route is a corroborating consistency measurement CONDITIONAL on the same pin it claims
not to need. Its §7 "DERIVED operationally" grade should read: PROVED-numerics (all
listed measurements — independently reproduced here) + CONDITIONAL composition
(accounting over R4 Shape-1 + NU §2 + the tower-level pin). Its own §8 weakest-step
paragraph already concedes the substance; the grading ledger contradicts it.

## 5. Cross-consistency of the four deliverables (priority target 4)

- Conventions: Parts 1 and 2 (written independently — Part 1 did not exist at Part 2's
  write time) agree exactly on ψ_log, p±, the skeleton, slot formulas, validity ranges
  ((−1)^{j−1} vs (−1)^{j+1} is the same sign). No drift found.
- Part 1's depth floor 2.3(b) vs Part 2's exact (H): consistent (floor ≤ exact law;
  equality where claimed).
- Part 2's (K) branch content 2ρ vs OPERATIONAL §4's measured v₂(O) = 2ρ: consistent.
- OPERATIONAL §5's spec-chart per-ball rows v₂(a_j) = 2ρ flat: consistent with the
  d-term-lead computation (v₂(F^{[j]}) = ρ uniformly ⟹ d-term at 2ρ, A-divided-difference
  at ≥ 2ρ+1) — re-derived by hand; no collision with (H)'s 2ρ+1 (different chart: a-chart
  slots of Φ vs y-chart slots of ψ_log).
- Grades: no deliverable moves the ε grade or the dial; Parts 1–3 defer the discharge to
  the adjudicator. The ONE cross-file contradiction is OPERATIONAL §8's "two-route rule
  met" against Part 3 §5's correct deferral and against the VERDICT's rubric — resolved
  by R-1 (OPERATIONAL's claim withdrawn).
- Landing-row consistency with the original §5(1) chart spec: all four deliverables
  inherit D2's adjudicated reading (flat row = legs-consumed degeneration = ε = 0 arm;
  the literal middle-row fingerprint is created downstream by R4 Shape-1 + R3.1–R3.4).
  Part 2 §2's exception-freeness and the A1-audit's asymmetry argument make this reading
  forced at the level-1 chart; no new tension found.

## 6. Findings ledger and bottom line

- **R-1 [SERIOUS/FATAL-to-headline]** OPERATIONAL: presentation-independence of T_N +
  shared B4 premise ⟹ not an independent route; own decision-rule item (iii) unmeasured;
  headline and two-route claim DO NOT STAND. Measurements all confirmed and banked.
- **R-2 [SERIOUS]** OPERATIONAL F2: "spend = D₂ REFUTED" is a non sequitur as displayed
  (per-ball residual law vs total-budget Σ-invariance; no displayed link).
- **R-3 [MINOR]** OPERATIONAL: "two ways" is one way regrouped; consumption never appears
  as a computational step.
- **R-4 [MINOR-to-SERIOUS]** PART 3: Trace I's dictionary source (R3_LEDGER §5(1)) never
  made the level choice it is cited for; within-file independence overstated. Pin
  unaffected (rests on Trace II + R4 wiring).
- **R-5 [MINOR, erratum]** PART 3 (A3): L = ½log(x²) squares dropped; correct degrees
  2(A+A′)−1 and gap 2sd·d; conclusion unchanged.
- **R-6 [MINOR, caveat]** PART 3 (S4): NU's λ-slot identified with sd interpretively;
  the steps Theorem B consumes are λ-value-independent.
- **Parts 1 and 2: NO FINDINGS** — every recomputed display checks; grades accurate.
- **ε = 1 evidence encountered anywhere in this refutation pass: NONE** (obligatory loud
  check — all recomputed rows, budgets, selection widths land on the ε = 0-consistent
  values; the tied wall is untouched).

**BOTTOM LINE (fail-closed, refuter's grades):**
- Part (i): PROVED — survives adversarial recomputation intact.
- Part (ii): PROVED (theorems about the constructed tower) — survives intact; (H)/(I)/(K)
  independently reproduced from statements alone, 0 failures.
- Part (iii): the pin SURVIVES as PROVED-level wiring (Theorem B verified verbatim
  against NU §2; premise set clean of §94-style leakage; trichotomy recomputed
  symbolically); its grade should carry the R-4/R-5/R-6 caveats and the file's own
  germ-content GAP. UNDERDETERMINED is indeed no longer tenable ON THE WIRING EVIDENCE;
  whether wiring-grade derivation suffices to discharge B4 (and with D2 meet the
  two-route rule) is the adjudicator's call — this pass found no way to break it, which
  is the strongest statement a refuter can make.
- OPERATIONAL: headline REFUTED (R-1/R-2); does NOT supply the second route; its
  measurement layer is PROVED-numerics, fully reproduced, and worth banking (selection
  law, budget family law, width discriminators at ρ ∈ {1, 3}, tuned-class plateau,
  exact-zero structure).
- Net state of the ε-bit after this pass, as this refuter reads the rubric: ε = 0,
  with the B4 conditional now discharged-at-wiring-grade by Part 3 (pending
  adjudication), corroborated by D2 + Part 2 + OPERATIONAL's measurements; NOT
  contradicted anywhere; ε = 1 signature absent in every independent recomputation.
  The remaining open clauses are exactly those the deliverables themselves track:
  ν′ (underived everywhere), the germ-content/model-fidelity transport clause
  (transverse to the level bit), T1-depth, twisted-fold behavior, Stage β POL-FRAME.

**Dial: NO MOVE — b\* = 30/13 at σ = 7/10, c\* = 2/15 stand. NO PUBLISHING — vault
only.**

Scripts: `refut_symbolic.py` (all identities True), `refut_rows.py` (0 failures),
`refut_opsum.py` (+ inline G1-N11/G3-N12 run; every measurement MATCH), session
scratchpad /private/tmp/claude-501/-Users-john-arc/b3ba2db7-c59e-4af1-861e-81f8e4888f7c/scratchpad/.
