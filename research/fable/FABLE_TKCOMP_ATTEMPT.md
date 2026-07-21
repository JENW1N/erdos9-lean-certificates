# FABLE_TKCOMP_ATTEMPT — TK-COMP (named item 2): the AFE/Voronoi bridge, attempted fail-closed
(2026-07-18/19, session b3ba2db7, TASK: attempt TK-COMP. Sources re-read from disk this session:
FABLE_MASTER_CHAIN, FABLE_DETGRAM_ATTEMPT, FABLE_T1TWIST_VERDICT, TWELFTH_P2_FULL (§§0–3, 7,
9–13), LEMMA_62S, RUNG14 §6, MATH_NOTES §§78–82 (the four refutation rounds §80–§82 are treated
as BINDING constraints alongside the task's own). NEW NUMERICS this session (scratchpad
`tkcomp_pair_probe.py` + inline rerun; `tkcomp_frame_check.py` superseded, see honesty note §1.4):
exact certification of the GL(1) trace-frame laws at n = 7, 8, 9, direct summation, exact 2-adic
log. This file is the only workspace write. NO PUBLISHING — vault only. Grades fail-closed:
PROVED / CITED / HEURISTIC / GAP / REFUTED / CONVERGENT.)

## §0. VERDICT UP FRONT

**TK-COMP as tasked: GAP — but the gap is now localized to a single quantified factor, and the
kernel side is finished.** Specifically:

1. **The trace-kernel side of the bridge is EXACT and CLOSED (new, PROVED + certified §1).**
   For the dyadic Postnikov log-phase ℓ, the kernel K_A(m) = Q^{−1/2}Σ*_x e_Q(Aℓ(x)+mx̄) IS a
   unimodular constant times the even character of chart datum A (Gauss identity, derived and
   certified); the completed pair C_{A,B}(w) evaluates in CLOSED FORM: support exactly
   {v₂(w) = δ}, δ := v₂(A−B), magnitude Q/√c with pair conductor c = 2^{n−δ}, in the exact
   conductor-drop shape of LEMMA_62S §4.2 (multiplicity 2^δ × complete Gauss sum mod c). The
   diagonal is pure spikes (q/2)(1_{w=0} − 1_{w=q/2}) — §82(3) confirmed by derivation AND
   numerics. **Consequence: at rank 1 there is NO cusp, NO degenerate stratum, and no kernel
   lemma left to prove.** The P′-type cusp (F-phase, quadratic leg) is a feature of the
   pre-Gram-lift objects only; it cannot enter through this completion. All remaining TK-COMP
   content is AGGREGATE (consumption-side), confirming §82's localization to TF-LS.

2. **Tasked items (1)–(4) are executed in §§2–5**: honest dual length (degree one, c(1+|τ|)/M —
   the tasked q²(1+|τ|)²/M form is REFUTED for the literal Gram entry, CONVERGENT ×2 with
   §81(1)); normalization derived (M/Q with per-kernel Q^{−1/2}; the M/Q^{3/2} net-zero identity
   confirmed); the mode-mass ledger with its super-X^ε masses carried explicitly, including a
   NEW negligibility threshold (Lemma N) and a NEW subset second-moment lemma (Lemma O);
   scope constraints verified (V ≥ M^{1/2+δ} necessary; capacity term q(1+U) forced at T ≍ 1).

3. **The honest unconditional ceiling (new, PROVED — TF-LS⁰, §6):** every route through
   absolute values and ℓ²/orthogonality caps at
       G_off ≪ X^ε · min{ R^{3/2}(qMU′)^{1/2} + R^{3/2}M·1_{M>q},  R²(M^{1/2} + (qU′)^{1/2}) },
   U′ := 1+U. In the binding scope (V ≥ M^{1/2+δ} ⟹ R ≤ X^ε M^{1−2δ} < M) the missing factor
   against the TF-LS target Q_I^{1/2}R^{3/2} is EXACTLY R^{1/2} (equivalently M^{1/2} in
   capacity currency — the same "missing M^{1/2}-ish factor" §82(2) derived from the unitary
   no-go, now reproduced from the opposite (consumption) side). The unconditional b-feed of
   this ceiling is VACUOUS at the top corner (worse than trivial; §6.2) — all b = 2 content
   rides on TF-LS, none on the ceiling.

