# FABLE REENG S2 — route (B): re-engineering the variance pipeline around the shallow corner
(2026-07-18, night. TASK S2 of the §70 follow-up. Inputs read at display level this
session: LEMMA_W13_PROOF.md §§3–6, WGEN_PIECEWISE.md, W13_CONSOLIDATION.md,
PHASE2II_BLUEPRINT.md §§1–7, PHASE1_REQUIREMENT_CURVE.md §§2–3, SQUAD_B3_DIGITAL_CLOSURE.md
§§2, 4.3, 8, CONSTANTS_KAPPA_CF.md §§0–1, AUDIT_E9CONC.md, THEOREM_FB2.md §§0, 7,
FABLE_CORNER_VERDICT.md, ERDOS9_NEW_CANON.md, MATH_NOTES.md §70. Grades fail-closed:
PROVED / PROVED-route / CITED-W / HEURISTIC / REFUTED. Workspace read-only except this
file. NO PUBLISHING — standing directive.)

## 0. VERDICT UP FRONT

**Route (B) is VIABLE — at the demand side, not the proof side.** One mechanism
survives, and it is embarrassingly cheap:

> **EXPONENT-FLOOR RESTRICTION.** Replace the detector G(α) = Σ_{a∈E} e(2^aα),
> E = [2, L], by G_ε with E_ε := [⌈εA⌉, L], ε ∈ (2/15, θ) fixed (θ = 5/12, L = θA).
> Then EVERY frequency k ∈ 𝒦*_ε = (𝒩_ε − 𝒩_ε) ∖ ({0} ∪ 𝒟) has v₂(k) ≥ εA — the
> shallow small-j cells are EMPTY of the restricted pipeline's demand, because
> v₂(2^a(2^g−1) − 2^{a′}(2^{g′}−1)) ≥ min(a, a′) ≥ εA always (carries only raise v₂).
> Every consumed cell then has window y = 2^{j+s} ≥ x^ε, where the small-conductor/ζ
> slice of the §5.3–5.4 insertion is absorbed by the UNCONDITIONAL envelope
> b₀ = 30/13 (since b₀(1 − ϑ_j − ϑ_s) ≤ b₀(1−ε) < 2 ⟺ ε > 2/15).

Consequence (Theorem S2-1 below, PROVED-route pending checkpoints C1–C5):
**#9 density-zero ⟸ (DH-pow): the family density hypothesis in ε-form on
𝒲 = (1/2, 25/32), for 2-power conductors 2^i ≥ x^{ρ₀} only** (any fixed ρ₀ > 0;
choose ε = 2/15 + ρ₀ + δ). The famous-hard ζ half of §70's reduction — restricted
ζ-DH plus fixed-small-conductor DH — is ELIMINATED from the hypothesis. What remains
is exactly the half the program's own machinery attacks (Summit 1 / GM2 / FB-2 dials,
all of which live at power-of-x conductor and "none available at ζ", THEOREM_FB2 §7).

Everything else in the tasked list dies, each with a display:
(iii) averaged/L²-in-T DH — **REFUTED** three ways (§3); (i) coarse-from-fine
re-indexing at fixed window — **REFUTED** (§4, the χ₀ component is intrinsic to the
cell statement); (iv) sieve/Fourier substitution at coarse moduli — **REFUTED** (§5);
(ii)'s consumer-side variant (fixed-c + small-K Chebyshev) — dead for density ZERO,
kept only as the partial-density insurance the canon already books (§6).

The structural reason only the demand-side move works is new and worth banking on its
own (Theorem S2-2, §2): **the statement W(c) at a cell with window y = 2^{j+s} already
implies the classical Selberg-integral bound ∫(ψ(u+y)−ψ(u)−y)²du = o(xy²)** — so for
y = x^{o(1)} the statement family {W_c : c → 0} contains the open
primes-in-almost-all-short-intervals problem below the Guth–Maynard record x^{2/15+ε},
independently of how W(c) is proved. No re-engineering of the PROOF of W(c) can dodge
ζ; only not-demanding short-window cells can.

---

## 1. The surviving mechanism, in full

