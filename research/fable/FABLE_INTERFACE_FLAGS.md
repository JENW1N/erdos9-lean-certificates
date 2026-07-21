# FABLE_INTERFACE_FLAGS — audit of the §90 interface flags: (α) diagonal (M+U)R_I vs M·R_I, (β) trace-parameter identification 2^{N_I}Δ_I ≪ Q_I

(2026-07-20/21, session b3ba2db7, wf creative-route-audit. Task: settle the two interface
flags raised independently by multiple §90 creative windows (MATH_NOTES:3426–3430).
Sources read from disk this session: MATH_NOTES §75/§82/§86/§87/§89/§90,
FABLE_MASTER_CHAIN.md, FABLE_SCOPE_REGIMES.md (whole — the §89-batch regime audit; this
file EXTENDS it and does not duplicate), FABLE_TKCOMP_ATTEMPT.md §§5–7,
FABLE_DETGRAM_ATTEMPT.md (whole), FABLE_POLFRAME_SPEC2.md (whole), FABLE_B6MOD_AUDIT.md
(whole), FABLE_ASM_W1.md (a)–(c). Corpus greps: "M+U", "M + U", "(3.2)", "G_diag",
"N_I", "Δ_I", "trace parameter", "trace-parameter", "depth-diameter", "depth diameter",
"capacity" — full-workspace. The windows' own manuscripts are NOT in the workspace
(same situation as the ASM_W1 and SCOPE_REGIMES precedents); the flags are audited
against the corpus's displays of record, which is what the flags accuse. Grading
fail-closed: PROVED / CONDITIONAL / GAP / REFUTED / VACUOUS / REAL-CASE-CLOSED /
REAL-GAP, on the FULL object. No expected answer used as input. NO PUBLISHING — vault
only.)

## §0. VERDICTS UP FRONT

**Flag (α) — DIAGONAL (M+U)R_I vs M·R_I: REAL-CASE-CLOSED on every block the chain
consumes (proof §1.3: U ≤ M there, two lines), and the corpus's canonical displays
already read M+U (§1.5) — the M-only "(3.2)" the windows read is a compression.** The
exceptional corner where U > M and the composition genuinely fails is EXACTLY
{min(V², X) > qM} ⊆ the saturated regime {V² > qM} — the region already carved out of
the chain's scope and graded REAL-CASE-OPEN by FABLE_SCOPE_REGIMES §2 (PF-0(α),
POL-SAT), independently shown LOAD-BEARING at the conductor floor by FABLE_B6MOD_AUDIT
§3c. Inside that corner U² ≪ Q_I R_I does NOT rescue the composition (§1.4: it fails
precisely for the small R_I the target is about). Net: the flag is correct arithmetic,
NOT vacuous, and adds ZERO new gap — its entire failure set was already registered as
the open saturated interior. One display equivalence proved here (§1.6): within the
consumed scope the (M+U)-form and the M-form of the local Gram target produce the SAME
large-value bound.

