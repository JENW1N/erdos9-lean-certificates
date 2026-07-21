# FABLE_UNLOCK_VERDICT — the refold-unlock adjudication: do both gates clear, is the density bound draftable, B-vs-(MJ) triage, uniform-tail progress

(2026-07-21, adjudicating session b3ba2db7. FAIL-CLOSED ADJUDICATOR. Reads IN FULL
this session: FABLE_S22_AUDIT.md, FABLE_A1_READJ.md, FABLE_BMJ_TEST.md,
FABLE_UNIFORM_TAIL.md (the four deliverables under adjudication); plus context
FABLE_REFOLD_VERDICT.md, FABLE_THREE_FRONT_CORE.md, FABLE_CENSUS_VERDICT.md,
FABLE_LEGQF.md, MATH_NOTES §§108–111. Independent numeric re-verification this
session: scratchpad/unlock_verify.py — one load-bearing display re-checked per
deliverable, plus the density-bound arithmetic, all exact/Fraction. §94 discipline.
Grades PROVED / PROVED-numerics / CONDITIONAL / GAP / REFUTED. Workspace READ-ONLY
except this file. Dial does NOT move. NO PUBLISHING — vault only.)

## §0. VERDICT UP FRONT

1. **BOTH refold gates CLEAR.** Gate 1 = **S2-2-CLEAN** (FABLE_S22_AUDIT, re-verified
   §1). Gate 2 = **A1-SUPERSEDED** (FABLE_A1_READJ, re-verified §1). These were the
   exactly-two §7(iii)/(iv) gates (REFOLD_VERDICT §5, §110). **refoldReady flips
   NO → YES: the RED-ε refold is EXECUTABLE (draftable).**

2. **The density bound is CONDITIONAL on (DH-pow), NOT unconditional.** The refold
   yields `d̄(E9|odd) ≤ 9.766·C_var^{(ε)} + 0.0273` (9.766 = 4/c_F² = 625/64 exact,
   re-verified). **Fail-closed correction of §110's headline:** this is NOT "the
   first *unconditional* #9 statement." C4's theorem is CONDITIONAL on (DH-pow)
   (which is OPEN, REFOLD_VERDICT §6); (DH-pow) is what forces C_var^{(ε)} = o(1),
   collapsing the bound to **≤ 0.0273 + o(1)**. Under (DH-pow) that is **< 1/2 and
   ≪ 0.7287 — it beats B1's complementary bound decisively (CONDITIONALLY).**
   Unconditionally the sieve stream is at the Θ(Ā_ε⁴x) wall, so C_var^{(ε)} = Θ(1)
   with **no numeric value produced** (REFOLD_VERDICT §2.1) — **C_var is NOT
   available; no unconditional numeric bound can be computed, and none beats B1 via
   this display.** DRAFT: **yes, now — as the (DH-pow)-conditional density BOUND**
   (option b), never as "unconditional," never as density ZERO.

3. **B-vs-(MJ): TWO SHOTS** (FABLE_BMJ_TEST, N^{1/4} growth re-verified). Triage rule
   for incoming windows in §3.

4. **Uniform-tail: input (i) CLOSED & BANKED** (Theorem UT-1, re-verified across all
   238 odd primes <1500); input (ii) REDUCED to one named citation-target (GS). LQ-A
   open content shrinks. §4.

**DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED.** This adjudication proves
nothing new and moves no grade.

---

## §1. THE TWO REFOLD GATES — re-verified, both clear

### Gate 1 — S2-2-CLEAN (FABLE_S22_AUDIT)
Re-verified load-bearing display (unlock_verify.py): the anchored→sliding **MAIN term
is exactly ξxy*²** — `2^j · 2^{j+s} · 2^s = 2^{2(j+s)} = y*²`, ratio to `ξxy*²` = **1**
at (j,s) = (2,3),(5,7),(3,4) (symbolic, no constant loss); `1 − 2/b₀ = 2/15` and
`(30/13)(13/15) = 2` exact; the ζ-slice margin identity
`2 − (30/13)(13/15 − ρ₀ − δ − c) = (30/13)(ρ₀+δ+c)` has **residual 0** (sympy).
Accepted findings: proof re-verified on the full tower (PROVED, mechanism);
**CENSUS-NEUTRAL** (the 315/64 defect / 65535/524288 repair do not enter the display —
S2-2 consumes only B1 §4 Ĉ*(0)≤1.51x𝓛, §5.1 S*, §5.2–5.3 fixed-shift CRT, all
untouched by the mean-floor repair); **composes with C4 under the ρ₀-split** with
strictly positive margin (every window > x^{2/15}; ζ slice safe at (30/13)(ρ₀+δ+c) > 0).
The "on the full tower" qualifier is confirmed **load-bearing** (upgrade from A2's
"cosmetic") and must be applied on fold. **Gate 1 CLEARS.**

