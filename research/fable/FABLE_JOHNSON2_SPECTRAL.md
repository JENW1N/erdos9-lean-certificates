# FABLE_JOHNSON2_SPECTRAL — audit of Johnson Window 2 (§100): spectral, census, and reconciliation

Auditor: Fable 5 (fail-closed). Date: 2026-07-21 session b3ba2db7.
Numeric certificate: `FABLE_JOHNSON2_SPECTRAL_check.py` (vault copy; original run at
`/private/tmp/claude-501/-Users-john-arc/b3ba2db7-c59e-4af1-861e-81f8e4888f7c/scratchpad/johnson2_check.py`).
36/36 checks PASS; key outputs quoted inline. Grades: PROVED / CITED / CONDITIONAL /
GAP / REFUTED. Inputs read IN FULL this session: MATH_NOTES §100 (object under audit),
§90(A), §92, §94, §97, §77, §40/§43 (covering scope), FABLE_JOHNSON_ROUTE.md,
FABLE_CREATIVE_VERDICT.md (CB-10..14, CB-22, §1.3).

## 0. Provenance and audit standard

As with Window 1 (FABLE_JOHNSON_ROUTE.md §0), the window's manuscript is NOT in the
vault. The audited object is the §100 ledger entry plus the orchestrator's task spec,
which quotes the operative displays verbatim: the commutator (7.2), norm ladder (7.4),
decomposition (7.5), the NEW singular-value formula (7.6)
λ_{m,k,j} = ¼(k+1−j)(k+2−j)(m−k−j)(m−k−1−j) with I_k = ½U_{k+1}U_k, the census
formula (3.5) with its 1/8 normalization and Chernoff step (Lemma 3.2), Lemma 4.1
(slice equidistribution, generating-function/Cauchy), Prop 6.1 (exact 1/2048), the
quantile construction c_W(δ) and Theorem 5.1's chain, the F1 finite form (3.2)
"J_W(r) > 0 for every odd squarefree W", Props 13.1/13.2, and the gap statement (MJ).
Every graded item is re-derived in my own formalization and certified numerically at
small scale (exact integer/Fraction arithmetic wherever feasible; float SVD only for
full-multiset comparisons). Where the spec is silent, my formalization is stated and
the manuscript-level check is explicitly OWED. §94's meta-lesson is applied at every
identification between separately-proved objects.

---

## 1. SPECTRAL LAYER — (7.2)/(7.4)/(7.5)/(7.6) and the UP/DOWN reconciliation: PROVED, NO DISCREPANCY

### 1.1 The machinery

All in n-coordinates on {0,1}^m (Window 1 §1.1 showed reflection is pure relabeling).
U = up operator (layer k → k+1), D = U^T. The window's inclusion I_k = ½U_{k+1}U_k
maps layer k → k+2. Facts, all certified exactly at m = 12:

- Every entry of U_{k+1}U_k is even (two orderings of the two added bits) and no
  diagonal term exists (a bit cannot be added twice), so I_k is precisely the 0/1
  containment matrix I_k[x,w] = 1[w ⊂ x, |x∖w| = 2] — the ½ is exact (check A5).
- I_k equals T_m's layer-k → k+2 block, with T_m the pair-sum operator
  (T_m f)(x) = Σ_{a<b∈x} f(x−e_a−e_b) built independently from its definition
  (check A6). Since T_m raises support by exactly 2, blocks are orthogonal and
  **|T_m f|² = Σ_k |I_k f_k|² EXACTLY** (integer identity on random f, check A7).
- (7.2) commutator DU − UD = (m−2r)I on every layer (check A1); harmonics h_j in
  ker D constructed as tensor-of-differences, j ≤ 3 (A2); (7.4) norm ladder
  ‖U^k h_j‖² = ∏_{i=1}^k i(m−2j−i+1)·‖h_j‖² exact for all k, j ≤ 3 (A3);
  (7.5) dimension identity Σ_j (C(m,j)−C(m,j−1))(m−2j+1) = 2^m for m ≤ 60 (A11).

