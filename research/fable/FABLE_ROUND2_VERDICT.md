# FABLE_ROUND2_VERDICT — adjudication of the §91 flag audits (W0-BLOCK + TIE-LAW), final
(2026-07-20/21, session b3ba2db7, fail-closed adjudicator of the two §91-flag audits.
Inputs read in full: FABLE_W0BLOCK_AUDIT.md, FABLE_TIELAW_AUDIT.md, FABLE_POLFRAME_SPEC2.md,
MATH_NOTES §86–§91. FABLE_CRUX_SYNTHESIS.md does NOT exist on disk (independently
re-confirmed; only RANK3_SYNTHESIS.md / SOL2_NEWEST_SWARM_SYNTHESIS.md exist, unrelated
objects) — the §90(D) synthesis deliverable is still owed; nothing assumed from it.
Rule applied: FAIL-CLOSED — an audit verdict is SUSTAINED only if its load-bearing claims
survive independent re-derivation or a fresh instrument; the expected answer was never used
as input. Fresh instrument this session: `round2_adjudicator_check.py` (+ output
`round2_adjudicator_out.txt`, session scratchpad) — NO code shared with `tielawcheck.py` /
`pf2_fiber_check.py` / any r1/r2 evaluator: Part A re-runs the tie-law/identification table
in EXACT RATIONALS (Fraction arithmetic, not mod-2^200), Part B re-derives and numerically
certifies the (W0-VAN) vanishing criterion on a concrete character model (n = 12, q₁ = 2⁴,
subgroup-index computation done independently). RESULT: TOTAL FAILURES: 0, both parts.
Provenance greps: R1 §6 ratio 10.453 at line 208 of FABLE_R1_BRANCHPARITY.md ✓; germ
(101,113,24) R2-banked at line 327 of FABLE_R2_XILOC_LAW.md ✓; corpus-wide consumer grep
for the two flagged identifications: NO consumer outside §91 + the two audit files ✓.)

## VERDICT: BOTH AUDITS SUSTAINED IN FULL. §91 Flag 1 (shift-zero block) = NO-COUPLING at h = 0 + COUPLING-KILLED at pair level, NOT CIRCULAR — dissolved to one named scalar GAP (Lemma W0-SC). §91 Flag 2 (tie-law cusp annihilation) = tie law PROVED and banked, the chart identification REFUTED exactly — PF-3 UNCHANGED. The two results live on DISJOINT strata of the completed-mode dual variable and compose without conflict. Net round effect: +1 easy-genre GAP, +1 banked exact-valuation tool, 0 closures, 0 new threats. Dial: NO MOVE — b* = 30/13 at σ = 7/10, c* = 2/15. NO PUBLISHING — vault only.

## 1. Flag 1 audit (FABLE_W0BLOCK_AUDIT) — SUSTAINED

**Verdict COUPLING-KILLED / NOT CIRCULAR: confirmed on cross-examination.**
- **Architecture claim checked against SPEC2 (the committed spec, not the window).** The
  frame is built on 1 ≤ |h| ≤ H only (SPEC2 §1.1 display, re-read); the h = 0 class is the
  scalar φ(q₁)Σ|b_n|²W split off inside |D_i(ψ)|² before any cross-i object exists. The
  audit's §1.2 "ordering fact" is exactly that — an architectural consequence of the §86/
  §81(2) committed per-vector ordering, not an estimate. The window's "h = 0 ⟺ completed
  w = 0" conflation is correctly REFUTED: h is a pre-completion shift class, w a pair-level
  dual mode; the aggregate-first counterfactual (§1.3) correctly locates where the fear
  would be real — in the ordering the corpus already rejected. SUSTAINED.
- **(W0-VAN) independently re-derived and certified (fresh instrument, Part B).** My own
  subgroup-index derivation gives: for the two-character complete sum over 1 + 2^t·Z
  (t = v₂(q₁) + v₂(h)), S ≠ 0 ⟺ c_AB := 2^{n−v₂(A−B)} ≤ q₁·2^{v₂(h)}, and on the close
  class S = c_h exactly (principal mass). Numerically certified on 10 cases including both
  borderlines (c_AB = 32 > 16 vanishes; c_AB = 16 ≤ 16 carries full mass): the vanishing
  criterion is EXACT in the audit's conductor normalization, machine-zero off the q₁-close
  class. The one-line complete-sum proof stands; the pair-level w = 0 block is banded and
  sparse, not dense. SUSTAINED.
- **Circularity test: correctly applied.** The two-halves discipline ((3.2) = banked
  (M+U)R_I-scale diagonal half + open Q_I^{1/2}R_I^{3/2} aggregate half) is the right
  test, and the audit's §5.3 shows the w = 0 block consumes only the banked half's genre;
  the D8-rigidity reconciliation (§5.1–5.2: rigidity constrains which transforms CREATE
  shifts; the pre-Gram character separation converts the w = 0 block from dense-needs-(3.2)
  to sparse-scalar-needs-B10) is structurally sound. CIRCULARITY: ABSENT. SUSTAINED.
