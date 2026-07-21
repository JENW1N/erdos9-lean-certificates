# FABLE_S21_A1 — ADVERSARIAL AUDIT of Theorem S2-1's core, §1.2(a)–(e)
(2026-07-18, night. TASK A1 of the §74 audit gate. Posture: FAIL-CLOSED, default
REFUTE. Sources re-read from disk this session, display level: FABLE_REENG_S2_ROUTES
(the target), FABLE_REENG_S3_INTRINSIC, FABLE_REENG_S1_MAP, FABLE_REENG_VERDICT,
FABLE_CORNER_VERDICT, LEMMA_W13_PROOF §§1–6 (full), WGEN_PIECEWISE (full),
PHASE2II_BLUEPRINT §5, SQUAD_B1_DERIVATION §§1–5, SQUAD_B3_DIGITAL_CLOSURE §§2–4,
ERDOS9_NEW_CANON §§2–5, AUDIT_GM2 (full), THEOREM_FB2 §0. Grades fail-closed:
CONFIRMED / CONFIRMED-with-repair / OPEN-as-declared / REFUTED. This file is the
only write. NO PUBLISHING — vault only.)

## §0. VERDICT UP FRONT

**AUDIT PASSES — no kill found on any of (a)–(e).** Theorem S2-1 stands at its
claimed grade (PROVED-route, pending its own declared checkpoints C1–C5), with:

- **(b) the v₂ one-liner: CONFIRMED, and strictly stronger than stated** — it covers
  every shift type in the restricted expansion by a divisibility argument that does
  not even need the parametrization (§2).
- **(a) coverage: CONFIRMED in structure.** The "where does the corner mass GO"
  question has a clean answer: nowhere — and nothing requires it to go anywhere.
  Var*_ε is a complete Parseval ledger for its own detector; the corner mass was a
  property of the OTHER functional. Internal mass accounting of the restricted
  ledger closes exactly (§1).
- **(c) stratified regrouping with the floor: CONFIRMED-with-repair.** The exact
  absorbability computation redone here (§3) verifies the mechanism with uniform
  fixed margins — but §1.2(d) bullet 1's literal range claim ("ϑ_i < ϑ_j+ϑ_s−2/15:
  UNCONDITIONAL") is FALSE at its boundary and must be repaired at C4 to the
  operative two-range partition (ϑ_i < ρ₀ unconditional / ϑ_i ∈ [ρ₀, ϑ_j]
  hypothesis), which the file's own second bullet and the adjudicator's §1 cover
  check already provide. Non-fatal; wording-level; repair is one line.
- **(d) P2-1 c → 0: CONFIRMED.** The split and diagonal are verbatim grid-agnostic
  against the sources (§4).
- **(e) uniformity/edge cases: CONFIRMED**, with the quantifier inventory in §5;
  ρ₀ is a legitimate fixed constant on (0, 17/60).
- **Inherited debts (shared with the §70 chain it replaces, NOT new):** FB-2 listed
  debts + G5 at [25/32, 21/26); the P5b/E7 edge sourcing near σ = 1 for the c → 0
  leg; GM2's single CITED import (Chen Prop 3.1). Itemized in §6. The headline
  "no hypothesis at ζ, none below x^{ρ₀}" is TRUE as a statement about hypotheses;
  the unconditional half rests on the named CITED theorems above, same as before.
- **One audit bonus for C2** (the only checkpoint with analytic content): a
  rotation-reduction observation (§1.3) that reduces the restricted-interval census
  to the banked interval-shape problem plus a unit rotation mod q — supporting
  S2's "same issue class as banked B1 §5.2" assessment with a mechanism, not just
  an analogy.

---

## §1. Attack (a) — COVERAGE. Verdict: CONFIRMED in structure; C2 stays open as declared.

### 1.1 The mass-conservation challenge dissolves at identity level

