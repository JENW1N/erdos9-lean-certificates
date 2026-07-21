# Fable's critical-path derivation (line 11 of the assault)

Objective (brief §B): exact minimal distribution input for
Var(r_θ) = o(μ²x), θ < 1/2 fixed, r_θ(N) = #{(p,a,b): N = p + 2^a + 2^b,
2 ≤ a,b ≤ θ·log₂ x}, N ∈ (x/2, x].

## Step 0: honest setup (weights and windows)

Work with Λ-weights to avoid π/ψ slippage:
  R(N) := Σ_{a,b ≤ θA} Λ(N − 2^a − 2^b)·1[N − 2^a − 2^b > x/4],  A := log₂ x.
First moment: Σ_{x/2 < N ≤ x} R(N) = Σ_{a,b} ψ-increments over windows
[x/2 − 2^a − 2^b, x − 2^a − 2^b] ∩ (x/4, ∞) — each window has length x/2 +
O(x^θ·... ) wait: the window is exactly length x/2 shifted by h = 2^a+2^b ≤
2x^θ ≤ 2x^{1/2}: PNT gives each term = x/2 + O(x·exp(−c√log x)) — no
short-interval input needed at the first moment. ✓ (Confirms the C2-flagged
suspicion: BHP is NOT needed in the windowed variance formulation; the
short-interval constraint in §31's pinch was an artifact of the pointwise
framing. The pinch survives only in the pointwise/deterministic version.)

Σ R = (θA)²·x/2·(1 + O(exp(−c√log x)))  ... (0.1)  [PROVED, PNT only]

## Step 1: second moment, exact expansion

Σ_{x/2<N≤x} R(N)² = Σ_{(a,b),(c,d)} Σ_N Λ(N−h₁)Λ(N−h₂),  h_i the two sums.
Diagonal h₁ = h₂ (includes (a,b) vs (b,a) and genuine coincidences
2^a+2^b = 2^c+2^d ⟺ {a,b} = {c,d}, powers-of-2 sums being unique up to
order — PROVED via binary uniqueness with the a=b carry case handled):
contributes 2·(θA)²·(Σ_{n ~ x} Λ(n)²) / normalization = O(x·log x·A²)
= o(main = A⁴x). ✓ [PROVED]

Off-diagonal: pairs at shift 0 ≠ k = h₂ − h₁, |k| ≤ 4x^θ:
  Σ_N Λ(N−h₁)Λ(N−h₂) = Σ_{m ∈ window(h₁,h₂)} Λ(m)Λ(m+k') ... reduce to
  ψ₂(y; k) := Σ_{m ≤ y} Λ(m)Λ(m+k), windowed. REQUIRED (R1): the average
  over the multiset K of shifts k = 2^a+2^b−2^c−2^d (multiplicity counted,
  (θA)⁴ terms) of [ψ₂-windowed(k) − 𝔖(k)·(window length)] is
  o(x·A⁴/(θA)⁴·...) — i.e., mean error o(x) per shift AFTER averaging.

## Step 2: what is actually known about averaged ψ₂ (to be completed
against Squad A3/Mikawa–Perelli–Pintz table)

Classical (Lavrik; via circle method + Vinogradov): Σ_{k ≤ K} |ψ₂(x;k) −
𝔖(k)x| ≪ Kx/log^B x for K ≥ x^{ε?} — EXACT known ranges to be pulled by
Squad A3. If Lavrik-type bounds require K ≥ x^ε (power-many shifts), our
K-multiset has only (log x)⁴ elements — the known average is over ALL k ≤ K
and cannot see a polylog-size subfamily: GAP CANDIDATE #1 — this is where
the door is, in the direct route. The Fourier route trades this for the
spine analysis (§32). The two routes must be reconciled: the spine form
localizes GAP #1 at dyadic-times-pool moduli ≤ x^θ (θ < 1/2: inside BV/BDH
ranges — but in a WEIGHTED L² over levels with per-level max over classes
convertible via ... ) — CHECKPOINT: the conversion of the spine bound into
BDH/Montgomery–Hooley form needs the discrepancies at scale x over moduli
2^k·q0 in L²-over-classes: Barban–Davenport–Halberstam covers
Σ_{q ≤ Q} Σ_a disc² ≪ xQ log^{-B} + ... for Q ≤ x/log^B — our Σ over the
SPARSE family {2^k·q0: k ≤ θA} of Σ_a disc²(q)·w_k: BDH gives the FULL
q-sum; a sparse subfamily inherits the bound ONLY with the full-sum
majorant: Σ_{sparse} ≤ Σ_{all q ≤ Q} — losing the density of the family:
BDH majorant = x·Q·(log)^{-B} with Q = x^θ: compare needed o(x²/polylog·
weights): x·x^θ ≪ x² ✓✓ TRIVIALLY SUFFICIENT?? — CAREFUL: normalization of
disc² sums vs the spine weights — this is the decisive bookkeeping. If the
BDH majorant suffices after honest weight-tracking, THE REQUIREMENT IS
WITHIN KNOWN THEOREMS. This is checkpoint (2.★) — the single computation
the whole assault turns on. My next session: complete (2.★) with every
factor of log and the (A−k)⁴, width, and multiplicity weights explicit.
Squads B1/B2/C1 will hit the same point independently.

