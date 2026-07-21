# FABLE_WINDOWBATCH_VERDICT — adjudication of the §89 full-proof window batch (4 audits, fail-closed)

(2026-07-21, session b3ba2db7, wf full-proof-audit, ADJUDICATOR. Inputs read IN FULL:
FABLE_B6MOD_AUDIT.md, FABLE_POLFRAME_SPEC2.md, FABLE_EXACT_IDENTITIES.md,
FABLE_SCOPE_REGIMES.md; MATH_NOTES §86–§89 re-read from disk; load-bearing corpus
citations spot-verified against FABLE_MASTER_CHAIN.md (§4 L1), TWELFTH_P2_FULL.md
((25₂), Prop 2₂/3₂ pair modulus), FABLE_TKCOMP_ATTEMPT.md (Theorem F, (6.3), (7.2)),
FABLE_ASM_W1.md ((b) case 1), MATH_NOTES §78 (fork (b)) — all exist verbatim as cited.
All three audit verifiers RE-RUN this session (per the §88 lesson: a claimed
certification requires a build/run): `scope_regimes_check.py` all asserts pass;
`identity_check.py` 4,041 checks 0 failures; `pf2_fiber_check.py` clean. PLUS an
independent adjudicator verifier written from scratch (fresh germs, fresh grids,
different code paths): `windowbatch_adjudicator_check.py` — E1 to order 40 on two
series paths, E2 at 5 centers × s ∈ {2,3} to order 25 (and re-derived symbolically by
hand), E3/E4.1 at 200 interpolation points each, PF-2a on THREE germs not in the
audit's 60 (mod 2^14: empty shallow fibres, exactly 2^{ρ+1} roots = 1 Hensel class,
v₂(Ψ′) = ρ+1), every corner/threshold fraction of B6MOD/SCOPE — 0 failures.
Fail-closed rule applied throughout: a window claim is banked only if the audit PROVED
it against the corpus; a claimed corpus bug is REAL only if the exact breaking display
is exhibited. NO PUBLISHING — vault only.)

## §0. VERDICT UP FRONT

**All four audits ACCEPTED, with one adjudicator annotation and two hygiene fences.**
Scoreboard of the §89 batch, item by item:

- **NEW ITEM 1 (B6 modulus/normalization gap): PROMPT-ARTIFACT.** The corpus is clean;
  the compressed spec carried the defect (called the excised P′ "banked", wrote its
  modulus as q). No verified implication consumes any pair-correlation bound at q; the
  proved template consumes it at the quotient-derived pair modulus with every q₁-power
  prefactor explicit. Surviving rider banked as spec clause POL-γ.
- **NEW ITEM 2 (flatness decomposition): REPAIRED-AND-BANKED as POL-FRAME v2.** The
  windows' literal finite-fibre lemma is REFUTED-AS-STATED for the actual object
  (hypothesis pair vacuous in the whole scope σ > 1/2 — proved pigeonhole); the
  band-relative repair survives, and the batch's one genuine PROOF lands here:
  **Theorem PF-2a** (fibre ≤ 2 with exact dyadic nondegeneracy v₂(Ψ′) = ρ+1) — the
  §86(5) fibre-2 bank upgraded from "equation banked" to "mechanism proved" on the
  resonant stratum.
- **NEW ITEM 3 (exact identities): ALL FOUR PROVED AND BANKED** (E1, E1.1, E2, E3, E4,
  E4.1). Three are re-normalizations of banked facts (banked as citation forms); E2
  (translation chart) is genuinely new packaging and becomes the citation of record for
  recentering; E4.1 is a consumption-critical warning (the ballwise quadratic slot is
  leg-dominated, v₂ = ρ uniform — it does NOT wear the q_loc strata).
- **Scope flag (α) — saturated regime: REAL-CASE, worse than flagged.** Three-way
  convergent and mutually consistent (B6MOD §3c, SPEC2 §1.5, SCOPE §2). Reachable,
  floor-generic for σ ∈ (19/30, 25/32]; at floor conductors and σ = 7/10 EVERY needed
  block length is saturated. Edges CLOSED unconditionally here (Lemmas S1, S2 — S2
  closes the binding configuration (7/10, X^{1/2}, X^{2/15+}) θ-free, POL-FRAME-free);
  interior μ ∈ (1/2, 1) REAL-CASE-OPEN with exact missing display POL-SAT; the windows'
  "presumably easy" is REFUTED for the interior (worst unconditional deficit X^{3/20}).
