# FABLE_R4_SHAPE — R4 settled: the completion is STAGE-SPLIT; the stage that feeds (CD4) is SHAPE-1 (per-ball recentering)
(2026-07-20, task R4 of the §85 R-strike, session b3ba2db7. Sources read in full this
session: FABLE_CUSP_VERDICT, FABLE_CUSP_F1, FABLE_CUSP_F2 (§1.3 shape definitions),
FABLE_CUSP_F3 (§0, §3, §5, §6), FABLE_DETGRAM_ATTEMPT (§1–§5), FABLE_NU_MULTIPLICITY,
FABLE_TIED_VERDICT, FABLE_TIED_TRANSFER §0–§1, FABLE_TIED_CONSUMER, FABLE_T1TWIST_VERDICT,
CROSS_D_K4_FULL_BOX §4–§5, AGENT2_CROSSD_POSTNIKOV §8–§9, FABLE_MASTER_CHAIN §3.2–§3.3,
MATH_NOTES §78–§85 (incl. the §81–§82 external TK-COMP record). No new numerics needed —
this is a wiring determination over PROVED corpus reductions; every load-bearing claim
below is quoted from its source display. Grades fail-closed: PROVED / GAP / REFUTED.)

## §0. VERDICT UP FRONT

**R4 CLOSES: STAGE-SPLIT.** The corpus contains TWO genuinely different completions of two
different incomplete-window objects at two different stages, and the §81–§82 external
finding and the F3 per-ball analysis are BOTH right — about different stages:

- **Stage α — the stage that feeds (CD4):** the ν = 2 determinantal / K4 / J-iter chain,
  whose incomplete window is the tied-block boundary carrier (physical interval I,
  |I| = F, inside modulus 2^L, F ≤ 2^L ≤ F²). Its completion, as the pipeline itself
  defines and consumes it, is **per-ball recentering — SHAPE-1**. Modes h_ν = ξ_loc(x₀),
  one per complete ball of the decomposition, unit weights, O(X^ε) balls in the binary
  decomposition (O(1) per block in the T1-ledger effective coordinate). Consequence:
  **route (a)'s location lemmas alone pay the (CD4) budget once R1–R3 land; route (b) is
  unnecessary for (CD4), and R5 DEACTIVATES on the (CD4) path.**
- **Stage β — the raw Dirichlet-polynomial frame (§81–§82's object):** the large-value /
  Gram assembly (L1–L4 of MASTER_CHAIN §4, the b = 2 strip route). Its completion is
  genuinely Dirichlet-style rich packets — Shape-2 in kind — but (i) **this stage does
  not feed (CD4) at all**, and (ii) after §82(6) its entrywise consumption is proved
  tautological, so the operative open object there is TF-LS (aggregate), not a per-mode
  cusp lemma. R5-genre demands are dormant Stage-β items with a named trigger (§4).

Fail-closed grade of the determination itself: **PROVED (bookkeeping)** — every step is a
quotation of a PROVED reduction already in the corpus; no new estimate is asserted.
Dial: NO MOVE. b* = 30/13 at σ = 7/10, c* = 2/15 stand.

---

## §1. There are two consumers of the twisted kernel — (CD4) belongs to exactly one

The cusp machinery (tied theorem + twist classification) is consumed at two distinct
points of the program, and R4 is only about one of them.

**(1a) The (CD4) consumer is the ν = 2 determinantal chain, not the Gram assembly.**
FABLE_TIED_CONSUMER §2, verbatim: "The consumer route is the ν-test chain (FABLE_NU),
not the census/tiling route", and its output display: "Output: E₄ ≪ polylog·(F⁶ + F⁸·2^{−L})
= (CD4) — i.e. F⁷ → F⁶·log, the exact missing factor". FABLE_NU_MULTIPLICITY §4: "with
ν=2 and the quadratic local model, the criterion would give E₄ ≪ polylog·(F⁶+F⁸2^{−L}) =
(CD4) ⟹ J-iter paid ⟹ dial moves." AGENT2_CROSSD_POSTNIKOV §9: "the occurrence count
embeds in the full eight-variable Postnikov moment (3.7), and (CD4) pays J-iter with
Q^{O(η)}: PROVED reduction." So (CD4) is the K4 level-2 energy target, equivalent (CROSS_D
(4.5)–(4.6)) to the centered nonzero-band bound V_{r,t} ≪ Q^{O(η)}N₂^{3/2}.

