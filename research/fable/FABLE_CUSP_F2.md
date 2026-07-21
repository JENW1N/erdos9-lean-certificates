# FABLE_CUSP_F2 — Route (b): ℓ²-averaged DET-GRAM consumption — fail-closed adjudication
(2026-07-18/19, TASK F2 of §78, session b3ba2db7. Sources read in full this session:
FABLE_T1TWIST_VERDICT (refutation + banked salvage + Fourier frame), FABLE_T1TWIST_P2
(§1–§2 Parseval/autocorrelation frame, §3 class map, §4 cusp, §5 routes), FABLE_TIED_VERDICT,
FABLE_TIED_CONSUMER, FABLE_DETGRAM_ATTEMPT (§1–§5, the Gram skeleton + MISSING SUB-LEMMA),
FABLE_ASM_W1 ((a),(b),(f) — depth-energy, local Gram assembly, completion budgets),
FABLE_MASTER_CHAIN (§1.4 budget comparison, §2 plain-phase cusp transfer, §3.3 DET-GRAM-C),
AGENT8_BILINEAR (§0–§3 Plancherel/bent saturation), FABLE_NU_MULTIPLICITY,
FABLE_DIAL_ADJUDICATOR (C6 fence). New numerics: none needed — this is exponent bookkeeping;
all fraction identities re-verified exactly in scratchpad (all pass). Grades fail-closed:
PROVED / PROVED-conditional / GAP / REFUTED.)

## §0. VERDICT UP FRONT

**ROUTE (b) AS A STANDALONE REPAIR: PARTIAL — it does NOT close the transfer by itself.**
Three separately-graded findings:

1. **The crux question (task (1)) is answered YES — and it is the genuinely new positive
   result of this strike: the Gram/duality step DOES permit ℓ²-normalized consumption of
   the completion modes at a fixed character pair, and this is EXEMPT from the F2-fence
   (bent-rigidity gate C6). PROVED-level bookkeeping, §1.** The downstream large-value
   bound needs neither sup_ν|C∘| nor Σ_ν|C∘|² as such; it needs only a per-pair scalar
   bound |B_ij| ≪ X^ε(M/Q)·2^{θv_ij}, and any true inequality on Σ_ν ω_ν C∘ may produce
   it. Weighted Cauchy–Schwarz in ν does not touch the character index, so the
   cross-character gain 2^{θv_ij} is retained pointwise per pair — C6 and the (26a)
   projection loss are not triggered.

2. **But permission is not power: Parseval-flatness does NOT bound the ℓ²-aggregate that
   actually arises. GAP, §2–§3.** Parseval controls the ℓ² of the kernel over the twist
   class in COUNTING measure; the consumption integrates it against the COMPLETION-WEIGHT
   measure (Dirichlet/Mellin weights, ℓ¹-normalized ≍ log, with peaks ≍ F/Q at small |h|).
   Nothing banked prevents the weight measure from aligning with the cusp class's Parseval
   mass, which the banked Airy-point theorem says concentrates at/near ONE germ-computable
   point ξ* per modulus. The fail-closed worst case retains an excess
   **Q^{1/6}·2^{−7ρ/6+O(1)}** over the target (granting P2's numerically-certified cusp
   ceiling; **Q^{1/4}·2^{−5ρ/4+O(1)}** from banked-only ingredients). The ℓ² averaging
   genuinely buys the class-density discount 2^{−ρ−3} — that is real and new — but the
   Q-power survives.

3. **Budget re-run (task (2)), two ledgers.** (i) Under the flat-share hypothesis (W-flat)
   stated in §4.1, the cusp contributes 2^{(N−ρ−3)/2} = flat Parseval share × density^{1/2},
   which is SUB-target by 2^{−ρ−3/2}: effective κ = O(ε) ≤ 1/15 with the entire DH budget
   untouched, and (CD4) survives verbatim (strata sum converges faster than the main term).
   (ii) Unconditionally, the cusp enters the Gram inequality as an additive X^ε·M²Q^{−5/6}·R_I²
   term; absorption requires V² ≥ X^ε M²Q^{−5/6}, i.e. **q ≥ M^{12(1−σ)/5}** — at σ = 7/10,
   M = X^{1/2} this is q ≥ X^{9/25} = X^{0.36} (banked-only: q ≥ X^{2/5}), while the
   conductor floor the assembly exists to cover is q ≍ X^{2/15} ≈ X^{0.133}. Solving at the
   floor requires σ ≥ 8/9 > 25/32: **route (b) unconditional covers NO part of the strip at
   the floor conductor.** Fail-closed: GAP there.

