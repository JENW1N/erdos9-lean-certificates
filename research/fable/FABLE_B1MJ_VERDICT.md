# FABLE_B1MJ_VERDICT — batch-1 (MJ) audits ADJUDICATED: all three audits ACCEPTED; **prefix sector BANKED AT THE POLYNOMIAL RATE** (Theorem PS, t_m = ⌊α log₂ m⌋, any fixed α < 1/2 − 2η₀ — displayed CONDITIONAL on CITED-DMR, no rate-specific gap); **EXW pendency LIFTED** — the sole-remaining-content claim is now PROVED-modulo-riders in both halves; frontier of record: full (MJ) ⟺ nested (D₁+D₂)/m⁴ → 0; bank CB-35..42 + rider F-JOINT + four errata; NOTHING CLOSES; dial UNMOVED

(2026-07-21, session b3ba2db7. Adjudicator: Fable 5, fail-closed, §94 discipline.
Adjudicated deliverables, read IN FULL: FABLE_B1MJ_TERMINAL_AUDIT.md (B1+B2),
FABLE_B1MJ_PREFIX_AUDIT.md (B3), FABLE_B1MJ_EXCHANGE_AUDIT.md (B4), plus their
summaries and certificates. Source corpus: FABLE_BATCH1_TRIAGE.md PART B (the
vaulted digest — the audited object; manuscripts NOT in vault), MATH_NOTES
§105/§108/§109/§112/§116, FABLE_JOHNSON2_VERDICT.md (CB-26..34, riders),
FABLE_JOHNSON_ROUTE.md. Adjudicator's INDEPENDENT certificate:
`FABLE_B1MJ_VERDICT_check.py` (vault copy; scratchpad original
`b1mj_verdict_check.py`) — fresh code, fresh scales, 21/21 checks PASS, exit 0.
Grades PROVED / CITED / CONDITIONAL / GAP / REFUTED. Dial-free front. Vault only.)

---

## §0. ADJUDICATION HEADLINE

| Audit | Verdict |
|---|---|
| TERMINAL (B1+B2) | **ACCEPTED as filed.** Identity PROVED; transfer package CONDITIONAL exactly on CB-30 (CITED-DMR) + F-NORM, P1 rider respected; five corollaries PROVED; q-notation collision erratum ADOPTED; barrier PROVED; CB-31 reconciliation ACCEPTED (annotation, no erratum). |
| PREFIX (B3) | **ACCEPTED as filed.** Algebra PROVED (Filmus sighting discharged); arithmetic PROVED-mod-CITED-DMR, P1 rider respected; circle-max erratum ADOPTED. **Fail-closed rate decision: the POLYNOMIAL rate is banked** (§2). |
| EXCHANGE (B4) | **ACCEPTED as filed.** SVD completeness + census identity PROVED; frontier restatement ADOPTED as the (MJ) statement of record; F-JOINT rider REGISTERED; mass accounting adopted (0% adversarial shave — counting phase complete). |
| Cross-audit | **EXW pendency LIFTED** (§3): B2's barrier audited PROVED ⟹ the exchange audit's "sole-remaining-content" claim is now PROVED-modulo-riders in BOTH halves. |

NOTHING CLOSES: (MJ), (3.2), (QF) all open; the open content of (MJ) is exactly
the nested exchange dispersion (D₁+D₂)/m⁴ → 0 (GAP — the target).

---

## §1. ADJUDICATOR'S INDEPENDENT RE-VERIFICATION (one load-bearing display per deliverable, fresh scales)

Per the adjudication mandate, one load-bearing display per deliverable was
re-verified with FRESH code at scales DISJOINT from the audits' certificates
(terminal used m = 10, 11; prefix used six sets + d = 16; exchange used
m = 10, 12):

1. **Terminal identity (T1a–e).** λ_{m,k,j} = ¼(r+1)(r+2)(r+q_k+1)(r+q_k+2)
   re-proved symbolically in BOTH cases (sympy, expand ≡ 0); exact-Fraction
   sweep all m ≤ 14; independent trace certificate at m = 12 AND m = 13 (all
   k): tr(I_kᵀI_k) and tr((I_kᵀI_k)²) from brute-force integer Gram matrices
   equal Σ mult_j·λ^i exactly, and tr = C(m,k)C(m−k,2) — simultaneously
   re-certifying kernel handling (λ ≡ 0 above j*) and the trace currency.
