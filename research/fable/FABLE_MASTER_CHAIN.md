# FABLE_MASTER_CHAIN — the 2/15 convergence check + reconciled master chain + the T1-twist ≡ P′_tw adjudication
(2026-07-18/19, TASK W3, session b3ba2db7. Fail-closed. Sources re-read from disk this
session: MATH_NOTES §§67–75, FABLE_TIED_VERDICT, FABLE_T1TWIST_N1, FABLE_T1TWIST_P2,
FABLE_R1_V1/V2/VERDICT, FABLE_REENG_S2_ROUTES + VERDICT, FABLE_S21_A1/A2/A3,
SOL2_C4_CONDUCTOR_STRATIFIED_AUDIT, SOL2_EXPONENT_FLOOR_PIPELINE_CONJUGACY,
ERDOS9_NEW_CANON dial lines. NEW NUMERICS run this session (scratchpad
`ptw_probe.py`, `ptw_growth.py`): the twisted PLAIN-phase kernel, exhaustive in the
twist h via FFT, every extreme re-verified by direct summation. This file is the only
workspace write. NO PUBLISHING — vault only.)

## §0. VERDICT UP FRONT

1. **The 2/15 convergence (task 1): PROVED — same constant, same structural reason,
   NOT numerology.** All three appearances are the single identity
   λ₀ := 1 − 2/b₀ = 2/15 with b₀ = 30/13 (the Guth–Maynard family envelope peak at
   σ = 7/10): the boundary at which the unconditional envelope reaches density-grade 2
   on the complementary variable. The 2/13-vs-2/15 discrepancy between window 2 §9 and
   S2-1 is the T-form vs X-form of the SAME floor (κ/(1+κ): 2/13 ↦ 2/15). Full
   derivations §1. The mesh (assembly complement ⊇ (DH-pow)'s consumed range for any
   ρ₀ ∈ (2/15, 17/60)) is real and survives C4's refutation of the x-free equivalence,
   because the assembly delivers the STRONGER (qT)-form (§1.4).

2. **THE HEADLINE NEGATIVE (task 3): P′_tw IS REFUTED AS STATED — the H-model cusp
   transfers to the full plain-phase kernel.** New exhaustive-in-h numerics (this
   session, ~3.3·10⁸ twisted sums, every extreme direct-sum verified): the twisted
   plain-phase kernel blows up on the family v₂(v) = r−3, v₂(h) = r−2 (r ≥ 3) with the
   DIAGONAL law sup|C(v;h)| ≈ 2^{2m/3}, ratio to 2^{(m+r)/2} = 2^{M/6+κ(M mod 3)},
   M = m+4−r — **numerically identical, value-for-value, to the banked H-model cusp
   law** (T1TWIST_P2 §4 table; e.g. plain m=22,r=3 gives |C| = 2^{16.886} = the H-model
   N=24,ρ=1 value 121094.74; ratio 20.905 vs target-with-C=2 of 11585). So
   |C∘| ≪ Q^{1/2+ε}·2^{θr} uniform in h is FALSE for every ε < 1/6 and every θ<1,
   constants notwithstanding: the growth is in Q at FIXED r = 3. Certificates §2.
   Consequence: §75's conditional closure "(P′_tw + DET-GRAM) ⟹ b = 2 on the strip"
   is conditioned on a false lemma and is VACUOUS AS STATED; it must be re-based on
   the excised form + a cusp-avoidance/ℓ²-weighting clause in DET-GRAM (§3.3).

3. **The T1-twist ≡ P′_tw identification (task 3): CORRECT AT MECHANISM LEVEL, but
   with the OPPOSITE sign to §75's use.** The two objects differ (phase H vs
   F = −X²+8H; all x vs odd x; one stratum vs all v; 2^{ρ/2} vs 2^{θr}) — that gap is
   real — but this session's numerics show the gap transports the CUSP, not a proof:
   the identification carries the T1-twist REFUTATION into P′_tw. R1's banked
   machinery does NOT close P′_tw because P′_tw is false; what R1's machinery + P2's
   rung-folding plausibly DO close is the excised version (§3.2). Dictionary in §3.1.