### 1.2 The NEW formula (7.6) — verified three ways

λ_{m,k,j} = ¼(k+1−j)(k+2−j)(m−k−j)(m−k−1−j) as the eigenvalue of I_k^T I_k on the
harmonic-level-j component of layer k:

1. **Exact eigenvectors**: I_k^T I_k (U^{k−j}h_j) = λ_{m,k,j}·U^{k−j}h_j in integer
   arithmetic for j = 0..3 and every admissible k at m = 12 (check A4).
2. **Full exact decomposition at m = 8**: for EVERY k, every claimed eigenvalue's
   multiplicity verified by exact Fraction rank of I^T I − λ: multiplicities equal
   C(m,j) − C(m,j−1), summing to C(m,k) (check A9). This certifies (7.5)+(7.6)
   as the complete spectral decomposition, not just a sub-multiset.
3. **Full float SVD at m = 12**: the singular-value multiset of every I_k block
   matches √λ_{m,k,j} with the claimed multiplicities to worst |Δσ| = 2.31e−14 (A10).

Also certified: the terminal degree j*(k) = min(k, m−k−2) — the last two chain
levels of each layer are exactly the kernel of I_k (check A12), so (MJ)'s band
1 ≤ j < j*(k) − H_m is well-defined.

### 1.3 Reconciliation with banked CB-11 (DOWN convention) — NO DISCREPANCY

The banked (3.13) reads τ_{ℓ,r} = ½√((r−ℓ)(r−1−ℓ)(m−r+1−ℓ)(m−r+2−ℓ)) for the
down-block r → r−2. The two conventions are linked twice over — by adjoint
(I_k = (down-block from k+2)^T) and by reflection (down at r ↔ up at m−r) — and the
formulas agree under BOTH index maps:

    λ_{m,k,j} = τ_{j,k+2}² = τ_{j,m−k}²   (exact for all m ≤ 60, all (k,j); check A8)

The double equality is why no discrepancy can arise: adjoint and reflection produce
the same number. Combined with |T_m f|² = Σ_k |I_k f_k|² (A7), the two conventions
agree on the |T_m f|² energy decomposition TERM BY TERM: Window 2's
Σ_k Σ_j λ_{m,k,j}‖P_j f_k‖² is the banked Σ_r Σ_ℓ τ_{ℓ,r}²‖·‖² reindexed by
r = k+2. CB-11 and (7.6) are one theorem in two presentations.

**Grade: PROVED** (and (7.6) is a genuine convenience upgrade over (3.13): squared,
source-layer-indexed, kernel made explicit).

---

## 2. CENSUS LAYER

### 2.1 Lemma 3.2's bookkeeping (3.5), the 1/8, the Chernoff step

- **(3.5) as an operator identity**: E_x[T_m f] = 2^{−m} Σ_w f(w)·C(m−|w|, 2),
  exact on random f (check B1) — each prime w is seen from C(m−|w|,2) points above.
  Ordered-pair factor 2 exact and the diagonal is EMPTY (structural; A5).
- **The 1/8 normalization** = the central-layer value: C(m−|w|,2)/m² → 1/8 at
  |w| = m/2 (check B2; 0.1250 at m = 10^6). Equivalently 1/8 = ½ (ordered→unordered)
  × ¼ (both window bits set). It is also exactly the mean of Γ_W (below).
- **Chernoff step**: #{x : ||x|−m/2| ≥ t√m} ≤ 2^{m+1}e^{−2t²} verified exactly at
  m = 24, 40 (check E1). At t = √(η₀ log m): non-central mass fraction ≤ 2m^{−2η₀} —
  o(1) for ANY η₀ > 0, which is all the density-zero conclusion needs. The
  load-bearing compatibility is with DMR (§4.2): the window 0 < η₀ < 1/4 is nonempty.

