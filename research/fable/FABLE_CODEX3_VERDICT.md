# FABLE_CODEX3_VERDICT — Adjudication of codex batch 3 (+2 internal FABLE files)

Date: 2026-07-20 (session b3ba2db7). Grading baseline: banked state §72–§80.
Cross-referenced during consolidation against ledger §85–§87 (cusp-fork verdict,
TF-LS/POL-FRAME round, r-strike adjudication), which post-date the baseline the
graders were given. Convention: FAIL-CLOSED — a claim counts only as far as its
Lean companion compiles clean AND an independent recount/re-derivation agrees;
every sorryAx, vacuous theorem, or unverified citation is a debt, listed below.

## 0. Bottom line

Eight submissions graded: 1 PROVED, 6 PARTIAL, 1 CONVERGENT-CONFIRMATION.
All five named items (§72–§80 open list) were touched; NONE was closed.
No unconditional gate fell. DIAL UNCHANGED: b* = 30/13, c* = 2/15 stand
(§85/§86 wording remains operative). The batch's real value: (i) the census
defect 0.124998 / ratio 4.92 is now TRIPLY certified (banked B1 §5.2 +
independent recount + clean Lean native_decide); (ii) TK-COMP is reduced to a
single named corner; (iii) gate C4/CE4 is reduced to a single explicit fiber
bound; (iv) cusp avoidance leg (a) has a PROVED stratum map — largely an
independent convergent confirmation of the just-closed R1/R2 (§87), which
raises confidence without adding a second closure.

## 1. Per-file grades

| # | File(s) | Grade | Item |
|---|---------|-------|------|
| 1 | SOL2_JOINT_CENSUS_REPAIR_AUDIT.md | PARTIAL | (3) census repair |
| 2 | SOL2_EXPONENT_FLOOR_C2_AUDIT.md + SOL2_EXPONENT_FLOOR_PIPELINE_CONJUGACY.md | PARTIAL | (5) S2-1 C1–C5 |
| 3 | AGENT4_LEVEL3_CENTERING_INTERPOLATION.md + DEEP_LEVEL3_CENTERED_VARIANCE_BRIDGE.md | PARTIAL | (4) level-3 / C4 |
| 4 | SOL2_TWIST_STRATUM_MAP.md | PROVED | (1) cusp-fork leg (a) |
| 5 | TRIPLE_UNIT_ESCAPE_{17,28,31}_UNCONDITIONAL.md | PARTIAL | none (Erdős #10 covering side) |
| 6 | SOL2_C4_CONDUCTOR_STRATIFIED_AUDIT.md + CENTERED_HAMMING_TRANSLATED_CORRELATION_AUDIT.md + SIXTEEN_ENDPOINT_CONIC_DECOUPLING_AUDIT.md + SOL2_RECIPROCAL_CONIC_SOURCE_AUDIT.md | PARTIAL | (4) + (5) |
| 7 | FABLE_DETGRAM_ATTEMPT.md (internal W2) | CONVERGENT-CONFIRMATION | bears on (2) |
| 8 | FABLE_TKCOMP_ATTEMPT.md (internal) | PARTIAL | (2) TK-COMP |

## 2. Named-item consolidation (fail-closed)

### Item (1) cusp-fork — avoidance leg (a): PROVED stratum map, but read against §85–§87

SOL2_TWIST_STRATUM_MAP.md separates the three conflated twists exactly:
completion twist hits the cusp shell v2(xi)=rho+2 with FULL multiplicity
2^{N-rho-3} iff rho+2 < N-b (zero otherwise; sharp block-length avoidance
criterion); recentering multiplies by an odd unit square (can never create
the cusp); model Taylor coefficient has the exact 3-case table with rho+1
NEVER occurring and cusp exactly at the 2-mod-4 centers. All claims
independently verified (12000 random exact-rational instances, exhaustive
shell counts).

CONSOLIDATION NOTE: this is substantially CONVERGENT with the local r-strike
closures banked hours earlier (§87): "rho+1 never hit" = R2's valuation law;
"cusp exactly 2-mod-4 centers" = R2's cusp fibre {v2(x0)=1}; the odd-unit-
square recentering lemma = §85's (GL1)-(GL2) zero-twist group law. Independent
derivation by a disjoint route — confidence upgrade on R1/R2, not a second
closure. NET-NEW beyond §85–§87: the sharp block-length avoidance criterion
with full-shell multiplicity; the exact refutation (exponent gap
2N/3 - rho/2 - 3) of FABLE_T1TWIST_N1's route-(ii) counting threshold; the
refutation of FABLE_TIED_TRANSFER's "all 2-adic classes occur". The
T1-envelope transfer to the actual block remains NOT-IDENTIFIED (fork not
closed; consistent with §85's a1-DEAD / merge-route structure — this file is
an (a)-genre location lemma feeding the merge). Lean debt: theorem 1 of
lean/SOL2_TwistStratumMap.lean fails as shipped (field_simp misses hAcz); the
one-line rw repair was verified to compile against pinned Mathlib; theorems
2–5 clean. Until the repaired file is committed, the (2.2) certificate is
prose + verified-repair, not shipped-clean.

### Item (2) TK-COMP: kernel half CLOSED exactly; residue = (TK-short-corner)

FABLE_TKCOMP_ATTEMPT.md (internal, no Lean companion — per house convention
for FABLE_ files): Theorem F closes the trace-kernel side of TK-COMP as an
EXACT identity (K_A = kappa_A * psi_A Gauss identity; completed pair supported
on v2(w)=delta with |C| = Q/sqrt(c); diagonal pure spikes), re-verified this
run by a second fresh instrument at n=7,8 with one constant-factor erratum
found and FIXED (support c/2 not c; Parseval Q^2/2). Also: Lemma N
(negligibility), Lemma O (subset second moment), the unconditional TF-LS0
ceiling with the remaining gap quantified to EXACTLY R^{1/2}, a
Montgomery-hardness guard proving coefficient-free TF-LS is conjecture-hard,
refutation of the tasked q^2(1+|tau|)^2/M dual length (degree-one c(1+|tau|)/M
is honest), and the DET-AMP restructure with (TK-short-corner) named as the
irreducible residue. Conditional b=2 feed re-derived at sigma=7/10,
q >= X^{2/15}, zero slack at the corner.

CONSISTENCY WITH §86: the Montgomery-hardness of coefficient-free TF-LS
strengthens §86's refutations (geometry-only TF-LS false; V must enter through
the SELECTION) — the same wall found from the ceiling side, now with the
distance quantified (R^{1/2}). The DET-AMP restructure is compatible with the
POL-FRAME object; the restructure's residue (TK-short-corner) is the corner
POL-FRAME must survive.

