# FABLE_REFOLD_C4 — W-GEN-STRAT: the conductor-stratified W-GEN write-out, WITH the mandatory ρ₀-split partition repair (census-repair work-list item C4)

(2026-07-21, session b3ba2db7, executing item C4 of the §95 refold work-list
(MATH_NOTES §95; FABLE_CENSUS_VERDICT §5.3; FABLE_S21_VERDICT §6.3 with the
mandatory amendments §7.1 [partition of record] and §7.2 [P5b/E7 naming]).
Inputs read this session: FABLE_CENSUS_VERDICT (full), FABLE_S21_A1 (full),
FABLE_S21_VERDICT (full), FABLE_REENG_S2_ROUTES (full), WGEN_PIECEWISE (full),
SOL2_C4_CONDUCTOR_STRATIFIED_AUDIT (full; its Lean certificate
SOL2_C4ConductorStratifiedAudit.lean is the machine check of the exponent
arithmetic consumed below), LEMMA_W13_PROOF §§5–6, THEOREM_FB2 §0,
EDGE_RESOURCE findings ledger, AUDIT_WGENPW §§G–H + ledger, ERDOS9_NEW_CANON §5,
FABLE_CENSUS_R1 §4.4, FABLE_CENSUS_CAVEAT (scope wording), FABLE_MASTER_CHAIN
§§0–1, FABLE_S21_A2 §7 / A3 §6 (C4-adjacent mandates), MATH_NOTES §§74, 77, 95.
Grades fail-closed: PROVED / PROVED-numerics / CONDITIONAL / GAP / REFUTED,
verified on the full object; the expected answer is never used as input.
This file is the only workspace write. NO PUBLISHING — vault only.)

## §0. VERDICT UP FRONT

**C4 is EXECUTED.** Theorem W-GEN-STRAT is written out below (statement §2,
proof §3) under the stratified insertion exponent α_i = 1 + ϑ_i − ϑ_j − ϑ_s,
with:

1. **The partition of record = the ρ₀-split** (A1 §3.2; S21_VERDICT §7.1;
   CENSUS_VERDICT §5.3) — displayed in the statement itself (§2, display
   (P-ρ₀)). The old 2/15-split ("ϑ_i < ϑ_j + ϑ_s − 2/15: UNCONDITIONAL",
   FABLE_REENG_S2_ROUTES §1.2(d) bullet 1) is **REFUTED at its boundary** and
   is NOT used anywhere in this write-out; the refutation display and the
   repair mechanics are §4. This choice is load-bearing: the boundary slice of
   the 2/15-split has margin ≍ b₀/A, i.e. savings Θ(1) — not absorbable.
2. **The σ → 1 edge bounds NAMED** (S21_VERDICT §7.2): the consumed edge is
   **P5b** = Jutila, Math. Scand. 41 (1977), Thm 1 display (1.7)
   (multiplicative-ε, log-free, PRIMARY; per-fixed-c form), and the standing
   flag **E7** (= AUDIT_WGENPW F1b = EDGE_RESOURCE E7: the c-uniform
   b ≤ 2-grade edge bound near σ = 1, candidate Wang 1986 per Pintz) is
   CARRIED, not discharged — §3.3 and §7. W-GEN-STRAT as stated consumes only
   the per-fixed-c form.
3. **Uniform fixed margins, machine-checked:**
   δ₀ := min{ (15/13)(δ + c), (3c + c²)/2 } > 0, uniform in the slice i, the
   cell (j,s), σ, and the octave (SOL2_C4 (2.10)/(2.13), Lean-verified;
   coarser audit-of-record forms (30/13)δ and 2c − τ per A1 §3.1).
4. **Census interface clean:** W-GEN-STRAT consumes NO census input (it lives
   entirely in the variance chain, which the census repair verified untouched
   — CENSUS_VERDICT §0 condition (c)); its consumers must run into the
   REPAIRED §95 constants of record, itemized in §5.
5. **Every downstream consumer of the old (refuted) partition is listed with
   its disposition** (§6), with ready-to-insert amendment text for the
   canon-maintenance pass.
6. **Dial unmoved:** b* = 30/13 at σ = 7/10, c* = 2/15. W-GEN-STRAT is
   CONDITIONAL on (DH-pow); the unconditional dial is untouched.

Grade of the theorem: **mechanism PROVED (Lean-checked exponent arithmetic);
statement CONDITIONAL on (DH-pow); inputs PROVED-MOD-LISTED-DEBTS** (the
debts inventoried in §7 — FB-2 tier (ii) + G5 on its wedge, Chen Prop 3.1
CITED inside the GM2 envelope, the P5b/E7 edge flag, SW-via-S* chain-wide).
This file is PENDING-AUDIT (canon discipline).

---

## §1. Setting, notation, and the symbol-collision ledger

Throughout: x → ∞, 𝓛 := log x, A := log₂ x, θ := 5/12, L := ⌊θA⌋,
b₀ := 30/13, λ₀ := 1 − 2/b₀ = 2/15, θ − λ₀ = 17/60. For an integer r ≥ 0
write ϑ_r := r/A, so 2^r = x^{ϑ_r}. Cells (j,s) carry window
y := 2^{j+s} = x^{ϑ_j+ϑ_s}; T₀ := x/y; dyadic zero-blocks 1+|γ| ∈ [T₁, 2T₁),
T₁ ≤ x. Φ_{j,s}(x) is the completed cell aggregate of B3 §2/§4.3 (the
completion device is grid-independent; the restriction enters only through
WHICH cells are demanded — FABLE_S21_A3 §5). N_q(T, σ) := Σ_{χ mod q} N(σ,T,χ);
Σ* restricts to primitive characters.

**Fixed parameters and quantifier order (A1 §5, with the SOL2_C4 §6.2
correction):** fix

    ρ₀ ∈ (0, 17/60),   δ ∈ (0, 17/60 − ρ₀),   ε := 2/15 + ρ₀ + δ < θ;