**Flag (β) — TRACE-PARAMETER IDENTIFICATION 2^{N_I}·Δ_I ≪ Q_I: not stated ANYWHERE in
the corpus under any name (grep-clean), and NOT an unstated assumption of anything
graded PROVED — the verified chain never consumes a completed-modulus display
(B6MOD_AUDIT §1a: "you cannot have an unjustified consumption in a consumption that is
not yet written").** Under the generic-depth dictionary forced by the corpus's quotient
reading (2^{N_I} = completed local modulus Q₁/2^η = (q/q₁)/2^η; Δ_I = trace-parameter
diameter ≍ 1+U) the identification is a TWO-LINE consequence of banked identities,
proved here as Lemma TP-1 (§2.3): 2^{N_I}Δ_I ≤ (q/q₁)(1+U) = Q_I/q₁ ≪ Q_I with
polynomial room q₁ ≍ V²/M ≥ M^{2δ}, valid on the unsaturated scope in all three
U-cases including the truncated interval. Under the deep-pair/resolution dictionary
(2^{N_I} = fibre-resolution modulus 2^{ρ+3}-genre, Δ_I = consumed pair-depth diameter)
the needed ledger is POLFRAME_SPEC2 §3.5's intermediate-δ ledger — ALREADY REGISTERED
OPEN. The transport that would make either reading consumable by the actual Gram object
is POL-γ — ALREADY REGISTERED OPEN (B6MOD_AUDIT §4). Verdict: REAL-CASE-CLOSED for the
generic-depth identity (TP-1, banked here); the residue decomposes EXACTLY into two
corpus-registered open riders; no new gap; one new named clause (TP-1 + its saturation
caveat) to add to POL-FRAME's spec sheet.

**DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED** (nothing here touches a proved
object; both flags resolve into already-registered open items plus two small lemmas
that only ADD coverage). NO PUBLISHING — vault only.

---

## §1. Flag (α): the diagonal interface

### 1.1 Dictionary (windows' labels → corpus displays of record)

- Windows' "F6/B10: G_diag ≪ X^ε(M+U)R_I" = the banked §82(4) diagonal BLOCK
  (MATH_NOTES:3033–3034): "G_diag ≪ X^ε(M+U)R_I via the discrete mean-value theorem —
  no fiber map needed. (G1) is CLOSED." This is the same-character/near-diagonal block
  summed over ALL its pairs; the U-term is the discrete-MVT interval term (≍ 1+U
  1-separated points per interval) and is NOT removable.
- The strict diagonal (i = j entries only) is a DIFFERENT object:
  FABLE_DETGRAM_ATTEMPT §2, Σ_i G_ii ≍ M·R_I exactly (G_ii = smooth mass; no U-term
  can appear). Do not conflate the two — this conflation is the likely origin of an
  M-only reading.
- Windows' "F7/(3.2)": the coefficient-free local Gram target of the §86 round. The
  §86 windows' literal display is not on file; the corpus's statements of record are:
  (i) §82's TF-LS display (MATH_NOTES:3043–3044):
      G_off ≪ X^ε( M·R_I + U·R_I + q^{1/2}·R_I^{3/2} )   — U-term EXPLICIT;
  (ii) TKCOMP (6.3): G_off ≪ X^ε((M+U)R + Q_I^{1/2}R^{3/2}) ⟹
      R_I ≪ X^ε(M²V^{−2} + q(1+U)M²V^{−4});
  (iii) TKCOMP (7.1), the missing-sub-lemma display:
      |Σ_{i≠j} θ_iθ̄_j G_ij| ≪ X^ε((M+U)R_I + (q(1+U))^{1/2}·R_I^{3/2});
  (iv) §86(5)'s compressed chain "(6.6) ⟹ G_off ≪ X^ε Q_I^{1/2}R^{3/2} ⟹ (3.2) ⟹ b=2"
      (MATH_NOTES:3131–3133) — the linear terms are relegated to the unstated "(3.2)".
- Composition requirement (as the windows state it, confirmed by the skeleton
  DETGRAM (1.1): R_I²V² ≪ X^ε·M·(G_diag + G_off)): the (M+U)R_I input composes with an
  M·R_I-target iff U·R_I ≪ M·R_I + Q_I^{1/2}R_I^{3/2}; sufficient: U ≤ M, or
  U² ≪ Q_I R_I (then UR_I ≤ Q_I^{1/2}R_I^{1/2}·R_I). Confirmed.

### 1.2 The consumed block ranges (from FABLE_SCOPE_REGIMES §1, not re-derived)

U = min(U₀, T), U₀ = max(1, V²/q); Q_I ≍ q(1+U); V = M^σ, σ ∈ (1/2, 25/32) — so
V ≤ M^{1+ε} always holds, and U ≤ max(1, V²/q) always holds (with truncation only
shrinking U). Three cases (ASM_W1 (b) / §82(5)): (1) V² > X: one truncated interval
U = T; (2) q ≤ V² ≤ X: U = V²/q; (3) V² ≤ q: U = 1. Nothing in the corpus consumes any
other interval scale (SCOPE_REGIMES §1 sweep). The chain's consumed scope after the
§89-batch audit is: the UNSATURATED region ρ ≥ μ(2σ−1) (equivalently V² ≲ qM), plus
the two edges μ = 1/2+o(1), μ ≥ 1 closed unconditionally by Lemmas S1/S2 — and S1/S2
route through the plain/hybrid discrete MVT directly, never through (3.2)
(SCOPE_REGIMES §2.2: no Gram off-diagonal appears in either proof).

### 1.3 THEOREM IF-α (the exact display). U ≤ M on every consumed block — PROVED.

    (IF-α)   U ≤ M   ⟺   min(V², X) ≤ qM        (given M ≥ 1),

and every block the chain actually consumes satisfies the right-hand side.

*Proof.* U = min(max(1, V²/q), X/q). If V² ≤ qM then max(1, V²/q) ≤ max(1, M) = M
(M ≥ X^{1/2} ≥ 1), so U ≤ M. If X ≤ qM then T = X/q ≤ M, so U ≤ T ≤ M. Conversely if
V² > qM and X > qM then both U₀ = V²/q > M (note V² > qM ≥ q forces U₀ = V²/q > 1) and
T > M, so U = min(U₀, T) > M. This proves the displayed equivalence. Scope check: the
consumed blocks are (i) unsaturated blocks, where V² ≤ qM holds by definition; (ii) the
S1/S2 edge blocks, which never route through (3.2) at all (§1.2). Hence on every block
where the (3.2)-composition is invoked, U ≤ M, the diagonal input (M+U)R_I ≤ 2M·R_I,
and the composition is immediate. ∎

Corner containment (exact): the failure set {U > M} = {V² > qM} ∩ {X > qM} is CONTAINED
in the saturated regime {V² > qM} = the region FABLE_SCOPE_REGIMES §2 already excised
from the chain's scope and graded REAL-CASE-OPEN (interior μ ∈ (1/2,1); missing display
POL-SAT-a/b/c), reachability confirmed at the conductor floor (SPEC2 §1.5;
B6MOD_AUDIT §3c: at σ = 7/10 the ENTIRE floor range q ≍ X^{2/15} is saturated). The
corner is nonempty — e.g. the binding configuration (σ, μ, ρ) = (7/10, 1/2, 2/15):
U = V²/q = X^{17/30} > M = X^{1/2}, T = X^{13/15} > M. So the flag is NOT VACUOUS as a
region statement; it is vacuous FOR THE CONSUMED CHAIN.