FABLE_DETGRAM_ATTEMPT.md is upstream lineage only: its §5 missing-sub-lemma is
verbatim the banked §80(2) raw-Poisson-dead finding, independently re-reached,
and is fully subsumed by FABLE_TKCOMP_ATTEMPT and §§80–85. No advance;
convergence noted.

STATUS: TK-COMP OPEN, now a ONE-CORNER problem: (TK-short-corner) inside the
DET-AMP/POL-FRAME restructure. Kernel side is done and banked.

### Item (3) census repair (NC2sp div-1536): recount TRIPLY certified; repair sharpened, not done

SOL2_JOINT_CENSUS_REPAIR_AUDIT.md AGREES EXACTLY with our recount target:
true J = 65535/524288 = 0.1249981 vs product-proxy 20643525/33554432 =
0.6152250, ratio 315/64 = 4.921875; disjoint-rung structure confirmed
(128/64/32/16 kills, 16 diagonal survivors on the 256-cell mod-16 joint
orbit). Certification: banked B1 §5.2 + the grader's independent recount +
SOL2_JointOrbitFermatDefect.lean (native_decide, clean, no sorry). The defect
is now beyond dispute.

Net-new: (a) PROVED failure coordinate — the fixed div-1536 no-cover
certificate cannot close the consumer (out-prime variance bounded below,
eq 3.3–3.4); exact closing criterion isolated as (4.3): eta_n -> 0 and
V_n/c_n^2 -> 0 along growing pools; missing piece = quantitative
joint-survival theorem along unbounded joint periods. (b) Positive sub-lemma:
exact census factorization + explicit joint floor prod p/(p-1)·(1-1/d_p) > 0
for pairwise-coprime-order pools (5.2–5.5, hand-verified). (c) Shift-
covariance (1.1) + floor/label-preserving detector construction (§6).

DEBT: SOL2_JointCensusAlgebra.lean FAILS — 3 of 6 theorems
(sumProductFactorization, localJointFloor, fixedOmittedPrimePositive) on
sorryAx; the md OVERSTATES its Lean coverage (only localJointFloorPositive
and fermatRatio certify). Item 3 sharpened to criterion (4.3); repair OPEN.

### Item (4) level-3 iterate / consumer gate C4: reduced to ONE fiber bound; NOT closed

