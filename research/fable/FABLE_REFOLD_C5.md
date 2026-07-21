# FABLE_REFOLD_C5 — REFOLD item C5: the consumer chain at Ā_ε, consuming FABLE_CENSUS_R1 §4.4 VERBATIM

(2026-07-21, session b3ba2db7; refold work-list item C5 of MATH_NOTES §95 /
FABLE_CENSUS_VERDICT §5 item 4. Inputs read this session: MATH_NOTES §95 (+ §77,
§88-context, §90-context, §92 census history), FABLE_CENSUS_VERDICT.md (FULL),
FABLE_CENSUS_R1.md (FULL, §4.4 the consumed object), FABLE_CENSUS_R2.md §4 (+ §0
context), FABLE_CENSUS_R3.md (structure + App. C status), FABLE_CENSUS_CAVEAT.md
(FULL), FABLE_REENG_S2_ROUTES.md §§1.2(e)–1.4 (the C5 definition),
THEOREM_E9_CONC.md §§3–5 (the consumer form), SOL2_JOINT_CENSUS_REPAIR_AUDIT §4
(criterion (4.3)). Machine verification: scratchpad/refold_c5_check.py — exact
rationals, ALL ASSERTS PASS; includes a FIFTH independent implementation of the
Fermat-block histogram (direct (ℤ/16)² × 65535-class enumeration). Grades
fail-closed: PROVED / PROVED-route / PROVED-numerics / NUMERICAL-hybrid /
CONDITIONAL / GAP / REFUTED. Verification on the full object; the expected answer
was never used as input (the 9.766 and every δ-row are re-derived from τ, ε, V_out
and checked AGAINST the record afterwards). Workspace read-only except this file +
scratchpad. NO PUBLISHING — vault only.)

## §0. VERDICT UP FRONT

1. **C5 is EXECUTED.** The consumer chain at Ā_ε is written out in full (§3),
   consuming FABLE_CENSUS_R1 §4.4 verbatim: **τ = 0.8, ε = 0.2, c_F = (1−ε)τ =
   0.64, δ_total ≤ 0.0273**, plus the certified mass form (≥ 11.0% of odd N at
   M ≥ 0.8·Ā²; PROVED-route, coupling-free). Headline, labeled per
   FABLE_CENSUS_CAVEAT §4.2 (recommendation 2) and VERDICT block 4.E:

   **EXPLICIT DENSITY BOUND (fixed pool): d̄(E9 | odd) ≤ (4/c_F²)·C_var^{(ε)} +
   δ_total = 9.766·C_var^{(ε)} + 0.0273.**

2. **The 9.766 is re-derived and verified exactly**: 4/c_F² = 4/(16/25)² =
   **625/64 = 9.765625 exact**; the display 9.766 is the 4-significant-figure
   UP-rounding — fail-closed direction confirmed (§4). The banked/old display
   6.25·C_var + 0.0157 (c_F = 0.8) is REFUTED-as-priced upstream (R1 §4.4,
   VERDICT §0) and appears here only in the contrast table (§6).

3. **The repaired constants transfer to the restricted grid E_ε with NO
   renormalization.** The Chebyshev ratio 4C_var/c_F² is invariant under
   Ā → Ā_ε: mean² and variance are both normalized by Ā_ε⁴, so every
   (1−ε_g/θ)-power of S2-ROUTES §1.3 cancels inside the consumer; the grid enters
   only through C_var^{(ε)} (the E_ε-grid variance constant, owed by C1/C3) and
   the o(1)'s. C5 therefore installs the CONSTANT PAIR (9.766, 0.0273) and leaves
   C_var^{(ε)} symbolic — fail-closed, no numeric branch value is asserted here
   (§3.6).

