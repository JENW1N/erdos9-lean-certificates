# FABLE_DENT_VERDICT — ADJUDICATION OF THE DENT STRIKE: no unconditional b < 30/13 exists (dial UNMOVED); Theorem DC ACCEPTED (γ₀ = 13/30 re-proved exact, one display erratum); DENT_TOTAL's γ = 0 CONFIRMED with the certificate 𝒟* REFUTED-AS-SPECIFIED and REPAIRED (shallow, not deep); NEW Theorem DD: the (6.6)_η axis converts DIRECTLY at threshold η₀ = 53/65 — strictly cheaper than the γ-currency's 13/15
(2026-07-21, session b3ba2db7, dent-strike adjudication. Fail-closed. Sources re-read from
disk this session: MATH_NOTES §80, §86, §87, §93–§103; FABLE_DENT_CONVERSION.md IN FULL;
FABLE_DENT_TOTAL.md IN FULL; FABLE_TKCOMP_ATTEMPT.md §§1–9 (esp. Theorem F, (3.1)–(3.2),
Lemma N, (4.1), Lemma O (4.2), (6.1)–(6.3), (7.1)–(7.2)); FABLE_MASTER_CHAIN.md §1, §3.2;
FABLE_CRUX_SYNTHESIS.md §6, §9; FABLE_SCOPE_REGIMES.md §1–§2. Instruments: both strike
scripts re-run (dent_conversion_check.py 101/101 PASS; dent_total_check.py ALL PASS) + a
FRESH independent adjudication script `FABLE_DENT_VERDICT_check.py` (vault copy; scratchpad
original `dent_verdict_check.py`) — exact-Fraction, no code shared with the strike scripts:
**41/41 CHECKS PASS**. Maximum-skepticism standard applied: this is the campaign's most
protected claim. NO PUBLISHING — vault only.)

## §0. VERDICT UP FRONT

**THE ONE QUESTION — is there a PROVED unconditional b < 30/13 at σ = 7/10 (any conductor
scope ≥ X^{2/15})? — ANSWER: NO. DIAL: b\* = 30/13 at σ = 7/10, c\* = 2/15 — UNMOVED.**
Neither strike file claims an unconditional dent (both say so explicitly); DENT_TOTAL
PROVES none is derivable from the current bank (γ = 0, confirmed below with a repaired
certificate); the post-§99 ledger (§100 Johnson/(MJ), §101 bootstrap, §102 moat/NTM, §103
Lean) contains no dent claim either. Every unconditional-looking route was re-checked
against its recorded riders; nothing converts.

Adjudication of the two strikes, and one new theorem:

1. **Theorem DC (FABLE_DENT_CONVERSION): ACCEPTED — PROVED as exponent bookkeeping on the
   audited chain, riders inherited verbatim, no new gap.** Endpoints re-verified from
   scratch (independent brute force, exact fractions): γ = 1/2 ⟹ b = 2 at five σ across
   the strip; γ → 0 vacuous with branch-2 slack exactly X^{3/20} at the binding corner.
   The threshold arithmetic re-derived exactly: the cap 1/γ undercuts the canon envelope
   min(3/(2−σ), 15/(5σ+3)) precisely on σ ∈ (2−3γ, 3γ−3/5), nonempty ⟺ 6γ > 13/5 ⟺
   **γ₀ = 13/30 = 1/b₀ EXACTLY**, window degenerating to {7/10} at γ₀; c*(γ) = 1−2γ with
   c*(γ₀) = 2/15 (λ₀-identity), c*(1/2) = 0; per-κ thresholds 13/34 (κ ∈ [1/4, 7/3]) and
   13(5θ−2)/(10(13θ−4)) (κ > 7/3), θ*(13/34) = 7/10, θ*(13/30) = 1 — all EXACT. One
   ERRATUM (display-level, no threshold/dial effect): the per-κ table's row-2 value
   max(2, 1+1/(2γ)) is the true sup only for γ > 3/14; for γ < 3/14, θ < 2/7 the
   θ-truncated case-B corner μ = θ/(2σ−1) is missing (witness: θ = 1/4, γ = 1/10:
   true 20/3 > table 6). All such values remain ≥ 30/13 — nothing changes.

