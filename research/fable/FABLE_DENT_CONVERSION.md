# FABLE_DENT_CONVERSION — THE CONVERSION THEOREM: interpolated off-diagonal input G_off ≪ X^ε Q_I^{1/2} R_I^{2−γ} ⟹ b(γ) = max(2, 1/γ); threshold γ₀ = 13/30 EXACTLY (= 1/b₀ — dents below it are WORTHLESS, the window that moves the dial is (13/30, 1/2])
(2026-07-21, session b3ba2db7, conversion-theorem task. Fail-closed. Sources re-read from
disk this session: MATH_NOTES §81(4), §82(4)/(5)/(6), §86(4)/(5)/(6), §87, §93(4), §95–§99;
FABLE_MASTER_CHAIN.md (whole, esp. §1, §4 L3/L4), FABLE_SCOPE_REGIMES.md (whole),
FABLE_POLFRAME_SPEC2.md §1, FABLE_CRUX_SYNTHESIS.md §0/§1/§6/§9. Verification script:
scratchpad `dent_conversion_check.py` — sympy symbolic branch algebra + exact-Fraction
brute-force maximization over (μ, ρ) against the closed form at 20 (σ, κ, γ) points +
all threshold/dial identities; **ALL 101 CHECKS PASS**. Every step below is PROVED
(exponent bookkeeping on displays of record) or CITED with its recorded grade; the
consumption riders of the γ = 1/2 chain are inherited VERBATIM, never silently absorbed.
NO PUBLISHING — vault only.)

## §0. VERDICT UP FRONT

**Theorem DC (the dent-conversion theorem, PROVED as bookkeeping on the audited chain).**
For 0 ≤ γ ≤ 1/2, run the chain of record (§2 below = the §81(4)/§82(5)/§86(4)–(6)
Halász-reduction + sharp-interval-count + zero-detector chain, exactly as audited for
the γ = 1/2 input) with the weakened off-diagonal hypothesis

    (G_off^γ)   G_off ≪ X^ε · Q_I^{1/2} · R_I^{2−γ}     (uniformly on the consumed frames).

Then the local large-value count interpolates to

    (LV^γ)   R_I ≪ X^ε ( M²/V²  +  Q_I^{1/(2γ)} · M^{1/γ} / V^{2/γ} ),

i.e. α(γ) = 1/(2γ), β(γ) = 1/γ, V-exponent 2/γ in the tasked template, and the global
zero-density exponent produced by the chain is

    **b(γ) = max( 2, 1/γ )**,   uniformly in σ on the strip (1/2, 25/32),

on the chain's covered scope, with the SAME rider set as the γ = 1/2 case (§5). Endpoints:
b(1/2) = 2 (reproduces the audited conversion exactly, all tight corners re-tight);
γ → 0⁺ is vacuous — (G_off^0) is precisely the ordinary-large-sieve level at the
crossover R ≍ M (the R^{1/2} wall), and the chain returns nothing (record stays GM).

**THE THRESHOLD (exact):  γ₀ = 13/30 = 1/b₀.**  b(γ) < 30/13 ⟺ 1/γ < 30/13 ⟺ γ > 13/30.
It is POSITIVE and LARGE: dents with γ ≤ 13/30 leave the dial at b* = 30/13, c* = 2/15
— **13/15 (≈ 86.7%) of the R^{1/2} wall must be crossed before the dial moves at all.**
For γ ∈ (13/30, 1/2] the dial moves to

    b*(γ) = 1/γ  at σ = 7/10,    c*(γ) = 1 − 2/b*(γ) = **1 − 2γ**,

with the triple consistency check c*(13/30) = 2/15 (the λ₀ = 1 − 2/b₀ identity of
MASTER_CHAIN §1 reappearing exactly at the threshold) and c*(1/2) = 0.