Rider carried (not blocking): S2-2 inherits the CITED-W edge/Gibbs constants shared
with W13 — absorbed as o(xy*²), not a census object.

### Gate 2 — A1-SUPERSEDED (FABLE_A1_READJ)
Re-verified load-bearing display: the A1 §3.1 edge-margin erratum. A1 printed
`2 − (21/11)(13/15) = 39/55 ≈ 0.71`; **correct value is 19/55 ≈ 0.345** — because
`(21/11)(13/15) = 91/55`, `2 − 91/55 = 19/55` (exact, unlock_verify.py confirms
`= 19/55`, `≠ 39/55`). The write-outs catch this in the fail-closed direction (moot —
edge covered by Jutila MS at margin ≥ (15/13)(δ+c)). Accepted: A1 was a display-level
audit; its two weak points (C2 rotation-reduction; inherited-debt inventory) are
**superseded by executed, accepted write-outs** (C1 §2.9 position-free census; C3 §4(a)
executed-C2 with re-certified sub-grid floors; C4 §7 graded debt ledger), which also
*correct* A1 (39/55→19/55; 2/15-split refuted→(P-ρ₀); coarser (30/13)δ → (30/13)(δ+c)).
Verdict is SUPERSEDED, not HIGH (A1 carried a refuted range + an arithmetic slip) and
not DEBT (the surviving debts are INHERITED pipeline charges = the refold's declared
conditionality). **Gate 2 CLEARS by supersession sign-off.**

Rider carried (load-bearing, flagged): A1_READJ §6 consumes C2's execution (R1/R2/R3)
and SOL2_C4's Lean cert at **CITED grade** (accepted 87/87 by REFOLD_VERDICT, not
re-run). **If either census-workflow acceptance is ever reopened, Gate 2 reverts to
A1-DEBT on the C2 leg.** Not a live defect; a standing dependency.

---

## §2. THE DENSITY BOUND — draftable, but CONDITIONAL (the central fail-closed finding)

**Chain of record (REFOLD_VERDICT §5, composable this session):**
```
(DH-pow) ⟹ (W_c) on 𝒯_ε(c) ∀ fixed c>0        [C4 W-GEN-STRAT, CONDITIONAL]
         ⟹ Var*_ε = o(Ā_ε⁴x)                   [P2-1 + C3 + C1]
         ⟹ d̄(E9|odd) ≤ 9.766·C_var^{(ε)} + 0.0273 → ≤ 0.0273 + o(1)   [C5-1]
```

**What is unconditional vs conditional — stated exactly (fail-closed):**

- **Unconditional:** the *form* of the inequality and the fixed-pool constant
  **0.0273** (S = {odd p ≤ 3000}; census layer REPAIRED, CENSUS_VERDICT). Also
  unconditional: the certified fat-mass 11.0% at 0.8Ā² — but that alone gives only
  `d̄ ≤ 0.89`, **weaker than B1's 0.7287**.