4. **Master chain (task 2): written in §4**, both scenarios, with per-lemma status and
   verifier. Beyond the tasked triple {P′_tw, DET-GRAM, S2-1-checkpoints} there are
   THREE remaining interfaces, none previously listed in §75's chain: (i) the shared
   consumer census defect found by A3 (joint-orbit repair + NC2-type floor positivity
   — gates BOTH scenarios); (ii) internal verification of the two windows'
   claimed-PROVED components (depth-energy, local-to-global, zero-detector insertion —
   in flight, wf assembly-verify-detgram; until banked they are CITED-W); (iii) the
   x-anchored quantifier repair of (DH-pow) (C4 §6 refuted the F1 x-free equivalence;
   the horde form must carry the floor in (qT)-form, which the assembly happens to
   deliver). DIAL: b* = 30/13, c* = 2/15 UNMOVED by everything here.

---

## §1. Task 1 — the 2/15 convergence check

### 1.1 §70's absorbability constant, from first principles

W13 §5.3–5.4 inserts a zero-density bound at product 2^jT₁ ≤ x^{1−c} (c = window
exponent of the detector cell, y = x^c, T₁ ≤ x/y). Dominant-block integrand
exp[(1−σ)(b(σ)(1−c) − 2)𝓛]: absorbable iff b(σ)(1−c) < 2 for all σ on the strip
⟺ sup_σ b(σ) · (1−c) < 2 ⟺ c > 1 − 2/b₀. With the canon family envelope peak
b₀ = 30/13 (GM2 at σ = 7/10, ERDOS9_NEW_CANON §5):

    c* = 1 − 2/b₀ = 1 − 26/30 = **2/15**,  equivalently  (30/13)·(13/15) = 2 exactly.

Structural meaning: 1 − 2/b₀ is precisely the almost-all-short-intervals exponent the
b₀ record buys (primes in almost all [X, X+X^{2/15+δ}]) — the Guth–Maynard record's
shadow. Re-verified: 2 − b₀(13/15) = 0 exact.

### 1.2 S2-1's exponent floor, from first principles

The floor ε = 2/15 + ρ₀ + δ is engineered so the sub-conductor-floor slices are
absorbable UNCONDITIONALLY: a slice at conductor exponent ϑ_i < ρ₀ inserted at
product x^{1+ϑ_i−ϑ_j−ϑ_s} ≤ x^{1+ρ₀−ε} = x^{13/15−δ} has margin
2 − b₀(13/15−δ) = (30/13)δ > 0 (S21_A1 §3.1, re-checked). I.e.

    ε = (1 − 2/b₀) + ρ₀ + δ = λ₀ + conductor-floor shift + margin.

Same constant λ₀, same reason: the boundary of the b₀-envelope's absorbability, with
the ρ₀ shift exactly compensating the conductor floor and δ the fixed margin.

### 1.3 Window 2 §9's restricted-conductor threshold, from first principles

If the assembly lemmas hold only for primitive conductor q ≥ T^κ, the complement
q < T^κ is priced by the unconditional envelope in T alone: N ≪ T^{b₀(1−σ)+ε}.
Rescaled to the hybrid variable X = qT (worst case q = T^κ, T = X^{1/(1+κ)}):
exponent b₀/(1+κ) per (1−σ)-power of X. Hence b_partial(σ,κ) = max(2, b₀(σ)/(1+κ)),
and b = 2 at the peak σ = 7/10 iff

    b₀/(1+κ) ≤ 2 ⟺ κ ≥ b₀/2 − 1 = 15/13 − 1 = **2/13**  (T-form)
    ⟺ q ≥ X^{κ/(1+κ)} = X^{(2/13)/(15/13)} = X^{2/15} = X^{1−2/b₀}  (X-form).

Re-verified exact: (30/13)/(15/13) = 2; (2/13)/(1+2/13) = 2/15. **The 2/13 and 2/15
are the same floor in different normalizations** — κ measured against T vs against
X = qT. Same constant λ₀ = 1 − 2/b₀ again, same reason: where the b₀ record reaches
grade 2 on the complementary variable.

### 1.4 Verdict + the mesh, stated precisely

