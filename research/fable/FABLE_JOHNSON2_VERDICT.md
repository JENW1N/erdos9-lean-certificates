# FABLE_JOHNSON2_VERDICT — §100 (Johnson Window 2) audits ADJUDICATED: both ACCEPTED; **(MJ) ADOPTED AS THE JOHNSON FRONTIER TARGET OF RECORD, superseding (JD-HL)**; theorem of record is TRIPLE-conditional (3.2) + (QF) + (MJ) ⟹ density zero; §97's mandatory recentering DISCHARGED; nine bank entries (CB-26..34); nothing closes; dial UNMOVED

(2026-07-21, session b3ba2db7, fail-closed adjudication of the two §100 audits.
Inputs read IN FULL this session: MATH_NOTES §100 (object under audit), §90(A),
§94 (meta-lesson), §97 (CB-10..14 + the mandatory (JD)→(JD-HL) recentering),
FABLE_JOHNSON_ROUTE.md, FABLE_CREATIVE_VERDICT.md, FABLE_JOHNSON2_ANALYTIC.md,
FABLE_JOHNSON2_SPECTRAL.md. Both audit certificates RE-RUN by the adjudicator
this session, both clean: FABLE_JOHNSON2_ANALYTIC_check.py (ALL CHECKS PASS)
and FABLE_JOHNSON2_SPECTRAL_check.py (36/36, exit 0). On top, the adjudicator
re-verified the load-bearing displays INDEPENDENTLY — fresh code, fresh scales,
independent derivations, not re-runs: `FABLE_JOHNSON2_VERDICT_check.py` (vault
copy; scratchpad original `johnson2_adjudicator.py`; every check passes).
Grades: PROVED / CITED / CONDITIONAL / GAP / REFUTED. Nothing enters the bank
below that was not re-proved by its audit AND re-checked here. NO PUBLISHING —
vault only.)

## §0. HEADLINE

**Both Window-2 audits are ACCEPTED with zero grade changes. The adjudicator
independently re-verified the DMR uniformity-window arithmetic (exact
constraint η₀ < 1/4 confirmed symbolically and by flip-point bisection), the
1/2048 census constant (two independent routes) together with the cross-window
identity 1/2048 = (1/8)²·Var(μ₃), E[μ₃²] = 33/32 = Window 1's endangering
Hardy–Littlewood average, and the UP/DOWN spectral conventions (polynomial
identity + both operator builds at a fresh scale — no discrepancy is possible).
Consequence adjudicated: (MJ) SUPERSEDES (JD-HL) as the Johnson second front's
target of record. The theorem of record is (3.2) + (QF) + (MJ) ⟹ density zero
— TRIPLE-conditional: the spectral audit's finding that bare (3.2) cannot fund
the quantile race (CB-22) is ENDORSED, so (QF) is a mandatory third displayed
hypothesis. §97's mandatory (JD)→(JD-HL) recentering is DISCHARGED — Window 2
implemented it independently and the 33/32 ⟺ 1/2048 identity certifies it
removes exactly the variance that endangered (JD). Nine bank entries
(CB-26..34). NOTHING CLOSES: (MJ), (3.2), (QF) all open; the front remains
disjoint from the critical path. DIAL UNMOVED.**

---

## §1. ADJUDICATOR'S INDEPENDENT RE-VERIFICATIONS (the tasked displays)

### 1.1 DMR uniformity-window arithmetic — CONFIRMED, exact constraint η₀ < 1/4

