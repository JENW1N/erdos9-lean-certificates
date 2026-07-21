# FABLE_FN_PROBE — the F_n(η) lower-tail histogram probe (CAVEAT §3.3/§3.5; decides VERDICT §5 item 7's probe-first step)

(2026-07-21, session b3ba2db7. Task: run the F_n(η) histogram probe of
FABLE_CENSUS_CAVEAT §3.5 — the cheap falsification test commissioned by
FABLE_CENSUS_VERDICT §5 item 7 ahead of the (4.3)-vs-density-bound scope decision.
Object of record: the CORRECTED JOINT-AVERAGE census of MATH_NOTES §95 /
FABLE_CENSUS_R2 §4 / VERDICT blocks 4.A/4.C —

    𝒥_S(c) := D_S⁻² · Σ_{(u,w) ∈ (ℤ/D_S)²} ∏_{p∈S} (p/(p−1)) · 1[p ∤ c − 2^u − 2^w],
    D_S := lcm_{p∈S} ord_p(2),   classes c mod M_S := ∏_{p∈S} p (CRT-uniform),
    F_n(η) := #{c : 𝒥_{S_n}(c) < η} / M_S,   η = 2^{−k}, k = 1..12

— NEVER the marginal product. Machine: scratchpad/fn_histogram_probe.py (session
b3ba2db7 scratchpad), stages fast/rung5/mc23/mc29/mc43; exact integer bitmask
enumeration for every exact level (tree-AND over per-prime kill masks; all tail
thresholds compared in exact integer arithmetic, incl. per-MC-sample), seeded MC
(seeds 20260721–20260731) for P ≥ 23. Every banked anchor listed in §1 was
re-derived and ASSERTED, not assumed; the expected answers were never used as
input. Grades: PROVED-numerics (exact enumeration) / MC (seeded, SE stated) /
ROUTE (unproved assembly). Workspace read-only except this file.
NO PUBLISHING — vault only. Dial does not move on anything below.)

## §0. VERDICT UP FRONT — ROUTE RECOMMENDATION: (4.3)-ATTEMPT

**The probe does NOT falsify the stratum-floor route; it measures all three of its
structural signatures exactly, and the lower-tail census is quantitatively BETTER
than the route needs.** Specifics, fail-closed:

1. **No fattening anywhere.** At every fixed η, the lower-tail mass F_n(η) never
   grows along either ladder beyond its saturation value: it stabilizes (η = 2^{−1}:
   → ≈ 0.045; η = 2^{−2}: → ≈ 2·10⁻³), decays after the responsible stratum
   saturates (η = 2^{−2} on the rung ladder: 3.92·10⁻³ → 1.73·10⁻³; η = 2^{−3}:
   1.526·10⁻⁵ → 3.07·10⁻⁶), or is IDENTICALLY ZERO (η ≤ 2^{−4}: exact zero at
   every measured pool, both ladders, 42M classes enumerated).
2. **The η-envelope collapses superpolynomially.** sup over all measured pools:
   F(2^{−1}) ≤ 1/15, F(2^{−2}) ≤ 1/255, F(2^{−3}) ≤ 1/65535, F(2^{−k}) = 0 for
   k ≥ 4 — on the rung ladder these are EXACT equalities 1/(F₀F₁···F_k) =
   2^{−2^{k+1}}(1+o(1)): doubly exponential in the octave index. Envelope exponent
   e(η) = log F/log η: 3.91, 4.00, 5.33 at k = 1, 2, 3 — growing, exactly the
   route's predicted tail-tightness shape (and far beyond the fixed κ > 0 that
   closure needs, §5).
3. **The stratum floor is not just a bound — it is attained, and rung vacancy is a
   wall.** At the rung pool {3,5,17,257,641}: min 𝒥 = 25204761/268435456 =
   0.09389505 EXACTLY = (3/64)·∏p/(p−1), the L4 floor, attained at the all-aligned
   class (192/4096 cells — reproduces R1 §3.2 to the integer). Rung-4 vacancy
   (65537 ∉ pool) makes F(η) ≡ 0 for η ≤ 2^{−4} on all 42,007,935 classes. On the
   all-primes ladder ≤ 43 no prime has v₂(d_p) ≥ 4, so strata ≥ 3 are unkillable
   and NOTHING sits below 2^{−3} — verified to 0/6000+ samples even conditioned on
   the full 255-fingerprint.
