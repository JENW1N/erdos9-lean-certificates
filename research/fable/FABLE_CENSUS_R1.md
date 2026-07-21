# FABLE_CENSUS_R1 — TASK R1: the joint-census recount (repair of the B1 §5.2 product-resummation defect)

(2026-07-20, census-repair agent, §77 tasking. Inputs read at display level this session:
FABLE_S21_A3.md (full), FABLE_S21_VERDICT.md (full), SQUAD_B1_DERIVATION.md §5,
CONSTANTS_KAPPA_CF.md (full), THEOREM_E9_CONC.md (full), ERDOS9_NEW_CANON.md §2/§34-refs,
FUNNEL_ORBIT_THEOREM.md (NC2 definitions + status), VETERANS_288_STATUS.md §1,
hunt_e9_second.log (111 members re-parsed). Machine verification: scratchpad scripts
r1_stage1.py … r1_stage5.py; exact integer/rational arithmetic wherever a constant is
stated exact; the 42,007,935-class rung-cluster enumeration is exact-integer end to end.
Grades fail-closed: PROVED / PROVED-route / NUMERICAL-exact / NUMERICAL(flagged) /
CITED-W / REFUTED / GAP. Workspace read-only except this file + scratchpad.
NO PUBLISHING — standing directive.)

## 0. VERDICT UP FRONT

1. **The 0.124998 figure is CONFIRMED and is exactly 65535/524288**; the banked
   four-Fermat product factor is exactly 20643525/2²⁵ = 0.615225255…; the ratio is
   **exactly 315/64 = 4.921875** [PROVED, exact rationals, §2].
2. **The audit's rung list is INCOMPLETE: S contains a FIFTH rung prime, 641**
   (d = 64, rung v₂ = 5; 641 | F₅ = 2³²+1). The complete rung-kill inventory of
   S = {odd p ≤ 3000} is **{3, 5, 17, 257, 641} with rungs {0, 1, 2, 3, 5}**; rung 4
   belongs to the out-prime 65537 (d = 32) and is VACANT inside S. No other p ≤ 3000
   rung-kills (full order scan, §2.1); every other even-order prime kills only a
   1/m_p-slice of rung e_p−1 (partial-rung table §2.2). At the extended alignment
   65535·641 | c the joint factor is 0.093895 vs banked 0.606558 — **ratio 6.4600**.
3. **The corrected count is executed** (v₂-stratified, exact): the joint census of the
   rung cluster ρ_R(c) is enumerated over ALL 42,007,935 classes (exact integers,
   E[ρ_R] = 1 verified as an exact rational; per-prime marginals reproduce σ_p exactly).
   The corrected display M(N) = Ā²𝔖₂^{joint}(N)(1+o(1)) is verified on BOTH grids
   (I_full err 4.8·10⁻⁴, I_ε err 2.5·10⁻⁴ at the fingerprint class) [§3, §6].
4. **NEW Θ(1) finding beyond the audit** (invisible to its fingerprint-class probe):
   the repricing is NOT confined to the 1.5·10⁻⁵ fingerprint sliver. Rung-PAIR
   alignment already breaks the product: at 15 | c (class mass 1/15 = 6.7%!) the true
   factor is (1/4)·(15/8) = 15/32 = 0.46875 vs banked 0.703125 — **ratio 3/2 on 6.7%
   of all classes**; at 255 | c ratio 21/8 = 2.625 (mass 3.9·10⁻³). Single-prime
   alignments are exactly unchanged (ratio 1) — which is why every marginal audit
   passed. Full closed form §3.1: for aligned rung primes F, the no-kill probability
   is 1 − Σ_{p∈F} 1/d_p (rungs disjoint), NOT ∏(1 − 1/d_p). Total class mass carrying
   some repricing: 0.7034 (mostly the ratio-1 singles; Θ(1) repricing mass ≈ 0.10).
