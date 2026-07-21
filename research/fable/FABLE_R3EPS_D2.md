# FABLE_R3EPS_D2 — the ε-bit by route D2: construct the ι-quotient object and measure the row
(2026-07-20, session b3ba2db7, R3ε strike, route D2 (model-independent exact numerics) of the
FABLE_R3_LEDGER §5(1) specification. Sources read in full: FABLE_R3_LEDGER, FABLE_RSTRIKE_VERDICT,
CROSS_D_K4_FULL_BOX (Thm 1, (6.17)), AGENT2_CROSSD_POSTNIKOV ((1.1)–(1.13), (3.1), (5.2)),
FABLE_NU_MULTIPLICITY (§2, §3(c), §4), LEMMA_62S (§0–§4, L-3/L-4), FABLE_T1TWIST_P1 §0,
FABLE_CUSP_F1 §1a–§2, FABLE_TIED_VERDICT. Evaluator: `r3eps_d2_check.py` (session scratchpad
/private/tmp/claude-501/-Users-john-arc/b3ba2db7-c59e-4af1-861e-81f8e4888f7c/scratchpad/), exact
arithmetic only (Fraction + integer 2-adic valuations, no floats anywhere); final run: sections
B/C/D/F/G/H/I/J/K ALL PASS, 0 failures on every law-fit and identity sweep. Grades fail-closed:
PROVED / PROVED-numerics / CONDITIONAL / GAP / REFUTED.)

## Headline

