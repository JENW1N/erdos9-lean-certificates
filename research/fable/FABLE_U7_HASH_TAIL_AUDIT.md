# FABLE_U7_HASH_TAIL_AUDIT — AUDIT H: the finite-hash repair (U7a) VERIFIED with one display note + one slogan correction; the averaged Romanoff-tail Theorem 8.2 (U7b) **PROVED FROM BANKED INPUTS — the (M)/RT gap CLOSES**; dial UNMOVED

(2026-07-21, session b3ba2db7. Auditor: Fable 5, fail-closed, §94 discipline. Sources read
IN FULL: FABLE_BATCH3_TRIAGE.md (U1–U7; U7 = subject), MATH_NOTES §120–§125;
FABLE_B2_D1_AUDIT.md, FABLE_B2_D2_AUDIT.md (banked inputs consumed here),
FABLE_B3_LIFT_AUDIT.md (lift machinery, hash↔lift question), FABLE_B3_CARRY_AUDIT.md
(lane hygiene). Window manuscripts (94m4 / 76m18) NOT in vault — every claim re-derived
from scratch; window-internal equation numbers ((26), (39), (8.6)) unverifiable as labels,
the natural statements certified. Lanes not duplicated: u5 (cross/model), u6 (walls/HBP),
batch3-lift (U2). Numeric certificate: scratchpad `u7_hash_check.py`, vault copy
`FABLE_U7_HASH_TAIL_AUDIT_check.py` — 29 named checks ALL PASS, exit 0. Setup of record:
m = d−2, free exponents a ∈ {1..m}, ι_d(x) = 2^{d−1}+1+Σx_a2^a, g = ν−β_W;
Q_m = ordered disjoint 2-set pairs, |Q_m| = C(m,2)C(m−2,2) ≍ m⁴/4, h_Q even ≠ 0 (BD2 §2);
φ₂(q) = Π_{p|q}(p−2), c(q) = μ²(q)/φ₂(q), e(q) = ord_q(2). Grades PROVED / CITED /
CONDITIONAL / GAP / REFUTED. Vault only.)

---

## §0. HEADLINE

**(a) FINITE-HASH (U7a): the carry-separating theorem is CORRECT and now PROVED at audit
grade** — exact 3^{−r} suppression of every alias (the "affine subspace" worry resolves to
size exactly 1: c_j is an invertible SCALAR of F₃ acting coordinatewise); the averaged
identity verified EXHAUSTIVELY over all label vectors at four (m,r); alias-mass bound,
deterministic-ρ pigeonhole, O_W(m³·polylog) error for g, and the corollary of record
(the classical scalar exchange integral carries total weight 1/Q_r ≍ m^{−2} in the
corrected average — sub-critical) all check. One display note (U7-E1: the digest's
O_W(Nm³) must carry T1's polylog), one slogan correction (§1.7: the hash is NOT a
truncation/quotient of the lift — the literal 3-adic truncation is a DEGENERATE hash;
the correct statement is sharper and recorded). The window's regular-phase closure
display (measure 1−O(m^{−1+4η})) is CONDITIONAL-on-transcript; its per-slice
localization skeleton is PROVED here by verbatim transfer of banked B3-L3/L4.
**(b) ROMANOFF TAIL (U7b): Theorem 8.2's chain verifies COMPLETELY from banked inputs**
(BD2-1 incidence + BD2 §3(i)(ii) partial sums/order sum, the latter = the window's
Lemma 8.1 verbatim), with the large-prime split and Mertens step re-derived exactly.
**Theorem RT banks as PROVED. The (M)/RT gap — the fixed-W-to-∞ singular-series passage
on the Q_m-average — is now UNCONDITIONAL**, one-sided, before c_ℓ² division. The
U6-era "termwise summation insufficient" objection is reconciled: it was aimed at a
uniform-in-h chain, which is genuinely impossible (witness supplied); 8.2 never uses
uniformity where it fails. Frontier (masked-PP ≅ HEC) UNCHANGED. Dial UNMOVED.

---

## §1. U7(a) — THE TERNARY FINITE-HASH REPAIR

Setup. r ∈ ℕ, V_r = F₃^r, ω = e(1/3). Labels ρ = (ρ_1,…,ρ_m) ∈ V_r^m. Hash of a field
point: h_ρ(x) = Σ_a x_a ρ_a ∈ V_r; of a 2-set: T^ρ_A = Σ_{a∈A}ρ_a.
P̂_ρ(θ,t) = Σ_x f(x) e(J₂(x)θ) ω^{t·h_ρ(x)}, Ĝ_ρ(θ,t) = Σ_{|A|=2} e(S_Aθ) ω^{t·T^ρ_A},
  **J_{r,ρ}(f) := 3^{−r} Σ_{t∈V_r} 2^{−m} ∫₀¹ |P̂_ρ|²|Ĝ_ρ|² dθ.**