Re-derived from DMR Theorem 1's base-2 form with fresh symbolic code (sympy)
and fresh numerics (bisection, not the audit's fixed grid):

- Gaussian exponent −(K − d/2)²/(2·s₂·d) = −2Δ²/d exactly (s₂ = 1/4) —
  symbolic identity.
- Floor at the window edge |Δ| = L_m = √(η₀ m ln m):
  lim ln(floor)/ln m = −2η₀ exactly (nat-log convention) — the task-spec's
  "×2/log 2" guess is WRONG, as the analytic audit found; DMR's denominator
  2s₂log₂x = d/2 is already in digit units and no ln 2 enters.
- Relative slice error exponent: lim = −(1/2 − 2η₀) + ε exactly (symbolic).
- Empirical flip of the shrink/grow direction between d = 10⁷ and 10¹⁰ at
  ε = 0.01: **0.2450** (nat log; predicted 1/4 − ε/2 = 0.245) and **0.1698**
  (log₂ convention; predicted (1/4 − ε/2)·ln 2 = 0.16982). Both audits'
  numbers reproduced independently; η₀ ≤ 0.17 safe under either convention
  since 0.17 < (ln 2)/4 = 0.17329 < 1/4.
- Window (0, 1/4) nonempty against the Chernoff side (needs only η₀ > 0);
  mesh L_m = o(H_m) re-checked (V.b).

**The analytic audit's §2 is CONFIRMED in full**: exact constraint η₀ < 1/4
(natural log; (ln 2)/4 under log₂), slice-mean error m^{−(1/2−2η₀)+ε}. Spot
arithmetic of their check-B anchor (ln r = −1.6578 at d = 10⁸, η₀ = 0.2,
ε = 0.01) verified by hand.

### 1.2 Prop 6.1's 1/2048 — CONFIRMED BY TWO INDEPENDENT ROUTES, plus the cross-identity

- **Census route** (parity enumeration, exact Fractions): P(2^a+2^b mod 3) =
  (1/2, 1/4, 1/4); prime weight 3/2 on classes {1,2}; μ₃ = (3/4, 9/8, 9/8),
  mean exactly 1; Γ₃ = μ₃/8, mean 1/8; avg(Γ₃ − 1/8)² = **1/2048 exact**.
- **Euler route** (independent formalization the audits did not run): the
  twin-type p = 3 factor (1 − ν/p)/(1 − 1/p)², ν = 1 or 2, gives 3/2 (3|h)
  and 3/4 (3∤h); P(3|h) = 3/8 by exhaustive enumeration of the 16 sign
  patterns of h = 2^a+2^b−2^{a′}−2^{b′}; family average = (3/2)(3/8) +
  (3/4)(5/8) = **33/32**, and this equals Window 1's quoted form
  (3/4)(2·3/8 + 5/8).
- **Cross-identity**: E[μ₃²] (census route) = 33/32 = HL family average
  (Euler route); Var(μ₃) = 1/32; (1/8)²·(1/32) = 1/2048. The number that
  ENDANGERED (JD) (Window 1 §7.3) and the L²-mass of the W-tricked model's
  mod-3 defect (Window 2 Prop 6.1) are one number, verified through two
  disjoint derivations. **The spectral audit's headline reconciliation datum
  is real**, and it is the decisive evidence for §4 below.

### 1.3 Bonus: single-prime variance closed form (adjudicator's own reduction)

Var(μ_ℓ) = (ℓS − 1)/(ℓ − 1)² exactly, where S = Σ_n P_ℓ(n)² is the collision
probability of two independent copies of 2^a + 2^b on the period-t orbit
(two-line proof from E[(1−P)²]; verified exactly at ℓ = 3, 5, 7, 11, 13, and
1/32 at ℓ = 3 reconciles §1.2). This reduces the window's general-ℓ bound
Var(μ_ℓ) ≤ 1/(ℓ·ord_ℓ(2)) to an additive-energy statement for the 2-power
subgroup — recorded as the natural attack surface for the unproved general-ℓ
inequality (§5, CB-33 fence).

---

## §2. ITEM-BY-ITEM ADJUDICATION

### 2.1 FABLE_JOHNSON2_ANALYTIC.md — ACCEPT (all grades sustained)

- **Item 1 (DMR citation): CITED — sustained.** Paper pinned (Compositio
  Math. 145 (2009) 271–292, DOI 10.1112/S0010437X08003898); Theorem 1 quoted
  verbatim through Harman JIS 15 (2012) Art. 12.2.2, shape-confirmed by the
  authors' own Zeckendorf analogue (arXiv 2109.04068 Thm 1.2, "uniformly for
  all integers k ≥ 0", additive bracket error). Base-2 specialization exact
  term for term; congruence condition vacuous at b = 2. Primary PDF paywalled
  ⟹ CITED is the correct cap. The §1.4 SCOPE CAVEAT (DMR 2009 contains no
  mod-W conditioning) is ENDORSED and becomes rider (F-DMR) of the frontier
  statement (§6).
- **Item 2 (uniformity window): PROVED — sustained** and independently
  re-derived (§1.1). Block differencing with no main-term cancellation
  (differenced main term = (1/2)(1+o(1))) accepted; the FOUR-endpoint fibre
  differencing requirement is a repairable presentation flag, carried (§6).
- **Items 3.1/3.2 (Lemmas 9.1/10.1): CONDITIONAL — sustained.** The audit's
  normalization analysis is exactly right: E|g|² ≪ m is Chebyshev-provable iff
  g = m·(f − β_W) (single-site normalization), which the digest's other
  exponents force; the T_m-level reading would make Lemma 9.1 ≈ (MJ) itself.
  Manuscript sighting owed; the coincidence-class wiring of the diagonal
  (a = a′, b ≠ b′ classes) likewise owed. These two CONDITIONALs are the
  riders (F-NORM) and (F-DIAG) of §6.
- **Item 3.3 (terminal band): PROVED — sustained** (arithmetic exact; envelope
  matches banked (3.13); 3/4 sharp; inherits (F-NORM) for the E|g|² input).
- **Item 3.4 (Lemma 1.2): PROVED — sustained**, in the all-d form; the
  all-d-vs-limsup interface note is carried as rider (F-ALLD).

### 2.2 FABLE_JOHNSON2_SPECTRAL.md — ACCEPT (all grades sustained)

- **Spectral layer: PROVED — sustained** and independently re-verified (§3.1
  below). (7.6) is adopted as the presentation of record for the Johnson
  singular values (CB-26), with CB-11 subsumed, not contradicted.
- **Census layer: PROVED — sustained** ((3.5) identity, 1/8, Chernoff shape;
  Lemma 4.1 in the auditor's formalization with the two clean findings:
  non-equal phases automatic for every h ≠ 0, compactness constant
  legitimate; c_{W,h} non-effectiveness harmless at o_W(m⁴) consumption).
- **Prop 6.1 + cross-identity: PROVED — sustained** and re-derived by a
  second route (§1.2).
- **§3 (F1-interface): ENDORSED IN FULL — this is the audit's decisive
  finding.** (3.2) is an INTERPRETATION GAP beyond the certified covering
  corpus (NC2-type impossibility is certified at finite periods only — D=288,
  div 576 complete, div 1536 sealed-pending; the order-{9,18,36} frontier is
  explicitly open), so it must remain a displayed hypothesis — §100 already
  displays it, correctly. SHARPER and adjudicated as MANDATORY: the quantile
  chain divides by c_W(δ)² against the Romanoff tail along W = W(m) → ∞, and
  CB-22's two-value counterexample proves (3.2) ⇏ (QF). Hence the theorem of
  record is **(3.2) + (QF) + (MJ) ⟹ density zero** — triple-conditional. Any
  manuscript step claiming (3.2) ⟹ (QF) is REFUTED-in-general and must be
  repaired to a displayed hypothesis. §100's two-hypothesis compression
  understates conditionality by one hypothesis; the ledger entry for this
  adjudication corrects it of record.
- **§4 (reconciliation): ACCEPTED** — (MJ) strictly weaker than (JD-HL);
  recentering mandate discharged; T1/T2 PARTIAL, T3 CONDITIONALLY discharged;
  13.1/13.2 subsume and extend CB-14; β_W/F_HL identification fence
  registered (§94-style). All adopted below.

---

## §3. CROSS-AUDIT CONSISTENCY (the tasked conventions check)

### 3.1 UP vs DOWN operator energy — NO DISCREPANCY (adjudicator-proved)

The two windows index the same operator from opposite ends: Window 1/CB-11
uses the DOWN convention (τ_{ℓ,r}, block r → r−2, T_m = D²/2), Window 2 the
UP convention (λ_{m,k,j}, I_k = ½U_{k+1}U_k, block k → k+2). Adjudicated by
independent proof, not by trusting either certificate:

- **Polynomial identity** (sympy, exact): λ_{m,k,j} − τ_{j,k+2}² ≡ 0 and
  λ_{m,k,j} − τ_{j,m−k}² ≡ 0 as polynomials in (m,k,j) — the adjoint map
  (r = k+2) and the reflection map (r = m−k) both send (3.13) onto (7.6)
  identically, so no numeric range can hide a mismatch.
- **Fresh-scale operator build (m = 10, used by neither audit)**: I_k built
  directly as the 0/1 containment matrix; U_{k+1}U_k built by ordered adds
  (every entry even, halves equal I_k); D built separately and the DOWN
  blocks D²/2 (source r = k+2) SVD'd — the UP and DOWN singular multisets
  are identical to each other and to (7.6)'s prediction (worst |Δσ| =
  7.1e−15); ‖T_m f‖² = Σ_k ‖I_k f_k‖² exact on random integer f; terminal
  degree j*(k) = min(k, m−k−2) confirmed.

