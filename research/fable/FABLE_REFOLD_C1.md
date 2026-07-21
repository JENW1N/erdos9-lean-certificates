# FABLE_REFOLD_C1 — ITEM C1: the B1 §§1–6 constant chain re-run on E_ε under the corrected §5.2 display

(2026-07-21, session b3ba2db7, executing item 1 of the refold work-list of MATH_NOTES §95 /
FABLE_CENSUS_VERDICT §5. Spec of record read IN FULL this session: FABLE_CENSUS_VERDICT.md
(incl. block 4.A, the display of record); FABLE_CENSUS_R1.md (constants consumed verbatim);
FABLE_CENSUS_R3.md (propagation table + Appendix C); FABLE_CENSUS_CAVEAT.md (scope
discipline); SQUAD_B1_DERIVATION.md (full — the chain being re-run); FABLE_REENG_S2_ROUTES.md
(the E_ε definition and the C1 checkpoint spec, §1.2–1.3). Machine verification:
scratchpad/refold_c1_check.py — exact integers/Fractions on every constant of record,
47/47 asserts PASS (log §6), including an independent FIFTH implementation of the Fermat-block
census and an independent full re-enumeration of the 42,007,935-class rung joint. Grades
fail-closed: PROVED / PROVED-route / NUMERICAL-exact / NUMERICAL-hybrid / CITED-W / RETIRED /
REFUTED. Repaired constants of record consumed here: τ = 0.8, ε = 0.2, c_F = 0.64,
δ_total ≤ 0.0273, min 𝒥 = 65535/524288, ratio 315/64. Workspace read-only except this file +
scratchpad. Dial (b* = 30/13 at σ = 7/10, c* = 2/15) does not move. NO PUBLISHING — vault only.)

## §0. VERDICT UP FRONT

**C1 EXECUTED — the B1 §§1–6 constant chain re-runs cleanly on E_ε under the corrected
§5.2 display (block 4.A), with the exact joint constant 65535/524288 in place of the
refuted 20643525/2²⁵ everywhere the census enters.** Findings, fail-closed:

1. **Exactly four items in §§1–6 consumed the refuted product form**; all four are
   repaired (table §3): (i) the §5.2 boxed display itself (→ joint display, C1-D1);
   (ii) the §5.3 floor sentence (uniform 𝔖₂ ≥ c_fiber → RETIRED; mass-form + sharp
   table installed, C1-D4); (iii) §1.2 step 3's Chebyshev constant (c = 0.8 → c_F =
   0.64, prefactor 25/4 → 625/64, leak 0.0157 → 0.0273, C1-D2); (iv) the §1.3/§5.4
   Ω(Ā⁴x)-centering PROOF (product factorization E[𝔖₂²] = ∏E[λ_p²] no longer valid;
   replaced by conditional Jensen on the p = 3 marginal — **the constant 1/64 survives
   unchanged**, C1-D3). Everything else in §§1–6 is census-free (per-shift twin objects
   at FIXED integers = exact CRT; R3 §3 concurrence) and rescales by pure
   (1 − ε_g/θ)-powers Ā → Ā_ε, exactly as the S2 §1.3 checkpoint predicted.
2. **SIX UNFAVORABLE repairs are flagged loudly in §4 (U1–U6) — none absorbed, none
   blocking.** Headline: prefactor ×25/16, leak ×1.75, thin classes ×64/315 with Θ(1)
   repricing mass at 15 | N, uniform floor RETIRED, and the SCOPE demotion (fixed-pool
   density BOUND, not density zero — the d̄(E9) = 0 arrow stays gated by the open
   growing-pool lower-tail census (4.3), per CAVEAT §4.2 / VERDICT §0-scope).
3. **One display note beyond the census (new, this session):** B1 §6's intermediate
   constant "(8192 + 3)·Σ₂" under-rounds the honest re-derived value
   8192·Σ₂ + 6C₂·Σ₁ ≤ 8196·Σ₂ (6C₂ = 3.9610 > 3 once Σ₁/Σ₂ > 0.757, which the
   realistic values Σ₁ < 2.06, Σ₂ ≈ 2.3 violate). The assembled total ≤ 1.3·10⁴·Σ₂
   absorbs it with room (8196 + 4100 = 12296 < 13000): **no grade change**, but the
   intermediate display should be cited as ≤ 8196·Σ₂ (fail-closed) — §2.11.
4. **No census blocker** (VERDICT §5.1 confirmed); no new mathematics was needed; no
   constant outside the consumer mean-floor layer moved. C3/C4/C5 hand-offs restated
   with the E_ε-corrected inputs in §5.

---

## §1. Grid, parameters, and symbol hygiene