Expanding and using character orthogonality on V_r (3^{−r}Σ_t ω^{t·v} = 1_{v=0}):
  J_{r,ρ}(f) = 2^{−m} Σ f(x)f̄(y) over quadruples (x,A;y,B) with Σc_a2^a = 0 AND
  Σc_aρ_a = 0 in V_r, c = x−y+1_A−1_B ∈ [−2,2]^m.
(Certified: the t-loop and the joint (ω, hash)-dictionary Plancherel computation agree to
7e−15 at m = 8, r = 4.)

### 1.1 Suppression lemma — PROVED (the prompt's "CAREFUL" resolved)
c ≠ 0 ⟹ pick j with c_j ≠ 0. Since |c_j| ≤ 2 < 3, c_j mod 3 ∈ {1,2} — an INVERTIBLE
scalar of F₃, acting coordinatewise on V_r. For fixed {ρ_i}_{i≠j}, the constraint reads
c_jρ_j = −Σ_{i≠j}c_iρ_i; ρ_j ↦ c_jρ_j is a bijection of V_r, so the solution set in the
ρ_j-coordinate is an affine subspace of dimension exactly 0 — EXACTLY ONE ρ_j, not 3^{r−1},
not a positive-dimensional slice. Hence over the full label space the solution set is a
subgroup-coset of index 3^r: **P_ρ(hash keeps c) = 3^{−r} = 1/Q_r exactly.** The height
bound |c_a| ≤ 2 is load-bearing twice: c ≠ 0 ⟹ c ≢ 0 mod 3, and c_j invertible.
Certified: all 98 kernel vectors at m = 6 give exactly 3^{r(m−1)} solutions (r = 1
exhaustive; r = 2 sampled); 500 random single-coordinate trials give |solution set| = 1.
Kernel counts cross-check the carry audit: 98 (m = 6), 576 (m = 8).

### 1.2 The averaged identity ("(26)") — PROVED, verified exhaustively
  **E_ρ J_{r,ρ}(f) = D₂(f) + (m−2)·D₁form(f) + C(m,2)·2^{−m}Σ|f|²
    + 3^{−r} · 2^{−m} Σ_{aliases} f(x)f̄(y),**
where the intended three sectors are EXACTLY the lift census (B3-L2; c ≡ 0 survives every
hash) and the alias sum runs over the c ≠ 0 solutions of Σc_a2^a = 0. Verified
EXHAUSTIVELY over ALL label vectors ρ ∈ (V_r)^m at (m,r) = (4,1), (4,2), (5,1), (6,1)
on random complex fields: |E_ρJ − RHS| ≤ 1.1e−13.

### 1.3 Alias-mass bound — PROVED
|alias sum(f)| ≤ A(|f|) := Σ_{aliases}|f(x)||f(y)| ≤ Σ_{ALL Σc2^a=0 quadruples}|f||f|
= ∫₀¹|P_{|f|}|²|G|²dθ ≤ sup|G|²·∫|P_{|f|}|² = **C(m,2)²·Σ|f|²** (all Fourier weights of
|P_{|f|}|², |G|² nonnegative, so the full scalar integral dominates the alias sub-sum;
sup|G| = G(0) = C(m,2); Parseval). Certified per-ρ at m = 8, 10: |J−liftRHS| ≤ 2^{−m}A(|f|)
(e.g. m = 10, r = 5: leakage 1.0e−4 vs normalized alias mass 729 — the 1/243 suppression
plus sign cancellation, visible).

### 1.4 Deterministic ρ by pigeonhole — PROVED
The absolute leakage ℓ(ρ) := 2^{−m}Σ_{aliases surviving ρ}|f(x)||f(y)| has
E_ρ ℓ = 3^{−r}·2^{−m}A(|f|) (each alias kept w.p. exactly 3^{−r}); Markov ⟹ some
deterministic ρ* has ℓ(ρ*) ≤ 3^{−r}C(m,2)²·2^{−m}Σ|f|², and |J_{r,ρ*} − census| ≤ ℓ(ρ*).