**Consequence (task (3)): routes (a) and (b) are not alternatives — (b)'s residual
hypothesis IS a weakened form of (a).** The correct repair is the MERGED route: use (b)'s
ℓ²-consumption frame (fence-exempt, PROVED here) to reduce what must be proved about the
completion twists from "never hit v₂(ξ_loc) = ρ+2" to the strictly weaker (W-flat): "the
completion-weight mass on the cusp class is ≪ X^ε·2^{−ρ−3} and the top weights avoid the
Airy sub-class" — a valuation/position bookkeeping statement about ξ_loc, i.e. exactly the
T1-depth-genre computation route (a) already requires. DIAL: b* = 30/13, c* = 2/15 UNMOVED.

---

## §1. Task (1) — what the Gram/duality step actually consumes, exactly

### 1.1 The consumption point

DETGRAM §1 (PROVED): (R_I V)² ≤ ‖a‖²·Σ_{i,j} b_i b̄_j G_{ij} with unit phases b_i, then
the triangle inequality: R_I²V² ≪ X^ε M(G_diag + Σ_{i≠j}|G_{ij}|). Two facts decide the
crux:

- **Absolute values are taken at the PAIR level, once, before anything else.** No
  downstream step (depth-energy Σ 2^{θv_{ij}}, local-to-global, insertion) sees the sign,
  phase, or internal ν-structure of B_ij; each consumes only the scalar |B_ij|. There is
  no second squaring in ν anywhere in the chain.
- Therefore the downstream large-value bound needs **neither** sup_ν|C∘| **nor**
  Σ_ν|C∘|²: it needs a NUMBER per pair, |B_ij| ≤ X^ε(M/Q)2^{θv_{ij}}, obtained by ANY
  true estimate of |Σ_ν ω_ν C∘(v_ν;h_ν)|. Sup-normalization
  (Σ_ν|ω_ν||C∘| ≤ Σ|ω_ν|·sup|C∘|) is merely the historically chosen inequality; weighted
  Cauchy–Schwarz in ν,
      Σ_ν|ω_ν||C∘| ≤ (Σ_ν|ω_ν|)^{1/2}·(Σ_ν|ω_ν||C∘|²)^{1/2},
  is equally legitimate. **ℓ²-normalization is PERMITTED.**

### 1.2 The fence exemption, determined exactly

The F2-fence (gate C6, FABLE_DIAL_ADJUDICATOR; the bent-rigidity wall of AGENT8 Thm 1/2A)
fences any route that evaluates the CROSS-CHARACTER cancellation through an ℓ²/CS identity
over the character family or its dual box: those saturate at η = 0 because the kernel is
Parseval-flat in that aspect (AGENT8 (1.4): after the second moment in the character
aspect there is no phase left to cancel). The ν-average is exempt for three reasons,
checked against the fence's own wording:

1. The CS is at FIXED (i,j): the character index is never squared or averaged; the
   per-pair depth gain 2^{θv_{ij}} — the gate-(ii) cancellation input, which is what C6
   protects — enters pointwise per pair exactly as in the sup-normalized version
   (FABLE_TIED_CONSUMER §1's "signed, pointwise, pre-ℓ²" requirement is a requirement in
   the PAIR variable; it is untouched).
2. The (26a) projection loss (sharp D-factor, SOL2 §4) is triggered by two-jet CS over
   the projection/character index; ν-CS performs no projection.
3. AGENT8's bent saturation (RMS scale Q, not Q^{1/2}, for the full two-frequency box)
   concerns the ℓ² of the kernel over BOTH box coordinates; here one coordinate (the
   pair) stays in ℓ¹/sup and only the completion coordinate is ℓ²-averaged. The
   saturation identity is not formed.

**Determination: the Gram/duality step permits ℓ²-normalized weights in ν; C6/26a/bent
do not fire.** (What C6 DOES still forbid — and §2 confirms it bites — is pretending the
BLUNT ℓ² bound over all modes has cancellation in it: full-CS over the whole dual group
reproduces exactly the trivial completion bound (FQ)^{1/2}, the bent-saturated scale.
The fence is evaded only by the HYBRID consumption: banked sup-currency C = 8 on the
density-1 classes + ℓ² only on the excised cusp class.)

