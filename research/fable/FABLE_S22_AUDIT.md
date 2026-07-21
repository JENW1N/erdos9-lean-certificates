# FABLE_S22_AUDIT — the S2-2 separate full audit, ON THE FULL TOWER (REFOLD GATE 1)

(2026-07-21, session b3ba2db7. Executes the S2-2 audit demanded by FABLE_S21_VERDICT
§7(iii) / §6.4, CENSUS_VERDICT §5.5, MATH_NOTES §110's gate (1) — the gate that blocks
the RED-ε refold per FABLE_REFOLD_VERDICT §5 (item 5) / §7(iii). Independent audit "on
the full tower" (the qualifier the fold requires, §7.4). Inputs read IN FULL this
session: FABLE_REENG_S2_ROUTES §2 (S2-2 statement + proof) + §§3–6, FABLE_S21_A2 §2
(prior scoping-only check), FABLE_S21_VERDICT §§2–7, FABLE_REFOLD_C4 (W-GEN-STRAT, full),
FABLE_CENSUS_VERDICT (full), FABLE_REFOLD_VERDICT (full), LEMMA_W13_PROOF §§1–2/6/refs,
SQUAD_B3_DIGITAL_CLOSURE §2, MATH_NOTES §§74/77/94/95/108–110. Independent exact
re-check: scratchpad arithmetic (log §6). Posture FAIL-CLOSED; the expected answer is
never an input. Grades PROVED / PROVED-numerics / CONDITIONAL / GAP / REFUTED. Workspace
READ-ONLY except this file. Dial does not move. NO PUBLISHING — vault only.)

## §0. VERDICT UP FRONT

**S2-2-CLEAN. Gate 1 clears.** S2-2's proof is independently re-verified on the full
object; it is **CENSUS-NEUTRAL** (consumes neither the refuted product resummation nor
its 65535/524288 repair — the 315/64 defect does not appear anywhere in its display);
and it **COMPOSES with C4's W-GEN-STRAT under the mandatory ρ₀-split partition** with a
strictly positive margin, once the "on the full tower" qualifier (§7.4) is applied —
which this audit finds is **load-bearing for the composition**, not cosmetic. No
UNFAVORABLE constant surfaces: S2-2's main-term constant is exactly ξ (the hypothesis's
own constant), lossless. Two distinct "2/15" objects and two distinct "c" symbols are
separated below; conflating either is the only live hazard, and both are dispositioned.

Fail-closed residue carried, NOT blocking: S2-2 inherits the same CITED-W edge/Gibbs
constants (§4.2 even-class crude bound; §4.3 χ₀-arithmetic) as W13 — banked, unchanged,
not re-opened here. These are absorbed as o(xy*²) and cannot carry the defect.

---

## §1. S2-2's exact claim (statement of record, ON THE FULL TOWER)

**Object.** Full tower cell (j,s), j ≥ 2, s ≥ 3; y* := 2^{j+s}, y′ := 2^j(2^s−1); the
completed cell aggregate Φ_{j,s}(x) = Σ_{0<|t|≤2^s}(1−|t|2^{−s})Ĉ*(2^j t), Ĉ*(k) =
∫₀¹|S̃(α)|²e(−kα)dα (LEMMA_W13_PROOF §1; SQUAD_B3 §2).

**Theorem S2-2 (statement).** If Φ_{j,s}(x) ≤ ξ·2^s x with 2^s ≥ x^{ϑ_s} (ϑ_s > 0), then
the classical windowed prime variance at that cell's window satisfies

    ∫_I (ψ(u+y′) − ψ(u) − y′)² du  ≪  ξ·x y*²  +  x y*²·𝓛²·(𝓛/2^s + 2^{−2s}𝓛²)
                                   =  (ξ + o(1))·x y*².

**Consequences (PROVED given S2-2).** (1) The demanded family {(W_c): c → 0} — the
hypothesis P2-1 consumes — implies the Selberg-integral bound o(xy²) at EVERY window
y = x^{c′}, c′ > 0, via j = 2 cells; the classical world record for that statement is
y ≥ x^{2/15+ε} (Guth–Maynard b₀ = 30/13, exactly this mechanism; 2/15 = 1 − 2/b₀,
verified §6). So any proof of (W_c) with WINDOW below x^{2/15}, by any method, improves
the classical almost-all-short-interval record; below the record no route but
ζ-zero-density with b → 2 exists. (2) Hence the §70 corner is a property of the DEMAND
{W_c} on the full tower, not of the W13 proof; the ONLY degree of freedom is to stop
demanding short-window cells — the S2-1 exponent-floor restriction (§1).

