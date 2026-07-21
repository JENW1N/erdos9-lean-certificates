# FABLE_G1R2 — η-axis (I5-η) blind derivation

Family zero-density record b in the normalization  Σ_χ N(σ,T,χ) ≪ X^{b(1−σ)+ε},
X-exponent = b(1−σ). Axis: the pair-ℓ² premise (I5-η)

    R ≪ X^ε ( M²/V²  +  M^{3−η} Q_I / V⁴ ),   Q_I ≤ X^{1+ε}.

σ carried symbolically throughout; σ ∈ (1/2, 25/32); η ∈ (0,1]. All numerics in g1r2_eta.py (exact Fractions).

## Sections
- S1. Block normalization and the detection constraint
- S2. The two premise exponents as functions of effective length p
- S3. Optimizing the detector power (p) — the two σ-branches
- S4. Class-II (I4) non-binding check
- S5. Per-σ function b_blind(σ,η)
- S6. Strip record b*(η), binding σ*(η)
- S7. Thresholds η₀' and the b*=2 point
- S8. Milestones b*(2/3), b*(4/5), b*(13/15)
- S9. Sanity ties (η→0, η=1) and monotonicity table

<!-- sections appended below -->

## S1. Block normalization and the detection constraint

A block is a k-th power of a base detector of length N = X^ν (I2): length M = N^k = X^{p},
value V = M^σ = X^{pσ}, where **p = kν** is the effective-length exponent. Raising to the
k-th power leaves the detected count R unchanged (a value ≥ V iff its k-th power ≥ V^k), so R
is bounded by the premise applied at whichever p we choose.

Detection requires the effective detector to span the family length: X^{p} ≥ X, i.e. **p ≥ 1**.
The base length is capped by the conductor budget (2^j ≥ X^{2/15}, X = qT ⇒ T ≤ X^{13/15}),
so ν ≤ 13/15 < 1 and a genuine power k ≥ 1/ν > 1 is forced; only the product p = kν enters the
exponents, so we optimize over the single continuous knob p ≥ 1.

Q_I = q(1+U) ≤ X^{1+ε} is taken at its family maximum Q_I = X (worst case), giving the sharpest
admissible premise.

## S2. The two premise exponents as functions of p

With M = X^{p}, V = X^{pσ}, Q_I = X the premise I5-η gives two X-exponents:

- term A:  M²/V²            →  a(p,σ)   = 2p(1−σ)                 (increasing in p)
- term B:  M^{3−η}Q_I/V⁴    →  β(p,σ,η) = 1 + p(3−η−4σ)

The sign of the p-coefficient of B is sign(3−η−4σ), i.e. B decreases in p iff σ > (3−η)/4.
The class-II term (I4) is e_II(y) = 1 − 2y(2σ−1), handled in S4.
E(σ,η) = min_{p≥1} max{ a, β, e_II }, and b_blind = E/(1−σ) via X-exponent = b(1−σ).

## S3. Optimizing p — the two σ-branches

**Branch I  (σ ≤ (3−η)/4):**  3−η−4σ ≥ 0, so both a and β increase in p; the constraint
p ≥ 1 binds at p = 1. There
a(1) = 2(1−σ),  β(1) = 1 + (3−η−4σ) = 4−η−4σ, and β−a = (2−η−2σ) > 0 on this range
(since σ < (3−η)/4 < 1−η/2), so β binds:
  E = 4−η−4σ,   **b_eta = (4−η−4σ)/(1−σ)**.

**Branch II  (σ > (3−η)/4):**  β decreases while a increases in p, so the interior optimum
balances a = β:
  2p(1−σ) = 1 + p(3−η−4σ) ⇒ p·(η+2σ−1) = 1 ⇒ p* = 1/(η+2σ−1),
admissible (p* ≥ 1) for σ ≤ 1−η/2, which covers the whole strip σ < 25/32 for the operative η.
Then E = a(p*) = 2(1−σ)/(η+2σ−1), and the (1−σ) cancels:
  **b_eta = 2/(2σ−1+η)**  — numerator σ-independent.

