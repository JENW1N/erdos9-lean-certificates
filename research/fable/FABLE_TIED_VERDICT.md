# FABLE_TIED_VERDICT — fail-closed adjudication of the tied-leg square-root theorem
(2026-07-18, adjudicator pass over FABLE_TIED_V1/V2/V3 + FABLE_TIED_TRANSFER + FABLE_TIED_CONSUMER.
Grading vocabulary: PROVED / PLAUSIBLE-BUT-GAPPED / REFUTED. Dial rule: moves only via the
FABLE_DIAL_ADJUDICATOR 6-gate, and only if theorem PROVED and transfer MATCH and consumer MATCH.)

## Headline

**THEOREM: PROVED. TRANSFER: MISMATCH. DIAL: UNMOVED — b\* = 30/13, c\* = 2/15 stand.**

The tied-leg local square-root bound is the first nontrivial cancellation ever proved on the
w₃ = w₄ = 6 legs — a genuinely new banked lemma, meeting the relaxed §68 shape (θ = 1/2 < 1)
at the germ level. But the object it bounds (the COMPLETE untwisted two-character sum) is
precisely the component of our program whose centered residual is already proved identically
zero; our tied block lives on the incomplete-window boundary, whose per-ball completion
generates an additive-twist family the theorem as stated does not cover. No dial move.

## 1. The banked theorem (survives all three audits)

**Theorem (tied-leg resonant square-root, C ≤ 8).** Let H = H₂ be the cubically-normalized
dyadic Postnikov germ (coefficients c_k = (−1)^{k+1} 2^{2k−6−v₂(k)}/odd(k); unit cubic AND
unit quartic coefficients — the w₃ = w₄ = 6 tied germ). Let A, A′ be odd, d = A′ − A = 2^ρδ
(δ odd, ρ ≥ 1), and v = 2^{ρ+1}η (η odd) — the resonant stratum v₂(v) = v₂(d) + 1. Then,
uniformly in N, ρ, A, A′, η:

  |Σ_{x mod 2^N} e_{2^N}(A·H(x) − A′·H(x−v))| ≤ 8 · 2^{N/2} · 2^{ρ/2},

with the sum IDENTICALLY ZERO for ρ ∈ {1, 2}, and with the companion diagonal sharpness
|Σ e_{2^N}(A·H(x))| = 2^{2N/3} exactly for 3|N (0 for N ≡ 1, 2·4^{(N−2)/3} for N ≡ 2 mod 3)
showing pointwise square-root is FALSE at d = 0 — the gain is genuinely cross-character.
Conductor-loss exponent θ = 1/2 < 1; family-summable against pair density 2^{−r}.

Audit trail:
- **V1 (line-by-line + repair): PASS.** One genuinely false step found in the claimed proof —
  the terminal counting claim v₂(f′(x)−f′(y)) = 1 + v₂(x−y), refuted by f = Z² + 2Z³
  (v₂(f′(1)−f′(0)) = 3), and c ≡ δ/3 is odd in the application so the break is on the live
  object. REPAIRED completely: for φ′ = 2g with g′ odd everywhere, divided differences on a
  parity class are odd, so the dangerous both-classes-live Case C occurs at most once (top
  level) and pure Case-B descent gives |S_m| ≤ 2^{5/2}·2^{m/2}; assembly yields C ≤ 8, and the
  repaired Case-A analysis (a, b, c all odd at ρ = 2) proves the ρ = 2 vanishing as a corollary.
- **V2 (exact 2-adic numerics): PASS.** ~2600 exact full sums (random + adversarial, N ≤ 26,
  ρ ≤ 12): max ratio 3.9997, empirical sharp constant 4 ≤ 8; ρ = 1, 2 vanish identically;
  sharpness recursion C_M = 4C_{M−3} exact as a complex identity; off-stratum probes show the
  loss is governed by v₂(v), confirming the resonant stratum is the true boundary of the
  phenomenon, not a proof artifact. (V2's flagged "unexplained ρ = 2 vanishing" is explained
  by V1's repaired lemma — resolved, no open loose end.)
- **V3 (five adversarial attacks): NO FATAL FLAW.** All attacks fail; independent hand-proof
  of every skeleton step (J_{4,η} ≡ Z²+Z+1 coefficient-wise; class-wise-isometry count uniform
  in b; complete-sum shift invariance with exhaustive-η sweep; graceful ρ → N boundary).
  Honest finding: the proof needs only 2-integrality + odd cubic coefficient + resonance,
  not full Postnikov structure — robustness, not error; Montgomery guardrail respected
  (d = 0 excluded and exactly 2^{2N/3}).

Caveats on the ledger: hand-proof + numerics to N ≤ 26; no Lean formalization.
Theorem-M discipline was applied throughout (all numerics on the FULL object, no slices) —
and vindicated: the one false step in the external skeleton was exactly a cancellation-counting
claim that failed on the full object.

## 2. Why the dial does not move: transfer MISMATCH (determinate)

FABLE_TIED_TRANSFER, checks (1)–(4): **1 MISMATCH · 2 GAP · 3 GAP · 4 PASS.**

- **(1) Complete coordinate — MISMATCH, decisive.** The theorem bounds a complete untwisted
  sum mod 2^N. Our program has PROVED (CROSS_D Thm 3, (6.14)/(6.19); AGENT2 (7.7)–(7.15);
  DYADIC (5.6)) that on complete boxes/layers the centered residual is exactly 0. The tied
  block's carrier is the physical interval I, |I| = F, inside modulus 2^L (operative regime
  F ≤ 2^L ≤ F²) — the incomplete-window boundary object. Decomposing I into complete balls
  produces unboundedly many balls, each carrying a recentering twist ξ·x; the theorem has no
  twist parameter, and its parity-pairing step (G′ ≡ x² mod 2) visibly breaks for odd ξ
  (G′ + ξ ≡ x² + 1). Numerically odd-twist sums in fact vanish (different mechanism: unit
  derivative) — so a twist-uniform extension is plausible, but it is a DIFFERENT theorem.
