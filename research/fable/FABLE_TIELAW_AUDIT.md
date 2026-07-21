# FABLE_TIELAW_AUDIT — §91 Flag 2 (cusp annihilation via the tie law): tie law PROVED, the identification REFUTED
(2026-07-20/21, session b3ba2db7, audit of MATH_NOTES §91 NEW FLAG 2. Sources read in
full this session: MATH_NOTES §86–§91, FABLE_R1_BRANCHPARITY.md, FABLE_R2_XILOC_LAW.md,
FABLE_POLFRAME_SPEC2.md. Fresh instrument: `tielawcheck.py` (session scratchpad, output
archived `tielaw_out.txt`) — exact 2-adic arithmetic mod 2^200, no code shared with
`r1_branchparity_check.py` / `r2_xiloc_check.py` / `pf2_fiber_check.py`; k₁ computed from
the K₃-rung definition, ξ_loc from the H′ closed form — the two sides of R1 Lemma 1
recomputed INDEPENDENTLY and cross-checked before use. Grades fail-closed: PROVED /
CONDITIONAL / GAP / REFUTED. The expected answer was never used as input: the germ
criterion below was extracted from the closed forms, then GRADED against 300 random germs
computed from the definitions. DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — untouched.
NO PUBLISHING — vault only.)

## §0. VERDICT UP FRONT

**IDENTIFICATION-FAILS (exact mismatch).** The tie law itself — window 2's Lemma 6.3
parts (i)–(iii) — is elementary and TRUE (proved below, §1). But the load-bearing claim,
that the quotient chart identifies u − A′η with the branch parameter k₁ + τ_loc (mod 4),
is FALSE as a universal statement about the banked objects:

- On the forced tie branch u = τ_loc (the only value the banked chart supplies), the
  identification u − A′η ≡ k₁ + τ_loc (mod 4) reduces to k₁ ≡ −A′η (mod 4). The banked
  closed forms (R1 §4 + R2 Cor 3) give k₁ ≡ τ_loc ≡ −δ (ρ=1) / 2−δ (ρ≥2) (mod 4) — a
  δ-constant with NO A′η-dependence. The identification therefore holds exactly on the
  germ class
      **δ ≡ A′η (mod 4)  [ρ = 1]   /   δ + A′η ≡ 0 (mod 4)  [ρ ≥ 2]**
  (density 1/2 over germs) and FAILS on the complement, with the uniform exact mismatch
  LHS ≡ 0 vs RHS ≡ 2 (mod 4) at EVERY cusp center of every failing germ.
- Witness against: the R2-banked germ **(101, 113, 24)** (ρ=2, δ=3, η=3, A′η ≡ 3 mod 4):
  at all 6 tested cusp centers, u − A′η ≡ 0 while k₁ + τ_loc ≡ 2 (mod 4). Witness for:
  (243, 245, 4) and (3, 7, 8) — both happen to lie in the holding class, which is exactly
  why a 2-germ sample was insufficient and the sweep was run.
- The failure is ROBUST to the sign convention of the forced twist: u = −τ_loc swaps the
  two germ classes (then (101,113,24) holds and the witness fails). Under NO sign choice
  is the identification universal. 300-germ sweep: +sign holds 147/300, −sign 153/300,
  the criterion above predicts the outcome on 300/300, per-germ constancy 300/300.
- NOT a unit discrepancy: (u − A′η) − (k₁ + τ_loc) ≡ −(k₁ + A′η) (mod 4) ∈ {0, 2} is an
  additive per-germ constant, so the trichotomy answer is "fails" — not "holds with a
  germ-dependent unit" (no odd unit repairs an even additive defect mod 4).

