# FABLE_REFOLD_VERDICT — adjudication of refold-prep (F_n(η) probe + C1/C3/C4/C5)

(2026-07-21, adjudicating session b3ba2db7, executing the fail-closed adjudication of
the §95 refold-prep workflow. Inputs read IN FULL this session: MATH_NOTES §95 (+ §§77,
88, 90, 92 census history), FABLE_CENSUS_VERDICT.md, FABLE_CENSUS_CAVEAT.md,
FABLE_FN_PROBE.md, FABLE_REFOLD_C1.md, FABLE_REFOLD_C3.md, FABLE_REFOLD_C4.md,
FABLE_REFOLD_C5.md; at section level: FABLE_CENSUS_R1 §§4, 5 / R2 §§4–6 / R3
(structure), FABLE_S21_VERDICT §§6–8, FABLE_S21_A1 §3, FABLE_REENG_S2_ROUTES §§0–1.3
(swap-site lines read at source). Independent machine verification this session:
scratchpad/refold_verdict_check.py — 87/87 asserts PASS, exact integers/Fractions,
including a SIXTH from-scratch implementation of the Fermat-block enumeration
(byte-agrees with the five of record) and a from-scratch S₁₅₃₆ order scan, plus an
independent grep reproduction of C4's swap-site closure. Consolidation rule,
fail-closed: an item is ACCEPTED only if (a) its load-bearing displays re-verify
exactly on independent implementation, (b) its constants agree with every sibling
deliverable and with R1/R2/R3/VERDICT, and (c) its scope labels obey CAVEAT
discipline (density BOUND, not d̄ = 0). Workspace READ-ONLY except this file +
scratchpad; no banked file and no deliverable edited. NO PUBLISHING — vault only.)

## §0. VERDICT UP FRONT

**ALL FIVE DELIVERABLES ACCEPTED at their stated grades — zero mathematical
discrepancies found by independent re-verification.** Consequences, fail-closed:

1. **Work-list items C1, C3, C4, C5 of VERDICT §5 are EXECUTED and pass
   adjudication** (item table §1). The F_n(η) probe (VERDICT §5.7's probe-first
   step) is EXECUTED and its route recommendation is ADOPTED (§2.3).
2. **ROUTE DECISION (the §5.7 scope decision, now taken): (4.3)-ATTEMPT, run in
   PARALLEL; the refold text itself keeps the fail-closed density-bound conclusion
   (option (b)) NOW.** The probe's falsification trigger is not pulled: the
   η-envelope collapses superpolynomially with measured exponent κ ≈ 4–6 and
   growing, against the κ > 0 that CAVEAT §2.2 closure needs. C5's EXPLICIT
   DENSITY BOUND labeling STANDS unless and until (4.3) actually closes; the
   attempt's spec is probe §5 items 1–6 (real obligations: the covering price
   cc(k) and uniformity-in-n). Nothing in the refold depends on the attempt's
   outcome — the parallel launch costs the refold nothing.
3. **THE REFOLD IS NOT YET EXECUTABLE. Exactly two gates remain** (S21_VERDICT §7
   conditions (iii) and (iv)): **S2-2's separate full audit** and **A1's
   re-adjudication to high confidence (or supersession sign-off)**. Everything
   else on the §95 nine-item list is either done (items 1–4, probe, scope
   decision), fold-execution content with final text already staged (prose
   amendments §7.1–7.5), or canon-maintenance hygiene (blocks 4.A–4.I — of which
   **4.I is overdue NOW independently of the refold**). Blocker analysis: §5.
