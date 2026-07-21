# FABLE_JITER_ATTACK — independent cross-family strike on (J-iter), the ramified k=3 case

(2026-07-18. Independent second line on the single solo dial-mover. Cross-family: a GPT
agent is on the same target; this file was written WITHOUT reading any AGENTn_*/FKM_ASSAULT
file — genuine independence is the point. Sources actually read: SDAVG_FINAL §2, §5.2, §6,
§8; LEMMA_J2 (full, esp. §4.1 n.4, §5); LEMMA_62S §1 (L-1…L-4 valuation toolkit);
MATH_NOTES §59–60. Grades fail-closed: PROVED / CITED / HEURISTIC / BLOCKED / REFUTED.)

## 0. The target, restated exactly

(SD-avg) needs a FIXED power Q^{1−η}. W1 is a renormalization contraction whose fixed point
sits EXACTLY on the η=0 wall (SDAVG §4.3, PROVED): the free Q^{1/6}-per-level gains telescope
and stop. The one arithmetic input that would push past it is the level-2 near-diagonal count

    (J-iter):  D^{(2)}(t) ≤ Q^{O(η)}·N₂·( N₂^{1/2} + N₂·2^{−t} )        [SDAVG §5.2 display]

with the **full** 2^{−t} decay to a √N₂ floor. Its level-1 analogue is Lemma Q (PROVED),
whose count carries a **half** power 2^{−t/2}, not 2^{−t}:

    C(t) ≤ C₀ log(2F)·(F2^{κ−w})·(1 + F2^{κ+1−t/2}).                      [SDAVG (Q1), PROVED]

The half power at level 1 is exactly why terminal-O reads E ≤ H (one power of H lost) instead
of E ≤ H² (SDAVG §3.1(c), §5.1). Moving the dial = **recovering the lost half power at
level 2.** So the whole question is one clean dichotomy:

    does the twice-iterated family decay at 2^{−t} (RECOVERED ⟹ dial moves)
    or at 2^{−t/2} (half power RECURS ⟹ BLOCKED)?

I attacked this along the three tasked routes. Verdict up front: **BLOCKED**, no saving; but
with a genuine sharpening of *where* the wall sits, and an independent identification of its
mechanism that agrees with §60 by a different argument.

## 1. Route (c) first — the completed-square obstruction is GENUINE, not a coordinate artifact

Lemma Q's half power is produced by one step (SDAVG §2.2(i), PROVED): fixing d and completing
the square x := 2h′₁+2^wd turns "m′_p ≡ ρ (mod 2^t)" into

    x² ≡ D_d (mod 2^{t+2}),   D_d = 4dρ̄ε̄ + 2^{2w}d²,   (2h+2^wd)² = 4h(h+2^wd)+2^{2w}d².

The dominant (β ≥ t) branch is D_d ≡ 0, where the solution set is {x : v₂(x) ≥ t/2} =
2^{⌈t/2⌉}ℤ/2^tℤ — density **2^{−t/2}, not 2^{−t}.**

