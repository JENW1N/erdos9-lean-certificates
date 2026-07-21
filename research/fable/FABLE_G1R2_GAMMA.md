# FABLE_G1R2 — γ-axis blind derivation (I5-γ premise)

Normalization: Σ_χ N(σ,T,χ) ≪ X^{b(σ)(1−σ)+ε}; X-exponent E(σ)=b·(1−σ).
Baseline route: b=30/13 at the reference σ=7/10 (E=9/13); ambient b=2 for σ≥25/32.
Axis: γ ∈ (0,1/2] from premise (I5-γ). σ carried symbolic throughout.

## 0. Setup and normalization

Detector length N = X^ν, value V = N^σ, so a block obtained as a k-th power and
collapsed has length-exponent **p** (free ≥ 0: powers extend length, the cutoff
selects it). Interval/family factor enters via Q_I = q(1+U) ≤ X^{1+ε}, hence
Q_I^{1/2} = X^{1/2}. The value-selected detector is split at cutoff Y = X^ℓ:
below ℓ → **class-I** block (large-value/premise), above → **class-II** (I4).

Record exponent, at each σ ∈ (1/2, 25/32):
  E(σ,γ) = min over (p, ℓ, estimate) of max( class-I, class-II ),
then b = E/(1−σ). σ is kept symbolic; γ ∈ (0,1/2] is the premise axis.

## 1. The block estimates as X-exponents

With N=X^ν, V=N^σ, Q_I^{1/2}=X^{1/2}, block length-exponent p, cutoff ℓ:

* **Class-II (I4), general-σ:**  e_II(ℓ) = 1 − 2ℓ(2σ−1).  (decreasing in ℓ; 2σ−1>0)

* **Premise (I5-γ) on the block** R ≪ X^ε(M²/W² + (M Q_I^{1/2}/W²)^{1/γ}) gives
    - A(p) = 2p(1−σ)                          [M²/W², increasing in p]
    - B(p) = ( p(1−2σ) + 1/2 ) / γ            [(·)^{1/γ}, decreasing in p, slope (1−2σ)/γ<0]

* **Classical (I3):** A(p)=2p(1−σ), B₃(p)=1+p(1−2σ); at p=1 both equal 2(1−σ) → the
  ambient **b=2** ceiling. This is the estimate that binds for σ ≥ 25/32.

At the reference σ=7/10 the incumbent baseline route contributes the flat **b=30/13**
(E=9/13). The record is the min over all routes.

## 2. The joint optimization (p, cutoff ℓ, estimate choice)

Minimise max{ A(p), B(p), e_II }. A increases in p; B and e_II decrease. The
optimum sits where the increasing branch A meets the larger decreasing branch.

Identify the block length with the cutoff (p = ℓ at k=1; higher powers only widen
the feasible range and never help term A). Two candidate crossings:

* **A = e_II:** 2ℓ(1−σ) = 1 − 2ℓ(2σ−1) ⟹ 2ℓσ = 1 ⟹ ℓ = 1/(2σ), value (1−σ)/σ.
* **A = B:** 2ℓ(1−σ)γ = ℓ(1−2σ) + 1/2 ⟹ ℓ·D = 1/2, where
      **D(σ,γ) = 2σ − 1 + 2γ(1−σ).**
  So ℓ* = 1/(2D), and A(ℓ*) = 2ℓ*(1−σ) = (1−σ)/D.

Which decreasing branch binds? Evaluate e_II at ℓ*: e_II(ℓ*) = 2(1−σ)γ / D, while
A(ℓ*) = (1−σ)/D. Thus e_II(ℓ*) ≤ A(ℓ*) ⟺ 2γ ≤ 1, i.e. **for all γ ≤ 1/2 the
B-branch (premise) binds** and e_II is slack; γ = 1/2 is the triple point
A = B = e_II. (Verified exactly in the script.) The I3 route independently caps
everything at b = 2 and is the binding route for σ ≥ 25/32.

## 3. Closed form b_blind(σ,γ)

The premise route X-exponent is E_prem = (1−σ)/D, hence

  **b_prem(σ,γ) = 1 / D(σ,γ) = 1 / ( 2σ − 1 + 2γ(1−σ) ).**

Monotonicity: ∂D/∂γ = 2(1−σ) > 0 and ∂D/∂σ = 2(1−γ) > 0, so b_prem strictly
decreases in both γ and σ (better with larger γ, larger σ) — as required.

Per-σ record (min over routes):

  **b_blind(σ,γ) = min( 30/13 , 1/D(σ,γ) )** on (1/2, 25/32),  and b = 2 for σ ≥ 25/32.

