# FABLE_LEGQF — LEG (QF) formalized and probed: **(QF)-GENUINELY-OPEN**, but with proved structure — fixed W provably does NOT suffice (the audit's sequence-demand is CORRECT), the hypothesis REDUCES by diagonalization to countably many fixed-W finite computations, and a Chebyshev quantile floor makes (QF) CONDITIONALLY provable for every δ > V\* ≈ 0.05; the exact obstruction is the small-δ lower tail of the joint census law

(2026-07-21, session b3ba2db7, fail-closed. Inputs read IN FULL this session:
MATH_NOTES §100 + §105 ledger entries, FABLE_JOHNSON2_VERDICT.md,
FABLE_JOHNSON_ROUTE.md, FABLE_JOHNSON2_SPECTRAL.md §§2–3 (the (QF) source
displays), FABLE_JOHNSON2_ANALYTIC.md (grepped for Thm 5.1 — absent).
Numeric certificate: `legqf_probe.py` + `legqf_addendum.py` (scratchpad
originals, outputs `legqf_probe_output.txt` / `legqf_addendum_output.txt`);
every exact claim below is integer/Fraction arithmetic; the two largest W use
Monte Carlo over classes with exact per-sample evaluation, flagged. Grades:
PROVED / PROVED-numerics / CITED / CONDITIONAL / GAP / REFUTED. §94 discipline
applied at every identification. Dial does NOT move. Vault only.)

---

## §0. HEADLINE

**(QF) is GENUINELY OPEN — neither trivial at fixed W nor provable along any
W-sequence with current tools — but the probe gives it PROVED structure.**
(1) The exact display is extracted and restated with all quantifiers (§1);
the verdict file's copy drops the "for each δ > 0" quantifier present in the
endorsed spectral-audit display — minor erratum of record. (2) Theorem 5.1's
hypothesis block is NOT in the vault (owed manuscript item, confirmed); the
fixed-W question is settled structurally: a single fixed W CANNOT suffice
(tail(W) > 0 for every finite W — PROVED, §2.2), so (QF) does NOT trivialize;
but a diagonalization lemma (PROVED, §2.3) reduces (QF) to countably many
fixed-W applications, each of whose quantile input is a FINITE COMPUTATION.
(3) The joint census along the task's W-sequence (through all eight primes
with ord | 36, W up to 7.6·10⁹, t = 36 throughout) is computed exactly:
(3.2)-positivity holds at every probe W, quantiles are STABLE (no CB-22 mass
escape at probe scales), joint Var(μ_W) converges to ≈ 0.0498, and
no-tensorization is quantified: joint variance EXCEEDS the tensorized product
by a stable +0.0089 while the joint minimum (0.388) sits BELOW the product of
minima (0.612) — shared periods push mass toward the lower tail. (4) A
Chebyshev quantile floor c_W(δ) ≥ (1/8)(1 − √(Var(μ_W)/δ)) makes (QF)
provable along tail-exhausting sequences FOR EACH δ > V\* (≈ 0.05
empirically), CONDITIONAL on two named unproved inputs; for δ ≤ V\* the
obstruction is exactly the census-(4.3)-genre lower-tail control the audit
predicted. DIAL UNMOVED. Vault only.

---

## §1. TASK 1 — THE EXACT (QF) DISPLAY, EXTRACTED AND RESTATED

### 1.1 Source displays (verbatim)

FABLE_JOHNSON2_VERDICT.md §6 (the frontier statement of record):

> **(QF)** quantile floor: tail(W)/c_W(δ)² → 0 along the consumed W-sequence
> — census-(4.3) genre; (3.2) ⇏ (QF) (CB-22); MUST stay displayed.

FABLE_JOHNSON2_VERDICT.md §0 headline carries the same compression:
"(QF) [tail(W)/c_W(δ)² → 0 along the consumed W-sequence]".

The display the verdict ENDORSES, FABLE_JOHNSON2_SPECTRAL.md §3.2 (the
original finding, quoted verbatim):

>     (QF)  tail(W)/c_W(δ)² → 0 along the W-sequence, for each δ > 0

with the surrounding definitions (same section): "the un-modeled prime tail,
whose variance is the Romanoff tail Σ_{ℓ ∤ W-ish} 1/(ℓ·ord_ℓ(2)) → 0 only as
W → ∞. So Theorem 5.1 must run W = W(m) → ∞, and its Chebyshev step divides
by c_W(δ)²." And §100's ledger entry defines the quantile: "Quantile census
c_W(δ) (lower-(1−δ)-quantile of Γ_W, not the min)."

