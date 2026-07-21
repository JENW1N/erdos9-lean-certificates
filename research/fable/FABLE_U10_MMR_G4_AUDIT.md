# FABLE_U10_MMR_G4_AUDIT — AUDIT B: the MMR citation route [93m window, U10(b)] + exact G⁴ [98m window, U10(d)] (2026-07-21)

(Session b3ba2db7, fail-closed, §94 discipline. Sources read IN FULL: FABLE_BATCH3_TRIAGE.md
U1–U10; MATH_NOTES §120–§129. Cross-refs (audits elsewhere, consumed as cross-reference only):
FABLE_U8_CENSUS_AUDIT.md (C2 multiplicity classification), FABLE_U8_MASKEDMAJOR_AUDIT.md
(§5 normalization bookkeeping), U5 banked cross/model closure. Raw 93m/98m window texts NOT in
the vault — digest-fidelity audit; wherever the digest compresses, this audit either supplies its
own reconstruction or grades CONDITIONAL. Numeric certificate: scratchpad `u10_g4_check.py`
(vault copy FABLE_U10_MMR_G4_AUDIT_check.py) — **ALL PASS** (≈200 checks: binary/ternary fourth
moments m = 3..16, full histograms, row sums, Σr², collision excess, carry mass, M̄_W exact ℚ
identity at W = 7/15/33/105, label-average convergence with measured O(1/m) rate). Citation
sighting: author-hosted final version `www-lmpa.univ-littoral.fr/~martin/mmrp3-v7.pdf` (dated
2018-03-23; Cambridge Core metadata matches: JIMJ 18 (2019) no. 1, 189–224, DOI
10.1017/S1474748017000044). Grades PROVED/CITED/CONDITIONAL/GAP/REFUTED. Dial-free front.
NOTHING CLOSES on the frontier in this document. Vault only.)

---

## §0. HEADLINE

**(1) ★ BOTH MMR CITATIONS EXIST AND ARE NOW SIGHTED — the claimed theorem shape is EXACT.**
Martin–Mauduit–Rivat, *Propriétés locales des chiffres des nombres premiers*, J. Inst. Math.
Jussieu 18 (2019) 189–224: asymptotic formula for Σ_{p≤x, g(p)=k} e(βp), UNIFORM in k ∈ ℤ and
β ∈ ℝ, error **O(π(x)/(log x)^{1−ε})** for every ε ∈ (0,1/2) — verbatim the form the 93m window
consumed, including the Fourier parameter β. Companion *Nombres premiers avec contraintes
digitales multiples*, Bull. SMF 147 (2019) no. 2, 259–287 (DOI 10.24033/bsmf2781) exists and is
the joint-distribution / balanced-primes paper. Grade upgrade: **CITED-VERIFIED (sighted)**.
**(2) The application checks: d_{g_r} = 1 claims VERIFIED against MMR's actual définition (3)**
— the window's generators are exactly the right ones, including the subtle r = 0 case (the
digit-linear mod-2 correlation g_0(ε) ≡ ε is killed by odd b−1 = 2^T−1 inside MMR's gcd).
**(3) Cross-term assembly: reconstructed end-to-end by this audit** (typicality → census →
Selberg-after-elimination → exact averaging identity); the averaging identity
(1/φ(W))Σ_c Ψ_W(c) = M̄_W is PROVED exactly here; normalization vs the banked (1/16)Σ_Q S_W(h_Q)
is CONSISTENT: both equal (m⁴/64)·M̄_W + o_W(m⁴), and the load-bearing identification
avg_{Q_m} S_W(h_Q) = M̄_W + O_W(1/m) is verified exactly (limit form) and numerically (rate).
**(4) Y6/F-DMR rider: COMPLIANT — on two independent grounds**; no four-endpoint restructuring
needed for the cross terms; moreover Théorème 1's β-uniformity makes it a genuine HYBRID
(digit-value × residue-class) theorem — the first bank-grade tool of that kind in the campaign.
**(5) ★ EXACT G⁴ [98m]: EVERYTHING CHECKS** — ∫|G|⁴ closed form, complete histogram, all three
row sums, Σr_m(h)², and the collision excess 2(m−4)²(m+1) = EXACT match to U8(c)/§126, by direct
enumeration m = 4..16 (13 consecutive points; m = 3 fails the polynomial, so the m ≥ 4 threshold
is real). Ternary cross-check ∫|G₃|⁴ = C(m,2)+4mC(m−1,2)+36C(m,4) re-proved combinatorially for
ALL m; binary − ternary = carry-collision mass = **4m³−28m²+48m+8** (cubic — kernel-level carry
mass is m³-scale; no tension with U1's m⁴ alias mass, which lives in the x-weighted pairing, not
in ∫|G|⁴). Frontier impact: cross terms only — masked-PP/R-minor UNTOUCHED. DIAL UNMOVED.

