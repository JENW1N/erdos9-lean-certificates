# FABLE_BOOTSTRAP_AUDIT — the WEAK-TO-STRONG GRAM BOOTSTRAP (§94 packet window), adjudicated fail-closed
(2026-07-21, session b3ba2db7. Audit of the §94 packet-bootstrap window's one structural
item: the self-detector layer-cake bootstrap from the homogeneous value-conditioned count
to the full uniform F7 Gram bound. Sources read in full this session: MATH_NOTES §81–§94
(§93–§94 first, then the §86 POL-FRAME entry and the §81–82 chain entries verbatim),
FABLE_POLFRAME_SPEC2.md (spec of record, complete), FABLE_MASTER_CHAIN.md (complete),
FABLE_ROUND2_VERDICT.md (complete), FABLE_TKCOMP_ATTEMPT.md §7 + verdict items 4–5,
FABLE_W0BLOCK_AUDIT.md (B10/B12 usage). Fresh instrument: `bootstrap_check.py` (session
scratchpad; extended this audit with checks C5–C7) — layer-cake constants exact, min-
subadditivity, end-to-end chain on random AND structured 1-separated row systems, the
CONVERSE direction, the coherent-row breakdown, the diagonal fixed point. RESULT: ALL
CHECKS PASS, 0 failures. Grades fail-closed: PROVED / PROVED-numerics / CONDITIONAL /
GAP / REFUTED; every identification between individually-proved objects independently
verified per the §94 meta-lesson. DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — not touched.
NO PUBLISHING — vault only.)

## §0. VERDICT UP FRONT

**BOOTSTRAP-CONDITIONAL.** The algebra is PROVED — and sharpened to an EQUIVALENCE (the
converse also holds in two lines, §2.6) — but the hypothesis it consumes is NOT supplied
by POL-FRAME and cannot be: the weak count is needed for ARBITRARY coefficient vectors b,
a class that (i) strictly contains the hybrid per-interval Montgomery large-values
conjecture that TKCOMP (7.2) [PROVED-arithmetic] already marks as the program's hardness
wall, and (ii) contains the self-detector b = A*c, which violates PF-1 by the maximal
D11/Gauss-column margin and breaks the PF-C/PF-∞ displays at the factorization step
(§3.5). The §94 phrase "POL-FRAME needs only the value-selected case" survives only as an
equivalence-of-formulations statement, NOT as a reduction of the frontier: by §2.6 the
value-conditioned count for arbitrary b and the uniform Gram bound for arbitrary c are the
SAME statement up to X^ε, and the corpus's own binding restructure consequence (TKCOMP
(7.2): detector structure must enter the aggregate) applies to the count form verbatim —
(7.2)'s hard statement is itself value-conditioned. The bootstrap re-prices POL-FRAME's
target back into the class POL-FRAME was invented to escape. What it genuinely banks: the
implication + converse (GB-1/GB-2 below), the exact localization of all remaining content
in the quartic count term (§2.7), and the D11-consistency of the count form (§3.4).
Dial: UNMOVED.

## §1. The claim, in the corpus's notation

Standing objects (SPEC2 §1): interval I, capacity Q = Q_I = q(1+U); 1-separated system
W_I of R rows φ_ν(n) = w(n)^{1/2}χ_ν(n)n^{−it_ν}, |t_ν| ≤ U, n ∼ M; A = the R×M row
operator. The claimed bootstrap:

  (WC)  [hypothesis, "homogeneous value-conditioned count"]: for EVERY b ∈ C^M and
        every V > 0:  #{ν ∈ W_I : |(Ab)_ν| ≥ V} ≪ X^ε( ‖b‖²M/V² + ‖b‖⁴Q/V⁴ ).
  (⟹)  for every |c_ν| ≤ 1:  ‖A*c‖² ≪ X^ε( MR + Q^{1/2}R^{3/2} )   — the full uniform
        F7 Gram bound = the aggregate form of (3.2) (§81(4): G_I ≪ X^ε(MR+Q_I^{1/2}R^{3/2})).