**(1b) The Gram / DET-GRAM chain feeds a different target** — the local large-value bound
R_I ≪ X^ε M²V^{−2} and, through L4, b = 2 on the strip (DETGRAM §7; MASTER_CHAIN §4 table
L1–L4). Its budget statement is the completion-loss currency κ ≤ 1/15, not E₄. The
(CD4-ℓ²) display of FABLE_CUSP_VERDICT §4 is written over the Gram off-diagonal
insertion; under this R4 determination that hybrid insertion is a Stage-β instrument and
is NOT needed for (CD4) itself (§4 below). The two consumers share the kernel lemma
(P′_tw-exc/cusp feeds both L1 and gate (ii)), which is why the corpus's wiring blurred
them; they do not share the completion.

**Which stage feeds (CD4): Stage α, the ν = 2 chain's incomplete window. PROVED
(explicit in the three displays quoted).** The rest of this file classifies THAT
completion.

---

## §2. Stage α's incomplete window and the pipeline's OWN completion of it

**(2a) Where the incomplete window arises.** CROSS_D_K4_FULL_BOX (4.2)–(4.4): on complete
boxes V_{r,t} = 0 exactly; "Formula (4.4) locates the surviving term in the nonzero
Fourier bands created by the incomplete archimedean endpoint windows." FABLE_TIED_TRANSFER
§1 assembles the same fact across files (CROSS_D Thm 3, (6.14)/(6.19); AGENT2
(7.7)–(7.15); DYADIC (5.6)) and concludes: "after ι-removal + flat quotient, the tied
block's carrier is the physical interval I, |I| = F, inside modulus 2^L in the operative
regime F ≤ 2^L ≤ F²". This is the ONLY incomplete window on the (CD4) path: gate (ii) of
the ν = 2 criterion needs a pointwise bound on the pair kernel over exactly this carrier
(TIED_CONSUMER §3's completeness caveat: "the physical base runs over an interval of
F = 2^12 points inside 2^23").

**(2b) The pipeline's committed completion of it is per-ball.** This is not an inference —
it is the corpus's own definition of the transfer object, three times over:

- FABLE_TIED_TRANSFER §1: "Decomposing I into complete balls at any sub-modulus scale
  2^κ ≤ F produces 2^{f−κ} balls…, each carrying a ball-dependent RECENTERING TWIST…
  Equivalently, completing I mod 2^L costs a sup over all additive twists ξ."
- FABLE_T1TWIST_VERDICT §4, naming the repair fork: "the per-ball completion of the
  incomplete-window tied block cannot cite a uniform twist bound, because none exists"
  — the fork (T1-cusp a/b) is stated FOR the per-ball completion twists ξ_loc.
- FABLE_DETGRAM_ATTEMPT §5, identifying its own missing object with the same one: "The
  h_ν in (5.2) IS that per-ball twist ξ."

The mode family of this completion: h_ν = ξ_loc(x₀) = Φ′(x₀) per ball center (F3 §0),
unit weights (the ball decomposition is an exact partition — each ball contributes its
own complete recentered sum, no Dirichlet weight profile exists), with the binary
decomposition using O(1) balls per scale, hence O(log F) = X^ε balls total, and the
T1-ledger target being O(1) balls per block in the complete effective coordinate
(TIED_VERDICT §5 T1-ledger). This is Shape-1 as defined in FABLE_CUSP_F2 §1.3 and in the
R4 task statement: per-ball recentering modes, Σ|ω_ν| ≪ X^ε. **PROVED (definitional +
quoted).**

---

## §3. Why Stage α is Shape-1 and CANNOT be consumed in Shape-2 (three independent fences)

Shape-2 at Stage α would mean: Fourier-complete the window indicator, 1_I = Σ_h ĉ_I(h)e(hx),
and consume all h mod Q against the weights |ĉ(h)| ≤ min(F/Q, 1/|h|). At this stage that
move is not merely unused — it is the proved-lossy route the program already excluded:

1. **The exceptional-slice theorem.** AGENT2_CROSSD_POSTNIKOV §8, verbatim: "Fourier
   completion in the full jet plane controls Σ_{h,k}|1̂_Ω(h,k)|² (8.2), whereas the
   required endpoint energy lies entirely on the exceptional slice k = 0 (8.3). No
   two-dimensional Plancherel estimate gives a gain on that slice… and loses the factor
   F." Full-window completion at Stage α costs exactly the F that (CD4) exists to
   recover. PROVED.
2. **The consumer's shape requirement.** TIED_CONSUMER §1: the gate-(ii) input must be
   "signed, pointwise, pre-ℓ²" — it must never pass through (26a) (sharp D-factor,
   F⁶ → F⁷) and must clear C6 (every ℓ²/CS route ties at η = 0 by bent rigidity). A
   Shape-2 weighted-spectral consumption AT THIS STAGE is precisely the fenced genre.
   (F2 §1's fence-EXEMPTION is for ν-averaging inside a per-pair scalar at the GRAM
   stage — Stage β — and does not convert the Stage-α input into an ℓ² object.)
3. **Ground truth.** F3 §6 (model-level, exact): the actual untwisted window object —
   "the thing (4.4) actually bounds" — obeys square-root over EVERY window with constant
   0.40; the diagonal law resurrects ONLY under sup-normalized Dirichlet completion of
   windows of length ≳ 2^{5N/6}. I.e. the Shape-2 cusp catastrophe is an artifact of
   applying the wrong completion at this stage, not a property of the Stage-α object.

Consistency check (the F1-vs-F3 fork of CUSP_VERDICT §1 resolves): F1's
(a2)-refutation — "a single full-weight cusp mode overshoots by 2^{(N−ρ)/6}" — lives in
the Dirichlet/window completion (F1 §3b operates on DETGRAM-frame modes with O(1)
weights); F3's (a2)-holds lives on the per-ball completion (edge multiplicity ≤ 2 against
threshold 35.9–143.7, hits confined to v₂(x₀) = 1, all on the proved-zero branch,
Airy-proximity capped at 4). **Under this R4 determination, F3's report governs Stage α.**
F1's overshoot mechanism is real but belongs to Stage β, where it is subsumed by the
§82(6) entrywise tautology (§4 below).