**CONDUCTOR SCOPE (the per-κ refinement, κ = log q/log T, θ := κ/(1+κ) = log q/log X):
restricted scopes are strictly cheaper.** At σ = 7/10 the per-scope threshold is

    γ₀(θ) = 13/34            for θ ∈ [1/5, 7/10]   (κ ∈ [1/4, 7/3]),
    γ₀(θ) = 13(5θ−2)/(10(13θ−4))   for θ ∈ [7/10, 1]   (κ ≥ 7/3), rising 13/34 → 13/30;

θ < 1/5 (κ < 1/4) is degenerate (all needed blocks saturated = POL-SAT, the chain is
empty there at every γ). Equivalently: a dent of size γ ∈ (13/34, 13/30] already beats
30/13 on the conductor range κ < κ*(γ), θ < θ*(γ) = (26 − 40γ)/(65(1 − 2γ)) — but does
NOT move the dial, because the dial's statement is unbounded in κ and the worst corner
(q = X, T = 1, M = X^{1/2}) is consumed. The full-strength corner is the sole reason
γ₀ = 13/30 rather than 13/34.

**DIAL: b\* = 30/13 at σ = 7/10, c\* = 2/15 — UNMOVED** (this file converts hypothetical
dents; no dent is proved here).

---

## §1. Setup and hypothesis (all objects of record)

Frame (FABLE_SCOPE_REGIMES §1, MATH_NOTES §82/§86): X ≍ qT hybrid capacity; dyadic
blocks M = X^μ, μ ∈ [1/2, 1+o(1)] (class-I powered blocks + class-II detector blocks,
FABLE_ASM_W1 (c)); V = M^σ, σ ∈ (1/2, 25/32); primitive 2-power conductors q = X^ρ,
ρ ∈ [2/15, 1] (mesh floor of record, MASTER_CHAIN §1.3–1.4); intervals of length
U = min(U₀, T), U₀ = max(1, V²/q); per-interval capacity Q_I ≍ q(1+U) ≍
max(q, min(V², X)) (SCOPE_REGIMES §3.2); sharp interval count L ≪ 1 + X/max(q, V²)
(§82(5), the window-B correction — the coarse count gives b = 3 at the top corner);
1-separated large-value rows W_I, R_I := |W_I|, |D_i| ≥ V; detector coefficients with
Σ|b_n|² ≪ X^ε M (τ_k-control, ASM_W1 (c)).

Gram objects (§86(4), coefficient-free reduction): G_ij := Σ_{n∼M} φ_i(n)φ̄_j(n) with
φ_i(n) = χ_i(n)n^{−it_i}; G_I := Σ_{i,j∈W_I} |G_ij| = G_diag + G_off, where G_diag is
the archimedean-diagonal part (i = j plus the 1-separation collar) and G_off the rest.

Hypothesis, for a parameter γ ∈ [0, 1/2]:

    (G_off^γ)   G_off ≪ X^ε Q_I^{1/2} R_I^{2−γ}    on every consumed interval I.

γ = 1/2 is the audited target (§86(5): (6.6) ⟹ G_off ≪ X^ε Q_I^{1/2}R_I^{3/2} ⟹ (3.2)
⟹ b = 2). γ = 0 is the known level: by Jensen + the ordinary hybrid large sieve
(CRUX_SYNTHESIS §6.1–6.2, W6/TKCOMP Lemma O) G_off ≪ X^ε (MQ_I)^{1/2} R_I^{3/2}, and at
the crossover R ≍ M this IS Q_I^{1/2}R_I², i.e. (G_off^0) — the R^{1/2} wall in
G_off-currency. So γ measures proved progress past the wall, γ = 1/2 = wall fully crossed.

---

## §2. The chain, re-run symbolically (proof of Theorem DC)

### 2.1 Halász reduction (the audited step, unchanged)

Choose unimodular c_i with c̄_i D_i = |D_i|. Then R_I V ≤ Σ_i |D_i| = Σ_n b_n Σ_i c̄_i φ_i(n),
and Cauchy–Schwarz in n with the detector removed BEFORE the Gram pairing (§86(4):
Σ|b_n|²W ≪ X^ε M is the only detector input — the K-layer/Y4 bypass) gives

    (H)   R_I² V² ≤ ‖b‖² · Σ_{i,j} c_i c̄_j G_ij ≤ X^ε M · G_I = X^ε M (G_diag + G_off).