4. **Cross-checks all pass** (§2): C1's corrected constants ≡ C5's consumer inputs
   (exact match, including both files' handling of the 0.027325 display note);
   C4's partition is the A1 §3.2 ρ₀-split everywhere (grep independently
   reproduced: the literal refuted range claim survives only at its origin,
   FABLE_REENG_S2_ROUTES.md:98, with C4's amendment text (S1)–(S4) staged);
   probe ⟹ scope handled per item 2.
5. **Six display/wording notes consolidated for the canon pass (§4) — none moves
   a grade.** DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED by every
   deliverable and by this adjudication.

---

## §1. Item-by-item adjudication

| item | deliverable | stated grade | independent checks this session (§3) | verdict |
|---|---|---|---|---|
| probe | FABLE_FN_PROBE.md | PROVED-numerics (exact rows) / MC / ROUTE (assembly) | envelope prices 1/15, 1/255, 1/65535 = 1/(F₀···F_k) with ∏F_i = 2^{2^{k+1}}−1 exact; rung-5 min = (3/64)·boost = 25204761/2²⁸ = 0.09389505; envelope exponents 3.91/4.00/5.33 recomputed; forced price (1/255)·0.53; decay endpoints 3.07·10⁻⁶ / 1.73·10⁻³ / 5.30·10⁻²; sliver 1/65535 = 1.526·10⁻⁵ | **ACCEPTED** |
| C1 | FABLE_REFOLD_C1.md | PROVED / NUMERICAL-exact | c_F = 16/25; 625/64 = 9.765625; δ(0.2) = 1/64; display sum 1093/40000 = 0.027325, leak ratio 1.7485; E[λ₃²] = 33/32 ⟹ centering 1/64 via Jensen (marginal identity legitimate); 17/60, 17/25, 625/289; κ_ε ≤ 0.40877 (up-round verified); pair 45/64→15/32; 6C₂ = 3.9610, 8196-cite valid, 12296 < 13000 | **ACCEPTED** (2 wording notes, §4.1–4.2) |
| C3 | FABLE_REFOLD_C3.md | (i)–(iii) PROVED (c_j NUMERICAL), (iv) NUMERICAL, (v) PROVED bookkeeping on CITED-W | ledger 176380+5760 = 182140 < 184320 = 120·1536; margins 2180/7940/14472; dark 5760; Σ_{s≥3}s²2⁻ˢ = 9/2; Σ_{j=54}^{168}(168−j)³ = 6555² = 42,968,025; S₁₅₃₆ orders re-derived from scratch (D_S = 384, Σ1/d_p = 563/384); floors 6.78·10⁻⁶/1.756·10⁻⁵; stratum floor 371/384 → 13/384 → 0.0877; (30/13)(13/15) = 2 | **ACCEPTED** |
| C4 | FABLE_REFOLD_C4.md | mechanism PROVED (Lean-checked); theorem CONDITIONAL on (DH-pow), PROVED-MOD-LISTED-DEBTS | Range-U margin 2 − b₀(13/15−δ−c) = (30/13)(δ+c) (200 exact random instances); Range-H (3c+c²)/2 (200 instances); 2/15-split boundary savings 2^{−(1−σ)30/13} = Θ(1) via 𝓛/A = log 2; overlap ρ₀ < ϑ_j+ϑ_s−2/15 on the tower; seams 30/13 at 7/10, 15/7 at 4/5; FB-2 absorption 1−σ ≥ 7/32 > 1/5; A1 slip 19/55 confirmed; grep-closure independently reproduced (§2.2) | **ACCEPTED** |
| C5 | FABLE_REFOLD_C5.md | PROVED-route skeleton; tail NUMERICAL-hybrid; CONDITIONAL on C1/C3 for C_var^{(ε)} | 625/64 exact; all four δ_total rows re-summed (three round UP, τ = 0.8 row sums 0.027325 above record — the display note verified); break-even 0.0720 ⟺ K ≤ 1.2055, 0.0274-fallback shift 1.7·10⁻⁴; 112/1875 closed form; sup 8.93294, floor 0.126057, mass 0.110432 (11.0% safe); Cor C ×315/64 = [4.1068, 5.7665]; fixed-pool floor 1.526·10⁻⁵ | **ACCEPTED** |

Additionally, this session's own SIXTH from-scratch Fermat-block enumeration
(65535 × 256 cells, per-prime residue comparison — an implementation independent of
all five prior code paths): min survivors 16, UNIQUE argmin = the fingerprint class,
histogram head (16,1),(31,16),(32,240), total survivors 8,388,608 ⟺ E_c[𝒥] = 1
exact, min 𝒥 = 65535/524288. Byte-agreement across six implementations in five
sessions. The census recount is as hard as this workspace can certify a finite fact.

## §2. The three tasked cross-checks

### 2.1 C1's corrected constants ≡ C5's consumer inputs — MATCH, exact

Row-by-row: τ = 0.8, ε = 0.2 (C5) ≡ ε_V (C3) ≡ census-ε (C1 symbol table);
c_F = (1−ε)τ = 16/25 = 0.64; δ_total ≤ 0.0273 of record; V_out ≤ 1/1600 verbatim;
δ(0.2) = 1/64 exact; prefactor 4/c_F² = 625/64 = 9.765625 (both display 9.766,
up-round); mass form ≥ 11.0% at 0.8Ā_ε²; min 𝒥 = 65535/524288; ratio 315/64;
break-even K ≤ 1.205 (C1 row 26) vs 1.2055 (C5 §4.4, the sharper value; R1 prints
1.205) — consistent. C1's hand-off (§5: "C5 must consume R1 §4.4 VERBATIM ... and
label its output an explicit positive density BOUND") is exactly what C5 executed.
Both files flag the SAME τ = 0.8 display note; **C5 §4.2's treatment is of record**
(record 0.0273 reflects the unrounded stage-3b thin mass; strict display-derived
fallback 0.0274 moves break-even by 1.7·10⁻⁴ only). The symbol-collision guards
(C1 §1 table; C3 ε_V; C5 §1 ε vs ε_g; C4 §1 ledger) are mutually consistent — four
files, one convention, no conflation found.

One consistency finding worth recording (not a defect): C1/C3 do NOT produce a
numeric C_var^{(ε)} — correctly. Unconditionally the sieve stream is the Θ(Ā_ε⁴x)
wall (C3 §3.5); Var*_ε = o(Ā_ε⁴x) is exactly the (DH-pow)-conditional output of
C4 + P2-1. C5's symbolic C_var^{(ε)} (§3.6, "no numeric branch value asserted") is
therefore the only honest installation, and the three files agree on where the
constant lives. The chain of record composes as C4 §5 displays it.

### 2.2 C4's partition = the A1 §3.2 ρ₀-split, EVERYWHERE — CONFIRMED

- Source confirmed: FABLE_S21_A1 §3.2 (read at source) mandates precisely what C4
  executed — ρ₀-split as partition of record, margins stated, boundary refutation
  displayed, buffered variant not adopted. C4 §2's (P-ρ₀) box carries the sharper
  Lean-checked margins ((15/13)(δ+c), (3c+c²)/2) with A1's coarser record forms
  ((30/13)δ, 2c−τ) correctly attributed (C4 §8 reconciles the difference: A1 drops
  ϑ_s ≥ c; both true).
- Independent grep this session over the workspace *.md for the literal refuted
  range claim: it survives ONLY at FABLE_REENG_S2_ROUTES.md:98 (the origin —
  swap text (S1) staged). FABLE_REENG_VERDICT.md:82 contains the TRUE overlap
  inequality (ϑ_i < ρ₀ < ϑ_j + ϑ_s − 2/15) — conformal, no swap needed, exactly
  as C4 §6 dispositions it. FABLE_S21_A1:194–202 states the refutation itself.
  All four claimed swap-site line ranges (98–106, 113–115, 121–124 + §0 box
  25–26, 138–140) read at source this session and confirmed to contain what C4
  says they contain.
- Sibling conformance: C1 §5, C3 §5, C5 §7 each reference the ρ₀-split mandate and
  none uses the 2/15-split in any load-bearing display. C3's ζ-slice absorption
  display (b₀(1−ε) = 2 − (30/13)(ρ₀+δ) < 2) is the i = 0 instance of Range U —
  consistent with (P-ρ₀), margins independently verified.

### 2.3 Probe ⟹ scope decision — RECOMMENDATION ADOPTED; C5's labeling STANDS

The tasked determination: the probe recommends (4.3)-ATTEMPT, so a (4.3) attempt
gets specified — and C5's density-bound labeling stands meanwhile (the two are not
in tension; probe §7 and CAVEAT §4.2 discipline coincide on this). Adjudication
points, fail-closed:

