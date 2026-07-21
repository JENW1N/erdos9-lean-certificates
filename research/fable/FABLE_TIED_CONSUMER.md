# FABLE_TIED_CONSUMER — consumer-side check of the claimed tied-leg square-root theorem
(2026-07-18, Fable, task T2. HYPOTHESIS GRANTED per task: the theorem is TRUE and TRANSFERS
(T1's scope). This file judges only INSERTION: does |Σ_x e_{2^N}(A·H(x)−A′·H(x−v))| ≤
C·2^{N/2}·2^{ρ/2}, C≤8, on the resonant stratum v₂(v)=v₂(d)+1, close F⁷→F⁶ and move the
dial? Sources read in full: K4_CROSS_PARAMETER_DECOUPLING_AUDIT.md, SOL2_FULL2D_CROSSD_
FINDINGS.md §4+§9, FABLE_DIAL_ADJUDICATOR.md, AGENT4_CROSS_D_DECOUPLING_OBSTRUCTION.md §5–§6,
FABLE_NU_MULTIPLICITY.md, AGENT9_VERIFY.md §6B–§6C, SDAVG_FINAL.md §5.2–§6, MATH_NOTES
§65–§68. Grades fail-closed.)

## 0. Verdict

**MATCH — with one named consumer conditional.** The bound is the right SHAPE (signed,
pointwise, pre-ℓ²; it is the exact missing gate-(ii) input of the ν=2 determinantal chain)
and, inserted at the tied stratum, its θ=1/2 conductor loss is family-summable against the
2^{−r} pair density: it recovers exactly the one missing factor of F (F⁷ → F⁶·polylog) at
level 2. AGENT9's finite-wrap caveat does NOT bite on this route (§3). The single decisive
blocker between "F⁷→F⁶ closed" and "dial moves" is **the level-3 analogous count (gate C4)**:
the theorem is a level-2 engine; SDAVG_FINAL §5.2 requires one more iteration for ALL
battlefield blocks. With it: b(7/10) = 30/13 − (40/13)η′ < 30/13 strictly (M0 cleared, η′
fixed but unquantified by the corpus). Without it: partial blocks only, dial UNMOVED —
"reaches sharp only." Not b* = 2 in any case (M1 needs η′ ≥ 1/10 AND (DH-𝒲) window-wide).

## 1. (a) Shape: signed pointwise before ℓ² — PASSES C6, avoids (26a) [PROVED bookkeeping]

- The bound is on a single cross-character correlation, per (A,A′,v), before any moment or
  Cauchy–Schwarz step. It never passes through the projection inequality (26a)
  (K4 audit (4.6) / SOL2 §4), so it cannot pay the sharp D-factor F⁶→F⁷ that kills every
  "generic two-jet + CS" route (SOL2 §4: that loss is proved sharp on product jet windows;
  AGENT4_OBSTRUCTION (5.14)–(5.17): V_proj = D·V_2D exactly).
- Gate C6 (adjudicator): every ℓ²/CS/amplifier route ties at η=0 by bent rigidity. A
  pointwise power-saving bound (2^{N/2+ρ/2} against trivial 2^N) is cancellation injected
  beyond ℓ²; it is not "one more exact ℓ²-identity." The companion sharpness claim is the
  right consistency check: the DIAGONAL A=A′ germ saturates at 2^{2N/3} (the fold exponent
  that FABLE_NU §3(c) says stationary phase actually delivers at the tied scale), so the
  claimed gain is genuinely CROSS-character (δ odd essential) — consistent with the
  Montgomery guardrail, and structurally not reducible to bent-function identities.
- Gate C2: C ≤ 8 (or 32) absolute, uniform in N, ρ, A, A′, η — a genuine fixed power, not
  o(1)/per-ε/polylog. PASS in kind.
- Object identity: H = H₂ has unit cubic AND unit quartic coefficients (w₃ = w₄ = 6:
  valuations 2k−6−v₂(k) = 0 at k=3,4) — it IS the tied cubic–quartic germ of MATH_NOTES
  §68(A), not a proxy. Stratum v₂(v) = v₂(d)+1 is the resonant stratum of the standing
  relaxed target (θ = 1/2 < 1). Granted transfer (hypothesis), the object and stratum match.

## 2. (b) Insertion arithmetic: exactly one F recovered, no second half-power in the count

The consumer route is the ν-test chain (FABLE_NU), not the census/tiling route:

1. Gate (i) is already PROVED: ν = 2 sharp, no rank-0 locus off the four exactly-flat
   directions (FABLE_NU §3(b), AGENT2 Thm 5.1).
2. Gate (ii) failed ONLY because no quadratic model exists at the tied scale, so the
   pointwise input |S| ≤ Q·2^{d(a)/2} was unavailable (FABLE_NU §1(ii), §3(c)). The claimed
   theorem supplies precisely that input at the tied scale by a direct route (two dyadic
   blow-ups + terminal quadratic Gauss lemma), bypassing the quadratic-model requirement.
   The criterion's own averaging Σ_h 2^{h/2−h/ν} = O(m) for ν = 2 then runs.
3. Strata sum: pair density 2^{−r} at exact resonance shell r against conductor loss
   2^{r/2} gives Σ_r 2^{−r}·2^{r/2} = O(1) — family-summable (this is what θ = 1/2 < 1
   buys). Output: E₄ ≪ polylog·(F⁶ + F⁸·2^{−L}) = (CD4) — i.e. **F⁷ → F⁶·log, the exact
   missing factor, with no second independent half-power inside the level-2 count**
   (FABLE_NU §4: the residual F was the square root of ONE source fiber, F = (F²)^{1/2};
   the theorem supplies exactly that one square root).

This is the (J-iter) level-2 form D^{(2)}(t) ≤ Q^{O(η)}·N₂·(N₂^{1/2} + N₂·2^{−t})
(SDAVG_FINAL §5.2 display), the named count of gate C1 — with the square-structure
re-counted, not assumed away (the terminal L₄ = a·Z² + 2bZ + 2cZ³ + 4R̃, a odd, is the
level-2 quadric handled explicitly; ρ = 1 vanishing covers the odd-shift face).

## 3. Why AGENT9's finite-wrap caveat does not bite here [PROVED bookkeeping]

MATH_NOTES §68(C)/AGENT9 §6B: closing the finite-wrap Möbius sub-fiber only re-derives
b* ≤ 30/13; eq(40) must cover the FULL off-diagonal covariance. That caveat is about the
CENSUS/TILING route (complete-box interior cancels exactly by eq(26); the open content is
the incomplete-box boundary covariance). The claimed theorem does not feed that route at
all: it feeds the determinantal gate-(ii), whose assembly (sublevel fibration over the box
+ averaging) is verified CORRECT (FABLE_NU §1) and bounds the FULL level-2 energy once the
pointwise input exists. Moreover the theorem's family is the full resonant off-diagonal
family (all odd A, A′ with v₂(A′−A) = ρ, all η), not a fixed-base-pair wrap sub-fiber.
Caveat: whether the terminal renormalized sum is legitimately COMPLETE mod 2^N (the
physical base runs over an interval of F = 2^12 points inside 2^23) is part of "transfers"
— T1's scope, granted here by hypothesis. If T1 finds the terminal object incomplete
(needs additive-twist uniformity ξx, under which the mod-2 parity pairing of the proof
skeleton visibly breaks for odd ξ), the verdict degrades to MISMATCH; flag for T1.

## 4. (c) Dial computation via the adjudicator card

Gate run (C1–C6, granted truth+transfer): C1 PASS (named count, quadric re-counted);
C2 PASS (fixed power, absolute constant); C3 PASS-conditional (uniform in A, A′, η, ρ as
stated; position-uniformity over the physical family = transfer scope); C5 PASS (the
bookkeeping is upstream of the count, absorbable, σ = 7/10 bounded from 1); C6 PASS (§1).
**C4 PARTIAL — the decisive item.** Level-2 (J-iter) closes only blocks
H ≥ Q^{1/3−…}·2^{−cv}; ALL battlefield blocks need the level-3 analogous count
(SDAVG_FINAL §5.2). The theorem's H_s-family identities (I1)–(I3) are s-uniform and
plausibly iterate once more, but the level-3 count is NOT stated, NOT proved. Fail-closed:
open.

- **If level-3 analogue also holds:** (SD-avg) with fixed η > 0 ⟹ Lemma S ⟹ per the card,
  η′ = η − o(1), E = 9/13 − (12/13)η′ + ε‴,
  **b(7/10) = 30/13 − (40/13)η′ < 30/13 strictly; c* = 2/15 − (52/45)η′ < 2/15.**
  M0 CLEARED. The numeric η′ is set by the surviving-window slack (SDAVG_FINAL §6), not by
  the theorem's constant C; the corpus does not pin it — a real dial-mover of unquantified
  fixed size. NOT b* = 2: M1 requires η′ ≥ 1/10 AND (DH-𝒲) on the whole strip (1/2, 25/32);
  a localized level-2/3 count moves the peak only (card §3 caveat).
- **If only level-2 holds (the theorem as literally stated):** covered blocks close at the
  sharp shape, uncovered blocks still pay the wall: no (SD-avg), no Lemma S —
  **"reaches sharp only," dial UNMOVED at b* = 30/13, c* = 2/15.**

## 5. Fail-closed ledger

| Check | Status |
|---|---|
| (a) signed pointwise pre-ℓ², avoids (26a), passes C6 in kind | PASS |
| (a) C2 fixed power, absolute constant, θ = 1/2 < 1 | PASS |
| (b) tied-germ + resonant-stratum match; strata sum family-summable; recovers exactly one F (F⁷→F⁶·log) | PASS (conditional on T1 transfer, incl. completeness of the terminal sum) |
| (b) second independent half-power in the level-2 count | NONE (AGENT9 caveat is census-route-specific, inapplicable) |
| (c) C4 level coverage | FAIL as stated — level-3 analogous count required for the dial; unstated |
| Dial | b < 30/13 (unquantified fixed decrement) IFF level-3 iterate holds; else reaches sharp only; b = 2 NOT reachable from this alone |

Nothing here is a proof of the theorem; T1 owns truth+transfer (including the
complete-vs-interval terminal-sum question flagged in §3). This file is the insertion
audit only. b* = 30/13, c* = 2/15 remain the standing record until both T1 passes and the
level-3 count is supplied.
