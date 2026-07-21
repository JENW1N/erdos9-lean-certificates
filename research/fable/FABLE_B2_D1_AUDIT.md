# FABLE_B2_D1_AUDIT — AUDIT T1 of BATCH-2: the D₁ CLOSURE VERIFIED end-to-end; **VERDICT: BANK** — Theorem D1-C: |D₁(d,W)| ≪_W m³ (this audit's re-derivation, rider-free), convergent-×10 pedigree carried at m³·polylog; sieve input CONFIRMED STANDARD (Ford Cor 2.6 sighted verbatim; Ding–Verwee JNT 289 (2026) L.3.2 sighted verbatim; fundamental-lemma self-derivation re-executed clean); Romanoff machinery re-derived ×3; numerics 14/14 pass; E1-contamination check CLEAN; dial UNMOVED

Date 2026-07-21. Auditor: fresh session, vault only, §94 discipline. Source of the
claim: FABLE_BATCH2_TRIAGE.md T1 (§120), audited against §117/CB-42's frontier object.
Grades: PROVED / CITED / CONDITIONAL / GAP / REFUTED.

---

## §0. THE OBJECT (per the audited P5 kernel, CB-42 — no drift)

m = d−2; coordinates a ∈ {1,…,m}; ι_d(x) = 2^{d−1}+1+Σ_{a∈supp(x)}2^a — a BIJECTION
onto the odd integers of [2^{d−1}+1, 2^d−1] (parity forced by a ≥ 1; X = 2^d,
2^{−m} = 4/X exactly). ν = (log ι)/2·1_prime, β_W = (W/φ(W))·1_{(ι,W)=1}, g = ν−β,
B_W := W/φ(W). Central layers K_m = {k : |k−m/2| ≤ L_m}, L_m = √(η₀ m log m), η₀ ≤ 0.17
(§105). Exchange census (CB-42, PROVED): one-exchange pairs x′ = x−e_c+e_a, Gram
multiplicity m−k−1, shift ι(x′)−ι(x) = 2^a−2^c:

  D₁(d,W) = 2^{−m} Σ_{k∈K_m} (m−k−1) Σ_{x∈V_k} Σ_{c∈supp(x), a∉supp(x)} g(x)·g(x−e_c+e_a).

(The exchange audit indexes the collar by the layer of y = x∪{a,b}, i.e. |k+2−m/2| ≤ L_m;
the ±2 offset in K_m is immaterial for any upper-bound audit — noted, no erratum.)

CLAIM UNDER AUDIT (T1): |D₁(d,W)| ≪_W m³·(log m)^{O(1)} = o_W(m⁴), for every fixed odd
squarefree W, surviving every c_ℓ^{−2} division.

---

## §1. THE SIEVE INPUT — CONFIRMED STANDARD, TWO INDEPENDENT SIGHTINGS + SELF-DERIVATION

**Target display:** #{p ≤ Y : p, p+2r both prime} ≪ (2r/φ(2r))·Y/log²Y, uniform in r.

**(1a) SIGHTING 1 — Ford, Sieve Methods Lecture Notes (Spring 2023), Thm 2.5 + Cor 2.6**
(ford126.web.illinois.edu/sieve2023.pdf, pp. 19–21; PDF pulled and text-extracted this
audit). Theorem 2.5 (prime k-tuples, Selberg sieve): admissible linear forms give
#{n ≤ x : a_in+b_i all prime} ≪_k Sx/log^k x ≪_k (x/log^k x)(Δ/φ(Δ))^k, "implied
constants may depend on k alone" — fully uniform in the forms. **Corollary 2.6, verbatim:
"#{p ⩽ x : p, p+2m both prime} ≪ (2m/φ(2m))·x/log²x"** with ρ(p) = 1 for p|2m, 2
otherwise, S ≍ Π_{p|2m}(1−1/p)^{−1} = 2m/φ(2m). This is the cited display EXACTLY, with
absolute constant. Grade of the input: **CITED (sighted, exact form)**.