- **The trigger question.** VERDICT §5.7's falsification trigger ("sup_n F_n(η)
  visibly fails to vanish as η → 0") is an ENVELOPE statement — CAVEAT §2.1's
  uniform form. The probe measured that envelope exactly (1/15, 1/255, 1/65535,
  0, …) and it visibly vanishes, superpolynomially. NOT PULLED.
- **The reframing is legitimate, not a moved goalpost.** The naive "decay at fixed
  η" binary is unattainable for ANY mean-1 census with divisor families — the
  fingerprint family pins F_∞(2⁻²) ≥ (1/255)·P(𝒥 < ¼ | 255|c) ≈ 2.1·10⁻³, and the
  measured stabilization sits exactly there. CAVEAT §3.5 itself specifies the
  deliverable as "a direct numerical test of §2.1's uniform form"; the probe
  answered the tasked binary honestly (STABILIZE-AT-THE-FORCED-PRICE; grow
  observed in zero level×η cells; decay exactly where the route predicts) and
  then answered the operative criterion. Verified: CAVEAT §2.2's closure lemma
  consumes uniform-envelope + V_n → 0, and ANY fixed κ > 0 suffices
  (c_n = V_n^{1/2−ε} diagonalization) — measured κ ≈ 4–6 with growing exponent
  leaves ×4 margin over the minimum viable κ ≈ 1.