- **Scope flag (β) — atomic floor: benign, exactly as guessed.** VACUOUS-IN-RANGE at
  U₀-intervals (Q_I ≍ max(q, V²) ≥ V² automatic); REAL-CASE-COVERED at the single
  case-1 truncated interval via the consumed first alternative M²/V²; one restatement
  paragraph owed.

No hole closed to PROVED-unconditional. Nothing on the critical path refuted. POL-FRAME
remains THE open Stage-β object — but its spec is now v2: three named sub-lemmas, two
proved components, five named open items, two scope clauses with the edges closed.
**Dial: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED.**

## §1. Item-by-item adjudication

**(1) FABLE_B6MOD_AUDIT — ACCEPTED: PROMPT-ARTIFACT, rider POL-γ banked.**
Fail-closed test for a REAL corpus bug: exhibit the breaking display. The audit
exhibits the opposite, with verified citations: (i) the chain of record §86(5)/TKCOMP
(6.3) consumes only the frame-mass statement (6.6) at Q_I = q(1+U) — no pair bound at
any modulus (an unjustified consumption cannot live in a consumption not yet written:
POL-FRAME is OPEN); (ii) the only q-modulus P′ consumption is the dead ASM_W1/DETGRAM
branch (opening GAP + P′_tw REFUTED — dead twice over, superseded by §86); (iii) the
PROVED template (TWELFTH_P2_FULL) states and consumes the pair input at
(Q₁/2^η)/(Q₁/2^η, PM), Q₁ = q/q₁, with Q₁^{−1/2}, φ(q₁), 2^{η/2}, 2^δ all explicit —
verified verbatim in Prop 2₂/3₂ and Theorem F(iii) this session. Root cause located in
the ledger itself: §86:3149's loose "P′ (banked)" vs MASTER_CHAIN §4 L1's grade OPEN —
confirmed by direct read of both. Dimensional cross-check: quotient reading reproduces
the banked capacity EXACTLY at the zero-slack control corner (X^{3/5}); full-q reading
overshoots by exactly q₁ everywhere (ratio #j_full/#j_quot = q₁, Q_I-independent) and
would destroy b = 2. Independently recomputed: all fractions confirmed.
*Adjudicator annotation (only correction, does not touch the verdict):* the §3b/§3c
corner arithmetic uses the untruncated idealization Q_I ≍ V²; at both tasked corners
V² > X, so the CONSUMED interval is the case-1 truncated one (U = T, Q_I ≍ X — SCOPE
§3.2; at §3b: T = X^{3/5} < U₀ = X^{4/5}, verified exactly). Harmless: the
quotient-vs-full-q test is ratio-based and Q_I-independent, the control corner §3a IS
a consumed configuration (case 3), and the §3b/§3c conclusions (atomic floor #j = 1;
saturated-match failure) are exactly SCOPE's case-1/α findings. Annotation filed so no
future consumer reads §3b's "MATCH ✓" as a consumed-configuration statement — it is a
reading test.

**(2) FABLE_POLFRAME_SPEC2 — ACCEPTED: POL-FRAME v2 is the spec of record.**
FINDING 1 (windows' literal PF-1 vacuous in scope) verified by independent arithmetic:
|Ω|/Q_I = M^{2−4σ} < 1 forces ‖a‖²₂ ≪ 1 against actual ‖a‖²₂ ≍ 1; failure polynomial
(M^{4/5} at σ = 7/10), not an ε-issue. Fail-closed consequence: the windows' finite-
fibre lemma is NOT banked; the repaired band-relative (PF-1) is banked as the spec, and
the consumption re-run with the concentration ledger (1+U)/(1+|t_i|) is a named OPEN
item — correctly NOT claimed as proved. FINDING 2 = **Theorem PF-2a**: independently
re-certified this session on three fresh germs (ρ ∈ {1,2,3}) mod 2^14 — empty fibres
for v₂(ξ) ≤ ρ, exactly 2^{ρ+1} residues = 1 Hensel class for v₂(ξ) ≥ ρ+1, v₂(Ψ′) = ρ+1
at 200 sampled points per germ: zero exceptions. The enemy named by §89 (even
derivative ⟹ possibly 2^{N/2} roots) is real in general and defused here by constant
depth. FINDING 3 (PF-1 ⟹ PF-3a two-liner; PF-3b = §78 fork (b) is the surviving open
half — fork (b) verified verbatim in §78) and the D11 single-point-of-failure check
(violates PF-1 and only PF-1; decomposition consistent with the refutation corpus,
and would have been WRONG had D11 passed) are accepted as graded. Riders (§3.4–3.5)
correctly left open. One supersession (below, §2(ii)): SPEC2's PF-0(α) "presumably
easy — but unwritten" parenthetical and its M = X^{1/2}-slice range are superseded by
SCOPE's full description and hardness refutation; SPEC2 hedged, so no contradiction —
but the spec of record now carries SCOPE's version.

**(3) FABLE_EXACT_IDENTITIES — ACCEPTED: E1–E4.1 banked at lemma grade.**
Verifier re-run clean (4,041/0); adjudicator's independent checks all pass (E1 both
series paths to order 40; E2 to order 25 at rational centers, plus a from-scratch
symbolic derivation of the one-line proof and of the rung-chart factorization
[E2 at c = 1] ∘ [F_s(2Z) = 4F_{s+1}(Z)]; E3 and E4.1 by fresh 200-point interpolation,
degrees cleared — proofs, not sampling). Content grading adopted fail-closed: E1/E3/E4
are re-normalizations of banked facts (ℓ−16H₂ leg identity; §76/R1_V1(b) P(x);
R3.1–R3.4 in one display via A′β² − Aα² = d + 8q_loc = R3.4 ÷2) — banked as citation
forms, NOT as new mathematics; E2 is the one genuinely new packaging (strictly refines
GL1–GL2; generates the banked rung chart; one-line germ-invariance) — CITATION OF
RECORD for every future recentering step; E4.1's warning is consumption-critical and
banked as a fence: the ballwise quadratic slot has v₂ = ρ UNIFORM (leg-dominated,
including the q_loc = 0 degenerate center), and the R3.2 strata are recovered only
after leg subtraction — feeding it to a K₃-shield consumer without stripping d commits
a ρ-vs-ρ+1 depth error.

**(4) FABLE_SCOPE_REGIMES — ACCEPTED: (α) REAL-CASE (edges closed, interior open),
(β) benign-covered.** Consumed-range table verified against ASM_W1 (a)/(b)/(c) and
§82(5) (case-1 display "R ≪ X^ε M²V^{−2}" confirmed verbatim at ASM_W1:57). Saturation
description exact and independently recomputed: saturated ⟺ ρ < μ(2σ−1); floor
μ-threshold 1/3 at σ = 7/10; no admissible ρ₀ empties the region (2/5 > 17/60).
Lemma S1 (μ ≥ 1, hybrid MVT) and Lemma S2 (μ = 1/2+o(1), squaring + MVT — closes the
binding configuration θ-free) accepted as PROVED: both consume only the banked discrete
MVT + ASM_W1 (c) τ_k-control, and S2's output X^{(1+o(1))(2−2σ)} meets the b = 2 need
exactly at μ = 1/2 (recomputed). Interior deficit table verified (worst 3/20 at
μ* = 5/8; 7/60 at ρ₀ → 17/60; Δ*(σ) = (2σ−1)(2−2σ)/(3−2σ)). "Presumably easy"
REFUTED for the interior — accepted; the structural cross-check (classical tools
closing the interior would contradict b₀ = 30/13 > 2) is sound. (β): VACUOUS-IN-RANGE
at U₀-intervals + REAL-CASE-COVERED at the case-1 truncation, with the overlap note
(case 1 with T ≥ M is also saturated — the underlying open display is (α)'s, not a new
one). The one-paragraph restatement obligation stands.

## §2. Cross-consistency of the four deliverables (tasked checks + two found items)

**(i) B6 modulus reading vs SPEC2 coefficient normalization: CONSISTENT, non-circular.**
SPEC2 derives the conductor c_h = q/(q₁·2^{v₂(h)}) — generic c = q/q₁, exactly B6MOD's
quotient modulus — and its (PF-C) normalization carries the c_h^{−1/2}-normalized
kernel = the quotient-Poisson prefactor B6MOD names in POL-γ. SPEC2's per-vector band
count at |t_i| ≍ U equals #h·#j = Q_I M²/V⁴ with #j = Q_I/(q₁M) — the corrected
§86(6) reading, three-way convergent (B6MOD §2.4, SCOPE §3.3, SPEC2 §1.3
recomputation). The Λ ↔ G transport dictionary is explicitly deferred by SPEC2
(§1.1/§1.6 cross-flag) to the POL-γ clause B6MOD names — a clean division of labor,
neither file assumes the other. Bonus: SPEC2's h-dependent conductor drop 2^{v₂(h)}
supplies the parameter-map skeleton POL-γ's 2^γ identity will need (template
(25₂)(i)).