**ERRATUM (minor, of record): the verdict's §0/§6 copies of (QF) drop the
"for each δ > 0" quantifier that the spectral display carries.** The verdict
§2.2 endorses the spectral §3.2 finding "IN FULL", so the δ-quantifier is
part of the endorsed content; the §6 display should be read with it restored.

### 1.2 Standalone restatement (H-QF), all quantifiers explicit

Definitions. For odd squarefree W with prime factors ℓ | W:

- Local model: (a, b) iid uniform on [0, t)², t = ord_W(2) = lcm_{ℓ|W} ord_ℓ(2);
  s = 2^a + 2^b mod W (JOINT distribution — §105 census convention).
- μ_W(c) = (W/φ(W)) · P_{a,b}( gcd(c − s, W) = 1 ) for c ∈ ℤ/W;
  E_c[μ_W] = 1 exactly (CRT; re-verified exactly, §3.1). Γ_W = μ_W/8
  (CB-27 central-layer normalization; E_c[Γ_W] = 1/8).
- Quantile: c_W(δ) = sup{ x : P_c( Γ_W(c) < x ) ≤ δ } (lower-(1−δ)-quantile,
  uniform c mod W).
- tail(W) = Σ_{ℓ odd prime, ℓ ∤ W} 1/(ℓ · ord_ℓ(2)) (Romanoff tail; the
  full sum R = Σ_{all odd ℓ} 1/(ℓ·ord_ℓ(2)) = 0.31733… converges, CITED
  classical + PROVED-numerics §4).

**Hypothesis (H-QF).** Let (W_i)_{i≥1} be the W-sequence consumed by the
quantile chain (Theorem 5.1's W = W(m) → ∞). Then

  ∀ δ > 0 :  lim_{i→∞}  tail(W_i) / c_{W_i}(δ)² = 0.

**Normalization flag (owed to the Thm 5.1 hypothesis block):** the ratio is
not dimensionless as displayed — c_W(δ) in Γ-units versus μ-units changes
finite-W values by a factor 64 (§5.2 shows both). This does not affect the
limit statement (→ 0 is normalization-invariant under the fixed factor 8) but
DOES affect any finite-W consumption; the manuscript's Chebyshev line must
pin the units. Recorded as part of the owed "Theorem 5.1 hypothesis block"
rider — quantifier order of (W, δ, m) AND the normalization of the division.

---

## §2. TASK 3 — THEOREM 5.1'S QUANTIFIER STRUCTURE AND THE FIXED-W QUESTION

### 2.1 What is actually recorded (fail-closed inventory)

The Window-2 manuscript is NOT in the vault. FABLE_JOHNSON_ROUTE.md is the
WINDOW-1 audit and contains no Theorem 5.1 (grep-confirmed; its §5 inverse
theorem is a different statement). The recorded quantifier information is,
in full: (i) §100 ledger — c_W(δ) is a quantile, not a min, "W11-compatible"
(W11 referent itself absent, pointer owed); (ii) spectral §3.2 — Theorem 5.1
"must run W = W(m) → ∞" and "its Chebyshev step divides by c_W(δ)²";
(iii) verdict §6/§7 — "Theorem 5.1 hypothesis-block check owed (quantifier
order of W, δ, m)". **So the fixed-W question CANNOT be checked against the
primary text; it can be and is settled structurally, both ways, below.**

### 2.2 Fixed W does NOT suffice — PROVED

For every FIXED odd squarefree W, tail(W) ≥ 1/(ℓ₀·ord_{ℓ₀}(2)) > 0 for any
prime ℓ₀ ∤ W (infinitely many exist). The chain's Chebyshev step bounds the
bad-class density by (un-modeled tail variance)/c_W(δ)² + (δ-type loss); at
fixed W the numerator is the CONSTANT tail(W) > 0, so the conclusion is
"density ≤ constant < 1"-type, never density ZERO. Hence: **if Theorem 5.1's
quantifier order permits a fixed W, the theorem cannot conclude density zero;
the audit's demand for W = W(m) → ∞ is CORRECT and forced.** (QF) does NOT
trivialize at fixed W. Moreover tail(W_i) → 0 forces the consumed sequence to
eventually absorb every substantial Romanoff contributor: no sequence that
permanently omits a fixed prime ℓ with 1/(ℓ·ord_ℓ) > ε can satisfy (QF)'s
numerator decay below ε — the sequence must exhaust the primes in the
Cesàro/Romanoff sense.

