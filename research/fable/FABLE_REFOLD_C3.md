# FABLE_REFOLD_C3 — CHECKPOINT C3: the 𝒦*_ε cell census, complete write-out

(2026-07-21, session b3ba2db7; refold work-list item C3 of MATH_NOTES §95 /
FABLE_CENSUS_VERDICT §5.2, executing FABLE_REENG_S2_ROUTES §1.3's checkpoint C3 and
FABLE_S21_VERDICT §6.3's "𝒦*_ε cell census write-out; v₂ argument done". Inputs read
in full this session: FABLE_CENSUS_VERDICT.md, FABLE_CENSUS_R1.md, FABLE_CENSUS_R2.md,
FABLE_CENSUS_CAVEAT.md, FABLE_REENG_S2_ROUTES.md, FABLE_S21_VERDICT.md; at display
level: SQUAD_B3_DIGITAL_CLOSURE.md §§2–4, FABLE_S21_A1.md §§1–2, FABLE_S21_A3.md §3,
FABLE_CENSUS_R3.md §§1, 4, App. C, MATH_NOTES §95. Machine verification this session:
scratchpad/c3_check.py — 34 asserts, exact integers/Fractions wherever a constant is
stated exact, ALL PASS (log in §6); includes an independent FIFTH implementation of
the Fermat-block enumeration and a fresh 2·10⁴-sample re-run of the v₂-floor check.
Grades fail-closed: PROVED / PROVED-route / NUMERICAL-exact / NUMERICAL / CITED-W /
GAP. Workspace READ-ONLY except this file + scratchpad. NO PUBLISHING — vault only.)

## §0. VERDICT UP FRONT

**Checkpoint C3 is DISCHARGED: written out in full below.** The content, in one
paragraph: the restricted detector's variance core 𝒥*_ε admits the SAME exact
(j, s)-cell organization as the full grid (Definition C3.1 = B3 §2.1 verbatim), and
the cell-census theorem (Theorem C3, §3) holds with three changes only, all in the
favorable direction: (i) the cell support is truncated to j ≥ ⌈εA⌉ — the v₂-floor
argument, DONE and machine-checked per FABLE_CENSUS_VERDICT/FABLE_S21_VERDICT §2(b),
is restated with its complete proof in §3.1; the §70 corner {ϑ_j + ϑ_s < 2/15} is
EMPTY of 𝒦*_ε and every consumed cell has window y = 2^{j+s} ∈ [x^ε, 4x^θ];
(ii) each restricted level-j cell is a SUBSET of the full-grid cell, so every banked
per-cell majorization is inherited verbatim (sub-grid monotonicity, A1 §1.2); (iii)
the level masses c_j(L−j)³ now run over j ≥ ⌈εA⌉ only, with exact total
Σ_{j≥⌈εA⌉}(L−j)³ = Ā_ε⁴/4·(1+o(1)) — the (REQ″_ε) normalization o(Ā_ε⁴x) is the
correct budget, and the ν̃-descent is verbatim (ν̃ ≤ 48 off 𝒟). The two-stream split
re-runs with every constant displayed (§3.5): diagonal stream O(xL²) — two powers of
log to spare; sieve stream (κc₁/12)·Ā_ε⁴x — the Θ(1) wall, exactly as on the full
grid, discharged to (REQ″_ε)/P2-1/(W_c) as before. The census interface of the
restricted pipeline (§4) consumes the REPAIRED joint constants of record verbatim:
M_ε(N) = Ā_ε²·𝔖₂^{joint,(P)}(N)·(1+o(1)) (VERDICT block 4.E), the R1 §4.4 table
(τ = 0.8, ε_V = 0.2, c_F = 0.64, δ_total ≤ 0.0273 + certified 11.0% mass form), and
the R2 §4 floor-positivity chain with the ledger 176380 + 5760 = 182140 < 184320,
margins 2180/7940/14472 — **all ledger arithmetic and all finite objects re-verified
exactly this session (§6), zero discrepancies.** C3 is bookkeeping, not a closure:
(REQ″_ε) remains the open demand, and the fixed-pool census constants yield an
explicit positive density BOUND, not d̄ = 0 (§5). Dial: b* = 30/13 at σ = 7/10,
c* = 2/15 — UNMOVED.

---

## §1. Setup: the restricted pipeline objects [all banked; citations at each display]

Currency of SQUAD_B1 §1 / SQUAD_B3 §2 / FABLE_S21_VERDICT §4 (RED-ε normalization;
the banked L = ⌊θ(A−1)⌋ variant differs by O(1), absorbed by every (1+o(1)) below):