**Consequence for PF-3: UNCHANGED — neither eliminated nor shrunk.** The intended
CONCLUSION (forced cusp terms annihilated) is nonetheless true at model level, but via
the route already banked in §87: **R1 Cor R1.1 (T(ξ_loc(x₀)) = 0 exactly at every cusp
hit, N ≥ ρ+7)** annihilates the forced branch directly, with no tie-law chart needed.
The tie-law route adds nothing on the holding class and is unavailable on the failing
class (where v₂(L) ≥ ρ+4 and VARIES with the center — measured 6/16/13/9/6/6 on
(101,113,24) against ρ+3 = 5 — so no "linear slot at ρ+3" normal form exists there; the
F-side chart degenerates toward the quadratic-dominated form). And the forced-branch
exemption was never PF-3's frontier: the unforced cusp content is NOT empty (§3), so
PF-3a (conditional on PF-1) and PF-3b (= §78 fork (b)) survive in full.

---

## §1. Task 1 — the tie law (i)–(iii), proved

Setting (all banked): resonant germ A, A′ odd, d = A′−A = 2^ρδ (δ odd, ρ ≥ 1),
v = 2^{ρ+1}η (η odd). Two-leg identity (§89 Item 3(a), re-verified exactly here — T0,
2000 random exact-integer instances, H-values treated as free symbols so the check is
the full identity, not a slice):

  A·F(x) − A′·F(x−v) + ξx = 8(A·H(x) − A′·H(x−v)) + d·x² + L·x + A′v²,  L := ξ − 2A′v,

with F = −X² + 8H. Since A′η is odd, v₂(2A′v) = ρ+2 EXACTLY. L is a two-term
ultrametric sum, so:

  **(i)** v₂(ξ) < ρ+2 ⟹ unique min at ξ ⟹ v₂(L) = v₂(ξ).  **PROVED.**
  **(ii)** v₂(ξ) > ρ+2 ⟹ unique min at 2A′v ⟹ v₂(L) = ρ+2.  **PROVED.**
  **(iii)** v₂(ξ) = ρ+2, ξ = 2^{ρ+2}u (u odd) ⟹ L = 2^{ρ+2}(u − A′η); u − A′η is
  even (odd − odd), so v₂(L) ≥ ρ+3, and v₂(L) = ρ+3 ⟺ v₂(u − A′η) = 1 ⟺
  **u − A′η ≡ 2 (mod 4)**.  **PROVED.**

Numerics (T1): 400 random germs × 12 twist samples across all three regimes, exact
valuations, 0 failures. Window 2's Lemma 6.3 term-domination is CONFIRMED as stated.

## §2. Task 2 — the identification, computed on the banked objects

**The two sides, as the flag defines them.** On the forced tie branch the tie value is
ξ = ξ_loc(x₀) at a cusp-hitting center; by R2 Theorem 1 the cusp fibre is exactly
{v₂(x₀) = 1}, and there v₂(ξ_loc) = ρ+2 with u = τ_loc(x₀) := ξ_loc/2^{ρ+2}. R1's k₁ is
K₃′ at the half-center: τ_loc(x₀) = k₁(x₀/2) (Lemma 1 of R1). So:

  LHS := u − A′η = τ_loc(x₀) − A′η (mod 4);   RHS := k₁(x₀/2) + τ_loc(x₀) (mod 4).

Instrument (`tielawcheck.py`, mod 2^200 exact): ξ_loc via H′(X) = X²/(1+4X) with modular
inverses; k₁ INDEPENDENTLY via k₁(Y) = A′η·J′_{3,w}(Y) − δ·H₃′(Y), H₃′(Y) = Y²/(1+8Y),
J′_{3,w}(Y) = (H₃′(Y) − H₃′(Y−w))/w, w = 2^ρη. Pre-flight (T2/T3, all pass): Lemma 1
cross-check k₁(x₁) ≡ τ_loc(2x₁) to 120 bits on every germ×center; v₂(ξ_loc) = ρ+2 on
every cusp center; banked anchors ξ_loc(2) = 248 and k₁(1) = 31 (witness), k₁(1) = 53/69
for (3,7,8); R2 Cor 3 closed form τ_loc ≡ −δ / 2−δ (mod 4) on every instance; and the
banked Theorem R1 itself, k₁ + τ_loc ≡ 2 (mod 4), holds on ALL 1,818 computed
germ×center instances — the banked theorem is intact; it is the NEW identification that
fails.