**Classification of Stage α: SHAPE-1. PROVED (bookkeeping over the quoted displays).**

---

## §4. Stage β: §81–§82's Dirichlet packets are real, Shape-2 in kind — and feed a
## different target, in a form that no longer consumes per-mode cusp lemmas at all

The task's context note is confirmed by the record: MATH_NOTES §82(2) (external, banked):
"EXACT ATOMIC COMPLETION: B_ij = … Σ_v C(v)·Ω_{τ,M/r,c,q}(v) — exact… mode weights Ω
explicit (5.1)/(5.3) with SHARP masses: ℓ¹ ≍ c (τ=0, exact), ℓ² ≍ √c + c/√N", with
"mode u = residue of n mod c, support τ-independent, ≍N active modes" (§82 header
convergence). That is a rich residue-class packet family — Shape-2 in kind — for the RAW
Dirichlet-polynomial frame. Three decisive qualifications:

- **It does not feed (CD4).** Stage β's outputs are G_off / R_I / b = 2 (L2–L4); (CD4)
  never appears in the §80–§82 chain. (§1 above.)
- **The pre-§81 DETGRAM §3 frame (O(X^ε) small modes |h| ≤ Δ) is dead as a route:**
  §80(2): "RAW-POISSON ROUTE DEAD (proved…): direct Poisson/Mellin… produces ONLY the
  additive dual h (NO shift v — multiplicativity cannot create translation), and has mode
  mass ≫ Q/M already at τ = 0." So neither of F2 §1.3's two shapes survives at Stage β as
  originally written: the honest Stage-β completion is §82's packet family.
- **Entrywise consumption at Stage β is tautological.** §82(6): "entrywise P′ + honest
  mass gives G_off ≪ X^ε·M·R_I² (8.5) — tautological… The saving must be AGGREGATE."
  The final missing Stage-β object is TF-LS (trace-frame large sieve), an aggregate
  square-root over kernel vectors — NOT a per-mode bound into which a cusp class map is
  inserted. Hence DET-GRAM-C's clauses (MASTER_CHAIN §3.3 (a)/(b)/(c)) and F2's banked
  ℓ²-consumption frame become Stage-β instruments that activate ONLY IF a future TF-LS
  reduction re-produces an entrywise weighted-mode consumption with ℓ¹ mode mass ≫ X^ε.

