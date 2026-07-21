# FABLE_B3_VERDICT — BATCH-3 ADJUDICATION: all three audits **ACCEPTED**; banks RATIFIED (carry refutation + ROUTE-I-ERR text; lift B3-L1..L4/B3-L-REC; strike B3-S1..S6); **the decisive item — the (m−2)-vs-(m−k−1) multiplicity reconciliation — INDEPENDENTLY RE-VERIFIED and CONFIRMED**, with one new precision pin **V-1 (collared field f = g·1_{K_m})** attached to the banked assembly; LIFT-HARD ⟹ Lemma R conditional assembly VALID; LIFT-HARD itself GAP; flag B3-S-F1 maintained; NOTHING CLOSES; dial UNMOVED

(2026-07-21, session b3ba2db7. Adjudicator: Fable 5, fail-closed, §94 discipline.
Read IN FULL: FABLE_BATCH3_TRIAGE.md (U1–U11), MATH_NOTES §117/§120/§121/§122,
FABLE_B3_CARRY_AUDIT.md, FABLE_B3_LIFT_AUDIT.md, FABLE_B3_STRIKE_SPEC.md,
FABLE_B2_D1_AUDIT.md (consumed by the reconciliation). Certificate of record:
`FABLE_B3_VERDICT_check.py` — **fresh code, zero reuse of the three audits'
scripts; 20/20 named checks PASS, exit 0** (V1–V20 below). Grades
PROVED/CITED/CONDITIONAL/GAP/REFUTED. Dial-free front. Vault only.)

---

## §0. VERDICT SUMMARY

| Audit | Verdict | Notes |
|---|---|---|
| FABLE_B3_CARRY_AUDIT (U1: refutation + contamination sweep) | **ACCEPT** | refutation independently re-attained (V3, V7, V8, V9); sweep spot-audited clean; ROUTE-I-ERR §5 text ratified for ledger adoption |
| FABLE_B3_LIFT_AUDIT (U2: lift + localization + reconciliation) | **ACCEPT — BANK RATIFIED** | identity re-verified by honest hash to 1.5e−16 (V5a, V6); B3-L-E1 parsing ratified; reconciliation CONFIRMED with pin V-1 (§2) |
| FABLE_B3_STRIKE_SPEC (U3 + LIFT-HARD spec) | **ACCEPT** | primorial/Euler arithmetic re-verified exact in ℚ (V10–V13); B3-S-F1 maintained; strike order endorsed |

