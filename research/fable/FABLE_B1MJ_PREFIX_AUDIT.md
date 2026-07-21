# FABLE_B1MJ_PREFIX_AUDIT — AUDIT B3: the prefix-sector closure (FABLE_BATCH1_TRIAGE §B3, convergent ×3: 52m13 / 62m25 / 76m11) — ALGEBRA PROVED, ARITHMETIC PROVED-mod-CITED-DMR, LOCAL MODEL PROVED with one presentation erratum; **the polynomial claim SURVIVES: banked as ONE theorem at t_m = ⌊α log₂ m⌋, ANY fixed α < 1/2 − 2η₀**; dial UNMOVED

(2026-07-21, session b3ba2db7, fail-closed audit. Sources read in full: FABLE_BATCH1_TRIAGE.md
PART B (the vaulted digest = the audited object; manuscripts NOT in vault), MATH_NOTES §105,
§108, §109, FABLE_JOHNSON2_VERDICT.md, FABLE_JOHNSON_ROUTE.md. Numeric certificate:
`b1mj_prefix_check.py` (scratchpad original
`/private/tmp/claude-501/-Users-john-arc/b3ba2db7-c59e-4af1-861e-81f8e4888f7c/scratchpad/b1mj_prefix_check.py`;
vault copy `FABLE_B1MJ_PREFIX_AUDIT_check.py`) — ALL CHECKS PASS, exit 0.
Grades PROVED / CITED / CONDITIONAL / GAP / REFUTED. §94 discipline applied at every
identification. Vault only, no publishing.)

## §0. HEADLINE

**B3 is REAL and is banked as ONE theorem.** (1) The algebra (cells = S_q-orbits, cell
averaging = orthogonal projection, Johnson degree cap, T*T-reducing property, dimension
count C(t,j) / 2^t−1) is PROVED — re-derived here and certified exactly at six parameter
sets, with the Filmus citation VERIFIED against the full text (EJC 23(1) 2016 #P1.23
exists; its Lemma 3.4 IS the averaging lemma; Johnson-scheme identification verbatim in
the abstract). (2) The arithmetic (prefix cell = dyadic interval × digit sum k+2;
two-endpoint DMR differencing; Gaussian matching; PNT interval count) is PROVED modulo
the standing CITED grade of DMR Thm 1 (rider F-DMR) — and the P1 rider is RESPECTED:
no prime count anywhere is residue-conditioned. (3) **The 52m13 polynomial claim is
CLEAN**: the error budget closes for t_m = ⌊α log₂ m⌋ for ANY fixed α < 1/2 − 2η₀
(nonempty exactly when η₀ < 1/4 — coherent with CB-30's exact constraint), giving a
closed sector of POLYNOMIAL dimension m^{α(1+o(1))}; the 62m25 (√log m) and 76m11
(O(log m)) versions are strictly subsumed (same subspace family, nested in t). (4) The
local model is PROVED with one repair: the Cauchy bound must be the CIRCLE-MAX form —
the point-evaluation form |coef| ≤ r^{−ℓ}Π|1+ω_a r| is REFUTED numerically (erratum,
presentation-level; the exponential saving survives, verified rate e^{−0.144q} at
W = 15). J2 respected: one modulus, no tensorization. NOTHING CLOSES beyond the sector:
2^{t_m}−1 = m^α directions out of ~m/2 (MJ)-modes per layer — genuinely-new positive-j
content, not a dent in (MJ). DIAL UNMOVED.**

---

## §1. THE ALGEBRA — PROVED

Setup (audit formalization): layer L_k ⊂ {0,1}^m, |x| = k; top t coordinates
T = {m−t..m−1} ("top t free bits"), bottom q = m − t; U_{k,A} := functions on L_k
depending only on x|_T. I_k = the 0/1 up-2 containment matrix L_k → L_{k+2} (CB-26),
A_k := I_kᵀI_k, eigenvalues λ_{m,k,j} = ¼(k+1−j)(k+2−j)(m−k−j)(m−k−1−j) on the
harmonic space V_j, j ≤ min(k, m−k); j*(k) = min(k, m−k−2).

**1.1 Cells = S_q-orbits — PROVED.** S_q (permutations of the bottom q coordinates)
acts on L_k; the orbit of x is {y : y|_T = x|_T} since bottom weight k − |x|_T| is
determined on a fixed layer and S_q is transitive on fixed-weight bottom vectors. So
S_q-invariant functions on L_k = functions of the top pattern = U_{k,A}, with
#cells = #{π ∈ {0,1}^t : 0 ≤ k − |π| ≤ q} = 2^t whenever t ≤ min(k, m−k) (central
window: automatic). Certified exactly (checks A1–A1c, six (m,k,t) sets).

