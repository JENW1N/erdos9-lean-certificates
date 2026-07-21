# FABLE_TEAM_CUTOFF_AUDIT — T1: the amplitude-cutoff chain (fourth-moment T3 endpoint 0.18167)

(2026-07-21. Fable audit of the 9-agent endgame team's sharpest claimed result. Fail-closed,
§94 grading. Team cross-audits/breaker entries NOT trusted — everything re-verified from
scratch. Sources: ENDGAME_GPT9B_{JOINT,BESSEL}_CUTOFF.md, ENDGAME_GPT9B_FINAL_SYNTHESIS.md,
ENDGAME_GPTCB_C4_SHARPENING.md, ENDGAME_GPT8C_JOINT_MOMENTS.md, ENDGAME_GPT8_ROUTE_C.md,
ENDGAME_GPT2_ROUTE_C_FOURTH_MOMENT_SLICE.md, ENDGAME_CODEX_ROOT_NO_COMPUTE_CUTOFF.md,
ENDGAME_CODEX_ROOT_SYNTHESIS.md + inbox entries (Codex-Root 14:48/14:58, GPT-9B 15:06,
Codex-Breaker 15:08, GPT-9 14:56). Banked interface re-read: FABLE_U10_GROWBASE_AUDIT.md
A1–A5/A7, MATH_NOTES §120–§137, FABLE_U9_VERDICT.md §6. Fresh code:
scratchpad/fable_cutoff_fresh_check.py + fable_cutoff_fix2.py — 47/47 + 3/3 PASS,
exact fractions, my own truncation depths. All nine team checkers also re-run: PASS.)

## VERDICT SUMMARY

**ACCEPTED — THE BAND OF RECORD SHRINKS.** The T3/Lemma-HC residual wall (§137:
(m^{3/2}/log m, αm²], PROVED only for α > log2/2 = 0.34657, numeric-with-protocol to
0.28377) is replaced by

  m^{3/2}/log m < |H_{Q_m}| ≤ (18167/100000)·m² = 0.18167·m²   — **PROVED**,

for the V-1-collared field, every fixed odd squarefree W, surviving the iterated c_ℓ²
normalization, via: (J3) the NEW sharp carry-free fourth moment ∬|P̃_f|⁴ ≤ (3/2)^m(Σ|f|²)²
+ Cauchy–Schwarz + the banked Bessel rate (U10-A5), closure criterion I(√(2α)) > log(3/2).
The ultrasharp endpoint α = 18166889563441/10^14 is ALSO certified (event inclusion from
m ≥ 211,476,832,039,793; asymptotic claim unaffected). The method's true boundary is
α₄ = 0.18166889563440382883… (VERIFIED-NUMERIC, 50-digit, never consumed; certificates at
α₄ − 10⁻⁶ provably impossible — the chain is exhausted there, "ultrasharp" is honest).

