# FABLE_U5_VERDICT — adjudication of the U5 audit (Audits A/B/C) — **CLOSURE BANKS; frontier consolidated to masked-PP with four packagings; carry table adopted with one correction of record**

Date 2026-07-21. Fail-closed adjudicator, fresh session. Sources read in full:
FABLE_BATCH3_TRIAGE.md (U1–U10), MATH_NOTES §117, §120–§123, FABLE_U5_CLOSURE_AUDIT.md,
FABLE_U5_BRIDGE_AUDIT.md, FABLE_U5_TOOLS_AUDIT.md. Scope: U5 only; the ternary lift +
carry refutation remain under the separate batch3-lift-audit (cross-referenced, never
consumed). Adjudicator certificate: `FABLE_U5_VERDICT_check.py` (this folder; copy of
scratchpad u5_adjudicator_check.py) — **ALL CHECKS PASS, 5.4 s**, fresh code, exact
rationals, W = 7 chosen deliberately ≠ the audits' W = 15. Dial-free front; vault only.

## §1. ADJUDICATOR'S PERSONAL RE-VERIFICATIONS (the three mandated + replication at a new W)

**(1a) Four-endpoint averaging lemma, key step — RE-PROVED + machine-asserted.**
The step: 2^{a+L_W} ≡ 2^a (mod W) for all a ≥ 1 (L_W = ord_W(2)), so
h_{A,B} = 2^{b₁}+2^{b₂}−2^{a₁}−2^{a₂} mod W depends only on the residue quadruple
(a₁,a₂,b₁,b₂) mod L_W — one line, and it is what separates the mask (position-dependent)
from Φ(c+h) (class-dependent). Machine-asserted over ALL of Q_m at m = 14 for BOTH
W = 7 (L=3) and W = 15 (L=4), including h-evenness (exponents ≥ 1). I also re-checked
the two downstream steps the lemma leans on: the repeated-class cleanup is O(m³) per
quadruple pattern (falling-factorial vs product, ≤ m per repeated slot; cross-collisions
a_i = b_j impossible inside the masked count), and the deviation expansion
Π(M/2±δ) − (1/16)ΠM ≤ 4m^{3/4}(m/2)³ + … = O(m^{15/4}). Both correct as audited.