The tasking demanded: "the corner carried Θ(1) budget share — where does that mass
GO under restriction? It must be recovered by the restricted grid's own cells, not
silently dropped." Adversarial finding: **the demand is based on a false premise,
and S2-1 does not need to meet it.** The corner's 8.74·10⁻⁴·c₁·L⁴x (S1 §1.2) is a
share of the budget of (REQ″) for the FULL detector G on E = [2, L]. Var*_ε is a
different quadratic functional with its own exact windowed-Parseval chain
(B1 §2 (★) run with G_ε), its own expansion (B1 §4 (E) is pure algebra on
|G_ε|⁴ = (Ā_ε + 2Re W_ε)² — verified against SQUAD_B1 §4 / SQUAD_B3 §2: no step
references the grid's lower endpoint), and its own frequency support. Nothing is
dropped from ITS ledger; there is no conservation law linking the two ledgers; and
the consumer (Chebyshev at mean M_ε) only ever consumes Var*_ε. S3's L3-refutation
("dropping the shifts re-prices them at the sieve constant") is scoped to
decompositions of the FULL Var* — its premise "B2 Thm 1 is an equality" is an
equality for THAT detector. The adjudicator's §1 reconciliation is correct and was
re-verified here at display level.

### 1.2 Internal mass accounting of the restricted ledger (numerical)

Verified closure of the restricted grid's own books:
- |ℰ_ε| = Σ_{a≥εA}(L−a) = (L−εA)²/2 = Ā_ε²/2 ✓ (matches full-grid shape).
- Level masses: for j ≥ εA, the restricted level-j cells are SUBSETS of the
  full-grid level-j cells (all four exponents of a min-≥-εA pair are ≥ εA
  automatically; the full grid's extra population at level j — carry-promoted pairs
  with min(a,a′) < εA < v₂(k) — is absent, which only helps an upper-bound
  currency). Level mass ≤ c_j(L−j)³; total Σ_{j≥εA}(L−j)³ = (L−εA)⁴/4 = Ā_ε⁴/4 ✓
  — exactly the (REQ″_ε) normalization o(Ā_ε⁴x). C3's "≍ Ā_ε⁴ shape" checks.
- Detection: Ā_ε = (1−ε/θ)L(1+o(1)), and at ε = 2/15 (ρ₀, δ → 0): ε/θ = 8/25, so
  Ā_ε ≈ (17/25)Ā and the mean² rescales by (17/25)⁴ ≈ 0.19 — a Θ(1) constant, as
  C5 expects. Mean M_ε(N) ≍ Ā_ε²𝔖 → ∞ ✓; Chebyshev #{R_ε = 0} ≤ 4Var*_ε/(c²Ā_ε⁴)
  = o(x) ✓. Any witness with a, b ≥ εA is a witness for #9 ✓.
- Sub-grid monotonicity of every unconditional bound consumed (C1's content,
  spot-verified against sources): Term 1 ≤ 1.51Ā_ε²x𝓛 (B1 §4 proof verbatim);
  Term 2 + 𝒟-block ≤ 1.3·10⁴Σ₂Ā³x (B1 §6 is absolute-value currency, so the
  sub-grid sum is a subsum; and o(Ā⁴x) = o(Ā_ε⁴x) since Ā = Ā_ε/(1−ε/θ) with
  1−ε/θ fixed) ✓; ν̃ ≤ 48 off 𝒟 (counts over the full grid majorize sub-grid
  counts) ✓; (ARC_{j,s}) and the diagonal stream are cell-local (B3 §2.2, §3) ✓.

### 1.3 C2 (census on the shifted interval) — open as declared, plus a reduction

C2 remains the one checkpoint with analytic content. Audit contribution: for odd
q ≤ P, the restricted shift multiset is h = 2^a + 2^b, a, b ∈ [εA, L]
= 2^{εA}·{2^{a′}+2^{b′} : a′, b′ ∈ [0, L−εA]}, and 2^{εA} is a UNIT mod q. So the
restricted local census factor at N is the [0, (1−ε/θ)L]-interval census factor at
2^{−εA}N mod q: **a simultaneous class rotation mod every odd q, i.e. a
permutation of the census-value distribution over N (CRT), preserving floors and
frequencies.** (2-part: 4 | h in both grids since εA ≥ 2 ✓.) Hence C2 reduces to:
(i) the banked interval-shape census question at length (1−ε/θ)L instead of L−1 —
the "same issue class as B1 §5.2" claim, now with a mechanism; (ii) partial-orbit
effects for d_q ≫ A, present IDENTICALLY in the banked full-grid computation.
The x-dependence of the rotation (εA grows with x) affects WHICH permutation, not
the distribution; E9-CONC's 𝔰-floor machinery is class-distributional. This does
not close C2 (the shorter length changes O(·) constants and the floors must be
re-certified) but it removes the "qualitatively new failure mode" worry.

---

## §2. Attack (b) — the one-liner. Verdict: CONFIRMED (airtight, stronger than stated).

The claim needs v₂(k) ≥ εA for every nonzero frequency in the restricted
expansion. S2's stated proof (exact valuations of the two parametrized summands +
carries only raise v₂) is correct but unnecessarily specific. The robust form:

    Every generator frequency 2^a(2^g−1), a ≥ ⌈εA⌉, lies in 2^{⌈εA⌉}ℤ, and
    2^{⌈εA⌉}ℤ is closed under integer linear combinations.

