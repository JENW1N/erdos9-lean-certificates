# FABLE_R1_V2 — exact numerics for the R1 plain-phase correlation theorem

**Task:** V2 (decisive numerics) for the claimed theorem "R1" (MATH_NOTES §73):
for F(X) = (log(1+4X) − 4X)/8 ∈ Z₂[[X]], Q = 2^m, A ≠ A′ odd, d = A′−A = 2^r·δ (δ odd),

  C_{A,A′}(v) = Σ_{x odd mod Q} e_Q( A·F(x) − A′·F(x−v) ),   e_Q(t) = exp(2πit/Q),

claims: (C1) |C| ≤ 2·2^{(m+r)/2} for ALL v; (C2) exact vanishing off-resonance
(s := v₂(v) ≠ r and m − min(r,s) ≥ 4 ⟹ C = 0); (C3) reproduction of the prior
window's shallow-depth table on v₂(v) = r+1; (C4) diagonal spectrum
|C_{A,A}(v)| = Q/2 iff 2^{m−2}|v else 0 (m ≥ 4); (C5) sharpness |C| = Q/2 =
2^{(m+r)/2} at (v = 0, A′ = A + 2^{m−2}).

**Method:** `FABLE_R1_V2_check.py` (this directory; run under numpy 2.5.1,
seed 20260718). F computed by exact integer 2-adic series arithmetic mod
2^{m+6}: c_k = (−1)^{k+1}·2^{2k−3−v₂(k)}·(odd part of k)^{−1} mod 2^M, truncated
where 2k−3−v₂(k) ≥ M. Series validated three ways before use: (i) log addition
law F(x+y+4xy) ≡ F(x)+F(y)−2xy mod 2^M (200 random big-int pairs at M=30);
(ii) F(x) ≡ −x² mod 8; (iii) vectorized table vs independent big-int scalar
evaluation. Correlations: exhaustive part via FFT cross-correlation (validated
against direct summation on random tuples at every m); stratified part by direct
vectorized summation. Exponentials in float64; every claimed-zero value came out
≤ 5.21·10⁻¹¹ in modulus (pure float noise, five orders below the 10⁻⁶ pass
threshold), so all zero/exact-value checks are unambiguous.

## VERDICT: NO COUNTEREXAMPLE. All five claim families confirmed, zero violations.

Total correlation values checked: 4,764,435 (of which 3,954,683 claimed-zero,
800,605 resonant s = r, 2,832 shallow-depth exact-value entries).

## (1) Exhaustive m = 3..8

Every ordered pair of odd A ≠ A′ mod 2^m (21,588 pairs total), every v mod 2^m.

| m | pairs | values checked | max \|C\|/2^{(m+r)/2} (all v) | max (resonant s=r) | violations |
|---|-------|----------------|-------------------------------|--------------------|------------|
| 3 | 12    | 96             | 1.000000                      | 1.000000           | 0 |
| 4 | 56    | 896            | 1.414214                      | 1.000000           | 0 |
| 5 | 240   | 7,680          | 1.414214                      | 1.414214           | 0 |
| 6 | 992   | 63,488         | 1.414214                      | 1.414214           | 0 |
| 7 | 4,032 | 516,096        | 1.414214                      | 1.414214           | 0 |
| 8 | 16,256| 4,161,536      | 1.414214                      | 1.414214           | 0 |

Per-stratum maxima of |C|/2^{(m+r)/2} at m = 8 (exhaustive; rows r, columns s):
nonzero ONLY at s = r (resonant, value √2) and in the shallow corner
m − min(r,s) ≤ 3 (r ≥ m−3), exactly as the claimed strata dictate:

```
        s=0    s=1    s=2    s=3    s=4    s=5    s=6    s=7    v=0
r=1      0    1.414    0      0      0      0      0      0      0
r=2      0      0    1.414    0      0      0      0      0      0
r=3      0      0      0    1.414    0      0      0      0      0
r=4      0      0      0      0    1.414    0      0      0      0
r=5      0      0      0      0      0      0    1.414  1.414  1.414
r=6      0      0      0      0      0      0    1.000  1.000  1.000
r=7      0      0      0      0      0      0    0.707  0.707  0.707
```

