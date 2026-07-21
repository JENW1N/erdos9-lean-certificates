# FABLE_THREE_FRONT_CORE — the three-front common-core synthesis: are (CE), NTM, (MJ) one obstruction or three shots; the two shared legs; the phase divide as strategy; window allocation

(2026-07-21, session b3ba2db7. Owed per §106 next-strikes / MOAT_VERDICT §8.4. Fail-closed
synthesis layer — NO new mathematics that moves the dial; this page maps and grades, it does
not close. Sources re-read from disk this session IN FULL: MATH_NOTES §94/§95/§96/§97/§99/
§100/§101/§102/§104/§105/§106/§107/§108; FABLE_CRUX_SYNTHESIS.md (§1–§9.6, the (CE) canon +
phase divide + Lemma HJ + W4); FABLE_MOAT_VERDICT.md (NTM entry spec, MV-1..9); FABLE_JOHNSON2
_VERDICT.md ((MJ) adoption, triple-conditional theorem, CB-26..34); DENT_TOTAL headline (γ = 0,
𝒟*) as re-adjudicated §107 (𝒟* refuted-deep / repaired-shallow 𝒟*′, γ = 0 verbatim). §94
discipline enforced: every cross-front identification below is PROVED-from-banked, or displayed
as an explicit OPEN test — never glued. Grades PROVED / CITED / CONDITIONAL / GAP / REFUTED.
DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED. NO PUBLISHING — vault only.)

## §0. VERDICT UP FRONT

1. **NOT three costumes of one obstruction — a 1-vs-2 split, partly PROVED.**
   - **{Side A (CE)} ⟂ {Side B NTM, Johnson (MJ)}: PROVED INDEPENDENT.** (CE) is not a
     cancellation problem at all — it is a *doubly-positive energy/mass-flatness* target with
     NO oscillatory kernel; NTM and (MJ) are genuine signed bilinear/Type-II cancellation
     problems. The phase divide (Lemma HJ, §99/§9.4; ratified §106) is the *proof of
     independence the task asks for*: a phase-blind estimate that closes A provably fails to
     touch B/(MJ) within R^{1/2}, and a factorization/cancellation estimate that closes
     B/(MJ) provably gives zero control on A's positive energy. **These are two genuinely
     separate shots — the more valuable answer.**
   - **{NTM} vs {(MJ)}: UNDECIDED — not proved same, not proved independent.** Both are the
     prime field twisted by a 2-adic-digit kernel; they SHARE the outer Type-II decomposition
     and one deep-drop mode, but their inner kernels differ (multiplicative Dirichlet χ vs
     additive Walsh/carry). Concrete asymmetry LEANS independent; **the exact deciding test is
     displayed (§2.3)** and is cheap to run.
2. **TWO shared legs, each same across fronts, mutually independent (§108).** (3.2) [F1
   admissibility] and (QF)/census-(4.3) [lower-tail quantile floor] are each ONE object
   consumed by all fronts; but (3.2) ⇏ (QF) (CB-22) and (QF) ⇏ (3.2) (§108) — so they are two
   distinct shared legs, not one. Closing either once serves every front it gates.
3. **Phase divide IS the strategy.** A's wall is TWO-SIDED (γ = 0 confirmed §107, attaining
   adversary 𝒟*′) ⟹ provably no phase-blind close without new selection input. B/(MJ) walls
   are ONE-SIDED (method-level, no attaining adversary) ⟹ can fall to a citeable phase-
   consuming estimate. B/(MJ) are STRICTLY more promising *in optionality*, not in proven
   closeability (§4). ONE CITED-reachable deep-drop estimate (Postnikov–Vinogradov, DMR
   precedent) advances the deep modes of BOTH B and (MJ) at once — the mesoscopic cores stay
   front-specific until §2.3's test runs.
4. **Allocation: one shared cheap leg first, then two distinct phase-sensitive shots, A kept
   warm.** The single highest-leverage window is the census-(4.3) small-δ lower tail: §108
   proves it is the SAME object across Johnson-(QF), NTM-§106β, AND the main-route dent-tail
   (§107 target-1) — a common *downstream* leg of the density-zero arrow, dial-free, a census
   computation (not a prime-cancellation estimate). Details §5.

---

## §1. THE COEFFICIENT × KERNEL MAP (task 1, part A)

Each front's crux written as "coefficient vector × kernel," in one currency:

| front | coefficient vector | kernel | signed? | phase | wall | dial |
|---|---|---|---|---|---|---|
| **A (CE)** | mass profiles {π_i = \|a_i\|²}_{i∈W_I} on cells Ω | **identity** — Σ_ω S(ω)², S = Σ_i π_i | **NO — doubly-positive** | BLIND | two-sided (γ=0, 𝒟*′ attains) | linked (b=30/13; (6.6)_η, η₀=53/65) |
| **B (NTM)** | D_j(χ) = Σ_m g_X(m) χ(m), one arithmetic vector of g_X | multiplicative Dirichlet χ mod 2^j on 1+4Z₂ (conductor-drop) | **YES — cross-χ/level cancellation** | SENSITIVE | one-sided (method-level) | linked (Postnikov domain) |
| **Johnson (MJ)** | β_W-centered prime field g on Johnson mode j | additive Walsh / binary exchange 2^a−2^b, 2^a+2^b−2^c−2^d | **YES — averaged cancellation** | SENSITIVE | one-sided (method-level) | **FREE** |

**The load-bearing structural fact (PROVED-from-banked):** row 1 has *no oscillatory kernel and
no cancellation* — (CE) is the L²-flatness of a nonnegative column function (§4.1: "the column
function is L²-flat; nothing less suffices, nothing more is asked"; Jensen floor attained,
five zero-slack confirmations §97). The premise "all three ask for cancellation against a
structured kernel" is therefore **FALSE for A** and TRUE for B and (MJ). A is a *large-values /
energy-dispersion* problem; B and (MJ) are *bilinear/Type-II cancellation* problems. The dyadic
depth kernel that appears near A (W4, R2/KN) is A's *tool/rider*, never A's target. This single
distinction drives everything below and is exactly consistent with the wall structure (§4): a
positive-energy floor CAN be attained by an adversary (two-sided); a cancellation target has no
forced adversary (one-sided).

---

## §2. INDEPENDENCE (task 1, part B) — proved for A, tested for B-vs-(MJ)

### 2.1 {A} ⟂ {B, (MJ)} — PROVED (the valuable answer: two genuine shots, not one)

The task's independence criterion is met in the strong form ("an estimate closing one that
provably does not touch another"), both directions, from banked separations:

- **An A-closer cannot touch B or (MJ).** Any estimate discharging (CE) is a functional of the
  moduli/profiles π_i = |a_i|² (phase-blind — every §3.6 lattice node is, §9.3). By **Lemma HJ**
  (§9.4, certified R ≤ 128): γ₂(H) = R^{1/2} exactly vs γ₂(J) = 1 at *identical entrywise
  moduli* ⟹ no modulus functional bounds a phase-sensitive (factorization/cancellation)
  quantity within R^{1/2}. NTM and (MJ) are signed; their cancellation is invisible to |a_i|².
  ∎ (§106 ratifies verbatim: "NTM INCOMPARABLE with (CE) … Lemma-HJ separations block
  implication both ways.")
- **A B/(MJ)-closer cannot touch A.** (CE) is doubly-positive (⟨π_i,π_j⟩ ≥ 0, no cancellation
  anywhere, §1.4). A signed-cancellation estimate for Σ_m g_X(m)χ(m) or for the Walsh band
  gives no lower control on the positive energy Σ_ω S²; the one-cell rank-one witness (§9.3:
  LPP ⇏ {CE, PF-1, SUP, L⁴}) realizes exactly this. ∎

**Consequence:** A is a mathematically separate shot. It is also the *least* likely to fall
unconditionally (its wall is two-sided, §4). So the proved independence is doubly informative:
it says "don't try to close A with the tools that would close B/(MJ)," and it guarantees B and
(MJ) are not secretly A in disguise.

### 2.2 {NTM} vs {(MJ)} — both bilinear/Type-II; shared outer layer, distinct inner kernel

Both are the *same* prime field g against a *2-adic-digit* kernel, so a shared core is a priori
plausible. What is shared, PROVED-from-banked:
- The **outer Type-II decomposition** (Heath-Brown/Vaughan of the prime field into Σ_{mn}α_mβ_n)
  is generic to every prime-cancellation problem — shared but not a *distinctive* common core.
- **One deep-drop mode** genuinely coincides: the Postnikov–Vinogradov deep-drop / DMR local
  limit theorem for the binary digit sum of primes, which **already discharged (MJ)'s radial
  j = 0** (§100/§105, CITED via Harman) and is **NTM's ranked strike (i)** (§106: "shared with
  the Johnson deep-mode idea!"). At low frequency both kernels *linearize*, and the same
  estimate covers both.

What is DISTINCT (the reason a single core is not established):
- NTM's kernel is **completely multiplicative** (χ(mn) = χ(m)χ(n)); it *factors through* the
  Type-II bilinear form and is discharged by character orthogonality.
- (MJ)'s kernel is the binary digit / Walsh structure, which is **NOT multiplicative**:
  s₂(mn) ≠ s₂(m)+s₂(n) because of **carries** — precisely the Mauduit–Rivat difficulty, handled
  by van der Corput / carry propagation, not orthogonality.
- Even on the shared Postnikov domain 1+4Z₂, the 2-adic log makes NTM's χ additive in log₂(m),
  while Walsh is additive in the *digit vector* of m; the two coordinate systems are related by
  a **carry-nonlinear** bijection, so an estimate linear in one is nonlinear in the other
  (they agree only in the deep/low-frequency limit — the shared deep-drop). Rider **F-DMR**
  (§105) is the banked shadow of this: DMR-2009 has *no mod-W conditioning* — the additive/
  digit-sum estimate does not directly deliver NTM's residue-conditioned multiplicative form.

**Grade: UNDECIDED, leaning INDEPENDENT at the mesoscopic core.** The shared piece is only the
deep-drop mode + the generic outer decomposition; the mesoscopic cancellations (NTM's conductor
drops t ∈ [1, L−1]; (MJ)'s band 1 ≤ j < j*(k) − H_m) sit against structurally different inner
kernels. Not proved independent — displayed as a test.

### 2.3 THE EXACT DECIDING TEST (cheap; run BEFORE committing separate B/(MJ) mesoscopic windows)

Write both gaps as pairings ⟨g, ψ⟩ of the ONE prime field g against digit-structured test
functions, and run the Type-II bilinear decomposition Σ_{mn} α_m β_n ψ(mn):
- NTM family 𝔉_× = { multiplicative χ mod 2^j restricted to 1+4Z₂ } (Postnikov phases).
- (MJ) family 𝔉_W = { Walsh / binary-exchange functions of the digit vector }.

**Decision rule.** (a) If a SINGLE inner bilinear estimate bounds Σ_{mn}α_mβ_nψ(mn) uniformly
for ψ ranging over 𝔉_× ∪ 𝔉_W — one core; closing one front closes both; allocate ONE mesoscopic
window. (b) If the multiplicative factorization ψ(mn) = ψ(m)ψ(n) on 𝔉_× is *load-bearing* in the
only available inner estimate, and the carry-coupling on 𝔉_W provably blocks that estimate (and
symmetrically) — INDEPENDENT; a genuine THIRD shot; allocate TWO windows. The concrete
discriminator to compute: whether 𝔉_× and 𝔉_W generate the *same closure* under ψ(mn) up to the
deep-drop-linearizable part — i.e. whether the carry-nonlinear coordinate change between log₂(m)
and digits(m) is bounded-distortion at mesoscopic frequency (⟹ same core) or unbounded (⟹
independent). This is a finite analytic check, not a new theorem; the §2.2 asymmetry predicts
outcome (b).

---

## §3. THE TWO SHARED LEGS (task 2) — same across fronts, independent of each other

§108 (tripod legs) settles this directly and upgrades my grade to PROVED-from-banked:

**Leg (3.2) [F1 admissibility: J_W(r) > 0 for every odd squarefree W].** ONE front-blind
covering-corpus object. §108's Theorems R (Σ_q 1/ord_q(2) ≥ 1 forced), L (per-line reduction),
F (Fermat div-64 critical-but-fails) are all front-independent; the order-{9,18,36} case is
**CLOSED & PROVED** (§108 — §100/§105's "frontier open" was STALE, cited §38 which §43
superseded; erratum supplied). Full (3.2) by counting is **PROVED IMPOSSIBLE** (Bang; Σ_d m_d/d
diverges) ⟹ (3.2) stays a *displayed hypothesis*. **Same statement for NTM and Johnson** (the
moat's W = 2 entry is (3.2)-*free* — cleanest F1 interface, §102 — but the density-zero *arrow*
inherits the identical covering interface as every front). Residual frontier, shared: mixed
pools, ω ≥ 7, period ∤ 576/1536.

**Leg (QF)/census-(4.3) [lower-tail quantile floor: tail(W)/c_W(δ)² → 0].** §108 states it
**verbatim as the SAME object** across Johnson-(QF) (§105), NTM's §106-β census-interface gate,
AND the main-route dent-target-(1) tail (§107) — a common **downstream** leg of the d(E₉)=0
arrow (each front, after supplying its per-W cancellation, still needs (4.3) to convert to
density zero; §95). §108 reduces it to Romanoff tail-exhaustion (CITED) + a uniform-in-W
quantile floor; partial discharge **LQ-A (CONDITIONAL)** for δ > V* ≈ 0.05; residual = the
small-δ structured-coset lower tail (worst-5% on c ≡ 0 mod 3, worst ten ≡ 0 mod 15). Fixed-W
PROVABLY INSUFFICIENT.

**They are TWO legs, not one:** (3.2) ⇏ (QF) (CB-22, two-value counterexample) and (QF) ⇏ (3.2)
(§108, PROVED) — genuinely independent. So: closing (QF) once discharges the lower-tail debt on
all three fronts; closing (3.2)'s residual once discharges the admissibility debt on all three;
but neither implies the other. The tripod-legs workflow correctly targets both as shared, not
as a single object.

---

## §4. THE PHASE DIVIDE AS STRATEGY (task 3)

**Side A — two-sided wall, provably stuck to phase-blind methods.** §107 CONFIRMS γ = 0 for the
whole bank: the best unconditional G_off is exactly TF-LS⁰, no dent. The attaining adversary is
𝒟*′ (the §94 catch: the deep-class 𝒟* was REFUTED at the binding corner — it glued completed-
kernel to Gram-entry — and *repaired shallow*: ≍R² shallow pairs at the (3.2) cap with coherent
phases, saturating Lemma O at R = M). γ = 0 survives the repair verbatim, and **"only a
selection ⇒ pair-mass constraint ((6.6)_η, η > 0) cuts it."** A two-sided wall = an *admissible
configuration excludes γ > 0*, so **P(unconditional close by any phase-blind/energy method) = 0
without new consumed input** — namely the |D_i| ≥ V selection / atomic-lcm structure (§4.3
Montgomery guard). Even granting selection, mass-accounting partials convert to the dial only
past **η₀ = 53/65** (Theorem DD, §107 — NOT γ₀ = 13/30; dents must be LARGE). A's wall is
*informative* (it names the missing ingredient) but *closed* to pure methods.

**Sides B & Johnson — one-sided walls, no attaining adversary.** The wall is method-level: the
phase-blind large-sieve family (W6/W7/W10) fails on them and §106 Side-B discipline auto-refutes
any phase-blind attempt — but **no 𝒟*-type configuration is banked that forces the wall.**
A one-sided wall carries *no proof that a phase-consuming method fails*.

**Are B/(MJ) STRICTLY more promising for an unconditional close? — Precisely: yes in
optionality, not in proven closeability.** A two-sided wall has a *proof* that the current method
class cannot pass it (the adversary is valid); a one-sided wall has *no such proof*, so the space
of possible closing methods is not provably empty. That is a strict, provable difference in
*proven obstruction* (zero vs unknown). It is NOT a proof that B/(MJ) are closeable: "no
attaining adversary banked" may mean the wall is younger, not that no adversary exists. The
phase-sensitivity **relocates** the difficulty into the prime-cancellation core (Type-II against
digit kernels — Mauduit–Rivat-hard), which is deep in absolute terms. **Net strategy:** put the
unconditional-close hope on B and (MJ); keep A as the dial-linked keep-warm whose two-sided wall
tells you the missing selection input; and note that the phase divide *recurs inside A* — LPP
(the phase-structural sibling of (CE), §9.5) is the one main-route axis past the Lemma-HJ fence
(§107 dent-target-4, KM → LPP_β).

**ONE deep-mode CITED-reachable estimate advancing BOTH B and (MJ): YES — the Postnikov–
Vinogradov deep-drop (DMR precedent).** Named in both §105 (discharged (MJ) radial j = 0) and
§106 (NTM strike (i), "shared with the Johnson deep-mode idea!"). It advances the *deep/low-
frequency* modes of both, where both kernels linearize (§2.2). It does **not** reach the
mesoscopic cores — those stay front-specific until §2.3's test decides whether they coincide.

---

## §5. WINDOW-ALLOCATION RECOMMENDATION (task 4)

Partitioned by the §1 map so no hard core is triple-spent:

1. **THE ONE SHARED SUB-PROBLEM — census-(4.3) small-δ lower tail / (QF). Highest leverage;
   do first.** §108 proves it is the SAME object on all three fronts (Johnson-(QF), NTM-§106β,
   main-route dent-tail §107-1) — a common downstream leg of the density arrow. It is DIAL-FREE,
   a census/quantile computation (strictly easier than any front's prime-cancellation core), and
   already reduced (Romanoff tail CITED + uniform-W floor; LQ-A discharges δ > 0.05). One window
   closing the small-δ structured-coset tail advances **all three fronts at once**. This is the
   answer to "the ONE shared sub-problem."
2. **Johnson gets the (MJ)-style creative prompt.** Phase-sensitive, one-sided, **dial-FREE**,
   external-literature traction (DMR). Leading unconditional-close candidate; prompt targets the
   mesoscopic Walsh/binary-exchange band (carry-analysis, van der Corput).
3. **NTM gets the character-sum prompt — AFTER its two gates.** §106 binds: (α) cusp scan of the
   tied conductor-drop kernel population, (β) census-interface exhibit (= leg 1). Narrowest
   target (one vector D_j(χ), no auxiliary-weight quantifier, best-fenced); expected-size Romanov
   normalization (o(1) forms malformed); Side-B discipline auto-refutes phase-blind inputs.
4. **Run §2.3's deciding test BEFORE committing separate mesoscopic windows to B and (MJ).** It
   is a cheap analytic check that determines whether items 2 and 3 are ONE shot or TWO — the
   literal anti-triple-spend instrument. Prediction (§2.2): two shots.
5. **Side A: NO frontal (CE) window.** Two-sided wall ⟹ progress only by consuming selection
   (SPEC2 §2.3 → PF-1) or the R2/KN kernel-ℓ² rider (deepest banked-open). Grade any partial as
   (6.6)_η by DD (η₀ = 53/65); do not quote γ₀ = 13/30 against mass-accounting fragments (§107).
   Optional novelty axis: KM → LPP_β (main-route phase-sensitive).
6. **Shared prime-side deep-drop: a CITATION task, not a window.** Postnikov–Vinogradov / DMR
   deep-drop is discharge-by-citation and advances the deep modes of B and (MJ) simultaneously —
   cheap, cited-reachable, folds under items 2–3.

**Priority order:** 1 (shared census leg) → 4 (the B/(MJ) test) → 2 (Johnson) ≈ 3 (NTM, gated)
→ 5/6 (A kept warm; deep-drop by citation).

---

## §6. FAIL-CLOSED INVENTORY

- **PROVED-from-banked (this page asserts nothing new mathematical):** {A} ⟂ {B, (MJ)} via the
  phase divide / Lemma HJ, both directions (§9.4, §106); A has no bilinear/Type-II core (doubly-
  positive energy, §1/§4.1); (3.2) and (QF) each one object across fronts and mutually
  independent (§108, CB-22); γ = 0 two-sided wall on A with 𝒟*′ attaining (§107); one-sided
  walls on B/(MJ) (§106); one shared CITED-reachable deep-drop advancing B and (MJ) (§105/§106);
  the census-(4.3) small-δ tail is the same object across all three (§108).
- **CONDITIONAL / UNDECIDED, displayed as tests:** {NTM} vs {(MJ)} independence (leaning
  independent via multiplicative-χ-factors vs Walsh-carry-couples, §2.2) — exact deciding test
  §2.3; whether the mesoscopic cores coincide; LQ-A's small-δ residual.
- **GAP/OPEN (unchanged by this page):** (CE), NTM, (MJ) themselves; (3.2) residual (mixed
  pools ω ≥ 7); (QF) small-δ lower tail; A's R2/KN rider; NTM's two pre-strike gates.
- **NOT claimed:** any proof or refutation of any of the three cruxes or the two legs; any
  statement that B and (MJ) ARE or are NOT one core (only the test is claimed); any dial motion.
- **§94 discipline:** the one new structural claim (multiplicative factorization vs Walsh carry-
  coupling, §2.2) is a standard analytic-number-theory asymmetry (Dirichlet characters are
  completely multiplicative; the binary digit-sum is not — the Mauduit–Rivat obstruction),
  presented as *the discriminator the test must resolve*, never as a proof of independence.

**DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED. NO PUBLISHING — vault only.**