Continuity at σ = (3−η)/4: both give b = 4/(1+η). ✓ (verified in g1r2_eta.py).

## S4. Class-II (I4) non-binding check

e_II(y) = 1 − 2y(2σ−1) is decreasing in y; the cutoff is taken maximal so e_II ≤ E.
Near the binding edge σ→1/2 the factor (2σ−1)→0 forces e_II→1 regardless of y, while the
branch-I X-exponent there is E = β(1) = 2−η > 1 for η < 1. Hence class-II never binds on the
operative (binding) part of the strip, and b_blind is set by the premise terms A/B alone.

## S5. Per-σ function b_blind(σ,η)

The record is the min over routes, the incumbent 30/13 baseline included:

  b_blind(σ,η) = min( 30/13 ,  b_eta(σ,η) ),
  b_eta(σ,η) = (4−η−4σ)/(1−σ)   for σ ∈ (1/2, (3−η)/4],
             = 2/(2σ−1+η)        for σ ∈ [(3−η)/4, 25/32).

b_eta is monotone: on branch I it rises from 4−2η (σ→1/2⁺) to 4/(1+η) at σ=(3−η)/4, then on
branch II falls to 2/(2·25/32−1+η). So the largest value across the strip sits at σ→1/2⁺.
Spot values at η=13/15 (from the script): b_eta(0.55)=60/29, (0.6)=15/8, (0.7)=30/19,
(0.75)=60/41, (25/32)=480/343 — strictly decreasing past the small-σ edge, as claimed.

## S6. Strip record b*(η) and binding σ*(η)

The uniform strip constant is b*(η) = sup_{σ∈(1/2,25/32)} b_blind(σ,η). Because b_eta peaks as
σ→1/2⁺ with value 4−2η (branch I), and 4−2η ≥ 4/(1+η) on (0,1],

  **b*(η) = min( 30/13 , 4 − 2η ),   binding σ*(η) → (1/2)⁺.**

The sup is approached but not attained on the open strip (σ=1/2 excluded); it is nonetheless the
least admissible uniform constant. A 2000-point scan (script) confirms sup_σ b_eta ≈ 4−2η to
4 decimals at every tabulated η.

## S7. Thresholds η₀' and the b*=2 point

b*(η) = 30/13 while 4−2η ≥ 30/13, and equals 4−2η once it drops below. Solving:

- **η₀'** (first strict drop below 30/13):  4−2η = 30/13 ⇒ η₀' = (4 − 30/13)/2 = **11/13** ≈ 0.84615.
  For η ≤ 11/13:  b*(η) = 30/13 (baseline still binding). For η > 11/13: b*(η) = 4−2η < 30/13.
- **b* = 2** point:  4−2η = 2 ⇒ **η = 1** (the premise endpoint).

## S8. Milestones

- b*(2/3):  2/3 < 11/13 ⇒ **30/13**  (≈2.30769)
- b*(4/5):  4/5 = 0.8 < 11/13 ⇒ **30/13**  (≈2.30769)
- b*(13/15): 13/15 > 11/13 ⇒ 4 − 26/15 = **34/15**  (≈2.26667)

## S9. Sanity ties and monotone strip-record table

- η → 0:  b* = min(30/13, 4) = **30/13** — recovers the incumbent baseline. ✓
- η = 1:  b* = 4 − 2 = **2** — endpoint. ✓
- Between, b*(η) = min(30/13, 4−2η) is non-increasing.

| η      | b*(η)   | value   |
|--------|---------|---------|
| 0      | 30/13   | 2.30769 |
| 1/3    | 30/13   | 2.30769 |
| 1/2    | 30/13   | 2.30769 |
| 2/3    | 30/13   | 2.30769 |
| 11/13  | 30/13   | 2.30769 |  ← threshold η₀'
| 4/5    | 30/13   | 2.30769 |
| 13/15  | 34/15   | 2.26667 |
| 9/10   | 11/5    | 2.20000 |
| 12/13  | 28/13   | 2.15385 |
| 1      | 2       | 2.00000 |  ← b*=2 endpoint

All entries reproduced by g1r2_eta.py in exact Fractions.