- **Conditional on (DH-pow):** the *smallness* `C_var^{(ε)} = o(1)`. Unconditionally
  the sieve is at the Θ(Ā_ε⁴x) wall ⟹ `C_var^{(ε)} = Θ(1)`, and **C1/C3 correctly
  produce NO numeric value** (REFOLD_VERDICT §2.1; C5 §3.6 "no numeric branch value
  asserted"). So `9.766·C_var^{(ε)}` is unconditionally an un-pinned Θ(1) term — the
  unconditional bound does **not** numerically beat B1.

**Is the bound < 1/2 / does it beat 0.7287? (as tasked, compute if C_var available):**
- **C_var is NOT available** as a numeric constant ⟹ **no unconditional numeric bound
  can be stated.** Fail-closed: I decline to plug a number.
- **CONDITIONAL on (DH-pow):** bound → **0.0273 + o(1)**. `0.0273 < 1/2` ✓ and
  `0.0273 ≪ 0.7287` ✓ — **YES, beats B1's complementary 0.7287 by ≈ 0.70, and is
  well under 1/2.** Break-evens (unlock_verify.py): RHS < 1/2 needs C_var < 0.0484;
  RHS < 0.7287 needs C_var < 0.0718.

**CATEGORY-ERROR TRAP flagged (do not fall in it).** `C_var^{(ε)}` is the **P2-1
windowed-prime variance** (Var*_ε / Ā_ε⁴x — the very object S2-2 audits), o(1) only
under (DH-pow). It is **NOT** the (QF)/census-law variance `V* ≈ 0.0498` of
LEGQF/UNIFORM_TAIL (a different leg, explicitly DIAL-free/off critical path, itself
(GS)-conditional). Plugging V* would spuriously give `9.766·0.0498 + 0.0273 = 0.5136`
— which **misses 1/2 (0.5136 > 0.5) but clears 0.7287** — and is invalid on two counts
(wrong variance; V* not banked). Recorded so no downstream reader computes 0.5136 as
"the bound."

**DRAFT DECISION: draft now, as option (b).** Both gates clear, so the refold is
executable; REFOLD_VERDICT §2.3 already fixed the scope as the density-BOUND restate-
ment. On fold the draft MUST: (a) label the conclusion **CONDITIONAL on (DH-pow)**
(correct §110's "unconditional" gloss); (b) state it as a density **BOUND**, not
density ZERO (the d̄=0 arrow needs the OPEN growing-pool census (4.3)); (c) apply the
S2-2 "on the full tower" qualifier; (d) carry the A1 supersession sign-off and its
CITED-C2 dependency; (e) apply canon block **4.I** (overdue independently). The listed
debts (E7 = GAP; FB-2+G5; Chen Prop 3.1 CITED; SW-via-S*) travel as the refold's
stated hypotheses (grade PROVED-MOD-LISTED-DEBTS).

**Net:** the refold's real achievement is **the first sub-B1 density statement of the
campaign — CONDITIONAL on (DH-pow) — at ≤ 0.0273 + o(1).** Calling it "unconditional"
is the one thing the fold must not do.

---

## §3. B-vs-(MJ) TRIAGE RULE FOR INCOMING WINDOWS (from FABLE_BMJ_TEST: TWO SHOTS)

Re-verified separating display: `‖ĉ(n/2)‖₁ / N^{1/4}` is **flat at ≈ 0.671** across
n = 10,14,18,22,24 (2.727/4, 5.401/8, 10.739/16, 21.467/32, 30.351/45.25) ⟹
`‖ĉ(n/2)‖₁ ≍ N^{1/4} → ∞` (unbounded carry-distortion at mesoscopic frequency), while
deep bits r=2,3,4 stay `‖ĉ‖₁ ∈ {1, √2, 1.848}` constant in n. Decision rule (b) fires:
**the multiplicative factorization is load-bearing for χ and the carry-coupling blocks
the transfer at mesoscopic frequency — two independent cores.**

**TRIAGE (classify each incoming window by kernel × frequency scale):**
1. **Deep / low-frequency digit mode** (bounded distortion, ‖ĉ‖₁ = O(1)) → **shared
   deep-drop CITATION** (Postnikov–Vinogradov / DMR). Bank **once**; it credits the
   deep modes of **both** B and (MJ). Not a window.
2. **Mesoscopic multiplicative-χ window** (conductor-drop t ∈ [1,L−1]) → **NTM (B)
   only.**
3. **Mesoscopic Walsh / carry / binary-exchange window** → **Johnson (MJ) only.**
4. **NEVER double-count a mesoscopic window across B and (MJ)** — they are two shots
   (PROVED-numerics). A window on one is **not** shared-leg credit for the other.
5. **Grade each on its own one-sided-wall provability**, never against the other
   front's adversary.

Orthogonal axes (for completeness, unchanged): census/(QF)/(4.3) partials → **shared
downstream leg**, credit all three fronts at once (§4, §109); (CE)/Side-A fragments →
**η-axis**, DD threshold **η₀ = 53/65** (§111 reprice rule; never quote γ₀=13/30 at
mass-accounting partials). The only B↔(MJ) fusion is item 1's citeable deep-drop.

---

## §4. UNIFORM-TAIL PROGRESS (from FABLE_UNIFORM_TAIL)

**Input (i) — CLOSED, PROVED UNCONDITIONALLY, BANKED (Theorem UT-1).** Re-verified
independently: `Var(μ_ℓ) ≤ 1/(ℓ·ord_ℓ(2))` via the universal additive-energy bound
`E⁺(H) ≤ |H|³` (unique-completion counting) + `ord ≥ 2`, algebra
`ℓd ≥ 2ℓ−1 ⟺ d ≥ 2−1/ℓ`. Checked for **all 238 odd primes ℓ < 1500**: `E⁺(H) ≤ d³`
and the full chain hold with **no exception**; anchor `Var(μ₃) = 1/32` exact
(E⁺=6, S=3/8). **No Gauss/character sum is needed — the CB-33 FENCE is discharged.**
This is genuine progress: one of LQ-A's two named inputs moves FENCE → **BANKED**,
elementarily and unconditionally.

**Input (ii) — REDUCED to one named input, NOT closed.** New exact identity
`E_c[μ_W²] = e^{A(W)} Σ_{r|W} S_r/ψ(r)` (Theorem UT-2, verified exactly at 6 W).
From it, PROVED uniformly bounded: the **tensorized part** (≤ e^R−1 = 0.3735, via (i)
+ Romanoff) and the **equidistributed backbone** (≤ C₀−1 = 0.515); PROVED the excess
lives **only on shared-period pairs** (Cov = 0 at coprime orders). The sole open piece
is a **subgroup Gauss-sum bound (GS)** `max_{k≠0}|Ĥ_r(k)| ≪ d_r^{1−η}` (BGK-candidate,
UNVERIFIED — named, not consumed). **Honesty flag upheld:** the (GS)-governed excess is
the MAJORITY of the limiting variance (~0.034 of ~0.0498), so (GS) is load-bearing.

**Net effect on LQ-A.** Conditional on (GS) alone, `Var(μ_{W_i}) ≤ V*` along exhausting
sequences and **(QF) is PROVED for δ > V* ≈ 0.05** (UT-3). The fully-open content
shrinks from `{(i), (ii), small-δ tail}` to **`{(GS)} + {δ ≤ V* limiting lower tail}`**
— (i) removed outright, (ii) compressed to one citation-reachable estimate. The
δ ≤ V* tail is unchanged: census-(4.3) genre, structured cosets c ≡ 0 mod 15, the
irreducible three-front shared core.

**Scope guards (fail-closed):** this front is DIAL-FREE and disjoint from the critical
path — it does NOT move the dial and does NOT close (QF). And `V*` here is the
census-law variance, **NOT** the density bound's `C_var^{(ε)}` (§2 trap) — the two must
not be conflated. Serves all three fronts as the shared downstream density-zero leg.

---

## §5. FAIL-CLOSED INVENTORY

- **PROVED / re-verified this session:** S2-2 MAIN-term exactness + ζ-margin identity;
  A1 erratum 19/55; UT-1 across all 238 odd primes < 1500; BMJ N^{1/4} fit
  (ratio ≈ 0.671, flat); 4/c_F² = 625/64 = 9.765625; density-bound break-evens.
- **Gate disposition:** both gates clear (S2-2-CLEAN, A1-SUPERSEDED) ⟹ refold
  EXECUTABLE. Density bound draftable as option (b).
- **CONDITIONAL:** the sub-B1 density bound `≤ 0.0273 + o(1)` is CONDITIONAL on
  (DH-pow) [OPEN]; UT-3's (QF) for δ>V* is CONDITIONAL on (GS) [OPEN].
- **CORRECTIONS owed on fold:** §110's "UNCONDITIONAL density bound / first
  unconditional #9 statement" → **CONDITIONAL on (DH-pow)**; density BOUND not ZERO;
  "on the full tower" qualifier on S2-2; A1 supersession + CITED-C2 dependency
  recorded; canon 4.I applied.
- **RIDERS (not blockers):** A1_READJ's C2 consumed at CITED grade (reverts to
  A1-DEBT if reopened); both audit deliverables same-session, PENDING-AUDIT; listed
  pipeline debts (E7 GAP, FB-2+G5, Chen Prop 3.1, SW-via-S*) = declared conditionality.
- **NOT claimed:** any unconditional numeric density bound (C_var not available);
  any value of C_var^{(ε)}; that plugging V*≈0.0498 is valid (it is not — 0.5136 is a
  category error); any dial motion; closure of (DH-pow), (GS), or (4.3).

**DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED. NO PUBLISHING — vault only.**
This file is PENDING-AUDIT (canon discipline).
