# FABLE_U10_GROWBASE_AUDIT — Audit A of U10(a),(c): growing-base lift [77m] + ternary near-peak spine [74m]
(2026-07-21. Auditor window, fail-closed, §94 grading. Sources: FABLE_BATCH3_TRIAGE.md U1–U10;
MATH_NOTES §120–§129. Numerics: scratchpad/u10_bessel_check.py — ALL PASS, transcript reproduced
at bottom. Cross-audit boundaries respected: masked major closure + R-minor = u8, sector ledger = u9,
cross/model closure = u5 — consumed here only as cross-refs, not re-certified.)

## VERDICT SUMMARY
| # | Item | Grade |
|---|------|-------|
| A1 | Exact multinomial moment identity, r < Q = m²+1, θ-uniform | **PROVED** |
| A2 | Pair generator 2H_Q = F_Q² − F_{Q,2}; ‖H_Q‖_{2r} bound; (e⁻¹+o(1))rm | **PROVED** |
| A3 | Fiberwise tail meas{|H_Q| > mλ} ≤ e^{−(2+o(1))λ}, λ→∞, λ = o(m) | **PROVED** |
| A4 | Low closure at λ_m = √m/log m: O_W(m⁴/log²m) + e^{−(2+o(1))√m/log m} | **PROVED** |
| A5 | Bessel-rate LD meas{|F_Q| ≥ ρm} ≤ e^{−(I(ρ)+o(1))m}; extreme closure α > log2/2 | **PROVED**; α* = 0.2838 numeric endpoint **VERIFIED-NUMERICALLY** (pointwise rigorizable, see C5) |
| A6 | Ternary near-peak spine: meas{|H₃| ≥ (1−10⁻⁵)C(m,2)} ≤ 3(m+1)2^{−m}e^{−0.32m}; contribution O_W(m⁶e^{−0.32m}) | **PROVED** (explicit-constant threshold m ≳ 9.5·10⁴, see C2) |
| A7 | Lemma IM ⟺ Lemma-R-upper (and Lemma HC ⟺ R-upper), both directions | **PROVED modulo banked inputs** (D1-C §128, N-normalization; positivity) |

No refutations. No contamination of the audited chain found. Lemma R remains GAP. Dial-irrelevant.

## A1. GROWING-BASE MOMENTS — PROVED
Claim: F_Q(θ,t) = Σ_{a<m} e(2^aθ + Q^a t), Q = m²+1; for every r < Q and EVERY θ:
∫_T |F_Q(θ,t)|^{2r} dt = Σ_{ν₁+…+ν_m = r} (r!/Πν_j!)².
Verification. Expand: pairs of r-tuples (a_i),(b_j); t-integration kills all terms except
Σ_i Q^{a_i} = Σ_j Q^{b_j}. Multiplicity vectors ν, ν′ have entries ≤ r < Q, so both sides are
legal base-Q digit strings; digit uniqueness ⟹ ν = ν′ (multiset equality). θ-uniformity — the
step flagged for care — holds EXACTLY: the surviving θ-phase is e((Σ2^{a_i} − Σ2^{b_j})θ) and
matched multisets force Σ2^{a_i} − Σ2^{b_j} = Σ_a(ν_a − ν′_a)2^a = 0; equivalently each c_a =
e(2^aθ) is unimodular and matched multiplicities produce Π|c_a|^{2ν_a} = 1. No error term. The
count of ordered tuples per ν is the multinomial r!/Πν_j!, squared by independence of the two
sides. Bessel form: I₀(2√z) = Σ_k z^k/(k!)² ⟹ (r!)²[z^r]I₀(2√z)^m = Σ_ν(r!/Πν!)² (coefficient
convolution, checked symbolically and numerically). Bound: (r!/Πν!)² ≤ r!·(r!/Πν!) termwise and
Σ_ν r!/Πν! = m^r ⟹ ≤ r!·m^r. ✓
Numerics: m = 3 (Q = 10): r = 2 → 15, r = 3 → 93; m = 4 (Q = 17): r = 2 → 28, r = 3 → 256;
exact to 1e−8 at θ ∈ {0, 0.37, 0.7182}; Bessel form and r!m^r bound agree. Load-bearing
hypothesis confirmed by counterexample: at base 2 (r ≥ Q regime), m = 3, r = 3 the integral is
99 ≠ 93 — the alias {1,1,1} vs {0,0,2} (2+2+2 = 1+1+4) enters exactly as the carry mechanism
predicts. This is the same aliasing that killed Route I (U1); Q = m²+1 outruns it to all orders
r < Q. ✓

