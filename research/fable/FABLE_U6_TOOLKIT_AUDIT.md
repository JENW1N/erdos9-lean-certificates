# FABLE_U6_TOOLKIT_AUDIT — Audit T: base-4 toolkit + Haar-variance + marker family (2026-07-21)

Audit of FABLE_BATCH3_TRIAGE.md §U6 (windows 96m46/73m24/70m27/76m35/74m53; raw window
transcripts not vaulted — digest-level audit, same protocol as FABLE_B3_LIFT_AUDIT) against
MATH_NOTES §120 (T1 D₁ closure), §121–124, consuming banked B3-L1/L2/L-REC (batch3-lift-audit)
and the u5-audit chain. NOT re-audited (banked): carry refutation, ternary lift identity,
cross/model closure + bridge kit. Fail-closed; grades PROVED/CITED/CONDITIONAL/GAP/REFUTED.
Numeric certificate: scratchpad `u6_g4_moment.py` — **134/134 PASS**.
Conventions: bits a = 1..m; J_B(x) = Σx_aB^a; c₄(x) = Σ_a x_a 4^{a−1}; τ₄(A) = Σ_{a∈A}4^{a−1};
Q₄(θ) = Σ_x g(x)e(c₄(x)θ); G₄(θ) = Σ_{|A|=2}e(τ₄(A)θ); F₄(θ) = Σ_a e(4^{a−1}θ);
base-5 lift: P̃(θ,φ) = Σf(x)e(J₂(x)θ + J₅(x)φ), F̃₅ = Σ_a e(2^aθ+5^aφ), H̃₅ = Σ_a e(2^{a+1}θ+2·5^aφ),
G̃₅ = Σ_{|A|=2}e(S_Aθ+T⁵_Aφ); D₁form = 2^{−m}Σ_{a≠b}Σ_{x_a=1,x_b=0}f(x)f̄(x−e_a+e_b); Q = 2^{−m}Σ|f|².

## VERDICT (top line): BANK all five items, with two honesty notes and one wording fix

1. **Marker family + interchangeability: PROVED.** Heights exactly as the banked b ≥ h+1
   principle predicts (base 4: h ≤ 3; base 5: h ≤ 4); all three coding identities are the
   SAME Boolean identity (verified numerically: identical LHS on identical fields across
   base-3-2D / base-4-1D / base-5-2D). D₁ multiplicity is (m−2) in ALL three (layer-free);
   vs census (m−k−1) = banked B3-L-REC, extends verbatim. **Wording fix U6-T-N1**: base-5 is
   not "needed" for the height-3 D-term — base 4 already closes h = 3 (boundary b = h+1);
   base-5 is margin.
2. **∫|G₄|⁴ = C(m,2)(3m²−11m+11): PROVED exact** (counting re-derived; symbolic m = 2..50;
   direct convolution m = 2..9). Markov meas{|G₄| > m^{7/6}} ≤ 1.5m^{−2/3}: PROVED.
   Hard-core reduction: **PROVED as a reduction** consuming banked §120-T1 + Σ|g|² ≪_W m2^m;
   the remaining high-|G₄| mass is **GAP** (a coordinate of masked-PP, as triaged).
3. **Preimage-grid sampling: PROVED** (key congruence, discrete orthogonality, CS with
   cardinality 2^{m−r}, final bound 2C|𝒜|2^{r−m}Σ|g|² re-derived exactly; consequence chain
   m⁵2^{r−m}, all r ≤ m−(1+ε)log₂m closed; A₀ = {0,1/3,2/3} nesting; grids ⊆ {|F₄| ≥ m−2r}).
4. **Haar-variance identity: PROVED exact** (any even modulus; dyadic display verified).
   Fixed-s closure: CITED/CONDITIONAL (Selberg PNT-APs genre, parallels banked fixed-W
   matching — not re-derived). Lemma DV (uniformity s ≍ m): **GAP**, honestly flagged.
   Leung 2402.07941: CITED (unverified here). Bourgain BARRED: policy flag consistent.
5. **c_ℓ-adapted mechanics: PROVED** at identity level (E₁ = S₁ + mQ, D₁ = (m−2)S₁, and the
   NEW exact D-term identity 2^{−m}∬|P̃|²|H̃₅|² = mQ — the place height 3 is genuinely used);
   E₁ ≪_W m²polylog conditional ONLY on banked T1 (weight-agnostic, B3-L-REC); ρ_{ℓ,m}
   closure arithmetic verified as reconstructed — **caveat U6-T-C1**: the window's literal
   (24)–(25) are not vaulted; this audit certifies the reconstruction, not the display.

