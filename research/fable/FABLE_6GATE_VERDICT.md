# FABLE_6GATE_VERDICT — fail-closed adjudication of the reopened dial question

(2026-07-21, session b3ba2db7. FAIL-CLOSED ADJUDICATOR of the 6-gate pass with (CD4) in
hand — the dial question reopened by §113 / FABLE_D1_VERDICT §4. THE ONE QUESTION: is there
a **PROVED unconditional b < 30/13 at σ = 7/10**? Sources re-read IN FULL this session:
FABLE_6GATE_MAP.md, FABLE_6GATE_STRIKE_A.md, FABLE_6GATE_STRIKE_B.md; FABLE_DIAL_ADJUDICATOR.md
(the C1–C6 referee card, verbatim); MATH_NOTES §85–§87 (cusp fork + R-strike), §94
(glue-check discipline), §107 (Thm DC), §111 (Thm DD PROVED), §113 (R3ε CLOSED / (CD4)
LANDS); FABLE_D1_VERDICT §4; FABLE_CRUX_SYNTHESIS §6 (M-wall + Jensen floor); FABLE_DD_AUDIT;
FABLE_R4_SHAPE §1 ((CD4)-consumer); FABLE_THREE_FRONT_CORE §2.1 (Lemma HJ). Every
load-bearing exponent re-derived from scratch, exact rationals: `scratchpad/
adjudicator_recheck.py` (ALL PASS). §94 discipline enforced. Grades PROVED/CONDITIONAL/
GAP/REFUTED. DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED. Vault only.)

---

## §0. VERDICT UP FRONT

```
NO PROVED UNCONDITIONAL b < 30/13 AT σ = 7/10.   DIAL UNMOVED.   b* = 30/13 STANDS.
The three prior strikes (MAP, A, B) are CONFIRMED. Every exponent re-verified by hand.
POL-FRAME is NOT the sole barrier — TWO provably-disjoint walls (Lemma HJ).
η(CD4) = 0 exactly;  deficit to the DD threshold η₀ = 53/65 is the FULL 53/65.
```

There is **no dial-move claim in the corpus to refute** — the strikes are already fail-closed.
The adjudicated risk was the corpus's own pre-strike shorthand (NU §4 / R4_SHAPE §1a, verbatim:
"(CD4) ⟹ J-iter paid ⟹ dial moves") and §113's "J-iter PAID" language. Both are **correctly
defused** by MAP §5 and by §113 itself ("THE DIAL ITSELF DOES NOT MOVE"). My adjudication
confirms the defusal and finds it robust under maximum skepticism.

---

## §1. THE ONE QUESTION, ANSWERED — no genuine fixed η > 0 exists

The dial moves (M0: any b* < 30/13) **iff** a **genuine fixed η′ > 0** survives the referee
gate — DIAL_ADJUDICATOR §3: "size of η sets how far the dial moves; the GATE decides whether
it moves at all." Re-derived by hand (all exact):

- Standing dial from the frontier-count exponent: E(0) = 9/13 ⟹ b* = (10/3)·(9/13) = **30/13**,
  c* = 1 − 2/(30/13) = **2/15**. Wedge constant 12/13 = (10/13)·(6/5). ✓
- b*(η′) = 30/13 − (40/13)η′ + (10/3)ε‴; at η′ = 0 → 30/13 (no motion). ✓

**What (CD4) delivers.** (CD4) = E₄ ≪ **polylog**·(F⁶ + F⁸·2^{−L}) (§113 / D1_VERDICT §4.4,
verbatim). With N₂ = F⁴ this IS the level-2 near-diagonal count C1 demands,
D^{(2)}(t) ≤ Q^{O(η)}·N₂·(N₂^{1/2} + N₂·2^{−t}): N₂·N₂^{1/2} = F⁴·F² = **F⁶**, N₂·N₂·2^{−t}
= **F⁸·2^{−t}** (exact, re-derived). The prefactor is **polylog = Q^{o(1)} ⟺ η = 0**. The
off-diagonal F⁸·2^{−L} sits *above* the F⁶ diagonal (implied η = 6−8 = −2); the 2^{−L}
drags it down *to* F⁶, never below, so the sum is floored at F⁶ for every L ⟹ **η(CD4) = 0
exactly.** (CD4) is C1 at the η = 0 diagonal — which is the standing dial *by construction*.

