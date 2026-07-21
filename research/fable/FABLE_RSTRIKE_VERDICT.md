# FABLE_RSTRIKE_VERDICT — adjudication of the §85 R-strike (R1–R4), final
(2026-07-20, session b3ba2db7, adjudicator of wf r-strike. Inputs read in full:
FABLE_R1_BRANCHPARITY.md, FABLE_R2_XILOC_LAW.md, FABLE_R3_LEDGER.md, FABLE_R4_SHAPE.md,
against FABLE_CUSP_VERDICT.md §5 (the R1–R6 list), FABLE_CUSP_F1/F2/F3,
FABLE_T1TWIST_VERDICT/P1, FABLE_TIED_VERDICT, FABLE_NU_MULTIPLICITY, CROSS_D_K4_FULL_BOX,
FABLE_DETGRAM_ATTEMPT, MATH_NOTES §78–§86. Rule applied: FAIL-CLOSED — an item is CLOSED
only if PROVED with no sampling gaps; numerics may corroborate a proof but never substitute
for one. Evaluator outputs re-checked this session: r1_branchparity_out.txt "ALL CHECKS
PASS"; r2_xiloc_out.txt "TOTAL failures: 0" (7,340,032 centers); r3_ledger_check.py re-run
live: "germs: 18, total checks: 10368, FAILURES: 0". R4 contains no numerics by design —
it is a wiring classification over quoted PROVED displays.)

## VERDICT: 3 OF 4 STRUCK (R1, R2, R4 CLOSED; R3 NARROWED TO ONE BIT). The (CD4) critical path is now a SINGLE finite computation: the ε-bit of FABLE_R3_LEDGER §5(1). Transfer remains GAPPED, NOT BLOCKED — the gap is one page.

Dial: NO MOVE — b* = 30/13 at σ = 7/10, c* = 2/15 stand. NO PUBLISHING — vault only.

## 1. Item-by-item adjudication (fail-closed)

**R1 (branch-parity residue lemma): CLOSED — PROVED, no sampling gaps.**
The proof is structural, not enumerative: Lemma 1's exact renormalization identity
Φ(2Y) = 2^{ρ+3}K₃(Y) gives τ_loc(x₀) = k₁(x₀/2) EXACTLY, Lemma 2's drift gives k₁ mod 4
germ-invariance, and the banked P1 §0 parity (k₁ odd) yields k₁(θ̂) + τ_loc ≡ 2k₁ ≡ 2
(mod 4) for every resonant germ, every cusp center, every odd recentering — a symbolic
theorem consuming only P1-PROVED machinery. Corollary R1.1: T(ξ_loc(x₀)) = 0 exactly for
all N ≥ ρ+7 — F3 §4 item 2's 4/4 + 480/480 upgraded to all germs, all centers, no
sampling. The 6,291,456-zero FFT sweep and 700/700 Fraction-exact identity checks are
verification of a proof, not evidence for one; the fail-closed rule is satisfied.
Scope honestly stated: model-level (F3 §0 closest-faithful model) — exactly the scope
CUSP_VERDICT §5 assigned R1 ("model-level closer of route (a)"). Consumption in (CD4)
remains gated by R3, as the deliverable itself flags.
Bonus banked: Corollary R1.2, v₂(ξ_loc − ξ*) = ρ+3 exactly, germ-uniform — the Airy
deep-proximity regime is 2-adically unreachable, symbolically. This discharges the
proximity half of old R5's first bullet REGARDLESS of any future Shape-2 reactivation.
(Note: FABLE_R1_V1/VERDICT are an unrelated earlier "R1" (§76 plain-phase theorem); no
collision.)

**R2 (ξ_loc valuation law): CLOSED — PROVED, no sampling gaps.**
Theorem 1 proves the law on ALL of Z₂, every stratum, every ρ ≥ 1, from Lemma 0/1's exact
numerator identity and two cluster identities, with every min-valuation comparison written
out. On the exceptional set: it is NOT a sampling gap — E = E₂ ∪ E_ρ is exactly enumerated
inside the theorem, stated as bounds rather than values, PROVED to lie entirely in
v₂ ≥ ρ+5 (empty for ρ ≤ 2), off every class any consumer touches. Everything consumed
downstream carries NO exceptions: cusp fibre = exactly {v₂(x₀) = 1} (both inclusions);
class ρ+1 never hit; e ≥ 2 ⟹ v₂ ≥ ρ+3; aligned balls (κ ≥ 2) never source the cusp;
τ_loc ≡ −δ (ρ=1) / 2−δ (ρ≥2) (mod 4) closed-form. The 7-germ × 2^20-center exhaustive
run (0 failures, 0 bound violations) is a check on the proof. Model-level; R3 gates.
Flag propagated: F3 §2's density cell "e ≥ 3: 1/4" is a typo for 1/8 (no consumer
affected).

