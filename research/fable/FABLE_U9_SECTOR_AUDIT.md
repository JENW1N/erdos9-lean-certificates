# FABLE_U9_SECTOR_AUDIT — Audit A: the density-one box replication + the Walsh-sector L² ledger
(2026-07-21. Auditor window, fail-closed. Subject: FABLE_BATCH3_TRIAGE.md U9(R2)+(a)+(g)-Haar
[89m window] + MATH_NOTES §127. Grades PROVED/CITED/CONDITIONAL/GAP/REFUTED. Under audit
ELSEWHERE, cross-referenced only, never consumed as proved here: masked major closure +
R-minor equivalence (u8-A), middle-box (1−2ε)⁴ theorem (u8-B), 80/27 census + multiplicity
+ grid spine (u8-C). §94 discipline: every glued identification re-derived independently.
Setup: m = d−2, ι_d(x) = 2^{d−1}+1+Σx_a2^a, ν = (log ι)/2·1_prime, β_{d,W}, g = ν−β,
X ≍ 2^m, |Q_m| ≍ m⁴/4 labels, all sector counts c_ℓ²-normalized against m⁴.)

## A1. THE STRENGTHENED BOX J_m = [r_m, m−r_m], r_m = ⌈(log₂(m+2))²⌉ — VERDICT: **PROVED**
## (re-derived this audit; two cosmetic patches recorded, neither load-bearing)

(i) Decay check. 2^{−r_m/2} ≤ 2^{−(log₂m)²/2} = m^{−(log₂m)/2}, so for every fixed C:
  m^C·2^{−r_m/2} ≤ m^{C−(log₂m)/2} → 0. One line, clean. HONESTY CLAUSE (recorded, not a
  defect): the decay is eventually-super-polynomial — the crossover sits at log₂m ≈ 2C
  (numerically checked: at C = 50 the exponent is still positive at m = 2^20 and turns
  negative only near m = 2^100). Fine for every FIXED C, which is all the mechanism needs
  (the ℓ¹ cost is C = 4 + arc bookkeeping); a bound uniform over C ≍ log m is NOT claimed
  and must not be silently consumed downstream.

(ii) The three Vaughan ranges (Vaughan Thm 3.1 shape: S(α) ≪ (log X)⁴·(Xq^{−1/2} + X^{4/5}
  + X^{1/2}q^{1/2}) at |α − a/q| ≤ 1/q²). A Walsh character χ_C with top digit t = max C
  ∈ J_m has Fourier support on odd k/2^{t+1}; added to a fixed-W arc a/q (q | 2W) the
  combined rational has reduced denominator q* with (re-derived, gcd computation): q odd ⟹
  q* = 2^{t+1}q exactly; q = 2q_odd ⟹ v₂(numerator) = 1 ⟹ q* = 2^t·q_odd. Either way
  q* ≍_W 2^t ∈ [2^{r_m}·Ω_W(1), 2^{m−r_m}·O_W(1)]. Then:
  - LOW END q* ≍ 2^{r_m}: relative saving (log X)⁴q*^{−1/2} ≪ m⁴·2^{−r_m/2} → 0
    super-polynomially (the prompt's m^{5/2} vs my m⁴ polylog power: immaterial, any
    polylog is absorbed). ✓
  - MIDDLE: X^{4/5} — genuine power saving X^{−1/5}, dominant branch for
    q* ∈ [X^{2/5}, X^{3/5}] (crossovers re-derived: Xq^{−1/2} = X^{4/5} at q = X^{2/5};
    X^{4/5} = X^{1/2}q^{1/2} at q = X^{3/5}). No "q ≤ X^{2/5}" CONSTRAINT exists — the
    three-term bound is valid for all q; the max just switches branch. The prompt's
    worry dissolves. ✓
  - HIGH END q* ≍ 2^{m−r_m}: X^{1/2}q*^{1/2} ≪ X·2^{−r_m/2}·O_W(1) — same
    super-polynomial saving. ✓
  Piecewise max over the whole box = max(2^{−r_m/2}, X^{−1/5})·polylog = 2^{−r_m/2}·polylog
  attained at the box ends. ✓