Hence ALL of the following lie in 2^{⌈εA⌉}ℤ, with no case analysis:
- Term-2 (single-difference) frequencies 2^a(2^g−1) ✓;
- Term-3 pair differences 2^a(2^g−1) − 2^{a′}(2^{g′}−1), including every
  degeneration: g = g′ (k = (2^g−1)·2^{min(a,a′)}·(2^{|a−a′|}−1)), a = a′
  (k = 2^a(2^g − 2^{g′}), v₂ = a + min(g,g′) — carry-promoted, still ≥ εA),
  cross terms of any pairing of the four exponents (any signed combination of
  members of 𝒩_ε, each divisible), and the 𝒟-family (±2^v(2^g−1), v ≥ εA) ✓;
- the diagonal k = 0 is excluded to Term 1 by definition ✓.
Note (Re W_ε)² ≤ |W_ε|² (B1 §4) confines Term 3 to differences h − h′; even
sum-type frequencies h + h′, if any variant ever produced them, are divisible.

Consequences re-verified: v₂(k) ≥ εA ⟹ |k| ≥ 2^{εA} = x^ε; cell index
j = v₂(k) ≥ εA (P1 §2's cells are indexed by exact v₂); window y = 2^{j+s} ≥ x^ε;
upper edge j + s ≤ log₂|2k| ≤ θA + 2 (|k| ≤ 2·2^L), the same O(1) slop the full
pipeline carries. **The corner {ϑ_j + ϑ_s < 2/15} is empty of 𝒦*_ε: CONFIRMED.**
No shift type escapes; there is nothing left to attack on (b).

---

## §3. Attack (c) — stratified regrouping with the floor. Verdict: CONFIRMED-with-repair.

### 3.1 The absorbability computation, redone exactly

Setting (W13 §5.2–5.4, WGEN §2): per dyadic zero-block at height T₁ ≤ x/y, the
level-j family splits by primitive conductor 2^i, i ≤ j (W13 §5.1: zeros of
imprimitive = zeros of primitive, Euler factor ≡ 1 for 2 | cond; AUDIT_GM2 (1):
induced character = primitive core as a function on ℤ — descent verified). Slice i
is inserted at product 2^i·T₁ ≤ 2^i·x/y = x^{1+ϑ_i−ϑ_j−ϑ_s}; the insertion is
pointwise in σ under the dσ-integral (WGEN §2.1), so per-slice exponents b_i(σ)
are legitimate. Slice-i integrand on the dominant block:
exp[(1−σ)(b_i(σ)(1+ϑ_i−ϑ_j−ϑ_s) − 2)𝓛]·𝓛^{A₀}.

**Range U (unconditional), ϑ_i < ρ₀:** every restricted cell has
ϑ_j + ϑ_s ≥ ϑ_j ≥ ε = 2/15 + ρ₀ + δ, so the product exponent is
≤ 1 + ρ₀ − ε = 13/15 − δ. The envelope consumed is the CANON family envelope
(ERDOS9_NEW_CANON §5: Ingham | GM2 15/(5σ+3) | Chen | Huxley | Jutila | edge),
sup b_env = 30/13 at σ = 7/10. Scope check performed (the audit's main potential
kill, K1/K2): **GM2 is a hybrid (qT)-form theorem for the 2-power family at every
modulus** (AUDIT_GM2: CONFIRMED, b = 15/(5σ+3) on [7/10, 4/5], ε-form with
sup σ = 4/5 < 1, imprimitivity descent verified; single CITED import Chen
Prop 3.1) — NOT a ζ-only bound. So the slice-family at modulus 2^i is covered for
every i, and the margin is

    δ₀ ≥ 2 − (30/13)(13/15 − δ) = (30/13)δ > 0,

FIXED, uniform in the slice i, the cell (j,s), and the smoothing depth c — this
c-uniformity is exactly the floor's payload, and it survives the exact re-run.
Numerically: (30/13)(13/15) = 2 exactly (the audited identity behind 2/15 = 1 −
2/b₀), so the margin is linear in δ with slope 30/13 ✓. Edge piece σ ∈ [6/7, 1−η):
the Huxley-form b ≤ 21/11 gives margin ≥ 2 − (21/11)(13/15) = 39/55 ≈ 0.71 —
comfortable; ε-absorption on the interior pieces: every bump ϵ/(1−σ) is the
WGEN §3 arithmetic verbatim (window bounded away from σ = 1 on each ε-form piece).

**Range H (hypothesis), ϑ_i ∈ [ρ₀, ϑ_j]:** DH-pow gives b_eff = 2 + τ after
absorption (legitimate: 𝒲 = (1/2, 25/32) has 1 − σ > 7/32, bump ≤ 32ϵ/7).
Product exponent ≤ 1 − ϑ_s (since ϑ_i ≤ ϑ_j), so the margin is
δ ≥ 2 − (2+τ)(1−ϑ_s) = 2ϑ_s − τ(1−ϑ_s) ≥ 2c − τ > 0 per fixed c with τ < 2c —
matching W13 §8.3's ε < 2c/(1−c) prescription ✓. σ ≥ 25/32: FB-2 tier (ii)
(re-read THEOREM_FB2 §0: hybrid (qT)^{2(1−σ)+ε} for q = 2^j, all j — power
conductors in scope) covers [25/32, 21/26) with 1 − σ ≥ 5/26 (ε-absorbable);
Jutila 2 on [21/26, 5/6] and Huxley ≤ 2 above are unconditional; zero-free edge
and exceptional-zero discharge (Iwaniec Thm 2, conductor-|8 reals, β* < 1) are
slice-uniform and b-free ✓.

**Coverage:** [0, ρ₀) ∪ [ρ₀, ϑ_j] = [0, ϑ_j] — nothing falls through (the
adjudicator's §1 arithmetic, re-checked). **Bookkeeping:** ≤ j + 1 ≤ A ≈ 𝓛/log 2
slices, each bounded as above; the slice sum costs one factor 𝓛, absorbed against
e^{−δ₀η𝓛} (η𝓛 ≥ c₂𝓛^{1/4}(log 𝓛)^{−3/4} beats every log power — W13 §5.5) ✓.
Boundary term at β = 1/2: raw RvM per slice, Σ_i x^{−1}·2^{i+1}T₁𝓛 ≤ x^{−ϑ_s}𝓛²
(geometric in i) — imposes only c > 0 ✓. Octave absorption: sup_σ b(σ)(1−σ) is
product-exponent-free; envelope value ≤ 1 + τ/2 < 3/2 (WGEN §4.2), DH-pow slices
(2+τ)(1−σ) ≤ 1 + τ/2 ✓. β < 1/2 bucket: count ≪ 2^iT₁𝓛 per slice, geometric,
same as W13 §5.4 ✓.

### 3.2 THE REPAIR (mandatory at C4, non-fatal)

§1.2(d) bullet 1 literally asserts UNCONDITIONAL absorbability for ALL
ϑ_i < ϑ_j + ϑ_s − 2/15. **False at the boundary:** a slice at
ϑ_i = ϑ_j + ϑ_s − 2/15 − 1/A has margin ≍ b₀/A, i.e. savings x^{margin·(1−σ)-scale}
= 2^{O(1)} = Θ(1) — not absorbable. The theorem is unaffected because the
operative partition is the two-bullet OVERLAP (U at ϑ_i < ρ₀ with margin
(30/13)δ; H at ϑ_i ≥ ρ₀ with margin ≥ 2c − τ), exactly as the adjudicator's §1
records ("the two ranges overlap, nothing falls through"). C4's write-out must
use the ρ₀-split, NOT the 2/15-split, as the partition of record, and must state
the margins. (If a future variant wants the wider unconditional range, it must
either keep a δ′-buffer — ϑ_i < ϑ_j + ϑ_s − 2/15 − δ′ — or charge the buffer
zone to DH-pow, which the ρ₀-split already does.)

---

## §4. Attack (d) — P2-1's c → 0 on the restricted family. Verdict: CONFIRMED.

Re-read PHASE2II §5.2 (Theorem P2-1) and B3 §4.3 against S2 §1.2(c):
- (REQ″)'s sufficiency chain is CELL-LOCAL: per cell, |CELL_{j,s}| ≤
  κs²2^{−s}[1.51x𝓛 + |Φ_{j,s}-complete|] via Fejér arc positivity at level j
  (B3 §3, §4.3) — no step couples different j or requires the cell system to
  reach j = 2. On the restricted system the same majorization yields (REQ″_ε)
  with the sum over j ≥ εA only, plus the diagonal stream
  Σ_{j≥εA,s} 1.51κs²2^{−s}x𝓛 = O(xL𝓛) = o(Ā_ε⁴x) ✓.
- Shallow stream, re-computed: Σ_{j≥εA}Σ_{s<cA} c₁s²x ≤
  c₁x·(1−ε/θ)L·(cA)³/3·(1+O(c/θ)) = (1−ε/θ)(c/θ)³(c₁/3)L⁴x(1+o(1)) — matches
  S2's display (their K = c₁; the (1+c/(4θ)) fringe factor of the full grid only
  shrinks under the floor since the top-fringe triangle loses its low-j part) —
  **→ 0 as c → 0** ✓.
- Deep stream: consumes (W_c) only on {j ≥ εA, s ≥ cA, j+s ≤ θA} — supplied by
  §3's stratified insertion under DH-pow with per-fixed-c uniform rates (the o(·)
  in W-GEN-STRAT is 𝓛^{−9}-grade per fixed c, uniform over the sub-tower, as
  P2-1's remark (b) requires) ✓.
- The diagonal (c → 0 double limit): PHASE2II §5.2's proof and remark (d) ("the
  proof uses nothing about HOW (W_c) is proved") — verified verbatim; the limit
  is over the limsup bound (c/θ)³-scale, grid-shape enters only through the
  PREFACTOR (1−ε/θ) ≤ 1. **P2-1 is untouched, as claimed in S2 §6(ii-d).** ✓

The S2-2-adjacent worry (does the restricted family {W-restricted(c) : c → 0}
smuggle back a sub-record window demand?) — checked: every consumed cell has
window y = 2^{j+s} ≥ x^ε = x^{2/15+ρ₀+δ}, STRICTLY above the Guth–Maynard record
window for every c; the c → 0 limit thins occupancy (s small), never the window.
Consistent with S3-A's scope (no positive kernel on sub-x^{2/15} shifts is ever
formed) — the adjudicator's scope-disjointness argument re-verified.