**(1b) SIGHTING 2 — Ding–Verwee, "Short intervals for the Romanoff-type sumset", JNT 289
(2026) 114–131 (arXiv:2602.14368; PDF pulled, Lemma 3.2 extracted verbatim):**
"Lemma 3.2 (Selberg upper-bound sieve for prime pairs in short intervals). Let h ⩾ 2 and
Δ ∈ Z\{0}. Uniformly in real y: Σ_{y<m⩽y+h} 1_P(m)1_P(m+Δ) ≪ (h/log²h)·S₂(Δ) + 1 …
The implied constant is absolute" — citing Halberstam–Richert [12, Ch. 5]. Their Def. 3.1
is the standard S₂. Interval form ⟹ the [1,Y] form. Grade: **CITED (sighted, exact form)**.
The HR Ch. 5 (Thm 5.7 genre) attribution is confirmed via BOTH secondary sources; the
primary book was not itself sighted (paywalled) — pedigree redundancy makes this moot.

**(1c) S₂ ⇄ H/φ(H) EXACT BRIDGE (PROVED, this audit — two-sided, absolute):** for even H,
using 1−1/(p−1)² = p(p−2)/(p−1)² so that Π_{p>2}(1+1/(p(p−2))) = 1/C₂ EXACTLY:
  **C₂·H/φ(H) ≤ S₂(H) ≤ H/φ(H).**
(Upper: (p−1)/(p−2) = (p/(p−1))(1+1/(p(p−2))), telescoping the constant into 1/C₂.
Lower: p/(p−1) ≤ (p−1)/(p−2).) So the S₂-form and the (2r/φ(2r))-form are interchangeable
with absolute constants — also feeds T2's lower direction (out of scope here).

**(1d) SELF-DERIVATION FROM THE FUNDAMENTAL LEMMA (primary verification, re-executed):**
Sift A = {n(n+2r) : n ≤ Y} by primes p ≤ z. ρ(d) = #{n mod d : n(n+2r) ≡ 0}:
multiplicative (CRT); **ρ(2) = 1** (n+2r ≡ n mod 2 — one class; admissibility at 2 ✔);
**ρ(p) ≤ 2** for odd p (roots 0, −2r; = 1 iff p | r); ρ(p) < p always ⟹ admissible;
dimension κ = 2. |A_d| = ρ(d)Y/d + O(ρ(d)). Fundamental lemma (Selberg/beta-sieve form,
z = Y^{1/8}, s = 4, level D = z^s = Y^{1/2}): S(A,z) ≪ Y·V(z) + Σ_{d≤D}μ²(d)3^{ω(d)}|r_d|.
Remainder: |r_d| ≤ ρ(d) ≤ 2^{ω(d)} and Σ_{d≤D}μ²(d)6^{ω(d)} ≪ D log⁵D = Y^{1/2}log⁵Y
= o(Y/log²Y) — closes with a full power of room. (The windows' display Σ_{d≤D}2^{ω(d)}
≪ D log D is the |r_d| ≤ ρ(d) count alone — correct as stated and the right order; the
3^{ω}/λ²-spread bookkeeping only inflates polylog, harmless at D = Y^{1/2}. ✔)
Main term: V(z) = (1/2)Π_{2<p≤z,p∤r}(1−2/p)·Π_{2<p≤z,p|r}(1−1/p); Mertens (dim 2) gives
Π_{2<p≤z}(1−2/p) ≍ c/log²z; the p | r factors contribute Π(p−1)/(p−2) exactly, so
**V_H(z) ≍ S₂(H)/log²z ≍ (H/φ(H))/log²z** (via §1c), absolute constants. Uncounted primes
≤ z add ≤ 2z = o(Y/log²Y). Uniformity in r: ρ depends on r only through {p | 2r}; every
constant absolute. **Self-derivation: PROVED (modulo textbook fundamental lemma + Mertens,
both classical).** The one window's κ = 28/32 dimension bookkeeping was its own private
route; the standard κ = 2 route above is what the theorem needs.

---

## §2. THE PER-SHIFT MAJORANT — RE-DERIVED (PROVED)

Fix ordered (a,c), a ≠ c, h = 2^a−2^c, H = |h| (even, 4 ≤ H < 2^{m+1} < X, since
min(a,c) ≥ 1); T: x ↦ x−e_c+e_a on {c ∈ supp, a ∉ supp}; ι(Tx) = ι(x)+h. Majorize over
the whole odd window (domain restriction and layer collar only shrink a sum of
nonnegative terms):

  2^{−m}Σ_x |g(x)g(Tx)| ≤ (4/X)·Σ_{n odd ∈ I_d} |g̃(n)g̃(n+h)|,  g̃ = ν̃−β̃ on integers.