### 1.5 Application to g, and the digest's error term — PROVED with display note U7-E1
r_m = ⌈2log₃m⌉ ⟹ Q_{r_m} = 3^{r_m} ∈ [m², 3m²). Banked 2^{−m}Σ|g|² ≪_W m (B3-L audit §4:
Chebyshev + Σβ²). Leakage ≤ m^{−2}·C(m,2)²·O_W(m) ≪_W m³. Diagonal ≪_W m³. One-exchange
(m−2)·D₁form(g) ≪_W m³(log m)^{O(1)} by T1 via B3-L-REC (weight-agnostic). Hence
  **J_{r_m,ρ*}(g) = D₂(g) + O_W(m³(log m)^{O(1)}).**
**U7-E1 (display note):** the digest's "O_W(Nm³)" omits T1's polylog riding on the D₁
sector; content unaffected (only o(m⁴) is consumed downstream). Same normalization
remark as usual: digest's J = 2^m × this audit's J.

### 1.6 Corollary of record (zero-character slice) — PROVED, precise form
The t = 0 term of the average is ρ-INDEPENDENT (ω^0 = 1) and equals
3^{−r}·[2^{−m}∫₀¹|P_f|²|G|²dθ] — the ENTIRE classical scalar exchange integral at weight
exactly 1/Q_r. For f = g: 2^{−m}∫|P_g|²|G|² ≤ C(m,2)²·2^{−m}Σ|g|² ≪_W m⁵, so the slice is
≪_W m⁵/Q_{r_m} ≍ m³ — sub-critical. **Precise reading (important):** this does NOT say the
scalar integral is small (it carries the critical-scale alias mass — U1; refined
accounting ≥ 25/16 × intended per U7a); it says its total WEIGHT inside the corrected
object is 1/Q_m ≍ m^{−2}. Consequently any Boolean m⁴ main term inside J_{r,ρ} is carried
ONLY by the t ≠ 0 position-dependent ternary digit characters — the digest's statement,
verified. (Numerically: the C(m,2)²Σ|g|²-type bound checked at m = 8, 10.)

### 1.7 Hash ↔ lift: the exact relationship — PROVED; digest slogan CORRECTED
The digest glosses the hash as "the lift TRUNCATED to r coordinates of the 3-adic phase."
Three exact statements replace the slogan:
1. **The literal truncation is a DEGENERATE hash.** Restricting the lift's φ-average to
   φ = u/3^r (u ∈ ℤ/3^r) gives the cyclic hash with labels σ_a = 3^a mod 3^r: the standard
   basis for a < r and **σ_a = 0 for all a ≥ r** (3^a ≡ 0 mod 3^r). Aliases supported on
   indices ≥ r survive unsuppressed — the truncated lift does NOT have the 3^{−r}
   suppression property. The hash is NOT a quotient of the lift identity.
2. **The full-rank basis hash IS the lift.** At r = m with ρ_a = e_a, the hash constraint
   forces c_a ≡ 0 mod 3 for every a, hence c = 0 (height ≤ 2) — the SAME surviving census
   as the lift's ℤ-constraint Σc_a3^a = 0 (kernel-freeness B3-L1), so the r = m basis-label
   hash identity coincides with the lift identity term-by-term, with ZERO leakage. Two
   mechanisms (coordinatewise mod 3 vs 3-adic top-index), one census.
3. **The generic-label hash is the new object.** For r < m it ranges over ALL rank-r
   F₃-linear quotients of the digit code, trading the lift's exactness for dimension
   O(log m), with leakage exactly 3^{−r} × alias mass, recovered by pigeonhole. The lift
   is the full-rank member of the marker family; the hash is its cheap generic compression.