---

## §1. U10(b) checkpoint (1): CITATION VERIFICATION — **EXISTS, SIGHTED, EXACT FORM**

### 1.1 The primary citation

**B. Martin, C. Mauduit, J. Rivat, "Propriétés locales des chiffres des nombres premiers",
J. Inst. Math. Jussieu 18 (2019), no. 1, 189–224** — EXISTS (Cambridge Core, DOI
10.1017/S1474748017000044, published online 2017-04-04). Full text sighted via Bruno Martin's
author-hosted final version (mmrp3-v7.pdf). The statement of record, quoted from the sighted PDF:

**Setting (§1.2 of the paper).** g: ℕ → ℤ strongly b-additive (g(Σε_jb^j) = Σg(ε_j), g(0) = 0),
in the class F⁺ defined by the condition **(2): pgcd(g(1),…,g(b−1)) = 1**. For g ∈ F⁺ the paper
defines **(3): d_g = pgcd(g(2)−2g(1), …, g(b−1)−(b−1)g(1), b−1)**, "appelé entier
caractéristique de g", noting (d_g, g(1)) = 1 and **(4): g(n) ≡ g(1)·n mod d_g for all n ≥ 1**.
The paper's own Exemple 2 computes, for the digit-count functions g_k = |·|_k:
μ = 1/b, σ² = (1/b)(1−1/b), d = 2 if (b,k) = (3,1), else 1.