**Result table (T4; 3 germs × 6 cusp centers x₀ = 2x₁, x₁ ∈ {1,3,7,−5,977,123456789};
task minimum was 2 germs × 3 centers — exceeded because the 2-germ sample turned out to
be unrepresentative):**

| germ | ρ | δ | A′η mod 4 | τ_loc mod 4 | k₁ mod 4 | LHS (u−A′η) | RHS (k₁+τ_loc) | v₂(L) vs ρ+3 | identification |
|---|---|---|---|---|---|---|---|---|---|
| (243,245,4) witness | 1 | 1 | 1 | 3 (=−δ ✓) | 3 | 2 | 2 | 4 = 4, all 6 centers | HOLDS |
| (3,7,8) R1-§4 | 2 | 1 | 3 | 1 (=2−δ ✓) | 1 | 2 | 2 | 5 = 5, all 6 centers | HOLDS |
| (101,113,24) R2-§6 | 2 | 3 | 3 | 3 (=2−δ ✓) | 3 | **0** | **2** | **6,16,13,9,6,6 vs 5** | **FAILS, every center** |

**Sweep (T5):** 300 random germs (ρ ∈ 1..5, random odd δ, η, A, signs mixed) × 6 random
cusp centers (|x₁| up to 2^30): identification holds on 147/300 germs (+sign), 153/300
(−sign); LHS is constant per germ on 300/300 (as the closed forms force); the criterion
δ ≡ A′η (ρ=1) / δ + A′η ≡ 0 (ρ≥2) (mod 4) predicts the outcome on 300/300. Derivation
of the criterion (one line, from banked closed forms): LHS = τ_loc − A′η ≡ 2 (mod 4)
⟺ τ_loc ≡ A′η + 2 (mod 4); substitute R2 Cor 3. For odd a, b: a + b ≡ 2 (mod 4) ⟺
a ≡ b (mod 4) — hence the two displayed forms.