5. **KEY QUESTION — the fat-class floor stays POSITIVE, at two grades** [§4]:
   - **PROVED, coupling-free**: E[𝔰^joint] = 2 exactly + certified sup 𝔰^joint ≤ 8.9329
     give P(𝔰^joint ≥ 1) ≥ (2−1)/(8.9329−1) = **0.1261**; with the unchanged out-prime
     Chebyshev (V_out ≤ 6.25·10⁻⁴, δ(0.2) = 0.0157) at least **11.0% of odd N carry
     M(N) ≥ 0.8·Ā²(1+o(1))** — margin: fat mass exceeds the Chebyshev leak ×8.0.
   - NUMERICAL-hybrid (sharp): thin mass P(𝔰 < 1) ≤ 6.7·10⁻² — dominated by the newly
     repriced 15 | c family, NOT by the 4.92-factor sliver; at τ = 0.8 thin mass
     ≤ 1.17·10⁻². **Recommended repaired constants: τ = 0.8, ε = 0.2 ⟹ c_F = 0.64,
     δ_total ≤ 0.0273** (τ = 1 remains available at c_F = 0.8, δ_total ≤ 0.0824).
   The banked pair (c_F = 0.8, δ_total ≤ 0.0157) is **REFUTED as stated**: its thin-mass
   input P(𝔰_S < 1) ≤ 2.74·10⁻⁶ is a bound for the WRONG observable — the true thin
   mass is ≥ 1.526·10⁻⁵ (the 65535-aligned classes alone, all provably thin) and
   ≈ 5–7·10⁻² at τ = 1 once the 15 | c family is priced correctly.
6. **Corollary C re-run** [§5]: corrected member census 𝔰(m) ∈ [**0.2088**, **0.2933**],
   median 0.2480 (old: [1.0266, 1.4416], median 1.2213; ratio ≈ 64/315 uniformly).
   The non-rung residual ∏_G σ_p(m) ∈ [0.834, 1.172], median 0.9932 — **the "residual
   ≈ 1" reading SURVIVES**; what changes is the carrier and the depth: members sit at
   2ρ_R ≈ 0.25 = ×8 below the class mean, inside a stratum of certified mass
   **≤ 1.53·10⁻⁵** (old reading: "thinnest ≤ 4.1%"). The fingerprint law sharpens by
   three orders of magnitude. 111/111; zero tension with every wall (max member 0.2933
   vs dream wall 2.93). New empirical note: 0/111 members divisible by 641.
