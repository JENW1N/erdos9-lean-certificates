# FABLE_D1_PART2 — D1-discharge, Part (ii): the laws (H), CORRECTED (I), (K) — one-page symbolic versions
(2026-07-21, session b3ba2db7, D1-discharge workflow (per-part agents; this file = Part (ii) of the
sharpened 3-part spec of FABLE_R3EPS_VERDICT §5 / MATH_NOTES §104). Inputs read in full: MATH_NOTES
§104, §87; FABLE_R3EPS_VERDICT (the sharpened spec); FABLE_R3EPS_D2 (§1–§3 construction + banked
displays, both adversarial audits incl. A2's corrected (I) and B2's w₂-theorem); FABLE_R3_LEDGER
§4–§5; FABLE_NU_MULTIPLICITY §2, §3(c); CROSS_D_K4_FULL_BOX Thm 1/(6.17); AGENT2_CROSSD_POSTNIKOV
(1.1)–(1.13). FABLE_D1_PART1.md did NOT exist at write time — the Part-(i) parity split is therefore
derived INLINE in §1 below, directly from the spec construction (not quoted from D2; D2's banked
display is used only as the cross-check target). When Part (i) lands, its split conventions should be
reconciled against §1 (expected identical; flag any sign-convention drift, which is not load-bearing
for any v₂-law). Evaluator: `d1p2_check.py` (session scratchpad
/private/tmp/claude-501/-Users-john-arc/b3ba2db7-c59e-4af1-861e-81f8e4888f7c/scratchpad/), exact
arithmetic only (Fraction + integer v₂, no floats); results in §5. Grades fail-closed: PROVED /
PROVED-numerics / CONDITIONAL / GAP / REFUTED.)

## 0. Headline

**All three banked row laws of the R3ε strike are here derived SYMBOLICALLY from the spec
construction — no fingerprint matching, no numerics as premises (numerics appear only as
verification, §5). Each proof is one page and flows from a single displayed partial-fraction
skeleton of the level-1 kernel (§1):**

- **(H) [PROVED]** v₂(ψ_log slot_j) = 2ρ+1, flat, every torsor center, every j with
  v₂(j) < 2ρ+w+2 — with the exact exceptional-center statement v₂(p±) = 2ρ+2 (poles at exact
  depth 2ρ+2, every center–pole distance an odd unit, hence NO exceptional-center stratum can
  exist). §2.
- **(I) CORRECTED [PROVED]** in the stationary-recentered chart: pair sub-rows flat at ρ+1 with
  leads A²v and A′²v; sum rows flat at 2ρ+1+w₂, w₂ := v₂(A+A′), leading coefficient
  −(A+A′)dv; first corrections at 2ρ+3+w₂+v₂(j+1). The mechanism is an EXACT (A+A′)-
  factorization of the recentered descended kernel (the cross-pole shifts are identically
  (A+A′)-borne), which is WHY the original min-law's j-arm can never decouple at any w₂ —
  the structural replacement for the REFUTED-as-stated min-law. Includes the two-line parity
  theorem **w₂ ≥ 2 ⟺ ρ = 1**. §3.
- **(K) [PROVED]** the branch carries the σ-row: v₂(branch slot_k) = 2ρ + s₂(k) − 2k exactly,
  center-uniform, constant included — derived from the unit-flatness of the branch derivative
  at content 2ρ (leading coefficient −d²·unit) composed with the exact Catalan–Kummer
  valuations v₂(C(−1/2,k)) = s₂(k)−2k under strict decrease of s₂(k)−2k. §4.

**What this file does and does not move:** it discharges item (ii) of the sharpened D1 spec —
(H), corrected (I), (K) upgrade from PROVED-numerics to PROVED as theorems ABOUT THE
CONSTRUCTED TOWER. It does NOT touch item (iii): whether this tower is the pipeline's operative
level-1 object (the B4 tower-level identification) remains CONDITIONAL and is Part (iii)'s
burden. The ε-bit therefore does NOT move on this file alone. No landing here is ε = 1; nothing
threatens the tied wall. Dial: NO MOVE — b\* = 30/13 at σ = 7/10, c\* = 2/15 stand. NO
PUBLISHING — vault only.

