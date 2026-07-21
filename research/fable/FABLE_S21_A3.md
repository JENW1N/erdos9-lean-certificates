# FABLE_S21_A3 — TASK A3 / CHECKPOINT C2: the partial-orbit census under the exponent floor
(2026-07-18, night. Audit of Theorem S2-1's checkpoint C2 — FABLE_REENG_S2_ROUTES.md §1.2(e),
§1.3, adjudicated FABLE_REENG_VERDICT.md §3 gate 2 ("the only checkpoint with conceivable
analytic content"). Inputs read at display level this session: FABLE_REENG_S2_ROUTES.md (full),
FABLE_REENG_VERDICT.md (full), ERDOS9_NEW_CANON.md (full), SQUAD_B1_DERIVATION.md (full),
CONSTANTS_KAPPA_CF.md §§1–2, AUDIT_E9CONC.md (full), SQUAD_E1_REPORT.md (full),
W13_CONSOLIDATION.md (full), SQUAD_B2_DERIVATION.md §§5–8, PHASE2II_BLUEPRINT.md §5,
THEOREM_E9_CONC.md coordinates as cited. Machine verification: scratchpad scripts
c2_partial_orbit_census.py, c2_product_formula_check.py, c2_fermat_class_defect.py (outputs
quoted in §3, exact rationals where stated). Grades fail-closed: PROVED / PROVED-route /
CITED-W / NUMERICAL-exact / REFUTED / GAP. Workspace read-only except this file + scratchpad.
NO PUBLISHING — standing directive.)

## 0. VERDICT UP FRONT

**Split verdict, one line each:**

1. **The restriction question — the checkpoint as scoped — PASSES, and it is mechanical.**
   The grid restriction E = [2, L] → E_ε = [⌈εA⌉, L] is CENSUS-NEUTRAL: every orbit-census
   object the pipeline consumes is either (i) a full/joint-orbit object that never references
   the exponent interval, or (ii) an interval average whose deviation from the orbit truth is
   O(min(d, Ā)/Ā) with a START-POINT-INDEPENDENT constant (finite re-count, §3: worst
   normalized constant 0.251, IDENTICAL scale on both grids across all three ord-regimes).
   Constants rescale by powers of Ā/Ā_ε = (1−ε/θ)⁻¹ = 25/17·(1+O(ρ₀)) and nothing else.
   **No partial-orbit VARIANT of any orbit theorem is needed**: for every fixed prime set the
   joint period is O_S(1) ≪ Ā_ε → ∞, so the shortened interval still populates EVERY pair
   cell of the joint orbit with density (1+O_S(1/Ā_ε))/D². The flagged "conceivable analytic
   content" of the restriction is NOT real (§5).

2. **BUT the audit found a Θ(1) defect in the banked census layer that C2's own target
   display inherits — shared by BOTH grids, pre-existing, NOT restriction-induced.**
   B1 §5.2's display M(N) = Ā²·𝔖₂^{(P)}(N)·(1+O(𝓛⁻¹)) with 𝔖₂^{(P)} := ∏_p λ_p(N) — and its
   descendants CONSTANTS_KAPPA_CF §2.1 (E_N[M|c] = Ā²𝔰_S(c), 𝔰_S := 2∏σ_p), §2.3–2.4
   (c_F = 0.8, δ = 0.0157), THEOREM_E9_CONC I6/§5/Corollary C — is **FALSE as stated**: the
   product over primes is not the conditional mean when the orders d_p are not pairwise
   coprime. The events {p | N−2^a−2^b} are correlated through the joint orbit (period
   lcm d_p); for the four Fermat primes {3,5,17,257} (orders 2,4,8,16, maximally nested) the
   kill-events are v₂(a−b) = 0,1,2,3 — mutually DISJOINT, not independent. At the fingerprint
   class 65535 | N (where all 111 census members live) the banked factor is
   ∏σ_p(0) = 0.615225; the true conditional-mean factor is exactly
   (1/16)·∏_{p∈{3,5,17,257}} p/(p−1) = 0.124998… — **ratio 4.92** [PROVED, closed form +
   exact-rational machine verification + interval verification on both grids, §4].
   S2 §1.2(e)'s display "M_ε(N) = Ā_ε²𝔖₂^{(P)}(N)(1+o(1))" therefore cannot be closed as
   written — for the SAME reason the full-grid version cannot. Repair is scoped in §4.3:
   replace ∏λ_p by the joint-orbit census 𝔖₂^{joint}; mechanical (finite, v₂-stratified),
   with ONE genuinely structural input — floor positivity of the joint census ⟺ an NC2-type
   no-pair-cover statement, which is exactly where the sealed covering-side orbit theorems
   enter the ANALYTIC consumer (for both grids equally). Checkpoint C2 grade: **GAP (shared
   with the banked full grid), repair mechanical, one covering-side input already sealed at
   div-1536 scope.**

3. **Interaction with banked W(c > 2/15): NONE census-side; the unconditional regions match
   exactly** (§6). The W-GEN chain contains no exponent-grid census (Φ_{j,s} is the COMPLETED
   per-cell aggregate over all shifts 2^jt; its census content is the twin series 𝔖(2^jt),
   j-independent for j ≥ 1, PHASE2II §5.4 — per-fixed-integer CRT products, no independence-
   across-primes step anywhere). The defect of item 2 does not touch W13/B3/P2-1/S2-1's
   variance chain — it lives ONLY in the consumer's mean-floor layer.

---

## 1. Which orbit-census statements does the restricted pipeline need? [the inventory]

The restricted pipeline (S2 §1.2 chain: B1-analog expansion → B3 cell census → P2-1 →
W-GEN-STRAT → E1/E9-CONC consumer) consumes orbit-census content at exactly SIX points:

| # | statement | where | role in restricted pipeline |
|---|---|---|---|
| OC1 | Fiber equidistribution: F_q(N) = Ā²f_q(N) + O-errors, f_q = ν_q/d_q² the full-orbit fiber density; "CRT F-multiplicativity, Σ_{q≤P}-controlled" | B1 §5.2 | M_ε main term (S2 §1.2(e)) |
| OC2 | M(N) = Ā²𝔖₂^{(P)}(N)(1+O(𝓛⁻¹)) | B1 §5.2 display | the C2 target display, verbatim with Ā_ε |
| OC3 | E_N[λ_p] = 1 exactly; ΣM = Ā²(x/2)(1+o(1)) | B1 §5.3 | first-moment consistency |
| OC4 | 𝔰-floor machinery: σ_p from exact ⟨2⟩-orbit convolution ν_p; 𝔰_S floors/tails/sup; fat-class fiber floor (τ, ε, δ) | CONSTANTS §2.1–2.4, E9-CONC, AUDIT_E9CONC | the Chebyshev consumer's mean floor (S2 §1.2(e) "𝔰-floor machinery unchanged") |
| OC5 | Out-prime fluctuation: Var_N[M\|c] ≤ Ā⁴𝔰_S(c)²V_out, V_out ≤ 6.25·10⁻⁴ via P_q = orbit-energy collision probabilities + Romanoff tails | CONSTANTS §2.3 | S → ∞ diagonal in the density-zero consumer |
| OC6 | Degenerate-family census: 𝔖_□/𝔖^{(P)} ladder sums Σ₂, Σ₁ (Romanoff/A(u) machinery) | B1 §6, ROMANOFF_ENERGY_EXPLICIT | Term-2/𝒟-block kill (formally checkpoint C1, listed for the boundary) |

NOT needed by the restricted pipeline: the covering-side orbit theorems as PINCER inputs —
NC2ˢᵖ/NC2ᵖ, div-576/{288,576}, KEYSTONE, the funnel orbit theorems F1–F4 belong to Pincer P2
(structural), which operates on E9 itself and is untouched by any detector-grid choice. The
tasking's premise ("the restricted grid breaks the full orbit structure used by the covering
machinery") is, as a premise, FALSE-BUT-PRESCIENT: the restriction breaks nothing (§2), yet
the covering theorems DO turn out to be needed by the analytic consumer — through the §4
repair, and equally for the FULL grid.

## 2. Survival under the grid restriction [PROVED per row, machine-verified §3]

The ONLY properties of the exponent set E that the census chain uses are:
(P1) E is an integer interval with |E| = Θ(A) → ∞;
(P2) min E ≥ 2 (so 4 | h_{ab}: kills q = 1, 2 main-term leakage, B1 §8.2; λ₂ = 2·1[N odd]);
(P3) max E = L (so h ≤ 2^{L+1} ≤ 2x^θ: window containment and G-drift 2πP·2x^{θ−1} = o(1));
(P4) E² is a full product (no pair constraint beyond a, b ∈ E).

E_ε = [⌈εA⌉, L] satisfies all four (P2 a fortiori: min = ⌈εA⌉ ≥ 2; P3 identical since the
TOP is unchanged; P4 per S2 §1.2 — B1 has no pair constraint and none is added). Per-class
counts n_u := #{a ∈ E: a ≡ u (mod d)} = |E|/d + O(1) for ANY interval — the O(1) is
start-point-independent. That is the entire interface between the grid and the census.
Consequently:

- OC3: VERBATIM (the identity E[λ_p] = 1 is distribution-free — holds for every h-law).
- OC1: VERBATIM up to Ā → Ā_ε; the orbit-edge error class O(min(d,Ā)/Ā) is unchanged in
  form and constant (§3, T1: worst normalized constant 0.251 on BOTH grids, attained at
  p = 3 on both).
- OC4's census objects (ν_p, σ_p, sup/min/tails of the product observable): LITERALLY
  UNCHANGED — computed from ν_p alone, no grid reference (§3, T5 reproduces all eight
  CONSTANTS §2.2 worst-prime minima to 4 digits). The 2-adic factor: N − h odd for N odd,
  unchanged; the deeper divisibility 2^{⌈εA⌉} | h is invisible to odd-prime censuses and to
  the model S* (μ(q) = 0 for 4 | q).
- OC5: the collision probabilities P_q for d_q ≪ Ā_ε converge to the full-orbit values on
  both grids (§3, T4: ratio → 1); for d_q ≫ Ā_ε both grids obey the same trivial bound
  C/Ā_ε and the same Romanoff-weighted aggregate control (§5). V_out's finite part
  (q ≤ 2·10⁶, all d_q fixed) is asymptotically grid-free.
- OC6: ladder sums are SUB-GRID-MONOTONE (the g-range shrinks: g ≤ L − εA); the Σ₂/Σ₁/A(u)
  machinery is exponent-interval-free. (C1's rescaling territory; no census issue.)
- OC2: the DISPLAY fails on both grids — §4. The corrected display survives the restriction
  verbatim (§3, T-joint: both grids reproduce the joint-orbit truth to O(D/Ā); at the
  fingerprint class, I_full errs by 2.8·10⁻⁴ and I_ε by 3.7·10⁻⁴ against exact 0.124998).

Precedent inside the workspace for interval-shape-agnosticism (S2 §1.3 already noted it):
the banked pipeline ALREADY uses two different conventions — B1's [2, L] and B2/CONSTANTS'
[0, T] — sharing one census layer. The restriction adds a third interval; the census layer
cannot see the difference beyond (1−ε/θ)-rescalings. [PROVED at the level of the P1–P4
interface; NUMERICAL-exact on the battery]

## 3. The finite re-count [NUMERICAL-exact; scripts in scratchpad]

Setup mimicking A = 403, θ = 5/12: I_full = [2, 168] (Ā = 167), I_ε = [54, 168] (Ā_ε = 115;
floor 54 = ⌈(8/25)·168⌉, ε/θ = 8/25 at ρ₀, δ → 0). Battery: the covering pool
{3,5,7,13,17,241,257,65537} + moderate-ord {97,193,577,673} + large-ord q ∈ (3000, 4513]
with d_q up to 3018 (≫ both interval lengths).

- **T1 (fiber equidistribution, both grids):** max_r |F_I(r)/|I|² − ν_p(r)/d_p²| ≤
  C·min(d,|I|)/|I| with worst C = 0.251 (p = 3, both grids identically); mid- and large-ord
  C ≤ 0.05. Start-point independence confirmed across the full battery.
- **T2 (exact row sums):** Σ_r F_I(r) = |I|² and Σ_r ν_p = d_p² exactly, all primes, both
  grids (the E[λ_p] = 1 mechanism).
- **T3 (multiplicativity):** joint fiber = product of marginals to O(lcm(d₁,d₂)/|I|) with
  the same constant scale on both grids for coprime-order pairs — and a Θ(1) FAILURE for
  (3,5) [norm constants 5.2/3.6, error 0.125 at c = 0] that is IDENTICAL on both grids and
  matches the exact joint-orbit computation: this is the §4 finding surfacing, not a grid
  effect.
- **T4 (collision probabilities):** d ≪ |I|: P_I/P_orbit ∈ [1.000, 1.06] both grids;
  d ≫ |I| (q = 3001, 3011, 3019): P_I inflated over the full-orbit value by 1.15–1.47 —
  both grids equally — and both under the trivial 1/|I| bound by an order of magnitude.
  Confirms: full-orbit pricing valid where the banked file uses it asymptotically (fixed q),
  trivial bound + §5 aggregate where it doesn't.
- **T5 (census layer grid-freeness):** all eight CONSTANTS §2.2 worst-prime minima
  (3: 0.7500, 7: 0.9074, 17: 0.9297, 5: 0.9375, 257: 0.9412, 31: 0.9507, 43: 0.9507,
  683: 0.9559) reproduced from ν_p alone.
- **T6 (the S2 floor mechanism):** v₂(2^a(2^g−1) − 2^{a′}(2^{g′}−1)) ≥ min(a,a′) ≥ 54 on
  2·10⁴ random restricted-grid frequencies, zero failures; b₀(1−ε) = 2 − (30/13)(ρ₀+δ) < 2
  re-checked at ρ₀ ∈ {0.01, 0.05, 0.1}.

## 4. THE FINDING — the product census is not the conditional mean [PROVED; the one
## substantive output of this audit]

### 4.1 The defect, with a one-line checkable core

For a, b uniform on any interval of length → ∞, the vector (2^a mod p)_p equidistributes on
the JOINT ⟨2⟩-orbit (the diagonal cyclic group of order D = lcm d_p), NOT on the product of
the per-prime orbits. Kill-event correlations: p | 2^a + 2^b ⟺ 2^{a−b} ≡ −1 (mod p), which
for p with −1 ∈ ⟨2⟩ (all Fermat primes) reads **v₂(a−b) = k_p exactly** (k_p = 1,2,3,4 minus
one: 3 ↔ v₂ = 0, 5 ↔ 1, 17 ↔ 2, 257 ↔ 3). Distinct Fermat rungs are DISJOINT events, so at
N ≡ 0 (mod 3·5·17·257):

    P(no Fermat prime divides N − h) = 1 − (1/2 + 1/4 + 1/8 + 1/16) = 1/16,

whereas independence (the banked ∏σ_p) would give (1/2)(3/4)(7/8)(15/16) = 0.3076…
Normalized: true factor (1/16)∏p/(p−1) = **0.124998…** vs banked ∏σ_p(0) = **0.615225**
(the number quoted in THEOREM_E9_CONC lines 158–165 and confirmed in AUDIT_E9CONC C2 —
that audit CONFIRMED the computation of the product, not its semantic link to M).
Machine verification (exact rationals): joint-orbit average = closed form exactly; interval
averages from BOTH grids agree with the joint value to O(D/Ā) (2.8·10⁻⁴ / 3.7·10⁻⁴). The
mean and the per-prime marginals of the joint census are EXACTLY the banked ones
(E_c[joint] = 1; E[joint | c mod p] = λ_p(c) — verified exactly), which is why every
first-moment and single-prime cross-check in the workspace passed: the defect is invisible
below the second joint moment and off the nested-order classes.

### 4.2 Exact blast radius [each row re-read at source this session]

BROKEN as displayed (Θ(1) at specific classes; direction varies, some FAIL-OPEN):
- B1 §5.2: "M(N) = Ā²𝔖₂^{(P)}(N)(1+O(log⁻¹x)), 𝔖₂^{(P)} := ∏λ_p" and the parenthetical
  "CRT gives F-multiplicativity up to O(d_q/Ā) orbit-edge errors" — false whenever
  gcd(d_q, d_q′) > 1. (The additive expansion Σ_q(μ(q)/φ(q))A_q and the per-shift series
  M(N) = Σ_{a,b}𝔖^{(P)}(N−h_{ab})-form are FINE — CRT over a fixed integer needs no
  independence. Only the last resummation-to-product step is wrong.)
- CONSTANTS §2.1 display E_N[M|c] = Ā²𝔰_S(c)(1+o(1)) and §2.3's "in-factors aggregate to
  𝔰_S(c)²"; §2.4's fat-class fiber floor c_F = 0.8 with δ_total ≤ 0.0157 (a class with
  product-𝔰_S ≥ τ = 1 can have true conditional mean far below — at Fermat-aligned classes
  the ratio is 0.20: the floor's exceptional-density accounting is unsupported as priced).
- THEOREM_E9_CONC: I6 (imports c_F = 0.8/0.0157), §5's consumer values built on 0.0157, and
  Corollary C's interpretive claims (the "thinness carried ENTIRELY by the four-Fermat
  factor 0.615225" and "residual ≈ 1, statistically neutral" — with the corrected factor
  0.125 the residuals shift by ×4.9; the fingerprint-law ARITHMETIC (65535 | m, 111/111)
  is untouched, its census EXPLANATION changes).
- S2 §1.2(e)'s checkpoint display "M_ε(N) = Ā_ε²𝔖₂^{(P)}(N)(1+o(1))" — inherits all of the
  above verbatim.

SURVIVES (re-checked):
- Everything upstream of the consumer: B1 §§1–4, §6–§8 (per-shift 𝔖(k) for fixed k is an
  exact CRT product — no independence step), B2 Theorem 1/(E_θ) (same reason), B3, W13/W-GEN
  (§6 below), P2-1, S3, and S2-1's variance chain including the v₂ floor mechanism.
- B1 §1.3/§5.4's centering correction Ω(Ā⁴x): survives with the SAME constant — the joint
  census has exact marginals λ_p, so E[(𝔖₂^{joint})²] ≥ E[λ₃²] = 33/32 by conditioning on
  c mod 3 + Jensen. [PROVED]
- Theorem B (E9-CONC) and its walls: 𝔰 := M/Ā² is DEFINITIONAL (AUDIT_E9CONC B1 — "c_F
  genuinely not used"); the τ-uniform Chebyshev d̄(E9 ∩ {𝔰 ≥ τ}) ≤ 4C_var/τ² is intact.
- The sup/min/tail COMPUTATIONS of the product observable 𝔰_S (3.878561 / 0.411633 /
  Chernoff) — correct as statements about that function; what breaks is only its use as a
  proxy for E[M|c].
- SQUAD_D1's 26.95% (separate pipeline, no conditional-mean product step).

### 4.3 The repair [scoped; mechanical + one sealed covering-side input]

Replace, everywhere in the consumer layer, the product census by the joint-orbit census

    𝔖₂^{joint,(P)}(N) := λ₂ · E_{(u,w) uniform mod D_P}[ ∏_{2<p≤P} (p/(p−1))·1[p ∤ N − 2^u − 2^w] ]

(D_P = lcm of the orders; for the S-truncated form, D_S = lcm_{p∈S} d_p = O_S(1)). Then:
(i) M(N) = Ā²𝔖₂^{joint,(P)}(N)(1+o(1)) holds by the SAME equidistribution mechanism, on
BOTH grids, position-free (verified §3/§4.1) — this is the corrected C2 display;
(ii) E[𝔰^{joint}] = 2 and all marginal identities survive exactly (verified);
(iii) tails: for each fixed (u,w)-cell the c-dependence IS a product with independent
factors (N-side CRT is exact), so 𝔰^{joint} is a D²-term mixture of product measures —
Chernoff-by-mixture, finite, v₂-stratifiable (the nested-order structure means the mixture
index is essentially (v₂(u−w), odd-part data)); a cf_census3-style script rewrite;
(iv) **floor positivity — the one structural input**: min_c 𝔰_S^{joint}(c) > 0 ⟺ the
residues (c mod p)_{p∈S} do NOT cover all pair cells of the joint orbit ⟺ an NC2ᵖ-type
no-pair-cover statement for the pool S. This is EXACTLY the canon's dictionary row "level-2
cover impossibility ⟺ no full resonance annihilation" made operational in the analytic
consumer. For S-choices inside the sealed scope, NC2ˢᵖ(div 1536) (§34 dark-prime ledger,
unconditional) supplies it — pending only the same veterans'-object ≡ NC2ᵖ definitional
re-check the canon already flags for Summit 2. The consumer is free to CHOOSE such an S and
push the remaining primes into the out-prime variance V_out — so no new covering mathematics
is required, but the covering pincer's certificates become a LOAD-BEARING input to the
analytic pincer's consumer. (Both grids equally; the restriction plays no role.)
(v) V_out re-derivation: unchanged mechanism; the joint correction touches only the
in-factor aggregate (𝔰_S² → (𝔰_S^{joint})²).

Grade of the repair: PROVED-route, one session (finite recount + floor bookkeeping), no
L-function or exponential-sum input anywhere — the content is COMBINATORIAL (v₂-stratified
joint census), not analytic. Fail-closed: until it is executed, the E1-pipeline arrow
"Var* = o(Ā⁴x) ⟹ d̄(E9) = 0" rests on an unrepaired mean-floor display — for the FULL grid
and the restricted grid alike; §70's reduction of record inherits the same caveat through
the same consumer.

## 5. The d_q ≫ A regime — the flagged "analytic content" dissolved [PROVED]

The only regime where the interval genuinely sees a PARTIAL orbit is d_q ≫ Ā_ε (for fixed
q this never happens asymptotically — d_q is fixed and Ā_ε → ∞; it happens only for q
growing with x). There, no equidistribution is available on ANY grid — and none is used:
(a) per-a, the solution count of 2^b ≡ N − 2^a (mod q) in an interval inside one period is
≤ 1 (injectivity), so F_q(N) ≤ Ā_ε·⌈Ā_ε/d_q⌉ and the collision probability obeys the
trivial bound P ≤ C/Ā_ε — position-free (numerically: T4's large-ord rows);
(b) any prime entering a nonzero shift/collision must divide a nonzero integer of size
≤ 2^{L+2}, so the effective conductor range is q ≤ 4x^θ; the aggregate of the trivial
bounds over that range is Σ_{q ≤ 4x^θ} C/(Ā_ε(q−2)) = O(loglog x / log x) = o(1) —
vanishing on both grids;
(c) everywhere the banked pipeline needs actual CANCELLATION it uses full-orbit Gauss-sum /
subgroup-energy bounds at FIXED moduli (asymptotically complete orbits) plus Romanoff/A(u)
summability weights 1/(q d_q), 1/(ord_m(2)∏(q−2)) — all interval-length-only, never
position- or start-point-dependent. No incomplete-orbit exponential sum (Korobov/Postnikov
segment-sum technology) is consumed ANYWHERE in the chain, on either grid.
Hence: no analytic content in C2's restriction question. The real content found (§4) is
combinatorial and shared. [PROVED at the level of the banked displays; the terse
"Σ_{q≤P}-controlled" line of B1 §5.2 should on repair be expanded to (a)–(c) explicitly —
its product-resummation clause is the §4 defect.]

## 6. Interaction with the banked W(c > 2/15) [PROVED: none census-side; regions match]

(i) W-GEN's object Φ_{j,s} is the COMPLETED cell aggregate over ALL shifts 2^jt,
0 < |t| ≤ 2^s — not over realized grid differences (the completion device, B3 §4.3; S2
§1.2(c) keeps it). Its census content: the twin series 𝔖(2^jt) and its averages
Σ_{0<|t|≤T₀}𝔖(2^jt) ≤ c_𝔖T₀ (B3 §2 line 211), per-fixed-integer CRT products,
j-independent for j ≥ 1 (PHASE2II §5.4: "the 2-adic factor saturates"). No exponent-grid
census, no independence-across-primes step, hence NO exposure to the §4 defect and NO
partial-orbit sensitivity. The banked W(c) for c > 2/15 applies VERBATIM to every cell of
the restricted tower {j ≥ εA, s ≥ 3, j + s ≤ θA} — a SUBSET of the banked quantifier range
{2 ≤ j, j + s ≤ θA} (W13_CONSOLIDATION, uniform over the binding tower).
(ii) Unconditional-region match: the restricted functional's unconditional region from the
banked dial is exactly {cells with ϑ_s > 2/15} ∩ (restricted tower) — the same inequality
sup b_env(σ)(1−ϑ_s) < 2 per cell, insertion product 2^j·(x/y) = x^{1−ϑ_s} unchanged (canon
Filter 2's modulus×height = x^{1−c}). Nothing shrinks and nothing new is claimed here.
(iii) The ADDITIONAL unconditional content S2 claims on the restricted tower (ζ- and
sub-ρ₀-conductor slices absorbed at ALL cells, including ϑ_s ≤ 2/15, via
b₀(1 + ϑ_i − ϑ_j − ϑ_s) < 2) is W-GEN-STRAT = checkpoint C4, not C2; its slice-cover
completeness was independently re-verified by the adjudicator (VERDICT §1, §6). C2 touches
it nowhere. Arithmetic re-checked here: b₀(1−ε) = 2 − (30/13)(ρ₀+δ) < 2 (§3, T6).
(iv) P2-1's shallow-stream constant: Σ_{j≥εA}Σ_{s<cA} s² ≤ (1−ε/θ)(c/θ)³L⁴/3 — re-derived,
matches S2 §1.2(c); the cell charge is the grid-free c₁ ≤ 8c_𝔖 sieve/census ceiling
(PHASE2II line 185). Mechanical. ✓

## 7. Boundaries: what this checkpoint does NOT cover

- C1 (B1 §§1–6 constant re-runs on E_ε), C3 (𝒦*_ε cell census — the v₂ argument is done,
  VERDICT §6), C4 (W-GEN-STRAT write-out), C5 (consumer constants at Ā_ε): expected
  (1−ε/θ)-rescalings, unaudited here — EXCEPT that C5 must now run on the §4.3 repaired
  joint census, and C1's re-run of B1 §5.2 must adopt the corrected display.
- The covering pincer (P2) is entirely unaffected by the grid restriction (it never sees
  the detector). Its certificates acquire a NEW consumer via §4.3(iv).
- Nothing here bears on (DH-pow) itself, on S3's no-go, or on the S2-vs-S3 reconciliation.

## 8. CHECKPOINT VERDICT + hand-offs

**C2 (restriction question): PASSES — mechanical, finite re-count executed (§3), no
partial-orbit variant of any orbit theorem needed, no analytic content. The exponent floor
is census-neutral.**

**C2 (as a gate for Theorem S2-1): GAP, NOT restriction-induced — the checkpoint's target
display inherits the banked product-census defect (§4), which equally gates the FULL-grid
pipeline's consumer (and hence also §70's reduction of record as currently written). S2-1's
variance chain is untouched; its final arrow shares the consumer repair with everything
else.** Fail-closed consequence: Theorem S2-1 remains PROVED-route PENDING-AUDIT with C2
half-closed; the half that remains is SHARED debt, not new debt, and it is mechanical
modulo one sealed covering-side input.

Hand-offs, in order:
1. **Joint-census repair session** (§4.3): corrected displays in B1 §5.2 / CONSTANTS §2 /
   E9-CONC consumers; cf_census3-style joint recount (v₂-stratified, mixture-Chernoff);
   re-derive (τ, ε, δ) and the fat-class floor on 𝔖₂^{joint}; re-run E9-CONC's Cor C
   residuals (expect ×4.9 shift at the fingerprint class — the "residual ≈ 1" reading will
   not survive). One session, no analytic input.
2. **Floor-positivity bookkeeping**: fix an S inside the div-1536 sealed scope, cite §34's
   NC2ˢᵖ certificate, execute the veterans'-object ≡ NC2ᵖ definitional re-check (already on
   the canon's Summit-2 list — one item now serves two consumers).
3. Then C1/C3/C4/C5 as ordered in FABLE_REENG_VERDICT §3, with C5 on the repaired census.
4. Canon: on audit of THIS file, add to §3's cliff list the one-line lesson: "product-form
   local censuses over ⟨2⟩-orbits are invalid across primes with non-coprime orders — the
   joint orbit is the object; Fermat rungs are disjoint, not independent" (it is Face A's
   v₂-grading seen from Face D — the dictionary predicted it).

NO PUBLISHING — vault only. This file is PENDING-AUDIT (canon discipline).