**1.2 Projection formula — PROVED.** Cell averaging is symmetric and idempotent with
range U (check A2): it IS the orthogonal projection P_U.

**1.3 Johnson degree cap — PROVED (two independent routes).**
*Route 1 (Möbius/monomial-lift, self-contained):* any f depending on x|_T equals
Σ_{S⊆T} a_S Π_{i∈S} x_i (Möbius expansion over {0,1}^T); each monomial is a degree-|S| ≤ t
polynomial on the slice, and degree-≤-t polynomials on the slice span exactly ⊕_{j≤t}V_j.
Hence U ⊆ ⊕_{j≤t}V_j.
*Route 2 (citation — VERIFIED THIS SESSION):* Filmus, "An Orthogonal Basis for Functions
over a Slice of the Boolean Hypercube", **Electron. J. Combin. 23(1) (2016), #P1.23**
(arXiv:1406.0142) EXISTS (EJC landing page + full text sighted). Abstract verbatim:
"We present an orthogonal basis for functions over a slice of the Boolean hypercube.
Our basis is also an orthogonal basis of eigenvectors for the Johnson and Kneser
graphs..." — slice basis ✓, Johnson-eigenspace identification ✓ ("refines the
eigenspaces of the Johnson association scheme", "orthogonal with respect to any
exchangeable measure"), harmonic multilinear degree filtration ✓. **The averaging lemma
is Lemma 3.4, sighted verbatim in the full text**: g = E_{σ∈S_m'}[f] (averaging over
permutations of the first m' coordinates) = Σ_{B : B∩[m']=∅} f̂(B)χ_B; "f is invariant
under permutation of the first m' coordinates iff f̂(B) = 0 whenever B ∩ [m'] ≠ ∅."
Relabeling bottom = first: U = span{χ_B : B ⊆ T}, deg χ_B = |B| ≤ t. The 62m25 citation
route is CONFIRMED as cited — no longer an owed sighting.
*Certificate:* components of U in V_j vanish for all j > t (check A6c, max Gram trace
< 1e−7).