(iii) DIOPHANTINE BOOKKEEPING (the audit's real work — the 1/q² hypothesis is NOT
  automatic at the top of the box). On an arc of radius ρ_m ≤ m^{O(1)}/X around a/q, the
  twisted point θ* = a/q + k/2^{t+1} + β needs a rational of Vaughan quality. Direct check
  |β| ≤ 1/q*² holds only for t ≤ m/2 − O_W(log m) (q*² ≤ X/poly). For the upper half of
  the box, run the two-rational dichotomy at Dirichlet level Q = X·2^{−r_m}: either the
  Dirichlet fraction of θ* IS a*/q* (then Vaughan at q* as above), or it is some other
  a'/q' with q' ≤ Q, and then the separation 1/(q*q') ≤ |β| + 1/(q'Q) forces (for
  q* ≤ Q/2, i.e., after PATCH 1 below) q' ≥ 1/(2q*|β|) ≥ 2^{r_m}/(4W·m^{O(1)}) —
  super-polynomially large — and Vaughan at q' gives Xq'^{−1/2} ≪ X·2^{−r_m/2}·poly and
  X^{1/2}q'^{1/2} ≤ X^{1/2}Q^{1/2} = X·2^{−r_m/2}. All three ranges close in BOTH
  branches. PATCH 1 (cosmetic): trim the box top to t ≤ m − r_m − log₂(8W) so q* ≤ Q/2;
  still density-one (trims O_W(1) further exponents). PATCH 2 (cosmetic): the even-q case
  gives 2^t | q*, not 2^{t+1} | q* — the prompt's "2^{t+1} ∈ [2^{r_m}, 2^{m−r_m}]" phrasing
  is off by one factor of 2 there; no consequence.

(iv) Fourier-ℓ¹ cost. ε_j(n) = (−1)^{⌊n/2^j⌋} is a two-valued step function of n mod
  2^{j+1}: Fourier coefficients supported on odd frequencies, sizes ≪ 1/k ⟹ ℓ¹ norm
  ≪ log 2^{j+1} ≪ m. Product over |C| ≤ 4 positions: (C₀m)^{|C|} ≤ (C₀m)⁴. Absorbed by
  (i) since the saving beats every fixed power of m. ✓ (This is also exactly why the
  DENSITY-ONE box is the right strengthening over u8-B's fixed-ε box: the exclusion set
  is 2r_m = O((log m)²) exponents, a o(1) fraction; excluded labels number O(m³(log m)²)
  = o(m⁴) and are carried at their trivial per-label O(1) bound with σ_W-type averages —
  the standard Romanoff-average control, banked.)

A1 VERDICT: **PROVED** as a strengthening of the u8-B mechanism (box arithmetic,
range analysis, Diophantine dichotomy, ℓ¹ absorption all re-derived here). The
REPLICATION claim (R2 = second independent derivation of twists-are-minor-arc) stands;
its banking is CONDITIONAL only on the base mechanism's own audit (u8-B — cross-ref, no
defect visible from this side).

## A2. THE FOUR-BIT PRIME CENSUS (Theorem 4.3 shape) — VERDICT: **shape VERIFIED;
## CONDITIONAL on u8-B for the underlying arc/census bookkeeping (cross-ref)**