## 1. Standing data, construction, and the parity split (inline Part-(i) substitute)

**Standing data (per germ).** A, A′ odd; d := A′−A = 2^ρ δ, δ odd, ρ ≥ 1; v = 2^{ρ+1}η, η odd
(resonant stratum), so v₂(v) = ρ+1 exactly; s with w := v₂(s) ≥ 3 (s ∈ 8ℤ; s need not be a
2-power). Derived: h := sd/2, v₂(h) = ρ+w−1 ≥ ρ+2; Ω := h². L is the 2-adic logarithm on odd
units (L(−1) = 0 since 2L(−1) = L(1) = 0 and ℚ₂ is torsion-free; all row laws below are
statements about Taylor slots and use only L′(x) = 1/x and L(xy) = L(x)+L(y), so convergence
normalizations are irrelevant to every v₂ displayed).

**Construction (CROSS_D Thm 1 / AGENT2 (1.1)–(1.13), literal).** Chart c := a + sd/2 (odd),
involution ι: c ↦ −c, torsor variable y := c² (∈ 1+8ℤ₂; CROSS_D (6.17) two-to-one bookkeeping).
Level-1 completed pair kernel (log level):

    Φ(a) = A·F(a) − A′·F(a−v),   F(a) := (1/s)[L(a) − L(a+sd)],   so F′ = d/(a(a+sd)) = m_s.

In the c-chart, a = c−h, a+sd = c+h, a−v = c−(v+h), a−v+sd = c−(v−h):

    Φ = (A/s)[L(c−h) − L(c+h)] − (A′/s)[L(c−(v+h)) − L(c−(v−h))]        (four simple logs).

**The parity split [PROVED — two-line algebra].** Under ι: c ↦ −c, using L(−x) = L(x):

- **A-character:** (A/s)[L(c−h) − L(c+h)] ↦ (A/s)[L(c+h) − L(c−h)] — ι-ODD identically. The
  entire A-character (and with it every bare-d leg term, which in the model chart rides the
  A-vs-A′ multiplier difference) goes to the branch.
- **A′-character, even part:** from L(c−q) + L(c+q) = L(y − q²),

      ψ_log(y) = −(A′/2s)[L(y − p₊) − L(y − p₋)],   p± := (v±h)²,

  the descended phase: an equal-weight single-character log pair, d-term-free at every slot.
- **Branch (odd part):** o(c) = (A/s)L((c−h)/(c+h)) − (A′/2s)L(((c−h)²−v²)/((c+h)²−v²)).

**The master partial-fraction skeleton.** Differentiate Φ in c and split by parity (derived, and
re-verified exactly in §5):

    even part of dΦ/dc  =  R(y) :=  Ad/(y−Ω) − (A′/s)(v+h)/(y−p₊) + (A′/s)(v−h)/(y−p₋),
    odd  part of dΦ/dc  =  2c·ψ_log′(c²),

(the A-pair {±h} is ι-symmetric so its even part collapses to the single pole Ad/(y−Ω); the
computation is four lines of partial fractions and is displayed in the evaluator). Completion
twists ξ·a = ξ(c−h) are linear in c, hence ι-odd: they renormalize into the branch (one line).

All three laws below are read off this skeleton: (H) from the two-pole structure of ψ_log; (K)
from the three-pole structure of R composed with the square root; corrected (I) from the
four-pole structure of the SAME kernel descended along the conjugated involution of the
stationary-recentered chart.

## 2. (H) — the flat law of the descended phase [PROVED]

**Theorem (H).** For every torsor center y₀ (odd unit; y₀ ≡ 1 mod 8) and every j ≥ 1 with
v₂(j) < 2ρ+w+2, the Taylor slot of ψ_log at y₀ satisfies

    v₂(slot_j ψ_log) = 2ρ + 1   EXACTLY (flat; content-normalized row (0,0,0,…)),

with leading coefficient of the form ±A′dv·(odd unit) — the only d-dependence is d·v
(shift-borne), never a bare d against a fixed slot.

