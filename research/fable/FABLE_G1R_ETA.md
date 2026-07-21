# FABLE G1R — η-axis (blind verifier run)

**Status: BLIND.** This derivation consumed only the inputs quoted in the task prompt
(I1)–(I5-η) plus standard mathematics. No FABLE_B1*/G2*/CONVERSION*/BATCH1*/DENT*/DD*
file was read. Script (exact `Fractions`, all claims machine-checked):
`/private/tmp/claude-501/-Users-john-arc/b3ba2db7-c59e-4af1-861e-81f8e4888f7c/scratchpad/g1r_eta.py`

Setting (I1): characters mod q = 2^j, X = qT, conductors 2^j ≥ X^{2/15}; family
zero-count normalization Σ_χ N ≪ X^{b(1−σ)+ε} on the strip σ ∈ (1/2, 25/32);
current record b = 30/13 (at σ = 7/10, X-exponent 9/13).

## 0. The zero-detection game (assembled from the inputs)

At a given σ, zero detection (I2) consumes large-value bounds for detector
polynomials of length N = X^ν, value V = N^σ. With class-II cutoff Y = X^y,
(I4) charges the class-II contribution

  E_II = 1 − (4/5)y   (X-exponent; y a free parameter),

and class-I blocks are detectors of length X^ν with ν ≤ y. A class-I block may
be raised to any integer power k ≥ 1 (I2), giving a block of exponent m = kν,
value X^{mσ}, divisor-bounded coefficients. On any such block the available
per-block count bounds are (writing exponents in X):

- (I3) classical:  E(m) = max( 2m(1−σ), 1 + m(1−2σ) );
- (I5-η) premise (branch-2 form, Q_I ≤ X^{1+ε}):
  E(m) = max( 2m(1−σ), 1 + m(3−η−4σ) ).

Branch 1 (the diagonal M²/V²) is common. Taking the better branch-2 slope,
every block obeys

  E(m) = max( 2m(1−σ), 1 + m·c ),  c = c(σ,η) := min( 1−2σ, 3−η−4σ ).

On σ ∈ (1/2, 25/32): c < 0 always. The premise slope is the better one iff
3−η−4σ < 1−2σ, i.e. **σ > σ_bd(η) := 1 − η/2** (premise activation line).
Since σ < 25/32, the premise matters in-strip only for **η > 7/16**.

Notation: a := |c| = max(2σ−1, 4σ+η−3) > 0,
m\* := 1/(2−2σ−c) (branch crossing point, E(m) minimized at m = m\*),
E\* := E(m\*) = 2(1−σ)m\* = 2(1−σ)/(2−2σ+a).
Note the identity **a·m\* = 1 − E\*** and, in-strip, m\* ≤ 1 and E\* < 1
wherever a > 0 (classical: m\* = 1, E\* = 2(1−σ); premise regime:
m\* = 1/(2σ+η−1), E\* = 2(1−σ)/(2σ+η−1) < 1 for σ > (3−η)/4, which holds
throughout σ ≥ σ_bd).

The adversary presents the worst block ν ∈ (0, y]; we choose k and the
estimate. The total X-exponent at σ is

  E_total(σ,η) = min_{y>0} max( 1 − (4/5)y , S(y) ),
  S(y) := sup_{0<ν≤y} E_best(ν),  E_best(ν) := min_{k≥1} E(kν),

and b(σ,η) = E_total/(1−σ). The record table is min over routes including the
baseline b = 30/13.

## 1. The worst-block envelope S(y): an exact sawtooth

Fix σ, η (so c, a, m\*, E\*). For a block of length exponent ν, the available
powers are m ∈ {ν, 2ν, 3ν, …}. E(m) decreases (slope c < 0) to E\* at m = m\*
and then increases (slope 2(1−σ)). For ν in the window [m\*/(k+1), m\*/k] the
two competitive powers are m = kν (undershoot, branch 2) and m = (k+1)ν
(overshoot, branch 1):

  E_best(ν) = min( 1 + kνc , 2(k+1)ν(1−σ) ),  ν ∈ [m\*/(k+1), m\*/k].

