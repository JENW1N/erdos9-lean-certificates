# FABLE_SHEAR_AUDIT — the 2A shear (§90(B)) vs the actual pipeline
(2026-07-21, session b3ba2db7, audit task on §90 creative-window item (B). Sources read in
full this session: MATH_NOTES §72, §85–§90; FABLE_CUSP_F1.md (§1a GL1/GL2, §2 support law);
FABLE_R3_LEDGER.md (Thms R3.1–R3.4, §4 presentation table, §5); FABLE_RSTRIKE_VERDICT.md
(R1/R2/R4 closures, stage split); FABLE_POLFRAME_SPEC2.md (PF-C frame, PF-1/2/3, §3.5
riders, §5 fibre-Cauchy re-run). Numerics: `shear_audit_check.py` (session scratchpad),
exact Fraction arithmetic — shear valuation identity 2000/2000; stratum-permutation census
4095 centers exact; R3.2 law on sheared germs, full sweep [−2048, 2048] × 2 germs, 0
failures; PF-2a derivative valuation on sheared germs PASS; operator-Moyal identity exact
to 12 digits; doubling multiplicity ≤ 2R confirmed. Grades fail-closed: PROVED /
PROVED-numerics / CONDITIONAL / GAP / REFUTED. The raw window text is not in the vault;
this audit adjudicates the §90(B) summary claims re-proved from scratch. DIAL: b* = 30/13
at σ = 7/10, c* = 2/15 — not touched. NO PUBLISHING — vault only.)

## §0. VERDICT UP FRONT

**The shear is a PROVED, legal, exact pair-level chart change — and its headline value
claim is REFUTED-as-stated.** Fail-closed verdict on the task's three options:

- **NOT USABLE-AS-IS.** The claim "every pair automatically tied ⟹ POL-FRAME's PF-2
  stratum bookkeeping eliminated" is false on three independent, exact grounds (§3–§5):
  the shear PERMUTES the e-strata rather than removing them (it maps the clean K₃-shield
  centers e ≥ 2 ONTO the cusp stratum e = 1, computed exactly on 2 germs, §3); it is a
  per-character unitary relabeling, so every aggregate mass quantity — including the whole
  crux (PF-1 flatness through completion, PF-3b ℓ²-consumption) — is INVARIANT under it
  (their own Moyal identity proves this, §6.3); and at frame level the deployment breaks
  the large-value membership (the detector is not shear-covariant; §86(3) Y1
  translation-covariance rigidity fences exactly this genre).
- **USABLE-WITH-TWIST-LEDGER — in one narrow, real role**: as a per-pair NORMAL-FORM
  lemma. Candidate bank (SHEAR NORMAL FORM, §5.2): every pair whose native offset has
  depth > ρ+1 (in particular every Δh = 0 pair) is presented EXACTLY, twist-free relative
  to the family (GL1/GL2), as a resonant-stratum tied germ with η = δ — the banked §72
  theorem's hypothesis realized with no pair-by-pair shift selection. The ledger it owes:
  (i) per-pair unimodular constants (harmless); (ii) character-dependent γ-linear
  relabeling phases at frame level (benign in ℓ²/HS, obstructive in any signed/envelope
  step unless tracked); (iii) the e-stratum permutation (§3); (iv) the universality
  exception band (§4); (v) base-inhomogeneity (§2, rider v).
- The **Moyal identity is CONFIRMED** (two-line proof + exact numerics, §6.1) with two
  riders: it holds on the FULL (v,γ) grid only, and the "sampled" version is CONDITIONAL
  on off-band negligibility (Lemma N genre). **Their Theorem 4.4 is the §89/PF fibre-Cauchy
  estimate in transposed organization, not a new mechanism** (§6.3): same exact
  Parseval-genre budget, same open extraction core (SC1–SC5 ≡ PF-1 + PF-3b).

Nothing here moves the dial. NOTABLE COINCIDENCE (§3.3): the shear image of the pair
(243, 245) is EXACTLY the certified witness germ (243, 245, 4) — the shear diagonal η = δ
contains the corpus's certified worst-case Airy germ (ξ* = −248). The shear does not avoid
the cusp machinery; it routes the bulk THROUGH it.