**SAME CONSTANT, SAME STRUCTURAL REASON — the Guth–Maynard record's shadow, engine
identity b₀·(1−λ₀) = 2.** Honesty note: the three appearances are not independent
evidence for b₀ itself — all three consume the same canon envelope; the convergence
is a strong CONSISTENCY check across the two ends of the pipeline (detector-window
floor vs conductor floor), which is exactly what §75 claimed. Additionally:

- **Mesh direction (assembly ⟹ (DH-pow)):** consumed (DH-pow) instances satisfy
  2^i ≥ x^{ρ₀}, 2^iT₁ ≤ x ⟹ 2^i ≥ (2^iT₁)^{ρ₀} (C4 (6.3), consumed direction — the
  only direction needed). Choose ρ₀ ∈ (2/15, 17/60) (nonempty, e.g. 1/5): then every
  consumed instance has q ≥ (qT)^{2/15+}, exactly where window 2's complement formula
  delivers b = 2. **The mesh is real and exact** — conditional, of course, on the
  assembly lemmas, one of which is now refuted-as-stated (§2).
- C4 §6's refutation of the x-free EQUIVALENCE (q ≥ (qT)^κ does not imply q ≥ X^{ρ₀};
  counterexample q=2, T=1) does NOT break the mesh: the assembly proves the
  (qT)-form statement, which is the stronger, x-free hypothesis side; only the horde
  prompt's claimed equivalence needed repair (already flagged REFUTED-AS-STATED there).
- Budget cross-check: the cusp of §2, priced as a completion loss, costs Q^{1/6};
  1/6 > 2/13 = 4(1−θ)/13|_{θ=1/2} > 1/15 = (4−6θ)/15|_{θ=1/2} — i.e. the cusp
  exceeds even the PROGRESS budget of §75(3), not just the DH budget. It cannot be
  absorbed as a loss; it must be excised or ℓ²-weighted (§3.3).

---

## §2. NEW NUMERICS — P′_tw as stated is refuted (the cusp transfers to the plain phase)

Instrument (scratchpad `ptw_probe.py`, `ptw_growth.py`): F(X) = (log(1+4X)−4X)/8 by
exact integer 2-adic series mod 2^{m+6} (the validated FABLE_R1_V2 evaluator,
coefficients c_k = (−1)^{k+1}2^{2k−3−v₂(k)}·inv(odd k)); for each (A, A′, v) ONE FFT
gives T(h) = Σ_{x odd mod Q} e_Q(A·F(x) − A′·F(x−v) + hx) for ALL 2^m twist classes h
exactly; every reported extreme re-verified by direct summation (assert-guarded, zero
discrepancies). h = 0 column reproduces banked R1 exactly (max ratio 1.414214 = √2 —
instrument interlock). Coverage: m = 10..22, r ∈ {1,2,3,m/2,m−3,m−2}-type sweeps +
focused family scans, ~3.3·10⁸ twisted sums.