Architecture as stated: expand the 4-digit mask M_{A,B} = (1/16)Π_{a∈A}(1−ε_a)Π_{b∈B}(1+ε_b)
into 16 Walsh sectors BEFORE any sieve input. Empty character: (1/16)×(fixed-modulus AP
prime count) — Selberg elementary PNT-APs at modulus q | 2W (the only AP input, fixed
modulus, matching the U3(a) banked fixed-arc matching; main term 2^{−s}-per-digit ×
|C|N/φ(W) shape consistent). Nonempty characters: prime sums at the composite rationals
of A1 — killed by Vaughan with super-polynomial saving; ℓ¹ cost absorbed (A1(iv)).
DMR-RIDER COMPLIANCE VERIFIED AT SHAPE LEVEL: no PNT in digit-conditioned progressions is
ever invoked — digit conditions live entirely in the Walsh/Fourier layer; the arithmetic
inputs are (fixed-modulus Selberg) + (Vaughan minor-type bounds) only. This is exactly the
architecture that routes around the quantified DMR layer-swap caveat (U8 honest-caveat:
one-prime DMR tail loses m^{1−2η₀} — not consumed here). Grade CONDITIONAL only because
the underlying middle-box census bookkeeping (mask-removal on arcs, four-endpoint
assembly) is u8-B/u8-A property under audit elsewhere; the U9 novelty (density-one box
feed) is A1-PROVED.

## A3. THE MODEL FACTOR B_C AT COMPOSITE DENOMINATORS — VERDICT: **PROVED** (elementary)

The model side β_{d,W} is periodic-mod-W (up to the slowly-varying log-normalization,
removed by partial summation). Model sum twisted by χ_C at a/q + k/2^{t+1} + β: the
summand is (periodic mod W·2^{t+1}) × e(nθ*); nonzero combined frequency has denominator
q* ≍_W 2^t ⟹ pure geometric partial sums ≪ ‖θ*‖^{−1} ≪ q* = O_W(2^t) — no prime input,
no Vaughan. Relative to X this is O_W(2^{−r_m}·X/X) at worst = super-polynomially small
across the box; the arc-radius partial-summation factor (1 + X|β|) ≤ m^{O(1)} is absorbed
by the same margin. Empty character: the model main term matches the census main term by
the banked fixed-arc matching (U3(a)); nothing new consumed. The [89m] treatment as
described ("periodic-times-Walsh, geometric partial sums O_W(q)") is correct with q read
as q* (the composite reduced denominator). ✓

## A4. ★ THE WALSH-SECTOR LEDGER (Lemma 7.4) — VERDICT: **PROVED with explicit validity
## clauses; exponent table EXACT; optimization CONFIRMED and SHARPENED — the true
## density-one cap is s ≤ 1, not s ≤ 2**

(i) RE-DERIVATION OF R_s ≪_W m^{s+1}H^{4−s} on E_m = {|F_{J_m}| ≤ H} (minor arcs).
  Sector J, |J| = s: the s twisted roles are label coordinates carrying the arithmetic
  twist Π_{j∈J}ε_j(n); the 4−s free roles are pure box phases. Bookkeeping, each factor
  re-derived:
  - m^s: absolute-value sum over the s twisted positions (each ranges over J_m, ≤ m
    values). Cancellation in this sum is FORFEITED — that is what makes the ledger
    "pure-L²" and is the structural source of its cap (consistent with (iv) below).
  - m^{+1}: THE EXTRA m IS THE L² OF g, NOT A LABEL COUNT. Parseval: ∫₀¹|P_tw|² =
    Σ_n|g(n)Πε_j(n)|² = Σ|g|² — the twist is unimodular, so this is UNIFORM over twist
    positions. Σν² = Σ_{p≲X}(log p)²/4 ≍ Xm/4 (PNT partial summation), Σβ² ≍_W Xm ⟹
    normalized ≍_W m. CS on the two P-copies keeps one full ∫|P_tw|²|K|-type factor;
    bounding |K| in sup on E_m and ∫|P_tw|² ≤ Σ|g|² gives the product form. ✓
  - H^{4−s}: sup of the free-role kernel on E_m via inclusion–exclusion over set
    partitions of the 4−s free roles. Verified block dictionary: singleton → F-type sum
    ≤ H; 2-block (two roles at one position, coefficient ±1±1 ∈ {−2,0,2}): c = ±2 →
    dyadic-shift sum F_{J_m+1} = F_{J_m} + O(1) on the SAME θ (the lacunary system is
    dyadic-shift-closed — this is why E_m controls c = ±2 with no new hypothesis) ≤
    H + O(1); c = 0 → diagonal count ≤ m. So the 2-block factor M satisfies M ≤
    max(m, H+O(1)) ≤ H²/4 PROVIDED H ≥ 2√m (+O(1)). 3-blocks: c ∈ {±1,±3}; c = ±3 is
    NOT E_m-controlled (3·2^a is not a dyadic shift) — use the trivial m ≤ H³ (needs
    H ≥ m^{1/3}). 4-blocks: c ∈ {0,±2,±4}: m or H+O(1) ≤ H⁴. Hence sup_{E_m}|K_{4−s}|
    ≪ Σ_{partitions} H^u M^v ≪ H^{4−s} — the prompt's "u+2v ≤ 4−s, M ≤ H²/4" clause
    confirmed, with the VALIDITY FLOOR made explicit:
    **the ledger bound holds for H ≥ 2√m; below √m the diagonal m-blocks dominate and
    the stated form fails.** At the operating point H = m^{3/5} the floor is met (m ≥ 2^10
    numerically; asymptotically trivial). Constant H²/4 vs my H²/2+: cosmetic, all ≪.
  Product: R_s ≪_W m^s · m · H^{4−s} = m^{s+1}H^{4−s}. **CONFIRMED.**