- x large; A := log₂ x; θ := 5/12; L := ⌊θA⌋; 𝓛 := log x (so 𝓛 ≍ L ≍ A).
- Fix ρ₀ ∈ (0, 17/60) and δ > 0 small; **ε := 2/15 + ρ₀ + δ** (note θ − 2/15 = 17/60,
  re-verified exact). NAME COLLISION GUARD: this ε is the EXPONENT FLOOR. The
  Chebyshev half-width of R1 §4.4 (banked there as "ε = 0.2") is written **ε_V**
  throughout this file. The two are unrelated.
- Restricted grid E_ε := {a ∈ ℤ : ⌈εA⌉ ≤ a ≤ L}; Ā_ε := |E_ε| = (1 − ε/θ)L·(1+o(1))
  = Θ(A). At ρ₀, δ → 0: ε/θ = (2/15)/(5/12) = 8/25 and 1 − ε/θ = 17/25 (exact,
  re-verified).
- J := (x/4, x]; 𝒲 := (x/2, x]; S(α) := Σ_{n∈J} Λ(n)e(nα);
  G_ε(α) := Σ_{a∈E_ε} e(2^aα); R_ε(N) := ∫₀¹ S G_ε² e(−Nα)dα;
  S* := the P = log¹⁰x major-arc model (B1 §5.1); S̃ := S − S*;
  M_ε(N) := ∫ S* G_ε² e(−Nα)dα; Ĉ*(k) := ∫₀¹ |S̃(α)|² e(−kα)dα,
  Ĉ*(0) ≤ 1.51·x𝓛·(1+o(1)) [B1 §4 Term 1].
- Exponent-pair set ℰ_ε := {(a, g) : a ≥ ⌈εA⌉, g ≥ 1, a + g ≤ L};
  W_ε(α) := Σ_{(a,g)∈ℰ_ε} e(2^a(2^g−1)α); |G_ε|² = Ā_ε + 2Re W_ε.
  |ℰ_ε| = Σ_{a≥⌈εA⌉}(L−a) = Ā_ε²/2·(1+o(1)) [A1 §1.2].
- Shift set 𝒩_ε := {2^a(2^g−1) : (a,g) ∈ ℰ_ε}; degenerate family 𝒟 as in B1 §3.3.
- **Frequency set of record:  𝒦*_ε := (𝒩_ε − 𝒩_ε) ∖ ({0} ∪ 𝒟).**
- Windowed Parseval + (E)-expansion, grid-shape-agnostic (B1 §2 (★), B1 §4 (E);
  verified endpoint-free by A1 §1.1):

      Var*_ε := Σ_{N∈𝒲}(R_ε(N) − M_ε(N))² ≤ ∫₀¹ |S̃|²|G_ε|⁴ dα
              = Ā_ε²·Ĉ*(0) + 4Ā_ε·Re Σ_{(a,g)∈ℰ_ε} Ĉ*(2^a(2^g−1)) + 4∫|S̃|²(Re W_ε)²,

  with Term 1 ≤ 1.51·Ā_ε²x𝓛 = o(Ā_ε⁴x) and Term 2 + the 𝒟-part of Term 3
  ≤ 1.3·10⁴·Σ₂·Ā³x = o(Ā_ε⁴x) (B1 §6 is absolute-value currency: the sub-grid sum is
  a subsum; and o(Ā⁴x) = o(Ā_ε⁴x) since Ā = Ā_ε/(1−ε/θ) with 1−ε/θ fixed — A1 §1.2).
  Constant re-runs on E_ε are checkpoint C1, not this file. Remaining core:

      **Var*_ε ≤ o(Ā_ε⁴x) + 4·|𝒥*_ε|,   𝒥*_ε := Σ_{k∈𝒦*_ε} ν̃(k)·Ĉ*(k),   ν̃ ≤ 48 on 𝒦*_ε.**

  (ν̃ ≤ 48 off 𝒟: B1 §3.3's descent counts over the FULL grid majorize sub-grid
  multiplicity counts — A1 §1.2, sub-grid monotonicity.)

## §2. The cell decomposition [Definition C3.1 — exact, no majorization]

Every k ∈ 𝒦*_ε has a 2-adic valuation j := v₂(k) and an odd part t := k/2^j ≠ 0. Put
s := ⌈log₂(|t|+1)⌉, so |t| ∈ (2^{s−1}, 2^s]. Define

    𝒦*_ε{j,s} := { k ∈ 𝒦*_ε : v₂(k) = j,  |k/2^j| ∈ (2^{s−1}, 2^s] },

    𝒥*_ε = Σ_{j,s} Σ_{k∈𝒦*_ε{j,s}} ν̃(k)·Ĉ*(k)        (exact partition — every k in exactly one cell).