then the hypothesis (DH-pow) is quantified over {(i, T) : 2^i ≥ x^{ρ₀}, T ≥ 2};
then per fixed smoothing depth c ∈ (0, θ − ε) choose τ := c/2 (any τ < 2c
works; W13 §8.3's ε < 2c/(1−c) prescription) and the per-piece ϵ's of §3;
then x → ∞. The restricted tower at depth c is

    𝒯_ε(c) := { (j, s) : ϑ_j ≥ ε,  ϑ_s ≥ c,  ϑ_j + ϑ_s ≤ θ }

(nonempty iff c < θ − ε; SOL2_C4 §6.1). Conductor-slice exponent, per cell:

    α_i := 1 + ϑ_i − ϑ_j − ϑ_s      (the insertion product is 2^i T₁ ≤ x^{α_i}).

**Symbol-collision ledger (this file, mandatory reading before quoting):**
- ε (no subscript) = the exponent floor 2/15 + ρ₀ + δ of the restricted grid
  (S2-1's ε). It is NOT the census-repair tail parameter.
- The §95 repaired census constants are written (τ_c, ε_c) here:
  τ_c = 0.8, ε_c = 0.2, c_F = (1−ε_c)τ_c = 0.64, δ_total ≤ 0.0273 (§5).
- τ (no subscript) = the (DH-pow) ε-form bump consumed at τ = c/2.
- δ (no subscript) = the fixed floor margin in ε; δ_total is census-side only.
- η_X = the zero-free edge width of W13 §5.5 (η_X𝓛 ≫ 𝓛^{1/4}(log𝓛)^{−3/4}).

## §2. THEOREM W-GEN-STRAT (statement of record)

**Hypothesis (DH-pow)** (FABLE_REENG_S2_ROUTES §1.2(d), quantifiers per
S21_VERDICT §4): for every sufficiently small τ > 0,

    Σ*_{χ mod 2^i} N(σ, T, χ)  ≪_τ  (2^i T)^{(2+τ)(1−σ)} 𝓛^{A₀}
    uniformly for σ ∈ (1/2, 25/32), T ≥ 2, and 2-power conductors 2^i ≥ x^{ρ₀}.

(Consumed at τ = c/2 per fixed c. The x-free reformulation q ≥ (qT)^κ covers
the consumed range — A1 §5 — but the exponent converts: q ≥ x^{ρ₀} forces
q ≥ (qT₁)^{12ρ₀/17} on the consumed blocks, equivalence is qualitative only,
SOL2_C4 §6.3.)

**THEOREM W-GEN-STRAT.** Fix ρ₀ ∈ (0, 17/60), δ ∈ (0, 17/60 − ρ₀), and set
ε := 2/15 + ρ₀ + δ. Assume (DH-pow). Then for every fixed c ∈ (0, θ − ε),
uniformly over the restricted tower 𝒯_ε(c):

    |Φ_{j,s}(x)|  ≤  C(ρ₀, δ, c) · 2^s x 𝓛^{−9}  +  1.51 · x𝓛,

i.e. the cell family (W_c) holds on the restricted tower for every fixed
c > 0, with the 𝓛^{−9}-grade error uniform over the sub-tower per fixed c —
exactly the shape Theorem P2-1 remark (b) consumes. **No hypothesis at ζ, and
none at any conductor below x^{ρ₀}, is consumed anywhere.**

**THE PARTITION OF RECORD (P-ρ₀)** — mandatory, load-bearing; A1 §3.2,
S21_VERDICT §7.1. With i₀ := ⌈ρ₀A⌉, the conductor slices 0 ≤ i ≤ j of every
cell are covered by exactly two ranges, split at the CONDUCTOR FLOOR (not at
the cell-dependent 2/15-line):

    ┌─────────────────────────────────────────────────────────────────────┐
    │  Range U:  0 ≤ i < i₀   (⟹ ϑ_i < ρ₀; ζ = the i = 0 slice included) │
    │            UNCONDITIONAL via the canon family envelope, sup b₀=30/13 │
    │            α_i < 1 + ρ₀ − ε − c = 13/15 − δ − c                      │
    │            margin  2 − b₀α_i > (30/13)(δ + c);                       │
    │            after ε-absorption  δ_i(σ) ≥ (15/13)(δ + c) > 0.         │
    │                                                                     │
    │  Range H:  i₀ ≤ i ≤ j   (⟹ ϑ_i ∈ [ρ₀, ϑ_j])                        │
    │            charged to (DH-pow) at τ = c/2 on σ ∈ (1/2, 25/32);      │
    │            σ ≥ 25/32 unconditional-mod-debts (§3.3);                 │
    │            α_i ≤ 1 − ϑ_s ≤ 1 − c;                                    │
    │            margin  δ_i(σ) ≥ 2 − (2 + c/2)(1 − c) = (3c + c²)/2 > 0. │
    │                                                                     │
    │  Coverage: [0, ρ₀) ∪ [ρ₀, ϑ_j] = [0, ϑ_j] — complete; the U-range's │
    │  validity extends past ρ₀ (since ρ₀ < ϑ_j + ϑ_s − 2/15, as          │
    │  ϑ_j + ϑ_s ≥ ε + c > 2/15 + ρ₀), so the ranges OVERLAP — nothing    │
    │  falls through (S21_VERDICT §8 re-check).                            │
    └─────────────────────────────────────────────────────────────────────┘

NOT the 2/15-split: the range claim "ϑ_i < ϑ_j + ϑ_s − 2/15: UNCONDITIONAL"
is FALSE at its boundary and is refuted in §4. Any wider unconditional range
must either carry a δ′-buffer or charge the buffer zone to (DH-pow) — which
(P-ρ₀) already does.

Unconditional inputs consumed: the canon family envelope (ERDOS9_NEW_CANON §5;
sup b_env = 30/13 at σ = 7/10, GM2 hybrid at every 2-power modulus — AUDIT_GM2
CONFIRMED, NOT ζ-only) on range U; FB-2 tier (ii) (+G5 only on [25/32, 29/37))
+ Jutila (Acta Arith. 32) + Jutila (Math. Scand. 41) on σ ≥ 25/32; RvM at
β = 1/2; Iwaniec Thm 2 zero-free edge + the effective exceptional-zero
discharge (β* < 1 absolute over χ₋₄, χ₈, χ₋₈).

## §3. Proof

### 3.0 Per-cell reduction [banked; grid-shape-agnostic]

Fix a cell (j,s) ∈ 𝒯_ε(c). The chain §3.1 → §3.3 → §4 of LEMMA_W13_PROOF
(exact identity B_{j,s} = Ĉ*(0) + Φ_{j,s}; discretization; model/χ₀
bookkeeping with M_{χ₀} = y′ + O(y𝓛^{−7})) reduces the cell bound to the core
estimate

    (CORE)   Σ_{χ mod 2^j} ∫_{I_x} |W̃_χ(u)|² du  ≪  C · x y² 𝓛^{−14},

and §§5.1–5.2 there (explicit formula per character; Selberg pair-integral
assembly, repaired weights per LEMMA_W13_REPAIR R1.7/R2.6/R4.3) reduce (CORE)
to the zero-sum display

    (5.2.1)  Σ_{χ mod 2^j} Σ_{ρ_χ: |γ|≤x} x^{2β−1} m(γ)²,   m(γ) = min(y, x/(1+|γ|)),

to be bounded per dyadic block T₁ via the σ-integral insertion site

    𝓛 ∫_{1/2}^{1−η_X} x^{2(σ−1)} N(2T₁, σ) dσ + x^{−1} N(2T₁, 1/2).

No step of this reduction references the grid's lower endpoint (A1 §1.1: the
(E)-expansion is pure algebra on |G_ε|⁴; the restricted books close exactly,
Σ_{j≥εA}(L−j)³ = Ā_ε⁴/4). All steps are c-free except where §3.2–§3.4 say
otherwise. [Consumed at CITED-W discipline; displays verified at source.]

### 3.1 Primitive-conductor stratification, pointwise in σ [PROVED]

Every χ mod 2^j is induced by exactly ONE primitive character of conductor
2^i, 0 ≤ i ≤ j (i = 0 ⟺ χ₀ ⟺ ζ), and zeros with σ > 0 coincide with the
primitive ancestor's (the Euler factor 1 − χ_prim(2)2^{−s} ≡ 1 when 2 | cond;
W13 §5.1; AUDIT_GM2 (1): induced = primitive core as a function on ℤ —
descent verified). Hence, with no multiplicity factor (SOL2_C4 (1.1)):

    Σ_{χ mod 2^j} Σ_{ρ_χ} F(ρ_χ)  =  Σ_{i=0}^{j} Σ_{χ* prim, cond 2^i} Σ_{ρ_{χ*}} F(ρ_{χ*}),