CB-11 and (7.6) are ONE theorem in two presentations; energies agree term by
term; no consumer of either display needs a conversion factor beyond the
index maps above.

### 3.2 Floor normalizations — reconciled, same constraint

The analytic audit states the Gaussian floor at bracket level (m^{−2η₀});
the spectral audit at slice-density level (m^{−1/2−2η₀}, carrying the
binomial prefactor). The prefactor multiplies BOTH bracket terms and cancels
in the relative error, so both give the identical constraint η₀ < 1/4 —
verified by the adjudicator's symbolic limit (§1.1). NO discrepancy.

### 3.3 Currency and quote bookkeeping

- The m⁴ (Window 2) vs m² (Window 1, normalized) energy currencies differ by
  exactly the g = m·(f − β_W) scaling (factor m²); both audits say this and
  both flag the manuscript normalization line as owed — consistent (F-NORM).
- The spectral audit's "DMR exact quote owed" is PARTIALLY discharged by the
  analytic audit's verbatim secondary quote (Harman); still owed: a sighting
  of the primary Compositio PDF before any upgrade of CITED. One owed item,
  not two.
- Both audits: nothing closes, dial unmoved, vault only — consistent.

---

## §4. THE SUPERSESSION DECISION

**(MJ) is ADOPTED as the Johnson second front's target of record, superseding
(PJ)/(JD)/(JD-HL).** Grounds, each verified above:

1. **(MJ) is strictly weaker than (JD-HL)** (spectral §4.1, accepted):
   mode-restricted (1 ≤ j < j*(k) − H_m only) and better-centered (β_W local
   model, not the constant and not an un-truncated HL model).
2. **The complement of (MJ) inside (JD-HL) is discharged at the audited
   level**: radial j = 0 via DMR (CITED) + Lemma 4.1 (PROVED); terminal band
   unconditionally (PROVED, 3/4 sharp); model concentration via the quantile
   chain (CONDITIONAL on (3.2) + (QF)). The first external-literature
   discharge of a Johnson component stands, at grade CITED.
3. **§97's mandatory (JD)→(JD-HL) recentering is DISCHARGED**: Window 2
   implemented the recentering independently, and the adjudicator-re-proved
   identity 1/2048 = (1/8)²·Var(μ₃) with E[μ₃²] = 33/32 = the exact
   endangering HL average certifies that the W-tricked centering removes
   precisely the defect that made (JD) false-as-stated. The §97 strike
   condition ("any strike must target the HL-recentered statement") is
   satisfied by (MJ) by construction.
4. **Retirement**: (JD) stays endangered-as-stated (never a target again);
   (PJ) and (JD-HL) are strictly-stronger-than-needed and are retired as
   TARGETS while remaining valid sufficient statements. FENCE (§94-style,
   registered): β_W ≠ F_HL automatically — no (JD-HL)-genre result may be
   quoted into (MJ) (nor conversely) without independent verification of the
   model identification; the obstruction is exactly the non-tensorization
   caveat (shared exponent periods).

**Fail-closed scope of the supersession.** The window-2 manuscript is not in
the vault; the audited object is §100 + the orchestrator-quoted displays
(both audits, §0). The supersession therefore attaches the owed manuscript
checks as named riders — (F-NORM), (F-DIAG), (F-DMR), (F-ALLD), the
four-endpoint differencing flag, and the Theorem 5.1 hypothesis block — and
any failed rider re-inflates the target on the affected component only
(e.g. a T_m-level g in Lemma 9.1 would void the terminal-band and diagonal
inputs and revert those components toward (JD-HL)-genre dispersion). No
rider failure can move the dial in either direction: the front is disjoint
from the critical path.

---

## §5. BANKED (CB-26..34; each item re-proved by its audit AND re-checked by the adjudicator)

- **CB-26** The UP-convention spectral presentation: I_k = ½U_{k+1}U_k = the
  0/1 up-2 containment matrix (every UU entry even, diagonal empty);
  eigenvalues λ_{m,k,j} = ¼(k+1−j)(k+2−j)(m−k−j)(m−k−1−j) of I_k^T I_k with
  multiplicities C(m,j) − C(m,j−1) — complete decomposition; terminal degree
  j*(k) = min(k, m−k−2); and the reconciliation λ_{m,k,j} = τ_{j,k+2}² =
  τ_{j,m−k}² (polynomial identity) with ‖T_m f‖² = Σ_k ‖I_k f_k‖² exact.
  SUBSUMES CB-11 (one theorem, two presentations); (7.6) is the citation of
  record going forward.