**Qualifier (mandatory, §7.4): "on the full tower."** Both the statement's force
(Consequence 1 needs j = 2, absent on the restricted tower) and its composition with C4
(§4) depend on this scoping. This audit UPGRADES the qualifier from A2 FLAG-2's
"cosmetic / non-load-bearing" to **load-bearing at the fold** (§4.3).

## §2. Independent re-verification of the proof (on the full object) — PROVED

The proof uses only banked pieces (§3.1 identity, Cauchy–Schwarz, B1 §4 ceiling, model
full-window mass). Re-derived from scratch this session, exact:

1. **Anchored-window identity.** Σ_{a=0}^{2^j−1} G(a+2^j k) = Σ_{m=2^j k}^{2^j k+y*−1}
   Λ̃(m), each m counted once (unique (a,t), m = a + 2^j(k+t), a<2^j, t<2^s). ✓
2. **Cauchy–Schwarz over the 2^j classes** then sum over k:
   Σ_k(anchored Λ̃-window)² ≤ 2^j Σ_n G(n)² = 2^{j+s} B_{j,s} = y*·B_{j,s}
   (since B_{j,s} = 2^{−s}Σ_n G(n)², so Σ_n G(n)² = 2^s B_{j,s}, and 2^j·2^s = y*). ✓
3. **B_{j,s} = Ĉ*(0) + Φ_{j,s}** (Parseval, LEMMA_W13_PROOF §6.1) ≤ 1.51x𝓛 + ξ2^s x,
   using Ĉ*(0) ≤ 1.51x𝓛 (B1 §4 Term 1) and the hypothesis Φ ≤ ξ2^s x. ✓
4. **Anchored → sliding u** costs the factor 2^j (2^j translates of the anchored comb):
   - MAIN: 2^j · y* · (ξ 2^s x) = ξ·x·y*²  **exactly** (I verified 2^j·2^{j+s}·2^s = 2^{2(j+s)} = y*²). No constant loss; the leading constant is exactly ξ.
   - DIAGONAL: 2^j · y* · (1.51 x𝓛) = 1.51·x y*²·𝓛/2^s (since 2^j = y*/2^s) = o(xy*²).
   - EDGE (crude ψ-mass ≤ 2^j𝓛 on intervals of length ≤ 2^j): x·2^{2j}𝓛² =
     x y*²·𝓛²·2^{−2s} = o(xy*²).
5. **Λ̃-window → ψ-window − y′** via the model full-window mass y*(1+O(𝓛^{−7}))
   (§4.2 even-pairing + §4.3 χ₀-arithmetic, banked) and Gibbs tails: additive
   o(xy*²). Collect ⟹ (ξ + o(1))xy*². ∎

**Grade: PROVED** (mechanism), inputs CITED-W as in W13. The secondary constants
(1.51; the χ₀/Gibbs treatment) enter only inside o(xy*²) and are inert to their exact
value: any O(x𝓛) ceiling for Ĉ*(0) closes the display. This robustness is the pivot
of §3.

## §3. Census audit: S2-2 is CENSUS-NEUTRAL — the 315/64 defect and its 65535/524288 repair DO NOT ENTER

The census defect adjudicated in FABLE_S21_VERDICT §3 / repaired in FABLE_CENSUS_VERDICT
is the **product resummation** M(N) = Ā²·∏_p λ_p(N) of B1 §5.2 — a SECOND-MOMENT
kill-event count over the representation set N = 2^a + 2^b, false for non-coprime ⟨2⟩-
orders (Fermat rungs disjoint), overpriced by **315/64 = 4.921875** at the fingerprint
class, repaired to the joint census **min 𝒥 = 65535/524288 = 65535/2^19**. That object
lives in the **consumer mean-floor layer** (Cor C / density), NOT the variance chain.

**S2-2 does not touch it.** Traced to source this session, S2-2's proof consumes from B1
exactly three items (LEMMA_W13_PROOF ref-block line 610):
- **B1 §4** — Ĉ*(0) ≤ 1.51x𝓛 (the single second moment ∫|S̃|², "Term 1"). UNTOUCHED by
  the repair (the mean-floor defect is downstream of, and orthogonal to, the second
  moment; CENSUS_VERDICT §0(c): "Ω(Ā⁴x) centering untouched").