**(ii) Scope verdicts vs spec ranges: CONSISTENT; SCOPE's description supersedes in
precision.** Exact threshold agreement verified: B6MOD §3c's floor-generic range
σ ∈ (19/30, 25/32] ⟺ SCOPE's μ-threshold ρ/(2σ−1) < 1/2 at ρ = 2/15 ⟺ SPEC2's
q < 2^C X^{(2σ−1)/2} at M = X^{1/2} (= X^{1/5} at σ = 7/10). All three are slices of
SCOPE's full criterion ρ < μ(2σ−1); SPEC2's PF-0(α) line is the M = X^{1/2} slice and
its "presumably easy" hedge is superseded by SCOPE §2.3's refutation for the interior.
No banked content conflicts. The spec of record adopts: SCOPE's region description +
S1/S2 edge closures + POL-SAT missing display; SPEC2's PF-1/2/3 decomposition; B6MOD's
POL-γ clause.

**(iii) Fiber equation: dependency discharged, no circularity.** SPEC2 §3.1 consumed
the §89 Item 3(b) closed form as a "verified identity"; audit 2 independently
re-proved it as Lemma E3 at lemma grade (grid interpolation + both germs), with term
valuations (ρ+2, ρ, ρ+1) matching SPEC2 §3.2's Ψ′-valuations exactly (factor-2 shift
checked). PF-2a's consumption of E3 is now fully banked. E3's F-vs-H consumption note
(leg subtraction before reading cusp strata) and SPEC2 §3.3's H-phase contrast (cusp
degeneration fenced by Cor R1.2) are the same fence seen from the two charts —
consistent, and E4.1 is its ballwise avatar.