Sanity of (WC)'s shape: at detector coefficients (‖b‖² ≪ X^ε M) it reads R ≪
X^ε(M²/V² + QM²/V⁴) — verbatim the banked per-interval large-value target (§81(4)/§82(5)).

## §2. TASK 1 — the algebra, verified completely (PROVED)

**2.1 The self-detector step.** b := A*c gives ‖b‖² = ‖A*c‖² =: B by definition (the
norm identity is definitional, not an estimate — instrument check C3, exact). And
B = c*(AA*c) = Σ_ν c̄_ν (Ab)_ν ≤ Σ_ν |c_ν||(Ab)_ν| ≤ Σ_ν |(Ab)_ν|, using ONLY |c_ν| ≤ 1
and B real ≥ 0. Exact. ✓

**2.2 Layer cake.** Σ_ν |y_ν| = ∫₀^∞ N_y(v)dv with N_y(v) = #{ν : |y_ν| ≥ v} — exact
(step-function identity; instrument C3, machine-zero). ✓

**2.3 The two integrals (constants exact).** With crossover v₀ = (A/R)^{1/2}:
∫₀^∞ min(R, A/v²)dv = Rv₀ + A/v₀ = 2(AR)^{1/2}. With v₁ = (C/R)^{1/4}:
∫₀^∞ min(R, C/v⁴)dv = Rv₁ + C/(3v₁³) = (4/3)C^{1/4}R^{3/4}. Both re-derived by hand and
certified by quadrature to <1e−9 relative (C1). ✓

**2.4 Min-subadditivity.** min(R, x+y) ≤ min(R,x) + min(R,y) for x,y ≥ 0 (three-case
check; C2, 10⁵ samples, max violation 0). ✓

**2.5 The solve.** Applying (WC) to b = A*c at every v (legal: (WC) is quantified over
ALL b, so it applies to this b whatever its norm — no circularity; the trivial cap
N_y ≤ R is free):
   B ≤ ∫min(R, X^ε(BM/v² + B²Q/v⁴))dv ≤ 2X^{ε/2}(BMR)^{1/2} + (4/3)X^{ε/4}B^{1/2}Q^{1/4}R^{3/4}.
Both right-hand terms carry B^{1/2} ((B²)^{1/4} = B^{1/2}), so for B > 0 divide:
   B^{1/2} ≤ 2X^{ε/2}(MR)^{1/2} + (4/3)X^{ε/4}Q^{1/4}R^{3/4},
and square with (u+v)² ≤ 2u²+2v²:  **B ≤ 8X^ε MR + (32/9)X^{ε/2}Q^{1/2}R^{3/2}.** ✓
(B = 0 trivial. The AM-GM cross-term absorption M^{1/2}Q^{1/4}R^{5/4} ≤ (MR+Q^{1/2}R^{3/2})/2
also verified exactly, C4 — either route gives the display.) The IMPLICATION (WC) ⟹ F7
Gram is **PROVED**. End-to-end instrument (C3, C6): the full chain holds on every random
and structured 1-separated instance, worst B^{1/2}/RHS ratio ≤ 0.43.

**2.6 (NEW, this audit) The CONVERSE — the bootstrap is an equivalence, not a descent.**
Suppose the F7 Gram bound holds uniformly over SUBSYSTEMS (as the corpus states it: (3.2)/
TKCOMP (7.1) are quantified over every 1-separated W_I in scope, hence over subsets). Fix
b, V; let S = {ν : |(Ab)_ν| ≥ V}, N = |S|, c_S = Halász signs on S. Then
   NV ≤ Σ_{ν∈S}|(Ab)_ν| = ⟨b, A_S*c_S⟩ ≤ ‖b‖·‖A_S*c_S‖ ≤ ‖b‖·X^{ε/2}(MN + Q^{1/2}N^{3/2})^{1/2},
so N²V² ≪ X^ε‖b‖²(MN + Q^{1/2}N^{3/2}), i.e. N ≪ X^ε(‖b‖²M/V² + ‖b‖⁴Q/V⁴) — exactly
(WC). (Instrument C5: the two inequalities checked exactly at four thresholds per trial,
all trials.) **GB-2, PROVED.** Consequence: (WC)-for-arbitrary-b ⟺ F7-Gram-for-
arbitrary-c, up to X^ε. The bootstrap changes the FORM of the requirement, not its
strength.