### 1.1 Where the corner demand actually comes from [CITED-W]

B3 §2 (PROVED there): Var* ≤ o(Ā⁴x) + 4|𝒥*| with

    𝒥* = Σ_{j,s} Σ_{k∈𝒦*_{j,s}} ν̃(k)Ĉ*(k),   𝒦* = (𝒩−𝒩) ∖ ({0} ∪ 𝒟),

and (B3 §2.1, verbatim): "The frequencies are k = 2^a(2^g−1) − 2^{a′}(2^{g′}−1):
j = min(a, a′) generically and j + s = max(a+g, a′+g′) + O(1)." The exponent set is
ℰ = {(a,g): a ≥ 2, g ≥ 1, a+g ≤ L} (B3 §2, the (E)-expansion). **The shallow small-j
cells are populated solely because the grid starts at a = 2.** Nothing downstream
requires small exponents: the detector's job is r(N) > 0 ⟹ N representable, and any
sub-grid witness is a witness.

### 1.2 The restricted pipeline

Fix ρ₀ ∈ (0, θ − 2/15) and ε := 2/15 + ρ₀ + δ, δ > 0 small. Define
E_ε := {a ∈ ℤ: εA ≤ a, pairs constrained as in B1 so that 2^a + 2^b ≤ 2x^θ},
G_ε(α) := Σ_{a∈E_ε} e(2^aα), Ā_ε := |E_ε| = (1 − ε/θ)L(1+o(1)) = Θ(A),
R_ε(N) := ∫₀¹ S(α)G_ε(α)²e(−Nα)dα, M_ε(N) := ∫ S*G_ε²e(−Nα)dα.

**(a) [PROVED, one line — the load-bearing new fact].** Every
k = 2^a(2^g−1) − 2^{a′}(2^{g′}−1) ≠ 0 with a, a′ ≥ εA lies in 2^{⌈εA⌉}ℤ, since each
summand does; binary carries only increase v₂. Hence v₂(k) ≥ εA: the restricted cell
system 𝒦*_ε{j,s} is supported on { (j,s) : j ≥ εA, j+s ≤ L } and every consumed cell
has window y = 2^{j+s} ∈ [x^ε, x^θ]. The corner {ϑ_j + ϑ_s < 2/15} of §70 is EMPTY.

**(b) Variance chain.** B1's windowed Parseval and (E)-expansion are grid-shape-
agnostic: Var*_ε := Σ_{N∈𝒲}(R_ε − M_ε)² ≤ ∫|S̃|²|G_ε|⁴, and the expansion
∫|S̃|²|G_ε|⁴ = Ā_ε²Ĉ*(0) + 4Ā_ε·ReΣ_{ℰ_ε}Ĉ*(2^a(2^g−1)) + 4∫|S̃|²(Re W_ε)² runs
verbatim (W_ε the restricted off-diagonal). Term 1 ≤ 1.51Ā_ε²x𝓛 ✓; Term 2 and the
degenerate part re-run B1 §6 on the sub-grid (checkpoint C1). Core: 𝒥*_ε on cells
j ≥ εA.

**(c) (REQ″_ε) and P2-1.** The completed hierarchy
Σ_{j≥εA} Σ_{s≥3} s²2^{−s}|Φ_{j,s}| = o(Ā⁴x) suffices exactly as in B3 §4.3 (the
completion device and the s²-cell charge are unchanged; the cell set shrank).
Theorem P2-1's split at s = cA runs verbatim: shallow stream
Σ_{j≥εA}Σ_{s<cA} K s²x ≤ K(1−ε/θ)(c/θ)³·L⁴x/3·(1+o(1)) → 0 as c → 0; deep stream
needs (W_c) on the RESTRICTED tower {j ≥ εA, s ≥ cA, j+s ≤ θA} for every fixed c > 0.

**(d) W-GEN-STRAT: conductor-stratified insertion [PROVED-route, mechanical].**
LEMMA_W13_PROOF §5.3 already regroups zeros at level 2^j by primitive conductor level
2^i, i ≤ j. Replace the single exponent b by a per-level charge: slice i is inserted
at product 2^i·T₁ ≤ 2^i·x/y = x^{1+ϑ_i−ϑ_j−ϑ_s}, so slice i absorbs iff

    sup_σ b_i(σ)·(1 + ϑ_i − ϑ_j − ϑ_s) < 2.