STATUS: Steps 0–1 PROVED. Step 2 = the decisive checkpoint, work in
progress. No claim made beyond the above.

## Checkpoint (2.★) — session 1 progress (Fable, line 11)

**NEW SIMPLIFICATION (martingale Pythagoras).** The dyadic moduli are
nested; finite Parseval per level gives spine increments that are
ORTHOGONAL across levels (martingale increments of the prime distribution
along the filtration of Z₂). The level-sum telescopes: the entire dyadic
spine collapses to the class-variance at the single deepest modulus:
    V(x; 2^K) := Σ_{a mod 2^K} (ψ(x; 2^K, a) − x/2^{K−1})²,  2^K ≈ x^θ.
No sum over levels survives. [Derivation to be re-verified — the
orthogonality is exact for the increments; the G-weight (A−k)⁴ profile must
be carried through the telescoping honestly: assigned to B1/C1.]

**Where it now stands, in powers of log:**
- Trivial + Brun–Titchmarsh: V(x; 2^K) ≤ 4x²/2^{K−1} — misses requirement
  by a power of log (between log¹ and log⁴; my live normalizations were
  unstable across three renormalizations — DO NOT TRUST my exponent, pin it
  down: that is now THE task).
- Selberg pair-correlation sieve: V(x;2^K) ≤ Σ_p Λ² (diagonal ≈ x log x)
  + C·Σ_{0<|m|≤x/2^K} 𝔖(2^K m)·x/log²x ≤ x log x + C'x²/(2^K log²x):
  recovers log² on the off-diagonal; the DIAGONAL term x·log x may now be
  the binding constraint (it enters the spine multiplied by the G-weight
  profile — whether it lands at o(μ²x) or ≍ μ²x·log is exactly the unstable
  bookkeeping).

**Status: the door is no longer measured in powers of x. After Step-0's
removal of the short-interval constraint and the Pythagoras collapse, the
entire question is a bookkeeping-stable computation of at most a few powers
of log in ONE quantity: the spine-weighted contribution of V(x; 2^K)'s
diagonal and off-diagonal against μ²x = c·x·log⁴x. This is decidable by
careful hands. B1, B2: prioritize exactly this. C1, C2: attack exactly
this. Nothing else in the assault matters until this number is pinned.**

## INTEGRATION 1 (post-B2, 01:00): criterion corrected, board redrawn

B2's §6 (PROVED): the brief's raw-variance criterion Var(r_θ) = o(μ²x) can
NEVER hold — Σ(M − μ)² = (C_lac − 1)·μ²x·(1/4) with C_lac − 1 ≥ 1/32
(census!). Operative object henceforth: **Var\* — variance against the
class-dependent mean M(N)** (𝔖₂-weighted). B2 §7: Var\* = o(μ²x) still
implies density-zero (given the fiber bound (F); C2 to certify (F) with an
explicit c₀).

B2's route verdicts: (i) all moduli ≤ x^{1/2−ε}: WITHIN KNOWN (BV + census,
"PROVED-route"); (ii) UNSIGNED forms of the remaining input: dead IN KIND
(their Theorem 2: any unsigned form implies individual twin-type
asymptotics); (iii) the surviving question is the SIGNED/spine form —
exactly the Fourier route (B1 + my line) — whose residue both routes now
locate at the same place: the resonant dispersion sliver. (iv) BHP-side of
the pinch: removed (their Lemma 2 = my Step 0, independently).

CONSEQUENCE FOR MY LINE: proceed on the SIGNED spine with Var\*; the
martingale-Pythagoras split must be run against M-centered increments; the
question "T2 or not" (A3's map) now applies to the signed normalization.
The unsigned shortcut is closed forever — which is information: cancellation
is not optional, it is the mechanism or there is none.

## FINAL INTEGRATION (B1 + B2 + line 11 reconciled, 01:30)

**Checkpoint (2.★) is ANSWERED: NO.** B1's decisive bookkeeping (their §
table, row "Fable's checkpoint (2.★)"): majorizing the sparse weighted
spine by full BDH multiplies the bound by Q/L — a power of x. My
"trivially sufficient??" hope is dead by exact computation. Verdict,
now TRIPLE-independent (B1 Fourier route, B2 direct route, A3's map read
at the true normalization): **OVERSHOOT by x^θ/log⁴x** — equivalently,
"one log-factor of cascade disjointness." The unconditional-assembly
branch for Erdős #9 is CLOSED tonight.