exactly j + 1 ≤ A + 1 slices. Slice i of block T₁ is inserted at product

    2^i T₁ ≤ 2^i T₀ = 2^i x/y = x^{α_i},   α_i = 1 + ϑ_i − ϑ_j − ϑ_s,

and the insertion happens under the dσ-integral, POINTWISE in σ (WGEN §2.1:
nothing downstream uses σ-constancy), so per-slice per-piece exponents
b_i(σ) are legitimate. The dominant-block integrand on slice i is

    exp[ (1−σ)(b_i(σ)·α_i − 2)𝓛 ] · 𝓛^{A₀}  =  exp[ −(1−σ)δ_i(σ)𝓛 ] · 𝓛^{A₀},
    δ_i(σ) := 2 − b_i(σ)·α_i,

with the 2T₁-vs-T₁ slack explicitly ≤ 2^{3/2} (SOL2_C4 (2.3)). Absorbability
of slice i ⟺ inf_σ δ_i(σ) > 0 with a fixed positive infimum.

### 3.2 Range U (i < i₀ = ⌈ρ₀A⌉): unconditional [PROVED arithmetic; envelope CITED/BANKED, mod-debts as listed]

i < ⌈ρ₀A⌉ ⟹ ϑ_i < ρ₀ (integrality, SOL2_C4 (2.6)), so on every cell of
𝒯_ε(c):

    α_i < 1 + ρ₀ − (2/15 + ρ₀ + δ) − c = 13/15 − δ − c.

Insert the canon family envelope (ERDOS9_NEW_CANON §5) — the availability
b_env(σ) for the 2-power family at EVERY modulus 2^i (this includes ζ as the
i = 0 slice at height T₁ ≤ x^{1−ε−c}; the family bounds at q = 1 are the ζ
bounds):

| piece | b_env(σ) | source | grade |
|---|---|---|---|
| [1/2, 7/10] | 3/(2−σ) ≤ 30/13 | Ingham/mean-value class (Chen (1.3) ε-form; Montgomery Topics 12.1) | PRIMARY-as-display |
| [7/10, 4/5] | 15/(5σ+3) ≤ 30/13 | **GM2** — hybrid (qT)-form at all 2-power moduli, sup σ = 4/5 < 1 (AUDIT_GM2 CONFIRMED; single CITED import Chen Prop 3.1) | PROVED-mod-CITED-import |
| [4/5, 1−η_X] | 2 + c/2 | **Jutila, Math. Scand. 41 (1977), Thm 1 (1.7)**: N_q(T,σ) ≪_c (qT)^{(2+c/2)(1−σ)}, 4/5 ≤ σ ≤ 1, T ≥ 1 — multiplicative-ε, log-free (= the P5b edge, §3.3 naming) | PRIMARY (EDGE_RESOURCE E1) |

Seam identity: 3/(2−σ)|_{7/10} = 30/13 = 15/(5σ+3)|_{7/10}; global sup
b_env = 30/13 at σ = 7/10 exactly (2 + c/2 ≤ 2 + θ/2 < 30/13 since
θ = 5/12 < 8/13). The sharper sub-pieces of the canon envelope
(Chen 4/(1+σ), Huxley 3/(3σ−1), Jutila-AA b = 2 on [21/26, 5/6]) remain
available but are NOT needed: the three-piece sub-envelope already has the
same sup. Raw margin, every σ, every slice i < i₀:

    δ_i(σ) ≥ 2 − b₀·α_i > 2 − (30/13)(13/15 − δ − c) = (30/13)(δ + c),