## A2. PAIR GENERATOR — PROVED
2H_Q = F_Q² − F_{Q,2} with F_{Q,2}(θ,t) = Σ_a e(2^{a+1}θ + 2Q^a t): algebraic identity (checked
at 50 random points). F_{Q,2} satisfies the SAME moment identity (2ΣQ^{a_i} = 2ΣQ^{b_j} ⟺
ΣQ^{a_i} = ΣQ^{b_j}), so ‖F_{Q,2}‖_{2r} ≤ (r!)^{1/2r}√m for r < Q. ‖F²‖_{2r} = ‖F‖²_{4r} ≤
((2r)!m^{2r})^{1/2r} = ((2r)!)^{1/2r}m, valid when the order-2r identity applies, i.e. 2r < Q.
Triangle inequality: ‖H_Q‖_{2r} ≤ ½((2r)!)^{1/2r}m + ½(r!)^{1/2r}√m. ✓ (numeric spot check
m = 4, r = 2: ‖H‖₄ = 3.080 ≤ 5.616.) Stirling: ((2r)!)^{1/2r} = (2r/e)(1+O(log r/r)) and the
second term is O(√(rm)) = o(rm) ⟹ ‖H_Q‖_{2r} = (e^{−1}+o(1))rm for r → ∞, rm → ∞, 2r < Q. ✓

