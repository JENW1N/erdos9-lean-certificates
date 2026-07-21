# FABLE_B6MOD_AUDIT — §89 NEW ITEM 1: the B6 modulus/normalization audit (does the corpus consume the pair-correlation input at the wrong modulus?)

(2026-07-21, session b3ba2db7, wf full-proof-audit. Task: adjudicate the §89 windows'
claim that the completed shifted-product correlation lives at quotient modulus Q = q/q₁
while "the banked P′/B6" is stated at q^{1/2+ε}, so that without an explicit prefactor
identity C^comp_{ij}(w;h) = 2^γ·u·C∘(w_loc;h_loc) the bound cannot be transported to the
Gram kernel. Sources read IN FULL this session: FABLE_MASTER_CHAIN.md,
FABLE_TKCOMP_ATTEMPT.md, FABLE_DETGRAM_ATTEMPT.md, FABLE_ASM_W1.md (§a–d),
FABLE_RSTRIKE_VERDICT.md §3, FABLE_UNIFY.md (headline+map), TWELFTH_P2_FULL.md
(§§5–8, 10–12), MATH_NOTES §§80–89; plus exhaustive greps for P′ / pair-correlation /
Q^{1/2+ε} / q₁ / shifted-product across FABLE_*.md. Grading fail-closed:
PROVED / CONFIRMED / GAP / REFUTED / PROMPT-ARTIFACT. Every claim below cites file+display.
This file is the only workspace write. NO PUBLISHING — vault only.)

## §0. VERDICT UP FRONT

**PROMPT-ARTIFACT — with one real spec-rider.** The corpus's verified consumption chain
does NOT consume any pair-correlation bound at modulus q; no banked implication transports
B6 anywhere, at any modulus. The "B6 stated at q^{1/2+ε}" the windows attacked is an
artifact of my compressed spec, which (a) presented the excised P′ shape as *banked* when
the ledger of record grades it OPEN (MASTER_CHAIN §4 L1), and (b) wrote its modulus with
the symbol q, whereas in the corpus the symbol is the completed kernel's OWN modulus
(modulus-generic family, instrumented at Q = 2^m, m = 10..22 — MASTER_CHAIN §2). In the
corpus's one PROVED instance of the MW architecture (TWELFTH_P2_FULL), the
pair-correlation input is stated and consumed at the QUOTIENT-derived pair modulus with
every q₁-power prefactor explicit — exactly the bookkeeping the windows demand, already
on file. The rider that survives (real, and now named): POL-FRAME itself has NO written
displays — the detector-side analogue of Prop 1₂'s transport (including the windows'
2^γ identity) is part of the OPEN Stage-β work and should be added to POL-FRAME's spec
sheet as a named sub-requirement (POL-γ, §4 below), alongside the already-flagged scope
conditions §89(α)/(β); and the dimensional cross-check (§3) shows §89(α) is
LOAD-BEARING at the conductor floor, not a "presumably easy" note. Dial: b* = 30/13 at
σ = 7/10, c* = 2/15 — UNMOVED.

## §1. Question (1): at which modulus does the verified chain consume the pair-correlation bound?

There are exactly three consumption sites in the corpus. Cited and graded:

**(1a) The verified chain of record consumes NO pair-correlation bound.** The banked
conditional chain is §86(5) (MATH_NOTES:3128–3133): (6.6) Σ_{i,j}(Λ^off_ij)² ≪ X^ε R²/Q_I
⟹ G_off ≪ X^ε Q_I^{1/2}R^{3/2} ⟹ (3.2) ⟹ b = 2 — re-derived internally as
TKCOMP (6.3) (FABLE_TKCOMP_ATTEMPT §6). Its input (6.6) is a FRAME-COEFFICIENT mass
statement (the §89 flatness decomposition sharpens it to ℓ∞-flatness + fibre-2 + cusp
share); its capacity variable is Q_I = q(1+U) — the ORIGINAL modulus's interval capacity
(§81(4), MATH_NOTES:2991–2996). No modulus-q^{1/2} pair bound appears as a hypothesis
anywhere in this chain. The pair-correlation input would be consumed only INSIDE the
proof of (6.6)/the polarized second moment — i.e. inside POL-FRAME, which is graded OPEN
("the final object", §86; Stage-β remaining item, RSTRIKE_VERDICT §3). **You cannot have
an unjustified consumption in a consumption that is not yet written.** Fail-closed status
confirmed: nothing graded PROVED depends on transporting B6.

