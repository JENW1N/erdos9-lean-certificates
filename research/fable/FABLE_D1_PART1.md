# FABLE_D1_PART1 — D1 discharge, Part (i): the ι-parity split as displayed symbolic algebra
(2026-07-21, session b3ba2db7, D1-discharge workflow, Part (i) of the sharpened three-part
spec of FABLE_R3EPS_VERDICT §5. Sources read in full: MATH_NOTES §104 and §87,
FABLE_R3EPS_VERDICT, FABLE_R3EPS_D2 (incl. both appended adversarial audits),
FABLE_R3_LEDGER (§0–§6), FABLE_NU_MULTIPLICITY (§2, §3(c), §4), CROSS_D_K4_FULL_BOX
(Thm 1, (6.17)), AGENT2_CROSSD_POSTNIKOV ((1.1)–(1.13)), FABLE_CUSP_F1 §2. Grades
fail-closed: PROVED / PROVED-numerics / CONDITIONAL / GAP / REFUTED.)

## Scope and rules of engagement (fail-closed)

This file is **Part (i) only**: reproduce the D2 §1–§2 construction as a **fully symbolic
derivation** — the ι-orbit chart, the level-1 completed pair kernel, and the proof that the
A-character part of that kernel is **entirely ι-odd**, hence that the descended phase on the
y-torsor is a **d-term-free, equal-weight, single-character** log pair (FABLE_NU §3(c)'s
"the ι-quotient consumes the quadratic leg", as displayed algebra). Every step is derived
from the pipeline's own displays (CROSS_D Thm 1; AGENT2 (1.1)–(1.13)); **no numerics are
used as evidence anywhere** (D2's exact sweeps exist and are BANKED; where a display below
upgrades a D2 item previously certified only numerically, that is noted).

What this file does **NOT** do: it does not reproduce the row laws (H)/(K)/corrected (I)
(Part (ii)); it does not pin the tower level of the pipeline's operative level-1 phase
(Part (iii) — the B4 identification that carries the ε-bit); it does not move the ε grade
(ε = 0 remains CONDITIONAL exactly per the VERDICT); it does not touch the dial. If any
step below had landed ε = 1 material it would be flagged loudly, not absorbed; none did.

## 0. Standing data and notation

Per germ (resonant stratum, R3_LEDGER §1 standing data): A, A′ odd; d := A′ − A = 2^ρ δ
(δ odd, ρ ≥ 1); shift v = 2^{ρ+1} η (η odd, so v₂(v) = ρ + 1 exactly); s with
w := v₂(s) ≥ 3 (s ∈ 8ℤ₂; s need not be a 2-power). Derived quantities:

    B := a + sd,   h := sd/2,   Ω := h²,   c := a + sd/2 = (a + B)/2,   y := c².

Valuations used throughout: v₂(h) = w + ρ − 1 ≥ ρ + 2; v₂(Ω) = 2w + 2ρ − 2 ≥ 2ρ + 4.

**Notation clash, resolved:** AGENT2 (1.1) writes u = a^{−1}, v = B^{−1}, p = (u+v)/2.
The letter v is reserved here for the germ shift; AGENT2's second reciprocal is renamed

    u := a^{−1},   ū := B^{−1},   p := (u + ū)/2,   m := (u − ū)/s  = m_s(a,d),

the last identity being AGENT2's boxed (1.2). The involution is ι(a) := −sd − a
(CROSS_D/NU form; it acts on a alone and fixes the germ data A, A′, d, v, s).

## 1. The ι-orbit chart, derived from the pipeline's own displays

### 1.1 The involution in the pipeline's own coordinates [PROVED]

ι(a) = −sd − a gives B∘ι = ι(a) + sd = −a, hence

    u∘ι = (−B)^{−1} = −ū,     ū∘ι = (−a)^{−1} = −u.

Therefore, in AGENT2's unramified jet coordinates (1.1)–(1.4):

    m∘ι = ((u∘ι) − (ū∘ι))/s = (u − ū)/s = m        (m is ι-invariant),
    p∘ι = ((u∘ι) + (ū∘ι))/2 = −(u + ū)/2 = −p      (p is ι-anti-invariant),