---

## §5. Attack (e) — uniformity and edge cases. Verdict: CONFIRMED.

- **ρ₀ a fixed constant:** legitimate on ρ₀ ∈ (0, θ − 2/15) = (0, 17/60), stated
  in S2 §1.2. Needed: ε < θ for Ā_ε = Θ(A) (at ε = θ the detector empties). All
  margins are Θ(δ) with constants depending on (ρ₀, δ, c) only through fixed
  choices — no hidden x-dependence found.
- **Quantifier order:** ρ₀, δ fixed → ε fixed → hypothesis (DH-pow) quantified
  over {(i, T) : 2^i ≥ x^{ρ₀}, T ≥ 2} → per fixed c choose τ < 2c and the
  per-piece ϵ's → x → ∞. The F1 x-free form: consumed instances have
  2^iT₁ ≤ x^{1−ϑ_s} ≤ x and 2^i ≥ x^{ρ₀}, hence 2^i ≥ (2^iT₁)^{ρ₀}; so the
  x-free hypothesis "q ≥ (qT)^{ρ₀}" covers the consumed range — verified,
  F1's equivalence claim is sound in the consumed direction (the only direction
  used).
- **A-boundary:** E_ε = [⌈εA⌉, L]: h ≤ 2^{L+1} ≤ 2x^θ < x/4 (B1 §1.1 window
  fact) unchanged ✓; 4 | h preserved (⌈εA⌉ ≥ 2, used at B1 §8.2) ✓; Ā_ε integer
  rounding is O(1) ✓. Cell edge j + s ≤ θA + O(1): same slop as the full
  pipeline (W13 §1.4 edge bookkeeping) ✓.