### 1.8 Hybrid moments and the regular-phase display — split grade
**t-averaged fourth moment ("(39)"), PROVED as the natural statement:** for EVERY ρ and
every r, 3^{−r}Σ_t ∫₀¹|F̂_ρ(θ,t)|⁴dθ = ∫₀¹|F|⁴dθ = **2m²−m exactly**: a binary 4-term
match 2^a+2^b = 2^c+2^d forces multiset equality {a,b} = {c,d} (top-bit argument in four
variables — re-derived; the EIGHT-variable analogue is exactly what fails in U1), and on
such tuples the hash constraint is automatic. Certified numerically: 120.000000 (m = 8,
r = 4), 190.000000 (m = 10, r = 5), random ρ.
**Per-slice localization — PROVED by transfer:** at fixed t, F̂_ρ(θ,t) = Σ_a ω_a e(2^aθ)
with |ω_a| = 1, so banked B3-L3 applies VERBATIM (unimodular twists): per-slice tail
meas{|F̂| > u} ≤ 4e^{−u²/4m}; per-slice Parseval ∫|P̂|²dθ = Σ|f|² and ∫|Ĝ|²dθ = C(m,2)
(distinct J₂/S_A frequencies). Hence B3-L4's localization runs on every t-slice with
identical constants: 1−o(1) of every slice closes, and the corrected average localizes to
the joint large-value sets — the **Hybrid Exceptional Concentration Lemma is the exact
t-analogue of LIFT-HARD** (fifth equivalent packaging, as triaged): **GAP, frontier
unchanged.** The window's SPECIFIC regular-phase display (measure 1−O(m^{−1+4η}),
contribution o(Nm⁴)) consumes its κ/η-regular-profile machinery; the manuscript is not in
vault, so that exponent is **CONDITIONAL-on-transcript** (architecture consistent with
U5's banked κ-layer/averaged-mask kit; no contradiction found).

---

## §2. U7(b) — THE AVERAGED ROMANOFF TAIL (Theorem 8.2): PROVED FROM BANKED INPUTS

Definitions of record. σ(H) = Π_{p|H,p>2}(p−1)/(p−2); S₂(H) = 2C₂σ(H) (h_Q are even ≠ 0,
BD2 §2); C_{2,z} = Π_{2<p≤z}(1−(p−1)^{−2}) ↓ C₂; σ_z, S_{2,z} = 2C_{2,z}σ_z the ≤ z
truncations. Model identification (checked algebraically): for W = Π_{2<p≤z}p,
2M_W(h) = S_{2,z}(h) with M_W(h) = Π_{p|W,p|h}p/(p−1)·Π_{p|W,p∤h}p(p−2)/(p−1)² — the
U3(a) forms. For the audited chain's W(M) = rad Π_{r≤R}(2^r−1): {p|W} ⊇ {odd p ≤ R+1}
(e(p) | p−1), and every step below only shrinks when the local set grows, so the proof
covers that convention a fortiori.

**Theorem RT.** lim_{z→∞} limsup_{m→∞} (1/|Q_m|) Σ_{Q∈Q_m} (S₂(h_Q) − S_{2,z}(h_Q))₊ = 0.

**Step 1 (majorant; the C_{2,z} sign check).** C₂ = C_{2,z}·Π_{p>z}(1−(p−1)^{−2}) ≤ C_{2,z}
(each omitted factor < 1) — certified monotone in exact rationals. Hence
S₂ − S_{2,z} = 2C₂σ − 2C_{2,z}σ_z ≤ 2C₂(σ − σ_z), and by the exact multiplicative
expansion σ(h) = Σ_{q|h̄, odd sqfree} c(q) (BD2 §3 repair; h̄ = odd part):
  **(S₂ − S_{2,z})₊(h) ≤ 2C₂ Σ_{q|h̄, P⁺(q)>z} c(q)** (RHS ≥ 0, so the ₊ costs nothing).
The digest's "C₂Σ" is the same bound in the σ-normalization; factor-2 convention only.

**Step 2 (swap).** Averaging over Q_m and swapping the finite sums:
(1/H_m)Σ_Q Σ_{q|h̄_Q, P⁺(q)>z} c(q) = Σ_{q odd sqfree, P⁺(q)>z} c(q)·N_q/H_m, with
N_q = #{Q : q | h_Q} and every q ≤ |h_Q| < 2^{m+2} (h_Q ≠ 0). Split at P⁺(q) ≶ m².

**Step 3 (smooth part z < P⁺(q) ≤ m² — the incidence regime).** Banked **BD2-1**:
N_q ≤ 4m³(m/e(q)+1) for ALL odd q; H_m ≥ m⁴/8 (m ≥ 12) ⟹ N_q/H_m ≤ 32(1/e(q) + 1/m).
Two pieces:
(a) 32·Σ_{q:P⁺(q)>z} c(q)/e(q) → 0 as z → ∞ by DOMINATED CONVERGENCE against the banked
convergent sum **Σ_q μ²(q)/(φ₂(q)e(q)) < ∞ (BD2 §3(ii) — this IS the window's Lemma 8.1,
already in the vault)**. Both factorization routes verified: the BD2 route
1/φ₂(q) = Σ_{s|q}μ²(s)g(s)/φ(q/s), g(s) = Π_{p|s}1/((p−1)(p−2)), with e(q/s) | e(q); and
the window's (8.6)-style identity **c(q) = (μ²(q)/φ(q))·Σ_{d|q}c(d)** — re-derived
(at a prime: (1/(p−1))(1+1/(p−2)) = 1/(p−2) ✓; multiplicative) and certified in exact
rationals (200 random q), with the same q = de, ord_{de}(2) ≥ ord_e(2) splitting giving
Σc(q)/e(q) ≤ [Σ_d μ²(d)/(φ(d)φ₂(d))]·[Σ_e μ²(e)/(φ(e)e(e))] = O(1)·Romanoff(T1(iii)) < ∞.
The digest's "c(q) = μ²(q)Π1/(p−2)" and the window's (8.6) are the SAME function — no
discrepancy.
(b) 32·(1/m)·Σ_{P⁺(q)≤m²} c(q) ≤ (32/m)·Π_{2<p≤m²}(1+1/(p−2)) ≪ (log m)/m → 0 for every
fixed z. **Load-bearing subtlety (why the m²-cut exists):** the SIZE-unrestricted smooth
sum is the finite Euler product ≍ log m (log of it ≤ Σ_{p≤m²}1/(p−2) = loglog(m²)+O(1),
Mertens second theorem, CITED-elementary; ratio (1+1/(p−2))/(1−1/p)^{−1} = 1+1/p(p−2)
convergent — certified); whereas the size-restricted-only sum Σ_{q≤2^{m+2}}c(q) ≍ m
(BD2 §3(i) sharp), which the 1/m does NOT beat. The smooth/rough split is exactly what
makes the "+1" half of the incidence bound affordable. Without it the chain FAILS — this
is the honest content of the split, and the audit confirms the window put the cut in the
right place.

**Step 4 (rough part P⁺(q) > m² — the termwise-uniform regime; the large-prime split).**
For every single h = h_Q (0 ≠ |h| < 2^{m+2}), by the exact smooth/rough factorization of
the divisor sum (unique q = q_smooth·q_rough; certified in exact rationals):
  Σ_{q|h̄, P⁺(q)>m²} c(q) = σ_{≤m²}(h̄)·(Π_{p|h, p>m²}(1+1/(p−2)) − 1).
First factor ≤ Π_{2<p≤m²}(1+1/(p−2)) ≪ log m (Mertens, as above). Second factor:
#{p | h : p > m²} ≤ log|h|/log(m²) ≤ (m+2)log2/(2log m) = O(m/log m); each term
1/(p−2) ≤ 1/(m²−2) ⟹ Σ_{p|h,p>m²}1/(p−2) = O(1/(m log m)) ⟹ Π−1 ≤ e^Σ−1 ≤ 2Σ =
O(1/(m log m)) (m large). Product: **≪ log m · 1/(m log m) = 1/m, UNIFORMLY in h** — the
digest's display verbatim. Average over Q_m: O(1/m) → 0 for every z. Here — and ONLY
here — is a uniform-in-h bound used, and here it genuinely holds.

**Assembly.** (1/H_m)Σ_Q(S₂ − S_{2,z})₊(h_Q) ≤ 2C₂[32·tail_z + O((log m)/m) + O(1/m)],
tail_z := Σ_{q:P⁺(q)>z}c(q)/e(q). Hence limsup_m ≤ 64C₂·tail_z → 0 as z → ∞. **∎ PROVED.**

**Verdict and scope.** Inputs consumed: BD2-1 (PROVED, banked), BD2 §3(i)+(ii) (PROVED,
banked; (ii) inherits T1(iii) Romanoff — the four-elementary-proofs pedigree), Mertens
2nd (CITED, standard-elementary), plus the steps re-derived above. **Theorem RT banks as
PROVED-from-banked-inputs. The (M)/RT gap closes:** the fixed-W-to-∞ singular-series
passage on the Q_m-average is UNCONDITIONAL — one-sided (positive part), which is the
direction the upper-asymptotic assembly consumes (sieve upper bounds arrive with S₂;
the model subtracts S_{2,z}). What RT does NOT touch: the c_ℓ² division ((QF) stays a
hypothesis exactly as flagged — RT is proved BEFORE that division); Lemma R/masked-PP
(no prime input anywhere in RT — it is pure singular-series bookkeeping); any
pointwise-in-h claim.

**Reconciliation with the U6-era objection ("Lemma M / termwise summation insufficient",
73m window).** The objection was aimed at a CRUDER chain — bounding (S₂ − S_{2,z})₊
uniformly in h, or summing the divisor majorant over all q without the order weight —
and against THAT chain it is CORRECT and remains so: witness h* = Π_{z<p≤y}p with
θ(y) ≤ (m+2)log2 (so |h*| < 2^{m+2}, y ≍ 0.69m) gives Σ_{q|h*,P⁺>z}c(q) =
Π_{z<p≤y}(1+1/(p−2)) − 1 ≍ log m/log z → ∞ with m for every fixed z; and Σ_q c(q)
unweighted diverges (Π_p(1+1/(p−2)) = ∞). Theorem 8.2 EVADES both prongs by design:
the average over Q_m is taken FIRST (incidence swap), so the divergent h-sup is never
consulted; the order weight 1/e(q) supplied by BD2-1 makes the smooth sum convergent
(Romanoff); and uniformity in h is invoked only in the > m² regime where it holds with
room (O(1/m)). The objection and the repair match prong-for-prong; no conflict remains.

---

## §3. NUMERIC CERTIFICATE (u7_hash_check.py — 29 named checks, ALL PASS)
Highlights: kernel counts 98/576 (m = 6/8) match the carry audit; suppression exactly
3^{r(m−1)} for ALL 98 kernel vectors (r = 1 exhaustive, r = 2 sampled); one-solution
claim 500/500; **averaged identity exact over ALL label vectors** at (m,r) = (4,1),
(4,2), (5,1), (6,1), error ≤ 1.1e−13; t-loop = joint-dict Plancherel to 7e−15 (m = 8,
r = 4); per-ρ leakage within alias mass at m = 8 (r = 4, Q_r = 81 ≥ 64) and m = 10
(r = 5, Q_r = 243 ≥ 100, leakage 1e−4 vs mass 729); hybrid fourth moment exactly 120/190
(m = 8/10); (8.6) identity, σ-expansion, smooth/rough factorization all exact in
rationals; C_{2,z} monotone; |Q_12| = 2970 with every h_Q even ≠ 0; incidence spot
checks pass; z-decay of the tail average at m = 12: 0.187 (z = 3) → 0.052 (10) →
0.0042 (50) → 0.00054 (200) → 0.00003 (1000) — illustrative only (m fixed), the proof
is §2.

## §4. GRADES + BANK LIST (recommend)
- **B3-H1** suppression lemma (P_ρ = 3^{−r} exact; scalar-invertibility mechanism) — PROVED.
- **B3-H2** averaged hash identity (lift census + 3^{−r} × signed alias mass) — PROVED.
- **B3-H3** alias-mass bound ≤ C(m,2)²Σ|f|² (nonneg-Fourier domination) — PROVED.
- **B3-H4** deterministic-label pigeonhole; J_{r_m,ρ*}(g) = D₂(g) + O_W(m³(log m)^{O(1)})
  — PROVED (**U7-E1**: digest's O_W(Nm³) display omits the polylog; cosmetic).
- **B3-H5** corollary: zero-character slice = 1/Q_r × classical scalar integral,
  ≪_W m³ at r = r_m; Boolean main term lives only in t ≠ 0 characters — PROVED
  (precise reading recorded: a WEIGHT statement, not smallness of the scalar object).
- **B3-H6** hybrid fourth moment = 2m²−m for every ρ, r — PROVED.
- **B3-H7** per-slice localization transfer (B3-L3/L4 verbatim on every t-slice; HEC =
  exact t-analogue of LIFT-HARD) — PROVED; window's regular-phase exponent display —
  CONDITIONAL-on-transcript.
- **B3-H8** hash↔lift exact relationship (§1.7: truncation = degenerate hash; full-rank
  basis hash = lift; generic hash = rank-r quotient family) — PROVED; digest slogan
  corrected.
- **B3-RT** (= Theorem 8.2; closes (M)): averaged Romanoff tail, statement and proof of
  §2 — **PROVED from banked inputs** (BD2-1, BD2 §3(i)(ii)/T1(iii), Mertens CITED).
- HEC ≅ masked-PP: **GAP** — the frontier, unchanged in identity, now with the (M) rider
  discharged. (QF): unchanged (hypothesis). Literal-bulk closed by this audit: 0.

Certificate: `/private/tmp/claude-501/-Users-john-arc/b3ba2db7-c59e-4af1-861e-81f8e4888f7c/scratchpad/u7_hash_check.py`
(vault copy `FABLE_U7_HASH_TAIL_AUDIT_check.py`). Dial: b* = 30/13 at σ = 7/10,
c* = 2/15 — UNMOVED. Vault only.