This is B3 §2.1's organization verbatim, applied to the restricted frequency set: no
majorization, no width choice, no window enters at this step. The window scale of a
cell is y := 2^{j+s} (the Fejér/arc dual of B3 §2.2 attaches Δ = 2^{−j−s} = 1/y);
exponents ϑ_j := j/A, ϑ_s := s/A, so y = x^{ϑ_j+ϑ_s}.

## §3. THEOREM C3 (the cell-census theorem at 𝒦*_ε) — statement and proof

**Theorem C3.** With the definitions of §§1–2, for every fixed ρ₀ ∈ (0, 17/60) and
δ > 0:

**(i) [Support — the v₂ floor; PROVED].** Every k ∈ 𝒦*_ε satisfies v₂(k) ≥ ⌈εA⌉.
Consequently the cell system is supported on

    { (j, s) :  ⌈εA⌉ ≤ j,   s ≥ 3,   j + s ≤ θA + 2 },

every consumed cell has window

    y = 2^{j+s} ∈ [x^ε, 4x^θ],

and the §70 corner {ϑ_j + ϑ_s < 2/15} is EMPTY of 𝒦*_ε. In particular the
small-conductor/ζ slice of every cell's W-GEN insertion is absorbable by the
unconditional envelope b₀ = 30/13, since

    b₀·(1 − ϑ_j − ϑ_s) ≤ b₀·(1 − ε) = 2 − (30/13)(ρ₀ + δ) < 2
    (exactness (30/13)·(13/15) = 2 re-verified this session).

**(ii) [Cell containment and inherited structure; PROVED].** For every j ≥ ⌈εA⌉ and
every s: 𝒦*_ε{j,s} ⊆ 𝒦*{j,s} (the full-grid cell of B3 §2.1), and the full grid's
extra population at level j — carry-promoted pairs with min(a,a′) < εA < v₂(k) — is
absent from the restricted cell. Hence every per-cell bound of the banked chain
(multiplicity ν̃ ≤ 48, peak-and-decay kernel profile, F-majorization charge, (ARC_{j,s}))
holds verbatim on 𝒦*_ε{j,s}.

**(iii) [Level masses and total mass; PROVED identity + NUMERICAL c_j].** The level
masses obey

    Σ_s Σ_{k∈𝒦*_ε{j,s}} ν̃(k) ≤ c_j·(L−j)³,     c_j ∈ [0.15, 1]   (B3 App. A; measured 0.87–0.92 at middle levels),

now over j ≥ ⌈εA⌉ only, and the total-mass normalization closes exactly:

    Σ_{j=⌈εA⌉}^{L} (L−j)³ = ( (L−⌈εA⌉)(L−⌈εA⌉+1)/2 )² = Ā_ε⁴/4·(1+o(1)),

so the total ν̃-mass of 𝒦*_ε is ≍ Ā_ε⁴ — the (REQ″_ε) budget o(Ā_ε⁴x) is the correct
normalization for the restricted ledger ("≍ Ā_ε⁴ ✓ shape" of S2 §1.3, now displayed).

**(iv) [Within-level shell structure; NUMERICAL, grade carried from B3 App. A].**
Cells s = 1, 2 are empty (small odd offsets are all degenerate, routed to 𝒟); the
first populated shell is s = 3; per-cell ν̃-mass ≈ 3s²; cumulative mass to shell s
≈ 0.7–0.9·s³. Binding shells remain 3 ≤ s ≲ 5log₂L (deep shells 2^s ≥ x^{1/3+ε′}
close via the long-family averaged-HL route of B3 §3.1, unchanged: it is cell-local).

**(v) [The two streams; PROVED bookkeeping, constants CITED-W].** Charging each cell
by B3 §3's F-majorization + (ARC_{j,s}) (legitimate on the sub-grid by (ii)):

    |Σ_{k∈𝒦*_ε{j,s}} ν̃(k)Ĉ*(k)|  ≤  κ·s²·2^{−s}·[ 1.51·x𝓛 + c₁·2^s·x ]     (κ absolute, c₁ ≤ 8c_𝔖),