(ii) EXPONENT TABLE at H = m^{3/5}: s+1+3(4−s)/5 = 17/5, 19/5, 21/5, 23/5, 5 for
  s = 0..4 (recomputed exactly; arithmetic progression step 2/5 = 1 − 3/5, each twist
  trading H^{−1} = m^{−3/5} for m^{+1} — internally consistent). Against target m⁴:
  s = 0 closes with margin m^{−3/5}; all four s = 1 sectors close with margin m^{−1/5};
  s = 2 (six sectors) fails by EXACTLY m^{1/5}; s = 3 by m^{3/5}; s = 4 by m. ✓
  Trivial-bound consistency: H = m reproduces m^{s+1}m^{4−s} = m⁵ = the CS-trivial
  ceiling (§120 T4 corrected ladder) — the ledger correctly interpolates. ✓
  Density-one check at the operating point: meas(E_mᶜ) = meas{|F_{J_m}| > m^{3/5}} ≤
  4e^{−m^{1/5}/4} (sub-Gaussian, λ = H/√|J_m| ≥ m^{1/10}(1+o(1)); A5 supplies the MGF).
  Super-polynomially-full angular set. ✓

(iii) THE OPTIMIZATION (the prompt's question: can a different H = m^β close s = 2
  without losing s = 0?). Closure of sector s needs s+1+β(4−s) < 4 ⟺ β < (3−s)/(4−s):
    s = 0: β < 3/4;  s = 1: β < 2/3;  s = 2: β < 1/2;  s = 3: β < 0 — IMPOSSIBLE for
    every β ≥ 0 (at β = 0: exponent 4 exactly, critical, and E_m is then vacuous);
    s = 4: R₄ ≪ m⁵ with NO H-leverage (no free roles) — impossible for every H.
  As pure constraint arithmetic the prompt's parenthetical is CONFIRMED: {s ≤ 2 closable
  iff β < 1/2 jointly; s = 3,4 never}. BUT THE AUDIT SHARPENS IT — β < 1/2 is
  ANGULARLY VACUOUS, by Paley–Zygmund from the BANKED exact moments (∫|F_J|² = |J|,
  ∫|F_J|⁴ = 2|J|²−|J|, U3(d)):
    meas{|F_J| > c√|J|} ≥ (1−c²)²·|J|²/(2|J|²−|J|) ≥ (1−c²)²/2 − o(1)  for every fixed
    c < 1 (numerically: ≥ 0.281 at c = 1/2, ≥ 0.018 at c = 0.9).
  Hence meas(E_mᶜ) → 0 FORCES H/√m → ∞, i.e., β ≥ 1/2 with H = √m·ω(m), ω → ∞. On any
  density-one E_m the s = 2 bound is ≥ m³H² = m⁴ω² — fails by ω² → ∞ for EVERY admissible
  threshold (the m^{1/5} at β = 3/5 is one instance; the excess can be made arbitrarily
  slowly growing, never bounded). **THEOREM OF THIS AUDIT (ledger-internal): with
  density-one angular coverage the R_s-ledger closes EXACTLY the sectors s ∈ {0,1};
  s = 2 is critical-and-excluded for every H; s = 3,4 fail for every H whatsoever,
  even on thin angular sets.** The prompt's proposed statement "caps at s ≤ 2 with
  β < 1/2" is therefore correct as constraint arithmetic but MISLEADING as a cap: the
  β < 1/2 regime covers a vanishing... [PZ: at most 1−(1−c²)²/2 < 1] non-full angular
  set, and the uncovered part is precisely the high-F core the ledger cannot touch.
  The honest cap of the pure-L² ledger at density one is **s ≤ 1**.