**Grade: PROVED** as formalized here (the manuscript's literal display (3.5) is not
on disk; formalization mine, flagged; no ambiguity survives the exact identity B1).

### 2.2 Lemma 4.1 (slice equidistribution mod W) — PROVED (auditor's formalization)

Claim: on layer k of the active window, #{x : Σ_{j∈x}2^j ≡ c (mod W)} =
C(m,k)/W·(1 + O(e^{−c_W m})), uniformly over the central slice range.

Re-derivation: with additive characters, the count deviation is controlled by
∮ ∏_{j=1}^m (1 + z·e_W(h2^j)) z^{−k−1} dz for h ≢ 0 (mod W). The phase sequence
h2^j mod W has period t | ord_W(2) and is **never constant**: h2^{j+1} ≡ h2^j would
force W | h2^j, impossible for h ≢ 0 with W odd — so "non-equal phases" are
automatic for EVERY nonzero frequency, not an extra hypothesis (exhaustive check D2,
all odd W ≤ 105, all h). Equality analysis: ∏_u |1+zφ_u| = (1+r)^t requires
zφ_u ∈ ℝ_{>0} for every u — impossible once two phases differ, since z ≠ 0 fixes
the argument. Hence the per-period defect (1+r)^t − ∏|1+zφ_u| is continuous and
strictly positive at every point of the compact circle |z| = r, so its minimum
c_{W,h}(r) > 0 — **the compactness step is legitimate** (check D3: min normalized
defect 2.5e−1 at r = 1 over all (W,h) tested, r ∈ {0.8, 1, 1.25}). Uniformity over
central k: the saddle radius r = k/(m−k) stays in a compact neighborhood of 1 and
the defect is jointly continuous on a compact annulus. Against the main term the
saving is poly(m)·e^{−c′m} — exponential, as claimed. Numerics: max relative
deviation on the central slice decays geometrically in m for W ∈ {3,5,7,15,21,105}
(check D1; e.g. W = 5: 2.6e−2 → 2.5e−5 over m = 16 → 40).

Caveats (non-damaging): c_{W,h} as produced is non-effective (harmless — only
o_W(m⁴) is consumed); constants are per-(W,h) with a finite max over h mod W.

### 2.3 Prop 6.1 — the exact 1/2048: PROVED, plus a nontrivial cross-window identity

Exact fractions (checks C1–C5): P(2^a+2^b mod 3) = (1/2, 1/4, 1/4) on (0,1,2);
prime factor 3/2 on the allowed classes gives μ₃ = (3/4, 9/8, 9/8), mean 1;
Γ₃ = μ₃/8 = (3/32, 9/64, 9/64), mean 1/8; and

    avg_c (Γ₃(c) − 1/8)² = ((1/1024) + 2·(1/4096))/3 = **1/2048**  (exact ✓)

**Cross-identity (reconciliation datum, verified exact)**: E[μ₃²] = 33/32 =
Window 1's Hardy–Littlewood singular-series average over the 4-power shift family
((3/4)(2·3/8 + 5/8), FABLE_JOHNSON_ROUTE §7.3), i.e. Var(μ₃) = 1/32 and
1/2048 = (1/8)²·Var(μ₃). Two independently derived numbers — the HL average that
ENDANGERED (JD), and the L²-mass of the W-tricked model's mod-3 defect — coincide
exactly. The W-tricked recentering removes precisely the variance that made (JD)
false-as-stated. This is the strongest single piece of evidence that Window 2's
recentering is the correct implementation of §97's mandate. Toy diagnostic at
d = 16/18: fibre prime density by n mod 3 = (0, 1.51, 1.49)·overall vs model
(0, 3/2, 3/2) (check H1; diagnostic only).

### 2.4 The quantile construction c_W(δ) and Theorem 5.1's chain — CONDITIONAL (see §3)