- **(2) Normal form — GAP.** No ball-wise normal form for the renormalized block; ν′ unpinned;
  the corpus carries TWO tied ledgers (Postnikov-log, quintic gap 4 = matches the model;
  L-4 σ-ledger at b = 3, quintic gap 2 = breaks tail domination) with no determination of
  which the renormalized block obeys.
- **(3) Depth identification — GAP.** Our only computed tie (FABLE_NU §2) is v₂(v) = δ − 1
  (translation SHALLOWER, critical locus empty); the model needs v₂(v_loc) = ρ + 1 (DEEPER).
  The const is off by 2 with no file tracking it through the renorm; ρ = r + O(1) not
  established.
- **(4) Amplitude — PASS.** Unit Jacobians, flat quotient exact, ι/diagonal deletion O(1).

## 3. Consumer verdict (conditional MATCH — moot for the dial, but wiring is right)

FABLE_TIED_CONSUMER: granting truth + transfer, the bound is exactly the missing gate-(ii)
pointwise input of the ν = 2 determinantal chain, inserted pre-ℓ² (evades bent-rigidity C6
and the sharp (26a) projection loss); strata sum Σ_r 2^{−r}·2^{r/2} = O(1) recovers exactly
the one missing F (F⁷ → F⁶·log = (CD4)), with no second independent half-power; AGENT9's
finite-wrap caveat is census-route-specific and does not bite. BUT: (i) the MATCH is
explicitly conditional on T1 transfer — which returned MISMATCH, degrading the consumer
verdict per its own §3 flag; and (ii) gate C4 FAILS as stated — the theorem is a level-2
engine only, and SDAVG_FINAL §5.2 requires the level-3 analogous count for ALL battlefield
blocks before (SD-avg)/Lemma S exist. So even a repaired transfer buys "reaches sharp only"
until the level-3 iterate is supplied. b = 2 is not reachable from this alone in any case
(M1 needs η′ ≥ 1/10 AND (DH-𝒲) window-wide).

## 4. Dial ruling

- Theorem PROVED: yes. Transfer MATCH: **no (MISMATCH).** Consumer MATCH: conditional only.
- **Dial rule requires all three ⇒ NO DIAL MOVE. b\* = 30/13 at σ = 7/10, c\* = 2/15 stand.**
- The 6-gate of FABLE_DIAL_ADJUDICATOR is NOT entered.

## 5. What is banked, and the precise remaining gap

**Banked (new, permanent):** the model theorem of §1 — the first proved square-root
cancellation on the tied legs w₃ = w₄ = 6, with exact ρ ∈ {1,2} vanishing, sharp diagonal
companion 2^{2N/3}, and a repaired terminal lemma (φ′ = 2g, g′ odd ⇒ |S_m| ≤ 2^{5/2}·2^{m/2})
that is twist-shape-robust (its hypothesis g′ odd is invariant under adding even linear
twists, since (g + ξ′)′ = g′).

**Remaining gap = the three-part transfer object (FABLE_TIED_TRANSFER §6):**
- **(T1-twist)** the same bound uniform in EVERY additive twist ξ ∈ Z. Status: numerically
  true in every probe (odd ξ vanishes exactly; even ξ within bound); the repaired V1 terminal
  lemma appears twist-stable, so this looks provable with existing machinery. Closest item.
- **(T1-ledger)** identification that the renormalized tied-block phase is the log ledger
  (quintic gap 4, ν′ ≤ 3), not the L-4 σ-ledger (gap 2), in a complete effective coordinate
  on O(1) balls per block.
- **(T1-depth)** const tracking through the renorm: ρ = r + O(1) and v₂(v_loc) = ρ + 1
  (i.e. the renorm shifts the computed level-1 tie v₂(v) = δ − 1 by exactly +2).

If all three land, gate (ii) of the ν-criterion is repaired at θ = 1/2 < 1, the ν = 2 branch
gives (CD4), and the consumer's remaining C4 item (level-3 iterate of the same tied-leg bound,
plausibly available since (I1)–(I3) are s-uniform) becomes the last stone before the 6-gate.

**Next action (single highest-value):** prove T1-twist — extend the V1-repaired proof chain
to |Σ e_{2^N}(A·H(x) − A′·H(x−v) + ξx)| ≤ C·2^{(N+ρ)/2} for all ξ: odd ξ should die by unit
derivative (nonstationary pairing), even ξ = 2ξ′ folds into g ↦ g + ξ′ leaving g′ odd, so the
repaired terminal lemma applies verbatim; the only work is pushing the twist through the two
blow-ups. Then attack T1-ledger/T1-depth (the renorm bookkeeping), which are corpus
computations, not new cancellation.
