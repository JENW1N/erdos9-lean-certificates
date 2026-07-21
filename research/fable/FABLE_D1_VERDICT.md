# FABLE_D1_VERDICT — fail-closed adjudication of the D1-discharge workflow (R3ε, the B4 tower-level identification)
(2026-07-21, session b3ba2db7, adjudicator of the D1-discharge workflow — the strike whose
missing piece was adjudicated in MATH_NOTES §104. Inputs read in full: FABLE_D1_PART1.md,
FABLE_D1_PART2.md, FABLE_D1_PART3.md, FABLE_D1_OPERATIONAL.md, FABLE_D1_REFUTATION.md,
against MATH_NOTES §104 and §87, FABLE_R3EPS_VERDICT (the sharpened spec, §5),
FABLE_R3EPS_D2 (+ both audits; its parity split, flat law (H), corrected (I), (K) BANKED),
FABLE_R3_LEDGER (§0, §4–§6), FABLE_NU_MULTIPLICITY (§1–§5), FABLE_RSTRIKE_VERDICT (§1 R4),
FABLE_TIED_VERDICT, CROSS_D_K4_FULL_BOX (Thm 1, (0.1), (6.17)), AGENT2_CROSSD_POSTNIKOV
((1.1)–(1.13)), FABLE_R3EPS_D3 (+ audit, for the exit-ramp commission text). Adjudication
hygiene: the load-bearing verbatim quotes were re-checked by this adjudicator directly
against the sources (NU §2's (S1)–(S7); RSTRIKE "(CD4) is fed exclusively by the ν = 2
determinantal / K4 / J-iter chain" + "committed completion … SHAPE-1"; TIED_VERDICT's
displayed two-character sum |Σ e_{2^N}(A·H(x) − A′·H(x−v))| with H = H₂; AGENT2's boxed
(1.2) m_s = (u−v)/s; CROSS_D (0.1) m_s = d/(a(a+sd)) and (6.17) "two lifts separated by
Q/2"; the D3-audit's exit-ramp commission) — all verbatim. ALL evaluator scripts re-run
live this session (results in §1a below). One NEW adjudication computation closes the
refuter's self-declared weakest step (§1b). Rubric applied (FABLE_R3EPS_VERDICT §5 +
the commission): ε reaches PROVED only if the tower-level identification is DERIVED from
the pipeline's construction (Part (iii) clean under refutation) OR the operational route
computes the consumption directly with the twist included (clean under refutation) — and
no §94-style leak survives. Grades: PROVED / PROVED-numerics / CONDITIONAL / GAP / REFUTED.)

## VERDICT: R3ε CLOSED — ε = 0 IS PROVED (wiring-grade at exactly one link, the same genre as R4's accepted closure; chart-computation-grade everywhere else). The B4 tower-level identification is DISCHARGED: Part (iii) derives the pin from the pipeline's own construction, survives a full adversarial pass with no fatal finding, and carries no §94-style leak. The OPERATIONAL route's headline is REFUTED (it is not a second independent route) — the discharge rests on Parts (i)+(ii)+(iii); D2's twice-audited numerics, Part (ii)'s symbolic rows, the refuter's independent reimplementations, and OPERATIONAL's banked measurements are the corroboration stack. ε = 1 evidence: NONE anywhere (obligatory loud check, clean; the tied wall is untouched and confirmed, not contradicted). THE CONSEQUENCE CHAIN FIRES — §4. The dial itself does NOT move in this verdict.

Dial: NO MOVE — b\* = 30/13 at σ = 7/10, c\* = 2/15 stand. NO PUBLISHING — vault only.

## 0. Route census (adjudication-critical; contrast with §104's census)

The §104 failure mode (D1 absent — output-limit death, twice) is CURED by the per-part
split: all five commissioned deliverables exist, are complete, and were audited.

- **Part (i) (parity split, symbolic): DELIVERED — SURVIVES refutation with NO findings.**
- **Part (ii) ((H)/corrected (I)/(K), symbolic): DELIVERED — SURVIVES with NO findings.**
- **Part (iii) (tower-level pin): DELIVERED — SURVIVES as a pin (findings R-4/R-5/R-6,
  none fatal; refuter: "I could not break it").**
- **OPERATIONAL (exit-ramp alternative): DELIVERED — HEADLINE REFUTED (R-1/R-2/R-3);
  measurement layer PROVED-numerics, independently reproduced, BANKED.**