## §1. The claim, restated, and the valuation identity [PROVED]

Setting: characters χ_{A_r} through the Postnikov chart, A_r odd, pair depth
ρ_rs := v₂(A_s − A_r). The window translates the r-th packet by u_r := 2A_r.

**Lemma S1 (one line).** v_rs := u_s − u_r = 2(A_s − A_r) = 2^{ρ_rs+1}·δ_rs with
δ_rs = (A_s − A_r)/2^{ρ_rs} odd. Hence v₂(v_rs) = ρ_rs + 1 EXACTLY, and the sheared germ
sits on the resonant stratum of the banked tied-leg theorem (§72: v₂(v) = v₂(A−A′)+1)
with the extra normalization η = δ (the shear diagonal — a SUB-stratum, see §3.3).
*Verified 2000/2000 random pairs; trivially exact.* ∎

**Lemma S2 (multiplicity, one line).** For fixed v, the pairs with v_rs ≡ v (mod 2^n)
satisfy A_s ≡ A_r + v/2 (mod 2^{n−1}), ≤ 2 lifts per r: m(v) ≤ 2R deterministically.
CONFIRMED — but note it is the trivial injective bound R times the doubling kernel's 2:
a sanity fence (no unbounded coincidences), NOT a gain. Nothing downstream may rely on
m(v) ≪ R without a census input. *Numerics: random 40-character sets give m ≤ 15 ≪ 80.*

## §2. LEGALITY — task question (1)

**2.1 Pair level: LEGAL, exact, zero twist [PROVED].** For the pair (r,s) the two leg
translations compose as (common recentering by u_r) ∘ (relative shift v_rs): substituting
y = x − u_r,

    A_r·g(x − u_r) − A_s·g(x − u_s) = A_r·g(y) − A_s·g(y − v_rs),