(r=5 rows s≥6 are the depth-3 shallow values 2^{r+2} = √2·2^{(m+r)/2}; r=6,
v=0 is the sharpness configuration, ratio exactly 1; r=7, |C| = Q/2 = 2^r at
depth 1 — all matching the prior table's magnitudes.)

## (2) Stratified m = 10..18

Random pairs at every r ∈ {1,…,m−1} (3 pairs each for m ≤ 14, 2 for m ≥ 15);
for each pair: v = 0, ALL v of depth s ≥ m−3, and random v at every depth
s = 0..m−1 (oversampled near s = r). 14,643 correlation values, direct summation
over 2^{m−1} odd residues each.

| m  | values checked | max ratio (all) | max ratio (s=r) | violations |
|----|----------------|-----------------|-----------------|------------|
| 10 | 984            | 1.414214        | 1.414214        | 0 |
| 11 | 1,202          | 1.414214        | 1.414214        | 0 |
| 12 | 1,452          | 1.414214        | 1.414214        | 0 |
| 13 | 1,690          | 1.414214        | 1.414214        | 0 |
| 14 | 1,981          | 1.414214        | 1.414214        | 0 |
| 15 | 1,514          | 1.414214        | 1.414214        | 0 |
| 16 | 1,709          | 1.414214        | 1.414214        | 0 |
| 17 | 1,938          | 1.414214        | 1.414214        | 0 |
| 18 | 2,173          | 1.414214        | 1.414214        | 0 |

## (3) Prior-window shallow table (v₂(v) = r+1): REPRODUCED, 2,832/2,832

| depth m−r | prediction              | checks | result |
|-----------|-------------------------|--------|--------|
| ≥ 4       | C = 0                   | (inside the 3.95M zero checks) | all 0 |
| 1 (v=0, r=m−1) | C = −2^r           | 275    | exact |
| 2         | C = 2^{r+1} e₄(δ)       | 527    | exact |
| 3         | C = −2^{r+2} e₈(δ−4A′η) | 2,030  | exact, with η = v/2^r |

**Convention footnote (resolved, not a discrepancy):** in the depth-3 entry the
η must be read via v = 2^r·η (R1's own claim-(c) convention), so on the stratum
v₂(v) = r+1 η is EVEN and 4A′η ≡ 0 (mod 8): the entry equals −2^{r+2}e₈(δ),
which is precisely §71's short form. The alternative reading η = v/2^{r+1} (odd)
makes 4A′η ≡ 4 (mod 8), a global sign flip, and fits NONE of the 2,030 measured
values (checked explicitly). So §71's −2^{ρ+2}e₈(δ) and §73's
−2^{ρ+2}e₈(δ−4A′η) are consistent with each other and with ground truth only
under η = v/2^ρ; any future transcription should fix that convention.

## (4) Diagonal spectrum: CONFIRMED

Exhaustive over all odd A and all v for m = 4..8 (inside part (1)), spot checks
at m = 10..18: |C_{A,A}(v)| = Q/2 when 2^{m−2}|v (all four such v), else 0.
Zero exceptions.

## (5) Sharpness: CONFIRMED, and the empirical extremal constant is √2

- v = 0, A′ = A + 2^{m−2} (r = m−2): |C| = Q/2 = 2^{(m+r)/2} exactly — verified
  exhaustively for m = 4..8 (every A) and directly at m = 10..18 (e.g. m = 18:
  |C(0)| = 131072 = Q/2 to 10⁻⁴). θ = 1/2 is therefore optimal, as claimed.
- The GLOBAL empirical maximum of |C|/2^{(m+r)/2} is √2 = 1.414214…, attained
  on the resonant stratum s = r for every m ≥ 5 (e.g. m=8: A=1, A′=19, r=1,
  v=42; m=18: A=152203, A′=111829, r=1, v=173910) and also at the shallow
  depth-3 off-resonance values 2^{r+2} (r = m−3). It never exceeded √2 in any
  of the 4.76M checks. So the claimed constant 2 holds with margin; the true
  sharp constant appears to be √2 (constant-level slack only — the exponent
  (m+r)/2 is exactly attained).

## Consistency with banked facts

- The v₂(v) = r+1 stratum is off-resonance for R1 and reproduces the 5-fold
  verified §71 window table exactly (magnitudes AND phases) — the required
  cross-check passes.
- The corrected diagonal spectrum (§73 T4-resolution) is confirmed; note the
  diagonal has NO stratum with |C| ~ 2^{(m+r)/2}-type decay — consistent with
  R1's mechanism needing δ odd (cross-character unit) in the residual
  δz² + 2bz + 8R.

## Caveats

- Numerics confirm, they do not prove: exhaustive only for m ≤ 8; m = 10..18 is
  sampled (though every r, every depth class, and the full shallow corner were
  covered at every m). The proof skeleton (rung-climbing chart, Taylor control,
  terminal lemma) needs the separate V1/V3 audit for a PROVED banking.
- e_Q sign convention: exp(+2πit/Q); results for the conjugate convention follow
  by conjugation (all magnitude claims unaffected; table phases conjugate).

**Files:** script `FABLE_R1_V2_check.py` (workspace), raw output
`r1_v2_out.txt` (session scratchpad). Runtime ~40 s.