and in CROSS_D Thm 1's value/slope chart, using AGENT2 (1.8) q_s = −mp:

    q_s∘ι = −m·(−p) = −q_s,     d∘ι = m/((u∘ι)(ū∘ι)) = m/(uū) = d   (AGENT2 (1.12)).

**In both of the pipeline's own coordinate systems — (m, p) of AGENT2 (1.4) and (m, q_s)
of CROSS_D Thm 1/(1.9) — the involution is exactly the sign flip of the second coordinate,
the first held fixed.** The ι-quotient of the pipeline's chart is therefore the quotient by
the sign of the second jet coordinate; the invariants are (m, p²) (equivalently (m, q_s²)).

### 1.2 The midpoint chart and the fractional-linear presentation [PROVED]

c = a + sd/2 is odd (v₂(sd/2) = w + ρ − 1 ≥ 3), and

    c∘ι = −sd − a + sd/2 = −(a + sd/2) = −c,

so ι: c ↦ −c, free on odd units (c = −c is impossible for c odd). Moreover

    aB = (c − h)(c + h) = c² − h² = y − Ω,

whence the CROSS_D Thm 1 object m_s is fractional-linear in y:

    m_s(a,d) = d/(aB) = d/(y − Ω),          i.e.   y = Ω + d/m.

The chart coordinate y is expressible from the pipeline's own invariants (§1.1): since
p = (a+B)/(2aB) = c/(y − Ω) and m = d/(y − Ω),

    p/m = c/d,     hence     y = c² = d²·(p/m)².

So the y-torsor is exactly the invariant chart of the ι-action of §1.1 — nothing about it
is imported from outside the pipeline's displays.

### 1.3 The square map is the ι-orbit quotient (2:1 bookkeeping) [PROVED]

**Over ℤ₂:** on odd units, c ↦ c² has fibers exactly {c, −c} (x² = y² in the domain ℤ₂
forces x = ±y), i.e. exactly the ι-orbits; the image is 1 + 8ℤ₂ (odd squares are ≡ 1 mod
8; conversely every 1 + 8t is a unit square by Hensel). The quotient map sq: c ↦ y is
2-to-1 onto the y-torsor 1 + 8ℤ₂.

**At finite level (the CROSS_D (6.17) argument, transported to the full odd torsor):** for
odd x, y and n ≥ 3, (x−y) + (x+y) = 2x has v₂ = 1, so min(v₂(x−y), v₂(x+y)) = 1 exactly;
hence

    x² ≡ y² (mod 2^n)   ⟺   v₂(x−y) + v₂(x+y) ≥ n   ⟺   x ≡ ±y (mod 2^{n−1}).

So mod Q = 2^n the fibers of squaring on odds are {±y, ±(y + Q/2)} — size 4, two ι-orbits
with the two lifts separated by exactly Q/2 — precisely CROSS_D (6.17)'s two-to-one law
("each image has exactly the two lifts separated by Q/2"), here on the full odd torsor.
All identities proved below are exact in ℤ₂, hence hold verbatim mod every 2^n; no
finite-level bookkeeping is deferred.

### 1.4 The 2-adic logarithm on odd units and its two load-bearing properties [PROVED]

Define L: ℤ₂^× → ℤ₂ by L(x) := ½·log(x²), log the usual series on 1 + 8ℤ₂ (convergent:
v₂(t^j/j) ≥ 3j − log₂ j → ∞ for v₂(t) ≥ 3). Then:

(i) **Homomorphism:** L(xy) = ½ log(x²y²) = L(x) + L(y) (all squares lie in 1 + 8ℤ₂).
(ii) **Parity blindness:** L(−x) = L(x), since (−x)² = x². In particular L(−1) = 0.
(iii) **Extension property:** L = log on 1 + 4ℤ₂ (there log converges and log(x²) = 2 log x).
(iv) **Uniqueness/forcedness:** ℤ₂^× = {±1} × (1 + 4ℤ₂), and ANY homomorphism
     L̃: ℤ₂^× → (ℤ₂, +) kills the torsion factor (2L̃(−1) = L̃(1) = 0 and ℤ₂ is
     torsion-free), so L is the UNIQUE homomorphic extension of log, and property (ii)
     holds for every possible normalization. **The parity split below is therefore
     normalization-independent: no branch choice of the log can perturb it.**
(v) **Derivative:** L′(x) = 1/x on ℤ₂^× (from L(x(1+ε)) = L(x) + log(1+ε) for
     v₂(ε) ≥ 3, by (i), (iii)).

(The corpus's Postnikov germ ℓ(x) is the L(1+4x)-genre chart of the same object; only
(i), (ii), (v) are load-bearing below.)

### 1.5 The level-1 completed pair kernel, from the pipeline's construction [PROVED]

AGENT2's boxed first-jet display (1.2), m_s = (u − ū)/s, exhibits m_s as the s-normalized
difference of reciprocals at the two-point structure (a, B = a + sd):

    m_s(a,d) = (1/s)[L′(a) − L′(a + sd)].

Its L-antiderivative with the same two-point structure and weights ±1/s is

    F(a) := (1/s)[L(a) − L(a + sd)],       F′(a) = (1/s)[1/a − 1/B] = (B−a)/(saB)
                                                  = sd/(saB) = d/(aB) = m_s(a,d),

i.e. **F′ = m_s exactly.** The level-1 completed pair kernel applies the germ multipliers
(A, −A′) at shift v — the same pair structure as the model chart's phase
A·G(x₀) − A′·G(x₀ − v) (R3_LEDGER §1) — at the two candidate tower levels:

    (log level)   Φ(a)  := A·F(a) − A′·F(a − v);
    (m_s level)   Φ₀(a) := A·m_s(a,d) − A′·m_s(a − v,d),      and   Φ′ = Φ₀

(the second identity by F′ = m_s termwise: the two levels are one tower, one derivative
apart).

**Fail-closed caveat (load-bearing, deliberately repeated):** which of these levels is the
pipeline's OPERATIVE level-1 phase is exactly the B4 tower-level identification — Part
(iii)'s deliverable, NOT this file's. Everything below is proved for the constructed
objects Φ, Φ₀ as displayed; §2.4's scholium shows precisely how the parity assignments
flip between the two levels, which is WHY Part (iii) carries the ε-bit.