### 2.2 Diagonal (banked, unconditional)

G_diag ≪ X^ε (M+U) R_I (§82(4), discrete mean value theorem — (G1) CLOSED). **Lemma U
(U ≤ M on the whole covered scope).** Cases 2–3: U = U₀ ≤ max(1, V²/q) ≤ max(1, M/2^C)
by unsaturation q ≥ 2^C V²/M. Case 1 (V² > X, U = T): unsaturation ρ ≥ μ(2σ−1) and the
case condition 2μσ > 1 give ρ ≥ μ(2σ−1) ≥ 1−μ, i.e. T = X^{1−ρ} ≤ X^μ = M. ∎
Hence G_diag ≪ X^ε M R_I throughout, and (H) reads

    R_I² V² ≪ X^ε ( M² R_I + M Q_I^{1/2} R_I^{2−γ} ).

### 2.3 The interpolated local count (LV^γ)

Two-branch split. Branch 1 (diagonal dominates): R_I ≪ X^ε M²/V². Branch 2 (off-diagonal
dominates): R_I^γ ≪ X^ε M Q_I^{1/2}/V², i.e.

    R_I ≪ X^ε ( M Q_I^{1/2} / V² )^{1/γ}  =  X^ε · Q_I^{1/(2γ)} M^{1/γ} V^{−2/γ}.

(For γ = 0, branch 2 is a CONDITION, not a bound: 1 ≪ X^ε MQ_I^{1/2}/V², which HOLDS at
the binding corner — slack X^{3/20} at (μ, σ, Q_I) = (1/2, 7/10, V²), exact — so no
constraint on R_I: the chain is vacuous at γ = 0, as it must be.) Together:

    (LV^γ)   R_I ≪ X^ε ( M²/V²  +  Q_I^{1/(2γ)} M^{1/γ} V^{−2/γ} ),   γ ∈ (0, 1/2].

Endpoint check (symbolic, script §A): at γ = 1/2 the second term is Q_I M²/V⁴ — verbatim
the banked (9.4)/(3.2)-consequence R_I ≪ X^ε(M²V^{−2} + Q_I M²V^{−4}) (§81(4), §82). ∎

### 2.4 Local-to-global with the sharp interval count

R ≤ L · sup_I R_I with L ≪ 1 + X/max(q, V²) and Q_I ≍ max(ρ-, min(2μσ-, 1)-exponent)
as in §1. In X-exponent currency (m := max(ρ, min(2μσ, 1)) = exponent of Q_I;
L-exponent = max(0, 1−m)):

    e(μ, ρ; σ, γ) = max(0, 1−m) + max( 2μ(1−σ),  (μ + m/2 − 2μσ)/γ ).

The zero-detector conversion of record (ASM_W1 (c) powering + §82(5) propagation +
MASTER_CHAIN L3 insertion) turns sup e over the consumed configurations into the
zero-density exponent: N(σ) ≪ X^{b(1−σ)+ε} with b(σ, γ) = sup e/(1−σ).

### 2.5 The exact maximization (PROVED; brute-force-certified at 20 points)

Maximize e over μ ∈ [1/2, 1], ρ ∈ [max(2/15, μ(2σ−1)), θ] (unsaturated covered scope;
θ = 1 for the unrestricted family). The M²/V²-part NEVER exceeds 2−2σ: with the sharp
count, L·M²/V² has exponent 1 − m + 2μ(1−σ), and the case analysis (m = 2μσ: worst
μ = 1/2, value 2−2σ; m = ρ ≥ 2μσ: forces ρ ≥ σ, worst value 1 − ρ(2σ−1)/σ ≤ 2−2σ
⟺ ρ ≥ σ ✓) closes exactly as in the audited b = 2 run — this is the §82(5) correction
reappearing, γ-free. The γ-term has four candidate suprema (all attained, all verified
by exact-Fraction grid maximization, script §B):