using the exact engine identity (30/13)(13/15) = 2 (the audited identity
behind 2/15 = 1 − 2/b₀). ε-absorption on the interior ε-form pieces: each has
σ bounded away from 1, so (qT)^ϵ absorbs with bump ϵ/(1−σ) (WGEN §3
verbatim); choose the per-piece ϵ's so that the absorbed bump τ₀ satisfies
τ₀·(13/15) ≤ (15/13)(δ + c) and τ₀ < 9/13 (keeps b < 3). Then (SOL2_C4
(2.9)–(2.10), Lean-checked):

    δ_i(σ) ≥ (30/13)(δ + c) − τ₀·α_i ≥ (15/13)(δ + c) > 0,

FIXED, uniform in i, (j,s), σ, and c-free in the sense required (the constant
depends on the fixed (ρ₀, δ, c) only). The edge piece consumes no ε-absorption
(log-free multiplicative-ε at fixed c). This is the floor's payload: the
uniform-in-slice margin survives the exact re-run (A1 §3.1's coarser record:
margin (30/13)δ against the raw envelope with α_i ≤ 13/15 − δ). Range U
includes the ζ slice and every fixed-conductor slice — in particular the
three real-primitive conductors 4, 8, 8 of §3.4's exceptional discharge.

### 3.3 Range H (i₀ ≤ i ≤ j): the hypothesis leg and the σ ≥ 25/32 layer [CONDITIONAL on (DH-pow); mod-debts as listed]

Here ϑ_i ≥ ρ₀ (the (DH-pow) conductor floor is met) and, since i ≤ j,

    α_i ≤ 1 + ϑ_j − ϑ_j − ϑ_s = 1 − ϑ_s ≤ 1 − c.

σ-partition of the strip, five pieces, debts scoped piece-by-piece:

1. **σ ∈ (1/2, 25/32): (DH-pow)**, instantiated at τ = c/2, i.e.
   b_eff = 2 + c/2. Legitimacy of the ε-form hypothesis shape: 𝒲 is bounded
   away from σ = 1 (1 − σ > 7/32, bump ≤ 32ϵ/7 — A1 §3.1). Margin
   (SOL2_C4 (2.13)): δ_i(σ) ≥ 2 − (2 + c/2)(1 − c) = (3c + c²)/2 > 0.
   [Coarser record form: ≥ 2c − τ for any τ < 2c.]