**(1b) The OLD route did consume P′_tw at the original modulus Q = q — and is dead
twice over.** FABLE_ASM_W1 notation ("Q = 2^j ≍ q the modulus"; θ from P′_tw:
|C∘_{A,A′}(v;h)| ≪ Q^{1/2+ε}2^{θv₂(A−A′)}) and its (b): |B_ij| ≪ X^ε(M/Q)2^{θv_{ij}}
"(from (M/Q^{3/2})·Q^{1/2+ε})" — this is the only place in the corpus where a
P′-type bound is consumed at Q = q. It was PROVED-conditional only, and both of its
legs subsequently failed: the DET-GRAM opening that manufactures the (v,h) kernel is
GAP (FABLE_DETGRAM_ATTEMPT §5 MISSING SUB-LEMMA — with Q := q there too, §3), and
P′_tw as stated was REFUTED (MASTER_CHAIN §2, cusp family v₂(v) = r−3, v₂(h) = r−2,
growth 2^{2m/3}). §82(6) additionally proved the entrywise consumption tautological
even granting the bound. The old q-modulus consumption is therefore not part of the
verified chain — it is a refuted-hypothesis branch already superseded by §86.

**(1c) The corpus's PROVED template consumes the pair bound at the QUOTIENT pair
modulus, never at q.** TWELFTH_P2_FULL (the p = 2 MW port, PROVED end-to-end for the
twelfth moment): the trace function is DEFINED at the quotient with its normalization
built in — K_χ(a,b;q̃) := q̃^{−1/2}Σ*_{r mod q̃} χ(r+b(q/q̃))χ̄(r)e(ar/q̃) (§6a, MW
(19)/(20)), instantiated at q̃ = Q₁/2^η with Q₁ := q/q₁ (notation line, §0). Prop 3₂'s
pair step (γ) consumes Σ*K±K̄±(m;Q₁/2^η) ≪ q^ε Q_{η,·}^{1/2} at the PAIR modulus
Q_{η,ψ₂,ψ₂′} = (Q₁/2^η)/(Q₁/2^η, PM) — square root of the quotient-derived pair
modulus. FABLE_UNIFY (map) records the same: "Q_pair = (Q₁/2^η)/(Q₁/2^η, PM),
Weil-tight ≪ Q_pair^{1/2}". Nowhere in the proved template does a bare q^{1/2} pair
bound appear.

**Answer to (1): none of {q, q/q₁, 2^N} — the verified chain consumes only the
aggregate coefficient-mass statement (6.6) at capacity Q_I = q(1+U). The quotient
modulus is where the OPEN POL-FRAME step will have to consume the input, per the
proved template (1c) and per the capacity arithmetic (§3 below), and the corpus's own
banked capacity match is consistent ONLY with that reading.**

## §2. Question (2): is a q₁-power prefactor tracked anywhere? YES — in every place a proof exists; NO displays exist for POL-FRAME itself

Where γ-type prefactors ARE tracked (all PROVED, on file):

1. **The Poisson normalization Q₁^{−1/2}: tracked.** TWELFTH_P2_FULL Prop 1₂:
   S₂(χ) ≪ q^ε q₁(1 + Q₁^{−1/2} Re Σ_{2^η} 2^{η/2} Σ*_m K_χ(m;Q₁/2^η)A(m;2^η)) —
   the quotient-Poisson prefactor is explicit in the display.