**Pole depths — the exceptional-center statement.** v₂(v) = ρ+1 and v₂(h) = ρ+w−1 ≥ ρ+2 (w ≥ 3),
so v₂(v±h) = ρ+1 exactly, hence

    v₂(p±) = 2ρ + 2   EXACTLY.

Every center of the y-torsor is an odd unit, so y₀ − p± is an odd unit for EVERY center: the
distances u± := 1/(y₀−p±) are odd units, uniformly. No exceptional-center stratum exists for (H)
— not "none was found": none CAN exist, because the pole depth is pinned at 2ρ+2 > 0 while all
centers sit at depth 0. (Contrast the model chart, whose e-strata come precisely from
center–pole collisions; at this chart level they are structurally invisible — the D2 §4.3
division of labor, now forced symbolically.)

**Pole separation.** p₊ − p₋ = (v+h)² − (v−h)² = 4vh = 2vsd, so

    v₂(p₊ − p₋) = 1 + (ρ+1) + w + ρ = 2ρ + w + 2 =: E.

**Proof of the law.** Expand L(y₀+z−p) = L(y₀−p) + L(1+u z), u := 1/(y₀−p), and
L(1+x) = Σ_{j≥1} (−1)^{j−1}x^j/j:

    slot_j ψ_log = −(A′/2s)·(−1)^{j−1}·(1/j)·[u₊^j − u₋^j].

Factor u₊ − u₋ = (p₊−p₋)·u₊u₋ = 2vsd·u₊u₋ (v₂ = E, since u₊u₋ is an odd unit), and

    u₊^j − u₋^j = (u₊ − u₋)·Σ_j,   Σ_j := Σ_{i=0}^{j−1} u₊^i u₋^{j−1−i}.

Each of the j terms of Σ_j is an odd unit and u₊ ≡ u₋ (mod 2^E), so Σ_j ≡ j·u₋^{j−1} (mod 2^E):
v₂(Σ_j) = v₂(j) EXACTLY whenever v₂(j) < E. Total:

    v₂(slot_j) = [0 − 1 − w] + [−v₂(j)] + [E] + [v₂(j)] = −1−w + (2ρ+w+2) = 2ρ+1,

the −v₂(j) of the 1/j cancelling EXACTLY against v₂(Σ_j) = v₂(j) — this is where flatness (no
−v₂(j) dips, hence "not a character-log-pair row") comes from. Leading coefficient:
slot_j = ±A′vd·u₊u₋·(Σ_j/j-unit), i.e. ±A′dv·(odd unit). ∎

**Consequences (as in D2 §3(H), now theorems).** slot₂ − slot₃ = 0 identically: the ε = 1
signature (quadratic slot 3 digits shallow of the tied cubic) is structurally absent from the
descended phase; no −v₂(j) dips; no s₂-row; no e-stratification of any slot (impossible by the
exceptional-center statement above); and by §1's parity split the row is d-term-free — there is
no leg structure available to produce any other landing. The flat row (0,0,0,0,0) is the
legs-consumed degeneration, derived.

## 3. Corrected (I) — the recentered chart, by exact (A+A′)-factorization [PROVED]

**Setting.** Stationary-recentered chart c′ := c + g₀, g₀ := Av/d (the Vieta recentering that
makes the stationary pair exactly ι-conjugate; D2 §1). The involution is ι′: c′ ↦ −c′ — a
DIFFERENT involution on the c-line — and descent along it sends each of the four logs of §1 to
an even part (1/2)L(y′ − qᵢ²), y′ := c′², with positions and multipliers

    q₁ = g₀+h, q₂ = g₀−h, q₃ = g₀+v+h, q₄ = g₀+v−h;   M = (A/s, −A/s, −A′/s, A′/s).

Descended phase ψ̃(y′) = (1/2)Σᵢ Mᵢ L(y′−qᵢ²); slots at an odd-unit center y₀:

    slot_j ψ̃ = (−1)^{j−1}(1/2j)·W_j,   W_j := (A/s)(u₁^j−u₂^j) − (A′/s)(u₃^j−u₄^j),
    uᵢ := 1/(y₀−qᵢ²).