(iv) SCOPE STATEMENT VERIFIED (with the (iii) sharpening): "major arcs: all sectors;
  minor arcs: s ≤ 1 only, s ≥ 2 arithmetic" — CORRECT as stated. Major arcs: all 16
  sectors matched on the density-one box (A1+A2, base mechanism u8-B cross-ref). Minor
  arcs: s = 0,1 close on E_m (density-one angles); open remainder = six s = 2 + four
  s = 3 + one s = 4 sectors on E_m, PLUS the high-F core {|F| > H} in sectors s ≤ 1.
  Matches U9(a)'s "two-to-four-mask sectors + high-F zero/one-mask" exactly (5 of 16
  sectors closed minor-side). ✓ CONSISTENCY WITH THE ADVERSARY WALLS: the ledger's
  m⁵-at-s=4 cannot deny m⁴ twist mass — and W16-TM exhibits exactly such mass
  (normalized 1, twist-sector concentrated, every label family); no contradiction, and
  the two results jointly pin the wall: the ledger caps at s ≤ 1 BY METHOD, W16/W17
  prove s ≥ 2 needs arithmetic input BY ANY METHOD of measure/L²/sup type. The U9
  frontier statement is the correct conjunction. IMPORTANT HONESTY CLAUSE: the (iii)
  impossibilities are LEDGER-INTERNAL (this specific inclusion–exclusion + absolute
  values + sup-on-E_m chain); method-independent necessity of arithmetic input is
  W16/W17's content (banked-side, u6 pedigree), not re-proved here. A better L² scheme
  keeping cancellation over the m^s twisted positions is not excluded by (iii) — it is
  excluded (for measure/L²/sup genres) by W16-TM. Division of labor recorded.

## A5. THE HAAR-DOUBLING EXPONENTIAL MOMENT — VERDICT: **PROVED** (re-derived in full;
## the z → z² argument is correct and extends to arbitrary exponent subsets)