The construction (lower-(1−δ)-quantile of Γ_W, not the min) is well-defined and is
the right object to survive the §90(E)/CB-22 compositional finding. Its
CONSUMPTION, however, is where the second interface flag lives — §3 below.
NOTE: §100 tags the construction "W11-compatible"; "W11" has no referent in the
vault FABLE corpus (likely a D1-thread workspace item) — pointer owed at the next
canon pass.

---

## 3. F1-INTERFACE HONESTY — (3.2) IS AN INTERPRETATION-GAP HYPOTHESIS, AND BARE (3.2) IS NOT ENOUGH

### 3.1 Certified scope vs claimed scope

The window's (3.2): J_W(r) > 0 for EVERY odd squarefree W and every admissible r —
i.e. NO modulus carries an exact pair-cover of the (a,b)-family. Our corpus
certifies pair-cover impossibility (NC2-type) at FINITE PERIODS ONLY: D = 288
closed (§40); NC2ᵖ(div 576) COMPLETE, unconditional, audited (§43); NC2ˢᵖ(div 1536)
sealed pending the veterans'-object definitional re-check (§77/§95); demand-side
D ≥ 588+; arity-3 DRAT→LRAT at 420/840/1260/1680; 36-shape kernel-checked dead for
≤ 6 primes only. The frontier (order-{9,18,36} moduli, e.g. any W containing 73 with
ord₇₃(2) = 9) is EXPLICITLY outside every proved scope (§38). Hence:

**(3.2) does NOT follow from B1/F1's certified scope.** It is a universally
quantified no-cover statement = the qualitative half of the census — believed true,
open in general. INTERPRETATION GAP of exactly §92's genre ("B1's actual scope is
the certified class"). §100's display already carries (3.2) as a hypothesis
("F1(finite form (3.2)) + (MJ) ⟹ density zero") — this is CORRECT and MANDATORY:
the conditional theorem keeps (3.2) as a SECOND displayed hypothesis, and any
future compression eliding it must be refused.

### 3.2 AUDIT FINDING (the quantile race): a THIRD, quantitative hypothesis is needed

Bare (3.2) gives min_r Γ_W(r) > 0 for each FIXED W — with no uniformity in W. But
the chain cannot stop at fixed W: the recentered field still carries the un-modeled
prime tail, whose variance is the Romanoff tail Σ_{ℓ ∤ W-ish} 1/(ℓ·ord_ℓ(2)) → 0
only as W → ∞. So Theorem 5.1 must run W = W(m) → ∞, and its Chebyshev step divides
by c_W(δ)². The theorem therefore consumes

    (QF)  tail(W)/c_W(δ)² → 0 along the W-sequence, for each δ > 0

— a QUANTITATIVE quantile floor, census-(4.3) genre. And CB-22's two-value
counterexample says precisely that **(3.2) ⇏ (QF)**: positivity at every finite
level is compatible with exponentially small quantiles on positive proportion.
Consequences, fail-closed:

- If the manuscript displays c_W(δ) control as a hypothesis: honest; the theorem is
  **(3.2) + (QF) + (MJ) ⟹ density zero** — triple-conditional, mode-restricted.
- If the manuscript claims (3.2) ⟹ (QF) anywhere: that step is REFUTED-in-general
  by CB-22 and must be repaired to a displayed hypothesis.
- MANUSCRIPT CHECK OWED on Theorem 5.1's hypothesis block (quantifier order of
  W, δ, m). §100's summary sentence ("F1(finite form (3.2)) + (MJ)") is a
  TWO-hypothesis compression of what is at best a THREE-hypothesis theorem.

This finding parallels §90(E)'s compositional finding and §92's gap: third
independent arrival at "pointwise positivity ≠ quantitative census". The quantile
CONSTRUCTION itself is the right instrument; only its free consumption is barred.

---

## 4. RECONCILIATION

### 4.1 (MJ) vs (JD-HL): strictly weaker — YES, with one identification fence

