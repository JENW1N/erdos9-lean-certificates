# FABLE_B1MJ_EXCHANGE_AUDIT — AUDIT B4: the exact exchange equivalence VERIFIED (PROVED-modulo-riders); THE FRONTIER RESTATEMENT of record: full (MJ) ⟺ nested exchange dispersion (D₁+D₂)/m⁴ → 0; with EXW (pending B2 audit) the exchange correlations are the sole AND unavoidable remaining content; mass accounting: the batch shaved NO positive proportion of the adversarial m⁴-mass — it moved the counting boundary to its provably sharp limit; (MJ)-v2 prompt delta drafted

(2026-07-21, session b3ba2db7. Auditor: Fable 5, fail-closed, §94 discipline.
Sources read IN FULL: FABLE_BATCH1_TRIAGE.md PART B (the vaulted digest — the
audited object; window manuscripts NOT in vault), MATH_NOTES §105, §108, §109,
§112, §116, FABLE_JOHNSON2_VERDICT.md (CB-26..34, riders), FABLE_JOHNSON_ROUTE.md
(§2 sl2, §7.2–7.4). Numeric certificate: `FABLE_B1MJ_EXCHANGE_AUDIT_check.py`
(vault copy; original run in session scratchpad, `b1mj_exchange_check.py`) —
ALL CHECKS PASS: every layer block of m = 10 and m = 12, every Gram entry,
random integer fields, three independent code paths. Grades: PROVED / CITED /
CONDITIONAL / GAP / REFUTED. Dial-free front. Vault only.)

## §0. HEADLINE

**Task (1) VERIFIED**: Q_{d,W} = M_{d,W} + P1 + P2 is a complete and exact
spectral bookkeeping; the kernel modes above j*(k) are annihilated (λ = 0 there
— polynomial fact, certified), P2 = O_W(m⁴/log⁴m) = o(m⁴) at fixed W, which IS
enough: in the nested currency the inner limsup_d is taken at FIXED W_ℓ, so any
o_d(m⁴)-at-fixed-W term contributes exactly 0 regardless of c_ℓ → 0.
**Task (2) VERIFIED**: Q = D₀ + D₁ + D₂ is an exact combinatorial identity
(Gram-entry census: multiplicities C(m−k,2) / (m−k−1) / 1 certified entry-by-
entry; ordered-pair bookkeeping total certified; shift identifications
2^a−2^c and 2^a+2^b−2^c−2^d certified on every exchange pair); D₀ = O_W(m³)
confirmed (and equals the trace currency: tr = C(m,k)C(m−k,2), certified).
**Task (3)**: the FRONTIER RESTATEMENT is adopted below (§3) at grade
PROVED-modulo-riders (F-NORM; DMR CITED + F-DMR); the exchange object is the
SAME object as §109's mesoscopic Walsh/carry core in a SHARPER, completion-free
presentation — §112's triage rule is unchanged.
**Task (4)**: honest mass accounting (§4): in the adversarial m⁴-normalized
sense the batch shaved ZERO positive proportion — the open region is still the
full deep central bulk with unchanged worst-case capacity (≍ m⁵ trivial cap);
what it did is push the counting-closable collar to its sharp boundary (B2
barrier) and identify the remainder exactly. In direction-count the batch
closed 1 − e^{−Θ(√m)} of all directions; the danger sits in the thin residue.
Sub-band orthogonality CONFIRMED (spectral blocks orthogonal; B3's sector is
T*T-reducing), so the closed region's total is legitimately closed; the
complement is open — no leakage, no double-count.
**Task (5)**: (MJ)-v2 prompt delta drafted (§5) — five facts/walls, including
the D₁-vs-D₂ asymmetry found by this audit (D₁ is trivially O(m⁴) and needs
only o(1) average cancellation; D₂ is the m⁵ → o(m⁴) core).
NOTHING CLOSES. DIAL UNMOVED.

---

## §1. TASK (1): Q = M + P1 + P2 — the SVD expansion is complete — PROVED (modulo F-NORM for the P2 estimate; P1 discharge CITED)