- **Lemma W0-SC (the residue): well-posed, honestly GAP.** Statement checked against the
  SPEC2 §1 notation (unit-mass currency, PF-0(α) scope); the inputs-fence (B10/G_diag
  engine §82(4) + B12-genre MVT + §86(5) lcm-closure + Theorem F(ii) O(1)-partner fence;
  NOTHING from (3.2)/TF-LS/(6.6)/POL-FRAME) is well-drawn and is itself the circularity
  fence. The §4.3 margin arithmetic re-checked: q₁U′ = M^{2σ−1}U′ vs (M+U)-target leaves
  M^{2−2σ} = M^{3/5} of room at σ = 7/10 ✓. Same-character-different-t pairs are literally
  the G_diag genre (§82(4) engine is coefficient-agnostic) ✓. GAP grade correct until the
  one page is written. Ledger placement (SPEC2 §6 item 0-bis, below PF-1) is reasonable.
- **Hygiene sustained:** the "(6.14)" overload flag (AGENT4_CROSS_D's (6.14) is row-reversal
  symmetry; operative citation chain = FABLE_TIED_VERDICT §2(1)) — carried forward.
  Consumer grep: "B∘S(0)"/"shift-zero" appear NOWHERE outside §91 and the audit — no
  downstream consumer ever treated the block as dense or circular; nothing to claw back.

## 2. Flag 2 audit (FABLE_TIELAW_AUDIT) — SUSTAINED