AGENT4_LEVEL3_CENTERING_INTERPOLATION + DEEP_LEVEL3_CENTERED_VARIANCE_BRIDGE
(consumer gate CE4 in these files = gate C4, MATH_NOTES §72 / SOL2 scalar-
sibling §8): (a) LCV ⟹ level-3 flat WJ4 with explicit constant 4 (naive flat
substitution honestly refuted by Lean counterexample 1920 vs 1936); (b)
{sup L^{68/41} (CITED, Milicevic p=2 fine print UNVERIFIED) + CE4} ⟹
beyond-sharp level-3 exponent 245/164 = 3/2 - 1/164; (c) NEW unconditional
gate structure reducing CE4 to the single estimate (5.13) #F_j << L^{1+eps}:
zero fiber exactly L^2, valuation pinning v2(J)-e = w+1, unique Hensel root
with odd unit derivative and UNIT Hessian determinant in the normalized chart
— stationary-phase-ready. BOTH Lean files compile clean (18+23 theorems,
standard axioms only, non-vacuous, statements match).

From batch #6: the shallow branch (F <= R <= F^2) of the (16,2) conic route
is PROVED with explicit constants; the deep range R > F^2 is certifiably
blocked at factor 16F^2/K^2; the N3 = N2^2/2^s census insertion at
TRACE_ENDPOINT (6.27) is REFUTED at exact-shell level (probe rerun 1920/944
vs 1936/968); next open sub-lemma identified as (9.5).

STATUS: gate C4/CE4 OPEN. Now pinched between two single statements:
fiber count (5.13) [level-3 side] and (9.5) [conic side]. Numerics on (5.13)
are NOT reassuring (max fiber/L grows 1.31 -> 5.74 to L=512, not conclusively
log-flat) — fail-closed, treat (5.13) as genuinely hard until proved.
LCV also unproved (census max 5.04 at F=128 only). Minor overstatement in the
first md ("physical conductor inequalities" (4.21) claimed Lean-certified,
actually prose-only — trivial, verified by hand).

### Item (5) S2-1 checkpoints C1–C5: restriction halves closed; consumer gate stands