**(1b) M_W identity at W = 7 (r_W = 3) — BOTH SIDES COMPUTED, EXACT MATCH.**
Side A (residue-quadruple formula): 81 quadruples; 15 have h ≡ 0 mod 7 (hand-checked:
ordered pair-sums over {1,2,4} give value-counts 1,2,2,1,2,1 whose squares sum to 15);
Σ = 15·(7/6) + 66·(35/36) = 245/3, so M_7 = (245/3)/(64·81) = **245/15552** = 0.015753.
Side B (the limit (1/(16m⁴))Σ_{Q_m}σ_7(h_Q)): evaluated by an EXACT finite-m
falling-factorial class formula — itself certified by integer-exact agreement with brute
force over all of Q_m at m = 20 and 30 — giving ratio-to-M_7 = 0.94030 / 0.993926 /
0.9993916 at m = 100 / 1000 / 10000 with (1−r)·m = 5.97 → 6.07 → 6.085: an exact
O(1/m) approach (same shape as Audit A's 6.31 at W = 15). The identity and its O_W(m³)
error are confirmed at a second W with independent code.

**(1c) 53/432 generating-function arithmetic — EXACT, with remainder identity.**
(1−x)³·Σ_{r=0}^{200}(r+1)²x^r = (1+x) − x^{201}·[(202)² − 81203x + (201)²x²] verified as
an exact rational identity at x = 1/4 (so Σ = (1+x)/(1−x)³ with explicit tail);
Σ(r+1)²4^{−r} = 80/27; Σ_{r≥1}(r+1)²2^{−2r−4} = (1/16)(80/27−1) = **53/432**;
1/16 + 53/432 = 5/27 (equal-layer census); ×(1/4 label density) = 53/1728 =
(53/27)×(1/64). All exact.

**(1d) Full replication of the closure skeleton at W = 7 (beyond the mandate).**
Fresh brute force, full cube, exact counts: [ββ]/((1/16)Σσ_7) = 1.0010 / 0.9995 /
0.9999 and [ν′β]/(ν̄′·(1/16)Σσ_7) = 1.0090 / 1.0083 / 0.9992 at m = 10/11/12 (ν′ =
1_prime, real primes, sieve-certified). The REVERSAL BIJECTION verified as an EXACT
INTEGER identity (N₁₂ = N₂₁ = 17384 / … / 138860 at m = 10/11/12) with MIXED weights
(1_prime, 1_coprime) — confirming Audit A's upgrade (exact involution, error zero) in
its strongest weight-agnostic form. Route-3 mechanism at W = 7: γ_s = Π_ρ|cos(πs2^ρ/7)|
= 1/8 exactly for every s ≠ 0 (the classical cos(π/7)cos(2π/7)cos(4π/7) = 1/8), so
κ_7 = 1/2 per position — matching the measured W = 15 rate story. M_15 = 1065/65536
independently recomputed. ✓

## §2. DECISIVE QUESTION 1 — DOES THE CROSS/MODEL CLOSURE BANK? **YES: BANKED.**

**Identity of record (BANKED, unconditional at every fixed odd squarefree W):**
  **D₂(d,W) = [masked νν] − M_W·m⁴ + o_W(m⁴),**
  **M_W = (1/(64 r_W⁴))·Σ_{i,i′,j,j′ mod r_W} σ_W(2^j+2^{j′}−2^i−2^{i′}), r_W = ord_W(2).**
Grounds, fail-closed: (i) Route 1 re-derived end-to-end by Audit A with rider-safe order
of operations (layer removal → endpoint elimination on the cube → fixed-modulus
PNT-APs), inputs only CITED-classical (elementary Selberg-genre PNT-APs at the FIXED
modulus 2W; Kátai digit-variance for the ν-side layer removal) — no DMR, no sieve, no
minor arcs, nothing touching the refuted surrogate; (ii) Route 3 fully elementary with
its κ_W^m error measured at the exactly predicted rate; (iii) Route 2 confirming-only
(PROVED-in-structure; the bank does not lean on it); (iv) constants now consistent FOUR
ways — Audit A's three routes + this adjudication's independent W = 7 replication —
and the [βν] = [νβ] step is an exact finite-m identity, machine-verified here in
integer arithmetic. The Kátai citation is genuinely load-bearing for Route 1's layer
removal (the trivial Chernoff route gives only m^{1−2η₀}, not o(1), on the ν side) —
correctly graded CITED; it is classical (1968 genre, mean/variance only).
**Consequence adopted: Lemma R's critical content is PURELY the masked prime-prime
term.** Lemma PP + QF-floor ⟹ Lemma R stands as the audited assembly.
**Positivity corollary (recorded):** since 2^{−m}Σ|T_m g|² = D₀+D₁+D₂ ≥ 0 with banked
D₀ = O(m³), T1: D₁ = O_W(m³ polylog), the LOWER side [masked νν] ≥ M_W m⁴ − o_W(m⁴) is
already PROVED — the open content of masked-PP is exactly its UPPER side.

**q|2W impact on the bank: none.** Audit A's §5 determination is ratified: Route 1
(no arcs; 2-adics pre-paid by the odd universe and ν's 1/2; σ_W is an odd-prime Euler
product by construction), Route 3 (no arcs), Route 2 (even denominators legal and
included from the start; h even makes e(ha/2) ≡ 1 coherent). Sweep of batch-3 records
found no factor-2 exposure (U3a stated on q|2W; U4e's joint modulus exact; the
four-constant cancellation normalization-independent). **Q2W-RIDER registered**: any
future fixed-W arc computation enumerating odd q only must be flagged.

## §3. AUDIT B (BRIDGE KIT) — RATIFIED AS GRADED

- **U5-K1** (κ-layer removal): PROVED CONDITIONAL on CITED-DMR only; honest exponent
  min(2η₀, 1/2−ε); **annotation U5-K1-A1 adopted** (binding only if η₀ ever exceeds
  1/4; margin 0.15 at η₀ ≤ 0.17). The far-range strengthening (Kátai unnecessary THERE;
  trivial Chernoff × ν ≤ m) is accepted — and is NOT in tension with Route 1's use of
  Kátai (different statement: first-moment o(1) removal at m⁴ scale genuinely needs
  prime-side variance; the κ-RATE statement's far range does not). F-DMR rider now
  load-bearing for U5-K1 (ledger note adopted).
- **U5-BR** (McDiarmid averaged-mask factorization): **PROVED, unconditional** — the
  kit's strongest piece; exact inputs (2^{m−4} per-label mask count; c_j =
  (m−1)(m−2)(m−3); Σc_j² ≤ m⁷); weight-agnostic; the θ = 1/3 pointwise counterexample
  with limit gap (1/64)|ω²−1/16|m⁴ certifies that averaging over x is NOT removable.
  Annotation U5-BR-A3 (L ⊆ Q_m, disjoint labels only) adopted.
- **U5-SP** (narrow dyadic spine, Thm 8.2): PROVED CONDITIONAL on CITED Vaughan + U5-K1;
  envelope B < 4η₀; the half-spine cap is the arc condition (U5-SP-A2 adopted); γ = 0
  honestly out of reach (min exponents 4.32/4.16 > 4).
- **U5-LV** (low-value closures): PROVED; ceiling t < 3/4 exact; complementary to the
  U4(d) bootstrap (which is necessary past the ceiling, not stylistic).

## §4. AUDIT C (TOOLS) — RATIFIED; CARRY-CONSTANT TABLE ADOPTED WITH ONE CORRECTION OF RECORD

Moments (8^{k}k!m^k certified, sharper of the recorded pair, sub-Gaussian c₀ = log2/32):
PROVED. Multitorus (I₀ machinery, 4e^{−t²/2m} tail, mask-automatic exact m-torus
identity, Thm 4.7 as reconstructed, L2 ⟹ D₂ = o_W(m⁴) assembly with banked T1): PROVED,
with the L ≤ m caveat and the |A∩B| = 1-kernel-vs-T1 normalization flag CARRIED FORWARD
(one-line check assigned to whoever specs an L2 mission). Base-B ⟺ B ≥ 3: PROVED
(algebraic root of W13/CARRY). Walls **W14-RESTRICTION** and **W15-SPINE-POINTWISE**:
names adopted, displays re-derived exactly.

**Carry-constant reconciliation — RULING: adopt Audit C's table of record.** Every
apparent conflict is a convention, none an error in a banked object; the full chain
re-verified here exactly (§1c):
- **1/256 [93m37]** = SINGLE-CONSTRUCTION rung-1 count. **Correction of record: the
  complete first rung is (1/64)m⁴** — 4 = (r+1)² configs × 2^{−6} = 1/16 per label,
  EQUAL to the entire genuine two-exchange mass (numerics already exceed 1/256 at
  m = 10 and rise). Any future consumer of "first rung" must cite the complete figure.
- **1/1024 [68m]** = exact for ONE Hamming-8 family (one of the 9 = (r+1)² rung-2
  configs; complete rung 2 = 9/1024). Valid lower bound as originally used (U1a).
- **≥1/1024 [69m]** for the Hamming-6 family: valid but 4× conservative (sharp 1/256).
- **53/432** = complete balanced expansion Σ_{r≥1}(r+1)²2^{−2r−4} per label; totals
  (53/1728)m⁴ = (53/27)×genuine; census cross-sum 1/16 + 53/432 = 5/27 consistent with
  U8(c)/U10's three independent derivations; 25/16 refined accounting consistent
  (1+1/4+1/4+1/16). Vanishing-density extra sectors (collision/degenerate-shift/
  interaction) correctly excluded from the clean model and DP-certified complete.
The majority-alias conclusion (labelled level; not asserted for signed weighted sums)
stands unchanged.

## §5. DECISIVE QUESTION 2 — THE CONSOLIDATED FRONTIER OF RECORD

**MASKED-PP (the statement of record; the entire remaining m⁴-scale content of the
softest route at fixed W).** Fix W odd squarefree, r_W = ord_W(2), M_W as in §2,
m = d−2, layers K_m = {x : ||x|−m/2| ≤ √(η₀ m log m)}, η₀ ≤ 0.17, Q_m = ordered pairs
(A,B) of disjoint 2-subsets of {1,…,m}, E_{A,B}(x) = Π_{a∈A}x_a·Π_{b∈B}(1−x_b),
h_{A,B} = 2^{b₁}+2^{b₂}−2^{a₁}−2^{a₂}, ν(x) = ½(log ι_d(x))·1_{ι_d(x) prime}:

  **For every fixed odd squarefree W and every ε > 0 there is d₀(W,ε) such that for
  all d ≥ d₀:**
  **PP(d,W) := Σ_{(A,B)∈Q_m} 2^{−m} Σ_{x:|x|∈K_m} E_{A,B}(x)·ν(x)·ν(x−1_A+1_B) ≤ (M_W + ε)·m⁴.**

The matching lower bound is PROVED (positivity corollary, §2), so masked-PP ⟺
PP(d,W) = M_W m⁴ + o_W(m⁴) ⟺ **D₂(d,W) = o_W(m⁴) for every fixed W** (via the banked
identity of record). Downstream: masked-PP + QF-floor ⟹ Lemma R (audited assembly);
Lemma R + banked T1/T2 feeds the (EX)/(MJ) frontier; the c_ℓ² division stays in (QF),
outside this object.

**The four proved-equivalent packagings (one object, four coordinates):**
1. **Walsh-E** (Lemma E [U4b]): the aggregate of the 15 nonempty digital-twist Walsh
   sectors of D₂^all is o_W(m⁴) (the sector identity M_{A,B} = (1/16)Π(1−ε_a)Π(1+ε_b)
   is definitional; assembly H + E ⟹ Lemma R with H closed by the D₁-bootstrap).
2. **LIFT-HARD** (Lemma 11.4 [U2], T² ternary lift): the c_ℓ²-normalized φ-average of
   the |P̃|²|G̃|² mass on the joint large-value set → 0; assembly LIFT-HARD + banked
   D₁ + diagonal ⟹ Lemma R. **DEPENDENCY FLAG: the lift identity and this packaging's
   pedigree sit under the still-running batch3-lift-audit (including the M-R
   applicability assessment). Not waited for, per mission; until it lands, (2) is
   QUARANTINED-PENDING — usable as motivation, not as a consumed equivalence.**
3. **multitorus-L2** ([94m28], Audit C): ∫_{H_m(L)}|Q_{g,K}|²|E₂,m|²dz = o_W(2^m m⁴)
   for some L → ∞, L ≤ m; assembly L2 ⟹ D₂ = o_W(m⁴) at EVERY fixed W is PROVED
   (Audit C) — strictly stronger conclusion; carry the kernel-multiplicity/T1
   normalization one-line check when spec'ing.
4. **masked-dispersion** (Lemma 9.1 [94m12]; equivalently the masked minor-arc
   integral): the masked one-torus integral beyond the fixed-W major arcs is o_W(m⁴).

**RECOMMENDATION FOR THE NEXT MISSION PROMPT: lead with (4) masked-dispersion.**
Reason: it is the packaging the AUDITED, unconditional kit plugs into directly —
U5-BR (unconditional) converts the masked kernel to (1/16)|G_L|-type scalar objects
uniformly in θ; U5-K1 + U5-SP already close the narrow-radius dyadic spine sectors;
U5-LV + the D₁-bootstrap close the low-amplitude region; W14/W15 mark the dead ends to
route around. Carry (1) Walsh-E as the secondary coordinate for sector bookkeeping
(same hard core, per the §122 convergence finding), keep (3) as the strategic reserve
(strongest conclusion, least-developed attack surface — the exponentially small
phase-alignment event), and hold (2) behind the lift-audit flag. [Post-U5 addenda
U8–U9 already push coordinate (4) further — masked major-arc closure, R-minor ⟺ R,
twist-sector triage; those are outside this audit's scope but consistent with, and
reinforcing, this lead recommendation.]

## §6. INCONSISTENCY LEDGER (all resolved or carried; nothing fatal found)

1. 1/256 vs 1/64 rung-1: RESOLVED-CONVENTION; correction of record adopted (§4).
2. 1/1024 (68m/69m) vs 1/256: RESOLVED — exact-for-one-family / valid-but-4×-conservative.
3. q|2W factor 2: NO EXPOSURE in the three closure routes or batch-3 records; Q2W-RIDER
   registered (§2).
4. Kátai "needed" (Audit A Route 1) vs "not needed" (Audit B item 1): APPARENT-ONLY —
   different statements (first-moment o(1) removal vs κ-rate far range); both correct.
5. Route-1 (m^{3/4}, m^{15/4}) vs Route-2 (m^{2/3}, m^{11/3}) exponent pairs:
   APPARENT-ONLY — both self-consistent, both o(m⁴); the lemma is robust in t.
6. Moment bounds r^r r!m^r / (8km)^k / 8^k k!m^k: NESTED, no conflict; sharpest certified.
7. CARRIED FLAG: |A∩B| = 1 kernel multiplicity (~m per shift) vs T1's m-weight
   normalization — one-line check mandated in any L2/(4)-packaging mission spec.
8. CARRIED FLAG: Thm 4.7/L2 verbatim window text unverifiable (reconstructed proof
   stands); Route-2 window file not on disk (confirming route only; bank does not lean).

## §7. CONSOLIDATED BANK (post-adjudication)

**BANKED NOW:** the identity of record (§2, with M_W formula and positivity corollary);
Audit A's exact companions (reversal involution as exact identity; σ_W = Wρ_W/φ(W)²;
per-shift census with κ_W^m error); **U5-K1** (+A1), **U5-BR** (+A3), **U5-SP** (+A2),
**U5-LV**; moments 8^k k!m^k + sub-Gaussian c₀ = log2/32; multitorus toolkit + L2
assembly (L ≤ m caveat); base-B ⟺ B ≥ 3; carry automaton with |t| ≤ 1 sharpening + DP
completeness certificate + TABLE OF RECORD (§4); walls **W14-RESTRICTION**,
**W15-SPINE-POINTWISE**; **Q2W-RIDER**. Riders in force: F-DMR (now also U5-K1),
F-NORM/F-JOINT unchanged. NOT banked here: anything of U2/lift pedigree (separate
audit); packaging (2)'s equivalence pending that audit.

## §8. BOTTOM LINE

The three audits are ACCEPTED in full; the decisive closure **BANKS**; the frontier is
consolidated to ONE statement (masked-PP, §5) with four coordinates and a recommended
lead (masked-dispersion). Literal-bulk fraction of the true D₂ closed by all of this:
still 0% — the honest ledger stands. Lemma R remains OPEN. **DIAL: b* = 30/13 at
σ = 7/10, c* = 2/15 — UNMOVED** (dial-free front by construction). Vault only, MV-9.