2. **Prefix dimension count (P2a–d).** At fresh (m,k,t) = (11,5,3), (10,4,2):
   A(cell indicator) is cell-constant in exact integers (T*T-reducing), and the
   spectrum of A|_U in the orthonormal cell basis equals {λ_{m,k,j} with
   multiplicity C(t,j), j = 0..t} to 4e−14 — certifying dim(U∩V_j) = C(t,j)
   and the 2^t−1 nonconstant-direction count in one shot. Fresh-scale exact
   cell arithmetic at d = 14 (t = 3, k = 5, all 8 patterns): cell = dyadic
   interval × digit sum as SETS, prime counts = endpoint differencing exactly.
   Budget flip re-verified: threshold α = 1/2−2η₀ = 0.160 at η₀ = 0.17;
   α = 0.155 closes, α = 0.165 diverges.
3. **Exchange census multiplicities (E3a–e).** Entry-exhaustive Gram census at
   fresh m = 9 (ALL k) and m = 11 (k = 4, 5): every entry equals
   C(m−k,2) / (m−k−1) / 1 / 0 by overlap class; the ordered-pair total
   identity C(m,k+2)C(k+2,2)² = C(m,k)[C(m−k,2) + k(m−k)(m−k−1) +
   C(k,2)C(m−k,2)] symbolically and for all m ≤ 30; shift identifications
   2^a−2^c and 2^a+2^b−2^c−2^d on every exchange pair (m = 9, k = 3); the
   three-way energy identity gᵀAg = D₀ + (m−k−1)S₁ + S₂ exact on random
   integer fields.
4. **Freebies (F4a–e).** The q-collision witness confirmed BOTH ways at
   m = 100, k = 40 (bad reading 3.034e−3 < p = 1.084e−2 REFUTED; deviation
   reading 5.301e−2 ≥ p HOLDS); the deviation-reading local bound swept
   m ≤ 400 (all k); max_k p_{m,k} ≤ 2/√m exact-safe to m = 2000; the ε_ℓ
   branch inequality (20000 triples); the barrier constant λ(r = t) =
   (¼+O(L/t))t⁴ at central k — the last two being the computational pillars
   of the EXW barrier (attained constant + diagonal multiplicity), now
   TWICE-independently certified.

Honesty note (§94 genre): the first run of check P2a FAILED — the bug was in
the ADJUDICATOR'S harness (inverted similarity scaling S_{c′,c} =
M_{c′,c}√(b_{c′}/b_c)), not in the audited mathematics; fixed, all pass. The
audited claim was never in doubt from this failure; recorded so the vault
shows the check was live, not decorative.

---

## §2. THE FAIL-CLOSED PREFIX-RATE DECISION: POLYNOMIAL RATE BANKED

**Mandate:** if the polynomial-α budget has any gap, bank the safe
(log m)-scale version and display the polynomial claim as CONDITIONAL.

**Adjudication: the polynomial-α budget has NO rate-specific gap.** Scrutiny
of the three per-cell error sources (prefix audit §2.3, re-derived here):

- (i) **DMR bracket** (binding): per-cell relative ≤ 2^t·m^{−(1/2−2η₁)−ε},
  any η₁ > η₀ — consumes EXACTLY CB-30's additive-in-bracket, uniform-in-K
  error at the two endpoints, at full scale x ≍ 2^d. The polynomial rate needs
  NO stronger DMR input than the √log m rate: same citation, same two
  endpoints, same bracket; only the budget share differs. Closes iff
  α < 1/2 − 2η₀ (flip re-verified, §1 item 2).
- (ii) **Gaussian matching**: 2^t·log^{3/2}m/√m → 0 for all α < 1/2
  (conservative — the 2^t is not even needed for this per-cell-relative term).
- (iii) **PNT**: Selberg-elementary at any log-power A ≥ 3 covers α < 2;
  relative requirement o(2^{−t}) confirmed as the operative condition.

The energy-consumption chain (per-cell relative R = m^{−δ} ⟹ sector energy
o_W(m⁴)) is clean, and the sector consumes NO E|g|² input.

**Decisive fail-closed point: there is NO DMR-free fallback.** All three
claimed rates (√log m diagonalized, O(log m), polynomial) consume the SAME
CB-30/DMR endpoint differencing — retreating to the (log m)-scale version
would carry the IDENTICAL conditionality set while banking strictly less.
A retreat would therefore be safety theater, not safety. Hence:

> **Theorem PS (BANKED as CB-41; the B3 statement of record — as formulated
> in FABLE_B1MJ_PREFIX_AUDIT §4).** Fix η₀ < 1/4 and any fixed
> α < 1/2 − 2η₀; t_m = ⌊α log₂ m⌋. Under the §105 (MJ) setup, for every odd
> squarefree W:
>   2^{−m} Σ_{k∈K_m} Σ_{j=1}^{t_m} λ_{m,k,j}‖Q^{A_m}_{k,j}(g_{d,W})‖² = o_W(m⁴),
> with closed-sector dimension 2^{t_m}−1 = m^{α(1+o(1))} per central layer
> (degree-j part C(t_m,j)); at η₀ = 0.17: α < 0.16.
> **GRADE (displayed, per mandate): algebra PROVED (unconditional; Filmus
> EJC 23(1) 2016 #P1.23 sighting discharged); arithmetic leg CONDITIONAL on
> the CITED DMR package (CB-30, rider F-DMR: primary Compositio sighting
> owed) + classical PNT (CITED); local model PROVED (circle-max form).
> P1 rider RESPECTED (endpoint differencing only, zero residue conditioning);
> J2 RESPECTED (one modulus). Scope: t_m ≤ j*(k) (automatic in-band).**

The 62m25 (√log m) and 76m11 (O(log m)) versions are strictly subsumed and
carry no independent safety value; recorded as historical convergence only.
If CB-30/F-DMR ever fails on sighting, the ENTIRE sector (all rates) AND the
P1 radial discharge re-inflate together — the failure surface is
rate-independent, which is precisely why the polynomial banking is the
fail-closed optimum.

---

## §3. CROSS-AUDIT SYNTHESIS

**(a) EXW pendency LIFTED.** The exchange audit graded the necessity half of
the sole-remaining-content claim "CONDITIONAL pending the B2 audit". The B2
audit (terminal audit §4) is now on file: barrier PROVED with exact constants
(mock saturates the per-layer norm, E|g|² = mp(K), diagonal automatic,
attained constant ¼), and this adjudication independently re-certified its
two computational pillars (§1 item 4). **The pendency is discharged.** The
sole-remaining-content claim of record is the two-part statement:
(i) *identification* — nothing besides D₁+D₂ remains (exchange audit, PROVED
modulo F-NORM/CITED-DMR/F-JOINT); (ii) *necessity* — no argument consuming
only {global L², per-layer L², diagonal, spectral multipliers} can cross
t ≍ m^{3/4}p(K)^{−1/4} (EXW, PROVED, scope-pinned). Both halves stand.

**(b) Frontier statement of record (adopted from the exchange audit):**

> **Full (MJ) ⟺ lim_ℓ c_ℓ^{−2} limsup_d (D₁(d,W_ℓ)+D₂(d,W_ℓ))/m⁴ = 0**
> (PROVED-modulo-riders: F-NORM, F-DMR/CITED, F-JOINT), where D₁ = ordered
> one-coordinate exchange correlations (shifts 2^a−2^c, weight m−k−1) and
> D₂ = two-coordinate (shifts 2^a+2^b−2^c−2^d, weight 1), central layers,
> position-side, pre-completion. The dispersion itself: **GAP — the target.**
> D₁/D₂ asymmetry of record: D₁ trivially O_W(m⁴) (needs only o(1) average
> cancellation, but must beat c_ℓ^{−2} nested); D₂ is the O_W(m⁵) core (needs
> average correlation o(1/m) over the 4-power family); any unconditional
> m^{4−δ} on D₁+D₂ closes (MJ) outright.

**(c) PS–EXW compliance (consistency check run).** Theorem PS closes full-λ
(λ ≍ m⁴) deep-bulk directions — the first banked closure INSIDE the deep
bulk — and it duly SPENDS arithmetic (DMR endpoint differencing), exactly
the input class the EXW wall requires; the barrier's mock is not a prime
field and does not obstruct it. No contradiction; the wall and the sector
closure are jointly coherent.

**(d) CB-31 annotation ADOPTED (no erratum):** CB-31's θ = 3/4 sharpness is
input-relative (global-mass input); the B2 phase diagram is the same theorem
family at the finer per-layer input, reducing to 3/4 at p(K) ≍ 1; beyond-3/4
exponents arise only where p(K) ≪ 1, gain ¼log_m(1/p(K)). Annotation text:
"sharp for the global-mass input; per-layer refinement in CB-36/CB-38."

**(e) Mass accounting ADOPTED as the strategic record:** adversarial
m⁴-normalized shave = **0%** (deep bulk retains capacity to the ≍ m⁵ trivial
cap); direction count 1 − e^{−Θ(√m)} closed; the batch COMPLETED THE COUNTING
PHASE — sharp collar boundary (any o(m^{3/4}) fixed-W; ε_ℓm^{3/4} nested;
curved ≈ m^{7/8}-genre on light layers) + barrier + exact residue. Sub-band
orthogonality confirmed (spectral blocks orthogonal; PS's sector
T*T-reducing): closures add, no double-count, complement not thereby closed.
The (MJ)-v2 prompt delta (exchange audit §5, five items) is ENDORSED
unchanged.

---

## §4. BANK OF RECORD (ratified this adjudication)

- **CB-35** Terminal-coordinate identity λ = ¼(r+1)(r+2)(r+q_k+1)(r+q_k+2),
  both cases; in-window q_k ≤ 2L_m+2, λ ≤ ¼(r+2L_m+4)⁴. **PROVED.**
- **CB-36** Layer-mass transfer inequality M(K;B)/m⁴ ≤ (C_W/m³)Σp_{m,k}
  (B_k+2L_m+8)⁴ + criterion Σp_kB_k⁴ = o(m³); all-layers collar
  R_m = o(m^{3/4}) — supersedes the CB-31 collar as the strip statement of
  record. **CONDITIONAL on CB-30 (CITED-DMR central-slice mean; cross-term-
  free derivation, F-DMR respected) + F-NORM.**
- **CB-37** Binomial toolkit: max_k p_{m,k} ≤ 2/√m; local bound
  p_{m,k} ≤ (2/√m)exp(−((q−1)₊)²/(m/2+q+1)) with **q = |k−m/2| ONLY**
  (q = |m−2k−2| reading REFUTED, witness m = 100, k = 40 banked). **PROVED
  (unconditional).**
- **CB-38** Phase diagram: thin θ < 7/8−ρ/4; moderate-deviation
  θ < 7/8+A²/2−ρ/4 (outer strip 3/4+A²/2; η₀ = 0.17 anchors 0.835/0.960);
  curved band B^curv with shell budget Σα_s ≤ 1. **Conditional as CB-36.**
- **CB-39** ε_ℓ critical-strip lemma: ε_ℓ = min{1,(4c_ℓ²/(A_ℓℓ))^{1/4}}
  closes r ≤ ε_ℓm^{3/4} nested. **PROVED.**
- **CB-40** ★ **THE EXW WALL (adopted, pendency lifted).** Single-mode mock
  with per-layer energy mC(m,k), E|g|² = mp(K), diagonal ≤ m³/2 attains
  (¼+o(1))p(K)t⁴/m³ at r = t ⟹ no {global L², per-layer L², diagonal,
  multiplier} argument crosses t ≍ m^{3/4}p(K)^{−1/4}; exchange arithmetic
  MUST be spent. The (MJ)-analogue of W7. SCOPE FENCE verbatim: exactly the
  four named input classes; L^∞/pointwise inputs outside scope, no claim
  either way. **PROVED.**
- **CB-41** **Theorem PS** (prefix sector at the polynomial rate) — full
  statement and grade in §2. Consumes no E|g|² input (does not inherit
  F-DIAG/F-ALLD).
- **CB-42** Exchange census + frontier restatement: Q = D₀+D₁+D₂ exact
  (multiplicities C(m−k,2)/(m−k−1)/1; shifts 2^a−2^c, 2^a+2^b−2^c−2^d;
  D₀ = trace currency C(m,k)C(m−k,2), = O_W(m³) mod F-NORM); Q ≡ M nested
  (P1 CITED, P2 = O_W(m⁴/log⁴m) PROVED mod F-NORM); frontier equivalence as
  §3(b). **PROVED-modulo-riders (F-NORM, F-DMR/CITED, F-JOINT).**

**Rider REGISTERED: F-JOINT** — the B4 equivalence (and everything downstream)
holds in the NESTED (iterated-limit) currency only; any joint W = W(m) → ∞
consumption requires re-auditing all W-constants (P1/P2/D₀) against c_ℓ².

**Errata of record:** (E1) triage-B2 q-notation collision — deviation reading
q = |k−m/2| only (witness banked in CB-37); (E2) local-model Cauchy bound
must be CIRCLE-MAX (point-evaluation form refuted numerically; saving
survives, θ-uniform); (E3) CB-31 annotation per §3(d); (E4) F-NORM extended
to the garbled "ν² = (log ι/2)ν" digest display (idempotent-weight identity;
weight convention owed on manuscript sighting — mathematically inert).

**Upgrade paths owed:** DMR primary-PDF sighting (upgrades the arithmetic legs
of CB-36/38/41 and P1 from CITED-conditional); F-NORM manuscript sighting
(P2/D₀/transfer package). Riders carried forward unchanged otherwise: F-DMR,
F-NORM, F-DIAG, F-ALLD, F-JOINT, J2, η₀ < 1/4, β_W/F_HL fence, CB-32
Walsh-blindness fence, CB-33 fence.

---

## §5. DIAL AND DISCIPLINE

**DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED.** Dial-free front,
disjoint from the critical path; nothing here touches the dial's chain; no
dent claimed, no (MJ) closure claimed. The open content of (MJ) is now
provably exactly the nested exchange dispersion (D₁+D₂)/m⁴ → 0 — GAP, the
designated v2 target. §112 triage rule re-affirmed: exchange-dispersion
windows are (MJ)-only, never NTM. Certificate of record:
`FABLE_B1MJ_VERDICT_check.py` (21/21 PASS, exit 0; fresh code, fresh scales;
harness-bug disclosure in §1). NO PUBLISHING — vault only.
