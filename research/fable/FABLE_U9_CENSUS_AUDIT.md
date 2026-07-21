# FABLE_U9_CENSUS_AUDIT — AUDIT B: census, dispersion identity, η(W), archimedean factor, collar [U9(b,c,d,e,f)]

Date 2026-07-21. Auditor: fresh session, fresh code, fail-closed. Sources: FABLE_BATCH3_TRIAGE.md
§U9 + MATH_NOTES §120–§127; conventions pinned to FABLE_B2_D2_AUDIT.md (free exponents a ∈ {1..m},
bit 0 and bit d−1 pinned by ι_d; Q_m = ordered pairs (A,B) of disjoint 2-subsets, |Q_m| =
C(m,2)C(m−2,2) ≍ m⁴/4 [re-verified: 1980 at m = 11]; h_Q = 2^a+2^b−2^c−2^d ≠ 0; e(q) = ord_q(2);
S₂ = 2C₂σ). Under audit elsewhere, cross-referenced only: u8-A (masked major closure + R-minor
equivalence), u8-B (middle-box), u8-C (80/27 census). Certificate: 93/93 asserts PASS in
/private/tmp/claude-501/-Users-john-arc/b3ba2db7-c59e-4af1-861e-81f8e4888f7c/scratchpad/u9_census_check.py
(copy: FABLE_U9_CENSUS_AUDIT_check.py). §94 discipline: every glued identification (primitive
average ↔ census; telescope ↔ dispersion+Parseval; α_X formula ↔ odd-point count; σ-expansion ↔
Euler product) verified independently on both sides.

---

## B1. THE 2-ADIC COLLISION CENSUS [U9(c), 90m window] — **PROVED**

CLAIM: E_j(m) := #{ordered pairs (A,B) of 2-subsets of {1..m} : S_A ≡ S_B mod 2^j} =
C(H,2)² + (j−1)H² + C(j−1,2), H = m−j+1, for 1 ≤ j ≤ m with H ≥ 2.