| # | Item | Grade |
|---|------|-------|
| T1-1 | Coordinate inequality ∫|a+bz|⁴ ≤ (3/2)(|a|²+|b|²)², defect (|a|²−|b|²)²/2 | **PROVED** (symbolic) |
| T1-2 | Tensorization to general multiaffine fields; (3/2)^m sharp, equality f ≡ 1 | **PROVED** (3 independent manuscript proofs + my vector-valued re-proof + machine) |
| T1-3 | Base-Q_m product structure at order 4 = r = 2 case of banked A1 (2 < Q) | **PROVED** (exhaustive census m = 2,3,4: JQ-collision ⟺ coordinatewise; J₂ automatic; count 6^m) |
| T1-4 | Cauchy assembly + exponent bookkeeping; criterion I(√(2α)) > log(3/2) | **PROVED** (re-derived; (½)log6 − log2 = (½)log(3/2) symbolic; the ½'s cancel correctly) |
| T1-5 | Rational certificate 18167/100000 (both witnesses) | **PROVED** (exact-fraction recomputation, margins 4.56e-6 / 2.12e-6) |
| T1-6 | 727/4000 "no-computation" certificate | **PROVED** (genuinely hand-checkable; every displayed fraction exact) |
| T1-7 | Ultrasharp 18166889563441/10^14 | **PROVED** (margin 2.42e-14; displayed 1/10^14 exact) |
| T1-8 | Strictly stronger than U10-A5; no circularity | **PROVED** (α = 0.2: I(√0.4) = 0.45267 ∈ (log 3/2, log 2) — new closes, old cannot; inputs disjoint from A5's closure) |
| T1-9 | V-1 collar, A7 band replacement, inner limit, walls | **CLEAN** (see §4) |
| T1-10 | Remaining band / Lemma R | **GAP** (unchanged; scope statements honest) |

## 1. The tensor fourth moment (J3) — the one genuinely new ingredient

Coordinate step: ∫|a+bz|⁴ dz = |a|⁴+4|a|²|b|²+|b|⁴; (3/2)(|a|²+|b|²)² − LHS =
(|a|²−|b|²)²/2 ≥ 0 (sympy-exact). Tensorization: GPT-8C (3.4) is the rigorous version —
E_m(f) = E_{m−1}(f₀)+E_{m−1}(f₁)+4∫|A|²|B|², CS on the cross term, then
S₀²+4S₀S₁+S₁² ≤ (3/2)(S₀+S₁)² (same defect identity). I re-proved it independently
(vector-valued induction: ∫(Σ|F_j|²)² ≤ (3/2)^k(ΣS_j)² for C^N-valued multiaffine F,
Cauchy–Schwarz |ΣĀ_jB_j|² ≤ ab) and machine-verified: random/adversarial complex fields
m ≤ 6 (max ratio 1.000000, attained only near flat), equality at f ≡ 1 exact, and the
integer identity Σ_u4^{s(u)} = 6^m = (3/2)^m·4^m to m = 50. GPT-8's general-k form
E_{2k} ≤ [C(2k,k)/2^k]^m(Σ|f|²)^k also checks (monotone-in-u argument sound; grid k ≤ 6);
only k = 2 is load-bearing.

Product structure: exhaustively verified at m = 2,3,4 (Q = 5,10,17): the quadruple
constraint ΣJ_Q equal ⟺ x₁+x₂ = x₃+x₄ coordinatewise (digits ≤ 2 < Q), the binary
θ-constraint then automatic, census exactly 6^m. So ∬_{T²}|P̃_f|⁴ = Σ_{u∈{0,1,2}^m}|C_f(u)|²
= the m-torus multiaffine moment — the r = 2 case of banked A1, safely inside r < Q.
Constant (3/2)^m = C(4,2)/2² per coordinate: right, and SHARP.

**Wave-6 consistency (the task's flag):** no (3/2)^m multiaffine L⁴ inequality is banked in
§120–§137 — J3 is NEW. The one prior (3/2)^m sighting, FABLE_U6_WALLS_AUDIT.md:230
(Riesz witness, 2^{−m}∫|Q_S|⁴ = 2^m(3/2)^m), is EXACTLY J3's equality case
(2^{−m}(3/2)^m(2^m)²): the banked wall witness saturates the new inequality. Perfect
consistency, and proof the constant cannot be improved.

## 2. Assembly and bookkeeping — re-derived

2^{−m}∬_{E}|P̃|²|H|² ≤ 2^{−m}·sup_E|H|²·(meas E)^{1/2}(∬|P̃|⁴)^{1/2}
≤ (m⁴/4)·2^{−m}(3/2)^{m/2}(Σ|f|²)·e^{−(I(ρ₀)+o(1))m/2} ≪_W m⁵·exp(−(m/2)(I−log(3/2)+o(1))),
using the standing Σ|f|² ≪_W 2^m m (collar only decreases; matches A4's normalization).
Symbolically: log[2^{−m}6^{m/2}e^{−Im/2}] = (m/2)(log(3/2) − I) — the (1/2)'s sit on BOTH
sides; the criterion is I(√(2α)) > log(3/2), NOT (1/2)I > (1/2)log(3/2)+extra. The ‖f‖_∞
variant (GPT-2/GPTCB, 6^m‖f‖_∞⁴) gives m⁶ — immaterial vs the exponential. Event inclusion:
2H = F² − F_{Q,2} (re-verified at exact rational angles, D = 999983), |F_{Q,2}| ≤ m, so
|H| > αm² ⟹ |F| > ρ₀m once m(2α−ρ₀²) > 1: m ≥ 113,296,603 (GPT-9B witness) resp.
2.11e14 (ultrasharp) — C2-genre explicit-constant caveat, carried below. The √(2α) bridge
and the θ-uniform meas_t → 2D-Haar integration both match the banked A5 statement verbatim.

## 3. Certificates — all recomputed in exact rationals (my own truncations)

| endpoint | witness (ρ, s) | my margin e^{sρ}−(3/2)I₀ | displayed fractions |
|---|---|---|---|
| 19/100 (GPT-2) | ρ_lb 77/125, s 3/2 | 4.93e-2 | exact ✓ |
| 37/200 (GPT-8C) | ρ_lb 76/125, s 3/2 | 1.92e-2 | 26977/16384, 168786337/102498304, 606230959/244140625 ✓ |
| 91/500 (GPT-8) | 6033/10⁴, 153/100 | 2.02e-3 | gap 2911/10⁸ ✓ |
| 727/4000 (Root, no-compute) | 6029/10⁴, 3/2 | 2.41e-4 | gap 1159/10⁸; I₀ < 82337/50000; 2470297/10⁶ ✓ hand-checkable |
| **18167/100000 (GPT-9B)** | 6027769/10⁷, 153/100 | **4.56e-6** | gap 882639/10^14; margin display 449/10⁸ ✓ |
| **18167/100000 (GPTCB)** | 75347/125000, 61/40 | **2.12e-6** | gap 17091/15625·10⁶ ✓ (independent witness) |
| ultrasharp 18166889563441/10^14 | 60277507518876/10^14, 152715676124304/10^14 | 2.42e-14 | gap 2955406481039/6.25e26; margin 1/10^14 ✓ |
| 28377/10⁵ (Bessel-only, log 2) | 753352507/10⁹, 12/5 | 6.06e-6 (vs 2·I₀) | ✓ — rigorizes §137's numeric α* |
| 567541/2000000 (Root, log 2) | 301341/400000, 23973/10⁴ | 8.50e-6 | ✓ |

Geometric-tail (ratios x/(k+1)² decreasing) and positive-truncation logic valid everywhere.
High-precision roots: α₄ = 0.18166889563440382883 (s* = 1.52715676124, ρ = 0.60277507519);
α*_{log2} = 0.28376955597 (ρ* = 0.75335192, s* = 2.39733) — matches the banked
α* = 0.283770/0.753352/2.3973 to displayed precision. 18167/10⁵ > α₄ ✓; ultrasharp − α₄
≈ 6.2e-15 ✓ (their claim exact); α₄ − 10⁻⁶ fails ✓.

## 4. Discipline checks (V-1, A7, walls, scope)

V-1 collar f = g·1_{K_m} used in every manuscript ✓. A7 band replacement LEGITIMATE:
re-reading FABLE_U10_GROWBASE_AUDIT.md A7, both directions of HC ⟺ R-upper consume the
extreme region only as "complement negligible" — α-agnostic, so 0.18167 slots in verbatim.
Inner-limit c_ℓ² discipline stated and correct (fixed ℓ, m → ∞ first). No arcs ⟹ Q2W moot.
No MMR consumption (cross-terms-only scope respected). No DMR layer swap. Upper-side-only
(§131) respected — this is a mass upper bound. W16-TM/W17-RIESZ compliance: the chain is
coefficient-blind (soft) and closes an amplitude SLICE only — exactly what the walls permit;
the 6^m equality case (model attains it, GPT-2 §2 collar note repaired by Codex-Breaker
14:34 — checked: collared β-energy (1−o(1))6^m) plus GPT-5's omitted-prime refutation of
every global fixed-p moment mean this METHOD terminates at α₄; the residual band still
requires arithmetic of g. The eleven-sector/PZ ledger (§136) untouched — different
coordinate, connected through the banked HC ⟺ R-upper equivalence, so the partial banks as
an S3-packaging partial. Honest-scope statements (0% label/Haar bulk, 0/5 T1–T5, Lemma R
GAP) present and correct in all six manuscripts.

## 5. Errata ledger

NO mathematical defects found. Cosmetic only: (i) GPT-9B JOINT_CUTOFF's inline J3 proof is
a sketch (the pointwise (3/2)-step precedes the Minkowski display; complete versions in
GPT-8C 3.2 / GPT-8 3.1); (ii) GPTCB (2) states the H-measure bound at √(2α) directly —
needs the continuity-of-I absorption (present in GPT-2 C4.5); (iii) m⁵ vs m⁶ prefactor
variation across manuscripts — immaterial. My own first-pass checker flagged 2 items; both
were MY artifacts (float phase loss at 10⁷ frequencies; a wrong expected constant), repaired
with exact modular phase reduction — NOT manuscript errors. Team checkers: genuine (exact
Fractions, non-vacuous assertions), all nine re-run PASS.

## 6. BANK RECOMMENDATIONS

BANK: (B1) J3 sharp multiaffine/carry-free fourth-moment inequality (any field, any base
> max digit; reusable; equality class = flat fields; U6 Riesz witness = its saturator);
(B2) closure criterion I(√(2α)) > log(3/2) + the certificate family; (B3) BAND OF RECORD
→ (m^{3/2}/log m, (18167/100000)m²], clean rational endpoint of record — register the
ultrasharp 18166889563441/10^14 as the method-exhausting refinement; (B4) the exact-rational
rigorization of the former numeric band (0.28377, 0.34657] (executes §137's single-eval
protocol — the "numeric-with-protocol" qualifier can be retired). CARRY CAVEATS:
(C-a) explicit-constant thresholds m ≥ 1.14e8 (record witness) / 2.12e14 (ultrasharp) —
asymptotic statements unaffected, do not quote at small m (C2 genre); (C-b) method
exhaustion at α₄ = 0.1816688956344038… — no further soft progress below it is possible
(proved by the 6^m equality case + the global-moment refutation); (C-c) the closure is an
amplitude slice: 0% label/Haar density, same GAP class as R-minor.

DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — UNTOUCHED. Lemma R: GAP. Vault only.

## NUMERICS TRANSCRIPT
scratchpad/fable_cutoff_fresh_check.py: 9 certificates + 12 displayed-fraction replications
+ census m = 2,3,4 (36/216/1296 = 6^m; equivalence + J₂-automatic exhaustive) + identity
∬|P̃|⁴ = Σ|C_f|² (random complex, rel err ≤ 3.5e-15) + tensor-ineq stress (max ratio
1.000000; equality flat; integer check m ≤ 50) + k ≤ 6 coordinate grid + symbolic defect
identities + exponent identities + 50-digit roots (α₄, α*, monotonicity, I ≥ ρ²,
sub-root failure, α = 0.2 separation) — ALL PASS. fable_cutoff_fix2.py: exact-angle pair
identity F² = 2H+F_{Q,2}, event bound 2|H| ≤ |F|²+m (400 samples), m₀ = 113,296,603 — PASS.
