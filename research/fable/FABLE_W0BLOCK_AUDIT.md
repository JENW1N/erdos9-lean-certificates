# FABLE_W0BLOCK_AUDIT — the SHIFT-ZERO BLOCK of the polarized short moment (§91 Flag 1: circularity audit)
(2026-07-21, session b3ba2db7, audit task on §91 NEW FLAG 1. Sources read in full this session:
MATH_NOTES §§80–82, §§86–91; FABLE_POLFRAME_SPEC2.md (whole file); FABLE_TKCOMP_ATTEMPT.md
(whole file); FABLE_TIED_VERDICT.md §§1–2; FABLE_R3_LEDGER.md §4 (pairing-principle display);
FABLE_DETGRAM_ATTEMPT.md §§1–2 (G_diag definition); AGENT4_CROSS_D_DECOUPLING_OBSTRUCTION.md
§§6–7 (spot-check of the (6.14) citation). FABLE_CRUX_SYNTHESIS.md does NOT exist on disk
(the §90(D) synthesis task has not produced its file); noted, nothing assumed from it.
Grades fail-closed: PROVED / BANKED / CONDITIONAL / GAP / REFUTED. The expected answer was
not used as input: §1–§2 derive the block algebra from the orthogonality identity alone,
and the verdict is read off the derived display. DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 —
not touched. NO PUBLISHING — vault only.)

## §0. VERDICT UP FRONT

**COUPLING-KILLED (primary), with one named scalar residue lemma (W0-SC, stated exactly in
§4) — and definitively NOT CIRCULAR.** Decomposed:

1. **The literal h = 0 block: NO-COUPLING, by construction (PROVED, §1).** In POL-FRAME's
   committed ordering (per-vector short moment BEFORE the Cauchy across characters — §86
   headline, §81(2) rigidity, PF-SPEC2 §1.1 where the shift range is explicitly 1 ≤ |h| ≤ H)
   the h = 0 class is born inside the modulus-square |D_i(ψ)|², i.e. inside a diagonal-in-i
   object, and is split off as the scalar φ(q₁)Σ|b_n|²W BEFORE any pairing exists. It cannot
   couple i ≠ j. The window's "h = 0 (equivalently completed w = 0)" is a MIS-IDENTIFICATION
   of two different variables (pre-completion shift class h vs pair-level completed shift w);
   the equivalence fails in the committed architecture.