The two expressions cross inside the window at

  **ν_k = m\*/(k + E\*)**, with peak value **E_k = (k+1)E\*/(k + E\*)**,

and at the window ends E_best = E\* (both checks: 1 + c·m\* = E\* via
a·m\* = 1−E\*, and 2(k+1)(1−σ)·m\*/(k+1) = E\*). So E_best is a sawtooth
oscillating between E\* (at ν = m\*/k) and the peaks E_k (at ν_k), with
E_1 > E_2 > … ↓ E\*. For ν > m\*, E_best(ν) = 2ν(1−σ).

Hence S(y) = sup_{ν≤y} E_best is the nondecreasing staircase envelope

- plateau at E_k on y ∈ [ν_k, μ_k], μ_k := m\*(k+1)/(k(k+E\*)) (where the
  overshoot arc of window k−1 re-attains E_k);
- rising arc S(y) = 2ky(1−σ) on y ∈ [μ_k, ν_{k−1}];
- final plateau E_1 for y ∈ [ν_1, 2ν_1], then S(y) = 2y(1−σ) (third arc).

**Peak-corner identity.** Eliminating k from (ν_k, E_k) and using
a·m\* = 1−E\*: E_k = E\*(1 + a·ν_k). All staircase corners lie on the line
E\*(1 + a·y); a "free-offset" adversary model would give exactly that line as
S(y) — an overestimate. The true S(y) sits on or below it, touching at corners.
This distinction matters (§2): the crossing below lands on the true staircase.

## 2. Optimizing y: the crossing rule

The class-II line L(y) = 1 − (4/5)y is strictly decreasing; S is nondecreasing
and continuous; so E_total = the unique crossing value. Where the crossing
lands is governed by the corner test. At a corner,

  L(ν_k) − E_k = [ k(1−E\*) − (4/5)m\* ] / (k+E\*),

so with **κ := (4/5)·m\*/(1−E\*) = 4/(5a)** (by a·m\* = 1−E\*):
L is above the corner iff k ≥ κ. Corners sit at integer k; therefore, setting
**k = max(1, ⌈κ⌉)**:

- **Flat case (κ ≤ 1 ⟺ a ≥ 4/5):** L is still above the last corner
  (ν_1, E_1); the crossing is on the final plateau (the third arc never binds:
  1−E_1 < (8/5)ν_1 reduces to (8/5)m\* > 1−E\*², true since m\* ≥ 16/25
  in-strip). Then E_total = E_1 = 2E\*/(1+E\*) and
  **b = 4/(4(1−σ) + a)** (plateau-1 formula below with k = 1).
- **Staircase case (κ > 1):** crossing lies between corners k and k−1, i.e.
  on plateau E_k or on the rising arc 2ky(1−σ). Crossing on the plateau iff
  L reaches level E_k before the plateau ends: (5/4)(1−E_k) ≤ μ_k, which
  simplifies (again via a·m\* = 1−E\*) to the clean test **a ≤ 4(k+1)/(5k²)**.

Closed form (machine-verified to coincide exactly with the direct game
optimum; script check V1):

  k = max(1, ⌈4/(5a)⌉);
  if a ≤ 4(k+1)/(5k²): **PLATEAU**  E_total = (k+1)E\*/(k+E\*),
    **b(σ,η) = 2(k+1) / ( 2(k+1)(1−σ) + k·a )**;
  else: **RISING**  E_total = 5k(1−σ)/(5k(1−σ)+2),
    **b(σ,η) = 5k / ( 5k(1−σ) + 2 )**  (independent of a).

Both cases are continuous at the sub-band boundary a = 4(k+1)/(5k²) and at
band changes a = 4/(5k); when κ is an integer the crossing passes exactly
through a corner. Within each κ-band the plateau case is the sub-band
a ∈ [4/(5k), 4(k+1)/(5k²)], the rising case a ∈ (4(k+1)/(5k²), 4/(5(k−1))).

## 3. Classical axis (η → 0): the baseline tie