**Answer to the task's trichotomy: the identification FAILS** (it neither holds exactly
nor holds with a germ-dependent unit — the defect is the additive even constant
−(k₁ + A′η) mod 4 ∈ {0,2}, nonzero on a density-1/2 germ class, and no unit can repair
an additive parity defect). Structural reading of WHY it fails: k₁ + τ_loc ≡ 2 (mod 4)
is the DOUBLING of one odd number (R1: both sides equal k₁ mod 4, so the sum is 2k₁ ≡ 2)
— it never sees A′η. The tie slot u − A′η compares τ_loc against a DIFFERENT odd number,
the resonance unit A′η from the leg constant 2A′v. The window's Lemma 6.3 correctly
derived the tie criterion and then mis-identified the second odd unit with the first;
the two agree mod 4 only by germ-class coincidence. (The witness germ lying in the
coincidence class is presumably how the identification survived the window's spot check.)

## §3. Task 3 — what remains of PF-3

The conditional "if it holds" is not triggered; graded on what IS true:

1. **Forced branch: annihilated anyway — but by the OLD route, so no shrink.** R1
   Cor R1.1 (§87, banked, PROVED, model-level): every forced cusp hit is an exact zero,
   T(ξ_loc(x₀)) = 0 for all N ≥ ρ+7, every germ, every cusp center. This kills forced
   cusp terms directly, without the F-side tie chart, on BOTH germ classes. The tie-law
   sharpening would have added a second derivation on the holding class only; it adds no
   new exemption. Transport caveats unchanged (SPEC2 §3.3): model-level, Stage-α; R3ε
   gates the T1-ledger identification; the reading of the completed pair's spike equation
   is a pre-Gram interface assumption.
2. **Unforced cusp content is NOT empty — R2's fibre theorem does not empty it.** R2
   Theorem 1 constrains which twists are FORCED (cusp fibre exactly {v₂(x₀)=1}; class
   ρ+1 never hit; aligned balls never source the cusp). It says nothing about cells of
   the completion whose DUAL coordinate lies in the cusp class {v₂(ξ) = ρ+2} (cell-side
   density 2^{−ρ−3}) without being a forced spike value. Those unforced locations are
   exactly where the T1-twist 2/3-law resurrects (§78), and they are genuinely occupied:
   R1 §6's positive control measured nonzero cusp-class kernel values with ratio up to
   10.453 at wrong-branch (= unforced) twists, "nonzero exactly where proximity to τ*
   allows." Cor R1.2 (v₂(ξ_loc − ξ*) = ρ+3 exact) says the FORCED twists keep a fixed
   2-adic distance from the Airy core — i.e., the dangerous Airy-proximal cells are
   PRECISELY the unforced ones. The adversarial coefficient–cusp alignment enemy
   (SPEC2 §4.4) lives on those cells and is untouched by anything in this flag.
3. **Residual ℓ²-share requirement: SURVIVES IN FULL.** PF-3a (coefficient share
   2^{−ρ−3}, conditional on PF-1, with its resolution riders) is still needed for the
   unforced cusp cells; PF-3b (ℓ²-normalized consumption = §78 fork (b)) is still the
   deepest open item, unchanged. The POL-FRAME v2 GAP list (SPEC2 §6, items 1–5) is
   unmodified by this audit.

**Net effect on the frontier: NONE.** §91 Flag 2 resolves to: tie law banked as a true
(and possibly useful elsewhere — e.g. the §3.5 intermediate-δ ledger) exact-valuation
lemma for the F-side linear slot; the annihilation claim reduced to the already-banked
R1 Cor R1.1; the proposed chart identification REFUTED with an exact two-sided witness
pair and an exact germ-class criterion.

## §4. Fail-closed ledger

- **PROVED (this file):** tie law (i)/(ii)/(iii) (§1, symbolic + 4800 exact checks);
  the germ-class criterion for u − A′η ≡ 2 (mod 4) on the forced tie branch
  (δ ≡ A′η mod 4 at ρ=1 / δ + A′η ≡ 0 mod 4 at ρ≥2 — one line from R2 Cor 3, certified
  300/300); v₂(L) = ρ+3 exact on the holding class, ≥ ρ+4 and center-VARIABLE on the
  failing class (measured up to 16 on (101,113,24) at 2^200 precision).
- **REFUTED (this file):** §91 Flag 2's identification u − A′η ≡ k₁ + τ_loc (mod 4) as
  a germ-uniform statement — exact witness (101,113,24), every cusp center, LHS ≡ 0 vs
  RHS ≡ 2 (mod 4); robust to the forced-twist sign convention (u = −τ_loc swaps the
  classes; no convention makes it universal). Hence the tie-law ROUTE to cusp
  annihilation is closed off; the CONCLUSION survives only via R1 Cor R1.1.
- **RECONFIRMED (banked, not new):** Theorem R1 (k₁ + τ_loc ≡ 2 mod 4) on all 1,818
  computed instances; R1 Lemma 1 (τ_loc(x₀) = k₁(x₀/2)) to 120 bits by two independent
  instruments; R2 Theorem 1 cusp row + Cor 3 closed form on every instance; the §89
  Item 3(a) two-leg identity as a full identity (free H-values).
- **UNCHANGED:** PF-3 (both halves), the SPEC2 GAP list, §78 fork (b), R3ε, POL-FRAME.
  No consumer of the corpus cited the failed identification (it appeared only in §91's
  flag); nothing to claw back.
- Scripts: `tielawcheck.py`, output `tielaw_out.txt` (session scratchpad
  /private/tmp/claude-501/-Users-john-arc/b3ba2db7-c59e-4af1-861e-81f8e4888f7c/scratchpad/).
- **DIAL: b\* = 30/13 at σ = 7/10, c\* = 2/15 — UNMOVED. NO PUBLISHING — vault only.**