**Positivity split** |g̃g̃| ≤ ν̃ν̃ + ν̃β̃ + β̃ν̃ + β̃β̃ (ν̃, β̃ ≥ 0 pointwise ✔).
- **ν̃ν̃ (sieve term):** ≤ (4/X)(log X)²/4·#{prime pairs at shift h in I_d}. **Endpoint
  reindexing for h < 0** ✔: map p ↦ p+h ≥ 2^{d−1}+1−2^m > 0; either sign the count is
  ≤ #{p ≤ X : p, p+H prime} ≪ S₂(H)X/log²X (§1). Product: ≪ S₂(H) ≤ H/φ(H) — the log²
  factors cancel EXACTLY (no polylog loss; this is where the m³-tight variant comes from).
- **Cross terms ν̃β̃ + β̃ν̃:** ≤ 2·(4/X)·B_W·(log X/2)·π(X). **Chebyshev chain verified:**
  Π_{n<p≤2n}p | C(2n,n) ≤ 4ⁿ ⟹ ϑ(2n)−ϑ(n) ≤ 2n log2; strong induction (odd case via
  C(2k+1,k) ≤ 4^k) gives **ϑ(x) ≤ (4 log 2)x for all x ≥ 1** ✔; hence π(X) ≤ √X +
  ϑ(X)/log√X ≤ √X + (8 log2)X/log X. Cross total ≤ B_W(16 log2 + o(1)) = **O_W(1)** ✔.
- **Model–model:** ≤ (4/X)·B_W²·#{odd n ∈ I_d} = (4/X)B_W²(X/4) = **B_W² exactly** ✔.

**LEMMA M (per-shift majorant, PROVED):** 2^{−m}Σ|g·g∘T| ≤ C₀(1+B_W²)·(1 + H/φ(H)),
C₀ absolute. Reusable for ANY lacunary shift family (bank candidate, per T3). No prime
count anywhere is residue-conditioned; the (ι,W)=1 indicator is DISCARDED upward by
positivity before any prime count is taken.

---

## §3. THE ROMANOFF ORDER MACHINERY — RE-DERIVED (PROVED ×3)

**(3a) Order sum.** e(q) = ord_q(2). Claim: Σ_{q odd squarefree} μ²(q)/(φ(q)e(q)) < ∞.
M_K := Π_{j≤K}(2^j−1); q odd with e(q) ≤ K ⟹ q | 2^{e(q)}−1 | M_K; log M_K < K²log 2.
T(K) := Σ_{e(q)≤K} μ²(q)/φ(q) ≤ Σ_{q|M_K}μ²(q)/φ(q) = M_K/φ(M_K) ≤ e^γ loglog M_K +
2.50637/loglog M_K (Rosser–Schoenfeld Thm 15) ≪ log K. Partial summation:
Σ_q μ²(q)/(φ(q)e(q)) = Σ_K T(K)/(K(K+1)) ≪ Σ log K/K² **< ∞** ✔. (Same skeleton as
Ford's notes §2.2.4 — the classical Erdős route; independently confirms the windows'
4×-convergent elementary proof. Cited alternatives Erdős (14)/Chen–Sun not needed.)

**(3b) Mersenne average.** n/φ(n) = Σ_{q|n}μ²(q)/φ(q) (exact identity), and q odd |
2^t−1 ⟺ e(q) | t: Σ_{t≤M}(2^t−1)/φ(2^t−1) = Σ_q μ²(q)/φ(q)·#{t ≤ M : e(q)|t} ≤
M·Σ_q μ²(q)/(φ(q)e(q)) **≪ M** ✔ (q = 1 contributes M; constant C_R := 1+Σ_{q>1} < ∞).

**(3c) Shift identity + pair count.** a ≠ b ∈ {1..m}, u = min ≥ 1, t = |a−b|:
|2^b−2^a| = 2^u(2^t−1), φ(2^u(2^t−1)) = 2^{u−1}φ(2^t−1) ⟹ **H/φ(H) = 2(2^t−1)/φ(2^t−1)
EXACTLY** (u ≥ 1 forced by the a ≥ 1 parity convention ✔). Ordered pairs with |a−b| = t:
2(m−t). Hence Σ_{a≠b}|2^b−2^a|/φ(·) = **4Σ_{t=1}^{m−1}(m−t)(2^t−1)/φ(2^t−1) ≪ m²** ✔
(identity verified EXACTLY in rational arithmetic for every m = 14..20, §5).

