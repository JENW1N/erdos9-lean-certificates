# FABLE_REENG_VERDICT — adjudication of the re-engineering squad (S1 / S2 / S3)
(2026-07-18, night. Adjudicator over FABLE_REENG_S1_MAP.md [INTRINSIC],
FABLE_REENG_S2_ROUTES.md [ROUTE-FOUND], FABLE_REENG_S3_INTRINSIC.md [PARTIAL].
All three deliverables read in full; MATH_NOTES §70 re-read from source; the
load-bearing new displays re-verified independently (list in §6). Grades
fail-closed: PROVED / PROVED-route / CITED-W / HEURISTIC / REFUTED. This file is
the only write. NO PUBLISHING — vault only.)

## §0. ADJUDICATED VERDICT: **ROUTE-FOUND (pending audit), and the three reports
## are CONSISTENT — the apparent S2-vs-S3 conflict dissolves at display level.**

1. **The shallow corner is BOTH intrinsic and avoidable, at different levels, and
   the levels do not overlap.** S3 (Theorems S3-A/S3-B) PROVES the corner's ζ-DH
   consumption is intrinsic to every proof of the FULL-GRID statement
   Var* = o(Ā⁴x) in the positivity-completed, configuration-blind method class.
   S2 (Theorem S2-1) does not prove that statement: it changes the DETECTOR
   (exponent-floor grid E_ε = [⌈εA⌉, L], ε = 2/15 + ρ₀ + δ), hence the demanded
   variance functional, and proves #9's density-zero from the restricted
   functional instead. S3 itself supplies the license: "Var* = o(Ā⁴x) is
   sufficient, not necessary, for #9" (S3 §6). No contradiction. [§1]
2. **Special-attention item: S2's direction (iii) — averaged/L²-in-T zero-density
   input — does NOT survive. It is REFUTED twice over, independently**, by S2 §3
   (T-monotonicity of zero counts; sign structure spent at the Selberg pair
   integral; window-uniform damage) and by S3-B (any T-averaged count is still a
   configuration-blind count input; the synthetic configuration Z damages every
   corner cell simultaneously). **It is NOT a completion route** and is closed
   with displays on both sides. [§2]