**R3 (T1-ledger, the genuine gate): NOT CLOSED — GAP, but collapsed to ONE bit.**
Fail-closed honesty is exemplary here: the deliverable proves the entire ball-wise half
(Theorems R3.1–R3.4: exact normal form in every candidate chart, every center, every
Taylor slot; log ledger with quintic gap 4 ball-wise; L-4 σ-ledger REFUTED as a ball-wise
C∘ chart; the sharper a₂ = q_loc target VERIFIED symbolically with the e ∈ {0,1}
deviations proved and matched to the P1 rung mechanisms) and then states exactly what it
cannot: the presentation identification = the single bit
ε = [does the w₂-leg pair term 2d·z² survive the ι-quotient renormalization]
UNION the R4 fork. **R4 has now closed (below), so the R4 arm of R3's residual is
RESOLVED: the (CD4)-feeding completion is Shape-1, the per-ball chart R3.1–R3.4 pin.**
What survives of R3 is precisely the ε-computation — the one-page ι-orbit chart
calculation specified exactly in FABLE_R3_LEDGER §5(1) (c = a + sd/2, y = c²,
fractional-linear m_s, renormalize /2^{ν′}, read k = 1..5 valuations; the quintic slot
alone discriminates all three presentations: (−4,−3,0,0,+4)+ρ ⟹ ε=1 /
(ξ_loc-law, q_loc-law, 0,0,+4)+ρ ⟹ ε=0 / s₂-rows ⟹ σ-dual). ε = 0 is currently
CONDITIONAL (asserted by NU §3(c), locked by wall-consistency and the no-double-spend
argument — the shallow-quadratic Gauss gain IS the level-1 √Δ gain the ν = 1 criterion
already spends) but is not yet a chart derivation. Fail-closed: R3 stays open.

**R4 (completion shape): CLOSED — PROVED (bookkeeping), stage-split.**
The determination is a classification of the pipeline's committed wiring, every step a
quotation of a PROVED corpus reduction; no estimate is asserted, so no numerics are owed.
Content: (CD4) is fed exclusively by the ν = 2 determinantal / K4 / J-iter chain (three
verbatim sources); the only incomplete window on that path is the tied-block boundary
carrier; the pipeline's committed completion of it is per-ball recentering — SHAPE-1
(definitional, three verbatim sources); Shape-2 consumption at Stage α is fenced/lossy by
three independent mechanisms (AGENT2 §8 exceptional-slice theorem losing exactly F;
C6/(26a) pointwise-pre-ℓ² requirement; F3 §6 ground truth). The §81–§82 Dirichlet
residue-class packets are real but are Stage-β objects (raw Dirichlet-polynomial frame,
b = 2 strip assembly) that never feed (CD4), and Stage-β entrywise consumption is
tautological per §82(6) — the open object there is aggregate (TF-LS-genre), carrying no
per-mode cusp lemma. The F1-vs-F3 fork of CUSP_VERDICT §1 resolves: F3 governs Stage α;
F1's overshoot belongs to Stage β. Frame caution correctly flagged: F1 §2b's deep-shell
avoidance bank does NOT port to per-ball twists (on Stage α the R1/R2 branch-vanishing
mechanism covers all shells instead). Residual conditionality honestly stated: the
classification is unconditional; the CONTENT of the per-ball modes stays model-level
until R3's ε lands. R4 does not discharge R3 — correct, and it does not claim to.

## 2. Cross-consistency of the four deliverables (no conflicts found)

- R1 and R2 dovetail exactly: R2's Corollary 3 reduces R1 to k₁ ≡ 2+δ (ρ=1) / δ (ρ≥2)
  (mod 4); R1's §4 second derivation proves k₁ ≡ 2A′ηθ − 2^ρA′η² − δ (mod 8), whose mod-4
  reading reproduces exactly those constants — two independent routes through the same
  interface, both landing on Theorem R1's ≡ 2 (mod 4).
- R1's Corollary 1.1 = R2's e = 1 row (derived by different mechanisms: renormalization
  identity vs term domination); values agree.
- R3's Theorem R3.3 delegates the a₁ law to R2 (no duplication, no circularity: R2 proves
  it from Lemma 1 independently).
- R3 §5(2) and R4 agree on the division of labor, and R4's Shape-1 answer plugs into R3
  §4's table selecting the middle row (tail chart) as operative CONDITIONAL on ε = 0 —
  the two files name the same residual bit.
- All four independently report dial NO MOVE and model-level scoping consistent with
  CUSP_VERDICT §2's flag. No deliverable claims another's item.

## 3. The updated remaining-lemma list (full transfer closure, merged per §82/§85)

The §85 list R1–R6 is REPLACED by the following two-stage list:

**Stage α — the (CD4) critical path (gate (ii), tied→pipeline transfer). ONE item:**