an exact substitution; the common part is then covered VERBATIM by the banked (GL1)/(GL2)
group law (FABLE_CUSP_F1 §1a): base change W ↦ W + Ku_r, multipliers untouched, shift
preserved, ZERO additive twist relative to the family. So character-dependent centers ARE
covered — not because GL1/GL2 speak of them directly, but because per pair they factor
through exactly the recenterings GL1/GL2 govern. In the completed pair sum the shear
produces only a unimodular constant; the ξ-twist class of every completion mode is
UNTOUCHED (twists come from range-vs-modulus incompleteness, F1 §2, and the support law
{0} ∪ {v₂(ξ) < N − v₂(ℓ)} depends only on the window length; for the sheared pair
v₂(ℓ') = v₂(v_rs) = ρ+1, support includes the cusp class ρ+2 iff N > 2ρ+3 — always
operative). **Answer to "can the twists hit the cusp class": the shear neither creates
nor removes cusp-class twists — the per-pair twist spectrum is shear-invariant. The cusp
is still present (F1 §2a stands) and still handled by R1's exact-zero branch parity.**

**2.2 Frame level: the twists are real but live in the DUAL relabeling.** As a frame map
the shear is P_r ↦ T_{u_r}P_r with DIFFERENT unitaries per character; on the common dual
grid the pair ambiguity table transforms by the exact rule

    A_{T_a f, T_b g}(v, γ) = e_L(γa) · A_{f,g}(v + a − b, γ),

i.e., a translation of the difference coordinate by v_rs plus a CHARACTER-DEPENDENT
γ-LINEAR PHASE e_L(γ·u_r). These are the "linear phase corrections" of the task question:
they exist, they are unimodular (harmless in any ℓ²/HS aggregation), and they land on NO
ξ-valuation class at all per pair (2.1) — but any consumption that is signed/ℓ¹/envelope-
factorized across characters must carry them explicitly. That is the twist ledger of the
verdict.

**2.3 Frame level: NOT legal as a replacement inside the existing duality chain.** The
large-value membership |D_r| = |⟨detector, P_r⟩| ≥ V is a statement about the UNSHEARED
packets; ⟨detector, T_{u_r}P_r⟩ = ⟨T_{−u_r}detector, P_r⟩ has no lower bound — the ONE
detector cannot be translated R ways simultaneously. Moreover §86(3) (Y1 rigidity, BANKED)
proves any one-frequency translation-covariant per-vector lift collapses to w = 0; the
shear is precisely a translation-covariant per-character assignment (u_r = 2A_r is
covariant in the character datum), so any attempt to extract CANCELLATION from the shear
itself — rather than bookkeeping — is fenced by the refutation corpus. Legitimate use is
chart-change on pair objects only.

**2.4 Rider (v) — base inhomogeneity.** After shearing, pair (r,s) lives over base
W + Ku_r: pair-dependent. Every banked consumer law (tied theorem, R1, R2, R3.1–R3.4)
is family-uniform, so this is harmless today; but a consumer that assumes ONE common base
for all pairs (e.g., a single completion frame) meets the γ-phases of 2.2 — same ledger.

## §3. INTERACTION WITH THE ι-CHART / R3ε — task question (2)

**3.1 The stratum permutation [PROVED, one line + exact census].** Sheared centers are
y₀ = x₀ − 2A_r with A_r odd, v₂(2A_r) = 1 exactly. Hence:

    e_phys = 0 (x₀ odd)      ⟹ e_shear = 0        (fixed);
    e_phys = 1 (x₀ ≡ 2 mod 4) ⟹ e_shear ≥ 2        (cusp stratum → K₃-shield stratum);
    e_phys ≥ 2 (x₀ ≡ 0 mod 4) ⟹ e_shear = 1 exactly (K₃-shield stratum → CUSP stratum).

Census over 4095 centers: (0→0): 2048, (1→≥2): 1023, (≥2→1): 1023 — an exact measure-
preserving SWAP of the two even strata. **The shear does not delete the e-stratification
of R3.2's a₂ = q_loc law; it permutes which physical centers occupy which stratum.** In
particular the balls that formerly fed the K₃/L₄ rungs (e ≥ 2, a₂ at exactly ρ+1, the
clean stratum of the ε = 0 arm) are mapped ONTO the cusp stratum e = 1, where R3.2 gives
only v₂(q_loc) ≥ ρ+2 with geometric tail (unbounded depth possible) and the closing
mechanism is R1's branch-parity exact zero — the full cusp machinery, on the bulk.

**3.2 Two explicit germs (exact, Fractions; full tables in `shear_audit_check.py`).**

Germ 1 — (A, A′) = (243, 245), d = 2, ρ = 1, shear shift v = 2d = 4:

| x₀ | e_phys | y₀ = x₀−486 | e_shear | v₂(q_loc(y₀)) | R3.2 law |
|----|--------|-------------|---------|----------------|----------|
| 1  | 0 | −485 | 0 | 1 | = ρ ✓ |
| 2  | 1 | −484 | 2 | 2 | = ρ+1 ✓ (old cusp center now clean) |
| 6  | 1 | −480 | 5 | 2 | = ρ+1 ✓ |
| 4  | 2 | −482 | 1 | 3 | ≥ ρ+2 ✓ (old clean center now CUSP) |
| 8  | 3 | −478 | 1 | 6 | ≥ ρ+2 ✓ (depth 6 — tail is real) |
| 16 | 4 | −470 | 1 | 4 | ≥ ρ+2 ✓ |

Germ 2 — (A, A′) = (11, 19), d = 8, ρ = 3, shear shift v = 2d = 16: same pattern
(e.g., x₀ = 4 ↦ y₀ = −18, e_shear = 1, v₂(q_loc) = 8 = ρ+5 — deep cusp-stratum
cancellation; x₀ = 2 ↦ y₀ = −20, e_shear = 2, v₂(q_loc) = 4 = ρ+1 exactly).

Full sweep x₀ ∈ [−2048, 2048], both sheared germs: **R3.2's law holds with 0 failures** —
so nothing is uncontrolled (R2/R3 are center-complete theorems), but nothing is saved
either: all three strata, all three mechanisms (G-rung / R1-cusp / K₃-shield), still
occur with the same densities, at relabeled addresses.

**3.3 The witness coincidence.** The sheared germ of the pair (243, 245) is (243, 245, 4)
— EXACTLY the certified witness germ of FABLE_CUSP_F1 §3b / FABLE_T1TWIST_VERDICT §2,
with integer Airy twist ξ* = −248 and the exact-zero center q_loc(2) = 0 (reconfirmed in
this sweep: unique exact-zero center in range). The shear locks every pair onto the
η = δ sub-stratum, which CONTAINS the corpus's certified worst-case germ. This is not an
obstruction (R1 governs the cusp hits, and Cor R1.2's proximity cap is germ-uniform) —
but it kills any hope that the shear AVOIDS the cusp analysis: it provably maximizes
exposure to it.

**3.4 PF-2a compatibility [PROVED-numerics + verbatim].** The sheared germs are resonant
(v = 2^{ρ+1}δ), so POLFRAME_SPEC2 Theorem PF-2a applies VERBATIM: v₂(Ψ′) = ρ+1 uniformly
(checked exactly on both germs, all sampled ξ-depths: PASS). Sheared central cells need
no §3.5 general-μ fence. See §5.1 for how little this buys.

**3.5 R3ε: untouched.** The shear acts on the pair presentation; the ε-bit (does the
w₂-leg 2d·z² survive the ι-quotient renormalization, FABLE_R3_LEDGER §5(1)) concerns the
QUOTIENT renormalization of the consumption chain, upstream of any per-pair chart choice.
A translation of centers commutes with none of the discriminating data (the k = 1..5
valuation ledger is translation-invariant by R3.1/R3.4's center-freeness). The shear
neither helps nor threatens R3ε.

## §4. UNIVERSALITY RIDER — "EVERY pair" is an overstatement

The claim v₂(offset) = ρ+1 for ALL pairs holds for the sheared offset v_rs + v_nat where
v_nat is the native pair offset, IFF v₂(v_nat) > ρ+1. In the Stage-β frame, native
offsets are q₁·Δh with v₂(q₁·Δh) ≥ v₂(q₁) = n − log₂(q/q₁) (dyadic q₁):

- Δh = 0 pairs: v_nat = 0, sheared offset exactly 2d — resonant ALWAYS. ✓
- Δh ≠ 0 pairs with ρ ≤ v₂(q₁) − 1: resonant after shear. ✓
- Δh ≠ 0 pairs with ρ ≥ v₂(q₁) + v₂(Δh): the sheared offset has v₂ = v₂(q₁Δh) ≠ ρ+1 —
  NOT resonant. These are the intermediate-to-deep-δ pairs; their measure is
  ≲ q₁/q ≤ 2^{−C} (unsaturated regime), and they coincide EXACTLY with the band whose
  resolution ledger POLFRAME_SPEC2 §3.5 already lists as OPEN. The shear neither helps
  nor hurts there; the near-diagonal fence (Theorem F(ii), O(1) partners) covers only the
  extreme end, as before.
- Saturated regime q < 2^C·V²/M (LIVE per PF-0(α), q ∈ [X^{2/15}, 2^C X^{1/5})): the
  polarized frame itself is not written; the shear inherits that gap.

So the honest statement is: **the shear resonant-normalizes every pair of depth
ρ ≤ v₂(q₁) − 1 and every Δh = 0 pair; the exception band is exactly PF §3.5's open
intermediate-δ ledger.** No claim survives about "every" pair.

## §5. VALUE — task question (3)

**5.1 What the shear does NOT do (the headline claim, REFUTED-as-stated).**
(a) It does not eliminate PF-2/stratum bookkeeping: the e-stratification is permuted, not
removed (§3.1–3.2); the a₂-law's three mechanisms are all still exercised, now with the
BULK routed through the cusp stratum (§3.3). (b) It cannot reduce the mass accounting:
per-character translations are unitary relabelings of the cell grid, and every aggregate
HS/mass quantity is invariant — indeed the window's own Moyal identity (§6.1) has a
translation-invariant right-hand side L·E(B)², so THEIR OWN IDENTITY proves the moving
frame moves no mass, only addresses. The crux (concentration-through-completion: PF-1,
PF-3b; equivalently §90(D)'s column-energy bound) is exactly such an aggregate quantity.
(c) Per-entry tied bounds enabled by the normalization are TAUTOLOGICAL at Stage β
(§82(6), quoted in R4): the open object is aggregate, and per-entry square-root bounds
are the already-refuted-by-M^{1/2} route (§86(1)). (d) Frame-level deployment breaks the
large-value membership (§2.3).

**5.2 What it DOES do (modest, real — candidate bank).** SHEAR NORMAL FORM (grade:
PROVED, this file): for every pair (r,s) with v₂(native offset) > ρ_rs + 1 (in particular
Δh = 0), the pair object equals, exactly and twist-free relative to the family
(unimodular constant only), a resonant-stratum tied germ (A_r, A_s, v = 2d_rs), η = δ,
over base W + Ku_r, with ball strata permuted by (e=1 ↔ e≥2). Uses: (i) it puts the
banked §72 theorem, R1, R2, R3.1–R3.4, and PF-2a within verbatim reach of any FUTURE
per-pair consumption without pair-by-pair shift selection — one global frame; (ii) it
dissolves the general-μ tie-stratum fence (v₂(ξ) = ρ−2, PF §3.5 second rider) FOR THE
NORMALIZED PAIRS ONLY — at the cost of the e-permutation and the §4 exception band, and
with zero effect on the aggregate crux. Net ledger: one open rider narrowed, one
bookkeeping permutation acquired, crux untouched.

## §6. THE MOYAL IDENTITY AND "ONE GLOBAL CAUCHY" — task question (4)

**6.1 The identity is CORRECT [PROVED + exact numerics].** With π(v,γ)x(t) = e_L(γt)x(t+v)
on ℓ²(Z/L), A_B(v,γ)_{rs} := ⟨b_r, π(v,γ)b_s⟩, E(B) := Σ_r ‖b_r‖²₂:

    Σ_{v,γ ∈ Z/L} ‖A_B(v,γ)‖²_HS = L · E(B)².

*Proof (two lines).* For fixed (r,s,v), γ ↦ ⟨b_r, π(v,γ)b_s⟩ is the L-point DFT of
t ↦ b̄_r(t)b_s(t+v); Parseval in γ gives L·Σ_t |b_r(t)|²|b_s(t+v)|²; summing over v
collapses the translation average to ‖b_r‖²‖b_s‖²; summing over (r,s) squares the energy. ∎
*Numeric check: L = 12, R = 4 random complex vectors — ratio 1.000000000000.*
RIDERS: (α) the identity needs the FULL L² grid of (v,γ); any "sampled" version
(restriction to the pipeline's cell lattice) is NOT an identity and holds only up to the
off-band negligibility fence (Lemma N, TKCOMP §4) — CONDITIONAL, must be cited, not free.
(β) normalization-sensitive (unit-normalized π; 1/L conventions) — the §1.4
POLFRAME_SPEC2 currency fence applies verbatim.

**6.2 What the identity is.** It is the operator dress of the banked Parseval-squared
budget: the same object as §90(D)(v)'s column-energy identity Σ_{r,s}m²_rs =
E_x(Σ_r|u_r(x)|²)² and §86(5)'s band-Parseval. Budget size L·R² over L² cells — flat
share R²/L per cell. The budget was never the gap (§90(C) proves the same for the
depth-energy route; §90(D): "budget fine").

**6.3 Theorem 4.4 vs §89 fibre-Cauchy: SAME ESTIMATE, transposed organization — NOT a
new mechanism.** Map of the two organizations of the identical double sum Σ_{r,s}|Λ_rs|²:

| ingredient | §89/PF fibre-Cauchy | window's Thm 4.4 |
|---|---|---|
| budget | band-Parseval per vector (PF-C, exact) | Moyal identity (exact) |
| multiplicity | fibre ≤ 2 per (germ, ξ) (PF-2a) | m(v) ≤ 2R on the difference ledger |
| extraction input | PF-1 flatness + PF-3b ℓ²-consumption | SC1–SC5 common-envelope factorization + capacity ‖Λ‖E·κ·L^{1/2} ≪ Q^{1/2} |
| status of input | OPEN (the named crux) | OPEN (their admitted gap) |

The R^{3/2} arises in both as (multiplicity)^{1/2} × (budget)^{1/2} restricted to the
spike set; in both, restricting to the spike set without losing the full grid REQUIRES
the concentration control — which is the SAME open core (an envelope uniform across
strata must in particular carry the cusp share 2^{−ρ−3} = PF-3a and consume it in ℓ² =
PF-3b; and by §3.1 the sheared frame parks its formerly-clean mass ON the cusp stratum,
so SC1–SC5 cannot dodge the cusp ledger either). This independently re-confirms §90(D)'s
adjudication: convergent reformulation, not new progress. The one genuine merit of the
Moyal packaging: the budget is an exact identity (no ε) and the multiplicity is
deterministic — a clean candidate for the canonical crux statement the §90(D) synthesis
task is preparing; nothing more.

## §7. FAIL-CLOSED LEDGER

- **PROVED (this file):** Lemma S1 (shear valuation identity, η = δ); Lemma S2
  (multiplicity ≤ 2R; content = sanity fence only); §2.1 pair-level legality via
  GL1/GL2 composition, zero twist, invariant per-pair ξ-spectrum; §2.2 exact frame-level
  transformation rule (γ-linear relabeling phases); §3.1 stratum permutation
  (e=0 fixed, e=1 ↔ e≥2) + exact census; §6.1 operator-Moyal identity (full grid).
- **PROVED-numerics:** R3.2 law on sheared germs (full sweep, 2 germs, 0 failures);
  PF-2a derivative law on sheared germs; witness coincidence (sheared (243,245) = the
  certified witness germ, unique exact-zero center x₀ = 2).
- **REFUTED-as-stated:** "the shear ELIMINATES stratum bookkeeping in PF-2 / every pair
  automatically tied" — the universality fails on the §4 exception band, the e-strata are
  permuted not removed, the aggregate crux is provably shear-invariant, and frame-level
  deployment breaks the large-value membership.
- **CONDITIONAL:** the sampled Moyal identity (needs Lemma N off-band negligibility);
  any deployment at quotient modulus owes the B6/γ-prefactor dictionary (§89 Item 1,
  parallel audit — same interface as everything else at c_h).
- **GAP (unchanged, not created here):** SC1–SC5 ≡ PF-1 + PF-3b (the crux); PF §3.5
  intermediate-δ ledger (= the shear's exception band); saturated-regime estimate
  (PF-0(α)).
- **CANDIDATE BANK (recommend adjudication):** SHEAR NORMAL FORM (§5.2) — a genuine,
  bounded addition: one-frame resonant normalization for all shallow-depth pairs, with
  its full twist ledger stated.
- Scripts: `shear_audit_check.py` (session scratchpad
  /private/tmp/claude-501/-Users-john-arc/b3ba2db7-c59e-4af1-861e-81f8e4888f7c/scratchpad/).

**VERDICT: USABLE-WITH-TWIST-LEDGER (narrow normal-form role only); BLOCKED as a
stratum-bookkeeping eliminator — exact obstruction: the e-stratum permutation (clean
K₃-shield centers land on the cusp stratum, computed on 2 germs), the shear-invariance of
the aggregate mass crux (proved by the window's own Moyal identity), and detector
non-covariance at frame level (§86(3) rigidity genre). Moyal identity CONFIRMED (full
grid; sampled version conditional). Theorem 4.4 = §89 fibre-Cauchy transposed, same open
core. DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED. NO PUBLISHING — vault only.**
