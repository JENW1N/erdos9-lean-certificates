# FABLE_POLFRAME_SPEC2 — POL-FRAME v2: the FINITE-FIBRE + FLATNESS decomposition, formalized fail-closed
(2026-07-20/21, session b3ba2db7, audit task on §89 NEW ITEM 2 — the windows' flatness
decomposition of the mass accounting. Sources read in full this session: MATH_NOTES §86–§89
(plus §78, §80–82 for the banked kernel/salvage objects), FABLE_TKCOMP_ATTEMPT.md,
FABLE_RSTRIKE_VERDICT.md, FABLE_R2_XILOC_LAW.md. New numerics: `pf2_fiber_check.py`
(session scratchpad) — exhaustive root count of the twisted stationary fiber equation mod 2^16,
60 germs × 5 dual-depth classes, matching the in-file derivation exactly. Grades fail-closed:
PROVED / PROVED-numerics / CONDITIONAL / GAP / REFUTED. The expected answer is never used as
an input; the D11 check below is graded on what the computation returns, not on what it
"should" return. DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — not touched. NO PUBLISHING — vault
only.)

## §0. VERDICT UP FRONT

**The windows' decomposition survives formalization in REPAIRED form, with three real
findings.** POL-FRAME's mass accounting (6.6), Σ_{i,j}(Λ^off_ij)² ≪ X^ε R_I²/Q_I, reduces to
the three sub-lemmas PF-1 / PF-2 / PF-3 below — but not as the windows stated them:

1. **(FINDING 1, PROVED — two-line pigeonhole §2.2): the windows' literal PF-1 hypothesis
   pair is INAPPLICABLE in scope.** They demand ‖a_i‖²₂ ≪ X^ε AND ‖a_i‖²_∞ ≪ X^ε/Q_I on
   |Ω| ≍ Q_I M²/V⁴ cells. Since ‖a‖²_∞ ≥ ‖a‖²₂/|Ω| and |Ω|/Q_I = M²/V⁴ = M^{2−4σ} < 1
   for σ > 1/2, the pair forces ‖a_i‖²₂ ≤ X^ε M²/V⁴ ≪ 1 — while the ACTUAL polarized
   coefficients (derived exactly from the Poisson display, §1.3) have ‖a_i‖²₂ ≍ 1 by
   band-Parseval. In the whole application scope (σ ≥ 7/10) the actual frame violates
   the literal hypotheses; their lemma, as stated, proves nothing about the actual object.
   The repair is the SCALE-FREE band-relative form (PF-1 below), which the actual smooth
   single-atom packet satisfies with EQUALITY (‖a_i‖²_∞·N_i = ‖a_i‖²₂ exactly, §2.1) —
   but then the windows' fibre-Cauchy consumption must be RE-RUN against the per-vector
   band ledger N_i (concentration factor (1+U)/(1+|t_i|) at low |t_i|). That re-run is
   a named OPEN item (§5).

2. **(FINDING 2, PROVED + certified — §3): the derivative-parity check on the banked
   §86(5) fiber equation PASSES, sharply.** For the exact twisted stationary numerator
   (§89 Item 3(b), verified identity) Ψ(x) = 2P(x) + ξD(x), P(x) = 4d·x² + d(1−4v)x − A′v:
   v₂(Ψ′(x)) = ρ+1 IDENTICALLY on Z₂ over the entire solvable range (unique-min, one line).
   The derivative IS even — the enemy named by the task is real in general — but its
   valuation is EXACT and UNIFORM, so it divides out: after /2^{ρ+1} the reduced derivative
   is odd, Hensel applies, and every nonempty fibre is EXACTLY one point per sign chart at
   cell resolution 2^{ρ+1} (≤ 2 total; fibres over v₂(ξ) ≤ ρ are EMPTY). Certified mod 2^16
   over 60 germs: root count exactly 2^{ρ+1} residues = 1 Hensel class, derivative valuation
   exactly ρ+1, zero exceptions. Banked §86(5) "≤ 2 preimages" is CONFIRMED and upgraded
   with an exact mechanism — for the resonant-normalized germ; the general-shift tie stratum
   and the h-collision composition remain riders (§3.4–3.5).