(i) THREE RESIDUE TYPES — proof verified and enumeration-checked. S_A = 2^u+2^v mod 2^j:
  - both exponents ≥ j (H = |{j..m}| choices each): residue 0, multiplicity C(H,2);
  - exactly one exponent u < j: residue 2^u ≠ 0 (u ≤ j−1 ⟹ 2^u ∤≡ 0), multiplicity H per u,
    j−1 distinct residues (u ∈ {1..j−1});
  - both u < v < j: residue 2^u+2^v ≤ 2^{j−2}+2^{j−1} < 2^j, weight-2 binary ⟹ pairwise
    distinct and distinct from types 0/1 (weight 0/1); multiplicity 1 each, C(j−1,2) residues.
  Support exhausted (1 + (j−1) + C(j−1,2) residue classes — checked). E_j = Σ mult² = formula.
  DIRECT ENUMERATION: exact match at (m,j) = (8,3), (10,4), (12,6) [prompt's three] plus
  (9,2), (11,5), (13,7), (10,9); per-type multiplicities individually verified at all seven.

(ii) ORTHOGONALITY + PRIMITIVE AVERAGE — PROVED. (1/2^j)Σ_{a mod 2^j}|G(a/2^j)|² = E_j
  (float check to 10⁻⁶ at the three anchor pairs). Odd-numerator sum = full − even =
  2^jE_j − 2^{j−1}E_{j−1} ⟹ primitive average (over 2^{j−1} odd a) = 2E_j − E_{j−1}, with the
  convention E_0 = C(m,2)² (mod-1 census; consistent: at j = 1 all S_A even gives |G(1/2)|² =
  C(m,2)² = 2E_1−E_0 ✓). Verified both float and exact-count at the anchors.

(iii) LEADING TERM — PROVED EXACTLY. Algebraic identity 2C(H,2)² − C(H+1,2)² =
  (H²/4)(H²−6H+1) (sympy, exact); lower-order block 2(j−1)H²−(j−2)(H+1)²+2C(j−1,2)−C(j−2,2)
  = O(m³). Sympy limit: (2E_j−E_{j−1})/m⁴ at j = αm → α⁴/4 − α³ + 3α²/2 − α + 1/4 =
  (1−α)⁴/4 exactly. Consistency: closed form nonnegative for all 4 ≤ m ≤ 25, 1 ≤ j ≤ m
  (it is an average of |G|² — a wrong formula would go negative; it doesn't). SCOPE: the
  critical-energy statement is for PROPORTIONAL depth (α fixed in (0,1), H → ∞); at H = O(1)
  the leading block degenerates — correctly scoped in the window's display.

(iv) THE WALL (separate norms give Ym⁵ on the spine, Y = 2^m ≍ X) — PROVED as bookkeeping.
  2^{−m}∫_T|P_ν|² = 2^{−m}Σν² ≍ (ln2/2)m (PNT scale; numerically ratio 1.13/1.11/1.10 at
  m = 12/14/16, drifting to 1 as log-corrections fade). On the level-j spine BOTH
  sup_{a odd}|G(a/2^j)|² ≥ C(H,2)² (type-0 phases align; measured sup 1256 ≥ 441 at (12,6))
  AND the primitive average = 2E_j−E_{j−1} ≍ (1−α)⁴m⁴/4 (346 vs C(H,2)²/8 = 55 at (12,6))
  are m⁴-critical. Hence any chain that separates the two factors — [2^{−m}∫|P|²]·[sup or
  even AVERAGE of |G|² over spine points] — returns ≍ m·m⁴ = m⁵ relative (Ym⁵ unnormalized)
  at EVERY proportional depth: averaging over spine points alone cannot save a single power.
  Joint P–G cancellation is forced — which is exactly what B2's identity names. VERDICT:
  census PROVED, wall conclusion PROVED, grades as displayed.

## B2. THE DYADIC SIGNED-DISPERSION IDENTITY + HAAR TELESCOPE [U9(d), ×2 windows] — **PROVED**

(i) KERNEL EVALUATION — PROVED. For q = 2^r, t ∈ Z: Σ_{a mod q, a odd} e(ta/q) =
  Σ_{a mod q} − Σ_{a even} = q·1[q|t] − (q/2)·1[(q/2)|t] = q/2 if q | t; −q/2 if exactly
  2^{r−1} ∥ t; 0 otherwise (= the Ramanujan sum c_{2^r}(t), classical). Exhaustively checked
  t = 0..2q−1 at q = 8, 16.

(ii) THE IDENTITY — PROVED. With S_v(β) = Σ_{n≡v mod q} c_n e(nβ) (classes mod q):
  expanding (q/2)Σ_{u mod q/2}|S_u−S_{u+q/2}|² gives kernel (q/2)·(+1 on n ≡ n′ mod q,
  −1 on n ≡ n′+q/2 mod q, 0 else) = the (i) kernel ⟹ equals Σ_{a odd mod q}|P(a/q+β)|²
  for EVERY β. Two-class pairing re-derived; machine-precision numerics at q = 8 (random
  complex coefficients, random β; also odd-support vectors mirroring our setting) and q = 16.

(iii) HAAR TELESCOPE — PROVED, two independent routes agreeing (§94 glue verified).
  Σ_{j=1}^{m}(2^{j−1}/N)D_j = Σ|a_n|² − |Σa_n|²/N, N = 2^m, D_j = Σ_{u mod 2^{j−1}}
  |S_u^{(j)}−S_{u+2^{j−1}}^{(j)}|². Route 1: dyadic martingale L² — ‖E_ja−E_{j−1}a‖² =
  (2^{j−1}/N)D_j exactly (normalization re-derived). Route 2: every a/N in lowest terms is
  odd/2^j; Parseval Σ_{b mod N}|P(b/N)|² = NΣ|a_n|² splits over levels, the j-th level being
  (ii) at β = 0, i.e. 2^{j−1}D_j; the j = 0 term is |Σa_n|². Numerics: telescope to 10⁻⁸ at
  N = 32, 64 WITH per-level dispersion consistency asserted inside the same trial.

(iv) STATEMENT OF RECORD (crisp, with honest scope). At spine level r the exact identity
  converts the odd-numerator |P|²-mass into (2^{r−1})·Σ_u|S_u(β)−S_{u+2^{r−1}}(β)|², jointly
  in β — for g = ν−β_{d,W} this is a PAIRED-CLASS (u vs u+2^{r−1}) mean-square prime-vs-model
  dispersion at 2-power moduli, β-averaged: Barban–Davenport–Halberstam genre, consistent
  with U6(e) Lemma DV + the Leung honest-difficulty frame (individual variance open, moments
  conditional). The load-bearing direction of "spine minor problem ⟺ mean-square saving" is
  ⟸: freeze |G|² per arc (census weights, ≤ sup ≍ m⁴); an o(1)-relative saving in the
  β-averaged dispersion then closes the level. The ⟹/sharpness direction is supplied by B1
  (the census average ≍ m⁴ — no room in the kernel), not by the identity itself; the identity
  carries no |G|-weight. FLAG (cosmetic): state the equivalence with this weight-freezing
  scope; as a reduction-shape it is correct and is THE named arithmetic object of the spine.

## B3. η(W) AND THE AVERAGED TAIL [U9(e), 88m window] — **PROVED mechanism (split
## RE-DERIVED); Romanoff convergence CITED/banked; ONE display flag: (QF) "⟺" should be "⟸"**

(i) THE ROMANOFF IDENTIFICATION — PROVED EXACTLY. For squarefree r: Π_{p|r}(p−1) = φ(r)
  (multiplicativity; spot-checked r ≤ 400), so u(r)/ord_r(2) = μ²(r)/(φ(r)ord_r(2)) — the
  first η-series IS the banked Romanoff sum (§120 T1, four elementary proofs) restricted to
  odd r ∤ W. No new convergence input needed: CITED/banked. Numerics: partials 0.5172 /
  0.5239 / 0.5252 at R = 10³/10⁴/5·10⁴ (odd squarefree; converging).

(ii) v-SERIES — PROVED. Σ_s v(s) (odd squarefree) = Π_{p>2}(1+(p−1)^{−2}) = 1.41321… < ∞.
  η(primorial) → 0: both series are tails of convergent positive series over {has a prime
  factor > z}; v-tail(z) computed 0.0482 / 0.0026 / 0.00018 at z = 10/10²/10³ → 0;
  u-tail → 0 by dominated convergence of the Romanoff sum. PROVED.

(iii) THE TWO-SERIES SPLIT — RE-DERIVED (the prompt's requested re-derivation; matches the
  window's shape). Basis: the singular-series expansion σ-side: Σ_{q odd sqfree}
  μ²(q)c_q(h)/φ(q)² = C₂·Π_{p|h,p>2}(p−1)/(p−2) (Euler factorization 1+c_p(h)/(p−1)²;
  numerically confirmed at h = 2, 4, 6, 30, 150, 63426, 138 to truncation accuracy). For
  FIXED W and slow R_m → ∞, {q | W, q > R_m} is eventually empty ⟹ σ_{R_m}−σ_W =
  Σ_{q ≤ R_m, q ∤ W} μ²(q)c_q(h)/φ(q)². Hölder (verified): |c_q(h)| = φ(d)μ²(s), d = (q,h),
  s = q/d. Factor q = ds (coprime, squarefree): μ²(q)|c_q|/φ(q)² = u(d)v(s). q ∤ W ⟺
  d ∤ W or s ∤ W. Swap Σ_Q inside using the BANKED incidence N_d ≤ 4m³(m/e(d)+1)
  (FABLE_B2_D2_AUDIT §1; re-anchored numerically at m = 11, q = 3/7/73/151):
    Σ_Q|σ_{R_m}−σ_W|(h_Q) ≤ [Σ_s v(s)]·Σ_{d∤W,d≤R_m}u(d)N_d + [Σ_{s∤W}v(s)]·Σ_{d≤R_m}u(d)N_d
    ≤ 4m⁴[V·Σ_{d∤W}u(d)/e(d) + C_Rom·Σ_{s∤W}v(s)] + 4m³·O(log R_m)·(V+V_W)
  with V = Σv < ∞, C_Rom = full Romanoff sum; Σ_{d≤R}u(d) ≤ Π_{2<p≤R}(1−1/p)^{−1} ≪ log R
  (elementary Mertens), so the residual is o(m⁴) for slow R_m. RESULT: averaged tail
  ≪ η(W)m⁴ + o_W(m⁴) with η(W) EXACTLY the displayed two-series sum — the m⁴/ord piece picks
  the u-series (d-side), the full-m⁴ Romanoff constant multiplies the v-tail (s-side).
  MECHANISM NUMERICS (m = 11, R = 1500, W along primorials 3 → 255255): T/m⁴ = 0.0419 →
  0.0056 monotone decreasing; (T/m⁴)/η_trunc(W) stable in [0.077, 0.097] — comfortably the
  ≪ shape. PROVED (constant absolute, absorbed in ≪).

(iv) (QF) SHAPE — FLAG (display-level, the audit's one substantive repair for U9(e)). What
  (iii) proves is SUFFICIENCY: η(W_ℓ)/c_ℓ² → 0 ⟹ the c_ℓ²-normalized averaged tail → 0
  (iterated limits m → ∞ then ℓ → ∞; the o_W(m⁴)/c_ℓ² dies per fixed ℓ — the U7 e_W/c_W²
  ratio discipline, respected). NECESSITY is not proved — it would need a matching LOWER
  bound on the averaged tail, which no window displays. The U9(e) "⟺" is an overclaim unless
  (QF) is DEFINED as this criterion. REPAIR OF RECORD: "(QF) ⟸ η(W_ℓ)/c_ℓ² → 0 — the
  explicit sufficient criterion of record" (and it remains the correct explicit shape to
  attack). Everything else in U9(e) stands as displayed.

## B4. THE ARCHIMEDEAN MISMATCH [U9(b), 75m window] — **PROVED, with the normalization
## PINNED: X = 2^d** (all counts exact; the /2 is right; no scalar deconditioning exists)

(i) SUPPORT — PROVED. ι_d image = ALL odd integers of the dyadic block (2^{d−1}, 2^d)
  (enumerated exactly at m = 10, d = 12): 2^m points, block length 2^{d−1}.

(ii) COUNTS — PROVED EXACTLY (40 random labels, m = 10, every one asserted):
  masked pairs per label = #{x: x_i = x_{i′} = 1, x_j = x_{j′} = 0} = 2^{m−4} (the exchange
  is a bit flip — stays in the cube; NO interval loss: four-bit census density 1/16 ✓);
  unrestricted interval pairs at shift h = #{n odd in block: n+h in block} = 2^m − |h|/2
  (the /2 is correct: odd integers have density 1/2 in the length-|h| lost end-segment);
  normalized overlap = 1 − |h|/2^{m+1} = 1 − 2|h|/2^d ⟹ α_X(h) = 1 − 2|h|/X REQUIRES
  X := 2^d = 4·2^m (≍ 2^m ✓ — the dyadic block endpoint, not the cube cardinality). With
  this pin every consistency check closes exactly: max|h_Q| = 2^m+2^{m−1}−6 = 3X/8 − 6 ⟹
  α ∈ (1/4, 1] with α_min = 1/4 + 12/X exactly (rational-arithmetic assert) — the window's
  "|h| < 3X/8, α ∈ (1/4,1]" is verbatim-consistent under X = 2^d and under NO other scale.

(iii) NON-CONSTANCY + CONSEQUENCE — PROVED. α over sampled labels at m = 10 spans
  [0.2549, 0.9971] (h ranges from O(1) to 3X/8−6; both ends realized by exchange labels —
  h ≈ 2^m: e.g. j = m alone drives α ≈ 1/2). Per-shift deconditioning ratio
  masked/unrestricted = 2^{m−4}/(2^m−|h|/2) = 1/(16α_X(h)) EXACTLY at count level (asserted
  per label). Hence: masked ββ = B_W(h)/16 vs unrestricted α_X(h)B_W(h) differ by an
  h-DEPENDENT factor ranging over (1,4) — any fixed scalar transfer is off by up to 4−o(1)
  on realized labels: scalar-only transfers DEAD; Lemmas E/E_W (h-dependent 1/(16α_X(h))
  bridge) are the correct forms. VERDICT: PROVED as displayed. SCOPE NOTE: B_W(h) itself
  (the W-local constant) is not re-derived here — the mismatch is purely archimedean/
  combinatorial and independent of it; the W-side constants are u5/u8-A audit territory.

## B5. THE COLLAR THEOREM [U9(f), 88m window] — mechanism **PROVED**; honest grading
## SHARPENED: α_ℓ → 0 is FORCED by the displayed trade (≤ 12/ℓ), not merely possible;
## classification: majorant-on-thin-mass, NOT a new grade category

(i) GAP CENSUS — PROVED. #{4-subsets of {1..m}, all three consecutive gaps > T} = C(m−3T,4)
  (stars-and-bars b_k = a_k−(k−1)T; enumerated exactly at (m,T) = (20,2), (20,3), (15,1),
  (25,4)). Collar density 1 − C(m−3⌈εm⌉,4)/C(m,4) → 1−(1−3ε)⁴ (m = 2000, ε = 0.05:
  0.47827 vs 0.47799 ✓). The α_ℓ = 1−(1−3ε_ℓ)⁴ display is correct.

(ii) COLLAR INCIDENCE — PROVED (two-line refinement of banked N_q). Fix which consecutive
  gap is small (≤ 3 ways), its value g ∈ ∆ (|∆| ways), the base exponent (≤ m): the glued
  pair contributes 2^e(±1±2^g); one remaining exponent free (≤ m), the last confined to one
  residue class mod e(q) by q | h_Q (B2_D2 §1 case analysis: ≤ m/e(q)+1, incl. the zero/
  non-⟨2⟩ no-solution cases) ⟹ ≪ |∆|m²(m/e(q)+1). Enumerated at m = 12, ∆ = {1,2},
  q = 3/7/73: counts 1044/420/12, all under bound with room. With |∆| ≤ εm, the B3-type
  two-series machinery gives collar sieve mass ≪ C(W)·ε·m⁴ — same split, one m traded for ε.

(iii) THE TRADE — PROVED (trivial arithmetic, asserted symbolically): ε_ℓ =
  min(1/12, c_ℓ²/(ℓC(W_ℓ))) ⟹ C(W_ℓ)ε_ℓ/c_ℓ² ≤ 1/ℓ → 0: normalized collar bound ≤ 1/ℓ.

(iv) HONEST GRADING — SHARPENED (the audit's second substantive finding). 1−(1−3ε)⁴ ≤ 12ε
  (exact: difference = 54ε²−108ε³+81ε⁴ ≥ 0 on [0,1/3]; asserted). Whenever c_ℓ² ≤ C(W_ℓ)
  — automatic in the regime of interest (c_ℓ ≤ 1 quantile floor, C(W_ℓ) ≥ 1 sieve constant)
  — ε_ℓ ≤ 1/ℓ, hence α_ℓ ≤ 12/ℓ → 0 NECESSARILY. The window's "α_ℓ MAY → 0" understates:
  under its own trade the closed cardinality-density CERTAINLY vanishes (rate ≤ 12/ℓ). So
  the theorem is: a per-ℓ closure of a thin-MASS family (ν-budget ε_ℓm⁴) whose positive
  cardinality density is incidental and vanishing. CLASSIFICATION: the standard
  majorant-on-thin-mass move — NOT a new grade category. NO conflict with the U6(b) walls:
  TM/Riesz bar cardinality/measure/L² deletion of the TWIST CORE on non-vanishing-density
  families; the collar deletes only its own family's sieve mass and touches no twist sector.
  Y2-boundary label: correct in spirit (it sits at the boundary the walls police), but the
  wall-name "Y2" has NO locatable definition in the vault (only U9's self-reference) —
  LOCATOR FLAG (cosmetic): record Y2's definition in the walls ledger or re-tag against the
  U6(b)/W16-TM taxonomy. Grade: PROVED per-ℓ; carry with the vanishing-density caveat
  attached AS PART OF THE STATEMENT.

## B6. SUMMARY OF VERDICTS
- B1 census: **PROVED** (formula + three types + primitive average 2E_j−E_{j−1}, E_0 =
  C(m,2)²; leading (1−α)⁴m⁴/4 exact; wall Ym⁵ PROVED — even the spine AVERAGE is critical).
- B2 dispersion identity + telescope: **PROVED** (kernel c_{2^r} evaluation; two-class
  pairing; telescope by two agreeing routes). Statement of record scoped: ⟸ is the proved
  reduction (census-frozen weights); the object = β-averaged paired-class prime-vs-model
  dispersion mod 2^r — BDH genre, Leung-frame consistent.
- B3 η(W): **PROVED/CITED** (u-series = Romanoff exactly; v-Euler product; η(primorial) → 0;
  two-series split re-derived from banked N_q; mechanism numerics clean). FLAG: (QF) "⟺"
  must read "⟸" (sufficiency proved; necessity undisplayed).
- B4 archimedean mismatch: **PROVED**, normalization pinned X = 2^d (only scale making
  α = 1−2|h|/X, "2^m − |h|/2 odd points", |h| < 3X/8, α ∈ (1/4,1] simultaneously exact);
  deconditioning 1/(16α_X(h)) exact at count level; scalar transfers dead.
- B5 collar: mechanism **PROVED**; sharpening α_ℓ ≤ 12/ℓ → 0 forced (window's "may" →
  "does"); classification majorant-on-thin-mass, no new grade category; Y2 locator flag.
Two display repairs total (B3 ⟺→⟸; B5 sharpened caveat), one normalization pin (B4
X = 2^d), one locator flag (Y2). No contamination found; no dial contact. Certificate:
93/93 asserts. Vault only.