**Chart depths (exceptional-center statement for (I)).** v₂(g₀) = v₂(v)−v₂(d) = 1 exactly, while
v₂(h) ≥ ρ+2 ≥ 3 and v₂(v) = ρ+1 ≥ 2, so v₂(qᵢ) = 1 and v₂(qᵢ²) = 2 for all four poles: every
y₀−qᵢ² is an odd unit at every center — again no exceptional centers can exist.

**Step 1 — the four exact pole-shift identities.** With 2h = sd and 2g₀+v = v(2A+d)/d =
v(A+A′)/d (note 2A+d = A+A′):

    (within-pair)   q₂² − q₁² = (q₂−q₁)(q₂+q₁) = (−2h)(2g₀)      = −2Avs         [v₂ = ρ+w+2]
                    q₄² − q₃² = (−2h)(2g₀+2v)                     = −2A′vs        [v₂ = ρ+w+2]
    (cross-pair)    q₄² − q₁² = (v−2h)(2g₀+v)                     = v(v−sd)(A+A′)/d
                    q₃² − q₂² = (v+2h)(2g₀+v)                     = v(v+sd)(A+A′)/d
                                                                   [both v₂ = ρ+2+w₂ exactly]

(v₂(v±sd) = ρ+1 since v₂(sd) = ρ+w > ρ+1.) The two cross-pair shifts are IDENTICALLY
(A+A′)-borne — as exact rationals, not to leading order. This is the crux of the section.

**Step 2 — exact (A+A′)-factorization of the descended kernel.** Work at the function level:

    ψ̃′(y) = (1/2)Σᵢ Mᵢ/(y−qᵢ²) = v·[A²/Q_A(y) − A′²/Q_{A′}(y)],
    Q_A := (y−q₁²)(y−q₂²),  Q_{A′} := (y−q₃²)(y−q₄²),

using (A/2s)(q₁²−q₂²) = A²v and (A′/2s)(q₃²−q₄²) = A′²v (Step 1). Put Xᵢ := y−qᵢ², and write
the cross-pair shifts as Sₚ := q₃²−q₂², Sₘ := q₄²−q₁² (both = (A+A′)·rational of v₂ = ρ+2+w₂),
so X₃ = X₂−Sₚ, X₄ = X₁−Sₘ. Then the numerator of ψ̃′ factors EXACTLY:

    N(y) := A²Q_{A′} − A′²Q_A = A²(X₂−Sₚ)(X₁−Sₘ) − A′²X₁X₂
          = (A²−A′²)X₁X₂ − A²(SₚX₁ + SₘX₂) + A²SₚSₘ
          = (A+A′)·[ −d·X₁X₂ − (A²v/d)((v+sd)X₁ + (v−sd)X₂) + A²(v²/d²)(v²−s²d²)(A+A′) ],

every bracket term exact ((A²−A′²) = −(A+A′)d; Sₚ, Sₘ carry (A+A′) identically; SₚSₘ carries
(A+A′)²). **w₂ factors out of the entire kernel identically** — this single display is why the
deep-w₂ regime can never misbehave and why no j-dependent arm of the refuted min-law can ever
decouple: every candidate arm is (A+A′)-shifted in lockstep with the lead.

**Step 3 — the three pieces and their depths.** ψ̃′ = v(A+A′)·[Piece1 + Piece2 + Piece3] with

    Piece1 := −d/Q_{A′}(y),
    Piece2 := −(A²v/d)·[(v+sd)/(X₂X₃X₄) + (v−sd)/(X₁X₃X₄)],
    Piece3 := +A²(v²/d²)(v²−s²d²)(A+A′)/(X₁X₂X₃X₄),

using X₁X₂/(Q_AQ_{A′}) = 1/Q_{A′}, X₁/(Q_AQ_{A′}) = 1/(X₂X₃X₄), etc.