For η → 0 (or σ ≤ σ_bd) we have a = 2σ−1, m\* = 1, E\* = 2(1−σ). Bands:
σ ∈ [1/2 + 2/(5k), 1/2 + 2/(5(k−1))). In particular k = 2 for
σ ∈ [7/10, 9/10), with plateau sub-band σ ≤ 4/5 ⊃ [7/10, 25/32). There

  b_C(σ) = 6/( 6(1−σ) + 2(2σ−1) ) = **3/(2−σ)**  on [7/10, 25/32),

Ingham's family exponent. **b_C(7/10) = 30/13 exactly** — the classical game
reproduces the stated record (sanity tie for η → 0; check V2). Down-strip:
k = 3 on [19/30, 7/10) (plateau 8/(5−2σ) for σ ≤ 61/90, then rising
15/(17−15σ)); k = 4 on [3/5, 19/30) (plateau 5/(3−σ) for σ ≤ 5/8, then rising
10/(11−10σ)); etc., with b_C increasing throughout and
sup over the strip b_C(25/32⁻) = **32/13** ≈ 2.4615.

## 4. Per-σ function b_blind(σ, η)

For η ∈ (0,1] (premise slope active only above σ_bd = 1−η/2; in-strip only
when η > 7/16). With a(σ,η) = max(2σ−1, 4σ+η−3):

**b_blind(σ,η):** with k = max(1, ⌈4/(5a)⌉):
- a ≤ 4(k+1)/(5k²):  b = 2(k+1)/( 2(k+1)(1−σ) + k·a );
- else:              b = 5k/( 5k(1−σ) + 2 ).

Explicitly, in the premise region σ ≥ σ_bd (a = 4σ+η−3):

- **Flat regime** a ≥ 4/5 ⟺ **σ ≥ σ_F(η) := (19−5η)/20** (k = 1):
  **b = 4/(1+η)**, constant in σ — a plateau spanning [σ_F(η), 25/32).
  (In the classical region flat would need σ ≥ 9/10: never in-strip.)
- Below σ_F: staircase bands in σ; κ-band k occupies
  σ ∈ [(3−η)/4 + 1/(5k), (3−η)/4 + 1/(5(k−1))), sub-split at
  σ = (3−η)/4 + (k+1)/(5k²). Corner values (κ = k integer):
  b_corner(k) = 20k(k+1)/( 5k(k+1)(1+η) + 4(k−1) ), which equals 4/(1+η) at
  k = 1 and is **strictly below 4/(1+η) for every k ≥ 2** (cross-multiplying
  leaves the sign of 16(k−1)). Premise plateau sub-bands are *decreasing* in σ
  (k ≥ 2), rising sub-bands increasing: the curve zigzags below the flat value
  and joins it continuously at σ_F.

Continuity at σ_bd (same c on both sides) and at all band/sub-band boundaries
is exact (checks V3, V4). The per-σ curve is **not** monotone in the premise
region — its global sup is governed by three competing local maxima:
the classical local max at σ_bd, the right-endpoint value at σ → 25/32⁻, and
the flat plateau 4/(1+η).

## 5. Strip record B(η) = sup_σ b_blind(σ,η)

Comparing the three local maxima (all inequalities verified exactly; V5):

- At σ_bd (a = 1−η): plateau form gives b = 2(k+1)/(k+η), and
  2(k+1)/(k+η) ≤ 4/(1+η) ⟺ 2(k−1)(η−1) ≤ 0 — always (k ≥ 1, η ≤ 1);
  the rising form at σ_bd is 10k/(5kη+4) < 4/(1+η) likewise. So the σ_bd
  local max never beats the flat value when the flat regime is in-strip.
- At σ = 25/32 (a = η + 1/8): for η ≤ 19/40 plateau-2 value 96/(25+32η);
  for 19/40 < η < 27/40 rising-2 value 160/67 (σ-only); for η > 27/40 the
  endpoint lies in the flat plateau.
- Flat plateau exists in-strip iff σ_F(η) < 25/32 ⟺ **η > 27/40**.