### 1.3 One structural caveat: the mode family has two possible shapes

The two-parameter kernel reaches the Gram entry only through the MISSING SUB-LEMMA
(DETGRAM §5 — still unproved; nothing here changes that). Its conclusion can come in two
shapes, and the ℓ² route behaves oppositely on them:

- **Shape-1 (as literally stated in DETGRAM §5): O(X^ε) modes, Σ|ω_ν| ≪ X^ε.** Then
  ℓ²-in-ν is vacuous: over ≤ X^ε points, (Σ_ν|ω_ν||C∘|²)^{1/2} ≥ (min|ω|)^{1/2}·sup|C∘|
  up to X^ε — a single cusp mode with weight ≍ 1/polylog already costs the full
  sup-currency loss Q^{1/6} with NO density discount. **In Shape-1, only avoidance
  (route (a)) can work. Route (b) is structurally empty there.**
- **Shape-2 (the incomplete-window Dirichlet completion, the shape T1TWIST_VERDICT §4(b)
  and MASTER_CHAIN §3.3(c) envision):** modes = ALL h mod Q, weights ω_h = ĉ_I(h) with
  |ĉ(h)| ≤ min(F/Q, 1/|h|), Σ_h|ĉ| ≍ log Q = X^ε (ℓ¹ ✓), Σ_h|ĉ|² = F/Q (Parseval of the
  window indicator). Here the class is rich and ℓ² averaging is meaningful. §2–§4 run
  this shape.

---

## §2. The ℓ² mechanics on Shape-2: what Parseval actually gives

Notation on the H-model normal form (all statements modulo T1-ledger/T1-depth, unchanged
and still open): Q = 2^N ball modulus, kernel T(ξ), support ξ ∈ 2^ρZ, target
2^{(N+ρ)/2}, cusp class 𝒞 = {v₂(ξ) = ρ+2} of density 2^{−ρ−3} (in all ξ; 1/8 of the
support), banked salvage |T| ≤ 8·2^{(N+ρ)/2} off 𝒞 (PROVED ×2), Fourier frame
Σ_ξ|T|² = 2^{2N} (PROVED), uniform fallback |T| ≤ 2^{3/2}·2^{(3N+ρ)/4} (PROVED),
cusp ceiling sup_𝒞|T| ≤ C·2^{(2N+ρ)/3} (NUMERIC only, P2 §4 caveat — an inherited debt
of any route that consumes it), Airy concentration: sup attained at the single
germ-computable ξ* (P1 Thm 3, PROVED as a lower-bound/location statement).

**Lemma F2.1 (class ℓ²-mass — PROVED, trivial but load-bearing).** Σ_{ξ∈𝒞}|T(ξ)|² ≤
Σ_ξ|T(ξ)|² = 2^{2N}; hence the cusp-class RMS in counting measure is
≤ (2^{2N}/2^{N−ρ−3})^{1/2} = 2^{(N+ρ+3)/2} — flat share × 2^{3/2}. So ℓ² OVER THE FULL
CLASS IN COUNTING MEASURE is controlled by pure Parseval, with no need for the graded
tail (T1-grade). This is the true content of "Parseval-flat ⟹ trivially bounded", and it
is why the ℓ² idea is tempting.