4. **Caveat on the tasked binary (stated fail-closed):** at fixed η the mass
   cannot decay to 0 for this object — the fingerprint family forces
   F_∞(2^{−2}) ≥ (1/255)·P(𝒥 < 1/4 | 255|c) ≈ 0.53/255 ≈ 2.1·10⁻³, and the
   measured stabilization level (1.7–2.3·10⁻³) is exactly this forced value. So
   "decay at fixed η" is not the operative criterion; CAVEAT §2.1's uniform form
   (sup_n F_n(η) → 0 as η → 0) is, and it is the envelope of item 2 that answers
   it: the probe's falsification trigger ("sup_n F_n(η) visibly fails to vanish")
   is NOT pulled — the envelope visibly vanishes, superpolynomially.

**RECOMMENDATION: (4.3)-ATTEMPT** via the CAVEAT §3.3 stratum-floor architecture,
with the work-list of §5 below. This does not change refold discipline: C5's
output stays labeled an explicit positive density BOUND (VERDICT §5.4, CAVEAT
§4.2) unless and until the attempt closes; the fail-closed default (b) remains
available at zero cost since none of VERDICT §5's other items depends on this
choice. Nothing below moves the dial.

## §1. Implementation and validations (all banked anchors reproduced and asserted)

- Census object: R2 §4's display verbatim (joint average over the (u,w) grid mod
  D_S; boost ∏ p/(p−1) for ALL p ∈ S; kill = p | c − 2^u − 2^w). Exact levels:
  per-prime survival bitmasks on the D×D cell grid, tree-AND over CRT class
  vectors, exact popcount histogram. E_c[𝒥] = 1 verified EXACTLY at every exact
  level (Σ_c surv = D²·∏(p−1), integer identity — the CAVEAT §1.3 mean-1 law).
- Fresh order scan p ≤ 3000: pure 2-power orders exactly {3, 5, 17, 257, 641}
  (rungs 0,1,2,3,5; rung 4 vacant = 65537). ✓ (§95(a))
- S₁₅₃₆ re-derived: {3,5,7,13,17,97,193,241,257,641,673,769}, 12 primes, D = 384,
  Σ 1/d_p = 563/384 > 1; stratum-floor machinery on it: max forced kill 371/384,
  bare floor 13/384, boosted (all-12) 0.0877. ✓ (CAVEAT §3.3 L4, §3.4)
- Pair {3,5}: min 𝒥 = 15/32 at 15 | c (vs product 45/64, ratio 3/2 on mass 1/15). ✓
- Fermat block {3,5,17,257}: histogram head (16,1), (31,16), (32,240); min 𝒥 =
  65535/524288 = 0.1249981, UNIQUE at the fingerprint class. ✓ (fifth independent
  implementation of the block)
- Rung pool + 641: all 42,007,935 classes enumerated exactly (40 s); min surviving
  cells 192/4096, unique, = R1 §3.2's exact figure; min 𝒥 = 0.09389505 = R3's
  min ρ_R. ✓
- MC machinery validated against exact P19: F̂(2^{−1}) = 0.0495 (n = 2000) vs
  exact 0.04456 (+1.1 SD); F̂(2^{−2}) = 2.5·10⁻³ vs exact 1.98·10⁻³ (+0.5 SD). ✓

## §2. The measured F_n(η) tables

### 2.1 Exact, all-primes ladder S_n = {odd p ≤ P_n} (CAVEAT §3.5 canonical ladder)