Setup of record (CB-26, UP convention): Q_{d,W} = 2^{−m}Σ_{k∈K_m}‖T_m(g|_{V_k})‖²,
where the layer-k block is I_k = ½U_{k+1}U_k with Gram eigenvalues
λ_{m,k,j} = ¼(k+1−j)(k+2−j)(m−k−j)(m−k−1−j), harmonic degrees j = 0..min(k,m−k),
multiplicities C(m,j) − C(m,j−1), terminal degree j*(k) = min(k, m−k−2).

**(a) Kernel handling — the j > j*(k) query — CLEAN.** Layer V_k carries degrees
up to min(k, m−k). If k ≤ m−k−2 then j*(k) = k = max degree and there is nothing
above j*. If k > m−k−2 then exactly the top two degrees j = m−k−1, m−k exceed
j*(k) = m−k−2, and λ_{m,k,j} VANISHES there identically (the factors (m−k−1−j),
(m−k−j) are zero — polynomial fact). So
  ‖T_m(g|_{V_k})‖² = Σ_{j=0}^{j*(k)} λ_{m,k,j}‖g_{k,j}‖²   EXACTLY —
the annihilated modes are correctly omitted with zero contribution, and the
expansion over 0 ≤ j ≤ j*(k) is COMPLETE. Certified: check (B)/(B′) verifies the
full eigenvalue multiset AND that the zero-eigenspace dimension equals the
predicted kernel multiplicity on every layer of m = 10, 12.

**(b) The three-way split.** {0..j*(k)} = {0} ⊔ {1..j*(k)−H_m−1} ⊔
{j*(k)−H_m..j*(k)} partitions the index set, so Q = P1 + M + P2 with
- P1 (radial, j = 0): discharged o_W(m⁴) — DMR CITED (CB-30) + CB-28 (PROVED);
  riders F-DMR (no mod-W conditioning; the batch windows used endpoint
  differencing — compliant) carried;