*Piece1 (the lead — a two-pole log-pair, the (H) mechanism again).* By partial fractions,
[z^{j−1}] of 1/Q_{A′}(y₀+z) = (−1)^{j−1}(u₃^j−u₄^j)/(q₃²−q₄²) = (−1)^{j−1}u₃u₄Σ_j with
Σ_j ≡ j·ū^{j−1} (mod 2^{ρ+w+2}) as in §2. Contribution to slot_j:

    (1/j)·v(A+A′)·(−d)·j·ū^{j+1}·(1+O(2^{ρ+w+2})) = −(A+A′)dv·ū^{j+1}·(1+…),
    v₂ = (ρ+1) + w₂ + ρ = 2ρ+1+w₂   EXACTLY, for every j with v₂(j) < ρ+w+2.

The j-cancellation is again exact — flatness — and the leading coefficient is −(A+A′)dv,
matching D2's (A²−A′²)v = −(A+A′)dv verbatim. Note the only d-dependence is again d·v.

*Piece2 (the first correction stratum).* Prefactor v(A+A′)(A²v/d): v₂ = ρ+2+w₂. The z^k
coefficient of 1/(XₐXᵦXᵧ)(y₀+z) is (−1)^k uₐuᵦuᵧ·h_k(uₐ,uᵦ,uᵧ) (complete homogeneous symmetric
function): a sum of C(k+2,2) odd-unit monomials, all ≡ ū^{k+3} (mod 2^M), M := min(ρ+w+2,
ρ+2+w₂) ≥ ρ+3. The (v±sd) weights combine: (v+sd)+(v−sd) = 2v, so

    [z^{j−1}]( (v+sd)/(X₂X₃X₄) + (v−sd)/(X₁X₃X₄) ) ≡ ±2v·C(j+1,2)·ū^{j+2}   (mod 2^{ρ+1+M}),

with v₂(2v·C(j+1,2)) = ρ+2+v₂(j)+v₂(j+1)−1 = ρ+1+v₂(j)+v₂(j+1). Contribution to slot_j:

    ≥ −v₂(j) + (ρ+2+w₂) + (ρ+1+v₂(j)+v₂(j+1)) = 2ρ+3+w₂+v₂(j+1),

EXACTLY the banked correction stratum of the A2-corrected law (and always ≥ lead + 2).

*Piece3.* Prefactor v(A+A′)²(A²v²/d²)(v²−s²d²): v₂ = (ρ+1+2w₂) + 2 + (2ρ+2) = 3ρ+5+2w₂;
z^{j−1}-coefficient is a 4-pole h-function of depth v₂(C(j+2,3)) = v₂(j)+v₂(j+1)+v₂(j+2)−1.
Contribution ≥ 3ρ+4+2w₂+v₂(j+1)+v₂(j+2): far below both. All h-congruence error terms sit at
≥ the displayed depths + M and never reach the lead.

**Theorem (I, corrected).** For every odd-unit center and every j with v₂(j), v₂(j+1) < ρ+w+2:

    v₂(slot_j ψ̃) = 2ρ + 1 + w₂   FLAT, leading coefficient −(A+A′)dv·(odd unit);
    first corrections at depth ≥ 2ρ + 3 + w₂ + v₂(j+1);
    pair sub-rows: A-pair slot_j = (−1)^j A²v·ū^{j+1}(1+O(2^{ρ+w+2})),  flat at ρ+1, lead A²v;
                   A′-pair slot_j = (−1)^j A′²v·ū^{j+1}(1+O(2^{ρ+w+2})), flat at ρ+1, lead A′²v,

(the pair sub-rows read off Step 1's within-pair shifts exactly as in §2: e.g. A-pair slot =
(−1)^{j−1}(1/2j)(A/s)(u₁^j−u₂^j) with u₁−u₂ = (q₂²−q₁²)u₁u₂ = −2Avs·u₁u₂). The sum's lead is
the exact one-digit-per-germ cancellation A²v − A′²v = −(A+A′)dv of the two pair leads. ∎