Claim: ∫_T exp(t·Re(uF_m)) dθ ≤ e^{mt²/2}, |u| = 1, F_m = Σ_{a<m} e(2^aθ). Re-derivation:
z = e(θ) Haar on T; z ↦ z² is Haar-measure-preserving; F_m(z) = uz-term + F_{m−1}(z²)
after peeling the a = 0 term. Condition on w = z²: the fiber is {±√w} with equal mass ⟹
E[e^{tRe(uz)} | z² = w] = cosh(t·Re(u√w)) ≤ e^{t²Re(u√w)²/2} ≤ e^{t²/2} (|u| = 1,
unimodular coefficient). Hence M_m(t) := sup_{|u|=1} ∫e^{tRe(uF_m)} ≤ e^{t²/2}·M_{m−1}(t)
⟹ M_m ≤ e^{mt²/2}. ✓ The conditional two-point fiber is exactly the reverse-filtration
step Z_{j+1} = Z_j² (U7(b)) — same proof, two coordinates; consistent. Chernoff corollary
re-checked: |F| > λ√m forces Re(uF) > λ√m/√2 for one of u ∈ {±1,±i}; optimize t = λ/√m
(after the √2): union bound gives meas{|F_m| > λ√m} ≤ 4e^{−λ²/4} — matching the banked
constant (U2's 4e^{−r/4} form). ✓ BOX VERSION (needed by A4(ii)): for any subset
J ⊆ [0,m), peel the smallest exponent a₀ via z ↦ z^{2^{a₀}} (Haar-preserving), then
iterate over gaps: M_J ≤ e^{|J|t²/2}. Works verbatim — the only structure consumed is
that each exponent divides the next's power gap (2-adic laddering), true for any J. ✓
Uniformity in a second variable (the lift's φ): the coefficient u may depend on w
arbitrarily — the cosh step is pointwise in w — so the bound is uniform over any
measurable phase field, consistent with U2's uniform-in-φ claim. ✓

## A6. SUMMARY OF VERDICTS + BANKING

- A1 strengthened box (r_m = ⌈(log₂(m+2))²⌉, density-one J_m): **PROVED** (decay for
  every fixed C — one line; three Vaughan ranges incl. the dissolved X^{2/5} worry;
  Diophantine dichotomy supplying the 1/q² hypothesis across the whole box; ℓ¹ cost
  (C₀m)⁴ absorbed). Patches recorded: box-top trim by log₂(8W) (cosmetic); even-q case
  gives 2^t | q* not 2^{t+1} (cosmetic). Eventually-super-polynomial honesty clause: decay
  kicks in at log₂ m ≈ 2C — fixed-C use only.
- A2 four-bit census: **shape VERIFIED**, DMR-rider compliant (no digit-conditioned
  progressions; Selberg only at fixed modulus, after Walsh expansion), **CONDITIONAL** on
  u8-B/u8-A base bookkeeping (cross-ref only, per instructions).
- A3 model factor B_C: **PROVED** (periodic × Walsh ⟹ geometric partial sums O_W(q*),
  super-polynomially small across the box; no prime input).
- A4 sector ledger R_s ≪_W m^{s+1}H^{4−s}: **PROVED** with validity floor H ≥ 2√m and
  the c = ±3-block trivial-bound clause (needs H ≥ m^{1/3} — subsumed). The +1 is the
  L² of g (Σ|g|² ≍_W Xm), not a label count. Table 17/5, 19/5, 21/5, 23/5, 5 EXACT;
  s = 2 fails by exactly m^{1/5} at H = m^{3/5}. OPTIMIZATION SHARPENED: β-caps
  (3−s)/(4−s) confirmed (s = 3: impossible ∀β > 0; s = 4: impossible ∀H); NEW —
  Paley–Zygmund from the banked moments forces H ≥ √m·ω(m) for density-one angles, so
  s = 2 fails by ω² → ∞ for EVERY admissible threshold: **the density-one pure-L² cap is
  s ≤ 1** (the "β < 1/2 closes s = 2" regime is angularly non-full and its complement is
  the untouched high-F core). Ledger-internal statement; method-independent necessity of
  arithmetic input for s ≥ 2 remains W16/W17's banked content — consistent, jointly
  pinning the wall.
- A5 Haar-doubling MGF: **PROVED** (+ subset/box version + uniformity in φ).
- VERDICT ON THE HEADLINE QUESTION: **the density-one box replication BANKS** (as
  replication + strengthening of u8-B: this audit found no defect and independently
  re-derived every U9-side novelty; final banking gated only on u8-B's own audit
  clearing, cross-ref discipline). The mechanism's scope as stated in U9 — major arcs:
  all sectors; minor arcs: s ≤ 1 only, s ≥ 2 + high-F arithmetic — **CORRECTLY STATED**,
  and this audit strengthens its minor-arc half: s = 2 is not merely unfinished at the
  m^{3/5} operating point but ledger-inaccessible at density one for every threshold.
  Frontier statement of record unchanged in identity, sharpened in justification.
No dial contact. Vault only. Numerics: exponent table, β-caps, PZ constants, and the
fixed-C crossover checked by script this audit (values recorded in A1(i)/A4(ii)-(iii)).