4. **A new hardness guard (PROVED-arithmetic, §7.2): the coefficient-free TF-LS is
   Montgomery-conjecture-hard.** The Gram skeleton spends the detector on ‖b‖² alone, so a
   coefficient-free TF-LS would prove the per-interval large-values bound
   R_I ≪ X^ε(M²V^{−2} + qU′M²V^{−4}) for ARBITRARY X^ε-bounded coefficients at V ≥ M^{1/2+δ} —
   a hybrid per-interval form of Montgomery's large-values conjecture. This sharpens DETGRAM
   F3 from "overreach" to a named conjecture, and makes the RESTRUCTURE branch of constraint
   (4) mandatory, not optional: any provable TK-COMP must re-order the argument so that a
   COMPLETE family average stands inside (MW's ordering), not an arbitrary-subset Gram.

5. **Constructive residue (§7.3, HEURISTIC/OPEN):** the restructured object is DET-AMP — the
   p = 2 detector-amplified large sieve, i.e. Prop 3₂'s Cauchy-over-kernel-vectors step
   (TWELFTH_P2_FULL §10, PROVED for the L-core) run with the detector polynomial as core and
   §1's EXACT pair correlations in Lemma-6₂'s role. Where M/q̃ is large the template is
   complete-sum-efficient; the irreducible residue is the corner q ≍ X, T ≍ 1, M = X^{1/2}
   (detector length = square root of modulus): Burgess-class SHORT aggregate cancellation,
   the same genre as LEMMA_62S §6.2's (H-short-wall), with the needed constant tight
   (X^{2(1−σ)} with equality). Exponent ledger for DET-AMP NOT verified here — flagged.

DIAL: b* = 30/13, c* = 2/15 UNMOVED. Named-item effect: item (2) TK-COMP advanced (kernel side
closed exactly; gap quantified to R^{1/2}; hardness guard proved; restructure forced), NOT
closed.

---

## §1. The trace frame at GL(1) is exact (kernel side of TK-COMP: CLOSED)

Standing: Q = q = 2^n, n ≥ 5. ℓ(x) := log₂(ς_x x) for odd x, ς_x ∈ {±1} with ς_x x ≡ 1 (mod 4)
(dyadic Postnikov log; well-defined mod 2^n as a function of x mod 2^n by the Lemma 2₂ isometry).
ψ_A(x) := e_Q(A·ℓ(x)) is the EVEN character of chart datum A (TWELFTH_P2_FULL Lemma 2₂ with
sign +; primitive mod Q iff A odd — restriction to 1+2^{n−1}ℤ₂ gives e(As/2) ≠ 1). The odd
sector (sign −) folds in by multiplying the fixed character χ₄; constants ×2; not repeated.

**Theorem F (Gauss identity + closed pair law) [PROVED; certified §1.3].** For A, B odd:
(i) K_A(m) := Q^{−1/2}Σ*_{x mod Q} e_Q(Aℓ(x)+mx̄) = κ_A·ψ_A(m) for odd m, and = 0 for even m,
    where κ_A := Q^{−1/2}g(ψ̄_A), |κ_A| = 1. *Proof:* y = x̄ is a bijection of units with
    ℓ(x̄) = −ℓ(x) (log of an inverse; sign cosets preserved by inversion mod 4), so
    K_A(m) = Q^{−1/2}Σ*_y ψ̄_A(y)e_Q(my) = Q^{−1/2}g(ψ̄_A)ψ_A(m) by the primitive twisted-Gauss
    identity; vanishing at (m,2) > 1 by primitivity. ∎
(ii) K_AK̄_B(m) = κ_Aκ̄_B·ψ_{A−B}(m) (datum additivity, Prop 3₂(α)); pair conductor
    c = 2^{n−δ}, δ := v₂(A−B) ≤ n−3 (an even character of datum d has conductor 2^{n−v₂(d)};
    δ ≥ n−2 is the near-diagonal/Q/2-spike class, O(1) partners per point by 1-separation).
(iii) **Completed pair, closed form.** C_{A,B}(w) := Σ_{m mod Q}K_A(m)K̄_B(m)e_Q(−mw)
    (≡ Σ*_{x̄−ȳ≡w}e_Q(Aℓ(x)−Bℓ(y)), branch-free y = x/(1−wx) — one-line orthogonality check):
        C_{A,B}(w) = κ_Aκ̄_B·g(ψ*)·ψ̄*(−w/2^δ)·2^δ   if v₂(w) = δ exactly;   = 0 otherwise,
    where ψ* is the primitive (mod c) character inducing ψ_{A−B}. Hence |C_{A,B}(w)| = 2^δ√c
    = Q/√c on a support of exactly c/2 values of w (the w with v₂(w) = δ exactly:
    2^{n−δ−1} = c/2 of them — CORRECTED §9, was "c") — multiplicity 2^δ × square-root
    cancellation at the pair's own conductor: LEMMA_62S §4.2's exact-conductor-drop
    bookkeeping, here as an identity. Parseval check: (c/2)·(Q/√c)² = Q²/2
    = Q·Σ_m|K_AK̄_B(m)|² exactly (φ(Q) = Q/2 unimodular terms — CORRECTED §9).
(iv) **Diagonal.** C_{A,A}(w) = Σ*_m e_Q(−mw) = (Q/2)(1_{w=0} − 1_{w=Q/2}): pure spikes —
    §82(3)'s banked display, re-derived. NOTE (as §82 warns): this GL(1) diagonal is a
    DISTINCT object from the F-phase diagonal profile of §80(5); do not conflate.

**1.1 Consequence: no kernel-side lemma remains at rank 1.** The two-parameter appearance of
C_{A,B}(w) is illusory: it depends on (A,B) only through A−B, up to unimodular constants. There
is no shift-family, no resonance stratum, no cusp: the objects P′_tw was invented to bound do
not occur in THIS frame. The cusp family (v₂(v), v₂(h)) = (r−3, r−2) of MASTER_CHAIN §2 lives
on the plain phase F = −X²+8H (quadratic leg) — an object of the PRE-Gram lift (per-vector,
t-dependent), exactly where §81(2)'s w=0 rigidity theorem says the shift structure must be
created. The two frames are now cleanly separated: GL(1)/log-phase = post-Gram completion
(exact, closed); F-phase = pre-Gram lift (cusp-carrying, fork §78 unchanged).

**1.2 Consequence for the ℓ²-permission.** Constraint "ℓ² over completion modes at fixed pair
is PERMITTED" is moot at rank 1: the mode sums below are ℓ¹-summable against the closed-form
law; no cusp class needs ℓ²-averaging. (The permission remains load-bearing for the pre-Gram
lift/cusp fork, not here.)

**1.3 Certification (direct summation, exact 2-adic log, no FFT).** n ∈ {7,8,9}, 12 random
(A,B) with δ ∈ {1,2,3}, all m, all w: (i) |K_A(m)| = 1 (odd m), 0 (even m) — max deviation
< 10^{−7}; (iv) diagonal spikes exact to 10^{−5}; (iii) support v₂(w) = δ EXACT (no other w
above 10^{−5}), magnitude Q/√c to 10^{−4} relative. Pair-product structure probed separately
(n = 9, A = 261, B = 297): multiplicativity of m ↦ K_AK̄_B(m)/K_AK̄_B(1): 0 violations over
1024 products; period exactly 2^{n−δ}; pointwise = e_Q((A−B)ℓ(m)) to 3·10^{−15}.

**1.4 Honesty note (instrument).** The first-pass script (`tkcomp_frame_check.py`) carried a
2-adic precision bug (mid-loop truncation of the log series) which produced a SPURIOUS second
support class v₂(w) = δ+2 at half magnitude. The fixed evaluator (re-run inline; probe script)
shows the single-class law above, exactly, at all tested tuples. Both scripts retained in
scratchpad; the buggy one is superseded. (Fail-closed lesson recorded: the spurious class
mimicked a "cusp-like" second stratum — a reminder that low-precision 2-adic instruments
manufacture exactly the artifacts this program hunts.)

---

## §2. Task (1) — the AFE dual length, honestly

Let B_ij := Σ_n w(n/M)b_nχ_iχ̄_j(n)n^{−iτ}, τ := t_i−t_j, and G_ij its coefficient-free
version (b ≡ 1). The n-support is odd (characters mod 2^n), and χ_iχ̄_j is induced by the
primitive χ* mod c_ij, c_ij = 2^{n−δ_ij}, δ_ij := v₂(a_i−a_j) (§1; sign-pair adjustments ×2).

**(2.1) The literal Gram entry is DEGREE ONE [PROVED; CONVERGENT ×2 with §81(1)].**
Mellin: G_ij = (2πi)^{−1}∫ w̃(s)M^s L^{(2)}(s+iτ, χ*)ds with L^{(2)} the 2-deprived L-function
= L(s, χ*) exactly (χ*(2) = 0: the modulus-vs-conductor Euler correction is VACUOUS at p = 2 —
a small structural gift of 2-power moduli). L(s,χ*) has degree 1, analytic conductor
c_ij(1+|s+iτ|). The functional equation/Poisson therefore yields a dual sum of length
    N* ≍ c_ij(1+|τ|)/M · X^ε        (degree-one dual length),
NOT q²(1+|τ|)²/M. The tasked q²-form is hereby REFUTED for the literal entry, by derivation —
same verdict as §81(1) (conductor mismatch), reached through the trace frame. The degree-two
conductor q²(1+|t_i|)(1+|t_j|) belongs to L(s+it_i,χ_i)L(s−it_j,χ̄_j), whose Dirichlet
coefficients are the multiplicative convolution Σ_{ab=n}χ_i(a)χ̄_j(b)a^{−it_i}b^{it_j} — i.e.
to the PRE-Gram pair, reachable only by lifting each vector separately (per-vector degree-one
AFE, dual length q(1+|t_i|)/M each) BEFORE the common n-coordinate forms. Consistent with, and
forced by, the w=0 rigidity theorem (§81(2)).

---

## §3. Task (2) — normalization from the Q^{−1/2}-per-kernel convention

Fourier inversion of C: K_AK̄_B(m) = Q^{−1}Σ_w C_{A,B}(w)e_Q(mw). Substituting into G_ij
(valid for ALL n: at even n both sides vanish):

    (3.1)  G_ij = κ̄_{ij}·Q^{−1} Σ_w C_{A_i,A_j}(w) · 𝒜_τ(w),
           𝒜_τ(w) := Σ_n w(n/M) n^{−iτ} e_Q(nw),   κ_{ij} := κ_{A_i}κ̄_{A_j}.

The archimedean factor: 𝒜_τ(0) ≪ M(1+|τ|)^{−A} (Mellin decay), and for w ≠ 0, stationary
phase gives |𝒜_τ(w)| ≍ M(1+|τ|)^{−1/2} on the band |w| ≍ (Q/M)(1+|τ|), rapidly negligible off
the band's X^ε-fattening. Two normalization facts, now by inspection of (3.1) + Theorem F(iii):

- **The M/Q prefactor is the honest single-completion prefactor** (Q^{−1}·|𝒜| ≍ M/Q per mode),
  and the w = 0 (would-be main) term is ANNIHILATED by the kernel for every off-diagonal pair
  (C(0) = 0 when A ≠ B): the completion is main-term-free off the diagonal. [PROVED]
- **The M/Q^{3/2} of the older DET-GRAM target is the net-zero identity of §81(3), confirmed:**
  writing (3.1) against |C| = Q/√c one can present the entry as (M/Q^{3/2})·(Q^{3/2}/√c·modes),
  i.e. the 3/2-power is a reshuffle of the SAME display, with the per-mode ℓ²-mass exactly
  compensating — no gain, no loss. [CONVERGENT with §81(3); derivation via (3.1)]

Entrywise consequence (insert Theorem F(iii) + the band count into (3.1)):

    (3.2)  |G_ij| ≪ X^ε [ (M/√c_ij)(1+|τ|)^{−1/2} + √(c_ij(1+|τ|)) ],   c_ij = 2^{n−δ_ij}.

The atomic detector layer (b = c_{L1}c_{L2}) opens by Dirichlet convolution into O(X^ε)-mass
copies of (3.1) at length M/r, r = [d,e] — the exact completion display §82(2), re-derived in
shape; the K-layer |b_n|²-closure question does NOT arise anywhere in this file (the skeleton
§6 spends b on ‖b‖² only). [CONVERGENT]

---

## §4. Task (3) — the mode-mass ledger, super-X^ε masses carried explicitly

**Lemma N (negligibility threshold) [PROVED, new].** If the pair is non-principal (c_ij > 8)
and c_ij(1+|τ_ij|) ≤ M·X^{−ε₀}, then |G_ij| ≪_A X^{−A}.
*Proof.* By Theorem F(iii) the support of C forces |w| ≥ 2^δ, i.e. band variable
|y| = |w|M/Q ≥ M/c_ij. The stationary band is |y| ≲ (1+|τ|)X^{ε₀/2}; under the hypothesis the
support and the band are disjoint and every mode carries the rapid-decay factor. ∎
Consequences: (a) alive pairs satisfy c_ij(1+|τ_ij|) ≥ MX^{−ε} — "shallow or far"; deep pairs
at small τ contribute NOTHING (not merely little); (b) on alive pairs the first term of (3.2)
is ≤ X^ε M^{1/2}, so the uniform alive cap is
    (4.1)  |G_ij| ≪ X^ε ( M^{1/2} + √(c_ij(1+|τ_ij|)) ) ≪ X^ε ( M^{1/2} + Q_I^{1/2} ),
    Q_I := q(1+U)  (the capacity of the interval — §81(4)'s object, re-derived).

**Mode-mass table (per entry, (M,q,U,V)-dependence; honest, super-X^ε kept):**
| quantity | value | super-X^ε iff |
|---|---|---|
| dual length / # active modes | 1 + c_ij(1+|τ|)/M ≤ 1 + qU′/M | c_ij(1+|τ|) ≥ MX^δ |
| per-mode magnitude (kernel × arch) | (Q/√c)·(M/Q)(1+|τ|)^{−1/2} | — |
| entry ℓ¹ (= (3.2)) | M/√(c(1+τ))·√(1+τ)-free + √(c(1+τ)) | c(1+τ) ≥ MX^δ |
| worst entry over interval | Q_I^{1/2} = (q(1+U))^{1/2} | always for q ≥ X^δ |
| row ℓ² (Lemma O below) | (qMU′)^{1/2} + M·1_{M>q} | always |
At the top corner (q ≍ X, T ≍ 1, U′ ≍ 1, M ≍ X^{1/2}): #modes ≍ q/M = X^{1/2} — the Q/M mass
of §80(2) — and worst entry ≍ q^{1/2} = X^{1/2} ≍ M: completion is NOT better than trivial
entrywise; every corner claim must be aggregate. [Carried, as tasked.]

**Lemma O (subset second moment via full-family orthogonality) [PROVED, new].** For fixed i,
the pair data j ↦ (χ_iχ̄_j, τ_ij) are pairwise distinct and 1-separated in τ at fixed pair
character; hence by Gallagher embedding into the full family {(χ, τ): χ mod q, |τ| ≤ U+1} and
exact orthogonality (Σ_χ χ(n)χ̄(n′) = φ(q)1_{n≡n′(q)} over ALL characters mod q):
    (4.2)  Σ_{j∈W, j≠i} |G_ij|² ≪ X^ε ( qMU′ + M²·1_{M>q} ),    U′ := 1+U,
the M²-term arising only from n ≡ n′ (mod q), n ≠ n′ (absent for M < q/2). With the entry cap
(4.1) also Σ_j|G_ij|² ≪ X^ε R(M + qU′). Both are equalities-in-shape: the first is Parseval on
the full family (no route through absolute row values can beat it for adversarial subsets that
fill the family's mass — and by (4.1)-capping, filling requires ≥ M rows' worth of alive pairs,
the concentration fact quantified in §7.1). ∎

---

## §5. Task (4) — scope constraints from the refutation rounds, verified

**(5.1) V ≥ M^{1/2+δ} is NECESSARY [VERIFIED].** At V ≍ M^{1/2} (RMS): §80(3a)'s
Paley–Zygmund witness (b ≡ 1, q = X = M²) gives R ≫ q^{1−η} against M²V^{−2}-type claims; and
the Gauss-sum coefficients b_n = e_q(n) put ALL φ*(q) characters at |D| ≍ M^{1/2} exactly at
the RMS edge. Both witnesses sit AT V = M^{1/2}; the scope V ≥ M^{1/2+δ} excludes them and is
exactly what the application supplies (V = M^σ, σ ≥ 7/10). Additional structural reason (new):
in scope, the diagonal bound alone gives R ≤ X^ε M²V^{−2} ≤ M^{1−2δ} < M — the subset is
always SMALLER than the polynomial length, which is what makes the §7 concentration argument
bite (and fixes min(R,M) = R below).

**(5.2) The conductor/capacity term at T ≍ 1 is FORCED [VERIFIED; CONVERGENT with §81(4),
§82(5)].** By (4.1) a single alive pair at the corner already carries Q_I^{1/2} = (q(1+U))^{1/2}
with no M-compensation; no per-interval bound without a capacity term can hold (the §80(3b)
witness realizes it). The interval count must be the SHARP one: L ≪ 1 + X/max(q, V²) (the
coarse L ≪ 1 + X/V² gives b = 3 at the corner — §82(5)'s catch, re-affirmed); with it,
Σ_I Q_I = Σ_I q(1+U_I) ≪ X^ε(q + X) ≪ X^ε X on the (DH-pow) scope q ≤ X.

---

## §6. Task (5) — the resulting local Gram bound, and the b it feeds

Skeleton (DETGRAM §1, coefficient-agnostic, unchanged): (R_IV)² ≤ ‖b‖²·Σ_{i,j}θ_iθ̄_jG_ij,
‖b‖² ≪ X^ε M, G_diag ≪ X^ε(M+U)R_I (§82(4), banked).

**(6.1) Unconditional ceiling TF-LS⁰ [PROVED, new].** By Lemma O + Cauchy–Schwarz per row,
and by the entrywise cap (4.1):
    (TF-LS⁰)  G_off := Σ_{i≠j}|G_ij| ≪ X^ε · min{ R^{3/2}[(qMU′)^{1/2} + M·1_{M>q}],
                                                   R²[M^{1/2} + (qU′)^{1/2}] }.
Feeding the skeleton: R_I ≪ X^ε( M²V^{−2}·(1 + U/M) + qU′M³V^{−4} ) (ℓ²-branch, M ≤ q), i.e.
one factor M ABOVE the target capacity term qU′M²V^{−4}.

**(6.2) What b the ceiling feeds: NOTHING (honest).** At the corner (q ≍ X, U′ ≍ 1,
M = X^{1/2}, V = M^{7/10}): qU′M³V^{−4} = X^{1+3/2−7/10} = X^{1.1} — WORSE than the trivial
R ≤ φ*(q)U′ ≍ X. Unconditionally this attempt improves no exponent: b-feed from TF-LS⁰ alone
is the trivial grade. Stated to keep the ledger honest: all b = 2 content is conditional.

**(6.3) Conditional statement (the TK-COMP consumption, = §81(4)/§82(6) skeleton, CONVERGENT).**
IF TF-LS holds — G_off ≪ X^ε((M+U)R + Q_I^{1/2}R^{3/2}) — then
    R_I ≪ X^ε( M²V^{−2} + q(1+U)·M²V^{−4} ),
and with the sharp interval count (5.2), globally R ≪ X^ε(M²V^{−2} + X·M²V^{−4}). At σ = 7/10
(V = M^σ, M = X^{1/2}, detector class-I/II insertion as verified in FABLE_ASM_W1): both terms
≤ X^{2(1−σ)} = X^{3/5}, with EQUALITY at the corner q = X, T = 1 — zero slack. This feeds
**b = 2 on the strip at θ = 1/2 for primitive 2-power conductors q ≥ X^{2/15}**, i.e. exactly
the L4 hypothesis of MASTER_CHAIN §4, whose mesh (§1.4 there) then delivers (DH-pow) for any
ρ₀ ∈ (2/15, 17/60). Nothing in this file moves that arithmetic; it re-derives it. [CONVERGENT]

---

## §7. THE GAP — exact display, quantification, and the forced restructure

**(7.1) MISSING SUB-LEMMA (TF-LS, trace-frame form — the entire remaining content of TK-COMP).**
For every 1-separated W_I (scope (5.1)), with unit phases θ_i:
    | Σ_{i≠j} θ_iθ̄_j G_ij | ≪ X^ε ( (M+U)R_I + (q(1+U))^{1/2}·R_I^{3/2} ).
(The sup-form with Σ|G_ij| suffices but is NOT necessary — the skeleton consumes only the
rank-one-phase quadratic form. Keep the weaker form: it may matter, see (7.2).)
**Quantified distance [PROVED]:** in scope R ≤ M (5.1), so per-row ℓ² caps at
min(R·qU′, qMU′) = R·qU′ and every absolute-value route yields ≥ R²(qU′)^{1/2}-grade — the
missing gain is EXACTLY R^{1/2} (aggregate square-root over the pair count), equivalently
M^{1/2} in the capacity term at the crossover R ≍ M: the same missing M^{1/2} that §82(2)'s
unitary no-go located from the normalization side. Two independent derivations of the same
deficit, from the two ends of the bridge: the factor is real, and it is the whole gap.
**Concentration fact [PROVED, from Lemma O + (4.1)]:** for the missing R^{1/2} to be
UNOBTAINABLE, an adversarial W must make ≍ R² pairs alive with entries near the cap
(qU′)^{1/2}; by Lemma O each row's ℓ²-mass then needs R·qU′ ≤ X^ε qMU′ — consistent only
because R ≤ M. So the ceiling is not slack: absolute-value routes genuinely end at TF-LS⁰,
and TF-LS requires SIGNED cancellation across pairs.

**(7.2) Hardness guard [PROVED-arithmetic, new]: coefficient-free TF-LS ⟹ hybrid per-interval
Montgomery.** The skeleton uses the detector ONLY through ‖b‖² ≪ X^ε M. Hence TF-LS (in either
form) implies, for EVERY coefficient sequence |b_n| ≪ X^ε: R_I ≪ X^ε(M²V^{−2} + qU′M²V^{−4})
at V ≥ M^{1/2+δ} — a per-interval, q-aspect form of Montgomery's large-values conjecture
(which implies the density hypothesis). No counterexample is available (the conjecture is
believed), but proving it coefficient-free would leap decades past the twelfth-moment
technology this program is built on. DETGRAM F3's "overreach" is hereby sharpened to a named
conjecture. CONSEQUENCE (binding): TK-COMP is provable ONLY through a restructure in which
the arbitrary subset is exchanged for a COMPLETE family average before the aggregate step —
detector structure (or family positivity) must enter the aggregate, not the entries. This is
the task-constraint "(4) signed-b_n needs |b_n|² closure or restructure" resolved in favor of
RESTRUCTURE, with a proof that the alternative (keep the Gram, win coefficient-free) is
conjecture-hard.

**(7.3) The restructured object: DET-AMP [stated; HEURISTIC/OPEN].** Milićević–White never
face (7.2)'s wall because their aggregate step (MW Prop 3 = our Prop 3₂, PROVED at p = 2,
TWELFTH_P2_FULL §10) Cauchy–Schwarzes over KERNEL VECTORS inside a complete amplified family:
the inner variable is complete, orthogonality is exact, and pair-complete-sums (Lemma 6₂ /
Prop 2₂ / LEMMA_62S — and now Theorem F, all EXACT at rank 1) do the arithmetic. The TK-COMP
restructure is therefore: **DET-AMP** — embed each large-value point (t_i, χ_i) in the full
2-power character group, amplify with a degree-≤3 amplifier (RUNG14's digit-budget wall caps
d ≤ 3 — respected by design), run Prop 3₂'s (β)–(δ) with the detector polynomial as core and
Theorem F's closed-form pair correlations replacing Lemma 6₂. Status, fail-closed:
- Where M/q̃ ≥ X^δ (equivalently q ≤ M·X^{−δ}; covers q ≤ X^{1/2−δ}, in particular the whole
  floor range q ≍ X^{2/15..}): completion is efficient, the template is COMPLETE
  (Prop 2₂/3₂ + Theorem F supply every arithmetic input); what remains is bookkeeping of the
  amplifier ledger against the DETECTOR's exponent identity — a finite derivation, not
  attempted here (exponent identity NOT verified: flagged as the concrete next strike).
- The corner q ≍ X, T ≍ 1, M = X^{1/2}: the detector is a length-q^{1/2} polynomial — the
  n-variable is SHORT relative to every relevant pair modulus; no completion (and hence no
  Prop-2-type input) applies. The residue is Burgess-class short-sum aggregate cancellation —
  the same irreducible genre as LEMMA_62S §6.2's (H-short-wall), now appearing at the
  detector-Gram corner with ZERO slack (equality X^{2(1−σ)} in (6.3)). Named for the record:
  (TK-short-corner). Any TK-COMP proof must either close it or show the assembly can afford
  a X^{−δ₀}-thinning of the corner (NOT investigated here — flagged).

---

## §8. Fail-closed inventory and grading ledger

PROVED this session (new): Theorem F (Gauss identity; closed pair law; support v₂(w) = δ;
|C| = Q/√c; diagonal spikes) + numerical certification (§1.3); Lemma N (negligibility
threshold, "shallow-or-far"); alive-cap (4.1); Lemma O (subset second moment, (4.2));
TF-LS⁰ ceiling (6.1) and its vacuity at the corner (6.2); the R^{1/2}/M^{1/2} gap
quantification + concentration fact (7.1); the Montgomery-hardness guard (7.2); dual-length
degree-one derivation (2.1); normalization displays (3.1)–(3.2); scope verifications (5.1),
(5.2, sharp-count re-affirmation).
CONVERGENT (derived independently, agreeing with banked): §81(1) conductor refutation; §81(3)
M/Q^{3/2} net-zero; §81(2) rigidity (consistent — the completion here produces only the
h-dual, and the pair law depends on A−B only); §82(2) atomic completion shape; §82(3) Gauss
identity + diagonal spikes; §82(4) diagonal block; §82(5) sharp interval count; §82(6)/(§81(4))
conditional capacity chain and b = 2 feed.
REFUTED (by derivation, for the literal Gram entry): the tasked q²(1+|τ|)²/M dual length (2.1).
GAP (the remaining item, exact display §7.1): TF-LS — with the proved rider that it is
Montgomery-hard coefficient-free (7.2), hence only reachable via restructure.
HEURISTIC/OPEN: DET-AMP (7.3) — template-complete off the corner, exponent ledger unverified;
(TK-short-corner) named as the irreducible residue.
NOT claimed: any unconditional exponent improvement (6.2 is explicit about vacuity); any
progress on the cusp fork (item 1), census (item 3), level-3 (item 4), or S2-1 checkpoints
(item 5); any odd-sector (sign −) numerics (derivation-only, constants ×2).
Scripts: scratchpad `tkcomp_pair_probe.py` (clean probe), inline rerun (certification of
Theorem F at n = 7, 8, 9), `tkcomp_frame_check.py` (SUPERSEDED — precision bug, §1.4).

---

## §9. INDEPENDENT RE-VERIFICATION (second pass, 2026-07-20, same session)

A second, fully independent instrument (`tkcomp_indep_verify.py`, scratchpad — fresh
implementation, guarded-precision integer 2-adic log series mod 2^{2n+12} with exact
divisions, direct summation only, no code shared with the §1.3 scripts) re-certified
Theorem F at n = 7, 8, random (A,B) at δ ∈ {1,2,3} plus diagonals:

- ℓ-additivity ℓ(xy) = ℓ(x)+ℓ(y) mod 2^n: 0 violations / 4000 random pairs per n.
- (i): |K_A(m)| = 1 (odd m), 0 (even m); K_A(m) = κ_A·ψ_A(m) pointwise to < 3·10^{−15}.
- (iii): support of C_{A,B} EXACTLY {v₂(w) = δ} (off-support max < 3·10^{−14});
  |C| = 2^{(n+δ)/2} = Q/√c to < 10^{−15} relative. The spectral definition
  Σ_m K_AK̄_B(m)e_Q(−mw) was cross-checked against the branch-free x-sum
  Σ*_x e_Q(Aℓ(x) − Bℓ(x/(1−wx))) at sampled support w: agreement < 4·10^{−14}.
- (iv): diagonal spikes (Q/2)(1_{w=0} − 1_{w=Q/2}) exact to < 3·10^{−14}.

**ERRATUM found and fixed in §1(iii):** the support cardinality is c/2 (= 2^{n−δ−1},
the number of w with v₂(w) = δ exactly), not c; correspondingly Parseval is
(c/2)(Q/√c)² = Q²/2 = QΣ_m|K_AK̄_B(m)|². Constant-factor bookkeeping only: the
magnitude law |C| = Q/√c (the only quantity consumed by §§3–7) is confirmed exact,
and no exponent, mode count, or ledger entry moves. Second-pass hand re-derivations
also confirmed: (6.1)'s ℓ²-branch feed qU′M³V^{−4} (one M above target); (6.2)'s
corner vacuity X^{1.1} > X; (6.3)'s equality X·M²V^{−4} = X^{2(1−σ)} = X^{3/5} at
σ = 7/10, M = X^{1/2}, V = M^σ; (7.1)'s missing factor exactly R^{1/2}. Citations
spot-checked against sources on disk: TWELFTH_P2_FULL Lemma 2₂/§10 Prop 3₂,
LEMMA_62S §4.2 exact conductor drop, RUNG14 §6, MATH_NOTES §§80–82 — all present
and as characterized.

**Named-item effect: item (2) TK-COMP advanced, not closed.** The bridge's kernel side is now
EXACT and finished (Theorem F); the four refutation rounds' constraints are all embedded and
re-derived; the residual gap is a single aggregate statement (TF-LS) whose distance from the
provable ceiling is exactly R^{1/2}, whose coefficient-free form is conjecture-hard (so the
restructure is forced), and whose restructured form (DET-AMP) is template-complete except at
the named short corner. DIAL: b* = 30/13, c* = 2/15 UNMOVED. NO PUBLISHING — vault only.
PENDING-AUDIT (canon discipline).