2. **DENT_TOTAL: headline CONFIRMED — γ = 0, no dent was sitting in the vault — but the
   obstruction certificate 𝒟* is REFUTED AS SPECIFIED and REPAIRED.** The specified
   deep-class certificate ("S = R rows in one depth class at 2^d ≍ q₁U′, kernel magnitude
   (c·2^d)^{1/2} = Q_I^{1/2}") VIOLATES the banked entry law TKCOMP (3.2) at the binding
   corner: a pair at depth 2^δ ≍ q₁U′ has pair conductor c_pair = q/2^δ = X^{4/5} and
   |τ| ≲ 1 (T ≍ 1 there), so (3.2) caps its entry at X^{2/5} — an X^{1/10} DEFICIT
   against the claimed Q_I^{1/2} = X^{1/2}. The formula "(c·2^d)^{1/2}" (quotient modulus
   × depth) matches NEITHER the completed-kernel magnitude (Theorem F(iii): (q·2^δ)^{1/2}
   per mode) NOR the entry law (3.2) — it is a glued completed-kernel↔Gram-entry
   identification, exactly the §94 meta-lesson failure mode the task ordered checked.
   Forced-shallow lemma (this file, PROVED): entries at the cap Q_I^{1/2} require
   c_pair(1+|τ|) ≍ qU′, i.e. 2^δ ≍ (1+|τ|)/U′ ≲ 1 — SHALLOW pairs only. REPAIR: the
   extremal in-model configuration is the SHALLOW/SPREAD coherent stack (generic
   pairwise-shallow data, τ ≍ U, entries at the (3.2) cap on ≍ R² pairs, coherent
   phases). Re-verified exactly: the repaired certificate attains R²Q_I^{1/2} = X^{3/2}
   at the corner; Lemma-O saturation R·Q_I = qMU′ at R = M unchanged; the full
   depth-stratified analyst composition ((3.2) + CAP + Lemma O) re-sums to the SAME
   X^{3/2} — the analyst gains nothing, γ_pt = 0 at the binding corner, and DT-2 (γ = 0
   uniform) STANDS. Consistency: the bank's own cap-realization witness §80(3b) is a
   shallow (r = 1) witness. Under the repair the binding LP face becomes
   (3.2)-shallow-cap ∧ Lemma-O (both exact banked displays); the §5 minimality argument
   and the unique-relaxation conclusion survive verbatim; W4 remains non-binding (a
   fortiori — the shallow extremal has almost no depth energy), though the quantitative
   (c/R)^{1/2}-slack instance of §6.3 dies with the deep tuning. Grade of DT-1's
   "227 configs, zero mismatches": a formula-agreement sweep, not a feasibility sweep —
   feasibility was checked (and here corrected) at the corner; the value formula TF-LS⁰
   stands on both branches via the repair.

3. **NEW — Theorem DD (direct dent conversion for the pair-ℓ² axis; PROVED, same grade
   and riders as DC; script-certified).** DENT_TOTAL §5.3's currency "(6.6)_η ⟹ γ = η/2
   at the crossover" is a POINTWISE (R ≍ M) statement; composing it with Theorem DC's
   uniform hypothesis class is LOSSY (verified: (G_off^{η/2}) fails at R = M^{1/2}).
   Consuming (6.6)_η DIRECTLY — Σ_{i≠j}|G_ij|² ≪ X^ε M^{1−η}Q_I R, one rider-free
   Cauchy, then the chain of record — gives branch 2 R_I ≪ X^ε M^{3−η}Q_I/V⁴ and the
   ρ-FREE collapse e_off = 1 + μ(3−η−4σ), hence
       **b_direct(σ, η) = max(2, (1 + sup_{μ∈[1/2,1]} μ(3−η−4σ))/(1−σ))**,
   = max(2, (11−5η)/3) at σ = 7/10 for η ≥ 1/5. **Threshold: η₀ = 53/65 EXACTLY**
   ((11−5η)/3 = 30/13 ⟺ η = 53/65) — strictly below the two-step threshold η = 13/15
   (= 2γ₀) by 2/39 of the η-axis. New record after an η-dent = the strip-peak at the
   envelope crossing 20σ² − (43−5η)σ + (3η+15) = 0: σ*(53/65) = 7/10 (value 30/13, tie —
   exact), σ* hits the strip edge 25/32 at η = 1635/1768, beyond which b* = (30−16η)/7;
   b*(1) = 2 = the banked full target. EXACT WITNESS: η = 13/15 — graded a worthless TIE
   in γ-currency — actually moves the dial to **b\* = 9/4 at σ\* = 11/15, c\* = 1/9**.
   Scope structure (verified): the collapse is ρ-free, so the η-threshold 53/65 is
   CONDUCTOR-SCOPE-UNIFORM on κ ≥ 1/4 (no 13/34-style per-κ discount, and no
   large-q-complement sensitivity — the T-degenerate corner is not special for this
   axis). Corrected strategic reading: **for the program's own canonical axis, 53/65
   (≈ 81.5%) of the pair-ℓ² wall must be crossed — not 13/15 (≈ 86.7%); partial (CE)
   fragments should be stated as (6.6)_η and graded by DD, not by DC's γ.**

**DIAL: b\* = 30/13 at σ = 7/10, c\* = 2/15 — UNMOVED.** Theorem DC converts hypothetical
dents; DENT_TOTAL + this adjudication prove no unconditional dent exists in the bank;
Theorem DD sharpens the conversion for the one axis that matters. Nothing here is a dent.

---

## §1. The one question, discharged fail-closed

What would count: a PROVED, unconditional G_off-level input (or any other chain input)
whose conversion through the audited chain yields b < 30/13 at σ = 7/10 on a conductor
scope containing [X^{2/15}, X]. Sweep of the candidates:

- DENT_CONVERSION: conditional by construction (converts hypothetical (G_off^γ)); claims
  no dent; §5 "NOT claimed: any proved dent". ✓ consistent.
- DENT_TOTAL: proves the OPPOSITE of a dent — the bank total is exactly TF-LS⁰
  (2026-07-19 level), γ = 0. Confirmed here (§3 below) with the certificate repaired.
- Ledger §100 (Johnson W2): gap (MJ) open — conditional. §101 (bootstrap): exact
  equivalence, "frontier unchanged". §102 (moat): gap NTM open — conditional; same-b
  sector kill is unconditional but feeds no zero-density exponent by itself. §103: Lean
  repo maintenance. §95–§99: all "dial UNMOVED".
- The two conditional loci flagged inside the strikes (L1 first-dent region; DS_off
  variant) are correctly excluded from the totals and move no dial exponent even if
  granted (DENT_TOTAL §6.2: the small-q region never reaches the binding corner).

No candidate survives. **Answer: NO. The dial does not move today.**

## §2. Theorem DC — re-verification record (ACCEPTED)

Re-proved independently (fresh script, exact fractions, corners injected into an 80×80
(μ,ρ)-grid): the Halász/branch algebra (branch 2 solves to R_I ≪ (MQ_I^{1/2}/V²)^{1/γ});
Lemma U (U ≤ M on covered scope — NOTE: this is CB-20/IF-α re-proved; consistent, zero
new exposure, failure corner ⊆ POL-SAT as banked); the four-corner closed form
b(σ, γ, θ=1) = max(2, 1/γ) on 25 (σ,γ) pairs EXACT (my case analysis: case A (m = ρ)
pushes to corner (iv) by ∂e/∂ρ = 1/(2γ)−1 ≥ 0 and ∂e/∂μ < 0; case B (m = 2μσ) splits
at γ = (1−σ)/(2σ) into corners (ii)/(iii); case C (V² > X) lands on (iii); branch-1
family ≤ 2−2σ exactly as in the audited run). γ = 1/2 endpoint: b = 2 at σ ∈ {3/5,
13/20, 7/10, 3/4, 39/50} ✓. γ = 0: branch-2 becomes a true condition, slack X^{3/20} at
(μ, σ, Q_I) = (1/2, 7/10, V²) ✓ exact. Threshold: γ₀ = 13/30 = 1/b₀ with the window
degeneracy at (7/10, 30/13) and ±1/1000 separation ✓; dial table (8 rows) ✓ exact;
scoped bonus rows (γ = 2/5 → 9/4, γ = 9/20 → 19/9 at κ ≤ 7/3) ✓; mesh window
(1−2γ, 17/60) nonempty for γ > 43/120 < 13/30 ✓. Per-κ: all four κ-edges, both γ₀(θ)
pieces, continuity at 13/34/13/30, θ*-inversion endpoints ✓ EXACT; table formula matches
brute force for ALL γ > 3/14 (8 θ × 5 γ).

**ERRATUM DC-E1 (display-level).** Per-κ table row 2 (1/4 ≤ κ < 2/5): for γ < 3/14 the
sup includes the θ-truncated case-B corner μ = θ/(2σ−1) (unsaturation-capped), which
beats corner (ii): witnesses (θ, γ, true, table) = (21/100, 1/10, 92/15, 6),
(1/4, 1/10, 20/3, 6). All such values are ≥ 30/13 and the affected γ-range is entirely
below every threshold: **no threshold, no dial-table row, and no strategic conclusion
changes.** The monotonicity note in DC §2.5 should read "extremes at the listed corners,
plus the θ-truncated case-B corner for γ < (1−σ)/(2σ)".

Riders: inherited verbatim and re-checked present (L3 CITED-W; POL-SAT scope clause —
the maximization enforces unsaturation and all four corners are unsaturated ✓; PF-0(β)
paragraph; hypothesis-quantifier clause). The conversion adds no exposure. ACCEPTED.

## §3. DENT_TOTAL — re-verification record (headline CONFIRMED; certificate REPAIRED)

Value side re-derived: TF-LS⁰ = min(R²Q_I^{1/2}, R^{3/2}(MQ_I)^{1/2}) (+ M-variants),
crossover R ≍ M; at the corner both branches = X^{3/2}, target X^{5/4}, excess
X^{1/4} = R^{1/2} ✓; Lemma-O saturation identity R·Q_I = qMU′ ⟺ R = M ✓; TKCOMP (6.2)
trivial-grade feed of the ℓ²-branch ✓ (X^{1.1} vs X).

**Finding DT-F1 (the §94 audit the task ordered): the deep-class certificate is
INFEASIBLE against the bank it claims to satisfy.** Chain of exact facts (all banked,
all re-read this session): TKCOMP (3.2) |G_ij| ≪ X^ε[(M/√c_ij)(1+|τ|)^{−1/2} +
√(c_ij(1+|τ|))] with c_ij = q/2^{δ_ij}; Lemma N (deep-at-small-τ pairs are DEAD, not
small); at the T-degenerate corner |τ| ≲ 1, so depth 2^δ ≍ q₁U′ = X^{1/5} gives
c_ij = X^{4/5} and entry ≤ X^ε max(X^{1/10}, X^{2/5}) = X^{2/5+ε} < Q_I^{1/2} = X^{1/2}.
The certificate's magnitude line (c·2^d)^{1/2} (c = quotient modulus q/q₁) reproduces
neither Theorem F(iii)'s per-mode magnitude (q·2^δ)^{1/2} nor (3.2): it is an unverified
identification gluing the completed kernel to the Gram entry — precisely the §94
meta-lesson ("identifications need independent verification even when both sides are
certified"), here caught by the ordered check. Forced-shallow lemma:
√(c_ij(1+|τ|)) = Q_I^{1/2} ⟺ (1+|τ|) = 2^δ·U′; with |τ| ≤ 2U this forces 2^δ ≪ 1.
**Cap-attaining pairs are shallow — the D11 "coherent COLUMN" ports into value-selected
scope as a coherent SHALLOW SPREAD, not a deep stack.**

**Repair DT-R1 (adjudicator's certificate; PROVED in-model, script-certified).** 𝒟*′ :=
R rows, pairwise-generic (tree-spread) data (most pairs at depth O(1)), τ spread at ≍ U,
all ≍ R² shallow pairs at the (3.2) cap ≍ Q_I^{1/2}, coherent phases, unit masses. Then:
value = R²Q_I^{1/2} (= TF-LS⁰ at R ≤ M); row energy = R·Q_I = qMU′ at R = M (Lemma-O
saturation EXACT, now carried by shallow pairs); CAP vacuous at shallow depth; C4
Parseval exact; C6/(3.2) SATURATED not violated; C7/C8 vacuous (generic loci); W4 slack
a fortiori. Analyst counter-sweep: the best depth-stratified composition
Σ_δ min(R², R·Q_I2^{−δ})·cap_{(3.2)}(δ) re-sums to R²Q_I^{1/2} at the corner (shallow
stratum dominates; verified exactly) — **no composition of banked facts beats TF-LS⁰;
γ_pt = 0 at the binding corner; DT-2 (γ = 0 uniform) STANDS.** The binding face is now
(3.2)-shallow-cap ∧ Lemma-O (both exact banked displays); §5's minimality of the
pair-ℓ² axis and the Montgomery guard consequence survive verbatim; the phase-divide
fence (§99) is untouched (𝒟*′ is phase-blind-extremal exactly like 𝒟*).

Downgrades/notes: (i) §6.3's (c/R)^{1/2} W4-slack instance dies with the deep tuning
(the identity itself is arithmetic and survives for hypothetical one-class configs; the
extremal is no longer one of them); (ii) DT-1's "adversary = TF-LS⁰ on all 227, zero
mismatches" is a value-formula agreement sweep — per-config FEASIBILITY was checked only
at the corner, where the deep description fails and the repair holds; the value formula
itself is CONFIRMED on both branches. (iii) The honesty clause ("not claimed realizable
by an actual detector") is the right fence and now fences the repaired object.

## §4. Theorem DD — the direct conversion for the (6.6)_η axis (NEW; PROVED)

**Statement.** For η ∈ (0, 1], assume (6.6)_η: Σ_{i≠j}|G_ij|² ≪ X^ε M^{1−η}Q_I R_I on
every consumed frame (value-selected, covered scope). Then G_off ≪ X^ε
M^{(1−η)/2}Q_I^{1/2}R_I^{3/2} (Cauchy over ≤ R² pairs — rider-free), and the chain of
record yields R_I ≪ X^ε(M²/V² + M^{3−η}Q_I/V⁴), local-to-global with the sharp count:
e_off = max(0,1−m) + μ(3−η) + m − 4μσ = 1 + μ(3−η−4σ) (the m-terms CANCEL — ρ-free),
hence with the γ-free branch-1 family (≤ 2−2σ, unchanged):

    b_direct(σ, η) = max(2, (1 + sup_{μ∈[1/2,1]} μ(3−η−4σ))/(1−σ)),
    = max(2, (11−5η)/3) at σ = 7/10 for η ≥ 1/5.

Endpoint η = 1: b = 2 on the whole strip (the banked (6.6) ⟹ b = 2, reproduced ✓).
**Threshold η₀ = 53/65** (exact); new record for η ∈ (53/65, 1] = strip-peak of
min(b₀, b_direct) at the crossing 20σ² − (43−5η)σ + (3η+15) = 0 (both roots checked;
disc = (142/13)² at η₀ giving σ* = 7/10 exactly). Yield table (exact where rational):

| η | b* (new record) | c* = 1−2/b* | note |
|---|---|---|---|
| ≤ 53/65 | 30/13 | 2/15 | UNMOVED (tie at 53/65) |
| 6/7 | ≈ 2.2613 | ≈ 0.1156 | irrational σ* |
| **13/15** | **9/4** (σ* = 11/15) | **1/9** | the γ-currency's "tie" is a real move |
| 9/10 | ≈ 2.2075 | ≈ 0.0940 | |
| 1635/1768 | 480/221 (σ* = 25/32) | 19/240 | strip-edge onset |
| 19/20 | 74/35 | 2/37 | b* = (30−16η)/7 regime |
| 1 | 2 | 0 | full target |

Scope: ρ-freeness makes the σ = 7/10 value scope-uniform for every θ ≥ 1/5 (κ ≥ 1/4) —
verified on six scopes × four η. Riders: exactly the DC/chain set (L3, POL-SAT covered
scope, PF-0(β), quantifier-uniform hypothesis), nothing new. Relation to DC: DC remains
the correct converter for hypotheses ARRIVING in the R^{2−γ} normalization; DD is the
correct converter for the axis DENT_TOTAL proved unique. The two-step composition
(6.6)_η → (G_off^{η/2}) → DC discards the M-dependence off the crossover and overprices
the wall by 2/39 of the η-axis (proved lossy: (G_off^{η/2}) fails at R = M^{1/2}).

**Grading caveat (canon discipline): DD is adjudicator-derived this session; by the same
standard applied to the strikes it is PENDING-AUDIT until an independent re-verification
lands** (the 41/41 script covers the branch algebra, the ρ-free collapse against an
80×80 grid at 35 (σ,η) points + 6 scopes, both endpoint reproductions, the threshold and
crossing identities, and the exact η = 13/15 witness).

## §5. The next-strike list (ranked by provability × dial-yield)

1. **(6.6)_η, consumed via Theorem DD — the only axis where partial credit converts.**
   The unique rider-free single relaxation (DENT_TOTAL §5.3, confirmed under the repair);
   IS the (CE)-fragment axis (CRUX §6.1/6.2 identification, re-read). Dial iff
   η > 53/65; scope-uniform (no per-κ discount); exact yields per the §4 table. ACTION:
   state all future (CE)/mass-accounting partial results as (6.6)_η and grade by DD.
2. **Full (CE) + R1 + R2 + R3 (wiring of record, §97)** — η = 1, b = 2, c* = 0. Highest
   yield, hardest; no partial credit below η = 53/65, so intermediate outputs should be
   milestoned as η-fragments (target 1: any η > 53/65; target 2: η = 13/15 for the clean
   9/4; target 3: η = 1).
3. **L1 = (P′_tw-exc) + (P′_tw-cusp) (MASTER_CHAIN §3.2)** — template-complete on R1's
   proved skeleton: the HIGHEST-provability open item. Dial-yield ZERO (DENT_TOTAL §6.2:
   small-q only, never the binding corner — consistent with §3's repair: the corner is
   shallow-dominated and L1 is a deep/cusp-side tool). Value: first unconditional
   sub-TF-LS⁰ region + mandatory small-q re-total on landing.
4. **KM → LPP_β (Side B)** — the only phase-sensitive axis (Lemma HJ fence); provability
   low (KM open, no template); ceiling unknown but it is the ONLY route past the
   phase-blind LP fence that §3's repair re-confirmed. Keep as the designated
   novelty-window target, not a scheduled strike.
5. **POL-SAT interior** — not a dent axis; gates the FAMILY statement at every γ/η
   (κ < 1/4 is chain-empty at any dent size; the floor conductors sit in the saturated
   band, SCOPE_REGIMES §2.1). An enabler multiplying every item above; unchanged
   priority.
6. **Large-q complement device** — would lower DC's γ₀ from 13/30 toward 13/34 for
   generic R^{2−γ} dents; MOOT for the DD axis (scope-uniform). Deprioritized
   accordingly; keep flagged, not scheduled.

## §6. Fail-closed inventory

PROVED this file: the γ₀ = 13/30 re-derivation (window algebra + degeneracy + ±1/1000
separation); the four-corner case analysis behind b = max(2, 1/γ); DC-E1 (erratum
witnesses, exact); DT-F1 (deep-class infeasibility at the corner against banked (3.2) +
Lemma N; forced-shallow lemma); DT-R1 (repaired certificate: feasibility, value,
Lemma-O saturation, analyst counter-sweep — γ = 0 at the binding corner); Theorem DD
(statement, ρ-free collapse, threshold 53/65, crossing quadratic, σ*(53/65) = 7/10,
strip-edge η = 1635/1768, b*(1) = 2, the 13/15 ⟹ 9/4 witness, scope-uniformity, and
the lossiness of the two-step composition). CITED (grades unchanged): TKCOMP Theorem F,
(3.1)–(3.2), Lemma N, (4.1), Lemma O, (6.1)–(6.3), (7.1)–(7.2); §82(4)/(5); §86(4)–(6);
CB-20/TP-1; MASTER_CHAIN §1 (b₀, λ₀, mesh, b_partial small-q-only), §3.2 (L1);
CRUX_SYNTHESIS §6/§9; SCOPE_REGIMES §1–§2; canon envelope pieces. REFUTED: the 𝒟*
deep-class specification (as a bank-feasible object at the corner; the value it
certifies is UNAFFECTED — carried by 𝒟*′). NOT claimed: any unconditional dent; any
change to POL-SAT, L1, R2/KN, LPP/KM, census (4.3); any realizability of 𝒟*′ by an
actual detector; any statement in the saturated interior or at general U. Ledger items
owed on acceptance: (a) record γ = 0 with 𝒟*′ (shallow) as certificate + DT-F1 erratum;
(b) bank Theorem DD with the 53/65 threshold and the η-milestones; (c) DC-E1 erratum
note; (d) re-point the (CE)-strike grading currency at η/DD.

Scripts: `FABLE_DENT_VERDICT_check.py` (vault; = scratchpad `dent_verdict_check.py`),
41/41 PASS; strike scripts re-run this session, ALL PASS (101/101 and 227-config sweep).

**DIAL: b\* = 30/13 at σ = 7/10, c\* = 2/15 — UNMOVED. NO PUBLISHING — vault only.
This verdict: ADJUDICATED; Theorem DD: PENDING-AUDIT (canon discipline).**
