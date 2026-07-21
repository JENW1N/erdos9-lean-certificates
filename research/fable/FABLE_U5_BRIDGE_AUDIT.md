# FABLE_U5_BRIDGE_AUDIT — Audit B: the analytic bridge kit (U5(c)+(e), mostly 94m12) (2026-07-21)

Audit of FABLE_BATCH3_TRIAGE.md U5(c) bridge kit + U5(e) surrogate closures, against
MATH_NOTES §117, §120–§123. §94 discipline: window transcripts not on disk, so every claim
is RE-DERIVED here independently and certified numerically. Certificate:
`FABLE_U5_BRIDGE_AUDIT_check.py` (same folder; **59/59 PASS**, ~6 s). Conventions: bits
a = 1..m, ι(x) = 2^{m+1}+1+Σx_a2^a (so J₂(x) = ι(x) − (2^{m+1}+1)), X = 2^d = 4·2^m,
ν = ½(log ι)1_prime (Σ_xν ≈ 2^m, max ν ≤ ½d log2 ≤ m), labels Q_m = ordered disjoint
2-sets (A,B), |Q_m| = C(m,2)C(m−2,2) ≍ m⁴/4, h_{A,B} = S_B−S_A, mask M_{A,B}(x) = 1 iff
x ≡ 1 on A, 0 on B; K_{x,L}(θ) = Σ_{(A,B)∈L}M_{A,B}(x)e(h_{A,B}θ), D_L(θ) = Σ_L e(h_{A,B}θ),
P_K(θ) = Σ_{|x|∈K_m}(weight)e(J₂(x)θ), K_m halfwidth √(η₀ m log m), η₀ ≤ 0.17. The lift +
carry refutation are under the separate batch3-lift-audit — cross-referenced only.

## VERDICT (top line)
- **(1) κ-layer removal: PROVED CONDITIONAL on CITED-DMR only** (F-DMR rider family).
  Exponent bookkeeping CORRECT: κ < 2η₀ valid as stated — because 2η₀ ≤ 0.34 < 1/2.
  Honest exponent: **min(2η₀, 1/2−ε)**; the ½-barrier is the DMR additive error, latent
  at η₀ ≤ 0.17, binding only if η₀ ever exceeded 1/4. Kátai is NOT needed (far range
  closes trivially; audit strengthening).
- **(2) McDiarmid averaged-mask factorization: PROVED, unconditional** — the strongest
  item; all three prompt-flagged subtleties resolve cleanly (no ν-vs-cube independence
  used; layer restriction unbiased; uniformity in θ legitimate). Pointwise-in-x failure
  at θ = 1/3 CONFIRMED at exact m⁴ scale with a new closed form.
- **(3) Narrow dyadic spine (Thm 8.2): PROVED CONDITIONAL on CITED Vaughan + (1)'s DMR.**
  Parameter dance coherent and nonempty; both error exponents re-derived exactly; the
  "half the spine" fraction (1/2−2ε) is real and its cap is the arc condition, not
  Vaughan's range; γ = 0 honest failure re-verified (min exponents 4.32/4.16 > 4).
- **(4) Surrogate low-value closures + D₁-bootstrap consistency: PROVED** (elementary,
  given exact moments; certified). The m^{3/4−ε} threshold is the EXACT ceiling of the
  sup-out route; U4(d)'s weighted-moment route is necessary (not stylistic) past it —
  complementary, consistent, no contradiction.

## 1. κ-layer removal: 2^{−m}Σ_{|x|∉K_m}ν(x) ≪ m^{−κ} for every κ < 2η₀

**Reduction.** sup_θ|P_all−P_K| ≤ Σ_{|x|∉K_m}ν(x) (triangle inequality, ν ≥ 0; the phase
e(J₂θ) = e(−(2^{m+1}+1)θ)·e(ιθ) is unimodular). So the claim is a ν-mass tail bound,
target ≪ 2^m m^{−κ} (note 2^{−m}X = 4; X-normalized and 2^m-normalized statements agree).