## A3. FIBERWISE TAIL — PROVED
Markov at r = ⌊λ⌋: meas{|H_Q| > mλ} ≤ (‖H‖_{2r}/(mλ))^{2r} ≤ ((r/λ)·e^{−1}(1+o(1)))^{2r}
= e^{−2λ+O(log λ)+o(λ)} = e^{−(2+o(1))λ}. Constraints: λ → ∞ (for the o(1) in A2's asymptotic);
2r < Q ⟺ λ ≲ m²/2 — the stated λ = o(m) is comfortably inside, and is anyway the natural
ceiling since sup|H_Q| ≤ C(m,2) < m²/2 makes the event empty for λ ≥ m/2. Rate constant → 2
verified numerically at λ = 10…640. ✓ TRUE exponential rate (not sub-Gaussian-capped) — the
claim's selling point stands: it comes from the factorial-exact moments, unavailable on the
binary torus.

## A4. LOW CLOSURE — PROVED
2^{−m}∬_{|H_Q| ≤ mλ}|P̃|²|H_Q|² ≤ (mλ)²·2^{−m}∬_{T²}|P̃|² = (mλ)²·2^{−m}Σ_x|g(x)|² ≪_W m³λ²
(two-torus Parseval — t-frequencies J_Q(x) = Σx_aQ^a are distinct across x since digits 0/1 < Q;
standing normalization 2^{−m}Σ|g|² ≪_W m). At λ_m = √m/log m: ≪_W m⁴/log²m, i.e. the region
|H_Q| ≤ m^{3/2}/log m closes; exceptional measure ≤ e^{−(2+o(1))√m/log m} by A3 (λ_m → ∞,
λ_m = o(m) ✓). Matches U10(a)(ii) exactly. ✓ (c_ℓ-discipline note: see C6.)

## A5. BESSEL-RATE LARGE DEVIATIONS + EXTREME CLOSURE — PROVED (α > log2/2); α* NUMERIC
(6.3)–(6.4) chain verified: I₀(2√z)^m has NONNEGATIVE Taylor coefficients (positive-coefficient
series closed under products), so for every y > 0: [z^r] ≤ y^{−r}I₀(2√y)^m (Cauchy/positivity),
giving ∫_T|F_Q|^{2r}dt ≤ (r!)²y^{−r}I₀(2√y)^m for r < Q, uniformly in θ. Markov at |F| ≥ ρm,
r = ⌊cm⌋, y = s²/4: per-m log-exponent = 2c log(cm) − 2c − 2c log(s/2) − 2c log(ρm) + log I₀(s)
+ o(1); the choice c = ρs/2 collapses the bracket to −1 (logs cancel — verified symbolically),
leaving −ρs + log I₀(s) + o(1); optimizing s: meas ≤ e^{−(I(ρ)+o(1))m}, I(ρ) = sup_s(ρs − log I₀(s)).
r = O(m) ≪ Q ✓. Peak transfer: 2|H| ≤ |F|² + |F_{Q,2}| ≤ |F|² + m ⟹ |H| > αm² ⟹ |F|² > 2αm² − m
⟹ ρ = √(2α) − o(1), absorbed by continuity of I. ✓
Closure condition: sup_t|P̃(θ,t)|² ≤ 2^mΣ|g|² (CS over 2^m terms — verified as flagged) =
4^m·O_W(m); sup|H|² ≤ m⁴/4; so the extreme region contributes 2^{−m}·4^mO_W(m)·(m⁴/4)·
e^{−(I(√2α)+o(1))m} = O_W(2^m m⁵ e^{−I(√2α)m}) → 0 ⟺ I(√(2α)) > log 2. (Prompt's "m⁶
polynomial factors" — I count m⁵; immaterial, polynomial vs exponential.) Elementary bound:
I₀(s) ≤ e^{s²/4} termwise (1/(k!)² ≤ 1/k!; verified on (0,12]) ⟹ I(ρ) ≥ sup_s(ρs − s²/4) = ρ²
⟹ I(√(2α)) ≥ 2α > log 2 for all α > log2/2 ≈ 0.34657 — PROVED unconditionally. Numeric
threshold: solving I(√(2α*)) = log 2 gives **α* = 0.283770** (ρ* = 0.753352, optimal s* = 2.3973)
— matches the claimed ≈ 0.2838. Grade of the band (0.2838, 0.34657]: numeric, but each fixed
α rigorizes by a single truncated-series evaluation of I₀ at one point — demonstrated: α = 0.29
closes via s = 2.5, rate ρs − log I₀(2.5) = 0.71310 > log 2 = 0.69315. See C5.

## A6. TERNARY NEAR-PEAK SPINE [74m] — PROVED (asymptotic; explicit-constant threshold, C2)
Chain verified step by step, ε₀ = 10⁻⁵, S(t) = Σ_{a<m}e(3^a t), z_a = e(3^a t):
1. 2H₃ = S² − S₂ (|S₂| ≤ m) ⟹ |H₃| ≥ (1−ε₀)C(m,2) ⟹ |S|² ≥ (1−ε₀)m(m−1) − m. ✓
2. √(1−x) ≥ 1−x ⟹ η := 1 − |S|/m ≤ ε₀ + 2/m (≤ 2ε₀ for m ≥ 2/ε₀). ✓
3. Alignment: pick unit u with Σ Re(ū z_a) = |S| ⟹ Σ_a|z_a − u|² = 2m − 2|S| ≤ 2ηm;
   |z_{a+1} − z_a|² ≤ 2|z_{a+1} − u|² + 2|z_a − u|² ⟹ Σ_{a≤m−2}|z_{a+1} − z_a|² ≤ 8ηm. ✓
4. |z_{a+1} − z_a| = 2|sin(π·2·3^a t)| (identity, checked at 1000 random points); bad index
   (‖2·3^at‖ > 1/9) contributes > 4sin²(π/9) = 0.46791 > 1/4 — and sin(π/9) = 0.34202 > 1/4
   as the prompt asked. ✓ ⟹ b ≤ 32ηm ≤ 32ε₀m + 64 (< m/1000 for m ≥ 9.5·10⁴; 64ε₀ = 6.4·10⁻⁴
   < 10⁻³ ✓).
5. DIGIT CLAIM verified: {x : ‖2x‖ ≤ 1/9} = [0,1/18] ∪ [4/9,5/9] ∪ [17/18,1) (set identity
   checked by 2·10⁵ samples), and on it the first two ternary digits of x agree: [0,1/18] → (0,0)
   (3x < 1/6 < 1/3); [4/9,5/9) = [0.11₃, 0.12₃) → (1,1); [17/18,1) → (2,2). Sole exception: the
   single point 5/9 = 0.12₃ — measure zero, harmless (C3). Applied to x = {3^at}: good index a ⟹
   ξ_{a+1} = ξ_{a+2} where t = 0.ξ₁ξ₂…(base 3); a = 0..m−2 constrains ξ₁..ξ_m only. ✓
6. Cylinder count: union bound over the C(m−1,b) bad-position sets; digits ξ₁..ξ_m form ≤ b+1
   free runs ⟹ ≤ 3^{b+1} strings per bad set, each a base-3 cylinder of measure 3^{−m} ⟹
   meas ≤ Σ_{b≤B} C(m−1,b)3^{b+1−m}, B = ⌊m/1000⌋. Terms increase in b (ratio 3(m−1−b)/(b+1) ≫ 1)
   ⟹ ≤ 3(B+1)C(m−1,B)3^{B}3^{−m}; C(m−1,B)3^B ≤ (3e(m−1)/B)^B, log ≤ m·ρlog(3e/ρ) at ρ = 10⁻³
   = 0.009006m (verified; the function B log(3e(m−1)/B) is increasing in B up to 3(m−1)). Final:
   meas ≤ 3(m+1)3^{−m}e^{0.00901m} = 3(m+1)2^{−m}e^{−(log3 − log2 − 0.00901)m} =
   3(m+1)2^{−m}e^{−0.39646m} ≤ 3(m+1)2^{−m}e^{−0.32m}. ✓ The prompt's "1/3 − 0.01 > 0.32" step
   in correct form: log(3/2) − 0.00901 = 0.39646 > 0.32, margin 0.076. ✓
7. CONTRIBUTION — the prompt's flagged bookkeeping RESOLVED AS ITS OWN RECOMPUTATION: the naive
   sup|P₃|² ≤ (2^m·O_W(m)) is wrong by a 2^m; correct: sup_t|P₃| ≤ Σ|g| ≤ 2^{m/2}(Σ|g|²)^{1/2}
   = O_W(2^m√m) ⟹ sup|P₃|² = O_W(4^m m) ⟹ 2^{−m}∫_{peak}|P₃|²|H₃|² ≤ 2^{−m}·4^mO_W(m)·m⁴·
   3(m+1)2^{−m}e^{−0.32m} = **O_W(m⁶e^{−0.32m})** — the U10(c) headline "contribution o_W(m⁴),
   deterministic, no prime input" holds a fortiori (it is o(1)). ✓

## A7. LEMMA IM ⟺ LEMMA-R-UPPER (both directions) — PROVED modulo banked inputs
Base identity (one-torus ternary, height-2 carry-freeness — same mechanism as the audited U2
lift; re-verified: Σc_a3^a = 0, |c_a| ≤ 2 ⟹ c ≡ 0 by the top-index inequality 3^k > 3^k − 3):
2^{−m}∫_T|P₃|²|H₃|²dφ = D₂ + (m−2)D₁ + C(m,2)·2^{−m}Σ|g|² EXACTLY, and identically for the
growing-base pair (P̃, H_Q) on T² (t-orthogonality at height 2 < Q). Consumed banked inputs:
|D₁| ≪_W m³polylog (Theorem D1-C, BANKED §128); diagonal ≪_W m³ (normalization). So
TOTAL = D₂ + O_W(m³polylog)  (*).
(⟹) IM (band integral o(c_ℓ²m⁴), iterated limits): D₂ = TOTAL − O_W(m³polylog) = [band] +
[low] + [peak] − O_W(m³polylog) ≤ o(c_ℓ²m⁴) + O_W(m^{7/2}) + O_W(m⁶e^{−0.32m}) ⟹ R-upper. ✓
(low cut for IM: |H₃| ≤ m^{5/4−ε} contributes ≤ m^{5/2−2ε}·O_W(m) = O_W(m^{7/2−2ε}) by the same
Parseval step as A4 — J₃ injective.)
(⟸) R-upper ⟹ IM: the integrand is NONNEGATIVE, so ∫_band ≤ TOTAL = D₂ + O_W(m³polylog) ≤
o(c_ℓ²m⁴). ✓ Both directions; the equivalence is exactly "modulo audited inputs" as the window
stated — honest. The same two-step argument gives **Lemma HC ⟺ R-upper** on the growing-base
side with band (m^{3/2}/log m, αm²], α any constant > log2/2 (or > α* modulo C5), residual
o_W(m⁴/log²m) + o(1) errors. ✓ Consistency of the two localizations: they are the SAME
equivalence class as R-minor/LIFT-HARD/multitorus-L2 (u8/u5 audits' territory) — no circularity:
A7 consumes only D1-C + normalization + this file's A4/A5/A6.

## CAVEAT LEDGER (all minor; none blocks the grades)
- C1 (load-bearing hypothesis): the exact moment identity REQUIRES r < Q (A2/A3/A5 use 2r < Q).
  Confirmed sharp by counterexample (base-2 alias, 99 ≠ 93). All uses have r = O(m) or ⌊λ⌋,
  λ = o(m) ≪ Q = m²+1. ✓ safe.
- C2 (explicit constants, A6): with ε₀ = 10⁻⁵ the chain b ≤ 32ε₀m + 64 ≤ m/1000 needs
  m ≥ 64/(10⁻³ − 32·10⁻⁵) ≈ 9.5·10⁴ (or m ≥ 2/ε₀ = 2·10⁵ via the η ≤ 2ε₀ gloss). Purely a
  constant-bookkeeping threshold in an asymptotic o_W(m⁴) statement; for smaller m adjust
  ε₀/exponent. Recorded so nobody quotes the displayed constants at m = 50.
- C3: digit-equality fails at the single point x = 5/9 (digits (1,2)) — measure zero; the
  cylinder union bound is unaffected.
- C4: A3's constant (2+o(1)) needs λ → ∞; for λ ≥ m/2 the event is empty (sup|H_Q| ≤ C(m,2)).
- C5 (grading fine print): extreme closure is PROVED for α > log2/2 = 0.34657 (elementary
  I₀ ≤ e^{s²/4}). α* = 0.283770 = the exact Bessel-rate threshold, numeric; any fixed
  α > α* + δ is rigorizable by one truncated-series evaluation (shown at α = 0.29, s = 2.5).
  The U10(a) wording ("PROVED for all α > log2/2; numerics: α* ≈ 0.2838") is exactly right.
- C6 (c_ℓ² discipline): A4's O_W(m⁴/log²m) and A6's residual survive c_ℓ⁻² division only in the
  standing iterated-limit sense (fixed ℓ, m → ∞) — identical to every banked closure; the
  exponential closures (A5, A6) survive any division. No new risk class.
- C7 (scope): nothing here touches the masked/binary-torus objects; the growing-base and ternary
  tori are exact carry-free codings. No contamination path from ROUTE-I-ERR (U1) — these
  integrals never equate to the scalar surrogate.

## BANK RECOMMENDATIONS
BANK: A1 identity + Bessel form (any lacunary weight, any Q > max multiplicity — reusable);
A2/A3 (exponential fiberwise tails on carry-free lifts); A5 rate function I(ρ) machinery +
positivity/Cauchy trick; A6 peak theorem + the digit-transition counting template; A7 dual-band
localization (both tori). Wall-name candidate for the residual: the intermediate band
m^{3/2}/log m < |H| ≤ αm² (HC) ≅ m^{5/4−ε} < |H₃| < (1−10⁻⁵)C(m,2) (IM) — same GAP as R-minor.
Lemma R: remains **GAP** (unchanged; this audit certifies the compression, not a closure).

## NUMERICS TRANSCRIPT (u10_bessel_check.py, 2026-07-21 — ALL PASS)
moments m=3/Q=10: r=2→15, r=3→93; m=4/Q=17: r=2→28, r=3→256 (exact, θ-uniform, 3 θ's each);
Bessel form matches; r!m^r majorizes; base-2 r≥Q alias 99≠93; 2H=F²−F_{Q,2} (50 pts);
‖H‖₄ = 3.080 ≤ 5.616; tail rate → 2.0000 (λ=10..640); I₀ ≤ e^{s²/4} on (0,12]; I(ρ) ≥ ρ²;
α* = 0.283770 (ρ* = 0.753352, s* = 2.3973, I = log2 to 1e−6); α=0.29 closes at s=2.5
(0.71310 > 0.69315); sin(π/9)=0.34202 > 1/4; 4sin²=0.46791; ρlog(3e/ρ)=0.009006;
margin 0.39646 > 0.32; 64ε₀ = 6.4·10⁻⁴ < 10⁻³; sublevel-set identity + digit claim (2·10⁵
samples); |z_{a+1}−z_a| identity (10³ pts); final cylinder-vs-bound margin at m=50..1000.