**(iv) FOUND — label collision "(6.6)": HYGIENE FENCE.** Three objects now answer to
"(6.6)": the ledger's (6.6) = the POL-FRAME mass statement (§86(5), the chain of
record; = TKCOMP's internal (6.3)); the windows' manuscript display (6.6) = the
two-leg ballwise Taylor form, banked by audit 2 under that parenthetical ("Lemma E4
(windows' (6.6))"). These are DIFFERENT mathematical objects. Fence: from this file
forward, "(6.6)" refers ONLY to the mass statement; the ballwise form is cited as
**E4-BW**. FABLE_EXACT_IDENTITIES stands as written (its own text is unambiguous);
consumers must not import its "(6.6)" parenthetical.

**(v) FOUND — B6MOD §3b/§3c untruncated idealization:** annotated in §1(1) above;
verified exactly (T < U₀ at both corners); conclusions unaffected; SCOPE §3.2's
case-1 routing is the consumed-configuration statement for those corners.

**(vi) Dial and vault lines: unanimous** (4/4 audits: UNMOVED; vault only). Verifiers:
all three re-run clean this session + the adjudicator's independent verifier, 0
failures across the batch.

## §3. Banked list (new bank entries of the window batch, fail-closed)

| # | Object | Grade | Where |
|---|---|---|---|
| WB-1 | Lemmas E1, E1.1 (F = −X²+8H₂; affine two-leg display) | PROVED (= banked leg identity, F-normalized; citation forms) | EXACT_IDENTITIES §1 |
| WB-2 | Lemma E2, translation chart F_s(c+u) = F_s(c)+uF_s′(c)+F_s(u/(1+2^s c)), all s, all centers; rung chart = E2(c=1) ∘ scaling law | PROVED — **citation of record for recentering** | EXACT_IDENTITIES §2 |
| WB-3 | Lemma E3, twisted stationary numerator (P identical to §76/R1_V1(b); ξ-slot enters at v₂(ξ) exactly) | PROVED | EXACT_IDENTITIES §3 |
| WB-4 | Lemma E4 (**E4-BW**, ballwise form) + Thm E4.1 leg identity A′β²−Aα² = d+8q_loc; v₂ = ρ UNIFORM; strata only after leg subtraction | PROVED + consumption fence BANKED | EXACT_IDENTITIES §4 |
| WB-5 | **Theorem PF-2a** + (NDG) v₂(Ψ′) = ρ+1: fibre ≤ 2 with exact dyadic nondegeneracy, resonant stratum; shallow fibres empty | PROVED + twice-certified (audit 60 germs mod 2^16; adjudicator 3 fresh germs mod 2^14) — upgrades §86(5) | POLFRAME_SPEC2 §3 |
| WB-6 | Exact polarized-frame displays (PF-C), (PF-∞), N_i, ℓ∞·N = ℓ² smooth-atom equality, |Ω| capacity re-match | PROVED | POLFRAME_SPEC2 §1.3 |
| WB-7 | FINDING 1: windows' literal flatness hypothesis pair vacuous for σ > 1/2 (pigeonhole) | PROVED (negative; REFUTED-as-stated for the actual object) | POLFRAME_SPEC2 §2.2 |
| WB-8 | PF-1 ⟹ PF-3a (cusp coefficient share 2^{−ρ−3}), two lines, at resolution ≥ 2^{ρ+3} | PROVED-conditional | POLFRAME_SPEC2 §4.3 |
| WB-9 | D11 adjudication: violates PF-1 and ONLY PF-1 — single point of failure; decomposition consistent with refutation corpus | CONFIRMED | POLFRAME_SPEC2 §2.4 |
| WB-10 | Lemma S1 (μ ≥ 1) and Lemma S2 (μ = 1/2+o(1), incl. the binding configuration (7/10, X^{1/2}, X^{2/15+})) — unconditional, conductor-uniform, θ-free | PROVED | SCOPE_REGIMES §2.2 |
| WB-11 | Saturated-region exact description ρ < μ(2σ−1); floor-generic for σ ∈ (19/30, 25/32]; non-empty under every admissible ρ₀; deficit table (worst X^{3/20} at (7/10, 5/8); X^{7/60} at ρ₀ → 17/60) | PROVED (exact arithmetic, twice-verified) | SCOPE_REGIMES §2 + B6MOD §3c |
| WB-12 | (β) case analysis: U₀-intervals VACUOUS-IN-RANGE; case-1 truncation REAL-CASE-COVERED by the consumed first alternative M²/V² | PROVED | SCOPE_REGIMES §3 |
| WB-13 | B6 consumption-site inventory (§1a/1b/1c) + prefactor inventory + quotient-reading dimensional verdict | CONFIRMED against corpus | B6MOD_AUDIT §§1–3 |
| WB-14 | POL-γ: named transport spec clause (C^comp = 2^γ·u·C∘_loc display chain; templates (25₂)(i), Theorem F(iii)) | SPEC (not a theorem) | B6MOD_AUDIT §4 |
| WB-15 | Errata of record: §86:3149 "P′ (banked)" → OPEN excised shape (MASTER_CHAIN §4 L1 governs); §86(6) "#j ≍ Q_I/(q₁M)·M" → delete "·M" | LEDGER ERRATA (three-way verified) | B6MOD §5 / SCOPE §3.3 |

NOT banked (fail-closed): the windows' finite-fibre lemma as stated (vacuous for the
object); the B6 "normalization gap" as a corpus bug (PROMPT-ARTIFACT — no breaking
display exists); the windows' "presumably easy" saturated estimate (REFUTED, interior);
any POL-FRAME closure; any dial movement.

## §4. Updated remaining list

**Stage α / (CD4)** — unchanged: **R3ε** (the one-page ι-orbit chart computation,
FABLE_R3_LEDGER §5(1)).

**Stage β / b = 2 assembly — POL-FRAME v2 frontier** (spec of record = SPEC2 + this
file; replaces §86's one-line description; dependency order):
1. **PF-1 detector half** — atomic-alignment X^ε bound via lcm-closure (one page).
2. **Fibre-composition bookkeeping** (PF-2 §3.4) + intermediate-δ resolution ledger +
   general-shift tie stratum v₂(ξ) = ρ−2 (R2-cascade genre; resonant case needs none).
3. **PF-3b** — ℓ²-normalized consumption = §78 fork (b), unchanged, the deepest item.
4. **Fibre-Cauchy re-run** with the τ/band ledger (concentration (1+U)/(1+|t_i|);
   plausible via Σ_i(1+|t_i|)^{−1} ≪ X^ε R/U-genre, unproved).
5. **POL-γ** — the transport display chain at the quotient modulus (WB-14).
6. **POL-SAT** — the saturated interior μ ∈ (1/2, 1) (edges closed by S1/S2; three
   equivalent formulations in SCOPE §2.4; worst unconditional deficit X^{3/20}).
7. **PF-0(β) paragraph** — frame restated on the case-1 truncated interval (#j = 1,
   chain at Q_I ≍ X).

Elsewhere unchanged: census repair (§88 criterion (4.3)); §88 next-strike ladder
(TK-short-corner; fiber bound (5.13); joint-survival (4.3); Milićević p = 2 fine
print).

## §5. Ledger actions (for MATH_NOTES §91 or errata block)

1. Apply WB-15 errata to §86 (the "P′ (banked)" line and the "·M" typo).
2. Grade §89: ITEM 1 → PROMPT-ARTIFACT (rider POL-γ banked); ITEM 2 → repaired-and-
   banked as POL-FRAME v2 (windows' literal lemma refuted-as-stated; PF-2a proved);
   ITEM 3 → PROVED ×4 (E-lemmas banked); flag (α) → REAL-CASE (edges closed S1/S2,
   interior OPEN, "easy" refuted); flag (β) → benign-confirmed (covered; one
   paragraph owed).
3. Adopt the "(6.6)" fence: mass statement only; ballwise form cited as E4-BW.
4. MASTER_CHAIN §4: L2 gains the POL-SAT sub-clause + POL-FRAME-v2 pointer; L4's
   re-derivation obligation now carries the saturated-interior case split; §86(6)'s
   capacity-match signal scoped to the unsaturated part (exact on cases 2/3,
   first-alternative-routed on case 1).
5. E2 becomes the recentering citation of record (replaces per-coefficient GL1–GL2
   invocations going forward).

## §6. Fail-closed inventory (adjudicator)

VERIFIED this session: all four deliverables read in full; ledger §86–§89 re-read;
seven load-bearing corpus citations opened and matched verbatim; three audit verifiers
re-run clean; independent from-scratch verifier (fresh germs/grids/code) 0 failures;
every threshold and corner fraction recomputed exactly (19/30, 1/3, 5/8, 3/20, 7/60,
X^{3/5} match, q₁-overshoot, §3b truncation T = X^{3/5} < U₀ = X^{4/5}). FOUND (new,
this file): the untruncated-idealization annotation on B6MOD §3b/§3c (harmless,
verified); the "(6.6)" label collision (fenced). NOT claimed: any progress on the
seven remaining items of §4; any statement about the windows' full manuscripts beyond
the four audits' scope; soundness of MW-side displays beyond what TWELFTH_P2_FULL
already banked. Scripts: `windowbatch_adjudicator_check.py` (session scratchpad;
0 failures), plus re-runs of the three audit verifiers.

**DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED** (unanimous across the four
audits; nothing here supplies a basis to move it: the batch added two unconditional
edge lemmas, one fibre theorem, six identities, and spec sharpenings — no conditional
object discharged).

**NO PUBLISHING — vault only.** (Adjudicated; canon per this verdict.)