**2.7 Diagonal-consistency (mechanism validation).** Feeding the bootstrap ONLY the
quadratic count N ≤ min(R, X^εB(M+U)/v²) — which IS available for arbitrary b from the
banked coefficient-agnostic B12-genre engine (§82(4) G_diag ≪ X^ε(M+U)R_I; ROUND2 §1:
"coefficient-agnostic") — returns B ≤ 4X^ε(M+U)R, exactly the banked diagonal half of
(3.2), no better, no worse (fixed point B = 2(BMR)^{1/2} ⟺ B = 4MR; instrument C7).
So the mechanism is sound and **the entire open content is confined to the quartic term
‖b‖⁴Q/V⁴ for arbitrary b** — the Halász/capacity half.

## §3. TASK 2 — the quantifier audit (the real question)

**3.1 Does the verified chain need (3.2) for arbitrary unimodular c? YES.** Three
independent corpus anchors: (i) §86(4) K-LAYER CLOSURE DISSOLVED — the architecture of
record removes the detector BEFORE the Gram pairing (Cauchy with Σ|b_n|²W ≪ X^εM as the
only detector input), "makes the coefficient-free (3.2) sufficient"; the Halász signs
that the Cauchy step produces are data-dependent — nothing can be assumed of them, so
"coefficient-free" = arbitrary unimodular c. (ii) TKCOMP (7.1) states the missing
sub-lemma with ARBITRARY unit phases θ_i: |Σ_{i≠j}θ_iθ̄_jG_ij| ≪ X^ε((M+U)R_I +
Q_I^{1/2}R_I^{3/2}) — the rank-one-phase quadratic form, exactly ‖A*θ‖² off the diagonal.
(iii) ROUND2 §1's two-halves discipline ("(3.2) = banked (M+U)R_I-scale diagonal half +
open Q_I^{1/2}R_I^{3/2} aggregate half"). So the bootstrap is NOT unnecessary — its
conclusion is the true consumption form. BUT the arbitrary-c quantifier was never the
open frontier: the banked implication (6.6) ⟹ G_off ≪ X^εQ_I^{1/2}R^{3/2} ⟹ (3.2)
(§86(5), PROVED) is entrywise-Cauchy–Schwarz in c and hence automatically arbitrary-c-
valid. The frontier is (6.6) itself — a mass statement about the DETECTOR-structured
polarized frame, where PF-1 may legally consume the atomic opening. The bootstrap swaps
that frontier for (WC)-at-arbitrary-b.

**3.2 The hypothesis class contains a named conjecture.** Restrict (WC) to X^ε-bounded
coefficients (‖b‖² ≪ X^εM): it becomes R_I ≪ X^ε(M²V^{−2} + Q_IM²V^{−4}) for EVERY
|b_n| ≪ X^ε at V ≥ M^{1/2+δ} — verbatim TKCOMP (7.2)'s "hybrid per-interval form of
Montgomery's large-values conjecture" (PROVED-arithmetic hardness marker: "proving it
coefficient-free would leap decades past the twelfth-moment technology this program is
built on"). And (7.2)'s hard statement is ITSELF value-conditioned (it is a large-values
count) — so value-conditioning per se does not evade the wall. (WC) is strictly larger
still: b = A*c is not X^ε-bounded (a coherent sum of R rows; ‖b‖_∞ can reach R^{1/2}·
RMS-scale and beyond on sparse sets). **The bootstrap's reduced target sits at or above
the (7.2) wall.** The (7.2) binding consequence — "detector structure (or family
positivity) must enter the aggregate, not the entries" — is precisely what POL-FRAME v2
implements (SPEC2 §2.3 guard: PF-1 canNOT be coefficient-free, MUST consume the atomic
structure and the selection). The bootstrap reverses that forced restructure direction.