The resulting supremum (sup over the open strip attained as stated;
right-endpoint suprema are limits σ → 25/32⁻):

  **B(η) = 32/13** for η ∈ (0, 7/16]  (pure classical; binding σ → 25/32⁻)
  **B(η) = 6/(2+η)** for η ∈ [7/16, 41/80]  (binding at σ\* = σ_bd = 1−η/2)
  **B(η) = 160/67** for η ∈ [41/80, 27/40]  (binding σ → 25/32⁻, rising-2)
  **B(η) = 4/(1+η)** for η ∈ [27/40, 1]  (binding plateau σ ∈ [σ_F(η), 25/32))

Junctions are exact: 6/(2+7/16) = 32/13, 6/(2+41/80) = 160/67,
4/(1+27/40) = 160/67 (check V6). B is continuous and nonincreasing.

**RECORD:** b\*(η) = min( 30/13, B(η) ):

  **b\*(η) = 30/13 for η ∈ (0, 11/15];  b\*(η) = 4/(1+η) for η ∈ [11/15, 1].**

Binding σ\*(η): baseline (σ = 7/10) for η < 11/15; for η ≥ 11/15 the plateau
[σ_F(η), 25/32) with **σ\*(η) = σ_F(η) = (19−5η)/20**.

## 6. Thresholds, milestones, sanity

**(3) Thresholds.**
- **η₀′ = 11/15**: 4/(1+η) = 30/13 exactly at η = 11/15 (> 27/40, so it lies
  on the flat branch — consistent). For η > 11/15 the record strictly improves.
- **b\* = 2 is reached exactly at η = 1**: 4/(1+1) = 2, with binding plateau
  σ ∈ [7/10, 25/32). (Formally 4/(1+η) = 2 forces η = 1; no earlier η.)

**(4) Milestones (exact).**

| η | route sup B(η) | record b\*(η) | binding σ\* |
|---|---|---|---|
| 2/3 | 160/67 ≈ 2.38806 | **30/13** (no gain) | baseline, 7/10 |
| 4/5 | 20/9 ≈ 2.22222 | **20/9** | plateau [3/4, 25/32) |
| 13/15 | 15/7 ≈ 2.14286 | **15/7** | plateau [11/15, 25/32) |

Record table at sampled η (script output, exact):
η = 1/4, 7/16: B = 32/13, b\* = 30/13 · η = 1/2: B = 12/5, b\* = 30/13 ·
η = 41/80, 3/5, 2/3, 27/40: B = 160/67, b\* = 30/13 · η = 11/15: tie 30/13 ·
η = 4/5: 20/9 · η = 13/15: 15/7 · η = 1: 2.

**(5) Sanity ties.**
- η → 0: premise never activates in-strip; b_blind ≡ b_C, and
  b_C(7/10) = 3/(2 − 7/10) = **30/13** — exact tie with the stated record.
- η = 1: premise slope 2−4σ; flat regime from σ_F(1) = 7/10; **b\*(1) = 2**
  (density-hypothesis level for the strip record), plateau [7/10, 25/32).

**Verification discipline.** The closed staircase form was checked for exact
Fraction equality against an independent solver of the y-game (candidate set:
all corners ν_k, switch points μ_k, plateau crossings (5/4)(1−E_k), rising
crossings 1/(2k(1−σ)+4/5), plus a guard grid) at 12 η × 96 σ points (V1);
regimes, junctions, sup claims and milestones are separate exact checks
(V2–V7). A note on method: a naive "free-offset" adversary (worst block allowed
any grid offset) gives the corner line E\*(1+a·y) as the envelope and slightly
inflates the rising-regime values (it coincides only when κ ∈ ℤ, e.g. at the
Ingham point σ = 7/10 and everywhere on flat plateaus — the record branch is
unaffected); the staircase treatment above is the correct game value.

**Caveats.** (i) Q_I ≤ X^{1+ε} was consumed as an equality (worst case); any
block with smaller q(1+U) only improves non-record values. (ii) k is an
integer power; the staircase is exactly the cost of that integrality.
(iii) η is treated on (0, 1]; formally 4/(1+η) would continue to fall beyond
η = 1 (reaching 30/16 at η = 5/3), but no such strength is claimed by (I5-η).