- **δ-dependence:** the unconditional margin (30/13)δ degrades as δ → 0 with
  constants C(δ) — fine for fixed δ; nothing sends δ → 0.
- **Consumer (C5):** E9-CONC's τ-uniform Chebyshev and 𝔰-floor consume only
  Var*_ε = o(Ā_ε⁴x) and a mean floor at Ā_ε² — constants rescale by fixed
  (1−ε/θ)-powers ✓ (pending C2's floor re-certification, §1.3).

---

## §6. Inherited debts (shared, declared, NOT new to S2-1) + what was NOT verified

Carried by the restricted chain exactly as by §70's chain (list for the canon
fold's honesty; none differentiates the two reductions):
1. FB-2 tier (ii) listed debts + G5 on the wedge σ ∈ [25/32, 29/37) (THEOREM_FB2
   §0; used by both (DH-pow)'s window edge 25/32 and W-DH‴'s).
2. The P5b/E7 edge: a b ≤ 2-grade log-power (or multiplicative-ε) family bound
   near σ = 1 for the c → 0 leg (THEOREM_FB2 §0 flags AUDIT_WGENPW F1b =
   EDGE_RESOURCE E7 as still unsourced for the ∀c > 0 payout; W-GEN″'s
   unconditional c > 2/15 leg is PRIMARY via Jutila Math. Scand. (1.7)).
   S2_ROUTES does not name this flag; the C4 write-out should carry it forward
   explicitly.
3. GM2's single CITED import (Chen Prop 3.1, primary PDF) — inside the
   unconditional envelope both chains consume.
4. Siegel–Walfisz ineffectivity via S* (B1 §5.1) — pipeline-wide, unchanged.

NOT verified here (out of A1 scope, or open by construction): checkpoints C1–C5
themselves (C2 first, with §1.3's reduction as an aid); Theorem S2-2's proof
(separate audit task; its role in §1.2 is motivational only — no step of
(a)–(e) consumes it); the B1/B3/P1 banked interiors beyond the displays quoted
(CITED-W discipline); FB-2's own gate files.

## §7. Fail-closed inventory

CONFIRMED by re-derivation here: §1.2 mass accounting (level-mass identity
(L−εA)⁴/4 = Ā_ε⁴/4; sub-grid monotonicity inventory); §2 divisibility-closure
form of the one-liner, all shift types; §3.1 stratified margins ((30/13)δ on
range U — including the exactness check (30/13)(13/15) = 2; 2c − τ on range H;
boundary, octave, β < 1/2, exceptional-zero slice-uniformity; slice-sum log);
§4 restricted P2-1 arithmetic ((1−ε/θ)(c/θ)³ prefactor; window floor
y ≥ x^{2/15+ρ₀+δ} in the c → 0 limit); §5 quantifier inventory and F1-form
implication. CONFIRMED-with-repair: §1.2(d) bullet 1's range claim (§3.2 —
mandatory rewording at C4, ρ₀-partition of record). OPEN-as-declared: C1–C5
(C2 the only analytic one; §1.3 contributes a reduction). REFUTED: nothing —
the audit's kill-candidates (K1: ζ-only envelope misapplied to growing
conductor slices; K2: family envelope weaker than 30/13 forcing a larger floor;
mass-conservation objection to (a); boundary-slice margin collapse as a
theorem-killer) each died against the banked record (AUDIT_GM2's hybrid family
scope; the ρ₀-overlap partition) — dispositions in §§1, 3.

**BOTTOM LINE: the audit gate of FABLE_REENG_VERDICT §3 item 1 is PASSED for
S2-1 §1.2(a)–(e)** — at PROVED-route grade, checkpoints C1–C5 still owed, one
wording repair owed at C4, inherited debts itemized. The re-reduction
"#9 ⟸ (DH-pow)" may proceed to C2 per the adjudicated gate order. (S2-2's
audit remains a separate gate before any canon fold.)

NO PUBLISHING — vault only.