3. **The adjudicated reduction of record** (replacing §70's, IF the S2 audit
   passes; until then §70's stands): #9 density-zero ⟸ **(DH-pow)** — family DH
   in ε-form on σ ∈ (1/2, 25/32) for 2-power conductors 2^i ≥ x^{ρ₀} only. The
   famous-hard ζ half ((ζ-DH-𝒲), S1 §4) is deleted from the hypothesis; what
   remains is the half the program's own dials attack (FB-2 §7 levers, Summit 1,
   6₂-S kernels, E(A)-FC-1 — all power-conductor machinery, "none available at
   ζ"). Status: **PROVED-route, PENDING-AUDIT**, checkpoints C1–C5 open, C2
   first. Fail-closed: this is a re-reduction, not a resolution — (DH-pow)
   remains open and hard (it is Summit 1's b → 2 limit at power conductor). [§3]
4. **Everything else in S1 and S3 stands and is banked**: S1's corner map,
   quartic envelope law, i₀ = 4, and the clean (ζ-DH-𝒲) statement remain the
   record of the FULL-grid reduction; S3's Theorem S3 upgrades §70 from "this
   proof consumes ζ-DH" to "every proof in the method class does" — which is
   precisely WHY S2's demand-side move is the unique surviving shape of route B.
   S2-2 and S3 §1.3/S3-A independently derive the same identification (corner
   cell = classical Selberg integral at window x^{ϑ_j+ϑ_s}; 2/15 = 1 − 2/b₀ =
   the Guth–Maynard record) by different mechanisms — the squad's strongest
   cross-validated finding. [§4]

---

## §1. The reconciliation crux: why S2's route survives S3's no-go [PROVED]

The only apparent conflict: S3 §7 refutes L3 ("avoid the small shifts upstream")
and concludes "every honest re-engineering factors through L1 or L2"; S2's
winning mechanism looks like L3. Resolution, display against display:

- **S3's L3 refutation is scoped to the full-grid functional.** Its premise:
  "B2 Thm 1 is an equality and the sub-x^{2/15} lacunary shifts carry a Θ(1)
  share (≈ (8/25)⁴ ≈ 1%) of the ν̃-mass" (S3 §0.4, §7). True — FOR the detector
  G on E = [2, L]. Dropping those shifts from a decomposition of THAT Var*
  re-prices them at the sieve constant. REFUTED correctly.
- **S2 changes the functional, not the decomposition.** With G_ε on
  E_ε = [⌈εA⌉, L], the B2-analog equality for Var*_ε has frequency set
  𝒦*_ε ⊂ (𝒩_ε − 𝒩_ε) ∖ {0}, and EVERY nonzero frequency satisfies
  v₂(2^a(2^g−1) − 2^{a′}(2^{g′}−1)) ≥ min(a, a′) ≥ εA, hence |k| ≥ 2^{εA} = x^ε
  [PROVED, re-verified by the adjudicator: 2^g−1 is odd so each summand has
  exact 2-adic valuation a resp. a′; a difference of two integers of valuations
  a, a′ has valuation ≥ min(a, a′)]. The sub-x^ε shifts are not "avoided" or
  "dropped" — **they do not exist in the restricted functional's own equality.**
  L3's premise is false there; nothing is re-priced at the sieve constant.
- **The consumer is indifferent.** R_ε(N) > 0 still witnesses N = p + 2^a + 2^b
  (any sub-grid witness is a witness); the mean Ā_ε²𝔖(N) still diverges
  (Ā_ε = (1 − ε/θ)L(1+o(1)) = Θ(A)); E9-CONC's Chebyshev runs at Ā_ε. So the
  restricted variance is a legitimate sufficient statement for #9 — exactly the
  degree of freedom S3 §6 records as open ("sufficient, not necessary").
- **Where S2's move sits in S3's taxonomy: outside it, by design.** S3's exits
  L1/L2 are exits for proving the full-grid Var*; S2 exits the statement. S3-A
  does not apply to the restricted pipeline (its consumed cells all have window
  y ≥ x^ε > x^{2/15}: no positive kernel on sub-2/15 shifts is ever formed);
  S3-B does not apply (the ζ/O(1)-conductor slice at every consumed cell sits at
  height T₁ ≤ x^{1−ε} where b₀(1−ε) < 2: absorbed by the UNCONDITIONAL
  envelope, no DH-grade input at small conductor demanded). Verified against
  S2 §1.2(d): the slice cover is complete — every level i ≤ j has either
  ϑ_i < ρ₀ < ϑ_j + ϑ_s − 2/15 (unconditional via b₀ = 30/13) or ϑ_i ≥ ρ₀
  (charged to (DH-pow)); the two ranges overlap, nothing falls through
  [PROVED arithmetic, re-checked: ϑ_j + ϑ_s ≥ ε = 2/15 + ρ₀ + δ].

**Adjudication: S2 and S3 are simultaneously correct.** S3's theorem is the
reason no OTHER route-B shape can work; S2's theorem is the one shape S3's class
does not cover. Deep consistency check: the restricted pipeline demands windowed
prime variance only at windows y ≥ x^{2/15+ρ₀} — i.e. strictly above the
Guth–Maynard record that S2-2 and S3 §1.3 both identify as the exact boundary of
the known. The route works precisely because it demands nothing below the
record. Nothing here upgrades S2-1's grade: **PROVED-route, PENDING-AUDIT.**

One correction to the record: S1 §5's route-B pointer ("must come from the
CONSUMER side (E1 pipeline / Var* derivation), not from re-weighting inside
P2-1") was half-right. Not-inside-P2-1: correct (R1 §4 flat j-sum; S2 §6(ii-d)
confirms P2-1 untouched). But the opening was at the DETECTOR (upstream of B1),
not the consumer. S1's map is otherwise intact and was instrumental: its §1.1
absorbability line ϑ_j + ϑ_s − ϑ_{j″} > 1 − 2/b₀ is the exact inequality S2's
floor is engineered to satisfy.

---

## §2. Special attention: mechanism (iii) — averaged-in-T input. **REFUTED; not
## a completion route.** [both reports, displays convergent]

Tasked question: does (iii) survive S3's scrutiny? **No — S2 already refuted it,
and S3 independently corroborates each leg.**

| S2's refutation (§3) | S3's corroboration |
|---|---|
| (iii-a) N(σ,·) nondecreasing in T ⟹ any T-averaged count bound IS the pointwise bound up to absolute constants | S3-B's proof class: "T-averaged counts" are still count/region inputs, hence configuration-blind — inside the no-go class by definition |
| (iii-b) sign structure spent at the Selberg pair integral; (5.2.1) is a positive functional of the zero-counting measure; the L²-in-u harvest is why the threshold is 2/15 and not 7/12 | S3 §2 ledger: the pair-integral row is "LOSSLESS as an upper bound; NOT two-sided" — the only residual freedom is the conspiracy direction (§5), which HELPS the adversary, not the prover |
| (iii-c) relative damage 𝓛²x^{2σ−2}N(σ,2T₁) is y-independent: one allowed zero cluster at (7/10, x^{13/15}) damages every corner cell simultaneously | S3-B §4.2: the explicit admissible configuration Z (σ = 7/10, N = T^{(30/13−ε)(3/10)}, separated + mirrors) blows every corner cell's budget by a positive power of x at once — the same computation, run adversarially |

Adjudicated verdict on (iii): **REFUTED at display level, twice independently.**
There is no averaged, almost-all-T, almost-all-cells, or log-savings weakening
of the corner's zero-count input: a zero COUNT has no mean-value form (iii-a),
and the damage is window-uniform (iii-c ≡ S3-B). Had it survived, the lemma it
would have needed is now precisely characterized and shown unreachable in the
class: any corner-closing input at fixed grid must either be a zero-density
estimate with b(σ*) ≤ 2/(1−θ′) where the envelope exceeds it (S3-B — i.e.
restricted ζ-DH itself), or configuration-SENSITIVE knowledge of ζ's zeros
beyond counts/regions (S3's L2 — no known technology). Record in the canon §3
cliff list on audit, jointly with S2-2, as the permanent barrier to proof-side
corner re-spend.

---

## §3. The adjudicated route of record, with gates

**THEOREM S2-1 (S2 §1.2; PROVED-route, PENDING-AUDIT).** For any fixed ρ₀ > 0,
with ε = 2/15 + ρ₀ + δ: (DH-pow) ⟹ W(c) on the restricted tower for every fixed
c > 0 ⟹ Var*_ε = o(Ā_ε⁴x) ⟹ d̄(E9) = 0. No hypothesis at ζ, none at any
conductor below x^{ρ₀}.

**(DH-pow)** [OPEN]. ∀ϵ > 0: Σ_{χ mod 2^i} N(σ,T,χ) ≪_ϵ (2^iT)^{(2+ϵ)(1−σ)}
uniformly for σ ∈ (1/2, 25/32), T ≥ 2, 2^i ≥ x^{ρ₀}. (F1: the x-free form
"q ≥ (qT)^κ" is equivalent for the consumed range and cleaner for the horde.)

Gates, in order (none waivable, per canon discipline):
1. **Adversarial audit** of S2 §1.2(a)–(e) + Theorem S2-2. Both files
   (FABLE_REENG_S2_ROUTES.md, this verdict) are PENDING-AUDIT; no canon fold,
   no horde prompt on (DH-pow), before it passes.
2. **C2** (census/partial-orbit arithmetic on the shortened exponent interval) —
   the only checkpoint with conceivable analytic content (same issue class as
   banked B1 §5.2). Then **C1, C3, C4 (W-GEN-STRAT write-out), C5** — expected
   bookkeeping ((1−ε/θ)-power rescalings; C3's v₂ argument already done).
3. Only then: rewrite the §70 status line in MATH_NOTES and ERDOS9_NEW_CANON
   ("#9 ⟸ (ζ-DH-𝒲)" → "#9 ⟸ (DH-pow)"), and retarget the horde prompts —
   they already aim at the family half (§70 item 4), which is exactly the half
   that survives, so the retarget is a narrowing (add the conductor floor), not
   a rewrite.

What (DH-pow) buys structurally (S2 §1.4, endorsed): every future envelope value
b* < 30/13 achieved at power conductors widens the unconditional region of the
restricted tower with NO ζ-side obligation; b* → 2 at power conductor alone
completes #9. Route C's quartic-but-never-closing law (S1 §2, table re-checked)
now applies only inside the surviving hypothesis, where it is pure upside.

---

## §4. Disposition of all three reports

- **S1 (INTRINSIC)** — verdict SUPERSEDED in one clause only: route B is no
  longer "unattacked". Everything else BANKED: the corner map (10.24% of cells,
  budget coefficient 8.74·10⁻⁴·c₁·L⁴x, re-checked), the quartic sensitivity
  table (spot-checked at 16/7 → 77.2%, 9/4 → 48.2%, 2.05 → 0.112%), i₀ = 4
  (three file-anchored floors), and the (ζ-DH-𝒲) ≡ family-DH-at-q=8 statement —
  which remains the residue of the FULL-grid pipeline and the cleanest published
  form of what the old reduction needed. Keep as the record of what S2's floor
  deletes.
- **S2 (ROUTE-FOUND)** — ENDORSED at PROVED-route, PENDING-AUDIT, gates in §3.
  Its refutations of (i)/(iii)/(iv)/(ii-a,c) and the insurance status of (ii-b)
  are consistent with S1 and S3 and banked. Theorem S2-2 is canon-cliff
  material.
- **S3 (PARTIAL)** — ENDORSED in full; no display conflicts found. Theorem S3
  (§4.3) is the release-grade upgrade of §70 ("every proof in the method class")
  and, jointly with S2-2, the permanent no-go fencing the corner. Its
  statement-level obstruction (§5, phase conspiracies at Θ(log T) leverage) and
  omega-analysis (§6) stand as stated.
- **Zone-II S3-block check (S3's L1 priority)** — RE-SCOPED by this
  adjudication. It no longer "decides whether route B exists" (S2's route
  exists outside the signed lane). It now decides: (a) whether full-grid
  intrinsicness upgrades from PARTIAL to method-complete TOTAL (single-signed
  block survives partnerless at zone-II occupancy), making S2's grid
  restriction the unique known route; or (b) whether a SECOND, signed route
  opens (partner exists). Either outcome leaves S2-1 untouched. Downgraded
  from "decisive first check" to insurance / no-go-map completion; run after
  the S2 audit, not before.

---

## §5. Ranked routes (spend order)

1. **Adversarial audit of S2-1 + S2-2**, then C2 → C1 → C3 → C4 → C5 (§3
   gates). One session each; C2 first.
2. **Probe (DH-pow) on the thin conductor wedge** ϑ_i ∈ [ρ₀, θ] at large ρ₀ via
   FB-2's coset-budget dial (S2 flag F2) — the natural first bite of the
   surviving hypothesis, entirely on program-owned machinery.
3. **Summit 1 / envelope work re-aimed at power conductors** — now double-
   valued: shrinks nothing ζ-side (no obligation remains there) and every δ > 0
   at σ = 7/10 widens the closed region of the restricted tower.
4. **Zone-II S3-block check** (re-scoped, §4) — settles TOTAL vs second-route
   for the full-grid class; feeds the canon no-go map.
5. **Bank the cliffs on audit**: Theorem S3, Theorem S2-2, and the (iii)
   double-refutation (§2) into ERDOS9_NEW_CANON §3.
- **Retired as program targets**: route A ((ζ-DH-𝒲) directly — deleted from
  the hypothesis if the audit passes; famous-hard regardless); mechanisms
  (i)/(iii)/(iv)/(ii-a)/(ii-c) (refuted with displays); (ii-b) unchanged as
  partial-density insurance only.

---

## §6. Adjudicator's verification log + fail-closed inventory

Independently re-verified this session (not taken on faith from the reports):
- The v₂ one-liner (S2 §1.2(a)): exact valuations a, a′ of the two summands
  (2^g−1 odd), difference ≥ min. PROVED, one line, as claimed.
- W-GEN-STRAT slice-cover completeness (§1 above): no conductor level falls
  between the unconditional and hypothesis ranges. PROVED arithmetic.
- S1 budget arithmetic: (2/15)/(5/12) = 8/25; (8/25)⁴/12 = 8.738·10⁻⁴; ×c₁ ∈
  [25,32] → 0.0218–0.0280. ✓. Quartic table spot-checks (15/16)⁴ = 0.772,
  (5/6)⁴ = 0.482, (15/82)⁴ = 0.00112. ✓.
- The exactness (13/15)(30/13) = 2 underlying both the corner threshold and
  S3-B's ε-room. ✓.
- S3-B admissibility margins: N = T^{9/13−0.3ε} ≪ T/log (per-unit RvM ✓);
  off/diag ≍ (N/T)log N = T^{−4/13}log T = o(1) ✓.
- Scope disjointness of S3's Theorem S3 (statement: proofs of full-grid Var*)
  vs S2's Theorem S2-1 (statement: restricted Var*_ε) — the §1 reconciliation.
  PROVED at display level.

NOT independently re-verified (CITED-W from the reports, flagged for the audit):
S2's checkpoints C1–C5 (open by construction); the WGEN_PIECEWISE §§2–4
quantifier flow under the stratified product exponent (S2 calls it verbatim —
audit should re-run §4's checkpoints: octave absorption, β = 1/2 boundary, β*
discharge); S2-2's Gibbs-tail and edge-interval constants; S3 §3.3's mixing
caveat (inherits B3 §8.2 at PROVED-route); the FB-2 tier-(ii) debts + G5 at the
25/32 edge (unchanged status, both halves cite it).

HEURISTIC (inherited, flagged, none load-bearing): S2 §6(ii-a)'s lacunary-scan;
S3 §6's true-ζ non-conspiracy reading. REFUTED (adjudicated final): mechanisms
(i), (iii), (iv), (ii-a), (ii-c); L3-as-standalone (full grid); statement-level
intrinsicness as a provable claim. NOT claimed: any progress on (DH-pow); any
audit-free canon status for S2-1; any necessity of any DH for #9 itself.

**BOTTOM LINE.** §70's reduction stands as the record of the full-grid pipeline;
S3 proves it could never have been otherwise within that pipeline's method
class; S2 shows the pipeline was demanding more than #9 requires — the detector
grid, not the problem, populated the corner — and floors it away. If the audit
holds: #9 ⟸ (DH-pow), power conductors only, every dial the program owns
pointed at the one hypothesis that remains.

NO PUBLISHING — vault only. PENDING-AUDIT.
