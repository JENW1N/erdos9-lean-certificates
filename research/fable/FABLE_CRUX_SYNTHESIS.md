# FABLE_CRUX_SYNTHESIS — THE definitive POL-FRAME mass-accounting crux: the six formulations adjudicated, the canonical statement pinned
(2026-07-21, session b3ba2db7, synthesis task on MATH_NOTES §90(D). Sources read IN FULL this
session: MATH_NOTES §86–§90, FABLE_POLFRAME_SPEC2.md, FABLE_TKCOMP_ATTEMPT.md,
FABLE_SCOPE_REGIMES.md, FABLE_B6MOD_AUDIT.md, FABLE_EXACT_IDENTITIES.md (headline+§0).
NOTE the windows' full texts are NOT in the workspace (only the §89/§90 ledger compressions
+ SPEC2's formalization of (i)); every claim below about a window formulation is graded
against what the compression pins, with currency ambiguities FLAGGED, never silently resolved.
New numerics: `crux_synthesis_check.py` (session scratchpad) — 6 check families, ALL PASS
(exact expansion identities in Z and Z[√2]; Jacobi-eigenvalue PSD certification; the
column-energy identity, triangle route, SUP⟹HS on 30 random frames; the three witness
families at |Ω| = 2¹², R = |Ω|). Grades fail-closed: PROVED / PROVED-numerics / CONDITIONAL
/ GAP / REFUTED. Verification on the FULL object; the expected answer never used as input.
DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — not touched. NO PUBLISHING — vault only.)

## §0. VERDICT UP FRONT

**The canonical POL-FRAME mass-accounting target is the COLUMN-ENERGY bound (CE), display
§4.1 — the ledger's §90(D) guess is CONFIRMED, and it is now a theorem-backed choice, not a
preference.** The six formulations are NOT six statements of one condition: they form a
strict lattice (§3.6 diagram) whose unique weakest sufficient node is (CE) = the θ=1
Hilbert–Schmidt endpoint of (iv) = formulation (v), with (i) PF-1, (ii) Moyal/common-
envelope, and (iv)'s θ=1/2 sup endpoint all STRICTLY stronger, (iii) endpoint-factorization
INCOMPARABLE (a parallel sufficient route, not a weakening), and (vi) O(1)-tensor NOT a
sufficient condition at all (it is a proved normalization fact that locates the loss; its
"no-collapse" completion is REFUTED as an independent route — §3.5).

Five findings of independent value:

1. **(BU) BAND-UNIFORMITY LEMMA (PROVED in consumed scope — §1.3): in every configuration
   the b = 2 consumption actually uses (the three U₀-cases of SCOPE_REGIMES §1, height-
   recentered), the per-vector band sizes are UNIFORM: N_i ≍ |Ω| for every row.** SPEC2's
   feared concentration factor (1+U)/(1+|t_i|) is O(1) throughout the consumed range: in
   case 2 because Q_I ≍ V², in case 1 because X ≤ V², in case 3 because U₀ = 1. SPEC2 §5's
   τ-ledger re-run therefore REDUCES to the recentering-legality paragraph proved here.
   SPEC2 open item 4 is CLOSED-IN-SCOPE (its general-U form remains open and is never
   consumed).

2. **The L⁴ SANDWICH (PROVED, one line each — §3.2): (CE) is squeezed by per-row L⁴-
   flatness: uniform row-L⁴ ⟹ (CE) ⟹ average row-L⁴, and the loss in the reverse
   direction is a row-index Cauchy = exactly R^{1/2} — the master gap's shape reappears
   INSIDE the crux lattice.** The honest per-row form of the crux is L⁴ (not L∞): PF-1's
   L∞-flatness is polynomially stronger than what (CE) needs from each row.

3. **W6 CHECK PASSES EXACTLY (§6): the corpus's own ordinary large sieve (TKCOMP Lemma O)
   evaluates in (6.6)-currency to Σ_{i,j}|G_ij|² ≪ X^ε M·(Q_I R) — precisely M × the flat
   level Q_I R, whose square root is the missing M^{1/2} ( = R^{1/2} at the crossover
   R ≍ M, TKCOMP §7.1).** The ledger's "ordinary large sieve = MR² column energy; W6's
   loss IS column-energy loss" is verified against banked objects, and the (6.6) target is
   shown to be the JENSEN FLOOR of the G_off target — zero slack in the connecting Cauchy,
   matching the §86(6)/B6MOD zero-slack corner.

4. **D11 kills every sufficient node of the lattice (§5), each by the MAXIMAL factor** (up
   to X^ε): PF-1 by N_i, SUP by |Ω|, (CE)/HS by |Ω|, CE-sup by |Ω|, the (ii)-capacity
   clause by R, the (iii)-factorization by q^{1/2} per entry on ≍ R² pairs. The single-
   point-of-failure structure of SPEC2 §2.4 extends to the whole lattice: ALL selection/
   detector input lives at or above (CE); no formulation admits the counterexample; none
   is "wrong" in the task's sense.

5. **Two normalization defects in the §90 compressions, caught and repaired (§3.3, §3.4):
   (a)** window C's depth-weight display "Σω_ij x_ix_j ≪ R^{1/2}Σx²" is currency-
   inconsistent as printed (indicator test, one line); the reading forced by Theorem F and
   by the PSD theorem's own exponent form is ω_ij = 2^{δ_ij/2} UN-normalized with the
   2^{θK} cap factor RETAINED and the cap pinned at 2^K ≍ q₁(1+U) — under that reading
   (iii)'s numerology closes EXACTLY at the zero-slack corner (§3.3, exact exponents).
   **(b)** window D's θ=1/2 "pairwise sup" endpoint is NOT weaker than the HS endpoint —
   it implies it (SUP ⟹ HS, one line) and is strictly stronger (witness at the critical
   configuration R ≍ |Ω|, certified numerically).

Status: (CE) is GAP/OPEN (it is the crux — nothing here proves it); everything wired
around it is PROVED or carries a named banked/open rider. Dial: UNMOVED.

**[2026-07-21 LATER: §96 RECONCILIATION APPENDED — see §9. The lattice gains the
phase-structural node LPP = formulation (vii), the Hadamard fence, and the Lorentz
master inequality unifying §90(C)'s and §96(1)'s weighted depth-energy forms. (CE)
remains the canonical phase-blind target; the spec of record is now the TWO-SIDED
statement in §9.5.]**

---

## §1. The common frame, one currency, and the band-uniformity lemma

**1.1 Objects (all banked; counting normalization throughout — no E_x expectations, no
unit-mass rescalings; the E-currency of the §90 compression converts by the single rule
m²_E = |Ω|·m²_count, CE_E-target R² ⟺ CE_count-target R²/|Ω|).** Interval I of the
consumed family (SCOPE_REGIMES §1 table), height-recentered (§1.3); modulus q = 2^n;
capacity Q_I = q(1+U) with U = min(U₀,T), U₀ = max(1, V²/q); detector b with
Σ|b_n|² ≪ X^ε M; large-value rows W_I = {(χ_i,t_i)}, i = 1..R := R_I, 1-separated,
|D_i| ≥ V = M^σ ≥ M^{1/2+δ}; polarization scale q₁ ≍ V²/M (unsaturated scope q ≥ 2^C q₁
— the saturated interior is POL-SAT, SCOPE_REGIMES §2.4, NOT covered here); shifts
1 ≤ |h| ≤ H = M/q₁ ≍ M²/V²; quotient modulus c_h = q/(q₁2^{v₂(h)}) (B6MOD: the quotient
reading is the only one consistent with §86(6)); cells ω = (h,j); polarized coefficients
a_i(ω) in the PF-C normalization (SPEC2 §1.3), ‖a_i‖²₂ ≪ X^ε.

**1.2 The cell count, unified (PROVED, case bookkeeping from SCOPE_REGIMES §3.2).**

    |Ω| ≍ (M²/V²) · max(1, Q_I/V²)
        = Q_I M²/V⁴  in cases 2–3 (Q_I ≥ V²),   = M²/V² (atomic floor) in case 1.