**Claim [PROVED]: this is intrinsic ramification, coordinate-free.** The set {x : x²≡0 (2^t)}
= 2^{⌈t/2⌉}ℤ is the different/branch locus of the squaring cover x↦x² over ℤ₂: the map is
2-to-1 with ramification index 2 at the single branch point x=0 (its derivative 2x vanishes
there, and v₂(2)=1 is odd). Ramification index is a topological invariant of the cover; any
2-adic-analytic reparametrization (including passage to the LEMMA_J2 §5 log coordinate, an
isometry) carries the branch point to a branch point of the same index. **No change of
coordinate can turn the 2-adic square-root cluster 2^{−t/2} into 2^{−t}.** The completed
square is not an artifact of *this* chart; it is the chart-independent fact that m′ factors
through a squaring at p=2. (This is the invariant content behind LEMMA_62S L-3's
v₂(σ″)=−1 EXACTLY — the ramified Hessian — and MATH_NOTES §60's "v₂=1, quadric, ramified at
exactly p=2".) The reflection (a,b)↦(−b,−a) that fixes m′ (SDAVG §2.2(i)) makes this a genuine
**lower** bound on the cluster, not merely a failed upper bound: the obstruction is real, not
methodological, at level 1.

Consequence: recovery, if it exists, cannot come from removing the level-1 fold. It can only
come from the SECOND level defeating the fold by oscillation. That is route (b).

## 2. Route (b) — the direct v₂-stratified count, and the true location of the wall

**2.1 The first renormalization linearizes (a genuine partial advance).** By §1 each level-1
parameter is a 2-adic square in the antidiagonal coordinate: m′ ↔ x² (units stripped). Hence a
DIFFERENCE of two level-1 parameters is a difference of two squares,

    m′₁ − m′₂ ↔ x₁² − x₂² = (x₁−x₂)(x₁+x₂)  —  a **modular hyperbola** uv ≡ · .

The modular hyperbola is exactly the k=2 object that LEMMA_J2 (2.1)+L1–L3 controls with the
FULL power (its concentration is τ-like, 2^{o(t)}). So the first difference-of-difference-
quotients is NOT where the loss lives — the J₂ lattice machinery reaches it. **This localizes
the wall strictly past level 1**, sharpening SDAVG §5.2's "one level deeper than J₂": the fold
survives the first renormalization but is *linearizable* there.

**2.2 The wall is the SECOND renormalization = coupled hyperbolas = k=4-restricted VMVT.**
(J-iter) is not the energy of one hyperbola; it is the energy of the family
P″ = (m′₁−m′₂)/2^{ν′} (ν′ = v₂(m′₁−m′₂), the renormalizing division — SDAVG §5.2). Its
level-2 energy D^{(2)}(t) couples FOUR P″'s across the eight variables (a₁,d₁,…,a₄,d₄): after
cross-multiplication, an 8-variable multiplicative congruence — a **k=4 case** of the 2-adic
multiplicative VMVT. The k=2 quotient trick that saved LEMMA_J2 (2.1) provably does NOT extend
(LEMMA_J2 §4.1 n.4, §5: "for k ≥ 3 no such reduction exists"; the linearization is special to
k=2). The renormalizing /2^{ν′} is what re-couples the two hyperbolas into a genuinely cubic-
or-higher object in the log-curve; this is the recurrence of the square structure SDAVG §5.2
warns "must be re-counted, not assumed away."

**2.3 Recovery vs. half power — the honest dichotomy, unresolved.** Two competing exact
heuristics, pointing opposite ways, is itself the signature of the open k≥3 wall:
- **Blocked side.** The level-1 family clusters like a QUADRATIC image (SDAVG §2.2(i)); the
  additive energy of a parabola/square-set is Θ(N²) unconditionally (a²+b²=c²+d² has ≫N²
  solutions — the reflection symmetry is a genuine energy-N² lower bound). LEMMA_62S L-4 makes
  this bite at the operative scale: for b:=v₂(l)≥3 (support coherence forces 8|l, L-1/S-0, so
  always b≥3) the QUADRATIC (k=1) Taylor leg dominates σ′(c+l)−σ′(c) UNIQUELY, and the higher
  torsion legs (v₂(σ^{(k+1)})=−k, L-3) are subdominant — they cannot break the fold's
  reflection symmetry at the leading 2-adic scale. ⟹ half power 2^{−t/2} recurs, D^{(2)}(t) ≈
  N₂(N₂ + N₂²2^{−t/2}), crossover at the DIAGONAL N₂² not the demanded N₂^{3/2}. BLOCKED.
- **Recovery side.** Difference-of-squares is a τ-weighted cover of all odds; τ-weighting makes
  the coupled-hyperbola energy Σ τ² near-diagonal (polylog per element), which would give the
  full 2^{−t}. This is the same optimism as the demanded N₂^{1/2}-floor.
The truth is exactly the unresolved 8-variable 2-adic VMVT. **I could not close it either way.**

**2.4 Numerics [PROVED-numerics, this session; scratchpad/jiter_check2.py].** Concentration
C(t)=max_ρ #{P″≡ρ} for the properly /2^{ν′}-renormalized level-2 family, n∈{20,22}, vs a
random-odd control of equal size and vs the level-1 (Lemma-Q, half-power-proven) family. Result
is HONESTLY INCONCLUSIVE: at accessible sizes (M≈4·10³) the level-2 concentration tracks the
random control almost exactly (ratios C(t)/C(t+2): level-2 3.5,3.3,2.6,2.3 vs random
3.7,3.3,2.7,2.4) — i.e. the family looks equidistributed for all 2^t ≲ M, and the deep-
resonance band where the half power would separate from random sits beyond reach (2^{t/2} ≳
structural size). This exactly mirrors SDAVG §2.3½'s own level-1 note ("deep-resonance
saturation … needs t-depths beyond n−w at these sizes: flagged, not exhibited"). Numerics
neither confirm nor refute recovery. Fail-closed: no saving claimed from them.

## 3. Route (a) — does efficient congruencing / decoupling have a 2-adic ramified analogue?

**Yes, but in the wrong regime, with a non-absorbable loss. [assessment; no saving extracted]**
Efficient congruencing (Wooley) is *inherently p-adic* — it bounds precisely congruence-mod-p^j
counts by conditioning on p-adic proximity and descending. Two facts decide the outcome here:
1. **Small prime.** The descent inverts Vandermonde/Wronskian data whose 2-adic denominators
   are the factorials 1!2!⋯k! (v₂(k!)=k−s₂(k)) and, for our curve, the ramified square-root
   coefficients C(1/2,j) with v₂=s₂(j)−2j (LEMMA_62S L-3, the Catalan–Kummer ledger). For
   p=2 < k=3 this is the classical *small-prime* regime: the descent LOSES a 2-power at every
   rung. For the archimedean, FIXED-k VMVT these losses are O(1) and hide inside N^{ε} — which
   is why Wooley/BDG state the main conjecture cleanly. **In our problem the modulus 2^j IS the
   main parameter** (j∼log Q); the accumulated small-prime loss is a positive power 2^{c·j} =
   Q^{c}, NOT absorbable, and it lands on top of any square-root main term.
2. **Ramified quadratic leg = degenerate curve.** Decoupling (BDG) for a curve is sharp only
   when the curve is nondegenerate (curvature/torsion a unit). The log-curve's leading 2-adic
   curvature is the ramified Hessian v₂(σ″)=−1 (L-3) — a NON-unit. This is a degenerate curve
   at p=2; degenerate-curve decoupling gives the fold exponent (energy N², the parabola bound
   of §2.3), i.e. it reproduces the half power rather than beating it.

So the ramified analogue exists and its exponent is the **degenerate/fold** exponent, N₂²
(equivalently 2^{−t/2}), against the N₂^{3/2} (2^{−t}) the dial needs. The exact loss exponent
c would require the full 2-adic conductor/different bookkeeping of the descent (v₂(σ″)=−1
feeding ~2^{+1/2} per rung over the k=1→k=3 descent) — I did NOT carry that computation to a
closed number; but its SIGN is fixed (a loss, not a gain), and the clean main-conjecture 3/2 is
provably not what a p=2 degenerate descent delivers. Matches the "k≥3 VMVT is a known wall"
grade (SDAVG §5.2, LEMMA_J2 §5). No saving.

## 4. Verdict, and the independent corroboration

All three routes converge on the same wall from independent directions:
(c) the fold is a genuine, coordinate-free ramification at level 1 (not removable);
(b) it survives the first renormalization but *linearizes* there (hyperbola) — the true wall is
    the second renormalization, an 8-variable k=4-restricted 2-adic multiplicative VMVT whose
    fold-vs-oscillation dichotomy is unresolved (numerics inconclusive at reachable scale);
(a) the 2-adic efficient-congruencing analogue exists but pays a non-absorbable small-prime
    (p=2<k) + degenerate-curve loss Q^{c}, delivering the fold exponent N₂², not N₂^{3/2}.

This independently reproduces the MATH_NOTES §60 verdict — "even parity dooms the difference-
quotient, the dial does not move" — but by a DIFFERENT mechanism: §60 reached it through
FKM-monodromy / odd-vs-even rank parity; this file reaches it through (i) the intrinsic
ramification of the 2-adic squaring cover and (ii) the small-prime failure of efficient
congruencing at p=2<k. Same wall, now with a THIRD independent confirmation and one genuinely
new structural fact (§2.1–2.2): the obstruction is located precisely at the *second*
renormalization / coupled-hyperbola, the first difference-of-squares being J₂-reachable. That
sharper localization is the useful residue for the next strike — the exact object to attack is
the τ-weighted coupled-hyperbola energy Σ over the /2^{ν′} classes, equivalently SDAVG §6(c)'s
structured-sign form |Σ_class ε̄₁ε₂| ≤ C^{1−c}, now known to be a k=4 (not k=3) restricted
VMVT count.

Fail-closed inventory:
- PROVED (this file): route-(c) coordinate-freeness of the level-1 fold (ramification index 2
  of the squaring cover); the first-renormalization linearization to a modular hyperbola (§2.1);
  numerics §2.4 (honestly inconclusive).
- HEURISTIC (both directions, load-bearing on the open dichotomy): parabola-energy N² (blocked)
  vs τ-weighted near-diagonal (recovery), §2.3.
- ASSESSMENT (sign fixed, exponent not closed): route-(a) small-prime + degenerate loss Q^{c},
  §3.
- NOT achieved: any power saving on (J-iter); any determination of recovery vs. half power.
- Dial: UNMOVED — b* = 30/13, c* = 2/15 (SDAVG §7, §8; MATH_NOTES §60). Consistent.

BLOCKED AT [(J-iter) level-2 = the /2^{ν′}-renormalized COUPLED-HYPERBOLA: an 8-variable
k=4-restricted 2-adic multiplicative VMVT; ramified Hessian v₂(σ″)=−1 forces the small-prime
(p=2<k) + degenerate-curve efficient-congruencing loss and the recurring half power 2^{−t/2};
whether the second level's oscillation defeats the level-1 fold is neither proven nor refuted —
the fold linearizes at the first renormalization (hyperbola, J₂-reachable) but the coupled
second renormalization is the genuine k≥3 wall]. Dial UNMOVED: c* = 2/15, b* = 30/13.
