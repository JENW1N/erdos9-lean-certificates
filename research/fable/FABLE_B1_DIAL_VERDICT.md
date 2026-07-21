# FABLE_B1_DIAL_VERDICT — adjudication of the batch-1 dial audit (four deliverables + the A6 conversion conflict)

**VERDICT: ALL FOUR AUDITS ACCEPTED. Bank list of 11 PROVED entries + 1 wall + 2 cross-references adopted (§3). CONVERSION DECISION (maximum skepticism): the A6-repaired table is VERIFIED as conditional bookkeeping and the class-II family input is RESOLVED — but the new thresholds are NOT ADOPTED as operative. DC's γ₀ = 13/30 and DD's η₀ = 53/65 REMAIN THE OPERATIVE GRADING THRESHOLDS; the repaired pair (5/18 on γ, 3/5 on η) is REGISTERED-PENDING behind two named gates (§2.4), with a mandatory interim HOT-band flag rule so no in-between window is silently under-graded. DIAL: b\* = 30/13 at σ = 7/10, c\* = 2/15 — UNMOVED.**

(2026-07-21, session b3ba2db7, fail-closed dial-verdict adjudication per FABLE_BATCH1_TRIAGE
Part A. Sources read IN FULL this session: FABLE_BATCH1_TRIAGE.md Part A; MATH_NOTES §107
(Theorem DC, γ₀ = 13/30, four-corner), §111 (Theorem DD + reprice rule + DD-E1), §115 (6-gate,
η(CD4) = 0), §116; FABLE_DENT_VERDICT.md; FABLE_DD_AUDIT.md; and the four audit deliverables:
FABLE_B1_OCCUPANCY_AUDIT.md (6936 checks), FABLE_B1_SHIFT_SLICE_AUDIT.md (63/63),
FABLE_B1_WALLS_AUDIT.md (36/36), FABLE_B1_CONVERSION_AUDIT.md (80/80). Independent instrument:
`FABLE_B1_DIAL_VERDICT_check.py` (vault; scratchpad original `b1_dial_verdict_check.py`) —
FRESH script, no code shared with any audit script, exact Fractions, breakpoint-exact
piecewise-linear sups: **ALL 134 CHECKS PASS**. Mission normalizations as tasked. §94
discipline: no glued identifications; every re-derivation below is from the displays, not the
audits' conclusions. THE DIAL DOES NOT MOVE IN THIS WORKFLOW. Vault only.)

## §0. VERDICT TABLE

| audit | scope | verdict |
|---|---|---|
| A1+A2 (OCCUPANCY) | occupancy, capacity, excess-depth, X^{3/26}, all-shallow, novelty | **ACCEPTED** — binding arithmetic independently re-verified exact (§1.1) |
| A3+A4 (SHIFT_SLICE) | common-shift polarization, rank-one floor, resonant slice, composition | **ACCEPTED** — incl. the vacuous-composition finding and both riders |
| A5 (WALLS) | W12/AB, terminal exclusions, HS identity, zero-slack | **ACCEPTED** — W12/AB banked as a new wall; Frobenius exclusion correctly deduplicated to W10 |
| A6 (CONVERSION) | b(γ) = 30/(8+18γ) table vs Theorem DC | **ACCEPTED AS AUDITED** (gap B1-F1 real, repair B1-R1 correct — both independently re-derived §1.2–1.3); **threshold adoption WITHHELD** (§2) |

**DIAL: b\* = 30/13 at σ = 7/10, c\* = 2/15 — UNMOVED.** All 13 windows, all four audits, and
this adjudication agree: every dial-relevant statement in the batch is conditional (on
(G_off^γ) or (6.6)_η), and 𝒟\*′ blocks proving either hypothesis at any γ > 0, η > 0
(§107/§111/§115 — η = 0 is a PROVED-grade structural floor). Nothing here is a dent.

## §1. Independent re-verification record (fresh script, exact fractions)

### 1.1 The binding X^{3/26} arithmetic (A2) — CONFIRMED EXACT

At M = X^{10/13}, V = X^{7/13} (σ = 7/10), R = X^{9/13}, θ = 1/2, Q ≤ 2X:
H = M²/V² = X^{6/13}, q₁ = V²/M = X^{4/13};
Σ2^{ρ/2} ≪ X^ε max(R², RQ^{1/2}H^{1/2}, RQ/q₁) = X^ε max(X^{36/26}, X^{37/26}, X^{36/26})
= **X^{37/26+ε}**; F6-generic X^{1/2}R^{3/2} = X^{40/26}; **saving X^{3/26} EXACT**, with the
structural identities saving = (1−θ)(R−H) = 3/26 and R−H = Q−M = 3/13 (gain = (R/H)^{1−θ}).
Budget sensitivity (B1-N1) re-verified: without the 2X budget (Q_I ≍ V² = X^{14/13}) the total
is X^{38/26} — saving 3/26 per-interval (F6 at Q_I^{1/2}R^{3/2} = X^{41/26}), 2/26 ambient.
d = 0 occupancy reproduces R = X^{9/13}; the F6-sharpness single-cell adversary caps at
X^{6/13} < R (the novelty separation); M²Q_I/V⁴ = X^{5/13} ≤ H at the binding square. All
exact-fraction (script Part A). The occupancy audit's §6 table is CORRECT in every entry.

### 1.2 The conversion endpoints (A6) — CONFIRMED EXACT

Classical peaks 3(k+1)/(5k+3) at ν = 5/(5k+3): (5/13, 9/13), (5/18, 2/3), (5/23, 15/23);
ν_L = 5/(8+18γ), common value 9/(8+18γ); ties 9/13 at γ = 5/18 and 3/5 (⟹ b = 2) at γ = 7/18;
b(γ) = 30/(8+18γ) with c\* = (7−18γ)/15; k = 2 cut threshold (5/26)/γ < 9/13 ⟺ γ > 5/18
EXACT; rebalance y(γ) = (5/4)(1−9/(8+18γ)) with y(5/18) = 5/13, y(7/18) = 1/2, monotone;
b₀ = 30/13 reconstruction (balance 1−4y/5 = 9/13 at y = 5/13) reproduces §79's exact row;
class-II exponent identity 1+2y−14y/5 = 1−4y/5; all six table rows and c\*-values; the
DC-comparison 30/(8+18γ) < 1/γ ⟺ γ < 2/3 and strict-min improvement incl. γ = 9/20
(new 2 < DC's 20/9). η-axis: cut-uniformity η > 3/5 for every k (tie identity verified at
k = 2,3,4,7); e(η) = 9/(10η+7); tie 30/13 at η = 3/5 = 39/65 (drop 14/65 from 53/65); b = 2
at η = 4/5; y(3/5) = 5/13, y(4/5) = 1/2; all rows; powered-DD branch-2 identity
kν(3−η) + 1 − (14/5)kν = 1 + kν(1/5−η). (Script Parts C, D.)

### 1.3 B1-F1 and B1-R1 — independently re-established by a DIFFERENT method

My script implements a breakpoint-exact piecewise-linear sup (all pairwise line
intersections of {3kν/5, 1−2kν/5, premise-priced decreasing branches}, k ≤ 30, evaluated in
exact Fractions over [1/10, y]) — an implementation independent of the conversion audit's:

- **B1-F1 CONFIRMED:** squared-only consumption gives class-I sup = 2/3 (the uncut k = 3
  peak) at γ ∈ {1/3, 7/20, 13/36, 7/18} — the digested table FAILS there; and sup =
  9/(8+18γ) at γ ∈ {2/7, 3/10, 11/36} — the squared-only route IS complete below 11/36.
  Breakpoint 9/(8+18γ) = 2/3 ⟺ γ = 11/36 exact.
- **B1-R1 CONFIRMED:** all-powers consumption (k ≤ 30) gives sup = 9/(8+18γ) EXACTLY at all
  seven test points spanning (5/18, 7/18], and 9/13 at the γ = 5/18 tie. Cut-peak thresholds
  (k+3)/(6(k+1)) decreasing (5/18 > 1/4 > 7/30), cut-peak values 3(k+1)/(6(k+1)γ+4k)
  strictly decreasing in k (max at k = 2), floor tie at γ = 7/18 — all exact.
- **η-analogue CONFIRMED:** sup = 9/(10η+7) exactly at η ∈ {5/8, 2/3, 7/10, 3/4, 31/40},
  9/13 at the η = 3/5 tie.

## §2. THE CONVERSION DECISION (maximum skepticism)

### 2.1 The class-II family input — RESOLVED (the task's named gate)

The cited R_II ≪ X^{1+ε}Y^{−4/5} is NOT an L-function fourth moment with conductor-scope
exposure: it is the discrete hybrid MVT applied to the SQUARED length-Y class-II polynomial —
R_II·Y^{14/5} ≪ X^ε(Q_I + Y²)·Y² with Q_I ≤ 2X, Y² ≤ X (y ≤ 1/2 holds on the whole rebalanced
range, endpoint equality at y = 1/2). Single-modulus orthogonality, valid at EVERY 2^j;
primitive/selected restriction is a nonnegative-term subset (the same positivity enlargement
the occupancy audit PROVED §94-clean with explicit constants); divisor-squared coefficients
absorbed at X^ε (Σd(n)² ≪ X^εY²). I re-derived it independently (§1.2, exponent identity) and
it reproduces the BANKED b₀ = 30/13 at the standing cutoff y = 5/13 — it is the standing
class-II machinery at a moved cutoff, nothing new. **Grade: PROVED (3-line derivation from the
A1 display; bank with A1 per the audit's recommendation).** So the task's conditional trigger
("if the class-II input is unresolved → CONDITIONAL, 13/30 operative") does NOT fire on this
ground. The verdict below withholds adoption on OTHER grounds.

### 2.2 What is now established about A6 (my concurrence)

(i) The window's table is correct CONDITIONAL bookkeeping **only as repaired**: as digested
(squared-only) it has a real gap on γ ∈ (11/36, 7/18) — independently re-established §1.3.
(ii) Repair B1-R1 (premise on ALL powers D^k, k ≤ O(1/δ₀) — same premise class by the
quantifier-uniform rider, powered systems verified mission-normalized in CONVERSION_AUDIT
§2(i): coefficients Σ|c|² ≪ X^εM by divisor bound, same rows, σ preserved, same Q_I) restores
the full table. (iii) DC-reconciliation lane (a) is CORRECT: the route is a pointwise-in-length
min of two chains binding at different lengths — a configuration outside DC's own corner sweep;
DC is non-optimal there, not wrong; no DC corner caps the gain (30/(8+18γ) < min(30/13, 1/γ)
strict on the whole open range — verified). (iv) The η-analogue is correct arithmetic of the
same kind.

### 2.3 Why the new thresholds are NOT adopted today — three grounds

1. **Second-confirmation discipline (the audit's own demand, and the house precedent).** The
   repaired table is audit-derived (B1-R1 is the conversion auditor's theorem, not the
   window's), from a digest whose full window texts are unavailable. The DD precedent required
   a separate independent workflow before §111 banked 53/65. My §1.3 re-derivation is a
   genuine independent check (fresh method, fresh script) — but it lives in the SAME session
   family as all four audits; the conversion audit itself demands "fresh session, no shared
   script" and I do not count myself as that. B1-F1's existence is exactly why: this chain
   genre hides corner gaps (an uncut non-binding peak), and it was caught only on the first
   independent pass. A price list that will grade EVERY future window gets a genuinely fresh
   second pass first.
2. **The σ-strip version is not executed.** DC's 13/30 came with the full four-corner strip
   analysis (paying window (2−3γ, 3γ−3/5), degeneracy at γ₀ — re-verified in DENT_VERDICT §2);
   DD's 53/65 came with the strip-peak record computation (crossing quadratic, σ\*-witnesses —
   FABLE_DD_AUDIT §1). The A6-repaired table is a σ = 7/10 POINT statement plus a continuity
   remark (CONVERSION_AUDIT §3 scope note (ii)). The record consequence (strip-peak of
   min(b₀(σ), b_new(σ))) needs the executed σ-neighborhood version before 5/18 can carry the
   same operative weight as 13/30. This is the concrete mathematical gap between REGISTERED
   and OPERATIVE.
3. **Fail-closed asymmetry.** A wrongly-adopted cheaper list mis-grades every future window
   toward false dial-relevance (fail-open); a kept-expensive list plus the §2.5 HOT-band rule
   loses nothing (fail-closed). Under maximum skepticism the asymmetry decides.

### 2.4 The decision

- **OPERATIVE (unchanged): γ₀ = 13/30 (Theorem DC), η₀ = 53/65 (Theorem DD).** The §111
  reprice rule keeps its thresholds today.
- **REGISTERED-PENDING: the repaired pair γ₀′ = 5/18, η₀′ = 3/5** (with b = 2 at γ = 7/18 /
  η = 4/5, tables §5 of CONVERSION_AUDIT — arithmetic verified §1.2–1.3). Adoption gates:
  **(G1)** a fresh-session independent confirmation (no shared scripts, working from the
  digest + bank only) of B1-R1 and the two tables; **(G2)** the executed σ-strip version
  (general-σ analogue of §1.2's machinery with the strip-peak record computation, DC/DD
  style). On (G1)+(G2): adopt 5/18 and 3/5, supersede DC/DD as prices on their ranges
  (record = min), update §111's reprice-rule thresholds, and reprice DD's milestone witness
  (η = 13/15 > 4/5 then yields b = 2 at σ = 7/10 itself, not 9/4 at 11/15).
- **INTERIM HOT-BAND RULE (mandatory, fail-closed both directions):** any incoming window
  landing γ ∈ (5/18, 13/30] or η ∈ (3/5, 53/65] is graded "UNMOVED under the operative
  thresholds" AND flagged **HOT-PENDING-CONVERSION** (it would be dial-relevant under the
  registered table). Both bands are nonempty (5/18 < 13/30, 39/65 < 53/65 — verified). No
  such window may be filed as routine.
- The un-audited cheaper claims in the digest's convergence note (the "1/3" cruder window —
  consistent, weaker; the "1/4" fixed-point version — CHEAPER than 5/18 and unexamined) are
  NOT adopted and NOT registered; the 1/4 claim is flagged un-adjudicated residue (would need
  its window text; fail-closed: ignored).

## §3. THE BANK LIST (adopted on acceptance of this verdict)

Grades per house scale. "Windows" = independent batch windows converging on the statement
(per the MV-9 digest), "+audit" = the audit's script-certified verification.

**B1-BANK-1 (A1 occupancy + polarization capacity) — PROVED.** For mission value-selected
systems, 0 ≤ d ≤ j−2, a odd mod 2^d: R(d,a) ≪_ε X^ε(M²/V² + MQ_I/(2^dV²)), trivial cap
Q_I/2^{d+1}; at 2^d ≍ q₁ = V²/M: H = max_a R(d,a) ≪ X^εM²/V² under riders V² ≥ q, U ≤ V²/q,
V² ≤ qM/4 (B1-N3; all ample at binding). Proof: Postnikov/LTE (primitive ⟺ A odd), cell↦dual
bijection mod 2^{j−d} (both parity bookkeepings right), hybrid mean square with constants
(2+(log 2M)²)(φ(c)(1+U)+4M(1+log 2M)), positivity-only enlargement (§94-clean).
Windows: ≥8 convergent + audit (6936 checks).

**B1-BANK-2 (A2 excess-depth energy + split form + binding saving) — PROVED.**
E_θ(K) ≪_θ X^εR[(M²/V²)2^{θK} + MQ_I/V²]; Σ_{i≠j}2^{θρ_ij} ≪ X^ε[R² + RQ^θH^{1−θ} + RQ/q₁];
binding (θ = 1/2): X^{37/26} vs F6-generic X^{40/26} — saving X^{3/26} = (R/H)^{1−θ} EXACT.
Reading notes carried: B1-N1 (Q ≤ 2X is an imposed budget at binding; without it X^{38/26},
saving 3/26 per-interval / 2/26 ambient), B1-N2 ((11)-variant needs K capped at polarization).
Windows: ≥5 convergent (2 with identical binding exponents) + audit + this file (§1.1).

**B1-BANK-3 (all-shallow limitation) — PROVED (in-model).** R distinct odd classes mod 2^k
(2R ≤ q/4) make ALL R(R−1) off-diagonal pairs shallow; every positive depth-kernel functional
sits at its generic R²-value there while in-model Gram mass sits at the 𝒟\*′ cap — occupancy/
depth-energy machinery can NEVER bound G_off below R²Q_I^{1/2} nor yield (6.6)_η with η > 0.
Windows: all A1/A2 windows agree + audit.

**B1-BANK-4 (F6-scope split + F7 capacity upgrade + η-orthogonality rider) — PROVED.**
A1 strictly refines F6 on the value-selected class (F6's sharpness witness excluded: single
depth-(X/R) cell caps at X^{6/13} < R = X^{9/13}); F6 stays sharp ambient; F7's compulsory
capacity Q_IM²/V⁴ upgraded consistency → unconditional theorem; W6 untouched. RIDER (grading):
A1/A2 feed NO (6.6)_η fragment at any η > 0 (shallow term forces η ≤ 1/10 at the F6 square,
η ≤ 0 at the Lemma-O corner — verified); never book X^{3/26} as η-credit; not a γ-dent either
(B1-BANK-3). Windows: 1 (F7 remark) + audit.

**B1-BANK-5 (A3 common-shift polarization) — PROVED.** With q₁′ = largest 2-power ≤
min(q, V²/(4C_ηX^ηM)): ∃ h ≠ 0, |h|q₁′ < M with ℜΣ_{i≤R}Σ_n b_{n+hq₁′}b̄_nχ_i(n+hq₁′)χ̄_i(n)
((n+hq₁′)/n)^{−it_i} ≥ (7/8)RV²/M — pre-completion, system-wide, W4-compliant; bookkeeping
φ(q₁′)·(2M/q₁′) = M EXACT. Riders R-A3-1 (V² ≥ 8C_ηX^ηM ⟸ mission floor), R-A3-2 (strict
range). 2-power-ness load-bearing twice. Conditional partner (|C(h)| ≪ X^εQ_I^{1/2}R^{1/2}
⟹ R ≪ Q_IM²/V⁴ = F7 capacity) displayed, NOT proved. Windows: 92m33 (system form) + 91m59
(rowwise) + audit.

**B1-BANK-6 (coherent rank-one floor = DD tightness certificate) — PROVED.** B = DD\*/‖b‖² + C,
C ⪰ 0; G_off ≥ (R²V²/‖b‖² − G_diag)_+ ≍ R²V²/M for R ≫ M²/V² — a LOWER bound on every real
admissible system (detector-side complement of 𝒟\*′, not the same object, sharpens nothing);
combined with Cauchy, (6.6)_η self-limits R ≪ M^{3−η}Q_I/V⁴ = DD branch-2 FROM BELOW — DD's
rider-free Cauchy is unimprovable. No dial content (wrong direction). Windows: 91m59 + audit.

**B1-BANK-7 (A4 resonant-slice theorem) — PROVED given F4 (CITED + reproduced toy-scale).**
For v_s with v₂(v_s) = s, 1 ≤ s ≤ m−4: only exact-depth-s pairs survive; R_s(z) ≪_ε
X^εR(A₀ + B₀2^{−s}), A₀ = M²/V², B₀ = MQ_I/V²; deepest slice s = m−4: saving RATIO
X^{−2/15+ε} scope-uniform (64/q, q ≥ X^{2/15}); LEVEL X^{94/195} at the Q_I = X^{12/13}
corner only (FLAG F-A4-1; U-saturated level X^{124/195}). F4 structure independently
machine-reproduced (29k+ evaluations, zero violations, constant 2 = 2^{(j+s)/2} conversion,
SHARP). Direct summation retains R² at the hard scale (shallow layer unreachable — consistent
with B1-BANK-3). Windows: 88m26 (sole F3–F5 consumer) + audit.

**B1-BANK-8 (forced-depth structure lemma, supercritical-V scope) — PROVED-as-stated,
VACUOUS at binding.** If R ≫ X^εM⁴/V⁴ then P_s ≫ X^{−ε}(R²V⁴/M⁴ − CR)(q/2^s)^{1/2} at the
polarization depth; nonempty regime iff V > M^{3/4} (binding V = X^{7/13} < X^{15/26}).
Composition caveat C-1 (needs q > 64M) carried. Consumer: future V ≥ M^{3/4+δ} windows.
Windows: audit-derived (A3∘A4 analysis; the composition itself lands vacuously at X^{14/13}
vs the X^{4/13} capacity — blocks ranked: coefficient-removal bridge first, shallow layer
terminal).

**B1-BANK-9 (wall W12/AB — dyadic amplitude blindness) — PROVED; NEW WALL.** Bank entry text
as WALLS_AUDIT §1.5: bounded positive dyadic-block amplitude weights squeeze c²E_θ(1) ≤
E_θ(x) ≤ C²E_θ(1) termwise — the F6/W4 depth form retains X^θR^{2−θ} exactly; dyadic-block
amplitude information alone cannot supply W7's demanded selection input through any
positive-kernel route. Corollary clause: bounded-amplitude-geometry terminal templates
excluded (𝒟\*′ + shallow floor witnesses). FENCE: signed/phase weights and non-product
cross-pair weights NOT constrained (A2's own X^{3/26} is the live cross-pair witness).
Windows: 86m6 + others + audit.

**B1-BANK-10 (reciprocal-amplitude HS tool identity) — PROVED (tool).** w\*Bw = ‖Sb‖²
(w = A^{−1}D), tr S² = Σ|B_ij|²/(|D_i||D_j|) ≤ V^{−2}Σ|B_ij|²; spends V⁻² genuinely;
consumption converts ONLY through (6.6)_η (𝒟\*′ saturation ⟹ tr S² ≍ M²Q_I/V² best
unconditional) and is C6-fenced — reprice per §111; not an independent dent axis.
Windows: 86m6 batch + audit.

**B1-BANK-11 (class-II hybrid fourth moment) — PROVED (bank WITH B1-BANK-1).**
R_II ≪ X^{1+ε}Y^{−4/5} at every modulus 2^j, Y ≤ X^{1/2}: three lines from the A1 hybrid MVT
display applied to the squared length-Y polynomial (§2.1 above; CONVERSION_AUDIT §2(iv)).
This is the class-II leg of the standing b₀ = 30/13 (reproduces §79's balance at y = 5/13).

**Cross-references (no new numerals):** (a) fixed-pair-Frobenius terminal exclusion =
DUPLICATE-OF-W10 — one line under W10 ("quantified terminal-template form; witnesses (H, J)"),
per one-wall-many-currencies hygiene. (b) Zero-slack confirmation row: five exact rational
endpoint differences (Chen 3/221, 1/130, 1/39; Dickinson 383/4160; DKMS 19/104 — re-verified
§ script Part F), all strictly above 9/13; "Chen four terms at X^{8/13}" display and the
"fifth confirmation" count stay CITED-from-digest (WALLS_AUDIT flags, no defect).

**REGISTERED-PENDING (NOT bank):** the A6-repaired conversion pair — γ-table
{30/13 (γ ≤ 5/18); 30/(8+18γ) (5/18 < γ < 7/18); 2 (γ ≥ 7/18)} with B1-F1/B1-R1, and the
η-table {30/13 (η ≤ 3/5); 30/(10η+7) (3/5 < η < 4/5); 2 (η ≥ 4/5)}. Windows: 94m39 (route) +
three convergent one-block windows on γ > 5/18 ((7.5)/(7.6) ×2, (8.4)) + audit + this file's
independent sweep. Gates (G1)/(G2) per §2.4.

## §4. Cross-audit consistency (adjudicator's sweep)

- **A1/A2 vs §115:** the η-orthogonality finding (B1-BANK-4 rider) is exactly consistent with
  the PROVED-grade η = 0 structural floor — the batch's strongest positive results live
  entirely on the depth/γ side and cannot feed C2/C6. No tension.
- **A3's floor vs 𝒟\*′:** the rank-one floor is detector-side (lower bound), 𝒟\*′ model-side
  (upper-bound obstruction); the SHIFT_SLICE reconciliation (§2.3 there) is correct and its
  DD-branch-2-from-below consequence independently certifies FABLE_DD_AUDIT's tightness claim.
  Mutually reinforcing, no double-count.
- **W12/AB vs A2's saving:** no contradiction — the squeeze is row-weight-scoped, the X^{3/26}
  is cross-pair/depth-stratified; the walls audit itself wires A2 in as the live witness that
  the fence is placed correctly.
- **A4's corner flag vs A2:** F-A4-1 (level corner-specific, ratio scope-uniform) is carried
  into B1-BANK-7 verbatim; the deepest-slice level uses B1-BANK-1's occupancy at the SAME
  binding square re-verified in §1.1 — consistent.
- **A6 vs DC/DD:** lane (a) — different consumption chains of the same premise; record takes
  the min; DC/DD stand as prices of their own chains (nothing in this verdict re-grades them).
  The two-step γ = η/2 map remains invalid off R ≍ M (both audits agree); the η-analogue's
  3/5 was derived directly, not through it.
- **Digest caveat (uniform):** all window-attributed content is graded AS DIGESTED (MV-9);
  if any full window text surfaces and contradicts the digest, the affected entries revert to
  PENDING (standing rule, applies to every bank entry above; B1-F1 in particular is a gap of
  the route AS DIGESTED).

## §5. Fail-closed inventory

**PROVED this file (script-certified, 134/134, fresh instrument):** the §1.1 binding table
(37/26, 40/26, 3/26, both budget variants, cell-cap exclusion, d = 0 consistency); every §1.2
conversion endpoint on both axes; the §1.3 breakpoint-exact independent re-establishment of
B1-F1 (squared-only sup = 2/3 on the failing range, = 9/(8+18γ) below 11/36) and B1-R1
(all-powers sup = 9/(8+18γ), seven test points + tie) and the η-analogue (five points + tie);
DC/DD threshold cross-checks (13/30 window arithmetic, 53/65 exact, 2/39 overprice); A4's
94/195, 154/195 ≤ 184/195, 124/195; the five zero-slack differences; the composition landing
(M⁴/V⁴ = H² = X^{12/13}, landing X^{14/13}, capacity X^{4/13}, forced-depth vacuity
V < M^{3/4}); A3's integer bookkeeping; the η-caps 1/10 and 0; nonemptiness of both HOT bands.
**ACCEPTED:** all four audit deliverables with their verdicts, riders, flags, and reading
notes (B1-N1/N2/N3, R-A3-1/2, F-A4-1, C-1) carried into the bank entries verbatim.
**RESOLVED:** the class-II family-input question (PROVED-derivable; banked as B1-BANK-11).
**WITHHELD:** operative adoption of 5/18 (γ) and 3/5 (η) — REGISTERED-PENDING behind (G1)
fresh-session confirmation + (G2) executed σ-strip version; DC's 13/30 and DD's 53/65 remain
the operative thresholds of the §111 reprice rule; interim HOT-band flag rule in force.
**NOT adopted:** the un-audited "1/4" fixed-point threshold claim (un-adjudicated residue);
the "1/3" cruder variant (superseded by 5/18-pending). **REFUTED:** nothing (no audit finding
overturned; B1-F1 is a gap-and-repair, not a refutation of any banked object). **NOT claimed:**
any dent on any axis; any (6.6)_η or (G_off^γ) progress (𝒟\*′ blocks both); any change to
DC/DD/W6/W7/W10/POL-SAT/L1; any (MJ)/census statement; any dial motion.

**Ledger owed on acceptance:** (a) bank B1-BANK-1..11 + W12/AB + the two cross-reference
lines; (b) register the pending conversion pair with gates (G1)/(G2) and the HOT-band rule as
a standing triage instruction; (c) launch (G1) as a fresh-session workflow (digest + bank
only, no shared scripts) and (G2) as a strip-computation workflow; (d) point A4's consumer at
FABLE_B1_OCCUPANCY_AUDIT for its Σ2^{θρ} input; (e) §116's "HOT ITEM" row updated to cite
this verdict.

Script: `FABLE_B1_DIAL_VERDICT_check.py` (vault; = scratchpad `b1_dial_verdict_check.py`),
ALL 134 CHECKS PASS.

**DIAL: b\* = 30/13 at σ = 7/10, c\* = 2/15 — UNMOVED. NO PUBLISHING — vault only.**