7. **Floor positivity bookkeeping** [§7]: the 5-prime rung pool admits NO pair cover —
   proved here by exhaustive enumeration (min surviving cells = 192/4096 > 0, attained
   exactly at the all-aligned class; the surviving fraction at full alignment is exactly
   3/64 = rungs {4, ≥6}). The Summit-2 veterans'-object ≡ NC2ᵖ definitional re-check is
   RE-EXECUTED and passes (4-point comparison, §7.2). PRECISION CORRECTION to the audit
   and verdict: **NC2ˢᵖ(div 1536) is the singles+pairs (weaker) statement and does NOT
   by itself supply pure-pair floor positivity**; NC2ᵖ(div 1536) is OPEN in the
   workspace (FUNNEL_ORBIT_THEOREM: proved pure-pair scopes are div 24/48/96/120; 576
   is one case from closed). The repaired consumer does not need it: the fat-class
   floor of item 5 is unconditional, and the S-census rung-pool positivity is proved by
   enumeration. The "push S \ S₁₅₃₆ into V_out" option floated in A3 §4.3(iv) is
   REFUTED as a practical route: it inflates V_out to ≥ 2.67·10⁻² (δ'(0.2) = 0.67) [§7.3].

---

## 1. Setup and definitions (the corrected objects)

Currency as in CONSTANTS §2.1: S = {odd p ≤ 3000} (429 primes), d_p := ord_p(2),
e_p := v₂(d_p), m_p := d_p/2^{e_p}, σ_p(r) := (1 − ν_p(r)/d_p²)·p/(p−1) the banked
per-prime census, D_S := lcm_{p∈S} d_p. Rung cluster **R := {3, 5, 17, 257, 641}**
(orders 2, 4, 8, 16, 64 — exactly the p ∈ S with pure 2-power order), G := S \ R.

**The joint S-census (replaces 𝔰_S = 2∏σ_p everywhere):**

    𝔰_S^{joint}(c) := 2 · E_{(u,w) uniform on (ℤ/D_S)²} [ ∏_{p∈S} (p/(p−1)) · 1[p ∤ c − 2^u − 2^w] ].

**The rung-cluster joint (exactly computable; D_R = 64):**

    ρ_R(c) := (∏_{p∈R} p/(p−1)) · #{(u,w) ∈ (ℤ/64)² : ∀p∈R, p ∤ c − 2^u − 2^w} / 4096,
    ∏_{p∈R} p/(p−1) = 8401587/4194304 = 2.003094434… (exact).

**The hybrid consumer observable (independent CRT factors — Chernoff-able):**

    𝔰^{hyb}(c) := 2 · ρ_R(c) · ∏_{p∈G} σ_p(c mod p).

Exact identities (machine-verified, §6): E_c[ρ_R] = 1 (exact rational), E_c[𝔰^{hyb}]
= E_c[𝔰_S^{joint}] = 2 exactly, E[𝔰^{joint} | c mod p] = 2σ_p(c mod p) exactly for
every p — the defect is invisible to all first moments and single-prime marginals,
confirming A3 §4.1's explanation of why it survived every prior audit.

## 2. The recount, part I: the rung structure [PROVED + NUMERICAL-exact]

### 2.1 Complete rung inventory; no other rung-kills

p kills an entire v₂-rung ⟺ its class-0 kill event {p | 2^u + 2^w} equals a full
stratum {v₂(u−w) = k} ⟺ d_p = 2^{k+1} (then 2^{d_p/2} is the unique element of order
2, = −1, and p | 2^u+2^w ⟺ u−w ≡ d_p/2 (mod d_p) ⟺ v₂(u−w) = k) ⟺ p | 2^{2^k}+1:
p is a Fermat-number divisor. Scan of all 429 primes [r1_stage1]:

| p | d_p | rung k | note |
|---|---|---|---|
| 3 | 2 | 0 | F₀ |
| 5 | 4 | 1 | F₁ |
| 17 | 8 | 2 | F₂ |
| 257 | 16 | 3 | F₃ |
| **641** | **64** | **5** | **F₅ = 641·6700417 — the audit's missing fifth rung prime** |

65537 = F₄ (d = 32, rung 4) is > 3000: an OUT-prime; rung 4 is vacant inside S (its
kill mass sits in V_out at weight c_q P_q ≈ 1.1·10⁻⁸ — negligible; honest check done).
Next Fermat-divisor candidates 274177 (d = 128), 6700417 (d = 64), 2424833, … all
> 3000. **No other prime ≤ 3000 has pure 2-power order** [scan; PROVED for S].
The kill probability of rung prime p at class 0 is exactly 1/d_p = 2^{−(k+1)}.

### 2.2 Partial-rung kills (the honest "generic p" answer)

Every even-order p (303 of 429) has −1 ∈ ⟨2⟩ and kills, at class 0 mod p, the SLICE
{u−w ≡ d_p/2 (mod d_p)} ⊂ {v₂(u−w) = e_p−1}: fraction 1/m_p of one rung. Top
occupants: 11 (d=10, rung 0, 1/5), 13 (12, rung 1, 1/3), 43 (14, rung 0, 1/7),
19 (18, rung 0, 1/9), 41 (20, rung 1, 1/5), 683 (22, rung 0, 1/11), 241 (24, rung 2,
1/3), 2731 (26, rung 0, 1/13), 29/113 (28, rung 1, 1/7), 331 (30, rung 0, 1/15),
37 (36, rung 1, 1/9), 97/673 (48, rung 3, 1/3), 769 (384, rung 6, 1/3 — the max
v₂(d_p) = 7 in S). The 126 odd-order primes never divide 2^u + 2^w. Slice kills
produce only second-order corrections (±11% per aligned PAIR at worst, §6.3), in both
directions: nested slices (11's inside 3's rung 0) are FAIL-OPEN (joint > product,
ratio 10/9 at (3,11)); same-rung disjoint slices (13's rung-1 slice vs 5's full rung 1
— 13's slice is inside 5's rung, actually nested; disjointness across DIFFERENT odd
parts) give small fail-closed terms. All Θ(1) fail-closed mass is carried by the five
full rungs — the joint of R captures it exactly.

### 2.3 The headline constants, exact [PROVED]

At 65535 | c (the fingerprint class), for the four Fermat primes:

    true joint factor  = (1 − (1/2+1/4+1/8+1/16)) · ∏ p/(p−1) = (1/16)(65535/32768)
                       = 65535/524288 = 0.1249980926513671875   — CONFIRMS 0.124998
    banked product     = ∏ (1−1/d_p)(p/(p−1)) = 20643525/33554432 = 0.61522498…
    ratio              = 315/64 = 4.921875 EXACT.

With 641 (at 65535·641 | c): true = (3/64)·(8401587/4194304) = 0.09389505…, banked
= 0.60655837…, ratio = 6.45996… ≈ 6.46. At the fingerprint class with 641 ∤ c (all
111 census members): ρ_R(c) ∈ [0.124215, 0.125193] over the 640 values of c mod 641 —
the 641-coupling at nonzero classes is ≤ ±0.2% (the four-Fermat closed form is the
right constant for Cor C, as banked intuition assumed).

## 3. The recount, part II: the v₂-stratified count [NUMERICAL-exact, integers]

### 3.1 Closed form on alignment families [PROVED]

For any F ⊆ R with p | c for all p ∈ F (and no constraint at R \ F — those contribute
factor 1 exactly, since each (u,w)-cell is killed by exactly one class of each prime):

    joint λ-factor(F) = (1 − Σ_{p∈F} 1/d_p) · ∏_{p∈F} p/(p−1)     [rungs DISJOINT]
    banked           = ∏_{p∈F} (1 − 1/d_p) · p/(p−1)              [independence — FALSE]

| F | class mass | joint | banked | ratio |
|---|---|---|---|---|
| {3} / {5} / {17} / {257} / {641} | .33/.20/.059/.0039/.0016 | = banked | = banked | **1.0000** |
| {3,5} | 1/15 = .0667 | 15/32 = 0.468750 | 0.703125 | **1.5000** |
| {3,17} | .0196 | 0.597656 | 0.697266 | 1.1667 |
| {5,17} | .0118 | 0.830078 | 0.871582 | 1.0500 |
| {3,257} | .0013 | 0.658813 | 0.705872 | 1.0714 |
| {3,5,17} | .0039 | 0.249023 | 0.653687 | **2.6250** |
| {3,5,17,257} | 1.53·10⁻⁵ | 0.124998 | 0.615225 | **4.9219** |
| {3,5,17,257,641} | 2.4·10⁻⁸ | 0.093895 | 0.606558 | **6.4600** |

The distributional weight of the correction is therefore at the PAIR level: the 15 | c
family alone carries 6.7% of all classes at ratio 3/2. This is the part the audit's
fingerprint-class probe could not see, and it is what moves the consumer constants (§4).

### 3.2 The full enumeration

ρ_R(c) enumerated over all 3·5·17·257·641 = 42,007,935 classes (kill masks on
(ℤ/64)², packed-bit exact popcounts; 458 distinct atoms) [r1_stage2]:

    min ρ_R = 0.09389505  (attained EXACTLY at the all-aligned class; 192/4096 cells
                           = 3/64 survive: rungs 4 and ≥6 — the vacant-rung signature)
    max ρ_R = 1.25193402  (2560/4096 cells)
    E[ρ_R]  = 1 exact rational; E[ρ_R | c mod 3] = (0.75, 1.125, 1.125) = σ₃ exactly.

**Floor positivity of the rung pool is PROVED by this enumeration**: every one of the
42M residue assignments leaves ≥ 192 of 4096 pair cells uncovered — the 5-prime pool
admits no pair cover, quantified (a complete-pool impossibility at D₀ = 64 for the
p ≤ 3000 rows; see §7 for the NC2 dictionary entry).

## 4. Consumer re-derivation: (τ, ε, δ), the fat-class floor, and the key question

### 4.1 What survives verbatim [PROVED-route]

- Corrected mean display (replaces CONSTANTS §2.1): E_N[M | c] = Ā²·𝔰_S^{joint}(c)·
  (1 + O_S(1/T) + O(𝓛^{−B})) — same B2 Prop 3 equidistribution proof, joint orbit
  period D_S = O_S(1); interval-vs-orbit verified on both grids (§6.2).
- Out-prime variance: V_out ≤ 6.25·10⁻⁴ UNCHANGED (out-prime collision pricing never
  used cross-prime independence; the in-factor aggregate is (𝔰^{joint})² by
  (a,b) ⊥ (a′,b′)). δ(ε) = V_out/ε²: (0.1, 0.0625), (0.2, 0.0157), (0.3, 0.0070).
- E[𝔰^{joint}] = 2 exact; all single-prime marginals exact.

### 4.2 The tail — v₂-stratified mixture-Chernoff [NUMERICAL-exact + honest flag]

Exact stratification P(𝔰^{hyb} < τ) = Σ_atoms w_r·P(∏_G σ_p < τ/(2r)) with each
G-tail Chernoff-bounded on exact per-prime moments (independent coordinates)
[r1_stage3b; calibration: the same machinery reproduces the banked product-observable
bound, 2.66·10⁻⁶ vs cf_census3's 2.73·10⁻⁶]:

| τ | P(𝔰^{hyb} < τ) ≤ | dominated by |
|---|---|---|
| 0.30 | **1.526·10⁻⁵** | the 65535-aligned sliver (all of it provably < 0.42) |
| 0.50 | 3.92·10⁻³ | {255 | c} + deep pairs |
| 0.80 | 1.17·10⁻² | {51 | c}-type pairs |
| 1.00 | 6.67·10⁻² | **the 15 | c family (mass 1/15, sits at 𝔰 ≈ 0.94·∏_G)** |
| 1.20 | 7.26·10⁻² | same |

Upper tail: P(𝔰^{hyb} ≥ 2.933) ≤ 10⁻¹·⁵⁷, ≥ 3.666: ≤ 10⁻⁸·²⁵, ≥ 3.878: ≤ 10⁻¹⁰·²
(hybrid sup exact = 4.1737; the old exact sup 3.8786 was for the product observable).
FLAG (honest): 𝔰^{hyb} carries the G-primes at marginal grade; measured pairwise
couplings outside the R-joint reach ±11% on aligned slivers (§6.3) — tails graded
NUMERICAL, not PROVED. The certified anchor is §4.3.

### 4.3 The certified fat-class floor [PROVED-route, coupling-free] — THE KEY ANSWER

Mean-vs-sup, needing only exact facts about the TRUE joint: E[𝔰^{joint}] = 2 exactly,
and pointwise 𝔰^{joint}(c) ≤ 2·ρ_R(c)·∏_{p∈G} p/(p−1) ≤ 2·1.251934·3.5676564
= **8.93294** (X_p ≤ p/(p−1) pointwise; R-part exact). Hence

    P_c( 𝔰^{joint}(c) ≥ τ ) ≥ (2 − τ)/(8.93294 − τ):  ≥ 0.1261 at τ = 1;  ≥ 0.1035 at τ = 1.2.

Chebyshev with the unchanged V_out on the fat family:

    **at least (0.1261 − 0.0157 − o(1))·(x/4) = 11.0% of odd N ∈ 𝒲 have M(N) ≥ 0.8·Ā².**

**The fat-class floor is POSITIVE after the ×4.92 (and ×1.5-at-6.7%-mass) correction,
with certified margin: fat mass 12.61% ≥ 8.0 × the Chebyshev leak δ(0.2) = 1.57%.**
Corroboration (independent, cruder): E[(𝔰^{joint})²] ≤ 4·A_S·(1 + Σ c_d P_d) ≤ 17.43
gives Paley–Zygmund mass ≥ 5.7% — same conclusion. No covering-side input is consumed
by this form (see §7 for what NC2 is and is not needed for).

### 4.4 Repaired recommended constants (replaces CONSTANTS §2.4 / E9-CONC I6)

**Theorem c_F-joint (PROVED-route; tail constants NUMERICAL-hybrid).** For x → ∞, all
but (P[𝔰^{hyb} < τ] + δ(ε) + o(1))·(x/4) of odd N ∈ 𝒲 satisfy M(N) ≥ (1−ε)·τ·Ā².

| τ | ε | c_F = (1−ε)τ | δ_total ≤ | grade |
|---|---|---|---|---|
| **0.8** | **0.2** | **0.64** | **0.0273** | recommended repaired headline |
| 1.0 | 0.2 | 0.80 | 0.0824 | old-τ variant (15\|c family now counted thin) |
| 0.5 | 0.2 | 0.40 | 0.0196 | low-τ variant |
| 0.3 | 0.2 | 0.24 | 0.0157 | sliver-only thin set (≈ banked δ_total) |
| 1.0 (certified form) | 0.2 | 0.80 | mass-form: ≥ 11.0% of odd N | PROVED-route, coupling-free |

The banked (τ = 1, c_F = 0.8, δ_total ≤ 0.0157) is REFUTED as priced: its thin-mass
input was computed for the product observable; the true thin mass at τ = 1 is
≥ 1.526·10⁻⁵ (certified lower bound: every 65535-aligned class has 𝔰^{hyb} ≤ 0.417
< 1) and ≈ 5–7·10⁻² sharp. The "unrestricted-in-class" variant (banked c_F = 0.329)
is RETIRED: a certified uniform lower bound on 𝔰^{joint} over ALL classes is exactly
the quantitative no-pair-cover input (§7.1 gives it for the R-pool: 𝔰^{joint}-floor
machinery would need the full-S statement, OPEN — but no repaired consumer uses it).

Downstream arithmetic (E9-CONC §5 form): d̄(E9 | odd) ≤ (4/c_F²)·C_var + δ_total =
9.766·C_var + 0.0273 at the repaired headline. Break-even vs D1's 0.7305 now needs
C_var ≤ 0.0720 ⟺ K ≤ 1.205 (was 1.91). **The full-density variance consumer remains
vacuous on every priced branch — the §70-era verdicts on THAT comparison are
unchanged (slightly worsened); what this repair fixes is the mathematical integrity
of the mean-floor layer, not its competitiveness.** Theorem B (τ-uniform, definitional
𝔰 = M/Ā²) never used c_F and stands; its walls are unchanged.

## 5. Corollary C residuals, re-run [NUMERICAL-exact on the 111 members]

hunt_e9_second.log re-parsed: 111 distinct members confirmed (min 1117175145, max
504662687565). Old values reproduced to the digit (𝔰_S ∈ [1.0266, 1.4416], median
1.2213, mean 1.2075 — validates the σ-tables against cf_census3/e9conc). Corrected:

- (ii-corrected) forced rung factor at the fingerprint class: **0.124998** (exact
  65535/524288), not 0.615225; per-member exact ρ_R(m) ∈ [0.124215, 0.125193]
  (641-coupling ≤ 0.2%; 0/111 members have 641 | m).
- (iii-corrected) **𝔰(m) ∈ [0.2088, 0.2933], median 0.2480, mean 0.2454** — uniformly
  ≈ ×64/315 of the old values ([0.2019, 0.2039] ratio band: the correction is a
  near-constant multiplicative shift on the census, exactly as the verdict predicted
  "×4.9 at the fingerprint class"). Every member < 0.30.
- (iv-re-examined) the non-rung residual ∏_{p∈G} σ_p(m) ∈ [0.834, 1.172], median
  **0.9932** — the "residual ≈ 1, no second mechanism" reading SURVIVES the repair
  (the audit's expectation that it would not was too pessimistic: the residual was
  always a G-only object; what breaks is the CARRIER'S value, 0.25 vs 1.23).
- (quantile-corrected) the members' stratum {𝔰^{hyb} < 0.30} has certified mass
  ≤ **1.526·10⁻⁵** (it is essentially exactly the 65535-aligned sliver): the
  fingerprint law sharpens from "thinnest ≤ 4.1% of classes" to "thinnest ≈ 1.5·10⁻⁵
  of classes, = the four-Fermat-aligned family" — the law and the census-thinness are
  now literally the same statement, with no slack.
- (v-corrected) zero tension, strengthened: max member 0.2933 vs parity-dream wall
  2.93 — margin ×10.0 (was ×2.03).

## 6. Machine verification ledger (scratchpad, this session)

1. r1_stage1.py — order scan (429 primes), rung inventory, σ-tables (Σν = d², E[σ]=1
   asserted per prime), exact headline rationals, collision probs, div-1536 pool.
2. r1_stage2.py — the 42M-class exact enumeration: histogram (458 atoms), min/max,
   **E[ρ_R] = 1 exact-rational assert**, marginal σ₃ reproduction, fingerprint values,
   class-0 masks ≡ v₂-rungs asserted for all five rung primes.
3. r1_stage3.py / r1_stage3b.py — consumer constants; stratified mixture-Chernoff;
   calibration against cf_census3 (2.66·10⁻⁶ vs 2.73·10⁻⁶ ✓); certified sup/fat-mass;
   E[𝔰²] corroboration; div-1536 V_out degradation.
4. r1_stage4.py — alignment-family closed-form table (exact fractions); 111-member
   re-run (old values reproduced to 4 digits; corrected values §5).
5. r1_stage5.py — (a) exact pairwise coupling scan, 1770 pairs with gcd(d_p,d_q) > 1,
   lcm ≤ 768: max deviation is the R-R pair (3,5) at ±33% (captured exactly by ρ_R);
   max OUTSIDE the R-joint: (3,11) at +11.1% (fail-open direction), (5,13)/(3,13) at
   ±9.1% — the honest residual-coupling scale for the hybrid grade; (b) both-grid
   interval verification: I_full = [2,168] err 4.8·10⁻⁴, I_ε = [54,168] err 2.5·10⁻⁴
   at the fingerprint class; (3,5)-aligned class agrees to 3·10⁻³ on both grids —
   the corrected display is grid-shape-free, restriction plays no role (A3 §2 ✓).

## 7. Floor positivity, NC2 scope, and the Summit-2 definitional re-check

### 7.1 What is now PROVED without any covering-side input

- Rung-pool no-pair-cover, quantified: every residue assignment to {3,5,17,257,641}
  leaves ≥ 192/4096 pair cells (§3.2) — a complete-pool impossibility at D₀ = 64
  restricted to the p ≤ 3000 rows (the two out-rows 65537, 6700417 would cut the
  all-aligned survivor set to rung ≥ 6, fraction 1/64, still positive at that class;
  their full-class scan is not needed for the S-census and was not run).
- The fat-class floor (§4.3) is unconditional in the covering direction: mean-sup
  needs no cover statement at all. **The audit's "one structural input" is thereby
  DISCHARGED for the repaired consumer of record** — the covering certificates remain
  load-bearing only for the retired unrestricted-floor variant and for any future
  consumer that wants min_c 𝔰^{joint} > 0 over the FULL S.

### 7.2 Summit-2 veterans'-object ≡ NC2ᵖ re-check — RE-EXECUTED, PASSES

FUNNEL_ORBIT_THEOREM Def NC2ᵖ(𝒟): no finite Q with ord_q(2) ∈ 𝒟 and residues (n_q)
covering all pair cells {(ξ,χ) ∈ ℤ²: 2^ξ + 2^χ ≡ n_q (q) for some q}. Veterans'
object (PAIR288/KEYSTONE chain, per VETERANS_288_STATUS §1): complete exact-order
pool at period D₀, unordered cells (x,y), x ≤ y < D₀, diagonal included. Four-point
comparison: (1) sub-pool ⊂ complete pool with residue extension is coverage-monotone
✓; (2) pair cells factor through (ξ,χ) mod D₀ since all orders divide D₀ ✓;
(3) unordered ⟺ ordered by symmetry of 2^ξ + 2^χ ✓; (4) diagonal present on both
sides ✓. Conclusion: complete-pool impossibility at every D₀ | 𝒟-scope ⟹ NC2ᵖ(div 𝒟).
Same verdict as VETERANS_288_STATUS §1 ("transfer CLEAN, grade CITED"); the argument
is period-agnostic and applies verbatim to our D₀ = 64 enumeration. The item can be
struck from the Summit-2 blocking list FOR THIS CONSUMER; it remains on the list as
the banking condition for NC2ᵖ(div 576) itself (D = 576 case still open).

### 7.3 Precision corrections to A3 §4.3(iv) / VERDICT §3 (fail-closed)

1. NC2ˢᵖ(div 1536) (MATH_NOTES §34 dark-prime ledger, sealed) is the **singles+pairs**
   impossibility — logically weaker than the pure-pair NC2ᵖ that census floor
   positivity is equivalent to. FUNNEL_ORBIT_THEOREM's own status line: "NC2ᵖ(div
   1536) is OPEN". The audit's "NC2ˢᵖ(div 1536) supplies it" is therefore imprecise;
   proved pure-pair scopes are div 24, 48 (kernel), 96, 120 (SAT). This matters only
   for the retired variant (§7.1); flagged for the canon maintenance pass.
2. The audit's fallback "choose S inside the sealed scope and push the remaining
   primes into V_out" is quantitatively DEAD: expelling the 417 primes with
   d_p ∤ 1536 adds Σ c_q P_q = 2.61·10⁻² to V_out (the small even-order primes 11,
   19, 23, 29, 31, 43, … dominate), giving δ'(0.2) = 0.67, δ'(0.3) = 0.30 — vacuous.
   The hybrid-observable architecture of §4 (exact R-joint ⊗ G-marginals, couplings
   measured) is the viable repair, and it needs no scope restriction.

## 8. Corrected displays — ready-to-apply annotation block

To be applied by the owner of each file (workspace read-only for this agent); wording
final:

**[B1 §5.2, replace the resummation display and its parenthetical]**
> M(N) = Ā²·𝔖₂^{joint,(P)}(N)·(1 + O(log⁻¹x)),
> 𝔖₂^{joint,(P)}(N) := λ₂ · E_{(u,w) ∈ (ℤ/D_P)²}[ ∏_{2<p≤P} (p/(p−1))·1[p ∤ N − 2^u − 2^w] ],
> D_P := lcm_{2<p≤P} ord_p(2), λ₂ = 2·1[N odd].
> CRT gives F-multiplicativity ACROSS PRIMES OF COPRIME ORDER ONLY; the former
> product form ∏λ_p equals 𝔖₂^{joint} exactly on single-prime marginals and fails at
> Θ(1) on nested-order classes (ratio 315/64 at 65535 | N): FABLE_CENSUS_R1 §2–3.
> Consumers read this display through the S-truncated form 𝔰_S^{joint} + out-prime
> variance (CONSTANTS §2.3); the additive Σ_q(μ(q)/φ(q))A_q expansion and the
> per-shift series are unchanged.

**[B1 §5.3, floor line]** replace "𝔖₂(N) ≥ c_fiber [CITED mission brief]" (already
refuted in CONSTANTS §2.5) by: "fat-class floor: FABLE_CENSUS_R1 §4.3–4.4 (certified
mass form; uniform floor retired)."

**[CONSTANTS §2.1]** E_N[M | c] = Ā²·𝔰_S^{joint}(c)·(1 + O_S(1/T) + O(𝓛^{−B})),
𝔰_S^{joint} as in §1 above. §2.2's σ_p tables stand as marginals; the product
aggregation into 𝔰_S is deprecated. §2.3: V_out ≤ 6.25·10⁻⁴ verbatim with in-factor
aggregate (𝔰_S^{joint})². §2.4: replace by the §4.4 table (headline τ = 0.8, ε = 0.2,
c_F = 0.64, δ_total ≤ 0.0273; certified mass-form 11.0% at 0.8Ā²).

**[THEOREM_E9_CONC]** I6 → c_F = 0.64 at δ_total ≤ 0.0273 (+ certified mass-form);
§5 table rescaled by 9.766 (break-even K ≤ 1.205); Corollary C (ii)–(v) → §5 above
(members [0.2088, 0.2933]; carrier 2ρ_R ≈ 0.25; residual ≈ 1 survives; stratum mass
≤ 1.5·10⁻⁵; margin ×10 at the dream wall). Theorem A, Theorem B, walls: unchanged.

**[S2 §1.2(e) / RED-ε]** target display reads M_ε(N) = Ā_ε²·𝔖₂^{joint,(P)}(N)·(1+o(1));
verified grid-shape-free (§6.5b). Checkpoint C2's second half is hereby EXECUTED;
C5 must consume the §4.4 constants.

**[Canon §3 cliff list, new line]** "Product-form local censuses over ⟨2⟩-orbits are
invalid across primes with non-coprime orders — the joint orbit is the object; Fermat
rungs are disjoint, not independent (ratio 315/64 at the fingerprint class, 3/2
already at 15 | c on 6.7% of classes). Rung inventory of {p ≤ 3000} is {3,5,17,257,641},
rung 4 vacant (65537). FABLE_CENSUS_R1."

**[Canon §70 entry annotation]** "Consumer mean-floor layer repaired: FABLE_CENSUS_R1
(joint census; c_F = 0.64 at δ ≤ 0.0273, certified fat-mass 11.0% at 0.8Ā²); the
variance chain untouched; the D1-comparison verdicts unchanged."

## 9. Boundaries and hand-offs

- NOT done here: C1/C3/C4/C5 write-outs (C5 must use §4.4); the full-S uniform floor
  (OPEN, retired from the consumer); NC2ᵖ(div 576) D = 576 case (veterans');
  a certified (non-hybrid-graded) sub-percent tail at τ ≥ 0.5 — would need the
  G-coupling cluster expansion (pair data of §6.5 is the input; PROVED-route,
  one session, only if a consumer ever needs certified thin-mass < 10⁻² at τ ≥ 0.5).
- The variance chain (B1 §§1–4/6–8, B2, B3, W13, P2-1, S2-1's v₂ mechanism, S3) is
  untouched, as scoped by the audit. Theorem B untouched. D1 untouched.
- Grade of this repair: **the displays and the rung recount are PROVED/NUMERICAL-exact;
  the consumer floor is PROVED-route at the certified mass-form and NUMERICAL(flagged)
  at the sharp (τ, ε, δ) table.** Checkpoint C2's shared-debt half: DISCHARGED at
  those grades.

NO PUBLISHING — vault only. This file is PENDING-AUDIT (canon discipline).