Limiting slices (exact):
* γ → 0:  b_prem = 1/(2σ−1)  → at σ=7/10 gives 5/2 (> 30/13, so baseline wins).
* γ = 1/2: b_prem = 1/σ       → at σ=7/10 gives 10/7.

## 4. Strip record b*(γ) and σ*(γ)

Since b_prem decreases in σ, the strip [7/10, 25/32] is governed by its worst
(largest-b) point, the **left endpoint σ = 7/10**. Evaluating there,
D(7/10,γ) = 2/5 + 3γ/5, so b_prem(7/10,γ) = 5/(2+3γ), and

  **b*(γ) = min( 30/13 , 5/(2+3γ) ),  binding at σ*(γ) = 7/10.**

The extent of improvement inside the strip is the crossover σ_c(γ) where
b_prem = 30/13, i.e. D = 13/30:

  **σ_c(γ) = (13/30 + 1 − 2γ)/(2 − 2γ) = (43/30 − 2γ)/(2 − 2γ).**

For σ ≥ σ_c(γ) the premise beats the baseline; σ_c(1/18)=7/10, and σ_c decreases
through the strip as γ grows (σ_c(1/6)=33/50, σ_c(1/2)=13/30 — whole strip beaten).

## 5. Thresholds γ₀' and the b*=2 point

* **γ₀' (record first drops strictly below 30/13):** solve 5/(2+3γ) = 30/13 ⟹
  2+3γ = 13/6 ⟹ 3γ = 1/6 ⟹ **γ₀' = 1/18.** For γ > 1/18, b*(γ) < 30/13 strictly.

* **b* = 2 first reached:** solve 5/(2+3γ) = 2 ⟹ 2+3γ = 5/2 ⟹ **γ = 1/6.**
  For γ ≥ 1/6 the strip record already matches the ambient ceiling at σ=7/10; for
  γ > 1/6 it falls below 2 (e.g. b*(1/4)=20/11, b*(1/2)=10/7).

## 6. Sanity ties (γ→0, γ=1/2) and record table

* **γ → 0 recovers 30/13:** b_prem(7/10,0) = 5/2 > 30/13, so b*(0) = min(30/13, 5/2)
  = **30/13.** ✓ The premise is inert in the limit; the incumbent baseline stands.
* **γ = 1/2 (endpoint):** b_prem(7/10,1/2) = 1/σ|_{7/10} = **10/7** ≈ 1.4286; triple
  point A=B=e_II confirmed exactly. b*(1/2) = 10/7. ✓

### Strip record table  b*(γ) = min(30/13, 5/(2+3γ))

| γ     | b_prem(7/10) | b*(γ)   | ≈      | σ_c(γ)   |
|-------|--------------|---------|--------|----------|
| 0     | 5/2          | 30/13   | 2.3077 | 43/60    |
| 1/18  | 30/13        | 30/13   | 2.3077 | 7/10     |
| 1/12  | 20/9         | 20/9    | 2.2222 | 38/55    |
| 1/9   | 15/7         | 15/7    | 2.1429 | 109/160  |
| 1/6   | 2            | 2       | 2.0000 | 33/50    |
| 1/4   | 20/11        | 20/11   | 1.8182 | 28/45    |
| 1/3   | 5/3          | 5/3     | 1.6667 | 23/40    |
| 1/2   | 10/7         | 10/7    | 1.4286 | 13/30    |

### Per-σ record b_blind(σ,γ) = min(30/13, 1/D)  (σ across, γ down)

σ order: 11/20, 3/5, 13/20, 7/10, 3/4, 25/32
| γ    | 11/20 | 3/5  | 13/20 | 7/10 | 3/4  | 25/32  |
|------|-------|------|-------|------|------|--------|
| 1/18 | 30/13 | 30/13| 30/13 | 30/13| 36/19| 288/169|
| 1/6  | 30/13 | 30/13| 30/13 | 2    | 12/7 | 96/61  |
| 1/3  | 30/13 | 15/7 | 15/8  | 5/3  | 3/2  | 24/17  |
| 1/2  | 20/11 | 5/3  | 20/13 | 10/7 | 4/3  | 32/25  |

### Summary of closed forms
* b_prem(σ,γ) = 1/(2σ−1+2γ(1−σ));  E_prem = (1−σ)/D.
* b*(γ) = min(30/13, 5/(2+3γ)), σ*(γ) = 7/10.
* γ₀' = 1/18 (leaves 30/13); b*=2 at γ = 1/6; b*(1/2) = 10/7.
* Ties: γ→0 → 30/13 (baseline); e_II slack for γ<1/2, triple point at γ=1/2.

Script: /private/tmp/claude-501/-Users-john-arc/b3ba2db7-c59e-4af1-861e-81f8e4888f7c/scratchpad/g1r2_gamma.py