**No reading yields η > 0.** The prefactor is explicitly polylog; C2 demands a fixed Q^{−η}
saving that "does not shrink with the ε-budget" — (SD-avg)_ε for every fixed ε "moves
NOTHING" (DIAL_ADJUDICATOR C2). (CD4) is exactly such an ε-object at the diagonal. **C2 is
UNPAID.** Answer to the one question: **NO.**

---

## §2. THE 6-GATE TABLE, POST-STRIKE (the adjudicated grades)

| gate | what it demands | grade after (CD4) |
|---|---|---|
| **C1** level-2 count, right shape | D^{(2)} ≤ Q^{O(η)}N₂(N₂^{1/2}+N₂2^{−t}), quadric re-counted at level 2 | **PAID at η = 0**, wiring-grade-exposed (inherits R3ε germ-content pin). = the standing dial by construction. |
| **C2** genuine fixed η > 0, uniform in Q | not o(1)/per-ε/polylog | **OPEN — untouched. THE DIAL.** (CD4) lands at polylog = η=0. |
| **C3** uniformity in A / family | same η at every conductor level | **OPEN**, vacuous while C2 open. |
| **C4** stratum/window range | deep blocks H∈[Q^{1/6},Q^{1/3}] need level-3 count D^{(3)} | **OPEN — GAP.** Strike A: D^{(3)} is a k≈6–8 VMVT case, a *fresh* R1→R3ε campaign, NOT an (CD4) iterate; and even full closure is η=0-ceilinged (re-derives the already-proved (SD-avg)_ε). |
| **C5** shift/window bookkeeping | Gallagher, per-a mult, twist-free (Iwaniec L5), congruence, sign | **mechanical/banked** (twist-free leg = R1). Not the barrier. |
| **C6** transcend ℓ² (break SD-1 bent rigidity) | signed/phase cancellation beyond every ℓ²/CS/4th-moment route | **OPEN — THE BINDING WALL.** (CD4)=E₄ is a 4th-moment ℓ² object; it ties *on* the η=0 boundary — the archetype C6 auto-rejects. |

**Net: 1 of 6 paid (C1, at η = 0, wiring-exposed); C5 mechanical; C2·C3·C4·C6 OPEN. The
dial-carrying pair C2 + C6 — is untouched by (CD4).** This matches MAP §2 and both strikes.

---

## §3. §94 EXPOSURE CHECK — load-bearing for enterability, NOT for the verdict

The R3ε pin carries one named exposure (the transverse germ-content / model-fidelity clause,
§113 / D1_VERDICT §6). Adjudicated per the task:

- It **is** load-bearing for the *positive* content — that C1 is paid / the 6-gate is
  *enterable*. So "C1 PAID" is graded PROVED-at-wiring-grade, never kernel-independent.
- It is **NOT** load-bearing for the *negative verdict* (dial unmoved). η(CD4) = 0 is a
  **structural floor** independent of the pin: the ordinary large sieve (TKCOMP Lemma O)
  overshoots the (6.6)-flat target by **exactly the factor M** (CRUX §6.1, three independent
  derivations), and the Jensen floor Σ|G_ij|² ≥ G_off²/R² lands on that same flat level
  (CRUX §6.2) — with the coherent adversary 𝒟*′ **saturating** Σ|G_ij|² ≍ M²Q_I at R≍M
  (§107/§111). Even a fully kernel-independent (CD4) still delivers η = 0.

**Consequence for the task's trap:** since there is no dial move at all, the question "is the
claimed move only wiring-grade?" is moot — but had one been claimed off C1, it would have
been wiring-grade-exposed and therefore *not* a true unconditional move. Fail-closed: the
dial does not move, and the verdict itself is PROVED-grade robust to the exposure.

---

## §4. IS POL-FRAME THE SOLE REMAINING BARRIER? — NO. TWO DISJOINT WALLS.

Decisive strategic ruling. **POL-FRAME (Stage β) is NOT the sole barrier; the campaign does
NOT reduce to one object.**

- **(CD4) does not even route through POL-FRAME.** R4_SHAPE §1a (verbatim): "(CD4) is fed
  exclusively by the ν = 2 determinantal / K4 / J-iter chain," not the Gram/POL-FRAME
  assembly. (CD4) lives on Route 1 (SD-axis).