**Factor-of-2 conventions (the prompt's flagged check): VERIFIED CORRECT.** DMR Thm 1.1
(Drmota–Mauduit–Rivat, *Primes with an average sum of digits*, Compositio 145 (2009),
base q = 2: μ = 1/2, σ² = (q²−1)/12 = 1/4):
  #{p ≤ x : s(p) = m/2+t} = π(x)/√(2πσ²m)·(e^{−t²/(2σ²m)} + O(m^{−1/2+ε}))
with 2σ²m = m/2, i.e. Gaussian e^{−2t²/m} — variance m/4 exactly as the prompt states.
At the halfwidth T₀ = √(η₀ m log m): e^{−2T₀²/m} = m^{−2η₀} EXACTLY. Tail sum
Σ_{t>T₀}e^{−2t²/m} = (1+o(1))(m/4T₀)e^{−2T₀²/m} (certificate 1a, ratios 0.87–0.92 rising);
with the density prefactor √(2/πm), the tail PROBABILITY is ≍ m^{−2η₀}/√(4²πη₀ log m) —
i.e. m^{−2η₀}·(log m)^{−1/2}, slightly BETTER than every κ < 2η₀ (1b: empirical exponent
0.48 → 0.44 at m = 10⁴..10⁶, converging to 0.34 from above through the log corrections —
exactly the predicted shape). β-side same convention: Hoeffding tail ≤ 2e^{−2T₀²/m} =
2m^{−2η₀} (1c, exact binomial ≤ Hoeffding verified; binomial/Gaussian ratio 1.000). The
claimed κ < 2η₀ has NO factor-of-2 slippage on either side.

**Two-range proof, audited (and tightened).**
- *Moderate range* T₀ < |t| ≤ T₁ := √(5m log m) (SHRUNK from the window's m^{1/2+ρ} —
  see strengthening below): DMR per layer. Gaussian part: as above, Σ ≪ m^{−2η₀}(log m)^{−1/2}
  after the ν-weight ≈ ½m log2 per prime and π(X)·(m log2) ≈ X ≈ 4·2^m cancel to O(1).
- *DMR additive error — the prompt's main question, RESOLVED*: the O(m^{−1/2+ε}) sits
  INSIDE the parenthesis, i.e. it is RELATIVE to the prefactor π(X)/√(2πσ²m) ≍ π(X)m^{−1/2}.
  Per-layer COUNT error = O(π(X)m^{−1+ε}). Over the O(√(m log m)) moderate-range layers,
  with ν-weight ≍ m and π(X) ≍ X/m:  exponent total = (−1+ε) + 1/2 + 1 + (−1) = −1/2+ε
  in units of X (certificate 1d, exact fractions). So the error term is O(Xm^{−1/2+ε'}),
  an m^{−1/2}-saving — NOT O(m^ε) (the naive mis-sum forgets the prefactor). The total is
  therefore ≪ X(m^{−2η₀}(log m)^{−1/2} + m^{−1/2+ε'}), and the claim "every κ < 2η₀"
  is VALID IFF 2η₀ ≤ 1/2−ε': at η₀ ≤ 0.17, 0.34 < 0.49 with margin 0.15 (1e). **Honest
  exponent: min(2η₀, 1/2−ε).** If the campaign ever raises η₀ past 1/4, this item CAPS at
  m^{−1/2+ε} — annotation U5-K1-A1, to carry with the bank entry.
- *Far range* |t| > T₁: **Kátai moments are NOT needed** (audit strengthening). Trivially
  ν ≤ m pointwise and #{x : ||x|−m/2| > T₁} ≤ 2^m·2e^{−2T₁²/m} = 2^m·2m^{−10} (Chernoff
  on the FULL cube — no primality input), so the normalized ν-mass is ≤ 2m^{−9} ≪ m^{−κ}
  (certificate 1f: exact binomial gives 5·10^{−32} at m = 2000 — vastly smaller). This
  removes the m^{1/2+ρ}-uniformity question for DMR entirely: DMR is consumed only for
  |t| ≤ √(5m log m), squarely inside its Gaussian range. The window's Kátai route stays
  valid as a CITED alternative; the banked form should use the trivial far range.

**Grade: PROVED conditional on DMR Thm 1.1 alone (CITED; F-DMR rider family — ledger
note: F-DMR is now load-bearing for U5-K1 in addition to CB-30/PS).** The β/model-side
removal is unconditional (Hoeffding). Statement of record:
  sup_θ|P_all−P_K| ≪_W X·(m^{−2η₀}(log m)^{−1/2} + m^{−1/2+ε})  (weights ν, β, or g).

## 2. The McDiarmid averaged-mask factorization — PROVED (unconditional)

**Claim.** H_{K,L}(θ) := Σ_{|x|∈K_m}ν(x)e(J₂(x)θ)K_{x,L}(θ) satisfies, for L ⊆ Q_m and
UNIFORMLY in θ:  H_{K,L}(θ) = (1/16)D_L(θ)P_K(θ) + O(Xm^{7/2}√log m).
(Typechecks: subtracting termwise, the error is Σ_x ν(x)e(J₂θ)[K_{x,L}(θ)−(1/16)D_L(θ)];
the argument below bounds the bracket per x, so the same bound holds for any weight with
Σ|w| ≪ X and max|w| ≪ m — in particular ν, β, g. Weight-agnostic, as the spine needs.)

**(a) Exact mask expectation.** A, B disjoint ⟹ the four positions are distinct ⟹
#{x : M_{A,B}(x) = 1} = 2^{m−4} EXACTLY, for every label (certificate 2b: full enumeration,
m = 8, 10, every label). Hence E_cube[K_{x,L}(θ)] = (1/16)D_L(θ) EXACTLY, for every θ and
every L ⊆ Q_m. (Sanity: this is exactly why L must consist of DISJOINT pairs — a label
with |A∩B| = 1 has M ≡ 0 ≠ 1/16·1; Q_m is disjoint-only, consistent with §U1/§117.)

**(b) Lipschitz constants — exact, not just order.** Flipping digit j changes M_{A,B}(x)
only for labels with j ∈ A∪B, and #such = c_j = (m−1)(m−2)(m−3) EXACTLY (certificate 2c,
enumerated m = 8, 10, 12): j ∈ A: (m−1) partners × C(m−2,2) choices of B, doubled for
j ∈ B. So Σ_j c_j² = m[(m−1)(m−2)(m−3)]² ≤ m⁷ ("one digit moves O(m³) monomials" — the
constant is 1). c_j is θ-INDEPENDENT (|e(hθ)| = 1) — this is what makes the final bound
uniform in θ.

**(c) McDiarmid, complex constant, exceptional bookkeeping.** Split K_{x,L} into
real/imaginary parts, each with the same c_j: P(|K_{x,L}(θ)−(1/16)D_L(θ)| ≥ λ) ≤
4exp(−λ²/Σc_j²). At λ = √10·m^{7/2}√log m: exceptional density ≤ 4m^{−10}, i.e.
O(2^m m^{−10}) strings — the prompt's bookkeeping. Their contribution:
≤ 2^m·4m^{−10} · (max ν ≤ m) · (|K_{x,L}|+(1/16)|D_L| ≤ 2|Q_m| ≪ m⁴) = O(2^m m^{−5}),
slack m^{8.5} under the main error (2f). Typical x: |bracket| ≤ λ, and Σ_{|x|∈K}ν ≤ Σν ≈
X/4 ⟹ O(Xm^{7/2}√log m). TOTAL as claimed.

**(d) The three flagged subtleties — all resolve.**
- *ν-weighting bias*: NONE. The concentration statement is used only as a COUNTING bound
  on exceptional strings (uniform measure = cardinality/2^m); the per-x bracket bound is
  deterministic, and the exceptional strings are paid for with max ν ≤ m. No independence
  of primes from the cube is invoked anywhere. ✓ (as the prompt anticipated).
- *Layer-restriction bias*: NONE. The mean (1/16)D_L is the FULL-cube mean, and the
  conclusion is per-x; intersecting the typical set with {|x| ∈ K_m} only shrinks it.
  Consistency cross-check: the layer-conditional per-label mean is hypergeometric,
  = 1/16 − t²/(2m²) + O(1/m) at layer m/2+t, so the conditional mean of K_{x,L} deviates
  by O(m³ log m) inside K_m (|t| ≤ √(η₀ m log m)) — strictly below λ ≍ m^{7/2}√log m. No
  contradiction between full-cube concentration and the layer structure; McDiarmid was the
  right tool and the (1/16) is not biased at the claimed accuracy.
- *Uniformity in θ*: legitimate. The argument runs PER FIXED θ (the exceptional set may
  depend on θ — irrelevant, since the conclusion |H−(1/16)D_LP_K| ≤ CXm^{7/2}√log m is a
  pointwise deterministic bound with θ-independent constants, via θ-independent c_j).

**(e) Pointwise-in-x factorization FAILS at θ = 1/3 — confirmed, with closed form.**
Take x alternating (ones on even positions, m even). Then every selected label has
h_{A,B} ≡ −4 ≡ 2 (mod 3) (2^a ≡ (−1)^a: A ⊆ evens gives Σ_A ≡ +2, B ⊆ odds gives
Σ_B ≡ −2) — certificate 2e verifies K_x classes = (0, 0, C(m/2,2)²) EXACTLY, m = 12..24.
So K_{x,L}(1/3) = ω²C(m/2,2)², ω = e(1/3), while D_L(1/3)/|Q_m| → 1/16 (real; parity
classes of (Σ_A,Σ_B) mod 3 are asymptotically independent with E[e(Σ_A/3)] → 1/4;
numeric 0.0497 at m = 24, drifting to 0.0625 at O(1/m) rate). Exact-arithmetic gap
(ℤ[ω], no floats):  |K_{x,L}(1/3) − (1/16)D_L(1/3)| / m⁴ = 0.0111, 0.0122, 0.0129,
0.0134 at m = 12, 16, 20, 24, converging to the predicted limit (1/64)|ω²−1/16| =
0.01614. **An exact m⁴-scale counterexample — the averaging over x is NOT removable.**
Meanwhile random x at the same θ = 1/3 and at generic θ concentrate at ≤ 0.011 of the
McDiarmid bound (2d, 400 samples, exact ℤ[ω] + float checks) — average vs pointwise
behave exactly as the window claims.

**Grade: PROVED, unconditional.** This is the bridge that survives the carry obstruction:
it never asserts a per-x identity (which (e) kills), only the ν-mass-averaged one.

## 3. Narrow dyadic spine on the true object (Theorem 8.2) — parameter dance VERIFIED

**Setup re-derived.** Spine arcs: centers a/2^r, a odd, r ∈ [εm, (1/2−ε)m], ≍ m^B odd
numerators per r, radius X^{−1}m^{−γ}. Sector measure = (#r ≍ m)·m^B·2X^{−1}m^{−γ}
≍ **m^{B+1−γ}/X** ✓ (as claimed; arcs pairwise disjoint since distinct centers are
≥ 2^{−(1−2ε)m} apart ≫ radius).

**The three-factor mechanism, audited.**
- *Vaughan/Ren power saving (CITED, classical).* On θ = a/2^r+β, |β| ≤ X^{−1}m^{−γ} ≤
  2^{−2r} (see cap below), with q = 2^r ∈ [X^{ε/2}, X^{1/2−ε/2}]:
  |P_all^{(ν)}(θ)| ≪ (Xq^{−1/2}+X^{4/5}+(Xq)^{1/2})log⁴X ≪ X^{1−ε/4}log⁴X (certificate
  3e: max(1−t/2, 4/5, 1/2+t/2) ≤ 1−ε/4 across the whole t-range, all ε < 1/4; the stated
  r-range sits inside the q-range, 3e). The phase detail that makes Vaughan applicable
  verbatim: e(J₂(x)θ) = e(−(2^{m+1}+1)θ)·e(ι(x)θ), a fixed unimodular factor — |P| is a
  genuine prime sum over the dyadic window. Ren-type refinements only improve constants;
  nothing here needs them. Power saving ≫ any m-power.
- *Model side.* P_all^{(β)}: complete geometric sums mod 2W; W odd and a odd give
  ‖2W·a/2^r‖ ≥ 2^{−(r−1)}, so |P^{(β)}| ≪_W q = 2^r ≤ X^{1/2−ε/2} — power-small
  (the radius drift costs a constant: X|β| ≤ m^{−γ}). Matches U3(b)'s "β-bound ≪ q".
- *κ-saving (item 1).* |P_K| ≤ |P_all| + sup|P_K−P_all| ≪ X^{1−ε/4}polylog + Xm^{−κ}
  ≪ Xm^{−κ} on every spine point, for both ν- and g-weights (and the second P-factor).
- *McDiarmid bridge (item 2).* |H_{K,L}(θ)| ≤ (1/16)|D_L(θ)||P_K(θ)| + O(Xm^{7/2}√log m).

**The two error terms re-derived exactly** (2^{−m}-normalized units; 2^{−m}X = 4):
  ∫_spine|H||P| ≤ (1/16)∫|D_L||P_K|² + O(Xm^{7/2}√log m)∫|P_K|
- E1 ≤ m⁴·(Xm^{−κ})²·meas·X^{−1}·O(1) = **m^{B+5−γ−2κ}** ✓ (|D_L| ≤ |Q_m| ≍ m⁴/4 trivially);
- E2 ≤ Xm^{7/2}√log m·(Xm^{−κ})·meas·X^{−1}·O(1) = **m^{B+9/2−γ−κ}√log m** ✓.
Both match the window's display term for term. o(m⁴): E1 < m⁴ ⟺ γ > B+1−2κ; E2 ⟺
γ > B+1/2−κ, STRICT inequalities absorbing the √log m — exactly the stated constraint
set. Certificate 3a: 4000-point random sweep of the full dance (both η₀ = 0.17, 0.10):
constraints ⟹ both exponents < 4, no exceptions.

**Parameter dance coherence + envelope.** γ-range nonempty ⟺ max{B+1−2κ, B+1/2−κ, 0} < 1
⟺ B < 2κ (the B+1/2−κ < 1 constraint is implied for B < 1) — precisely the stated
B/2 < κ. Envelope over κ < 2η₀: **B < 4η₀** ✓ (3b: attainable at B = 4η₀−0.005, empty at
B = 4η₀+0.005). All four constraints in the theorem's list are load-bearing and none is
redundant except as noted.

**"Half the spine" — honest cap identified.** The (1/2−2ε) fraction of the m dyadic
exponents is capped NOT by Vaughan's q-range (which reaches X^{1−}) but by the arc
condition |β| ≤ q^{−2}: X^{−1}m^{−γ} ≤ 2^{−2r} ⟺ 2r ≤ (m+2)+γlog₂m (3d: holds through
r = (1/2−ε)m, fails past m/2+O(log m)). Beyond r = m/2 the arc around a/2^r (a odd =
reduced) contains points with uncontrolled Dirichlet denominators — a genuine barrier,
honestly stated by the window.

**Natural radius honestly out of reach.** γ = 0 gives E1 ≥ m^{5−2·(2η₀)} = m^{4.32} and
E2 ≥ m^{4.16} even at B = 0, κ → 2η₀ = 0.34 (3c) — o(m⁴) at natural radius would need
κ > 1/2, unreachable since κ < 2η₀ ≤ 0.34 (and item 1 caps κ < 1/2 regardless). The
window's honest display "m^{B+5−2κ}, NOT o(m⁴)" is CONFIRMED.

**Grade: PROVED conditional on CITED inputs** — Vaughan (classical) + DMR (via item 1);
the bridge input is PROVED (item 2). What is closed is the SPINE-SECTOR contribution to
the masked integral at radius X^{−1}m^{−γ} — a narrow-radius, first-of-its-kind minor-arc
closure on the true masked object; it does NOT close any label-density of the bulk.

## 4. Surrogate low-value closures + D₁-bootstrap consistency — PROVED

**Exact moments (certificate 4a, collision counts, m = 6..12):** ∫|F|² = m;
∫|F|⁴ = 2m²−m (66/120/190/276 ✓); ∫|G|² = C(m,2) with all S_A distinct ✓. Identity
G = (F²−F(2θ))/2 and the U4(d) inequality |G|² ≤ ½|F|⁴+½|F(2θ)|² verified to 3.6e−12
over 200 random θ (4c) — the scalar φ = 0 fiber of the lift's H̃₂-identity (cross-ref
batch3-lift-audit; not re-audited).

**Threshold arithmetic (4d/4e, exact fractions).** Sup-out route on {|F| ≤ T}:
|G|² ≤ ((T²+m)/2)², contribution ≪ T⁴·(2^{−m}Σ|g|²) ≪_W T⁴m (Σ|g|² ≪_W 2^m m —
Chebyshev, unconditional). T = m^{5/8}: contribution m^{7/2} ✓, complement measure ≤
(2m²−m)/T⁴ = 2m^{−1/2} — i.e. the U5(e) display "measure 1−O(m^{−1/2}), contribution
Xm^{7/2}" is 4TH-MOMENT MARKOV, not sub-Gaussian, and is exactly right. T = m^{3/4−ε}:
contribution m^{4−4ε} ✓, complement ≤ 2m^{−1+4ε} ✓. **Ceiling: 4t+1 < 4 ⟺ t < 3/4
exactly** — the two variants are the natural endpoints of the sup-out route (4e).

**U4(d) bootstrap consistency.** At T = τm the sup-out route gives τ⁴m⁵ — FAILS (4f);
so U4(d)'s replacement of |F|⁴ ≤ T²|F|² plus the D₁-weighted moment
2^{−m}∫|A|²|F|² ≪ (1+B_W)²m² (shape consistent with banked T1: per-shift sieve majorant
× Romanoff order sum over the |F|²-shifts 2^a−2^b, diagonal m·(2^{−m}Σ|g|²) ≪ m²; the
F(2θ)-term's shifts 2(2^a−2^b) are the same Romanoff class ⟹ the "+m³") is NECESSARY,
not stylistic. Leftover measure ≤ ∫|F|⁴/(τm)⁴ ≤ 2/(τ⁴m²) since 2m²−m ≤ 2m² ✓ (4f).
The two closures are complementary — U5(e) is W-clean but capped at T = o(m^{3/4});
U4(d) reaches T = τ_ℓm paying (1+B_W)² at the exact c_ℓ² normalization. CONSISTENT; both
honestly surrogate-side (scalar object), as both digests flag.

**Moment-bound family consistency.** ∫|F|⁶ = 1128/2834/5692 at m = 6/8/10 — under both
8³·3!·m³ and (24m)³ with slack ≥ 500× (4b). Note 8^k k!m^k ≤ (8km)^k for all k ≥ 1
(k! ≤ k^k), so 93m37's bound is the sharper of U5(e)'s pair, and both sharpen batch-3's
r^r r!m^r for large r — a nested family of upper bounds, no conflict.

## 5. Verdict, bank list, annotations

**BANK (adopted, this audit):**
- **U5-K1** κ-layer removal, sup_θ|P_all−P_K| ≪_W X(m^{−2η₀}(log m)^{−1/2}+m^{−1/2+ε}),
  weights ν/β/g — CONDITIONAL on CITED DMR Thm 1.1 (F-DMR rider now load-bearing here);
  far range unconditional (Kátai optional, not needed).
- **U5-BR** averaged-mask factorization H_{K,L} = (1/16)D_LP_K + O(Xm^{7/2}√log m)
  uniformly in θ, weight-agnostic (Σ|w| ≪ X, max|w| ≪ m) — **PROVED, unconditional**;
  companion exact facts: per-label mask count 2^{m−4}; c_j = (m−1)(m−2)(m−3); the θ = 1/3
  pointwise counterexample with limit gap (1/64)|ω²−1/16|·m⁴.
- **U5-SP** narrow dyadic spine closure (Thm 8.2), errors m^{B+5−γ−2κ}+m^{B+9/2−γ−κ}√log m,
  sector measure m^{B+1−γ}/X, valid on the stated open parameter set (nonempty ⟺ B < 2κ,
  envelope B < 4η₀) — CONDITIONAL on CITED Vaughan + U5-K1.
- **U5-LV** low-value closures (m^{5/8}: contribution m^{7/2}, measure defect 2m^{−1/2};
  m^{3/4−ε}: m^{4−4ε}, defect 2m^{−1+4ε}; ceiling t < 3/4 exact) — PROVED; consistent
  with U4(d)'s bootstrap (complementary regimes).

**ANNOTATIONS (carry with bank):**
- **U5-K1-A1**: the κ-range "every κ < 2η₀" is valid iff 2η₀ ≤ 1/2−; honest exponent
  min(2η₀, 1/2−ε). Binding only if η₀ ever exceeds 1/4 (currently η₀ ≤ 0.17, margin 0.15).
  (The layer-η₀ here is unrelated to the dial's η axis — no conversion-gate interaction.)
- **U5-SP-A2**: the half-spine cap is the arc condition 2r ≤ m+O(log m), not Vaughan's
  range; extending past r = m/2 needs new input on uncontrolled Dirichlet denominators.
- **U5-BR-A3**: the bridge requires L ⊆ Q_m (disjoint pairs) — E[M] = 1/16 fails on
  overlapping labels; all current consumers comply.

**Scope/honesty:** nothing here closes any label-density of the true D₂ bulk (0%, as all
windows state); the lift/carry objects were NOT re-audited (separate batch3-lift-audit);
banked T1/T2 consumed as cited only. Nothing touches the dial: b* = 30/13 at σ = 7/10,
c* = 2/15 — UNMOVED. Certificate: `FABLE_U5_BRIDGE_AUDIT_check.py`, 59/59 PASS. Vault only.