2. **The short-moment φ(q₁): tracked.** Prop 1₂ proof checkpoint (14) "diagonal O(q₁)";
   T2₂ proof: |R₂(V;χ)| ≤ V^{−2}φ(q₁)^{−1}Σ_{ψ₂}S₂(χψ₂), "φ(q₁) = q₁/2 costs √2".
3. **A 2^γ prefactor identity of exactly the demanded form: tracked, twice.**
   (i) TWELFTH_P2_FULL (25₂)(i): K_χ(j,h;q̃) = 2^{η/2}·K_χ(jh/2^{2η}; q̃/2^η) — an
   exact 2-power-prefactor × local-reparametrization identity (γ = η/2, parameter map
   (j,h) ↦ jh/2^{2η} explicit), used at every η-reduction. (ii) TKCOMP Theorem F(iii):
   C_{A,B}(w) = κ_Aκ̄_B·g(ψ*)·ψ̄*(−w/2^δ)·2^δ on v₂(w) = δ — |C| = 2^δ√c = Q/√c,
   |u| = 1, γ = δ = the conductor drop, Parseval-verified to 10^{−14} (§9 erratum
   absorbed; magnitude law confirmed exact). The corpus's methodology tracks precisely
   this multiplicity wherever it has a theorem.
4. **The capacity bookkeeping Q_I·M²/V⁴: tracks q₁ in the counts.** §86(6)
   (MATH_NOTES:3134–3138): #h ≍ M/q₁ = M²/V²; #j ≍ Q_I/(q₁M) = Q_I/V² (note: the
   ledger's "Q_I/(q₁M)·M" contains a spurious "·M" — since q₁M ≍ V², Q_I/(q₁M) = Q_I/V²
   is the reading forced by the stated equality and by #h·#j = Q_I M²/V⁴; typo, flagged).
   Decisive observation: #j = Q_I/(q₁M) = (q/q₁)(1+U)/M is exactly the Poisson dual
   count at the QUOTIENT modulus q/q₁ — the banked capacity match already encodes the
   quotient reading (verified dimensionally in §3).

Where NO prefactor is tracked: **POL-FRAME has no displays at all.** It exists in the
corpus as §86's architectural description (AFE → short moment at q₁ ≍ V²/M → shifted
products χ(n+hq₁)χ̄(n) → Poisson → trace functions → Cauchy) plus the capacity match —
no completed-shifted-product display for the DETECTOR frame, no transport identity, no
normalization ledger. Adjacent honesty flags already on file: the F-phase excised P′ is
"the numerics-supported SHAPE, not yet a stated-and-struck lemma" and its cusp
parameter map "(v ↦ v_loc, h ↦ ξ) is NOT derived symbolically" (MASTER_CHAIN §3.2);
scope conditions §89(α)/(β). The windows' 2^γ demand lands in this open space — it is a
correct SPEC ITEM for POL-FRAME (named in §4), not a bug in a verified consumption.

**Root cause of the artifact, identified:** §86's line "P′ (banked) is the p=2
replacement for MW Prop 2" (MATH_NOTES:3149) uses "banked" loosely — the ledger of
record grades the excised P′ OPEN (MASTER_CHAIN §4 L1), and the objects that ARE banked
in that role (Prop 2₂/Lemma 6₂ and Theorem F) are stated at the completed object's own
quotient/pair modulus with prefactors explicit. My compressed B6 inherited §86's loose
"banked" plus the symbol q. The windows audited the spec faithfully; the spec, not the
corpus, carried the defect.

## §3. Dimensional cross-check (tasked): both readings through the corner numbers

Setup: V = M^σ; q₁ ≍ V²/M; U₀ = V²/q; Q_I = q(1+U₀) ≍ V² when q ≤ V²; banked
compulsory capacity = Q_I·M²/V⁴ (§86(6), = the (3.2) capacity term). "Quotient reading":
#j ≍ (q/q₁)(1+U)/M = Q_I/(q₁M). "Full-q reading": #j ≍ q(1+U)/M = Q_I/M. In general
the two capacities differ by exactly #j_full/#j_quot = q₁: full-q capacity
= q₁ × (Q_I M²/V⁴).