Per FABLE_REENG_S2_ROUTES §1.2 (route (B), the RED-ε pipeline): x large, A := log₂x,
**θ = 5/12**, L := ⌊θ(A−1)⌋, and

    E_ε := {a ∈ ℤ : ⌈ε_g A⌉ ≤ a ≤ L},   ε_g := 2/15 + ρ₀ + δ ∈ (2/15, θ) fixed,
    Ā_ε := |E_ε| = (1 − ε_g/θ)·L·(1+o(1)) = κ_ε·log x·(1+o(1)),   κ_ε := (θ − ε_g)/log 2,
    G_ε(α) := Σ_{a∈E_ε} e(2^a α),   R_ε(N) := ∫₀¹ S G_ε² e(−Nα) dα,   M_ε(N) := ∫₀¹ S* G_ε² e(−Nα) dα.

κ_ε ≤ 17/(60 log 2) = 0.40877 (at ε_g → 2/15⁺), vs B1's full-grid κ_θ = θ/log 2 =
0.60112 at θ = 5/12 (generic bound 0.7214 at θ < 1/2). 1 − ε_g/θ ≤ 17/25 = 0.68.

**Symbol-collision table (three different ε's live in the consumed sources — C5 must
not conflate them):**

| symbol here | value | source meaning |
|---|---|---|
| ε_g | ∈ (2/15, θ), = 2/15 + ρ₀ + δ | S2's exponent-floor (grid restriction) |
| ε | 0.2 | R1 §4.4's V_out-Chebyshev dial (δ(ε) = V_out/ε²) |
| ε₀ | (1/2 − θ)/2 = 1/24 at θ = 5/12 | B1 §1.1's window-margin parameter |

Constants of record consumed (FABLE_CENSUS_R1 §4.4, verbatim; FABLE_CENSUS_VERDICT §0):
τ = 0.8, ε = 0.2, **c_F = (1−ε)τ = 16/25 = 0.64**, **δ_total ≤ 0.0273**
(= P[𝔰^{hyb} < 0.8] + δ(0.2) ≤ 1.17·10⁻² + 1/64 = 0.027325, printed 0.0273 of record),
V_out ≤ 1/1600 = 6.25·10⁻⁴ (unchanged), δ(0.2) = 1/64 = 0.015625 exact,
min 𝒥 = 65535/524288, banked/true = 315/64, plus the PROVED-route certified mass form
(≥ 11.0% of odd N at M ≥ 0.8Ā²; fat/leak margin 8.0).

## §2. Section-by-section re-run of the chain (B1 §§1–6 on E_ε, corrected display)

### 2.1 §1.1 (definitions) — VERBATIM + one new load-bearing fact

