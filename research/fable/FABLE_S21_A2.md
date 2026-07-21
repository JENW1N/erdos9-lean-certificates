# FABLE_S21_A2 — AUDIT: class separation (S2-1 vs S3 no-go), S2-2 scoping, (iii) double refutation
(2026-07-18, night. TASK A2 of the S2-1 audit, per FABLE_REENG_VERDICT §3 gate 1.
Posture FAIL-CLOSED: default REFUTE; every display quoted was re-read from source
this session and every checkable number re-computed independently (exact rationals,
log below). Inputs: FABLE_REENG_S2_ROUTES.md, FABLE_REENG_S3_INTRINSIC.md,
FABLE_REENG_S1_MAP.md, FABLE_REENG_VERDICT.md, FABLE_CORNER_VERDICT.md context.
Workspace read-only except this file. NO PUBLISHING — vault only.)

## §0. VERDICT UP FRONT: **A2 PASSES** (all three tasked items), with two
## non-load-bearing prose flags (§4). S2-1's evasion of S3 is GENUINE, not a
## relabeling; S2-2 is correctly scoped; the (iii) double refutation is sound
## and its two legs are independent and jointly exhaustive.

The audit could not refute the claim it was directed to refute. The decisive
computation (new to this audit, §1.3): the SUPREMUM over ALL S3-B-admissible zero
configurations of the relative damage to any restricted cell is a strictly negative
power of x, with margin exponent (9/13)(ρ₀+δ) — the too-good-to-be-true one-liner
survives adversarial pricing because (30/13)(13/15) = 2 is exact and ε exceeds 2/15
by exactly ρ₀+δ. Grade of this file's own claims: PROVED where marked (arithmetic
re-derived), display-verified otherwise. S2-1 REMAINS PROVED-route pending C1–C5;
this audit passes the class separation, not the checkpoints.

---

## §1. Task (1): class separation — is Var*_ε genuinely OUTSIDE the S3-A/S3-B fence?

### 1.1 The v₂ floor, re-derived from scratch [PROVED, two independent ways]