**(3a) The corpus's own zero-slack corner (control): q = X, T ≍ 1, M = X^{1/2},
σ = 7/10.** q₁ = X^{1/5}; #h = M/q₁ = X^{3/10}; quotient #j = Q_I/(q₁M) = X^{3/10};
capacity = X^{3/5} = Q_I M²/V⁴ = X^{2(1−σ)} EXACTLY — the §86(6) match, reproduced.
Full-q reading: #j = X^{1/2}, capacity = X^{4/5} = q₁·X^{3/5} — overshoots the verified
capacity by q₁ = X^{1/5} at a corner where (6.3) holds with EQUALITY and zero slack
(TKCOMP §6.3): the full-q reading would destroy b = 2 outright. **The verified capacity
match of §86(6) is consistent with the QUOTIENT reading only.**

**(3b) Tasked corner M = X^{4/5}, V = X^{3/5} (σ = 3/4, in-strip, in-scope
V ≥ M^{1/2+δ}), q = X^{2/5}.** q₁ = V²/M = X^{2/5} ≍ q — the saturation BOUNDARY;
quotient q/q₁ ≍ O(1). Quotient reading: #h = X^{2/5}, #j = Q_I/(q₁M) =
X^{6/5}/X^{6/5} = 1 (atomic floor), capacity = X^{2/5} = Q_I M²/V⁴ = X^{2/5} ✓ MATCH.
Full-q reading: #j = Q_I/M = X^{2/5}, capacity = X^{4/5} = q₁·(banked) — overshoot by
exactly q₁ = X^{2/5}. Same verdict. Note that here the quotient is O(1): B6's
square-root content is VACUOUS at this corner under the correct reading (single-term
complete sums; all content is diagonal + counting), while the spec's q^{1/2} = X^{1/5}
would insert a spurious power — a second, independent way to see that the spec's
modulus symbol was wrong.

**(3c) Tasked corner M = X^{4/5}, V = X^{3/5}, q = X^{2/15}: SATURATED — §89(α) fires.**
q₁ = V²/M = X^{2/5} > q = X^{2/15}: the prescribed polarization scale does not fit in
the modulus (q₁ | q required, TWELFTH_P2_FULL §0). Capping q₁ = q: diagonal mass
q₁M = X^{14/15} < V² = X^{6/5} (short-moment diagonal no longer matches V²);
#h = M/q₁ = X^{2/3}, #j ≍ max(1, Q_I/(q₁M)) = X^{4/15}; capacity = X^{14/15} vs banked
X^{2/5} = X^{6/15} — overshoot X^{8/15} under EITHER reading. The §86(6) match FAILS in
the saturated regime as §89(α) predicted; the scope argument there is genuinely needed.
**Reachability (new, quantified):** V²/M = M^{2σ−1} ≥ X^{(2σ−1)/2} (M ≥ X^{1/2}), which
exceeds X^{2/15} whenever σ > 19/30 ≈ 0.633. So for every σ ∈ (19/30, 25/32] —
INCLUDING the b=2-critical σ = 7/10 — the entire conductor-floor range q ≍ X^{2/15} is
saturated. §89(α) is hereby upgraded from "presumably easy scope note" to LOAD-BEARING
at the floor: POL-FRAME as stated (q₁ ≍ V²/M) does not apply to the floor conductors
that the mesh (MASTER_CHAIN §1.4) actually consumes; the capped-q₁/other-alternative
argument (§89(β) direction: the M²/V² branch of the large-value bound) must be written.

**Cross-check verdict: the QUOTIENT reading is the only one consistent with the
verified capacity match §86(6), confirmed at the corpus's zero-slack corner (exact
match vs q₁-overshoot) and at the tasked q = X^{2/5} corner; the tasked q = X^{2/15}
corner lies in the saturated regime where the match fails under both readings — the
already-flagged §89(α), now shown reachable, indeed generic, at the floor.**