- **ϑ_i < ϑ_j + ϑ_s − 2/15 (in particular all i with ϑ_i ≤ ρ₀, since ϑ_j ≥ ε =
  2/15 + ρ₀ + δ): UNCONDITIONAL** via the banked envelope sup b_env = b₀ = 30/13
  (ERDOS9_NEW_CANON §5 envelope; ζ itself = the i = 0 slice at height
  T₁ = x^{1−ϑ_j−ϑ_s} ≤ x^{1−ε}, where b₀(1−ε) < 2). The WGEN_PIECEWISE §§2–4
  quantifier flow (σ-varying b, ε-absorption on pieces bounded away from σ = 1,
  log-power edge piece, octave absorption, β = 1/2 boundary) applies verbatim with
  the product exponent 1−ϑ_s replaced by 1+ϑ_i−ϑ_j−ϑ_s; the j-uniformity identity is
  unchanged. The geometric sum over i costs one log, exactly as §5.3's imprimitivity
  remark.
- **ϑ_i ∈ [ρ₀, ϑ_j]: charge the hypothesis** (DH-pow) below, in ε-form (legitimate:
  𝒲 is bounded away from σ = 1; WGEN_PIECEWISE §6's absorption arithmetic).
- σ ≥ 25/32: FB-2 tier (ii) covers the family slices pending its listed debts (+G5);
  29/37 unconditionally-modulo-debts. ζ at σ ≥ 25/32 is Bourgain (CITED). So 𝒲
  shrinks to (1/2, 25/32) as in W-DH‴.

**(DH-pow).** For every ϵ > 0: Σ_{χ mod 2^i} N(σ,T,χ) ≪_ϵ (2^iT)^{(2+ϵ)(1−σ)}
uniformly for σ ∈ (1/2, 25/32), T ≥ 2, and 2^i ≥ x^{ρ₀} (equivalently: conductor a
fixed positive power of the insertion product — the small-q/large-T corner is excised).

**(e) Consumer.** R_ε detection + E9-CONC's τ-uniform Chebyshev: mean
M_ε(N) = Ā_ε²𝔖₂^{(P)}(N)(1+o(1)) (checkpoint C2), 𝔰-floor machinery unchanged,
Var*_ε = o(Ā_ε⁴x) ⟹ d̄(E9) = 0 as in the E1 pipeline.

### THEOREM S2-1 (restructured reduction; PROVED-route pending C1–C5, audit mandatory).
For any fixed ρ₀ > 0: (DH-pow) ⟹ W(c) for every fixed c > 0 on the restricted tower
⟹ Var*_ε = o(Ā_ε⁴x) ⟹ **d̄(E9) = 0.** No hypothesis at ζ, and none at any conductor
below x^{ρ₀}, is consumed anywhere.

### 1.3 Checkpoints (the honest cost; all bookkeeping-shaped, none new-mathematics)

- **C1** B1 §§1–6 re-run on E_ε: h_{ab} ≤ 2x^θ < x/4 window fact (unchanged), Term-2
  and 𝒟-block constants (Σ₂-type sums are sub-grid-monotone; expect only the
  (1−ε/θ)-power rescalings).
- **C2** Census on a shifted exponent interval: M_ε main term and the 𝔰_S floors.
  The full pipeline already uses an interval [2, L] ≠ [0, A]; the census sums are
  interval-shape-agnostic averages of c_q-orbits — but partial-orbit effects for
  q ≤ P with d_q ≫ A must be re-checked on the shorter interval (same issue class as
  the banked B1 §5.2, not a new one).
- **C3** B3 §2 cell census on 𝒦*_ε (level masses c_j(L−j)³ now start at j = εA; the
  ν̃-descent is verbatim; total mass ≍ Ā_ε⁴ ✓ shape).
- **C4** W-GEN-STRAT write-out = WGEN_PIECEWISE §2 with per-level b_i as in 1.2(d);
  plus the §4 checkpoints (octave absorption sup b(σ)(1−σ) < 3/2, β = 1/2 boundary,
  β* exceptional discharge — all b-free or slice-uniform, expected verbatim).
- **C5** E9-CONC/E1 consumer re-run at Ā_ε (constants scale by (1−ε/θ) powers).

Failure-risk assessment (fail-closed): the only step with any conceivable analytic
content is C2 (partial orbits on the shortened interval); it is shared with the
already-banked full-grid derivation and is census arithmetic, not L-function input.
Filters (canon §4): Filter 1 ✓ (windowed correlational currency, windows
[x^ε, x^θ] < 2^K frozen scale — the separation lemma does not see it); Filter 2 ✓
(enters via (REQ″_ε)/P2-1, declared); Filter 3 ✓ (asymptotics beyond parity sourced
from zero-density at named conductors).

### 1.4 What (DH-pow) buys structurally

- §70's reduction was [family DH at large conductor] AND [restricted ζ-DH + fixed
  small-conductor DH]. Theorem S2-1 deletes the second conjunct. The residue is the
  half with genuine program dials: FB-2 §7's three family levers (coset budget
  X = 2^{j−i}(1+T), 6₂-S Weil-grade kernels, E(A)-sharpened FC-1), GM2/Summit-1's
  large-values target, conductor-coset subdivision — every one of which is
  power-conductor machinery and "none available at ζ".