3. **(FINDING 3 — §4): PF-3's coefficient-side cusp share ≤ 2^{−ρ−3} is a TWO-LINE
   COROLLARY of repaired PF-1** (mass(S) ≤ ‖a‖²_∞|S|, cusp class has cell-count share
   2^{−ρ−3}) — at fixed pair depth, away from the near-diagonal, at sufficient cell
   resolution. What does NOT follow from anything banked: the ℓ²-NORMALIZED CONSUMPTION of
   the cusp cells (kernel-side Parseval flatness B5/§78 enters only through an ℓ² fence;
   the §78 fork-(b) question — "can the consumption be ℓ²-normalized" — is still THE open
   half, unchanged).

4. **D11 CHECK (instructive, PASSES): the coherent-column counterexample VIOLATES PF-1 —
   and ONLY PF-1** (§2.4). Its Gauss-genre columns concentrate each vector's dual mass on
   O(X^ε) cells against a band of N_i ≍ M(1+|t|) cells: band-relative flatness fails by
   ≍ N_i. PF-2 and PF-3a are coefficient-independent geometry and remain true on D11. So
   the decomposition correctly localizes the entire selection/detector input in PF-1 —
   exactly where §86(2) (V enters through SELECTION) and TKCOMP (7.2) (coefficient-free is
   Montgomery-hard) say it must live. Had D11 satisfied PF-1, the decomposition would have
   proved refuted geometry-only TF-LS and been wrong; it does not.

Status of the decomposition as a whole: **CONDITIONAL wiring, GAP in three named places**
(PF-1 for detector coefficients; the fibre-Cauchy re-run under band-relative flatness; PF-3b
ℓ²-normalized consumption) — plus the two live scope flags PF-0(α)/(β), of which (α) is
REACHABLE in the detector range (computed §1.5: saturated regime is q < X^{(2σ−1)/2}·2^C ⊇
[X^{2/15}, X^{1/5}) at σ = 7/10 — NOT vacuous). Dial: UNMOVED.

---

## §1. Setting: the polarized frame, derived from the Poisson display

Standing objects (all banked): q = 2^n; interval I with capacity Q_I := q(1+U); large-value
set W_I of R_I 1-separated pairs (χ_i, t_i), |t_i| ≤ U, with membership |D_i| ≥ V,
D_i = Σ_n w(n/M) b_n χ_i(n) n^{−it_i}, detector coefficients b = c_{L1}c_{L2}-class,
‖b‖² ≪ X^ε M. Scope V = M^σ, σ ≥ 7/10 (V ≥ M^{1/2+δ} necessary — §80(3)/TKCOMP (5.1)).
Characters through the Postnikov chart: χ_{A}(x) = e_q(A·ℓ(x)), ℓ the dyadic log
(TWELFTH_P2_FULL Lemma 2₂; two sign sectors ς = ±, constants ×2).

**1.1 The polarization scale (banked §86(6)).** The MW ordering (AFE → SHORT LOCAL SECOND
MOMENT → Poisson → per-(t,χ) trace functions → Cauchy across characters) forces
    q₁ ≍ V²/M   (diagonal mass q₁M ≍ V², the unique diagonal-critical scale),
and the short moment creates shifted products with shifts hq₁:
    χ_i(n+hq₁)χ̄_i(n) = χ_i(1+hq₁n̄) = e_q(A_i·ℓ(1+hq₁n̄)),   1 ≤ |h| ≤ H := M/q₁ ≍ M²/V².
As a character in n̄, u ↦ ℓ(1+hq₁u) has conductor
    c_h = q/(q₁·2^{v₂(h)})   (generic v₂(h)=0: c := q/q₁ = qM/V², the QUOTIENT modulus —
    exactly the modulus of §89 NEW ITEM 1's γ-prefactor audit; every display below is at
    c_h, and any transport to a q^{1/2+ε}-normalized statement (P′/B6) owes the explicit
    2^γ·u prefactor identity. CROSS-FLAG: that audit is parallel; nothing here assumes it.)

**1.2 The Poisson display.** Fix i and h ≠ 0. The archimedean weight of the shifted product
is EXACTLY
    W_{i,h}(n) := w(n/M) w̄((n+hq₁)/M) · (1 + hq₁/n)^{it_i}