- **Fail-closed caveats carried verbatim:** probed range is shallow (no
  stratum-3+ killer pool MC'd; first is p = 97); cc(k) — the covering-system
  price of joint partial covers — is ENTIRELY unprobed and is, with
  uniformity-in-n (probe §5 items 2 and 4), the attempt's real proof obligation;
  numerics can never promote §3.3's assembly past ROUTE. No grade moves.
- **Decision as adjudicated:** refold text = option (b), the density-bound
  restatement (C5-1 is the ready-made restated conclusion); (4.3)-attempt
  authorized as a parallel workstream on probe §5's six-item list. If the attempt
  closes, the upgrade to d̄ = 0 lands by amendment through SOL2 (4.2); until then
  every consumer keeps the BOUND label.

## §3. Independent verification log (refold_verdict_check.py — 87/87 PASS, exact)

Highlights (all exact integer/Fraction unless noted): headline block
(65535/524288 = 65535/2¹⁹; 315/64; boost = 65535/32768; decimal expansion to 19
digits); probe block (octave prices = Fermat products, ∏_{i≤k}F_i = 2^{2^{k+1}}−1
for k ≤ 3; rung-5 min fraction; envelope exponents; forced price; four decay
endpoints); C1 block (c_F, 625/64, 1/64, 1093/40000, ratio 1.7485, E[λ₃] = 1 and
E[λ₃²] = 33/32 ⟹ 1/64, grid constants 17/60 | 17/25 | 625/289 | κ_ε up-round,
{3,5} pair, 6C₂ = 3.9610 with the 8196-cite validity condition and 12296 < 13000);
C3 block (ledger integers, margins, dark capacity, Σs²2⁻ˢ identities, 6555²
level-mass identity, from-scratch S₁₅₃₆ order scan, 563/384, both floors, stratum
floor chain 371/384 | 13/384 | 0.0877); C4 block (both margin identities at 200
exact random (δ, c) instances each, the Θ(1) boundary refutation via 𝓛/A = log 2,
overlap inequality at 100 instances, seams, FB-2 absorption threshold, 19/55);
C5 block (all four δ_total rows with directions, break-even pair
(0.0720, K ≤ 1.2055) and the 1.7·10⁻⁴ fallback shift, 112/1875 closed form,
sup/floor/mass chain 8.93294 → 0.126057 → 0.110432, fat/leak 8.07-exact vs
8.03-display reconciliation, Cor C shift); sixth Fermat-block enumeration
(min 16 unique at fingerprint, head (16,1),(31,16),(32,240), total 8,388,608,
min 𝒥 reproduced). Two intermediate assert failures during development were
tolerance slips in MY reference values (e₂ = 3.997 printed "4.00"; κ_ε up-round),
not deliverable discrepancies — both resolved as stated. Zero discrepancies in
any deliverable.

## §4. Display/wording notes — consolidated for the canon pass (NO grade changes)

1. **δ_total display note (C5 §4.2, of record):** the τ = 0.8 row's displayed
   components sum to 0.027325 > 0.0273; record stays 0.0273 (unrounded stage-3b
   thin mass); strict display-derived consumers may cite 0.0274 (break-even moves
   1.7·10⁻⁴, direction-stable). Same class as VERDICT §2.3.
2. **C1 wording notes (this adjudication, new):** C1 §6's parenthetical
   "δ_total = 0.027325 (≤ 0.0273 of record)" must be read as "(vs record
   0.0273)" — as printed it is arithmetically ambiguous; and C1 §3 row 25 prints
   "0.1261 − 1/64 = 0.110431", mixing the display floor with the exact one (exact:
   0.126057 − 0.015625 = 0.110432; display arithmetic would give 0.110475). Both
   are label slips on correct underlying values; C5 §4.3's hygiene note covers the
   0.1261 side (11.0% safe both ways).