---

## §4. ASSEMBLY + c_ℓ STABILITY (PROVED)

|D₁| ≤ max_k(m−k−1)·Σ_{(a,c) ordered} [2^{−m}Σ|g·g∘T|] ≤ m·Σ_{(a,c)} C₀(1+B_W²)(1+H/φ(H))
≤ C₀(1+B_W²)·m·[m² + 4Σ_t(m−t)(2^t−1)/φ(2^t−1)] ≤ **C_W·m³**, C_W = C₀(1+B_W²)(1+4C_R).
Dropping the collar/layer restriction is a valid majorization (nonnegative terms). The
weight enters ONCE (multiplicity m−k−1 ≤ m); the m² is the ordered (a,c) count — the
triage's "weight m × m² pairs = m³" ✔. **c_ℓ-division stability:** per fixed ℓ,
limsup_d |D₁(d,W_ℓ)|/m⁴ ≤ lim C_{W_ℓ}/m = 0 EXACTLY, so c_ℓ^{−2}·0 = 0 for every ℓ —
the inner limsup is 0, division by any fixed c_ℓ² is vacuous ✔. D₁'s contribution to the
CB-42 frontier display is identically zero; (EX) is now purely a D₂ statement.

**Rider audit of the proof: consumes NO F-NORM, NO F-DMR, NO F-JOINT.** The majorant
never uses 2^{−m}Σ|g|² ≪_W m, never touches DMR, and the statement is per-fixed-W
(nested consumption trivial by inner-limsup-zero). Strictly rider-lighter than the
frontier equivalence it feeds.

---

## §5. NUMERICS (b2_d1_check.py — exact D₁, actual primes, actual cube; 14/14 PASS)

Script: /private/tmp/claude-501/-Users-john-arc/b3ba2db7-c59e-4af1-861e-81f8e4888f7c/scratchpad/b2_d1_check.py
d = 16..22 (m = 14..20), W ∈ {3,15}, η₀ = 0.17, exact sieve of [2^{d−1},2^d], exact
K_m collar, exact rational check of §3c. Columns: E|g|²/m (F-NORM sanity), D₁/m³,
majorant M₁/m³ = m·Σ_{(a,c)}A(a,c)/m³ (A = per-shift absolute sum, no collar), max
per-shift ratio A/(1+H/φ(H)) (empirical C₀(1+B_W²)), identity §3c.

  d  m  W  |K_m| E|g|²/m      D₁    D₁/m³   M₁/m³  maxA/(1+H/φH)  id §3c
 16 14  3    5   0.2774    8.857  0.00323  0.5314        0.1949    True
 16 14 15    5   0.2508    3.883  0.00141  0.4427        0.1684    True
 17 15  3    6   0.2825   10.608  0.00314  0.5620        0.2031    True
 17 15 15    6   0.2575    3.694  0.00109  0.4761        0.1795    True
 18 16  3    5   0.2861   12.332  0.00301  0.5863        0.2109    True
 18 16 15    5   0.2628    4.390  0.00107  0.5041        0.1888    True
 19 17  3    6   0.2901   21.189  0.00431  0.6134        0.2184    True
 19 17 15    6   0.2681    9.120  0.00186  0.5348        0.1983    True
 20 18  3    5   0.2930   24.577  0.00421  0.6352        0.2249    True
 20 18 15    5   0.2722   10.715  0.00184  0.5603        0.2060    True
 21 19  3    6   0.2960   33.516  0.00489  0.6570        0.2308    True
 21 19 15    6   0.2763   14.793  0.00216  0.5851        0.2135    True
 22 20  3    7   0.2985   44.540  0.00557  0.6753        0.2360    True
 22 20 15    7   0.2798   21.657  0.00271  0.6063        0.2203    True