All of §1.1 survives with E → E_ε, Ā → Ā_ε: h_{ab} = 2^a + 2^b ≤ 2^{L+1} ≤ 2x^θ < x/4
(θ = 5/12 < 1/2; the S2 §1.3 "window fact" — UNCHANGED), so R_ε(N) = ∫₀¹SG_ε²e(−Nα)dα
exactly on 𝒲 = (x/2, x]; 4 | h_{ab} always (a ≥ ⌈ε_g A⌉ ≥ 2). NEW (S2 §1.2(a), the
restriction's purpose, re-verified §6-I2): **v₂(h_{ab}) ≥ ⌈ε_g A⌉ and every nonzero
k ∈ 𝒩_ε − 𝒩_ε has v₂(k) ≥ ⌈ε_g A⌉** — the small-j cells are empty of demand. The
windowed twin objects C(k), w(k), 𝔖(k) are FIXED-integer objects: census-free.

### 2.2 §1.2 (reduction ladder) — steps 1, 2, 4 verbatim; STEP 3 REPAIRED

Steps 1 (Λ ↔ prime counts; dust Ā_ε²√x log²x), 2 (fixed vs N-dependent cutoff), 4
(dyadic windows) run verbatim with Ā_ε. **Step 3 is the census consumer and takes the
repair** — it consumed the retired uniform floor "M ≥ c·Ā² on odd N". Corrected display:

> **(C1-D2) Repaired Chebyshev step.** Let 𝒜_ε := {odd N ∈ 𝒲′ : M_ε(N) ≥ c_F·Ā_ε²}
> with c_F = 0.64; by Theorem c_F-joint on E_ε (R1 §4.4, grid-shape-free per R1 §6.5b),
> |{odd N ∈ 𝒲′} ∖ 𝒜_ε| ≤ (δ_total + o(1))·(x/4), δ_total ≤ 0.0273. If
> Σ_{N∈𝒲}(R_ε − M_ε)² ≤ C_var·Ā_ε⁴x, then
>
>     #{N ∈ 𝒜_ε : R_ε(N) ≤ M_ε(N)/2} ≤ (4/c_F²)·C_var·x = (625/64)·C_var·x = 9.765625·C_var·x,
>
> and with Var*_ε = o(Ā_ε⁴x) the exceptional odd set has size ≤ (δ_total + o(1))·(x/4):
> an **explicit positive density BOUND on the fixed pool S = {odd p ≤ 3000}** — NOT
> density zero. The d̄(E9) = 0 arrow additionally requires the open growing-pool
> lower-tail census (4.3) (FABLE_CENSUS_CAVEAT §4.2; VERDICT §0-scope). Old constants:
> c = 0.8, prefactor 25/4 = 6.25, leak 0.0157, conclusion "a.a. odd N" — all four
> replaced (flags U1–U3, U5–U6).

### 2.3 §1.3 + §5.4 (centering; Ω(Ā_ε⁴x) about the global mean) — CONSTANT UNCHANGED, PROOF REPAIRED

B1's derivation used E[𝔖₂²] = ∏_p E[λ_p²] — the product factorization, exactly the
refuted step. Not consumable. Repaired derivation (same constant):

> **(C1-D3).** By the exact marginal identity of the joint census (block 4.A:
> E[𝔖₂^{joint,(P)} | N mod 3] = λ₃(N)) and conditional Jensen,
>
>     E[(𝔖₂^{joint,(P)})²] ≥ E[ E[𝔖₂^{joint,(P)} | N mod 3]² ] = E[λ₃²] = 33/32  (exact),
>
> hence Σ_{N∈𝒲}(M_ε − M̄_ε)² = Ā_ε⁴·(x/2)·(E[(𝔖₂^{joint})²] − 1)·(1+o(1)) ≥
> **Ā_ε⁴x/64·(1+o(1))**. [PROVED; §6-F. R3 §3 row "§1.3/§5.4" concurrence: "uses only
> the λ₃ marginal + Jensen (survives with the same constant)".]

Correction 1 stands on E_ε: the mission's literal global-mean target is still false;
centering at M_ε(N) is mandatory. (λ₃'s value distribution on E_ε: parity counts of an
interval grid, frequencies 1/4, 1/2, 1/4 + O(1/Ā_ε) — shape-free.)

### 2.4 §1.4 (windowed first moment, death of BHP) — VERBATIM

Σ_{N∈𝒲}R_ε(N) = Ā_ε²·(x/2)(1 + O(e^{−c√log x})), PNT only, no short-interval input.
Census-free. [PROVED]

### 2.5 §2 (windowed Parseval (★)) — VERBATIM

Var*_ε := Σ_{N∈𝒲}(R_ε − M_ε)² ≤ ∫₀¹|S − S*|²|G_ε|⁴ — grid-shape-agnostic (S2 §1.2(b)).
Census-free. [PROVED]

### 2.6 §3 (G-side combinatorics) — VERBATIM (sub-grid monotone), one NEW fact

∫|G_ε|² = Ā_ε; ∫|G_ε|⁴ = 2Ā_ε² − Ā_ε (binary uniqueness is grid-free; verified on
E_ε = [6,14]: 153 = 2·9²−9, §6-I1). Lemma ν / Lemma ν̃ constants verbatim — the counts
on E_ε are subsets of the full-grid counts: ν(0) = 2Ā_ε²−Ā_ε, ν ≤ 6Ā_ε+16 on 𝒟,
**ν ≤ 48 off 𝒟** (measured off-𝒟 max on the sub-grid: 4, headroom 12×, §6-I3);
ν̃(0) = |ℰ_ε| = Ā_ε²/2·(1+o(1)), ν̃ ≤ 2Ā_ε+8 on 𝒟, ≤ 48 off. ℰ_ε := {(a,g) : a ≥
⌈ε_g A⌉, g ≥ 1, a+g ≤ L}; frequency map still injective (v₂ recovers a). §3.4's moment
bounds R̂_m and the subgaussian tail are grid-free with Ā_ε; the honest SZ-scoping
conclusion (off-spine must go through L²(S) mass accounting) unchanged. NEW: the
𝒦*_ε := (𝒩_ε−𝒩_ε)∖({0}∪𝒟) family sits in 2^{⌈ε_g A⌉}ℤ (§2.1) — this is what C3
consumes. [PROVED; NUMERICAL(refold_c1_check.py)]

### 2.7 §4 (core expansion (E)) — VERBATIM; Term-1 relative-cost note

∫|S−S*|²|G_ε|⁴ = Ā_ε²∫|S−S*|² + 4Ā_ε·ReΣ_{ℰ_ε}Ĉ*(2^a(2^g−1)) + 4∫|S−S*|²(Re W_ε)².
Term 1 ≤ 1.51·Ā_ε²x log x = O(Ā_ε⁴x/log x) — still one full log to spare, but the
RELATIVE constant is 1.51/κ_ε² vs the full grid's 1.51/κ_θ²: worse by (θ/(θ−ε_g))² ≤
(25/17)² = 625/289 = 2.1626 (at ε_g → 2/15⁺). Not a census effect; asymptotically
harmless; recorded so C5 does not silently inherit the full-grid relative constant.
[PROVED; §6-G2]

### 2.8 §5.1 (model S*, SW) — VERBATIM

P = log¹⁰x, SW sup bound, residual major-arc pieces o(Ā_ε⁴x) — all verbatim with Ā_ε.
The Siegel-ineffectivity flag carries. Census-free. [PROVED; CITED(SW)]

### 2.9 §5.2 — THE CORRECTED DISPLAY ON E_ε (the item's core)

The banked boxed display (product resummation 𝔖₂^{(P)} = ∏λ_p·λ₂) is FALSE at
non-coprime orders and is not consumable (VERDICT block 4.A). The display of record
on the restricted grid:

> **(C1-D1).**
>
>     M_ε(N) = Ā_ε²·𝔖₂^{joint,(P)}(N)·(1 + O(log^{−1}x)),
>     𝔖₂^{joint,(P)}(N) := λ₂ · E_{(u,w) uniform mod D_P}[ ∏_{2<p≤P} (p/(p−1))·1[p ∤ N − 2^u − 2^w] ],
>     D_P := lcm_{2<p≤P} ord_p(2),   λ₂ = 2·1[N odd].
>
> The joint census factor is **position-free** — a function of N alone, defined by the
> uniform orbit average, hence IDENTICAL for the full grid and every E_ε: restriction
> moves only the prefactor Ā² → Ā_ε². Both-grid verification banked: R1 §6.5b
> (I_full = [2,168] err 4.8·10⁻⁴, I_ε = [54,168] err 2.5·10⁻⁴ at the fingerprint
> class; restriction is a unit rotation, census-neutral); sub-grid mechanism
> re-demonstrated this session (§6-I4/I5: exact O(d_p/Ā_ε) edge error 0.0174 at the
> {3,5}-toy, and E_c[joint] = 1 EXACT even on the sub-grid). Constants of record at
> the fingerprint class: true conditional-mean factor **65535/524288 = 0.1249981**,
> refuted product value 20643525/2²⁵ = 0.6152250, ratio **315/64 = 4.921875 exact**;
> pair class 15 | N: **15/32 vs 45/64, ratio 3/2 on class mass 1/15**. The fiber-count
> normalization λ_q(N) = (q/(q−1))(1 − f_q(N)) survives as MARGINALS of the joint
> (orbit-edge errors O(d_q/Ā_ε), Σ_{q≤P}-controlled); "CRT gives F-multiplicativity"
> holds ACROSS PRIMES OF COPRIME ORDER ONLY; the additive expansion
> M_ε(N) = Σ_{q≤P}(μ(q)/φ(q))A_q(N)(1+O(log⁻⁹x)), A_q := Σ*_c G_ε(c/q)²e(−Nc/q), is
> correct as stated. Consumers read this display through 𝔰_S^{joint} + out-prime
> variance (CONSTANTS §2.3 corrected; V_out ≤ 6.25·10⁻⁴ verbatim). [PROVED /
> NUMERICAL-exact; §6-A/B/C/D]

### 2.10 §5.3 (first-moment consistency; the floor) — IDENTITIES VERBATIM, FLOOR REPLACED

E[λ_p] = 1 exactly for every p (marginal identity of the joint — survives, §6-F1,I5);
hence Σ_{N∈𝒲}M_ε(N) = Ā_ε²(x/2)(1+o(1)) = Σ_{N∈𝒲}R_ε(N)(1+o(1)) — the corrected
content of the "(Σr)²/x" check, verbatim (E_c[𝒥_S] = 1 exact for every pool, CAVEAT
§1.3). The tail swap P → ∞ is UNCHANGED (VERDICT 4.A: it runs through the additive
Σ_q(μ/φ)A_q expansion and the A(u) machinery at the per-q level — census-form-free).
**The floor sentence is REPLACED** (block 4.B, E_ε form):

> **(C1-D4).** "𝔖₂(N) ≥ c_fiber [CITED mission brief]" is RETIRED (already refuted by
> CONSTANTS §2.5(iii); the uniform Θ(1) floor over ALL classes is WITHDRAWN, incl. the
> unrestricted variant c_F = 0.329). Replacement: **fat-class floor, FABLE_CENSUS_R1
> §4.3–4.4 on E_ε** — certified mass form (PROVED-route, coupling-free): ≥ 11.0% of
> odd N ∈ 𝒲 carry M_ε(N) ≥ 0.8·Ā_ε²·(1+o(1)) (mean-sup: E[𝔰^{joint}] = 2 exact,
> certified sup ≤ 8.93294 ⟹ P(𝔰^{joint} ≥ 1) ≥ 0.1261; minus the unchanged
> out-prime leak δ(0.2) = 1/64; margin ×8.0); sharp table (NUMERICAL-hybrid):
> τ = 0.8, ε = 0.2, c_F = 0.64, δ_total ≤ 0.0273. Uniform-in-class positivity:
> FABLE_CENSUS_R2 §4 (floor 𝒥_S(c) ≥ D_S⁻²∏p/(p−1) = 1.76·10⁻⁵ at S₁₅₃₆; sealed).
> Hygiene: positivity is the qualitative half; the growing-pool closing criterion is
> the lower-tail census (4.3) — OPEN. [§6-E/H]

### 2.11 §6 (degenerate/Romanoff kill) — CENSUS-FREE; constants verbatim at Ā_ε; one display note

Every input is a FIXED-integer twin object (C(k), 𝔖^{(P)}(k), 𝔖_□(k) at k ∈ 𝒟 —
exact CRT products over p | k; R3 §3: "per-shift 𝔖(k) at fixed integers = exact CRT",
UNAFFECTED). The joint-census repair does not touch §6. Sub-grid re-assembly (the S2
§1.3 prediction "Σ₂-type sums are sub-grid-monotone" CONFIRMED — g-range and
a-multiplicity both shrink to ≤ Ā_ε):

> **(C1-D5).** Term 2_ε ≤ 4Ā_ε·[4096·(Ā_ε²/2)·Σ₂·x + (3x/4)·2C₂·Ā_ε²·Σ₁ + o(xĀ_ε²)]
> ≤ (8192·Σ₂ + 6C₂·Σ₁)·Ā_ε³x·(1+o(1)) ≤ **8196·Σ₂·Ā_ε³x**; 𝒟-part of Term 3 (weight
> ν̃ ≤ 2Ā_ε+8 for 4Ā_ε): ≤ **4100·Σ₂·Ā_ε³x**; total ≤ **1.3·10⁴·Σ₂·Ā_ε³x = o(Ā_ε⁴x)**
> — one full factor Ā_ε = κ_ε log x to spare (the spare factor is smaller than the
> full grid's Ā by 1 − ε_g/θ ≤ 17/25, but still diverges).
> The Romanoff-variance obstruction still does not gate the two-power problem on E_ε.

**DISPLAY NOTE (new, fail-closed direction for citers):** B1 §6's printed intermediate
"≤ (8192 + 3)·Σ₂·Ā³x" under-rounds: the honest second piece is 6C₂Σ₁ = 3.9610·Σ₁
(6·C₂ = 6·0.6601618), which exceeds 3·Σ₂ whenever Σ₁/Σ₂ > 0.7573 — and the realistic
values (Σ₁ < 2.06, Σ₂ ≈ 2.3, ratio 0.896) violate that. Cite ≤ 8196·Σ₂ (valid for all
Σ₁ ≤ Σ₂). The assembled total 1.3·10⁴·Σ₂ absorbs it (8196 + 4100 = 12296 < 13000):
**no grade change, no downstream consumer of the intermediate found** (the §7 ceiling
consumes the per-shift bounds and the total, both intact). [§6-J]

## §3. THE CORRECTED CONSTANT TABLE (old vs new, exact; the C1 deliverable)

"Old" = banked B1 (full grid E = [2,L], product-form §5.2). "New" = E_ε under block 4.A.
Direction: FAV (favorable/neutral) / **UNFAV (flagged §4)** / GRID (pure rescale).

| # | B1 site | constant / display | OLD (banked) | NEW (of record, E_ε) | exact form (new) | direction |
|---|---|---|---|---|---|---|
| 1 | §5.2 box | conditional-mean display | M = Ā²·∏λ_p·λ₂ (REFUTED resummation) | M_ε = Ā_ε²·𝔖₂^{joint,(P)}·(1+O(1/log x)) | (C1-D1) | repair of record |
| 2 | §5.2 | forced factor at 65535 \| N | 0.6152250 | 0.1249981 | 65535/524288 vs 20643525/2²⁵; ratio 315/64 | **UNFAV (U4)** |
| 3 | §5.2 | pair family 15 \| N (mass 1/15) | 0.703125 | 0.468750 | 45/64 → 15/32; ratio 3/2 | **UNFAV (U4)** |
| 4 | §5.2 | five-prime alignment 65535·641 \| N | 0.606558 | 0.093895 | (3/64)·(8401587/4194304); ratio 6.45996 | **UNFAV (U4)**, mass 2.4·10⁻⁸ |
| 5 | §5.3 | E[λ_p] = 1 (every p) | 1 exact | 1 exact (marginal of joint) | — | FAV (survives) |
| 6 | §5.3 | ΣM first-moment consistency | Ā²(x/2)(1+o(1)) | Ā_ε²(x/2)(1+o(1)); E[𝔖^{joint}] = 1 exact | — | FAV (survives) |
| 7 | §5.3 | tail swap P → ∞ | A(u) machinery | UNCHANGED (additive per-q route) | — | FAV (survives) |
| 8 | §5.3 | floor | 𝔖₂ ≥ c_fiber uniform (CITED) | RETIRED → mass form 11.0% at 0.8Ā_ε² + (τ,ε,δ) table | (C1-D4) | **UNFAV (U5)** |
| 9 | §1.2(3) | Chebyshev floor constant | c = 0.8 (c_F banked) | c_F = 0.64 | 16/25 = (1−1/5)·(4/5) | **UNFAV (U1)** |
| 10 | §1.2(3) | Chebyshev prefactor 4/c² | 6.25 | 9.765625 | 25/4 → 625/64; ratio 25/16 | **UNFAV (U2)** |
| 11 | §1.2(3) | exceptional-mass leak | δ_total ≤ 0.0157 | δ_total ≤ 0.0273 | 2.74·10⁻⁶ + 1/64 → ≤ 1.17·10⁻² + 1/64 = 0.027325; ratio ≈ 1.75 | **UNFAV (U2)** |
| 12 | §1.2(3) | conclusion scope | "r > 0 a.a. odd N" | fixed-pool density BOUND ≤ δ_total (+9.766·C_var if Var not o) | (C1-D2) | **UNFAV (U6)** |
| 13 | §1.3/§5.4 | Ω-centering constant | Ā⁴x/64 (via ∏E[λ_p²] — invalid step) | Ā_ε⁴x/64 (via Jensen on λ₃ marginal) | E[λ₃²] = 33/32; (33/32−1)/2 = 1/64 | FAV (constant unchanged; proof repaired) |
| 14 | §1.1 | Ā, κ | Ā = κ_θ log x, κ_θ = 0.6011 (θ = 5/12) | Ā_ε = κ_ε log x, κ_ε ≤ 17/(60 log 2) = 0.40877 | (θ−ε_g)/log 2; Ā_ε/Ā → 1−ε_g/θ ≤ 17/25 | GRID |
| 15 | §2 | (★) windowed Parseval | ≤ ∫\|S−S*\|²\|G\|⁴ | verbatim with G_ε | — | FAV (census-free) |
| 16 | §3.1 | ∫\|G\|⁴ | 2Ā²−Ā | 2Ā_ε²−Ā_ε | binary uniqueness, grid-free | FAV |
| 17 | §3.2/3.3 | ν, ν̃ structure constants | 48 off-𝒟; 6Ā+16 / 2Ā+8 on 𝒟 | verbatim (sub-grid monotone; measured off-𝒟 max 4) | — | FAV |
| 18 | §3.3 | NEW v₂-floor on 𝒦*_ε | (absent — j from 2) | v₂(k) ≥ ⌈ε_g A⌉ for ALL consumed k | carries only raise v₂ | FAV (the point of E_ε) |
| 19 | §4 | Term-1 absolute constant | 1.51·Ā²x log x | 1.51·Ā_ε²x log x | relative cost ×(θ/(θ−ε_g))² ≤ 625/289 = 2.1626 | GRID (note 2.7) |
| 20 | §5.1 | SW model, arcs | verbatim | verbatim (ineffectivity flag carried) | — | FAV |
| 21 | §6 | per-shift sieve constant | 4096·𝔖_□² | verbatim (fixed-k CRT, census-free) | — | FAV |
| 22 | §6 | Term-2 assembly | (8192+3)·Σ₂·Ā³x (display note!) | ≤ 8196·Σ₂·Ā_ε³x | 8192Σ₂ + 6C₂Σ₁, 6C₂ = 3.9610 | GRID + display note (§2.11) |
| 23 | §6 | 𝒟-part + total | 4100·Σ₂·Ā³x; 1.3·10⁴·Σ₂·Ā³x | verbatim at Ā_ε; = o(Ā_ε⁴x) | spare factor Ā_ε | GRID |
| 24 | consumer (via §1.2) | out-prime variance | V_out ≤ 6.25·10⁻⁴ | UNCHANGED | 1/1600; δ(0.2) = 1/64 exact | FAV |
| 25 | consumer (via §1.2) | certified fat mass | (none at this grade) | ≥ 11.0% of odd N at M_ε ≥ 0.8Ā_ε²; margin 8.0 | 0.1261 − 1/64 = 0.110431; sup ≤ 8.93294 | FAV (new PROVED-route anchor) |
| 26 | consumer (C5) | break-even vs D1 | K ≤ 1.9146 | K ≤ 1.205 | via 4/c_F² = 9.766 | **UNFAV (U3)** — C5 scope, recorded |

## §4. UNFAVORABLE FLAGS — LOUD, NOT ABSORBED

- **U1 (floor constant): c_F = 0.8 → 0.64** (×4/5). The banked pair (τ = 1, c_F = 0.8,
  δ ≤ 0.0157) is REFUTED AS PRICED (thin-mass input computed for the wrong observable);
  0.64 = (1−0.2)·0.8 at the repaired headline τ = 0.8.
- **U2 (Chebyshev economy): prefactor 4/c_F² = 6.25 → 9.765625 = 625/64 (×25/16
  exactly) AND leak δ_total ≤ 0.0157 → 0.0273 (×1.75).** Every consumer inequality
  through §1.2 step 3 is strictly more expensive; direction-stable but worse.
- **U3 (competitiveness): break-even vs D1's 26.95% tightens K ≤ 1.9146 → K ≤ 1.205**
  (d̄ ≤ 9.766·C_var + 0.0273 at the repaired headline). The full-density variance
  consumer remains vacuous on every priced branch — unchanged verdicts, worse margins.
- **U4 (thin classes, Θ(1) mass): the census members and every Fermat-nested class are
  ×64/315 thinner than banked** (fingerprint 0.6152 → 0.1250; members' census
  [0.2088, 0.2933] ≈ 12% of the class mean 2); already at 15 | N (6.7% of ALL classes)
  the repricing is ×2/3. The defect was invisible to all first moments and single-prime
  marginals (re-demonstrated exactly on the sub-grid, §6-I5) — do not let any E_ε
  write-out re-introduce a product form "locally".
- **U5 (uniform floor RETIRED): B1 §1.2 step 3 and §5.3 AS LITERALLY WRITTEN are
  unavailable** — there is no uniform Θ(1) floor on odd classes (unrestricted variant
  c_F = 0.329 withdrawn). The mass-form/thin-set split (C1-D2/D4) is the only supported
  form; any refold text quoting "M ≥ cĀ_ε² for all odd N" is WRONG.
- **U6 (scope): the repaired fixed-pool consumer yields an explicit density BOUND
  (≤ 0.0273 under Var*_ε = o(Ā_ε⁴x)), NOT d̄(E9) = 0.** The final arrow needs the
  growing-pool lower-tail census (4.3) — OPEN (stratum-floor ROUTE of CAVEAT §3.3 is
  the only candidate architecture; F_n(η) histogram probe first). Fail-closed default
  for the RED-ε refold: restate the conclusion as the density bound (VERDICT §5.7(b)).
  C1 hereby propagates this label into the B1-chain displays; C5 MUST carry it.

(Grid-side, labeled honestly but not census-unfavorable: Term-1 relative constant
×625/289 and the §6 spare factor reduced by 1−ε_g/θ — both asymptotically harmless;
rows 14/19/22/23.)

## §5. Propagation through the tower/variance chain; boundaries; hand-offs

- **The variance chain stays untouched, verified not assumed** (R3 §3 + App. C, two
  independent grep closures; re-checked here against the §§1–6 re-run): B1 §§2–4 and
  §6 consume M_ε only via its integral definition and fixed-integer twin objects; the
  W13/P2-1 tower layer consumes B1 §5.1/§5.3 objects only. Nothing in C1's corrected
  chain feeds the (W_c)/(DH-pow) side: S2-1's reduction wiring is UNCHANGED, and the
  restricted tower {j ≥ ε_g A} bookkeeping (C3's cell census) receives exactly the
  §2.6 ν̃-constants and the v₂-floor fact, both census-free.
- **§7 boundary note** (outside §§1–6): the unconditional ceiling re-runs verbatim at
  Ā_ε with C(θ) ≤ 2.2/θ + 5470·Σ₂ formally unchanged (2.2/θ = 5.28 at θ = 5/12); it
  consumes §6's per-shift bounds and total, which C1 leaves intact (display note §2.11
  does not reach it).
- **Hand-offs:** C3 (𝒦*_ε cell-census write-out) takes §2.6 + the v₂-floor; C4
  (W-GEN-STRAT write-out) is orthogonal to C1 but MUST use the ρ₀-split partition
  repair (A1 §3.2), not the 2/15-split (VERDICT §5.3); **C5 (consumer at Ā_ε) must
  consume R1 §4.4 VERBATIM** (τ = 0.8, ε = 0.2, c_F = 0.64, δ_total ≤ 0.0273 + the
  certified mass form), take the (1−ε_g/θ)-power rescalings from table §3 rows
  14/19/22/23, respect the symbol table §1, and label its output an explicit positive
  density BOUND (U6). A1 re-adjudication: C1 strengthens its C2-rotation leg (the
  corrected display is grid-shape-free at source, §2.9) — supersession evidence, not a
  discharge.
- NOT done here (out of C1 scope): S2-2's separate audit; the (4.3) scope decision;
  canon-maintenance application of blocks 4.A–4.I (repair agents read-only).

## §6. Machine verification log (scratchpad/refold_c1_check.py, this session — exact)

47/47 asserts PASS (17.1 s). Highlights, all exact integer/Fraction unless noted:
A1–A5 headline rationals (65535/524288; 20643525/2²⁵; 315/64; rung union 15/16).
B1–B4 alignment-family closed forms incl. {3,5} = 15/32 vs 45/64 (3/2) and five-prime
row (ratio 6.45996). C1–C4 **Fermat block re-enumerated from scratch (65535 × 256) —
FIFTH independent implementation**: E_c[𝒥] = 1 exact (Σsurv = 8388608), min surv 16
UNIQUE at the fingerprint class, min 𝒥 = 65535/524288, histogram head
(16,1),(31,16),(32,240). D1–D6 **full 42,007,935-class rung joint independently
re-enumerated** (pure-integer popcounts): E[ρ_R] = 1 exact (Σsurv = 4096·20971520),
min surv 192 at the all-aligned class (= 3/64: rungs 4, ≥6), max surv 2560
(max ρ_R = 1.25193402), fingerprint 641-coupling range [0.124215, 0.125193] —
byte-agrees with R1 §3.2/§2.3. E1–E8 consumer constants: c_F = 16/25, 625/64 =
9.765625, old 25/4, ratio 25/16; δ(0.2) = 1/64 exact; δ_total = 0.027325 (≤ 0.0273 of
record) vs banked 0.0156277 (ratio 1.7485). F1–F3 E[λ₃] = 1, E[λ₃²] = 33/32,
Ω-constant 1/64 via Jensen. G1–G4 grid constants (17/25; 625/289; κ's). H1–H6 fresh
order scan (429 primes; rungs {3,5,17,257,641}; 641 | 2³²+1), ∏_G p/(p−1) = 3.56766,
sup ≤ 8.93294, P ≥ 0.1261, mass 11.0%, margin 8.07. I1–I5 sub-grid E_ε = [6,14]:
G4-count 153; **min v₂ over 𝒦*_ε-differences = 6 = the ε-floor**; off-𝒟 ν̃ max 4 ≤ 48;
{3,5}-toy grid census 35/72 vs 15/32 (edge error 0.017361 = O(d_p/Ā_ε));
E_c[joint] = 1 EXACT on the sub-grid. J1–J2 the §6 assembly bookkeeping (6C₂ = 3.9610;
8196 + 4100 ≤ 1.3·10⁴).

---

**VERDICT: C1 EXECUTED at grade PROVED / NUMERICAL-exact.** The B1 §§1–6 chain
re-runs on E_ε under the corrected §5.2 display with no census blocker and no new gap:
four census-consuming items repaired (display, floor sentence, Chebyshev step,
Ω-centering proof — the last with its constant 1/64 intact via Jensen), all remaining
constants either census-free verbatim or pure (1−ε_g/θ)-power grid rescalings, exactly
as the S2 §1.3 spec predicted. Six UNFAVORABLE directions flagged loudly and not
absorbed (c_F ×4/5; prefactor ×25/16; leak ×1.75; thin classes ×64/315 with Θ(1)
repricing mass; uniform floor RETIRED; fixed-pool density-BOUND scope — d̄ = 0 still
gated by the open (4.3)); one new display note on B1 §6's "(8192+3)Σ₂" (cite 8196Σ₂;
total absorbs; no grade change). Machine verification: 47/47 exact asserts including a
fifth independent Fermat-block implementation and an independent 42M-class rung-joint
re-enumeration, byte-agreeing with R1/R2/R3/VERDICT. DIAL: b* = 30/13 at σ = 7/10,
c* = 2/15 — UNMOVED. NO PUBLISHING — vault only. This file is PENDING-AUDIT (canon
discipline).