| level | M | D | min 𝒥 (exact) | F(2^{−1}) | F(2^{−2}) | F(2^{−3}) | F(2^{−k}), k ≥ 4 |
|---|---|---|---|---|---|---|---|
| P=3 | 3 | 2 | 3/4 = 0.750 | 0 | 0 | 0 | 0 |
| P=5 | 15 | 4 | 15/32 = 0.469 | 1/15 = 6.67e−2 | 0 | 0 | 0 |
| P=7 | 105 | 12 | 245/576 = 0.425 | 2/35 = 5.71e−2 | 0 | 0 | 0 |
| P=11 | 1155 | 60 | 539/1280 = 0.421 | 3/55 = 5.45e−2 | 0 | 0 | 0 |
| P=13 | 15015 | 60 | 0.40695 | 262/5005 = 5.23e−2 | 0 | 0 | 0 |
| P=17 | 255255 | 120 | 0.21619 | 10721/255255 = 4.20e−2 | 138/85085 = 1.62e−3 | 0 | 0 |
| P=19 | 4849845 | 360 | 0.21385 | 216131/4849845 = 4.46e−2 | 3204/1616615 = 1.98e−3 | 0 | 0 |

(min-𝒥 exact fractions: P17 = 4781777/22118400, P19 = 25542517/119439360.
Medians 1.03–1.06 throughout; E_c[𝒥] = 1 exact at every level.)

### 2.2 Exact, rung ladder (the forcing skeleton {3,5,17,257,641})

| pool | M | min 𝒥 (exact) | F(2^{−1}) | F(2^{−2}) | F(2^{−3}) | k ≥ 4 |
|---|---|---|---|---|---|---|
| {3} | 3 | 3/4 | 0 | 0 | 0 | 0 |
| {3,5} | 15 | 15/32 | **1/15** | 0 | 0 | 0 |
| {3,5,17} | 255 | 255/1024 = 0.2490 | 1/15 | **1/255** | 0 | 0 |
| {3,5,17,257} | 65535 | 65535/524288 = 0.124998 | 1/15 | 1/255 | **1/65535** | 0 |
| {3,5,17,257,641} | 42007935 | 25204761/268435456 = 0.09390 | 742363/14002645 = 5.30e−2 | 72577/42007935 = 1.73e−3 | 129/42007935 = 3.07e−6 | **0** |

The bolded values are exactly 1/(F₀F₁), 1/(F₀F₁F₂), 1/(F₀F₁F₂F₃): the classes
below 2^{−k} are precisely the Fermat-fingerprint families — the k-th η-octave is
priced at the divisibility cost of the first k+1 Fermat primes, 2^{−2^{k+1}}(1+o(1)).
Adding 641 DECREASES the mass at every fixed η (boost + spread beats its new
stratum-5 kills) and the vacancy floor (3/64)·boost = 0.09390 is attained: F ≡ 0
below 2^{−4} on the full 42M-class pool.

### 2.3 Seeded MC, all-primes ladder P = 23, 29, 43 (exact per-sample classification)

| level | n | min 𝒥 seen | F̂(2^{−1}) ± SE | F̂(2^{−2}) ± SE | F̂(2^{−3}) |
|---|---|---|---|---|---|
| P=23 | 100000 | 0.21249 | 4.49e−2 ± 6.6e−4 | 1.75e−3 ± 1.3e−4 | 0 |
| P=29 | 3000 | 0.21465 | 4.53e−2 ± 3.8e−3 | 6.7e−4 ± 4.7e−4 | 0 |
| P=43 | 3000 | 0.21657 | 4.50e−2 ± 3.8e−3 | 2.33e−3 ± 8.8e−4 | 0 |
| P=43 stratified* | 5726 eff. | — | 4.48e−2 | 2.14e−3 | 0 |

*Stratified by (3,5,17)-fingerprint: F = (14/15)·F̂|_{15∤c} + (16/255)·F̂|_{15|c,17∤c}
+ (1/255)·F̂|_{255|c}, each stratum sampled separately (n = 2795/1431/1500).

### 2.4 Conditional deep-dives (the tail's engine room)