**Why the original min-law is dead, structurally.** The refuted display
min(2ρ+1+w₂, 2ρ+4+v₂(j+1)) posited a j-arm INDEPENDENT of w₂, which would bind for w₂ ≥ 4.
Step 2 shows no such arm exists: the candidate j-structure (Piece2) carries the identical
(A+A′) factor, so its depth is 2ρ+3+w₂+v₂(j+1) — w₂-shifted in lockstep — and the two scales
can never decouple. (This is the symbolic form of the A2 audit's finding "BOTH the leading term
and the cross-pole correction are (A+A′)-borne"; the audit's first-order cancellation
Σ(2i+1−j) = 0 is subsumed here by the exact cross-pairing (1↔4), (2↔3) of Step 1, which removes
the 2vh-asymmetric component identically rather than to leading order.)

**Theorem (w₂-parity).** w₂ ≥ 2 ⟺ ρ = 1. Proof: w₂ = v₂(A+A′) = v₂(2A+d). If ρ ≥ 2 then
d ≡ 0 (mod 4) while 2A ≡ 2 (mod 4), so v₂(2A+d) = 1. If ρ = 1 then d ≡ 2 (mod 4) and
2A ≡ 2 (mod 4), so 2A+d ≡ 0 (mod 4), i.e. w₂ ≥ 2. ∎ (B2's structural completeness of the
adversarial family: high-w₂ germs with ρ ≥ 2 do not exist and never needed testing.)

## 4. (K) — the branch carries the σ-row [PROVED]

**Theorem (K).** In the y-chart (branch phase o composed with the square-root series, global odd
unit √y₀ factored out), for every torsor center and every k ≥ 1 (with v₂ ranges as below):

    v₂(branch slot_k) = 2ρ + s₂(k) − 2k   EXACTLY, center-uniform, constant 2ρ included.

The σ-dual is the branch presentation of the block — derived, not fingerprint-matched.

**Step 1 — the branch derivative is unit-flat at content 2ρ.** By §1's skeleton, o′(c) = R(y)
with the three poles Ω, p₊, p₋. Their depths: v₂(Ω) = 2ρ+2w−2 ≥ 2ρ+4, v₂(p±) = 2ρ+2, so all
three center–pole distances are odd units at every center (center-uniformity, again structural).
The poles are 2-adically CLUSTERED:

    Ω − p₊ = −v(v+sd),   Ω − p₋ = −v(v−sd)     [both v₂ = 2ρ+2],
    p₊ − p₋ = 2vsd                              [v₂ = 2ρ+w+2].

Expand R(y₀+z) = Σ_m r_m z^m, r_m = (−1)^m[Ad·u_Ω^{m+1} − (A′/s)((v+h)u₊^{m+1} − (v−h)u₋^{m+1})],
u_Ω := 1/(y₀−Ω). Split the A′-part by symmetry:

    (v+h)u₊^{m+1} − (v−h)u₋^{m+1} = v(u₊^{m+1} − u₋^{m+1}) + h(u₊^{m+1} + u₋^{m+1}).

Depths after the (A′/s) multiplier: the v-difference term sits at −w+(ρ+1)+(2ρ+w+2)+v₂(m+1)
= 3ρ+3+v₂(m+1); the h-sum term is −w + (ρ+w−1) + 1 = ρ with odd-unit content (u₊^{m+1}+u₋^{m+1}
≡ 2ū^{m+1}), and 2h/s = d turns it into A′d·ū^{m+1} exactly at leading order. So

    r_m = (−1)^m·d·[ A·u_Ω^{m+1} − A′·ū^{m+1} + O(2^{2ρ+3}) ]
        = (−1)^{m+1}·d²·ū^{m+1}·(1 + O(2^{ρ+2})),

using A·u_Ω^{m+1} − A′·ū^{m+1} = A(u_Ω^{m+1} − ū^{m+1}) − d·ū^{m+1} with the cluster bound
v₂(u_Ω^{m+1} − ū^{m+1}) ≥ 2ρ+2 (poles within 2ρ+2) against the exact −d·ū^{m+1} at ρ. Hence

    v₂(r_m) = 2ρ   EXACTLY for ALL m ≥ 0, r₀ = R(y₀) = −d²·(odd unit),