**1.3 Lemma BU (band uniformity in consumed scope) [PROVED].** In every consumed
configuration, after the standard height-recentering, N_i ≍ |Ω| for EVERY i ∈ W_I.
*Proof.* (a) Recentering: for the interval at height t_c, write t_i = t_c + τ_i,
|τ_i| ≤ U. The common factor (1+hq₁/n)^{it_c} of the shifted-product weight W_{i,h}
(SPEC2 §1.2) is i-INDEPENDENT (h-dependent — absorbed per h into the envelope pair); its
phase derivative t_c hq₁/M² translates every row's j-band by the SAME center shift
≍ c_h t_c q₁h/M² per h; the residual per-row factor (1+hq₁/n)^{iτ_i} has phase derivative
≤ (1+|τ_i|)/M, giving band cardinality 1 + c_h(1+|τ_i|)/M about the common center — the
SPEC2 §1.3 display with t relative. (Coefficient ℓ²-mass and divisor-boundedness are
untouched: the recentering multiplies b_n by the unimodular n^{-it_c} — the same move the
banked hybrid MVT consumption uses, §82(4).) (b) Case arithmetic: c(1+|τ|)/M
= q(1+|τ|)/V². Case 2 (q ≤ V² ≤ X, U = V²/q): ≤ q(1+U)/V² ≍ (q+V²)/V² ≍ 1 ⟹ N_i ≍ H
≍ M²/V² ≍ |Ω| uniformly. Case 1 (V² > X, one interval, U = T, recentering vacuous):
≤ q(1+T)/V² ≍ X/V² ≤ 1, and the per-row center modulation stays within O(1) cells for the
same reason ⟹ N_i ≍ H ≍ |Ω| uniformly (the atomic floor #j = 1). Case 3 (V² ≤ q,
U₀ = 1): (1+|τ_i|) ≍ 1 for every row ⟹ N_i ≍ H·q(1)/V² ≍ qM²/V⁴ ≍ |Ω| uniformly. ∎
*Consequences.* (i) SPEC2's concentration factor |Ω|/N_i = (1+U)/(1+|τ_i|) is O(1)
in consumed scope; the fibre-Cauchy τ-ledger re-run (SPEC2 §5, open item 4) reduces to
this lemma plus the kernel-side wiring of §4.2. (ii) Band-relative flatness (repaired
PF-1) and uniform 1/|Ω|-flatness COINCIDE in consumed scope — the windows' uniform
accounting, wrong in general (SPEC2 §2.2 stands), is rehabilitated exactly on the
configurations the proof needs. FENCE: outside the three consumed cases (general U) BU is
FALSE in general; nothing here may be quoted at general U.

