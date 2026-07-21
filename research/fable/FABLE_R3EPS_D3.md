# FABLE_R3EPS_D3 — the ε-bit, route D3: the no-double-spend mechanism as a chart derivation
(2026-07-21, session b3ba2db7, R3ε strike, route D3 of the ε-workflow. Target: FABLE_R3_LEDGER
§5(1) / FABLE_RSTRIKE_VERDICT Stage α item R3ε. Sources read in full: FABLE_R3_LEDGER,
FABLE_RSTRIKE_VERDICT, CROSS_D_K4_FULL_BOX (Thm 1, (6.17)), AGENT2_CROSSD_POSTNIKOV
((1.1)–(1.13), (3.1), (5.2)), FABLE_NU_MULTIPLICITY (§2, §3(c), §4), LEMMA_62S (§0–§4, L-3),
FABLE_T1TWIST_P1 §0, FABLE_CUSP_F1 §1a, FABLE_TIED_VERDICT. Consumed as PROVED: R3.1–R3.4,
the a₂^{full} = 2d + 16·q_loc leg identity, NU §2's exact law v₂(det B) = 1 + v₂(v) (below
cap) with det B ~ √Δ_stat, (GL1)–(GL2), CROSS_D (6.17). Numerics: fresh exact-Fraction
evaluator `r3eps_d3_check.py` (session scratchpad): 20 germs × 10 centers, **9,940 exact
checks, 0 failures** — every identity and every exact valuation below verified. Grades
fail-closed: PROVED / PROVED-numerics / CONDITIONAL / GAP / REFUTED. NO PUBLISHING — vault
only. Dial does not move on anything in this file.)

## Headline

**ε = 0, now DERIVED at chart level — the no-double-spend argument of FABLE_NU §3(c) is a
theorem, not a consistency lock.** The mechanism is a two-line polarization identity plus the
(6.17) fold: the full-chart pair phase splits EXACTLY into an ι-even leg −(d/8)·log(Y − W²)
(a function of Y = C² alone) and an ι-odd leg (Σ/8)·log((C+W)/(C−W)), with the ENTIRE R3.4
ledger — including both shallow legs — carried by the ι-even part, the ι-odd part sitting
≥ 3 digits deeper at every row. On the quotient torsor the w₂-leg pair term 2d·z² is NOT
curvature: its shallow (ρ+1) content is exactly the fold-Jacobian shadow of the k = 1 leg
(one y-linear form, coefficient −dC₀/u, consumed once by twist selection), and the only
intrinsic quadratic energy on the quotient sits at depth ρ+2 = 1 + v₂(v) = v₂(det B) =
v₂(√Δ_stat) — the very factor the ν = 1 criterion already spends (NU §2). One energy, one
spend. The surviving effective per-ball quadratic after the quotient + /2^{ν′}
renormalization is a₂^{full} − 2d = 16·q_loc exactly: **landing row =
(ξ_loc-law, q_loc-law, 0, 0, +4)+ρ — the tail chart, the middle row of R3 §4.** The σ-dual
is excluded by a second, independent mechanism (the σ-genre object IS present — as the
quotient amplitude phase on the section C = √Y — but its rows never lead). T1-LEDGER:
the ε-arm CLOSES (chart level; pipeline attachment rides on the already-CLOSED R4 Shape-1).
Dial: NO MOVE — b* = 30/13 at σ = 7/10, c* = 2/15 stand.

## 0. Standing data and normalization

A, A′ odd; d = A′ − A = 2^ρδ (δ odd, ρ ≥ 1); v = 2^{ρ+1}η (η odd) — the resonant stratum.
Full character chart: Φ(x) = A·ℓ(x) − A′·ℓ(x−v) + ξx, ℓ = (1/4)log(1+4x) the dyadic
Postnikov log (ℓ^{[j]}(c) = (−1)^{j+1}4^{j−1}/(j(1+4c)^j), v₂ = 2(j−1) − v₂(j); P1 §0).
Chart variables:

    X := 1+4x,   C := X − 2v = 1 + 4x − 2v  (odd, EVERY center, all e = v₂(x₀)),
    W := 2v  (v₂(W) = ρ+2),   Y := C²,   u := Y₀ − W² = X₀(X₀ − 4v)  (odd unit).