center-uniform: the branch derivative is a unit-flat series at content 2ρ, with relative
corrections at depth ≥ ρ+2. (This is the audit's "R₀ = −d²·unit at v₂ = 2ρ".)

**Step 2 — composition with the square root: the Catalan–Kummer ladder.** With c = √(y₀+z) =
c₀(1+z/y₀)^{1/2}, c₀ = √y₀ an odd unit:

    d/dz [o(√(y₀+z))] = R(y₀+z) · (1/2c₀)(1+z/y₀)^{−1/2},

so (k+1)·slot_{k+1} = (1/2c₀)·Σ_{i+m=k} r_m · C(−1/2, i) · y₀^{−i}. The binomial valuations are
exact: C(−1/2, i) = (−4)^{−i}C(2i, i) and v₂(C(2i,i)) = s₂(i) (Kummer), so

    v₂(C(−1/2, i)) = s₂(i) − 2i.

**Step 3 — strict decrease and unique dominance.** From s₂(i+1) = s₂(i) + 1 − v₂(i+1):

    [s₂(i+1) − 2(i+1)] − [s₂(i) − 2i] = −1 − v₂(i+1) ≤ −1:   s₂(i) − 2i is STRICTLY decreasing.

In the convolution, the term (i, m) = (k, 0) has depth v₂(r₀) + s₂(k) − 2k = 2ρ + s₂(k) − 2k;
every term with i < k is strictly deeper (by ≥ 1 per step, since the r_m are equi-flat at 2ρ);
and the Step-1 relative corrections (depth ≥ ρ+2 ≥ 3) applied to any term cannot climb the ≤ −1
per-step ladder back to the dominant term. Unique leading term:

    v₂((k+1)·slot_{k+1}) = −1 + 2ρ + s₂(k) − 2k.

**Step 4 — the integration shift.** Using s₂(k) = s₂(k+1) − 1 + v₂(k+1):

    v₂(slot_{k+1}) = 2ρ − 1 + s₂(k) − 2k − v₂(k+1) = 2ρ + s₂(k+1) − 2(k+1),

i.e. v₂(slot_κ) = 2ρ + s₂(κ) − 2κ for all κ ≥ 1 — the L-3 Catalan–Kummer σ-row verbatim, with
the constant 2ρ carried by r₀ = −d²·unit. ∎ (Validity: v₂ ranges as in §2/§3 — u₊^j−u₋^j
unique-leading needs v₂(j) < 2ρ+w+2; all k of interest are far inside.)

**Reading.** The σ-row is generated by (branch content 2ρ) + (square-root composition): it is a
presentation artifact of the BRANCH, and cannot appear on the descended phase, whose two-pole
structure (§2) has no square root anywhere. Together with §2 this yields the second independent
σ-exclusion symbolically: σ-dual = branch presentation.

## 5. Verification (exact, fail-closed; numerics as CHECK, never as premise)

Evaluator `d1p2_check.py` (session scratchpad; a copy is banked in the workspace as
`FABLE_D1_PART2_check.py`), exact Fractions + integer v₂ only. Final run: **ALL PASS, 0
failures**, on 16 germ-runs spanning ρ = 1..5, w₂ = 1..12, δ up to 3, η up to 5, s ∈
{8, 16, 24, 40} (two non-2-powers), including every D2 original germ, every A2 adversarial
deep-w₂ germ ((239,241), (255,257), (1023,1025), (2047,2049), (509,515)), and fresh ρ = 4, 5
germs no prior script ran. Checks per germ:

- **A (skeleton):** even(dΦ/dc) = R(c²) and odd(dΦ/dc) = 2c·ψ_log′(c²) as exact rational
  identities, 25 random points/germ.
- **B ((H)):** v₂(p±) = 2ρ+2, v₂(p₊−p₋) = 2ρ+w+2; flat law v₂(slot_j) = 2ρ+1 AND the lead
  statement v₂(slot_j/(A′dv)) = 0, j = 1..8, at 11 centers incl. v₂(t) up to 12 and a 30-bit t.
- **C ((I)):** the four pole-shift identities of Step 1 as exact rationals; v₂(qᵢ²) = 2;
  N = (A+A′)·G and the Piece1+2+3 decomposition of ψ̃′ as exact identities at 20 random y/germ;
  pair sub-rows flat ρ+1 with unit-normalized leads A²v, A′²v; sum row flat 2ρ+1+w₂; Piece1
  slot depth 2ρ+1+w₂ exact; residual (slot − Piece1-slot) depth ≥ 2ρ+3+w₂+v₂(j+1), j = 1..8.
- **D ((K)):** v₂(r_m) = 2ρ for m = 0..8 with r₀/d² an odd unit; Kummer v₂(C(−1/2,i)y₀^{−i}/2c₀)
  = s₂(i)−2i−1; the composed law v₂(slot_κ) = 2ρ+s₂(κ)−2κ, κ = 1..8, at 9 odd-square centers.
- **E (w₂-theorem):** (w₂ ≥ 2 ⟺ ρ = 1) on 15,000 (A, d) pairs, d up to 64.

Cross-checks against the bank: the (H)/(I)/(K) rows, leads, and correction stratum reproduce
FABLE_R3EPS_D2 §3 + audit A2's corrected display + B1/B2 verbatim; the probe run that motivated
Step 2 (deep-w₂ germs at 6 centers each, flat at 2ρ+1+w₂ = 14, 15 with pair rows at 2) is
`d1p2_probe.py` in the same scratchpad.

## 6. Fail-closed ledger

- **PROVED (this file, symbolic, evaluator-verified):**
  1. The parity split and master skeleton (§1): A-character ι-odd; ψ_log the equal-weight
     single-character pair, d-term-free; even(Φ′) = R, odd(Φ′) = 2c·ψ_log′; completion twists
     ι-odd. (Re-derivation inline of D2's banked §2, independent of Part (i)'s file.)
  2. **(H)** flat law v₂ = 2ρ+1 with lead ±A′dv·unit and the exceptional-center statement
     v₂(p±) = 2ρ+2 ⟹ exception-freeness structural (§2); validity v₂(j) < 2ρ+w+2.
  3. **Corrected (I)** (§3): exact cross-pole identities; exact (A+A′)-factorization
     N = (A+A′)G; sum rows flat 2ρ+1+w₂ with lead −(A+A′)dv; pair sub-rows flat ρ+1 with
     leads A²v, A′²v; first corrections at ≥ 2ρ+3+w₂+v₂(j+1); the structural death of the
     refuted min-law's j-arm; theorem w₂ ≥ 2 ⟺ ρ = 1.
  4. **(K)** (§4): branch-derivative unit-flatness at 2ρ (r_m = (−1)^{m+1}d²ū^{m+1}(1+O(2^{ρ+2})),
     all m); σ-row v₂ = 2ρ+s₂(k)−2k with constant, via Kummer + strict decrease of s₂(k)−2k;
     center-uniformity structural.
- **Status motion:** the three banked laws upgrade PROVED-numerics → PROVED as theorems about
  the constructed tower objects. Spec item (ii) of FABLE_R3EPS_VERDICT §5: DISCHARGED.
- **NOT claimed / unchanged:** item (iii) — the tower-level identification (that THIS kernel is
  the pipeline's operative level-1 phase) stays CONDITIONAL (B4); it is the sole carrier of the
  ε-bit and belongs to Part (iii). ν′ remains underived (content-normalization only). The
  e-strata/tail-row supply remains R3.1–R3.4 + R4-Shape-1 (unchanged division of labor). No
  route here lands ε = 1 or σ-as-descended; the tied wall is untouched. contradictionFlag: EMPTY.
- **Weakest step of this file:** the correction-stratum LOWER bound in §3 Piece2 (the
  h_k-congruence argument); the flat laws themselves do not depend on it — they need only the
  exact factorization (Step 2) and Piece-depth separations, which are two-line valuations. A
  re-audit should probe the h-congruence bookkeeping first, then the (K) dominance margins
  (Step 3's "corrections cannot climb the ladder" inequality).
- **Dial: NO MOVE — b\* = 30/13 at σ = 7/10, c\* = 2/15 stand. NO PUBLISHING — vault only.**

Scripts: `d1p2_check.py`, `d1p2_probe.py` (session scratchpad, path in header; final run ALL
PASS, 0 failures); workspace copy `FABLE_D1_PART2_check.py`.