**1.4 T*T-reducing property — PROVED, with the distinct-eigenvalue claim verified and a
scope condition made explicit.** I_k commutes with the S_m-action, hence A_k commutes
with S_q and maps U → U. Certified EXACTLY in integer arithmetic: A_k(cell indicator)
is cell-constant, every cell, all six parameter sets (check A5). Distinctness: λ_{m,k,j}
is a product of four factors each positive and strictly decreasing on 0 ≤ j ≤ j*(k), so
λ is strictly decreasing and > 0 there, and ≡ 0 for j*(k) < j ≤ min(k, m−k)
(check A4; spectrum of A_k matches the λ-multiset with multiplicities C(m,j)−C(m,j−1),
max dev < 8e−13, checks A3). Hence for j ≤ j*(k) the spectral projection of A_k at λ_j
is EXACTLY the Johnson projection Q_j, and (cleaner than the windows' phrasing) Q_j is
a POLYNOMIAL in A_k (Lagrange interpolation on the distinct spectrum) — so A_kU ⊆ U
alone forces Q_jU ⊆ U. Certified (check A7). **Scope condition:** the argument needs
the occupied modes to sit in the distinct range, i.e. t ≤ j*(k) — automatic in the (MJ)
band (t_m = O(log m) ≪ j*(k) − H_m ~ m/2 on central layers); the boundary demo
(m=9, k=2, t=3 > j* = 2) shows the clean count degrading (7 = #cells < 2^t) exactly as
predicted.

**1.5 Dimension count — PROVED.** dim(U ∩ V_j) = C(t,j) for 0 ≤ j ≤ t, Gram eigenvalues
exactly 0/1 (U splits along the V_j), Σ_{j≥1}C(t,j) = 2^t − 1 nonconstant directions
(checks A6b–A6d; consistent with Filmus: #{valid top sets B ⊆ T, |B| = j} = C(t,j)
when T sits at the top of [m]).

---

## §2. THE ARITHMETIC — PROVED modulo CITED (DMR)

**2.1 Prefix cell = dyadic interval × digit sum — PROVED (exact certificate).** With the
§105 bookkeeping (m = d−2; active positions 1..d−2; bits 0 and d−1 pinned = 1; layer k
⟺ s₂(n) = k+2), fixing the top pattern π on positions {d−1−t, …, d−2} pins n into the
dyadic interval I(π) = [2^{d−1} + Σ_{i∈π}2^i, +2^{d−1−t}), and the cell is EXACTLY
{n ∈ I(π) : n odd, s₂(n) = k+2}, of size b = C(q, k−|π|), q = d−2−t. Certified by exact
set equality at d = 16 for k = 5, 6, 7, all 8 patterns (checks B1–B2). [Audit note: the
top free bits are d−1−t..d−2, NOT d−1−t+1..d−1 — position d−1 is pinned; an early draft
of the certificate had this off by one and the exact check caught it. The ι_d bookkeeping
as displayed is correct.]

**2.2 Two-endpoint differencing + P1-rider compliance — PROVED / CONFIRMED.** Since
every integer of I(π) carries the fixed top bits, #{p ∈ I(π) : s₂(p) = k+2} =
F(B₀) − F(A₀) with F(x) = #{p < x : s₂(p) = K} — pure endpoint differencing of
unrestricted DMR counts. Certified exactly against direct cell prime counts, all cells
(check B3), including fibre preservation (every counted p odd, > N/2, same top bits —
automatic). **The prime input is exactly: DMR(x, K) at two endpoints + π(x) at two
endpoints. NO residue-conditioned prime count occurs anywhere; the entire W-dependence
lives on the model side (§3). P1 rider RESPECTED — no hybrid citation needed.**

**2.3 Gaussian-matching lemma and THE BUDGET ADJUDICATION — the polynomial claim is
CLEAN.** Differencing DMR Thm 1 (CITED; error additive-in-bracket, uniform in all K —
CB-30) at A₀ < B₀:

  cell count = (π(B₀) − π(A₀))·G(K, d)·(1 + E_drift) + O(2^d m^{−2+ε})

with the three per-cell RELATIVE error sources, each audited:
- **(i) DMR bracket error** (the binding term): absolute 2·O(2^d m^{−2+ε}) against cell
  main term (b/2^q)·2^{d−t}/m·c, giving rel ≤ 2^t·m^{−1+ε}·(2^q/b). Cell-density floor:
  bottom deviation |k−|π|−q/2| ≤ L_m + t/2 + O(1) = L_m(1+o(1)) (t = O(log m) = o(L_m)),
  so b/2^q ≥ m^{−1/2−2η₁−o(1)} for any fixed η₁ > η₀ — rel ≤ **2^t·m^{−(1/2−2η₁)−ε}**,
  exactly the digest's 2^t·α_m term. → 0 iff 2^t ≪ m^{1/2−2η₀}, i.e. **any fixed
  α < 1/2 − 2η₀ survives; at α = 1/2 − 2η₀ it fails** (flip verified numerically,
  checks D1: closes at α = 0.155, diverges at 0.165 for η₀ = 0.17, threshold 0.16).
- **(ii) Gaussian matching** (binomial cell share vs DMR Gaussian): local-CLT skew
  O(Δ'³/q²) = O(log^{3/2}m/√m) plus Gaussian drift across the interval (δlog₂x ≈ 2^{−t}
  against ∂ln G = O(m^{−1/2+o(1)}), and the π(A)(G(B)−G(A)) cross term = O(m^{−1/2+o(1)})
  after the 2^t/2^{−t} cancellation) — these are per-cell relative errors NOT needing the
  2^t factor; the digest's budget multiplies them by 2^t anyway, which is CONSERVATIVE
  and still closes (2^t·log^{3/2}m/√m → 0 for all α < 1/2, check D2). The digest's
  log^{3/2}m/√m term is identified as exactly the local-CLT skew.
- **(iii) PNT term** — see 2.4; contributes the digest's m^{−ρ} with ρ arbitrary.

**Energy consumption chain (why per-cell relative o(1) suffices):** Σ_{1≤j≤t}λ_j‖Q_j P_U g‖²
≤ λ_{max}·‖P_U g − (layer mean)‖²_{ℓ²}, λ_{max} = λ_{m,k,1} = O(m⁴); cell averages of
g = m(f − β_W) are O(m^{o(1)}·R) (m·ρ_k = O(m^{o(1)}) on the central window), so the
layer sum is C(m,k)·O(m^{o(1)}R²) and 2^{−m}Σ_{k∈K_m}(…) ≤ m⁴·O(m^{o(1)}R²)·Σp_{m,k} =
o_W(m⁴) for R = m^{−δ}, δ > 0. The [slice-prime vs slice-model] mismatch is
cell-CONSTANT up to these errors, i.e. lands in j = 0 (radial — discharged separately,
CB-28/CB-30) — the sector statement is genuinely j ≥ 1, as displayed. **The polynomial
claim needs no stronger accounting than (i)–(iii): with α < 1/2 − 2η₀ fixed, R = m^{−δ}
polynomially. ADJUDICATED: strongest surviving growth = 52m13's t_m = ⌊α log₂ m⌋,
any fixed α < 1/2 − 2η₀.** (Nonempty iff η₀ < 1/4 — coherent with CB-30's exact
uniformity constraint; at the standing η₀ = 0.17: α < 0.16.)

**2.4 PNT interval count — Selberg-elementary SUFFICES, for ALL versions including
polynomial.** The differenced main term needs π(B₀) − π(A₀) = (|I|/ln)·(1+o(1)); by MVT
on f(x) = x/ln x the main-term difference is (B₀−A₀)/ln·(1+O(1/m)), and the requirement
on the PNT error term is absolute o(|I|/m), i.e. **relative error o(2^{−t}) in π(x)
units — confirmed as the operative condition.** Elementary (Selberg–Erdős genre,
arbitrary-log-power refinements) π(x) = x/ln x + O(x/log^A x) gives per-interval relative
error m^{1+α−A}: A = 3 already covers every α < 2 (check D3) — uniform o(1) with room to
spare for the diagonalized versions (2^t = m^{o(1)} needs only A = 2). No zero-free
region consumed.

---

## §3. THE LOCAL MODEL — PROVED, with one ERRATUM (Cauchy bound must be circle-max)

Cell equidistribution mod W (the β_W side): for c ≢ 0 (W), the cell character sum is the
coefficient of u^ℓ in Π_{a=1}^{q}(1 + ω_a u), ω_a = e(c·2^{p_a}/W).
- **Non-constancy — PROVED**: with W' = W/gcd(c,W) ≥ 3 odd, ord_{W'}(2) ≥ 2 and the
  positions are consecutive, so every window of ord_{W'}(2) consecutive a's contains ≥ 2
  distinct ω-values (check C3). Non-constant root-of-unity sequence, period ord_{W'}(2).
- **ERRATUM (repairable, presentation-level):** the bound as displayable from the digest
  ("Cauchy coefficient bound … saddle r = ℓ/(q−ℓ)") is only valid in the CIRCLE-MAX form
  |coef| ≤ r^{−ℓ}·max_θ Π|1 + ω_a re^{iθ}|; the point-evaluation form r^{−ℓ}Π|1+ω_a r|
  is FALSE (numerically violated at W = 15, q = 8 — first certificate run). The saving
  argument is θ-UNIFORM (per period, at most one rotated factor near its maximum
  modulus), so the exponential saving survives in the correct form.
- **Exponential saving — VERIFIED**: max_c |cell sum|/C(q,ℓ) fits e^{−0.144q}
  (R² = 1.00000) at W = 15, central ℓ; circle-max Cauchy bound itself < 1 and
  exponentially decaying (checks C1–C2). For fixed W this crushes every polynomial
  2^{t_m} budget.
- **J2 COMPLIANCE — CONFIRMED**: W is treated as ONE modulus throughout (single
  generating function; the audit's own certificate uses composite W = 15 jointly);
  no tensorization over primes of W anywhere.

---

## §4. OVERLAP ADJUDICATION — the three windows close the SAME sector; bank ONE theorem

All three windows' sectors are U_{k,A_m} = {functions of the top t_m free bits} — the
same nested (in t) subspace family with the same positions (top of the active window);
they differ ONLY in the claimed t-growth: 62m25 t ≤ √log m (diagonalized), 76m11
t = O(log m) (PNT-limited), 52m13 t = α log₂ m. Under §2.3 the binding constraint is the
DMR bracket budget, and 52m13's rate survives it; the other two are strictly subsumed.
The polynomial t_m is moreover already UNIVERSAL (W-free): the prime side (§2) never
sees W, and the W-dependent model constants sit inside a per-W o_W(·) — no
diagonalization needed.

> **Theorem PS (banked; the B3 statement of record).** Fix η₀ < 1/4 (natural-log
> convention, CB-30) and any α < 1/2 − 2η₀; set t_m = ⌊α log₂ m⌋. Under the §105 (MJ)
> setup (m = d−2, g = g_{d,W} with the F-NORM normalization, central window
> |k+2−m/2| ≤ L_m = √(η₀ m log m)), for every odd squarefree W:
>   2^{−m} Σ_{k∈K_m} Σ_{j=1}^{t_m} λ_{m,k,j} ‖Q^{A_m}_{k,j}(g)‖² = o_W(m⁴),
> where the closed sector ⊕_{1≤j≤t_m}(U_{k,A_m} ∩ V_j) has dim 2^{t_m}−1 =
> m^{α(1+o(1))} per central layer, with degree-j part of dim C(t_m, j).
> GRADE: algebra PROVED; arithmetic PROVED **conditional on DMR Thm 1 (CITED,
> Compositio 145 (2009), rider F-DMR: primary-PDF sighting still owed)** + elementary
> PNT (CITED, classical); local model PROVED (circle-max form). P1 rider respected
> (endpoint differencing only); J2 respected (one modulus).

**What this is NOT:** m^α directions per layer out of ~m/2 (MJ)-band modes — an
exponentially small fraction of the band. Consistent with the triage: sub-band genuinely
enlarged, no (MJ) closure, no dent; B4's exchange-dispersion core and B2's EXW barrier
untouched.

## §5. RIDERS, ERRATA, DISCIPLINE

1. **Erratum (this audit):** local-model Cauchy bound must be stated circle-max (§3);
   point-evaluation form refuted numerically. Repairable; conclusion unaffected.
2. Scope condition t_m ≤ j*(k) for projection-preservation (§1.4) — automatic in-band;
   record it in any manuscript statement.
3. Filmus sighting DISCHARGED (§1.3): EJC 23(1) #P1.23, Lemma 3.4 = the averaging lemma,
   Johnson identification in abstract — the 62m25 citation is exact.
4. Inherited riders: F-DMR (primary Compositio sighting owed; CITED cap stands), F-NORM
   (g-normalization, manuscript owed). Theorem PS consumes NO E|g|² input (prime side
   self-contained) — it does not inherit F-DIAG/F-ALLD.
5. Certificate of record: `FABLE_B1MJ_PREFIX_AUDIT_check.py` (vault copy; ALL CHECKS
   PASS, exit 0): exact integer reducing-property check, spectrum vs λ-multiset
   (< 8e−13), 0/1 Gram splitting, C(t,j) dims, exact d = 16 cell/differencing identities,
   W = 15 equidistribution fit, budget flip at α = 1/2 − 2η₀.

**DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED** (this front is off the dial's
chain; nothing here touches it). Vault only; no publishing.