- **B1 §5.1** — the S* definition. Definitional; UNTOUCHED.
- **B1 §5.2–5.3** — the **C*(k) census at a FIXED integer shift k = 2^j t**. This is a
  twin-type autocorrelation at a fixed shift, evaluated by exact CRT
  (CENSUS_VERDICT §0(c): "the W13/P2-1 layer consumes fixed-integer twin series = exact
  CRT"). It is NOT the ∏_p λ_p resummation over the 2^a+2^b representation — the defect
  is invisible to every fixed-shift/single-prime marginal (VERDICT §3; the reason it
  survived all prior audits). UNTOUCHED.

Corroboration: CENSUS_VERDICT §0(c) states the variance chain's independence was
**VERIFIED, not assumed** — "B3 cites B1 §5.2 descriptively only" (SQUAD_B3 §2 uses Ĉ*
via B1 §4, not M(N)); blast radius confined to the mean-floor layer, NO ESCALATION.
Φ_{j,s} is the B3 §2/§4.3 completed cell aggregate — squarely inside that untouched
chain. C4 §5 records the same for W-GEN-STRAT ("consumes NO census input").

**Verification against the corrected constants (as tasked):** substituting the repaired
record (65535/524288; ratio 315/64; c_F = 0.64; δ_total ≤ 0.0273; ρ₀-split) into S2-2's
display changes **nothing** — none of these symbols appears in it. The display carries
only ξ, the constant 1.51 (absorbed), and log factors. **No UNFAVORABLE census constant
is introduced.** (Had S2-2 fed the mean-floor, the ×315/64 overprice would have surfaced
as a ≥4.9 blow-up; it does not, because S2-2 is a windowed-VARIANCE cliff, not a
mean-floor consumer.)

## §4. Composition with C4's W-GEN-STRAT under the mandatory ρ₀-split — CLEAN

**Claim to test:** does S2-2's intrinsic-ζ cliff obstruct C4's proof of (W_c) on the
restricted tower under the A1 §3.2 ρ₀-split? **No — they compose, with positive margin.**

### 4.1 The window floor lifts S2-2's cliff off the restricted tower
C4 proves (W_c) uniformly over 𝒯_ε(c) = {(j,s): ϑ_j ≥ ε, ϑ_s ≥ c, ϑ_j+ϑ_s ≤ θ},
ε = 2/15 + ρ₀ + δ. Every such cell has WINDOW

    y = x^{ϑ_j+ϑ_s},   ϑ_j + ϑ_s ≥ ε + c = 2/15 + ρ₀ + δ + c  >  2/15.

S2-2's cliff (Consequence 1) bites only for windows y < x^{2/15}. **C4 never demands
one** — its windows sit a fixed distance ρ₀+δ+c above the S2-2 floor. So S2-2 does not
gate any cell C4 handles. This is S2-2's own Consequence 2 ("stop demanding short-window
cells") made quantitative: S2-2 is the JUSTIFICATION of the restriction, and C4 delivers
the restricted family strictly above the floor S2-2 names.

### 4.2 The ζ slice of the ρ₀-split Range U does NOT re-import the cliff
The subtle composition risk: C4's Range U (ϑ_i < ρ₀) covers the ζ slice (i = 0)
UNCONDITIONALLY. Does the unconditional ζ leg cross into S2-2's corner (ζ at height
x^{13/15} against window x^{2/15})? **No.** For i = 0, α_0 = 1 − ϑ_j − ϑ_s ≤
13/15 − ρ₀ − δ − c, so the ζ zeros are inserted at height T₁ ≤ x^{13/15−ρ₀−δ−c} <
x^{13/15}, against a window ≥ x^{2/15+ρ₀+δ+c} — BOTH strictly inside the safe region. The
dominant-block margin against the canon envelope b₀ = 30/13 is

    δ_0(σ) ≥ 2 − b₀·α_0 ≥ 2 − (30/13)(13/15 − ρ₀ − δ − c) = **(30/13)(ρ₀ + δ + c) > 0**

(exact, §6 — strictly LARGER than C4's quoted general Range-U bound (30/13)(δ+c), the ζ
slice gaining the full ρ₀ because ϑ_i = 0). The corner S2-2 forbids is the boundary
δ = ρ₀ = c = 0 with the window AT x^{2/15}; the restriction fixes ρ₀,δ,c > 0 before
x → ∞ (C4 §1 quantifier order), keeping this margin bounded away from 0. Clean.

### 4.3 The "on the full tower" qualifier is the load-bearing composition hinge
Two (W_c)'s must not be conflated: S2-2 Consequence 1 is about **full-tower** (W_c)
(includes j = 2, sub-record windows), which is ζ-hard; C4 proves **restricted-tower**
(W_c) (j ≥ εA, above-record windows only), which is not. The restricted family does NOT
imply the sub-record Selberg bound (its j = 2 cells are absent), so C4's theorem is
genuinely weaker than the ζ-hard object — no contradiction. **Without the "on the full
tower" qualifier, S2-2's headline reads as obstructing the very (W_c) C4 proves — a
FALSE contradiction at the fold.** Hence §7.4's qualifier is mandatory and load-bearing
here (upgrade from A2 FLAG-2 "cosmetic"). Applied, the composition is CLEAN.