## 1. Marker family (base B ≥ 3 at height 2; base 4 at h ≤ 3; base 5 at h ≤ 4)

**Criterion (banked B3-L1, re-verified + extended).** c ∈ [−h,h]^m, Σc_aB^a = 0 ⟹ c ≡ 0
iff B ≥ h+1. Top-index argument: k = max{a: c_a ≠ 0} gives |c_k|B^k ≥ B^k while
|Σ_{a<k}c_aB^a| ≤ hΣ_{a<k}B^a = h(B^k−B)/(B−1) < B^k iff h ≤ B−1. Failure witness at
B ≤ h: c = (−B, 1, 0, ...) (−B·B + B² = 0). Enumerations (T1, exhaustive (2h+1)^m):
(B,h,m) = (3,2,7), (4,2,7), (5,2,6), (4,3,6), (5,3,6), (5,4,5) all trivial-kernel;
(2,2,7), (3,3,6), (4,4,5), (5,5,4) all NONtrivial — the boundary is exactly b = h+1.
- Base-4 height-2 display 2(4^{r−1}−1)/3 < 4^{r−1}: ✓ (integers, r = 1..24; in fact
  2(x−1)/3 < x always — the display is weaker than needed, harmless).
- Base-5 height-3 display 3(5^j−5)/4 < (3/4)5^j < 5^j: ✓ (both index conventions).
- **U6-T-N1 (wording):** the D-term needs h = 3, and base 4 ALREADY closes h = 3
  (3Σ_{a<j}4^a = 4^j − 4 < 4^j, boundary case b = h+1 — verified). "Needed for the D-term"
  should read "used for the D-term (with margin)"; base-5's true headroom is h ≤ 4.
  No consumer is affected: every h = 3 use in U6 is stated in base 5, which is valid.

**Interchangeability (PROVED + numeric).** For any coding ι with trivial height-2 kernel
on [−2,2]^m — (θ,φ)-pairs (J₂,J₃), (J₂,J₅) at height 2, or 1D c₄ — the exchange integral
imposes exactly c = x−y−1_A+1_B ≡ 0, so the sector census of the banked lift audit §1(b)
applies verbatim: **LHS = D₂(f) + (m−2)·D₁form(f) + C(m,2)·Q, with D₂ weight 1, diagonal
C(m,2), D₁ weight m−2 — identical in all three codings.** Certificate T4: on identical
fields (random complex, constant, delta; m = 6,7) the three LHS agree to 1e−9 and equal
the Boolean RHS; f ≡ 1 case in exact integers (m = 6: 50.625 — reproduces the banked
lift-audit value; §94 discipline: the cross-coding identification is tested independently,
not inherited).
Normalization notes: (i) 4^a vs 4^{a−1} is a pure reindexing (θ-side rescale; integrals
over T unchanged); the mod-4^r prefix claims of §3 REQUIRE the 4^{a−1} convention (with
4^a the same statements hold mod 4^{r+1}). (ii) The 1D marker DISCARDS the arithmetic
phase 2^aθ — c₄-frequencies are markers, not the ι(x) frequencies — so minor/major-arc
structure in the true phases lives only in the 2D lifts; the 1D coordinate is the right
tool for exact moments/grids (this section and §2–3). (iii) Gloss (mine, non-load-bearing):
4^{a−1} = 2^{2(a−1)}, so F₄ and Q₄ remain exponential sums over a sub-family of binary
powers — 2-power lacunary technology applies to the marker itself.