**The conditional assembly LIFT-HARD + banked D₁ + diagonal ⟹ Lemma R is VALID**
(§2; the batch's decisive banking decision stands). LIFT-HARD: **GAP** — the
frontier, as triaged. Label-density of true D₂ bulk closed by batch 3: **0**.
DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — **UNMOVED**.

---

## §1. ADJUDICATOR'S INDEPENDENT CERTIFICATE (fresh code; 20/20 PASS)

| # | check | result |
|---|---|---|
| V1 | ternary height-2 inequality 2Σ_{a<k}3^a = 3^k−3 < 3^k EXACT (integers, k ≤ 60, both index bases) | PASS |
| V2 | ternary height-2 kernel trivial: full 5^6/5^7 enumerations, only c = 0 | PASS |
| V3 | binary height-2 kernel counts 98 (m=6), 576 (m=8) — audits' alias mechanism reproduced | PASS |
| V4 | base-minimality boundary: kernel-free iff b ≥ h+1 on the (h,b) grid | PASS |
| V5a | lift identity by honest joint-frequency hash (no c ≡ 0 assumption), m = 6, 8, random/const/delta fields — worst rel err 1.5e−16 | PASS |
| V5b | lift sector multiplicities by direct (A,B) enumeration: diag C(m,2), one-exchange **m−2**, two-exchange 1 | PASS |
| V6 | counting case exact in ℚ: 405/8 (m=6), 553/4 (m=8) | PASS |
| V7a | Hamming-8 census exact: 60 (m=9), 360 = 6·C(6,4)·2² (m=10); per-pair shift/layer/HD-8/mask-reversal asserts; label↔pair bijection | PASS |
| V7b | **the lift kills every H8 alias**: all 360 pairs at m=10 have ≥ 1 scalar (A,B)-solution but 0 joint (binary+ternary) solutions | PASS |
| V8 | Hamming-6 identity (all labels in [1,8]) + 1/4-cylinder exact (16 vs 64 at m=10) | PASS |
| V9 | witnesses 229469/166043 and 131/149 re-proved by my own trial division; expansions/shift/mask-violations exact; **the lift excludes the prime witness pair** (scalar solutions 1, joint 0 at m=16) | PASS |
| V10 | γ_W(q) = μ(q)/(2φ(q)): full DFT at W = 15, all 30 frequencies, worst err 2.1e−15 | PASS |
| V11 | Ramanujan assembly Σ_{q\|2W}μ²c_q(h)/φ(q)² = 2M_W(h) (even h) / 0 (odd h) EXACT in ℚ at W = 15, 105, 1155, 13 shifts | PASS |
| V12 | every squarefree q ≤ 30 divides 2W_30 | PASS |
| V13 | Euler factors: p\|h → p/(p−1); p∤h → p(p−2)/(p−1)²; p = 2 → 2/0 — exact fractions, p < 100 | PASS |
| V14 | φ-averaged Gelfond ∫Πcos²(π(3^jφ+t_j))dφ = 2^{−λ} on an EXACT trig grid (λ = 4, 6) + height-1 ternary dissociativity (3^12 enum) | PASS |
| V15 | 6^m wall: ∫∫\|P̃_1\|⁴ = 7776 = 6^5 vs 4^5; 2D Parseval = 2^m | PASS |
| V16 | census Gram re-derived by explicit E₂ᵀE₂ (m=6, k=2,3): diag C(m−k,2), one-exchange **m−k−1**, two-exchange 1, else 0 | PASS |
| V17 | A1 budget arithmetic exact (e^{−r/2}·e^{r/4} at λ = √(r/2m)) + 4-direction indicator majorant | PASS |
| V18 | F̃² = H̃₂+2G̃ (doubled phase 2·3^a) and \|G̃\| ≤ (\|F̃\|²+m)/2 | PASS |
| V19 | uniform-in-φ tail sanity meas ≤ 4e^{−r/4} (m=14, grid) | PASS |
| V20 | **the decisive item on the true prime field** — see §2 | PASS |

---

## §2. THE DECISIVE ITEM: MULTIPLICITY RECONCILIATION — **CONFIRMED** (maximum-skepticism review)

**The two weights are re-derived here independently and are BOTH correct for
their own kernels** (this adjudication, not trust):
- **m−k−1 (census side, V16):** explicit E₂ᵀE₂ Gram at m = 6 reproduces the full
  classification C(m−k,2) / m−k−1 / 1 / 0 — the masked raising kernel is
  layer-dependent because A is confined to the zero-set of x.
- **m−2 (lift side, V5b):** direct enumeration of ALL (A,B) 2-set pairs solving
  the JOINT binary+ternary equations for a fixed one-exchange pair gives exactly
  m−2 (the spectator index carries no mask); C(m,2) on the diagonal; 1 on
  two-exchange pairs. The honest-hash identity check (V5a/V6, no use of the
  kernel theorem) certifies there is NO fourth sector.

**Same pair families, different weights.** Both kernels induce the identical
masked one-exchange pairs (x, x−e_a+e_b) with x_a = 1, x_b = 0 (role-renaming
only) and the identical weight-1 masked two-exchange pairs — Lemma R's object is
hit exactly. The one-exchange weights differ: m−k−1 (varies with x through k)
vs m−2 (constant). The assembly LIFT-HARD ⟹ Lemma R needs the (m−2)-weighted
sector to be o(m⁴); Lemma R ⟺ (EX) needs the (m−k−1)-weighted D₁ closed. **Both
must be — and are — covered by the SAME banked machinery:**

**Why the coverage is legitimate (the point of maximum skepticism):** Theorem
D1-C's PROOF (FABLE_B2_D1_AUDIT §2–§4), not merely its statement, is consumed.
Lemma M bounds each ordered-shift correlation 2^{−m}Σ|g·g∘T| in ABSOLUTE VALUE
over the FULL cube (collar and mask dropped upward by positivity of the four
split terms) BEFORE any weight is applied; the Romanoff order sum gives
Σ_{(a,b)}(1+H/φ(H)) ≪ m²; any weight system that is O(m) — constant m−2,
layer-dependent m−k−1 pulled out at its max, or any mixture — then inherits
O_W(m³) = o(m⁴), surviving every c_ℓ^{−2} division (inner limsup 0). This is
exactly B3-L-REC as banked. **No term-by-term normalization match between the
two decompositions is needed, claimed, or possible — they are decompositions of
DIFFERENT quadratic forms that share their masked pair families.**

**V20 — numeric certification on the true prime field** (d = 16, fresh sieve,
fresh code; W = 3 and 15): census-weighted D₁ = 8.857 / 3.882 and lift-weighted
(m−2)|D₁form(g·1_K)| = 19.304 / 8.528 — both sit far inside the ONE absolute
majorant M₁ = 1458.1 / 1214.7 (= m·Σ_{(a,c)} per-shift absolute sums). My
independent computation reproduces the D₁ audit's table to every displayed
digit (E|g|²/m = 0.2774/0.2508; M₁/m³ = 0.5314/0.4427; max per-shift ratio
0.1949/0.1684) — the two certificates now confirm each other with disjoint code.

**⚠ V-1 (NEW PRECISION PIN, attached to the banked assembly — binding).** The
assembly must be executed with the COLLARED field **f = g·1_{K_m}**: then
D₂(f) is exactly the frontier's collared D₂ (one/two-exchange pairs preserve
the layer, so the collar is endpoint-consistent), the (m−2)|D₁form(f)| and
diagonal terms are majorized unchanged (restriction only shrinks absolute
sums; fiber-Parseval ∫|P̃_f|²dθ = Σ|f|² ≤ Σ|g|² and the Chebyshev bound are
restriction-stable), and B3-L4's localization applies verbatim. Executing the
assembly with UNCOLLARED g would instead produce the full-cube D₂ and silently
demand a DMR-rider layer-removal lemma (U4(e) genre — NOT banked, NOT free).
Neither audit is in error — the lift identity is universal in f and the carry
audit's setup line declares K_m — but the LIFT-HARD displays (LIFT audit §5,
STRIKE_SPEC §4.0) write P̃_g without naming the collar. **The banked statement
of LIFT-HARD is henceforth read with P̃_{g·1_{K_m}}.** With V-1 attached:
**the conditional assembly LIFT-HARD + T1(D1-C machinery) + diagonal ⟹ Lemma R
is VALID — RATIFIED.**