### 4.4 Two distinct "2/15"s — separated (loud)
- The **2/15-split** (a CONDUCTOR partition ϑ_i < ϑ_j+ϑ_s−2/15 "unconditional") is
  **REFUTED at its boundary** (margin ≍ b₀/A, savings Θ(1); C4 §4) and is NOT used.
- S2-2's **2/15 = 1 − 2/b₀** is the WINDOW-axis Guth–Maynard RECORD threshold, correctly
  used, unaffected by the census repair, dial UNMOVED. It is NOT the refuted split.
The coherence is exact and worth recording: the refuted 2/15-split fails precisely
BECAUSE it puts the conductor seam on the cell-dependent line 2/15 — the analytic shadow
of S2-2's cliff sitting at the classical threshold. The ρ₀-split partitions at the FIXED
conductor floor instead, keeping the worst slice a fixed distance from absorbability
(C4 §4). So the S2-2 finding and the ρ₀-split repair are two faces of the same fact.

### 4.5 Naming-collision hazard flagged
The "c" of S2-2 Consequence 1 (WINDOW exponent, y = x^{c′}) ≠ the "c" of C4 (SMOOTHING
depth, ϑ_s ≥ c). C4's windows are x^{ε+c} > x^{2/15} for ALL its c > 0. No mathematical
conflict; recorded so no downstream reader reads "C4 proves (W_c) for c < 2/15" — it
does not (its c is a shell depth, not a sub-record window).

## §5. UNFAVORABLE-constant scan (as tasked) — NONE

- Main term: constant is **exactly ξ**, the hypothesis's own — zero loss, zero blow-up.
- Diagonal 1.51x𝓛 → 1.51 x y*² 𝓛/2^s = o(xy*²); inert to its value.
- Composition margins: Range U (30/13)(δ+c) > 0; ζ slice (30/13)(ρ₀+δ+c) > 0; Range H
  (3c+c²)/2 > 0 (C4). All strictly positive, fixed.
- Census: 315/64 / 65535/524288 do **not enter** (§3). No ×4.9 overprice reaches S2-2.
No unfavorable constant found. (The only residue is the pre-existing CITED-W edge/Gibbs
grade shared with W13 — carried, not a census object.)

## §6. Verification log (this session; exact)

- 1 − 2/b₀ = 2/15 with b₀ = 30/13 ✓; (30/13)(13/15) = 2 ✓.
- Anchored→sliding MAIN: 2^j·2^{j+s}·2^s = 2^{2(j+s)} = y*² ⟹ 2^j·y*·(ξ2^s x) = ξ x y*²
  **exactly** ✓ (symbolic, ratio to ξxy*² = 1).
- DIAGONAL 2^j·y*·1.51x𝓛 = 1.51 x y*² 𝓛/2^s ✓; EDGE x·2^{2j}𝓛² = x y*² 𝓛² 2^{−2s} ✓.
- ζ-slice margin 2 − (30/13)(13/15 − ρ₀ − δ − c) = (30/13)(ρ₀+δ+c) > 0 ✓ (symbolic).
- Window floor ε + c = 2/15 + ρ₀ + δ + c > 2/15 ✓.
- Census record echoes: 315/64 = 4.921875; 65535/524288 = 0.1249981 = 65535/2^19 ✓
  (quoted, not re-derived — S2-2 does not consume them).

## §7. VERDICT AND FOLD NOTE

**VERDICT: S2-2-CLEAN.** REFOLD GATE 1 CLEARS.
1. S2-2's statement + proof re-verified independently on the full tower — PROVED
   (mechanism), CITED-W inputs unchanged (§2).
2. CENSUS-NEUTRAL: does not consume the refuted product census; the corrected
   65535/524288 / 315/64 record does not enter its display; no unfavorable constant
   (§3, §5).
3. Composes with C4's W-GEN-STRAT under the mandatory A1 §3.2 ρ₀-split with strictly
   positive margin; every window it interacts with is > x^{2/15}; the ζ slice is safe at
   margin (30/13)(ρ₀+δ+c) (§4).
4. The "on the full tower" qualifier (§7.4) is confirmed MANDATORY and is the composition
   hinge; the two 2/15's and two c's are separated (§4.3–4.5).

**On fold:** apply the §7.4 headline qualifier "on the full tower" to S2-2. No other
amendment is owed by S2-2 itself. This audit discharges FABLE_S21_VERDICT §7(iii);
the remaining refold gate is §7(iv) — the A1 high-confidence re-adjudication.

DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED. NO PUBLISHING — vault only.
This file is PENDING-AUDIT (canon discipline).