### 1.4 The fallback U² ≪ Q_I R_I in the corner: FAILS, and cannot self-rescue — PROVED.

In the corner U > M ≥ X^{1/2}, so Q_I = q(1+U) ≍ qU and U² ≪ Q_I R_I ⟺ R_I ≫ U/q.
There is no a priori lower bound on R_I (an adversarial W_I is a single point), so the
condition is not unconditional. Sharper: no self-rescue from the target itself. In the
corner (case 2 saturated: U = V²/q), U/q = V²/q² and the target's two terms coincide at
Q_I M²/V⁴ ≍ V²·M²/V⁴ = M²/V²; then U/q > M²/V² ⟺ V⁴ > q²M² ⟺ V² > qM = true in the
corner. So the range R_I ∈ (M²/V², U/q), where the composition fails, is EXACTLY a range
the target bound is supposed to forbid — the failure is real, not formal. (It lives
entirely inside the already-open saturated interior, per §1.3.) ∎

### 1.5 Does the corpus's (3.2) already mean M+U? YES in every statement of record.

Grep-complete inventory of the linear term in the coefficient-free Gram target:
§82's TF-LS display carries M·R_I + U·R_I explicitly (MATH_NOTES:3044); TKCOMP (6.3)
and (7.1) carry (M+U)R explicitly; the banked diagonal §82(4) is (M+U)R_I. The only
M-only appearances are (i) DETGRAM §2's strict diagonal Σ_i G_ii ≍ MR_I — a different
object (§1.1), correct as stated; and (ii) compressed ledger lines (§86(5)'s "(3.2)"
symbol; DETGRAM §7's conditional summary), which cite rather than state the display.
CONCLUSION: the corpus's target, wherever it is actually written out, is the
(M+U)-form; an M-only "(3.2)" is a window-side (or spec-side) compression, same genre
as the B6 modulus symbol artifact adjudicated PROMPT-ARTIFACT in B6MOD_AUDIT.

### 1.6 Display equivalence within scope — PROVED (so the compression is harmless).

Feeding G_diag + G_off ≪ X^ε((M+U)R_I + Q_I^{1/2}R_I^{3/2}) through the skeleton
(R_IV)² ≪ X^ε M(G_diag + G_off) gives R_I ≪ X^ε(M(M+U)/V² + Q_I M²/V⁴); the extra term
vs the M-form is MU/V². Within the consumed scope U ≤ M (IF-α) gives MU/V² ≤ M²/V²
(absorbed by the first target term); equivalently, without IF-α, MU/V² ≤ Q_I M²/V⁴
⟺ UV² ≤ q(1+U)M ⟸ V² ≤ qM — the SAME unsaturated condition. So on the consumed scope
the (M+U)-form and M-form of (3.2)/(9.4) yield IDENTICAL large-value output
R_I ≪ X^ε(M²V^{−2} + Q_I M²V^{−4}); outside it, neither form is consumed. ∎

**VERDICT (α): REAL-CASE-CLOSED** (proof IF-α + §1.6) on every consumed block; the
genuine failure corner {min(V²,X) > qM} is nonempty but coincides with (a subset of)
the saturated interior already registered REAL-CASE-OPEN with its missing display
(POL-SAT, SCOPE_REGIMES §2.4) — the flag adds no new open item. Ledger action: none
beyond noting in POL-FRAME's spec that its (3.2)-restatement must be written with
(M+U)R_I (cost-free by §1.6 in scope).

---

## §2. Flag (β): the trace-parameter identification 2^{N_I}·Δ_I ≪ Q_I

### 2.1 Corpus search result (exhaustive)

"trace parameter", "trace-parameter", "depth-diameter", "depth diameter", "2^{N_I}",
"Δ_I": ZERO hits in FABLE_*.md, AGENT*.md, TWELFTH_P2_FULL.md, MASTER_CHAIN — the only
occurrence in the workspace is the §90 flag itself (MATH_NOTES:3428). The
identification is NOT stated, under any name, anywhere in the corpus.

### 2.2 Is it therefore an unstated assumption? NOT of anything PROVED.

The verified consumption chain of record (§86(5) = TKCOMP (6.3)) consumes exactly ONE
capacity object: Q_I = q(1+U) (ASM_W1 (a)), through (6.6)'s mass statement and the
interval count. No completed-modulus display appears as a hypothesis in anything graded
PROVED — this is B6MOD_AUDIT §1a's finding, re-confirmed here for the completion-
modulus bookkeeping specifically: the completed local modulus enters the corpus only
(i) inside the PROVED twelfth-moment template (TWELFTH_P2_FULL: trace functions AT
Q₁/2^η, Q₁ := q/q₁, prefactors explicit — Prop 1₂, (25₂)(i), Theorem F(iii)); and
(ii) inside the OPEN POL-FRAME architecture (§86, no displays; SPEC2 §1.3's cells at
c_h = (q/q₁)/2^{v₂(h)}). A consumption that is not yet written cannot carry an
unstated assumption; the flag is a SPEC obligation on POL-FRAME, exactly like POL-γ.

### 2.3 Lemma TP-1 (generic-depth identification — PROVED here, two lines).

Dictionary forced by the corpus's quotient reading (certified against the zero-slack
corner in B6MOD_AUDIT §3a): 2^{N_I} := the completed local modulus of the per-(t,χ)
trace functions = Q₁/2^η ≤ Q₁ = q/q₁ (TWELFTH_P2_FULL §0/§6a; TKCOMP Theorem F's
c = 2^{n−δ} is its pair-depth instance); Δ_I := the trace-parameter diameter of the
interval ≍ 1+U (the 1-separated t-range; any 2-adic depth-ladder reading is dominated,
§2.4). Then, on the unsaturated scope (q₁ ≤ q/2^C, q₁ ≍ V²/M):

    (TP-1)   2^{N_I}·Δ_I ≤ (q/q₁)(1+U) = Q_I/q₁ ≪ X^{−δ'}·Q_I,

since q₁ ≍ V²/M = M^{2σ−1} ≥ M^{2δ} ≥ X^δ (selection hypothesis V ≥ M^{1/2+δ},
M ≥ X^{1/2}). *Proof:* the equality is Q_I := q(1+U) (ASM_W1 (a)) divided by q₁; the
inequalities are q₁ ≥ X^δ and 2^η ≥ 1. ∎  Case check (all three U-cases of §1.2):
case 3 (U = 1): 2Q₁ ≤ Q_I/q₁ ✓; case 2 (U = V²/q): Q₁(1+U) ≍ (q/q₁)(V²/q) = V²/q₁
= Q_I/q₁ ✓; case 1 (truncated, U = T): (q/q₁)(1+T) ≍ qT/q₁ = X/q₁ = Q_I/q₁ ✓ — the
identity is the SAME in the atomic-floor case, so TP-1 is compatible with
SCOPE_REGIMES §3's (β)-routing. Consistency: TP-1 is exactly the capacity match read
as a product bound — #h·#j ≍ Q_I M²/V⁴ = Q_I/q₁² ≤ Q_I (§86(6), quotient reading per
B6MOD_AUDIT §2.4/§3a, with the "·M" typo removed) — the match statement is the
STRONGER per-cell version; TP-1 is its modulus×diameter shadow, now stated standalone.