| run | n | condition | min 𝒥 seen | med 𝒥 | F̂(2^{−2} ∣ cond) | F̂(2^{−3} ∣ cond) |
|---|---|---|---|---|---|---|
| P23_c255 | 3000 | 255 ∣ c | 0.2125 | 0.2491 | 0.527 | **0** |
| P29_c255 | 1200 | 255 ∣ c | 0.2117 | 0.2490 | 0.527 | **0** |
| P43_c255 | 1500 | 255 ∣ c | 0.1919 | 0.2460 | 0.547 | **0** |
| P43_c15 | 1500 | 15 ∣ c | 0.2088 | 0.4740 | 0.0227 | 0 |
| P23_call | 2000 | all even-ord p ∣ c | 0.2824 | 0.3228 | 0 | 0 |
| P29_call | 800 | all even-ord p ∣ c | 0.2925 | 0.3343 | 0 | 0 |
| P43_call | 800 | all even-ord p ∣ c | 0.2999 | 0.3457 | 0 | 0 |

Three measured mechanisms, each a route pillar:
- **Fingerprint concentration:** conditioned on 255 | c the census concentrates at
  0.246–0.249 ≈ Φ = 255/1024 exactly, with unforced residual ∈ [0.77, 1.2] —
  numerically re-finding R3 §2.3's member interval [0.76, 1.18] from a disjoint
  sample. Zero of 5700 conditioned samples fall below 2^{−3} = 0.125: the
  unforced factor's lower tail is too thin to halve a forced class at these pools.
- **L3 nesting lift (the "call" rows):** forcing EVERY even-order prime
  (11,13,19,29,37,41,43 on top of 3,5,17) RAISES the census (median 0.32–0.35 >
  0.249; min 0.28–0.30 > plain-MC min!). Same-stratum rungs overlap — extra
  forcing buys boosts, not depth. Piling on divisors cannot deepen the tail;
  only NEW strata can, at Fermat/covering class cost.
- **Vacancy wall:** min 𝒥 on the whole measured P-ladder ≈ 0.19–0.22 (bare forced
  floor 1/8, boosted 0.31–0.44 at P17–P43; first stratum-3 killer in nature is
  p = 97 (d = 48, 1/3 of the stratum) and full kill needs 257 | F₃). The
  η ≤ 2^{−3} range simply does not exist below P = 97-scale pools.

## §3. Trend verdict (the tasked question)

Per fixed η, along the ladders, with saturation level in parentheses:

| η | trend across levels | stabilized value | forced by |
|---|---|---|---|
| 2^{−1} | 1/15 → 5.7 → 5.5 → 5.2 → 4.2 → 4.46 → 4.49 → 4.53 → 4.50 (·10⁻²) | ≈ 0.045 | 15-family (mass 1/15 · P(𝒥<½ ∣ 15∣c) ≈ 0.66) |
| 2^{−2} | 0 (P≤13) → 1.62e−3 → 1.98e−3 → 1.75e−3 → ~2.1e−3; rung: 3.92e−3 → 1.73e−3 | ≈ 2·10⁻³ | 255-family (1/255 · 0.53 = 2.07e−3) |
| 2^{−3} | 0 on ALL P ≤ 43 (incl. conditioned); rung: 1.53e−5 → 3.07e−6 (DECAY) | ≤ 3·10⁻⁶ | 65535-family |
| 2^{−4}..2^{−12} | EXACT ZERO at every measured pool | 0 (until 65537/covering enters) | vacancy floor |

- **GROW: observed nowhere.** No η row fattens at any level transition, on either
  ladder, in any measured level×η cell (the only non-monotonicity is P17 → P19 at
  2^{−1}, +6% relative, a boost-vs-kill fluctuation an order below the trend).
- **DECAY at fixed η: observed exactly where the route predicts it** (deep rows,
  after the responsible stratum saturates: ×2.3 and ×5.0 drops at 2^{−2}, 2^{−3}
  when 641 enters) — and impossible as an asymptotic at shallow rows, where the
  fingerprint families pin F_∞(η) > 0 (§0.4).