### 2.3 The diagonalization reduction — PROVED (and the honest simplification)

Density zero is a ∀ε∃d₀ statement. Suppose the per-W theorem (the owed
hypothesis block, in its weakest plausible reading) gives: for each fixed
(W, δ), limsup_d (block density of A) ≤ C·tail(W)/c_W(δ)² + C′δ. Then density
zero follows iff inf_{(W,δ)} [tail(W)/c_W(δ)² + δ] = 0, i.e. iff there exist
sequences δ_i → 0 and W_i with tail(W_i)/c_{W_i}(δ_i)² → 0. **This is exactly
(H-QF) with the δ-quantifier diagonalized — no stronger uniformity in m is
needed provided the per-(W, δ) statement is uniform in m, which is the single
load-bearing item the owed hypothesis block must certify.** Consequence
(the real simplification, short of trivialization): each application is at
FIXED W, where c_W(δ) is a FINITE, EXACT computation (this probe performs
eight of them). (QF) is thereby reduced from an analytic statement about a
W-limit to: (a) tail(W_i) → 0 (automatic along prime-exhausting sequences,
Romanoff CITED), plus (b) a UNIFORM-IN-W quantile floor: ∀δ>0 ∃c\*(δ)>0 with
c_{W_i}(δ) ≥ c\*(δ) for all i. Item (b) is the entire content.

### 2.4 Why the audit's sequence-demand stands (verified against its stated reasons)

The spectral audit's reason — the un-modeled tail variance is constant at
fixed W — is precisely §2.2's obstruction; re-derived here independently and
CONFIRMED. No reading of the recorded material makes a single fixed W
sufficient. **Verdict on the trivialization question: NO — (QF) is not
trivial at fixed W; the demanded object is the uniform floor (b) of §2.3.**

---

## §3. TASK 2 — THE JOINT CENSUS PROBE (exact; §105 conventions; J2 no-tensorization respected)

Script: `legqf_probe.py`. W-sequence: the task's 3 | 3·5 | 3·5·7 | 3·5·7·73,
extended by 13, 19, 37, 109 — i.e. ALL eight primes ℓ | 2^36 − 1 (ords
2, 4, 3, 9, 12, 18, 36, 36), so t = ord_W(2) = 36 throughout the extension
and the JOINT census over (a,b) ∈ [0,36)² (1296 pairs) is exact. Exact class
enumeration through W = 1 893 255; the two largest W (7.0·10⁷, 7.6·10⁹) use
2·10⁵ Monte Carlo classes with exact per-class evaluation (flagged). Var(μ_W)
is computed EXACTLY for all eight W by the pair-of-pairs formula
E_c[μ²] = (W/φ)² t⁻⁴ Σ_{p,q} Π_ℓ w_ℓ(p,q), w_ℓ = (ℓ−1)/ℓ or (ℓ−2)/ℓ
(integer arithmetic), and cross-checked against the exact histogram at
W = 105 and 7665 (identical Fractions — two independent routes).

### 3.1 Anchors (all exact)

- Var(μ₃) = 1/32, E[μ₃²] = 33/32 — CB-29 anchor reproduced.
- CB-33 closed form Var(μ_ℓ) = (ℓS−1)/(ℓ−1)² matches the direct census at
  every ℓ ∈ {3,5,7,13,19,37,73,109}; all under the 1/(ℓ·ord_ℓ) bound.
- E_c[μ_W] = 1 exactly at every probe W (CRT identity, CB-22 datum).
- The order-9 frontier prime ℓ = 73: only 45/73 classes are hit by
  2^a + 2^b (max multiplicity 2), Var(μ₇₃) = 8/59049, min μ₇₃ = 0.9889 —
  individually harmless.

### 3.2 The census table (μ-units; Γ = μ/8)

| W | Var(μ_W) exact | min μ_W | c(0.5) | c(0.25) | c(0.1) | c(0.05) | c(0.01) |
|---|---|---|---|---|---|---|---|
| 3 | 1/32 = .03125 | .7500 | 1.125 | .750 | .750 | .750 | .750 |
| 15 | 41/1024 = .04004 | .4688 | 1.055 | .820 | .820 | .469 | .469 |
| 105 | 4031/82944 = .04860 | .4253 | 1.063 | .851 | .744 | .486 | .425 |
| 7665 | .04880 | .4176 | 1.044 | .862 | .731 | .493 | .418 |
| 99645 | .04960 | .4023 | 1.047 | .855 | .742 | .489 | .417 |
| 1893255 | .04974 | .3973 | 1.043 | .855 | .738 | .493 | .413 |
| 7.005·10⁷ (MC) | .04979 (exact) | .3942 | 1.044 | .857 | .738 | .495 | .412 |
| 7.635·10⁹ (MC) | .04982 (exact) | .3877 | 1.043 | .857 | .737 | .493 | .414 |