ι-orbit chart of CROSS_D Thm 1 / R3_LEDGER §5(1): C is the model avatar of c = a + sd/2
(midpoint coordinate; ι: C ↦ −C; the hyperbola denominator a(a+sd) = c² − (sd/2)² becomes
X(X−4v) = C² − W² = Y − W², fractional-linear in Y). Per-ball z-chart: x = x₀ + z, so
C = C₀ + 4z. All statements below are uniform in the center x₀ (C₀ is odd for every e —
the e-stratification enters only through q_loc, exactly as R3.2 says).

## 1. Lemma D3.1 (polarization split — the exact ι-parity decomposition) [PROVED]

With Σ := A + A′ (so Σ − d = 2A, Σ + d = 2A′):

    Φ_untw(x) = A·ℓ(x) − A′·ℓ(x−v) = φ_d(x) + φ_Σ(x),
    φ_d := −(d/2)[ℓ(x) + ℓ(x−v)] = −(d/8)·log(Y − W²)      — ι-EVEN: a function of Y = C²,
    φ_Σ := +(Σ/2)[ℓ(x) − ℓ(x−v)] = +(Σ/8)·log((C+W)/(C−W)) — ι-ODD: flips sign under C ↦ −C.

*Proof.* A·P − A′·Q = −(d/2)(P+Q) + (Σ/2)(P−Q) is the polarization identity; and
4[ℓ(x)+ℓ(x−v)] = log X + log(X−4v) = log((C+W)(C−W)) = log(Y−W²), even in C;
4[ℓ(x)−ℓ(x−v)] = log((C+W)/(C−W)), odd in C. Both legs are 2-adically integral:
v₂(d/2) = ρ−1 ≥ 0, v₂(Σ/2) ≥ 0, ℓ ∈ ℤ₂[[x]]. ∎

Parity of Σ [PROVED]: Σ = 2A + d, so v₂(Σ) = 1 exactly for ρ ≥ 2, and v₂(Σ) ≥ 2 for ρ = 1
(A + δ even). Verified on all 20 germs.

Derivative form (verified exactly, 40 random points): Φ′_untw = −[dC + vΣ·2]/(Y − W²) —
the d-content rides the ι-even (C-odd-numerator) term, the Σ-content the ι-even-denominator
shift term; both denominators are the hyperbola. This is NU §3(c)'s "m′ ↔ x²; the first
renormalization linearizes to the hyperbola" made literal: φ_d is a single log of an
argument LINEAR in Y — a Möbius-derivative (J₂/Kloosterman-class) phase on the quotient.

## 2. Theorem D3.2 (row attribution: the whole ledger is ι-even) [PROVED]

Per-ball z-rows of the two legs at any center (D_k := −(d/2)[ℓ^{[k]}(x₀) + ℓ^{[k]}(x₀−v)],
S_k := (Σ/2)[ℓ^{[k]}(x₀) − ℓ^{[k]}(x₀−v)], so a_k^{full} = D_k + S_k):

    v₂(D_k) = ρ + 2(k−1) − v₂(k)    EXACTLY, every k ≥ 1, every center;
    v₂(S_k) = ρ + v₂(Σ) + 2k        EXACTLY, every k ≥ 1, every center.

*Proof.* D_k: the bracket is a sum of two odd units whose difference has v₂ = (ρ+1) +
v₂((k+1)ℓ^{[k+1]}) − v₂-corrections ≥ 4, so the bracket = 2·odd exactly; with v₂(d/2) = ρ−1
this gives ρ + 2(k−1) − v₂(k). S_k: divided difference over gap v; leading term
v·(k+1)ℓ^{[k+1]}(x₀), whose v₂ = (ρ+1) + 2k (the v₂(k+1) from the binomial cancels the
v₂(k+1) of the row — exact); the i = 2 term is deeper by ≥ ρ+2 (binomial bookkeeping
v₂(C(k+2,2)) − v₂(k+2) = v₂(k+1) − 1 ≥ −1). ∎  (9,940-check sweep: 0 failures, k ≤ 6.)