**1.4 The common per-row object (the task's parenthetical, answered).** All six
formulations are conditions on the MASS PROFILES π_i := |a_i(·)|² : Ω → [0,∞) — a family
of R nonnegative functions on the COMMON cell set. Every pairing below is doubly positive
(⟨π_i,π_j⟩ ≥ 0): no cancellation is available anywhere in the lattice — this is TKCOMP
(7.1)'s "absolute-value route" fact in profile currency, and it is why Jensen floors are
attained and why sup-column bounds suffice. The formulations differ ONLY in the regularity
demanded of {π_i}: per-row L∞ (i), common translate shape (ii), per-pair entry
factorization (iii), pairwise overlaps (iv-sup), aggregate overlap energy (iv-HS = v),
ℓ¹-budget only (vi).

---

## §2. The six formulations, pinned as conditions on {π_i}

With S(ω) := Σ_i π_i(ω) (column function), m²_ij := Σ_ω π_i(ω)π_j(ω) = ⟨π_i,π_j⟩ (pair
overlap; diagonal m²_ii = ‖a_i‖₄⁴), and the target (6.6): Σ_{i≠j}(Λ^off_ij)² ≪ X^ε R²/Q_I:

- **(i) FLAT+FIB** (§89 as repaired by SPEC2): PF-1 ‖a_i‖²_∞ ≪ X^ε‖a_i‖²₂/N_i ∀i
  [= X^ε/|Ω| in consumed scope, by BU] ∧ PF-2 (composed fibre ≤ 2, SPEC2 §3.4) ∧
  PF-3a/b (cusp share + ℓ²-permission) ∧ consumption re-run.
- **(ii) SC-ENVELOPE** (window B): a single envelope B with a_i = coherent samples (after
  the 2A shear), sampled-Moyal mass μ_RL·E(B)², SC1–SC5 factorization + capacity clause
  ‖Λ‖E·κ·L^{1/2} ≪ Q^{1/2}; one global Cauchy.
- **(iii) FACT** (window C): per-pair |E_ij| ≤ (kernel modulus)^{1/2}·ω_ij·√(μ_iμ_j)
  with partner-independent masses μ_i, Σμ_i ≪ X^ε R, ω the truncated depth weight;
  consumed through the PSD depth-energy theorem. Currency pinned in §3.3.
- **(iv) INT-θ** (window D): the Hölder family against F6-θ; endpoints
  SUP: max_{i≠j} m²_ij ≪ X^ε/|Ω|, and HS: Σ_{i,j} m²_ij ≪ X^ε R²/|Ω|.
  (Mid-θ members: the compression does not pin them; audit-pending, not used.)
- **(v) CE** (window D): Σ_ω S(ω)² ≪ X^ε R²/|Ω|, with the identity Σ_{i,j}m²_ij
  = Σ_ω S(ω)² and the sufficient sup-column form sup_ω S(ω) ≪ X^ε R/|Ω|.
- **(vi) TENS** (window E): pre-completion two-position tensor ‖T_r‖₂ ≤ φ(q₁)B²/|D_r|²
  = O(1) at q₁ ≍ V²/M. (Unconditionally PROVED per the window's own computation — it is
  the short-moment normalization φ(q₁)·(mass)/V² with q₁M ≍ V²; equivalently the §90(C)
  Parseval budget Σμ_i ≪ R. Not a hypothesis: a fact.)

The definitional identity behind (v) [PROVED; certified exactly on 30 random frames]:

    Σ_{i,j} m²_ij = Σ_{i,j} Σ_ω π_iπ_j(ω) = Σ_ω (Σ_i π_i(ω))² = Σ_ω S(ω)²   (Fubini).

So **(v) ⟺ (iv)@θ=1 — EQUIVALENT, unconditionally**; they are one node. NOTE the identity
FORCES the reading m²_rs = Σ_ω π_rπ_s (ℓ²-overlap); under an ℓ¹-overlap reading of window
D's masses the identity is false (Cauchy gives ≤ only) — flag for the full-text audit.

---

## §3. The implication graph — every edge proved, refuted, or witnessed

**3.1 Edges out of PF-1 (all PROVED, one line each; all use BU; all STRICT).**
With PF-1 + BU: π_i ≤ X^ε/|Ω| pointwise, ‖π_i‖₁ ≪ X^ε. Then:
- PF-1 ⟹ SUP: m²_ij ≤ (X^ε/|Ω|)²·|band_i ∩ band_j| ≤ X^{2ε}/|Ω|. ∎
- PF-1 ⟹ L⁴-uniform (each ‖a_i‖₄⁴ ≤ ‖a_i‖²_∞‖a_i‖²₂ ≪ X^ε/|Ω|). ∎
- PF-1 ⟹ CE-sup: sup_ω S ≤ Σ_i ‖a_i‖²_∞ ≪ X^ε R/|Ω|. ∎
- PF-1 ⟹ FACT's factorization below the cap: for flat rows the archimedean/detector
  factor of the entry obeys Σ_{ω∈B_ij}|a_i||a_j| ≤ (overlap)·X^ε/|Ω| ≤ X^ε√(μ_iμ_j)
  with μ_i := ‖π_i‖₁ — partner-independent. ∎
Strictness of all four: the disjoint-spikes family (row r all mass on its private cell;
R ≍ |Ω|) satisfies SUP, L⁴... no — it VIOLATES L⁴-uniform and SUP trivially holds
(m_ij = 0, i≠j); it satisfies CE-sup and CE while violating PF-1 by the factor |Ω|
[certified, C5(a)]. So PF-1 is strictly above CE-sup and strictly above (CE); for SUP and
L⁴ strictness, one concentrated row among flat rows violates PF-1 while SUP (overlaps
with a flat partner ≤ X^ε/|Ω| ∀ pairs — the concentrated row's overlap with a flat row is
≤ ‖π_flat‖_∞‖π_conc‖₁ ≤ X^ε/|Ω|) and the AGGREGATE conditions survive. ∎

**3.2 The L⁴ sandwich around (CE) [PROVED; certified C3/C4].**
- (L⁴-uniform ⟹ CE, triangle route): ‖S‖₂ = ‖Σπ_i‖₂ ≤ Σ‖π_i‖₂ = Σ_i‖a_i‖₄²
  ≪ X^ε R/|Ω|^{1/2} ⟹ Σ_ω S² ≪ X^ε R²/|Ω|. ∎  **The crux follows from per-row
  L⁴-delocalization alone — no cross-row hypothesis needed.**
- (CE ⟹ L⁴-average, diagonal restriction): Σ_i m²_ii ≤ Σ_{ij}m²_ij ≪ X^ε R²/|Ω|. ∎
- The gap between the two L⁴ forms is a row-index Cauchy: Σ_i m_ii ≤ R^{1/2}(Σm²_ii)^{1/2}
  — recovering uniform-strength from average-strength loses EXACTLY R^{1/2}, the same
  factor as the master gap (TKCOMP §7.1). The crux's internal geometry repeats the
  program's global geometry: aggregate-ℓ² statements are R^{1/2} cheaper than their
  uniform ℓ¹/ℓ∞ counterparts, and (CE) is the aggregate one.

**3.3 (iii) FACT — currency repaired, then placed [(a) PROVED; (b) PROVED-numerics-genre
exponent check; placement PROVED].**
(a) *The weight currency.* The §90(C) compression prints two displays that are jointly
inconsistent: "Σ_{i,j}R_θ(A_i,A_j)x_ix_j ≪_θ X^θ(Σx)^{2−2θ}(Σx²)^θ" and "at θ=1/2:
Σω_ijx_ix_j ≪ R^{1/2}Σx²". Indicator test x ≡ 1 on a generic (dyadically-spread) family:
LHS ≥ R² (every pair has ω ≥ 1 un-normalized) ≫ R^{3/2} = RHS of the second display; and
a normalized weight ω = 2^{(δ−K)/2} contradicts Theorem F's kernel magnitudes at shallow
depth. FORCED reading: ω_ij = 2^{min(δ_ij,K)/2} un-normalized, the 2^{θK} = 2^{K/2}
factor RETAINED (the first display, with X := 2^K the truncation height — NOT the
problem's X), so that (kernel modulus)^{1/2}·ω_ij = c^{1/2}2^{δ_ij/2} is EXACTLY the
Theorem F(iii) completed-pair magnitude Q_c/√c_pair at the quotient modulus (B6MOD §1c
reading; Q_c := c = q/q₁, c_pair = c/2^{δ_ij}). The PSD input itself is sound and now
BANKED: the expansion 2^{θmin(v,K)} = 1 + (2^θ−1)Σ_{k=1}^{K}2^{θ(k−1)}1_{v≥k} is EXACT
[certified in Z (θ=1) and Z[√2] (θ=1/2), all v,K ≤ 40/32 — C1], each congruence Gram is
PSD, hence R_{θ,K} is PSD [certified on 40 random 2-adic sets, min eig ≥ −10⁻⁹ rel — C2].
(b) *The cap and the zero-slack corner.* Consuming FACT through the first display needs
c^{1/2}2^{K/2}(Σ√μ·norm) ≤ Q_I^{1/2}R^{3/2}-shape ⟺ 2^K ≤ q₁(1+U) — the cap sits at the
diagonal-collar scale, deeper pairs going to the banked near-diagonal fence (Theorem
F(ii), O(1) partners). Exact check at the corpus's zero-slack corner (q = X, T ≍ 1,
M = X^{1/2}, σ = 7/10): c = X^{4/5}, 2^K ≍ q₁ = X^{1/5}, R = Q_IM²/V⁴ = X^{3/5}, μ_i ≍ 1:
c^{1/2}·2^{K/2}·R·R^{1/2} = X^{2/5+1/10+3/5+3/10} = X^{7/5} = Q_I^{1/2}R^{3/2} = X^{1/2+9/10}
— EQUALITY, zero slack. (iii)'s numerology is exactly consistent — a fourth independent
confirmation of the §86(6) capacity match.
(c) *Placement.* FACT ⟹ G_off ≪ X^ε Q_I^{1/2}R^{3/2} directly (bypassing the (6.6) form).
FACT vs (CE): **INCOMPARABLE.** FACT ⇏ CE: rows may stack overlaps on cells where the
KERNEL vanishes (Theorem F support is exactly {v₂(w) = δ}; off-support cells carry zero
kernel) — entries stay factorized-small while m_ij is maximal. CE ⇏ FACT: (CE) is
aggregate; one row concentrated within CE's tolerance breaks the per-pair factorization
with partner-independent μ's. Both are sufficient; the budget clause Σμ_i ≪ R is FREE
(Parseval, §90(C), = (vi)); the factorization clause is where its content lives, and
PF-1 ⟹ it (3.1) below the cap.

**3.4 (iv)'s endpoints [PROVED; certified C5(b), C6].** SUP ⟹ HS: Σ_{i≠j}m²_ij
≤ R²·max ≪ X^ε R²/|Ω|. ∎ STRICT at the critical configuration R ≍ |Ω|: the paired-stack
family (R/2 disjoint couples, each couple sharing a private cell) has off-diagonal HS at
the boundary R²/|Ω| ≍ R while SUP fails by the factor |Ω| [C5(b)]. **Answer to the task's
question: the θ=1/2 endpoint is NOT weaker — pairwise-sup is the STRONGEST pair-level
condition in the lattice below PF-1, and its "no common per-row object" advantage is
illusory (the m_ij are already overlaps of the common profiles π_i on the common Ω;
the common object is present in every formulation — §1.4).** With BU, the low-t
inapplicability threat to SUP (the analogue of SPEC2 Finding 1) does NOT materialize in
consumed scope: flat rows give m²_ij ≍ 1/|Ω|, so SUP is satisfiable with room; outside
consumed scope (general U) SUP inherits the Finding-1 disease — do not quote it there.

**3.5 (ii) and (vi) [(ii): CONDITIONAL placement; (vi): implication REFUTED].**
- (ii) ⟹ CE-sup ⟹ (CE), with the SC-capacity clause supplying the constant: a common-
  envelope coherent system's column function is Σ_r|B(·−c_r)|²-shaped; bounded sampled-
  Moyal mass μ_RL·E(B)² IS the statement that sampling multiplicity × envelope energy
  stays at the flat level — Moyal/Parseval for the B-system is the column-energy identity
  for coherent frames. Grade CONDITIONAL: the SC1–SC5 dictionary is not on disk (window
  text absent); the direction and strictness are clear (CE needs no common envelope —
  heterogeneous flat rows satisfy CE and no translate structure). (ii) vs (i):
  INCOMPARABLE (concentrated envelope + sheared-disjoint centers: (ii) ✓/(i) ✗;
  heterogeneous flat rows: (i) ✓/(ii) ✗).
- (vi): the O(1)-tensor bound is PROVED and coefficient-side FREE (it is the Parseval
  budget in tensor currency; it re-derives "the budget is not the gap"). **The proposed
  edge "(vi) + no-collapse packetization ⟹ (v)" is REFUTED as stated:** take R rows,
  ‖T_r‖₂ = O(1), completion INJECTIVE (no collapse whatsoever), all rows' packets on the
  same X^ε cells — (vi) and injectivity hold, (CE) fails by |Ω| (the D11 profile with a
  relabeled completion). Bare injectivity constrains the MAP; (CE) constrains the MASS
  DISTRIBUTION. The repair that makes it true — "no-collapse" strengthened to per-row
  cell-delocalization of the packetized frame — is precisely L⁴-uniform (§3.2), i.e. the
  crux itself restricted to the packet frame: (vi)+NC is not an independent route. What
  (vi) genuinely contributes: the loss is CREATED at the many-to-one completion collapse
  (pre-completion everything is O(1)) — the sharpest statement of WHERE the crux lives,
  and the reason the canonical statement is about the completed cell frame, not the
  short moment.

**3.6 The lattice (all edges above; strict unless marked ⟺).**

    (ii) SC-envelope        (i) PF-1 (+PF-2,3 riders)      [incomparable pair]
          \                /      |         \
           \              /       |          \
            v            v        v           v
           CE-sup      SUP     L⁴-uniform   FACT (iii)  [SUP, L⁴-unif, CE-sup mutually
              \          \       /            |          incomparable; FACT incomparable
               \          \     /             |          to the whole CE-chain]
                v          v   v              v
                 (CE) ⟺ HS ⟺ (iv)@θ=1 ⟺ (v)   G_off ≪ Q_I^{1/2}R^{3/2}
                    \                          ^
                     v                        /
                 L⁴-average            (CE)+riders ⟹ (6.6) ⟹ ─┘
                 [necessary leak — NOT sufficient: loses R^{1/2}, §3.2]
    (vi) TENS: unconditionally true; below everything; not a node of the sufficiency order.

**Equivalent: (v) ⟺ (iv)@θ=1 ⟺ HS ⟺ CE (one node — definitional identity §2).
Strictly stronger than (CE): (i), (ii), (iv)@θ=1/2/SUP, CE-sup, L⁴-uniform.
Incomparable: (iii) with the entire CE-chain; (i) with (ii); {SUP, L⁴-unif, CE-sup}
pairwise. Not sufficient: (vi), L⁴-average.**

---

## §4. THE CANONICAL CRUX

**4.1 Statement (CE) — the definitive POL-FRAME mass-accounting target; all
normalizations pinned; this display supersedes all six §90 phrasings.**

Let I be a consumed interval (SCOPE_REGIMES §1: U = min(U₀,T), U₀ = max(1,V²/q)),
height-recentered, in the unsaturated regime q ≥ 2^C q₁. Let W_I = {(χ_i,t_i)}_{i=1}^{R_I}
be 1-separated with |D_i| ≥ V ≥ M^{1/2+δ}, D_i = Σ_n w(n/M) b_n χ_i(n) n^{−it_i},
Σ_n|b_n|² ≪ X^ε M. Let q₁ ≍ V²/M, and let a_i : Ω → C be the polarized wave-packet
coefficients in the PF-C normalization (SPEC2 §1.3; ‖a_i‖²₂ ≪ X^ε), on the cell set
Ω = {(h,j) : 1 ≤ |h| ≤ M/q₁, j mod c_h}, |Ω| ≍ (M²/V²)·max(1, Q_I/V²). THEN:

    ┌─────────────────────────────────────────────────────────────────────┐
    │  (CE)      Σ_{ω∈Ω} ( Σ_{i∈W_I} |a_i(ω)|² )²  ≪  X^ε · R_I² / |Ω|   │
    └─────────────────────────────────────────────────────────────────────┘

Equivalently (identity, §2): Σ_{i,j∈W_I} m²_ij ≪ X^ε R_I²/|Ω|, m²_ij := Σ_ω|a_i|²|a_j|².
Sufficient (one line): sup_ω Σ_i |a_i(ω)|² ≪ X^ε R_I/|Ω|. Sufficient (one line, per-row):
‖a_i‖₄⁴ ≪ X^ε/|Ω| for every i. Jensen floor: Σ_ω S² ≥ (Σ_ωS)²/|Ω| ≍ R²/|Ω| — the target
is the floor times X^ε: **(CE) says exactly that the column function of the polarized
frame is L²-flat; nothing less suffices in this currency, nothing more is asked.**

**4.2 Wiring theorem [(CE) ⟹ (6.6), CONDITIONAL on three NAMED riders — no others].**
Λ^off_ij = Σ_ξ P_ij(ξ)K_ij(ξ), P_ij the Φ_ij-pushforward of a_iā_j·(unimodular phase).
Cauchy in ξ: |Λ^off_ij|² ≤ (Σ_ξ|P_ij|²)·‖K_ij 1_{supp P_ij}‖²₂, and Σ_ξ|P_ij|² ≤ 2m²_ij
by fibre-2 + in-fibre Cauchy. Summing against (CE):
    Σ_{i≠j}(Λ^off_ij)² ≪ X^ε (R²/|Ω|) · sup_{i≠j}‖K_ij1_supp‖²₂ ≪ X^ε R²/Q_I
PROVIDED:
  (R1 = PF-2, composed form) fibres ≤ 2 with the h-collision and near-diagonal factors
      composed — SPEC2 §3.4 (center-solve PROVED = Theorem PF-2a; composition OPEN, one
      page; intermediate-δ resolution ledger OPEN, SPEC2 §3.5);
  (R2 = KN, kernel-norm clause, subsuming PF-3b) ‖K_ij 1_{supp}‖²₂ ≪ X^ε |Ω|/Q_I —
      kernel ℓ²-flatness across strata at the quotient normalization. This is §78
      fork (b) (ℓ²-permission; the cusp's 2^{N/6} sup-inflation invisible in ℓ² by B5)
      PLUS the POL-γ transport dictionary (B6MOD §4) fixing the constant. Rank-1
      precedent EXACT: Theorem F(iii) Parseval (c/2)(Q/√c)² = Q²/2. OPEN at pre-Gram
      rank — the deepest item, unchanged in content, sharpened in statement;
  (R3 = scope) unsaturated q ≥ 2^Cq₁ (else POL-SAT, SCOPE_REGIMES §2.4 — REAL-CASE-OPEN
      interior; edges closed by S1/S2 there) and the consumed-interval table (BU §1.3).
Note PF-1 appears NOWHERE in the wiring: the coefficient-side input is (CE) alone. PF-3a
is absorbed: in the ℓ²(ξ)-consumption the cusp needs no coefficient-share lemma (that was
an artifact of the sup-consumption). This is a strict simplification of SPEC2's ledger:
its open items 1 & 4 are replaced by {(CE), BU(proved)}, its items 2, 3, 5 become
R1, R2, R3.

**4.3 Minimality [PROVED within the lattice].** Every other formulation is either
strictly above (CE) in the sufficiency order (§3.6), incomparable-but-not-weaker ((iii) —
and (iii) requires the SAME kernel riders plus per-pair structure), or insufficient
((vi), L⁴-average — the latter failing by exactly R^{1/2}). No condition strictly weaker
than (CE) in this lattice implies (6.6): (CE) is the Jensen floor × X^ε, and any weaker
column-energy level admits a profile family whose Λ-masses breach (6.6) through the same
Cauchy run backwards (the doubly-positive pairing has no cancellation to rescue it —
§1.4). **Canonical target for all future POL-FRAME strikes: prove (CE). Its Montgomery
guard (inherited from TKCOMP (7.2) + D11): coefficient-free (CE) is FALSE (D11, §5) —
any proof MUST consume the detector's atomic/lcm structure and the |D_i| ≥ V selection;
the SPEC2 §2.3 route (per-atom flatness + lcm-closure non-stacking) proves the STRONGER
PF-1 and remains the leading candidate, but a proof of the weaker L⁴-uniform or of
(CE) directly (e.g. a second-moment/quadruple-count argument over the selection — the
natural home of the |D_i| ≥ V input, cf. the concentration fact TKCOMP (7.1)) now
suffices.**

---

## §5. D11 adjudication (task item 3) — every sufficient node violated

D11 := the §86(2) coherent-column configuration (q = M, U = M^{2δ}, R = M^{1+2δ} ≍ |Ω|,
Gauss-genre coherent columns; packet transform = point masses on O(X^ε) shared cells;
scope exclusions V ≍ RMS, q₁ ≍ 1 noted as in SPEC2 §2.4 — the structural check is on the
profiles). Violation table (all computed from the point-mass profile, not from the
expected answer; the |Ω|-factor entries certified in shape by C5(c)):

| node | condition | D11 status | factor |
|---|---|---|---|
| (i) PF-1 | π_i ≤ X^ε/|Ω| | VIOLATED (point mass) | N_i ≍ |Ω| (SPEC2 §2.4, confirmed) |
| (iv) SUP | m²_ij ≤ X^ε/|Ω| | VIOLATED (shared cells: m²_ij ≍ 1) | |Ω| |
| (v)=(iv)@1 (CE)/HS | ΣS² ≤ X^εR²/|Ω| | VIOLATED (ΣS² ≍ R²) | |Ω| — maximal |
| CE-sup | supS ≤ X^εR/|Ω| | VIOLATED (supS ≍ R) | |Ω| |
| L⁴-uniform | m²_ii ≤ X^ε/|Ω| | VIOLATED | |Ω| |
| (ii) SC | sampled multiplicity/capacity | VIOLATED (all R rows sample one cell: μ_RL ≍ R) | R |
| (iii) FACT | \|E_ij\| ≤ c^{1/2}2^{δ/2}√(μμ) | VIOLATED: Gauss-coefficient entries vanish off depth 0 and equal ≍ q^{1/2} at depth 0 vs allowed O(√(μμ)·kernel-normalized) | q^{1/2} per entry, ≍ R² pairs (aggregate breach R^{1/2} — matching §86(1)'s M^{1/2} miss) |
| (vi) TENS | — | SATISFIED (degenerately, q₁ ≍ 1) — **correctly so: (vi) is not a sufficient condition (§3.5); no formulation-is-wrong flag. Its NC-completion (L⁴) is violated by |Ω|.** |
| L⁴-average | ≤ X^εR/|Ω| | VIOLATED (≍ R) | |Ω| — confirming insufficiency-nodes fail too, as they must for a genuine counterexample |

**Conclusion: no sufficient node admits D11 — the task's soundness test passes for all
five sufficient formulations; (vi) is exempt because it is a fact, not a condition, and
flagging it as a "formulation of the mass accounting" (§90(D)'s sixth item) is the only
mis-classification in the ledger's list. The single-point-of-failure structure of SPEC2
§2.4 (all selection input in PF-1) generalizes: all selection input lives at or above
(CE), the unique weakest node, where D11's breach is by the maximal factor |Ω|.**

---

## §6. W6 adjudication (task item 4) — the ordinary large sieve IS the M-inflated column energy

**6.1 The identification [PROVED from banked objects].** The corpus's ordinary large
sieve in trace-frame form is TKCOMP Lemma O: Σ_{j≠i}|G_ij|² ≪ X^ε(qMU′ + M²1_{M>q}),
an equality-in-shape (full-family Parseval). Summed over i (scope M ≤ q; U′ = 1+U):
Σ_{i≠j}|G_ij|² ≪ X^ε R·qMU′ = X^ε M · (Q_I R). The (6.6)-flat level in the same currency:
entries flat at the G_off target Q_I^{1/2}R^{3/2}/R² give Σ_{i≠j}|G_ij|² ≍ Q_I R. Ratio:
EXACTLY M. In the E-normalized column-energy currency of §90(D) (convert by §1.1):
target R², large sieve MR² — **"W6's loss IS column-energy loss" VERIFIED: the ordinary
large sieve's excess over the (6.6) requirement is the single factor M in ℓ²-pair
currency, i.e. M^{1/2} on G_off, i.e. R^{1/2} at the crossover R ≍ M — the same missing
factor TKCOMP (7.1) measured from the consumption side and §82(2) from the unitary no-go.
Three independent derivations of one number.**

**6.2 Jensen self-consistency [PROVED].** Σ_{i≠j}|G_ij|² ≥ G_off²/R²: at the target
G_off = Q_I^{1/2}R^{3/2} the floor is Q_I R — the (6.6)-flat level ITSELF. The ℓ²-target
is the Jensen floor of the ℓ¹-target: the connecting Cauchy is slack-free, consistent
with the zero-slack corner equalities (TKCOMP (6.3), B6MOD §3a, and §3.3(b) above — now
FIVE independent zero-slack confirmations of one capacity number). Any proof of (CE)
proves the sharp object; there is no softer intermediate target. This is the precise
sense in which the crux is irreducible.

---

## §7. Consequences for the frontier (bookkeeping; no theorem changes)

1. **POL-FRAME's spec of record becomes: prove (CE) (§4.1) + riders R1/R2/R3 (§4.2).**
   Supersedes the six-way §90(D) list and SPEC2's §6 items 1/4 (replaced by (CE) + BU);
   SPEC2 items 2/3/5 persist as R1/R2/R3. POL-γ (B6MOD) lives inside R2.
2. Downgrade pressure on nothing: (CE) is implied by every previously stated sufficient
   condition — no banked or in-flight work is wasted; proofs of PF-1, SC, or FACT all
   still win, via §3.
3. New attack surfaces opened by the lattice: (a) L⁴-uniform (§3.2) — strictly easier
   than PF-1, still sufficient; the SPEC2 §2.3 atomic-stacking route should be re-run
   against L⁴ (the lcm-closure bound may close the L⁴ form even if the L∞ form resists);
   (b) (CE) directly via a quadruple/second-moment count consuming |D_i| ≥ V (the
   selection input's natural aggregate home, per the concentration fact TKCOMP (7.1)).
4. Ledger flags for the in-flight §90 audit fleet: the (iii) weight-currency repair
   (§3.3(a) — the printed θ=1/2 display fails the indicator test; forced reading pinned
   here); the (v) ℓ²-overlap reading forced by the identity (§2); (vi) reclassified
   fact-not-formulation (§5); mid-θ members of (iv) unpinned (audit-pending).
5. Scope discipline: every statement here is at consumed-scope (BU); the saturated
   interior (POL-SAT) and general-U forms remain exactly as open as SCOPE_REGIMES left
   them. Nothing in this file feeds b = 2 unconditionally.

## §8. Fail-closed inventory

- PROVED this file: Lemma BU (band uniformity in consumed scope, §1.3) + its recentering
  legality; the column-energy identity and the (v) ⟺ (iv)@θ=1 collapse (§2); lattice
  edges: PF-1 ⟹ {SUP, L⁴-unif, CE-sup, FACT-below-cap} (§3.1), L⁴-unif ⟹ CE ⟹ L⁴-avg
  with the R^{1/2} sandwich gap (§3.2), SUP ⟹ HS strict (§3.4); the Riesz-kernel PSD
  expansion (exact) and PSD property (§3.3(a)); the FACT zero-slack corner arithmetic
  (§3.3(b), exact exponents); the wiring theorem's Cauchy skeleton (§4.2, modulo the
  named riders); minimality within the lattice (§4.3); the D11 violation table (§5);
  the Lemma-O/MR² identification and Jensen self-consistency (§6).
- REFUTED: "(vi) + bare no-collapse packetization ⟹ (v)" (§3.5 witness); the
  un-normalized-with-dropped-cap AND fully-normalized readings of §90(C)'s θ=1/2 display
  (indicator test / Theorem-F magnitude test, §3.3(a)); "the θ=1/2 endpoint is weaker"
  (§3.4).
- CONDITIONAL: (ii) ⟹ CE-sup placement (SC dictionary not on disk); the wiring theorem
  (riders R1/R2/R3); FACT's consumption (cap 2^K ≍ q₁(1+U), near-diagonal fence).
- GAP/OPEN (the frontier, restated): **(CE) itself** — the canonical crux; riders R1
  (fibre composition + δ-ledger), R2 (KN/fork-(b) + POL-γ), R3/POL-SAT interior; the
  L⁴-vs-lcm-closure re-run (§7.3a).
- NOT claimed: any proof of (CE) or any rider; any dial motion; any statement about the
  windows' full texts beyond the ledger compressions (ambiguities flagged, not resolved);
  any unconditional exponent.
- Scripts: `crux_synthesis_check.py` (session scratchpad) — C1a/C1b exact expansion
  identities; C2 PSD (40 random sets); C3 identity exact (30 frames); C4 triangle;
  C5 witness families at |Ω| = 2¹²; C6 SUP⟹HS. ALL PASS, zero failures.

**DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED. NO PUBLISHING — vault only.
PENDING-AUDIT (canon discipline): the ledger should record (CE) as POL-FRAME's canonical
target, fold BU + the (iii)/(vi) reclassifications into §90's grades, and route the §90
audit fleet's window-text checks at the flags in §7.4.**

---
---

# §9. §96 RECONCILIATION (2026-07-21, session b3ba2db7, wf s96-reconcile): the LORENTZ
# MASTER inequality unifying §90(C) and §96(1); LPP joins the lattice as formulation
# (vii), the first PHASE-STRUCTURAL node; the HADAMARD FENCE hardened — NO formulation
# dies, every modulus-only shortcut dies; the canonical crux becomes TWO-SIDED

(Sources re-read from disk this session: MATH_NOTES §96 in full + §89/§90/§93/§94;
FABLE_WEIGHTED_ENERGY.md in full; FABLE_POLFRAME_SPEC2.md in full; this file §§0–8.
The §96 window's FULL TEXT is NOT on disk — every claim about §96 items is graded against
the ledger compression, with identifications independently re-derived or FLAGGED, never
glued (§94 meta-lesson enforced throughout: each identification below is either re-proved
from scratch here or carries an explicit OPEN/flag). New numerics of record:
`FABLE_CRUX_SYNTHESIS_s96_check.py` (vault, seed 20260721) — 12 check families, ALL PASS:
Λ-functional identity; both norm embeddings with constants; log^{1/4} sharpness; W1 PSD;
the bilinear layer-cake chain and the master bound on 2-adic sets × adversarial weights;
the R^{1/4} separation witness; the θ-family; Hadamard nuclear/γ₂ exactness at R ≤ 128.
Grades fail-closed. DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED. Vault only.)

## §9.0 VERDICT UP FRONT

1. **Task (1) SETTLED — the two weighted depth-energy forms are the two Hölder SHADOWS of
   ONE log-free master inequality (W4, §9.1), which is itself the ZERO-SLACK closure of
   the indicator bound B9/F6 under PSD + layer-cake.** They are NOT incomparable endpoints
   of an interpolation family: the family is in θ; at each fixed θ there is one master
   node (a Lorentz-norm bound) and the two printed displays are its projections onto
   different norm scales. §96(1) ⟹ §90(C)@θ=1/2 by ONE Hölder at a log^{1/2} cost;
   §90(C) ⇏ §96(1) — REFUTED by a polynomial witness (spike+spread weights, gap R^{1/4}
   on the squared forms, certified). §96(1)'s log^{1/2} exponent — underived in the
   compression — is CONFIRMED: it is exactly (log^{1/4})² from the two Lorentz→Lebesgue
   conversions (§9.1, Shadow B).
2. **Task (2) DONE — LPP placed (§9.3): it is INCOMPARABLE with every node of the §3.6
   lattice, in both directions, and the reason is structural: every §3.6 node is a
   functional of the mass profiles π_i = |a_i|² (PHASE-BLIND), while the rP-norm is
   phase-sensitive.** The witness pair Hadamard-vs-all-ones (identical entrywise moduli,
   rP separated by R^{1/2} — re-derived exactly, §9.4) proves no phase-blind statement
   can imply LPP; the one-cell rank-one witness proves LPP implies none of them. One NEW
   edge: (ii) SC-envelope ⟹ LPP-genre (CONDITIONAL — an envelope IS a factorization),
   making SC the unique formulation living on both sides of the phase divide. The §96(2)
   vector-valued accounting is independently RE-DERIVED here (§9.2) from W4 + Minkowski,
   modulo one named rider (KM, the per-mode κ-majorant).
3. **Task (3) ANSWERED — the Hadamard obstruction kills NO formulation (i)–(vii)** (kill
   table §9.4): no sufficient node of the lattice is implied by fixed-pair flatness alone,
   and LPP is the thing the fence protects, not a casualty. What DIES: "F5-alone" mass
   accounting, every future "rP-control from flatness/modulus data" shortcut, and
   mode-Cauchy-only accountings (provable |Ω|^{1/2} loss). The fence is graded at TWO
   levels: certificate-level PROVED (modulus-blindness, independent re-derivation);
   statement-level OPEN (realizing the γ₂-dual witness as an in-scope kernel — flagged,
   not glued). The fence is the third incarnation of the program's R^{1/2} wall
   (with §3.2's L⁴ row-Cauchy and §6's large-sieve M^{1/2}): one number, three
   currencies, all three now independently proved.
4. **Task (4) DONE — canonical crux updated to the TWO-SIDED spec (§9.5): Side A = (CE)
   + R1/R2/R3 (unchanged, still the canonical phase-blind target — §4.3's minimality is
   untouched, since it lives entirely within the phase-blind lattice); Side B = LPP + KM
   (new canonical phase-structural target, bypassing (6.6) AND R2/KN entirely).** Every
   future mass-accounting strike must declare its side; the fence gives an
   auto-refutation rule for illegal crossings. Dial: UNMOVED — nothing here closes (CE),
   LPP, or any rider.

## §9.1 The master family W4 and its two shadows (task 1)

**Definitions.** For x ∈ [0,∞)^R with distribution function n_x(s) := #{i : x_i > s},
    Λ_p(x) := ∫₀^∞ n_x(s)^{1/p} ds = Σ_k x*_k (k^{1/p} − (k−1)^{1/p})
(x* the decreasing rearrangement; the two expressions are identical — Abel; certified).
Λ_p ≍_p the Lorentz norm ‖x‖_{L^{p,1}}; using Λ_p itself removes all normalization risk.
For θ ∈ (0,1) set p(θ) := 2/(2−θ) (θ = 1/2 ⟹ p = 4/3), and define the θ-generalized §96
constant on the ambient family W:
    D_{θ,I} := sup_{E ⊆ W, E ≠ ∅} |E|^{−(2−θ)} Σ_{E×E} R_{θ,K}   (θ = 1/2: §96's D_I).
Note D_{θ,I} is HEREDITARY BY CONSTRUCTION (a sup over subsets) — §96's definition builds
in exactly the hereditarity that FABLE_WEIGHTED_ENERGY §1 had to isolate as hypothesis
(CAP); under (CAP), W2 gives D_{θ,I} ≤ C_B(θ)X^θ, i.e. D_I ≪ X^{1/2+ε} — the compression's
"≪ X^{1/2+ε} by F6/B9" is CONFIRMED as W2 in disguise. Per-interval variant: Q_I^θ.

**Theorem W4 (Lorentz master; PROVED + certified).** R_{θ,K} the capped 2-adic depth
kernel (PSD by W1 — banked, and §96's congruence-Gram re-derivation is the convergent
second proof). For ALL x, y ≥ 0:
    Σ_{r,s} R_{θ,K}(A_r,A_s) x_r y_s ≤ D_{θ,I} · Λ_{p(θ)}(x) · Λ_{p(θ)}(y).
*Proof.* Bilinear layer-cake + PSD-Cauchy + the definition of D:
Q(x,y) = ∫∫ 1_{S_s}ᵀR 1_{T_u} du ds ≤ (∫ E(S_s)^{1/2} ds)(∫ E(T_u)^{1/2} du) and
E(S) ≤ D_{θ,I}|S|^{2−θ} for EVERY subset (definition — no appeal to any selection
property), so each integral is ≤ D^{1/2}∫ n^{(2−θ)/2} = D^{1/2}Λ_{p(θ)} since
(2−θ)/2 = 1/p(θ). ∎ (Chain certified numerically at both inequality steps on 2-adic
sets — random/tower/cluster/mixed — against flat, geometric, spike+spread, harmonic and
random weights; zero violations.)
**Zero slack.** x = y = 1_E gives Λ(1_E) = |E|^{1/p}, RHS = D|E|^{2−θ}: the indicator
case of W4 IS the definition of D_{θ,I}. W4 is the exact weighted closure of the
indicator/B9 bound under {PSD, layer-cake} — there is no room between W4 and its input.

**Shadow A (Hölder → the §90(C)/W3 form; PROVED).** Markov + Chebyshev n ≤ min(L₁/s,
L₂²/s²), split at s₀ = L₂²/L₁ (L₁ = Σx, L₂² = Σx²): both pieces evaluate to
L₁^{1−θ}L₂^θ, with constants 2/θ and 1/(1−θ):
    Λ_{p(θ)}(x) ≤ (2/θ + 1/(1−θ)) · L₁^{1−θ} L₂^θ.
Squaring reproduces EXACTLY FABLE_WEIGHTED_ENERGY Theorem W3 — RHS X^θ(Σx)^{2−2θ}(Σx²)^θ,
same constant genre C_B(θ)(2/θ+1/(1−θ))². So **§90(C) = W4 ∘ Shadow A** (log-free; sharp
at indicator weights on the B9-saturating cluster, where the shadows coincide —
certified). W3's independent audit (FABLE_WEIGHTED_ENERGY, PROVED) is untouched; it is
now known to be a projection of W4, not the master.

**Shadow B (Lebesgue → the §96(1) form; PROVED — the log^{1/2} derived).** With
Δ_k := k^{3/4} − (k−1)^{3/4} ≤ (3/4)(k−1)^{−1/4} (k ≥ 2), Hölder ℓ^{4/3} × ℓ⁴ on
Λ_{4/3}(x) = Σ_k x*_k Δ_k gives
    Λ_{4/3}(x) ≤ ‖x‖_{4/3} (Σ_{k≤R} Δ_k⁴)^{1/4} ≤ ‖x‖_{4/3} (1 + (81/256)(1+ln R))^{1/4},
i.e. a log^{1/4} PER SIDE; the bilinear product carries (log^{1/4})² = log^{1/2}:
    Σ κ_{rs} x_r y_s ≤ C · D_I · log^{1/2}R · ‖x‖_{4/3} ‖y‖_{4/3}   —   **§96(1) as
printed, CONFIRMED, with the log exponent now derived** (the compression asserted it).
Sharpness of the log: x*_k = k^{−3/4} attains it (Hölder equality genre; certified —
ratio/log^{1/4} ≈ 0.80–0.84, flat in R over 10²–10⁴). The "4/3 forced by the R^{3/2}
target" is the arithmetic ‖1_R‖²_p = R^{3/2} ⟺ p = 4/3 ⟺ p = p(1/2) — consistent
three ways. General θ: the same Hölder (ℓ^{p(θ)} × ℓ^{2/θ}) gives cost log^{θ/2} per
side — the full Lebesgue-shadow family.

**Adjudication (the task's dichotomy).** Neither horn is right as posed:
- §96(1) ⟹ W3@θ=1/2 up to log^{1/2}: one Hölder, ‖x‖²_{4/3} ≤ L₁L₂ (exponents 3/2, 3).
- W3 ⇏ §96(1): REFUTED — spike+spread witness x = (1, R^{−3/4},…,R^{−3/4}):
  L₁L₂ ≍ R^{1/4} while ‖x‖²_{4/3} ≍ 1 — a polynomial R^{1/4} gap on the squared forms
  (certified at R = 64…4096, ratio/R^{1/4} stable ≈ 0.4–0.5). §96(1) is strictly sharper
  for spread/mixed weights; W3 is log-free and equal at flat weights. (W3's proof
  RESOURCES — PSD + layer-cake — do regenerate §96(1) via dyadic level decomposition,
  but that is re-entering the proof, not a corollary of the stated inequality.)
- Both ⟸ W4, which is strictly sharper than each (log-free AND Lorentz-scaled).
**Consequence for consumers: quote W4; treat W3 and §96(1) as its Hölder shadows.**
Currency note: the §3.3(a) repair applies to §96(1) VERBATIM — κ un-normalized
2^{min(δ,K)/2} with the cap RETAINED and pinned at 2^K ≍ q₁(1+U); D_I at the B6MOD
quotient normalization. No new currency issues found.

## §9.2 The §96(2) vector-valued accounting, independently re-derived

**Rider (KM), named.** Per-mode majorant |T^ω_{rs}| ≤ κ_{rs} (capped depth kernel,
quotient normalization) — Theorem F(iii) genre; rank-1 precedent exact (§4.2 R2 display);
the MODE-RESOLVED form is owed to the §96 audit. Flagged, not assumed proved.

**Reduction skeleton (PROVED given KM + the rP definition as pinned).** For ANY
factorization B^ω_{rs} = Σ_ℓ u_{r,ω,ℓ} v̄_{s,ω,ℓ}:
    |Σ_ω Σ_{r,s} B^ω_{rs} T^ω_{rs}|
      ≤ Σ_{ω,ℓ} Σ_{r,s} κ_{rs} |u_{r,ω,ℓ}||v_{s,ω,ℓ}|            [KM + triangle]
      ≤ D_I Σ_{ω,ℓ} Λ_{4/3}(|u_{·,ω,ℓ}|) Λ_{4/3}(|v_{·,ω,ℓ}|)    [W4, per (ω,ℓ)]
      ≤ C D_I log^{1/2} Σ_{ω,ℓ} ‖u_{·,ω,ℓ}‖_{4/3} ‖v_{·,ω,ℓ}‖_{4/3}   [Shadow B]
      ≤ C D_I log^{1/2} ‖u‖_{ℓ²_{ω,ℓ}(ℓ^{4/3}_r)} ‖v‖_{ℓ²(ℓ^{4/3})}   [Cauchy in (ω,ℓ)]
      ≤ C D_I log^{1/2} ‖u‖_{ℓ^{4/3}_r(ℓ²_{ω,ℓ})} ‖v‖_{ℓ^{4/3}(ℓ²)}   [Minkowski, 4/3 ≤ 2]
      ≤ C D_I log^{1/2} · R^{3/4}·sup_r‖u_r‖ · R^{3/4}·sup_s‖v_s‖
      = C · D_I · log^{1/2} · R^{3/2} · ‖B‖_rP                     [inf over factorizations].
This is §96(2) EXACTLY, including "no square-root loss in mode count" — the Minkowski
exchange ℓ²(ℓ^{4/3}) ≤ ℓ^{4/3}(ℓ²) is where the mode count is absorbed into the row
energies. Contrast (arithmetic, certified): per-pair Cauchy over modes against the same
majorant loses (Σ_ω|T^ω|²)^{1/2} ≤ |Ω|^{1/2}κ — an |Ω|^{1/2} loss, = R^{1/2} at the
critical configuration R ≍ |Ω|. So from pair-level data BOTH naive routes bottom out at
the same R^{1/2} above target — the wall again.

**The rP-norm, pinned to standard theory (independent identification).** As compressed,
‖B‖_rP = inf over simultaneous per-mode factorizations of (sup_r row-energy)^{1/2} ×
(sup_s row-energy)^{1/2}: for |Ω| = 1 this IS the factorization norm γ₂ ( = Schur
multiplier norm ancestry); for |Ω| > 1 it is its mode-summed vector-valued extension.
It is a genuine norm (triangle: concatenate factorizations + rescale — standard). The
§96(4) Fourier-product lemma's MECHANISM is then two lines: rank-one-per-ξ evaluation
γ₂-genre(c·f ḡ*) = |c|·sup|f|·sup|g| + triangle over ξ ⟹ ‖B‖_rP ≤ (Σ_ξ|α_ξ|/|G|)·
sup‖f‖·sup‖g‖ — mechanism PROVED; the window's exact ω-bookkeeping (how the ξ-modes map
onto cells) is OFF-DISK: flagged for the §96 audit, not glued. Ditto the
positive-definite localization item (autocorrelation windows preserve row factorization):
plausible-shape, off-disk, OPEN — with the note that its stated target, the
(1+U)/(1+|t_i|) concentration ledger, is ALREADY CLOSED-IN-SCOPE by Lemma BU (§1.3);
what it would add is the general-U case only.

## §9.3 LPP = formulation (vii) placed in the lattice (task 2)

**(vii) LPP (Local Parseval Packetization), as pinned by §96(5):** the completed
coefficients are finite sums of Fourier-products of row packets with diagonal energy
≪ X^ε Q_I^{1/2}/D_I — equivalently (via §9.2 and the §96(4) mechanism): **‖B‖_rP ≪
X^ε Q_I^{1/2}/D_I with the factorization exhibited through the completion.** Then §9.2
gives G_off ≪ X^ε Q_I^{1/2} R^{3/2} DIRECTLY. Note what this route does NOT need:
(6.6), the fibre riders, and above all **R2/KN — the kernel ℓ²-flatness that §4.2 calls
the deepest item — are all bypassed;** their work is done by KM + the factorization.
The window's sufficient criterion (7.4)–(7.5) is off-disk: LPP's internal statement is
GAP/OPEN with audit owed; only its CONSUMPTION is re-derived here.

**The phase divide (the structural finding).** Every node of the §3.6 lattice — PF-1,
SUP, L⁴-uniform, CE-sup, (CE)/HS, L⁴-average, TENS, and FACT (on |E_ij|) — is a
functional of MODULI (profiles π_i = |a_i|², or entry moduli). ‖·‖_rP is not:

**Lemma HJ (modulus-blindness; PROVED + certified).** The Sylvester–Hadamard matrix H
and the all-ones matrix J of the same size R satisfy |H_{rs}| = |J_{rs}| = 1 entrywise,
yet γ₂(J) = 1 (rank one) while γ₂(H) = R^{1/2} EXACTLY (upper: H = H·I; lower:
‖H‖_* = R^{3/2} — all R singular values are R^{1/2} — and ‖UV*‖_* ≤ R·(row sups),
so γ₂ ≥ ‖·‖_*/R; certified exactly at R ≤ 128). Hence NO functional of entrywise moduli
bounds ‖·‖_rP within R^{1/2}. ∎

**Edges (each independently adjudicated — no gluing):**
- **Every phase-blind node ⇏ LPP [PROVED, abstract level].** By Lemma HJ: phase-twist a
  family without touching profiles; every §3.6 node's truth value is unchanged while rP
  moves by up to R^{1/2}. (Same abstract-family convention as §3's witnesses. Whether
  BOTH members of an HJ pair are REALIZABLE as in-scope completed frames is a separate,
  open question — flagged; irrelevant to the lattice-level non-implication.)
- **LPP ⇏ (CE), ⇏ PF-1, ⇏ SUP, ⇏ L⁴-uniform [PROVED, abstract level].** Witness:
  one-cell rank-one system B^ω = δ_{ω,ω₀}·u v̄*, |u_r| = |v_s| = 1: ‖B‖_rP ≤ 1 (row
  energies 1), while all mass sits on one cell — (CE) fails by |Ω|, PF-1 by N_i.
  (Normalization caveat: this witnesses LPP's rP-clause; the clause 1 ≪ X^εQ_I^{1/2}/D_I
  holds throughout the F6/B9 regime D_I ≪ Q_I^{1/2}. Flagged.)
- **(ii) SC-envelope ⟹ LPP-genre [NEW EDGE, CONDITIONAL].** A coherent-sample system
  a_i = samples of one envelope B IS a rank-one-per-mode factorization
  u_r(ω) = B(ω − c_r)·phase with row energy E(B); the SC capacity clause is precisely
  the rP bound. Same caveat as §3.5 (SC1–SC5 dictionary off-disk). **SC is therefore the
  unique §90 formulation living on BOTH sides of the phase divide** — which retroactively
  explains its "one global Cauchy" efficiency: it was the phase-structural route in
  disguise.
- **FACT vs LPP: type-distinct, no implication either way derivable** (FACT constrains
  the mode-SUMMED Gram entries E_ij — downstream of B; LPP constrains B upstream). Both
  are parallel sufficient routes to G_off; both bypass (6.6).
- **LPP vs (6.6): incomparable targets.** LPP ⟹ G_off directly but ⇏ (6.6) (an ℓ¹
  conclusion cannot supply the ℓ² pair-mass bound; §6.2's Jensen runs the other way);
  (6.6) ⟹ G_off (banked) but says nothing about rP. The b = 2 consumption accepts
  either (G_off is the common gate).

## §9.4 The Hadamard fence, hardened — and the kill table (task 3)

**Fence, two levels (the §94 discipline applied to §96(3)):**
- **(F-cert) PROVED:** no certificate consuming only entrywise mode-moduli — in
  particular fixed-pair flatness Σ_ω|B^ω_{rs}|² ≤ flat, and in particular F5's
  kernel-side fixed-pair Parseval — can bound ‖B‖_rP better than a factor R^{1/2} above
  truth (Lemma HJ), hence cannot certify the G_off target through the §9.2 route below
  R²-genre at the critical configuration. Independent of the window; re-derived and
  certified here.
- **(F-stmt) OPEN, flagged:** whether an in-scope, fixed-pair-flat configuration exists
  on which G_off ITSELF breaches R^{3/2} (this needs the γ₂-dual witness realized as an
  admissible completed kernel — an identification the compression does not supply and
  which is NOT glued here). §96's "provably insufficient" is graded as F-cert; F-stmt
  is the honest open remainder.

**Kill table — a formulation dies iff it is implied by fixed-pair flatness alone:**

| formulation | implied by fixed-pair flatness alone? | verdict |
|---|---|---|
| (i) PF-1 | NO — concentrated-row witness (§3.1) keeps pair-flatness, breaks PF-1 | SURVIVES |
| (ii) SC | NO — factorization-genre; F-cert says modulus data cannot supply it | SURVIVES |
| (iii) FACT | NO — mode-Cauchy from flatness yields only |Ω|^{1/2}-inflated masses, not partner-independent μ at scale | SURVIVES |
| (iv) SUP | NO — completed pair-flatness ⇏ profile overlaps (in-fibre cancellation can shrink Σ|P|² below m²; upstream direction unavailable) | SURVIVES (sufficient with riders) |
| (v) (CE) | NO — aggregate profile statement, same reason | SURVIVES — canonical status intact |
| (vi) TENS | it is a fact, not a condition (§3.5); nothing to kill | unchanged |
| (vii) LPP | NO — Lemma HJ is exactly the proof that flatness does not give it | SURVIVES — content proved irreducible |

**Conclusion: the Hadamard obstruction kills NOTHING in (i)–(vii).** What it kills:
(a) "F5 alone supplies the mass accounting" — dead at certificate level (this retires,
permanently, the recurring hope that kernel-side Parseval flatness could substitute for
coefficient-side structure — the §89(iii)/§4.2 lesson, now with a proof);
(b) every future "LPP-lite" (rP-control from flatness/modulus hypotheses) — auto-dead;
(c) any phase-blind proof of LPP — auto-dead by Lemma HJ;
(d) mode-Cauchy-only accountings — dead by the |Ω|^{1/2} arithmetic.

**The R^{1/2} wall, three incarnations (one number, three currencies, three independent
proofs):** (1) L⁴-average → L⁴-uniform costs a row-index Cauchy = R^{1/2} (§3.2);
(2) the ordinary large sieve exceeds the (6.6)-flat level by M^{1/2} = R^{1/2} at the
crossover (§6, verified on banked objects); (3) fixed-pair flatness sits R^{1/2} above
rP-truth (F-cert, Lemma HJ). This upgrades §89's "concentration is the enemy" to a
two-faced statement: **on the phase-blind side the enemy is concentration; on the phase
side it is anti-factorization; they are the same R^{1/2} wall seen in two currencies.**

## §9.5 THE CANONICAL CRUX, v2 — the two-sided spec of record (task 4)

The single spec all future mass-accounting strikes target. G_off ≪ X^ε Q_I^{1/2}R_I^{3/2}
is the common gate (⟹ (3.2) ⟹ b = 2, banked). TWO sufficient sides, individually
adequate, separated by the phase divide:

**SIDE A (phase-blind; canonical target unchanged from §4.1):**
    (CE)  Σ_ω (Σ_i |a_i(ω)|²)² ≪ X^ε R_I²/|Ω|,   + riders R1 (fibre composition),
    R2 (KN kernel ℓ²-flatness + POL-γ), R3 (scope/BU) — wiring §4.2, via (6.6).
    §4.3's minimality stands, WITHIN the phase-blind lattice.

**SIDE B (phase-structural; NEW canonical parallel):**
    (LPP) the completed coefficients admit a Fourier-product/row-packet factorization
    with ‖B‖_rP ≪ X^ε Q_I^{1/2}/D_I,   + rider KM (per-mode κ-majorant at quotient
    normalization) + scope (BU-consumed intervals; W2-ordering safety per §96).
    Consumption: §9.2 (PROVED given KM). Bypasses (6.6), R1, and R2 entirely.

**Declaration discipline (binding on future strikes):**
1. Every strike declares its side. Side-A strikes must supply R2/KN; Side-B strikes must
   exhibit factorization THROUGH the completion (the §96(4) Fourier-product mechanism is
   the tool; the MW ordering the structural reason for hope).
2. **Auto-refutation rule (the fence):** any claimed proof of LPP/rP-control whose
   hypotheses are functionals of moduli alone is REFUTED IN ADVANCE by Lemma HJ — reject
   without audit. Any claimed crossing between sides (e.g. PF-1 ⟹ LPP) must consume
   completion phases explicitly and gets a §94-style independent-identification audit
   by default.
3. Energy-inequality currency: quote W4 (§9.1); W3 and §96(1) are its shadows. The
   §3.3(a) κ-currency repair applies everywhere.
4. What §96 changed and did not change: (CE) remains exactly as open and exactly as
   canonical as §4 left it; the frontier gains a genuinely parallel second front (LPP)
   whose irreducible content is now fenced; the audit-owed §96 items are LPP's internal
   criterion (7.4)–(7.5), the rP ω-bookkeeping, KM's mode-resolved form, and F-stmt.

## §9.6 Fail-closed inventory (§9 only)

- PROVED this section: Theorem W4 (master, all θ ∈ (0,1)) with zero-slack indicator
  identification; Shadow A ⟹ exact recovery of W3 (§90(C)); Shadow B ⟹ §96(1) with the
  log^{1/2} exponent derived and its sharpness located; the R^{1/4} separation witness
  (W3 ⇏ §96(1)); §96(1) ⟹ W3@1/2 (one Hölder + log^{1/2}); the §9.2 reduction skeleton
  (= §96(2)) given rider KM; rP = mode-summed γ₂ + norm property + the Fourier-product
  mechanism (triangle + rank-one); Lemma HJ (γ₂(H) = R^{1/2} exact vs γ₂(J) = 1, equal
  moduli); phase-blind ⇏ LPP and LPP ⇏ {CE, PF-1, SUP, L⁴-unif} (abstract level); the
  |Ω|^{1/2} mode-Cauchy loss; F-cert; the kill table; BU closes §96(4)'s concentration-
  ledger concern in consumed scope.
- CONDITIONAL: (ii) SC ⟹ LPP-genre (SC dictionary off-disk); the §9.2 consumption
  (rider KM); the one-cell witness's normalization clause (D_I ≪ Q_I^{1/2} regime).
- GAP/OPEN: **LPP itself** (its (7.4)–(7.5) criterion is off-disk — audit owed); KM
  mode-resolved; the rP ω-bookkeeping of §96(4); F-stmt (realization of the γ₂-dual
  witness in scope); realizability of HJ pairs as completed frames (flagged at each use);
  (CE) and all §4.2 riders — exactly as before.
- REFUTED: "W3 and §96(1) are incomparable endpoints of one interpolation family" (both
  horns — they are ordered-by-log shadows of one master per θ); "W3 ⟹ §96(1)"
  (polynomial witness); every modulus-only route to rP-control (Lemma HJ).
- NOT claimed: any proof of (CE), LPP, or any rider; any dial motion; anything about the
  §96 window's full text beyond the ledger compression (all off-disk items flagged);
  any statement at general U or in the POL-SAT interior.
- Script of record: `FABLE_CRUX_SYNTHESIS_s96_check.py` (vault) — 12 families, ALL PASS,
  zero failures (Λ-identity; embeddings A/B with constants; log^{1/4} sharpness; W1 PSD;
  bilinear chain; master W4 on 2-adic sets × adversarial weights; R^{1/4} separation;
  flat-coincidence; θ-family at θ ∈ {.3,.5,.7,.9}; Hadamard exactness R ≤ 128;
  mode-Cauchy arithmetic).

**DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED. NO PUBLISHING — vault only.
PENDING-AUDIT (canon discipline): the ledger should record the two-sided spec (§9.5) as
POL-FRAME's target of record, W4 as the energy-inequality of record (W3 and §96(1)
demoted to shadows), formulation count (i)–(vii) with LPP incomparable across the phase
divide, and the Hadamard fence at its two grades (F-cert PROVED / F-stmt OPEN); the §96
audit should be pointed at: LPP's (7.4)–(7.5), the rP ω-bookkeeping, KM mode-resolved,
and the two HJ-realizability flags.**