- **CB-27** Census bookkeeping: E_x[T_m f] = 2^{−m} Σ_w f(w)·C(m−|w|,2)
  exact; the 1/8 normalization = central-layer C(m−|w|,2)/m² = mean of Γ_W;
  Chernoff non-central cut needs only η₀ > 0. (Auditor formalization;
  manuscript display sighting owed but no ambiguity survives the exact
  identity.)
- **CB-28** Lemma 4.1 (auditor form): central-slice equidistribution mod W
  with exponential saving, for every odd W — with non-equal phases AUTOMATIC
  for every h ≠ 0 (W | h2^j impossible) and the Cauchy/compactness constant
  c_{W,h} legitimate (strict positivity on the compact circle); c_{W,h}
  non-effective, harmless at o_W(m⁴) consumption.
- **CB-29** Prop 6.1 exact: avg(Γ₃ − 1/8)² = 1/2048, PLUS the cross-window
  identity 1/2048 = (1/8)²·Var(μ₃), E[μ₃²] = 33/32 = Window 1's HL
  4-power-family average (double-derived: census route and Euler-factor
  route) — the certificate that the W-tricked recentering discharges §97's
  mandate on the exact defect.
- **CB-30** The DMR uniformity-window theorem (arithmetic component):
  with L_m = √(η₀ m log m), the slice prime-mean is 1 + O(m^{−(1/2−2η₀)+ε})
  on every central slice, with EXACT constraint η₀ < 1/4 (natural-log
  convention; (ln 2)/4 ≈ 0.17329 under log₂; η₀ ≤ 0.17 safe either way);
  block differencing legitimate with differenced main term (1/2)(1+o(1)) —
  no cancellation. CONDITIONAL as a package on the CITED DMR Theorem 1
  (Compositio 145 (2009); verbatim via Harman JIS 15 (2012)) and carrying
  rider (F-DMR): DMR has no mod-W conditioning.
- **CB-31** Terminal-band envelope: for central k and j within H of j*(k),
  max λ ≤ ¼(H + 2Δ + 3)²(H + 2)² (exact finite-size form) → H⁴/4 since
  Δ = L_m = o(H_m); band total ≪ H_m⁴·E|g|² = m⁴/log⁴m; θ = 3/4 is the
  sharp exponent (log⁴ supplies the o(1) exactly at 3/4; crossover of the
  θ = 0.8 comparison at m ≈ e⁹⁰). Inherits (F-NORM) for the E|g|² input.
- **CB-32 (= CB-14′)** Walsh blindness INSIDE the (MJ) band: Prop 13.1
  replicates the banked j = 0 witness exactly (ratio 406.9204, forced,
  1-dim solution space) and Prop 13.2 constructs a j = 1 witness (Walsh
  degrees ≤ 3 killed at constraint rank exactly 33 on 55 dims, nullity 22;
  energy ratio 171.0 in the exact window [108, 225] = Θ(m⁴)). Low-degree
  Walsh control misses the first nonradial mode too: Bourgain-genre
  hypotheses cannot prove (MJ). Subsumes and extends CB-14.
- **CB-33** Var(μ_ℓ) = (ℓS − 1)/(ℓ − 1)² exactly (adjudicator's reduction;
  S = the period-t collision probability of 2^a + 2^b), verified exactly at
  ℓ ≤ 13 and consistent with the audit's exact sweep ℓ ≤ 500 against the
  bound 1/(ℓ·ord_ℓ(2)) (worst ratio 0.2135); Romanoff summability CITED
  (classical). **FENCE: the general-ℓ inequality is NOT banked** — the
  window's 2^t−1 divisor argument is unaudited; the closed form reduces it
  to an additive-energy bound ℓS ≤ 1 + (ℓ−1)²/(ℓt) on the 2-power subgroup,
  the designated attack surface.
- **CB-34** Lemma 1.2 (block-to-density passage) in the ALL-d form:
  |A ∩ I_d| ≤ ε_d·2^{d−2} with ε_d → 0 for all large d ⟹ density zero.
  Interface rider (F-ALLD): the conditional theorem must supply ε_d → 0 for
  EVERY large d — Window 1's limsup-phrased inverse theorem does not
  suffice for this wiring.

**NOT banked** (recorded): Lemmas 9.1/10.1 (CONDITIONAL pending manuscript
normalization/wiring — riders F-NORM, F-DIAG); the quantile chain/Theorem 5.1
(triple-conditional, §2.2); the general-ℓ variance inequality (CB-33 fence);
the weight-frequency transform W_f(α,S) proposal (§100 item 6 — spec only,
no audit yet).