**Consequence (slack ≥ 3).** v₂(S_k) − v₂(D_k) = v₂(Σ) + 2 + v₂(k) ≥ 3 (≥ 4 for ρ = 1).
So EVERY row of the R3.4 full-chart ledger — the k = 1 leg at ρ, the w₂-leg 2d at ρ+1, the
tied cubic/quartic, the +4 quintic — is carried by φ_d, the function of Y alone. The ι-odd
leg never leads any slot. In particular the object the ε-question asks about, the pair term
2d·z², is a Taylor shadow of −(d/8)log(Y − W²): D₂ = 2d(C₀² + W²)/u², v₂ = ρ+1 exactly.

## 3. Theorem D3.3 (the fold: where 2d·z² goes) [PROVED]

The per-ball Shape-1 completion sums over the full congruence coset (c ≡ C₀ mod ball scale,
c mod Q); that coset contains, for each c, its (6.17)-fiber partner c + Q/2, and y = c² is
EXACTLY 2:1 onto the y-coset with the two lifts separated by Q/2 (CROSS_D (6.17)). The
per-ball y-transport is the exact triangular change

    Y − Y₀ = 8C₀·z̃,    z̃ := z + 2C₀^{−1}z²   (unit derivative — a bijection of ℤ₂),

and the y-Taylor rows of φ_d are b_j = −(d/8)(−1)^{j−1}/(j·u^j):

    v₂(b_j) = ρ − 3 − v₂(j);   normalized to the y-ball coordinate:
    v₂(b_j·(8C₀)^j) = ρ + 3(j−1) − v₂(j)   — the LOG-LINEAR ledger at step 3, no tie.

Exact decomposition of the z-chart quadratic (all three identities verified exactly):

    (i)   8C₀·b₁ = −dC₀/u = D₁                    (the y-LINEAR coefficient IS the k = 1 leg
                                                   — the same rational number, not merely the
                                                   same valuation; v₂ = ρ);
    (ii)  [z²-shadow of the y-linear phase] = 16·b₁ = (2/C₀)·D₁ = −2d/u,   v₂ = ρ+1 EXACTLY;
    (iii) [intrinsic y-curvature at the z²-slot] = 64C₀²·b₂ = 4dC₀²/u²,    v₂ = ρ+2 EXACTLY;
          and D₂ = 16b₁ + 64C₀²b₂ exactly.

**Reading.** On the quotient torsor the pair (k = 1 leg, shallow part of the w₂-leg) is ONE
object: the single y-linear form 8C₀b₁·z̃. Its z²-piece — the entire ρ+1 content of 2d·z² —
is pure CHART CURVATURE of the square map (the Jacobian dy/dc = 2c, one factor of 2-depth,
consumed exactly once by the fold), not phase curvature. A linear form on the quotient is
consumed by the completion's selection rule (it fixes the active twist class; equivalently
the Hasse fiber pairing — verified on the full object at N = 13: v₂(Φ(x + 2^{N−1}) − Φ(x))
≥ N−1+ρ at every sampled x, both for Φ and for φ_d separately), and yields NO cancellation
gain. The only quadratic energy φ_d owns on the quotient is (iii), at depth ρ+2. ∎

## 4. Theorem D3.4 (the no-double-spend identity) [PROVED, contents; see caveat (b)]

    v₂(intrinsic quotient curvature) = v₂(4dC₀²/u²) = ρ + 2 = 1 + v₂(v)
                                     = v₂(det B) = v₂(√Δ_stat)   (below the cap),

by NU §2's exact law (det B ~ √Δ_stat·unit, v₂(Δ_stat) = 2 + 2v₂(v) below cap, Δ_stat =
d²λ² + 4AA′v² anisotropic). Verified as an identity on every germ/center (the C4 check).
Gain bookkeeping, exact in the exponent: a z-chart Gauss spend on 2d·z² yields loss
2^{(ρ+1)/2} over √(2^N); the quotient route yields fiber-factor 2 × y-Gauss at ρ+2 over
√(2^{N−1}) = 2·2^{(ρ+1)/2}·2^{−1/2}·2^{... } — the same exponent class, differing by the
absolute constant 2 (the 2:1 fiber), absorbed in every consumer's C. **So the 2^{ρ+1}-depth
quadratic energy of the w₂-leg appears ONCE in the chain's bookkeeping: as the ρ+2 quotient
curvature = the determinantal factor √Δ_stat that the ν = 1 criterion spends at level 1
(NU §2 — "the criterion reproduces proved ground", 6₂-S⁰). Spending 2d·z² per ball as a
live Gauss quadratic AND √Δ_stat in the determinantal chain would spend this single energy
twice.** The identification FABLE_NU §3(c) asserted is exhibited: same 2-adic content, one
appearance, and the apparent z-chart shallowness (ρ+1 vs ρ+2) is exactly the fold Jacobian's
one digit — the "factor-2 of depth consumed exactly once" the tasking predicted at the 2:1
square map. Caveats, fail-closed: (a) the identity is between CONTENTS (2-adic valuations),
which is what every ledger consumer uses; (b) the odd cofactors (dC₀²/u²-unit here vs
AA′v²-unit in Δ_stat) are NOT identified and no consumer needs them — on the resonant
stratum v₂(4d) = v₂(2v) = ρ+2 makes the contents coincide identically in (ρ, η). GAP only
if some future consumer needs the unit itself.