and summing over the support of (i):

    diagonal stream:  Σ_{j≥⌈εA⌉} Σ_{s≥3} 1.51κ·s²2^{−s}·x𝓛
                      ≤ 1.51κ·(9/2)·(1−ε/θ)L·x𝓛·(1+o(1))  ≍  x·L²   =  o(Ā_ε⁴x),
                      (Σ_{s≥3} s²2^{−s} = 9/2 exact — re-verified; full sum 6, B3's constant)
                      — two powers of log to spare, exactly as on the full grid;

    sieve stream:     Σ_{j≥⌈εA⌉} Σ_{s=3}^{L−j} κc₁·s²·x  ≤  κc₁·x·Σ_{j≥⌈εA⌉} (L−j)³/3·(1+o(1))
                      =  (κc₁/12)·Ā_ε⁴·x·(1+o(1))  =  (κc₁/12)·(1−ε/θ)⁴·L⁴·x·(1+o(1))  =  Θ(Ā_ε⁴x).

The sieve stream is the wall, with the SAME relative constant as the full grid (the
budget rescaled by exactly the mass rescaling (1−ε/θ)⁴): the restriction deletes the
corner cells, it does not cheapen the surviving ones. Sufficiency interface, verbatim
from B3 §4.3 restricted to the support of (i):

    (REQ″_ε)   Σ_{j≥⌈εA⌉} Σ_{s≥3} s²·2^{−s} · | Σ_{0<|t|≤2^s} (1 − |t|·2^{−s})·Ĉ*(2^j t) |  =  o(Ā_ε⁴x)

implies Var*_ε = o(Ā_ε⁴x) together with the diagonal stream above; and Theorem P2-1's
split at s = cA runs verbatim on the restricted tower:

    shallow stream:  Σ_{j≥⌈εA⌉} Σ_{3≤s<cA} K·s²·x  ≤  K·(1−ε/θ)·(c/θ)³·(L⁴x/3)·(1+o(1))  → 0  as c → 0;
    deep stream:     (W_c) on the RESTRICTED tower { j ≥ εA, s ≥ cA, j+s ≤ θA }, every fixed c > 0,

with every demanded window y = 2^{j+s} ≥ x^{2/15+ρ₀+δ}, strictly above the
Guth–Maynard record for every c (A1 §4). ∎ (statement)

### §3.1 Proof of (i) — the v₂ floor (the DONE argument, written out)

The robust form (FABLE_S21_A1 §2, strengthening S2 §1.2(a)'s parametrized original):

**Lemma (divisibility closure).** Every generator frequency 2^a(2^g−1) with
a ≥ ⌈εA⌉ lies in 2^{⌈εA⌉}ℤ, and 2^{⌈εA⌉}ℤ is closed under integer linear
combinations.

*Proof.* v₂(2^a(2^g−1)) = a ≥ ⌈εA⌉ since 2^g−1 is odd; a subgroup of ℤ is closed
under ℤ-linear combinations. ∎

Hence, with NO case analysis, all of the following lie in 2^{⌈εA⌉}ℤ:

- Term-2 (single-difference) frequencies 2^a(2^g−1), (a,g) ∈ ℰ_ε;
- every Term-3 pair difference k = 2^a(2^g−1) − 2^{a′}(2^{g′}−1), including every
  degeneration: g = g′ (k = (2^g−1)·2^{min(a,a′)}·(2^{|a−a′|}−1)); a = a′
  (k = 2^a(2^g−2^{g′}), v₂(k) = a + min(g,g′) ≥ ⌈εA⌉ — carry-promoted, still
  divisible); any signed combination of members of 𝒩_ε; and the 𝒟-family
  (±2^v(2^g−1), v ≥ ⌈εA⌉);
- k = 0 is excluded to Term 1 by definition; (Re W_ε)² ≤ |W_ε|² confines Term 3 to
  differences h − h′, and even sum-type frequencies h + h′, if any variant ever
  produced them, are divisible.

So every k ∈ 𝒦*_ε has v₂(k) ≥ ⌈εA⌉, giving in display form:

    j = v₂(k) ≥ ⌈εA⌉ ≥ εA;      |k| ≥ 2^{v₂(k)} ≥ 2^{⌈εA⌉} ≥ x^ε;
    j + s ≤ log₂(2|k|) ≤ L + 2 ≤ θA + 2      (|k| ≤ 2^{L+1} since every shift ≤ 2^L);
    y = 2^{j+s} ∈ [x^ε, 4·x^θ];      ϑ_j + ϑ_s ≥ ε = 2/15 + ρ₀ + δ > 2/15.

The corner {ϑ_j + ϑ_s < 2/15} is therefore empty of 𝒦*_ε, and the absorption
display b₀(1−ε) = 2 − (30/13)(ρ₀+δ) < 2 holds by the exact identity
(30/13)(13/15) = 2. Machine checks: banked — A3 §3 T6 (2·10⁴ random restricted
frequencies at the A = 403 test scale, zero failures; b₀(1−ε) < 2 at
ρ₀ ∈ {0.01, 0.05, 0.1}); fresh this session — c3_check.py, a NEW 2·10⁴-sample run
(seed 20260721) plus a separate 2·10³-sample run over the a = a′ carry-promoted
degeneration family: **zero failures in both** (§6). This part is PROVED (the
machine checks are corroboration, not load-bearing). ∎

### §3.2 Proof of (ii) — containment

If k ∈ 𝒦*_ε{j,s} then k ∈ 𝒩_ε − 𝒩_ε ⊆ 𝒩 − 𝒩 (every restricted shift is a full-grid
shift), k ∉ {0} ∪ 𝒟, v₂(k) = j, and the odd-part shell is a property of k alone —
so k ∈ 𝒦*{j,s}. The containment is strict in general: the full grid additionally
populates level j with pairs whose min(a,a′) < εA but whose difference carries up to
v₂ = j ≥ εA; those pairs have a summand outside E_ε and are absent from 𝒦*_ε — the
restricted cell is smaller, which only helps every upper-bound display. Multiplicity:
ν̃(k) on the sub-grid counts a subset of the full grid's representations, so B1
§3.3's bound ν̃ ≤ 48 off 𝒟 holds verbatim. The kernel profile of B3 §3 (peak
M_{j,s} = Σ_cell ν̃ at the level-j spine points, dyadic decay at scale 2^{−j−s} by
partial summation on the ≤ 3s² frequencies) and (ARC_{j,s}) (B3 §2.2 — an identity
about |S̃|² at level-j scale, detector-free) are cell-local statements consumed
unchanged. [A1 §1.2's sub-grid-monotonicity audit of exactly these five items:
confirmed there; re-read this session.] ∎

### §3.3 Proof of (iii) — level and total masses

Upper bound per level: by (ii), Σ_s Σ_{𝒦*_ε{j,s}} ν̃ ≤ Σ_s Σ_{𝒦*{j,s}} ν̃ = c_j(L−j)³
with c_j ∈ [0.15, 1] (B3 §2.1, proved by the ν̃-descent + measured in B3 App. A at
L = 20, 30 — the descent is verbatim here; the c_j VALUES carry B3's NUMERICAL
grade). Total, exact finite identity (re-verified symbolically and at the A3 §3 test
scale L = 168, ⌈εA⌉ = 54, both sides = 6555² = 42,968,025):

    Σ_{j=⌈εA⌉}^{L} (L−j)³ = Σ_{m=0}^{L−⌈εA⌉} m³ = ( (L−⌈εA⌉)(L−⌈εA⌉+1)/2 )²,

and since L − ⌈εA⌉ = Ā_ε + O(1) = (1−ε/θ)L(1+o(1)), the right side is
Ā_ε⁴/4·(1+O(1/Ā_ε)). With the within-level lower structure of (iv) (middle levels
carry c_j ≥ 0.15 of (L−j)³), the total ν̃-mass of 𝒦*_ε is ≍ Ā_ε⁴. This matches the
restricted Parseval ledger's own internal accounting |ℰ_ε| = Ā_ε²/2 (A1 §1.2):
mass conservation closes inside the restricted ledger, and no conservation law links
it to the full ledger (A1 §1.1 — the "dropped corner mass" objection is void). ∎

### §3.4 Proof of (iv) — shell structure

Emptiness of s = 1, 2 and the ≈ 3s² per-cell density are properties of the odd-part
arithmetic of 𝒩 − 𝒩 (B1 §3.3's descent: small odd offsets t with |t| ≤ 4 arise only
from degenerate pairings, routed to 𝒟), unchanged by the exponent floor; on the
sub-grid the cells can only thin (grade NUMERICAL, carried from B3 App. A's L = 20,
30 enumerations; no restricted re-enumeration is needed for any consumer — every
display uses the ≤ c_j(L−j)³ and ≤ 3s²-shape upper bounds, all sub-grid-monotone).
Deep shells 2^s ≥ x^{1/3+ε′}: B3 §3.1's completion argument is per-cell and
level-local; it consumes only the cell's own members and the averaged-HL family at
{k ≡ 0 mod 2^j, |k| ≤ 2^{j+s}} — verbatim on the restricted support, where it now
runs only over j ≥ ⌈εA⌉. ∎

### §3.5 Proof of (v) — streams and budgets

The charge inequality is B3 §3's, applied per cell (legitimate by (ii)):
|Σ_{cell} ν̃Ĉ*| ≤ κs²2^{−s}[1.51x𝓛 + c₁2^s x], κ absolute, c₁ ≤ 8c_𝔖 (CITED-W:
Halberstam–Richert 3.11-form constant chain + ROMANOFF_ENERGY_EXPLICIT average, B3
§2.2 — constants traceable there; not re-derived here). Diagonal stream:

    Σ_{j=⌈εA⌉}^{L} Σ_{s≥3} 1.51κ s²2^{−s} x𝓛 = 1.51κ·(9/2)·(L−⌈εA⌉+1)·x𝓛
    ≤ 1.51κ·(9/2)·(1−ε/θ)L·x𝓛·(1+o(1)),

using Σ_{s≥3} s²2^{−s} = 9/2 exactly (full sum Σ_{s≥1} = 6; subtract s = 1, 2 terms
1/2 + 1 — both values re-verified exact this session). Since 𝓛 ≍ L this is ≍ xL²,
against budget Ā_ε⁴x ≍ L⁴x: factor ≍ L² = log²-to-spare, same as B3 §3's full-grid
"x·L²" claim. Sieve stream:

    Σ_{j=⌈εA⌉}^{L} Σ_{s=3}^{L−j} κc₁ s² x ≤ κc₁ x · Σ_{j=⌈εA⌉}^{L} ((L−j)³/3)(1+o(1))
    = (κc₁/3)·(Ā_ε⁴/4)·x·(1+o(1)) = (κc₁/12)·Ā_ε⁴x·(1+o(1)),

by (iii)'s exact identity. This is Θ(Ā_ε⁴x): the restricted route inherits the
full grid's sieve wall at the same relative constant, so the o(1)-deficit lives in
(REQ″_ε) exactly as B3 §4.3 located it on the full grid — the diagonal t = 0 is
excised to Term 1 (where it is o at weight Ā_ε²), the Fejér arc-mass A_j(Δ) ≥ 0
makes the majorization one-sided, and (REQ″_ε) + the diagonal stream imply
Var*_ε = o(Ā_ε⁴x) by the identical two-line assembly. P2-1's split: the shallow
stream sums s² over s < cA and j over ≤ (1−ε/θ)L(1+o(1)) levels,

    Σ_{j≥⌈εA⌉} Σ_{3≤s<cA} K s² x ≤ K·(1−ε/θ)L·((cA)³/3)·x·(1+o(1))
    = K·(1−ε/θ)·(c/θ)³·(L⁴/3)·x·(1+o(1))   (A = L/θ),

which → 0 relative to Ā_ε⁴x as c → 0 (matches S2 §1.2(c)'s display, re-derived);
the deep stream is the hypothesis family (W_c) on the restricted tower, consumed by
P2-1 verbatim (its proof "uses nothing about HOW (W_c) is proved" and nothing about
the cell system reaching j = 2 — S2 §6(ii-d)). Every window demanded is
y ≥ x^{2/15+ρ₀+δ}, strictly above the Guth–Maynard record x^{2/15+ε′} for every
fixed c (A1 §4) — the S2-2 famous-problem containment does not apply to the
restricted tower ("on the full tower" qualifier, VERDICT §7.4). ∎ (Theorem C3)

## §4. The census interface with the corrected joint constants [consumed verbatim]

Theorem C3 is the variance-side half of the restricted pipeline. Its consumer
boundary — what the cells' Var*_ε = o(Ā_ε⁴x) conclusion is FOR — is the repaired
census layer, consumed as follows, with the constants of record and this session's
independent re-verification (§6):

**(a) The mean display (VERDICT block 4.E; corrected — do NOT consume the product
form).**

    M_ε(N) = Ā_ε²·𝔖₂^{joint,(P)}(N)·(1 + o(1)),
    𝔖₂^{joint,(P)}(N) := λ₂ · E_{(u,w) uniform mod D_P}[ ∏_{2<p≤P} (p/(p−1))·1[p ∤ N − 2^u − 2^w] ],
    D_P := lcm_{2<p≤P} ord_p(2),   λ₂ = 2·1[N odd],

per SQUAD_B1 §5.2's corrected display (VERDICT block 4.A), verified grid-shape-free:
R1 §6.5b's both-grid interval checks give errs 4.8·10⁻⁴ (I_full = [2,168]) and
2.5·10⁻⁴ (I_ε = [54,168]) at the fingerprint class; the restriction acts on the
census as a unit rotation c ↦ 2^{−⌈εA⌉}c mod q — a permutation of the census-value
distribution, preserving floors and frequencies (A1 §1.3; A3 §§1–3's
census-neutrality battery, incl. T1–T5). Checkpoint C2 is EXECUTED
(FABLE_S21_VERDICT §6.1 ⟶ R1/R2/R3, consolidated in FABLE_CENSUS_VERDICT).

**(b) The repaired constants of record (FABLE_CENSUS_R1 §4.4, consumed verbatim —
also the C5 contract).** For x → ∞, all but (P[𝔰^{hyb} < τ] + δ(ε_V) + o(1))·(x/4)
of odd N ∈ 𝒲 satisfy M(N) ≥ (1−ε_V)·τ·Ā² (both grids; on E_ε read Ā_ε and M_ε):

    | τ   | ε_V | c_F = (1−ε_V)τ | δ_total ≤ | grade |
    | 0.8 | 0.2 | 0.64           | 0.0273    | recommended repaired headline (NUMERICAL-hybrid) |
    | 1.0 | 0.2 | 0.80           | 0.0824    | old-τ variant |
    | 0.5 | 0.2 | 0.40           | 0.0196    | low-τ variant |
    | 0.3 | 0.2 | 0.24           | 0.0157    | sliver-only thin set |
    | 1.0 | 0.2 | 0.80           | mass form: ≥ 11.0% of odd N at M ≥ 0.8Ā² | PROVED-route, coupling-free |

Arithmetic re-verified: c_F = (1−0.2)·0.8 = 0.64; mass form 0.1261 − 0.0157 =
0.1104 (11.0%), fat/leak ratio 8.0; downstream d̄(E9 | odd) ≤ (4/c_F²)·C_var +
δ_total = 9.766·C_var + 0.0273 (4/0.64² = 9.765625 exact), break-even vs D1 at
K ≤ 1.205. The banked (τ = 1, c_F = 0.8, δ_total ≤ 0.0157) is REFUTED as priced
(VERDICT §0.4); the uniform-in-all-classes Θ(1) floor is RETIRED.

**(c) Floor positivity (FABLE_CENSUS_R2 §4; the ledger, re-verified exactly this
session).** For S = S₁₅₃₆ = {3,5,7,13,17,97,193,241,257,641,673,769} (orders
2,4,3,12,8,48,96,24,16,64,48,384 — ALL re-computed from scratch this session;
D_S = lcm = 384 re-verified), the NC2ˢᵖ(div 1536) certificate chain gives, for
EVERY odd c:

    ledger:   Σ_known zMax = 176380,  dark capacity = 12·(184320/768) + 24·(184320/1536)
              = 2880 + 2880 = 5760,   176380 + 5760 = 182140 < 184320 = 120·1536;
    margins:  184320 − 182140 = 2180 (full, dark included);
              184320 − 176380 = 7940 (known pool — the census consumer's case);
              184320 − 169848 = 14472 (S₁₅₃₆ itself);

    floor:    𝒥_{S₁₅₃₆}(c) ≥ D_S⁻²·∏_{p∈S₁₅₃₆} p/(p−1) = 1.756·10⁻⁵
              (the boosted form; R2 §4 Step 3's printed "6.8·10⁻⁶" is the bare
               384⁻² = 6.78·10⁻⁶, a true weaker floor — display note VERDICT §2.3);

    Fermat block (exact):  min_c 𝒥_{S_F}(c) = (16/256)·(65535/32768) = 65535/524288
              = 0.1249980926513671875, UNIQUE argmin = the fingerprint class 65535 | c;
              survivor histogram head (16,1), (31,16), (32,240);  E_c[𝒥_{S_F}] = 1 exact;
              banked product = 20643525/2²⁵;  ratio banked/true = 315/64 = 4.921875 exact.

Every displayed number above was recomputed independently this session (§6) — the
ledger arithmetic as exact integers, the Fermat block by a FIFTH independent
implementation (after R1 r1_stage2, R2 r2_fermat/r2v/fable_r2w, R3 exact+App. C,
VERDICT verdict_check.py). Zero discrepancies. Provenance of the zMax TABLE itself
(family weights (46,32,15,5,7,3,9,3), coset semantics): re-derived from scratch
three times across three sessions, two independent routes — FABLE_CENSUS_R2 §1, §6;
consumed here as CITED at that grade, with Σ zMax(S₁₅₃₆) = 169848 from R2 §6 and
the margin arithmetic re-verified exactly.

**(d) What the interface does NOT supply (hygiene, FABLE_CENSUS_CAVEAT).** The
certificate's quantitative margin is census-vacuous along growing pools
(Σ_{p∈S₁₅₃₆} 1/d_p = 563/384 > 1 exactly — re-verified; certificate reweighting is
DEAD, CAVEAT §3.4); fixed-pool constants yield an explicit positive density BOUND
d̄(E9 | odd) ≤ 9.766·C_var + 0.0273, never zero (V_out(S₁₅₃₆) is bounded below by
any omitted prime); the d̄(E9) = 0 arrow additionally requires the OPEN growing-pool
lower-tail census (4.3), stratum-floor route CAVEAT §3.3, F_n(η) histogram probe
first. Floor positivity is the qualitative half only.

## §5. Scope: what C3 closes and what it does not

- **Closes:** the write-out debt of refold item C3 (MATH_NOTES §95 work-list;
  VERDICT §5.2; FABLE_S21_VERDICT §6.3). The cell decomposition is defined, the
  cell-census theorem at 𝒦*_ε is stated and proved with every inequality displayed,
  and the census interface consumes the repaired constants of record with citations.
- **Does NOT close:** (REQ″_ε) — the sieve-stream wall stands at (κc₁/12)·Ā_ε⁴x and
  is discharged to P2-1/(W_c)/(DH-pow) exactly as in RED-ε (pending); checkpoint C1
  (Term-2/𝒟-block constant re-runs on E_ε), C4 (W-GEN-STRAT write-out with the
  MANDATORY ρ₀-split partition of A1 §3.2 and the P5b/E7 edge naming), C5 (consumer
  constants at Ā_ε — must consume §4(b) verbatim and label its output a density
  BOUND), S2-2's separate audit, A1 re-adjudication, and the (4.3)-vs-density-bound
  scope decision (fail-closed default: density bound). No grade of any banked file
  changes. RED-ε itself remains PENDING, not of record.
- Dial: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED.

## §6. Machine verification log (c3_check.py, this session — 34 asserts, ALL PASS)

Exact (integers/Fractions): 120·1536 = 184320; 176380 + 5760 = 182140 < 184320;
margins 2180/7940/14472; dark capacity 12·240 + 24·120 = 5760; Fermat block
re-enumerated from scratch (65535 × 256, per-prime residue tables — 5th independent
implementation): min survivors 16, unique argmin = class 0 (fingerprint), histogram
head (16,1),(31,16),(32,240), total survivors 8,388,608 = 256·32768 ⟺ E_c[𝒥] = 1
exact; ∏_{S_F} p/(p−1) = 65535/32768; min 𝒥 = 65535/524288 =
0.1249980926513671875; banked = 20643525/2²⁵; ratio = 315/64 = 4.921875; ord_p(2)
recomputed for all 12 S₁₅₃₆ primes (matches R2's table), D_S = 384; floors
6.78·10⁻⁶ (bare) / 1.756·10⁻⁵ (boosted); Σ 1/d_p = 563/384; (30/13)(13/15) = 2;
ε/θ = 8/25, 1 − ε/θ = 17/25, θ − 2/15 = 17/60; Σ_{s≥1} s²2^{−s} = 6 and
Σ_{s≥3} = 9/2; level-mass identity Σ_{j=54}^{168}(168−j)³ = 6555² = 42,968,025 =
((114·115)/2)²; 4/0.64² = 9.765625; (1−0.2)·0.8 = 0.64; 0.1261 − 0.0157 = 0.1104.
Sampling (corroboration only): 2·10⁴ fresh random restricted frequencies
(a, a′ ≥ 54, a+g ≤ 168, seed 20260721) all satisfy v₂(k) ≥ 54, zero failures;
2·10³ a = a′ carry-promoted degenerations likewise zero failures. Zero
discrepancies anywhere.

## §7. Grades

- Theorem C3 (i): **PROVED** (divisibility-closure argument; machine checks
  corroborative). (ii): **PROVED**. (iii): **PROVED** for the identity and the upper
  bound; c_j values **NUMERICAL** (B3 App. A). (iv): **NUMERICAL** (carried, B3
  App. A). (v): **PROVED bookkeeping** on **CITED-W** constants (κ, c₁ ≤ 8c_𝔖 from
  B3 §§2.2–3).
- Census interface §4: constants at the R1 §4.4 grades (headline NUMERICAL-hybrid;
  mass form PROVED-route, coupling-free); floor positivity PROVED-route via the R2
  §4 chain (ledger arithmetic re-verified exact here; zMax table CITED at R2's
  three-generation grade); mean display per VERDICT block 4.A/4.E.
- This file: write-out only — no new mathematical claims beyond the displayed
  assembly of banked pieces; no banked file edited.

**VERDICT: C3 DISCHARGED.** The 𝒦*_ε cell census is written out in full: exact cell
decomposition (§2), Theorem C3 with support truncation j ≥ ⌈εA⌉ (corner provably
empty, windows in [x^ε, 4x^θ], absorption margin 2 − (30/13)(ρ₀+δ) < 2), sub-grid
containment, level masses c_j(L−j)³ with exact total Ā_ε⁴/4·(1+o(1)), shell
structure, and the two-stream budget (diagonal ≍ xL² with log² to spare; sieve wall
(κc₁/12)·Ā_ε⁴x discharged to (REQ″_ε)/P2-1) — every inequality displayed, every
constant cited to its banked source. The census interface consumes FABLE_CENSUS_R1
§4.4 verbatim (τ = 0.8, ε_V = 0.2, c_F = 0.64, δ_total ≤ 0.0273 + certified 11.0%
mass form) and the VERDICT/R2 ledger (176380 + 5760 = 182140 < 184320, margins
2180/7940/14472; min 𝒥 = 65535/524288 unique at the fingerprint class; ratio
315/64), with all ledger arithmetic and finite objects re-verified exactly this
session (34/34 asserts, fifth independent Fermat-block implementation, zero
discrepancies). C3 closes no analytic gap: (REQ″_ε) remains the open demand, the
fixed-pool census yields a density BOUND only, and (4.3) remains OPEN per
FABLE_CENSUS_CAVEAT. Dial UNMOVED. NO PUBLISHING — vault only. This file is
PENDING-AUDIT (canon discipline).