(the last factor is the ratio of the two n^{−it_i}-weights; its phase derivative is
≍ |t_i|hq₁/M² ≤ (1+|t_i|)/M, same stationary scale as the n^{−iτ} it rides with — a
legitimate smooth packet weight). The Fourier transform is the c_h-point DFT of that packet:
    𝒜_{i,h}(j) := Σ_n W_{i,h}(n) n^{−it_i·(0)} e_{c_h}(jn)
(the residual archimedean twist folded into W; equivalently ŵ sampled at spacing 1/c_h via
Poisson to ℝ). Stationary phase (M ≤ c_h in the unsaturated regime (α)):
    |𝒜_{i,h}(j)| ≍ M(1+|t_i|)^{−1/2}  on the band  B_{i,h} := {j : |j| ≍ c_h(1+|t_i|)/M},
rapidly negligible off its X^ε-fattening; band cardinality |B_{i,h}| ≍ 1 + c_h(1+|t_i|)/M.
The complete (kernel) part is the mod-c_h complete sum of the induced character — Gauss at
its own conductor, unimodular after c_h^{−1/2}-normalization (Theorem F(i) genre, TKCOMP §1).

**1.3 THE EXACT COEFFICIENT (the answer to "which weight, which transform, which
normalization").** The per-vector wave-packet coefficient of POL-FRAME v2 on the cell
ω = (h,j) is
    (PF-C)   a_i(ω) := (H · M · c_h)^{−1/2} · 𝒜_{i,h}(j) · u_i(ω),
where u_i(ω) carries (i) the c_h^{−1/2}-normalized complete Gauss kernel (unimodular) and
(ii) the opened detector factor (b opens by Dirichlet convolution into O(X^ε)-mass atomic
copies at lengths M/r, r = [d,e] — §82(2)/TKCOMP §3, banked), so |u_i| ≪ X^ε. Exact ℓ²
computation (Parseval over j mod c_h, then the H shifts, each carrying weight H^{−1/2} from
the short-moment average):
    ‖a_i‖²₂ = (1/(HMc_h)) Σ_h Σ_j |𝒜|²|u|² ≪ X^ε · (1/(HM)) · H · M = X^ε,
with equality-in-shape for smooth b (band-Parseval is an equality for smooth packets). Exact
ℓ∞ computation (band maximum):
    (PF-∞)   ‖a_i‖²_∞ = q₁/(c_h(1+|t_i|)) · X^{O(ε)} = V⁴/(qM²(1+|t_i|)) · X^{O(ε)}.
Per-vector active cell count:
    N_i := H·(1 + c_h(1+|t_i|)/M) ≍ qM²(1+|t_i|)/V⁴   (unsaturated regime, q ≥ V²).
Check: ‖a_i‖²_∞ · N_i = ‖a_i‖²₂ · X^{O(ε)} — the smooth packet is EXACTLY FLAT on its own
band. Union capacity over the interval: |Ω| = sup_i N_i ≍ Q_I M²/V⁴ — EXACTLY the
compulsory capacity term of the verified chain (§86(6) match reconfirmed from the display).

**1.4 Normalization dictionary (bug-farm fence).** Banked §86(5) records the PRE-polarized
per-vector AFE frame with ∥a_i∥² ≍ M, N_i ≍ 1 + Q_I/M. The polarized frame (PF-C) is
unit-mass. Conversion: (PF-C) = (pre-polarized)·(HMc_h)^{−1/2}-rescale after the q₁-moment;
any consumer mixing the two currencies without this factor manufactures a spurious
M^{±1/2}-class gain — the same genre as the §81(3) M/Q^{3/2} net-zero reshuffle and §89's
γ-prefactor gap. Every PF-lemma below is stated SCALE-FREE where possible.

**1.5 Scope flags (standing hypotheses PF-0; both from §89, now quantified).**
- **PF-0(α) — saturation, LIVE.** The frame needs q₁ ≤ q/2^C, i.e. q ≥ 2^C V²/M
  = 2^C X^{(2σ−1)/2} (at M = X^{1/2}). At σ = 7/10 that is q ≥ 2^C X^{1/5}, while the strip
  needs all q ≥ X^{2/15}, and 2/15 < 1/5. **The saturated regime q ∈ [X^{2/15}, 2^C X^{1/5})
  is REACHABLE — the §89(α) audit question is answered: NOT vacuous.** POL-FRAME as stated
  does not cover it; a separate (presumably easy — but unwritten) estimate is owed. GAP.
- **PF-0(β) — short intervals, Q_I < V².** Capacity match holds for Q_I ≳ V²; below it the
  M²/V² floor governs (other alternative of the large-value bound). Needs one paragraph;
  not written. GAP (likely benign).

**1.6 Interface (context, quoted).** The banked conditional consumption chain (§86(5),
PROVED): (6.6) Σ_{i,j}(Λ^off_ij)² ≪ X^ε R_I²/Q_I ⟹ G_off ≪ X^ε Q_I^{1/2}R_I^{3/2} ⟹ (3.2)
⟹ b = 2. The dictionary between Λ^off_ij and the Gram entry G_ij at the polarized
normalization is NOT re-verified here (it is the B6/γ audit's object). Λ^off excludes the
archimedean diagonal (i = j and the 1-separation collar).

---

## §2. PF-1 — ℓ∞-FLATNESS of the wave-packet coefficients

**2.1 Statement (repaired, scale-free).** For every i ∈ W_I, with a_i as in (PF-C) and N_i
as in §1.3:
    (PF-1)   ‖a_i‖²_∞ · N_i ≪ X^ε · ‖a_i‖²₂,
i.e. no cell carries more than X^ε times the equidistributed share of the vector's own
active band. Equivalently, in mass-1 currency: ‖a_i‖²_∞ ≪ X^ε V⁴/(qM²(1+|t_i|)).

**2.2 Why the windows' literal form is rejected (PROVED).** Their form: ‖a_i‖²₂ ≪ X^ε and
‖a_i‖²_∞ ≪ X^ε/Q_I, on |Ω| ≍ Q_I M²/V⁴ cells. Pigeonhole: ‖a‖²_∞ ≥ ‖a‖²₂/|Ω|, so the pair
forces ‖a‖²₂ ≤ X^ε|Ω|/Q_I = X^ε M²/V⁴ = X^ε M^{2−4σ} ≪ 1 for σ > 1/2. The actual
coefficients have ‖a_i‖²₂ ≍ 1 (§1.3, equality-in-shape). Hence in the entire scope σ ≥ 7/10
the actual frame does NOT satisfy the windows' hypotheses; their finite-fibre lemma (whose
internal proof we do not dispute) is vacuous FOR THIS OBJECT unless restated. Moreover even
the ratio at the friendliest cell: actual/(demanded) = V⁴(1+U)/(M²(1+|t_i|)) ≥ V⁴/M²
= M^{4σ−2} = M^{4/5} at σ = 7/10 — the failure is polynomial, not an ε-issue. The repaired
(PF-1) is the strongest flatness the true packet admits, and it admits it EXACTLY (§1.3).
Consequence carried to §5: the consumption must handle the CONCENTRATION FACTOR
|Ω|/N_i = (1+U)/(1+|t_i|) for low-|t_i| vectors — the windows' uniform-1/Q_I accounting
silently assumed it away.

**2.3 Banked vs open.**
- BANKED (feeds the proof): smooth-packet stationary phase + band-Parseval (§1.3, exact);
  atomic detector opening at masses M/r with lcm-closure X^ε total (§86(5)); the alive/
  negligibility fence Lemma N (TKCOMP §4) killing off-band cells.
- PROVED (this file): (PF-1) for a SINGLE smooth atom (b smooth), with equality — §1.3.
- OPEN (the actual content): (PF-1) for the full detector b — the sum of O(X^ε) atomic
  packets at shifted bands can in principle stack on one cell. The route: per-atom flatness
  (proved) + the lcm-closure bound on how many atomic copies can align on a fixed cell
  (banked, X^ε total) ⟹ ℓ∞ inflation ≤ X^ε. This is a one-page assembly, not attempted
  here (fail-closed). NOTE the guard: (PF-1) canNOT be coefficient-free — via the (6.6)
  chain it would imply TF-LS-genre bounds for arbitrary coefficients, which TKCOMP (7.2)
  proves Montgomery-hard. Any proof MUST consume the detector's atomic structure (it does,
  through the lcm-closure) and the selection (it does, through q₁ ≍ V²/M setting the band
  geometry). This is a feature: the decomposition puts ALL structural input into PF-1.