---

## §6. UPDATED JOHNSON FRONTIER (supersedes FABLE_CREATIVE_VERDICT.md §4 item 7; everything else in that list unchanged)

**7. Johnson second front (optional, disjoint from the critical path, off the
dial's chain) — TARGET OF RECORD: (MJ).**

> **(MJ)** Mesoscopic Johnson dispersion of the W-tricked, β_W-centered prime
> field g on the modes 1 ≤ j < j*(k) − H_m of every central layer
> (arithmetic form: averaged cancellation under the binary exchanges
> 2^a − 2^b and 2^a + 2^b − 2^c − 2^d, created before any completion).

**Theorem of record: (3.2) + (QF) + (MJ) ⟹ density zero of the exceptional
set** — TRIPLE-conditional, where:

- **(3.2)** [F1 finite form] J_W(r) > 0 for every odd squarefree W —
  INTERPRETATION-GAP hypothesis strictly beyond the certified covering corpus
  (finite periods only; order-{9,18,36} frontier open); MUST stay displayed;
  any compression eliding it is refused.
- **(QF)** quantile floor: tail(W)/c_W(δ)² → 0 along the consumed W-sequence
  — census-(4.3) genre; (3.2) ⇏ (QF) (CB-22); MUST stay displayed.
- Discharged components (not gaps): radial j = 0 (DMR CITED + CB-28);
  terminal band (CB-31); low-spin/terminal identification with Window 1's
  harmless sector consistent.

**Standing riders and fences** (any failure re-inflates the affected
component only): (F-DMR) primary Compositio sighting owed + NO mod-W
conditioning in DMR 2009 — hybrid Mauduit–Rivat-genre citation required if
the manuscript residue-conditions prime counts; (F-NORM) Lemma 9.1's g must
be m·(f − β_W)-normalized (manuscript sighting owed); (F-DIAG) Lemma 10.1's
coincidence-class wiring owed; (F-ALLD) all-d form required (CB-34);
four-endpoint fibre differencing (repairable, CB-30 genre); Theorem 5.1
hypothesis-block check owed (quantifier order of W, δ, m); β_W/F_HL
identification fence (§4.4); Walsh-blindness fence inside the band (CB-32);
W11 referent pointer owed; manuscript m⁴-currency normalization line owed.

**Retired as targets**: (PJ), (JD) (endangered-as-stated), (JD-HL)
(strictly stronger than needed; remains a valid sufficient statement behind
the identification fence). §97's T1–T3 strike list: T1 PARTIAL (p = 3 exact;
ladder summable; exact product blocked by non-tensorization), T2 PARTIAL
(radial done), T3 CONDITIONAL (quantile chain) — the remaining strike
surface IS (MJ) + (QF) + the riders above.

---

## §7. ERRATA / POINTERS OWED (next canon pass)

1. §100's headline "F1(finite form (3.2)) + (MJ) ⟹ density zero" is a
   TWO-hypothesis compression of the triple-conditional theorem of record —
   corrected by this adjudication's ledger entry; do not propagate.
2. W11 referent (§100's "W11-compatible") absent from the vault corpus —
   pointer owed (likely D1-thread workspace).
3. DMR primary PDF sighting (upgrade path for CITED; verbatim secondary
   already on file).
4. Manuscript items owed on sighting: Lemma 9.1 normalization display;
   Lemma 10.1 coincidence classes; Theorem 5.1 hypothesis block;
   m⁴-currency normalization line; four-endpoint fibre differencing.
5. Ledger cross-reference: CB-11 consumers may now cite (7.6)/CB-26 as the
   presentation of record (no statement change).

## §8. DIAL AND DISCIPLINE

**DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED** (unanimous: both
audits + this adjudication; every banked item is a spectral presentation,
census constant, bookkeeping theorem, envelope, fence, or closed form — the
open lemmas (MJ)/(3.2)/(QF) remain open and are off the dial's chain in any
case). **NO PUBLISHING — vault only.** Scripts of record: both audit
certificates re-run clean this session; adjudicator's independent script
`FABLE_JOHNSON2_VERDICT_check.py` (vault copy, all checks pass). This file
is the adjudication of record for the §100 Johnson Window-2 audits; ledger
entry to cite it as §104-genre. The §94 meta-lesson was applied at every
identification: UP/DOWN (proved, §3.1), β_W/F_HL (fenced, §4), 1/2048⟺33/32
(double-derived, §1.2).