(JD-HL) (full recentered high-spin dispersion + model concentration) ⟹ (MJ)
trivially (mode restriction). Window 2 discharges the complement of (MJ) inside
(JD-HL): radial j = 0 via DMR + Lemma 4.1 (CITED + PROVED), terminal band
unconditionally (PROVED, §4.3), model concentration via the quantile chain
(CONDITIONAL, §3). So (MJ) + the proved/cited components reproduces the (JD-HL)
conclusion, and (MJ) is STRICTLY weaker as a target: it demands dispersion on
strictly fewer modes of a better-centered field. §97's MANDATORY (JD)→(JD-HL)
recentering is hereby DISCHARGED — implemented independently by the window, and
the 1/2048 ⟺ 33/32 identity (§2.3) certifies it hits the exact defect.

**Identification fence (§94 meta-lesson)**: Window 2's β_W-model and Window 1's
F_HL are separately-constructed objects; their identification (finite-W truncation
vs full HL local model) is NOT automatic — the obstruction is exactly the
no-tensorization caveat (shared exponent periods) the window itself flags.
Window 2's chain is self-contained in β_W, so NO gap arises here; but any future
strike quoting (JD-HL)-genre results into (MJ) (or vice versa) must verify the
model identification independently. Registered as a standing fence.

### 4.2 The DMR citation — CITED (uniformity arithmetic verified; exact quote owed)

The radial component of the fibre prime indicator IS the binary-digit-sum statistic
of primes on slices — the identification of the j = 0 chain with digit-sum local
counts is structurally correct (the ℓ = 0 chain span = functions of |x|). The
uniformity bookkeeping checks out: the Gaussian slice floor on
|k − m/2| ≤ √(η₀ m log m) is ≍ m^{−1/2−2η₀+o(1)} against the
Drmota–Mauduit–Rivat relative error (log x)^{−1/2+ε} = m^{−1/2+ε}, so the citation
supports "prime mean = 1 + o(1) on every central slice" **iff η₀ < 1/4** — and the
Chernoff side needs only η₀ > 0: the window (0, 1/4) is nonempty (check E3). Also
verified: the central window is strictly inside the pre-terminal region,
√(η₀ m log m)/H_m → 0 (check E2) — the same mesh is load-bearing twice. Grade
CITED: the exact DMR statement (paper, theorem number, error form, admissible k
window) must be pulled and quoted verbatim at the next literature pass before this
component upgrades to PROVED-by-citation. "FIRST external-literature discharge of a
Johnson component" (§100) stands, conditional on that quote check.

### 4.3 Terminal band — PROVED, with an honest finite-size note