**Finding: single bad family, diagonal-law growth.** All (s, t = v₂(h)) strata are
bounded by 1.42 except the locked family **s = v₂(v) = r−3, t = v₂(h) = r−2** (r ≥ 3;
r = 1, 2 clean everywhere — the H-model's shallow-ρ vanishing, mirrored):

| m (r=3, s=0, t=1) | 10 | 12 | 14 | 16 | 18 | 20 | 22 |
|---|---|---|---|---|---|---|---|
| sup_h ratio to 2^{(m+r)/2} | 5.23 | 5.66 | 7.85 | 10.45 | 11.31* | 15.69 | **20.91** |

(*draw-dependent — the blow-up lives on a locked sub-class of h, as in the H-model;
the m=18 first-probe sup was 11.31.) Same growth at (r=4, s=1, t=2): 16.000 = 2⁴
exactly at m=22; (r=5, s=2, t=3): 11.31 at m=20. **Law: ratio = 2^{M/6+κ(M mod 3)},
M = m+4−r — value-for-value the banked H-model cusp table** (T1TWIST_P2 §4: M=15:
7.846, M=17: 10.45, M=19: 11.31, M=21: 15.69, M=23: 20.91 — all reproduced here at
M = m+4−r; and sup|T| at plain (m=22, r=3) equals the H-model (N=24, ρ=1) sup
121094.74 to all printed digits, both = 2^{16.886}).

**Certificate (direct summation only, no FFT):** m=22, r=3: A=2828539, A′=1910435
(d = 8·δ), v=4102623 (odd), h=738834 (v₂=1): |T| = 121094.738 = 2^{16.886};
2^{2m/3} = 2^{14.67}-scale target Q^{1/2+ε}2^{3θ}: ratio to 2·2^{(m+r)/2} = 10.45;
growth in m at FIXED r=3 ⟹ no C_θ, no ε < 1/6 rescues the statement. Also
(from `ptw_probe.py`, m=20): A=183345, A′=181801, v=435159, h=29350, ratio 15.69.

**Grade: REFUTED-numerically** — same evidentiary standard on which the program
banked the T1-twist refutation (N1/P2: certificates + exhaustive-in-twist law over 7+
octaves; the symbolic lower-bound cascade is likewise not derived here). Escape
hatches checked: the bad tuples are genuinely off-diagonal (A ≠ A′, r ≥ 3 arbitrary,
v ≠ 0, v odd — HALF of all shifts at r = 3), so diagonal/involution removal (C → C∘)
cannot excise the family; the untwisted h=0 kernel on the same tuples is 0 (R1
off-resonance vanishing — the twist resurrects a vanishing stratum, exactly the
H-model mechanism). Not re-mapped here: the finer mod-4 lock on h/2^{r−2} (P2 saw
ξ₂ ≡ 1 mod 4 only; expect the same λ-parity split — flagged for the restatement).

---

## §3. Task 3 — the T1-twist ≡ P′_tw identification, precisely

### 3.1 The exact gap between the two objects

| | T1-twist (struck, REFUTED) | P′_tw (§75, now also REFUTED as stated) |
|---|---|---|
| phase | H = H₂ tied germ (no quadratic leg; w₃=w₄=6) | F = −X² + 8H₂ (plain, unit quadratic leg) |
| domain | all x mod 2^N | x odd mod Q, and C∘ (diagonal/involution removed) |
| shift strata | resonant stratum v₂(v) = ρ+1 only | ALL v (R1 resonance is s = r) |
| loss | 2^{ρ/2}, absolute C | Q^ε · 2^{θ·r}, θ < 1, C_θ |
| cusp | v₂(ξ) = ρ+2, law 2^{2N/3+ρ/2}·2^{κ} | **v₂(v) = r−3, v₂(h) = r−2, law 2^{2m/3+O(1)}** (this session) |

§75's identification line ("P′_tw ≡ THE T1-TWIST OBJECT") was therefore imprecise as
written — different kernels — and §75's optimism ("R1's terminal lemma is already
twist-tolerant") evaluated the WRONG branch: the terminal lemma is indeed tolerant of
even linear twists, but the cusp enters through an odd folded residual that forces an
odd-center recentering where the quadratic Hasse parity degenerates (P2 §4:
K₃^{[2]}(1) ≡ 0 mod 2). The plain phase's unit quadratic leg protects the TOP rung
only; at shallow v (s = r−3) the quadratic legs of the two characters cancel to depth
r while the completion twist h resonates one rung below — same cusp, new coordinates.

### 3.2 The dictionary, and what R1's machinery does close

Observed (numerically exact): plain (m, r, s=r−3, t=r−2) ↔ H-model (N, ρ, v₂(ξ)=ρ+2)
with M := N−ρ = m+4−r, identical sup values and identical mod-3 fine structure κ(·).
This is the expected chart shift (odd-x Postnikov recentering consumes 2 levels;
r ↦ ρ+2 matches the two extracted quadratic levels), though the full parameter map
(v ↦ v_loc, h ↦ ξ) is NOT derived symbolically here — flagged as part of the
restatement work. What IS closable with existing machinery: the **excised** bound

    (P′_tw-exc)  |C∘_{A,A′}(v;h)| ≤ C·Q^{1/2}·2^{r/2}   for all (v,h) with
                 (v₂(v), v₂(h)) ≠ (r−3, r−2),   plus
    (P′_tw-cusp) |C∘| ≤ C·2^{2m/3+O(1)}  on the cusp family,

by running R1's PROVED V1 skeleton (rung chart, all-orders Taylor control, terminal
Gauss lemma with arbitrary linear coefficient — banked, FABLE_R1_VERDICT) through
P2 §3's twist-class folding; the analogous excised classification is fully PROVED for
the H-model (P2 §5, C = 8, three exact-vanishing classes). Status: OPEN but
template-complete; the numerics of §2 already pin the case map a proof must
reproduce. NOTE the excised statement above is the numerics-supported SHAPE, not yet
a stated-and-struck lemma.