**D₁-sector multiplicities reconciled.** "Exact overlap-one" = the |A∩B| = 1 sector: the
shared index s has c_s = 0 automatically (the ±1's cancel), so s ranges over all m−2
spectators with NO occupancy constraint — multiplicity m−2, layer-INDEPENDENT, in all
three codings. The audited census multiplicity m−k−1 (pair-removal kernel: shared slot
must be a common raisable zero) is layer-DEPENDENT. Both consumed safely by §120-T1,
which majorizes per-shift BEFORE weights (banked B3-L-REC — nothing new needed here; the
base-4/5 codings introduce no third normalization).

## 2. The exact G₄ fourth moment + Markov + hard-core reduction

**Counting (PROVED).** By base-4 height-2 kernel-freeness, τ₄(A)+τ₄(B) = τ₄(C)+τ₄(D) ⟺
1_A+1_B = 1_C+1_D (multiset-indicator vectors; coefficient vector ∈ [−2,2]^m). Ordered
pairs (A,B) fall in three classes with decomposition counts N:
- A = B: vector 2·1_A ⟹ C = D = A only, N = 1; class size M = C(m,2).
- |A∩B| = 1 ({a,c},{b,c}): vector e_a+e_b+2e_c ⟹ c ∈ C∩D forced, {a,b} split; N = 2;
  class size m(m−1)(m−2).
- A∩B = ∅: vector 1_{A∪B} ⟹ (C,D) = any ordered 2-2 split of the 4-set, N = C(4,2) = 6;
  class size M·C(m−2,2).
∫|G₄|⁴ = M·1 + m(m−1)(m−2)·2 + M·C(m−2,2)·6 = M[1 + 4(m−2) + 3(m−2)(m−3)]
       = **C(m,2)(3m²−11m+11)**.
Independent arithmetic: 1 + 4m−8 + 3m²−15m+18 = 3m²−11m+11 ✓; the prompt's own reductions
(m(m−1)(m−2)·2 = 4M(m−2); 6C(m−2,2) = 3(m−2)(m−3)) ✓. Certificate T3: direct convolution
count = formula for m = 2..9 (e.g. m = 8: 3220), per-class counts and multiplicities
verified separately, symbolic identity m = 2..50 in exact rationals, class sizes sum to M².
Also ∫|G₄|² = C(m,2) (τ₄ injective on 2-sets — verified). Edge sanity: m = 2 gives 1 ✓.

**Markov (PROVED).** meas{|G₄| > m^{7/6}} ≤ ∫|G₄|⁴/m^{14/3} ≤ 1.5m⁴/m^{14/3} = 1.5m^{−2/3}
(numeric check of the constant at m = 10²..10⁶). Matches the triage display ≪ m^{−2/3}.

**Hard-core reduction (PROVED as a reduction).** The base-4 1D identity (§1) gives
D₂(g) = 2^{−m}∫|Q₄|²|G₄|² − (m−2)·D₁form(g) − C(m,2)·Q_g. Inputs: (i) banked §120-T1 via
B3-L-REC: (m−2)|D₁form| ≪_W m³·polylog; (ii) Σ|g|² ≪_W m2^m (unconditional; established in
the banked lift audit), so C(m,2)Q_g ≪_W m³ and 2^{−m}∫|Q₄|² = Q_g ≪_W m. Low cut: on
{|G₄| ≤ m^{7/6}}, 2^{−m}∫_{low}|Q₄|²|G₄|² ≤ m^{7/3}·Q_g ≪_W m^{10/3} = o(m⁴). Hence
  **D₂(g) = 2^{−m}∫_{{|G₄|>m^{7/6}}}|Q₄|²|G₄|² + O_W(m^{10/3} + m³polylog)**,
exceptional measure ≤ 1.5m^{−2/3}. Threshold note: any T = o(m^{3/2}) closes the low cut;
m^{7/6} additionally makes the high set vanishing-measure. The high-set mass itself: GAP
(= the masked-PP/LIFT-HARD object in base-4 coordinates; no closure claimed, none audited).

## 3. Preimage-grid sampling [74m] — PROVED

**Key congruence (the claim to verify).** c₄(x) mod 4^r = Σ_{a≤r}x_a4^{a−1}: terms a > r
vanish mod 4^r and the head is < 4^r (max Σ_{a≤r}4^{a−1} = (4^r−1)/3), so no wraparound;
the head is injective in the prefix (base-4 digits in {0,1}). Hence
**c₄(x) ≡ c₄(y) mod 4^r ⟺ x, y share the first r binary digits.** Certificate T6:
exhaustive m = 8, r = 2,3 (congruence + prefix injectivity).

**Discrete orthogonality.** For any v: Σ_{j<4^r}|Q₄(j/4^r + v)|² =
Σ_{x,y} g⋀g e((c₄(x)−c₄(y))v)·4^r·1[c₄(x) ≡ c₄(y) mod 4^r]
= 4^r Σ_{ξ∈{0,1}^r}|Σ_{x: prefix ξ} g(x)e(c₄(x)v)|² — finite Parseval mod 4^r + the key
congruence. Verified numerically (m = 8, r = 2,3, random complex g, random v; ≤ 1e−6 rel).

**CS + final bound.** |inner(ξ,v)|² ≤ 2^{m−r}Σ_{x: prefix ξ}|g|² (inner cardinality 2^{m−r}
— the m−r free high bits ✓), so Σ_ξ ≤ 2^{m−r}Σ|g|². For the target set 𝒜 and radius C4^{−m}
(the natural dual scale to frequencies ≍ 4^m), S_{m,r}(𝒜;C) = ∪_{α∈𝒜}∪_j B(θ_{j,α}, C4^{−m}),
θ_{j,α} = (j+α)/4^r: union bound (one-sided, overlaps harmless) + Fubini in u:
∫_{S} |Q₄|² ≤ Σ_α ∫_{|u|≤C4^{−m}} 4^r·2^{m−r}Σ|g|² du = |𝒜|·(2C·4^{−m})·4^r·2^{m−r}·Σ|g|²
= **2C|𝒜|·2^{r−m}·Σ|g|²** (exponent bookkeeping 4^{r−m}2^{m−r} = 2^{r−m} verified in exact
rationals, T6). Matches the displayed bound exactly.

**Consequence chain (PROVED).** With sup|G₄| ≤ C(m,2) ≤ m²/2 and Σ|g|² ≪_W m2^m:
2^{−m}∫_S|Q₄|²|G₄|² ≤ (m⁴/4)·2^{−m}·2C|𝒜|2^{r−m}Σ|g|² ≪_W C|𝒜|·m⁵2^{r−m}. At
r ≤ m−(1+ε)log₂m: m⁵2^{r−m} ≤ m⁵·m^{−(1+ε)} = m^{4−ε} = o(m⁴) — **all depths
r ≤ m−(1+ε)log₂m closed** for fixed finite 𝒜, C (numeric at m = 10³, 10⁶). The last
O(log m) depths are out of reach of this bound (2^{r−m} ≥ 1/poly(m) only helps to m^{4−ε})
— "logarithmic terminal depth" is the honest stopping point, as triaged.

**Fixed points + nesting + high-|F₄| placement (PROVED).** Fix(×4 on T) = {θ: 3θ ∈ ℤ} =
A₀ = {0, 1/3, 2/3}; each α ∈ A₀ satisfies 4α ≡ α, so A₀ ⊆ (×4)^{−1}A₀ and the grids
(×4)^{−r}(A₀) NEST increasingly in r (exact-fraction check r ≤ 3). On a depth-r grid point
θ = (j+α)/4^r, the tail is exact: Σ_{a>r}e(4^{a−1}θ) = Σ_{a>r}e(4^{a−1−r}α) = (m−r)e(α)
(since 4^kα ≡ α), so |F₄(θ)| ≥ (m−r) − r = m−2r. For r ≤ (1/2−ε)m: |F₄| ≥ 2εm — **the
depth-(1/2−ε)m grids sit inside {|F₄| large}**, and (1/2−ε)m ≤ m−(1+ε)log₂m, so the entire
structured spine through half depth (and beyond, to logarithmic terminal depth) is inside
the closed region. Certificate: m = 12, r = 2,3,5 — min over all grid points of |F₄| is
8.32/6.46/2.85 ≥ m−2r = 8/6/2, and the tail modulus is exactly m−r.

## 4. The Haar-variance identity [96m] — identity PROVED; DV honestly GAP

**Identity (PROVED, exact, any even q; dyadic q = 2^s as displayed).** With
A_{q,r}(β) = Σ_{n≡r (q)} c_n e(nβ):
(i) full Parseval: Σ_{b mod q}|P_c(b/q+β)|² = qΣ_{r mod q}|A_{q,r}|²;
(ii) even-b subtraction: even b = 2b′ gives the mod-q/2 grid: (q/2)Σ_{r mod q/2}|A_{q/2,r}|²,
and classes merge as A_{q/2,r} = A_{q,r} + A_{q,r+q/2};
(iii) the |u−v|² identity 2|u|²+2|v|²−|u+v|² = |u−v|²:
Σ_{b odd mod q}|P_c(b/q+β)|² = (q/2)Σ_{r mod q/2}[2|A_{q,r}|²+2|A_{q,r+q/2}|²−|A_{q,r}+A_{q,r+q/2}|²]
= **(q/2)Σ_{r mod q/2}|A_{q,r} − A_{q,r+q/2}|²** — EXACT. For q = 2^s this is the triage
display. Certificate T7: 3 random trials (odd-supported complex coefficients, random β),
plus each intermediate step (i)/(ii) separately, plus the parallelogram lemma. Note: with
odd-supported c_n (our ι(x)), only odd classes are populated, and r ↔ r+2^{s−1} pairs
odd with odd (s ≥ 2) — the pairing is parity-consistent ✓.

**Interpretation.** Spine ⟺ paired-class variance: definitional once (iii) is proved — the
dyadic-spine mass at level s equals the smoothed variance of class differences between
classes differing in bit s−1. Fixed s closable by Selberg: **CITED/CONDITIONAL** (fixed
modulus 2^s, elementary PNT-APs — same genre as the banked fixed-W major-arc matching
(u5-audit); plausible and consistent, NOT re-derived here). Uniformity over s ≍ m =
**Lemma DV: GAP** — the honest open content (large-modulus individual variance); Leung
arXiv:2402.07941 **CITED** (unverified here; the triage's gloss "needs a uniform
prime-tuple conjecture" is consistent with the known large-moduli moment literature).
Bourgain prescribed-digits **BARRED** (L-functions/Siegel) — policy flag consistent with
the campaign's admissibility rules; no math to audit.

## 5. c_ℓ-adapted threshold mechanics [73m] — identities PROVED; closure shape PROVED

**E₁ = S₁ + mQ (PROVED, exact).** E₁ := 2^{−m}∬|P̃|²|F̃₅|²: surviving quadruples satisfy
c = x−y+e_a−e_b ≡ 0 (height 2 ≤ 4, base-5 kernel-free): a = b forces x = y (diagonal mQ);
a ≠ b forces the one-exchange pair — E₁ = S₁ + mQ with S₁ = D₁form (orientation reconciled
by relabeling; verified numerically). Certificate T5 (m = 6,7, random complex f, 1e−9).

**D₁ = (m−2)S₁ on the lift (PROVED).** The |A∩B| = 1 sector of |G̃₅|², §1 census: m−2
spectators, layer-free. (Same statement in all three codings.)

**The D-term and the real use of height 3 (PROVED, new exact identity).** In |P̃|²|H̃₅|²
the coefficient vectors are c = x−y ± 2(e_a−e_b) ∈ [−3,3]^m — height 3, where base 3 has
kernel ((−3,1,0,…)) and base 5 (h ≤ 4) does not. Base-5 kernel-freeness kills every
off-diagonal term (the ±2 entry cannot be cancelled by x−y): **2^{−m}∬|P̃|²|H̃₅|² = mQ
EXACTLY** (certificate T5, m = 6,7; plus the doubling identity G̃₅ = (F̃₅²−H̃₅)/2, 12 random
points each m). This is the audit's cleanest new exact statement: the D-term is
diagonal-only on the base-5 lift.

**E₁ ≪ |D₁|/(m−2) + mQ ≪_W m²polylog (PROVED conditional on banked T1).** E₁ = D₁/(m−2)+mQ
is exact (arithmetic identity from the two displays; verified). |D₁|/(m−2) = |S₁| ≪_W
m²polylog by §120-T1's per-shift majorant × Romanoff order average — T1 majorizes shiftwise
before weights (banked B3-L-REC), so the unweighted S₁ inherits the bound; mQ ≪_W m².

**ρ_{ℓ,m} closure arithmetic ((24)–(25)) — PROVED as reconstructed; caveat U6-T-C1.** The
window file is not vaulted; the reconstruction audited: |G̃₅|² ≤ (|F̃₅|⁴+|H̃₅|²)/2 (from the
doubling identity + (u+v)²/4 ≤ (u²+v²)/2), so on {|F̃₅| ≤ T}, with the weighted moment E₁
and the exact D-term identity:
  2^{−m}∬_{low}|P̃|²|G̃₅|² ≤ ½T²·E₁ + ½·mQ ≤ ½ρ²m²·C*L_W m² + O_W(m²), T = ρm,
and ρ_{ℓ,m} = min(1, c_ℓ/(ℓ√(C*L_W))) gives **low sector ≤ (1/2ℓ²)·c_ℓ²m⁴ + O_W(m²)** —
at the exact c_ℓ² quantile normalization the low sector contributes ≤ 1/(2ℓ²) → 0 in the
double limit (m → ∞ then ℓ → ∞); NO prime minor-arc input (only T1 + L² + exact identities).
High set: meas{|F̃₅| > ρm} ≤ 4e^{−ρ²m/4} per fixed φ (the banked uniform-in-φ sub-Gaussian
tail B3-L3 transfers verbatim to base 5 — the φ-twists e(5^aφ) are unimodular and the
θ-frequencies are the same {2^a}), and ρ²m = c_ℓ²m/(ℓ²C*L_W) → ∞ per fixed ℓ: measure
o_ℓ(1). Certificate T8 verifies the closure arithmetic and the exponent growth.
**Honesty note U6-T-N2**: the sub-Gaussian smallness is late-onset (at sample constants
c_ℓ = 0.1, ℓ = 7, C* = 3, L_W = log²m the exponent crosses 25 only near m ~ 10⁹–10¹²);
the 4th-moment Markov route (∬|F̃₅|⁴ ≤ 2m²−m) gives meas ≤ O_ℓ(L_W²/m²) — polynomial,
effective much earlier (both verified). Either suffices for the o_ℓ(1) claim; neither
closes the high-set MASS (that is the frontier object, untouched).

## 6. Numeric certificate

`/private/tmp/claude-501/-Users-john-arc/b3ba2db7-c59e-4af1-861e-81f8e4888f7c/scratchpad/u6_g4_moment.py`
— **134/134 PASS**: T1 kernel enumerations (b = h+1 boundary, 10 cases); T2 displayed
inequalities (exact integers, both index conventions, base-2 failure, base-4-at-h=3);
T3 fourth moment (direct m = 2..9, classes, symbolic m ≤ 50, injectivity, Markov constants,
hard-core low-cut arithmetic); T4 the three coding identities + interchangeability +
exact f ≡ 1 integers + banked 50.625 cross-check; T5 E₁/S₁/D-term/doubling (m = 6,7);
T6 congruence, orthogonality, CS, exact bound bookkeeping, consequence arithmetic, A₀
nesting (exact fractions), grid |F₄| ≥ m−2r with exact tails; T7 Haar-variance + both
intermediate steps + parallelogram; T8 threshold closure arithmetic + exponent growth +
Markov alternative.

## BANK LIST (adopted)

- **U6-T1** Marker-family table (carry-free heights: base 3 ≤ 2, base 4 ≤ 3, base 5 ≤ 4;
  b = h+1 boundary both directions) + THREE-CODING INTERCHANGEABILITY (identical Boolean
  RHS: D₂ weight 1, D₁ weight m−2 layer-free, diagonal C(m,2)) — PROVED.
  [Fix U6-T-N1: base-5 "needed"→"used (with margin)" for the h = 3 D-term.]
- **U6-T2** ∫|G₄|⁴ = C(m,2)(3m²−11m+11) exact; ∫|G₄|² = C(m,2);
  meas{|G₄| > m^{7/6}} ≤ 1.5m^{−2/3} — PROVED.
- **U6-T3** Hard-core reduction D₂ = 2^{−m}∫_{|G₄|>m^{7/6}}|Q₄|²|G₄|² + O_W(m^{10/3} +
  m³polylog) — PROVED as reduction (consumes §120-T1, B3-L-REC, Σ|g|² ≪_W m2^m).
  High-set mass — GAP (masked-PP coordinate).
- **U6-T4** Preimage-grid sampling: ∫_{S_{m,r}(𝒜;C)}|Q₄|² ≤ 2C|𝒜|2^{r−m}Σ|g|²; depths
  r ≤ m−(1+ε)log₂m closed at m⁵2^{r−m}; A₀-grid nesting; grids ⊆ {|F₄| ≥ m−2r} — PROVED.
- **U6-T5** Dyadic Haar-variance identity (exact; any even q) — PROVED. Fixed-s Selberg
  closure — CITED/CONDITIONAL. Lemma DV (uniformity s ≍ m) — GAP. Leung — CITED.
- **U6-T6** Lift threshold kit: E₁ = S₁ + mQ and 2^{−m}∬|P̃|²|H̃₅|² = mQ (exact, the h = 3
  use); E₁ ≪_W m²polylog (conditional only on banked T1); ρ_{ℓ,m} low-sector ≤ (1/2ℓ²)c_ℓ²m⁴,
  high-set measure o_ℓ(1) — PROVED as reconstructed [caveat U6-T-C1: window (24)–(25) not
  vaulted; honesty note U6-T-N2: sub-Gaussian route late-onset, Markov route effective].

Scope: nothing here moves the dial; literal-bulk label-density closed by this audit: 0;
the frontier (masked-PP in four packagings) is unchanged in identity, narrowed exactly as
§124 records. Vault only.