### 2.4 Refinements are monotone (no hidden depth blow-up in the generic ledger).

(i) h-depth: c_h = Q₁/2^{v₂(h)} ≤ Q₁ — monotone in depth, subsumed by TP-1.
(ii) η-ladder: the PROVED template's depth sum carries moduli Q₁/2^η with O(log) ≪ X^ε
levels and geometric 2^{η/2} weights (Prop 1₂); Σ_η (Q₁/2^η)(1+U) ≤ 2Q₁(1+U) — the
ladder total obeys the same bound. So under every 2-adic reading of "Δ_I" available in
the corpus's proved objects, TP-1's display holds with room ≥ q₁/X^ε.

### 2.5 What TP-1 does NOT close (the honest residue — both already registered).

- **Deep-pair/resolution reading.** If the windows' 2^{N_I} is the FIBRE-RESOLUTION
  modulus (PF-2a needs cell resolution ≥ 2^{ρ+1}, PF-3a needs ≥ 2^{ρ+3}, with
  ρ ≍ δ_ij up to n−3) and Δ_I the consumed pair-depth diameter, then the needed
  bookkeeping — resolution modulus vs shrinking pair conductor c_pair = 2^{n−δ},
  across ALL δ, inside capacity Q_I — is EXACTLY POLFRAME_SPEC2 §3.5's
  intermediate-δ ledger: **OPEN, already registered** (shared rider of PF-2/PF-3).
  TP-1 neither proves nor is contradicted by it (TP-1 is the δ-generic stratum).