---

## §3. THE THREE MANDATED RE-VERIFICATIONS (adjudicator's own, per task)

**(a) Ternary no-carry at height 2 — CONFIRMED EXACT (V1, V2, V4).** The
inequality is integer-exact with strict inequality margin 3 (resp. 1 from index
0): 2Σ_{a<k}3^a = 3^k−3 < 3^k. Full kernel enumerations at m = 6, 7 (5^6, 5^7
vectors): only c = 0. The boundary principle (kernel-free iff b ≥ h+1) holds on
the whole tested grid — base 3 is minimal at height 2, base 2 fails there with
exactly the 98/576 alias solution counts the carry audit reports; base 2 at
height 1 is dissociativity. One principle, both phenomena — as banked (B3-L1).

**(b) Alias family count by enumeration — CONFIRMED (V7, V8).** My own
constructive enumeration (built from the digest's prescription, not the audit's
code) gives exactly 60 quadruples at m = 9 and 360 = 6·C(6,4)·2^{m−8} at
m = 10, with per-pair asserts: integer shift = h_{A,B}, equal layer, Hamming
distance 8, masks reversed at all four endpoints, and label↔pair bijectivity.
Separated-label count = 6·C(m−4,4) via the spacing bijection, confirmed.
Bonus adversarial checks the audits did not run in this form: **V7b/V9 —
for every one of the 360 alias pairs, and for the certified prime witness pair
at m = 16, the scalar equation has (A,B)-solutions but the JOINT
binary+ternary system has NONE** — the lift excludes precisely the alias mass
that refuted Route I. The repair does exactly what it is banked to do.

**(c) Primorial cancellation Euler arithmetic — CONFIRMED EXACT (V10–V13).**
γ_W(q) = μ(q)/(2φ(q)) re-obtained by full DFT (W = 15, every frequency of
ℤ/2W). The assembly Σ_{q|2W}μ²(q)c_q(h)/φ(q)² factors over p | 2W as
(1 + c_p(h)/(p−1)²) with c_p = p−1 (p|h), −1 (p∤h), giving p/(p−1) resp.
p(p−2)/(p−1)² — verified in exact fractions for all p < 100 and assembled
exactly = 2M_W(h) at W = 15, 105, 1155 over 13 shifts; the leading 2 is the
p = 2 factor and odd h gives exactly 0, both confirmed. Every squarefree
q ≤ 30 divides 2W_30. B3-S1's algebraic content is sound; its grade correctly
carries the CITED Selberg-elementary PNT-AP input and the MANDATORY fixed-R
scope caveat (no bulk mass closed) — the caveat is ratified as binding.

---

## §4. AUDIT-BY-AUDIT ADJUDICATION