2. **The genuine pair-level shift-zero block (completed w = 0) EXISTS and does couple
   i ≠ j — but its kernel VANISHES IDENTICALLY off a sparse near-diagonal class (PROVED,
   one-line orthogonality, §2).** At w = 0 the pair kernel is the complete untwisted
   two-character sum Σ_{u mod c_h} χ_iχ̄_j(1+hq₁u); this is a complete sum of a Postnikov
   character over its full period and equals 0 EXACTLY unless χ_iχ̄_j is principal on the
   completion group, i.e. unless the pair conductor satisfies c_ij ≤ q₁·2^{v₂(h)} (the
   "q₁-CLOSE class"). So S(0) is not dense: **B∘S(0) is supported on a banded, sparse set**,
   and the imagined dense i ≠ j coupling that would need Gram-type cancellation does not
   exist. Corpus concordance: this is the same mechanism already displayed post-Gram in
   TKCOMP (3.1) ("the w = 0 would-be main term is ANNIHILATED by the kernel for every
   off-diagonal pair, C(0) = 0 when A ≠ B — the completion is main-term-free off the
   diagonal", PROVED there via Theorem F(iii)'s support law {v₂(w) = δ}), and the F-phase
   analogue is the banked centered-residual-zero package (CROSS_D Thm 3 / (6.14)–(6.19),
   AGENT2 (7.7)–(7.15), DYADIC (5.6), R3.3 pairing principle — as quoted by
   FABLE_TIED_VERDICT §2(1) and FABLE_R3_LEDGER §4).

3. **The surviving w = 0 mass (the q₁-close class, including exactly-equal characters at
   distinct t's) is a SCALAR object of B10/B12 genre — a small-conductor hybrid discrete
   mean value, NOT a Gram estimate.** Bounding it is a routine-looking one-page ledger
   (Lemma W0-SC, §4) that consumes: the coefficient-agnostic discrete mean-value theorem
   (B12-genre; the same engine that closed G_diag ≪ X^ε(M+U)R_I unconditionally, §82(4)),
   the banked lcm-closure/atomic dual-mass X^ε collision count (§86(5)), and the Theorem
   F(ii) O(1)-partner near-diagonal fence. It does NOT consume (3.2), TF-LS, or any
   POL-FRAME output. GAP until written; plausibility margin computed in §4.3 is polynomial
   (M^{2−2σ} = M^{3/5} of room at σ = 7/10).

4. **NOT CIRCULAR — the block never needs (3.2)'s open content (§5).** (3.2) = X^ε(MR_I +
   Q_I^{1/2}R_I^{3/2}) splits into the banked diagonal-scale half (MR_I-genre, = B10/G_diag,
   closed unconditionally §82(4)) and the open aggregate half (Q_I^{1/2}R_I^{3/2}, = TF-LS,
   the actual frontier). The w = 0 block lands entirely at the diagonal scale (M+U)R_I: its
   bound uses exact orthogonality + scalar mean values only. The D8/w=0-rigidity danger is
   answered structurally in §5: rigidity says post-Gram transforms cannot CREATE w ≠ 0; it
   does not say the w = 0 block of a PRE-Gram lift equals the old stuck object — and it
   does not (§5.2, the per-vector completion has already separated the trace-function
   characters at w = 0, which the old raw Gram had not; that separation is exactly what
   makes the orthogonality kill available).

Flag 1 of §91 is hereby DISSOLVED as a circularity threat and REDUCED to the named scalar
lemma W0-SC (§4), which joins the POL-FRAME open ledger alongside PF-1's detector half —
strictly below it in expected difficulty. Dial: UNMOVED.

---

## §1. The h = 0 block, from the orthogonality identity (task (1), first half)

**1.1 The identity.** For q₁ = 2^k, odd-supported coefficients c_n, the short local second
moment is
    Σ_{ψ mod q₁} |Σ_n c_n ψ(n)|² = φ(q₁) Σ_{n ≡ n′ (q₁)} c_n c̄_{n′}
                                  = φ(q₁) [ Σ_n |c_n|² + Σ_{h≠0} Σ_n c_n c̄_{n+hq₁} ].
With c_n = w(n/M) b_n χ_i(n) n^{−it_i} (a SINGLE i — this is the committed per-vector
ordering, §86: "SHORT LOCAL SECOND MOMENT at q₁ ≍ V²/M creating shifted products
χ(n+hq₁)χ̄(n)", same χ on both legs):
- **h = 0 term:** φ(q₁) Σ_n |w(n/M)b_n|² — SCALAR: free of χ_i AND of t_i. Scale check
  (banked §86(6)): φ(q₁)·X^ε M ≍ q₁M·X^ε ≍ X^ε V² — the diagonal-critical mass; summed
  over i it is ≪ X^ε V²R_I, i.e. exactly the tolerable diagonal budget, by B12-genre
  ‖b‖² ≪ X^ε M alone. Nothing else is needed. [PROVED — it is the one-line term of the
  orthogonality identity.]
- **h ≠ 0 terms:** carry χ_i(1+hq₁n̄) = e_q(A_i·ℓ(1+hq₁n̄)) — conductor c_h = q/(q₁2^{v₂(h)})
  — and get Poisson-completed into the per-vector cells ω = (h,j) with coefficients a_i(ω)
  (PF-SPEC2 §1.2–1.3, where the range is EXPLICITLY 1 ≤ |h| ≤ H: the spec's frame contains
  NO h = 0 cells at all).

**1.2 Where the pairing happens — and where it cannot.** The polarization (Cauchy across
characters / the frame Gram) is applied to Σ_i M_i with M_i := Σ_{h≠0,j} a_i(ω) S_{A_i,h}(j)
— i.e. AFTER the h = 0 scalar has been split off. The h = 0 class therefore sits on the
i = j diagonal BY CONSTRUCTION: it is created inside |D_i(ψ)|², a square, before any
cross-i object exists. **The pre-Gram polarization map never creates an i ≠ j coupling at
h = 0.** [PROVED — this is not an estimate but an ordering fact; it is the direct answer to
the task's crux question.]

**1.3 The counterfactual that shows where circularity WOULD live (instructive, fail-closed).**
If instead the short moment were applied AGGREGATE-FIRST — to E(ψ) := Σ_i θ_i D_i·ψ — the
h = 0 class of Σ_ψ|E(ψ)|² would be
    φ(q₁) Σ_n |w b_n|² Σ_{i,j} θ_iθ̄_j χ_iχ̄_j(n) n^{−i(t_i−t_j)}
— the |b|²-weighted PAIR GRAM, i.e. precisely the OLD stuck object, needing (3.2)-genre
input: genuinely CIRCULAR. So the window's fear is the correct diagnosis of the WRONG
ordering. The corpus committed to the per-vector ordering for exactly this reason well
before this audit (§81(2): shifts must be created "SEPARATELY BEFORE the common
n-coordinate forms"; §86(2): V enters through selection; PF-SPEC2 §1). The window-1
manuscript's block V^{−2}a*(B∘S(0))a is what one writes when the two orderings are blurred;
in the committed architecture that matrix block occurs only at the pair-completion level,
where §2 applies.

## §2. The pair-level w = 0 block: exact display and the vanishing (task (1), second half + task (3))

**2.1 Where i ≠ j coupling genuinely appears.** Bounding Σ_i M_i requires a second-moment /
Prop-3₂-style step over the SHARED cell space: extend j to complete residues mod c_h
(positivity), then open the square:
    Σ_{h≠0} Σ_{j mod c_h} | Σ_i ã_i(h,j) S_{A_i,h}(j) |²
      = Σ_{i,i′} Σ_{h≠0} Σ_{j mod c_h} ã_i ã̄_{i′}(h,j) · S_{A_i,h}(j) S̄_{A_{i′},h}(j),
plus the cross-(h,h′) companion (see 2.4). The i ≠ i′ terms are real. Expanding the
coefficient product over j in its dual modes w mod c_h (the second completion), the (i,i′,h)
term becomes Σ_w [ã_iã̄_{i′}]^(w) · C^{(h)}_{A_i,A_{i′}}(w), with pair kernel
    C^{(h)}_{A_i,A_{i′}}(w) := Σ_{j mod c_h} S_{A_i,h}(j) S̄_{A_{i′},h}(j) e_{c_h}(−jw).
**The w = 0 block of the polarized object is, exactly, Σ_{i≠i′} Σ_h [ã_iã̄_{i′}]^(0) ·
C^{(h)}(0)** — this is the honest referent of the window's B∘S(0).

**2.2 The kernel at w = 0 (PROVED, one line).** By the branch-free substitution (Theorem F
genre; here directly, since the two trace functions share the SAME shift h and the j-twists
cancel at w = 0):
    C^{(h)}_{A_i,A_{i′}}(0) = Σ_{j} S S̄ = c_h · Σ_{u mod c_h} e_q( (A_i − A_{i′})·ℓ(1+hq₁u) )
(Parseval/orthogonality collapses the double u-sum to the diagonal). The map
u ↦ ℓ(1+hq₁u) is, by the Postnikov chart (TWELFTH_P2_FULL Lemma 2₂, banked), a bijection
onto the additive group (hq₁·2²-genre)Z/qZ ≅ Z/c_h: the inner sum is a COMPLETE sum of the
character u ↦ χ_iχ̄_{i′}(1+hq₁u) over its full period — the complete untwisted
two-character sum of the task statement. Hence, EXACTLY:
    (W0-VAN)  C^{(h)}_{A_i,A_{i′}}(0) = 0   unless  c_{ii′} := 2^{n−v₂(A_i−A_{i′})} ≤ q₁·2^{v₂(h)},
i.e. unless the pair is q₁-CLOSE at depth v₂(h); and = c_h·φ(c_h)-mass when principal
(exactly-equal characters: A_i = A_{i′}, the same-χ-different-t class, plus the near-
principal shell). *Proof of the vanishing:* complete sum of a nontrivial character over a
full period is zero — the pairing principle in its simplest form; no cancellation estimate,
no F-phase machinery, no coefficient input. ∎

**2.3 Does the vanishing kill the coupling? YES, off the q₁-close class — and the survival
class is sparse.** For each i, the ordered partners i′ with c_{ii′} ≤ q₁2^v number at most
(q₁2^v)·(t-multiplicity 1+U)-genre, against R_I total — a banded support. The kernel that
survives is PRINCIPAL: no oscillation left, pure φ-mass — i.e. the surviving block is a
SCALAR quadratic form (character variable dead, only the t-aspect and the h,j bookkeeping
alive). It is exactly a small-conductor hybrid discrete-mean-value object: Lemma W0-SC, §4.

**2.4 Cross-shift pairs (h ≠ h′) at w = 0.** Pairing cells with different shift classes
gives kernels Σ_j S_{A_i,h}(j)S̄_{A_{i′},h′}(j)e(−jw); at w = 0 the same computation
produces the complete sum of u ↦ e_q(A_i·ℓ(1+hq₁u) − A_{i′}·ℓ(1+h′q₁u)), whose leading
datum is (A_ih − A_{i′}h′)q₁ — vanishing EXACTLY unless the collision congruence
A_ih ≡ A_{i′}h′ (mod the appropriate 2-power) holds. The number of colliding (h,h′) pairs
is the banked h-collision/lcm-closure count, ≪ X^ε total (§86(5); consumed in the same role
by PF-SPEC2 §3.4). So cross-shift w = 0 coupling is: zero off collisions, and on the ≪ X^ε
colliding classes it joins the W0-SC scalar ledger with an X^ε multiplicity factor. [BANKED
input + the same one-line vanishing; composition into W0-SC is part of §4's one page.]

## §3. Corpus check (task (2)): does any display already separate the shift-zero block?

- **YES — TKCOMP §3, display (3.1) + Theorem F(iii)/(iv) (PROVED there, twice-certified):**
  the post-Gram completion is written as Q^{−1}Σ_w C_{A_i,A_j}(w)𝒜_τ(w) with the w = 0 term
  isolated and ANNIHILATED off-diagonal (C(0) = 0 for A ≠ B, support exactly {v₂(w) = δ});
  the diagonal w = 0 spike is the (Q/2)(1_{w=0} − 1_{w=Q/2}) law. This is the shift-zero
  separation, already in the corpus at the post-Gram level, with exactly the dichotomy this
  audit re-derives pre-Gram (vanishing off-diagonal / principal spike on-diagonal).
- **YES (F-phase analogue) — FABLE_TIED_VERDICT §2(1) (quoting CROSS_D Thm 3, (6.14)/(6.19);
  AGENT2 (7.7)–(7.15); DYADIC (5.6)) and FABLE_R3_LEDGER §4 (R3.3 ⟹ pairing principle):**
  on complete boxes/layers the centered residual of the complete untwisted two-character sum
  is identically zero. Consistent with (W0-VAN); note (W0-VAN) itself needs only the GL(1)
  orthogonality, not these deeper F-phase results — they are cited as concordance, not
  consumed. (Citation hygiene: the (6.14) inside AGENT4_CROSS_D_DECOUPLING_OBSTRUCTION.md is
  a different display (row-reversal symmetry); the operative complete-coordinate vanishing
  citation chain is the one in FABLE_TIED_VERDICT §2(1). Flagged so future audits don't
  chase the wrong (6.14).)
- **PF-SPEC2 §1: the polarized frame is built with 1 ≤ |h| ≤ H — the h = 0 cell does not
  exist in the frame**; the h = 0 scalar is (implicitly) split off before (PF-C). This audit
  makes that split explicit (§1.1). PF-SPEC2 does NOT display the pair-level w = 0 block —
  its mass accounting (PF-1/2/3) is stated on the generic (w ≠ 0-dominated) object; W0-SC
  (§4) is the missing companion display and should be added to the POL-FRAME open ledger.
- **§82(6) (entrywise-tautological):** consistent — the w = 0 block treated ENTRYWISE
  (absolute values on C^{(h)}(0)) would inject φ(c_h)-masses on the q₁-close band and
  tautologize; the kill is the AGGREGATE/complete-sum structure (exact orthogonality), which
  is precisely §82(6)'s "the saving must be AGGREGATE" at the shift-zero stratum.
- FABLE_CRUX_SYNTHESIS.md: does not exist on disk (checked); nothing to reconcile.

## §4. The residue: Lemma W0-SC (stated exactly; GAP until its one page is written)

**4.1 Statement (Lemma W0-SC — shift-zero same/close-character ledger).** In the notation of
PF-SPEC2 §1 (unit-mass currency, cells ω = (h,j), 1 ≤ |h| ≤ H, unsaturated regime PF-0(α)),
let 𝒞 := {(i,i′) ∈ W_I², i ≠ i′ : c_{ii′} ≤ q₁·2^{v₂(h)} for some admissible h, or
δ_{ii′} ≥ n−2}. Then
    (W0-SC)  V^{−2} · | Σ_{(i,i′)∈𝒞} Σ_{v≥0} Σ_{colliding (h,h′): v₂=v} [ã_iã̄_{i′}]^(0) ·
              C^{(h,h′)}(0) |  ≪  X^ε (M + U) R_I,
where C^{(h,h′)}(0) are the principal-kernel masses of §2.2/2.4. Equivalently, undoing the
j-completion at principal kernel: the t-aspect/small-conductor hybrid second moment of the
shifted-product polynomials Σ_n w w̄ b_n b̄_{n+hq₁} (n(n+hq₁)-arch)^{−i(t_i−t_{i′})}·
χ_iχ̄_{i′}(≤ q₁-conductor), over the 1-separated family W_I.
**Inputs it is permitted to consume (all banked, all scalar):** the coefficient-agnostic
hybrid discrete mean-value theorem (B12-genre; the §82(4) engine that closed
G_diag ≪ X^ε(M+U)R_I — B10), applied at modulus ≤ q₁2^v; the lcm-closure/atomic-dual-mass
X^ε bounds for Σ_h Σ_n |b_nb̄_{n+hq₁}|² and for the (h,h′) collision count (§86(5));
Theorem F(ii)'s O(1)-partner fence for δ ≥ n−2 (TKCOMP §1); the H^{−1} short-moment
normalization and φ(q₁)V^{−2} prefactor (PF-SPEC2 §1.4 dictionary — the currency fence).
**Inputs it must NOT consume (circularity fence):** (3.2)'s aggregate half, TF-LS, (6.6),
or any POL-FRAME deliverable.

**4.2 Why this is the right statement.** By §1 the h = 0 class contributes only the scalar
diagonal (inside the (M+U)R_I budget by B12 alone); by §2 the pair-level w = 0 block
vanishes off 𝒞 identically; on 𝒞 the kernel is principal/scalar. So (W0-SC) is EXACTLY the
totality of what the window's block V^{−2}a*(B∘S(0))a can contain in the committed
architecture — B∘S(0) is supported on 𝒞 with scalar entries.

**4.3 Plausibility margin (computed, not banked).** Per vector i, q₁-close partners at
depth v: ≤ q₁2^v·U′-genre with the v-stratum h-multiplicity H2^{−v} — the v-ledger
telescopes against the lcm-closure X^ε. Crude Schur row-mass: q₁U′ = V²U′/M = M^{2σ−1}U′
≤ M·U′-genre, against target (M+U): room M^{2−2σ} = M^{3/5} at σ = 7/10 before the MVT's
(M+U)-collapse of the naive M·U′ is even invoked. Same-character pairs (c_{ii′} = 1):
literally the B10/G_diag object at polarized coefficients — the §82(4) engine applies
coefficient-agnostically. No wall is visible; but fail-closed the ledger is GAP until the
page is written (the currency dictionary §1.4 of PF-SPEC2 is exactly where a spurious
M^{±1/2} would enter — write it in unit-mass currency end-to-end).

## §5. The D8/rigidity reconciliation (why the flag's danger clause does not fire)

**5.1 What D8/§81(2) actually says.** Conjugating a post-Gram multiplier by the FIXED trace
frame yields a convolution operator supported entirely at w = 0 — i.e. post-Gram transforms
cannot CREATE nonzero shifts. It is a statement about which transforms generate shift
structure, NOT a statement that any w = 0 block equals the old raw-Gram object.

**5.2 Why the pre-Gram w = 0 block is NOT the old stuck object.** The old (refuted) routes
were stuck because their whole mass sat at w = 0 with the pair kernel equal to the raw
|b|²-weighted correlation — nonzero, dense in (i,j), needing exactly the unavailable
aggregate cancellation. In the polarized frame the per-vector completion has ALREADY
factored each vector into trace-function modes BEFORE pairing; at w = 0 the pair kernel is
therefore the COMPLETE two-character orthogonality sum — zero off the q₁-close band
(W0-VAN). The character separation performed pre-Gram is precisely what converts the w = 0
block from "dense, needs (3.2)" to "sparse, scalar, needs B10/B12". The rigidity theorem is
untouched: the shifts w ≠ 0 (which carry the generic mass and the actual difficulty) were
created pre-Gram, as D8 requires; the w = 0 block is the part D8 permits, and it happens to
be the part orthogonality kills.

**5.3 The two (3.2)-halves discipline (the circularity test, applied).** (3.2) =
X^ε(MR_I + Q_I^{1/2}R_I^{3/2}). Banked half: MR_I-scale diagonal/same-character content
(§82(4), unconditional). Open half: Q_I^{1/2}R_I^{3/2} aggregate cancellation (TF-LS/POL-
FRAME's actual target). The w = 0 block, after (W0-VAN), requires ONLY the banked half's
genre at (M+U)R_I — at no point does any step above invoke square-root cancellation over
the pair family, arbitrary-subset Gram bounds, or (6.6). CIRCULARITY: ABSENT.

## §6. Fail-closed ledger

- PROVED (this file): §1.1–1.2 the h = 0 class is per-vector scalar and pre-polarization by
  construction (NO-COUPLING at h = 0); §1.3 the aggregate-first counterfactual locating the
  genuine circularity in the OTHER ordering; §2.2 (W0-VAN) exact vanishing of the pair-level
  w = 0 kernel off the q₁-close class (one-line complete-sum orthogonality via the Postnikov
  chart); §2.3 sparsity/banded support of B∘S(0); §5 the rigidity reconciliation and the
  two-halves circularity test (ABSENT).
- BANKED (consumed, with sources): orthogonality identity + q₁-scale (§86(6)); Postnikov
  chart Lemma 2₂ (TWELFTH_P2_FULL, via PF-SPEC2/TKCOMP); Theorem F(ii)/(iii)/(iv) + display
  (3.1) w = 0 annihilation (TKCOMP §§1,3); G_diag ≪ X^ε(M+U)R_I = B10 (§82(4)); atomic
  dual masses + lcm-closure (§86(5)); centered-residual-zero package (TIED_VERDICT §2(1)
  citation chain) as concordance only.
- GAP (new, named): **Lemma W0-SC** (§4.1) — the q₁-close/same-character scalar ledger,
  target X^ε(M+U)R_I, inputs restricted to B10/B12-genre + lcm-closure + F(ii); one page,
  polynomial room (§4.3). Joins the POL-FRAME open ledger (PF-SPEC2 §6) as item 0-bis,
  BELOW PF-1 in expected difficulty.
- REFUTED (of the window's framing, not of any banked item): the identification
  "h = 0 ⟺ completed w = 0" as a description of the committed architecture (§1); the
  implicit premise that B∘S(0) is dense (§2.3).
- Citation hygiene flag: "(6.14)" is overloaded across the corpus (§3, third bullet).
- NOT claimed: any bound on the w ≠ 0 mass (that is PF-1/2/3 + (6.6), untouched); any
  progress on PF-0(α)/(β), R3ε, census, or the B6/γ prefactor audit (parallel, §89 —
  W0-SC's display shares the quotient modulus c_h and must respect that audit's outcome).

**DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED. NO PUBLISHING — vault only.
PENDING-AUDIT (canon discipline): fold Flag-1 dissolution + Lemma W0-SC into the ledger's
§91 entry on the next housekeeping pass.**