## 5. Theorem D3.5 (the surviving phase and the discriminator: ε = 0) [PROVED at chart level]

After the quotient consumes the y-linear form (selection, §3) and the level-1 chain spends
the ρ+2 curvature (§4), the surviving per-ball consumable block is φ_d's residual:

- rows k ≥ 3: D_k with the S_k corrections ≥ 3 deeper — and ℓ^{[j]} = 16·H₂^{[j]} for
  j ≥ 3 (verified exactly): the j ≥ 3 tail IS the tail-chart germ at content 2⁴;
- the effective quadratic: a₂^{full} − 2d = 16·q_loc EXACTLY (R3.4 leg identity,
  re-verified) — v₂(q_loc) = ρ / ≥ρ+2 / ρ+1 by e (R3.2);
- the effective linear slot: the ξ_loc-law (R2), untouched by the fold (D₁ is consumed as
  selection, not subtracted from the residual's own a₁-bookkeeping — same wiring as (D1)
  of P1 §0).

Content-normalized (/2⁴ on the tail), the k = 1..5 read-off of the surviving phase is

    ( ξ_loc-law, q_loc-law, 0, 0, +4 ) + ρ   —  the MIDDLE ROW of R3_LEDGER §4.  **ε = 0.**

Against the other two discriminator rows, both now excluded by displayed mechanisms:
- (−4, −3, 0, 0, +4)+ρ (legs alive, ε = 1) would require the ρ+1 z-quadratic to be intrinsic
  curvature of the consumed object; §3(ii) shows it is the fold shadow of the linear leg —
  it cannot be spent as curvature without double-spending §4's factor. REFUTED as the
  landing row (given the chain's committed level-1 spend, NU §2 + R4 Shape-1).
- s₂-rows (σ-dual): the σ-genre object EXISTS in this derivation — it is the quotient
  AMPLITUDE phase φ_Σ(C(Y)) + ξC(Y)/4 on the section C = √Y, a phase built from square
  roots of degree-1-in-Y arguments, exactly the LEMMA_62S §7.2(b) class, i.e. R3_LEDGER
  §0's "post-stationary quotient dual" now located precisely. But by D3.2 its rows sit
  ≥ v₂(Σ)+2+v₂(k) ≥ 3 digits below φ_d's at EVERY slot: it is never the ball-wise carrier.
  Second independent confirmation of R3 §3's σ-refutation (first was d-term domination).

The y-native profile of the pre-selection quotient phase, for the record: ρ + 3(j−1) − v₂(j)
(j = 1..5: ρ, ρ+2, ρ+6, ρ+7, ρ+12) — a log-of-linear (hyperbola/J₂) object, NOT tied: the
quotient itself never faces the tied cascade; the tied block is its z-chart shadow after the
legs are consumed, exactly the middle-row claim.

**Renormalization constant pinned (new, small):** in this normalization the leg-to-tail
content ratio is 2⁴ = 16, from ℓ − 16H₂ = x − 2x² (so the "/2^{ν′}" onto the cubic-
normalized resonant stratum extracts ν′ = 4 digits at the tail rows). FABLE_TIED_VERDICT's
"ν′ ≤ 3" was a pre-derivation estimate in an unpinned normalization — FLAG: convention
mismatch to reconcile in the T1-ledger write-up; no consumer of this file depends on it
(the ledger question was gap-4 vs gap-2, unaffected).

Conditionality, stated exactly: the chart derivation (D3.1–D3.5) is unconditional. Its
attachment to the pipeline — that the (CD4)-feeding consumption faces per-ball completed
C∘ recenterings, so that the fold identities apply per ball — is R4's Shape-1 theorem,
CLOSED by FABLE_RSTRIKE_VERDICT. The lock has a sharp contrapositive: any future rewiring
that consumes unfolded z-chart Gauss bounds on the full chart directly would double-spend
§4's factor and must be rejected on that ground alone.

## 6. What a refutation would have looked like (fail-closed record)

The computation had three honest exit ramps, none of which fired: (1) if the shallow ρ+1
content of a₂ had split between b₁-shadow and intrinsic b₂-curvature (both at ρ+1), the
leg would be part-live and ε undetermined — instead the split is EXACT with one-digit
separation (ρ+1 vs ρ+2), all germs, all centers; (2) if v₂(64C₀²b₂) had differed from
1 + v₂(v), the quotient curvature would be a NEW factor distinct from √Δ_stat and the
no-double-spend identification false (ε = 1 territory) — instead they coincide identically;
(3) if v₂(S_k) had tied v₂(D_k) at any k ≤ 5, the ι-odd/σ-genre leg would contaminate the
ball-wise rows — instead the slack is ≥ 3 everywhere. Each was tested exactly, not assumed.

## 7. Grading ledger and verdict

- **PROVED:** D3.1 (polarization split, ι-parities, integrality, Σ-parity law); D3.2 (row
  attribution, both exact valuation laws, slack ≥ 3); D3.3 (fold transport: λ_y = D₁ as an
  identity of rationals; shallow quadratic = fold shadow at ρ+1 exact; intrinsic curvature
  at ρ+2 exact; D₂ = 16b₁ + 64C₀²b₂); D3.4 content identity (given NU §2's PROVED law);
  D3.5 landing row = tail chart, σ-dual exclusion (second mechanism), ℓ = 16H₂ tail
  identity, a₂^{full} − 2d = 16q_loc. Numerics: 9,940 exact-Fraction checks, 0 failures
  (20 germs, ρ ∈ {1,2,3,5}, η ∈ {1,3}, 10 centers covering all e-strata, k ≤ 6; plus
  full-object fiber-invariance at N = 13 and the pointwise derivative identity).
- **CONDITIONAL (inherited, not new):** attachment to (CD4) rides on R4 Shape-1 (CLOSED,
  bookkeeping-PROVED, per FABLE_RSTRIKE_VERDICT) and on NU §2 (PROVED there). No new
  conditionality introduced by this file.
- **GAP (residual, small, flagged):** (a) the ν′ = 4 vs "ν′ ≤ 3" normalization reconciliation
  (convention, not content); (b) the odd-cofactor (unit-level) identification inside §4 —
  not needed by any current consumer.
- **REFUTED:** nothing. (The ε = 1 and σ-dual rows are excluded, not refuted as theorems —
  they were candidate readings, and both exclusion mechanisms are displayed.)

**VERDICT: ε = 0.** Landing row (ξ_loc-law, q_loc-law, 0, 0, +4)+ρ — the tail chart / middle
row; T1-ledger's ε-arm closes at chart level, upgrading R3_LEDGER §6's CONDITIONAL to a
derivation; with R4 already closed, the (CD4) critical path's remaining conditionality is
the formal assembly of this file's result into the R3 closure (adjudicator's call), plus
Stage β's POL-FRAME which this file does not touch. Weakest step: the §5 attachment — the
identification of the pipeline's "/2^{ν′} renormalization onto the resonant stratum" with
the fold + selection normalization derived here; it consumes R4's Shape-1 wiring and the
ℓ = 16H₂ content bookkeeping, and while every ingredient is PROVED, the composition is the
one place a referee should press. **Dial: NO MOVE — b\* = 30/13 at σ = 7/10, c\* = 2/15
stand. NO PUBLISHING — vault only.**

Script: `r3eps_d3_check.py` (session scratchpad
/private/tmp/claude-501/-Users-john-arc/b3ba2db7-c59e-4af1-861e-81f8e4888f7c/scratchpad/).

## Adversarial audit (D3-mechanism)

(2026-07-21, session b3ba2db7, adversarial refuter pass. Independent evaluator
`refuter_d3_audit.py` (session scratchpad): fresh code, exact Fractions, 6,800 checks,
0 failures on the IDENTITY layer — plus new audit displays not in the derivation's script.
The derivation's own `r3eps_d3_check.py` re-run live: 9,940 checks, 0 failures confirmed.
Verdict below is fail-closed.)

### What survives (verified independently, symbolically re-derived + exact numerics)

- **D3.1 polarization split: PROVED.** Split, ι-parities, integrality, Σ-parity law
  (v₂(Σ)=1 exactly for ρ≥2, ≥2 for ρ=1) all re-derived by hand and re-verified.
- **D3.2 row attribution: PROVED.** Both exact laws re-proved independently
  (D_k bracket = 2·odd since 4v ≡ 0 mod 2⁴; S_k leading term exact with gap ρ+2+v₂(k+1));
  slack ≥ 3 stands. The σ-genre depth exclusion (φ_Σ never leads a slot) is solid.
- **D3.3 identities (i)–(iii): PROVED.** 8C₀b₁ = D₁ (identity of rationals), 16b₁ = −2d/u
  at ρ+1, 64C₀²b₂ = 4dC₀²/u² at ρ+2, D₂ = 16b₁ + 64C₀²b₂ — all re-verified exactly.
- **D3.4 content identity: TRUE but of LOW evidential weight** (see (c) below).

### The breaks (each verified with exact arithmetic; script sections [G1]–[G3])

**(B1) The spend mismatch — the k=2 slot of the landing row is substituted, not derived.
FATAL to the §5 read-off.** The mechanism as displayed spends 16b₁ (fold shadow, via
selection) and 64C₀²b₂ (curvature, via level-1): total spend = D₂. The §5 read-off
subtracts 2d (the leg) instead: "effective quadratic a₂^full − 2d = 16·q_loc". These are
DIFFERENT rationals: D₂ − 2d = 2d(C₀²+W²−u²)/u², v₂ = ρ+4 at generic centers — exactly
the tied/q_loc content scale. The mechanism's residual quadratic is S₂ = a₂^full − D₂,
which obeys a CENTER-FREE law v₂(S₂) = ρ + v₂(Σ) + 4 (verified all germs/centers) — NOT
the e-stratified q_loc-law the middle row demands. Exact count: the k=2 residual slot's
valuation under the two readings differs at 160/200 germ-center pairs, including 100/100
e=0 centers (the G-rung parity centers R3 §2 needs). The q_loc-law read-off is imported
from R3.4 (proved BEFORE this file) at precisely the step the mechanism was supposed to
derive — this is the expected answer ε=0 entering as an input.

**(B2) Selective consumption — §4 and §5 contradict each other on the full object.
FATAL to the composition.** New closed forms (derived by hand, verified exactly):

    D₃ − 256C₀·b₂ = −64dC₀³/(3u³)      v₂ = ρ+6   (so D₃'s ρ+4 unit content = 256C₀b₂);
    D₄ − 256·b₂   = 128dC₀²W²/u⁴       v₂ = 3ρ+11 (so D₄ is b₂-shadow to depth 3ρ+11).

  The tied cubic/quartic unit rows — the block §5 keeps alive as "16·H₂ tail rows" — ARE
  the z³/z⁴ fold shadows of the very y-monomial b₂(Y−Y₀)² that §4 declares spent. One
  y-object cannot be consumed at its z²-slot and simultaneously alive at its z³/z⁴-slots.
  If b₂ is spent, the residual j≥3 profile is (ρ+6, 3ρ+11, ρ+8): quintic−cubic gap 2,
  quartic untied — matching NONE of the three discriminator rows (verified exactly). If
  b₂ is kept (so the tied rows exist), the ρ+2 curvature is unspent and the no-double-spend
  conclusion evaporates. There is no displayed operational step (no actual sum evaluated)
  that resolves this; §5's row list is an accounting overlay, not a computation.

**(B3) Slice-vs-full at the twist (the Theorem-M failure mode).** The 2:1 push to the
  y-torsor is available only for ι-even phases. The per-ball completed object carries the
  recentering twist ξx (TIED_VERDICT §2(1); this file's own §0 includes +ξx), which is NOT
  a function of Y. Exact identity (script [G3], verified as series composition to order 3):
  on the selection-tuned twist class ξ = −D₁, the z̃-chart quadratic of φ_d + ξz is
  64C₀²b₂ − 2ξ/C₀ = 64C₀²b₂ + 16b₁ = D₂ — back at ρ+1 EXACTLY. The shallow quadratic is
  chart-invariant on the twisted object: "chart curvature, not phase curvature" is proved
  only on the untwisted ι-even SLICE φ_d. The C7 fiber check confirms fiber-constancy of
  Φ_untw only (one germ, 40 sampled x) — the twist family, which is where T1-twist says
  the transfer difficulty lives, is never pushed through the fold.

**(c) Subsidiary findings.** (1) The §6 "exit ramps" are all VACUOUS: each is a closed-form
  identity on the resonant stratum (e.g. v₂(64C₀²b₂) = ρ+2 = 1+v₂(v) is forced by the
  stratum DEFINITION v = 2^{ρ+1}η — ramp (2) could never have fired; same for (1) and (3)).
  The 9,940 checks verify true identities but test NOTHING about the consumption claims —
  zero discriminating power on ε. (2) §4's content identity is stratum-forced: ANY d-borne
  object at the fold depth matches √Δ_stat's content on this stratum; with the odd
  cofactors unidentified (the file's own caveat (b)), "same energy" is a valuation
  coincidence guaranteed by the stratum, not an exhibited identification. (3) The spec
  (R3_LEDGER §5(1)) asks for the k=1..5 read-off of the surviving phase in the y-chart;
  the file's own y-chart profile is (ρ, ρ+2, ρ+6, ρ+7, ρ+12) — log-linear, matching NONE
  of the three rows — and the middle-row claim is a z-chart re-reading that requires B1's
  substituted spend. (4) ν′ = 4 is pinned by the leg/tail content identity (real) but its
  identification with the pipeline's /2^{ν′} rides the same un-derived attachment.

### Audit grading (fail-closed)

- D3.1, D3.2, D3.3(i)–(iii): **PROVED** (independently re-derived; stand as banked chart
  identities, including the new closed forms above — the tied w₃=w₄ structure per ball is
  itself the b₂ fold-shadow system, a genuinely new structural fact worth keeping).
- D3.3 "Reading" (consumption of the linear form with no residual bookkeeping): **GAP**.
- D3.4 as an inference ("one energy, one spend" ⟹ per-ball consumption): **GAP**
  (consistency lock only — exactly its pre-existing status in R3_LEDGER §4/§6).
- D3.5 landing-row read-off: **REFUTED as a derivation** (B1 + B2: the displayed mechanism
  does not land on the middle row; its own residual matches no discriminator row, and the
  middle-row k=2 slot is substituted from R3.4).
- Headline "ε = 0, now DERIVED at chart level": **DOES NOT STAND.** ε reverts to
  **CONDITIONAL** (expected 0 via the wall-consistency + no-double-spend LOCK, unchanged
  from FABLE_R3_LEDGER §6; the lock is enriched by this file's identities but not upgraded
  to a derivation). Landing row: **UNDETERMINED** at the derivation level. ε = 1 is NOT
  established either (nothing here revives the shallow quadratic as a live pipeline Gauss);
  σ-dual remains depth-excluded ball-wise (D3.2 — that part is real).
- T1-ledger ε-arm: **REMAINS OPEN.** R3ε is NOT closed by route D3 as written. What a
  closing derivation still owes: an OPERATIONAL per-ball evaluation (an actual completed
  sum computed two ways, twist included) in which the consumption of the w₂-leg is a step
  of the computation, not an accounting declaration — with the residual quadratic DERIVED
  to obey the q_loc-law (equivalently: derive spend = 2d, not D₂, from the pipeline's
  actual renormalization).
- **Dial: NO MOVE — b\* = 30/13 at σ = 7/10, c\* = 2/15 stand. NO PUBLISHING — vault only.**

Audit script: `refuter_d3_audit.py` (session scratchpad; [A]/[B] recompute the derivation's
displays independently, [G1]–[G3] + [S2LAW] are the break displays; 6,800 checks, 0
failures on identities, with the G1 landing-slot divergence table printed).