**3.3 The §94 meta-lesson applies to the window's own claim.** The window glued two
individually-sound objects: (a) the value-conditioned count POL-FRAME's machinery
targets — detector-class b, where PF-1's route exists; (b) the value-conditioned count
the bootstrap consumes — arbitrary b including the self-detector. Same display, different
quantifier class. The identification (a) ≡ (b) is exactly the mis-identification genre
the §94 meta-lesson names (and the window's own caveat list honestly flagged it: "requires
the weak count for ARBITRARY detectors b (incl. b = A*c — outside the truncated-Möbius
class)"). The audit confirms: the caveat IS the verdict.

**3.4 What the count form genuinely buys (D11-consistency — the honest positive).**
Check (WC) on the full D11 object (§86(2)/SPEC2 §2.4: q = M, U = M^{2δ}, R = M^{1+2δ},
Gauss-genre columns, V ≍ M^{1/2}, ‖b‖² ≍ M): target X^ε(M²/V² + M²Q_I/V⁴) =
X^ε(M + M^{1+2δ}) ≥ R — D11 SATURATES (WC) exactly and does not violate it; likewise its
Gram mass G_cross ≍ R² = M^{2+4δ} exactly saturates the F7 form Q_I^{1/2}R^{3/2} =
M^{2+4δ} (the REFUTED geometry-only TF-LS had the sharper q^{1/2}R^{3/2} = M^{2+3δ}).
So the count form carries its own selection at every threshold and survives where
geometry-only TF-LS dies — structurally consistent with §86(2) ("V enters through the
SELECTION"), and the instrument's C6b shows the complementary face: drop separation
(fully coherent rows) and the needed count constant grows exactly like R (10/40/160 at
R = 10/40/160). The equivalence GB-1/GB-2 plus D11-saturation is a genuine clarification
of WHERE the F7 bound lives: it is the exact boundary of what is true coefficient-free.

**3.5 PF-C/PF-∞ walked with b = A*c (which steps use only ‖b‖², which break).**
Write b = A*c: b_n = w(n)^{1/2}Σ_μ c̄_μχ̄_μ(n)n^{it_μ}. The short-moment shifted
coefficient product becomes the R²-term double character sum
   b_{n+hq₁}b̄_n = w^{1/2}w^{1/2}·Σ_{μ,μ′} c̄_μc_{μ′}· χ̄_μ(n+hq₁)χ_{μ′}(n)·(n+hq₁)^{it_μ}n^{−it_{μ′}}.
Per (μ,μ′), the c_h-point DFT is a complete Gauss-type sum concentrated at the single
cell determined by the induced character χ̄_μχ_{μ′} (unimodular kernel at its own
conductor, Theorem F(i) genre), offset by the (t_μ−t_{μ′}) archimedean band. Step audit:
- **(PF-C) BREAKS at the factorization.** a_i(ω) = (HMc_h)^{−1/2}𝒜_{i,h}(j)u_i(ω) with
  |u_i| ≪ X^ε requires the atomic opening of b (Dirichlet convolution into O(X^ε)-mass
  copies, §82(1) — a property of the c_{L1}c_{L2} class). b = A*c has no such opening;
  the honest display is a_i(ω) = (HMc_h)^{−1/2}Σ_{μ,μ′}c̄_μc_{μ′}𝒜^{(μ,μ′)}_{i,h}(j)
  with each 𝒜^{(μ,μ′)} cell-concentrated. No X^ε bound on the cell weight exists.
- **(PF-∞)/PF-1 FAIL by the maximal margin.** The dual mass of the packet sits on ≤ R²
  point-mass cells (generically ≪ N_i of them); band-relative flatness fails by up to the
  full factor N_i — the D11/Gauss-column mechanism of SPEC2 §2.4 verbatim ("the packet
  transform of a Gauss column is a POINT MASS"). The SPEC2 §2.3 guard fires exactly here.
- **Band-Parseval ‖a_i‖²₂ SURVIVES** (an identity, coefficient-agnostic): ‖a_i‖²₂ ≪
  X^ε·B/M in unit currency — the ℓ² accounting is fine for any b.
- **PF-2/PF-2a SURVIVE** (coefficient-independent fibre geometry — as the D11
  adjudication already established).
- **PF-3a BREAKS** (conditional on PF-1). **PF-3b/B5** is kernel-side and survives as a
  statement, but has no coefficient-side partner left to compose with.
- **The §5 fibre-Cauchy re-run BREAKS** — its τ/band ledger N_i ≍ qM²(1+|t_i|)/V⁴
  presupposes the smooth-atom band structure that b = A*c does not have.
- **h = 0 split + B10/B12/G_diag SURVIVE** (coefficient-agnostic engine, ROUND2 §1) —
  hence §2.7: the quadratic half of (WC) is available for arbitrary b; the ENTIRE gap is
  the quartic half.
- **The window's own flat-phase normalization BREAKS:** §94's packet construction spends
  largeness into equal-modulus phases (γ = D/(√q₁|D|)); the self-detector's amplitudes
  are maximally non-flat.

## §4. TASK 3 — separation and system hypotheses

**4.1 Same system: CLEAN.** The bootstrap applies (WC) only to counting sets
S(v) = {ν ∈ W_I : |(Ab)_ν| ≥ v} ⊆ W_I. 1-separation, |t_ν| ≤ U, the interval I, Q_I and
M are ROW properties, inherited by every subset; the min(R,·) cap is trivial. No
different system is smuggled in — provided (WC) is stated subset-monotonely (for every
1-separated system in I, which is how the corpus states every count of this genre). The
same-W_I worry in the task is answered: RESPECTED.

**4.2 Threshold/scale scope: the REAL rider — the tight thresholds are saturated on the
whole floor.** The count is consumed on v ≥ v₀ ≍ (X^εBM/R)^{1/2} (below v₀ the R-cap
pays), and packet machinery at threshold v runs at polarization scale q₁(v) ≍ v²/M. In
the tight case (B ≳ MR — the diagonal floor, always reached by sup over c) every
consumed threshold has q₁(v) ≳ B/R ≳ M ≥ q whenever q ≤ M = X^{1/2}: **on the entire
conductor-floor range q ∈ [X^{2/15}, X^{1/2}) every consumed threshold sits in the
PF-0(α)-SATURATED regime**, deeper than the original V's saturation by the factor
q₁(v₀)/q₁(V) ≍ M²/V² = M^{3/5} at σ = 7/10. The bootstrap does not merely inherit
PF-0(α)/POL-SAT (§93: saturated interior OPEN, worst deficit X^{3/20}) — it moves the
load-bearing thresholds INTO it. Any consumer must supply (WC) in the saturated regime,
where the polarization frame does not exist as stated.

**4.3 Parallel flags (recorded, not new):** the §90 interface flag (α) — banked diagonal
(M+U)R vs F7's MR, compose iff U ≤ M or U² ≪ Q_IR_I — applies to the bootstrap's output
verbatim; the Λ ↔ G / B6-γ normalization dictionary audit is orthogonal and untouched.

## §5. Verdict detail + the exact statements of record

**GB-1 (PROVED, banked-worthy).** For any R×M operator A: if (WC) holds for every
b ∈ C^M and every V > 0, then ‖A*c‖² ≤ 8X^εMR + (32/9)X^{ε/2}Q^{1/2}R^{3/2} for every
|c_ν| ≤ 1. (Pure algebra: §2.1–2.5; no arithmetic input.)

**GB-2 (PROVED, banked-worthy).** Conversely, the F7 Gram bound uniform over subsystems
implies (WC) with the same parameters up to X^ε (§2.6). Hence (WC) ⟺ uniform F7 Gram —
an equivalence of formulations of the SAME open object, the aggregate half of (3.2).

**The exact gap (were anyone to consume the bootstrap):** (WC) for b outside the atomic
class — equivalently, by §2.7, the quartic half #{ν : |(Ab)_ν| ≥ V} ≪ X^ε‖b‖⁴Q_I/V⁴ in
its dominance range, for arbitrary b: at X^ε-bounded b this is already TKCOMP (7.2)'s
named Montgomery conjecture; at b = A*c it additionally breaks PF-C/PF-∞/PF-1 and the
flat-phase normalization (§3.5), and its tight thresholds are PF-0(α)-saturated on the
whole floor (§4.2). Nothing banked closes any part of this; nothing banked obstructs the
count form specifically (D11 saturates, does not refute — §3.4).

**What would upgrade the verdict to BOOTSTRAP-BANKED-as-reduction:** a proof route for
the value-conditioned count at arbitrary b that beats the Gram route — i.e., machinery in
which the per-threshold self-selection substitutes for the detector's atomic structure.
Fail-closed note: (7.2) is itself value-conditioned, so no such route is visible in the
corpus; this would be Montgomery-class progress and should be treated as such.

## §6. Fail-closed ledger

- PROVED (this file): GB-1 (the bootstrap implication, constants 8 and 32/9 explicit);
  GB-2 (the converse; equivalence (WC) ⟺ uniform F7 Gram); the two layer-cake integrals
  with exact constants 2 and 4/3; min-subadditivity; the diagonal fixed point B = 4(M+U)R
  from the quadratic-only count (§2.7); D11 saturates-not-violates (WC) and the F7 form
  (§3.4); subset-inheritance of 1-separation/|t| ≤ U (§4.1); saturation of all consumed
  thresholds for q ≤ M in the tight case (§4.2).
- CONFIRMED FROM THE CORPUS (independently re-read): the chain's consumer is
  arbitrary-unit-phase (3.2) (§86(4), TKCOMP (7.1), ROUND2 two-halves) — the bootstrap's
  conclusion is the true target; (6.6) ⟹ (3.2) is already arbitrary-c-valid, so the
  c-quantifier was never the frontier.
- REFUTED-AS-A-REDUCTION: the §94 reading "POL-FRAME needs only the value-selected
  case" — by GB-2 the reduced target is equivalent to the full uniform Gram bound; by
  §3.2 it contains TKCOMP (7.2)'s named conjecture; by §3.5 POL-FRAME's machinery cannot
  reach it (PF-1's detector half is load-bearing and false for b = A*c). Survives only
  as GB-1/GB-2 (equivalence of formulations).
- GAP (named, if ever consumed): (WC) at arbitrary b — the quartic/capacity half; scope
  riders §4.2 (saturated thresholds) and §4.3 (M+U vs M interface).
- NOT TOUCHED: PF-1/2/3, (6.6), W0-SC, R3ε, census, B6/γ, POL-SAT, all banked theorems;
  the §94 side items (signed spectral witness, GRH(2-power) closure) are outside this
  audit's scope.
- Scripts: `bootstrap_check.py` (session scratchpad; C1–C4 from the window session,
  C5–C7 added this audit; ALL CHECKS PASS, 0 failures).

**VERDICT: BOOTSTRAP-CONDITIONAL.** The weak-to-strong Gram bootstrap is algebraically
correct and is hereby banked as the two-sided equivalence GB-1/GB-2: the homogeneous
value-conditioned count at arbitrary coefficients is the same object as the uniform F7
Gram bound (3.2)-aggregate, up to X^ε and with exact constants (8, 32/9; layer-cake 2,
4/3). It is NOT a reduction of POL-FRAME's frontier: the corpus's verified chain does
need (3.2) at arbitrary unimodular c (§86(4)/TKCOMP (7.1)), but the banked route to
arbitrary-c — (6.6) with entrywise Cauchy–Schwarz — already handles that quantifier, and
the bootstrap's hypothesis exchanges the detector-structured mass statement (6.6) for a
count over a coefficient class (arbitrary b, including the self-detector b = A*c) that
strictly contains the TKCOMP (7.2) Montgomery conjecture, breaks PF-C/PF-∞/PF-1 by the
D11/Gauss-column mechanism, and concentrates its tight thresholds in the PF-0(α)-
saturated regime across the entire conductor floor. The separation and interval-length
hypotheses ARE respected (same W_I, subsets inherit — the bootstrap is clean on that
axis), and the count form is D11-consistent (saturation, not violation), so nothing here
refutes it; but as a program item it is a re-formulation of the open aggregate half of
(3.2), not a descent below it. POL-FRAME's open ledger (SPEC2 §6 + W0-SC) is UNCHANGED
by this audit. DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED. NO PUBLISHING — vault
only. PENDING-AUDIT (canon discipline): the next housekeeping pass should fold GB-1/GB-2
+ this verdict into §94's ledger entry.