The double-smallness mechanism is real and verified: for central k, j near
j*(k), BOTH factor pairs of (7.6) are small, giving the exact envelope
max λ ≤ ¼(H + 2Δ + 3)²(H + 2)² with Δ = central half-width (envelope tightness
0.97–1.00 measured, check E4). Since Δ = √(η₀ m log m) = o(H_m), this → H_m⁴/4:
the claimed H_m⁴ (a naive one-sided estimate would give H²m²/4 — larger by 8.6e3
at m = 10⁴ — the window's H⁴ needs and gets the double-smallness). Convergence is
logarithmically slow (ratio to H⁴/4: 12.6 → 2.2 over m = 10⁴ → 10⁹, monotone) —
asymptotically irrelevant, recorded for honesty. The budget line
H⁴·E|g|² ≪ (m³/log⁴m)·m = m⁴/log⁴m is arithmetic-consistent, and "3/4 is the
exact largest exponent" is forced: H = m^{3/4}/log m is the largest H with
H⁴·m ≤ m⁴/polylog (check E5). Diagonal O(m³) = m²-kernel × m mass: shape-consistent,
one power under the m⁴ currency. (The m⁴-vs-m² normalization of Window 2's energy
currency vs Window 1's normalized ‖·‖² is manuscript-internal; both bookkeepings
are separately consistent; no contradiction is possible through the exact identity
A7. Manuscript normalization line owed.)

### 4.4 §97's next strikes T1–T3 — partially discharged, honestly

- **T1 (exact Euler product for the family singular series): PARTIAL.** The p = 3
  factor is now exact at L² level (1/2048 ⟺ 33/32, verified); the all-prime ladder
  is controlled in summable form: Var(μ_ℓ) ≤ 1/(ℓ·ord_ℓ(2)) verified exactly for
  ALL odd primes ℓ ≤ 500 (worst ratio 0.21 of the bound; check G1), and
  Σ_ℓ 1/(ℓ·ord_ℓ(2)) < ∞ is classical Romanoff (partial sums → ≈ 0.3173 at
  2·10⁴; check G2; proof = the ∏_{t≤y}(2^t−1) divisor argument the window quotes).
  The EXACT product form remains blocked by non-tensorization (shared exponent
  periods) — the window flags this honestly; convergent with §92's mod-15
  factor-3/2 certificate. T1-as-stated NOT closed; T1's consumable content largely
  delivered.
- **T2 (spin decomposition of F_HL): PARTIAL.** The radial component is discharged
  (DMR + 4.1); Prop 6.1 is the first exact piece of the model's L² anatomy; the
  full spin decomposition of β_W is not done.
- **T3 (concentration of F_HL): CONDITIONALLY discharged** — the quantile chain is
  exactly a concentration statement for the β_W model, gated by (3.2) + (QF) (§3).

### 4.5 Props 13.1/13.2 vs banked CB-14 — SUBSUME AND EXTEND: YES

- **13.1** reproduces CB-14 exactly: my independent re-run of the j = 0 symmetric
  witness (layers 4..8, Walsh degrees ≤ 3 killed) gives energy ratio **406.9204**
  — the banked 406.9 on the nose, in the exact window [270, 441] (checks F1/F1b;
  the solution space is 1-dimensional, so the match is forced, a true replication).
- **13.2 (NEW, j = 1) — VERIFIED.** Independent construction at m = 12: on the
  55-dimensional level-1 chain window (harmonic level 1, layers 4..8), the
  degree-≤3 Walsh constraints have rank EXACTLY 33 = 3·11 (multiplicity one of the
  standard representation per Walsh degree 1, 2, 3; degree 0 vacuous on level 1) —
  nullity 22, witnesses exist in abundance (check F2). A null vector has all Walsh
  coefficients of degree ≤ 3 vanishing (max 1.9e−10 relative) and T-energy ratio
  171.0 inside the exact eigenvalue window [108, 225] = {λ_{12,k,1}} = Θ(m⁴)
  (check F3). So high Walsh degree sits in Johnson degree 1 too.
- **Operative consequence (the reason 13.2 matters now)**: j = 1 is the FIRST mode
  of the (MJ) band. After the radial discharge, CB-14 alone would leave open the
  hope that low-Walsh (Bourgain-genre) control handles the remaining nonradial
  modes; 13.2 kills that hope at the band's entry point. The Walsh-blindness fence
  now applies to (MJ) itself. 13.1+13.2 SUBSUME CB-14's architecture theorem and
  strictly extend it; bank as CB-14′ at adjudication.

---

## 5. GRADES

| Item | Claim | Grade |
|---|---|---|
| (7.2)/(7.4)/(7.5) | commutator, ladder, decomposition | PROVED (exact certificates m=12; full exact m=8) |
| (7.6) + I_k = ½U_{k+1}U_k | new singular-value formula | PROVED; λ = τ² under BOTH index maps (r = k+2 and r = m−k) |
| CB-11 reconciliation | UP vs DOWN on |T_m f|² energy | NO DISCREPANCY — term-by-term identical (A7+A8) |
| (3.5) + 1/8 | census bookkeeping | PROVED as formalized (manuscript display owed) |
| Chernoff step | non-central cut | PROVED-shape; needs only η₀ > 0 |
| Lemma 4.1 | slice equidistribution mod W | PROVED (auditor formalization; c_{W,h} legitimate; non-equal phases automatic for every h ≠ 0) |
| Prop 6.1 | exact 1/2048 | PROVED exact; + cross-identity 1/2048 = (1/8)²·Var(μ₃), E[μ₃²] = 33/32 = Window 1's HL average |
| DMR radial discharge | j = 0 via literature | CITED — uniformity arithmetic verified (η₀ < 1/4 suffices, window nonempty); exact quote OWED |
| Terminal band | ≪ H_m⁴·E|g|², 3/4 exact | PROVED (double-smallness envelope exact; slow onset noted) |
| (3.2) F1-interface | J_W(r) > 0 for ALL odd squarefree W | INTERPRETATION GAP beyond certified class (NC2ᵖ finite periods); MUST stay a displayed hypothesis (it is, per §100) |
| Quantile/Theorem 5.1 | conditional chain | CONDITIONAL on (3.2) + **(QF)** + (MJ); (3.2) ⇏ (QF) by CB-22 — hypothesis-block check OWED |
| Props 13.1/13.2 | Walsh blindness j = 0, 1 | PROVED — subsume + extend CB-14 (j=1 witness independently constructed, ratio 171.0 in [108,225]) |
| Single-prime variance | ≤ 1/(ℓ·ord_ℓ(2)), summable | PROVED-numerics ℓ ≤ 500 + CITED (Romanoff) |
| (MJ) | mesoscopic dispersion | OPEN — the gap; strictly weaker than (JD-HL); β_W/F_HL identification fence registered |

Bank candidates for adjudication: (7.6)+reconciliation (upgrade of CB-11); Prop 6.1
exact + the 33/32 cross-identity; Lemma 4.1 (auditor form); the terminal-band
envelope; 13.2 (CB-14′); the single-prime variance ladder. Errata/pointers owed:
W11 referent; DMR exact quote; Theorem 5.1 hypothesis block; manuscript
normalization line (m⁴ currency).

---

## VERDICT

Window 2's spectral core is fully verified and reconciles exactly with the banked
CB-11 — the new formula (7.6) is the same theorem in a better presentation
(λ_{m,k,j} = τ_{j,k+2}² = τ_{j,m−k}², energies identical term by term; 36/36 checks
pass, including a complete exact eigen-decomposition at m = 8 and a forced
replication of the banked 406.9). The census layer's exact constants are all
confirmed, headlined by Prop 6.1's 1/2048 = (1/8)²·Var(μ₃) together with the
nontrivial cross-window identity E[μ₃²] = 33/32 = the very singular-series average
that endangered (JD) — certifying that the W-tricked recentering discharges §97's
mandatory (JD)→(JD-HL) repair on the exact defect, independently and correctly.
The terminal band and the radial discharge are sound (the latter CITED pending an
exact DMR quote; the η₀ < 1/4 uniformity window closes), Props 13.1/13.2 subsume
and extend CB-14 into the (MJ) band itself, and (MJ) is genuinely strictly weaker
than (JD-HL). The window's honesty holds at every point EXCEPT that the headline
compression understates conditionality: (3.2) is an interpretation-gap hypothesis
strictly beyond the certified covering corpus (NC2ᵖ finite periods; order-{9,18,36}
frontier open) and must remain displayed — and, sharper, bare (3.2) cannot fund the
quantile race along growing W (CB-22), so the theorem of record is
**(3.2) + (QF) + (MJ) ⟹ density zero**, triple-conditional, with the (QF)
hypothesis-block check owed against the manuscript. Nothing closes; the route
remains a disjoint second front off the dial's chain. DIAL: b* = 30/13 at σ = 7/10,
c* = 2/15 — UNMOVED. Vault only; no publishing.