| corner | location | e/(1−σ) contribution | feasibility |
|---|---|---|---|
| (i) | any | 2 (the M²/V² family) | always |
| (ii) | μ = 1/2, Q_I ≍ V² (case 2) | 1 + 1/(2γ) | some ρ ∈ [max(2/15, (2σ−1)/2), min(σ, θ)]: θ ≥ (2σ−1)/2 |
| (iii) | μ = 1/(2σ), V² = X (case 1/2 boundary) | 1/(2σγ) | θ ≥ (2σ−1)/(2σ) (unsaturation) |
| (iv) | μ = 1/2, Q_I ≍ q = X^θ (case 3) | (1 − θ + (θ+1−2σ)/(2γ))/(1−σ) | θ ≥ σ |

Monotonicity bookkeeping (all directions verified in the script's grid sweep): the
γ-term exponent is monotone in μ on each case branch with the extremes at the listed
corners; it is nondecreasing in ρ (∂/∂ρ = −1 + 1/(2γ) ≥ 0 for γ ≤ 1/2), so ρ = θ is
worst where m = ρ. At θ = 1, corner (iv) = 1/γ and dominates: 1/γ ≥ 1 + 1/(2γ)
⟺ 1/(2γ) ≥ 1 ⟺ γ ≤ 1/2 ✓, and 1/γ ≥ 1/(2σγ) ⟺ 2σ ≥ 1 ✓. Hence, unrestricted:

    **b(σ, γ) = max(2, 1/γ),  uniformly in σ on the strip.**    ∎ (Theorem DC)

The worst corner realizing 1/γ is (q, T, M) = (X, 1, X^{1/2}) — exactly the corner at
which the γ = 1/2 chain is "tolerated with equality" (§81(4)); at γ = 1/2 corners
(ii), (iii), (iv) evaluate to 2, 1/σ·(1/2)·2 ≤ 2, 2 — the multiple-tight-corner
structure of the audited run, reproduced (script §C2: b = 2 at five σ across the strip).

---

## §3. The threshold γ₀ — exact, and the dial motion

### 3.1 γ₀ = 13/30, from the envelope comparison

The record after a dent is min(b₀(σ), b(σ, γ)) with the canon envelope b₀(σ) =
min(3/(2−σ), 15/(5σ+3)) (Ingham/GM2 pieces crossing at (7/10, 30/13) — verified exact).
The chain's cap 1/γ bites exactly on the σ-window

    σ ∈ ( 2 − 3γ,  3γ − 3/5 ),

which is nonempty ⟺ γ > 13/30 and degenerates to the single point σ = 7/10 at
γ = 13/30 (script §D — both edges equal 7/10 there). Hence:

    **γ₀ = 13/30 = 1/b₀ EXACTLY.**
    γ ≤ 13/30: record UNMOVED at every σ (b(γ) ≥ 30/13 ≥ b₀(σ), tie iff γ = γ₀, σ = 7/10).
    γ > 13/30: new record b*(γ) = 1/γ at σ = 7/10; new envelope peak = 1/γ
    (attained on the capped window; outside it b₀(σ) < 1/γ).

### 3.2 The dial constant

c*(γ) = 1 − 2/b*(γ) = 1 − 2γ for γ ∈ [13/30, 1/2] (MASTER_CHAIN §1.1's absorbability
criterion c > 1 − 2/b₀, unchanged mechanism). Checks (script §D): c*(13/30) = 2/15 — the
λ₀-identity's third appearance, now AT the threshold; c*(9/20) = 1/10; c*(1/2) = 0. The
mesh window for ρ₀ widens from (2/15, 17/60) to (1 − 2γ, 17/60), nonempty for all
γ > 43/120 < 13/30 — no new mesh obstruction for any dial-moving dent.

### 3.3 Strategic reading (the decisive information)

γ₀ is POSITIVE and NEARLY MAXIMAL: **13/15 of the R^{1/2} wall (γ from 0 to 1/2) must be
crossed before ANY dial movement.** Partial mass-accounting progress — a Q_I^{1/2}R^{15/8}
bound, say (γ = 1/8) — is worth exactly nothing to the dial through this chain. The
conversion is threshold-like because the binding corner (q = X, T = 1, M = X^{1/2}) sits
at Q_I ≍ X, where the γ-term's 1/(2γ)-power of Q_I is maximally punished. Consequently:
(a) strikes on (CE)/LPP should not be graded "partial credit" by γ unless γ > 13/30;
(b) the ONLY sub-γ₀ dents with value are conductor-scoped ones (§4), and their value is
scoped-record value, not dial value; (c) conversely, any proved γ > 13/30 — even
γ = 13/30 + δ — is a genuine dial event: b* = 1/γ < 30/13, first movement since the
program began. The window that pays is narrow: (13/30, 1/2].

---

## §4. The conductor-scope version (per-κ refinement, σ = 7/10)

Scope: conductors q = X^θ, θ = κ/(1+κ) (single scale or the range up to θ — the two
readings give the same sup, since corners (ii)/(iii) are ρ-independent and (iv) is worst
at ρ = θ). From the feasibility column of §2.5 (all edges exact, script §E):

| κ-range | θ-range | b(γ, θ) at σ = 7/10 | threshold γ₀(θ) |
|---|---|---|---|
| κ < 1/4 | θ < 1/5 | chain EMPTY (all needed μ ∈ [1/2, 1] saturated = POL-SAT; only S1/S2 edges covered) | none — no γ helps |
| 1/4 ≤ κ < 2/5 | 1/5 ≤ θ < 2/7 | max(2, 1 + 1/(2γ)) | **13/34** |
| 2/5 ≤ κ ≤ 7/3 | 2/7 ≤ θ ≤ 7/10 | max(2, 1 + 1/(2γ), 5/(7γ)) | **13/34** (corner (iii)'s own threshold 13/42 is dominated) |
| κ > 7/3 | θ > 7/10 | add corner (iv): (1 − θ + (θ − 2/5)/(2γ))/(3/10) | **13(5θ−2)/(10(13θ−4))**, rising 13/34 → 13/30 |

Inversion: a dent γ ∈ (13/34, 13/30] beats 30/13 exactly on conductor scopes

    θ < θ*(γ) = (26 − 40γ)/(65(1 − 2γ)),   κ < κ*(γ) = θ*/(1 − θ*),

with θ*(13/34) = 7/10 (κ* = 7/3) and θ*(13/30) = 1 (κ* = ∞) — continuous, exact
(script §E). Reading: **the κ ranges that benefit first are the balanced-to-q-heavy
scopes κ ∈ [1/4, 7/3]** (threshold 13/34 ≈ 0.382 instead of 13/30 ≈ 0.433); the
T-degenerate corner κ → ∞ (q ≍ X, T ≍ 1) is the expensive one and alone forces the
full 13/30. A future device that prices the q ≥ X^{θ*} complement by anything at
b ≤ 30/13-in-X (none is banked — the b_partial complement formula of MASTER_CHAIN §1.3
prices SMALL q only) would lower the dial threshold from 13/30 toward 13/34; flagged as
strategic, NOT claimed. Note the mesh floor κ ≥ 2/13 (θ ≥ 2/15) sits BELOW the κ = 1/4
feasibility edge: the floor-conductor instances themselves are in the POL-SAT-degenerate
band — consistent with SCOPE_REGIMES §2.1 (at ρ = 2/15 + o(1), every needed block is
saturated), and a reminder that POL-SAT is load-bearing for the family statement at ANY γ.

---

## §5. Inherited riders (fail-closed — none absorbed, none new)

The conversion is exponent bookkeeping; its CONSUMPTION carries exactly the γ = 1/2
chain's recorded riders, no more and no fewer:

1. **L3 banking** (MASTER_CHAIN §4): depth-energy, local-to-global, zero-detector
   insertion are CITED-W ×2 (windows agree; internal banking wf was in flight). Theorem
   DC is proved RELATIVE to those displays; if L3 banking fails, the γ = 1/2 statement
   falls with it — the conversion adds no exposure.
2. **POL-SAT** (SCOPE_REGIMES §2, MATH_NOTES §93(4)): the saturated interior
   μ ∈ (1/2, 1) at ρ < μ(2σ−1) is OPEN; b(γ) is a statement on the covered scope
   (unsaturated + S1/S2 edges), same as b(1/2) = 2. The saturation constraint was
   ENFORCED in the maximization (it never binds the sup — all four corners are
   unsaturated — verified in the grid).
3. **Case-1 restatement paragraph** (PF-0(β), one paragraph owed) and the §86(6) #j
   typo — cosmetic, unchanged.
4. **Downstream arrows** (L5–L7: mesh, C4 debts, census floor) gate the E9 consumption
   of any b < 30/13 exactly as they gate b = 2; the census (4.3) scope decision (§95)
   applies verbatim.
5. Hypothesis quantifier: (G_off^γ) must hold UNIFORMLY over consumed intervals/frames,
   same quantifier as the γ = 1/2 target (CRUX_SYNTHESIS §7's spec, R_I^{2−γ} replacing
   R_I^{3/2}).

NOT claimed: any proved dent (no γ > 0 is established unconditionally today); any
change to POL-SAT; any large-q complement device; any dial movement.

---

## §6. The dial table (exact fractions; record after dent = min(30/13, b(γ)))

| γ | b_chain(γ) = max(2, 1/γ) | record at σ = 7/10 | c* | dial |
|---|---|---|---|---|
| 0.01 = 1/100 | 100 | 30/13 | 2/15 | UNMOVED |
| 0.05 = 1/20 | 20 | 30/13 | 2/15 | UNMOVED |
| 0.1 = 1/10 | 10 | 30/13 | 2/15 | UNMOVED |
| 0.25 = 1/4 | 4 | 30/13 | 2/15 | UNMOVED |
| **13/30** (threshold) | 30/13 | 30/13 | 2/15 | TIE — no strict move |
| 9/20 = 0.45 | 20/9 | **20/9** | **1/10** | MOVES |
| 12/25 = 0.48 | 25/12 | **25/12** | **1/25** | MOVES |
| 0.5 = 1/2 | 2 | **2** | **0** | MOVES — full target |

(Per-κ bonus rows, σ = 7/10, scope κ ≤ 7/3: γ = 2/5 gives scoped b = 9/4 < 30/13;
γ = 9/20 gives scoped b = 19/9; neither moves the dial — §4.)

## §7. Fail-closed inventory

PROVED this session (script-certified, 101/101): the branch solve and its γ = 1/2 / γ = 0
endpoints; Lemma U (U ≤ M on covered scope, incl. the case-1 ρ ≥ 1−μ argument); the
four-corner closed form for b(σ, γ, θ) and its exact attainment (Fraction brute force,
20 points incl. off-peak σ = 3/5, 3/4, 39/50 and five θ-scopes); γ₀ = 13/30 = 1/b₀ with
strict two-sided separation at ±1/1000; the capped-window degeneracy at (7/10, 30/13);
c*(γ) = 1 − 2γ and c*(γ₀) = 2/15; γ₀(θ) and θ*(γ) with continuity at both ends; the
κ-edge dictionary {1/4, 2/5, 7/3}; the dial table. CITED (not re-proved): §82(4)
diagonal MVT; §82(5) sharp count; §86(4) coefficient-free reduction; ASM_W1 (c)
detector/powering; the L3 window internals (CITED-W status unchanged); the envelope
pieces 3/(2−σ), 15/(5σ+3) (canon). NOT claimed: any unconditional dent; any POL-SAT
progress; any statement outside covered scope. Script: scratchpad
`dent_conversion_check.py` (sympy + exact Fractions; grid 840/420 with exact corner
injection; asserts are the claims).

DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED. NO PUBLISHING — vault only.
PENDING-AUDIT (canon discipline).
