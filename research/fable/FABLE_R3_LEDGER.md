# FABLE_R3_LEDGER — R3 strike: the ι-quotient chart vs the sharper normal-form target
(2026-07-20, session b3ba2db7, R-strike task R3 of FABLE_CUSP_VERDICT §5. Sources read in
full: FABLE_NU_MULTIPLICITY, CROSS_D_K4_FULL_BOX (Thm 1 chart, §1–§8), LEMMA_62S §0–§4
(L-1…L-4, S-0), AGENT2_CROSSD_POSTNIKOV (§1–§9, esp. (1.1)–(1.13), (3.1), (5.2)),
FABLE_TIED_VERDICT, FABLE_CUSP_F1 (GL1/GL2 + chart identities), FABLE_CUSP_F3 (§0, §2, §4),
FABLE_T1TWIST_P1 (§0 ladder + Thm 1), FABLE_DETGRAM_ATTEMPT (§3, §5), MATH_NOTES §78–§85.
Numerics: fresh exact-Fraction evaluator `r3_ledger_check.py` (session scratchpad), 2-adic
valuations of exact rationals with odd denominators — 10,368 checks, 0 failures. Grades
fail-closed: PROVED / PROVED-numerics / CONDITIONAL / GAP / REFUTED.)

## Headline

**The ball-wise normal form of the tied block is now DERIVED EXACTLY — closed-form, every
center, every Taylor slot — in the character-chart presentation (the C∘ object of
FABLE_DETGRAM_ATTEMPT (5.2), the object P′_tw is written to bound), and it MEETS the new
sharper target: a₂ = q_loc with v₂(q_loc) = ρ+1 exactly on every center with e = v₂(x₀) ≥ 2,
with the e = 0 and e = 1 deviations PROVED (not just measured) and shown to be exactly the
parity inputs the P1 rung ladder consumes at the G-rung and the cusp stratum respectively.
The undetermined two-ledger item of FABLE_TIED_VERDICT §2(2) is settled INSIDE this
presentation: the ball-wise ledger is the Postnikov-log ledger with quintic gap 4, at every
center, with ≥ 3 digits of slack — the L-4 σ-ledger is REFUTED as a ball-wise chart of any
C∘-presented block. What R3 still cannot close alone is which presentation the pipeline's
consumption actually feeds to the terminal lemma: that residual is exactly ONE structural
bit (the w₂-leg consumption of the ι-quotient, "ε" below) UNION the R4 completion fork —
both finite reading/bookkeeping computations, no new cancellation. Stated exactly in §6.
T1-LEDGER: GAP NARROWED to (ε, R4); everything ball-wise is now pinned. Dial: NO MOVE —
b* = 30/13 at σ = 7/10, c* = 2/15 stand.**

## 0. The two candidate ledgers, pinned (the undetermined item, made precise)

FABLE_TIED_VERDICT §2(2): "the corpus carries TWO tied ledgers (Postnikov-log, quintic
gap 4 = matches the model; L-4 σ-ledger at b = 3, quintic gap 2 = breaks tail domination)
with no determination of which the renormalized block obeys." The exact data:

| k | log: w_k = 2k−v₂(k) | log, cubic-normalized | σ at b=3: k(b−2)+s₂(k) | σ, normalized |
|---|---|---|---|---|
| 1 | 2 | −4 | 2 | −3 |
| 2 | 3 | −3 | 3 | −2 |
| 3 | 6 | **0** | 5 | **0** |
| 4 | 6 | **0** | 5 | **0** |
| 5 | 10 | **+4** | 7 | **+2** |
| 6 | 11 | +5 | 8 | +3 |