- **R3ε (all that remains of R1–R6 on this path):** derive ε = 0 by the one-page ι-orbit
  chart computation of FABLE_R3_LEDGER §5(1). Decisive both ways, fail-closed:
  ε = 0 ⟹ T1-ledger CLOSED; R1 + R2 + R3.1–R3.4 transport verbatim to the true
  renormalized block; refined route (a) alone pays gate (ii); (CD4) = E₄ ≪
  polylog(F⁶ + F⁸2^{−L}) lands; J-iter paid — at which point the dial question REOPENS
  (not moved by this verdict).
  ε = 1 ⟹ the block is quadratic-dominated at ρ−3 and gate (ii) would close by plain
  Gauss — CONTRADICTING the triple-confirmed tied-scale wall (NU §4); that outcome would
  force a re-audit of the tied diagnosis itself, flagged now so it cannot be silently
  absorbed. (Landing on s₂-rows ⟹ σ-dual: the tied transfer question dissolves into
  L-62S machinery — a different theorem, and the banked tied theorem is not consumable.)

**Stage β — the b = 2 strip assembly (does NOT feed (CD4)); the merged R5/R6 residue:**

- **TF-LS-as-superseder (old R6, per §82) → now POL-FRAME (per §86):** the aggregate
  trace-frame square-root object. §86 sharpened it after the §85 list was drawn: ordinary
  HLS refuted (misses by M^{1/2}), geometry-only TF-LS refuted (coherent-column
  counterexample — large-value MEMBERSHIP must enter through selection), K-layer closure
  DISSOLVED (bypassed), and the surviving formulation is POL-FRAME: MW short-moment
  polarization at q₁ ≍ V²/M, with exactly matching (h,j)-capacity Q_I·M²/V⁴. This is a
  Stage-β lemma with NO cusp content in current form.
- **R5 (dormant inside Stage β, named trigger):** reactivates ONLY IF a future TF-LS/
  POL-FRAME reduction re-produces an entrywise weighted-mode consumption with ℓ¹ mode
  mass ≫ X^ε. If triggered, its content is (W-flat) restated for the §82 Ω-weights + D2
  (symbolic cusp ceiling) + the banked F2 ℓ²-frame — and note its first bullet's
  proximity half is ALREADY discharged unconditionally by R1 Corollary R1.2
  (v₂(ξ_loc − ξ*) = ρ+3 exact, germ-uniform).
- Escape hatch (from R4 §6): if a future rewiring routes (CD4) through a
  Dirichlet-packet completion, R5 reactivates on the (CD4) path too; the AGENT2 §8
  exceptional-slice theorem currently stands in the way of any such route.

**Full transfer closure of the program = R3ε (Stage α) + POL-FRAME (Stage β).** Two
items, on disjoint paths, neither blocked, both with exact specifications on file.

## 4. Banked by this workflow (permanent additions)

1. Theorem R1 (branch parity, all germs/centers/recenterings) + Corollary R1.1 (every
   cusp hit an exact zero of T, N ≥ ρ+7) + Corollary R1.2 (Airy proximity cap ρ+3 exact)
   + the renormalization identity Φ(2Y) = 2^{ρ+3}K₃(Y) — model-level, symbolic.
2. Theorem 1 of R2 (complete ξ_loc valuation law with exact exceptional set) +
   Corollaries 1–4 (exact cusp fibre; aligned-ball zero-hit theorem; τ_loc mod-4 closed
   form; histogram) + cascade Props 5.1–5.2. Upgrades three F3 PROVED-numerics items to
   PROVED.
3. Theorems R3.1–R3.4 (complete ball-wise normal form, both charts, every center) + the
   leg identity a₂^{full} = 2d + 16·q_loc + the a₂ = q_loc law (two more F3 numerics
   items upgraded) + σ-ledger refuted as ball-wise C∘ chart + the three-presentation
   stratification table.
4. R4's stage-split wiring theorem: (CD4) ← Stage α ← Shape-1 per-ball completion;
   Stage-β packets fenced off (CD4); F1-vs-F3 fork resolved; deep-shell bank
   frame-caution flagged.
5. Adjudication hygiene: F3 §2 density typo (1/4 → 1/8, e ≥ 3 row) confirmed harmless;
   FABLE_R1_V1/VERDICT naming collision noted as unrelated (§76 object).

## 5. Fail-closed bottom line

CLOSES the transfer: NO (R3ε outstanding — fail-closed, conditionality is not closure).
REFUTED: NOTHING on the critical path (the σ-ledger refutation and Shape-2-at-Stage-α
fencing are clearing operations, not path damage). STRUCK from the §85 list: R1, R2, R4
(and R5 deactivated for (CD4), R6 superseded → POL-FRAME). The cusp repair stands one
one-page chart computation from closing gate (ii); the wall-consistency and
no-double-spend locks make ε = 0 the strongly expected outcome, but expectation is not
proof and the dial does not move on expectation.

**Dial: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED. NO PUBLISHING — vault only.**

Deliverables adjudicated: FABLE_R1_BRANCHPARITY.md, FABLE_R2_XILOC_LAW.md,
FABLE_R3_LEDGER.md, FABLE_R4_SHAPE.md. Evaluators (session scratchpad
/private/tmp/claude-501/-Users-john-arc/b3ba2db7-c59e-4af1-861e-81f8e4888f7c/scratchpad/):
r1_branchparity_check.py, r2_xiloc_check.py, r3_ledger_check.py — all re-confirmed
passing this session.
