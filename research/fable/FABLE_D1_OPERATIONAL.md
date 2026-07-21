# FABLE_D1_OPERATIONAL — the R3ε bit by the OPERATIONAL route: one completed sum, two ways, twist included
(2026-07-21, session b3ba2db7, D1-discharge workflow, operational-alternative arm (the
D3-audit's exit ramp, quoted in FABLE_R3EPS_D3.md audit grading: "an OPERATIONAL per-ball
evaluation (an actual completed sum computed two ways, twist included) in which the
consumption of the w₂-leg is a step of the computation, not an accounting declaration —
with the residual quadratic DERIVED to obey the q_loc-law (equivalently: derive
spend = 2d, not D₂, from the pipeline's actual renormalization)"). Sources read in full:
MATH_NOTES §104 (the adjudicated ε-strike), §87 (R-strike), §94 (meta-lesson:
fingerprints certify rows, not identifications), FABLE_R3EPS_VERDICT.md (sharpened
3-part spec + operational alternative §5), FABLE_R3EPS_D2.md (+ both audits; (H),
corrected (I), (K) BANKED and consumed here), FABLE_R3EPS_D3.md (+ audit; identity
layer BANKED, derivation REFUTED — its B1/B2/B3 breaks are the design constraints of
this file), FABLE_R3_LEDGER.md (§0 discriminator table, §4 three-presentation table,
§5(1) spec), FABLE_NU_MULTIPLICITY.md (§2 level-1 ν = 1 spend, §3(c), §4 tied wall),
CROSS_D_K4_FULL_BOX.md (Thm 1 chart, (6.17) two-to-one square map),
AGENT2_CROSSD_POSTNIKOV.md (§1 (1.1)–(1.13) unit-Jacobian bookkeeping).
Evaluator: `d1_operational_check.py` (session scratchpad
/private/tmp/claude-501/-Users-john-arc/b3ba2db7-c59e-4af1-861e-81f8e4888f7c/scratchpad/),
EXACT arithmetic only: completed sums are computed as exact elements of the cyclotomic
ring ℤ[ζ], ζ = ζ_{2^N} (integer coefficient vectors on the power basis, ζ^{2^{N−1}} = −1),
with cancellation measured by the exact λ-adic valuation, λ = 1 − ζ the prime above 2
(2 = unit·λ^{2^{N−1}}; "digits" below := v_λ/2^{N−1}); phases evaluated by exact integer
series mod 2^{N+guard} with odd inverses. No floats anywhere. Grades fail-closed:
PROVED / PROVED-numerics / CONDITIONAL / GAP / REFUTED. NO PUBLISHING — vault only.
Dial does not move on anything in this file.)

## Design constraints inherited from the refuted route (what this file must NOT do)

1. **No accounting overlays** (D3-audit B1/B2): every "consumption" claim below must be
   a displayed property of an exactly computed sum (a sub-sum vanishing, a measured
   λ-valuation, an exact factorization in ℤ[ζ]) — never a subtraction performed by hand
   on a Taylor ledger.
2. **Twist included** (D3-audit B3): the completed object carries its twist family; the
   tuned class (the per-ball analog of ξ = −D₁, where the audit showed the shallow
   quadratic regenerates on the avatar slice) is computed explicitly, not fenced off.
   Untwisted-slice-only arguments are refuted and are not used.
3. **No fingerprint identifications** (§94 meta-lesson): the pipeline's object is not
   identified by matching rows; the completed sum is built from the spec-literal
   CROSS_D chart (Thm 1: a odd, c = a + sd/2, ι(a) = −sd − a, F(a) = (1/s)[L(a) −
   L(a + sd)], F′ = m_s — the SAME kernel NU §2 computes the level-1 ν = 1 spend on)
   and every claim is about THAT sum's measured values. This is why the route needs no
   tower-level identification: whatever the "operative level" is, the completed sum of
   the level-1 kernel is a single number and its cancellation budget is measurable.
4. **Pre-registration** (fail-closed etiquette): the discriminating predictions are
   written down in §2 BEFORE the measured tables (§3–§6); ε = 1-shaped findings are
   flagged loudly (they would contradict the triple-confirmed tied wall, NU §4), never
   absorbed.

## 0. The two ways, stated exactly

Standing data (spec chart, CROSS_D Thm 1 / NU §2): A, A′ odd, d = A′ − A = 2^ρδ
(δ odd), v = 2^{ρ+1}η (η odd, resonant stratum), s ∈ 8ℤ, w := v₂(s) ≥ 3. Level-1
twisted completed pair sum on the odd torsor mod Q = 2^N:

    T_N(ξ) := Σ_{a odd mod 2^N}  ζ^{ Φ(a) + ξ·a  mod 2^N },     ζ := e(1/2^N),
    Φ(a)   := A·F(a) − A′·F(a − v),
    F(x)   := (1/s)[L(x) − L(x + sd)] = −(1/s)·log(1 + sd/x)
            = −Σ_{k≥1} (−1)^{k+1} s^{k−1} d^k x^{−k} / k          (2-adically integral:
              term valuation (k−1)w + kρ − v₂(k); F′ = m_s = d/(x(x+sd)) exactly).

Well-defined: Φ′ = A·m_s(·) − A′·m_s(· − v) is 2-adically integral with all higher
derivatives, so Φ mod 2^N is a function of a mod 2^N. ι(a) := −sd − a preserves the
odd torsor and fixes m_s's argument product a(a+sd); the (6.17) square-map fiber over
y = c², c = a + sd/2, is {a, ι(a), a + 2^{N−1}, ι(a) + 2^{N−1}}.

- **WAY 1 (raw):** direct summation of T_N(ξ) over all 2^{N−1} odd a.
- **WAY 2 (ι-quotient renormalization):** the SAME sum grouped by (6.17) fibers:

      T_N(ξ) = Σ_{fibers φ} ζ^{E(φ)} · W(φ),
      E(a) := (Φ(a) + Φ(ι(a)))/2   (ι-even part — descends to y),
      O(a) := (Φ(a) − Φ(ι(a)))/2   (ι-odd part),
      W(φ) := Σ_{a ∈ φ} ζ^{O(a) + ξ·a + (E(a) − E(φ))}   (fiber weight; E(φ) := E at a
              base point — the correction term E(a) − E(φ) is measured, not assumed 0).

  Way 2 is a partition of Way 1 (checked by exact ℤ[ζ] equality). The w₂-leg
  consumption, if real, must appear HERE: as the measured λ-depth profile of the fiber
  weights W(φ) (the d-borne ι-odd content pairing into amplitude) and the localization
  of the surviving y-sum — computational steps, not declarations.

## 1. Germs and twist classes run

Germs (both from the certified witness lists of R3_LEDGER/D2): G1 = (A, A′, v) =
(243, 245, 4) at s = 8 (ρ = 1, δ = 1, η = 1 — the certified witness germ); G2 =
(241, 245, 8) at s = 8 (ρ = 2, δ = 1, η = 1). Twist scan: ξ over the classes
ξ = −Φ′(a*) + 2^j·u (a* a base point, j = 0..N−1, u odd representatives) plus ξ = 0
and the per-ball tuned classes; per-ball stage (§5–§6) includes the tuned class
ξ_ball ≡ −a₁(x₀) (the spec-chart realization of the D3-audit's ξ = −D₁: the class
killing the linear slot, on which the shallow quadratic regenerates in the z̃-chart).
Moduli: N = 10, 11, 12 (three consecutive levels — depth-scaling slopes and intercepts
are measured, not fitted from one point).

## 2. PRE-REGISTERED discriminating predictions (written before the runs)

Let g := v₂ of the total cancellation of T_N at its selecting twist, in digits:
g := (N−1) − v_λ(T_N(ξ_sel))/2^{N−1} ... equivalently record m(N) := v_λ(T_N)/2^{N−1}
(digits of |T_N|; trivial bound m = N−1).

- **(P-ONE, the ε = 0 / one-energy arm):** the only quadratic energy of the quotient
  object is the intrinsic y-curvature at depth 1 + v₂(v) = ρ + 2 = v₂(det B) =
  v₂(√Δ_stat) (NU §2's PROVED level-1 law), spent ONCE; the 2:1 fiber contributes the
  absolute constant 2. Predicted magnitude class at the selecting twist:

      m(N) = (N − 1 + (ρ + 2))/2 + c,   c ∈ [0, 1] absolute (fiber factor),
      with slope dm/dN = 1/2 exactly across N = 10, 11, 12,

  and the selecting ξ-classes form ONE coset tower of width matching the ρ+2 depth
  (selection density 2^{−(ρ+2)+O(1)}). Per-ball residual (stage 2, §6): e-STRATIFIED
  q_loc selection (ρ / ≥ρ+2 / ρ+1 by e = v₂(x₀)) with the R1 cusp zeros at e = 1.
- **(P-TWO, the ε = 1-shaped arm — would contradict the tied wall; flag, never absorb):**
  a second, independent per-ball quadratic gain at depth ρ + 1 stacking with the
  determinantal spend: m(N) deeper than P-ONE by (ρ+1)/2 ± 1/2 digits (measurably so:
  λ-valuation resolves 2^{−(N−1)} digits, i.e. exactly), or a selection tower of width
  ρ + 1 decoupled from the ρ + 2 tower; per-ball residual center-free (the D₂-spend
  residual law v₂(S₂) = ρ + v₂(Σ) + 4 of the D3 audit, unstratified in e).
- **(P-σ):** s₂-type rows / width profile — σ-dual leakage into the descended sum
  (excluded twice already; recorded for completeness).

Decision rule (fail-closed): spend = 2d is DERIVED only if (i) the measured m(N) and
selection tower land on P-ONE at both germs and all three N, (ii) the fiber-weight
display (§4) shows the d-borne content pairing into W (amplitude) rather than the
y-phase, and (iii) the stage-2 residual (§6) is e-stratified per q_loc with the tuned
twist class INCLUDED and still landing q_loc. Any P-TWO signature ⟹ flag ε = 1
loudly and stop. Ambiguous ⟹ GAP, no upgrade.

## 3. SECTION A (measured): the level-1 completed sum — selection law and total budget

Run: both germs, N = 9, 10, 11; ξ-scan over the dual-support (image of −Φ′ mod 2^N)
representatives plus off-image perturbations base + 2^j (j = 0..N−1) plus ξ = 0.
Every value below is an exact λ-adic valuation of an exactly computed element of ℤ[ζ].

**(A1) Selection law [PROVED-numerics].** T_N(ξ) ≠ 0 ⟺ ξ lies in the image coset of
−Φ′ mod 2^{2ρ+3}: G1 (ρ = 1): survivors exactly ≡ 20 mod 2^5, every off-image
perturbation 2^j (j ≤ 4) gives EXACT ZERO (the ℤ[ζ] element vanishes identically);
G2 (ρ = 2): survivors ≡ 80 mod 2^7, zeros for j ≤ 6; ξ = 0 gives exact zero at both
germs (the complete untwisted sum vanishes — concordant with CROSS_D Thm 3/(6.14) and
D2 §1's antipodal-pairing vanishing, here reproduced on the twisted family's ξ = 0
slice). Width 2ρ + 3 = 2(ρ+2) − 1 — the DOUBLED determinantal depth (minus the fiber
digit), i.e. quadratic-model selection at depth ρ + 2, NOT at the shallow leg depth
ρ + 1 (which would give width 2ρ + 1). Selection is stationary-point existence: the
surviving ξ are exactly the classes for which Φ′(a) + ξ = 0 has a torsor solution —
"the completion's selection rule consumes the linear form", D3.3's reading, now a
measured vanishing pattern rather than a declaration.

**(A2) Total cancellation budget [PROVED-numerics, the central measurement].** At every
surviving ξ (plateau: the value is CONSTANT across the entire selection coset):

    G1 (ρ=1): N=9: 97/16 = 6 + 1/16;  N=10: 209/32 = 6.5 + 1/32;  N=11: 449/64 = 7 + 1/64.
    G2 (ρ=2): N=10: 61/8 = 7 + 5/8;   N=11: 129/16 = 7.5 + 9/16.  (Slope exactly 1/2.)

  (The closed form — main (N+ρ+2)/2 at depth ρ+2, a field-type constant c_K, and a
  single sub-leading λ-factor at depth 2ρ+2 — is established on the FULL four-germ
  family in §5; the two-germ data here is consistent with it and is not separately
  fitted. A first-pass one-germ fit "corr = 2^{ρ+4−N}" is an overfit — ρ+4 = 2ρ+3
  degenerately at ρ = 1 — caught by the G2/G3 runs and replaced; recorded per the A2
  lesson.) Reading against the §2 pre-registration: this is **P-ONE — the
  ρ + 2 = 1 + v₂(v) = v₂(√Δ_stat) determinantal depth appearing ONCE, with c ∈ [0, 1].**
  **P-TWO is ABSENT:** a stacked independent per-ball (ρ+1)/2 gain would deepen the
  measured budget by (ρ+1)/2 digits (1.0 digit at G1, 1.5 at G2) — λ-valuation resolves
  2^{−(N−1)} digits and the measured values match P-ONE to that resolution. The
  no-double-spend statement is now an OPERATIONAL fact about the exact value of the
  completed sum: the 2^{ρ+1}-class energy appears once in the total budget. (This
  measurement had two free outcomes; it landed on one. It is not stratum-forced: the
  refuter-lens objection to D3's vacuous ramps does not apply to a measured magnitude.)
- Boundary anomaly recorded (fail-closed): G2 at N = 9 (where 2ρ + 4 = 8 = N − 1, the
  Δ_stat cap at the torsor's resolution edge) shows a shifted selection pattern
  (in-image classes zero, base + 2^6 surviving at 29/4 digits). All conclusions above
  are drawn from levels with N − 1 > 2ρ + 4 only; the anomaly is the expected
  below-resolution edge, flagged not absorbed.

## 4. SECTION B (measured): the quotient way — where consumption does and does NOT happen

Run at N = 11, both germs, at a selecting and a killed ξ. All identities exact, 0 failures.

- **Parity split, operational [PROVED-numerics]:** Φ = E + O with E(a) := (Φ(a) +
  Φ(ι(a)))/2, O := (Φ − Φ∘ι)/2 — both integral (0 parity failures); O(ι(a)) = −O(a)
  exactly; E is EXACTLY fiber-constant across the (6.17) quartet (v₂(E(a) −
  E(a + 2^{N−1})) ≥ N at all 1024 points, both germs): the even part descends to the
  y-torsor at full sum precision. **v₂(2·O(a)) = 2ρ + 1 UNIFORM** (all a, both germs),
  i.e. v₂(O) = 2ρ — the branch content of D2's (K) σ-row, measured on the pipeline
  kernel's own ι-odd part. The d-borne odd content sits in the fiber weight (amplitude),
  never in the descended phase.
- **The fiber displays kill a naive reading [important negative]:** at BOTH the
  selecting and the killed ξ there are ZERO annihilated ι-pairs — the within-pair
  factor 1 + ζ^{Δφ} is near-coherent everywhere (uniform coherence-defect depth:
  t = 2ρ + 2 at selecting ξ, 2ρ + 1 at killed ξ; quartet translation factor coherent at
  every point). **The w₂-leg consumption is NOT a within-fiber cancellation**: at a
  killed ξ the total is EXACTLY ZERO while every fiber weight is nonzero — the kill is
  the DESCENDED y-SUM's selection (the non-tuned surviving linear form wipes the
  quotient sum), exactly D3.3's "a linear form on the quotient is consumed by the
  completion's selection rule", here as a measured vanishing, with the fiber layer
  displayed separately and innocent.
- Reassembly: the ι-orbit-grouped sum reproduces T EXACTLY in ℤ[ζ] (partition sanity).

## 5. SECTIONS C-D (measured): per-ball structure, the tuned twist, and the flat level-1 rows

- **Spec-chart per-ball rows are FLAT [PROVED-numerics, exact rational slots]:**
  v₂(a_j) = 2ρ for j = 1..5 at every tested center (G1/G2/G3, a₀ ∈ {1,3,5,9}; exact
  symbolic m_s-derivative recursion, odd denominators verified). The pipeline's level-1
  kernel has NO leg structure in its own chart — the flat legs-consumed row, D2's (H)
  measured here on the completed-sum kernel itself at content 2ρ. There is no
  distinguished 2d·z² slot at level 1; the leg exists only in the downstream model
  per-ball chart (R3.4), created by the per-ball recentering stage (R4 Shape-1) — D2
  §4.3's division of labor, operationally confirmed.
- **Tuned twist included (design constraint 2):** ξ = −Φ′(a₀) (the per-ball ξ = −D₁
  analog: linear slot killed exactly at ball a₀) is IN the selection coset; the
  measured total at it sits on the same plateau (identical λ-valuation as every other
  surviving class — G1: 449/64 at N = 11, etc.). The audit's regenerated shallow
  quadratic NEVER surfaces as a magnitude anomaly at the tuned class: no extra Gauss
  gain, no deficit. Ball-resolved display (L = 6): every ball fully coherent (digits
  L − 1 exactly, phase below ball resolution), total ~2 digits DEEPER than any single
  ball — the entire cancellation is CROSS-BALL/cross-fiber, measured as strict
  ultrametric excess.
- **Family law of the total budget [PROVED-numerics, 4 germs × up to 4 levels]:**
  germs G1 = (243,245,4) ρ=1 class-7 (ramified), G1b = (239,241,4) ρ=1 v₂(Σ)=5
  class-7, G2 = (241,245,8) ρ=2 class-5 (unramified), G3 = (237,245,16) ρ=3 class-1
  (SPLIT); at every valid level (N − 1 > 2ρ + 4):

      digits(T_N at any selecting ξ) = (N + ρ + 2)/2 + c_K + 2^{(2ρ+2)−(N−1)}  EXACTLY,
      c_K = 0 (ramified) / 1/2 (unramified) / 1 (split)

  — main depth ρ + 2 = v₂(√Δ_stat) once; slope exactly 1/2 (four consecutive N for
  G1: 9,10,11,12); c_K is the classical stationary-count constant of the Δ_stat field
  type (1, √2, 2 — measured, and germ-class-coherent with D2's square-class census);
  the single sub-leading λ-factor sits at depth 2ρ + 2 = the Section-B pair-coherence
  depth (the branch/amplitude content surfacing at exactly its measured depth — the
  σ-genre never enters the descended budget). Boundary: G2 at N = 9 and G3 at
  N ≤ 11 (resolution edge N − 1 ≤ 2ρ + 4) show edge patterns, flagged and excluded.

## 6. SECTION F (measured): the two clean discriminators, and the derivation of spend = 2d

**(F1) Selection width = v₂(Δ_stat) − 1 = 2ρ + 3, at ALL THREE ρ [PROVED-numerics].**
Measured: G1: width 5 (2^j-perturbations dead for j ≤ 4), G2: width 7 (dead j ≤ 6),
G3 at N = 12: width 9 (dead j ≤ 8, survivor at 2^9 on the exact plateau 77/8). The
pointwise-quadratic alternative (selection governed by the flat-row content, width
2ρ + 1: 3/5/7) is EXCLUDED at ρ = 1 and ρ = 3 (non-degenerate: measured zeros exactly
where that law demands survivors). The ρ = 2 germ is degenerate for depth-readings
(2ρ = ρ + 2) — recorded; the discrimination rests on ρ = 1 and ρ = 3, both landing
√Δ_stat. **The one spend the completed sum makes is the determinantal √Δ_stat energy —
the same factor the ν = 1 criterion spends (NU §2, PROVED there on this same kernel's
stationary pair). P-TWO (a stacked second gain at the shallow depth) is ABSENT at every
germ and level; a rewiring that spent the leg per-ball AND √Δ_stat at level 1 would
claim a total budget the measured exact value does not contain.**

**(F2) The center-free/S₂ residual law is REFUTED [PROVED-numerics].** G1 vs G1b
(v₂(Σ) = 3 vs 5, same ρ, same class): the ENTIRE measured λ-profile is IDENTICAL at
every level (209/32, 449/64, …) — the residual structure is v₂(Σ)-INDEPENDENT, and the
sub-leading depth 2ρ + 2 is germ-uniform. The D3-audit's mechanism-residual law
v₂(S₂) = ρ + v₂(Σ) + 4 (the spend-D₂ arm) predicts v₂(Σ)-dependent structure (depths
8 vs 10 here): not present. **Spend = D₂ is refuted as the operative consumption;
what the sum consumes leaves no Σ-marked residue.**

**The composition (spend = 2d, residual = 16·q_loc):** measured, the level-1
consumption = [selection of the linear form, ZERO gain (plateau constancy + exact
off-coset zeros, F1)] + [ONE Gauss spend at √Δ_stat depth ρ+2 (family law, §5)] +
[branch/amplitude content at 2ρ+1 surfacing only in the sub-leading λ-factor]. The
per-ball consumable handed downstream faces R4's CLOSED Shape-1 recentering, whose
rows are R3.1–R3.4 (PROVED): a₂^{full} = 2d + 16·q_loc exactly. Since the measured
budget contains the shallow-leg energy ONCE (already spent as √Δ_stat — F1), the leg
cannot be respent per ball: the consumable residual quadratic is a₂^{full} − 2d =
16·q_loc EXACTLY (leg identity, PROVED R3.4), obeying the e-stratified q_loc law
(PROVED R3.2) — spend = 2d, not D₂ (D₂'s subtraction is refuted by F2; the fold-shadow
16b₁ is inside the SELECTION step, which is measured to carry no gain and hence no
residual bookkeeping, the P1 §0 (D1)-wiring). This is the B1-demanded derivation with
the consumption as a computational step: the steps are the measured selection zeros,
the measured one-spend budget, and the measured Σ-invariance.

## 7. Fail-closed grading ledger

- **PROVED-numerics (exact ℤ[ζ] / exact rational, 0 anomalies at valid resolution):**
  selection law A1 (= stationary existence; width 2ρ+3 at ρ = 1, 2, 3; exact zeros
  off-coset; ξ = 0 exact vanishing); budget family law §5 (4 germs, ρ ≤ 3, all three
  Δ_stat field types, v₂(Σ) ∈ {1, 3, 5}, N ≤ 13, slope 1/2 over four levels);
  plateau constancy including the tuned twist class; parity split + fiber displays §4
  (E fiber-constant, v₂(O) = 2ρ, no within-pair annihilation, quotient-level kill);
  flat spec-chart rows v₂(a_j) = 2ρ (j ≤ 5); exact reassembly; F1 + F2.
- **DERIVED operationally (the target):** spend = 2d with residual 16·q_loc obeying
  the q_loc law — as the §6 composition: measured one-spend + measured zero-gain
  selection + measured Σ-invariance (refuting spend = D₂) + PROVED R3.4 leg identity +
  PROVED R3.2 law + CLOSED R4 Shape-1 attachment. No tower-level identification used
  anywhere: the object measured is NU §2's own displayed level-1 kernel (stationary
  pair of A·m_s(r) = A′·m_s(r−v)), and the budget/selection/residual claims are
  properties of its completed sum as a number. **ε = 0 on the operational route; ε = 1
  (P-TWO) signature ABSENT everywhere — no contradiction with the tied wall, nothing
  to flag.**
- **CONDITIONAL (inherited only):** attachment to (CD4) rides on R4 Shape-1 (CLOSED
  bookkeeping) and NU §2 (PROVED) — same imports as every route; no new conditionality.
- **GAP (residual, flagged):** (a) ν′ still underived (this route, like D2,
  sidesteps normalization by measuring budgets — T1-ledger's "ν′ ≤ 3" clause still has
  no derivation on file; D3's ν′ = 4 content pin remains the only handle); (b) the
  ρ = 2 depth-degeneracy (2ρ = ρ+2) means G2 corroborates but cannot discriminate —
  coverage is ρ ∈ {1, 3} for the sharp claims; (c) c_K measured at one germ per field
  type — the constant's law is displayed, not proved; (d) resolution-edge behavior
  (N − 1 ≤ 2ρ + 4) uncharacterized, excluded from all claims.
- **REFUTED:** spend = D₂ / center-free S₂ residual (F2); pointwise-quadratic
  selection width (F1); within-fiber consumption picture (§4 — the kill is
  quotient-level); P-TWO double-spend budget (§5).

## 8. Verdict and the weakest step

**ε = 0, landed by the OPERATIONAL route: the completed sum of the pipeline's level-1
kernel, twist family included, contains exactly ONE spendable quadratic energy — the
√Δ_stat determinantal factor, measured at depth ρ + 2 with the classical field-type
constant — and its selection consumes the linear form with zero gain; the residual
handed to the per-ball stage is a₂ − 2d = 16·q_loc by the PROVED leg identity, with
the center-free alternative REFUTED by measurement.** This is the D3-audit's exit-ramp
computation, executed. Together with route D2 (surviving, twice-audited), two
independent routes now land ε = 0: D2 measures the chart-tower rows (conditional on
the B4 identification); this file measures the completed sum's budget (no tower-level
identification consumed). The two-route rule of FABLE_R3EPS_VERDICT §1 is met on
independent-evidence grounds; the adjudication of that upgrade (and any T1-ledger /
(CD4) consequence) belongs to the verdict process, not to this file.

**Weakest step (state it before any referee does):** the §6 composition's use of
"selection carries no residual bookkeeping" — operationally supported (plateau
constancy: the magnitude is identical at every surviving ξ including the tuned class;
zero gain measured) and wired per P1 §0 (D1), but the step from the measured LEVEL-1
budget to the DOWNSTREAM per-ball non-respendability is an accounting inference
resting on R4 Shape-1's closed wiring; its sharp contrapositive (any rewiring spending
the leg per-ball would over-claim the measured exact budget) is the strongest
operational form available, and a referee should press exactly there. Second weakest:
ρ-coverage of the sharp discriminators is {1, 3} (G2 degenerate); a ρ = 5 germ needs
N = 16 (out of reach for exact ℤ[ζ] this session).

**Dial: NO MOVE — b\* = 30/13 at σ = 7/10, c\* = 2/15 stand. NO PUBLISHING — vault
only.** Evaluator: `d1_operational_check.py`, sections A/B/C/D/D3/E/F (session
scratchpad, path in header); every number above is from the final runs this session,
and the §5 budget values were computed TWICE by independent code paths (Section A's
scan and Section D/E's independent selecting-ξ search) with exact agreement.