**R5 status under this determination: DEACTIVATED for (CD4); DORMANT at Stage β with the
named trigger above.** (W-flat), the symbolic cusp ceiling D2, and the F2 hybrid
insertion (CD4-ℓ²) are not on the (CD4) critical path.

**Frame-specific bank caution (flagged so it is not silently mis-consumed):** F1 §2b's
deep-shell avoidance theorem ("every nonzero mode has v₂(h) ≤ log₂Δ < ρ+2") is proved in
the small-integer-mode frame |h_ν| ≤ Δ ≤ X^ε — i.e. the pre-§81 raw frame. It does NOT
port to Stage α's per-ball twists, which are full residues mod 2^N with v₂(ξ_loc) = ρ + t
by the F3 §2 valuation law (cusp hits occur at every ρ, on e = 1 centers). On Stage α the
shell-uniform defusing is instead R1's branch parity + R2's valuation law (F3: hits
confined to v₂(x₀) = 1, 480/480 exact zeros, aligned balls hit-free, proximity cap 4).
The deep-shell bank remains valid only for a consumption in its own frame.

---

## §5. Rewired lemma list (what R4's closure does to R1–R6)

- **R1 (branch-parity residue lemma k₁ + τ_loc ≡ 2 mod 4):** unchanged, Stage α,
  REQUIRED for (CD4). Closes refined route (a) at model level with R2.
- **R2 (ξ_loc valuation-law write-out):** unchanged, Stage α, REQUIRED for (CD4).
- **R3 (T1-ledger, the genuine gate):** unchanged and still the ONLY conditionality on
  Stage α's classification carrying weight: everything per-ball is computed on the
  closest-faithful model (F3 §0); R3 transports it to the true ι-quotient block via the
  sharpened normal-form target a₀ + ξ_loc z + q_loc z² + (unit)z³ + (unit)z⁴ + 2^{≥4}-tail,
  v₂(q_loc) = ρ+1. R4 does not and cannot discharge R3.
- **R4: CLOSED by this file.** Stage-split; the (CD4)-feeding stage is Shape-1.
- **R5: OFF the (CD4) critical path.** Dormant Stage-β item; trigger = a TF-LS reduction
  that is entrywise with rich mode mass. If triggered, its content is (W-flat) for the
  §82 Ω-weights + D2 (symbolic cusp ceiling) + the F2 frame — all already banked in
  waiting form.
- **R6:** already superseded in form by TF-LS (§82, recorded in §85) — Stage β, not a
  cusp lemma.

**Critical path to (CD4) after R4: R1 → R2 → R3. Nothing else.** This matches
CUSP_VERDICT §5's priority order with the R5 branch now pruned.

## §6. Fail-closed ledger

- PROVED (this file, bookkeeping over quoted PROVED displays): (i) (CD4) is fed by the
  ν = 2 chain at the tied-block boundary carrier (three independent verbatim sources);
  (ii) the pipeline's completion of that carrier is per-ball recentering (definitional,
  three verbatim sources); (iii) Shape-2 consumption at Stage α is fenced/lossy by the
  exceptional-slice theorem + C6/(26a) + F3 ground truth; (iv) §81–§82's packets are
  Stage-β objects that do not feed (CD4), and Stage-β entrywise consumption is
  tautological (§82(6)).
- NOT claimed: any progress on R1, R2, R3, TF-LS, D2, or (W-flat); any grading of the
  per-ball modes' values beyond F3's model-level record; any dial movement.
- Residual conditionality, stated honestly: the CLASSIFICATION of Stage α is a statement
  about the pipeline's committed completion route and is unconditional; the CONTENT of
  the per-ball modes (the valuation law, branch zeros, proximity cap) remains model-level
  until R3 lands — unchanged from F3 §7.
- If a future rewiring routes (CD4) through a Dirichlet-packet completion (no such route
  exists in the corpus today, and the §8 exceptional-slice theorem stands in its way),
  R5 reactivates; the trigger is named in §4.

**Dial: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED. NO PUBLISHING — vault only.**