Findings: **(3.2)-positivity holds at every probe W** (min > 0 — includes
the order-9 prime 73 in the modulus, the first probe of the frontier class).
**Quantiles are STABLE along the sequence** — no CB-22-type mass escape at
probe scales: P_c(μ_W < 0.3) = 0 EXACTLY at every exactly-enumerated W, and
P(μ < 0.5) ≈ 0.052–0.057 stably (exact CDF, addendum Part F). Var(μ_W)
increases and converges to ≈ 0.0498 along the ord|36 exhaustion.

### 3.3 No-tensorization, quantified (the J2 caveat is REAL and directional)

- Joint Var minus tensorized product (Π(1+Var_ℓ)−1): **+0.00778 at W = 15,
  stabilizing at +0.0089 by 8 primes** — shared exponent periods INCREASE
  variance (the marginal-product answer is ~18% too small).
- Joint min (0.388) vs product-of-minima (0.612): the joint census's lower
  tail is strictly WORSE than tensorized. Mechanism (addendum Part G): the
  worst-5% classes are 100% supported on c ≡ 0 (mod 3), and all ten worst
  classes at W = 7665 have c ≡ 0 (mod 15) — the lower tail is a structured
  small-coset phenomenon, not diffuse. (Attack-surface note: a union bound
  P(dip) ≤ Σ_ℓ P_ℓ(s ≡ c_ℓ) has divergent expectation Σ 1/ℓ as W exhausts
  the primes — the union route to the small-δ floor is dead; the coset
  structure is the viable route.)