### 3.3 What the assembly now needs instead of P′_tw

**DET-GRAM must absorb a third clause (call it DET-GRAM-C, cusp control):** the
completion modes (v_ν; h_ν) generated at τ = t_i − t_j ≠ 0 must either (a) avoid the
family (v₂(v), v₂(h)) = (r−3, r−2) mod the finer h-lock, or (b) place total weight
≪ Q^{−1/6} (sup-currency) on it, or (c) consume |C∘| in ℓ²-currency — the cusp class
is Parseval-flat (P2 §1: ℓ²-mean over the support is exactly 2^{(N+ρ)/2}-scale;
density of the bad class ~2^{−s−3}) so any Gram bound that integrates completion
weights in ℓ² survives untouched. Route (c) is the natural one for a Hilbert/Gram
expansion and was already anticipated as T1TWIST_P2 §5(b). Until one of (a)–(c) is
stated and proved, **§75's "(A) conditional PROVED ×2" has no valid hypothesis set.**

---

## §4. Task 2 — THE RECONCILED MASTER CHAIN (today's state → #9-complete)

Banked/verified layer (internal, this workspace): tied-leg model theorem (§72,
PROVED); R1 plain-phase theorem (FABLE_R1_VERDICT, PROVED, C=√2 resonant); T1-twist
refutation + excised H-model classification (N1/P2); S3-A/B no-go + S2-2 (audited by
A2, pending canon fold); S2-1 audits A1+A2 PASSED; checkpoints C1/C3/C5 closed by
exact detector-dilation conjugacy (SOL2_EXPONENT_FLOOR, C5 conditional on the
repaired census (23)); C4 PROVED-MOD-DEBTS (SOL2_C4; x-free equivalence
REFUTED-AS-STATED, x-anchored quantifier of record); C2 half-closed (A3: restriction
census-neutral PASSES; shared census defect = GAP, see L7).

**The chain, with owners and status** (→ = implication of record):

| # | lemma / arrow | status | verified by |
|---|---|---|---|
| L1 | (P′_tw-exc) + (P′_tw-cusp) — restated twisted-kernel bounds (§3.2) | **OPEN** (was "P′_tw, striking"; uniform form REFUTED §2) | numerics this session; proof = R1-V1 skeleton × P2 folding, to be struck |
| L2 | DET-GRAM + **DET-GRAM-C** (§3.3 (a)/(b)/(c)) | **OPEN** (new front, now with a third clause) | — |
| L3 | windows' internals: depth-energy (global S_θ ≪ X^θR^{2−θ}, per-interval S_θ ≪ C_θR_IQ_I), local-to-global (U₀, L ≪ 1+X/V²), zero-detector insertion (class-I powering, class-II Y=X^{1/2}, Δb = η(4σ−2)/(1−σ) conv.), θ-gap analysis / C_θ form, b_partial complement | CITED-W ×2 (external windows agree; NOT internally banked) | wf assembly-verify-detgram IN FLIGHT |
| L4 | (A): L1+L2+L3 ⟹ R ≪ X^ε(M²V^{−2}+XM²V^{−4}) ⟹ b = 2 on (1/2, 25/32) for primitive 2-power q ≥ X^{2/15} | conditional; must be RE-DERIVED with the mixed envelope of L1 (cusp term through the Gram bookkeeping) | — |
| L5 | L4 ⟹ (DH-pow), any fixed ρ₀ ∈ (2/15, 17/60), x-anchored form | PROVED-mesh (§1.4) modulo L4 | this file §1.4; C4 (6.3) |
| L6 | (DH-pow) ⟹ W-restricted(c) ∀c ⟹ Var*_ε = o(Ā_ε⁴x) | C4 PROVED-MOD-DEBTS; C1/C3 PROVED (conjugacy); inherited debts: FB-2 tier-(ii)+G5 [25/32, 21/26), P5b/E7 σ→1 edge, Chen Prop 3.1, S-W ineffectivity | S21_A1 §3, SOL2_C4, SOL2_EXPONENT_FLOOR |
| L7 | consumer: M_ε ≍ Ā_ε²·𝔖₂^{joint} floor + Chebyshev ⟹ d̄(E9) = 0 | **GAP (SHARED)** — A3's product-census defect (∏λ_p wrong by 4.92 at the Fermat fingerprint class); repair mechanical + ONE structural input: NC2-type floor positivity (div-1536-scope certificate exists) | FABLE_S21_A3 §4 |