4. **Fixed-pool scope qualifier stated in every theorem** (§3.3, §3.4, §3.5, per
   CAVEAT §1.2/§4.2): the conclusion is a BOUND, not d̄ = 0, and within the fixed
   pool it is provably bounded AWAY from zero: δ_total ≥ P[𝔰^{hyb} < 0.8] ≥
   1.526·10⁻⁵ (the 65535-aligned sliver is real census mass, every such class
   provably < 0.42 < τ), and V_out(S) > 0 for every fixed S (SOL2 (3.4)). The
   d̄(E9) = 0 arrow additionally requires the OPEN growing-pool lower-tail census,
   criterion (4.3) of SOL2 §4 — this file does NOT close it and does not
   overstate (§5).

5. **One display note found (fail-closed direction handled, no grade change):**
   in R1's §4.2/§4.4 tables the τ = 0.8 row's displayed components sum to
   0.0117 + 1/64 = 0.027325 > 0.0273 (the record; the other three rows all round
   UP). The record 0.0273 corresponds to the unrounded stage-3b thin-mass; a
   consumer deriving strictly from three-digit displays may cite δ_total ≤ 0.0274
   — break-even then moves from K ≤ 1.2055 to K ≤ 1.2053, i.e. by 1.7·10⁻⁴,
   direction-stable, no downstream consequence. Constant of record stays 0.0273
   (same class as VERDICT §2.3's display note). (§4.2)

6. **Bonus verification depth:** the Fermat-block recount was re-implemented from
   scratch a FIFTH time (direct grid enumeration, independent of R1/R2/R3/
   verdict_check code paths): min 𝒥 = 65535/524288 with UNIQUE argmin at the
   fingerprint class, histogram head (16,1),(31,16),(32,240), E_c[𝒥] = 1 exact,
   ratio 315/64 exact, rung inventory {3,5,17,257,641} re-scanned (§4.3). All
   byte-agree with the four prior implementations.

Grades: the chain assembly is PROVED-route at the certified mass form and
NUMERICAL-hybrid at the sharp (τ, ε, δ) table — both grades carried VERBATIM from
R1 §4.4 (the G-coupling ±11% flag included); the final display is CONDITIONAL on
C1/C3 supplying C_var^{(ε)}. Dial (b* = 30/13 at σ = 7/10, c* = 2/15): UNMOVED.

---

## §1. Notation, and the ε-clash guard

Two DIFFERENT ε's collide in the C5 context; this file fixes the convention:

- **ε = 0.2** — the Chebyshev split parameter of R1 §4.4 (δ(ε) = V_out/ε²).
  Consumed verbatim; the symbol ε is reserved for it below.
- **ε_g** — the grid-restriction parameter of RED-ε (S2-ROUTES §1.2:
  ε_g := 2/15 + ρ₀ + δ ∈ (2/15, θ), θ = 5/12). Everywhere S2-ROUTES writes E_ε,
  Ā_ε, M_ε, Var*_ε, read the subscript as ε_g.

Objects (all as banked): E_{ε_g} := {a : ε_g·A ≤ a, pairs constrained as in B1,
2^a + 2^b ≤ 2x^θ}; **Ā_ε := |E_{ε_g}| = (1 − ε_g/θ)·L·(1+o(1)) = Θ(A)**
(S2-ROUTES §1.2); M_ε(N) the restricted-grid singular-series model;
S = {odd p ≤ 3000} (429 primes) the fixed pool of record; 𝔰_S^{joint}, 𝔰^{hyb},
ρ_R as in R1 §1; 𝒥_S as in R2 §4; C_var^{(ε)} defined by Var*_ε ≤
C_var^{(ε)}·Ā_ε⁴·x·(1+o(1)) (Theorem A on E_{ε_g}; C1/C3's output). d̄ = upper
density within odd numbers.

## §2. Exact hypotheses consumed (each with source and grade)

- **(H1) Corrected mean display on E_{ε_g}** (checkpoint C2 — EXECUTED):
  M_ε(N) = Ā_ε²·𝔖₂^{joint,(P)}(N)·(1+o(1)), joint census, grid-shape-free.
  [FABLE_S21_VERDICT §6.1 ⟶ R1/R2/R3, consolidated FABLE_CENSUS_VERDICT block
  4.E; R1 §6.5b both-grid interval checks: errs 4.8·10⁻⁴ (I_full = [2,168]) and
  2.5·10⁻⁴ (I_ε = [54,168]) at the fingerprint class; the restriction is a unit
  rotation, census-neutral (A3 §2; SOL2 (1.1)). Grade: PROVED-route +
  NUMERICAL-exact.]
- **(H2) Conditional-mean truncation:** E_N[M_ε | c] = Ā_ε²·𝔰_S^{joint}(c)·
  (1 + O_S(1/T) + O(𝓛^{−B})) — B2 Prop 3 equidistribution, joint-orbit period
  D_S = O_S(1), identical on both grids. [R1 §4.1. PROVED-route.]
- **(H3) Out-prime variance:** V_out ≤ 6.25·10⁻⁴ = 1/1600, UNCHANGED by the
  repair (the mechanism never used cross-prime independence; in-factor aggregate
  is (𝔰_S^{joint})²); δ(ε) = V_out/ε². [CONSTANTS §2.3 via R1 §4.1.
  PROVED-route + NUMERICAL.]
- **(H4) Thin-mass table:** P[𝔰^{hyb} < 0.8] ≤ 1.17·10⁻² (v₂-stratified
  mixture-Chernoff; calibrated against cf_census3). [R1 §4.2. NUMERICAL-hybrid —
  the ±11% G-coupling flag is carried verbatim; the certified anchor is (H5).]
- **(H5) Exact first moment + certified sup:** E[𝔰^{joint}] = 2 exact;
  𝔰^{joint}(c) ≤ 2·ρ_R^{max}·∏_G p/(p−1) ≤ 8.93294 pointwise. [R1 §4.3.
  PROVED-route, coupling-free.]
- **(H6) Variance input at E_{ε_g}:** Var*_ε ≤ C_var^{(ε)}·Ā_ε⁴·x·(1+o(1)).
  [Theorem A re-run = C1 (B1 §§1–6 on E_ε) + C3 (𝒦*_ε cell census); the variance
  chain is untouched by the census repair — blast radius CONFINED, VERDICT §0.3.
  Grade here: CONDITIONAL (C1/C3 write-outs owed; v₂ argument for C3 done and
  machine-checked per VERDICT §5.2).]
- **(H7) Floor positivity (qualitative anchor only):** R2 §4 chain — certificate
  Σ zMax ≤ 176380 < 184320, no-cover ⟹ no zero class, NC2ˢᵖ(div 1536),
  Summit-2 definitional re-check EXECUTED (R1 §7.2 ≡ R2 §3). NOT quantitatively
  load-bearing in this consumer (the mean-sup floor (H5) is coupling-free and
  cover-free, R1 §7.1); cited as the anchor per CAVEAT §2.4. [PROVED.]
- **(H8) D1 comparison record:** d̄(E9 | odd) ≤ 1 − 0.269504 = 0.730496,
  unconditional, workspace-banked. [THEOREM_E9_CONC §5, I8. Used only in §6's
  bookkeeping.]

NOT consumed: any Θ(1) uniform floor over all classes (RETIRED, R1 §4.4); the
strict pure-pair NC2ᵖ(div 1536) (OPEN, consumed by nothing); certificate
reweighting (DEAD, CAVEAT §3.4: Σ 1/d_p = 563/384 > 1); the growing-pool census
(4.3) (OPEN — see §5).

## §3. The consumer chain at Ā_ε (the write-out)

### 3.1 Step 1 — the mean-floor event (R1 §4.4 verbatim, transported by H1/H2)

For τ = 0.8, ε = 0.2: split 𝔰-thinness from out-prime fluctuation. By (H2) + (H3)
+ (H4), for x → ∞ all but

    (P[𝔰^{hyb} < τ] + δ(ε) + o(1))·(x/4)  ≤  (0.0117 + 1/64 + o(1))·(x/4)
                                          =  (δ_total + o(1))·(x/4),   δ_total ≤ 0.0273,

of odd N ∈ 𝒲 satisfy

    M_ε(N) ≥ (1−ε)·τ·Ā_ε² = c_F·Ā_ε²,     c_F = (1−ε)τ = 0.64 = 16/25 exact.

(Same two-layer mechanism as CONSTANTS §2.4's consumer, now on the joint census:
the class is 𝔰-fat with probability ≥ 1 − P[𝔰^{hyb} < τ], and within a fat class
Chebyshev on the out-primes at relative accuracy ε costs δ(ε) = V_out/ε² = 1/64
exactly.)

### 3.2 Step 2 — the Chebyshev consumer (B2 §7 mechanism at Ā_ε)

If N odd, N ∈ 𝒲, ρ_ε(N) = 0, and M_ε(N) ≥ c_F·Ā_ε², then (ρ_ε − M_ε)² = M_ε² ≥
c_F²·Ā_ε⁴. Chebyshev against (H6):

    #{such N} ≤ Var*_ε/(c_F²·Ā_ε⁴) ≤ (C_var^{(ε)}/c_F²)·x·(1+o(1)).

Dividing by |odd ∩ 𝒲| = x/4 and adding Step 1's exceptional mass (dyadic
summation preserves both constants, RECON §2.1–2.2 route):

    d̄(E9 | odd) ≤ (4/c_F²)·C_var^{(ε)} + δ_total.

### 3.3 THEOREM C5-1 (mean-floor consumer at Ā_ε — EXPLICIT DENSITY BOUND)

**Theorem C5-1 (PROVED-route skeleton; tail constant NUMERICAL-hybrid;
CONDITIONAL on C1/C3 for C_var^{(ε)}).** Assume (H1)–(H4), (H6). Then

    **d̄(E9 | odd) ≤ (4/c_F²)·C_var^{(ε)} + δ_total = 9.766·C_var^{(ε)} + 0.0273**
    (exact coefficient 625/64 = 9.765625; τ = 0.8, ε = 0.2, c_F = 0.64).

**FIXED-POOL SCOPE (per FABLE_CENSUS_CAVEAT §1.2/§4.2; stated as part of the
theorem):** all census constants live at the FIXED pool S = {odd p ≤ 3000}
(truncation S₁₅₃₆ where R2 §4 is invoked). The conclusion is an EXPLICIT
POSITIVE DENSITY BOUND — it is NOT d̄ = 0 and cannot be improved to d̄ = 0 within
this scope: δ_total ≥ P[𝔰^{hyb} < 0.8] ≥ 1.526·10⁻⁵ (certified: every
65535-aligned class has 𝔰^{hyb} ≤ 0.417 < 0.8, and the sliver's mass 1/65535 is
real census measure), and V_out(S) > 0 for every fixed S (SOL2 (3.4)), so
δ(ε) > 0 at every fixed ε. The arrow to d̄(E9) = 0 additionally requires the
growing-pool lower-tail census, criterion (4.3) of
SOL2_JOINT_CENSUS_REPAIR_AUDIT §4 — OPEN (see §5).

### 3.4 THEOREM C5-2 (certified mass form at Ā_ε — the PROVED-route anchor)

**Theorem C5-2 (PROVED-route, coupling-free).** Assume (H1)–(H3), (H5). For
x → ∞, at least

    (0.1261 − 0.0157 − o(1))·(x/4) = (11.0% − o(1)) of odd N ∈ 𝒲

carry M_ε(N) ≥ 0.8·Ā_ε²·(1+o(1)). (Mean-vs-sup on the TRUE joint: P(𝔰^{joint} ≥
1) ≥ (2−1)/(8.93294−1) = 0.12606; exact leak δ(0.2) = 1/64 = 0.015625; margin:
fat mass = 8.03 × the leak. No covering-side input and no G-coupling input is
consumed.)

**FIXED-POOL SCOPE:** same qualifier as Theorem C5-1, verbatim — the 11.0% mass
statement is a fixed-pool statement about S = {odd p ≤ 3000}; along growing
pools only the pointwise-positivity half survives (CAVEAT §1.1–1.2), and no
density-zero conclusion is implied.

### 3.5 Theorem B_ε (τ-uniform concentration — unchanged, recorded for completeness)

Theorem B's inequality d̄(E9 ∩ {N odd : 𝔰(N) ≥ τ}) ≤ 4·C_var^{(ε)}/τ² (within
odds) transfers verbatim to E_{ε_g}: it is 𝔰-definitional, never uses c_F or any
census constant, and was scoped untouched by the repair (VERDICT §0.3; E9-CONC
§3). Walls τ* = 2√C_var^{(ε)} rescale only through C_var^{(ε)}.