**Verdict IDENTIFICATION-FAILS / PF-3 UNCHANGED: confirmed by independent computation.**
- **Fresh instrument, exact rationals (STRONGER than the audit's own check).** Lemma 1
  τ_loc(x₀) = k₁(x₀/2) verified as an EXACT EQUALITY IN Q (not 120-bit truncation) on all
  15 germ×center instances — e.g. on the refutation germ both sides equal 10987/261 at
  x₀ = 2. Anchors ξ_loc(2) = 248, k₁(1) = 31, k₁(1) = 53/69 (ρ = 2) reproduced from the
  closed forms by hand and by instrument. The audit's T4 table reproduced digit-for-digit:
  witness (243,245,4) and (3,7,8) HOLD (LHS = RHS = 2, v₂(L) = ρ+3 exactly);
  **(101,113,24) FAILS at every center — LHS ≡ 0 vs RHS ≡ 2 (mod 4), v₂(L) =
  6,16,13,9,6 vs ρ+3 = 5, center-variable** (no ρ+3 normal form on the failing class,
  exactly as the audit states). R1's banked theorem k₁ + τ_loc ≡ 2 (mod 4) holds on every
  instance — the banked corpus is intact; only the NEW identification dies. SUSTAINED.
- **The germ-class criterion re-derived in one line** from R2 Cor 3 (τ_loc ≡ −δ / 2−δ):
  LHS ≡ 2 ⟺ δ ≡ A′η (ρ = 1) / δ + A′η ≡ 0 (ρ ≥ 2) (mod 4); predicts hold/fail on 15/15
  fresh instances (and the audit's 300/300). The trichotomy answer "FAILS — not
  germ-dependent-unit" is correct: the defect −(k₁ + A′η) mod 4 ∈ {0,2} is an ADDITIVE
  even constant; no odd unit repairs an additive parity defect. The structural diagnosis
  (R1's congruence is 2k₁ ≡ 2, blind to A′η; the tie slot compares τ_loc against the
  DIFFERENT odd unit A′η; agreement is a density-1/2 germ-class coincidence containing the
  window's spot-check witness) is the correct reading. SUSTAINED.
- **PF-3 consequence checked against SPEC2 §4.** Forced-branch annihilation survives ONLY
  via the pre-existing route (R1 Cor R1.1, §87 banked, model-level with the §3.3 transport
  caveats) — predates the flag, so no shrink. Unforced cusp content NOT empty: R2 Thm 1
  constrains forced twists only; the occupied Airy-proximal unforced cells (R1 §6: max
  ratio 10.453, line 208, quote verified) plus Cor R1.2 (forced twists held at exact
  distance ρ+3 from ξ*) mean the dangerous cells are precisely unforced — SPEC2 §4.4's
  adversarial coefficient–cusp alignment enemy is untouched. PF-3a (conditional on PF-1)
  and PF-3b (= §78 fork (b)) survive in full; SPEC2 §6 list unmodified by this flag.
  Consumer grep: the failed identification has NO consumer anywhere in the corpus ✓ —
  nothing to claw back. SUSTAINED.
- **Banked gain:** the tie law (i)–(iii) is a true, new, exact-valuation lemma for the
  F-side linear slot (two-term ultrametric + mod-4 tie criterion), now banked.

## 3. Cross-examination: do the two results interact? (the completed-mode ledger)

**NO CONFLICT — the strata are disjoint and the results compose.**
1. **Stratum geometry.** The w = 0 principal block (Flag 1) and the cusp class
   {v₂(ξ) = ρ+2} (Flag 2) are disjoint strata of the same completed-mode dual variable:
   the generic completed-pair support is {v₂(w) = δ} (Theorem F(iii)); fibres over
   v₂(ξ) ≤ ρ are EMPTY (PF-2a); the cusp stratum sits inside the generic w ≠ 0 spike
   support, while W0-SC lives entirely at the principal/shift-zero point. No shared mass,
   no shared bound. After this round the dual variable is fully tiled: w = 0 → (W0-VAN)
   + Lemma W0-SC; generic w ≠ 0 → PF-1/PF-2 + (6.6); cusp stratum → PF-3a/b with the
   forced branch annihilated by R1 Cor R1.1.
2. **Input disjointness (no double-spend).** W0-SC consumes B10/B12 + lcm-closure + F(ii);
   PF-3 consumes PF-1 + B5/§78 machinery. The only shared banked object is Theorem F(ii)'s
   O(1)-partner fence — a structural fence, not a budget; multiple consumers are legal.
   Neither result consumes the other; neither touches the other's open items.
3. **Ledger-statement consistency.** TIELAW says "SPEC2 §6 unmodified BY THIS AUDIT";
   W0BLOCK ADDS item 0-bis. Consistent: the net round effect on the POL-FRAME open ledger
   is exactly {0-bis W0-SC} ∪ {items 1–5 unchanged}.
4. **One constructive cross-link (suggestion, NOT a closure).** The banked tie law is the
   exact genre of tool SPEC2 §3.5 names as OPEN for the general-μ tie stratum
   (v₂(ξ) = ρ−2 in Ψ′: two odd units, sum even — same two-term ultrametric tie resolved
   by a mod-4 congruence). Whoever writes the §3.5 ledger should try the tie law as
   template first. Flagged for the next prompt.
5. **Round meta-lesson (grading hygiene, banked).** BOTH §91 flags failed at the same
   joint: a mis-identification gluing two individually-proved objects (pre-completion
   shift class h vs pair-level w; resonance unit A′η vs branch unit k₁ — the latter
   surviving the window's spot check only because the witness germ lay in the density-1/2
   coincidence class). Window manuscripts' IDENTIFICATIONS require independent
   verification even when both sides are separately certified — same lesson as the
   Theorem-M/census-defect incidents, now confirmed twice more in one round.

## 4. Updated open ledger after this round (canonical list)

POL-FRAME v2 (SPEC2 §6, amended): **0-bis. Lemma W0-SC** (new; scalar, polynomial room,
below PF-1 in expected difficulty); 1. PF-1 detector half; 2. fibre-composition +
intermediate-δ resolution + general-μ tie stratum (tie law available as template);
3. PF-3b ℓ²-normalized consumption (= §78 fork (b), the deepest); 4. fibre-Cauchy re-run
with the τ/band ledger; 5. PF-0(α) saturated-regime estimate (LIVE range
[X^{2/15}, 2^C X^{1/5})) + PF-0(β) paragraph. Adjacent/parallel: R3ε (Stage-α critical
path); census repair (criterion (4.3)); B6/γ quotient-modulus prefactor audit (shares
c_h with W0-SC's display — cross-flag both directions); TK-short-corner; §90 audit fleet
including the STILL-OWED crux-synthesis file (§90(D)).

## 5. Fail-closed ledger (of this adjudication)

- SUSTAINED: FABLE_W0BLOCK_AUDIT in full (verdict, grades, W0-SC statement, hygiene
  flags); FABLE_TIELAW_AUDIT in full (verdict, grades, refutation, PF-3 assessment).
- INDEPENDENTLY RE-VERIFIED (fresh instrument, 0 failures): (W0-VAN) criterion exact on a
  concrete model incl. borderlines; Lemma 1 as exact rationals; the T4 hold/fail table
  incl. center-variable v₂(L); the germ-class criterion; three closed-form anchors.
- BANKED (new, this round, via the audits): the tie law (i)–(iii) + germ-class criterion;
  the (W0-VAN) display + the h = 0 no-coupling ordering fact; the grading meta-lesson (§3.5).
- REFUTED (recorded): "h = 0 ⟺ completed w = 0" (as architecture description);
  "u − A′η ≡ k₁ + τ_loc (mod 4)" (germ-uniform identification); the implicit dense-B∘S(0)
  premise.
- GAP (new, named): Lemma W0-SC — the only new open item of the round.
- NOT TOUCHED: PF-1/2/3, (6.6), R3ε, census, B6/γ, all §90 items, all banked theorems.
- Scripts: `round2_adjudicator_check.py` / `round2_adjudicator_out.txt` (session
  scratchpad), alongside the audits' `tielawcheck.py` / `tielaw_out.txt`.

**DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED. NO PUBLISHING — vault only.
PENDING-AUDIT (canon discipline): next housekeeping pass folds into §91's ledger entry:
Flag 1 → dissolved (NO-COUPLING/COUPLING-KILLED, not circular; + Lemma W0-SC as SPEC2 §6
item 0-bis); Flag 2 → tie law banked, identification refuted, PF-3 unchanged; + the
mis-identification grading lesson.**