**ε = 0 — the w₂-leg pair term 2d·z² does NOT survive the ι-quotient renormalization — and the
mechanism is EXACT and stronger than the ledger anticipated: under the ι-parity split of the
level-1 completed pair kernel, the ENTIRE A-character (and with it every d-borne leg term, k = 1
AND k = 2) is ι-ODD and is consumed into the branch (√y) part; the descended phase on the
y-torsor is a single-character, equal-weight log pair with EXACTLY FLAT rows (v₂ = 2ρ+1, every
slot k = 1..6, every center, every germ, both s tested) — no leg, no quadratic dominance, no
d-term at any slot. The ε = 1 signature (quadratic slot 3 digits shallower than the tied
cubic) is ABSENT at every center in both charts tested. The σ-rows are measured to live EXACTLY
on the branch part (row = 2ρ + s₂(k) − 2k, center-uniform) — the σ-dual is the branch
presentation, not the descended phase, refuting σ-as-descended. Fail-closed caveats: the
literal three-row landing of the §5(1) discriminator is NOT produced verbatim at the level-1
y-chart (the descended phase lands on a fourth, flat row — the legs-consumed degeneration; the
e-strata that stratify the tail row are below this chart's resolution and belong to the
per-ball recentering stage = R4's closed Shape-1 arm, where R3.1–R3.4 pin the rows), and the
construction identification carries one CONDITIONAL (§5). Dial: NO MOVE — b\* = 30/13 at
σ = 7/10, c\* = 2/15 stand. NO PUBLISHING — vault only.**

## 1. Construction (literal to the spec) and its certification

Standing data per germ: A, A′ odd, d = A′−A = 2^ρδ (δ odd), v = 2^{ρ+1}η (η odd, resonant
stratum), s ∈ 8ℤ (s = 2^w, w ≥ 3). Germs run: (243,245,4)@s=8 and s=16 [ρ=1, the certified
witness germ], (241,245,8)@8 [ρ=2], (237,245,16)@8 [ρ=3], (1017,1023,20)@8 [ρ=1, δ=3, η=5],
(101,113,24)@16 [ρ=2, δ=3, η=3].

**Chart (CROSS_D Thm 1 / AGENT2 (1.1)–(1.13), implemented literally).** c = a + sd/2 (odd),
ι: c ↦ −c, y = c², h := sd/2, Ω := h²; m_s(a,d) = d/(y − Ω) [identity checked exactly].
Two-to-one bookkeeping (CROSS_D (6.17)): exhaustively verified mod 2^n (n = 6, 8, 10): the
image of c ↦ c² on odds is exactly 1+8ℤ, every fiber is {±c, ±(c+Q/2)} of size 4 — ι-orbits
2:1 with the two lifts separated by exactly Q/2.

**The level-1 completed pair kernel.** Two candidate levels were constructed; the corpus's own
Δ_stat fingerprint decides between them:

- (control, "m_s-level") Φ₀(a) = A·m_s(a,d) − A′·m_s(a−v,d);
- (certified, "log-level") Φ(a) = A·F(a) − A′·F(a−v), F(a) := (1/s)[L(a) − L(a+sd)], L the
  2-adic log, so that F′ = m_s EXACTLY.

**Certification [PROVED, symbolic + exact checks].** The stationary equation of the log-level
kernel, Φ′(r) = A·m_s(r) − A′·m_s(r−v) = 0, clears denominators to the exact quadratic

    quad(r) = −d·r² − (sd² + 2Av)·r + Av(v − sd),
    Φ′(r) = d·quad(r) / [r(r+sd)(r−v)(r−v+sd)]      (identity, 80 random r per germ, exact),

with discriminant

    Δ = (sd²+2Av)² + 4dAv(v−sd) = s²d⁴ + 4AA′v²  =  (dλ)² + 4AA′v² |_{λ=sd},

i.e. EXACTLY FABLE_NU §2's anisotropic norm form Δ_stat with the twist slot filled by λ = sd,
and v₂(Δ) = 2 + 2v₂(v) = 2ρ+4 exactly (NU §2's below-cap law) — verified per germ. The
m_s-level kernel does NOT reproduce this fingerprint; the log-level kernel does. The two levels
are one tower: the m_s-level even part equals the log-level branch derivative EXACTLY (§2).
Further exact stationary facts: by Vieta (no square root needed), r₊ + r₋ = −sd − 2Av/d, so in
the c-chart c₊ + c₋ = −2Av/d exactly: the stationary pair is ι-conjugate only up to the
rational defect −2Av/d (v₂ = 2), removed exactly by the recentering g₀ := Av/d (§3). The square
class of Δ/2^{2ρ+4} mod 8 is germ-dependent (7, 7, 5, 1, 7, 5 across the six runs): for most
germs the stationary pair lives in a RAMIFIED quadratic extension of ℚ₂ (consistent with the
anisotropy; only the ρ=3 germ splits). None of the row measurements depend on this.

**Kernel content and completed vanishing [PROVED-numerics].** v₂(Φ₀′) = 2ρ+1 constant in c
(300 random c per germ, constant across all: measured, not assumed), and the completed kernel
vanishes identically by EXACT antipodal pairing at translation T = 2^{n−1−(2ρ+1)}: residue of
Φ₀(a+T) − Φ₀(a) mod 2^n equals 2^{n−1} exactly (300 samples per germ at n = 24, all PASS) —
the complete untwisted object is the identically-vanishing component, concordant with
CROSS_D Thm 3/(6.14) and FABLE_TIED_VERDICT §2(1). Per-ball completion twists ξ·a = ξ(c − h)
are ι-ODD (linear in c): every completion twist of CUSP_F1 §2 renormalizes into the branch,
never into the descended phase.

## 2. The exact ι-parity split [PROVED — two-line algebra, verified all-rationally]

Write the log-level kernel in the c-chart (four logs at positions ±h, v±h relative to c,
multipliers (A/s, −A/s, −A′/s, A′/s)). Under ι: c ↦ −c:

- **A-term:** (A/s)[L(c−h) − L(c+h)] is ι-ODD identically — the whole first character goes to
  the branch;
- **A′-term even part:** using L(c−q)+L(−c−q) = L(y−q²) + const,

      ψ_log(y) = −(A′/2s)·[L(y − p₊) − L(y − p₋)],   p± := (v ± h)²,

  an equal-weight, single-character log pair — **the descended (surviving) phase**. It contains
  NO multiplier-difference term: no bare d at any Taylor slot;
- **branch (odd) part** o(c) = (A/s)L((c−h)/(c+h)) − (A′/2s)L(((c−h)²−v²)/((c+h)²−v²)) — logs
  of Möbius ratios in c = √y: verbatim the LEMMA_62S §7.2(b) class ("square roots of degree-1
  arguments").

Verification at the derivative level (all quantities rational; 60 random points per germ,
exact, all PASS): odd part of Φ′(c) = 2c·ψ_log′(c²); even part of Φ′(c) = o′(c) =
Ad/(y−h²) − (A′/s)(v+h)/(y−p₊) + (A′/s)(v−h)/(y−p₋) — which is IDENTICALLY the m_s-level even
part measured in the control (the residues Ad, −A′(2v+sd)/2s, +A′(2v−sd)/2s match exactly):
the two construction levels cross-lock.

**The consumption statement, exact:** the model full chart's leg terms are the d-borne terms
(R3.4: a_j^{full} = −d·ℓ^{[j]} + A·(divided difference); in particular a₂^{full} = 2d + 16q_loc
with the 2d leg-borne). In the ι-orbit chart every d-borne term rides the A-vs-A′ multiplier
difference, and the split above sends the A-character entirely to the branch: **the descended
phase is d-term-free by parity — the w₂ leg (and the w₁ leg) cannot survive the quotient. This
is FABLE_NU §3(c)'s "the ι-quotient consumes the quadratic leg", now as displayed algebra.**

## 3. The measurement (exact rows; 0 failures on every law)

Ball centers y₀ = 1+8t, t ∈ {±1, ±3, 5, 2, ±6, 4, 12, 8, 24, 16, 48, 32, 96, 128, 384, 1024,
3072, 4096, 12288} (21 centers spanning v₂(t) = 0..12), slots k = 1..6, per germ, per s.
Calibration of the row extractor: it reproduces R3.1 (tail rows), R3.2 (q_loc law by stratum),
R3.4 (full rows) and the leg identity a₂^{full} = 2d + 16·q_loc on the model germs exactly —
720 checks, 0 failures.

**(H) Descended phase ψ_log, spec chart [PROVED-numerics + one-line proof]:**

    v₂(slot_j) = 2ρ + 1   EXACTLY, j = 1..6, every center, every germ, both s.
    Content-normalized row: (0, 0, 0, 0, 0, 0).  ONE distinct row over all 21 centers.

(One-line proof of the law: slot_j = −(A′/2s)(1/j)[u₊^j − u₋^j], u± = 1/(y₀−p±) odd units;
u₊^j − u₋^j = (u₊−u₋)·Σ with v₂(u₊−u₋) = v₂(p₊−p₋) = v₂(2vsd) = 2ρ+w+2 and v₂(Σ) = v₂(j)
exactly (unique leading term, separation deep): total −1−w + 2ρ+w+2 = 2ρ+1, the j-dependence
cancelling exactly.) Consequences, read against the §5(1) discriminator: slot₂ − slot₃ = 0 —
the ε = 1 signature (−3, quadratic-dominated) is ABSENT at every center; no −v₂(j) dips (not a
character-log pair row); not the s₂-row; no e-stratification of any slot.

**(I) Descended phase in the stationary-recentered chart** (c′ = c + g₀, g₀ = Av/d — the chart
in which the stationary pair is exactly ι-conjugate; descended phase = (1/2)Σᵢ Mᵢ L(y′ − qᵢ²),
q = (g₀+h, g₀−h, g₀+v+h, g₀+v−h)) **[PROVED-numerics]:** the A-pair and A′-pair sub-rows are
flat at v₂ = ρ+1 with leading multipliers A²v and A′²v — the quotient chart sees the SQUARED
characters — and the sum rows are flat at

    v₂(slot_j) = min( 2ρ+1+v₂(A+A′), 2ρ+4+v₂(j+1) )   (measured = predicted, every germ),

the leading coefficient being (A² − A′²)v = −(A+A′)·d·v: the ONLY d-dependence of the
descended phase is d TIMES the shift v (divided-difference/shift-borne — the q_loc mechanism
genre of R3.2's A-term), never a bare 2d leg. One-digit exact cancellation A²v − A′²v displayed
per germ. Slot₂ − slot₃ = 0: ε = 1 signature ABSENT here too.

**(K) Branch phase in the y-chart [PROVED-numerics]:** composing o with the exact √y-series
(binomial C(−1/2,k) Fractions; global odd unit √y₀ factored out),

    v₂(branch slot_k) = 2ρ + s₂(k) − 2k   EXACTLY, k = 1..6, center-uniform, every germ:

the L-3 Catalan–Kummer σ-row verbatim, at content 2ρ. **The σ-dual is the branch presentation
of this block — measured, not assumed.** (Control, m_s-level: even part rows flat 2ρ; residual
after removing the trivial −d²-pole: 3ρ+2+v₂(k+1); odd part: (2ρ+2)+s₂(k)−2k — the same tower
one derivative down, all laws exact across ρ = 1, 2, 3.)

## 4. Landing analysis and the ε-verdict

The §5(1) discriminator expects the surviving phase's content-normalized k = 1..5 row to land
on one of: FULL (−4,−3,0,0,+4) ⟹ ε=1; TAIL (ξ_loc-law, q_loc-law, 0,0,+4) ⟹ ε=0; σ
(−3,−2,0,0,+2). The measured landing:

1. **The descended phase lands on NONE of the three verbatim: it lands on the FLAT row
   (0,0,0,0,0) — the legs-consumed degeneration.** This is the ε = 0 arm's MECHANISM in its
   exact form: an equal-weight single-character pair has no leg structure to show. Both
   log-ledger alternatives require structure the object provably lacks (dips −v₂(j) for any
   character-log pair row; the −3 quadratic gap for ε=1), and the σ-row is excluded on the
   descended side because it is measured to sit EXACTLY on the branch.
2. **ε = 1 is REFUTED as measured:** its unique signature (quadratic slot 3 digits shallow of
   the tied cubic, uniform) is absent at all 21×6×2-ish center/germ/chart combinations, in
   both the spec chart and the stationary-recentered chart; moreover the descended phase is
   d-term-free by the PROVED parity split — there is no chart presentation in which a bare
   2d·z² can reappear on the quotient. The wall-consistency and no-double-spend locks of
   R3_LEDGER §4 are realized concretely: the d-borne legs sit in the branch, which is exactly
   the object the level-1 ν = 1 criterion consumes (branch = σ-genre at content 2ρ; Δ_stat
   certified as this kernel's stationary discriminant) — there is no second copy of the
   quadratic gain to spend.
3. **Honest negative:** the TAIL row's positive fingerprint (ξ_loc/q_loc e-stratification)
   does NOT appear at the level-1 y-chart, because every center of the ι-orbit chart is a
   2-adic unit — the model's e-strata (centers x₀ of arbitrary depth against germ argument
   1+4x) sit below this chart's resolution and are created by the per-ball recentering stage
   of the pipeline. That stage is R4's closed arm (Shape-1: per-ball recentering of the C∘
   block), where Theorems R3.1–R3.4 already pin the rows symbolically. So the division of
   labor is: THIS computation settles the ε-bit (which structure survives the quotient); the
   R3.1–R3.4 + R4 pair settles what the per-ball rows then are (tail chart with q_loc law).
   The middle row of R3_LEDGER §4's table is the operative presentation with ε = 0, as
   NU §3(c) asserted.

## 5. Fail-closed grading ledger

- **PROVED (symbolic, with exact identity verification):** the chart identities and 2:1/lift
  bookkeeping (§1); the stationary quadratic and Δ_stat = s²d⁴+4AA′v² certification with
  v₂(Δ) = 2+2v₂(v) (§1); the Vieta ι-defect c₊+c₋ = −2Av/d and its removal by g₀ = Av/d (§1);
  the ι-parity split closed forms and the d-term-freeness of the descended phase (§2); the
  branch ≡ m_s-level cross-identification (§2); the flat law v₂ = 2ρ+1 of ψ_log (§3(H),
  one-line unique-leading-term proof); ι-oddness of all completion twists (§1).
- **PROVED-numerics (exact Fractions, 0 failures):** every row law of §3 (H/I/K sweeps, 21
  centers × 6 slots × 6 germ-runs each + controls); v₂(Φ₀′) = 2ρ+1 constancy and the exact
  completed-kernel pairing vanishing at n = 24; the calibration (720 checks reproducing
  R3.1/R3.2/R3.4 + leg identity).
- **CONDITIONAL (the one construction residue):** that the spec's ι-orbit-chart level-1
  completed pair kernel — F(a) = (1/s)[L(a) − L(a+sd)] with multipliers (A, A′), shift v, gap
  d = A′−A — is the pipeline's operative level-1 object. It is certified by the exact Δ_stat
  fingerprint match to FABLE_NU §2 (norm form AND the v₂ = 2+2v₂(v) law) and cross-locked by
  the branch/m_s-level identity, but it is an identification, not an independent derivation.
  This is the weakest step and the first place a re-audit should look.
- **GAP (inherited, not owed by D2):** the literal tail-row landing with e-strata is not
  producible at this chart level (§4.3); its supply remains R3.1–R3.4 + R4-Shape-1 (both
  already closed in the corpus). No claim here depends on the L-62S tied theorem's
  consumability (no double spend committed by this file).
- **REFUTED (as measured):** ε = 1 (legs-alive/quadratic-dominated descended phase) — signature
  absent everywhere + parity obstruction; σ-dual as the DESCENDED presentation — the σ-row is
  the branch's row, exactly.

**VERDICT: ε = 0** (leg consumption exact; descended phase flat/leg-free; middle-row
presentation operative per §4.3's division of labor). Per FABLE_RSTRIKE_VERDICT §3, ε = 0 ⟹
T1-ledger CLOSES on the ball-wise side and R1 + R2 + R3.1–R3.4 transport; the CONDITIONAL of
§5 (construction identification) should be discharged by the D1 route (the one-page L-3-genre
derivation) before the (CD4) chain is marked paid — this file supplies the exact object,
splits, and laws that derivation must reproduce. **Dial: NO MOVE — b\* = 30/13 at σ = 7/10,
c\* = 2/15 stand. NO PUBLISHING — vault only.**

Script: `r3eps_d2_check.py` (session scratchpad, path in header; final run all sections PASS).

## Adversarial audit (D2-numerics)
(2026-07-20, session b3ba2db7, adversarial REFUTER pass. Independent evaluator:
`audit_r3eps_refuter.py` (session scratchpad) — integer-only arithmetic for the (H) rows,
no code shared with `r3eps_d2_check.py`; germ set extended by 9 adversarial germs the
derivation never ran: v₂(A+A′) ∈ {5, 9, 10}, ρ = 4, δ = 9, η = 5, s = 24 (non-2-power),
s = 64. `r3eps_d2_check.py` re-run this session: SUMMARY all PASS, reproduced. Grades
fail-closed.)

**AUDIT VERDICT: NOT REFUTED. ε = 0 stands; landing row = the flat legs-consumed
degeneration, read as the ε = 0 arm. One displayed law is FALSIFIED off the tested germ
set (§A2 — correction supplied; the corrected law is FLATTER, so the defect strengthens,
not weakens, the verdict). The CONDITIONAL construction identification remains the
weakest step, as the deliverable itself states.**

**A1. Confirmed by independent recomputation (hand proof + fresh code).**
- **(H) flat law v₂(ψ_log slot_j) = 2ρ+1, j = 1..6 [CONFIRMED, upgraded coverage]:**
  re-derived by hand (the one-line unique-leading-term proof of §3(H) is checked and
  correct: −1−w + (2ρ+w+2) with the −v₂(j) of 1/j cancelled exactly by v₂(Σ_j) = v₂(j),
  valid whenever v₂(j) < 2ρ+w+2, so for all j ≤ 6) and re-measured by an independent
  integer-only implementation at 29 centers × 6 slots on 15 germ-runs including all
  adversarial germs. Zero exceptions. The law needs only v₂(s) = w ≥ 3, not s = 2^w
  (verified at s = 24).
- **(K) branch σ-row = 2ρ + s₂(k) − 2k INCLUDING the constant [CONFIRMED, gap in the
  original script closed]:** the derivation's script only FITS the constant per center
  (its cosmetic "const = 2ρ+2" check is mislabeled and always prints "see row"); the
  audit asserts the full law with constant 2ρ and it passes on all 15 germ-runs, all
  centers. Also re-derived by hand: R₀ = −d²·unit at v₂ = 2ρ exactly (center-uniform),
  v₂(C(−1/2,k)) = s₂(k)−2k, integration shifts by s₂(k−1) = s₂(k)−1+v₂(k); unique
  dominance holds (s₂(j)−2j strictly decreasing). §3(K)'s claim is exactly right.
- **Parity split, partial fractions, Δ_stat certification, Vieta defect [CONFIRMED]:**
  all §1–§2 identities re-verified on independent random sweeps (40 exact rational
  points × 15 germ-runs), including on the adversarial germs; Δ = s²d⁴+4AA′v² with
  v₂ = 2ρ+4 re-expanded by hand. The even part of Φ is EXACTLY ψ_log (the A-character's
  pole pair {±h} is ι-symmetric, so its even part cancels identically): the measured
  object is the full descended phase, not a slice — no Theorem-M failure mode found.
- **Renormalization robustness of the landing [NEW, closes a loophole]:** the /2^{ν′}
  step is implemented only as content normalization and ν′ is never derived (see A4);
  the audit checks that NO tilt (variable rescaling z ↦ 2^g z, slot_j ↦ slot_j + jg,
  any g ∈ ℤ) maps the measured flat row onto ANY of the three discriminator rows: all
  three candidates carry the tie slot₃ = slot₄, a tilted flat row has slot₄−slot₃ = g,
  forcing g = 0, and at g = 0 the flat quintic gap 0 ≠ +4/+4/+2. Exhaustive scan
  g ∈ [−6,6] plus the displayed structural argument. The flat landing is therefore
  ν′-independent AND rescaling-independent — the verdict cannot be an artifact of the
  unpinned renormalization.
- **Quintic-slot reading against the e = 0 tail row [NEW, sharpens §4.3]:** the e = 0
  tail row cubic-normalized is (ξ−ρ, 0, 0, 0, +4, +5) — its slots 2..4 TIE the flat
  row; flat is separated from even this nearest candidate exactly at the quintic
  (0 vs +4). The spec's promise that the quintic alone discriminates survives: it is
  what proves the descended level-1 phase is NOT yet the tail chart, i.e. the e-strata
  and the +4 quintic must be created downstream (R4 Shape-1 per-ball recentering, rows
  pinned by R3.1–R3.4) — the deliverable's division-of-labor reading is forced, not
  optional. Mechanism verified: every level-1 torsor center is an odd unit while the
  poles p± sit at v₂ = 2ρ+2, so center–pole distance is always a unit: e-stratification
  is structurally invisible at this chart level; by contrast the ε = 1 signature is a
  center-UNIFORM shallow feature (R3.4's row has no e-stratification) and would be
  visible at unit centers if present. The asymmetry absence-of-ε=1-signature = decisive
  vs absence-of-tail-strata = expected is therefore sound.

**A2. REFUTED (one display): the §3(I) sum-row law — corrected here.** The displayed
law v₂(slot_j) = min(2ρ+1+v₂(A+A′), 2ρ+4+v₂(j+1)) "(measured = predicted, every germ)"
is an overfit: on ALL SIX germ-runs v₂(A+A′) ≤ 3, where the min degenerates to its
first arm at every j ≤ 6 — the j-arm is never tested. On germs with v₂(A+A′) ≥ 4,
where the j-arm would first bind, it is FALSE: measured rows (independent evaluator,
exact) are FLAT at 2ρ+1+v₂(A+A′) — e.g. (239,241,4)@8 [v₂(A+A′) = 5]: measured
(8,8,8,8,8,8) vs the law's (7,6,8,6,7,6); (255,257,4)@8 [v₂(A+A′) = 9]: measured
(12,…) vs (7,6,8,6,7,6); (509,515,12)@8 [v₂(A+A′) = 10, δ = 3, η = 3]: measured
(13,…). Corrected law (hand-derived, matches every measured germ including all six
originals): with w₂ := v₂(A+A′) = v₂(2A+d),

    v₂(slot_j) = 2ρ + 1 + w₂   FLAT, j = 1..6;   corrections at 2ρ + 3 + w₂ + v₂(j+1)

— BOTH the leading term (A²−A′²)v = −(A+A′)dv and the cross-pole correction are
(A+A′)-borne (the pole-shift is v(2g₀+v) = v(A+A′)/d; the asymmetric 2vh-component's
leading derivative cancels identically, Σ(2i+1−j) = 0), so the two scales never
decouple and no j-dependent arm ever surfaces. Consequences: (i) §3(I)'s grade for
this display drops from PROVED-numerics to REFUTED-as-stated / CORRECTED; (ii) the
pair sub-rows flat at ρ+1 with multipliers A²v, A′²v are CONFIRMED (hand-derived +
measured, all 15 germ-runs); (iii) the ε-verdict is UNTOUCHED and in fact strengthened:
the corrected row is flatter and deepens uniformly with w₂ — slot₂ − slot₃ = 0
identically, the ε = 1 signature is absent for structural reasons on the full germ
family, not just the tested one.

**A3. Circularity check [CLEAN].** FABLE_NU §3(c)'s assertion is nowhere used as a
premise: the parity split is independent two-line algebra (re-verified), the rows are
measured, and §3(c) enters only as the statement being realized (§2) plus wall-
consistency corroboration (§4.2). The expected answer ε = 0 is not an input to any
computation: the evaluator reports raw rows and the discriminator comparison is
mechanical. One overreach flagged: §4.2's "there is no chart presentation in which a
bare 2d·z² can reappear on the quotient" is stronger than what is established (two
charts measured + the single-character pole structure); it should read CONDITIONAL —
the structural support (a bare-d term needs the multiplier difference at a shared pole,
which the quotient separates) is real but is not a theorem quantifying over all charts.
This does not affect the verdict, which needs only the two measured charts + the
parity obstruction.

**A4. Standing residue (unchanged, correctly flagged by the deliverable).** ν′ is
never derived (content-normalization sidesteps it — legitimately, per A1's robustness
item, but T1-ledger's "ν′ ≤ 3" clause still has no derivation on file); the literal
tail-row landing with e-strata remains supplied by R3.1–R3.4 + R4-Shape-1, not by this
computation; and the construction identification (log-level kernel = the pipeline's
operative level-1 object) remains CONDITIONAL — certified by the Δ_stat fingerprint
(re-verified here, including the v₂ = 2ρ+4 law and the germ-dependent square classes)
and the branch/m_s cross-lock (re-verified), but an identification, not a derivation.
It is the weakest surviving step; the D1 one-page L-3 derivation must reproduce the
§2 split and the (H)/(K) laws — with (I) in its CORRECTED form above — before T1-ledger
is marked CLOSED and (CD4) paid.

**A5. Post-audit reconciliation (2026-07-21, resumed session): the Block-E
`FULL(eps=1)@log,g=2` printout is adjudicated a presentation coincidence, not a tower
landing — audit loophole closed.** The primary evaluator's presentation scan prints, at
every center/germ, that the m_s-level even part psi (flat row 2ρ) matches the FULL row
under the "log frame + tilt g = 2" — i.e., the formal y-ANTIDERIVATIVE of psi, read in
the 4z-tilted chart, has exactly the w_j = 2j−v₂(j) full-ledger rows. A1's
renormalization-robustness item covered tilts of the phase row only and did not address
this integration-frame hit; had ∫psi dy been a tower object, the flat landing would
have been frame-ambiguous between the ε = 0 and ε = 1 arms. It is not: by the PROVED
Block-J identities (even(Φ′) = psi = o′; odd(Φ′) = 2c·ψ_log′, i.e. ψ_log′ = phi1/2),
psi is the DERIVATIVE OF THE BRANCH, and its antiderivative within the tower is the
c-integral o(c) = ∫psi(c²)dc (the σ-row branch, §3(K)) — never the y-integral. No
object of the quotient tower (Φ, ψ_log, o, Φ₀, psi, phi1) carries the FULL row in its
own phase presentation; the FULL pattern arises solely because ANY unit-flat derivative
formally y-integrates to the w_j pattern (the same bookkeeping that makes R3.4's rows
integral-of-flat), applied to an object outside the tower. The flat/ε = 0 reading of
§4 therefore stands with the frame ambiguity now explicitly excluded; the residue is
still exactly the §5 CONDITIONAL (which kernel level is the pipeline's operative
phase), unchanged.

**AUDIT BOTTOM LINE: ε = 0 SURVIVES ADVERSARIAL REVIEW** (landing: flat legs-consumed
row = the ε = 0 arm; ε = 1 refuted as measured with the refutation now extended to
v₂(A+A′) ≥ 4 germs; σ-dual confirmed as the branch presentation with the constant now
asserted, not fitted). One display corrected (A2), one overreach downgraded (A3), no
fatal flaw. Dial: NO MOVE — b\* = 30/13 at σ = 7/10, c\* = 2/15 stand. NO PUBLISHING —
vault only. Audit evaluator: `audit_r3eps_refuter.py` (session scratchpad).

## Adversarial audit (D2-numerics) — second pass (2026-07-21, independent refuter)
(Second-pass REFUTER, run under orchestrator instruction to break the derivation AND
re-check the first-pass audit (§A1–A5), which shares a session lineage with the
derivation and therefore cannot be presumed independent. Fresh evaluator:
`refuter2_r3eps_indep.py` (session scratchpad) — no code shared with either prior
script; two computational routes per display; both prior evaluators also re-run this
session and reproduce their claimed outputs verbatim (`r3eps_d2_check.py`: SUMMARY all
PASS incl. the Block-E `FULL(eps=1)@log,g=2` printout at every center;
`audit_r3eps_refuter.py`: (1)(3)(4) CONFIRMED, (2) original-law mismatches exactly on
the five w₂ ≥ 4 germs). Grades fail-closed.)

**SECOND-PASS VERDICT: NOT REFUTED. ε = 0 stands on the flat legs-consumed landing.
No fatal flaw; one coverage gap in the first-pass audit closed by a structural
theorem (B2); one headline phrase downgraded (B3). The weakest step is unchanged and
is now stated in its sharpest form (B4).**

**B1. Independent confirmations (fresh code, extended ranges, hand proofs).**
- **(H) flat law v₂(ψ_log slot_j) = 2ρ+1 [CONFIRMED, range extended]:** 56 germ-runs
  (the 6 originals, 10 fresh — including ρ = 6, 7, s = 40, w₂ = 8, 11, 12 — and 40
  RANDOM germs, ρ ≤ 6, δ, η ≤ 15), 22 centers/germ including random 30-bit t, slots
  extended to j = 1..8; TWO routes (direct log-slot formula vs geometric-series
  expansion of ψ_log′ + termwise integration) agreeing EXACTLY as Fractions at every
  point. Zero exceptions. Hand re-derivation checked: (−1−w) + (−v₂(j)) +
  (2ρ+w+2+v₂(j)) = 2ρ+1, needing only v₂(v) = ρ+1 exactly, w = v₂(s) ≥ 3, and
  v₂(j) < 2ρ+w+2 (so j ≤ 8 is comfortably inside). Structural exception-freeness
  re-verified: v₂(p±) = 2ρ+2 exactly, so y₀ − p± is odd for EVERY torsor center — no
  exceptional-center stratum can exist for (H).
- **(I) A2-corrected law [CONFIRMED on germs neither prior script ran]:** flat
  2ρ+1+w₂ with pair sub-rows flat ρ+1, verified at w₂ = 8 (127,129), w₂ = 11
  (1023,1025), w₂ = 12 (2047,2049), a random w₂ = 4 germ at s = 24, plus ρ = 5, 6, 7
  germs and 25 random germs; the ORIGINAL §3(I) min-law fails on every w₂ ≥ 4 germ
  exactly as §A2 claims. Hand-check of the mechanism: q₀² − q₁² = 2Avs and
  q₂² − q₃² = 2A′vs give pair leads A²v, A′²v at ρ+1; the sum lead (A²−A′²)v =
  −(A+A′)dv at 2ρ+1+w₂; the A-pair-to-A′-pair pole shift is v(2g₀+v) = v(A+A′)/d —
  (A+A′)-borne, confirming why no j-arm ever decouples.
- **(K) σ-row 2ρ+s₂(k)−2k INCLUDING the constant [CONFIRMED, new route]:** k
  extended to 1..8, 31 germ-runs × 8 centers, with the √-series built by NEWTON
  ITERATION on T² = 1+u/y₀ plus series inversion — no binomial-coefficient formula
  anywhere in the route. Zero exceptions. Kummer input v₂(C(−1/2,k)) = s₂(k)−2k and
  the s₂(k−1) = s₂(k)−1+v₂(k) integration shift re-checked by hand.
- **Tower identities [CONFIRMED, hand-derived then swept]:** odd(Φ_log′) = 2c·ψ_log′,
  even(Φ_log′) = R (the 3-pole branch derivative), ψ_log′ = φ₁/2, and
  (y−p₊)(y−p₋) = (y+v²−Ω)² − 4v²y, each re-derived by hand and exact on 36 germs × 25
  random rational points. The A-character's even part cancels identically
  (L(−x) = L(x) on odd units), so ψ_log is the FULL descended phase — the Theorem-M
  slice failure mode is excluded by displayed algebra, confirming §A1.
- **Δ_stat certification upgraded to a FAMILY sweep:** Δ = s²d⁴+4AA′v² (hand-expanded:
  the ±4Avsd² cross terms cancel, 4Av²(A+d) = 4AA′v²) with v₂(Δ) = 2ρ+4, and the
  Vieta ι-defect c₊+c₋ = −2Av/d, verified on 400 RANDOM germs (ρ ≤ 8, δ, η ≤ 127,
  s ≤ 512) — no longer germ-list-bound. The six-run square-class list (7,7,5,1,7,5)
  reproduced exactly.
- **Calibration leg identity re-proved:** ℓ^{[2]} − 16H₂^{[2]} = −2 termwise from
  ℓ − 16H₂ = x − 2x², giving a₂^{full} = 2d + 16·q_loc identically; R3.4/R3.1 rows
  reproduced with fresh formulas.

**B2. First-pass coverage gap CLOSED by a structural fact [NEW].** §A2's corrected
(I)-law was tested only on ρ = 1 germs at w₂ ≥ 4, and the extended germ table has no
high-w₂ germ with ρ ≥ 2 — which looks like a coverage hole. It is not: w₂ = v₂(2A+d)
with A odd, so ρ ≥ 2 (d ≡ 0 mod 4) forces w₂ = 1, and ρ = 1 (d ≡ 2 mod 4) forces
w₂ ≥ 2. **w₂ ≥ 2 ⟺ ρ = 1** (4000-sample sweep + two-line parity proof). The
adversarial family of §A2 is therefore structurally COMPLETE: the germs that do not
exist did not need testing. Recorded here so no future re-audit mistakes it for a gap.

**B3. Downgrade of one headline phrase (wording, not substance).** The derivation
summary's claim that the ε = 0 reading is "frame-ambiguity-free" overstates §A5 by a
hair. What §A5 proves (and this pass re-verified: the exhaustive tilt scan g ∈
[−12,12] × both frames finds NO mapping of the flat row onto any candidate except the
log-frame g = 2 hit, which is exactly the generic antiderivative bookkeeping
w_j = 2j−v₂(j) applied to ANY unit-flat coefficient sequence) is: NO OBJECT OF THE
CERTIFIED TOWER carries the FULL row in its own phase presentation. That is
tower-INTERNAL frame-freeness. If the pipeline's operative level-1 phase were instead
one y-integration above the m_s-level even part — an object OUTSIDE the certified
tower — the identical flat data would read as the FULL row, i.e. ε = 1. So
frame-freeness is CONDITIONAL on the §5 construction identification; §A5's own last
sentence concedes this, and the fingerprint genuinely pins the level (the stationary
equation A·m_s(r) = A′·m_s(r−v) is a DERIVATIVE-level equation clearing to the exact
quadratic with Δ_stat = the NU §2 norm form; an antiderivative-level kernel has a
transcendental stationary equation with no such quadratic clearing). But the
dependence should be stated as sharply as this: **a single tower-level
misidentification flips the ε-verdict, and the Δ_stat fingerprint + branch/m_s
cross-lock is the entire evidence pinning the level.**

**B4. Weakest surviving step (unchanged, sharpened).** The §5 CONDITIONAL: that the
log-level kernel Φ = A·F − A′·F(·−v), F = (1/s)[L − L(·+sd)], F′ = m_s, is the
pipeline's operative level-1 completed pair kernel. Certified (twice-re-verified
fingerprint, family-wide Δ_stat sweep, exact tower cross-lock Φ₀ = Φ_log′), not
derived. Per B3 this conditionality now carries the ε-bit itself, not merely the
bookkeeping. The D1 one-page L-3 derivation must (i) produce the split of §2, (ii)
reproduce (H)/(K) and the CORRECTED (I), and (iii) pin the tower level of the
operative phase — before T1-ledger is marked CLOSED and (CD4) paid.

**B5. Circularity and forcing re-checked [CLEAN].** NU §3(c) is nowhere a premise
(the split is standalone algebra; §3(c) appears only as the statement realized);
ε = 0 is not an input anywhere (all laws asserted-then-measured; the Block-E scan
reports raw hits including the apparently-adverse FULL@log,g=2, which argues against
outcome-forcing); the §4.2 all-charts overreach already downgraded in §A3 stays
downgraded. Dial untouched by this pass: b\* = 30/13 at σ = 7/10, c\* = 2/15 stand.
NO PUBLISHING — vault only.

**SECOND-PASS BOTTOM LINE: the derivation and the first-pass audit SURVIVE. Landing =
flat legs-consumed row (0,0,0,0,0), read as the ε = 0 arm via the PROVED consumption
mechanism; ε = 1 signature refuted-as-measured on every germ family run (now incl.
w₂ ≤ 12, ρ ≤ 7, random germs); σ-row confirmed as the branch presentation. ε = 0,
graded PROVED-numerics + PROVED mechanism, CONDITIONAL on the §5/B4 tower-level
identification.** Evaluator: `refuter2_r3eps_indep.py`, all targets T1–T8 pass.