**FIXED-POOL SCOPE:** the exclusion is τ-uniform but its census interpretation
(which classes are "thin") again reads the fixed-pool 𝒥_S; same qualifier.

### 3.6 Why the constants transfer with NO renormalization (the (1−ε_g/θ) audit)

S2-ROUTES §1.3 (checkpoint C5) says "constants scale by (1−ε_g/θ) powers". The
audit of where those powers land, item by item:

- Ā_ε² in the mean (H1) and Ā_ε⁴ in the variance (H6): the Chebyshev ratio
  M_ε²/Var*_ε carries (Ā_ε⁴/Ā_ε⁴) — ALL (1−ε_g/θ) powers cancel. The pair
  (4/c_F², δ_total) is grid-free.
- The census factors 𝔰_S^{joint}, 𝔰^{hyb}, V_out: grid-shape-free by (H1)/(H3)
  (R1 §6.5b; A3 §§1–3 restriction census-neutral). No power enters.
- The window count |odd ∩ 𝒲| = x/4: unchanged.
- The ONLY grid-dependent object is C_var^{(ε)} itself (level masses c_j(L−j)³
  start at j = ε_g·A — C3; Term-2/𝒟-block constants — C1; "expect only the
  (1−ε_g/θ)-power rescalings", S2-ROUTES §1.3). Fail-closed, C5 asserts NO
  numeric value and NO improvement: the branch table of E9-CONC §5 is inherited
  SYMBOLICALLY in C_var^{(ε)} until C1/C3 land their final constants.

Conclusion: the repaired pair (9.766, 0.0273) is the correct and complete C5
constant installation; there is nothing further for C5 to rescale.

## §4. Re-derivation of 9.766 and the verification log (refold_c5_check.py — ALL ASSERTS PASS)

### 4.1 The coefficient, exact

    c_F = (1−ε)τ = (1 − 1/5)(4/5) = 16/25 = 0.64 exact
    4/c_F² = 4·(25/16)² = 2500/256 = **625/64 = 9.765625 exact**
    display 9.766 = 4-s.f. UP-rounding  [fail-closed direction — verified]
    δ(0.2) = V_out/ε² = (1/1600)/(1/25) = **1/64 = 0.015625 exact**
    (display 0.0157 up-rounds — fail-closed).

### 4.2 δ_total decomposition, all four table rows re-summed

| τ | thin display + 1/64 | record | direction |
|---|---|---|---|
| 0.3 | 0.015640 | 0.0157 | UP (fail-closed) |
| 0.5 | 0.019545 | 0.0196 | UP (fail-closed) |
| **0.8** | **0.027325** | **0.0273** | **DOWN by 2.5·10⁻⁵ — display note** |
| 1.0 | 0.082325 | 0.0824 | UP (fail-closed) |

The headline row's record 0.0273 reflects the unrounded stage-3b thin-mass
(≤ 1.1675·10⁻²); the displayed 1.17·10⁻² is itself a rounding. Constant of
record UNCHANGED at 0.0273; strict display-derived consumption may cite 0.0274
(break-even K moves by 1.7·10⁻⁴ — negligible, direction-stable). Same class as
VERDICT §2.3's display note; flagged for the canon-maintenance pass, no grade
change.

### 4.3 The census constants behind the chain (5th independent implementation)

- Fermat block {3,5,17,257}, direct (ℤ/16)² enumeration + all 65535 classes:
  min 𝒥 = 65535/524288 = 0.1249980926513671875, UNIQUE argmin at 65535 | c;
  histogram head (16,1),(31,16),(32,240); E_c[𝒥] = 1 EXACT; banked product
  20643525/33554432; ratio **315/64 = 4.921875 exact**; disjoint-rung closed
  form (1 − Σ1/d_p)·∏p/(p−1) ≡ enumeration. All byte-agree with R1/R2/R3/
  verdict_check (implementations 1–4).
- Rung inventory re-scanned from a fresh sieve (429 odd primes ≤ 3000): pure
  2-power orders exactly {3,5,17,257,641}; ord₆₄₁(2) = 64; rung 4 vacant.
- Mass-form arithmetic: ∏_R p/(p−1) = 8401587/4194304 = 2.0030944; ∏_G =
  3.5676564 (fresh sieve product, matches R1); sup ≤ 2·1.25193402·3.5676564 =
  8.93294; floor (2−1)/(8.93294−1) = 0.126057 (R1's display 0.1261 is a 4-d.p.
  round-UP of a LOWER bound — overstates by 4·10⁻⁵, but the headline consumes
  0.1261 − 0.0157 = 0.1104 and the exact values give 0.126057 − 0.015625 =
  0.110432: **the 11.0% headline is safe both ways**; recorded for hygiene);
  fat/leak ratio 8.03 ≥ 8.0. ✓
- Cor C shift replay: [0.8344, 1.1716] × 315/64 = [4.1068, 5.7665] ≡ record. ✓

### 4.4 Break-even arithmetic (see §6)

(0.730496 − 0.0273)/(625/64) = 0.072007 ⟹ C_var^{(ε)} ≤ 0.0720; with C_var =
(112/1875)·K exact (γ = 2/5: (4/3)(γ³ − (3/4)γ⁴) = 112/1875 = 0.0597333),
K ≤ 1.2055 — reproduces R1 §4.4's "C_var ≤ 0.0720 ⟺ K ≤ 1.205". ✓

## §5. The fail-closed conclusion boundary: a BOUND, not d̄ = 0

Per the tasking and CAVEAT §4.2, stated maximally explicitly:

1. **What Theorem C5-1 concludes:** an explicit positive density bound
   d̄(E9 | odd) ≤ 9.766·C_var^{(ε)} + 0.0273 — a stepping stone (CAVEAT
   recommendation 2), never the closure.
2. **Why the fixed pool can NEVER give zero (two independent floors on the
   bound itself):** (i) δ(ε) = V_out/ε² > 0 — V_out(S) is bounded below by any
   single omitted prime's term (SOL2 (3.4)); (ii) the thin mass is real:
   P[𝔰^{hyb} < 0.8] ≥ 1/65535 = 1.526·10⁻⁵ certified (every 65535-aligned class
   sits at 𝔰^{hyb} ≤ 0.417). So the bound is ≥ 1.526·10⁻⁵ at ANY C_var^{(ε)},
   and in practice ≥ 0.0273 as installed.
3. **The only route past the boundary:** the growing-pool lower-tail census,
   criterion (4.3) (SOL2 §4: η_n → 0 and V_n/c_n² → 0 along pools S_n) — OPEN,
   confirmed as the right target from three independent framings (CAVEAT §2.4).
   Candidate architecture: the CAVEAT §3.3 stratum-floor route (L1–L4 PROVED;
   Fermat-divisor + covering-system pricing assembly = ROUTE only), with the
   F_n(η) histogram (CAVEAT §3.5) as the mandatory cheap falsification probe to
   run FIRST. If and only if (4.3) closes does the diagonal consumer
   d̄(E9) ≤ η_n + C·V_n/c_n² (SOL2 (4.2)) upgrade the conclusion to d̄(E9) = 0.
   C5 takes no position on whether it will close.
4. **Refold consequence (VERDICT §5 item 7):** as long as (4.3) is open, the
   RED-ε statement must be refolded with its conclusion restated as this
   explicit density bound (option (b), the fail-closed default) — Theorem C5-1
   is exactly the restated conclusion, ready for that refold.

## §6. Break-even bookkeeping vs D1 (direction-stable; unchanged verdicts)

Against the unconditional D1 record d̄(E9 | odd) ≤ 0.730496 (H8):

    9.766·C_var^{(ε)} + 0.0273 ≤ 0.730496  ⟺  C_var^{(ε)} ≤ 0.0720  ⟺  K ≤ 1.2055
    (banked, REFUTED-as-priced pair was: 6.25·C_var + 0.0157 ⟺ C_var ≤ 0.114368
     ⟺ K ≤ 1.9146 — the repair TIGHTENS break-even by ×1.588).

Every E9-CONC §5 "loses to D1" verdict is direction-stable (the repaired
coefficient is larger and δ_total is larger): on all priced branches (C_var =
188.3 / 150.6 / 144.3 / 15.71 / 2.15) the consumer remains vacuous against D1 —
the repair fixed the mean-floor layer's mathematical integrity, not its
competitiveness (R1 §4.4, carried verbatim). The measured floor K ≥ 36 sits ×30
above the repaired break-even.

## §7. Hand-offs; what C5 does NOT do

- NOT done here (stays with its owners): C1 (B1 §§1–6 constants on E_ε — the
  numeric C_var^{(ε)} branch table), C3 (𝒦*_ε cell-census write-out), C4
  (W-GEN-STRAT with the ρ₀-split partition repair), S2-2's separate audit, A1
  re-adjudication, the (4.3)-vs-density-bound scope DECISION of VERDICT §5.7
  (this file supplies the fail-closed option-(b) text but does not decide),
  canon blocks 4.A–4.I application (canon-maintenance pass; repair agents
  read-only).
- Flag handed to canon maintenance: the §4.2 display note (τ = 0.8 row,
  0.027325 vs 0.0273) and the 0.1261-rounding hygiene note (§4.3) — both
  no-grade-change, both recorded so the sharper/safer citations exist.
- Interaction with Theorem B_ε: none needed (c_F-free); with D1: bookkeeping
  only (§6).
- The G-coupling cluster expansion (would upgrade the NUMERICAL-hybrid tail to
  PROVED at τ ≥ 0.5): still optional, still consumer-less (R1 §9).

**VERDICT: C5 EXECUTED — the consumer chain at Ā_ε is written out consuming
FABLE_CENSUS_R1 §4.4 verbatim (τ = 0.8, ε = 0.2, c_F = 0.64 = 16/25,
δ_total ≤ 0.0273, + the certified 11.0% mass form as the PROVED-route anchor),
with the headline labeled EXPLICIT DENSITY BOUND per FABLE_CENSUS_CAVEAT:
d̄(E9 | odd) ≤ 9.766·C_var^{(ε)} + 0.0273, coefficient re-derived exactly as
4/c_F² = 625/64 = 9.765625 (display up-rounds, fail-closed). The constants
transfer to the restricted grid with no renormalization (all (1−ε_g/θ) powers
cancel in the Chebyshev ratio; the grid lives only in C_var^{(ε)}, owed by
C1/C3 — the chain is CONDITIONAL there). Every theorem carries the fixed-pool
scope qualifier; the conclusion is a BOUND bounded away from zero
(≥ 1.526·10⁻⁵ at any C_var), NOT d̄ = 0 — the zero arrow stays gated by the
OPEN growing-pool criterion (4.3), stratum-floor route + F_n(η) probe first.
Machine verification: refold_c5_check.py, exact rationals, ALL ASSERTS PASS,
including a fifth independent Fermat-block implementation byte-agreeing with
the four of record. One display note (τ = 0.8 row sums to 0.027325 vs record
0.0273; strict fallback 0.0274, break-even moves 1.7·10⁻⁴) — fail-closed,
no grade change. Break-even vs D1: K ≤ 1.2055, direction-stable, all priced
branches still lose. Dial UNMOVED. NO PUBLISHING — vault only.**

This file is PENDING-AUDIT (canon discipline).