- **The operative uniform criterion (CAVEAT §2.1): passes over the measured
  range.** Envelope sup_n F_n(η) = 6.67e−2, 3.92e−3, 1.53e−5, 0, 0, … at
  η = 2^{−1..5}: each η-octave costs ×17, ×257 — the envelope exponent GROWS
  (3.91 → 4.00 → 5.33; stabilized-level exponents 4.47, 4.43, ≥ 6.1). The
  route's F(η) ≲ η^{Θ(log log 1/η)} is conservative against the measured
  doubly-exponential octave pricing.

**Answer to the tasked binary: STABILIZE-AT-THE-FORCED-PRICE with per-octave
superpolynomial collapse — i.e., the route-supporting outcome.** The naive
"decay at fixed η" reading is unattainable for ANY mean-1 census with divisor
families (and was not what CAVEAT §3.5 asked); the falsification branch
(envelope failing to vanish) is cleanly avoided.

## §4. Stratum floors per v₂-stratum (CAVEAT §3.3 L1–L4, computed per pool)

Forced kill: p | c with even d_p kills rung t ≡ d_p/2 (mod d_p) ⊂ stratum
k(p) = v₂(d_p)−1 (density 2^{−(k+1)}), fraction 1/odd(d_p); odd-order primes kill
nothing. Bare floor = uncovered row mass; Φ ≥ floor · ∏_{p|c} p/(p−1).

| pool | strata killable (fraction) | max forced kill | bare floor | boosted (all-forcing) |
|---|---|---|---|---|
| P≤13 (D=60) | 0 full {3,11}; 1 full {5,13} | 3/4 | 1/4 | 0.559 |
| P≤19 (D=360) | 0 full {3,11,19}; 1 full {5,13}; 2 full {17} | 7/8 | 1/8 | 0.313 |
| P≤23 (D=3960) | same (23: d=11 odd, inert) | 7/8 | 1/8 | 0.313 |
| P≤29 (D=27720) | + 29 (d=28) nested in stratum 1 | 7/8 | 1/8 | 0.324 |
| P≤43 (D=27720) | + 37,41 (str.1), 43 (str.0) — all nested | 7/8 | 1/8 | 0.350 |
| rung {3,5,17,257,641} (D=64) | 0,1,2,3 full; 4 VACANT; 5 full {641} | 61/64 | 3/64 | **0.0939 = min 𝒥 attained** |
| S₁₅₃₆ (D=384) | 0,1,2,3,5 full; 4,6 at 1/3 | 371/384 | 13/384 | 0.0877 (CAVEAT L4 ✓) |

Read-off: on the canonical ladder the floor is pinned by the STRATUM INVENTORY,
not by the number of primes — every prime added between 17 and 43 lands in an
already-killed stratum (L3) and can only raise the boosted floor. Depth grows
only when a new v₂-level opens (97/241-type partial, 257/65537-type full), and
each opening carries its ∏ 1/p class-mass price. Σ_p 1/d_p per pool (certificate
reweighting, CAVEAT §3.4): 19/15, 521/360, …, 5923/3080 at P=43 — all > 1,
re-confirming reweighting stays dead at every scope.

## §5. What a (4.3) attempt needs (and how much slack the probe leaves)

Sufficiency margin first: given ANY V_n → 0 (the banked A3 §4.3(v) mechanism,
polynomial in P_n), a UNIFORM-in-n envelope F_n(η) ≤ C·η^κ with ANY fixed κ > 0
closes (4.3): take c_n = V_n^{1/2−ε}, then V_n/c_n² = V_n^{2ε} → 0 and
η_n = F_n(c_n) ≤ C·V_n^{κ(1/2−ε)} → 0 (CAVEAT §2.2 diagonalization). Measured
κ ≈ 4–6 and growing. The attempt therefore has a ×4 exponent margin over the
minimum viable κ ≈ 1; it does not need the full superpolynomial claim.