- Partial-progress calculus improves: any envelope value b* < 30/13 achieved at
  power conductors (Summit 1's δ > 0) now feeds a WIDER unconditional region of the
  restricted tower via 1.2(d) with NO ζ-side obligation; b* → 2 at power conductor
  alone completes #9.
- The GM-collision no-go (canon §3.7, subdivision cannot pass 30/13) and the S3/B3
  cliffs are untouched: they constrain the family half, which remains the open half.

---

## 2. THEOREM S2-2 — the corner is intrinsic to the STATEMENT family {W_c: c → 0}

**Statement.** Let (j,s) be a tower cell, y* := 2^{j+s}, y′ := 2^j(2^s−1). If
Φ_{j,s}(x) ≤ ξ·2^sx with 2^s ≥ x^{ϑ_s}, then

    ∫_{I}(ψ(u+y′)−ψ(u)−y′)² du ≪ ξ·x y*² + x y*²·𝓛²·(𝓛/2^s + 2^{−2s}𝓛²) = (ξ+o(1))·xy*².

**Proof (PROVED, using only banked pieces).** §3.1's exact identity:
B_{j,s} = Ĉ*(0) + Φ_{j,s}, B_{j,s} = 2^{−s}Σ_n G(n)², G(n) = Σ_{t<2^s}Λ̃(n+2^jt).
Anchored full windows: for every k, Σ_{a=0}^{2^j−1} G(a+2^jk) = Σ_{m=2^jk}^{2^jk+y*−1}
Λ̃(m) exactly (each m counted once). Cauchy–Schwarz over the 2^j classes:
(Σ_m Λ̃)² ≤ 2^j Σ_a G(a+2^jk)², and summing over k, Σ_k (anchored Λ̃-window)² ≤
2^j·Σ_n G(n)² = 2^{j+s}B = y*(Ĉ*(0) + Φ) ≤ y*(1.51x𝓛 + ξ2^sx). Pass to sliding u
(edge intervals of length ≤ 2^j, ψ-mass ≤ 2^j𝓛 crude, cost x·2^{2j}𝓛² = xy*²𝓛²/2^{2s});
replace Λ̃-window by ψ-window − y′ via the model's full-window mass y*(1+O(𝓛^{−7}))
(§4.2 even-pairing + §4.3 χ₀-arithmetic, banked) and Gibbs tails (§4.2). Collect:
the display. ∎

**Consequences [PROVED given S2-2; the structural finding of this task].**
1. (W_c) for all c > 0 — the hypothesis family Theorem P2-1 consumes — implies the
   Selberg-integral bound o(xy²) for EVERY y = x^{c′}, c′ > 0 (take j = 2). The
   current world record for that classical statement is y ≥ x^{2/15+ε}
   (Guth–Maynard's b₀ = 30/13 through exactly this mechanism; the workspace's own
   dial c* = 1 − 2/b₀ = 2/15 IS that record, and the j = 0 calibration
   "reproduces the classical Selberg–Huxley x^{1/6+ε} exactly" — LEMMA_W13_PROOF
   §2.2). So any proof of W(c) with c < 2/15, BY ANY METHOD, improves the classical
   almost-all-short-intervals record; and W_{c→0} implies it at every positive
   exponent — for which no route other than ζ-zero-density with b → 2 on 𝒲 exists
   in the literature.
2. Hence the §70 corner is a property of the DEMAND {W_c}, not of the W13 proof:
   proof-side re-engineering (mechanisms (i)/(iii)/(iv)) is chasing an invariant.
   The only degree of freedom is to stop demanding short-window cells — which is
   possible (§1) because the detector grid, not the problem, populated them.

---

## 3. Mechanism (iii) — zero-density averaged over T / L²-in-T input: REFUTED

The tasked question: "the (D_b) insertion happens inside a mean square; determine
whether pointwise-in-T DH is genuinely needed or an averaged form suffices."
Answer: **pointwise is needed; every averaged weakening collapses to it.** Three
independent displays:

**(iii-a) T-monotonicity [PROVED, one line].** The insertion site is (5.2.1) →
§5.4: "𝓛∫_{1/2}^{1−η} x^{2(σ−1)} N_{2^j}(2T₁,σ)dσ + x^{−1}N_{2^j}(2T₁,1/2)" per
dyadic block. Suppose only a T-averaged bound (1/T)∫_T^{2T} N_q(σ,t)dt ≤ M(σ,T) were
hypothesized. Since N_q(σ,·) is nondecreasing, N_q(σ,T) ≤ (2/T)∫_{T}^{3T}N_q(σ,t)dt
≤ 6·M(σ,3T/2)-scale: any averaged-in-T density statement of a given strength IS the
pointwise statement of the same strength up to absolute constants. There is no weaker
"mean-value over T" form of a zero-COUNT. (This kills the literal reading of (iii).)

**(iii-b) The sign structure is already spent before (D_b) enters [PROVED-route].**
The chain §5.1–§5.2 converts ∫_{I_x}|W̃_χ|²du — a genuine L²-in-u average over
|I_x| ≍ x — through the Selberg pair integral J(ρ,ρ′) ≪
x^{β+β′−1}m(γ)m(γ′)/(1+|γ−γ′|) into (5.2.1)'s Σ_χΣ_ρ x^{2β−1}m(γ)², a POSITIVE
functional of the zero-counting measure. All off-diagonal oscillation the u-average
can harvest is harvested in the 1/(1+|γ−γ′|) factor; that harvest is exactly what
makes the method's j = 0 output the CLASSICAL Selberg-method threshold (x^{1/6+ε}
under Huxley, x^{2/15+ε} under GM — §2.2's calibration). Asking for a further
"almost-all-T" gain inside the mean square is asking to beat the classical
Selberg–Saffari–Vaughan–Huxley method at ζ itself with no new input — precisely the
open classical problem, by S2-2 §2 above not a reformulation but the same statement.

**(iii-c) No almost-all-in-cells escape: damage is window-uniform [PROVED
arithmetic].** In (5.2.1) the weight is m(γ)² = min(y, x/(1+|γ|))². For a zero block
at (σ, T₁) and any cell with y ≤ x/T₁, the block's contribution is
𝓛²x^{2σ−1}·y²·N(σ,2T₁) against budget xy²: the RELATIVE damage
𝓛²x^{2σ−2}N(σ,2T₁) is y-INDEPENDENT. A single zero configuration allowed by current
unconditional knowledge — N(7/10, T₁) ≍ T₁^{9/13} at T₁ = x^{13/15}, permitted by
b₀ = 30/13 — therefore damages EVERY cell with y ≤ x^{2/15} simultaneously by the
factor 𝓛²·x^{(9/13)(13/15)}·x^{−3/5} = 𝓛². No reweighting of cells, no
almost-all-cells statement, and no T-block averaging separates the corner cells:
they all fail together against the same hypothetical zeros. The consumption at the
corner is genuinely pointwise-in-T ζ-DH on 𝒲, exactly as §70 recorded.

Verdict (iii): **REFUTED** as a corner-closer. (Its true content — that the u-mean
square is stronger than pointwise ψ estimates — is already fully priced into the
pipeline: it is why the threshold is 2/15 and not 7/12.)

---

## 4. Mechanism (i) — re-index the tower, coarse from fine: REFUTED as stated;
## its salvageable core IS §1

Head-on, per the tasking: the small-conductor primitives persist at every level
(§5.3 charges all levels; §5.1 keeps ζ's zeros in the counted family), so the
question is whether the SHALLOW-CELL consumption can be re-routed through fine
levels.

- **The χ₀ component is intrinsic to the cell, not to its indexing [PROVED].** The
  Cauchy–Schwarz step in S2-2's proof shows the class-AVERAGE (= plain window sum =
  ζ-content) is a lower bound inside B_{j,s} however the comb is decomposed:
  Σ_{a}|G_a|² ≥ φ(2^j)^{−1}|Σ_a G_a|² is orthogonality's χ₀ term, and all terms are
  nonnegative. Any re-indexing (splitting the level-j comb into level-j′ > j combs
  plus shifted combs, additively twisted characters, martingale/coset regrouping)
  re-expresses the same nonnegative decomposition; the window length y = 2^{j+s} —
  which is what sets the ζ height T₁ = x/y — is a property OF THE CELL. Coarse
  congruence information cannot be "derived from fine levels" at smaller height:
  finer moduli refine the class structure, never the window.
- What CAN be done is to not have coarse cells at all — but the cells are indexed by
  v₂ of the actual frequency set 𝒦*; the only way to empty small j is to change 𝒦*,
  i.e., the exponent grid. That is §1. So mechanism (i)'s salvageable content
  coincides with the surviving mechanism, and its "re-indexing" framing is a dead
  end: **REFUTED as stated; superseded by §1.**

---

## 5. Mechanism (iv) — sieve or Fourier substitution for the coarse moduli: REFUTED

At a corner cell the demand is an ASYMPTOTIC with error o(2^sx) against a main term
the sieve bounds only up to the constant c₁ (P2ii §2.4, verbatim: "upper bounds of
the right order are free and useless — they ARE the sieve"). Three closures:
- Sieve substitution: any sieve-grade input at the corner reproduces the c₁-stream
  that P2-1's shallow split already books; by Filter 3 (canon §4) a sieve bound
  cannot supply the twin-type asymptotics the cell needs — parity.
- Fourier substitution: at j = O(1) the coarse structure is O(1) additive/
  multiplicative characters mod 8 — the 𝓧₈ set, which the blueprint (§1.3, §2.3)
  already routes to main terms; there is no cancellation resource in a bounded
  character set, and the residual demand after routing IS the windowed ζ variance
  (S2-2). For y < x^{1/6} the blueprint itself records "no separate treatment
  exists" (§2.3) — and S2-2 shows why none can: the demand is the open classical
  statement.
- Signed-identity substitutions died independently on the uncancelled S3 block
  (canon §3.3), whose scope covers exactly the shallow-occupancy signed route.
Verdict: **REFUTED.**

---

## 6. Mechanism (ii) — is P2-1's c → 0 truly necessary? Split verdict

**(ii-a) Modified functional at the SAME grid (weighted variance, different
smoothing y, cutoffs): REFUTED-heuristic.** Var* = ∫|S̃|²|G|⁴ is a positive
integral; the corner cells are the near-resonance annuli dist(α, a/2^j) ≍ 2^{−j−s}
with j small. Any second-moment detector over the full grid keeps |G|⁴'s Θ(1)-share
octave profile around deep 2-adic rationals (lacunary partial-sum growth is what
makes each s-shell carry ≈ s² mass — B3 §2.1's measured 3s²), and by the
window↔arc-width duality every reweighting that preserves detection (mean → ∞ with
exponents reaching down to o(A)) re-creates windowed prime-variance demands at
y = x^{o(1)} — which S2-2 prices as the open ζ problem. The one reweighting that
ESCAPES this is the one whose support avoids small exponents entirely — §1. (Also
checked: sparse sub-grids S with gaps g: mean ≍ (A/g)²/𝓛-scale forces g = o(A)
whenever the mean diverges, hence genuine shifts at ϑ_s = O(g/A) = o(1) — sparsity
alone does NOT empty the corner; the FLOOR does. HEURISTIC-graded scan, not a
theorem; recorded to prevent re-spend on "lacunary detector" variants.)

**(ii-b) Weaker conclusion at the corner (fixed c + a cleverer consumer):** dead for
density zero at current pricing. Only K = κc₁ is consumed (CONSTANTS §1.1); provable
K ≤ 3.0·10³, realistic ≤ 2.0·10², honest floor ≈ 1–3 (AUDIT_E9CONC D1), break-even
against D1 is K ≤ 1.9146, and ANY fixed K > 0 yields a positive density bound, never
zero — Chebyshev with Θ(1)-variance cannot reach o(1) exceptional density. Not a
completion route; remains what the canon already lists (§3.4, window (1, 1.91) not
excluded for beating D1's 26.95% only). **REFUTED as a route-(B) closer; unchanged
as partial-density insurance.**

**(ii-c) Weaker per-cell demand (almost-all-T, mean-over-T, log-savings) at the
corner:** collapses into (iii-a)/(iii-c). The corner needs the σ = 7/10-window
exponent, a power; log-power savings never bridge x^{1/80}-scale gaps (WGEN_PIECEWISE
§0.2's display: "If b(σ)(1−c) − 2 > 0 anywhere with 1−σ ≥ const, the integrand is a
positive power of x and (CORE) fails"). **REFUTED.**

**(ii-d) The demand-side restriction — the c → 0 diagonal is kept, the CELLS it runs
over are changed: VIABLE = §1.** Note P2-1 itself is untouched (its proof "uses
nothing about HOW (W_c) is proved", blueprint §5.2 remark (d)) — and nothing in it
requires the cell system to reach j = 2; it consumes whatever cell system the
B1/B3 expansion emits, which the detector grid controls.

---

## 7. RANKING (value × certainty), and hand-offs

1. **Exponent-floor restriction (Theorem S2-1)** — PROVED-route at the demand level;
   converts §70's reduction to "#9 ⟸ (DH-pow) at power conductor only", deleting the
   ζ half. Hand-offs: (α) adversarial audit of §1.2(a)–(e) + S2-2; (β) checkpoints
   C1–C5 (one bookkeeping session each; C2 first — it is the only one with
   conceivable content); (γ) fold into ERDOS9_NEW_CANON only after audit (this file
   is PENDING-AUDIT; canon discipline).
2. **Theorem S2-2 (intrinsic ζ-content of {W_c})** — bank as a cliff for the no-go
   map: "any pipeline whose demanded cells include windows x^{o(1)} contains the
   sub-2/15 Selberg-integral problem; W(c) below the current record c* = 1 − 2/b₀
   improves the classical almost-all record by the same margin." Prevents all future
   proof-side re-spend on the corner.
3. **(iii)/(i)/(iv)/(ii-a,c)** — REFUTED with displays (§§3–6); record in the canon
   §3 cliff list on audit.
4. **(ii-b)** — unchanged canon status (partial-density insurance only).

Open flags out of this note: F1 — (DH-pow)'s exact quantifier over the conductor
floor (fixed ρ₀ > 0 chosen before x, hypothesis uniform in T: stated so in §1.2;
an x-free reformulation "q ≥ (qT)^κ" is equivalent for the consumed range and
cleaner for the horde). F2 — whether FB-2's coset-budget dial (§7.1 there) can
prove (DH-pow) on a sub-window of 𝒲 at large ρ₀ first (natural first probe: the
consumption at ρ₀ close to θ needs the hypothesis only for ϑ_i ∈ [ρ₀, θ], a thin
conductor wedge). F3 — C2's partial-orbit census on the shortened interval.

NO PUBLISHING — vault only.