2. **σ ∈ [25/32, 29/37): FB-2 tier (ii)** — hybrid (qT)^{2(1−σ)+η'} for
   q = 2^i, all i (power conductors in scope; THEOREM_FB2 §0) — pending the
   FB-2 listed debts AND G5 (the x^{1/80}-thin wedge). Absorption: 1 − σ ≥
   1/5 on [25/32, 4/5), so η' = c/10 gives 2(1−σ) + η' ≤ (2 + c/2)(1−σ)
   (SOL2_C4 (3.5)); margin ≥ (3c + c²)/2 as in piece 1.
3. **σ ∈ [29/37, 21/26): FB-2 tier (i)** — same display, listed debts only,
   NO G5 (THEOREM_FB2 §0 tier (i) covers all σ ≥ 29/37). Same absorption and
   margin.
4. **σ ∈ [21/26, 5/6]: Jutila, Acta Arith. 32 (1977), Cor (1.5), k = 2**:
   b = 2, additive-ε, family form at modulus q — PRIMARY, debt-free.
   Absorption: 1 − σ ≥ 1/6, ϵ-choice τ/6-grade; margin ≥ 2c − τ(1−c) ≥
   3c/2-grade at τ = c/2.
5. **σ ∈ [5/6, 1−η_X] (and available from 4/5): the P5b edge = Jutila,
   Math. Scand. 41 (1977), Thm 1 (1.7)** at (2 + c/2)(1−σ), multiplicative-ε,
   log-free, constant fixed once c is fixed; margin ≥ (3c + c²)/2 through the
   moving edge (SOL2_C4 §3.4). FB-2's additive-ε form is NOT used at the edge.

**The edge bounds, NAMED (mandatory per S21_VERDICT §7.2; A1 §6.2 — S2_ROUTES
does not name this flag, this write-out does):**

- **P5b** (the [6/7, 1−η) piece of WGEN_PIECEWISE §1's envelope, subsumed here
  in piece 5's [4/5, 1−η_X]): where ε/(1−σ)-absorption genuinely FAILS
  (WGEN §3.6) and only log-power or multiplicative-ε grade survives. Consumed
  source: Jutila Math. Scand. (1.7) as above — PRIMARY per EDGE_RESOURCE E1 +
  the E2 bookkeeping (multiplicative-ε with fixed ε is the third admissible
  form). This is a PER-FIXED-c source: the constant is C(c). It suffices for
  W-GEN-STRAT because c is fixed before x → ∞ (§1 quantifier order) and the
  consumer P2-1 takes {W(c)} per fixed c along its c → 0 diagonal
  (PHASE2II §5.2 remark (d): the proof uses nothing about HOW (W_c) is
  proved).
- **E7** (= AUDIT_WGENPW F1b = EDGE_RESOURCE E7, "GAP, unchanged,
  deprioritized"): the b ≤ 2-grade log-power family edge bound near σ = 1
  UNIFORM in the target (no ε(c)-dependence); named candidate Wang 1986 (per
  Pintz: c′ = 3/2 near σ = 1). W-GEN-STRAT does NOT consume it — but any
  variant demanding c-UNIFORM edge constants (a c-uniform rate in the P2-1
  diagonal, or a single-constant W-DH‴-style headline) would. Per
  THEOREM_FB2 §0's consumer-chain status the ∀c payout of a windowed-DH
  hypothesis "beyond the unconditional c > 1/7" carries this single GAP; the
  flag is hereby carried forward on the (DH-pow) chain verbatim, NOT
  discharged. [Fail-closed note: no re-adjudication of E1-vs-E7 tension is
  attempted here; the banked grades are consumed as recorded.]

Pieces meet at 1/2, 25/32, 29/37, 21/26, 5/6 (and P5b overlaps from 4/5) —
strip covered. Combined with Range U, every slice 0 ≤ i ≤ j of every cell is
covered: **coverage [0, ρ₀) ∪ [ρ₀, ϑ_j] = [0, ϑ_j], overlapping, nothing
falls through.**

### 3.4 Slice-uniform, b-free checkpoints [PROVED / CITED-classical]

- **Slice-sum bookkeeping:** ≤ j + 1 ≤ A + 1 slices, each bounded with the
  fixed margin δ₀ := min{(15/13)(δ+c), (3c+c²)/2}; the slice sum costs one
  factor 𝓛 (equivalently (A+1)), absorbed against e^{−δ₀η_X𝓛} since
  η_X𝓛 ≥ c₂𝓛^{1/4}(log 𝓛)^{−3/4} beats every log power (W13 §5.5). Same for
  the ≤ A + 1 octaves.
- **β = 1/2 boundary:** raw RvM per character (b-free; no density input):
  N_{2^j}(2T₁, 1/2) ≪ 2^{j+1}T₁·𝓛; contribution x^{−1}·2^{j+1}T₁𝓛 ≤
  2x^{−ϑ_s}𝓛 ≤ 2x^{−c}𝓛 per block, 𝓛-many blocks (equivalently: per-slice
  geometric in i, Σ_i x^{−1}2^{i+1}T₁𝓛 ≤ x^{−ϑ_s}𝓛², A1 §3.1). Imposes only
  c > 0 — the constant-b boundary constraint (1−c)b/2 − 1 < 0 dissolves under
  the piecewise/stratified insertion (WGEN §4.1).
- **Octave absorption (T₁ = 2^k T₀):** ratio per octave at fixed σ is
  ≤ 2^{b_i(σ)(1−σ)+1/2−2} (repaired R2.6 weights). Range U: b_i ≤ b₀ + τ₀ < 3
  gives ratio ≤ 2^{−(3−b₀−τ₀)/2} < 1. Range H: b_i ≤ 2 + c/2 gives ratio
  ≤ 2^{−(2−c)/4} < 1. Raw β = 1/2 endpoint: 2^{−1/2}. β < 1/2 bucket: the
  banked T₁^{−1/2} factor, same 2^{−1/2}. All octave sums geometric uniformly
  in i (SOL2_C4 §4). The condition sup_σ b(σ)(1−σ) < 3/2 holds with value
  ≤ 1 + τ/2 (envelope arithmetic WGEN §4.2; product-exponent-free).
- **β < 1/2 bucket:** count ≪ 2^i T₁𝓛 per slice, geometric in i, exactly
  W13 §5.4's run (A1 §3.1) — b-free.
- **Zero-free edge, uniform in the slice:** Iwaniec, Invent. Math. 23 (1974),
  Thm 2 (primary-verified, W13 §5.5): for q = 2^i, d = 2, so
  η_X𝓛 ≫ 𝓛^{1/4}(log𝓛)^{−3/4} uniformly over i ≤ j ≤ θA (SOL2_C4 (5.2):
  ℓ ≤ (23/12)log x < 2𝓛). ζ slice: Vinogradov–Korobov, stronger.
- **Exceptional zeros, killed effectively:** any Iwaniec-exceptional χ* is
  real, hence induced by one of the THREE fixed primitives χ₋₄, χ₈, χ₋₈
  (conductors 4, 8, 8 — all in Range U for large x, SOL2_C4 §5.2); since
  2 | cond, L(s, χ* mod 2^i) = L(s, χ_prim) EXACTLY, so the exceptional real
  zeros lie among those of three FIXED entire L-functions: β* < 1 an ABSOLUTE
  computable constant. Contribution ≤ C*·3(A+1)²·x^{−2(1−β*)} — power-of-x
  saving, slice-uniform, b-free, EFFECTIVE (no Siegel ineffectivity in this
  lemma). [W13 §5.5 verbatim; SOL2_C4 (5.5).]

### 3.5 Assembly [PROVED given §§3.1–3.4]

Collecting (dominant blocks with margin δ₀; octave geometric constants;
boundary; β < 1/2; exceptional; the 𝓛-costs of the slice- and block-sums):

    Σ_{χ mod 2^j} ∫_{I_x} |W̃_χ|² du
      ≪ x y² [ 𝓛^{A₀+5} e^{−δ₀ η_X 𝓛} + 𝓛^{−14} + x^{−1/6}𝓛⁴
               + (A+1)² x^{−2(1−β*)}𝓛² + x^{−c}𝓛^{A₀+2} ]
      ≪ C(ρ₀, δ, c) · x y² 𝓛^{−14},

i.e. (CORE) on the cell, one extra 𝓛 (the slice sum) vs the unstratified run
— absorbed as in §3.4. The chain (CORE) → (UP) → §3.2/§3.1 identities (W13
§6.1) then yields |Φ_{j,s}| ≤ C·2^s x𝓛^{−14}(1 + o(1)) + 1.51x𝓛, printed at
the consolidated W-GEN″ display grade 𝓛^{−9} (WGEN §5; A1 §4: "𝓛^{−9}-grade
per fixed c, uniform over the sub-tower"). Uniformity over 𝒯_ε(c) holds
because every consumed bound is either cell-local with fixed margin δ₀ or
b-free (§3.4); the cell enters only through α_i ≤ 13/15 − δ − c (U) and
1 − c (H), both cell-uniform. ∎

## §4. The partition repair: why NOT the 2/15-split [the A1 §3.2 finding, now of record]

**The refuted claim** (FABLE_REENG_S2_ROUTES §1.2(d) bullet 1, verbatim
range): "ϑ_i < ϑ_j + ϑ_s − 2/15 [...]: UNCONDITIONAL". **FALSE at its
boundary** (A1 §3.2, REFUTED-as-stated at the wording level; the theorem
survives because the operative partition was always the overlap):

    Take ϑ_i = ϑ_j + ϑ_s − 2/15 − 1/A (an admissible slice for the claimed
    range). Then α_i = 13/15 − 1/A and the margin is
        δ_i = 2 − b₀(13/15 − 1/A) = b₀/A,
    so the dominant-block savings factor is
        x^{−(1−σ)δ_i} = exp(−(1−σ)·b₀·𝓛/A) = 2^{−(1−σ)b₀} = Θ(1)
    — a CONSTANT. It absorbs neither the 𝓛^{A₀} of the inserted bound nor
    the 𝓛-costs of the block/slice sums. NOT absorbable.

The failure is structural, not numerical: the 2/15-split's boundary tracks
the cell (ϑ_j + ϑ_s varies over the tower), so its worst slice sits at
vanishing distance 1/A from the absorbability boundary — margins decay with
x. The ρ₀-split's boundary is the FIXED conductor floor: its worst slice
keeps the fixed distance δ + c (Range U) resp. is charged to the hypothesis
(Range H). If a future variant wants a wider unconditional range it must
either keep a fixed δ′-buffer (ϑ_i < ϑ_j + ϑ_s − 2/15 − δ′) or charge the
buffer zone to (DH-pow) — which (P-ρ₀) already does; the buffered variant is
NOT adopted (it re-introduces a cell-dependent boundary for zero gain: its
unconditional region is contained in Range U ∪ an H-subset).

Mandate chain now closed: A1 §3.2 (repair identified, "mandatory at C4") →
S21_VERDICT §7.1 (fold amendment 1) → CENSUS_VERDICT §5.3 (work-list C4) →
**this file (executed; (P-ρ₀) displayed in the statement)**.

## §5. Constants of record under the repaired census (§95) — the consumer interface

**What C4 consumes from the census layer: NOTHING.** W-GEN-STRAT lives
entirely in the variance chain (B1 §§1–4, 6–8 / B3 / W13 / P2-1 layer), which
the census repair verified UNTOUCHED (CENSUS_VERDICT §0 condition (c): blast
radius confined to the consumer mean-floor layer; variance-chain independence
VERIFIED, not assumed). No display of this file consumes 𝔰, 𝔖₂, λ_p, c_F, or
any Cor C residual.

**What C4's consumers must consume (binding on C5 and the refold; repaired
§95 record, replaces CONSTANTS §2.4 / E9-CONC I6):**

- Joint census replaces the product form: 𝔰_S^{joint}(c) per CENSUS_VERDICT
  §4.C; the banked ∏λ_p display is FALSE for non-coprime orders (Fermat rungs
  DISJOINT, not independent).
- Exact constants: min 𝒥 = 65535/524288 = 0.1249981, UNIQUE at the
  fingerprint class 65535 | c; E_c[𝒥] = 1 exact; banked/true = **315/64 =
  4.921875 exact** (×3/2 already at 15 | c, class mass 1/15); rung inventory
  of {p ≤ 3000} = {3, 5, 17, 257, 641}, rung 4 vacant (65537).
- Fat-class floor (FABLE_CENSUS_R1 §4.4, consumed VERBATIM by C5):
  **τ_c = 0.8, ε_c = 0.2, c_F = 0.64, δ_total ≤ 0.0273** (NUMERICAL-hybrid)
  + the certified mass form ≥ 11.0% of odd N at M ≥ 0.8Ā² (PROVED-route,
  coupling-free). The banked (τ_c = 1, c_F = 0.8, δ_total ≤ 0.0157) is
  REFUTED as priced.
- Downstream arithmetic: d̄(E9 | odd) ≤ (4/c_F²)·C_var + δ_total =
  9.766·C_var + 0.0273; break-even vs D1 now K ≤ 1.205. Members' census
  [0.2088, 0.2933]; dream-wall margin ×10.
- **Scope (fail-closed, FABLE_CENSUS_CAVEAT):** the repaired fixed-pool
  consumer yields an explicit positive DENSITY BOUND, not density zero; the
  d̄(E9) = 0 arrow additionally requires the OPEN growing-pool lower-tail
  census (4.3). Therefore the chain of record through this theorem is
      (DH-pow) ⟹ (W_c on 𝒯_ε(c), ∀ fixed c > 0) ⟹ (P2-1) Var*_ε = o(Ā_ε⁴x)
      ⟹ [repaired census consumer] d̄(E9 | odd) ≤ 9.766·C_var + 0.0273,
  with d̄ = 0 gated by (4.3) or by the §95 scope decision (fail-closed
  default: the density-bound restatement).
- Dial: **b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED** by this write-out.

## §6. Consumer swap list: every downstream appearance of the old (refuted) partition, with disposition

Grep-closure executed this session over the workspace *.md for the literal
range claim and its aliases (patterns: "ϑ_j + ϑ_s − 2/15", "2/15-split",
"ϑ_i", "W-GEN-STRAT", "1.2(d)"); every hit read at source and dispositioned:

**NEEDS THE SWAP (4 sites, one file):**

1. **FABLE_REENG_S2_ROUTES.md §1.2(d) bullet 1 (lines 98–106)** — the ORIGIN
   of the refuted range claim. Replace with amendment text (S1) below.
2. **FABLE_REENG_S2_ROUTES.md §1.3, checkpoint C4 line (lines 138–140)**
   ("W-GEN-STRAT write-out = WGEN_PIECEWISE §2 with per-level b_i as in
   1.2(d)") — inherits bullet 1 by reference. Retarget to this file:
   amendment (S2).
3. **FABLE_REENG_S2_ROUTES.md §0 box + THEOREM S2-1 (lines 25–26 and
   121–124)** — "any fixed ρ₀ > 0" is REFUTED-AS-STATED (empty floor for
   ρ₀ ≥ 17/60; SOL2_C4 §6.2). Correction: ρ₀ ∈ (0, 17/60), δ ∈ (0, 17/60 −
   ρ₀). Amendment (S3). [S21_VERDICT §4's RED-ε draft already states the
   corrected range — conformal.]
4. **FABLE_REENG_S2_ROUTES.md (DH-pow) display (lines 113–115)** — the
   "equivalently: conductor a fixed positive power of the insertion product"
   parenthetical is correct only qualitatively; the exponent converts
   (q ≥ x^{ρ₀} ⟹ q ≥ (qT₁)^{12ρ₀/17} on consumed blocks; SOL2_C4 §6.3).
   Amendment (S4).

**NO SWAP NEEDED (verified conformal to the ρ₀-split):**

5. FABLE_REENG_VERDICT.md lines 82–84 — the adjudicator's cover check IS the
   ρ₀-split; "ρ₀ < ϑ_j + ϑ_s − 2/15" appears only as the (true) overlap
   inequality.
6. FABLE_MASTER_CHAIN.md §1.2 — derives the floor from ϑ_i < ρ₀ slices at
   product ≤ x^{13/15−δ}; ρ₀-split-conformal.
7. SOL2_C4_CONDUCTOR_STRATIFIED_AUDIT.md — IS the ρ₀-split (i₀ = ⌈ρ₀A⌉);
   adopted by this write-out.
8. FABLE_S21_A1/A2/A3, FABLE_S21_VERDICT, FABLE_CENSUS_VERDICT, MATH_NOTES
   §§74/77/95 — record the repair mandate itself; no false partition stated.
9. WGEN_PIECEWISE.md / LEMMA_W13_PROOF.md / W13_CONSOLIDATION.md — the
   2/15-split never appears (it was S2_ROUTES-local).

**Ready-to-insert amendment text (for the canon-maintenance pass; repair
agents are read-only on banked files — CENSUS_VERDICT §5.9 discipline):**

> **(S1) Replace FABLE_REENG_S2_ROUTES §1.2(d) bullet 1 by:**
> "- **ϑ_i ∈ [0, ρ₀) (all slices below the conductor floor; ζ = the i = 0
> slice): UNCONDITIONAL.** On every restricted cell α_i := 1 + ϑ_i − ϑ_j −
> ϑ_s < 13/15 − δ − c, so against the canon family envelope (sup b₀ = 30/13
> at σ = 7/10; GM2 hybrid at every 2-power modulus, AUDIT_GM2) the
> dominant-block margin is 2 − b₀α_i > (30/13)(δ + c), and ≥ (15/13)(δ + c)
> after per-piece ε-absorption; the σ ∈ [4/5, 1−η) edge is covered log-free
> by Jutila Math. Scand. 41 (1977) Thm 1 (1.7) at (2 + c/2)(1−σ). [The former
> range claim 'ϑ_i < ϑ_j + ϑ_s − 2/15: UNCONDITIONAL' is REFUTED at its
> boundary — margin ≍ b₀/A, savings Θ(1) (FABLE_S21_A1 §3.2); the ρ₀-split is
> the partition of record — FABLE_REFOLD_C4 (P-ρ₀).]"
>
> **(S2) Replace the §1.3 C4 line by:** "- **C4** — EXECUTED:
> FABLE_REFOLD_C4.md (Theorem W-GEN-STRAT; ρ₀-split partition of record
> (P-ρ₀); P5b/E7 edge bounds named; margins Lean-checked via
> SOL2_C4ConductorStratifiedAudit.lean)."
>
> **(S3) In §0 and THEOREM S2-1, replace "any fixed ρ₀ > 0" by "any fixed
> ρ₀ ∈ (0, 17/60) (with δ ∈ (0, 17/60 − ρ₀); for ρ₀ ≥ 17/60 the exponent
> floor is empty — SOL2_C4 §6.2)".**
>
> **(S4) In the (DH-pow) display, replace the parenthetical by "(x-free
> form: q ≥ (qT)^κ covers the consumed range — the consumed instances have
> 2^iT ≤ x and 2^i ≥ x^{ρ₀}; the equivalence is qualitative only, the
> exponent converts as κ = 12ρ₀/17 on the consumed blocks — SOL2_C4 §6.3)".**

## §7. Inherited debts (named, complete — carried by W-GEN-STRAT exactly as by the chain; NONE new to this write-out)

1. **(DH-pow)** — the hypothesis itself (Range H, σ ∈ (1/2, 25/32), 2^i ≥
   x^{ρ₀} only). Not a debt; the charge.
2. **FB-2 listed debts** (THEOREM_FB2 §6) on σ ∈ [25/32, 21/26), **plus G5**
   (family Kerr-Thm-2 analogue) ONLY on the wedge σ ∈ [25/32, 29/37).
3. **P5b/E7** (the mandatory naming, §3.3): consumed edge = Jutila Math.
   Scand. 41 (1977) Thm 1 (1.7), PRIMARY, per-fixed-c; the c-uniform
   b ≤ 2-grade edge bound = E7 = AUDIT_WGENPW F1b, **GAP** (candidate Wang
   1986 per Pintz) — carried, not consumed, not discharged.
4. **Chen Prop 3.1** — GM2's single CITED import (primary PDF), inside the
   Range-U envelope (AUDIT_GM2).
5. **Provenance grade of the Ingham piece** (AUDIT_WGENPW F2): PRIMARY as
   display in Chen arXiv:2507.08296 (unrefereed), SECONDARY as to the
   underlying classical theorem. No exponent affected.
6. **Siegel–Walfisz ineffectivity via S*** (B1 §5.1) — pipeline-wide, NOT
   incurred by this lemma (the exceptional-zero discharge here is EFFECTIVE,
   Iwaniec Thm 2 + absolute β*); listed because the chain that consumes
   W-GEN-STRAT carries it (A1 §6.4).
7. **CITED-classical inputs** (b-free): Davenport §19 explicit formula; RvM
   per character; Vinogradov–Korobov (Ivić Thm 6.1); Iwaniec Invent. Math. 23
   (1974) Thm 2 (primary-verified per W13 §5.5).

## §8. Display notes found while executing (fail-closed; no grade changes)

- **A1 §3.1 edge-margin slip:** A1 prints "margin ≥ 2 − (21/11)(13/15) =
  39/55 ≈ 0.71" for the Huxley-form edge option in Range U. Correct value:
  2 − (21/11)(13/15) = 2 − 91/55 = **19/55 ≈ 0.345**. Fail-closed direction
  (true margin smaller but still comfortably positive); moot for this
  write-out, which covers the Range-U edge by Jutila MS (1.7) at 2 + c/2
  (margin ≥ (15/13)(δ + c) uniform). Recorded for the ledger.
- The A1 §3.1 Range-U margin (30/13)δ vs SOL2_C4's (30/13)(δ + c): A1 bounds
  ϑ_j + ϑ_s ≥ ϑ_j ≥ ε (dropping ϑ_s ≥ c); SOL2_C4 keeps it. Both true;
  the sharper Lean-checked form is adopted (§3.2).

## §9. Verification log (this session; exact arithmetic re-checked)

- (30/13)(13/15) = 390/195 = 2 exact; hence 2 − (30/13)(13/15 − δ − c) =
  (30/13)(δ + c). ✓
- τ₀-absorption: (30/13)(δ+c) − τ₀·(13/15) ≥ (15/13)(δ+c) at τ₀(13/15) ≤
  (15/13)(δ+c). ✓
- 2 − (2 + c/2)(1 − c) = 2c − c/2 + c²/2 = (3c + c²)/2. ✓
- FB-2 absorption: 2(1−σ) + c/10 ≤ (2 + c/2)(1−σ) ⟺ c/10 ≤ (c/2)(1−σ) ⟺
  1 − σ ≥ 1/5, true on [25/32, 4/5). ✓
- Seams: 3/(2−σ)|_{7/10} = 30/13 = 15/(5σ+3)|_{7/10}; 15/(5σ+3)|_{4/5} = 15/7;
  2 + c/2 < 30/13 ⟺ c < 8/13 (true, c < θ = 5/12). ✓
- Boundary: 2^jT₁ ≤ x/2^s = x^{1−ϑ_s} ≤ x^{1−c}; x^{−1}·2^{j+1}T₁𝓛 ≤
  2x^{−c}𝓛. ✓
- Octaves: 2^{(b₀+τ₀)(1−σ)+1/2−2} at sup (1−σ)(b₀+τ₀) ≤ 1 + τ₀/2 < 3/2. ✓
- 2/15-split boundary failure: at ϑ_i = ϑ_j + ϑ_s − 2/15 − 1/A, δ_i =
  2 − (30/13)(13/15 − 1/A) = (30/13)/A; x^{−(1−σ)δ_i} = 2^{−(1−σ)(30/13)} =
  Θ(1). ✓
- Overlap: ϑ_j + ϑ_s ≥ ε + c = 2/15 + ρ₀ + δ + c > 2/15 + ρ₀ ⟹ ρ₀ <
  ϑ_j + ϑ_s − 2/15. ✓
- Quantifier window: θ − 2/15 = 5/12 − 2/15 = 17/60; ε < θ ⟺ ρ₀ + δ < 17/60. ✓
- A1 slip: (21/11)(13/15) = 91/55; 2 − 91/55 = 19/55 = 0.3454… (≠ 39/55). ✓
- Census record echoes (from CENSUS_VERDICT/R1 §4.4, quoted not re-derived):
  65535/524288 = 0.1249980926…; 315/64 = 4.921875; 4/0.64² = 9.7656 → 9.766;
  c_F = (1−0.2)(0.8) = 0.64. ✓

## §10. Grades

- Stratification identity (1.1-partition), dominant-block exponent, ρ₀-split
  margins, octaves, boundary, exceptional discharge: **PROVED** (exponent
  arithmetic machine-checked: SOL2_C4ConductorStratifiedAudit.lean, no axioms,
  no admitted goals).
- Theorem W-GEN-STRAT: **CONDITIONAL on (DH-pow), PROVED-MOD-LISTED-DEBTS**
  (§7 items 2–5) — the C4 write-out obligation of S21_VERDICT §6.3 is
  discharged with both mandatory amendments (§7.1 partition, §7.2 P5b/E7
  naming) executed.
- The 2/15-split: **REFUTED-as-stated** (boundary display §4) — of record.
- Consumer swap list: grep-closure, **complete as of this session** (§6).
- This file: **PENDING-AUDIT** (canon discipline); the S2_ROUTES amendments
  (S1)–(S4) await the canon-maintenance pass (work-list item 9).

**VERDICT: C4 EXECUTED.** Theorem W-GEN-STRAT is written out in full under
the stratified exponent α_i = 1 + ϑ_i − ϑ_j − ϑ_s with the MANDATORY ρ₀-split
partition (P-ρ₀) as the partition of record (Range U: ϑ_i < ρ₀ unconditional,
margin ≥ (15/13)(δ+c) after absorption, canon envelope sup b₀ = 30/13 at
σ = 7/10; Range H: ϑ_i ∈ [ρ₀, ϑ_j] charged to (DH-pow) at τ = c/2, margin
≥ (3c+c²)/2; coverage complete and overlapping), the refuted 2/15-split
displayed as refuted and swapped at all four consumer sites (all in
FABLE_REENG_S2_ROUTES.md, amendment text supplied), the P5b/E7 edge bounds
named (P5b consumed PRIMARY via Jutila Math. Scand. 41 (1977) Thm 1 (1.7)
per fixed c; E7 = the c-uniform b ≤ 2-grade edge bound CARRIED as GAP, not
discharged), and the §95 repaired census constants (τ_c = 0.8, ε_c = 0.2,
c_F = 0.64, δ_total ≤ 0.0273, min 𝒥 = 65535/524288, ratio 315/64) bound into
the consumer interface — with the fail-closed scope that the chain ends at
the explicit density BOUND d̄(E9 | odd) ≤ 9.766·C_var + 0.0273 unless (4.3)
closes. Dial b* = 30/13 at σ = 7/10, c* = 2/15: UNMOVED. NO PUBLISHING —
vault only.