**SCENARIO 1 (S2-1 completes: L6 debts stay debts, L7 repaired).**
#9 ⟸ {L1, L2, L3-banking, L4 re-derivation, L7 repair}. The ζ half is DELETED
(§74); the principal-character complement is moot (L5 mesh). Everything left lives at
2-power conductors ≥ X^{2/15} — program-owned machinery.

**SCENARIO 2 (S2-1 fails at a remaining gate — the only live candidates now being
L7's floor positivity and the L6 inherited debts, since A1/A2/A3-restriction/C1–C5
all passed or closed).** Fall back to §70's reduction: #9 ⟸ (ζ-DH-𝒲) + family half.
L1–L4 still close the FAMILY half (q ≥ X^{2/15}); window 2 §9's
b_partial = max(2, b₀/(1+κ)) prices the principal complement; the residue is exactly
(ζ-DH-𝒲) — famous-hard. NOTE: L7's census defect gates Scenario 2 EQUALLY (A3:
"also §70's reduction of record as currently written") — it is not an S2-1-specific
risk, and its repair serves both scenarios.

**Interfaces NOT covered by {P′_tw, DET-GRAM, S2-1-checkpoints} (the tasked
question):** three, all now on the record — (1) L7's joint-census repair + NC2 floor
positivity (consumer-side, both scenarios; the only remaining item with structural
content outside the assembly); (2) L3's internal banking (the two windows are
external claims; the program's own rule — nothing banked on external say-so — makes
this a gate, currently in flight); (3) the (DH-pow) quantifier repair (x-anchored
form of record after C4 §6; horde prompts must carry the (qT)-form floor ≥ 2/15,
which is precisely what L4 delivers — a narrowing, not new work). Plus the
now-explicit L1/L2 restatement work of §3. The Postnikov validity floor (i ≥ i₀ = 4)
is subsumed: consumed conductors are ≥ x^{ρ₀} → ∞.

**DIAL: b\* = 30/13, c\* = 2/15 UNMOVED** — nothing here is a 6-gate event; the
session's net effect on the chain is one refutation (P′_tw as stated), one
restatement (L1/L2), and one exactness proof (the 2/15 mesh).

---

## §5. Fail-closed inventory

PROVED/verified this session: §1's three derivations and the exactness checks
((30/13)(13/15) = 2; (2/13)/(15/13) = 2/15; b₀/2 − 1 = 2/13; 17/60 window nonempty;
1/6 > 2/13 > 1/15 budget comparison); the §1.4 mesh direction; §2's refutation
certificates (direct-summation-verified; instrument interlocked against banked R1 at
h=0 and against the banked H-model cusp table value-for-value). REFUTED: P′_tw as
stated (uniform-in-h, any θ<1, any ε<1/6); §75's identification-as-proof-route.
CITED-W (not re-verified): the windows' L3 components; A3's census-defect arithmetic
(display-verified only); C4/conjugacy interiors. NOT claimed: any symbolic derivation
of the plain-phase cusp cascade or the full (v,h) ↦ (v_loc, ξ) dictionary; any
progress on L1–L3; any dial movement. Scripts: scratchpad `ptw_probe.py`,
`ptw_growth.py` (seeds 20260718, 424242; FFT extremes assert-checked against direct
sums; h=0 interlock √2 exact).

NO PUBLISHING — vault only. PENDING-AUDIT (canon discipline).