Both ledgers tie the cubic and quartic (that much FABLE_NU §3(c) already used); they are
DISCRIMINATED by the quintic: gap 4 (log) vs gap 2 (σ). Why the gap matters: the P1 §0
blow-up ladder (D1)–(D4) and the repaired terminal lemma require the normal form
a₀ + a₁z + a₂z² + (unit)z³ + (unit)z⁴ + **2^{≥4}-tail**; a gap-2 quintic leaves a 2^{≥2}
tail, the K₃→L₄ extraction then leaves half-depth residue and the exact-identity ladder
(and the terminal lemma's "cubic+ terms integral" step, LEMMA_62S §4.3 genre) breaks.
Provenance of the two candidates:

- **log ledger** = Taylor valuations of the dyadic Postnikov phase ℓ (character log):
  ℓ^{[j]}(x) = (−1)^{j+1}4^{j−1}/(j(1+4x)^j), v₂ = 2(j−1)−v₂(j), center-INDEPENDENT.
  The tied model germ is its cubic-normalized k ≥ 3 tail: 16·H₂^{[j]} = ℓ^{[j]} (j ≥ 3),
  and ℓ − 16·H₂ = x − 2x² (the k ≤ 2 legs). [Closed forms from P1 §0; identity verified
  symbolically and in the evaluator.]
- **σ-ledger** = the Catalan–Kummer calculus of square-root brackets (LEMMA_62S L-3:
  v₂(f^{(k)}/k!) = s₂(k)−2k exactly for f = √(degree-1 argument); shifted-pair terms
  k(b−2)+s₂(k), L-4). Its home in THIS pipeline: the post-stationary value of the
  ι-quotiented pair kernel — FABLE_NU §2's stationary pair r± is separated by √Δ_stat,
  Δ_stat = d²λ² + 4AA′v² (anisotropic norm form, PROVED there), so the stationary-VALUE
  phase in the outer variables is rational ± unit·√(quadratic argument) — exactly the
  object class LEMMA_62S §7.2(b) says its calculus governs ("whenever the phase is built
  from square roots of degree-1 arguments").

So the ledger question is really: **is the consumed block the pre-stationary character-pair
phase per ball (→ log), or the post-stationary quotient dual (→ σ)?** That reformulation is
new and is what collapses R3's residue onto R4 (§6).

## 1. The ball-wise normal form in the character chart — EXACT, every center [PROVED]

Standing data (model chart of the resonant stratum, as in the banked theorem): A, A′ odd,
d = A′−A = 2^ρδ (δ odd), v = 2^{ρ+1}η (η odd); ball center x₀, e := v₂(x₀); recentering is
legal and twist-free relative to the family by (GL1)–(GL2) (FABLE_CUSP_F1 §1a, PROVED). The
per-ball Taylor coefficients of the pair phase are, for germ G ∈ {ℓ (full), H₂ (tail)}:

    a_j(x₀) = A·G^{[j]}(x₀) − A′·G^{[j]}(x₀−v)
            = −d·G^{[j]}(x₀−v) + A·[G^{[j]}(x₀) − G^{[j]}(x₀−v)].

**Theorem R3.1 (tail chart, j ≥ 3 — the ledger rows) [PROVED].** For every center x₀ (all e):

    v₂(a_j) = ρ + 2(j−3) − v₂(j)   exactly,  j ≥ 3.

*Proof.* v₂(H₂^{[j]}(c)) = 2(j−3)−v₂(j) for EVERY c (unit denominator (1+4c)^j) — center-
independent for j ≥ 3. So the d-term has v₂ = ρ + 2(j−3) − v₂(j). The A-term is a divided
difference over gap v: v₂ ≥ v₂(v) + v₂((j+1)H₂^{[j+1]}) = (ρ+1) + (2j−4) = ρ+2j−3 (higher
Taylor terms of the difference are deeper). Slack over the d-term: 3 + v₂(j) ≥ 3. Unique
leading term, no tie, at every center. ∎

Consequences: after extracting the content 2^ρ, the cubic and quartic are odd UNITS
(2(j−3)−v₂(j) = 0 at j = 3, 4), the quintic sits at +4, the sextic at +5, and the whole
j ≥ 5 tail is 2^{≥4} (2(j−3)−v₂(j) ≥ 4 for j ≥ 5). **The ball-wise ledger is the log
ledger with quintic gap 4, at every center — including even centers.** (F3 §0 verified
translation-invariance of the tie; this theorem pins every row, with the slack displayed.)

**Theorem R3.2 (tail chart, j = 2 — the a₂ = q_loc law) [PROVED; upgrades F3's
PROVED-numerics].** With q_loc(x₀) := a₂(x₀) = A·H₂^{[2]}(x₀) − A′·H₂^{[2]}(x₀−v):

    e = 0:   v₂(q_loc) = ρ     exactly;
    e = 1:   v₂(q_loc) ≥ ρ+2   (cancellation FORCED by parity; geometric tail beyond);
    e ≥ 2:   v₂(q_loc) = ρ+1   exactly.

*Proof.* H₂^{[2]}(c) = c(1+2c)/(1+4c)², so v₂(H₂^{[2]}(c)) = v₂(c): the d-term has
v₂ = ρ + v₂(x₀−v). The A-term: divided difference with (H₂^{[2]})′ = 3H₂^{[3]} =
(1+4x)^{−3}, an odd unit for ALL x, so v₂(A-term) = v₂(v) = ρ+1 exactly (second Taylor
term at 2ρ+3, deeper). Now v₂(x₀−v) = min(e, ρ+1) unless e = ρ+1 (then ≥ ρ+1). e = 0:
d-term at ρ < ρ+1 wins. e ≥ 2: d-term ≥ ρ+2, A-term ρ+1 wins exactly. e = 1: both at
ρ+1 — and the tie CANCELS: with x₀−v = 2m (m odd since ρ ≥ 1), H₂^{[2]}(x₀−v)/2 =
m(1+4m)/(1+8m)² is odd, so a₂/2^{ρ+1} ≡ −δ·(odd) + Aη·(odd) ≡ 0 (mod 2). ∎

(Witness check, germ (243, 245, 4), ρ = 1: q_loc valuations by center: e = 0 → 1,
e = 1: x₀ = 2 → q_loc = 0 EXACTLY (unbounded depth — the same x₀ = 2 whose ξ_loc = −ξ*
is the sign-flipped Airy twist, F3 §4(3)), x₀ = 6 → 3; e ≥ 2 → 2. Full table and the
18-germ × 36-center sweep: 10,368 valuation checks, 0 failures.)

**Theorem R3.3 (j = 1 rows).** Tail chart: a₁ = ξ_loc obeys the F3 §2 valuation law
(that write-out is R2's task — not duplicated here; independently reproduced by the
evaluator on all tested centers). Full chart: v₂(a₁) = ρ uniformly in x₀ (numerator
−d(1+4x₀) − 4vA = −2^ρ[δ(1+4x₀) + 8Aη], bracket odd — F1 §1a's ρ−4 in cubic-normalized
units; here unnormalized).

**Theorem R3.4 (full chart, all j ≥ 1) [PROVED].** For the FULL Postnikov log ℓ (legs
k = 1, 2 included), uniformly in x₀ — no e-stratification at all:

    v₂(a_j^{full}) = ρ + 2(j−1) − v₂(j) = ρ + w_j − 2   exactly, every j ≥ 1, every center.

Same unique-leading-term proof (v₂(ℓ^{[j]}(c)) = 2(j−1)−v₂(j) center-free; A-term slack
3+v₂(j)). In particular v₂(a₂^{full}) = ρ+1 uniformly, and the exact leg algebra is

    a₂^{full}(x₀) = 2d + 16·q_loc(x₀)     (identity, verified exactly),

with v₂(2d) = ρ+1 and v₂(16·q_loc) ≥ ρ+4: the full chart's ρ+1 comes from the k = 2 LOG
LEG's d-term (−2d(1+4x₀)², uniform), the tail chart's ρ+1 from the SHIFT divided
difference (A·v·3H₂^{[3]}) — different mechanisms, same depth, and they never collide
(4 digits apart).

## 2. Verdict on the sharper target (the task's "compute a₂ per ball")

The FABLE_CUSP_VERDICT R3 target: ball-wise normal form a₀ + ξ_loc z + q_loc z² +
(unit)z³ + (unit)z⁴ + 2^{≥4}-tail with a₂ = q_loc and v₂(q_loc) = ρ+1.

- **In the tail chart (the ε = 0 arm of §5): VERIFIED, now symbolically.** On every
  center with e ≥ 2 — precisely the balls that feed the K₃/L₄ rungs — the normal form
  holds verbatim: unit cubic AND quartic (R3.1), 2^{≥4}-tail (R3.1), a₂ = q_loc at
  exactly ρ+1 (R3.2). After the K₃-rung substitution z = 2Y the quadratic arrives as an
  odd unit and flips the fatal parity k₂ ≡ 0 to k₂ + u ≡ 1: the repaired terminal
  lemma's hypothesis (φ′ = 2g, g′ odd) is RESTORED — F3 §4(4)'s shield, now resting on
  a proof rather than a measurement.
- **The deviations are not defects — they are the rung table.** e = 0 centers: v₂(q_loc)
  = ρ, i.e. after /2^ρ the quadratic is an odd unit — this is EXACTLY the fact P1 Thm 1(b)
  uses at the G-rung ("g₂ ≡ 1 odd ⟹ terminal lemma applies"); e = 1 centers: the shield
  thins (≥ ρ+2, forced) — these are exactly the cusp-hitting centers (F3 §2's stratum
  v₂(x₀) = 1) where route (a)'s branch-vanishing (R1) governs instead. The a₂ law of
  R3.2 is, stratum by stratum, the parity input each rung of the P1 ladder consumes:
  G-rung (e = 0) / cusp-stratum + R1 (e = 1) / K₃-shield (e ≥ 2). No stratum is left
  without a closing mechanism.
- **In the full chart: MET UNIFORMLY (v₂(a₂) = ρ+1 at every center), but the form is
  quadratic-DOMINATED** — see §4: relative to the tied cubic scale (ρ+4) the quadratic
  sits 3 digits shallow, so a full-chart block is not a tied-germ object at all.

## 3. The ledger identification, part I: settled INSIDE the character chart [PROVED]

Within ANY C∘-presented block (pre- or post-leg-consumption), Theorems R3.1/R3.4 pin the
ball-wise ledger to the LOG ledger — quintic gap exactly 4, at every center, with ≥ 3
digits of domination slack — because for j ≥ 3 the d-term −d·G^{[j]}(x₀−v) always leads
and its valuations are the log rows. **The L-4 σ-ledger (gap 2) is REFUTED as the
ball-wise chart of a C∘-presented block.** Consequences if the pipeline consumes per-ball
recenterings of C∘ (Shape-1 in R4's fork): tail domination HOLDS, the (D1)–(D4) ladder
identities transport verbatim, the terminal lemma's integrality step is safe, and the
model of F3 is faithful in every slot — T1-ledger's ball-wise half is CLOSED.

## 4. The ledger identification, part II: what the σ-ledger would mean, and the
consistency lock [PROVED-level bookkeeping + one flagged bit]

The σ-ledger enters only through the post-stationary quotient dual (§0). Note what that
would do: by LEMMA_62S §3/§4 (the L-3 calculus), such a phase's shifted-pair systems have
c-FREE exact derivative valuations with v₂(Ψ″) = ν−1 — a uniformly NONDEGENERATE quadratic
model, single Hensel cluster, Weil grade at own conductor (that is how 6₂-S is PROVED).
A σ-presented block therefore never faces the tied cascade at all; conversely the tied
wall (FABLE_NU §3(c)/§5 — three independent mechanisms naming the w₃ = w₄ scale) exists
precisely because the operative surviving phase after the ι-quotient renormalization is
the log TAIL, its shallow legs consumed. The same lock cuts the other way inside the
character chart: the FULL-chart block (legs alive) has, after twist-tuning of the linear
slot, a dominating depth-(ρ+1) quadratic (R3.4) — per-ball Gauss, square-root with small
constant, no tie, no cusp (the Airy mechanism needs a vanishing-depth quadratic; here
v₂(a₂) − ρ = 1 EXACTLY, never deeper). And indeed the corpus already knows the complete
untwisted full object is trivial: v₂(Φ_full′) = ρ with odd cofactor uniformly (R3.3) ⟹
the complete sum vanishes identically by the pairing principle — concordant with
FABLE_TIED_VERDICT's "the COMPLETE untwisted two-character sum is precisely the component
whose centered residual is already proved identically zero" (CROSS_D Thm 3 / (6.14)).

So the three candidate presentations stratify cleanly:

| presentation | ball-wise a₂ (rel. content) | critical scale | tied cascade? |
|---|---|---|---|
| full character chart (legs alive) | ρ+1 uniform, leg-borne | quadratic (Gauss) | never |
| tail chart (legs consumed) = model | q_loc: ρ / ≥ρ+2 / ρ+1 by e | tied w₃ = w₄ | yes — with the §2 shields |
| post-stationary σ-dual | Ψ″ at ν−1 (L-62S) | nondegenerate quadratic | never |

**The tied theorem is consumable only in the middle row.** The corpus's own wall diagnosis
(FABLE_NU §3(c): "the ι-quotient consumes the quadratic leg … the /2^{ν′} renormalization
pushes the surviving phase onto the higher legs of the Postnikov log") asserts the middle
row is the operative one. R3's finding: that assertion is exactly equivalent, at ball
level, to ONE bit:

    ε := [does the w₂-leg pair term 2d·z² survive the ι-quotient renormalization?]
    ε = 0 (consumed):  a₂^{eff} = q_loc  ⟹ middle row, target VERIFIED (§2).
    ε = 1 (survives):  a₂^{eff} = 2d/16 + q_loc in model units, v₂ = ρ−3 uniform
                        ⟹ top row: quadratic-dominated, gate (ii) would close by plain
                        Gauss — contradicting the triple-confirmed tie diagnosis (NU §4:
                        criterion-internal + Agent-4 saturating family + FABLE_JITER
                        dichotomy + L-4 concordance all name the tied scale as operative).

Fail-closed: ε = 0 is CONDITIONAL (asserted by NU §3(c), forced by wall-consistency, and
the mechanism — the level-1 gain √Δ_stat = det B ~ G(v) = v that the ν = 1 criterion
already spends, NU §2 — is identified: the per-ball Gauss gain from the shallow quadratic
is the SAME gain the determinantal chain has already consumed; it cannot be spent twice).
It is NOT yet a chart derivation. That is the entire remaining mathematical content of
T1-ledger's identification half.

## 5. What would settle it — exactly (the task's "state EXACTLY what additional
computation would settle it")

Two finite computations, either of which closes R3 outright; no new cancellation needed:

1. **(The ε-computation — one ι-orbit chart.)** Write the level-1 completed pair kernel on
   the explicit ι-orbit chart: c := a + sd/2 (odd; ι: c ↦ −c free on odds), y := c², so
   m_s = d/(y − (sd/2)²) is fractional-linear in y (CROSS_D Thm 1 / AGENT2 (1.1)–(1.13)
   supply the unit-Jacobian bookkeeping). Push the completed sum to the y-torsor (squares
   ≡ 1 mod 8; the two-to-one c ↦ c² is the "consumed quadratic leg" of NU §3(c) — compare
   CROSS_D (6.17)'s two-to-one square map with lifts separated by Q/2), renormalize by
   /2^{ν′} onto the resonant stratum, and read off the k = 1..5 Taylor valuations of the
   surviving phase in the y-chart at one ball. Landing on (−4, −3, 0, 0, +4)+ρ ⟹ ε = 1
   (legs alive); landing on (ξ_loc-law, q_loc-law, 0, 0, +4)+ρ ⟹ ε = 0 and the middle
   row; landing on s₂-rows (−3, −2, 0, 0, +2) ⟹ σ-dual after all. One page of L-3-genre
   bookkeeping; the quintic slot alone discriminates all three (§0 table).
2. **(R4 — the completion fork, one reading pass.)** Pin whether DET-GRAM/TK-COMP's h_ν
   are per-ball recentering modes of the C∘ block (Shape-1) or Dirichlet/trace-frame
   packets (Shape-2). Note the division of labor: §81–82's external analysis answered this
   for the RAW Dirichlet-polynomial frame (Dirichlet-style residue-class packets), but R4
   asks about the PIPELINE's own per-ball completion — still open. Shape-1 ⟹ §3 applies
   and (with ε = 0) T1-ledger is CLOSED, route (a) refined pays gate (ii) once R1+R2
   land. Shape-2 ⟹ the operative object is the σ-dual: the tied transfer question
   DISSOLVES (nothing tied to transfer — the block is 6₂-S-class, nondegenerate), and the
   consumption analysis must be redone in the L-62S machine instead (a different, and by
   §4 arguably easier, task — but a different theorem than the banked tied one).

Secondary (cheap, sharpens the bank): make R3.2's e = 1 geometric tail quantitative
(P(v₂(q_loc) ≥ ρ+2+t) = 2^{−t} expected — one more divided-difference parity level) and
note the witness coincidence q_loc(2) = 0 exactly at the same center whose ξ_loc = −ξ*.

## 6. Fail-closed ledger

- **PROVED (this file, symbolic + 10,368 exact checks, 0 failures):** Theorems R3.1–R3.4
  — the complete ball-wise normal form of the tied block in the character chart, both
  full and tail versions, every center; the leg identity a₂^{full} = 2d + 16·q_loc; the
  a₂ = q_loc law with e = 0 and e = 1 cases (upgrading two F3 PROVED-numerics items to
  proofs); log ledger with quintic gap 4 ball-wise at every center; σ-ledger REFUTED as
  a ball-wise C∘ chart.
- **VERIFIED (the sharper target):** a₂ = q_loc, v₂ = ρ+1 with unit cubic+quartic and
  2^{≥4}-tail on all e ≥ 2 centers, in the tail chart; deviations at e ∈ {0, 1} proved
  and matched to the P1 rung mechanisms (G-rung parity / cusp-stratum R1).
- **CONDITIONAL:** ε = 0 (w₂-leg consumption) — asserted by FABLE_NU §3(c), locked by
  wall-consistency and the no-double-spend identification of the level-1 √Δ gain; not
  yet a chart derivation. The ledger identification is otherwise fully resolved
  per-presentation (§4 table).
- **GAP (all that remains of R3):** the presentation identification = (ε-computation)
  ∪ (R4 fork), both specified exactly in §5. R3 does NOT fully close today, but T1-ledger
  is reduced from "chart unpinned, normal form underived, ν′ unpinned, ledger
  undetermined" (FABLE_TIED_TRANSFER §2) to: normal form derived exactly in all candidate
  charts, ledger determined per chart, ONE structural bit + one reading pass left.
- Interaction with the R-list: R1 (branch parity) and R2 (ξ_loc law) are consumed
  unchanged; R4's answer now carries double weight (it simultaneously decides the cusp
  wiring AND selects the ledger arm); R5 activates only on Shape-2, where per §4 the
  operative machinery is L-62S-class and (W-flat) should be restated for the σ-dual
  before any strike.
- **Dial: NO MOVE. b\* = 30/13 at σ = 7/10, c\* = 2/15 stand.** NO PUBLISHING — vault only.

Script: `r3_ledger_check.py` (session scratchpad
/private/tmp/claude-501/-Users-john-arc/b3ba2db7-c59e-4af1-861e-81f8e4888f7c/scratchpad/).
