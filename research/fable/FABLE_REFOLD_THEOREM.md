# FABLE_REFOLD_THEOREM — the RED-ε refold theorem: the (DH-pow)-CONDITIONAL explicit density bound for E9

(2026-07-21, session b3ba2db7. DRAFTING task: the faithful theorem write-up of the
RED-ε refold, now that BOTH refold gates clear — Gate 1 **S2-2-CLEAN**
(FABLE_S22_AUDIT), Gate 2 **A1-SUPERSEDED** (FABLE_A1_READJ). Consumes, at the grades
their adjudications assigned: C1 (FABLE_REFOLD_C1, corrected census constants), C3
(FABLE_REFOLD_C3, 𝒦*_ε cell census), C4 (FABLE_REFOLD_C4, W-GEN-STRAT under the
MANDATORY A1 §3.2 ρ₀-split — NOT the refuted 2/15-split), C5 (FABLE_REFOLD_C5, the
consumer chain / Theorem C5-1), S2-2 (FABLE_S22_AUDIT, with the LOAD-BEARING "on the
full tower" qualifier), and the assembled A1-supersession. Adjudication of record:
FABLE_REFOLD_VERDICT (five deliverables ACCEPTED, 87/87), FABLE_UNLOCK_VERDICT (both
gates clear; the conditional-conclusion correction), MATH_NOTES §§108–112 (§112 binding).
§94 discipline at every identification. Grades PROVED / PROVED-numerics / CITED /
CONDITIONAL / GAP / REFUTED. This assembles no new mathematics; it states the assembled
result with the correct conditional conclusion. **The mathematics is drafting-ready; the
one thing this write-up must not do is call the conclusion "unconditional" or "density
zero."** DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED. NO PUBLISHING — vault only.
This file is PENDING-AUDIT.)

---

## §0. VERDICT UP FRONT (what the RED-ε refold is, and is not)

**Both refold gates clear ⟹ the RED-ε refold is EXECUTABLE (draftable).** Gate 1 =
S2-2-CLEAN; Gate 2 = A1-SUPERSEDED. These were the exactly-two open §7(iii)/(iv)
conditions (REFOLD_VERDICT §5; §110). `refoldReady` flips NO → YES.

**What the refold does.** It deletes the **ζ-aspect** from the S2-1 reduction
"#9 ⟸ (DH-pow)" **at every 2-power conductor 2^i ≥ x^{ρ₀}**: on the partition of
record (P-ρ₀) the high-conductor slices (Range H, 2^i ≥ x^{ρ₀}) are charged to the
2-power density hypothesis **(DH-pow)**, and the residual low-conductor slices —
**including the i = 0 ⟺ ζ slice** — are absorbed **unconditionally** by the
Guth–Maynard canon family envelope (sup b_env = 30/13). No hypothesis at ζ, and none at
any conductor below x^{ρ₀}, is consumed anywhere. The **cost** of deleting the ζ-aspect
is: (DH-pow) [OPEN], plus the displayed census/consumer hypotheses (H1)–(H6) and the
listed pipeline debts.

**The conclusion — stated exactly, per §112's binding correction.** The refold's
conclusion is **Theorem C5-1**, an **explicit, (DH-pow)-CONDITIONAL positive density
bound**:

> **d̄(E9 | odd)  ≤  9.766·C_var^{(ε)} + 0.0273**   (coefficient 4/c_F² = 625/64 =
> 9.765625 EXACT; τ = 0.8, ε = 0.2, c_F = 0.64; fixed pool S = {odd p ≤ 3000}).

**(DH-pow) [OPEN]** is exactly the hypothesis that forces `C_var^{(ε)} = o(1)`, whereupon
the bound collapses to **≤ 0.0273 + o(1)** — which is `< 1/2` and `≪ 0.7287`, beating
B1's complementary bound decisively but **CONDITIONALLY**.

**Unconditional fallback, displayed honestly.** WITHOUT (DH-pow) the sieve stream sits at
the `Θ(Ā_ε⁴x)` wall (C3 §3), so `C_var^{(ε)} = Θ(1)` and **C1/C3 correctly produce NO
numeric value**. The term `9.766·C_var^{(ε)}` is then an un-pinned `Θ(1)`: **no
unconditional numeric bound exists via this display, and none beats B1's 27%.**

**Two prohibitions honored (fail-closed).** This is **NOT** "the first unconditional #9
statement" (§110's overstated headline, corrected here) and it is **NOT** density zero
(the d̄ = 0 arrow additionally needs the OPEN growing-pool lower-tail census (4.3)).
Refold conclusion = the density **BOUND** (option (b)), the fail-closed default.

**DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED.** The refold is CONDITIONAL on
(DH-pow); the unconditional dial is untouched.

---

## §1. Standing notation and the symbol-collision ledger (§94 discipline — read before quoting)

Throughout `x → ∞`, `𝓛 := log x`, `A := log₂ x`, `θ := 5/12`, `L := ⌊θA⌋`,
`b₀ := 30/13`, `λ₀ := 1 − 2/b₀ = 2/15`, `θ − λ₀ = 17/60`. For an integer `r ≥ 0`,
`ϑ_r := r/A` (so `2^r = x^{ϑ_r}`). Cells `(j,s)`, `j ≥ 2`, `s ≥ 3`, carry window
`y := 2^{j+s} = x^{ϑ_j+ϑ_s}` and `y* := 2^{j+s}`; `Φ_{j,s}(x)` is the B3 §2/§4.3
completed cell aggregate. `E_ε := {N : v₂-restricted grid at exponent floor ε}`;
`Ā_ε := |E_ε|`; `Var*_ε := Σ_{N∈𝒲}(R_ε(N) − M_ε(N))²`; the grid variance constant
`C_var^{(ε)}` is defined by `Var*_ε ≤ C_var^{(ε)}·Ā_ε⁴·x·(1+o(1))`.

**Four identifications that must NOT be glued (§94 meta-lesson: window claims die at
mis-identifications of two individually-certified objects; every identity below is
independently checked, not assumed):**

1. **Two distinct "2/15".** (a) `λ₀ = 1 − 2/b₀ = 2/15` is the **window-axis Guth–Maynard
   RECORD threshold** (S2-2's cliff; correctly used, dial-fixed). (b) The **2/15-split**
   (a CONDUCTOR partition `ϑ_i < ϑ_j+ϑ_s − 2/15` claimed "unconditional") is **REFUTED at
   its boundary** (savings Θ(1), C4 §4) and is **NOT used**. The partition of record is
   the ρ₀-split (§3.C4).
2. **Two distinct "c".** (a) S2-2 Consequence 1's `c′` is a **WINDOW exponent**
   (`y = x^{c′}`). (b) C4's `c` is a **SMOOTHING depth** (`ϑ_s ≥ c`). C4's windows are
   `x^{ε+c} > x^{2/15}` for ALL its `c > 0`: it never proves a sub-record `(W_c)`.
3. **Two distinct "τ".** (a) `τ = c/2` is the (DH-pow) ε-form bump in C4. (b)
   `τ_c = 0.8` (written `τ` in the census/consumer layer) is the census thinness
   parameter with `ε_c = 0.2`, `c_F = (1−ε_c)τ_c = 0.64`.
4. **C_var^{(ε)} ≠ V\*** — the load-bearing TRAP; a full remark in §6. `C_var^{(ε)}` is
   the **P2-1 windowed-prime variance** (the object S2-2 audits); `V\* ≈ 0.0498` is the
   **(QF)/census-law variance** (UNIFORM_TAIL/LEGQF — a different leg, off critical path,
   itself (GS)-conditional). **They are not interchangeable and plugging one for the
   other is a category error.**

---

## §2. The hypothesis (DH-pow) [OPEN], and precisely what the refold deletes

**Hypothesis (DH-pow)** (FABLE_REENG_S2_ROUTES §1.2(d); quantifiers per S21_VERDICT §4;
grade **OPEN**). For every sufficiently small `τ > 0`,

    Σ*_{χ mod 2^i} N(σ, T, χ)  ≪_τ  (2^i T)^{(2+τ)(1−σ)} 𝓛^{A₀}

uniformly for `σ ∈ (1/2, 25/32)`, `T ≥ 2`, and **2-power conductors `2^i ≥ x^{ρ₀}`**.

This is a Density-Hypothesis-strength bound for zero-counts of Dirichlet L-functions
**restricted to 2-power moduli above the conductor floor** `x^{ρ₀}` — strictly weaker
than the full Density Hypothesis (no non-2-power modulus, no conductor below `x^{ρ₀}`,
and no statement at `ζ`). It is **not** proved in the workspace; it travels as the
refold's principal stated hypothesis.

**What "delete the ζ-aspect" means, exactly.** In the pre-refold reduction the
primitive-conductor stratification (§3.1 of LEMMA_W13, reproduced in C4 §3.1) inserts,
per cell `(j,s)` and dyadic zero-block `T₁`, the slices `i = 0, …, j` at products
`2^i T₁ = x^{α_i}`, `α_i = 1 + ϑ_i − ϑ_j − ϑ_s`. The `i = 0` slice is the **ζ slice**
(`χ₀ ⟺ ζ`), and the un-refolded route paid for it with a ζ-zero-density input carrying
`b → 2`. **The RED-ε refold replaces that ζ-input by the (P-ρ₀) split** (§3.C4): the ζ
slice, and every conductor slice below `x^{ρ₀}`, lands in **Range U** and is absorbed by
the unconditional canon envelope with a fixed positive margin; every slice at or above
`x^{ρ₀}` lands in **Range H** and is charged to **(DH-pow)**. **At conductors
`2^i ≥ x^{ρ₀}` the reduction consumes (DH-pow) in place of any ζ-aspect — that is the
deletion.** The trade is displayed, not hidden: ζ-density-hardness → (DH-pow)-hardness.

---

## §3. The structural inputs consumed (each at its adjudicated grade)

### C1 — corrected census constants  [ACCEPTED: PROVED / NUMERICAL-exact]
The B1 §§1–6 constant chain re-run on `E_ε` under the **corrected §5.2 display** (the
false product-resummation `M(N) = Ā²∏_p λ_p` replaced by the position-free joint census;
block 4.A). Constants of record, consumed verbatim here:

    τ = 0.8,  ε = 0.2,  c_F = (1−ε)τ = 16/25 = 0.64,
    δ_total ≤ 0.0273 (= P[𝔰^{hyb} < 0.8] + δ(0.2) ≤ 1.17·10⁻² + 1/64 = 0.027325),
    V_out ≤ 1/1600 = 6.25·10⁻⁴,  δ(0.2) = V_out/ε² = 1/64 = 0.015625 exact,
    4/c_F² = 625/64 = 9.765625 exact  (display 9.766, up-round),
    κ_ε ≤ 17/(60 log 2) = 0.40877.

The Ω-centering `1/64` survives the repair via conditional Jensen on the `p = 3`
marginal (`E[λ₃] = 1`, `E[λ₃²] = 33/32` exact — the same recentering constant as §105's
Johnson gem). Six UNFAVORABLE flags are carried loud (the relative `1.51/κ_ε²` blow-up
`(θ/(θ−ε_g))²`; the `±11%` G-coupling tail flag on (H4); etc.).

### C3 — the 𝒦*_ε cell census  [ACCEPTED: (i)–(iii) PROVED (c_j NUMERICAL), (iv) NUMERICAL, (v) PROVED bookkeeping on CITED-W]
Theorem C3 on the restricted frequency set `𝒦*_ε := (𝒩_ε − 𝒩_ε) ∖ ({0} ∪ 𝒟)`: (i) the
**v₂ support floor** `v₂(k) ≥ ⌈εA⌉` (⟹ the §70 corner `{ϑ_j+ϑ_s < 2/15}` is EMPTY of
`𝒦*_ε`; every consumed window `y = 2^{j+s} ∈ [x^ε, 4x^θ]`); (ii)–(iii) per-cell budgets
`Σ ν̃ ≤ c_j(L−j)³`, `c_j ∈ [0.15, 1]`; (iv) the completed-cell bound

    |Σ_{k∈𝒦*_ε{j,s}} ν̃(k)Ĉ*(k)|  ≤  κ·s²·2^{−s}·[ 1.51·x𝓛 + c₁·2^s·x ];

(v) the R2 §4 floor-positivity ledger `176380 + 5760 = 182140 < 184320` (margins
2180/7940/14472). The sufficiency interface is `(REQ″_ε)` and Theorem P2-1's `s = cA`
split runs **verbatim on the restricted tower**; unconditionally the **sieve stream is
the wall at Θ(Ā_ε⁴x)** — the restriction deletes the corner cells, it does not cheapen
the survivors, and it produces **no numeric `C_var^{(ε)}`**.

### C4 — W-GEN-STRAT under the ρ₀-split (P-ρ₀), NOT the 2/15-split  [ACCEPTED: mechanism PROVED (Lean-checked); theorem CONDITIONAL on (DH-pow), PROVED-MOD-LISTED-DEBTS]
**Theorem W-GEN-STRAT.** Fix `ρ₀ ∈ (0, 17/60)`, `δ ∈ (0, 17/60 − ρ₀)`, set
`ε := 2/15 + ρ₀ + δ`. **Assume (DH-pow).** Then for every fixed `c ∈ (0, θ − ε)`,
uniformly over the restricted tower `𝒯_ε(c) := {(j,s): ϑ_j ≥ ε, ϑ_s ≥ c, ϑ_j+ϑ_s ≤ θ}`,

    |Φ_{j,s}(x)|  ≤  C(ρ₀, δ, c)·2^s x 𝓛^{−9}  +  1.51·x𝓛,

i.e. **the cell family (W_c) holds on the restricted tower for every fixed `c > 0`** —
exactly the shape Theorem P2-1 remark (b) consumes. **No hypothesis at ζ, and none at any
conductor below x^{ρ₀}, is consumed.**

**Partition of record (P-ρ₀)** (A1 §3.2; S21_VERDICT §7.1; the split is at the FIXED
conductor floor, not the cell-dependent 2/15-line). With `i₀ := ⌈ρ₀A⌉`:

- **Range U** `0 ≤ i < i₀` (⟹ `ϑ_i < ρ₀`; **the ζ slice `i = 0` is here**):
  UNCONDITIONAL via the canon family envelope (sup `b₀ = 30/13`), margin
  `2 − b₀α_i > (30/13)(δ+c)`, after ε-absorption `δ_i(σ) ≥ (15/13)(δ+c) > 0`.
- **Range H** `i₀ ≤ i ≤ j` (⟹ `ϑ_i ∈ [ρ₀, ϑ_j]`, i.e. `2^i ≥ x^{ρ₀}`): charged to
  **(DH-pow)** at `τ = c/2` on `σ ∈ (1/2, 25/32)`; `σ ≥ 25/32` unconditional-mod-debts;
  margin `δ_i(σ) ≥ 2 − (2 + c/2)(1−c) = (3c + c²)/2 > 0`.
- Coverage `[0, ρ₀) ∪ [ρ₀, ϑ_j] = [0, ϑ_j]`, ranges OVERLAP (since
  `ρ₀ < ϑ_j+ϑ_s − 2/15`), nothing falls through.

**The 2/15-split is REFUTED-as-stated** (boundary savings `2^{−(1−σ)(30/13)} = Θ(1)` via
`𝓛/A = log 2`; C4 §4/§9) and is used nowhere. Listed debts on the (DH-pow) chain, carried
NOT discharged: **P5b = Jutila Math. Scand. 41 (1977) Thm 1 (1.7)** PRIMARY per-fixed-c;
the c-**uniform** `b ≤ 2` edge near `σ = 1` = **E7 = GAP** (candidate Wang 1986);
**FB-2** tier(ii) `+ G5` only on `[25/32, 29/37)`; **Chen Prop 3.1** CITED; **SW-via-S\***
EFFECTIVE (Iwaniec Thm 2 + absolute `β*`).

### S2-2 — the windowed-variance cliff, ON THE FULL TOWER  [Gate 1: S2-2-CLEAN; PROVED (mechanism), CITED-W inputs]
**Theorem S2-2 (on the full tower).** If `Φ_{j,s}(x) ≤ ξ·2^s x` with `2^s ≥ x^{ϑ_s}`,
then `∫_I (ψ(u+y′) − ψ(u) − y′)² du ≪ ξ·x y*² + o(x y*²) = (ξ + o(1))·x y*²`. The
anchored→sliding MAIN term is **exactly `ξ x y*²`** (ratio 1: `2^j·2^{j+s}·2^s =
2^{2(j+s)} = y*²`); no constant loss. Three properties are load-bearing for the fold:

1. **The "on the full tower" qualifier is MANDATORY and load-bearing** (upgrade from A2's
   "cosmetic"). S2-2's Consequence 1 (a sub-record `(W_c)` ⟹ classical short-interval
   record) needs the `j = 2` cells, ABSENT on the restricted tower. Without the qualifier
   S2-2's headline reads as obstructing the very `(W_c)` C4 proves — a FALSE contradiction
   at the fold. With it: C4 proves only the **restricted-tower** `(W_c)` (windows
   `> x^{2/15}`), which does NOT imply the sub-record Selberg bound. No contradiction.
2. **CENSUS-NEUTRAL.** S2-2 consumes only B1 §4 (`Ĉ*(0) ≤ 1.51x𝓛`), §5.1 (`S*`
   definition), §5.2–5.3 (fixed-shift CRT) — all untouched by the mean-floor repair. The
   `315/64` defect / `65535/524288` repair **do not enter its display**; substituting the
   repaired record changes nothing (no unfavorable census constant surfaces).
3. **Composes with C4 under (P-ρ₀) at strictly positive margin.** Every C4 window sits
   `ρ₀+δ+c` above S2-2's floor; the ζ slice (`i = 0`) is safe at margin
   `2 − (30/13)(13/15 − ρ₀ − δ − c) = (30/13)(ρ₀ + δ + c) > 0`. S2-2 is precisely the
   JUSTIFICATION of the restriction it composes with.

### A1 — the S2-1 audit, SUPERSEDED  [Gate 2: A1-SUPERSEDED]  (assembly in §7)

---

## §4. Proof assembly — the chain of record

The three inputs compose into a single conditional implication. Fix `ρ₀ ∈ (0, 17/60)`,
`δ ∈ (0, 17/60 − ρ₀)`, `ε = 2/15 + ρ₀ + δ`. In quantifier order (C4 §1; SOL2_C4 §6.2):
fix `(ρ₀, δ)`, then `(DH-pow)` over `{2^i ≥ x^{ρ₀}, T ≥ 2}`, then per fixed smoothing
depth `c` choose `τ = c/2`, then `x → ∞`.

    (DH-pow)  ⟹  (W_c) on 𝒯_ε(c) for every fixed c > 0            [C4, Theorem W-GEN-STRAT]
              ⟹  Var*_ε = o(Ā_ε⁴ x)                               [P2-1 remark (b) + C3 budgets + C1 constants]
              ⟹  d̄(E9 | odd) ≤ 9.766·C_var^{(ε)} + 0.0273        [C5-1, mean-floor consumer at Ā_ε]
                              ≤ 0.0273 + o(1).

**Step 1 (C4).** W-GEN-STRAT delivers `(W_c)` on the restricted tower `𝒯_ε(c)` for every
fixed `c > 0`, with the ζ slice and all sub-`x^{ρ₀}` conductors handled unconditionally
by (P-ρ₀) Range U, and the `2^i ≥ x^{ρ₀}` conductors by (DH-pow) Range H.

**Step 2 (P2-1 + C3 + C1).** C3's `(REQ″_ε)` interface plus Theorem P2-1's `s = cA` split
run verbatim on the restricted tower: the shallow stream `→ 0` as `c → 0`, and the deep
stream is exactly `(W_c)` on `{j ≥ εA, s ≥ cA, j+s ≤ θA}` — every window
`y ≥ x^{2/15+ρ₀+δ}`, strictly above the Guth–Maynard record. Hence
`Var*_ε = o(Ā_ε⁴ x)`, i.e. **`C_var^{(ε)} = o(1)`**, with the C1 constants supplying the
normalization. (Unconditionally, without Step 1, this step stalls at the C3 sieve wall
`Θ(Ā_ε⁴x)`; see §5's fallback.)

**Step 3 (C5, Theorem C5-1).** The consumer chain at `Ā_ε` (R1 §4.4 transported by
(H1)–(H4)) gives the mean-floor event `M_ε(N) ≥ c_F·Ā_ε²` off an exceptional set of
relative mass `≤ δ_total + o(1)`, then Chebyshev against (H6) `Var*_ε ≤ C_var^{(ε)}Ā_ε⁴x`:

    #{N odd, ρ_ε(N)=0, M_ε ≥ c_F Ā_ε²}  ≤  Var*_ε/(c_F² Ā_ε⁴)  ≤  (C_var^{(ε)}/c_F²)·x·(1+o(1)),

and dividing by `|odd ∩ 𝒲| = x/4` and adding Step-1 exceptional mass yields
`d̄(E9|odd) ≤ (4/c_F²)·C_var^{(ε)} + δ_total`. Under Step 2's `C_var^{(ε)} = o(1)` the
bound collapses to `≤ 0.0273 + o(1)`. ∎

---

## §5. THEOREM (the RED-ε refold) — statement of record

> **Theorem C5-1 [RED-ε refold] — the (DH-pow)-CONDITIONAL explicit density bound.**
> Assume the census/consumer hypotheses (H1)–(H4), (H6) (fixed pool `S = {odd p ≤ 3000}`;
> C1/C3/C5). Then, with `τ = 0.8`, `ε = 0.2`, `c_F = (1−ε)τ = 0.64`:
>
>     d̄(E9 | odd)  ≤  (4/c_F²)·C_var^{(ε)} + δ_total
>                  =  9.766·C_var^{(ε)} + 0.0273      (4/c_F² = 625/64 = 9.765625 EXACT).
>
> **The hypothesis (DH-pow) [OPEN]** (§2) is exactly what forces `C_var^{(ε)} = o(1)`
> (via §4 Steps 1–2), whereupon
>
>     d̄(E9 | odd)  ≤  0.0273 + o(1).
>
> Grade: **PROVED-route skeleton; tail constant NUMERICAL-hybrid; CONDITIONAL on
> (DH-pow); PROVED-MOD-LISTED-DEBTS.**

**Conditional strength (under (DH-pow)).** `0.0273 < 1/2` and `0.0273 ≪ 0.7287` — the
bound beats **B1's complementary bound `0.7287`** by `≈ 0.70`, and clears `1/2`, **but
CONDITIONALLY on (DH-pow)**. Break-evens (unlock_verify.py, exact):

    RHS < 1/2      ⟺  C_var^{(ε)} < 0.0484 = (0.5 − 0.0273)/9.765625;
    RHS < 0.7287   ⟺  C_var^{(ε)} < 0.0718 = (0.7287 − 0.0273)/9.765625;
    (against the workspace-banked D1 record 0.730496: C_var^{(ε)} < 0.0720, K ≤ 1.2055.)

**The UNCONDITIONAL fallback — displayed honestly, no numeric value.** WITHOUT (DH-pow),
Step 2 stalls at the C3 sieve wall: unconditionally `Var*_ε = Θ(Ā_ε⁴x)`, so
`C_var^{(ε)} = Θ(1)`, and **C1/C3 correctly produce NO numeric value for it**
(REFOLD_VERDICT §2.1; C5 §3.6, "no numeric branch value asserted"). Therefore
`9.766·C_var^{(ε)}` is an **un-pinned `Θ(1)` term**: the theorem's inequality holds as a
form, but **no unconditional numeric density bound can be computed from this display, and
none beats B1's 27%.** Fail-closed, this write-up declines to plug any number for
`C_var^{(ε)}`.

**Two labels this theorem must never carry (both corrected here, fail-closed).**
(1) NOT "unconditional" / NOT "the first unconditional #9 statement" — §110's headline is
**OVERSTATED and hereby corrected**; the sub-B1 numeric bound is CONDITIONAL on (DH-pow).
(2) NOT "density zero" — `δ_total ≥ P[𝔰^{hyb} < 0.8] ≥ 1/65535 = 1.526·10⁻⁵` is a
certified positive floor on the bound itself (every 65535-aligned class has
`𝔰^{hyb} ≤ 0.417 < 0.8`), and `V_out(S) > 0` for every fixed `S`; so within the fixed
pool the bound can never reach `0`. The arrow to `d̄(E9) = 0` additionally requires the
**OPEN growing-pool lower-tail census (criterion (4.3))** — the stratum-floor route
(L1–L4 proved; Fermat-divisor + covering-system pricing OPEN), with the `F_n(η)`
histogram as the mandatory cheap falsification probe run FIRST. This theorem takes no
position on whether (4.3) closes.

---

## §6. Remark (LOAD-BEARING) — the C_var^{(ε)} ≠ V\* category-error TRAP

`C_var^{(ε)}` and `V\*` are **different objects on different legs** and must never be
substituted for one another (§94: an identity across two certified quantities requires
independent verification — here the verification FAILS, the objects are distinct):

- **`C_var^{(ε)}`** = the **P2-1 windowed-prime variance** `Var*_ε / Ā_ε⁴x` — the very
  object S2-2 audits and C4 controls. It is `o(1)` **only under (DH-pow)**; unconditionally
  it is `Θ(1)` with no numeric value.
- **`V\* ≈ 0.0498`** = the **(QF)/census-law variance** of LEGQF/UNIFORM_TAIL — a
  DIAL-FREE, off-critical-path leg, itself CONDITIONAL on the subgroup Gauss-sum bound
  **(GS)** [OPEN] (UNIFORM_TAIL §3.4; input (i) = Theorem UT-1 is BANKED, input (ii)
  reduced to (GS) alone).

**Plugging `V\* = 0.0498` into the display gives `9.766·0.0498 + 0.0273 = 0.5136`** —
which **misses `1/2` (0.5136 > 0.5) but clears `0.7287`** — and is **INVALID on two
counts**: (a) wrong variance (P2-1 leg vs census leg), and (b) `V\*` is not banked (it is
(GS)-conditional). **`0.5136` is a category error and is NOT "the bound."** Recorded so no
downstream reader computes it as such.

---

## §7. Gate 2 assembly — A1-SUPERSEDED (supersession sign-off)

A1 (FABLE_S21_A1) was a **display-level** adversarial audit of S2-1 §1.2(a)–(e) that
PASSED at PROVED-route, deferring checkpoints C1–C5 explicitly. Its role is now held by
the executed, machine-verified write-outs, so **Gate §7(iv) clears by supersession, not by
raising A1 to HIGH**:

- **Weak point 1 (the C2 rotation-reduction) SUPERSEDED.** A1's `2^{εA}`-is-a-unit
  rotation ("does not close C2") is replaced by a SOURCE fact: C1 §2.9 installs the
  corrected §5.2 census as **position-free** (`𝔖₂^{joint,(P)}(N)` a function of `N` alone
  ⟹ restriction moves only the prefactor `Ā² → Ā_ε²`; both-grid banked, errs
  `4.8·10⁻⁴ / 2.5·10⁻⁴`). C2 is EXECUTED (C3 §4(a) via CENSUS_VERDICT) with sub-grid
  floors re-certified.
- **Weak point 2 (the inherited-debt inventory) SUPERSEDED as an inventory; debts NOT
  discharged.** C4 §7 replaces A1's loose list with a graded ledger (P5b = Jutila MS 41
  PRIMARY; E7 = GAP; FB-2+G5; Chen Prop 3.1 CITED; SW-via-S* EFFECTIVE). These are
  INHERITED pipeline charges = the refold's DECLARED conditionality, not A1-specific debt.
- **Errata A1 carried, corrected fail-closed:** `2 − (21/11)(13/15) = 19/55 ≈ 0.345` (NOT
  A1's printed `39/55`; moot — Range-U edge covered by Jutila MS at margin `≥ (15/13)(δ+c)`);
  the 2/15-split refuted → (P-ρ₀); coarser `(30/13)δ → (30/13)(δ+c)`.
- **Verdict A1-SUPERSEDED** (not HIGH — A1 carried a refuted range + a slip; not DEBT —
  survivors are inherited pipeline conditionality). **RIDER (load-bearing):** A1_READJ §6
  consumes C2's execution (R1/R2/R3) and SOL2_C4's Lean cert at **CITED grade** (accepted
  87/87, not re-run). **If either census-workflow acceptance is ever reopened, Gate 2
  reverts to A1-DEBT on the C2 leg.** Not a live defect; a standing dependency.

---

## §8. Canon block 4.I — the §70 canon-entry amendment (APPLY ON FOLD; mandatory NOW)

Per FABLE_S21_VERDICT §7.6 / FABLE_CENSUS_VERDICT §4.I (overdue independently of the
refold since 2026-07-20), the §70 canon entry must carry the consumer caveat, applied on
fold verbatim:

> "Consumer mean-floor layer REPAIRED (FABLE_CENSUS_VERDICT, consolidating R1/R2/R3):
> joint census replaces the product form; `c_F = 0.64` at `δ_total ≤ 0.0273` + certified
> fat-mass `11.0%` at `0.8Ā²`; floor positivity sealed (NC2ˢᵖ(div 1536), Summit-2
> re-check executed). Variance chain untouched; D1-comparison verdicts unchanged (slightly
> worsened: break-even `K ≤ 1.205`). The final arrow to `d̄(E9) = 0` requires, beyond
> `Var* = o(Ā⁴x)`, the growing-pool lower-tail census (4.3) — OPEN (FABLE_CENSUS_CAVEAT)."

Companion fold amendments (staged, applied by the same canon pass): S2-2 "on the full
tower" qualifier (§7.4); C4 (P-ρ₀) partition of record + P5b/E7 flag (§7.1–7.2);
cliff-list line "product-form local censuses over ⟨2⟩-orbits are invalid across primes
with non-coprime orders — the joint orbit is the object; Fermat rungs are disjoint, not
independent" (§7.5, block 4.H); S3 §0.4/§7 full-grid-functional scoping (§7.3).

---

## §9. FAIL-CLOSED LEDGER — every consumed piece, graded

| piece | role in the refold | grade |
|---|---|---|
| **(DH-pow)** | the hypothesis that deletes the ζ-aspect at `2^i ≥ x^{ρ₀}`; forces `C_var^{(ε)} = o(1)` | **OPEN** |
| **C4 / W-GEN-STRAT** | `(DH-pow) ⟹ (W_c)` on `𝒯_ε(c)`, under (P-ρ₀) | mechanism **PROVED** (Lean-checked); theorem **CONDITIONAL on (DH-pow)**, PROVED-MOD-LISTED-DEBTS |
| **(P-ρ₀) partition** | the ρ₀-split of record; ζ slice → Range U (unconditional) | **PROVED** arithmetic; envelope CITED/BANKED |
| ~~2/15-split~~ | the alternative conductor split | **REFUTED** at its boundary — NOT used |
| **C3 / 𝒦*_ε census** | `(W_c) ⟹ Var*_ε = o(Ā_ε⁴x)`; v₂ floor empties the §70 corner | (i)–(iii) **PROVED** (c_j NUMERICAL), (iv) **NUMERICAL**, (v) **PROVED** bookkeeping (CITED-W) |
| **C1 / constants** | corrected census constants `c_F=0.64`, `δ_total≤0.0273`, `625/64` | **PROVED / NUMERICAL-exact** (corrected §5.2 display) |
| **C5 / Theorem C5-1** | the mean-floor consumer; the conclusion display | **PROVED-route skeleton**; tail NUMERICAL-hybrid; CONDITIONAL on C1/C3 for `C_var^{(ε)}` |
| **S2-2** (Gate 1) | windowed-variance cliff; justifies the restriction; composes with C4 | **S2-2-CLEAN**: PROVED (mechanism), CENSUS-NEUTRAL, "on the full tower" LOAD-BEARING |
| **A1** (Gate 2) | S2-1 §1.2(a)–(e) audit | **A1-SUPERSEDED** (rider: C2 leg at CITED grade — reverts to A1-DEBT if census-workflow reopened) |
| **C_var^{(ε)}** | the P2-1 windowed-prime variance in the display | **o(1) CONDITIONAL on (DH-pow)**; unconditionally **Θ(1), NO numeric value** |
| **V\*** ≈ 0.0498 | the (QF)/census-law variance — the TRAP twin | **NOT consumed here**; (GS)-conditional; plugging it (⟹ 0.5136) is a **category error** |
| P5b | Range-U/H edge, per-fixed-c | **CITED** (Jutila Math. Scand. 41 (1977) Thm 1 (1.7)) |
| E7 | the c-uniform `b ≤ 2` edge near `σ = 1` | **GAP** (candidate Wang 1986; carried, NOT discharged) |
| FB-2 + G5 | listed debts on `[25/32, 29/37)` | **CITED/listed** (carried) |
| Chen Prop 3.1 | Range-U (GM2) envelope | **CITED** |
| SW-via-S* | exceptional-zero discharge | **EFFECTIVE** (Iwaniec Thm 2 + absolute `β*`) |
| Romanoff | tensorized-tail convergence (shared leg) | **CITED** |
| **growing-pool census (4.3)** | the ONLY route to `d̄(E9) = 0` | **OPEN** (stratum-floor route L1–L4 proved; pricing assembly OPEN) |

**Overall refold grade: PROVED-MOD-LISTED-DEBTS, conclusion CONDITIONAL on (DH-pow).**
The RED-ε refold's achievement, stated exactly: **the first sub-B1 density statement of
the campaign — `d̄(E9|odd) ≤ 0.0273 + o(1)` — CONDITIONAL on (DH-pow)**, obtained by
deleting the ζ-aspect from the reduction at conductors `2^i ≥ x^{ρ₀}` in exchange for
(DH-pow) and the displayed census/consumer hypotheses. Not unconditional. Not density
zero.

**NOT claimed:** any unconditional numeric density bound (`C_var^{(ε)}` not available);
any numeric value of `C_var^{(ε)}`; that `V\* ≈ 0.0498` is a valid substitution (0.5136 is
a category error); closure of (DH-pow), (GS), or (4.3); any dial motion.

DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED. NO PUBLISHING — vault only.
This file is PENDING-AUDIT (canon discipline).