**2.4 THE HONEST ENEMY — CONCENTRATION; the D11 check (PASSES, instructively).**
D11 := the §86(2) coherent-column configuration: q = M, U = M^{2δ}, full family
R = M^{1+2δ}, Gauss-genre coherent columns, G_cross ≫ R² = M^{2+4δ} vs allowed M^{2+3δ}.
Check against PF-1, on the full object:
- Its coefficients are Gauss-sum columns: the packet transform of a Gauss column is a POINT
  MASS — each vector's dual mass sits on O(X^ε) cells. Against a band of
  N_i ≍ M(1+|t|) ≫ X^ε cells, band-relative flatness fails by a factor ≍ N_i: **D11
  VIOLATES (PF-1)** — both the literal and the repaired form, by the maximal possible
  margin. (Also out of scope twice over: V ≍ M^{1/2} = RMS, and q = M puts q₁ ≍ 1 — no
  polarization; both exclusions noted, but the flatness violation is the structural one.)
- D11 SATISFIES PF-2 (fibre geometry is coefficient-independent, §3) and PF-3a's geometric
  half. So within the decomposition, D11's breach of the mass bound is carried by PF-1
  ALONE — a single point of failure, coinciding with where the refutation rounds located
  the necessary selection input. **If D11 had satisfied PF-1 the decomposition would prove
  the REFUTED geometry-only TF-LS and be wrong; it does not — the decomposition is
  consistent with the refutation corpus.** (Graded from the computation above, not from the
  expectation; the expectation was recorded in the task and played no role in §1.3/§2.2.)