- **Transport.** Making ANY reading consumable by the actual Gram object requires the
  Λ ↔ G normalization dictionary at the quotient modulus with the 2^γ prefactor —
  POL-γ, **OPEN, already registered** (B6MOD_AUDIT §4; SPEC2 §1.6 cross-flag).
- **Saturation caveat.** TP-1's proof uses q₁ ≍ V²/M ≤ q/2^C; in the saturated regime
  the scale is capped (q₁ = q, Q₁ ≍ 1) and the capacity match itself fails
  (B6MOD_AUDIT §3c) — TP-1 inherits PF-0(α)'s scope exactly as every other POL-FRAME
  display does. No new exclusion.

**VERDICT (β): the identification is NOT proved anywhere in the corpus as a standalone
statement, and is NOT an unstated assumption of anything graded PROVED (§2.2). Its
generic-depth content is REAL-CASE-CLOSED here (Lemma TP-1, two lines from banked
identities, all three U-cases, room q₁ ≥ X^δ, unsaturated scope). Its residue
decomposes exactly into TWO already-registered open riders (SPEC2 §3.5 intermediate-δ
ledger; POL-γ) plus the already-registered saturation scope — the flag raises no new
gap, and TP-1 + this dictionary should be added to POL-FRAME's spec sheet as the named
clause the windows asked for.**

---

## §3. Ledger actions (for the orchestrator) + fail-closed inventory

1. POL-FRAME spec of record: add (i) "(3.2)-restatement must carry (M+U)R_I; free
   within scope by IF-α/§1.6"; (ii) Lemma TP-1 + its dictionary as the named
   trace-parameter clause (alongside POL-γ and PF-0(α)/(β)).
2. §90 flag grading: (α) → REAL-CASE-CLOSED-in-scope / subsumed-by-saturated outside
   (no new item); (β) → TP-1 banked, residue = two existing open riders (no new item).
3. No erratum needed beyond those already filed (B6MOD_AUDIT §5's §86(6) typo covers
   the only display this audit re-touched).

PROVED this file: Theorem IF-α (U ≤ M ⟺ min(V²,X) ≤ qM; holds on every consumed
block); corner containment {U > M} ⊆ saturated; §1.4 no-self-rescue of U² ≪ Q_I R_I in
the corner; §1.6 display equivalence (M+U)-form ⟺ M-form within scope; Lemma TP-1
(2^{N_I}Δ_I ≤ Q_I/q₁, all three U-cases) + §2.4 monotone refinements. NOT claimed: any
closure of the saturated interior (unchanged REAL-CASE-OPEN, SCOPE_REGIMES §2.4); the
intermediate-δ resolution ledger (unchanged OPEN, SPEC2 §3.5); POL-γ (unchanged OPEN);
any statement about the windows' full texts (not in workspace — audited against the
corpus displays their flags target). CITED (not re-verified): ASM_W1 (a)/(b) capacity
and interval displays; §82(4)/(5) banked diagonal + sharp count; TKCOMP (6.3)/(7.1);
SPEC2 §1.3/§1.5/§3.5; B6MOD_AUDIT §1a/§2.4/§3a/§3c/§4; SCOPE_REGIMES §1/§2 (S1/S2 and
the saturated-region description).

**DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED. NO PUBLISHING — vault only.
PENDING-AUDIT (canon discipline).**