READINGS: (i) the ABSOLUTE majorant M₁ is genuinely Θ(m³)-scale with constant < 0.7 and
mild drift (log-window convergence) — the m³ mechanism is real and the constants sane;
(ii) actual D₁ sits at 0.001–0.006·m³ — two-plus orders INSIDE the majorant (sign
cancellation the proof doesn't even need); |D₁| ≤ M₁ at every point ✔; (iii) per-shift
bound holds with max ratio ≤ 0.24 ≤ 1 everywhere ✔; (iv) §3c identity EXACT (rational
arithmetic) at all seven m ✔; (v) E|g|²/m ≈ 0.28–0.30 bounded ✔ (F-NORM sanity only —
not consumed). No adverse trend anywhere.

---

## §6. RIDER COMPLIANCE + E1-CONTAMINATION CHECK

**DMR rider (no residue-conditioned prime counts): COMPLIANT** — §2: every prime count
in the proof (pair sieve, Chebyshev π(X)) is unconditioned; W-coprimality indicators are
discarded upward by positivity BEFORE any prime count. F-DMR never invoked. **X2 (W one
modulus): COMPLIANT** — W enters only as B_W = W/φ(W) and one discarded indicator; never
factored, never multiple moduli. **No L-functions** ✔.

**E1-contamination (T4's audit demand, D₁-relevant scope): CLEAN.** Grep of
FABLE_B1MJ_EXCHANGE_AUDIT.md: the audited chain carries the CORRECT trivial bounds —
"D₁ ≪ (m−k−1)·k(m−k)·E|g|² = O_W(m⁴)" and "D₂ ≪ C(k,2)C(m−k,2)E|g|² = O_W(m⁵) — the
core", "trivial CS cap on D₂ is ≍ m⁵/64". The erroneous "CS gives D₁+D₂ = O(m⁴)"
appears NOWHERE in FABLE_B1MJ_* / CB-35..42 / §117 — it was prompt-gloss only, exactly
as T4 concluded. Nothing banked consumed it.

---

## §7. VERDICT: **BANK**

**THEOREM D1-C (the D₁ closure; house style).** For every fixed odd squarefree W ≥ 1:
  |D₁(d,W)| ≤ C₀(1+B_W²)(1+4C_R)·m³   (m = d−2, C₀ absolute, C_R = Σ_q μ²(q)/(φ(q)e(q))),
hence D₁(d,W)/m⁴ → 0 as d → ∞ for each fixed W, and the nested display
lim_ℓ c_ℓ^{−2} limsup_d D₁(d,W_ℓ)/m⁴ = 0 holds for EVERY W-sequence and every (c_ℓ):
the inner limsup is exactly 0. The one-exchange (m-weighted) half of the exchange mass
of the (MJ)/(EX) frontier is CLOSED, unconditionally, rider-free.
**Grade: PROVED** (this audit's full re-derivation §§1–4, modulo classical textbook
inputs only: Selberg/fundamental-lemma dim-2 pair sieve [sighted twice: Ford Cor 2.6;
Ding–Verwee L.3.2], Mertens, Rosser–Schoenfeld Thm 15, Chebyshev — all elementary/
pre-L-function; numerically confirmed 14/14).

**Provenance discipline (weakest-variant-that-all-windows-prove):** the ×10-convergent
statement common to ALL ten windows is |D₁| ≪_W m⁴/log m (window 10's variant dominates;
nine windows prove ≤ m³(1+log m)^{16}); even the weakest variant already yields the
qualitative closure D₁/m⁴ → 0 per fixed W. The SHARP form ≪_W m³ (no polylog) is banked
on this audit's own derivation (the log² factors cancel exactly in §2) — carried at
audit grade, with the ×10 convergence as pedigree, not as load-bearing.

**Non-closures (unchanged):** (EX) itself remains **GAP** — this audit closes only the
D₁ half; the frontier display is now purely lim_ℓ c_ℓ^{−2} limsup_d D₂(d,W_ℓ)/m⁴ = 0.
T2 (D₂ ≪_W m⁴ + stopping point) and T5 (constant-matching) are OUTSIDE this audit's
scope. DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — **UNMOVED**. Vault only.

Sources sighted this audit:
- Ford, Sieve Methods Lecture Notes Spring 2023 — https://ford126.web.illinois.edu/sieve2023.pdf (Thm 2.5, Cor 2.6, §2.2.4)
- Ding–Verwee, JNT 289 (2026) 114–131 — https://arxiv.org/abs/2602.14368 (Def 3.1, Lemma 3.2, Lemmas 3.3–3.4)
- Halberstam–Richert, Sieve Methods, Ch. 5 — attribution via both above (primary not sighted)