Assembly list (ROUTE pieces, in dependency order):
1. **L1–L4 formalized, pool-uniform** (one-afternoon lemma per CAVEAT; this probe
   re-verified all four at 12 pools including S₁₅₃₆'s 371/384 | 13/384).
2. **Forced-tail pricing.** F_forced(2^{−K}) ≤ ∏_{k<K} price(k), price(k) =
   Σ_{p|F_k} 1/p + cc(k) ≤ 1/(4(k+2)) + cc(k) (L2 gives the Fermat half); cc(k) =
   the covering-system price of joint partial covers of stratum k's odd parts —
   THE open half. Note: over the whole probed range cc = 0 (no covering family
   exists at any measured scope; the first candidate scope is stratum 3 via
   {97, d=48-family…}) — so the measured data is the cc = 0 regime and gives the
   pure-Fermat law 1/(F₀···F_k) exactly. A minimum-modulus / distinct-moduli
   covering bound making cc(k) summable-in-k is the route's real proof obligation.
3. **Unforced residual, uniform in pool:** lower-tail bound for the non-rung
   factor (R1 §4's mixture-Chernoff extended with the L3/−4% cross-block term).
   Probe support: conditioned unforced residual ∈ [0.77, 1.2] across 5700 samples
   at three pools (re-finding R3's [0.76, 1.18]); zero mass at ×½ depth.
4. **Uniformity in n** (converts the measured stabilization into a hypothesis-free
   step): increments of 𝒥 along the ladder have variance controlled by the same
   convergent prime sums as V_out ⟹ F_n(η) ≤ F_∞(2η) + o(1) uniformly. This is a
   second-moment/martingale argument on the census itself, new but elementary in
   shape.
5. **V_n → 0 with uniform B1/B3 constants** (SOL2 §6) — analytic, independent of
   the census, needed by any route.
6. **Assembly** into (4.3)'s diagonal form via §2.2 of the CAVEAT, then the d̄(E9)
   = 0 arrow through SOL2 (4.2).

## §6. Limits of this probe (fail-closed)

- Probed range: exact P ≤ 19 + rung ≤ 641 (42M classes) + MC P ≤ 43. NO pool
  containing a stratum-3+ killer (97, 193, 241, 257, …) was MC'd — D_S jumps
  make the row method infeasible past ~47 without new per-sample machinery
  (inclusion-exclusion over pairwise-compatible rung CRT systems is the next
  tool if a deeper level is ever wanted). The measured "zero below 2^{−3} on the
  P-ladder" is a statement about these pools, not an asymptotic.
- The asymptotic small-η regime is structurally beyond ANY sampling probe: the
  masses are ≤ 2^{−2^{k+1}}. That thinness is the route's content, but numerics
  can never promote it past ROUTE grade; items 2–4 of §5 are proof obligations.
- MC n = 3000 at P = 29/43 leaves ±30–40% relative SE on the 2^{−2} row at those
  two levels; the trend claims rest on exact P ≤ 19, n = 10⁵ at P = 23, and the
  exact rung ladder, with stratified estimates concordant at P = 43.
- Nothing here is a bound for growing pools; F_∞ inequalities quoted in §0.4/§3
  are measured concordances, PROVED only where marked exact. Grades: §1–§2 exact
  rows PROVED-numerics; §2.3–2.4 MC; §5 assembly ROUTE (unchanged).

## §7. Disposition

- Scope decision input (VERDICT §5 item 7): probe outcome = route NOT falsified,
  quantitatively supported ⟹ **recommend (a): attempt (4.3)** via §5's list,
  run PARALLEL to the refold write-outs; C1/C3/C4/C5/S2-2/A1 proceed unchanged
  and C5 keeps the density-BOUND label until (4.3) lands (CAVEAT §4.2 discipline).
- If the attempt stalls at §5 item 2 (covering price) or item 4 (uniformity),
  fall back to (b) the density-bound refold — nothing else in the §95 work-list
  is blocked either way.
- Artifacts: scratchpad/fn_histogram_probe.py + fn_probe_results/*.json (exact
  histograms, MC samples with seeds/residue vectors, stratum tables) — session
  b3ba2db7 scratchpad; reproducible end-to-end in ~1 wall-hour.

DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED. NO PUBLISHING — vault only.
This file is PENDING-AUDIT (canon discipline).