- Tensorized-limit variance over ALL primes: Σ_{ℓ<1000} Var(μ_ℓ) = 0.043121
  exact, remainder ≤ 0.000613 ⟹ V_prod ∈ [0.0435, 0.0441]; with the stable
  joint excess, **V\* := limiting joint variance ≈ 0.050 (empirical; upper
  bounds conditional on §5.1's two inputs)**.

---

## §4. THE ROMANOFF TAIL (exact partial sums)

R(L) = Σ_{3≤ℓ≤L} 1/(ℓ·ord_ℓ(2)): R(10³) = 0.316720, R(10⁴) = 0.317270,
R(10⁵) = 0.317328, R(2·10⁵) = 0.317333 (increment 5·10⁻⁶ over the last
decade — converged for our purposes; worst-case analytic remainder
≤ ln2/ln L = 0.057 uses ord ≥ log₂ℓ and is vastly pessimistic). Along the
probe sequence: tail = 0.1507, 0.1007, 0.0530, 0.0515, 0.0451, 0.0422,
0.0414, 0.0412. **Structural point: after consuming ALL eight ord|36 primes
the tail has only fallen from 0.317 to 0.041** — the tail is spread across
all primes, so (QF)'s numerator decays only under genuine prime exhaustion
(confirming §2.2's forced-exhaustion finding).

---

## §5. THE (QF) RATIO AND WHAT IS PROVABLE

### 5.1 The Chebyshev quantile floor — the provable regime (CONDITIONAL)

From P_c(μ_W < 1−λ) ≤ Var(μ_W)/λ² (mean exactly 1):

  **c_W(δ) ≥ (1/8)(1 − √(Var(μ_W)/δ)) in Γ-units, positive iff Var(μ_W) < δ.**

Probe check (Part E): at δ = 0.1 the floor gives +0.294 (μ-units) against
actual 0.737 — the floor is real but lossy ≈ 2.5×; at δ = 0.05 it degrades
to +0.002; at δ ≤ 0.02 it fails entirely while the ACTUAL quantile stays
≈ 0.41–0.44. Hence the conditional theorem:

**LQ-A (CONDITIONAL).** Along any prime-exhausting W-sequence on which
Var(μ_{W_i}) ≤ V\* for all i, (H-QF) holds for every δ > V\*. Inputs
consumed: (i) the general-ℓ variance bound Var(μ_ℓ) ≤ 1/(ℓ·ord_ℓ(2))
(CB-33 FENCE — explicitly unbanked; closed form banked, inequality not);
(ii) a joint-variance control under shared periods (NEW LEMMA NEEDED — the
probe shows the joint variance exceeds every tensorized prediction by a
stable +0.0089, so no product argument can supply it; the pair-of-pairs
formula is exact at each W but its W → ∞ limit is uncontrolled);
(iii) Romanoff convergence (CITED, classical). Empirically V\* ≈ 0.050.

### 5.2 The ratio numbers (both normalizations; finite-W honesty)

Γ-units (as displayed in the verdict): the ratio tail/c_Γ(δ)² is **> 1 at
every probe W** (best: 2.42 at δ = 0.5, W = 7.6·10⁹), decreasing
monotonically along the sequence. Budget analysis (addendum Part I): ratio
< 1 at δ = 0.1 needs tail < 0.0085, i.e. consumption of the 16 largest
Romanoff contributors (all major primes ℓ ≤ 127, incl. ord-5/7/8/10/12
primes 31, 127, 17, 11, 13), with t = lcm(ords) ~ 10⁵ — beyond exact-census
probing (t² ≈ 10¹⁰ pairs) but trivially reachable by the theorem's W(m).
μ-units: the ratio is < 1 from W = 3 on (0.119 at δ = 0.5) and < 0.05 by
W = 10⁵ at δ = 0.5. The 64× normalization gap is exactly the §1.2 flag —
finite-W consumption is meaningless until Thm 5.1's units are pinned.

### 5.3 The small-δ obstruction, stated exactly

For δ ≤ V\* second moments are structurally insufficient (Chebyshev's floor
is vacuous there); what is needed is lower-tail control of the census law
below its variance scale, uniform in W: ∃x(δ) > 0 with
sup_i P_c(μ_{W_i} < x(δ)) ≤ δ. CB-22's two-value counterexample shows
positivity alone ((3.2)) cannot supply this; the probe shows the ACTUAL laws
are far better than Chebyshev (empirical P(μ < 0.3) = 0 exactly at all probe
W) and that the lower tail is carried by small-modulus cosets (c ≡ 0 mod 15,
mod 105 — §3.3). **The exact obstruction: no banked or probe-provable tool
controls the W → ∞ limit of this lower tail; it is census-(4.3) genre, as
the audit predicted.** Note also the logical independence both ways: (QF)
tolerates a δ-proportion of fully covered classes, so (QF) ⇏ (3.2), and
(3.2) ⇏ (QF) (CB-22) — the theorem of record genuinely needs BOTH displayed,
confirming the verdict's triple-conditional correction.

---

## §6. HONEST VERDICT (task 4)

**(QF)-GENUINELY-OPEN.** Neither trivial at fixed W (§2.2, PROVED — the
audit's sequence-demand is upheld against its recorded reasons) nor provable
along any W-sequence with current tools. What this leg PROVES/adds:

1. Fixed-W insufficiency + forced prime exhaustion (PROVED, §2.2).
2. Diagonal reduction: (QF) ⟺ tail-exhaustion + uniform-in-W quantile floor
   (b); each consumed W is a finite exact computation (PROVED, §2.3, modulo
   the owed per-(W,δ)-uniform-in-m reading of Thm 5.1).
3. LQ-A: (QF) restricted to δ > V\* is CONDITIONAL (two named unproved
   inputs), not open — a genuine partial discharge; the fully-open content
   is confined to the small-δ lower tail (§5.3).
4. PROVED-numerics: eight-point exact census through the order-9 frontier
   prime 73; (3.2)-positivity, quantile stability, no mass escape; joint
   variance convergence ≈ 0.0498; no-tensorization quantified (+0.0089,
   direction adverse); worst-class coset structure (0 mod 15).
5. Errata of record: the verdict's (QF) display drops "for each δ > 0"
   (§1.1); the tail/c² ratio's units are unpinned pending the Thm 5.1
   hypothesis block (64× at finite W) (§1.2).

**DIAL: b\* = 30/13 at σ = 7/10, c\* = 2/15 — UNMOVED** (this front is
disjoint from the critical path; nothing here touches the dial's chain).
NO PUBLISHING — vault only. Scripts of record: `FABLE_LEGQF_probe.py` +
`FABLE_LEGQF_addendum.py` (vault copies; scratchpad originals
`legqf_probe.py`/`legqf_addendum.py` with outputs `legqf_probe_output.txt`/
`legqf_addendum_output.txt`; all exact checks pass, two-route Var agreement
exact at W = 105 and 7665, mean ≡ 1 exact).