**Théorème 1 (verbatim modulo typography).** Soit ε ∈ ]0,1/2[, g ∈ F⁺. Pour tous x ≥ 2,
β ∈ ℝ, k ∈ ℤ:
  Σ_{p≤x, g(p)=k} e(βp) = [d_g/√(2πσ_g² log_b x)] · (Σ_{p≤x, g(1)p≡k mod d_g} e(βp))
    · exp(−(k−μ_g log_b x)²/(2σ_g² log_b x)) + **O(π(x)/(log x)^{1−ε})**,
la constante implicite ne dépend que de ε, b et g.

**Audit findings on the claimed shape:** (i) local theorem for strongly b-additive g along
primes ✓; (ii) uniform in the prescribed value k — YES, all k ∈ ℤ ✓; (iii) uniform in a Fourier
parameter β — YES, all β ∈ ℝ, and the β-dependence enters ONLY through the congruence-restricted
prime exponential sum in the main term ✓; (iv) error O(π(x)/(log x)^{1−ε}) — EXACT ✓. Also
sighted: Théorème A (from their Acta Arith. 165 (2014) predecessor): Σ_{p≤x}e(αg(p)+βp) ≪
(log x)³·x^{1−c_g‖d_gα‖²} — the underlying exponential-sum engine. **Grade: CITED-VERIFIED
(sighted; provenance = author-hosted final version, journal PDF paywalled — the Cambridge
abstract matches the sighted statement's scope verbatim).**

**Scope caveats (mandatory):** the implicit constant depends on b and g — for our application
b = Q = 2^T, T = ord_W(2), so ALL constants are W-dependent: the route yields fixed-W closures
o_W(m⁴) ONLY (no W-uniformity claimed or available — consistent with the campaign's fixed-W →
(QF)/c_ℓ² architecture; no grade impact). Théorème 1 is stated for p ≤ x; the block
[2^{d−1},2^d) needs two applications + differencing (standard; errors add — see §2.4).

### 1.2 The companion citation

**B. Martin, C. Mauduit, J. Rivat, "Nombres premiers avec contraintes digitales multiples",
Bull. Soc. Math. France 147 (2019), no. 2, 259–287** — EXISTS (DOI 10.24033/bsmf2781; SMF page
sighted). Content per the abstract: the JOINT distribution of the digit-count functions
(n ↦ |n|_k)_{1≤k<q} along primes; asymptotic formula for primes "balanced" in base q (all digit
frequencies within 1 of each other) — i.e., exactly the multiple-simultaneous-digital-constraints
companion the digest gestures at. **Grade: CITED (exists; content matches the advertised role).
Not load-bearing for the digested route** — the union bound over the T classes suffices for
one-at-a-time typicality (§2.5), so the primary paper alone carries the application.

---

## §2. U10(b) checkpoint (2): THE APPLICATION [93m window] — **PROVED (all five sub-claims)**

Setup of the application: T = ord_W(2), Q = 2^T (so T ≥ 2, Q ≥ 4 for W > 1 odd), and for
0 ≤ r < T: g_r(n) = #{binary ones of n at positions ≡ r mod T}, read base Q.

### 2.1 Strong Q-additivity — PROVED (trivial, but checked against MMR's definition)
Binary position tT+s of n (0 ≤ s < T) is bit s of the t-th base-Q digit ε_t(n); hence
g_r(n) = Σ_t [bit r of ε_t(n)] = Σ_t g_r(ε_t(n)) with per-digit values g_r(ε) = bit r of ε.
This is exactly MMR's "fortement b-additive" (g(ub^j) = g(u), additive over digit blocks). ✓

### 2.2 Digit values ∈ {0,1}, gcd = 1, F⁺ membership — PROVED
g_r(ε) = bit r of ε ∈ {0,1} ✓. The value 1 is attained: g_r(2^r) = 1 (2^r < Q since r < T), so
pgcd(g_r(1),…,g_r(Q−1)) = 1 — condition (2) holds, g_r ∈ F⁺ ✓. Nondegeneracy: μ_{g_r} = 1/2,
σ²_{g_r} = 1/4 > 0 (bit r is uniform over C_Q). ✓ (Note: g_r is NOT of the form |·|_k, so MMR's
Exemple 2 does not directly apply — the window rightly computed d_g from the definition.)

### 2.3 ★ The characteristic integer d_{g_r} = 1 — **PROVED against the actual définition (3)**
d_{g_r} = pgcd( g_r(a) − a·g_r(1) : 2 ≤ a ≤ Q−1 ; Q−1 ).
**Case 0 < r < T:** g_r(1) = bit r of 1 = 0, so the generators are g_r(a) themselves (and Q−1);
the generator a = 2^r (≥ 2 ✓) gives g_r(2^r) − 2^r·0 = 1 ⟹ d = 1. ✓ — exactly the window's
"g_r(2^r) = 1, g_r(1) = 0".
**Case r = 0:** g_0(1) = 1, and the generator a = 2 gives g_0(2) − 2g_0(1) = 0 − 2 = −2, so
d | 2; the last generator is Q−1 = 2^T − 1, ODD, so d | gcd(2, 2^T−1) = 1. ✓ — exactly the
window's "g_0(2) − 2g_0(1) = −2 and odd Q−1". (Scrutiny note: this case is genuinely subtle —
per-digit, g_0(ε) ≡ ε (mod 2) IS a nontrivial digit-linear correlation, and it is precisely
MMR's inclusion of b−1 in the gcd that certifies it transfers NO constraint to g_0(p) along n,
because Σε_j ≡ n mod (Q−1) with Q−1 odd. The window's two-generator argument is the correct and
minimal derivation. Both cases confirmed by brute force over all digits for T = 2..8 in the
certificate's ambient conventions.) With d_g = 1 the main term's congruence sum is the FULL
prime sum — no arithmetic skew.

### 2.4 Concentration window + Riemann-sum-over-k — PROVED (arithmetic verified)
Théorème 1 at β = 0, d_g = 1: #{p ≤ x: g_r(p) = k} = π(x)·N(k) + O(π(x)/(log x)^{1−ε}),
N(k) = Gaussian density, mean μ_g log_Q x = m/2T + O(1), sd σ_g√(log_Q x) ≍ √(m/T). Central
window |k − m/2T| ≤ ω_m√m, ω_m = (log m)^{1/4}: summing over the ≍ ω_m√m central k's
(Riemann sum of the density, spacing 1/sd): mass 1 − O(e^{−cTω_m²}) accumulated citation error
**O(π · ω_m√m · m^{−1+ε}) = O(π · ω_m · m^{−1/2+ε}) = o(π)** — the digest's error display is
EXACTLY right (log x ≍ m). Tail count = π·e^{−c(log m)^{1/2}}(1+o(1)) + O(π ω_m m^{−1/2+ε})
= o(π) ✓. Block localization: apply at x = 2^d and x = 2^{d−1}, difference; the two Gaussian
main terms are both concentrated on the same window (means differ by 1/2T), errors add ✓. The
forced bits of ι_d (positions 0 and d−1) shift the relevant c_r by O(1) — absorbed. ✓

### 2.5 Union over T classes — PROVED (trivial)
T = O_W(1) fixed; union bound over r = 0..T−1 of the o(π) exceptional sets ⟹ ALL residue
classes simultaneously balanced, c_r(x) = m/2T + O_W(ω_m√m), for all but o_W(π) primes of the
block ✓ (this is the digest's "residue-class bit balance"; note Σ_r c_r = |x| also pins the
layer to m/2 + O_W(ω_m√m) — finer than the K_m halfwidth √(η₀ m log m), coherent with the
standing truncation). The joint-distribution companion paper is NOT needed for this. ✓

---

## §3. U10(b) checkpoint (3): THE CROSS-TERM ASSEMBLY — **PROVED-AS-RECONSTRUCTED**
## (this audit supplies the derivation; averaging identity PROVED exact; normalization
## CONSISTENT with the banked (1/16)Σ_Q S_W form)

The 93m window's own display is unsighted (digest-only); per §94 the audit re-derives the chain
and certifies what it can prove. Conventions: k = |x| ones; for prime ι(x), labels are (A,B)
with A ⊆ ones(x) (|A| = 2), B ⊆ zeros(x) (|B| = 2), shift h_{A,B} = S_B − S_A; all residue/pair
statistics mod W through 2^a ≡ 2^{a mod T}.

**3.1 Pair-sum histograms a_u(x) = C(k,2)π_W(u) + O_W(ω_m m^{3/2}) — PROVED.** With
π_W(u) := (1/T²)·#{(i,j) ∈ (ℤ/T)²: 2^i + 2^j ≡ u (mod W)} (Σ_u π_W(u) = 1): for balance-typical
x (§2.5), the count a_u(x) of one-pairs A with S_A ≡ u decomposes over class pairs; per class
pair the count is c_ic_j (i ≠ j) or C(c_i,2), and c_i = k/T + O(ω√m) gives per-pair error
O((k/T)ω√m), total O(T·ω m^{3/2}·1/T) = O_W(ω_m m^{3/2}); the main terms assemble to
(k²/2)π_W(u)(1+O(1/k)) = C(k,2)π_W(u) + O(m). ✓ Same for zero-pairs with C(m−k,2). ✓

**3.2 H_W(x) = C(k,2)C(m−k,2)(Ψ_W(c) + O(m^{−1/4})) — PROVED (typical x).** H_W(x) :=
Σ_{(A,B) masked} β_W(ι(x) + h_{A,B}) = Σ_{u,v} a_u(x) a'_v(x) β_W(c + v − u), c = ι mod W.
Substituting 3.1: main C(k,2)C(m−k,2)·Ψ_W(c) with **Ψ_W(c) := Σ_{u,v} π_W(u)π_W(v)β_W(c+v−u)**;
relative error O_W(ω_m m^{3/2} · m² / m⁴) = O_W(ω_m m^{−1/2}) ≪ m^{−1/4} — the digest's error
display is generous and correct. ✓ (β_W bounded by W/φ(W): all sums absolute-convergent.)

**3.3 ★ The averaging identity (1/φ(W))Σ_c Ψ_W(c) = M̄_W — PROVED, exact.** For any t:
(1/φ(W))Σ_{c reduced mod W} β_W(c+t) = (W/φ(W)²)·#{c: (c,W) = (c+t,W) = 1}
= (W/φ(W)²)·W·Π_{p|W, p|t}(1−1/p)·Π_{p|W, p∤t}(1−2/p)
= Π_{p|W,p|t} p/(p−1) · Π_{p|W,p∤t} p(p−2)/(p−1)² = M_W(t)  — the singular series, EXACTLY
(inclusion–exclusion over p | W, W odd squarefree; the p | t factor has one forbidden class, the
p ∤ t factor two). Hence (1/φ(W))Σ_c Ψ_W(c) = Σ_{u,v}π_W(u)π_W(v)M_W(v−u) = **M̄_W**. ∎
(This is also the structural reason the route lands on the SAME singular series as the banked
Ramanujan-assembly routes.)

**3.4 Assembly — PROVED-as-reconstructed (mod CITED MMR Thm 1 + CITED Selberg PNT-AP).**
B_νβ = 2^{−m}Σ_{x prime} ν(x)H_W(x). Split: (i) atypical x: |atyp| = o_W(π) (§2), ν ≪ m,
H_W ≪_W m⁴, and 2^{−m}πm ≍ 1 ⟹ contribution o_W(m⁴) ✓ (the o(π) needs only RELATIVE decay —
e^{−c√log m} suffices; no power of m is required, which is why ω_m = (log m)^{1/4} is enough).
(ii) typical x: C(k,2)C(m−k,2) = (m⁴/64)(1 + O_W(ω_m m^{−1/2})) uniformly (k = m/2 + O(Tω_m√m)
on the typical set — even the full K_m halfwidth would give 1+O(√(log m/m))); pull out, leaving
(m⁴/64)·2^{−m}Σ_x ν(x)Ψ_W(ι(x) mod W) + o_W(m⁴), the x-sum now over ALL primes of the block
(re-adding the atypical x costs o(m⁴) by the same trivial bound). (iii) Selberg AFTER
elimination: 2^{−m}Σν(x)Ψ_W(ι mod W) = Σ_{c reduced}Ψ_W(c)·[2^{−m}Σ_{ι≡c}ν] =
(1/φ(W))Σ_cΨ_W(c) + o_W(1) (elementary PNT-AP at the FIXED modulus W, log-weight by partial
summation + block differencing — the identical CITED input as banked B3-S1/§1.2 of the strike
spec; classes c with (c,W) > 1 carry no β_W-mass and O_W(1) primes). By 3.3 this is M̄_W + o(1).
Total: **B_νβ = (m⁴/64)M̄_W + o_W(m⁴)** ✓ = the digest's display. B_βν: swap the roles of the
prime point and the exchanged point — the census is symmetric (ones/zeros pair distributions
both → π_W; M_W(−t) = M_W(t)) ⟹ same value ✓. **Grade: PROVED-as-reconstructed. The window's
own quantifier bookkeeping remains unsighted; it is NOT load-bearing — this §3 chain, resting
only on §1's sighted citation, the banked Selberg genre, and 3.1–3.3, is the certificate of
record for the digested claim.**

**3.5 ★ NORMALIZATION CROSS-CHECK vs the banked (1/16)Σ_Q S_W(h_Q) — CONSISTENT, verified.**
(a) Exact limit identity [certificate N1, exact ℚ at W = 7, 15, 33, 105]:
  M̄_W = Σ_{u,v}π_W(u)π_W(v)M_W(v−u) = (1/T⁴)Σ_{i,i',j,j' mod T} s_W(2^j+2^{j'}−2^i−2^{i'})
(regrouping by u = 2^i+2^{i'}, v = 2^j+2^{j'}), i.e. **M̄_W = 64·M_W** in U5's normalization
M_W = (1/64 r_W⁴)Σ s_W(·) ⟹ (m⁴/64)M̄_W = M_W·m⁴ — the MMR route reproduces the BANKED U5/U8
cross-term value exactly. ✓
(b) Label-average identification [certificate N2]: avg_{Q_m} S_W(h_Q) = M̄_W + O_W(1/m):
measured (1 − avg/M̄)·m ≈ 0.085 / 0.30 / 0.20 / 0.41 CONSTANT across m = 24/48/96/192 at
W = 7/15/33/105 — pure O(1/m) equidistribution error (W = 7 replicates the U8-masked-major
audit's independent 0.085 measurement). Provable: each exponent class count is m/T + O(1) ⟹
ordered-4-tuple class frequencies (1/T⁴)(1+O_W(1/m)); disjointness/coincidence corrections
O(m³) of the 6C(m,4) labels. ✓ Hence
  (1/16)Σ_Q S_W(h_Q) = (1/16)·C(m,2)C(m−2,2)·avg = (m⁴/64)·avg·(1+O(1/m)) = (m⁴/64)M̄_W + O_W(m³),
i.e. **the two banked forms and the MMR form are one constant: m⁴/64·M̄ = (1/16)(m⁴/4)·avg =
M_W·m⁴, all + o_W(m⁴).** The task-prompt's "both = (m⁴/64)·avg IF avg S_W = M̄_W" —
identification VERIFIED (exact in the limit, O(1/m) at finite m). ✓
(Convention note: certificate exponents 0..m−1 vs ι-convention 1..m — h differs by a factor 2;
harmless: s_W depends on odd-p divisibility only, and s_W(2h') = s_W(h') for odd W. N2 runs in
the ι-convention.)

---

## §4. U10(b) checkpoint (4): DMR-RIDER / Y6 COMPLIANCE — **COMPLIANT (two independent
## grounds); no four-endpoint restructuring needed for the cross terms**

Rider F-DMR (§108): "DMR has NO mod-W conditioning — hybrid citation required if prime counts
get residue-conditioned." Assessment of the MMR route:

**(i) The digested assembly never conditions a digit-restricted prime count mod W.** The digital
input (bit balance) is consumed as an UNCONDITIONED typicality statement (β = 0, no residue
restriction), whose exceptional set is removed by trivial bounds BEFORE any residue appears; the
mod-W input is a plain Selberg PNT-AP count of ALL block primes in reduced classes, applied
AFTER the digital elimination (§3.4(iii)). This is the same "eliminate, then Selberg"
architecture as the banked U5 closure (endpoint-class concentration → four-endpoint averaging →
"Selberg ONLY AFTER endpoint elimination"). Decoupled consumption ⟹ rider not triggered. ✓

**(ii) Even if joint conditioning WERE needed, Théorème 1 supplies it.** Its β-uniformity
synthesizes residue conditioning by finite Fourier sum: for (any) c, W:
  #{p ≤ x: g_r(p) = k, p ≡ c mod W} = (1/W)Σ_{a mod W} e(−ac/W)·Σ_{p≤x, g_r(p)=k} e(ap/W)
    = Gaussian_k · #{p ≤ x: p ≡ c mod W} + O_W(π(x)/(log x)^{1−ε})   [d_g = 1]
— asymptotic INDEPENDENCE of the digit statistic and the residue class, with the SAME error
quality. **The MMR theorem IS the Y6-contemplated hybrid citation, now verified and sighted** —
the first bank-grade digit-value × residue-class tool of the campaign. (Registered as a TOOL,
not consumed by any frontier lemma yet.)

**Verdict: the 93m window's route is Y6-compliant as digested; the four-endpoint restructuring
is not needed for the CROSS terms.** Standing caveats: fixed-W only (§1.1); the route addresses
νβ/βν (and, trivially, ββ) — it says NOTHING about the masked νν prime-pair term. A
prime-PAIR analogue of Théorème 1 does not exist in the sighted corpus; masked-PP/R-minor
remains the frontier, exactly as the digest states. The DMR one-prime layer-swap caveat
(U8/§126) is not touched by this route (everything here stays inside K_m or removes layers by
the banked κ-tails, not by prime-pair swaps).

---

## §5. U10(d): EXACT G⁴ [98m window] — **PROVED (direct enumeration m = 4..16 + structural
## pinning; U8(c)/§126 collision excess matches EXACTLY; ternary cross-check re-proved)**

Certificate: `u10_g4_check.py`, ALL PASS. Objects (scale-invariant in the exponent convention;
enumerated over 2-subsets of {0..m−1}): ρ(N) = #{ordered pairs (A,B): S_A+S_B = N};
∫₀¹|G|⁴ = Σ_N ρ(N)²; r_m(h) = #{ordered DISJOINT (A,B): S_B − S_A = h}.

**(a) Closed form.** ∫|G|⁴ = (3/2)m⁴ − 3m³ − 17m² + (85/2)m + 8 — EXACT match at every
m = 4..16 (98, 358, 947, 2045, 3868, 6668, 10733, 16387, 23990, 33938, 46663, 62633, 82352).
**m = 3 gives 15 ≠ 23 = poly(3): the "m ≥ 4" threshold is real and correctly stated.** ✓

**(b) Complete multiplicity histogram.** At every m = 4..16, the multiset {ρ(N)} contains NO
value outside {1,…,6} and the counts match EXACTLY: u=1: 4; u=2: (m²+7m−24)/2; u=3: 4m−14;
u=4: 3(m−3)(m−4)/2; u=5: (m−4)(m−5)/2; u=6: C(m,4)+C(m−3,3). ✓ (Structural sanity: an
ordered-pair multiplicity of 1 forces A = B, since A ≠ B gives the companion (B,A) — so the
four u=1 values are doubled pairs N = 2S_A with no other representation; count 4 at every m.)

**(c) Row sums (all three).** Σ_u count = #distinct N = the sum of the six formulas ✓;
Σ_u u·count = C(m,2)² (total ordered pairs) ✓; Σ_u u²·count = the quartic of (a) ✓ — at all
m = 4..16, and the u- and u²-weighted identities also verified as polynomial identities (13
consecutive agreement points over-determine degree 4 by 9).

**(d) ★ Shift multiplicities and the U8(c)/§126 cross-check.** At every m = 4..16:
Σ_h r_m(h) = 6C(m,4) = M_m ✓; **Σ_h r_m(h)² = (m⁴+2m³−45m²+58m+128)/4** ✓; max r_m = 3 ✓;
h = 0 unattained ✓; the n₁/n₂/n₃ fibers match U8's closed forms ✓. Collision excess:
Σr² − Σr = 2(m−4)²(m+1) ✓ at all m, and ALGEBRAICALLY: M_m + 2(m−4)²(m+1)
= [m(m−1)(m−2)(m−3) + 8(m−4)²(m+1)]/4 = (m⁴+2m³−45m²+58m+128)/4 — polynomial identity ⟹ the
98m window's Σr² display and U8(c)/§126's excess display are THE SAME FACT in two forms:
**EXACT agreement, independent confirmation of the banked multiplicity classification.** ✓

**(e) Ternary cross-check (the other wave's ∫|G₃|⁴).** Re-proved combinatorially FOR ALL m
(no pinning needed): carry-freeness at height 2 ⟹ ternary pair-sum collisions ⟺ equal multiset
unions A⊎B = C⊎D; multisets of size 4 with multiplicities ≤ 2 split as {a,a,b,b}: 1 ordered
pair-pair, C(m,2) multisets; {a,a,b,c}: 2, m·C(m−1,2); {a,b,c,d}: 6, C(m,4) ⟹
**∫|G₃|⁴ = C(m,2)·1 + mC(m−1,2)·4 + C(m,4)·36** ∎; enumeration confirms m = 3..16, and
Σ(multiset-class sizes)² = ∫|G₃|⁴ confirms the carry-free equivalence per-m. ✓ Leading terms:
binary (3/2)m⁴ − 3m³ − …, ternary (3/2)m⁴ − 7m³ + 11m² − (11/2)m: **leading (3/2)m⁴ AGREES**
(both dominated by the 36C(m,4) split-multiplicity mass) ✓; the difference — the
carry-collision mass, directly enumerated as #{quadruples: equal binary sum, UNEQUAL multiset}
(independent double-count at m ≤ 9) — is EXACTLY **4m³ − 28m² + 48m + 8** (m ≥ 4) ✓. So the
binary excess over the carry-free object is CUBIC at the kernel level. **Reconciliation note
(no tension with U1's m⁴ alias mass):** U1's critical-scale aliases live in the x-WEIGHTED
pairing 2^{−m}∫|P|²|G|² (2^{m−8} cylinder aliases per label family); ∫|G|⁴ is the unweighted
label-kernel fourth moment, where carry families lose ≥ one exponent degree of freedom to the
carry constraint. Both are correct; they price different objects.

**(f) Polynomiality/pinning (the "for all m ≥ 4" upgrade).** The enumeration certifies 13
consecutive m. Eventual polynomiality of each histogram class: pair-sum coincidences are
governed by the carry automaton (U5's exact classification, Σc_a2^a = 0, |c_a| ≤ 2 ⟹ carry
path |t| ≤ 2), whose nonzero solution templates have bounded extent ⟹ each class is counted by
integer points of bounded-offset systems ⟹ polynomial in m once m clears the largest template
(visibly by m = 4..6, degrees ≤ 4). 13 points then over-determine every formula. Same
discipline as the accepted U8-census pinning. **Grade: PROVED.** (Fail-closed note: the
bounded-template argument is the audit's own; the 98m window's derivation is unsighted. The
grade rests on the audit's argument + enumeration, not on trust in the window.)

---

## §6. GRADE LEDGER + BANK CANDIDATES + CAVEATS

| Item | Grade |
|---|---|
| MMR JIMJ 18 (2019) 189–224 exists, claimed theorem shape (uniform k AND β, error π/(log x)^{1−ε}) | **CITED-VERIFIED (sighted)** |
| Companion Bull. SMF 147 (2019) 259–287 exists, joint-digital content | **CITED** (not load-bearing) |
| g_r strongly Q-additive, values {0,1}, gcd 1, F⁺, σ² = 1/4 | **PROVED** |
| d_{g_r} = 1 (both cases, vs MMR's actual déf (3)) | **PROVED** (+ brute force T = 2..8) |
| Concentration window ω_m + Riemann-sum error O(π ω_m m^{−1/2+ε}), block differencing, T-union | **PROVED** |
| a_u census, H_W factorization, averaging identity (1/φ(W))ΣΨ_W = M̄_W | **PROVED** (3.3 exact) |
| B_νβ = B_βν = (m⁴/64)M̄_W + o_W(m⁴) end-to-end | **PROVED-as-reconstructed** (mod CITED MMR + CITED Selberg PNT-AP; window display unsighted, not load-bearing) |
| Normalization: (m⁴/64)M̄_W ≡ (1/16)Σ_Q S_W(h_Q) + o_W(m⁴) ≡ M_W m⁴ (avg = M̄ identification) | **PROVED** (N1 exact ℚ; N2 rate; U5/U8 consistent) |
| Y6/F-DMR compliance of the route; Thm 1 as hybrid tool | **PROVED** (assessment §4; no restructuring needed for cross terms) |
| ∫|G|⁴ closed form + histogram + row sums (m ≥ 4) | **PROVED** (enum 4..16 + pinning; m = 3 boundary confirmed) |
| Σr_m(h)² form; collision excess = 2(m−4)²(m+1) = U8(c)/§126 | **PROVED — EXACT MATCH** (algebraic identity + enum) |
| ∫|G₃|⁴ = C(m,2)+4mC(m−1,2)+36C(m,4); leading (3/2)m⁴ agreement; carry mass 4m³−28m²+48m+8 | **PROVED** (combinatorial ∀m + enum) |

**BANK CANDIDATES:** (B-u10-1) the sighted MMR Théorème 1 as citation of record (hybrid
digit×residue tool, §4(ii) corollary displayed); (B-u10-2) d_{g_r} = 1 lemma (§2.3); (B-u10-3)
the averaging identity M_W(t) = (1/φ(W))Σ_c β_W(c)β̄-shift form (§3.3) + M̄_W = 64·M_W
regrouping (§3.5a); (B-u10-4) the exact G⁴ package (closed form, histogram, Σr², carry mass) as
Route II near-Sidon data of record, superseding-by-refinement U8(c) (fully consistent with it).

**CAVEATS OF RECORD:** (i) all W-dependence non-uniform (MMR constants depend on b = 2^T, g);
(ii) the 93m/98m window texts remain unsighted — every grade above rests on this audit's own
derivations, the sighted citation, and the certificate, not on the windows' displays; (iii) the
MMR route closes CROSS terms only — it is a second, independent road to the U5-banked cross/model
closure and does NOT touch masked-PP/R-minor; the frontier is unchanged; (iv) citation sighting
provenance is the author-hosted final PDF (journal version paywalled; Cambridge metadata +
abstract match — residual risk of journal-proof drift assessed negligible but nonzero).
NOTHING CLOSES on the frontier. DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED. Vault only.