- M = the (MJ) target sum (modes 1 ≤ j < j*(k) − H_m);
- P2 (terminal): CB-31 gives band total ≪ H_m⁴·E|g|² = (m³/log⁴m)·O_W(m) =
  O_W(m⁴/log⁴m). Inherits F-NORM (E|g|² ≪_W m is Lemma 9.1's normalization).

**(c) Is O_W(m⁴/log⁴m) enough? YES — CONFIRMED, with the exact reason.**
m⁴/log⁴m = o(m⁴) as d → ∞ at fixed W. The nested (MJ) currency is
lim_ℓ c_ℓ^{−2} limsup_d (·)/m⁴: the inner limsup is at FIXED W_ℓ, so
limsup_d P2/m⁴ = 0 for every ℓ, hence c_ℓ^{−2}·0 = 0 — the c_ℓ → 0 outer
normalization never sees P2 (or P1). Since limsup_d(A+B)/m⁴ = limsup_d A/m⁴
whenever limsup_d |B|/m⁴ = 0, we get, for EVERY ℓ:
  limsup_d Q/m⁴ = limsup_d M/m⁴    (exact equality of nested terms).
All three of M, P1, P2 are nonnegative (sums of λ‖·‖² with λ ≥ 0), so both
directions of the equivalence are clean: M ≤ Q always; Q ≤ M + o_W(m⁴).
**⚠ Rider (F-JOINT), new, registered by this audit**: the equivalence is proved
ONLY in the nested (iterated-limit) currency. Any future consumer wanting a
JOINT W = W(m) → ∞ form must re-audit the W-dependence of the constants in
P1, P2, D₀ against c_ℓ² — same trap genre as §112's C_var-vs-V* category error.

**Grade: PROVED** (bookkeeping + completeness, this audit's certificate),
**modulo** F-NORM (P2, D₀ inputs) and the CITED DMR package + F-DMR (P1).

---

## §2. TASK (2): Q = D₀ + D₁ + D₂ — exact census, multiplicities, shifts — PROVED

Position-side expansion: for y ∈ V_{k+2}, (T_m(g|_{V_k}))(y) = Σ_{{a,b}⊂supp(y)}
g(y − e_a − e_b), so ‖·‖² is a sum over ORDERED pairs of pairs ({a,b},{c,d}).
Classification by overlap, re-derived and certified ENTRY-BY-ENTRY on the Gram
matrix (check (A): (I_kᵀI_k)_{x,x′} = #{y ⊇ x ∪ x′}):

| overlap | pair geometry | Gram entry / multiplicity | shift ι(x′)−ι(x) |
|---|---|---|---|
| {a,b}={c,d} | x = x′ (diagonal) | C(m−k,2) | 0 |
| shared one | x′ = x − e_c + e_a (one-coordinate exchange, |x∪x′| = k+1) | m−k−1 | 2^a − 2^c |
| disjoint | x′ = x − e_c − e_d + e_a + e_b (two-coordinate exchange, |x∪x′| = k+2) | 1 | 2^a + 2^b − 2^c − 2^d |

- **Ordered-pair bookkeeping CONFIRMED**: the one-exchange multiplicity is the
  free choice of the shared index b ∉ supp(x)∪{a}: exactly m−k−1 values of y per
  ordered pair (x,x′); the two-exchange y is UNIQUE (y = x∪{a,b} = x′∪{c,d}).
  Total identity C(m,k+2)C(k+2,2)² = C(m,k)[C(m−k,2) + k(m−k)(m−k−1) +
  C(k,2)C(m−k,2)] certified on every layer (check (E)). The double sum is over
  ordered pairs, so D₁, D₂ as defined (sums over ordered exchange pairs) need
  no factor 2; for real g they are real automatically.
- **Shift identifications CONFIRMED** (check (D), every exchange pair, integer
  embedding ι): one-exchange ⟹ 2-power DIFFERENCE family; two-exchange ⟹ the
  4-power family 2^a+2^b−2^c−2^d — EXACTLY Window 1 §7.3's endangering family,
  now attached to the W-tricked, β_W-centered g (the 1/2048 = (1/8)²Var(μ₃)
  certificate, CB-29, is precisely the statement that the W-trick recenters
  this family's p = 3 defect).
- **Three-way energy identity** ‖T_m(g|V_k)‖² = Σ_j λ‖g_{k,j}‖² = D₀-census +
  (m−k−1)·S₁ + S₂ certified with independent code paths on random integer
  fields, exact integer agreement (check (C)).
- **D₀ = O_W(m³) CONFIRMED (P3)**: D₀ = 2^{−m}Σ_{k∈K_m} C(m−k,2)Σ_{x∈V_k}|g(x)|²
  ≤ max_{k∈K_m} C(m−k,2)·E|g|² ≪ m²·O_W(m) = O_W(m³) (F-NORM). Consistency:
  tr(I_kᵀI_k) = C(m,k)C(m−k,2) = Σ_j λ_j·mult_j certified (check (F)) — the
  diagonal is the whole trace, i.e. a mean-zero-correlation ("random-sign") g
  would make Q ≍ D₀ ≍ m³: the HL-heuristic headroom below m⁴ is one full power.

**Grade: PROVED** (exact identity; certificate exhaustive at small scale).
Restriction to k ∈ K_m is per-layer and commutes with everything.

---

## §3. TASK (3): THE FRONTIER RESTATEMENT (adopted) + reconciliation with §109/§112

**FRONTIER RESTATEMENT of record.** With D₁, D₂ the ordered one-/two-coordinate
exchange correlation sums of the W-tricked centered prime field g_{d,W} on the
central layers (multiplicities m−k−1 and 1, position-side, pre-completion):

> **Full (MJ) ⟺ lim_ℓ c_ℓ^{−2} limsup_d (D₁(d,W_ℓ) + D₂(d,W_ℓ))/m⁴ = 0.**

Proof of the equivalence = §1 (Q ≡ M nested) + §2 (Q = D₀+D₁+D₂ exact, D₀
nested-vanishing at O_W(m³)). Note D₁+D₂ = Q − D₀ ≥ −D₀ = −O_W(m³), so the
statement is genuinely about the upper side. **Grade: PROVED-modulo-riders
(F-NORM, F-DMR/CITED-DMR, F-JOINT)** — this confirms B4 of the digest
(76m11 (26)–(28) = 52m13 Lemma 7.2, convergent ×2) with the "LEMMA-CONDITIONAL"
label now made precise: the equivalence itself is proved modulo the named
riders; the dispersion statement on the right is the OPEN target (GAP).

**Sole-remaining-content claim — CONFIRMED AS A TWO-PART STATEMENT:**
(i) *Identification* (this audit): nothing besides D₁+D₂ remains — every other
piece of Q is discharged (P1 CITED, P2/D₀ PROVED-mod-F-NORM).
(ii) *Necessity* (B2's EXW barrier, **CONDITIONAL pending the B2 audit**): the
L² + diagonal + multiplier inputs alone cannot close the scale t ≍
m^{3/4}p(K)^{−1/4} — the barrier field's attained mass (¼+o(1))p_m(K)t_m⁴/m³
in M/m⁴ currency is dimensionally consistent with §2's trace identity (checked:
layerwise energy m·C(m,k), depth-r modes with λ ≈ ¼r⁴ give M/m⁴ ≈ ¼p(K)r⁴/m³,
= Θ(1) exactly at r = m^{3/4}p^{−1/4}). If B2 audits clean, EXW is the
(MJ)-analogue of W7: the exchange arithmetic MUST be spent.
Only with BOTH halves: the exchange correlations are the sole and unavoidable
remaining content of (MJ).

**Reconciliation with §109 (three-front synthesis) and §112 (triage rule).**
SAME OBJECT, SHARPER PRESENTATION — not a new object, and the audit applied §94
discipline to this identification: FABLE_JOHNSON_ROUTE §7.2 already derived
that the Johnson dispersion kernel is an association-scheme weighting of prime
correlations at digit-structured shifts whose diagonal-in-x part is the 4-power
family; B4 sharpens this to an EXACT identity in which the association-scheme
kernel COLLAPSES to three Johnson distances with explicit integer multiplicities
and no λ-weighting on the census side. The carry-coupling of §109 (s₂ is not
additive under the shifts — the Mauduit–Rivat obstruction) has not gone away:
it re-enters the moment any window COMPLETES the exchange sums to exponential/
character sums. What the presentation buys is OPTIONALITY: the exchange sums
can now also be attacked pre-completion (sieve/dispersion/variance technology
on two fixed sparse shift families) — a route the spectral phrasing hid.
§112's rule is UNCHANGED and re-affirmed: an exchange-dispersion window is a
mesoscopic Walsh/carry window ⟹ (MJ) ONLY, never double-counted with NTM
(the shift families are additive 2-power objects; no multiplicative structure;
the §112 kernel-distinctness datum ‖ĉ‖₁ ≍ N^{1/4} is untouched by this
re-presentation).

---

## §4. TASK (4): STRATEGIC MASS ACCOUNTING — what fraction of (MJ) remains open

"Fraction of the m⁴-normalized mass" is metric-dependent; all three honest
metrics computed. First the orthogonality check the task demands:

**Sub-band orthogonality/disjointness — CONFIRMED, closures ADD.** B1's strips
and B2's bands are index-sets of (k,j)-spectral blocks; distinct blocks are
orthogonal, so sub-band sums add and a union of finitely many closed bands is
closed (overlaps only over-count in the same direction — harmless for o(m⁴)
upper bounds). B3's prefix sector is NOT an index region but a sub-block per
(k,j): legitimate because U_{k,A_m} is T*_mT_m-reducing and Johnson projections
preserve it (digest B3, Filmus machinery — under its own audit), so
‖g_{k,j}‖² splits orthogonally into prefix + complement and the prefix part's
closure is a genuine subtraction. B3's j ≤ t_m sector is index-disjoint from
the terminal collars (low j vs j near j*). NO double-counting; and — as the
task warns — the complement of the closed union is NOT thereby closed: correct,
and §3's equivalence is what makes the complement's content exact.

**(a) Adversarial (worst-case budget) metric — the honest headline: 0%.**
Against the actually-available constraints (E|g|² ≪_W m, D₀ = O_W(m³)), the
closed collar/sector carries worst-case mass o(m⁴) BY CONSTRUCTION — counting
closed exactly what counting can close. The open deep bulk retains unchanged
adversarial capacity: a field with all its energy at depth r has M/m⁴ ≈
¼p(K)(r/m^{3/4})⁴/1 → up to ≍ m⁵/m⁴ = m at r ≍ m/2 (trivial CS cap on D₂ is
C(k,2)C(m−k,2)E|g|² ≍ m⁵/64). So the batch shaved NO positive proportion of
the adversarial m⁴-mass; it is STILL the full central bulk beyond the collar.
What changed (and it is the real prize): the counting boundary moved from
H_m = m^{3/4}/log m to the sharp critical scale (any o(m^{3/4}) at fixed W;
ε_ℓm^{3/4} nested; curved/adaptive up to ≈ m^{7/8}-genre on light layers), and
B2's barrier PROVES (pending audit) that no L²/diagonal/multiplier extension
can go further. The phase transition is now located and pinned, not pushed.

**(b) Direction-count metric: 1 − e^{−Θ(√m/·)} closed — almost everything.**
Per central layer, Σ_{j≤J} mult_j = C(m,J), so the deep modes j ≤ j*−R hold
C(m,j*−R)/C(m,k) ≈ exp(−2R²/m) of the layer's directions. At R = m^{3/4}/log m
this is exp(−2√m/log²m) (the original high-spin thinness, re-derived —
consistent with FABLE_JOHNSON_ROUTE §4(ii): terminal collar = low spin,
deep bulk = high spin); B1's enlargement to R = m^{3/4}/loglog m sharpens the
residue to exp(−2√m/(loglog m)²). B3's prefix shave adds 2^{t_m}−1 ≤ m^α
directions per layer out of the ≈ 2^{m(1−o(1))} remaining: an exponentially
negligible COUNT — but they are full-λ (λ ≍ m⁴) directions, i.e. per-(k,j)
fraction C(t_m,j)/C(m,j) ≈ (t_m/m)^j → 0 of the highest-capacity blocks.
**(c) Region metric (what a v2 window may skip): closed = the union
[terminal collar r ≤ o(m^{3/4}) fixed-W / ε_ℓm^{3/4} nested (B1)] ∪ [B2's
criterion bands Σ_k p_{m,k}B_{m,k}⁴ = o(m³), incl. thin/outer/curved] ∪
[j = 0 (P1)] ∪ [prefix sub-sector j ≤ t_m (B3)]. Open = everything else:
the deep central bulk minus a measure-zero sector.**

Summary answer to the task's question: the batch did NOT shave a positive
proportion of the (MJ) mass in the adversarial sense — it completed the
counting phase (sharp boundary + barrier + exact restatement of the residue).
That is a phase-portrait completion, not a mass reduction; the entire
arithmetic content is now concentrated, provably, in D₁+D₂.

---

## §5. TASK (5): (MJ)-v2 WINDOW-PROMPT DELTA (5 facts/walls to add)

1. **THE EXPLICIT TARGET (new headline).** State the frontier as the exchange
   dispersion, not the spectral sum: Q = D₀+D₁+D₂ exact; D₀ = O_W(m³) known;
   target = nested (D₁+D₂)/m⁴ → 0. D₁ = correlations of g_{d,W} at shifts
   2^a−2^c with weight m−k−1; D₂ = correlations at 2^a+2^b−2^c−2^d with weight
   1; central layers |k+2−m/2| ≤ L_m only; position-side, PRE-COMPLETION.
   Windows attack THIS object directly.
2. **THE D₁/D₂ ASYMMETRY (this audit's finding — new).** Trivial bounds:
   D₁ ≪ (m−k−1)·k(m−k)·E|g|² = O_W(m⁴) — D₁ needs only an o(1) AVERAGE
   relative cancellation (though it must beat c_ℓ^{−2} in nested form);
   D₂ ≪ C(k,2)C(m−k,2)E|g|² = O_W(m⁵) — D₂ is the core and needs a full
   m^{1+} saving, i.e. average correlation o(1/m) over the ≍ m⁴-member 4-power
   family. Partial credit: D₁ alone; or D₂ on restricted (a,b,c,d)-subfamilies.
   Existing partials: banked constant-level two-power-difference correlation
   upper bounds (route §7.4) speak to D₁; the S₂/Romanov Euler-product
   machinery (T1) computes the HL main term of D₂'s family — under CB-29's
   recentering the heuristic size of D₁+D₂ is O(m³) (diagonal-dominated):
   a full power of headroom. ANY unconditional power saving m^{4−δ} on
   D₁+D₂ closes (MJ) outright.
3. **THE EXW WALL (add as a named wall, pending B2 audit).** No proof via
   L² + diagonal + multiplier inputs alone can cross the collar scale
   t ≍ m^{3/4}p(K)^{−1/4}: any proposed (MJ) closure must consume arithmetic
   of the exchange shifts (DMR/character/sieve input on g), else it is
   barrier-refuted. The (MJ)-analogue of W7.
4. **DISCHARGED — DO NOT RE-PROVE (enlarged since v1).** j = 0 radial (DMR,
   endpoint-differenced); terminal collar r ≤ o(m^{3/4}) fixed-W and the
   critical strip ε_ℓm^{3/4} nested (B1); B2's criterion bands (thin/outer/
   curved layers); the prefix sector (top t_m free bits, √log m safe, m^α
   claim α < 1/2−2η₀ pending audit); the diagonal D₀. All riders carried:
   F-DMR (NO mod-W conditioning — endpoint differencing mandatory), F-NORM,
   F-ALLD, J2 (joint-modulus only, no tensorization over primes of W),
   η₀ < 1/4, and NEW **F-JOINT** (§1c: nested currency only — no joint
   W(m) → ∞ claims without re-auditing W-constants).
5. **FRONT HYGIENE.** Exchange-dispersion windows are mesoscopic Walsh/carry
   (§112 rule 3): (MJ)-credit ONLY, never NTM; completion of the exchange sums
   re-imports the Mauduit–Rivat carry obstruction — flag any completion step
   explicitly; pre-completion sieve/dispersion routes are the new optionality.
   Grade on one-sided-wall provability (§109); no dial claims (dial-free).

---

## §6. GRADES, RIDERS, DIAL

| Item | Claim | Grade |
|---|---|---|
| (1) SVD completeness + kernel handling | expansion over 0 ≤ j ≤ j*(k) complete; λ = 0 above j* | PROVED (certified every layer, m = 10, 12) |
| (1) P2 sufficiency | O_W(m⁴/log⁴m) = o(m⁴) fixed-W; contributes 0 nested | PROVED (with F-JOINT rider registered) |
| (1) P1 discharge | j = 0 radial o_W(m⁴) | CITED (DMR/CB-30 + CB-28; F-DMR) — unchanged |
| (2) Census identity Q = D₀+D₁+D₂ | multiplicities C(m−k,2)/(m−k−1)/1; shifts 2^a−2^c, 2^a+2^b−2^c−2^d | PROVED (entry-exhaustive certificate) |
| (2) D₀ = O_W(m³) | trace currency confirmed | PROVED modulo F-NORM |
| (3) Frontier restatement | full (MJ) ⟺ nested (D₁+D₂)/m⁴ → 0 | PROVED-modulo-riders (F-NORM, F-DMR, F-JOINT) |
| (3) Sole-content necessity half | EXW barrier | CONDITIONAL (pending B2 audit) |
| The dispersion itself | nested (D₁+D₂)/m⁴ → 0 | GAP — the (MJ) target |

Riders carried forward: F-NORM, F-DIAG, F-DMR, F-ALLD, F-JOINT (new), J2,
η₀ < 1/4, β_W/F_HL identification fence, Walsh-blindness fence (CB-32).
Script of record: `FABLE_B1MJ_EXCHANGE_AUDIT_check.py` (ALL CHECKS PASS, exit 0).
**DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED** (this front is disjoint
from the critical path; nothing here touches the dial's chain). NO PUBLISHING —
vault only.