SOL2_EXPONENT_FLOOR_C2_AUDIT + PIPELINE_CONJUGACY: C2 closed EXACTLY
(P_d(I_{E,T}) = P_d(I_{0,T}) for all odd d, no error term, uniform in moving
E(T), via 2^E an odd-modulus unit; V_out(E,T) = V_out(0,T) termwise,
inheriting the CITED-W 6.25e-4 tail — citation verified). C1/C3 restriction
halves effectively done (detector dilation gives all even moments; B3 cell
bijection multiplicity-preserving; B1 transfers hand-verified). C5 reduced to
an exact conditional implication given a joint-census floor (22)+(23) — which
does not exist yet (= item 3's open repair). From batch #6: checkpoint C4
closed CONDITIONAL on DH-pow + FB-2/G5 debts, with a verified
REFUTED-AS-STATED repair of the route quantifier (needs 0 < rho0 < 17/60, not
"any fixed rho0 > 0") and a mis-quote caught: the pipeline file cites the C4
audit's margin as 30/13(delta+c); the audit's actual bottom line is
15/13(delta+c).

STATUS: C1–C5 NOT closed. Structure now: {C1,C2,C3 restriction halves: done;
C4: conditional on DH-pow, quantifier corrected; C5: conditional on the item-3
floor}. Blocking set = {joint-census floor positivity + constants (item 3),
DH-pow}. Both files self-report CONSUMER NOT PROVED — honest.

DEBT: lean/SOL2_ExponentFloorC2.lean does NOT compile clean —
shiftedCollisionIff stated over CommMonoidWithZero (no HAdd), collapses to
sorry<->sorry, sorryAx in #print axioms; romanoffTailSplit vacuous
(hypothesis = conclusion). The failed theorem is mathematically trivial
(one-word typeclass fix) but the sorry-free convention is violated as
delivered. The one md-cited Lean theorem (sec 4 convolution collision bound)
DOES compile clean and matches (16)-(17); shiftedPairSum clean.

### Off-list: Erdős #10 triple-unit escape ladder

omega <= 17 and omega <= 28 VERIFIED TRUE (independent census + payload
regeneration by a different method + a repair lemma supplied by the grader;
actually omega <= 29 certifies), superseding banked V=11. The headline
omega <= 31 is UNSOUND: budget-independent reuse of the 28-row branch
constant A_357_11_13 = 0.99235 leaves 8 masks (all containing {3,5,7,11,13})
uncertified at budget 31 (worst 1.0198 > 1); slot-repair fails structurally
(min_v K < 1/83 for 10/18 slots of base 357). Honest certified endpoint: 29.
Thirty-one open, not disproven.

### Route obituary (permanent, Lean-certified)

CENTERED_HAMMING_TRANSLATED_CORRELATION_AUDIT: one-column Gallagher L2 +
finite-level AP data PROVABLY cannot yield the subgaussian moment (24) of
PRIME_BINARY_HAMMING_WALSH_AUDIT.md — 11/11 theorems clean, non-vacuous CRT
face; actual von Mangoldt columns saturate the aligned M^2r value at
arbitrarily large centers. That route is GAP, permanently.

## 3. Lean ledger for this batch (fail-closed debt list)

CLEAN (verified compiles, standard axioms, non-vacuous, statements match md):
- SOL2_JointOrbitFermatDefect.lean (native_decide census)
- AGENT4_Level3CenteringInterpolation.lean (18 thms)
- DeepLevel3CenteredVarianceBridge.lean (23 thms)
- C4 conductor-stratified audit cert
- Hamming barrier cert (11/11)
- SixteenEndpoint (post-repair), LatestMath
- SOL2_ExponentFloorC2.lean: sec-4 convolution collision bound +
  shiftedPairSum only
- SOL2_TwistStratumMap.lean theorems 2–5

DEFECTIVE (as shipped):
- SOL2_JointCensusAlgebra.lean: 3/6 theorems on sorryAx; md overstates.
- SOL2_ExponentFloorC2.lean: shiftedCollisionIff sorryAx (typeclass bug,
  trivial fix); romanoffTailSplit vacuous.
- SOL2_TwistStratumMap.lean: theorem 1 (the (2.2) certificate) fails;
  one-line rw repair VERIFIED to compile — commit the repair.
- SOL2_ReciprocalConicR16Audit.lean: 2/10 theorems on sorryAx
  (shallowAbsorption, levelThreeDiagonalNormalization) — UNFLAGGED by any
  audit; the three theorems actually cited from it are clean.
- AGENT4_WeightedCD8Consumer.lean: fails at lines 66/87 exactly as
  self-reported (honest).

## 4. Answers to the key questions

1. Which named items advanced WITH Lean backing? (3) — defect recount Lean-
   certified clean, floor sub-lemma prose-verified but its Lean file
   defective; (4) — the strongest Lean showing of the batch, both companions
   clean, C4 reduced to (5.13); (5) — conjugacy halves closed with one clean
   cited theorem but the companion file violates sorry-free; (1) — PROVED
   with a repairable one-theorem Lean defect, and largely convergent with
   locally-closed R1/R2. (2) advanced by internal FABLE work (no Lean by
   convention). No item closed.
2. Census-repair agreement? YES, EXACT: 0.1249981 vs 0.6152250, ratio 315/64
   = 4.921875, disjoint-rung structure confirmed. Triply certified.
3. Did level-3 close gate C4? NO. It FRAMED it maximally well: reduced to
   the single fiber bound (5.13) with a stationary-phase-ready unit-Hessian
   normal form; numerics not yet supportive. Gate stands.
4. TK-COMP after the internal attempt: kernel half closed exactly (Theorem F,
   twice-certified, erratum fixed); coefficient-free aggregate proved
   Montgomery-hard with the ceiling gap exactly R^{1/2}; consistent with
   §86 POL-FRAME; open residue = the single named (TK-short-corner).

## 5. Dial

b* = 30/13 and c* = 2/15 STAND. Nothing unconditional landed on the assembly
conditions {P'(cusp-repaired), TK-COMP} or on the zeta-corner grid. The open
surface SHRANK: TK-COMP -> (TK-short-corner); C4/CE4 -> (5.13) [+ (9.5)];
item 3 -> criterion (4.3); S2-1 -> {item-3 floor, DH-pow}. Fail-closed, the
dial does not move on surface-shrinkage alone.

## 6. Action items

- Commit the verified one-line rw repair of SOL2_TwistStratumMap.lean thm 1.
- Fix the one-word typeclass bug in shiftedCollisionIff; replace or delete
  vacuous romanoffTailSplit.
- Repair or quarantine SOL2_JointCensusAlgebra.lean (3 sorryAx) and
  SOL2_ReciprocalConicR16Audit.lean (2 unflagged sorryAx); correct the md
  overstatements in both consuming audits.
- Correct the 30/13 vs 15/13 margin mis-quote in
  SOL2_EXPONENT_FLOOR_PIPELINE_CONJUGACY.md.
- Bank omega <= 29 (not 31) as the Erdős #10 triple-unit-escape endpoint.
- Next-strike candidates, in order of leverage: (TK-short-corner);
  fiber bound (5.13); quantitative joint-survival theorem along unbounded
  joint periods (criterion (4.3)); Milicevic p=2 fine print verification.