- **Route 1 (the 6-gate itself):** C2 (fixed η>0) + C6 (transcend ℓ²), on the **SD-1 bent
  ℓ²-rigidity** — Side B, *phase-sensitive / signed* cancellation.
- **Route 2 (Stage β):** POL-FRAME ⇒ (CE), the (6.6)_η mass-flatness axis — Side A,
  *doubly-positive / phase-blind*, converting at η₀ = 53/65 (Theorem DD).
- **Lemma HJ PROVES Side A ⟂ Side B, both directions** (THREE_FRONT §2.1, certified R≤128,
  ratified §106): a phase-blind modulus functional (any (CE)/POL-FRAME closer) cannot bound a
  phase-sensitive quantity within R^{1/2} [γ₂(H)=R^{1/2} vs γ₂(J)=1 at identical moduli]; and
  a signed-cancellation estimate gives zero lower control on (CE)'s positive energy Σ_ω S².

So closing POL-FRAME would move the dial via Route 2 **without touching** the 6-gate's C2/C6;
clearing C2·C6 would move it via Route 1 **without touching** POL-FRAME. **Two independent
shots, not one.** POL-FRAME is one of two provably-disjoint walls — the *more valuable* and
*fail-closed-honest* answer (it forbids no-partial-credit smuggling across the fence).

---

## §5. THE EXACT η(CD4) DEFICIT, AND THE NEXT STRIKE

**Deficit (DD axis, §111).** b_direct(7/10, η) = (11 − 5η)/3 for η ≥ 1/5; = 30/13 at
**η₀ = 53/65** (143 − 65η = 90, exact). η(CD4) = 0 < 53/65 ⟹ **deficit = η₀ − 0 = 53/65** —
the *entire* M-factor interpolation gap; (CD4) closes 0 of it. On the SD/6-gate axis the
deficit is qualitative: C2 requires *any* fixed η > 0 and (CD4) supplies η = 0.

**Next strike (two disjoint targets).**
- **Route 1:** a genuine fixed η > 0 surviving C2 ∧ C6 — i.e. cancellation *beyond ℓ²*
  breaking SD-1 bent rigidity (phase of ĉ / additive structure / curve-restriction). The
  level-3 count D^{(3)} is a prerequisite for C4 but is itself a fresh R-strike AND
  η=0-ceilinged — it is *not* the motion. Motion needs below-diagonal/phase input.
- **Route 2:** POL-FRAME ⇒ (CE) at η > 53/65 (Theorem DD). First named milestone
  η = 13/15 → b* = 9/4 (σ* = 11/15, c* = 1/9); full target η = 1 → b = 2.

---

## §6. FAIL-CLOSED LEDGER

- **PROVED / independently re-derived this session** (`adjudicator_recheck.py`, Fractions,
  ALL PASS): standing dial E=9/13, b*=30/13, c*=2/15; wedge 12/13; (CD4)=C1 at η=0
  (N₂=F⁴ ⇒ F⁶+F⁸2^{−t}); DD law + η₀=53/65 + endpoints; deficit 53/65; first dent
  η=13/15→b*=9/4→c*=1/9; M1 η′=1/10; the M-wall / Jensen-floor / 𝒟*′-saturation η=0
  structural floor (CRUX §6); Lemma HJ Side A ⟂ Side B (THREE_FRONT §2.1).
- **ERRATUM caught (immaterial, ledger hygiene):** STRIKE_B / `cd4_eta_check.py` prints
  b_direct(7/10, 0) = 11/3. That extrapolates the (11−5η)/3 closed form **below its η ≥ 1/5
  validity range**; the sup over μ flips at η = 1/5, so the true value is
  b_direct(7/10, 0) = **4** (sup at μ=1). IMMATERIAL: 4 and 11/3 are both ≫ 30/13, so the
  record min(30/13, ·) = 30/13 and the "no dent at η=0" verdict is unchanged. Flagged so it
  cannot propagate.
- **§94 glue-check:** the (CD4)=C1 identification glues two proved objects (the level-2
  count shape and E₄); verified this is a shape identity (N₂=F⁴ arithmetic), not a
  mis-identification — it does not upgrade η, so it carries no dial content. Clean.
- **NOT claimed:** any payment of C2/C3/C4/C6; any η > 0; any dent; any dial motion; any
  closure of POL-FRAME/(CE); any reduction of the campaign to a single object.

**DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED. NO PUBLISHING — vault only.**