3. **Fat/leak margin appears as 8.0 (R1/VERDICT), 8.03 (C5), 8.07 (C1):** all
   true under their stated conventions (exact floor 0.126057 against exact leak
   1/64 = 8.068; against display leak 0.0157 = 8.029). Record keeps "≥ 8.0".
4. **B1 §6 assembly note (C1 §2.11, new, of record):** cite the intermediate as
   ≤ 8196·Σ₂ (the printed "(8192+3)·Σ₂" under-rounds since 6C₂ = 3.9610 > 3 at
   realistic Σ₁/Σ₂); the assembled 1.3·10⁴·Σ₂ total absorbs it; no consumer of
   the intermediate found.
5. **A1 §3.1 edge-margin erratum (C4 §8):** "39/55 ≈ 0.71" → 19/55 ≈ 0.345
   (still positive; moot for the write-out, which uses Jutila MS at the edge).
6. **R2 §4 Step 3 display note** (VERDICT §2.3, carried by C3 §4(c)): printed
   6.8·10⁻⁶ is the bare 384⁻²; the boosted formula gives 1.756·10⁻⁵ — both true
   floors, sharper one now citable.

## §5. The §95 work-list — blockers vs post-refold hygiene (the tasked assessment)

| # | item (VERDICT §5) | status | blocks the refold? |
|---|---|---|---|
| 1 | C1 constants re-run | **DONE, ACCEPTED** | — |
| 2 | C3 cell-census write-out | **DONE, ACCEPTED** | — |
| 3 | C4 W-GEN-STRAT + partition repair | **DONE, ACCEPTED** | — |
| 4 | C5 consumer constants, density-bound label | **DONE, ACCEPTED** | — |
| 7a | F_n(η) probe (probe-first step) | **DONE, ACCEPTED** | — |
| 7 | scope decision (4.3)-vs-density-bound | **DECIDED (§2.3):** (b) refold text now + (a) attempt in parallel | — |
| 5 | S2-2 separate full audit | **OPEN** | **YES** — S21_VERDICT §7(iii); the fold bar demands it. A2 checked scoping/displays only; S2-2's role is motivational but the audit is a stated fold condition. On fold, add the "on the full tower" qualifier (§7.4). |
| 6 | A1 re-adjudication at HIGH confidence | **OPEN** | **YES** — §7(iv). Supersession evidence is now assembled (C1 §2.9's grid-shape-free display strengthens the C2-rotation leg; C4 re-inventories the inherited debts with Lean-checked margins; C3 re-consumes the sub-grid-monotonicity battery), so this is a bounded, evidence-rich single adjudication consuming the four write-outs — but it has NOT been executed; fail-closed, it remains a gate. |
| 8 | prose amendments §7.1–7.5 | §7.1 + §7.2 EXECUTED inside C4; §7.3/§7.4 final text staged in S21_VERDICT §7; §7.5 = block 4.H ready | NO as separate work — they are fold-EXECUTION content, applied on fold by construction. |
| 9 | canon blocks 4.A–4.I application | OPEN (repair agents read-only) | NO — the refold write-outs quote the corrected displays verbatim, so the annotations are hygiene. **EXCEPTION: 4.I is mandatory NOW independent of the refold** (S21_VERDICT §7.6 — §70's entry must carry the consumer caveat; overdue since 2026-07-20). 4.F/4.G record already-closed facts and can land any time. The same canon pass must apply C4's (S1)–(S4) and §4's notes above. |

**Net: refoldReady = NO. The two blocking gates are S2-2's audit and A1's
re-adjudication; after those, the refold itself is drafting** — its conclusion
display is ready (C5-1), its cell theorem is C3, its W-GEN instrument is C4, its
constants are C1, and its amendments are staged. Chain of record the refold will
carry (C4 §5, verified composable this session):

    (DH-pow) ⟹ (W_c) on 𝒯_ε(c) ∀ fixed c > 0   [C4, Theorem W-GEN-STRAT]
             ⟹ Var*_ε = o(Ā_ε⁴x)               [P2-1 + C3 budgets + C1 constants]
             ⟹ d̄(E9 | odd) ≤ 9.766·C_var^{(ε)} + 0.0273 → ≤ 0.0273 + o(1)
                                                [C5-1; fixed pool S = {odd p ≤ 3000}]
    — an EXPLICIT DENSITY BOUND; d̄(E9) = 0 additionally requires the OPEN
    growing-pool lower-tail census (4.3) [CAVEAT §4.2; attempt in flight per §2.3].

## §6. Grades and residual flags

- Five deliverables: ACCEPTED at their own stated grades (no upgrades, no
  downgrades). Their PENDING-AUDIT labels may be lifted to ADJUDICATED
  (this file) at the next canon pass; per read-only discipline nothing was
  edited here.
- This adjudication's verification: PROVED-numerics depth (87 exact asserts; a
  sixth independent Fermat implementation; independent grep-closure; four
  swap-site line reads; A1 §3.2 source read).
- Residual flags carried, not new: R1 §4.2's ±11% G-coupling (NUMERICAL-hybrid
  tail grade), FB-2 listed debts + G5 wedge, P5b/E7 (E7 = GAP, carried), Chen
  Prop 3.1 CITED, SW-via-S* chain-wide, (REQ″_ε)/(W_c)/(DH-pow) open as ever,
  criterion (4.3) OPEN.
- **BOTTOM LINE: refold-prep is COMPLETE on the mathematical side — five
  deliverables accepted, constants coherent across all five, partition repair of
  record installed, scope decision taken ((4.3)-attempt parallel; density-bound
  refold text). The RED-ε refold awaits exactly two adjudication gates (S2-2
  audit; A1 re-adjudication) plus the canon-maintenance pass (4.I overdue now).
  Nothing found this session moves any grade, any constant of record, or the
  dial.**

DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED. NO PUBLISHING — vault only.
This file is PENDING-AUDIT (canon discipline).