**CARRY (U1): ACCEPT.** Refutation grade PROVED ratified — I re-attained it
independently (V3 kernel counts; V7 census; V8 identity/cylinder; V9 witnesses
by my own trial division). The "dead-center" cosmetic flag is correct as
flagged (offset 2 < L_16 ≈ 2.75; no content change). Contamination sweep
spot-audited: the D₁-audit's majorization direction is verbatim as quoted
("majorize over the whole odd window… nonnegative terms" — sighted §2 of
FABLE_B2_D1_AUDIT); the census statement is cube-side (V16 reproduces it); §31
is a distinct true Parseval (annotation N31-1 endorsed). **ROUTE-I-ERR §5
ledger text: ADOPT VERBATIM**, including the standing SURROGATE rule (scalar
results transfer only via lift or Walsh expansion).

**LIFT (U2): ACCEPT — BANK RATIFIED** (B3-L1, B3-L2, B3-L3, B3-L4, B3-L-REC;
display erratum B3-L-E1 ratified: threshold |F̃|² > mr, tail 4e^{−r/4} — my
V19 sanity check is consistent; the literal √m·r parsing is superseded). The
identity is now verified by THREE disjoint codes (window, audit, this
certificate) including exact rationals. Reconciliation: §2 above — CONFIRMED
with pin V-1.

**STRIKE_SPEC (U3 + spec): ACCEPT.** B3-S1/S2 arithmetic re-verified exact
(§3c); B3-S3's merge-termination completion re-checked logically (merges
strictly decrease part-count and terminate at the unique distinct-parts binary
representation; reverse-split counting is an overcount — sound) and its
companions ∫|F|² = m, ∫|F|⁴ = 2m²−m re-derived; B3-S4 re-proved on an exact
trig grid (V14); B3-S5 re-counted (V15: 6 per coordinate — the sum-profile
census); B3-S6's reduction arithmetic re-checked (V17: the e^{−r/2}/e^{r/4}
budget is exact; the 4-direction indicator majorant is pointwise valid;
Ξ ≤ (m⁴/4)2^{−m}EJ follows from sup|G̃| ≤ C(m,2) and dropping the P̃-cut —
one-sided, safe). **Flag B3-S-F1 MAINTAINED** (Vaughan-spine final assembly
stays CONDITIONAL-on-window-display; surrogate-side; blocks nothing on the
frontier). The Y1–Y7 + CARRY/W13 wall roster and the two-lane strike order
(Lane B minor-φ energy lemma first) are ENDORSED as the next mission's frame,
with V-1 added to the mission conventions.

---

## §5. BANK OF RECORD RATIFIED (batch 3)

CARRY: the H8/H6 alias families + prime witnesses as CARRY/W13's attaining
constructions; ROUTE-I-ERR (ledger text §5 of the carry audit).
LIFT: **B3-L1** (kernel-freeness + b ≥ h+1 minimality), **B3-L2** (the exact
T² identity, C(m,2)/(m−2)/1), **B3-L3** (uniform-in-φ MGF + tail), **B3-L4**
(fiberwise localization, banked parsing), **B3-L-REC** (weight-agnostic
consumption; §2), **B3-L-E1** (erratum). 
STRIKE: **B3-S1** (primorial fixed-arc cancellation, fixed-R scope caveat
binding), **B3-S2** (Ramanujan assembly 2M_W, p = 2 mechanism), **B3-S3**
(moment bound, completed), **B3-S4** (φ-averaged Gelfond 2^{−λ}), **B3-S5**
(6^m wall), **B3-S6** (EJ reduction chain + A1 exact majorant).
NEW this verdict: **V-1** (collar pin on the banked assembly and on LIFT-HARD's
statement). Flags carried: **B3-S-F1**. Suggested annotation N31-1: endorsed.

---

## §6. FRONTIER AND DIAL

**LIFT-HARD (with V-1): GAP — the frontier of record for this lane**, in its
reduced EJ form with lanes A/B as specced; equivalences to the batch's later
packagings (masked-minor, multitorus, Walsh sectors, hash-hybrid — U5–U11)
are OUTSIDE this verdict's scope (their audits are separate lanes). Lemma R:
GAP. (EX)/(MJ): GAP. Label-density of true D₂ bulk closed by batch 3: **0** —
every window and every audit exactly honest about this. NOTHING CLOSES in this
verdict. **DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED** (dial-free
front; nothing here touches the dial's chain).

Certificate: `FABLE_B3_VERDICT_check.py` (vault copy of scratchpad
`b3_verdict_check.py`; 20/20 PASS, exit 0). NO PUBLISHING — vault only.