**The catch.** The consumption is not Σ_{ξ∈𝒞}|T|² but Σ_{h∈𝒞} |ĉ(h)| |T(h)| — the class
mass integrated against the WEIGHT measure. Parseval constrains the total and per-level
counts (Chebyshev: #{|T| ≥ λ·2^{(N+ρ)/2}} ≤ 2^{N−ρ}λ^{−2}, PROVED), but says nothing
about WHERE in the class the mass sits relative to the weight profile. The banked Airy
theorem says the sup sits at ONE point ξ*; if the small-|h| representatives (weight F/Q)
include ξ* or its 2-adic neighborhood, the weighted sum is large even though the counting
RMS is flat. Averaging cannot remove a concentration whose location is unconstrained:
**the cusp cannot be averaged away; it must be located.**

Also checked and closed: bounding Σ_{h∈𝒞}|ĉ||T| by full class-CS,
(Σ_𝒞|ĉ|²)^{1/2}(Σ_𝒞|T|²)^{1/2} ≤ (2^{−ρ}F/Q)^{1/2}·2^N = 2^{−ρ/2}(FQ)^{1/2}, loses
F^{1/2}2^{−ρ} against the target — the bent-saturated scale again (class restriction
does not evade C6 because the class still has ~Q·2^{−ρ−3} modes and macroscopic Parseval
mass). And extracting signed cancellation from Σ_h ĉ(h)T(h) across the class is the
same-family self-similar sum of P2 Thm 2.3's cap discussion — "the route closes only by
becoming the direct proof". Not available.

---

## §3. The fail-closed worst case (adversarial alignment) — the residual excess

Adversary: distribute the class's Parseval budget 2^{2N} over 𝒞 subject to the banked
pointwise caps, placed on the largest weights. Weight profile: (Q/F)·2^{−ρ−3} "top-zone"
cusp modes at weight ≍ F/Q (nonempty iff 2^{ρ+2} ≤ Q/F; otherwise the minimal cusp
weight is ≍ 2^{−ρ−2} and the same orders result), then the 1/|h| tail.

**(i) Granting the numeric cusp ceiling T_max = C·2^{(2N+ρ)/3}.** Filling the top zone at
T_max is Parseval-feasible ((Q/F)2^{−ρ−3}T_max² ≤ 2^{2N} ⟺ Q^{1/2} ≤ F·2^{ρ/2+3}, true
since F ≥ Q^{1/2} in the operative regime F ≤ Q ≤ F²): contribution
2^{−ρ−3}·T_max; the 1/|h| tail adds O(log) of the same. Hence

    cusp aggregate ≤ X^ε·2^{−ρ}·2^{(2N+ρ)/3},  excess over target = **Q^{1/6}·2^{−7ρ/6+O(1)}**,

and this is ATTAINED by an admissible configuration — no unconditional improvement is
possible from {Parseval, Chebyshev, pointwise ceiling} alone. (Exponent check:
(2N+ρ)/3 − (N+ρ)/2 = (N−ρ)/6.)

**(ii) Banked-only (fallback cap 2^{3/2}·2^{(3N+ρ)/4}, PROVED — H-model; the plain-phase
analogue is template-level via the R1-V1 skeleton, NOT yet banked, flagged).** Same
computation with P = 2^{(3N+ρ)/4}: top zone fills at P (feasible), dyadic tail
contributes O(log)·2^{−ρ}P:

    cusp aggregate ≤ X^ε·2^{−ρ}·2^{(3N+ρ)/4},  excess = **Q^{1/4}·2^{−5ρ/4+O(1)}**.

(If not even the fallback is granted for the operative phase, the trivial cap |T| ≤ Q
lets a single top-zone mode contribute (F/Q)·Q = F — excess F/(Q^{1/2}2^{ρ/2}) — total
collapse; so the fallback must be transferred to the actual renormalized phase as part of
any closure. Listed as debt D3 in §5.)

**What ℓ² DID buy.** Sup-normalized consumption of the cusp costs excess
Q^{1/6}·2^{−ρ/6} (Σ|ĉ| ≍ log times T_max/target). The ℓ²/Parseval information reduces
this to Q^{1/6}·2^{−7ρ/6}: exactly the class-density discount 2^{−ρ−3+O(1)}, task's
intuition confirmed — but as a DEPTH discount only, not a Q-saving. The Q^{1/6} is
structural: Parseval permits the class mass to sit on the top weights.

---

## §4. Task (2) — the budget re-run

### 4.1 Conditional ledger: under (W-flat), κ_eff = O(ε) ≤ 1/15 with full slack

**Hypothesis (W-flat) (stated exactly; NOT proved anywhere):** the completion-weight
measure of the actual renormalized block satisfies
  (i) Σ_{ν: h_ν∈𝒞}|ω_ν| ≪ X^ε·2^{−ρ−3}  (fair class share), and
  (ii) Σ_ν |ω_ν|·|C∘(v_ν;h_ν)|² ≪ X^ε·2^N·Σ_ν|ω_ν|  (weighted mean square ≤ the flat
       full-group Parseval mean 2^N; equivalently: no alignment of the top weights with
       the Airy sub-class).

Then weighted-CS gives cusp aggregate ≤ X^ε·(2^{−ρ−3})^{1/2}·(2^N)^{1/2} =
X^ε·2^{N/2}·(2^{−ρ−3})^{1/2} — precisely the task's flat share — which is SUB-target:

    2^{(N−ρ−3)/2} / 2^{(N+ρ)/2} = 2^{−ρ−3/2} < 1.

Per-pair envelope: |B_ij| ≪ X^ε(M/Q)[2^{v_{ij}/2} + 2^{−v_{ij}−3/2}] — the cusp addend is
dominated by the main term at EVERY depth. Effective completion loss: Σ_ν-currency stays
≪ X^ε, i.e. **κ_eff = O(ε), against budget κ ≤ (4−6θ)/15 = 1/15 at θ = 1/2 (ASM_W1 (f)):
in budget with the entire 1/15 untouched.** Consumer strata sum (TIED_CONSUMER §2):
main Σ_r 2^{−r}·2^{r/2} = O(1); cusp correction Σ_r 2^{−r}·2^{r/2}·2^{−r−3/2} ≤
2^{−3/2}·Σ_r 2^{−3r/2} = O(1), converging faster. **(CD4) survives verbatim:**
E₄ ≪ polylog·(F⁶ + F⁸·2^{−L}), and the window-2 assembly (ASM_W1 (b)) closes at every
θ < 1 exactly as reconstructed. So IF (W-flat), route (b) closes gate (ii)'s consumption
with the banked density-1 salvage (C = 8) + flat cusp share.

### 4.2 Unconditional ledger: the Gram absorption fails on the floor

With the §3 worst case, the cusp is an ADDITIVE term, not a multiplicative loss:
|B_ij|_cusp ≤ X^ε(M/Q^{3/2})·2^{−2v_{ij}/3}·Q^{2/3} = X^ε·M·Q^{−5/6}·2^{−2v_{ij}/3}
(ceiling granted; Q^{−3/4} banked-only). Summed over pairs (negative depth exponent ⟹
shallow pairs dominate, no depth-energy help needed or possible):
G_off,cusp ≪ X^ε·M·Q^{−5/6}·R_I². The Gram inequality becomes

    R_I V² ≪ X^ε[M²(1 + V²/q) + M²Q^{−5/6}·R_I],

absorbable iff **V² ≥ 2X^ε·M²·Q^{−5/6}**, i.e. (V = M^σ) iff **q ≥ M^{12(1−σ)/5}**
(banked-only: q ≥ M^{8(1−σ)/3}); otherwise the inequality returns nothing. Exact
thresholds (M = X^{1/2}, verified as fractions):

| σ | ceiling-granted threshold | banked-only |
|---|---|---|
| 1/2⁺ | q ≥ M^{6/5} = X^{3/5} | q ≥ M^{4/3} = X^{2/3} |
| 7/10 | q ≥ M^{18/25} = X^{9/25} | q ≥ M^{4/5} = X^{2/5} |
| 25/32 | q ≥ M^{21/40} = X^{21/80} | q ≥ M^{7/12} = X^{7/24} |

The assembly's raison d'être is the conductor floor q ≍ X^{2/15} (the mesh,
MASTER_CHAIN §1.4). Solving X^{2/15} ≥ M^{12(1−σ)/5} at M = X^{1/2} forces σ ≥ 8/9 —
outside the strip (1/2, 25/32]. **Unconditional route (b) covers NO part of the strip at
the floor conductor; it covers only a high-conductor corner (q above ≈ X^{0.36} at the
peak σ = 7/10).** Cross-check in κ-currency: pricing the excess as a uniform loss X^κ
gives κ_eff = (1/6)·log_X q (resp. (1/4)·log_X q), in budget κ ≤ 1/15 iff q ≤ X^{2/5}
(resp. X^{4/15}) — consistent with MASTER_CHAIN §1.4's "1/6 > 2/13 > 1/15, cannot be
absorbed as a loss" at q ≍ X. The two accountings agree that only the direct in-Gram
absorption (this section) is the honest one, and it fails on the floor.

---

## §5. Task (3) — precise closure statement

**Route (b) closes the transfer's gate-(ii) consumption IF AND ONLY IF the following are
supplied; none is supplied by ℓ² machinery itself:**

- **D1 (the decisive one — (W-flat), §4.1):** fair class share + top-weight avoidance of
  the Airy sub-class for the ACTUAL completion-weight measure of the renormalized tied
  block. This is a valuation/position computation about ξ_loc — the same genre and the
  same object as route (a)'s bookkeeping (T1-depth pushed one level deeper), but a
  STRICTLY WEAKER target than (a1)'s "never hit v₂(ξ_loc) = ρ+2": weighted mass
  ≪ X^ε·2^{−ρ−3} on the class and smallness of the weights AT ξ* suffice. (Even the
  graded bound T1-grade alone does not substitute: the deep-proximity modes form an AP
  whose minimal representative — hence Dirichlet weight — is unknown without locating
  ξ*; adversarially it sits in the top zone. Locate, then grade.)
- **D2:** the cusp ceiling sup_𝒞|T| ≤ C·2^{(2N+ρ)/3} symbolically (currently numeric,
  P2 §4 caveat) — or accept the weaker banked-only thresholds of §4.2 wherever the
  ceiling is used.
- **D3:** transfer of the PROVED H-model fallback 2^{3/2}·2^{(3N+ρ)/4} (and of the
  excised C = 8 classification) to the operative renormalized phase — i.e. T1-ledger +
  T1-depth, unchanged from FABLE_T1TWIST_VERDICT §4, plus the plain-phase excised
  restatement (MASTER_CHAIN §3.2, template-complete, unstruck).
- Structural precondition throughout: the MISSING SUB-LEMMA (DETGRAM §5) must be proved
  in **Shape-2** (rich Dirichlet mode family). If it lands in Shape-1 (O(X^ε) modes),
  route (b) is empty by §1.3 and ONLY route (a) remains.

**What this strike BANKS (new, permanent):**
1. The fence-exemption theorem (§1, PROVED bookkeeping): ℓ²-normalized ν-consumption at
   fixed character pair is admissible in DET-GRAM; C6/(26a)/bent do not fire. DET-GRAM-C
   clause (c) of MASTER_CHAIN §3.3 is a legal move.
2. Lemma F2.1: cusp-class counting-measure ℓ² is Parseval-controlled at flat share ×
   2^{3/2} — no T1-grade needed for class-level ℓ².
3. The exact residual: worst-case excess Q^{1/6}·2^{−7ρ/6+O(1)} (ceiling) /
   Q^{1/4}·2^{−5ρ/4+O(1)} (banked), attained by an admissible adversary; the ℓ² gain
   over sup-consumption is exactly the class density 2^{−ρ−3}, never a Q-power.
4. The absorption criterion V² ≥ 2X^ε M²Q^{−5/6} and the threshold table §4.2, with the
   floor impossibility σ ≥ 8/9.
5. The reduction of route (a)'s target to (W-flat) — the merged route's single remaining
   mathematical object.

**VERDICT: PARTIAL.** Route (b) is the right consumption frame and survives the F2-fence,
but it does not close the transfer with the banked density-1 salvage + ℓ² cusp handling
alone: the cusp must be LOCATED (weight-avoidance at ξ_loc/ξ*), not averaged. Next strike
unchanged in substance from FABLE_T1TWIST_VERDICT §5 but with a weaker target: T1-depth +
ξ_loc valuation/position bookkeeping, now needing only (W-flat), with (b)'s frame ready
to consume it. FAIL-CLOSED. Dial: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED.

## §6. Fail-closed inventory

PROVED (this file): §1 exemption determination (bookkeeping over DETGRAM §1 + C6/26a
texts); Lemma F2.1; §3 adversarial constructions (feasibility inequalities checked); §4
exact-fraction thresholds (scratchpad, all identities pass: (4−6θ)/15 = 1/15 at θ = 1/2;
12(1−σ)/5 and 8(1−σ)/3 tables; floor forces σ ≥ 8/9 > 25/32; κ-currency caps 2/5, 4/15).
CONDITIONAL: §4.1 closure under (W-flat) (+D2/D3 as flagged). GAP: unconditional route
(b) on q < M^{12(1−σ)/5}, in particular the entire strip at the conductor floor. NOT
claimed: any progress on the MISSING SUB-LEMMA itself, on T1-ledger/T1-depth, on the
symbolic cusp ceiling, or any dial movement. NO PUBLISHING — vault only. PENDING-AUDIT.