---

## §3. PF-2 — FIBRE-2 of the spike map, WITH dyadic nondegeneracy

**3.1 The exact fiber equation.** The pair (i,j)'s spike pushforward solves the twisted
stationary equation of the two-leg phase. By the §89 Item 3(b) VERIFIED closed form (with
F′(x) = −2x/(1+4x), itself one line from the verified F = −X² + 8H₂ and Lemma 0 of R2):
    A F′(x) − A′F′(x−v) + ξ = [2P(x) + ξ(1+4x)(1+4x−4v)] / [(1+4x)(1+4x−4v)],
    P(x) = 4d·x² + d(1−4v)·x − A′v,   d := A′−A = 2^ρδ (δ odd),
germ datum induced by the pair and the shift pair (dictionary: A ↦ A_i-leg, A′ ↦ A_j-leg,
v ↦ q₁·(shift difference); resonant normalization v = 2^{ρ+1}η treated first). The fibre
over dual location ξ at depth N is the root set of
    (FIB)   Ψ(x) := 2P(x) + ξD(x) ≡ 0 (mod 2^N),   D(x) := (1+4x)(1+4x−4v),
one equation per Postnikov sign chart (two charts total).

**3.2 The derivative-parity check (the task's named enemy) — PASSES (PROVED).**
    Ψ′(x) = 2d(1−4v) + 8ξ(1−2v) + (16d + 32ξ)x.
Valuations: v₂(2d(1−4v)) = ρ+1 EXACT (1−4v odd always); v₂(8ξ(1−2v)) = v₂(ξ)+3;
v₂(16dx) ≥ ρ+4; v₂(32ξx) ≥ v₂(ξ)+5. Image law (from 2P: terms at ρ+1+e, ρ+2, ρ+3+2e with
e := v₂(x)): the image of x ↦ −2P(x)/D(x) lies in {v₂ ≥ ρ+1} — **fibres over v₂(ξ) ≤ ρ are
EMPTY.** On the solvable range v₂(ξ) ≥ ρ+1: v₂(8ξ(1−2v)) ≥ ρ+4 > ρ+1, so the min is
attained by 2d(1−4v) ALONE:
    (NDG)   v₂(Ψ′(x)) = ρ+1   for EVERY x ∈ Z₂ — exact, uniform, germ-independent slack.
So the derivative IS even (the task's enemy is real: a quadratic congruence mod 2^N with
even derivative can have 2^{N/2}-many roots) — but the evenness has CONSTANT depth ρ+1,
and constant depth is harmless: divide (FIB) by 2^{ρ+1} (legal: x-coefficient of Ψ has
v₂ = ρ+1 exactly, x²-coefficient ≥ ρ+3, constant ≥ ρ+2). The reduced quadratic has ODD
linear coefficient (≡ δ(1−4v) mod 4) and even leading coefficient; mod 2 it is linear with
a unique root; the reduced derivative is odd everywhere; Hensel lifts uniquely.

**Theorem PF-2a (unit-chart fibre; PROVED this file + certified).** For every resonant germ
and every ξ: the fibre (FIB) is EMPTY if v₂(ξ) ≤ ρ, and otherwise consists of EXACTLY ONE
residue class mod 2^{N−ρ−1} per sign chart (= 2^{ρ+1} residues mod 2^N). Hence: ≤ 2
preimages per (germ, ξ) at any cell resolution ≥ 2^{ρ+1}, with the nondegeneracy quantified
exactly by (NDG). *Certification:* `pf2_fiber_check.py`, mod 2^16, 60 germs
(ρ ∈ {1,2,3,4}, random odd δ, η, A), ξ over depths ρ−1…ρ+3: root counts exactly
0 / 2^{ρ+1}, Hensel-class count exactly 0 / 1, v₂(Ψ′) exactly ρ+1 — zero exceptions.

**3.3 Contrast with the H-phase equation (why the banked caution was warranted).** The task
asked whether the §86(5) equation degenerates. Answer: the F-phase/two-leg form above does
NOT — but the superficially similar H-phase equation ξ_loc = AH′(x) − A′H′(x−v) (R2's
object) DOES: its derivative N′(x) = −2dx − 12dx² + 2A′v + 8(2A′−A)vx − 4A′v² has
v₂ = ρ+1 only at e = 0; at e = 1 (THE CUSP STRATUM, R2 Cor 1) the two leading terms tie at
ρ+2 and can cancel to arbitrary depth — the double-root/Airy locus. There the fence is
banked: **Cor R1.2 (§87, PROVED): v₂(ξ_loc − ξ*) = ρ+3 EXACT, germ-uniform** — proximity
to the degenerate value is capped, so even the H-form's fibres cannot cluster beyond a
germ-bounded depth. Consumers must use the F-form (clean) and may cite R1.2 only for
H-form appearances; R2's Theorem 1 (all-Z₂ valuation law) supplies the stratum bookkeeping
in either presentation. TRANSPORT CAVEAT (fail-closed): R1/R2 are Stage-α, model-level
theorems (R4's stage split; R3ε gates the T1-ledger identification). What is consumed here
is only their POLYNOMIAL algebra (Lemma 0/1 closed forms, valuation tables), which is
presentation-independent — but the identification of (FIB) as THE spike equation of the
completed shifted product is part of the pre-Gram-lift architecture and is carried as an
interface assumption, marked below.

**3.4 The full PF-2 statement (what the mass accounting actually needs).** The pushforward
Φ_ij : Ω → (spike space) factors as (center-solve) × (shift bookkeeping):
    (PF-2)  #Φ_ij^{−1}(spike) ≤ 2 · (X^ε h-collision factor) · (near-diagonal factor),
with: center-solve ≤ 2 per (germ, ξ) — **PROVED (Theorem PF-2a)**; h-collision (distinct
shifts landing on one spike class — divisor/lcm structure) ≪ X^ε total — **BANKED**
(§86(5) atomic dual masses with lcm-closure); near-diagonal (δ_ij ≥ n−2, Q/2-spike class)
has O(1) partners per point — **BANKED** (Theorem F(ii), TKCOMP §1). Archimedean diagonal
excluded by the 1-separation of W_I (definition of Λ^off). The COMPOSITION of the three
factors into the displayed bound is bookkeeping, not attempted here: **OPEN (one page).**

**3.5 Riders and the honest enemy — DEPTH-UNIFORMITY in δ_ij.**
- Cell resolution: fibre ≤ 2 holds at resolution ≥ 2^{ρ+1}; here ρ is the PAIR depth
  (ρ ≍ δ_ij = v₂(A_i − A_j)), which ranges up to n−3. For large ρ the pair's own conductor
  c_pair = 2^{n−δ} shrinks with the resolution — the two scales degrade together, and the
  near-diagonal fence (O(1) partners) absorbs the extreme, but the intermediate-δ ledger
  (2^{ρ+1}-resolution vs c_pair-cells, all δ) has NOT been written: OPEN.
- General (non-resonant) shift v₂(v) = μ ≠ ρ+1: the unique-min argument survives with
  v₂(Ψ′) = min(ρ+1, v₂(ξ)+3) exact, EXCEPT on the single tie stratum v₂(ξ) = ρ−2 (two odd
  units, sum even — possible deep degeneracy). On that stratum the R2-§5 cascade mechanism
  (tie-parity, one binary congruence per depth, geometric density decay) is the template
  fence; the ledger for it is OPEN (R2-genre, one page). Note the resonant case needs no
  fence at all.

---

## §4. PF-3 — coefficient-side cusp share ≤ 2^{−ρ−3}

**4.1 Statement.** Let Cusp_ij := Φ_ij^{−1}({ξ : v₂(ξ) = ρ+2}) ⊆ Ω (the pullback of the
T1-twist cusp class, the unique stratum where the 2/3-law resurrects — §78). Then
    (PF-3a)  Σ_{ω ∈ Cusp_ij} |a_i(ω)|² ≪ X^ε · 2^{−ρ−3} · ‖a_i‖²₂   (coefficient share),
    (PF-3b)  the (6.6) consumption of Cusp-cells runs against the ℓ²(ξ) kernel norm
             (B5 Parseval-flat), never against the sup norm.

**4.2 Why kernel-side Parseval flatness does NOT transfer by itself (the task's premise,
confirmed).** B5 (§78 salvage, PROVED) says the KERNEL's ℓ²-mean over ξ is exactly 2^{N+ρ}
and the cusp carries only its flat ℓ² share. That is a statement about the kernel alone.
The mixed mass Σ(Λ^off)² weights kernel values by coefficient mass; an adversarial
coefficient vector aligned with Cusp_ij could load the cusp class with share up to 1
(vs 2^{−ρ−3}) while every kernel fact stays true. Flatness of one factor never bounds a
pairing; only coefficient-side flatness can. — This is the same lesson as (F1)/(D11):
every structural input must appear on the coefficient side explicitly.

**4.3 What DOES transfer — two mechanisms, exactly as the task names them.**
(i) **PF-1 ⟹ PF-3a (two lines, at fixed pair depth).** The cusp class is a valuation
condition directly on the dual/cell coordinate; its cell-count share among the active band
is the density of {v₂ = ρ+2} = 2^{−ρ−3}. So
    mass(Cusp_ij) ≤ ‖a_i‖²_∞ · |Cusp_ij| ≤ (X^ε‖a_i‖²₂/N_i) · (2^{−ρ−3}N_i)
                  = X^ε 2^{−ρ−3}‖a_i‖²₂.
CONDITIONAL on (PF-1) (hence on its open detector half); riders: cell resolution ≥ 2^{ρ+3}
(else the whole class sits inside one cell and the bound degrades to ‖a‖²_∞ — absorbed by
the near-diagonal fence for large ρ, ledger shared with §3.5); the identification of the
class as a cell-measurable set uses the R2 ξ_loc law pushed through the completion:
**R2 Theorem 1 + Cor 1 (§87, PROVED, model-level)** pin the class and its exact fibre
(v₂(x₀) = 1 in the center variable, density 1/4 — note: 1/4 is the CENTER-side density;
the 2^{−ρ−3} is the ξ-side/cell-side density; PF-3a is a cell-side statement and does not
need the center-side count. The mod-4 equidistribution of the stationary center along
cells — sub-sub-lemma PF-3a′, provable from (NDG): dx/dξ ≍ 2^{−ρ−1}·unit sweeps all mod-4
classes across ≥ 2^{ρ+3}-resolved cells — is needed only if a consumer routes through the
center-side count. One page, OPEN, likely never needed.)
(ii) **The ℓ²-averaging fence (PF-3b) — the surviving open half.** On cusp cells the kernel
sup is 2^{N/6}-larger than RMS (the 2/3-law); consuming them in sup re-imports the T1-twist
refutation. The fence: consume in ℓ² across the full spike support, where B5's flatness
makes the cusp invisible (RMS over all ξ = 2^{N/2} ≤ target 2^{(N+ρ)/2} with 2^{ρ/2} room —
§78 fork (b) display, quoted). Combined with PF-3a the cusp budget closes:
share 2^{−ρ−3} × flat kernel ℓ² ≤ flat total. **Whether (6.6)'s consumption CAN be run with
ℓ²-normalized completion weights is exactly §78 fork (b)'s question — still OPEN, and it
is the entire content of PF-3b.** Nothing banked closes it; nothing banked obstructs it.

**4.4 Honest enemy — COEFFICIENT–CUSP ALIGNMENT.** The adversary loads coefficient mass on
Cusp_ij. Excluded exactly by PF-1 at resolution ≥ 2^{ρ+3} (4.3(i)); NOT excluded at
sub-resolution pair depths (fence: near-diagonal O(1)-partner bank + alive-cap — ledger
OPEN, shared with §3.5); and NOT excluded at all if PF-1's detector half fails — the three
sub-lemmas fail together or stand together, through PF-1.

---

## §5. The consumption re-run (what remains between PF-1/2/3 and (6.6))

The windows' finite-fibre lemma, restated with the repaired hypotheses, becomes:
    IF (PF-1) [band-relative], (PF-2) [composed form §3.4], (PF-3a/b), THEN
    Σ_{i,j}(Λ^off_ij)² ≪ X^ε R_I²/Q_I.
Their proof was given under uniform-1/Q_I flatness, which no in-scope vector satisfies
(§2.2). The fibre-Cauchy must therefore be re-run carrying the per-vector band ledger
N_i ≍ qM²(1+|t_i|)/V⁴ and the concentration factor (1+U)/(1+|t_i|); the sum over i must
spend the τ-ledger Σ_i (1+|t_i|)^{−1}-genre weights where the windows spent R/Q_I flat.
Whether the ledger closes (it plausibly does — low-|t_i| vectors are FEW under
1-separation, Σ_i(1+|t_i|)^{−1} ≪ X^ε R/U-genre, which is exactly the missing factor) is
**OPEN — the single place where the windows' "proved" lemma is not yet a proof for the
actual object.** Also owed here: the Λ ↔ G normalization dictionary at quotient modulus
(B6/γ audit, parallel — §1.1 cross-flag).

---

## §6. Fail-closed ledger

- PROVED (this file): §1.3 exact coefficient displays (PF-C), (PF-∞), N_i, |Ω|-capacity
  re-match; §2.2 inapplicability of the windows' literal PF-1 in scope (pigeonhole);
  smooth-atom band-flatness with equality; §3.2 (NDG) derivative valuation law + empty
  shallow fibres; **Theorem PF-2a** (unit-chart fibre ≤ 1, ≤ 2 over charts, exact
  nondegeneracy) + numerical certification; §4.3(i) PF-1 ⟹ PF-3a (conditional two-liner);
  §1.5 PF-0(α) reachability computation (saturated regime nonempty in the detector range).
- BANKED (consumed, with sources): q₁-scale + capacity match (§86(6)); atomic opening +
  lcm-closure, per-vector Gauss/AFE normalization (§86(5)); Theorem F(i)/(ii) + Lemma N +
  alive-cap + Montgomery-hardness guard (TKCOMP §§1,4,7.2); B5 cusp salvage: 2^{−ρ−3}
  density, Parseval flatness, 2/3-law, fork (b) display (§78); R2 Theorem 1 + Cor 1,
  Cor R1.2 Airy cap (§87; model-level, Stage-α transport caveat §3.3).
- REFUTED/REJECTED: the windows' literal PF-1 hypothesis pair as a statement about the
  actual polarized frame (inapplicable — vacuous in scope σ > 1/2; §2.2).
- GAP/OPEN (the exact frontier of POL-FRAME v2, in dependency order):
  1. PF-1 detector half (atomic-alignment X^ε bound via lcm-closure; one page).
  2. Fibre-composition bookkeeping (§3.4) + intermediate-δ resolution ledger + general-μ
     tie stratum (§3.5; R2-cascade genre).
  3. PF-3b: ℓ²-normalized consumption (= §78 fork (b), unchanged — the deepest item).
  4. The fibre-Cauchy re-run with the τ/band ledger (§5).
  5. PF-0(α) saturated-regime estimate (LIVE: q ∈ [X^{2/15}, 2^C X^{1/5})); PF-0(β)
     short-interval paragraph.
- D11 ADJUDICATION: violates PF-1 and only PF-1 — decomposition consistent with the
  refutation corpus; single-point-of-failure structure confirmed (§2.4).
- Scripts: `pf2_fiber_check.py` (session scratchpad; output reproduced in §3.2).

**DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED. NO PUBLISHING — vault only.
PENDING-AUDIT (canon discipline): §89 batch audit should fold FINDINGS 1–3 and the
PF-0(α) reachability answer into the ledger.**