(a) Grid-level (robust to parametrization): the frequencies of ∫|S̃|²|G_ε|⁴ are
k = (2^{a₁}+2^{b₁}) − (2^{a₂}+2^{b₂}) with all four exponents ≥ ⌈εA⌉ (definition of
E_ε). Every summand lies in 2^{⌈εA⌉}ℤ, hence so does k; for k ≠ 0 this gives
v₂(k) ≥ εA, i.e. |k| ≥ 2^{εA} = x^ε. No property of the pairing/parametrization is
used. (b) Parametrized (S2's form): k = 2^a(2^g−1) − 2^{a′}(2^{g′}−1), 2^g−1 odd, so
the summands have EXACT valuations a, a′ ≥ εA; if a ≠ a′ then v₂(k) = min(a,a′); if
a = a′ then v₂(k) = a + v₂(2^g − 2^{g′}) ≥ a (k = 0 excluded). Both give
v₂(k) ≥ εA. ✓ **The sub-x^ε shifts do not exist in Var*_ε's own B2-analog
frequency set.** This is a statement about which functional is formed, not about how
an existing functional is decomposed — the difference between S2's move and S3's L3.

Cell-system corollary [PROVED]: 𝒦*_ε is supported on cells j = v₂(k) ≥ εA,
j+s ≤ L+O(1), so every consumed window y = 2^{j+s} ∈ [x^ε, x^{θ+o(1)}], and every
completed Fejér kernel at a restricted cell has support on multiples of 2^j ≥ x^ε —
smallest completed shift 2^j ≥ x^ε. No kernel with support in |h| ≤ x^{θ′},
θ′ < 2/15, is EVER formed anywhere in the restricted pipeline (ε = 2/15+ρ₀+δ > 2/15).

### 1.2 S3-A / S3-B premise checks against the restricted pipeline [PROVED]

- **S3-A premise fails.** S3-A ("any kernel with w_h ≥ 0 supported on |h| ≤ H = x^{θ′},
  θ′ < 2/15") quantifies over kernels the route forms on small shifts. By §1.1 the
  restricted route forms none; S3-A's conclusion machine (K(α) ≥ W/2 near 0 ⟹
  major-arc energy at width x^{−1+θ′} ⟹ sub-record short-interval statement) never
  fires. Also checked S3-A(ii)'s other horn: the corner ν̃-mass it prices does not
  need covering here because it is not in the functional (no "uncovered signed
  content" reverts to the sieve range — the ARC-range re-pricing applies to mass
  present in the equality, and the restricted equality has none below x^ε).
- **S3-B premise fails.** S3-B fences configuration-blind proofs of (NODE_{θ′}) /
  corner-cell bounds for θ′ < 2/15. The restricted route proves NO such statement:
  its shortest demanded window is x^ε > x^{2/15}. The restricted route's ζ/O(1)-
  conductor slices ARE treated configuration-blind — legitimately, because at every
  consumed cell they sit at height T₁ = x/y ≤ x^{1−ε} where the KNOWN envelope
  suffices: b₀(1−ε) < 2 (exact: (30/13)(13/15) = 2, re-verified; margin
  −(30/13)(ρ₀+δ) in the bracket). S3-B forbids blind proofs of statements BEYOND the
  known envelope, not blind use of the envelope inside it.
- **Statement-level scope.** S3's theorems are stated for "any proof of
  Var* = o(Ā⁴x)" (S3 §4.3, verbatim: "Any proof of Var* = o(Ā⁴x) that (i)…(ii)…").
  S2-1 proves Var*_ε = o(Ā_ε⁴x), a different statement, and reaches d̄(E9) = 0
  through its own consumer (R_ε(N) > 0 still witnesses N = p+2^a+2^b; E9 ⊆
  {R_ε = 0}; Chebyshev at mean Ā_ε²𝔖 with Ā_ε = (1−ε/θ)L(1+o(1)) = Θ(A), needing
  ρ₀ < θ − 2/15 = 17/60 ✓ as stipulated). Class separation is at the level of the
  statement proved, exactly as the adjudicator recorded.

### 1.3 The decisive adversarial test: S3's synthetic configuration vs the
### restricted cells [PROVED arithmetic — the new content of this audit]

Tasked: "if the synthetic configuration still damages restricted cells, the evasion
fails." It does not — and the audit strengthens this to ALL admissible
configurations, not just Z. Setup: restricted cell window y = x^v, v ≥ ε =
2/15+ρ₀+δ; adversary plants N = T^{b_env(σ)(1−σ)} zeros (max admissible) at
(σ, T = x^{ϑ_T}); explicit-formula weight m(γ) = min(y, x/(1+|γ|)); cell budget xy².

- **Case ϑ_T = 1−θ′, θ′ < 2/15 (S3-B's Z, σ = 7/10, N = T^{9/13}):** the cell is
  ABOVE binding (y > x/T since v > 2/15 > θ′), so m = x/T ≈ x^{θ′}, NOT y — the Z
  configuration's weight is capped below the cell's window. Relative damage
  exponent (re-derived): (1−θ′)(9/13) + 2σ−1 + 2θ′ − 1 − 2v =
  −2(ρ₀+δ) + (17/13)(θ′ − 2/15) at v = ε. Increasing in θ′ (slope 17/13 > 0), so
  sup over the whole Z family is at θ′ → 2/15: **x^{−2(ρ₀+δ)} — negative power.**
  Z blows every FULL-grid corner cell (S3 §4.2 ✓, re-checked: (9/13)(13/15) + 2σ−2
  = 0, i.e. budget × x⁰ per S3's positive-power display at θ′ strictly inside) and
  touches NO restricted cell. The two functionals respond OPPOSITELY to the same
  witness: that is the operational proof the restriction is not a relabeling.
- **Case ϑ_T = 1−v (binding height for the restricted cell — the adversary's best):**
  m = y, relative damage exponent (1−σ)[b_env(σ)(1−v) − 2]. At the envelope peak
  σ = 7/10: (3/10)[(30/13)(1−v) − 2] = −(9/13)(v − 2/15) ≤ **−(9/13)(ρ₀+δ) < 0.**
  For ϑ_T > 1−v the exponent decreases (slope b_env(1−σ) − 2 < 0 since
  b_env ≤ 30/13 < 2/(1−σ) on the window); for ϑ_T < 1−v it increases toward
  binding. So the binding case IS the sup over heights, and the sup over σ of
  (1−σ)[b_env(σ)(1−v)−2] is < 0 everywhere on σ bounded away from 1 because
  sup_σ b_env = b₀ and b₀(1−v) ≤ b₀(1−ε) < 2. (The σ → 1 edge, where the bracket
  → 0⁻ but so does 1−σ, is handled by the zero-free/log-power edge pieces of the
  WGEN_PIECEWISE quantifier flow — inherited, flagged to C4, not re-run here.)

**Conclusion of task (1): the evasion is genuine.** No admissible count
configuration — Z or otherwise — damages any restricted cell by more than
x^{−(9/13)(ρ₀+δ)}·𝓛^{O(1)}; the restricted functional is outside both fences by
failure of their premises, not by renaming. [PROVED at display level + exact
arithmetic; margins logged in §5.]

### 1.4 "S3 §6 licenses the move" — verified against S3's text, with one flag

Verified verbatim: S3 §6 bullet 3 — "Var* = o(Ā⁴x) is sufficient, not necessary,
for density zero (P1 §2 ladder; the structural pincer F4/(INV-E₁) needs no variance
at all)"; same in S3 §0.3 ("sufficient-not-necessary for #9"). The license is real
and is S3's own. ✓

**FLAG-1 (prose, non-load-bearing):** S3 §0.4/§7's sentence "Every honest
re-engineering therefore factors through L1 or L2" is, read literally, FALSIFIED by
S2-1: the exponent-floor route factors through neither. The refutation of L3 that
precedes it is correct but its premise ("B2 Thm 1 is an equality and the sub-x^{2/15}
shifts carry a Θ(1) share of the ν̃-mass") holds only for the FULL-grid functional —
for Var*_ε the premise is empty by §1.1. S3's THEOREMS are unaffected (their
statements quantify over proofs of full-grid Var*; adjudicator's §1 reconciliation
confirmed correct). Recommended amendment on canon fold: "every honest
re-engineering OF THE FULL-GRID FUNCTIONAL factors through L1 or L2; changing the
detector grid changes the functional and exits the class." No grade changes.

---

## §2. Task (2): S2-2 scoping — does it contradict S2-1? **NO — correctly scoped.**

### 2.1 Scope check [PROVED]

S2-2's statement is PER-CELL and unconditional: cell bound Φ_{j,s} ≤ ξ2^sx ⟹
classical Selberg integral ≪ (ξ+o(1))xy*² at THAT cell's window y* = 2^{j+s}. Its
famous-problem consequence needs a SHORT-window cell in the demanded family:
Consequence 1 explicitly takes j = 2 ("for EVERY y = x^{c′} … (take j = 2)") — a
cell that exists only in the UNRESTRICTED tower. On the restricted tower every cell
has j ≥ εA, so S2-2 applied there yields Selberg-integral statements only at windows
y ≥ x^{ε} > x^{2/15+ρ₀} — strictly ABOVE the Guth–Maynard record, i.e. inside known
territory. No open-problem content is implied by the restricted demand; the
adjudicator's consistency line ("the route works precisely because it demands
nothing below the record") is exactly right. Consequence 2 already states the
compatible reading in terms: "the §70 corner is a property of the DEMAND {W_c}…
the only degree of freedom is to stop demanding short-window cells — which is
possible (§1) because the detector grid, not the problem, populated them." So S2-2
asserts intrinsicness for the UNRESTRICTED statement family and itself names the
restriction as the exit: it is the JUSTIFICATION of S2-1's shape, not a
contradiction of it.

**FLAG-2 (cosmetic):** S2-2's §2 headline "the corner is intrinsic to the STATEMENT
family {W_c: c → 0}" omits "on the full tower"; the body (j = 2; Consequence 2) is
unambiguous. Suggest adding the qualifier at canon fold. Non-load-bearing.

### 2.2 Proof-display spot-checks of S2-2 [display-verified]

- Anchored-window identity: Σ_{a<2^j} G(a+2^jk) = Σ_{t<2^s}Σ_{a<2^j} Λ̃(a+2^j(k+t))
  = Σ_{m∈[2^jk, 2^jk+y*)} Λ̃(m), each m once (unique (a,t) with m = a+2^j(k+t)). ✓
- Cauchy–Schwarz over 2^j classes and Σ_k(window)² ≤ 2^j Σ_n G(n)² = 2^{j+s}B = y*B. ✓
- Normalization: converting anchors (spacing 2^j) to the sliding integral costs a
  factor 2^j: 2^j·y*·(ξ2^sx) = ξxy*² (since 2^j2^s = y*) — the main term of the
  display; the diagonal Ĉ*(0)-term gives 2^j·y*·1.51x𝓛 = 1.51xy*²𝓛/2^s, inside
  the display's xy*²𝓛³/2^s allowance; the edge/Gibbs/χ₀-translation terms are cited
  to banked §4.2–4.3 (flagged by the adjudicator to the constants audit, not here).
  With 2^s ≥ x^{ϑ_s} all secondary terms are o(xy*²). ✓ Display arithmetic sound.

---

## §3. Task (3): the double refutation of direction (iii) — **SOUND, independent,
## and jointly exhaustive.**

### 3.1 (iii-a) T-monotonicity [PROVED, re-derived]

N(σ,·) nondecreasing ⟹ N(σ,T) ≤ (1/(2T))∫_T^{3T}N(σ,t)dt. If an averaged bound
(1/T)∫_T^{2T}N ≤ M(σ,T) holds for all T, split ∫_T^{3T} ≤ T·M(σ,T) + 2T·M(σ,2T),
so N(σ,T) ≤ (3/2)max(M(σ,T), M(σ,2T)) — for any polynomially-shaped M this is the
pointwise bound of the same strength up to absolute constants (S2's "≤ 6·M(3T/2)-
scale" is the same estimate with lazier constants; direction and shape correct). A
zero COUNT admits no mean-value weakening. ✓

### 3.2 (iii-c) window-uniform damage [PROVED, re-computed exactly]

At (σ,T₁) = (7/10, x^{13/15}), N = T₁^{9/13} (allowed: b₀(1−σ) = 9/13 ✓), relative
damage 𝓛²x^{2σ−2}N = 𝓛²·x^{(9/13)(13/15)+2(7/10)−2} = 𝓛²·x^{3/5−3/5} = 𝓛² —
exponent exactly 0, re-verified — for EVERY cell with y ≤ x/T₁ = x^{2/15}
simultaneously (m(γ) = y in that regime, budget-normalized damage y-free). So no
reweighting/almost-all-cells/averaged-blocks statement separates corner cells. ✓

### 3.3 Configuration-blindness of T-averaged counts, and joint exhaustiveness
### [PROVED at display level]

A T-averaged count is a functional of the zero-counting measure alone, hence inside
S3-B's blind class by definition. The two legs then close BOTH readings of (iii):
- If the averaged hypothesis is of KNOWN strength (a theorem or weaker): the
  synthetic Z satisfies it — Z satisfies the pointwise envelope, and averages of a
  pointwise-satisfied envelope are satisfied — yet Z blows every corner budget
  (S3 §4.2 arithmetic re-checked: positive power of x for θ′ strictly inside the
  corner, exactly zero-power 𝓛² at the boundary per §3.2). So it cannot close the
  corner.
- If the averaged hypothesis is of NEW strength (excludes Z — e.g. it must, since
  Z's local average near T is ≈ T^{9/13} > T^{(2+ϵ)(3/10)}): by (iii-a) it IS the
  pointwise restricted DH up to constants — a relabeling of the hypothesis §70
  already recorded, not a weakening.
The remaining reading — averaging the SIGNED zero-sum rather than the count — is
closed by (iii-b): after the Selberg pair integral, (5.2.1) is a positive functional
of the counting measure (ledger row "LOSSLESS as an upper bound", S3 §2 ✓); the
u-average's oscillation harvest is already spent in the 1/(1+|γ−γ′|) factor, which
is precisely why the method's threshold is the classical 2/15 and not 7/12.
(iii-b)'s "no further gain without beating the classical method at ζ" is
corroborated independently by S2-2/S3 §1.3's identification corner-cell ≡ classical
Selberg integral. **Independence check:** S2 §3 argues from monotonicity + spent
positivity (no witness); S3-B argues from an explicit admissible witness (no
monotonicity). Either alone refutes (iii); together they close every quantifier
placement (averaged-in-T, almost-all-T, almost-all-cells, log-savings — the last by
WGEN §0.2's positive-power display, x^{6/65}-scale gaps at the corner floor vs
𝓛^{O(1)} savings). **Adjudicated verdict REFUTED is CONFIRMED.**

---

## §4. Flags and residual debts (none block A2; all inherited or cosmetic)

- FLAG-1 (§1.4): S3 §0.4/§7 "every honest re-engineering factors through L1 or L2"
  — amend scope on canon fold. Prose only; theorems correctly scoped.
- FLAG-2 (§2.1): S2-2 headline lacks "full tower" qualifier; body unambiguous.
- Inherited, NOT passed by this audit (unchanged status, per the verdict's gates):
  checkpoints C1–C5 (C2 first); the WGEN_PIECEWISE §§2–4 quantifier flow under the
  stratified exponent 1+ϑ_i−ϑ_j−ϑ_s including the σ→1 edge pieces (C4); S2-2's
  edge/Gibbs constants; FB-2 tier-(ii) debts + G5 at 25/32. S2-1 remains
  **PROVED-route, PENDING C1–C5** — this audit discharges the class-separation and
  scoping obligations (verdict §3 gate 1 items "S2 §1.2(a), S2-2 scope, (iii)"),
  not the checkpoints.

## §5. Verification log (all exact-rational, re-computed this session)

- v₂ floor: two independent derivations (§1.1), both PROVED.
- (30/13)(13/15) = 2 exact; b₀(1−ε) − 2 = −(30/13)(ρ₀+δ).
- Slice-cover margin: b₀(1+ρ₀−ε) − 2 = −(30/13)δ < 0 (unconditional slices);
  cover [0,ρ₀) ∪ [ρ₀,ϑ_j] complete, overlapping. ✓ (re-confirming adjudicator §6).
- Z vs restricted cell: exponent −2(ρ₀+δ) + (17/13)(θ′−2/15), sup at θ′ = 2/15:
  −2(ρ₀+δ). Binding-height sup over ALL admissible configs: −(9/13)(ρ₀+δ).
  Height-monotonicity slopes: +17/13 below the Z-boundary, b_env(1−σ)−2 < 0 above
  binding. All < 0 on the restricted tower. [NEW, PROVED]
- (iii-c): (9/13)(13/15) + 2(7/10) − 2 = 0 exact → 𝓛² factor. ✓
- (iii-a) constants: N(σ,T) ≤ (3/2)max(M(σ,T), M(σ,2T)). ✓
- S1 spot-checks: (8/25)² = 0.1024; (8/25)⁴/12 = 8.738·10⁻⁴. ✓

NOT claimed: any discharge of C1–C5; any progress on (DH-pow); any upgrade of
S2-1's grade beyond passing THIS audit's three items; any necessity claim for #9.

**BOTTOM LINE: A2 PASSES.** The restricted functional is provably outside the
S3-A/S3-B fenced class (premise failure, witnessed by the opposite response of the
two functionals to S3's own synthetic configuration, sup-over-configurations margin
x^{−(9/13)(ρ₀+δ)}); S2-2 is scoped to the unrestricted family and is the reason
S2-1's shape is the unique exit; the (iii) refutation is double, independent, and
exhaustive. If the remaining audit tasks and C1–C5 pass, the re-reduction
#9 ⟸ (DH-pow) stands.

NO PUBLISHING — vault only.