## §4. The rider that survives — POL-γ, a named sub-requirement of POL-FRAME

What the windows got right, restated against the corpus (banked as spec, not as gap in
anything proved): any future POL-FRAME derivation must contain the detector-side
analogue of TWELFTH_P2_FULL Prop 1₂'s transport, i.e.

  (POL-γ) an EXPLICIT display chain:  short moment at q₁ (with its φ(q₁) diagonal)
  → Poisson at the quotient with prefactor (q/q₁)^{−1/2} → identification of the
  completed shifted-product correlation with the normalized kernel the pair-input
  bounds, in the form  C^comp_{ij}(w;h) = 2^γ·u·C∘_loc(w_loc;h_loc),  |u| = 1, γ and
  the parameter map (w,h) ↦ (w_loc,h_loc) explicit  —  template: (25₂)(i)'s
  2^{η/2}-identity and Theorem F(iii)'s 2^δ-identity, which fix γ in the two frames
  where proofs exist;

together with the two §89 scope clauses: (α) the saturated regime q₁ ≥ q (now known to
cover the whole floor range at σ = 7/10 — §3c) and (β) the atomic #j ≥ 1 floor
(visible at §3b's corner). None of this moves the dial: POL-FRAME was already the named
open Stage-β object with "exact specification on file" (RSTRIKE_VERDICT §3); this file
sharpens that specification by one named clause and two verified corner facts.

## §5. Recommended ledger actions (for the orchestrator)

1. ERRATUM to §86 (MATH_NOTES:3149): "P′ (banked)" → "P′ (excised shape, OPEN — the
   L1 restatement of MASTER_CHAIN §4); the banked objects in MW-Prop-2's role are
   Prop 2₂/Lemma 6₂ and Theorem F, both stated at the completed object's own
   quotient/pair modulus". This removes the root cause of the spec artifact.
2. TYPO in §86(6) (MATH_NOTES:3136): "#j ≍ Q_I/(q₁M)·M" → "#j ≍ Q_I/(q₁M)" (= Q_I/V²;
   the stated equality and the capacity product both force it).
3. Add POL-γ (§4) + the α-reachability fact (§3c) to POL-FRAME's spec of record.
4. Grade §89 NEW ITEM 1 in the ledger as PROMPT-ARTIFACT (corpus clean; spec mis-stated
   modulus and banking status), audit closed by this file.

## §6. Fail-closed inventory

CONFIRMED this session (by reading the full objects + exact-fraction corner arithmetic):
the verified chain's input is (6.6) at Q_I = q(1+U), pair-correlation-free (§1a); the
only q-modulus P′ consumption in the corpus is the dead ASM_W1/DETGRAM branch (§1b);
the PROVED template consumes pair bounds at (Q₁/2^η)/(Q₁/2^η,PM) with Q₁^{−1/2}, O(q₁),
2^{η/2} all explicit (§1c, §2); §86(6)'s capacity match is quotient-reading-exact at the
zero-slack corner and q₁-overshot under the full-q reading (§3a, exponents recomputed
by hand: 3/10+3/10 = 3/5 vs 3/10+1/2 = 4/5); saturation covers the floor for
σ ∈ (19/30, 25/32] (§3c). PROMPT-ARTIFACT: B6's "banked at q^{1/2+ε}" (spec defect,
root cause §2). NOT claimed: any progress on POL-FRAME itself (still OPEN, spec
sharpened only); any symbolic derivation of POL-γ; any statement about the F-phase cusp
dictionary beyond MASTER_CHAIN §3.2's existing flag; any dial movement. Numerics: none
needed (corner arithmetic is exact rational exponent bookkeeping, done by hand twice).

DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED. NO PUBLISHING — vault only.
PENDING-AUDIT (canon discipline).
