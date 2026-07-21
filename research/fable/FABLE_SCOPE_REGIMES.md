# FABLE_SCOPE_REGIMES — audit of the §89-flagged POL-FRAME scope conditions: (α) saturated regime V²/M ≳ q, (β) atomic H-cell floor Q_I < V²
(2026-07-20, scope-regime audit agent, session b3ba2db7. Fail-closed. Sources re-read from
disk this session: MATH_NOTES §75/§82/§86/§87/§89, FABLE_MASTER_CHAIN.md (whole),
FABLE_ASM_W1.md (whole), FABLE_STRIP_RECON.md, FABLE_RSTRIKE_VERDICT.md Stage-β block.
All exponent arithmetic in this file verified by exact Fraction computation
(scratchpad `scope_regimes_check.py`, all asserts pass). Grading: PROVED /
PROVED-numerics / CONDITIONAL / GAP / REFUTED, on the FULL object. The expected answer
was not used as an input anywhere. NO PUBLISHING — vault only.)

## §0. VERDICT UP FRONT

**Regime (β) — ATOMIC FLOOR: benign, exactly as the windows guessed.** The consumption
uses only intervals of length U = min(U₀, T), U₀ = max(1, V²/q) (displays cited §3.1).
On untruncated U₀-intervals Q_I ≍ q(1+U₀) ≍ max(q, V²) ≥ V² AUTOMATICALLY — the floor
regime Q_I < V² is unreachable there: **VACUOUS-IN-RANGE**. The floor regime IS entered
in exactly one place: the single truncated interval of the case V² > X (U = T < U₀,
Q_I ≍ X < V²) — and there the consumed bound is, verbatim in the corpus, the FIRST
alternative R ≪ X^ε M²V^{−2}, which IS the atomic floor H ≍ M²/V²: **REAL-CASE-COVERED
by the M²/V² alternative** (ASM_W1 (b) case 1; §82(5) sharp count L ≪ 1 + X/max(q,V²)
= O(1) there). Residual obligation: the one restatement paragraph the windows predicted
(the frame's #j-count floors at 1 on the truncated interval), plus a factor-M typo in the
§86(6) #j display (§3.3 — cosmetic, the capacity product is right).

**Regime (α) — SATURATED REGIME: REAL, worse than flagged, and NOT easy.** V²/M ≪ q is
NOT implied by the stated hypotheses, and the failure region is not a fringe: at
floor-conductor instances (q = X^{2/15+o(1)}) and the binding σ = 7/10, EVERY needed
block length M ∈ [X^{1/2}, X^{1+o(1)}] is saturated (threshold μ > 1/3 < 1/2). I close
the two edges unconditionally here — μ = 1/2+o(1) (which CONTAINS the binding
configuration (σ, M, q) = (7/10, X^{1/2}, X^{2/15+}), by squaring + hybrid mean value,
Lemma S2) and μ ≥ 1 (plain hybrid mean value, Lemma S1) — but the interior
μ ∈ (1/2, 1) is **REAL-CASE-OPEN**: every unconditional tool (hybrid MVT, k-th-power
MVT, fixed-t character orthogonality, hybrid Huxley) misses the b = 2 need X^{2−2σ} by
a positive power, worst case X^{3/20} at (σ, μ) = (7/10, 5/8); no admissible choice of
ρ₀ ∈ (2/15, 17/60) empties the region (best shrink: deficit X^{7/60} at ρ₀ → 17/60).
The windows' "presumably easy separate estimate" is REFUTED for the interior. The exact
missing display is stated in §2.4 (three equivalent formulations). POL-FRAME's spec
MUST carry the saturated case as a named sub-lemma; the §86(6) capacity-match signal is
valid only on the unsaturated part.

**DIAL: b\* = 30/13 at σ = 7/10, c\* = 2/15 — UNMOVED** (nothing banked is touched;
POL-FRAME was already OPEN; this audit narrows its stated scope and adds one open
sub-case + one covered sub-case). NO PUBLISHING — vault only.

---

## §1. Task 1 — the (M, V, q, U) combinations the b = 2 consumption actually needs

All from the corpus, with citations; X ≍ qT is the hybrid capacity, M = X^μ, V = M^σ,
q = 2^j = X^ρ.

| parameter | consumed range | source display |
|---|---|---|
| σ | the whole strip (1/2, 25/32), open at both ends; binding point σ = 7/10 (envelope peak b₀ = 30/13) | FABLE_STRIP_RECON §1/§4 (left edge 3/4 was the refuted plateau artifact); MATH_NOTES §75(1) |
| M | dyadic X^{1/2} ≤ M ≤ X^{1+o(1)}: class-I powered blocks M = N^k ∈ [X^{1/2}, X^{1/2}N), class-II blocks M ∈ (X^{1/2}, X]; standard detector (a_n = Σ_{d\|n, d≤Y}μ(d), Y = X^{1/2}) has k ≡ 1 and blocks at ALL dyadic lengths in (X^{1/2}, X] — so μ ranges over (1/2, 1] densely, plus the powered edge [X^{1/2}, X^{1+o(1)}] | FABLE_ASM_W1 (c) |
| V | V = M^σ exactly (class-I powering preserves it: (N^σ)^k = M^σ); selection hypothesis V ≥ M^{1/2+δ} | FABLE_ASM_W1 (c) |
| q | 2-power, X^{ρ₀} ≤ q ≤ X with ρ₀ ∈ (2/15, 17/60) free (mesh: every consumed (DH-pow) instance has q ≥ (qT)^{ρ₀}); the floor 2/15 is exact (κ = 2/13 T-form ⟺ 2/15 X-form) | FABLE_MASTER_CHAIN §1.3–1.4; C4 (6.3); MATH_NOTES §75(4) |
| U | ONLY U = min(U₀, T), U₀ = max(1, V²/q). Three cases: (1) V² ≥ X: ONE truncated interval U = T; (2) q ≤ V² ≤ X: U = U₀ = V²/q; (3) V² ≤ q: U = U₀ = 1. Sharp count L ≪ 1 + X/max(q, V²) | FABLE_ASM_W1 (b); MATH_NOTES §82(5) (window-B interval-count correction — the coarse L ≪ 1+X/V² gave b = 3 at the top corner) |
| Q_I | Q_I ≍ q(1+U) | FABLE_ASM_W1 (a) per-interval capacity |
| local target | R_I ≪ X^ε M²V^{−2} on the U-intervals (equivalently §82(9.4): R_I ≪ X^ε(M²V^{−2} + qM²V^{−4})); global output R ≪ X^ε(M²V^{−2} + X M²V^{−4}); b = 2 need per block: R ≪ X^{2−2σ+ε} | FABLE_ASM_W1 (b), (b′); MATH_NOTES §82(5) |

At the binding point σ = 7/10 specifically: all M ∈ [X^{1/2}, X^{1+o(1)}], V = M^{7/10},
all q ∈ [X^{ρ₀}, X], U as above. Nothing in the corpus ever consumes an interval
shorter than min(U₀, T) — checked against ASM_W1 (a)/(b)/(b′), §82(4)/(5), §86(5)/(6),
§89 Item 2 (all per-interval statements are in terms of the same Q_I at U₀-scale).

---

## §2. Task 2 — regime (α): the saturated regime V²/M ≳ q

### 2.1 Not automatic — and not fringe (PROVED, exact arithmetic)

The polarization scale is q₁ ≍ V²/M = X^{μ(2σ−1)} (diagonal mass q₁M ≍ V², §86(6)).
The frame needs 2^C ≤ q₁ ≤ q/2^C. The LOWER edge is automatic (V ≥ M^{1/2+δ} ⟹
q₁ ≥ M^{2δ} → ∞). The UPPER edge is the saturation condition

    (SAT fails)  q₁ ≤ q/2^C  ⟺  V² ≲ qM  ⟺  ρ ≥ μ(2σ−1) + o(1).

**Explicit failure member (the binding configuration):** (σ, μ, ρ) = (7/10, 1/2, 2/15):
q₁ = V²/M = X^{1/5} > q = X^{2/15}, saturation ratio ς := q₁/q = V²/(qM) = X^{1/15}.
So the stated hypotheses (V ≥ M^{1/2+δ}, X^{1/2} ≤ M ≤ X^{1+ε}, q ≥ X^{2/15}) do NOT
imply V²/M ≪ q — the windows' flag is CORRECT.

**Exact saturated region:** {(μ, σ, ρ) : ρ < μ(2σ−1)} ∩ (consumed ranges of §1).
Facts (all exact):
- At σ = 7/10 and floor conductors ρ = 2/15 + o(1): saturated for μ > 1/3, i.e. the
  ENTIRE needed range μ ∈ [1/2, 1+o(1)]. The saturated regime contains the tightest
  configuration of the whole program (σ = 7/10, M = X^{1/2} — the M at which the
  second detector term X·M^{2−4σ} is tight per ASM_W1 (c) — at the conductor floor).
- No admissible ρ₀ empties it: sup over the strip of μ(2σ−1) = (1+o(1))·9/16, and
  already at σ = 7/10, μ = 1 it is 2/5 > 17/60 = sup admissible ρ₀ (C4 quantifier).
  Every consumed instance with ρ < 9/16 − o(1) has a saturated (μ, σ) sub-region.
- Per instance at σ = 7/10: saturated μ-interval is (max(1/2, 5ρ/2), 1+o(1)],
  nonempty for ρ < 2/5.

### 2.2 The two edge closures (PROVED here, unconditional, conductor-uniform)

**Lemma S1 (M ≥ X: the μ ≥ 1 edge).** For any 1-separated large-value system
{(t_i, χ_i)}, χ mod q, |t_i| ≤ T, with divisor-bounded coefficients (‖a‖² ≪ X^ε M),
the hybrid discrete mean value theorem (the same discrete MVT already banked in Gram
form in §82(4)) gives

    R·V² ≤ Σ_i |D(t_i, χ_i)|² ≪ X^ε (qT + M)·M ≪ X^ε M²   (since qT = X ≤ M),

i.e. R ≪ X^ε M²/V² — the first alternative of the target, on the whole family at once,
for EVERY conductor, saturated or not. ∎

**Lemma S2 (M = X^{1/2+o(1)}: the binding edge — includes the binding configuration).**
Square the block: |D_i| ≥ V ⟹ |D_i²| ≥ V², and D² is a Dirichlet polynomial of length
M′ = M² = X^{1+o(1)} with coefficients b = a∗a, divisor-bounded, ‖b‖² ≪ X^ε M′
(τ_k-control of ASM_W1 (c), k = 2 = O(1) — this is exactly the banked class-I powering
mechanism with the power chosen to reach X instead of X^{1/2}). The points are
unchanged (1-separated ✓). Apply Lemma S1's display at (M′, V′) = (M², V²):

    R ≪ X^ε (X + M′)·M′/V′² ≪ X^ε M′²/V′² = X^ε M^{4−4σ} = X^{(1+o(1))(2−2σ)},

which is the b = 2 need exactly. Valid for every q ≥ X^{ρ₀} — in particular at
(σ, μ, ρ) = (7/10, 1/2, 2/15+): the binding configuration of the saturated regime is
CLOSED, θ-free, POL-FRAME-free. ∎
(Scope: the o(1) is real — S2 delivers R ≪ X^{2μ(2−2σ)+ε}, within the b = 2 budget only
for μ ≤ 1/2 + O(ε/(2−2σ)). Squaring at interior μ overshoots: M′ = X^{2μ} > X blows the
first detector term, per ASM_W1 (c)'s own check.)

### 2.3 The interior μ ∈ (1/2, 1): OPEN — the obstruction, tool by tool

Measured against the honest per-block b = 2 need R ≪ X^{2−2σ+ε} (X^ε many blocks), all
deficits exact, conductor-blind unless noted:

| tool | bound | deficit exponent (vs X^{2−2σ}) | zero iff |
|---|---|---|---|
| hybrid MVT (k = 1) | R ≪ X^ε·XM/V² = X^{1+μ(1−2σ)+ε} | (1−μ)(2σ−1) | μ = 1 |
| square + MVT (k = 2) | R ≪ X^{2μ(2−2σ)+ε} | (2μ−1)(2−2σ) | μ = 1/2 |
| k-th power MVT, k ≥ 3 | X^{kμ(2−2σ)+ε} for kμ ≥ 1 | (kμ−1)(2−2σ) | never on μ ≥ 1/2 (dominated by k = 2) |
| fixed-t orthogonality × sharp t-count | R ≪ X^ε(X/q)M²/V² (for q ≤ M) | ≥ min(1−ρ−... ) — always ≥ the MVT deficits in the saturated set; converts to X·M²/V⁴ only when V² ≤ q (ASM_W1 (b) case 3), i.e. NEVER when saturated (V² > qM ≥ q) | — |
| hybrid Huxley | R ≪ X^ε(qM²/V² + XM⁴/V⁶) | second term misses X·M²/V⁴ by M²/V² = X^{μ(2−2σ)} | σ = 1 |
| capped-scale polarization heuristic (q₁ := q, diagonal qM < V²) | undercounts the selection level by exactly ς = V²/(qM) | μ(2σ−1) − ρ (= the saturation ratio) | at the saturation boundary |

Best unconditional deficit: Δ(μ, σ) = min((1−μ)(2σ−1), (2μ−1)(2−2σ)). Exact worst
case: the branches cross at μ\* = 1/(3−2σ) with

    Δ\*(σ) = (2σ−1)(2−2σ)/(3−2σ):  Δ\*(7/10) = 3/20 at μ\* = 5/8;
    Δ\*(3/5) = 4/45, Δ\*(3/4) = 1/6, Δ\*(25/32⁻) = 63/368 (strip sup ≈ 0.171).

ρ₀-dependence (the only lever): choosing ρ₀ → 17/60 shrinks the saturated set at
σ = 7/10 to μ ∈ (17/24, 1+o(1)] (17/24 > 5/8), leaving sup deficit
min-branch at μ → 17/24: **X^{7/60}** (= X^{2/5 − 17/60}, consistent with the
capped-polarization miss at μ = 1). No admissible ρ₀ reaches zero (§2.1). Anything
sharper than MVT routes through completed-kernel square-root cancellation — exactly the
program's conditional P′/B6-type objects, whose verified consumption (§86(5)) uses the
frame that does not exist at q₁ > q. Structural cross-check: b = 2 on the interior of
the strip from classical tools alone would contradict the program's own raison d'être
(the classical envelope is b₀ = 30/13 > 2 there); consistent.

### 2.4 The exact missing display (choose any one)

**(POL-SAT-a) Saturated-regime large-value bound.** For q = 2^j ≥ X^{ρ₀},
X^{1/2+η} ≤ M ≤ X^{1−η}, V = M^σ with V² > qM (σ on the strip), divisor-bounded
coefficients: R_I ≪ X^ε M²V^{−2} on intervals of length U₀ = V²/q (equivalently the
global R ≪ X^ε(M²V^{−2} + XM²V^{−4}), equivalently R ≪ X^{2−2σ+ε}).

**(POL-SAT-b) Capped-scale mass gain.** The (6.6)-analogue for the frame at scale
q₁ = q (the largest available): Σ_{i,j}(Λ^off)² ≪ X^ε R_I²/Q_I together with an
AGGREGATE gain ≥ ς = V²/(qM) over the diagonal undercount — the needed gain is exactly
the saturation ratio, ς ≤ X^{μ(2σ−1)−ρ₀} ≤ X^{2/5−ρ₀} at σ = 7/10.

**(POL-SAT-c) Detector restructure.** A block decomposition avoiding μ ∈ (1/2+η, 1−η)
at saturated conductors. NOTE: integer powering closes only the slices μ ∈ {1/k}+o(1)
and [1, ∞) (S1/S2 above are k = 1, 2); the standard detector produces all dyadic
μ ∈ (1/2, 1], so this route needs a genuinely different identity, not a power choice.

Until one of these is proved, the conditional b = 2 closure (§75/§82/§86 chains, L2/L4
of FABLE_MASTER_CHAIN §4) is scoped to the UNSATURATED part ρ > μ(2σ−1) plus the two
edges of §2.2. **VERDICT (α): REAL-CASE — edges CLOSED-HERE (S1, S2, including the
binding configuration), interior μ ∈ (1/2, 1) OPEN with the display above missing.**

---

## §3. Task 3 — regime (β): the atomic H-cell floor Q_I < V²

### 3.1 The consumption only uses U = min(U₀, T) — the displays

- FABLE_ASM_W1 (b) (local-to-global, the route of record): "Given R_I ≪ X^ε M²V^{−2}
  on intervals of length U₀ = max(1, V²/q)" — case 2 uses U₀ = V²/q, case 3 uses
  U₀ = 1, case 1 (X ≤ V²) uses ONE interval (= the full t-range T < U₀).
- FABLE_ASM_W1 (b′): the Gram consumption is "summed with the per-interval depth-energy
  at U₀ = V²/q … q(1+V²/q)".
- MATH_NOTES §82(5): sharp interval count L ≪ 1 + X/max(q, V²) — the count OF
  U₀-intervals, O(1) exactly in the truncated case.
No other interval scale is consumed anywhere in the corpus (sweep in §1).

### 3.2 Case analysis (exact)

With Q_I ≍ q(1+U) (ASM_W1 (a)) and q₁M = V²:
- **Case 3 (V² ≤ q):** U = U₀ = 1, Q_I ≍ q ≥ V². #j ≍ Q_I/(q₁M) = Q_I/V² ≥ 1;
  capacity match Q_I M²/V⁴ valid. Floor not triggered.
- **Case 2 (q ≤ V² ≤ X):** U = U₀ = V²/q, Q_I ≍ V². #j ≍ 1 (boundary); the two
  alternatives COINCIDE: Q_I M²/V⁴ = M²/V². Match valid, exactly at its boundary.
- **Case 1 (V² > X, i.e. μ > 1/(2σ); at σ = 7/10: μ > 5/7 — nonempty):** the interval
  is TRUNCATED: U = T < U₀, Q_I ≍ qT = X < V² — the floor regime IS entered. There
  #j < 1 floors at 1 and the honest (h,j)-capacity is #h ≍ M/q₁ = M²/V² — the atomic
  floor. And the consumed bound there is PRECISELY that term: ASM_W1 (b) case 1 —
  "one interval, R ≪ X^ε M²V^{−2}. First term." The capacity-match display is never
  invoked in case 1; the two-term bound R_I ≪ X^ε(M²/V² + Q_I M²/V⁴) covers it through
  its FIRST alternative, which is what the assembly consumes.

So: at U₀-intervals Q_I ≳ V² is automatic (**VACUOUS-IN-RANGE** — the flagged regime is
unreachable); at the single truncated interval the flagged regime is real but the
accounting already routes it to the M²/V² alternative (**REAL-CASE-COVERED**). Residual
obligation for the POL-FRAME restatement (one paragraph, exactly as §89 predicted):
state the frame on the truncated interval with #j = 1 and capacity #h ≍ M²/V², and run
the (6.6) ⟹ G_off ⟹ (3.2) chain with Q_I ≍ X there. Nothing else changes. NOTE the
overlap with (α): case 1 with T ≥ M is also saturated (V² ≥ X = qT ≥ qM), so the
case-1 first-alternative PROOF is subject to §2's scope where μ ∈ (5/7, 1) — the (β)
routing is fine, but the underlying open display is (α)'s, not a new one.

### 3.3 Hygiene: factor-M typo in the §86(6) #j display

§86(6) prints "#j ≍ Q_I/(q₁M)·M = Q_I/V²". As printed the algebra is off by M
(Q_I/(q₁M)·M = Q_I/q₁ = Q_I M/V²), and #h·#j would be Q_I M³/V⁴, contradicting the
stated total. The consistent reading (and the one that makes the stated total
Q_I M²/V⁴ = Q_I/q₁² exact) is #j ≍ Q_I/(q₁M) = Q_I/V² — the trailing "·M" should be
deleted. Cosmetic: the capacity product and the match are unaffected.

---

## §4. Consequences for the master chain (bookkeeping, no theorem changes)

1. FABLE_MASTER_CHAIN §4 L2 (DET-GRAM/POL-FRAME): add the saturated case as a named
   open sub-clause — POL-FRAME's stated scale is valid only on ρ > μ(2σ−1); the
   complementary edges μ ∈ [1/2, 1/2+o(1)] ∪ [1, 1+o(1)] are closed unconditionally
   (this file, S1/S2); the interior is open with missing display §2.4.
2. L4's re-derivation obligation ("with the mixed envelope") now also carries the
   saturated-interior case split.
3. §86(6)'s "decisive positive signal" (capacity match) stands, scoped: exact on
   cases 2/3, first-alternative-routed on case 1, silent on the saturated interior.
4. §89's (α)/(β) grading updates: (β) benign-confirmed (one restatement paragraph);
   (α) upgraded from "needs scope argument or separate (presumably easy) estimate" to
   REAL-CASE-OPEN on the interior — the "easy" expectation is refuted (§2.3).
5. Dial: b\* = 30/13 at σ = 7/10, c\* = 2/15 — no basis to move (all conditional
   objects remain conditional; the two S-lemmas only ADD unconditional coverage).

## §5. Fail-closed inventory

PROVED this session: Lemma S1 (μ ≥ 1 closure, hybrid MVT); Lemma S2 (μ = 1/2+o(1)
closure incl. the binding configuration, squaring + MVT); the exact saturated-region
description and its non-emptiness under every admissible ρ₀ (Fraction-verified:
1/5 > 2/15, ratio X^{1/15}; thresholds 1/3 and 17/24; 2/5 > 17/60); the deficit table
and worst points (μ\* = 1/(3−2σ), Δ\* = (2σ−1)(2−2σ)/(3−2σ); 3/20 at 5/8 for σ = 7/10;
7/60 at ρ₀ → 17/60); the (β) case analysis and the case-1 routing to the first
alternative; the §86(6) typo. NOT claimed: any closure of the saturated interior; any
proof of the case-1 first alternative itself (conditional on POL-FRAME as before, now
with (α)'s scope); any statement about the windows' full texts (not in the workspace —
audited against the corpus spec, per the ASM_W1 precedent). CITED (not re-verified):
the discrete MVT (classical; corpus-banked in Gram form §82(4)); divisor-boundedness of
the standard detector coefficients and their squares (ASM_W1 (c) τ_k-control).
Script: scratchpad `scope_regimes_check.py` (exact Fractions, all asserts pass).

NO PUBLISHING — vault only. PENDING-AUDIT (canon discipline).