- **REFUTATION: DELIVERED — three independent scripts, five load-bearing displays
  recomputed from statements alone; priority checks executed as commissioned.**

The two commissioned discharge arms therefore land asymmetrically: the SYMBOLIC arm
(sharpened 3-part D1) is complete and clean; the OPERATIONAL arm fails as an independent
route exactly where the refuter says (choosing which kernel to sum IS the identification)
and is retained as corroboration. The rubric requires ONE clean arm. One is clean.

## 1a. Live re-runs (adjudication hygiene — every evaluator, this session)

- `d1_part1_sanity.py` (Part 1's hygiene checks, 6 germs incl. w₂ = 5 s = 24): **ALL
  GERMS PASS** — reproduced.
- `d1p2_check.py` (Part 2, 16 germ-runs ρ ≤ 5, w₂ ≤ 12, s ∈ {8,16,24,40}): **SUMMARY:
  ALL PASS (0 failures)** — reproduced; `d1p2_probe.py` deep-w₂ probe reproduced
  (sum rows flat at 2ρ+1+w₂, pair rows at 2).
- `refut_symbolic.py` (refuter, sympy): **T1–T5 all True** — reproduced, including the
  trichotomy: (A1) bracket = −dr² − (sd²+2Av)r + Av(v−sd), Δ = s²d⁴ + 4AA′v², Vieta
  c₊+c₋ = −2Av/d; (A2) quintic degree EXACTLY 5, leading coefficient −2d; (A3) BOTH
  forms — displayed (degree A+A′−1, gap sd·d) and L = ½log(x²)-corrected (degree
  2(A+A′)−1, gap 2sd·d) — germ-dependent degree under either form (R-5 verified: erratum
  real, conclusion robust).
- `refut_rows.py` (refuter, independent implementation from statements alone, 13 germs
  ρ ≤ 6, w₂ ≤ 12): **TOTAL FAILURES: 0** — reproduced ((H), corrected (I) incl. the
  correction-stratum bound, w₂-theorem on 12,000 pairs, (K) with constant).
- `refut_opsum.py` (refuter, independent ℤ[ζ] implementation incl. independent
  λ-valuation): **every value reproduced** — G1 N=9/10: 97/16, 209/32 with off-coset
  exact zeros j ≤ 4 and tuned-ξ plateau; G1b N=10 profile IDENTICAL to G1 (209/32);
  G2 N=10: 61/8.
- `d1_operational_check.py`, ALL sections re-run (A, B, C, D, D2, D3, E, F): exit 0,
  no failure lines. Section A: budget/selection tables reproduced (G1: 97/16, 209/32,
  449/64; G2: 61/8, 129/16; off-coset and ξ = 0 exact zeros). Section B: parity/fiber
  displays (E fiber-constant at full precision, v₂(2·O) = 2ρ+1 uniform, 0 annihilated
  pairs, quotient-level kill, exact reassembly). Section C: per-ball coherence + strict
  cross-ball excess. Section D prints its first-pass "corr = 2^{ρ+4−N}" fit with
  MISMATCH lines at G2/G3 — this is the file's own flagged-and-replaced overfit (the
  §5 family law replaces it; adjudicated: correctly recorded, not a live claim); D2/E:
  G1 N=12 = 961/128 (slope 1/2 over four levels), G3 N=12 = 77/8, N=13 = 161/16 — all
  EXACTLY on the §5 family law (main (N+ρ+2)/2, c_K ∈ {0, 1/2, 1}, sub-leading
  2^{(2ρ+2)−(N−1)}; G3's N ≤ 11 rows are the flagged resolution edge, excluded there).
  Section D3: spec-chart per-ball rows flat at 2ρ ([2,2,2,2,2] / [4,…] / [6,…]).
  Section F: G3 width discriminator at N=12 — off-coset 2^j dead for j = 5..8,
  survivor exactly at 2^9 on the 77/8 plateau (width 2ρ+3 = 9; width-(2ρ+1) EXCLUDED).

Every number quoted in the five deliverables that this adjudication tested reproduces
exactly. No evaluator discrepancy exists to adjudicate.

## 1b. NEW adjudication computation: the n = 2 kernel's own completed sum
(`adj_n2_kernel.py`, session scratchpad — written by this adjudicator; closes the
refuter's self-declared weakest step: "my R-1 rests on a presentation-independence
argument, not a computation of the n = 2 kernel's own sum.")

Construction: Φ₂(a) := A·F₂(a) − A′·F₂(a−v) with F₂′ = F (the B3 danger height, one
integration above the pinned kernel), using the closed form F₂(x) = −(x/s)·log(1+sd/x)
− d·L(x+sd). Validation of the implementation, threefold: (i) two independent
antiderivative constructions (closed form vs termwise-integrated series) differ by
EXACTLY ONE germ-uniform constant over 10 test points (a constant shifts Φ₂ by −d·const
= a global phase — harmless to zeros and λ-valuations, exactly the affine freedom Part 3
§4(c) tracks); (ii) F₂′ = F verified by symmetric finite difference mod 2^14 at 4
points; (iii) Φ₂ mod 2^N residue-invariance on 20 random lifts. Then the completed sum
T²_N(ξ) := Σ_{a odd} ζ^{Φ₂(a)+ξa} computed exactly in ℤ[ζ] on G1 = (243,245,4)@8,
N = 9, 10, against T_N (via the live-validated `refut_opsum` machinery):

- **T²_N ≠ T_N as elements of ℤ[ζ]** at the shared selecting class ξ = 20 (both N).
  The two kernels' completed sums are DIFFERENT NUMBERS.
- **Different budget:** T² digits = 11/2 (N = 9), 6 (N = 10) — main term (N+ρ+1)/2,
  HALF A DIGIT SHALLOWER than T's (N+ρ+2)/2 + c_K, and with NO sub-leading
  2^{(2ρ+2)−(N−1)} λ-factor (clean halves vs T's 97/16 = 6+1/16, 209/32 = 6.5+1/32).
- **Different selection width:** T²'s surviving classes are the image of −Φ (its own
  stationary rule — 64 classes at N = 9, spacing 8), i.e. width 2ρ+1 = 3, with exact
  zeros at ξ = base + 2^j, j ≤ 2 — EXACTLY the width-(2ρ+1) alternative that
  OPERATIONAL F1 measured T to exclude (T's width: 2ρ+3). The width discriminator is
  hereby demonstrated to separate ACTUAL kernel levels, not merely hypothetical laws.
- Shared feature, honestly recorded: T² also vanishes exactly at ξ = 0 (the antipodal
  pairing is level-robust; the untwisted completeness vanishing does not discriminate).

**Adjudicated consequence.** R-1 is CONFIRMED BY COMPUTATION, not just by the
presentation-independence argument: the completed-sum instrument is SENSITIVE to the
tower level (different element, different budget, different width), so "which kernel's
sum to measure" is a load-bearing choice with measurable consequences — and OPERATIONAL
measured only the n = 1 kernel's. Its measurements therefore characterize the pinned
object beautifully but cannot arbitrate the pin; the arbitration is Part (iii)'s wiring
derivation, exactly as the refuter ruled. (Obligatory ε = 1 check: computing T² is a
control-instrument test by this adjudicator; NO committed pipeline step forms the n = 2
kernel (Part 3 §4(b), ratified below), so nothing here is ε = 1 evidence — and T²'s
existence as a different number is precisely why the pin, not a measurement of T, must
carry the identification.)

## 2. Item-by-item adjudication of the five deliverables

**PART 1 (parity split, symbolic) — ACCEPTED, PROVED.** The refuter recomputed both
commissioned displays by hand plus scripts (findings: NONE); this adjudication re-ran
the hygiene script and re-verified the AGENT2 (1.2)/CROSS_D (0.1)/(6.17) citations
directly. The file's own fail-closed boundaries are exactly right and are RATIFIED as
binding: (a) Thm 2.5's twist-class boundary (ι-oddness proved for the CUSP_F1 §2 linear
class only — the only completion structure the cited construction exhibits); (b) the
§2.4(4) parity-flip scholium (the sectors invert one derivative down — the display that
makes the level identification the exact carrier of the ε-bit, and the reason Part 1
alone cannot close it); (c) §1.5's provenance reading of AGENT2 (1.2) motivates and
does not identify. Banked upgrades (PROVED-numerics → PROVED as displayed algebra):
stationary clearing + Δ_stat + Vieta defect; the four-log parity split with orbit
bookkeeping (the ½-halving forced, equal weights forced); slot factorization
j·slot_j = ±A′vd·u₊u₋·Σ_j (no bare d at any slot); the two-level cross-lock
even(Φ₀) = o′, odd(Φ₀) = 2c·ψ_log′; twist ι-oddness mod constants; L's parity
blindness forced for EVERY homomorphic normalization (§1.4(iv) — the split is
normalization-independent).

**PART 2 ((H)/corrected (I)/(K), symbolic) — ACCEPTED, PROVED as theorems about the
constructed tower.** Refuter: independent reimplementation from statements alone, 0
failures on 13 germs including w₂ up to 12, ρ up to 6, two non-2-power s — including
the audit-flagged Piece2 correction-stratum lower bound (probed, holds). This
adjudication re-ran `d1p2_check.py` (ALL PASS) and `refut_symbolic.py` T5 (the crux
(A+A′)-factorization N = A²Q_{A′} − A′²Q_A = (A+A′)·G is an EXACT identity — the
structural death of the refuted min-law's j-arm). Spec item (ii) of FABLE_R3EPS_VERDICT
§5 is DISCHARGED: (H) flat 2ρ+1 with lead ±A′dv·unit and structural
exception-freeness (v₂(p±) = 2ρ+2 pinned vs unit centers); corrected (I) flat 2ρ+1+w₂
by exact (A+A′)-factorization, pair sub-rows ρ+1 with leads A²v/A′²v, corrections at
≥ 2ρ+3+w₂+v₂(j+1); w₂ ≥ 2 ⟺ ρ = 1; (K) σ-row 2ρ+s₂(k)−2k with constant, from
branch-derivative unit-flatness at 2ρ + Kummer + strict decrease. The three laws are
now derived, not fingerprint-matched; the σ-exclusion on the descended side is
symbolic (second independent mechanism).

**PART 3 (the tower-level pin) — ACCEPTED AS THE DISCHARGE OF B4, at PROVED-level
wiring grade, with R-4/R-5/R-6 absorbed as filed caveats.** The adjudication of the
decisive question, in layers:

1. **§94-leak check (the commission's priority target): CLEAN, confirmed at two
   levels.** The refuter checked every citation line-by-line (no flat-row data, no
   Δ_stat-fingerprint inference, no branch/m_s cross-lock in the premise set of Part 3
   §1–§3); this adjudicator independently re-verified the seven (S1)–(S7) quotes
   against FABLE_NU_MULTIPLICITY §2 — all verbatim — and confirms the inference
   direction: Theorem B computes no invariant of the chart object and matches nothing;
   it asks at which tower height NU §2's OWN displayed proof steps parse. That is a
   derivation FROM the pipeline's construction (its committed level-1 stationary
   spend), not a certification of a coincidence. The §94 meta-lesson is satisfied, not
   evaded.
2. **The trichotomy instrument (Theorem A): PROVED, live-verified.** (A1) the n = 1
   stationary equation clears to the fixed quadratic with Δ = s²d⁴ + 4AA′v² (= NU's
   norm form at λ = sd), germ-uniform v₂(Δ) = 2ρ+4; (A2) n = 0 clears to a quintic
   (degree exactly 5, lead −2d — no two-point √Δ structure); (A3) n = 2 is
   transcendental with germ-DEPENDENT algebraic degree — verified symbolically in this
   session's re-run of `refut_symbolic.py`, in BOTH the displayed form and the
   R-5-corrected form (degree 2(A+A′)−1, gap 2sd·d, from L = ½log(x²)). R-5 is a real
   erratum whose conclusion is unchanged under correction; RECORDED as an erratum to
   Part 3, not a defect of the pin.
3. **Theorem B (the well-formedness pin): ACCEPTED.** NU §2's steps (S1)–(S6) parse at
   exactly n = 1: (S2) NAMES the value map m_s (the height-0 object), (S1) takes
   stationarity at the kernel's derivative, (S3)–(S6) require the two-point
   √Δ-separated Galois pair of a FIXED quadratic with a germ-uniform valuation law —
   which exists at n = 1 and provably not at n = 0 (quintic) or n = 2 (germ-dependent
   degree). R-6 (λ = sd interpretive, NU's header involution differs from its §2) is
   accepted as a caveat with the refuter's own resolution ratified: the steps Theorem B
   consumes are λ-value-independent, and (S2)'s named m_s carries the gap sd.
4. **The attachment (NU §2's level-1 spend = the (CD4) chain's level-1 spend):
   COMMITTED, not smuggled.** Re-verified directly: FABLE_RSTRIKE_VERDICT §1 R4
   ("(CD4) is fed exclusively by the ν = 2 determinantal / K4 / J-iter chain";
   committed completion = per-ball recentering, Shape-1, three PROVED fences) and §87's
   own text ("the shallow-quadratic Gauss gain IS the level-1 √Δ_stat gain the ν = 1
   criterion already spends"). NU §1's task line computes ν "for our completed pair
   kernel". The pin's real logical shape, as the refuter states it and this verdict
   adopts it: [NU §2's spend is the chain's committed level-1 spend — R4-grade wiring]
   + [NU §2 parses at exactly n = 1 — Theorem B] ⟹ the operative level-1 kernel is the
   antiderivative presentation. Trace I (terminal-lemma trace through the tied display
   + Postnikov conversion + the T5 level-preservation of both committed
   post-processing steps) is DEMOTED per R-4 from "second independent route" to
   corroborating wiring narrative: its dictionary source (R3_LEDGER §5(1)) specifies
   the chart but never made the level choice, so within-file two-route independence is
   overstated — the demotion is adopted VERBATIM as the default reading. The pin does
   not need Trace I.
5. **The B3 flip scenario is excluded operatively (§4(b)): RATIFIED.** The committed
   step enumeration (orthogonality/completion, jet bijection, alternant count,
   stationary spend, per-ball Taylor recentering, ι-quotient pushforward, scalar
   renormalizations) contains exactly ONE derivative-height-changing operation — the
   Postnikov character→log conversion, applied once per character, landing at n = 1.
   No committed step integrates a kernel; the n = 2 object is fed to nothing. §1b's
   computation now adds: had it been formed and summed, its completed sum is a
   DIFFERENT number with a DIFFERENT selection law — the corpus's accounting spends
   the budget T actually has, not T²'s.
6. **Germ-content transversality (the residue Part 3 leaves GAP): ACCEPTED as
   transverse, with the B3 warrant displayed.** The ε-bit is the LEVEL bit
   (flat-vs-FULL = at which derivative height the flat rows are read — B3, ratified by
   both D2 audits); germ-content variation within level 1 moves WHICH level-1 rows
   appear (the R3.1–R3.4 laws), not the height they are read at. The clause remains a
   tracked T1-transport item (§6 below), NOT a condition on ε.

**OPERATIONAL — headline refutation RATIFIED; measurement layer BANKED at
PROVED-numerics.** R-1 (adopted, and now computation-backed by §1b): T_N's value is
presentation-independent while ε is a presentation bit; choosing the kernel IS the
identification (NU §2's naming = Trace II's premise), so the route is downstream of
the pin, not independent of it; its own §2 decision-rule item (iii) (stage-2
e-stratified residual, tuned class included) was never measured — by the file's own
"Ambiguous ⟹ GAP" rule the §7 "DERIVED operationally" grade and the §8 "two-route rule
met" claim DO NOT STAND, and are hereby STRUCK. R-2 (adopted): F2's "spend = D₂
REFUTED" is a non sequitur as displayed (per-ball residual law vs total-budget
Σ-invariance, no displayed link; both spends are decompositions of the same number);
the D₂-spend reading stays refuted on the D3-audit's ORIGINAL grounds, and F2's raw
Σ-invariance datum (G1 vs G1b identical profiles — live-reproduced) is banked as a
consistency lock only. R-3 (adopted): the "two ways" are one way regrouped; the
consumption never appears as a computational step. What is BANKED (all
live-reproduced, twice independently implemented): the selection law A1 (selection =
stationary existence; width 2ρ+3 at ρ = 1 and 3 with exact off-coset zeros; ξ = 0
exact vanishing); the budget family law digits = (N+ρ+2)/2 + c_K + 2^{(2ρ+2)−(N−1)}
(4 germs, all three Δ_stat field types, slope 1/2 over four levels, c_K ∈ {0, ½, 1}
germ-class-coherent with D2's square-class census); plateau constancy INCLUDING the
tuned class; the §4 fiber displays (E fiber-constant at full precision, v₂(O) = 2ρ,
zero annihilated pairs, quotient-level kill, exact reassembly); flat spec-chart
per-ball rows v₂(a_j) = 2ρ; F1's width discriminator — now upgraded by §1b to a
demonstrated level-separator. These are the strongest operational corroboration of
the ε = 0 arm on the PINNED object that exists in the corpus.

**REFUTATION — ACCEPTED in full.** Commission executed (citation audit, two by-hand
recomputations, three independent scripts, five load-bearing displays, cross-
consistency); all four target verdicts adopted above; its self-declared weakest step
is closed by §1b; its cross-consistency §5 (no convention drift between Parts 1 and 2,
written independently; the one cross-file contradiction — OPERATIONAL §8 vs Part 3 §5's
deferral — resolved by striking OPERATIONAL's claim) is ratified after independent
spot-checks.

## 3. Rubric application — the adjudicator's call

**The discharge condition (FABLE_R3EPS_VERDICT §5, as sharpened, = the commission's
rubric):** ε reaches PROVED only if (arm 1) the tower-level identification is DERIVED
from the pipeline's construction, Part (iii) clean under refutation, OR (arm 2) the
operational route computes the consumption directly, twist included, clean under
refutation — and no §94-style leak survives.

- **Arm 2: FAILS.** OPERATIONAL's headline is refuted (R-1/R-2, ratified §2, §1b). It
  contributes corroboration only.
- **Arm 1: MET.** Part (iii) derives the pin from the pipeline's own construction
  (Theorem B on NU §2's displayed steps + the R4-grade attachment), survived a full
  adversarial pass whose only findings are an erratum (R-5), an interpretive caveat
  (R-6), and a self-description downgrade (R-4) — none touching the pin — and the
  refuter's exit statement is the strongest available from that seat: "I could not
  break it." The §94-leak check is CLEAN at two independent levels (refuter's
  line-by-line + this adjudicator's verbatim re-verification). The designated attack
  named by the sharpened spec ("the fingerprint dichotomy … turned from certification
  into derivation from the pipeline's own construction (NU §2 ← R4 Shape-1 wiring)")
  is exactly the attack Part 3 executed.

**The two-route question (reserved to this seat by both the refuter and OPERATIONAL's
§8).** Ruling: the original two-route rule ("two independent routes land the same ROW")
is MET for the row — D2's exact numerics (twice adversarially audited, live-reproduced)
and Part 2's symbolic derivations (independently reimplemented by the refuter from
statements alone) are different evidence types landing the identical (H)/(I)/(K) rows.
The BIT = row + level pin. For the pin the sharpened spec demanded ONE derivation from
the construction — delivered (Trace II + attachment), with the demoted Trace I, the
Δ_stat fingerprint (now correctly re-labeled corroboration, per §94), the branch/m_s
cross-lock, and OPERATIONAL's banked measurements as a four-deep corroboration stack.
The OPERATIONAL route is NOT counted as an independent route (R-1 ratified); nothing
in this discharge rests on it.

**Circularity: CLEAN (third independent check).** NU §3(c) is a premise nowhere in
Parts 1–3 (Part 3 excludes it explicitly and uses wall-consistency only as labeled
corroboration in §4(b); Parts 1–2 are standalone algebra; D2's audits A3/B5 already
cleared D2). The expected answer enters no computation; the discriminating structures
(trichotomy degrees, selection widths, budgets) were derived or measured raw.

**ε = 1 (obligatory loud check): NO EVIDENCE ANYWHERE** — none in the five
deliverables, none in the refuter's independent recomputations, none in this
adjudication's re-runs or §1b. The tied wall (NU §4, triple-confirmed) is untouched
and is CONFIRMED by this verdict: ε = 0 says the middle-row (tail-chart) presentation
is operative — the wall's own reading. contradictionFlag: EMPTY.

**The grade.** The layered grading of §104 collapses as follows: consumption mechanism
PROVED (Part 1; was already PROVED via D2 §2, now doubly displayed); landing rows
PROVED as theorems about the constructed tower (Part 2; D2 + refuter numerics
corroborate); tower-level identification DERIVED at PROVED-level wiring (Part 3);
landing reading forced (flat = legs-consumed = ε = 0 arm; the alternatives require
structure the object provably lacks — Part 2 §2 consequences + D2 A1/A5/B3,
unchanged). Composition: the three banked laws are theorems about the pipeline's
OPERATIVE level-1 object, whose descended phase is d-term-free with the ε = 1
signature structurally absent. **ε = 0: PROVED — with the honest annotation that
exactly one link (the pin) is wiring-grade: bookkeeping over quoted PROVED displays,
verbatim-verified.** Program precedent makes this grade consistent rather than
generous: R4 itself — a load-bearing input of this very chain — was CLOSED at
precisely that grade (§87: "bookkeeping over quoted PROVED reductions"), and refusing
the genre here would retroactively unwind R4 and every consumer of it. The residual
exposure of the genre is named, once, in §6 (committed-display fidelity = the
germ-content clause, transverse to the level bit by B3).

Fail-closed cross-examination of this call (the strongest objection, answered): one
may object that the pin rests on ONE wiring derivation, whereas §104 demanded
two-route agreement for the bit. Answer: §104's own verdict SUPERSEDED the generic
two-route demand by issuing the sharpened spec ("Re-run route D1 … must (i), (ii),
(iii) … Equivalent alternative … Until one of these lands, ε = 0 is not consumable")
— the program pre-committed, in writing, to exactly this discharge condition; the
commission's rubric restates it. Meeting a pre-committed, adversarially-audited
discharge condition is the opposite of moving the goalposts; declining to close now
would be. The pin is additionally not naked: it is corroborated by the (demoted but
real) fingerprint dichotomy, the cross-lock, Trace I's narrative, and §1b's
demonstration that the budget/width instrument separates the levels in the measured
direction.

## 4. Consequences — TRIGGERED (stated explicitly, per the commission)

With ε = 0 PROVED, the committed chain of §87 / FABLE_R3EPS_VERDICT §4 FIRES:

1. **T1-LEDGER: CLOSED.** Its gap had been narrowed to exactly (ε, R4) (R3_LEDGER
   headline); R4 closed in §87; ε closes today. The ball-wise normal form, the ledger
   identification (log ledger, quintic gap 4, middle row operative), and the
   presentation identification are all now theorems or wiring-closed. Two annotations
   ride along, blocking nothing (displayed in §6): the ν′ ≤ 3 convention
   reconciliation (the landing is PROVED tilt- and ν′-robust — D2 audit A1 — so no
   consumer of the closed ledger reads ν′) and the germ-content/model-fidelity
   transport clause (transverse to the level bit).
2. **TRANSPORT: R1 + R2 + R3.1–R3.4 transport VERBATIM** to the true renormalized
   block (every cusp an exact zero with k₁+τ_loc ≡ 2 mod 4; the full ξ_loc valuation
   law; the exact ball-wise rows and the a₂ = q_loc law by stratum, with the leg
   identity a₂^{full} = 2d + 16·q_loc and spend = 2d).
3. **GATE (ii): PAID, by refined route (a) alone** (P1 ladder + repaired terminal
   lemma + the R1/R2/R3 shields — the per-ball analysis built to survive the tied
   scale; this is consistent with, indeed vindicates, the wall: NU §4 proved the NAIVE
   quadratic-model route fails there).
4. **(CD4) LANDS:** E₄ ≪ polylog·(F⁶ + F⁸2^{−L}); J-iter is PAID.
5. **THE DIAL QUESTION REOPENS.** The dial itself does NOT move in this verdict —
   motion is the 6-gate's to adjudicate, never an ε-verdict's. The reopened dial
   question is the NEXT STRIKE: a full 6-gate pass on b\* = 30/13 at σ = 7/10,
   c\* = 2/15 with (CD4) newly in hand, budgeted against the FKM/twelfth-moment
   analysis that the wall diagnosis and the F-loss bookkeeping (NU §4) already
   frame. Nothing in today's file pre-judges its outcome.
6. Stage β is UNTOUCHED: POL-FRAME remains the other open transfer item (§87's
   two-item list is now ONE item + the reopened dial question). It is NOT on the
   (CD4) critical path.

## 5. Banked by this workflow (permanent additions)

1. Part 1 in full: the symbolic ι-orbit chart from the pipeline's own coordinates
   (ι = second-coordinate sign flip in both committed charts); the forced,
   normalization-independent parity split; the slot factorization (no bare d at any
   slot); the two-level cross-lock; twist ι-oddness mod constants; the parity-flip
   scholium (why the level carries the bit).
2. Part 2 in full: (H), corrected (I) (exact (A+A′)-factorization mechanism), (K)
   (branch unit-flatness at 2ρ + Catalan–Kummer), each PROVED about the constructed
   tower; the w₂ ≥ 2 ⟺ ρ = 1 parity theorem.
3. Part 3: the kernel-tower formalism; the stationary TRICHOTOMY (quadratic/quintic/
   germ-dependent-degree — with the R-5-corrected (A3) constants 2(A+A′)−1, 2sd·d);
   Theorem B (well-formedness pin) + the R4 attachment; the operative exclusion of
   the n = 2 object (no committed integrating step); the erratum-grade footnote on
   NU §2's "ι-conjugate" (Vieta defect −2Av/d).
4. OPERATIONAL's measurement layer (§2 list): selection = stationary existence with
   width 2ρ+3 and exact off-coset zeros; the budget family law with c_K ∈ {0, ½, 1}
   by Δ_stat field type; tuned-class plateau constancy; fiber innocence + quotient-
   level kill; flat spec-chart rows at 2ρ; G1b Σ-invariance (consistency lock only,
   per R-2).
5. The refutation pass itself: the R-1 presentation-independence lens (completed-sum
   values cannot carry presentation bits; choosing the summand IS the identification)
   — a reusable rubric guard alongside §94's; the verbatim (S1)–(S7) citation audit.
6. §1b (this file): the n = 2 kernel's completed sum computed for the first time —
   T² ≠ T in ℤ[ζ]; budget (N+ρ+1)/2 with no sub-leading λ-factor; selection width
   2ρ+1 on the image of −Φ; ξ = 0 vanishing level-robust. The budget/width instrument
   SEPARATES tower levels; F1's discriminator separates realized kernels, not just
   laws. (Also a fresh witness that the ε = 1-shaped alternative lives at a DIFFERENT
   number, reachable by no committed step.)

## 6. Still open (exact, with owners)

- **POL-FRAME (Stage β)** — the b = 2 strip assembly frame (§86/§87). Untouched today.
  The remaining transfer item.
- **The reopened dial question** — the next strike (6-gate pass with (CD4) in hand).
- **ν′ ≤ 3 convention reconciliation** — no derivation on file anywhere; proved
  non-ε-carrying (landing ν′-robust) and non-blocking; D3's ν′ = 4 content pin (on the
  avatar chart) is the only handle. Small, flagged, riding the closed ledger as an
  annotation.
- **Germ-content / model-fidelity transport clause** (TIED_TRANSFER (2)/(3) genre; Part
  3 §4(c)) — whether the true renormalized block's germ is exactly the model's, one
  level below the presentation question. Transverse to ε (B3); consumed displays are
  the committed ones. First place a future model-fidelity audit should look, and the
  single named exposure of the wiring-grade link.
- **T1-depth identification ρ = r + O(1)** and **twisted-fold behavior** — downstream
  bookkeeping items listed by Part 3 §5; neither was needed today.
- OPERATIONAL's own GAP list where still live: c_K law displayed not proved (one germ
  per field type); sharp-discriminator ρ-coverage = {1, 3} (ρ = 2 degenerate; a ρ = 5
  run needs N = 16); resolution-edge behavior uncharacterized.

## 7. Fail-closed bottom line

CLOSES R3ε: **YES.** ε = **0**, grade **PROVED** (wiring-grade at the single pin link,
chart-computation-grade elsewhere; the sharpened spec's arm 1 met in full; §94-clean
at two levels of checking; circularity-clean at three). REFUTED and struck:
OPERATIONAL's headline and its §7 "DERIVED operationally" / §8 "two-route rule met"
claims (measurements banked). ERRATA recorded: Part 3 (A3) constants (R-5); NU §2
λ-slot caveat (R-6); NU §2 "ι-conjugate" wording (Vieta defect). ε = 1: refuted as
measured, excluded by parity on the descended phase, excluded operatively at the
wiring level, and ABSENT from every independent recomputation — the tied wall stands
confirmed. T1-ledger: **CLOSED** (two riding annotations, §6). Transport: **FIRES.**
Gate (ii): **PAID.** (CD4): **LANDS; J-iter PAID.** Dial question: **REOPENED — and
the dial does NOT move in this verdict.** b\* = 30/13 at σ = 7/10, c\* = 2/15 stand
until the 6-gate rules otherwise. NO PUBLISHING — vault only.

Deliverables adjudicated: FABLE_D1_PART1.md, FABLE_D1_PART2.md, FABLE_D1_PART3.md,
FABLE_D1_OPERATIONAL.md, FABLE_D1_REFUTATION.md. Evaluators re-run live this session:
`d1_part1_sanity.py`, `d1p2_check.py`, `d1p2_probe.py`, `d1_operational_check.py`
(sections A/B/C/D/D2/D3/E/F), `refut_symbolic.py`, `refut_rows.py`, `refut_opsum.py` —
all outputs reproduced. New adjudication evaluator: `adj_n2_kernel.py` (session
scratchpad
/private/tmp/claude-501/-Users-john-arc/b3ba2db7-c59e-4af1-861e-81f8e4888f7c/scratchpad/).