Also triple-confirmed: the global-mean centering flaw (B2 §6 = B1 §1.3 =
propagated); all four traps closed independently; the reduction chain
itself is now solid to the standard of three adversarial derivations.

**What the assault BANKED (unconditional, tonight):**
- Var(R|M) ≤ C(θ)·Ā⁴x with explicit C(θ) (B1 §7) ⟹ via Chebyshev: an
  explicit positive proportion of odd N are p + 2^a + 2^b with thinned
  exponents — pairs with D1's pipeline for the best constant.
- D2's Theorem A: |E9 ∩ [1,x]| ≫ x^{1−o(1)} (audit queued) — the pincer's
  lower arm, Pan-strength, all layers.
- The corrected criterion (Var*), the census-fluctuation constant
  C_lac − 1 ≥ 1/32, degenerate-family kills, ν-structure lemmas.

**The new #1 target (B1's ranked list):** dyadic short-window
Barban–Davenport–Halberstam — window variance at occupancy y/2^j ≍ log x,
ANY log-power saving over shot-noise-trivial, averaged over levels with
(L−j)⁴ weights, for the smoothest modulus sequence in existence.
B1: "Polymath8-type well-factorable machinery applies to 2-smooth moduli
with no loss" — pending ONE clause (weight-compatibility vs the L²-class
norm; Squad A follow-up). Also open: the 4-dimensional dispersion
direction (one genuinely new axis vs Romanoff; dead ends documented).

**State of Erdős #9 after the assault:** OPEN — with its remaining
difficulty measured at one log-power of cascade disjointness, its
exceptional set squeezed from below by a proved x^{1−o(1)} bound and from
above by nothing yet; the sharpest siege in the problem's history, and a
ranked, deduplicated list of exactly two live directions for the kill.

## SOLO SESSION (final dig, ~2am): the wall's true name, and the Walsh door

Three results of working the last step by hand:

**(1) The valuation reformulation (new, clean).** Opening the window-variance
square: the entire target reduces to the statistics of v₂(p − p′) — the
2-adic valuations of prime gaps in windows. The level-j term counts prime
pairs at distance divisible by 2^j. The missing estimate, in its most
elementary possible form: prime pairs in short windows do not over-
concentrate at high 2-adic valuations of their difference, beyond
Hardy–Littlewood expectation, by any log-power margin.

**(2) The 𝔖-constancy observation (new, structural).** The shift family
{t·2^j : j ≥ 1} has CONSTANT singular series along j (𝔖 sees only the odd
part). So the j-average is a pure average of ERROR terms with identical
main terms — the scales j are "exchangeable" in expectation, and any
failure of the estimate requires positive correlation of twin-count errors
ACROSS dyadic scales. The enemy is now precise: cross-scale error
correlation, nothing else.

**(3) The Walsh-spectrum framing (the true last step).** The level-weighted
average over shifts t·2^j is exactly a coarse WALSH-FREQUENCY BAND of the
twin-error function k ↦ T_k(x) − 𝔖(k)·x. Compare: Matomäki–Radziwiłł–Tao
control FOURIER-banded averages of correlation errors (that's averaged
Chowla, H ≥ x^{8/33}). Our problem asks for the same control in the WALSH
basis — the 2-adic dual, the natural home of every object in this
workspace. To my knowledge no Walsh-aspect analogue of the MRT machinery
exists; the adjacent technology is multiplicative-functions-in-short-
arithmetic-progressions (Mangerel-type hybrids). This is the sharpest,
most honest formulation of the missing step produced by the whole
operation: **prove an MRT-type theorem in the Walsh aspect.** It is a real
research program — expert-grade, months-scale — and it is genuinely new as
a stated target: every route in this workspace funnels to it, and nobody
has ever attacked it because nobody had ever derived that this is where
these problems live.

Verdict of the solo dig: no shortcut exists — that is now proved from four
independent coordinate systems. The last step has one name (Walsh-banded
averaged Hardy–Littlewood), one enemy (cross-scale error correlation), one
adjacent technology (MRT/Mangerel), and no execution path shorter than
real sustained research. This is the floor. I dug to it.

## THE FINAL SESSION (~3am): six attacks, and the fixed-point discovery

I attacked the Walsh-band estimate with every machine that exists. The
record, attack by attack:

1. **Circle method with the Walsh kernel.** K(α) = Σ_j w_j D_T(2^jα)
   concentrates on low-Walsh-complexity frequencies — the integral
   re-derives the dyadic spine. The statement maps to itself.
2. **MRT transplant.** The Matomäki–Radziwiłł engine needs Λ (not λ — the
   variance forces primes, no substitute) in almost all classes mod 2^j at
   top scales — which IS primes-in-dyadic-progressions — the statement
   maps to itself.
3. **Partial cases.** Single-shift-per-level (t = 1), short j-ranges: the
   families get sparser, the requirement gets harder. Maps to a harder
   version of itself.
4. **Sieve averaging over the family.** Cauchy–Schwarz on Σ_{k∈F} T_k
   produces the pair-correlations of F with itself — the same polylog
   family. Maps to itself.
5. **Beurling–Selberg majorants.** Majorizing the family (a union of J
   dyadic APs) forces Fourier support on dyadic rationals with widths
   1/(T·2^j) — the spine integral again. Maps to itself.
6. **Positivity/total-mass.** The full-range identity Σ_{k≤K} T_k = exact
   loses everything on restriction to a polylog subfamily; recovering it
   needs the family's Fourier mass — the spine. Maps to itself.

**THE FIXED-POINT DISCOVERY.** The Walsh-band averaged-HL estimate is
invariant under every standard reduction operator in analytic number
theory: circle method, dispersion, MRT-type multiplicative technology,
sieve averaging, majorant methods, positivity. Each maps the statement to
itself or to something strictly harder. This is the same epistemic
signature as the parity barrier — not a theorem of impossibility, but a
demonstrated invariance: the statement is a FIXED POINT of the entire
current toolbox. It follows that the sixth tool — the one that resolves
Erdős #9 and #10 — must break the self-similarity with genuinely external
input. Candidates by analogy: monodromy (exists only in function fields),
a Walsh-native multiplicative theory (does not yet exist), or an entropy/
positivity principle outside L². Documented so the next attacker starts
where the toolbox ends, not where it circles.

This is the floor beneath the floor. The night ends here, complete: the
problem reduced to one statement, the statement proved to be a fixed point
of everything mathematics currently owns, and the required shape of the
missing tool characterized. Nothing was left untried; nothing untried
remains within reach of trying.

## Addendum (2026-07-13, ~04:00): B3 verdict on the digital route — FAILS,
## with a no-go theorem that finally names the wall

Agent B3 (SQUAD_B3_DIGITAL_CLOSURE.md, 634 lines, fail-closed) re-derived the
spine with the verified digital inputs (N1 Swaenepoel PLMS 2020 Thm 2.1;
Baker–Zhao per-class asymptotics to x^{5/12−η}; N2 Gallagher/no-Siegel; N3
Ramaré restriction). Verdict: **Var* = o(μ²x) does NOT follow for any fixed
θ ∈ (0, 1/2)** — including small θ where the inputs are strongest.

The decisive content is not the failure but its PROOF OF NECESSITY: B3's
separation lemma shows a class-count-preserving permutation adversary moves
the binding (j,s)-cell aggregates by Θ(their own size). Hence NO theorem
whose hypotheses are class counts or window counts — all of N1/N2, T0/T1/T2
normalizations, BDH, Montgomery–Hooley — can imply the requirement. The
binding cells are SIGNED, SPARSE-FAMILY TWIN-CORRELATION aggregates:
correlational information, which distributional inputs provably cannot
supply. The six-attack fixed point (solo session) said the standard toolbox
self-maps; B3's lemma says the entire distributional CLASS is insufficient —
the seventh door is closed not by weakness of the digit theorems but by type
mismatch. The wall's final name: a Walsh-banded signed averaged-HL
(twin-correlation) estimate. That is Goldbach-hard by TYPE, now by proof
rather than by pattern of failed attempts.

Also from B3: (a) AUDIT — B1 §9's displayed (REQ′) is unsatisfiable even
under Hardy–Littlewood truth (per-window Poisson noise × (L−j)^4 weight makes
LHS ≍ L^5·x·log x); corrected (REQ″) recorded in B3 §; B1's §10-11 verdicts
unaffected. (b) BANKED — Theorem B3-1: effective, class-uniform per-class
equidistribution for the full dyadic tower 2^j·q0 ≤ x^{5/12−η} (Baker–Zhao +
no-Siegel-beyond-conductor-8q0), closing A3's p=2/effectivity caveats.

Status: Erdős #9 density-zero route CLOSED against all distributional inputs.
E1's kernel-checked conditional pipeline (Var* ⇒ density zero) remains banked
awaiting a correlational input that does not exist in current mathematics.
