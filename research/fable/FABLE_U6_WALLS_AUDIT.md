# FABLE_U6_WALLS_AUDIT — AUDIT W (U6(b), the two adversary walls): the THUE–MORSE witness VERIFIED IN FULL (recurrences boundary-exact; |C_m(h)| ≤ 2^{m−1} with the load-bearing auxiliary C_m(1) ≤ 0; per-label discrepancy ≥ (1/32 − o(1))2^m uniform over labels, STRICT and enumerated at m = 10, 12) and the RIESZ-PRODUCT witness VERIFIED IN FULL (product identity; μ̂ bookkeeping via base-4 height-2 kernel-freeness; exact moments Δ/2, 3m/4, (Δ²−m)/8; Chebyshev + Jensen concentration with the digest's ρ⁴/256 conservative — ρ⁴/64 is proved) — BOTH BANK as walls **W16-TM** and **W17-RIESZ**; the joint scope statement (arithmetic input MANDATORY for masked-PP) is CONFIRMED with its exact fence drawn

(2026-07-21, session b3ba2db7, wf U6 walls audit (AUDIT W). Fail-closed. Source material:
FABLE_BATCH3_TRIAGE.md U6(b) (MV-9 vaulted digest; window full texts not on disk; claims
graded against the digest's displays per the §94 discipline — no glued identifications).
Context re-read from disk: MATH_NOTES §120–§124; FABLE_B3_LIFT_AUDIT.md (banked lift audit;
its L3 sub-Gaussian MGF lemma is CITED here, not re-proved). BANKED items NOT re-audited
per mission spec: carry refutation (U1), ternary lift identity (batch3-lift-audit),
cross/model closure + bridge kit (u5-audit). Conventions (P5 setup): bits a = 1..m,
ι_d(x) = 2^{d−1}+1+Σ_{a=1}^m x_a2^a, m = d−2; labels Q = (A,B), A,B disjoint 2-subsets,
|Q_m| = C(m,2)C(m−2,2) = (1+O(1/m))m⁴/4; shift h_Q = Σ_{b∈B}2^b − Σ_{a∈A}2^a; two-exchange
T_Q x = x − 1_A + 1_B on the mask {x_A ≡ 1, x_B ≡ 0}; layers K_m halfwidth √(η₀ m log m),
η₀ ≤ 0.17. Since every ι-difference is 2·(n-difference) with n = Σx_a2^{a−1} ∈ [0, 2^m),
all scalar correlations are taken at the reduced shift k_Q = h_Q/2, 0 < |k_Q| < 2^m (the
ι-offset cancels; 0-based exponents). Script: `u6_tm_check.py` (scratchpad original; vault
copy `FABLE_U6_WALLS_AUDIT_check.py`) — exact integer checks + Nyquist-exact quadrature,
**51/51 PASS**. Grades PROVED / PROVED-numerics / CITED / CONDITIONAL / GAP / REFUTED.
**THE DIAL DOES NOT MOVE in this workflow regardless of findings.** Vault only.)

## §0. VERDICTS UP FRONT

| # | Item | Verdict |
|---|------|---------|
| 1(i) | TM autocorrelation recurrences (finite-window) | **PROVED** — boundary-EXACT (both parity ranges match exactly; no defect term); integer-verified for ALL h at m ≤ 12, sampled at m = 14, 16, 18 |
| 1(ii) | \|C_m(h)\| ≤ 2^{m−1} with auxiliary C_m(1) ≤ 0 | **PROVED** — induction verified; the auxiliary is load-bearing exactly at odd h = 1; C_m(1) = −(2^m − (−1)^m)/3 (closed form, new); bound sharp at h = 2^{m−1}, NEVER attained on exchange shifts |
| 1(iii) | Per-label discrepancy ≥ (1/32 − o(1))2^m, uniform | **PROVED** — full-cube version EXACT per label (≥ 2^{m−5}, strict; enumerated min = (21/512)2^m at m = 10 and 12); layer version uniform with label-independent o(1) = O(m^{−2η₀}) |
| 1(iv) | Normalization 2^{−m}Σt² = 1 | **PROVED** (exact; also Σt = 0 — the witness is mean-zero) |
| 2(i) | Riesz-product identity N^{−1}\|Q_S\|² = Π(1+σ_a cos) | **PROVED** — bare factorization (see flag F2: dissociativity enters at mass/coefficients, not at the identity) |
| 2(ii) | μ_S-moments E F₄ = Δ/2, Var = 3m/4, E G₄ = (Δ²−m)/8 | **PROVED** — exact for every S; coefficient formula μ̂_S = Π(σ_a/2)^{\|ε_a\|} verified with uniqueness via height-2 KERNEL-freeness (flag F3) |
| 2(iii) | Chebyshev: μ_S{\|F₄\| ≤ √m log m} = O_ρ(m^{−1}) | **PROVED** — explicit 12/(ρ²m) for m ≥ m₀(ρ); m₀(1/2) = 4538 (exact arithmetic) |
| 2(iv) | Jensen concentration ≥ (ρ⁴/256)m⁴ − O(m³) on the exceptional set | **PROVED** — with the BETTER constant ρ⁴/64; complement piece is O_ρ(m log⁴m); digest's ρ⁴/256 conservative (one-sided, no defect) |
| 3 | Joint consequence (arithmetic input mandatory) | **CONFIRMED with exact fence** (§3) — including the two lanes the walls do NOT close (frequency-moment routes; hybrid chains) |
| — | Wall entries | **BANK W16-TM and W17-RIESZ** (§4; numeral hygiene flag F4) |

DIAL: b\* = 30/13 at σ = 7/10, c\* = 2/15 — UNMOVED (walls only; literal-bulk closed by this audit: 0%).

## §1. The Thue–Morse witness — every link PROVED

**1.1 Setup and reduction to the integer line.** t(x) = (−1)^{|x|} on Ω_m is the
full-support Walsh character χ_{[m]}; under x ↔ n = Σx_a2^{a−1} it is the ±1 Thue–Morse
sequence t(n) = (−1)^{s₂(n)} on [0, 2^m), with t(2u) = t(u), t(2u+1) = −t(u). Window
autocorrelation: C_m(h) = Σ_{0≤y<2^m−h} t(y)t(y+h), extended evenly (C_m(−h) = C_m(h) —
same pair set). Normalization: 2^{−m}Σt² = 1 EXACTLY and Σ_x t(x) = (1−1)^m = 0 — the
witness is unit-mass and mean-zero (script A1).

**1.2 (i) The recurrences are boundary-EXACT — verified, the finite-range care checks out.**
Split y by parity in the window 0 ≤ y < 2^m − h.
- h = 2k: even y = 2u needs 0 ≤ u < 2^{m−1} − k; odd y = 2u+1 needs 2u+1 < 2^m − 2k, i.e.
  u < 2^{m−1} − k − 1/2, i.e. (u integer) 0 ≤ u ≤ 2^{m−1} − k − 1 — the SAME range. Both
  parities contribute t(u)t(u+k) (signs (+)(+) and (−)(−)), so C_m(2k) = 2C_{m−1}(k) with
  NO boundary defect.
- h = 2k+1: even y = 2u needs u < 2^{m−1} − k − 1/2, i.e. 0 ≤ u < 2^{m−1} − k, contributing
  t(u)·(−t(u+k)) — exactly −C_{m−1}(k); odd y = 2u+1 needs 0 ≤ u < 2^{m−1} − k − 1,
  contributing (−t(u))·t(u+k+1) — exactly −C_{m−1}(k+1) (the window for shift k+1 at level
  m−1 is 0 ≤ u < 2^{m−1} − (k+1): SAME range). So C_m(2k+1) = −C_{m−1}(k) − C_{m−1}(k+1),
  again defect-free, with the convention C_{m−1}(2^{m−1}) := 0 (empty window) covering the
  edge h = 2^m − 1 (cross-check: C_m(2^m−1) = t(0)t(2^m−1) = (−1)^m = −C_{m−1}(2^{m−1}−1) ✓).
Script A2a: EXACT integer equality against the definition for ALL 0 ≤ h < 2^m at every
m ≤ 12; A2b: recurrence-built arrays match the definition on ~127 sampled shifts each at
m = 14, 16, 18 (including 1, 2^{m−1}±1, 2^{m−1}, 2^m−1). PROVED.

**1.3 (ii) The bound, with the auxiliary hypothesis exactly where the digest puts it.**
Claim: |C_m(h)| ≤ 2^{m−1} for 0 < |h| < 2^m. Induction on m (base m = 1: |C_1(1)| = 1 = 2⁰):
- even h = 2k, k > 0: |C_m| = 2|C_{m−1}(k)| ≤ 2·2^{m−2}. Done.
- odd h = 2k+1, k ≥ 1: |C_m| ≤ |C_{m−1}(k)| + |C_{m−1}(k+1)| ≤ 2^{m−2} + 2^{m−2} (the
  k+1 = 2^{m−1} edge contributes 0). Done.
- odd h = 1 (k = 0): the triangle inequality gives 2^{m−1} + 2^{m−2} — TOO BIG. Here and
  only here the auxiliary enters: C_m(1) = −C_{m−1}(0) − C_{m−1}(1) = −2^{m−1} − C_{m−1}(1),
  and C_{m−1}(1) ≤ 0 forces C_m(1) ≥ −2^{m−1}, while C_{m−1}(1) ≥ −2^{m−1} (induction)
  forces C_m(1) ≤ 0 < 2^{m−1}. The interval form self-propagates: if C_{m−1}(1) ∈
  [−2^{m−2}, −2^{m−3}] then C_m(1) = −2^{m−1} − C_{m−1}(1) ∈ [−2^{m−1}+2^{m−3},
  −2^{m−2}] ⊂ [−2^{m−1}, −2^{m−2}]. So the digest's auxiliary "C_m(1) ≤ 0" is the
  load-bearing half, and the re-derivation −2^{m−1} ≤ C_m(1) ≤ −2^{m−2} holds as displayed.
Bonus (new, script A3e): C_m(1) = −(2^m − (−1)^m)/3 exactly (Jacobsthal). Sharpness: the
recurrence telescopes C_m(2^{m−1}) = 2^{m−1}C_1(1) = −2^{m−1} — the bound is ATTAINED, so
no improvement of the constant 1/2 is available in (ii) (script A3a/A3b, m ≤ 18). But the
attaining shift 2^{m−1} is NOT an exchange shift (2^{m−1} = Σ_B 2^{b−1} − Σ_A 2^{a−1} would
force a two-power identity killed by distinctness), and enumeration gives
max_Q C_m(|k_Q|) = (11/32)2^m at m = 10 and m = 12 (script A4e) — the per-label bound is
strictly interior on the exchange family. PROVED.

**1.4 (iii) The main inequality — per-label, uniform, and strict.**
- Boolean side: T_Q preserves |x|, so t(T_Q x) = t(x) and t·(t∘T_Q) ≡ +1 on the mask —
  the Boolean sector at t is PURE POSITIVE MASS, equal to the masked count. Full cube:
  exactly 2^{m−4} per label (script A4b/A4c: full enumeration of every mask point of all
  1260 labels at m = 10 and all 2970 at m = 12 — product +1 everywhere, count exact).
  Central layers: the count is LABEL-INDEPENDENT — pinning four bits shifts the free-weight
  law to 2 + Bin(m−4, 1/2) regardless of positions — and equals
  Σ_{w∈K_m} C(m−4, w−2) = 2^{m−4}(1 − O(m^{−2η₀(1+o(1))})) by Hoeffding at halfwidth
  √(η₀ m log m). So "#central-masked = 2^{m−4}(1−o(1)) uniformly" holds in the strongest
  (label-free) form.
- Scalar side: the J = ∅ Walsh sector at label Q is (1/16)C_m(k_Q) on the full cube, and
  |C_m(k_Q)| ≤ 2^{m−1} by (ii) since k_Q ≠ 0. Layer restriction costs
  |C^K_m − C_m| ≤ 2·#{n: s₂(n) ∉ K_m} ≤ 2^{m+2}m^{−2η₀} = o(2^m), uniformly in the shift —
  the digest's "(1/16)(2^{m−1} + o(2^m))" shape exactly.
- Combination: per label, E_Bool(t)|_Q − (1/16)E_sc(t)|_Q ≥ 2^{m−4} − 2^{m−5} − o(2^m)
  = (1/32 − o(1))2^m, with the o(1) label-independent (η₀ ≤ 0.17 gives O(m^{−0.34})).
  Since the per-label lower bound is POSITIVE and uniform, summing over ANY family
  F_m ⊆ Q_m gives aggregate ≥ (1/32 − o(1))2^m|F_m| — no cancellation across labels can
  rescue a family, which is why cardinality/deletion arguments die (§3). For
  |F_m| ≥ ρ·|Q_m| this is ≥ (ρ/128 − o(1))2^m m⁴: full critical scale at unit field mass.
Numerics (script A4d, exact integers): min_Q [2^{m−4} − (1/16)C_m(|k_Q|)] = (21/512)2^m
≈ 0.0410·2^m at BOTH m = 10 and m = 12 — strictly above 1/32 = 0.03125, attained at
max_Q C = (11/32)2^m. Layer-restricted trend (script A5, η₀ = 0.17): min per-label
discrepancy/2^m = 0.0386, 0.0421, 0.0404, 0.0388 at m = 10, 12, 14, 16 — positive
throughout and consistent with (1/32 − o(1)) + the strictness margin (the non-monotone
wobble is the integer ceil/floor of the layer window; central-masked fraction 0.78–0.93
matches the Hoeffding envelope). PROVED; the digest display is verbatim-faithful.

**1.5 (iv) Normalization.** 2^{−m}Σ_x t(x)² = 1 EXACTLY (±1 field), Σ_x t = 0, sup|t| = 1
(script A1). The witness sits INSIDE every budget the audited chain grants g
(2^{−m}Σ|g|² ≪_W m; and the family {√λ·t: λ ≤ m} scales the discrepancy by λ — mass-budget
arguments cannot recover). PROVED.

## §2. The Riesz-product witness — every link PROVED, one constant improved

**2.1 (i) The product identity is a bare factorization; dissociativity enters one step
later (flag F2).** With c₄(x) = Σ_a x_a 4^{a−1}, f_S(x) = (−1)^{Σ_{a∈S}x_a},
σ_a = −1 for a ∈ S else +1:

    Q_S(θ) = Σ_x f_S(x) e(c₄(x)θ) = Π_a (1 + σ_a e(4^{a−1}θ)),

since both field and phase factor over bits. Hence |Q_S(θ)|² = Π_a|1+σ_ae(4^{a−1}θ)|²
= Π_a(2 + 2σ_a cos(2π4^{a−1}θ)) = 2^m Π_a(1 + σ_a cos(2π4^{a−1}θ)) — the identity holds
POINTWISE with no dissociativity input (script B1: 4 fields × 20 random θ, error < 1e−8).
Dissociativity is what makes μ_S := N^{−1}|Q_S(θ)|²dθ a PROBABILITY measure with computable
Fourier coefficients: expanding Π(1 + σ_a(e₊+e₋)/2) produces frequencies Σε_a4^{a−1},
ε ∈ {−1,0,1}^m, and (a) all 3^m such sums are DISTINCT (height-1 dissociativity; script
B2a enumerates all 3⁸), so ∫ = the ε ≡ 0 term = 1 (mass; script B3 to 1e−10, plus
pointwise nonnegativity); (b) μ̂_S(Σε_a4^{a−1}) = Π_a(σ_a/2)^{|ε_a|} and μ̂_S = 0 off the
height-1 spectrum (script B3: coefficients at 0, 4^j, 4^i±4^j, 4^i+4^j−4^k, and the
non-representable 6, 9 → 0; all to 1e−9). PROVED.

**2.2 The uniqueness mechanism, stated precisely (flag F3).** What the bookkeeping needs
is: two expansion frequencies never alias, i.e. Σε_a4^{a−1} = Σε′_a4^{a−1} with
ε, ε′ ∈ {−1,0,1}^m ⟹ ε = ε′. The difference c = ε − ε′ has |c_a| ≤ 2 and Σc_a4^{a−1} = 0;
base-4 height-2 KERNEL-freeness (largest nonzero index k: 4^{k−1} > 2(4^{k−2}+…+1)
= 2(4^{k−1}−1)/3 — the digest's displayed inequality) forces c ≡ 0. Script B2b enumerates
all 5⁸ height-2 vectors: exactly ONE maps to 0. Note the digest phrase "height-2
uniqueness" must be read as kernel-freeness/height-1-injectivity, NOT as distinctness of
all height-2 vectors (false: 4·4⁰ = 4¹; the height-4 kernel is nontrivial) — the digest's
own inequality display supports the correct reading; no defect. The base-2 CONTRAST is
scripted (B2c): 389604 of 5⁸ height-2 signed sums collide — the carry catastrophe that
killed Route I, absent in base 4. PROVED.

**2.3 (ii) The three moments — exact, for every S.** Write Δ = m − 2|S| = Σ_aσ_a,
F₄ = Σ_a e(4^{a−1}θ), G₄ = Σ_{a<b} e((4^{a−1}+4^{b−1})θ). Using μ̂_S (each target
frequency has the unique ε shown; heights of differences stay ≤ 2, so §2.2 applies):
- E F₄ = Σ_a μ̂_S(−4^{a−1})* → Σ_a σ_a/2 = **Δ/2** (real).
- E|F₄|² = m + Σ_{a≠b} σ_aσ_b/4 = m + (Δ²−m)/4, hence E|F₄ − Δ/2|² = m + (Δ²−m)/4 − Δ²/4
  = **3m/4** — independent of S and m-linear: the fluctuation of F₄ under μ_S is √m-scale
  even though the MEAN is Δ/2 = Θ(m).
- E G₄ = Σ_{a<b} σ_aσ_b/4 = ((Σσ)² − m)/8 = **(Δ²−m)/8** — the exchange amplitude has a
  Θ(m²) mean under μ_S.
The coefficient bookkeeping Π(σ_a/2)^{|ε_a|} is exactly as the digest displays. Script
B3/B4 verifies all three (plus E|F₄|²) at m = 8 for |S| ∈ {0,1,2,4} to 1e−8, and again
Nyquist-EXACT at m = 10 (grid 2²², degree check 2·(349525+655360) < 2²²) and m = 12
(grid 2²⁵, chunked) for |S| ∈ {0,1,2} — every value matches the formulas to 1e−5 or
better, and Jensen E|G₄|² ≥ |E G₄|² holds in every run (B5a). PROVED.

**2.4 (iii) Chebyshev pushes μ_S onto the exceptional set.** For |Δ| ≥ ρm and m with
√m log m ≤ ρm/4: on {|F₄| ≤ √m log m}, |F₄ − Δ/2| ≥ ρm/2 − ρm/4 = ρm/4, so
μ_S{|F₄| ≤ √m log m} ≤ (3m/4)/(ρm/4)² = **12/(ρ²m)** = O_ρ(m⁻¹). The threshold-regime
arithmetic is explicit: for ρ = 1/2 the constraint holds for all m ≥ m₀ = 4538 (script
B6 verifies at m₀, 2m₀, 10m₀, 100m₀). The mechanism at accessible m: script B5b checks
the Chebyshev inequality μ_S{|F₄ − Δ/2| ≥ λ·sd} ≤ 1/λ² directly on the grid (measured
0.020 vs bound 0.25 at λ = 2 — the tail is in fact far lighter), and B5 prints the
crossover: at m = 12, S = ∅, μ_S{|F₄| > 2√m} = 0.41 while Leb{|F₄| > 2√m} = 0.015
(ratio 27.3, hard-asserted B5c). PROVED (asymptotic statement with explicit constants;
finite-m mechanism verified).

**2.5 (iv) Jensen concentrates the exchange mass on the exceptional set — with a better
constant than displayed (flag F1).** The witness's exchange mass is
2^{−m}∫|Q_S|²|G₄|²dθ = E_{μ_S}|G₄|². Chain (each link scripted):
- Jensen: E|G₄|² ≥ |E G₄|² = ((Δ²−m)/8)² ≥ (ρ²m²−m)²/64 = ρ⁴m⁴/64 − O(ρ²m³) (B5a).
- Complement control: G₄ = (F₄² − F₄⁽²⁾)/2 with F₄⁽²⁾ = Σ_a e(2·4^{a−1}θ), |F₄⁽²⁾| ≤ m
  (identity verified pointwise, B4a), so |G₄| ≤ (|F₄|² + m)/2 pointwise (B4b). On the
  complement E^c = {|F₄| ≤ √m log m}: |G₄|² ≤ (m log²m + m)²/4, hence
  ∫_{E^c}|G₄|²dμ_S ≤ (m(log²m+1)/2)² · min(1, 12/(ρ²m)) = O_ρ(m log⁴m).
- Therefore ∫_{E}|G₄|²dμ_S ≥ ρ⁴m⁴/64 − O_ρ(m³) — a fortiori ≥ (ρ⁴/256)m⁴ − O(m³) as
  displayed, and ≥ (ρ⁴/256)m⁴ outright for m ≥ m₀′(ρ). The digest's constant is
  CONSERVATIVE by a factor 4 (one-sided; no defect; the banked entry §4 uses ρ⁴/64).
Meanwhile the exceptional set is Lebesgue-TINY: {4^{a−1}} ⊂ {2^j}, so the banked
uniform-in-φ sub-Gaussian MGF lemma (FABLE_B3_LIFT_AUDIT L3, CITED) applies to F₄ and
gives Leb{|F₄| > √(mr)} ≤ 4e^{−r/4}; at r = log²m: Leb(E) ≤ 4m^{−(log m)/4}, faster than
any power. Finite-m contrast (B5, m = 12, S = ∅): 71.8% of E|G₄|² already sits on
{|F₄| > 2√m} of Lebesgue measure 0.015. And the witness family is large: 2^m fields f_S
(mean-zero for S ≠ ∅, unit mass, sup 1), of which 2^{H(ρ̃)m(1+o(1))} satisfy |Δ| ≥ ρm.
PROVED.

## §3. The joint consequence — the exact scope, drawn for prompt design

**3.1 The formal fence (what the walls rule out).** Call an input functional SOFT if its
value on a field f is determined by (any subset of): the L² budget 2^{−m}Σ|f|² (≤ m-scale),
sup|f|, support/layer data, label-family cardinality |F_m|, Lebesgue/Haar measures of
frequency sets defined by |F|-type thresholds, sup bounds on frequency objects over such
sets, and algebraic identity rearrangement (sector/normalization bookkeeping). The
adversary test: **t and every f_S take values on all SOFT functionals equal to or more
favorable than g's** (unit mass ≤ ≪_W m; sup 1; mean zero; full-cube or central-layer
support; the same label families; the same exceptional-set measures). Therefore any
purported closure of the remaining core — masked-PP in ANY of its four proved-equivalent
packagings (Walsh 15-sector aggregate/Lemma E; LIFT-HARD on T²; multitorus L2; masked
minor-arc dispersion), and likewise the surrogate-band lemmas J/HC/H-type — whose every
input is SOFT would apply verbatim to a witness and prove a FALSE statement:
- W16-TM kills, per label family: algebraic renormalization alone, layer-tail arguments,
  L²-only bounds, and cardinality deletion of twist sectors (the aggregate is ≥
  (1/32−o(1))2^m·|F_m| for EVERY family — per-label positivity defeats averaging and
  deletion both).
- W17-RIESZ kills, on the high set: chains of the shape
  ∫_{high}|Q|²|G₄|² ≤ Φ(meas(high), sup, L² mass) — Hölder/CS ladders through measure ×
  sup × mass currencies — since unit-mass witnesses put ≥ (ρ⁴/64 − o(1))m⁴ there while
  Leb(high) ≤ 4m^{−(log m)/4}.
Packaging transfer: both witnesses are fields on Ω_m, so they instantiate in every
packaging; a SOFT closure of any coordinate would evaluate on the witness in that
coordinate and contradict the witness's verified mass. Hence: **the difficulty class of
masked-PP is PROVEN-arithmetic** — the digest's headline is CONFIRMED. Any future mission
prompt for the core MUST name its arithmetic consumption point up front; a prompt whose
tool list is all-SOFT is pre-refuted by W16/W17.

**3.2 What the walls do NOT rule out (the open exits — these matter as much).**
1. **Arithmetic of g = ν − β**: major-arc cancellation (the primorial mechanism, U3a);
   dispersion/bilinear (Vaughan type I/II) estimates over shifts with prime support;
   digital-prime estimates (Mauduit–Rivat genre: primes against Walsh/digit functions —
   EXACTLY the twist sectors' shape, and both witnesses ARE Walsh characters, t = χ_{[m]},
   f_S = χ_S: the walls say "you must beat the Walsh spectrum with prime input", which is
   the M-R strike-spec direction already identified in §122); positivity/companion
   structure special to ν (QF-floor, sieve majorants). None of these are SOFT — all
   distinguish g from every witness.
2. **Frequency-moment routes**: ∫|Q|^{2r}, r ≥ 2, is NOT a SOFT functional, and the
   witnesses do not fence it (2^{−m}∫|Q_S|⁴ = 2^m(3/2)^m — exponentially HUGE — while g's
   fourth moment is polynomially-bounded-per-scale additive energy of primes; a
   moment-consuming chain is not pre-refuted by W16/W17). It is instead obstructed
   SEPARATELY: the Green–Tao-restriction wall (U5(d), fixed p > 2 divergence) blocks the
   known chains. Flag for prompt design: moment routes are a possible-but-independently-
   walled lane, not a W16/W17 casualty.
3. **Hybrid chains**: SOFT steps consumed AFTER or AROUND an arithmetic input are legal
   and precedented (HBP peak sector = Heath-Brown–Puchta prime-exponential input + Vaughan
   + measure bookkeeping, banked in U6(c); the D₁-bootstrap = banked sieve closure recycled
   as a weighted moment + soft thresholding). The walls fence COMPLETE soft closures, not
   soft lemmas inside arithmetic-consuming assemblies.
4. **W-structure exploitation**: the witnesses are digital and blind to multiplicative
   congruences; arguments consuming (ι, W)-structure at growing W (the constant-matching/
   absorption mechanism) in a way that fails for digital fields are unfenced.

**3.3 Honest limits of the walls themselves.** (a) They are asymptotic: the per-label TM
bound is exact at every m (min = (21/512)2^m at m = 10, 12), but the Riesz threshold
regime opens at m₀(ρ) (4538 for ρ = 1/2) — irrelevant for the campaign's m → ∞ statements,
stated for hygiene. (b) They do NOT prove masked-PP is Goldbach-hard; they prove the
LOWER bound side of the method landscape (soft methods insufficient), consistent with
§123's honest status (family-averaged upper asymptotic with 1/16-density masks — the gap
to provable technology is the strike-spec's map, unchanged here). (c) They close 0% of
the literal bulk. Walls only.

## §4. Wall entries (house style) — BANK

**Numeral hygiene (flag F4):** last disk-pinned wall numeral is W12/AB
(FABLE_B1_WALLS_AUDIT §1.5); W13 = CARRY is the U1 candidate name; W14/W15 are understood
reserved for the U5(d) refutation pair (Green–Tao restriction; dyadic q-cancellation)
under the u5-audit in flight. W16/W17 as assigned by the orchestrator's task. If the
u5-audit lands with different numerals, renumber HERE before ledger insertion (cf. the
AUDIT_G5F D20-collision lesson); the content below is numeral-independent.

> **W16-TM (the Thue–Morse sector wall — Walsh side).** Let t(x) = (−1)^{|x|} on Ω_m
> (= χ_{[m]}, the full Walsh character): 2^{−m}Σt² = 1 exactly, Σt = 0, sup|t| = 1. For
> EVERY label Q = (A,B) ∈ Q_m: (a) two-exchanges preserve |x|, so t·(t∘T_Q) ≡ +1 on the
> mask and the Boolean sector at Q equals the masked count — full cube exactly 2^{m−4};
> central layers (halfwidth √(η₀ m log m)) the label-INDEPENDENT count
> 2^{m−4}(1 − O(m^{−2η₀(1+o(1))})); (b) the scalar (J = ∅) sector is (1/16)C_m(k_Q) with
> |C_m(k)| ≤ 2^{m−1} for all k ≠ 0 [proof: parity recurrences C_m(2k) = 2C_{m−1}(k),
> C_m(2k+1) = −C_{m−1}(k) − C_{m−1}(k+1), boundary-exact, + induction with auxiliary
> −2^{m−1} ≤ C_m(1) ≤ −2^{m−2}; sharp at k = 2^{m−1}, never an exchange shift]; hence
> (c) the 15-twist-sector aggregate at Q is ≥ 2^{m−5} − o(2^m) = (1/32 − o(1))2^m,
> POSITIVE and UNIFORM per label, so for every family F_m ⊆ Q_m the aggregate is
> ≥ (1/32 − o(1))2^m|F_m| — critical scale at unit field mass. **Fence:** kills any proof
> of Lemma E / the sector packaging of masked-PP consuming only SOFT inputs (§3.1: L²
> budget, sup, layer support, label cardinality, measure data, identity rearrangement) —
> all satisfied by t while the conclusion fails. **Open exits:** arithmetic inputs
> distinguishing g from Walsh characters (major-arc cancellation of ν−β, M-R digital-prime
> estimates, prime-support dispersion, companion positivity); frequency-moment routes
> (unfenced here; separately GT-walled). [Batch-3 wave 3, 70m window + AUDIT W; script
> 51/51; per-label min (21/512)2^m enumerated at m = 10, 12.]

> **W17-RIESZ (the exceptional-set concentration wall — lift/base-4 side).** For S ⊆ [m]
> let f_S = (−1)^{Σ_{a∈S}x_a} (unit mass, sup 1, mean-zero for S ≠ ∅) and
> μ_S = 2^{−m}|Q_S(θ)|²dθ, Q_S = Σf_S(x)e(c₄(x)θ). Then μ_S = Π_a(1 + σ_a cos(2π4^{a−1}θ))
> — a Riesz product, probability measure (base-4 height-1 dissociativity), with
> μ̂_S(Σε_a4^{a−1}) = Π_a(σ_a/2)^{|ε_a|} for ε ∈ {−1,0,1}^m (uniqueness by height-2
> kernel-freeness) and μ̂_S = 0 off that spectrum. Exact moments (Δ = m − 2|S|):
> E F₄ = Δ/2, E|F₄ − Δ/2|² = 3m/4 (S-independent), E G₄ = (Δ²−m)/8. For |Δ| ≥ ρm,
> m ≥ m₀(ρ): μ_S{|F₄| ≤ √m log m} ≤ 12/(ρ²m), while Leb{|F₄| > √m log m} ≤ 4m^{−(log m)/4}
> [banked sub-Gaussian, B3_LIFT_AUDIT L3, {4^{a−1}} ⊂ {2^j}]; and the exchange mass
> concentrates on that Lebesgue-tiny set:
> 2^{−m}∫_{|F₄|>√m log m}|Q_S|²|G₄|²dθ ≥ ρ⁴m⁴/64 − O_ρ(m³) [≥ (ρ⁴/256)m⁴, m ≥ m₀′(ρ)]
> — via Jensen + |G₄| ≤ (|F₄|²+m)/2 on the complement. Exponentially many witnesses
> (all S with |Δ| ≥ ρm). **Fence:** kills any closure of the high-|F₄| region (LIFT-HARD/
> J/HC-type, any base-marker coordinate) consuming only SOFT inputs — measure of the high
> set × sup × L² mass cannot see the μ_S-concentration. **Open exits:** as W16 + genuinely
> spectral inputs on Q_g beyond measure/L²/sup (∫|Q|⁴ additive-energy lanes — unfenced by
> the witness, GT-walled separately). [Batch-3 wave 3, 74m window + AUDIT W; script 51/51;
> m = 12 contrast: 71.8% of E|G₄|² on a set of Leb measure 0.015.]

## §5. Fail-closed inventory

- **PROVED this audit** (script-certified, 51/51): both TM recurrences boundary-exact
  (all h, m ≤ 12; sampled m = 14, 16, 18); |C_m(h)| ≤ 2^{m−1} (m ≤ 18) + sharpness at
  2^{m−1} + the C_m(1) recurrence/interval/closed form −(2^m−(−1)^m)/3; mask-invariance
  t·t∘T ≡ +1 and masked count 2^{m−4} (full enumeration, every label, m = 10, 12);
  per-label discrepancy ≥ 2^{m−5} STRICT (min (21/512)2^m, max exchange-shift correlation
  (11/32)2^m); layer-restricted positivity trend m = 10–16; both normalizations;
  the Riesz factorization; height-1 dissociativity (3⁸ distinct) + height-2
  kernel-freeness (unique zero among 5⁸) + base-2 carry contrast (389604 collisions);
  μ̂ bookkeeping incl. spectrum gaps; all three moments exact (m = 8 and Nyquist-exact
  m = 10, 12, every S tested); G₄ = (F₄² − F₄⁽²⁾)/2 and |G₄| ≤ (|F₄|²+m)/2 pointwise;
  Chebyshev mechanism on-grid + m₀(1/2) = 4538; Jensen chain with constant ρ⁴/64;
  Leb-vs-μ_S contrast ratios 20.4/27.3 hard-asserted.
- **CITED (not re-derived):** the sub-Gaussian Lebesgue tail for F₄ (banked
  FABLE_B3_LIFT_AUDIT L3, applied to the subfamily 4^{a−1} = 2^{2a−2}; the in-window
  reverse-martingale alternative proofs of U6(e) remain digest-CITED); the four-packaging
  equivalence of masked-PP (§123, u5-audit's scope); the GT-restriction and
  q-cancellation walls (U5(d), u5-audit's scope); ∫|G₄|⁴ = C(m,2)(3m²−11m+11) (U6(d) —
  NOT consumed here, awaiting its own audit); HBP/Pintz–Ruzsa citations (U6(c), not in
  scope).
- **REFUTED:** nothing.
- **Flags (grade hygiene, no defect):** (F1) digest constant ρ⁴/256 is conservative —
  ρ⁴/64 proved; banked entry uses ρ⁴/64. (F2) the task-prompt's parenthesis attributes
  the product identity to dissociativity; correctly, the identity is bare factorization —
  dissociativity enters at mass-1 and μ̂ bookkeeping. Prompt-level gloss only. (F3)
  "height-2 uniqueness" must be read as KERNEL-freeness at height 2 (distinctness of all
  height-2 vectors is false: 4·4⁰ = 4¹); the digest's own inequality display supports the
  correct reading. (F4) numeral reservation W13–W15 (§4). (F5) Riesz thresholds are
  asymptotic (m₀(ρ) explicit); finite-m mechanism verified, small-Δ finite-m ratios
  reported not asserted.
- **NOT claimed:** any dent (walls only — literal-bulk closed 0%); any constraint on the
  arithmetic exits of §3.2 (explicitly OPEN — they are the designated strike directions);
  any change to the frontier's identity (masked-PP, four packagings — unchanged, now
  hardness-classified); any Goldbach-hardness claim.

Script: `FABLE_U6_WALLS_AUDIT_check.py` (vault copy of scratchpad `u6_tm_check.py`),
51/51 PASS, 175s.

**DIAL: b\* = 30/13 at σ = 7/10, c\* = 2/15 — UNMOVED. NO PUBLISHING — vault only.**