### 1.6 The stationary quadratic, its discriminant, and the Vieta defect — now symbolic
[PROVED; upgrades D2 §1's 80-random-point identity checks to displayed algebra]

Setting the derivative kernel to zero, with m_s(r,d) = d/(r(r+sd)):

    Φ′(r) = A·m_s(r,d) − A′·m_s(r−v,d)
          = d·[A(r−v)(r−v+sd) − A′·r(r+sd)] / [r(r+sd)(r−v)(r−v+sd)].

Expanding the bracket (using A − A′ = −d and Asd(r−v) − A′sdr = −sd·d·r − Asdv):

    A(r−v)(r−v+sd) − A′r(r+sd)
      = (A−A′)r² − 2Avr + Av² + sd(Ar − Av − A′r)
      = −d·r² − (sd² + 2Av)·r + Av(v − sd)  =: quad(r),

so Φ′(r) = d·quad(r)/[r(r+sd)(r−v)(r−v+sd)] identically — the clearing of the stationary
equation to an exact quadratic is a two-line polynomial identity, not a numerical fact.
The discriminant of d·r² + (sd²+2Av)r − Av(v−sd) = 0:

    Δ = (sd² + 2Av)² + 4dAv(v − sd)
      = s²d⁴ + 4Avsd² + 4A²v² + 4Adv² − 4Avsd²
      = s²d⁴ + 4Av²(A + d)
      = s²d⁴ + 4AA′v²,

the ±4Avsd² cross terms cancelling identically and A + d = A′. This is FABLE_NU §2's
anisotropic norm form (dλ)² + 4AA′v² with the twist slot filled by λ = sd — **the
derivative-level stationary equation clears to the exact Δ_stat quadratic, symbolically.**
Valuation (below-cap law on this stratum): v₂(4AA′v²) = 2 + 2(ρ+1) = 2ρ+4, while
v₂(s²d⁴) = 2w + 4ρ = (2ρ+4) + (2w + 2ρ − 4) with 2w + 2ρ − 4 ≥ 4 > 0, so

    v₂(Δ) = 2ρ + 4   exactly.

Vieta (no square root taken anywhere): r₊ + r₋ = −(sd² + 2Av)/d = −sd − 2Av/d, hence in
the midpoint chart c = r + sd/2:

    c₊ + c₋ = −2Av/d,       v₂(c₊ + c₋) = 1 + (ρ+1) − ρ = 2:

the stationary pair is ι-conjugate only up to the rational defect −2Av/d, removed exactly
by the recentering g₀ := Av/d (c′ = c + g₀ gives c′₊ + c′₋ = 0). Role of this subsection:
it records, symbolically, the DERIVATIVE-level half of the stationary fingerprint
dichotomy that Part (iii) must turn into the level identification; Part (i) claims nothing
further from it.

## 2. The parity split — the theorem, fully displayed

### 2.1 Theorem (four-log presentation and exact ι-parity split) [PROVED]

Substituting a = c − h, B = c + h, a − v = c − (v+h), a − v + sd = c − (v−h) into §1.5's
log-level kernel gives the four-log presentation in the c-chart (positions h, −h, v+h,
v−h with multipliers A/s, −A/s, −A′/s, +A′/s):

    Φ = (A/s)[L(c−h) − L(c+h)] − (A′/s)[L(c−(v+h)) − L(c−(v−h))],

all four arguments odd units (they are a, B, a−v, B−v; v is even). Write E, O for the
even/odd projections Ef(c) = ½[f(c) + f(−c)], Of(c) = ½[f(c) − f(−c)]. Then:

**(a) The A-character is entirely ι-odd.** With T_A(c) := (A/s)[L(c−h) − L(c+h)]:

    T_A(−c) = (A/s)[L(−c−h) − L(−c+h)]
            = (A/s)[L(c+h) − L(c−h)]          (L(−x) = L(x), §1.4(ii))
            = −T_A(c),

so E T_A ≡ 0 IDENTICALLY and the whole first character lies in the odd (branch) sector.
Mechanism, displayed: the A-character's pole pair {h, −h} is a single ι-orbit (antipodal)
carrying antisymmetric weights (+A/s, −A/s); an ι-stable pole set with antisymmetric
weights is purely odd. (This also excludes the Theorem-M slice failure mode by algebra:
the A-character contributes literally zero to the even sector, so the descended phase
computed below is the FULL even part, not a slice.)

**(b) The A′-character splits, and its even part descends.** With
T_{A′}(c) := −(A′/s)[L(c−(v+h)) − L(c−(v−h))], using L(c−q) + L(−c−q) =
L((c−q)(−c−q)) = L(−(c²−q²)) = L(y − q²) (homomorphism §1.4(i) + L(−1) = 0, §1.4(ii)):

    E T_{A′} = −(A′/2s)[L(y − p₊) − L(y − p₋)]  =:  ψ_log(y),      p± := (v ± h)²,

and, using L(x) − L(y) = L(x/y) and L(−x) = L(x) again,

    O T_{A′} = −(A′/2s)·L( ((c−h)² − v²) / ((c+h)² − v²) )

(the pairings (c−v−h)(c+v−h) = (c−h)²−v² and (c+v+h)(c−v+h) = (c+h)²−v²). Hence the
exact decomposition of the kernel into branch + descended phase:

    Φ(a) = o(c) + ψ_log(c²),
    o(c) := (A/s)·L((c−h)/(c+h)) − (A′/2s)·L(((c−h)²−v²)/((c+h)²−v²)),

with EΦ = ψ_log∘sq and OΦ = o. All log arguments in ψ_log are odd units on the whole
torsor: v₂(v ± h) = ρ+1 exactly (v₂(h) = w+ρ−1 > ρ+1 since w ≥ 3), so v₂(p±) = 2ρ+2 ≥ 4
and y − p± is odd for EVERY y ∈ 1 + 8ℤ₂ — no exceptional centers exist. The branch o is a
log of Möbius ratios in c = √y — verbatim the LEMMA_62S §7.2(b) class ("square roots of
degree-1 arguments"); its σ-genre row structure is Part (ii)'s (K), not owed here. ∎

**Orbit bookkeeping of the split (why the ½ appears):** the A-character's poles {h, −h}
form ONE ι-orbit with antisymmetric weights ⟹ purely odd. The A′-character's poles
{v+h, v−h} are ι-FREE (their partners −v−h, −v+h complete two distinct orbits); each
ι-orbit {±(v±h)} descends to the single pole p± = (v±h)² of the y-torsor, the two lifts
sharing the descended pole — which is exactly the halving A′/s ↦ A′/2s. Both descended
weights arise from the SAME multiplier A′ by the SAME halving: equal weights are forced
by the orbit structure, not arranged.

### 2.2 Corollary (equal-weight single-character pair; the leg part vanishes identically)
[PROVED]

For a general two-log pair kernel on the torsor, M₊·L(y−p₊) − M₋·L(y−p₋), the exact
decomposition into leg part + divided-difference part is

    M₊·L(y−p₊) − M₋·L(y−p₋) = (M₊ − M₋)·L(y−p₊)  +  M₋·[L(y−p₊) − L(y−p₋)]:

every multiplier-difference-borne ("leg") term rides the first summand; the second is a
pure same-multiplier difference over the pole gap. The descended phase ψ_log has
M₊ = M₋ = A′/2s (Thm 2.1(b)), so its leg part is IDENTICALLY ZERO, and

    p₊ − p₋ = (v+h)² − (v−h)² = 4vh = 2svd,       v₂(p₊ − p₋) = 2ρ + w + 2.

Contrast with the model chart (R3_LEDGER §1), where the per-ball coefficients are

    a_j = A·G^{[j]}(x₀) − A′·G^{[j]}(x₀−v) = −d·G^{[j]}(x₀−v) + A·[G^{[j]}(x₀) − G^{[j]}(x₀−v)]:

there the multiplier difference A − A′ = −d is nonzero and generates every bare-d leg —
in particular R3.4's exact leg identity a₂^{full} = 2d + 16·q_loc, whose 2d is the ε = 1
candidate. On the ι-quotient the multiplier difference of the descended phase is ZERO by
Thm 2.1: **the leg-generating structure is confined to the ι-odd (branch) sector, and the
descended phase is an equal-weight, single-character (A′ only) log pair.**

### 2.3 Theorem (d-term-freeness at every Taylor slot, exact factorization) [PROVED]

Fix any center y₀ ∈ 1 + 8ℤ₂ and set u± := (y₀ − p±)^{−1} (odd units, §2.1 — no
exceptional centers). Expanding ψ_log(y₀ + z) by L((y₀−p±)(1 + z·u±)) = const +
log(1 + z·u±) (§1.4(i)) and log(1+t) = Σ_{j≥1} (−1)^{j+1} t^j/j:

    slot_j := [z^j] ψ_log(y₀ + z) = −(A′/2s)·((−1)^{j+1}/j)·(u₊^j − u₋^j),   j ≥ 1.

Since u₊ − u₋ = (p₊ − p₋)·u₊u₋ = 2svd·u₊u₋ and u₊^j − u₋^j = (u₊ − u₋)·Σ_j with
Σ_j := Σ_{i=0}^{j−1} u₊^i u₋^{j−1−i} ∈ ℤ₂:

    j·slot_j = (−1)^j·(A′/2s)·2svd·u₊u₋·Σ_j = (−1)^j·A′·v·d·u₊u₋·Σ_j.

Consequences, all exact:

(a) **No bare d at any slot.** In slot_j the gap parameter d occurs ONLY in the
    combination v·d (shift-borne — the divided-difference genre of R3.2's A-term), and
    inside u± only through p± = v² ± svd + s²d²/4, i.e. always s- or v-multiplied. A
    model-chart leg term is d·(odd unit) with no v factor (Cor 2.2); no such term exists
    in any slot of the descended phase. In particular NO term 2d·z² (nor d·z) survives
    the quotient at the log level: the w₂-leg (and w₁-leg) CANNOT survive descent.

(b) **Depth floor.** v₂(slot_j) ≥ v₂(A′vd) − v₂(j) = 2ρ + 1 − v₂(j), every center.

(c) **Remark (the (H) law in one line — full reproduction owed to Part (ii), displayed
    here only because it is immediate from the factorization).** u₊ ≡ u₋ mod 2^{2ρ+w+2}
    gives Σ_j ≡ j·u₊^{j−1} mod 2^{2ρ+w+2}, so v₂(Σ_j) = v₂(j) whenever
    v₂(j) < 2ρ+w+2, and then v₂(slot_j) = 2ρ + 1 exactly — FLAT, j-independent, every
    center: the legs-consumed row, sitting ρ digits BELOW nothing and carrying no
    quadratic dominance, versus the model's bare-leg row v₂(a₂^{full}) = ρ+1. The leg
    scale is structurally absent from the descended phase.

### 2.4 Theorem (derivative-level identities; the two-level cross-lock; the parity flip)
[PROVED; upgrades D2 §2's 60-point rational sweeps to displayed algebra]

(1) **Chain identities.** From EΦ = ψ_log∘sq and OΦ = o, differentiating in a (= in c):

    O(Φ₀) = O(Φ′) = (EΦ)′ = 2c·ψ_log′(c²),        ψ_log′(y) = −(A′/2s)[1/(y−p₊) − 1/(y−p₋)];
    E(Φ₀) = E(Φ′) = (OΦ)′ = o′(c).

(2) **The branch derivative in closed 3-pole form.** Differentiating o termwise:

    o′(c) = (A/s)[1/(c−h) − 1/(c+h)] − (A′/2s)[2(c−h)/((c−h)²−v²) − 2(c+h)/((c+h)²−v²)].

First bracket: (A/s)·2h/(y−Ω) = Ad/(y−Ω) (2h = sd). Second bracket, by
(c∓h)/((c∓h)²−v²) = ½[1/(c∓h−v) + 1/(c∓h+v)] and regrouping into even combinations
1/(c−q) − 1/(c+q) = 2q/(y−q²) with q = v+h and q = v−h:

    o′(c) = Ad/(y−Ω) − (A′/s)·(v+h)/(y−p₊) + (A′/s)·(v−h)/(y−p₋),

an even function of c, with residues Ad, −A′(2v+sd)/(2s), +A′(2v−sd)/(2s) — exactly the
three-pole object D2 measured as the m_s-level even part.

(3) **Cross-lock, verified from the OTHER level independently.** Compute the parities of
Φ₀ directly from its own c-chart form Φ₀ = Ad/(y−Ω) − A′d/((c−v)²−h²): the A-term is
already even; partial-fractioning the A′-term via 1/((c−(v+h))(c−(v−h))) =
(1/(2h))[1/(c−(v+h)) − 1/(c−(v−h))] and taking parities (even part of 1/(c−q) is
q/(y−q²), odd part is c/(y−q²), and A′d/(2h) = A′/s):

    E(Φ₀) = Ad/(y−Ω) − (A′/s)(v+h)/(y−p₊) + (A′/s)(v−h)/(y−p₋)  = o′(c),
    O(Φ₀) = −(A′/s)·c·[1/(y−p₊) − 1/(y−p₋)] = 2c·ψ_log′(c²).

Both routes agree identically: **the m_s-level even part IS the branch derivative, and
the m_s-level odd part IS the descended phase's derivative — the two construction levels
cross-lock as displayed algebra** (D2's Block-J identities, now symbolic).

(4) **Scholium (the parity flip — why Part (iii) carries the ε-bit).** At the log level
the A-character is entirely ι-ODD (Thm 2.1(a)). One derivative down, the A-character term
A·m_s(a,d) = Ad/(y−Ω) is entirely ι-EVEN and carries a BARE d as its residue.
Differentiation exchanges the sectors (derivative of even is odd and conversely), so
"which sector is the descended phase" and "is the descended phase d-term-free" are
statements ABOUT A TOWER LEVEL, not about the tower as a whole: both are proved here for
the log-level kernel, and both invert in exactly the mirrored way at the m_s level. This
file fixes the object by construction (§1.5); identifying THAT level as the pipeline's
operative level-1 phase is the B4 identification (Part (iii)) — one misidentification
flips the same flat data to the ε = 1 reading (VERDICT §1, B3/B4). Recorded so Part (i)
cannot be over-consumed.

### 2.5 Theorem (completion twists are ι-odd modulo constants) [PROVED]

The completion twists of FABLE_CUSP_F1 §2 enter as additive characters e_N(ξ·a) with
integer frequencies ξ (range-vs-modulus incompleteness; the completion coefficients c_ξ
are geometric sums, the twist phase is the LINEAR form ξ·a). In the c-chart:

    ξ·a = ξ·c − ξ·h,      E(ξ·a) = −ξh (a constant),      O(ξ·a) = ξ·c.

A constant phase is y₀- and z-independent: it contributes a global unimodular factor per
ball and NO Taylor slot j ≥ 1 of any phase. Hence every completion twist is ι-odd modulo
constants: **twists renormalize into the branch sector, never into ψ_log** — the descended
phase cannot re-acquire a leg through completion. (Upgrades D2 §1's one-line assertion to
a display. Fail-closed boundary: this covers the CUSP_F1 §2 twist class — linear phases
ξ·a; any completion frame whose weights carried a nonconstant even-in-c phase component
would need its own parity audit; none such exists in the cited construction.)

### 2.6 Corollary (NU §3(c) as displayed algebra — and its exact limits) [PROVED, with
the conditional stated]

FABLE_NU §3(c) asserts: "the ι-quotient consumes the quadratic leg … the /2^{ν′}
renormalization pushes the surviving phase onto the higher legs of the Postnikov log."
The displayed content now on file, symbolically:

(a) the leg-generating multiplier-difference structure is confined to the ι-odd branch
    sector — the A-character is entirely ι-odd (Thm 2.1(a));
(b) the descended phase on the y-torsor is an equal-weight, single-character log pair
    (Thm 2.1(b), Cor 2.2), d-term-free at every Taylor slot in the exact shift-borne
    sense of Thm 2.3(a) — in particular the w₂-leg pair term 2d·z² does NOT survive
    descent at the log level;
(c) completion twists cannot re-import a leg into the descended phase (Thm 2.5).

**Exact limits (fail-closed):** nothing here identifies the log level as the pipeline's
operative level-1 phase — that is Part (iii)/B4, and by §2.4(4) it carries the ε-bit; the
ε grade therefore remains **ε = 0, CONDITIONAL**, exactly as adjudicated (VERDICT §1).
No all-charts claim is made (the A3 overreach of the D2 audit stays downgraded): every
claim above is a display in the two constructed charts. No row law beyond the one-line
remark 2.3(c) is claimed (Part (ii) owes (H)/(K)/corrected (I) in full).

## 3. Fail-closed ledger

- **PROVED (this file, all symbolic — no numerics as evidence anywhere):**
  §1.1 (ι = second-coordinate sign flip in BOTH pipeline charts, AGENT2 (1.4) and CROSS_D
  Thm 1); §1.2 (midpoint chart, m_s = d/(y−Ω), y = d²(p/m)² from the pipeline's own
  invariants); §1.3 (square map = ι-orbit quotient, ℤ₂ and finite level, the (6.17)
  mechanism); §1.4 (unique homomorphic log; parity blindness FORCED for every
  normalization); §1.5 (F′ = m_s; Φ′ = Φ₀); §1.6 (stationary clearing to quad(r),
  Δ = s²d⁴ + 4AA′v² = NU §2's norm form at λ = sd, v₂(Δ) = 2ρ+4, Vieta defect
  c₊+c₋ = −2Av/d, recentering g₀ = Av/d); Thm 2.1 (the parity split: A-character entirely
  ι-odd; ψ_log = −(A′/2s)[L(y−p₊) − L(y−p₋)]; branch closed form; no exceptional
  centers); Cor 2.2 (equal-weight single-character; leg part ≡ 0; p₊−p₋ = 2svd);
  Thm 2.3 (exact slot factorization j·slot_j = ±A′vd·u₊u₋·Σ_j; no bare d at any slot;
  depth floor); Thm 2.4 (chain identities, 3-pole branch derivative, two-level
  cross-lock, parity-flip scholium); Thm 2.5 (twists ι-odd mod constants); Cor 2.6.
- **Upgrades of previously PROVED-numerics displays** (D2 §1–§2 and audits; their exact
  sweeps stay BANKED as corroboration, no longer load-bearing for these items): the
  stationary clearing + Δ_stat identity (was 80 random points/germ); the partial-fraction
  and cross-lock identities even(Φ₀) = o′, odd(Φ₀) = 2c·ψ_log′ (was 60 points/germ,
  then 25×36 in refuter2); the residue triple of o′; the twist ι-oddness assertion.
- **NOT claimed / owed elsewhere:** the (H)/(K)/corrected-(I) row laws in full
  (Part (ii); only the one-line 2.3(c) remark is displayed here); the tower-level
  identification (Part (iii)/B4 — the sole carrier of the ε-bit); ν′ (underived, as the
  VERDICT records); the completed-sum antipodal vanishing (BANKED PROVED-numerics,
  untouched); any consequence-chain motion (T1-ledger stays OPEN; no transport, no gate
  (ii), no (CD4)).
- **ε-bit status after this file: UNCHANGED — ε = 0, CONDITIONAL** on the B4
  identification. This file supplies Part (i) of the discharge spec; it neither can nor
  does close the conditional by itself. No ε = 1 material was encountered at any step
  (had any been, it would be flagged against the triple-confirmed tied wall, per the
  standing instruction).
- **Weakest step of this file:** the twist-class boundary in Thm 2.5 — the ι-oddness of
  completion twists is proved for the CUSP_F1 §2 class (linear phases ξ·a), which is the
  only completion structure the cited construction exhibits; a completion frame with a
  nonconstant even-in-c weight phase would fall outside the display and need its own
  audit. Second-weakest: §1.5's provenance reading of AGENT2 (1.2) motivates but does
  not identify the log level — deliberately so; the identification is Part (iii)'s and
  any stronger reading here would be the §94 fingerprint-as-identification error.
- **Dial: NO MOVE — b\* = 30/13 at σ = 7/10, c\* = 2/15 stand. NO PUBLISHING — vault
  only.**

Interface: Part (ii) should consume §2.3's factorization (its (H) one-liner is remark
2.3(c)) and §2.4's cross-lock (its (K) constant lives on the branch object o); Part (iii)
should consume §1.6 (derivative-level stationary clearing, symbolic) and §2.4(4) (the
parity flip that makes the level identification the exact carrier of the ε-bit).

(Hygiene, not evidence: every displayed identity of §1.6, §2.3, §2.4 was re-checked in
exact Fraction arithmetic on 6 germs incl. a w₂ = 5, s = 24 non-2-power germ —
`d1_part1_sanity.py`, session scratchpad
/private/tmp/claude-501/-Users-john-arc/b3ba2db7-c59e-4af1-861e-81f8e4888f7c/scratchpad/,
all pass. The file's proofs stand on the symbols alone.)
