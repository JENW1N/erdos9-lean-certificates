# FABLE_B3_STRIKE_SPEC — AUDIT U3 (surrogate results) + THE LIFT-HARD STRIKE SPEC (2026-07-21)

(Session b3ba2db7, max effort, fail-closed, §94 discipline. Sources read IN FULL:
FABLE_BATCH3_TRIAGE.md (U1–U4), MATH_NOTES §117/§120/§121 (+§122 for U4 coherence),
sibling audits FABLE_B3_CARRY_AUDIT.md (U1: refutation VERIFIED, contamination CLEAN)
and FABLE_B3_LIFT_AUDIT.md (U2: lift BANKED as B3-L1..L4, B3-L-REC; display erratum
B3-L-E1: the localization threshold is **|F̃|² > mr**, tail 4e^{−r/4} — this spec uses
the BANKED parsing throughout). Conventions of record: bits a = 1..m, m = d−2,
ι_d(x) = 2^{d−1}+1+Σx_a2^a, J₂ = Σx_a2^a, J₃ = Σx_a3^a, ν = (log ι)/2·1_prime,
β_W = (W/φ(W))1_{(ι,W)=1}, g = ν−β, Y = 2^{d−1}, L = log 2Y ≍ m,
P̃_f(θ,φ) = Σf(x)e(J₂θ+J₃φ), G̃ = Σ_{|A|=2}e(S_Aθ+T_Aφ), F̃ = Σ_ae(2^aθ+3^aφ).
Numeric certificate: scratchpad `b3_u3_check.py` — **16/16 PASS** (γ_W DFT to 7e−15;
Ramanujan assembly EXACT in ℚ at W = 15/105/1155; primorial divisibility R = 10/20/30;
moment bounds; 6^m wall m = 5,6; C_ε identity to 0; φ-averaged Gelfond to 3e−17; 2D
peaks) + `b3_u3_amp.py` (finite-scale d = 22 matching: g-amplitudes ≤ 0.0013 vs model
amplitudes up to 0.5; non-squarefree q = 4, 9 both vanish). Vault copies
FABLE_B3_STRIKE_SPEC_check.py / _amp.py. Grades PROVED/CITED/CONDITIONAL/GAP/REFUTED.
Dial-free front. Vault only.)

---

## §0. HEADLINE

**U3(a) fixed-W major-arc matching: VERIFIED — PROVED** (model side + assembly exact;
prime side PROVED modulo the CITED Selberg-elementary PNT-AP input). **The PRIMORIAL
CANCELLATION is stated and banked below as B3-S1** — the constant-matching theorem of
record. **U3(b) Vaughan spine: citation CONFIRMED in exact form; endpoint exponent
arithmetic PROVED; model ≪ q PROVED by re-derivation; the final m⁴L⁻⁴ assembly is
CONDITIONAL-on-window-display** (not reconstructible from the digest; the naive
assemblies provably fail — flag B3-S-F1, surrogate-side only, does not gate the
frontier). **U3(d) moments: PROVED** with the merge-termination step supplied (the
digest's argument is correct once completed). **★ The STRIKE SPEC (§4): LIFT-HARD is
REDUCED (proved here) to a single clean object EJ — the g-energy on the F̃-large set —
with two independent attack lanes** (A: Riesz-majorant → weighted exchange dispersion;
B: φ-averaged Mauduit–Rivat digital technology, powered by a NEW exact display
∫₀¹|Gelfond product|²dφ = 2^{−λ} proved in this audit). Honest class:
NEW-THEOREM-IN-GENRE; both lanes bottom out at prime-pair dispersion over sparse
exponential shift families — the lift localizes and exactifies but does NOT evade the
EXW wall. NOTHING CLOSES in this document. DIAL UNMOVED.

---

## §1. U3(a): FIXED-W MAJOR-ARC MATCHING — VERIFIED (PROVED / CITED as itemized)

### 1.1 The model Fourier coefficient γ_W(q) = μ(q)/(2φ(q)) — PROVED (two derivations)

Object: h(n) := 1_{n odd}·(W/φ(W))·1_{(n,W)=1} on ℤ/2W (W odd squarefree). Claim: its
primitive-fraction expansion is h(n) = Σ_{q|2W}Σ_{(b,q)=1}γ_W(q)e(nb/q) with
γ_W(q) = μ(q)/(2φ(q)), and no other frequencies occur (periodicity mod 2W).

**Derivation 1 (Möbius + primitive-fraction collection).** 1_{(n,W)=1} =
Σ_{e|W}μ(e)e^{−1}Σ_{j mod e}e(jn/e); collecting the primitive fraction b/q (q|W) gives
coefficient Σ_{q|e|W}μ(e)/e = (μ(q)/q)Π_{p|W,p∤q}(1−1/p) = μ(q)φ(W)/(Wφ(q)); times
W/φ(W): **μ(q)/φ(q)**. Then 1_{n odd} = ½(1−e(n/2)) splits each q-term into the q-part
(coefficient halved: μ(q)/2φ(q)) and a 2q-part with coefficient −½μ(q)/φ(q) =
+½μ(2q)/φ(2q) (μ(2q) = −μ(q), φ(2q) = φ(q) for odd q). Both cases: μ(q')/(2φ(q')),
q'|2W. ∎

**Derivation 2 (unit-fiber counting, the digest's route).** γ_W(q) = (2W)^{−1}Σ_{n mod 2W}
h(n)e(−nb/q) = (W/φ(W))·(2W)^{−1}·[#units mod 2W in each unit class mod q]·c-sum
= (W/φ(W))·(2W)^{−1}·μ(q)·φ(2W)/φ(q) = μ(q)/(2φ(q)) (φ(2W) = φ(W); the q-component
sum over units is the Ramanujan sum μ(q) at (b,q) = 1). ∎ — Numerics: full DFT at
W = 15, 105, every q|2W and every primitive b: worst error 7.4e−15; the integer
formula checked EXACTLY in ℚ. **PROVED.**

**Convention note (no erratum).** μ(q)/(2φ(q)) is the ALL-n coefficient. On the odd
fiber (which is where the cube lives: ι odd always), the effective amplitude of the
model at an odd q|W is E_{n odd}[β·e(nb/q)] = μ(q)/φ(q) — the factor 2 returns because
the odd fiber has density ½. Both sides of the matching live on the same odd fiber, so
the matching statement is convention-independent. Finite-scale table (d = 22, W = 105):
ν-amplitude vs μ(q)/φ(q): q = 3: −0.4999/−0.5; q = 15: +0.1252/+0.125; q = 105:
−0.0221/−0.0208; q = 2: −0.9997/−1 (the odd-fiber sign); q = 4, 9 (non-squarefree):
|amp| ≤ 3e−4 both sides.

### 1.2 Prime amplitude matching — PROVED modulo CITED (Selberg-elementary PNT-AP)

For fixed q, primes equidistribute over the φ(q) reduced classes: with the ν-weight
(log ι)/2 and the cube = odd integers of the block [2^{d−1}, 2^d], partial summation +
block differencing give 2^{−m}Σ_xν(x)e(ι(x)b/q) = μ(q)/φ(q) + o_q(1) for odd
squarefree q; = o_q(1) for non-squarefree q (amplitude Σ_{(r,q)=1}e(rb/q)/φ(q) =
μ(q)/φ(q) = 0); even q folds via ι odd. CITATION (elementary, no zeros needed): PNT in
APs by Selberg's elementary method (Selberg 1949–50; also H. N. Shapiro 1950s), fixed
modulus — exactly the "Selberg-elementary" tag of the digest. **Matching: the ν- and
β-amplitudes agree at EVERY q|2W (and both main terms vanish at every non-squarefree
q). PROVED (mod CITED input).**

### 1.3 Overlap kernel J_R(u) = (1−|u|)₊ + O(1/R) — PROVED

Discrete exact form: #{n : n, n+h ∈ block of length N} = (N−|h|)₊, i.e. density
(1−|u|)₊ at u = h/N — the triangle, EXACT (elementary count; this is the ρ_I(h) of the
digest's correlation constants). The O(1/R) enters only in the arc-localized version
(Fourier inversion of the interval against arcs of width ~R/N: Fejér-kernel truncation,
standard). **PROVED** (elementary; no window-specific content to certify beyond this).

### 1.4 The Ramanujan assembly Σ_{q|2W}μ²(q)c_q(h)/φ(q)² = 2M_W(h) — PROVED, exact

2W squarefree ⟹ the sum factors: Π_{p|2W}(1+c_p(h)/(p−1)²) with c_p(h) = p−1 (p|h),
−1 (p∤h): factor p/(p−1) resp. p(p−2)/(p−1)². The leading 2 is EXACTLY the p = 2
factor, valid because **every occurring shift h is even** (difference of odd ι's); for
odd h the p = 2 factor is 2(2−2)/1 = 0 — the assembly correctly reports that odd
shifts cannot occur. So Σ = 2·Π_{p|W,p|h}p/(p−1)·Π_{p|W,p∤h}p(p−2)/(p−1)² = 2M_W(h).
Verified EXACTLY in ℚ at W = 15, 105, 1155, twelve even and five odd shifts. Combined
with 1.1–1.3: all four constants [νν-major]/[νβ]/[βν]/[ββ] = ρ_I(h)·M_W(h) on the
q|2W arcs, and the g-assembly cancels M−M−M+M = 0 (coherent with U4(e)). **PROVED.**

### 1.5 ★ B3-S1 (BANKED): the PRIMORIAL CANCELLATION / fixed-arc constant-matching theorem

**Theorem B3-S1.** Let R ≥ 3, W_R = Π_{3≤p≤R}p, β = β_{d,W_R}, g = ν−β. (i) Every
squarefree q ≤ R divides 2W_R (its odd part is a product of distinct odd primes ≤ R;
the factor 2 covers q even) — verified R = 10, 20, 30 exhaustively; trivial in general.
(ii) Hence for EVERY reduced fraction b/q with q ≤ R, the main-term amplitude of
2^{−m}Σ_xg(x)e(ι(x)b/q) is IDENTICALLY ZERO: for squarefree q the two amplitudes are
both μ(q)/φ(q) (1.1–1.2); for non-squarefree q both vanish. (iii) Consequently the
fixed-R major-arc main term of every g-pair correlation vanishes: all four constants
equal ρ_I(h)M_{W_R}(h) and cancel exactly in g. Error per arc: o_R(1) (Selberg-
elementary PNT-AP at fixed modulus; finitely many arcs at fixed R).
**Grade: PROVED (mod the CITED elementary PNT-AP). The constant-matching mechanism
works EXACTLY as designed on fixed arcs — this is the banked form of T5's (§120)
feasibility step.**

**Scope caveat (mandatory, fail-closed):** B3-S1 is a FIXED-R statement. It closes no
bulk mass by itself: the entire difficulty of Lemma R/(EX) lives in (α) denominators
growing with m (Lemma A's regime — uniformity of PNT-AP in q, i.e. Siegel–Walfisz/
Bombieri–Vinogradov strength, NOT covered), and (β) the minor-arc/large-value mass
(the LIFT-HARD object). No label-density is closed by §1. Consistent with the digest's
own honesty ledger (0% of true D₂ bulk closed by batch 3).

---

## §2. U3(b): THE VAUGHAN SPINE ESTIMATE — CITED CONFIRMED; ASSEMBLY FLAGGED

### 2.1 Citation — CONFIRMED (exact form)
Vaughan's estimate (via Vaughan's identity, 1977; monograph: R. C. Vaughan, *The
Hardy–Littlewood Method*, 2nd ed., CUP 1997, Ch. 3, Thm 3.1): for (a,q) = 1,
|α − a/q| ≤ q^{−2}:  Σ_{n≤x}Λ(n)e(αn) ≪ (log x)⁴·(x q^{−1/2} + x^{4/5} + x^{1/2}q^{1/2}).
Web-checked: the standard statement matches the digest's form verbatim (N/√q + N^{4/5}
+ √(Nq) times log⁴N). Passage Λ → ν: prime powers cost O(x^{1/2}log x), the (log n)/2
weight is partial summation, block sums are differences of two initial sums — all
absorbed in the L-powers. **CITED, sound.**

### 2.2 Endpoint exponent arithmetic — PROVED (exact)
On the middle dyadic spine 2^r ∈ [L^{A+12}, Y/L^{A+12}] (L = log 2Y):
x q^{−1/2} ≤ Y·L^{−(A+12)/2} and x^{1/2}q^{1/2} ≤ Y·L^{−(A+12)/2}; with the log⁴
factor both give ≪ Y·L^{4−(A+12)/2} = **Y·L^{−(A+4)/2}**, and x^{4/5}L⁴ is negligible.
Per-point saving L^{−(A+4)/2} at every spine point, m − O(log m) of the m dyadic
levels in range — the digest's "m − O(log m) exponents closed" headcount is exact.

### 2.3 Model spine bound ≪ q — PROVED (re-derived)
At θ near a/2^r: split the block by residues c mod 2^{r+1} (which determine the phase
on odds); β is 2W-periodic with per-AP discrepancy O_W(1) per incomplete period; the
main terms carry Σ_c e(ca/2^r) = 0 (a ≢ 0), leaving O_W(2^r) = O_W(q). ∎ On the spine
this is ≤ Y·L^{−(A+12)} — smaller than the prime side. **PROVED.**

### 2.4 The final ≪_A m⁴L^{−4} — CONDITIONAL-on-window-display (flag B3-S-F1)
The digest does not contain the level-measure bookkeeping, and the audit finds that
the three naive assemblies all FAIL, so the window's own display is load-bearing and
must be sighted before banking:
- sup×measure with width q^{−2} arcs: total spine measure Σ_r2^{−r} ≈ L^{−(A+12)},
  giving 2^{−m}·sup|P_g|²·sup|G|²·meas ≈ 2^m·(poly/L-powers) — exponentially lossy;
- sup|P_g|² × ∫|G|² = C(m,2): per level 2^{−m}(2^{m+1}L^{−(A+4)/2})²m²/2 ≈
  2^{m+1}m²L^{−(A+4)} — exponentially lossy;
- Cauchy–Schwarz through ∫|P_g|² = Σ|g|² and ∫|G|⁴ ≍ m⁴: leaves 2^{m/2}-loss.
A correct assembly must count |G|²-mass ON the arcs (|G| is largest exactly at dyadic
rationals) against major-arc-width localization of |P_g|² — i.e. genuinely two-scale.
**Demand for the full-window audit: the exact arc widths, the per-level |G|²-arc mass,
and the summation over r. Until sighted: CONDITIONAL. Surrogate-side only — no
consumer on the lift frontier; Lemma R/(EX) status unaffected either way.**

---

## §3. U3(d): HIGHER MOMENTS — PROVED (argument completed)

### 3.1 ∫₀¹|F|^{2r} ≤ r^r·r!·m^r — PROVED
∫|F|^{2r} = Σ_n R(n)² with R(n) = #{(a₁..a_r) ∈ [1,m]^r : Σ2^{a_i} = n} — equivalently
Σ_n R(n)² ≤ (max_nR)·m^r. Bound max_nR: an ordered r-tuple is an r-multiset of powers
of 2 summing to n, times ≤ r! orderings. **Merge-termination lemma (the step the
digest's sketch needs):** any r-multiset of powers summing to n reduces by repeated
merges (two equal parts 2^k+2^k → one 2^{k+1}) to a distinct-parts multiset = THE
binary representation of n (uniqueness), in exactly r−s merges, s = s₂(n). Reversing:
every r-multiset arises from the binary representation by r−s splits (2^{k+1} → two
2^k's); at split step i there are s+i−1 parts, so ≤ s+i−1 ≤ r−1 choices; hence
#multisets ≤ Π_{i=1}^{r−s}(s+i−1) = (r−1)!/(s−1)! ≤ r^{r−s} ≤ r^r, and
max_nR ≤ r!·r^r. Total: **∫|F|^{2r} ≤ r^r·r!·m^r.** ∎ Verified exactly m ≤ 10, r ≤ 4
(e.g. m = 6, r = 2: exact 66 ≤ 288); per-n check of R(n) ≤ r!(r−1)^{r−s} at m = 8.
Exact companions verified: ∫|F|² = m; ∫|F|⁴ = 2m²−m (m = 4..10); ∫|G|² = C(m,2)
(S_A distinct — checked m = 6, 10, 14). **PROVED.**

### 3.2 The sub-Gaussian tail — PROVED, coherent with the banked parsing
meas{|F̃(·,φ)| > u} ≤ 4e^{−u²/4m} uniformly in φ: via the banked B3-L3 MGF (chord
bound + height-1 dissociativity Riesz product; the φ-twist is unimodular). The moment
route independently gives meas ≤ r^rr!m^r/u^{2r} — optimizing r reproduces e^{−cu²/m}
(worse constant); the MGF constant 1/4 stands. At the BANKED threshold u² = mr this is
4e^{−r/4} (B3-L-E1 parsing — coherent with the LIFT audit; the task-prompt's literal
"√m·r" form is the superseded display). **PROVED.**

---

## §4. ★ THE LIFT-HARD STRIKE SPEC (the next window mission)

### 4.0 Target of record (exact statement, banked parsing)

**LIFT-HARD (Lemma 11.4, spec form).** Fix ℓ (hence W = W_ℓ, c_ℓ); g = ν−β_{d,W}.
Canonical parameters: **r = (log m)², s = log m** (admissible polytope: lower edge
r − 4log L → +∞, needed by 4.2(ii); upper edge r = o(√m), from the fiber residual
m³(1+r)² = o(m⁴) of B3-L4; s → ∞, s = o(√m)). Joint set per fiber:
H̃_φ = {θ : |F̃(θ,φ)|² > mr} ∩ {θ : |P̃_g(θ,φ)| > 2^{m/2}m/s}.
**CLAIM (GAP — the frontier):**
  Ξ(m) := 2^{−m}∫₀¹∫_{H̃_φ}|P̃_g(θ,φ)|²|G̃(θ,φ)|²dθ dφ = o_W(m⁴),
with the bound surviving c_ℓ^{−2}-division at each fixed ℓ (T1-style bookkeeping: any
O_W(m⁴/ψ(m)), ψ → ∞, qualifies; ℓ → ∞ afterwards along the campaign diagonal).
**Consumers (all banked):** B3-L4 fiberwise localization closes every fiber off H̃_φ at
o_W(m⁴); B3-L2 + B3-L-REC + T1(§120) + diagonal turn Ξ = o_W(m⁴) into Lemma R; §120's
⟺ turns Lemma R into (EX). Nothing else is missing: **LIFT-HARD ⟺ the frontier.**

### 4.1 Structural analysis of the joint hard core

**(a) F̃'s large-value geometry — what is PROVED, what is heuristic.**
PROVED displays (certificate items 15–16):
- Peak locations: at (θ,φ) = (c/2^j, e/3^k) all terms a ≥ max(j,k) contribute 1:
  |F̃| ≥ m − 2max(j,k) (checked m = 30: (j,k) = (3,2): 26.1; (4,4): 27.4; (2,5): 26.3;
  generic point: 4.07 ≈ √m·O(1)). The 2D peaks demand JOINT (2-adic in θ) × (3-adic
  in φ) rational structure; the scalar route's peak set is the k = 0 slice — **the
  refuted φ = 0 fiber is literally the worst (fully degenerate) fiber, and the
  φ-average dilutes every dyadic peak by the triadic-height measure of its φ-window.**
- Near-maximal structure (elementary, for the mission to formalize): |F̃| ≥ m−t forces
  most phases into a common cap; first differences give ‖2^aθ + 2·3^aφ‖ small for most
  a, second differences give ‖2^aθ + 4·3^aφ‖ small; subtracting: ‖2·3^aφ‖ and hence
  ‖2^aθ‖, ‖3^aφ‖ small for most a ⟹ θ (resp. φ) has long constant binary (ternary)
  digit runs — near a dyadic (triadic) rational. Quantifier care: this operates only at
  t < cm (near-maximal), NOT at the working threshold |F̃|² = mr.
- HONEST CAVEAT (binding): at threshold √(mr) the large-value set is NOT confined to
  rational cells (lacunary large-value sets are Riesz-product-like/fractal). The ONLY
  unconditional handles at working threshold are the uniform tail meas ≤ 4e^{−r/4}
  (B3-L3) and the Riesz-majorant expansion of Lane A below. Any cell-decomposition
  proof must go through the majorant, not through a (false) cell-structure claim.

**(b) P̃ arithmetically: a position-weighted DIGITAL twist — exactly the M-R genre.**
At fixed φ, the φ-phase is f_φ(n) = e(Σ_{a=1}^m 3^aφ·ε_a(n)) where ε_a(n) = binary
digit a of n = ι(x) (the free window a = 1..m; bits 0 and d−1 are frozen by ι's
definition). This is EXACTLY a **"fonction digitale"** in the Martin–Mauduit–Rivat
sense — f(n) = Σ_j f_j(ε_j(n)) with position-dependent f_j (here linear: f_a(x) =
3^aφ·x) — i.e. a strongly base-2-multiplicative phase with per-position frequencies.
Its digital transform FACTORS (digit independence over a window):
  F^dig_λ(t) = 2^{−λ}Σ_{u<2^λ}e(f_φ(u)+ut) ⟹ |F^dig_λ(t)| = Π_{j<λ}|cos π(3^jφ + 2^jt)|
— the Gelfond product. The linear-in-n phase e(ut) is the transform's OWN dual
variable: the joint (θ,φ)-object is NATIVE to the M-R machinery (no extra uniformity
issue: the carry property is EXACT/block-multiplicative here — no carries at all,
since f_φ is additive over a fixed digit window).
CITATION CLASS (web-confirmed):
- C. Mauduit, J. Rivat, *Sur un problème de Gelfond: la somme des chiffres des nombres
  premiers*, Ann. of Math. 171 (2010), 1591–1646 (the Gelfond machinery: carry
  property + Fourier property ⟹ Λ-sums with power saving).
- B. Martin, C. Mauduit, J. Rivat, *Théorème des nombres premiers pour les fonctions
  digitales*, Acta Arith. 165 (2014), 11–45 — **position-dependent digital functions:
  our exact class**; and *Fonctions digitales le long des nombres premiers*, Acta
  Arith. 170 (2015), 175–197 (Λ-weighted exponential sums with digital functions).
- M. Drmota, C. Mauduit, J. Rivat, *Prime numbers in two bases* (Duke Math. J., c.
  2019/20; exact volume to confirm on sighting) — the two-base prime technology; and
  L. Spiegelhofer, *Collisions of digit sums in bases 2 and 3*, Israel J. Math.
  (2023) — evidence the joint 2/3-digit genre is active and hard but movable.
Non-degeneracy: the M-R Fourier property asks sup_t|F^dig_λ(t)| ≤ 2^{−ηλ}; for our
f_φ it degenerates exactly at triadic-rational φ (3^jφ → 0 mod 1 for j ≥ height:
the twist collapses to a bounded-digit function — the scalar-like slices).

**(c) ★ NEW PROVED DISPLAY — the φ-averaged Fourier property is PERFECT.**
For ANY fixed offsets (t_j) (in particular any t, any θ-arc data):
  ∫₀¹ Π_{j<λ} cos²(π(3^jφ + t_j)) dφ = 2^{−λ}   EXACTLY
(height-1 base-3 dissociativity: cos² has frequencies {0, ±2·3^j} and Σ±2·3^j ≠ 0;
certificate item 15, error 3e−17, arbitrary random offsets). **On φ-average the
digital twist exhibits exact square-root cancellation — stronger than any fixed-φ
M-R exponent.** This is the quantitative sense in which LIFT-HARD's φ-AVERAGE is the
right object: the M-R input needed is not their (hard) fixed-f theorems but an
averaged-over-f version whose Fourier side we get for free. Lane B is built on this.

**(d) The 6^m wall (PROVED) — why no naive route survives on T².**
∫∫_{T²}|P̃_1|⁴ = #{coordinatewise multiset matches} = 6^m EXACTLY (certificate m = 5,
6: 7776, 46656) vs (∫∫|P̃_1|²)² = 4^m. The ternary rigidity that makes the second
moment exact EXPLODES the fourth moment: **no Hölder/CS/moment escalation in the
φ-averaged position is admissible above L². Moment escalation is legal only WITHIN
θ-fibers at fixed φ** (there ∫_θ|P̃(·,φ)|⁴dθ is the scalar-genre count, poly·2^{2m}).
This kills: 2D large-sieve-via-|P̃|⁴, 2D Hölder splits of |P̃|²|G̃|², and any transfer
of the U4(d) bootstrap's |F|⁴-step to T² without fiberwise bookkeeping.

### 4.2 The reduction chain (PROVED here) — LIFT-HARD ⟸ EJ

Define the **energy-on-joint-peak** object (r as in 4.0):
  **EJ(m) := ∫₀¹∫_{θ:|F̃(θ,φ)|²>mr}|P̃_g(θ,φ)|²dθ dφ.**
(i) **Reduction (PROVED).** sup_{T²}|G̃| ≤ C(m,2) and H̃_φ ⊆ {|F̃|²>mr} give
  Ξ ≤ 2^{−m}·C(m,2)²·EJ ≤ (m⁴/4)·2^{−m}·EJ.
  **LIFT-HARD ⟸ [EJ = o_W(2^m·ψ(m)^{−1}·c-normalized)] — i.e. beat the trivial
  EJ ≤ Σ|g|² ≍ 2^m·L/2 by a factor L·ψ.** A LOG-SCALE saving suffices; square-root
  cancellation is NOT demanded. (The |P̃|-threshold is dropped — one-sided, safe.)
(ii) **Diagonal of EJ (PROVED, unconditional).** Expanding EJ = Σ_{x,y}g(x)g̅(y)·
  K̂(J₂-diff, J₃-diff) with K = the large-set indicator: the diagonal is
  Σ|g|²·meas₂{|F̃|²>mr} ≤ (2^m·m·C)·4e^{−r/4} = o(2^m) at r = log²m (B3-L3 uniform
  tail + Chebyshev-Σ|g|² from the LIFT audit). **The residual object is purely
  OFF-DIAGONAL: prime-pair correlations against the large-set kernel.**
(iii) Parameter coherence (PROVED): at r = log²m, s = log m the B3-L4 residuals are
  m³log⁴m + m⁴/log²m = o(m⁴) ✓; e^{−r/4} = m^{−log m/4} beats every power of L ✓.

### 4.3 LANE A: Riesz-majorant ⟶ weighted exchange dispersion (the sieve lane)

**A1 (PROVED-algebra + certificate; the expansion).** Majorize the indicator by the
four-direction MGF family (B3-L3 objects): for λ > 0,
  1_{|F̃|>√(mr)} ≤ e^{−λ√(mr)/√2}Σ_{ψ∈{±ℜ,±ℑ}}exp(λ·ψ(F̃))
and expand exp via the chord bound into the Riesz product Π_a(cosh λ + sinh λ·
cos 2π(2^aθ+3^aφ+ψ_a)). Multiplying by |P̃_g|² and integrating over T², each subset
S ⊆ [m], sign pattern ε ∈ {±1}^S produces the pair equation J₂(x)−J₂(y)+Σ_Sε_a2^a = 0
∧ J₃(x)−J₃(y)+Σ_Sε_a3^a = 0, whose coefficient vector lies in [−2,2]^m — **the
height-2 ternary rigidity (B3-L1, the lift's own mechanism) forces y = x+ε exactly:**
  ∫∫|P̃_g|²·[S,ε-term] = (tanh λ/2)^{|S|}·(cosh λ)^m·unimodular·C_ε,
  **C_ε := Σ_{x: x,x+ε∈cube}g(x)g̅(x+ε)** — the MASKED |S|-exchange correlation, on
the nose (certificate item 14: exact to 0 at m = 6). Hence
  **EJ ≤ 4·e^{−λ√(mr)/√2}·(cosh λ)^m·Σ_{S,ε}(tanh λ/2)^{|S|}|C_ε| — EXACT majorant.**
The k = 0 term reproduces the diagonal (closed, 4.2(ii)); the k-exchange spectrum is
weighted binomially with mass concentrated at k* ≈ λ·... at the canonical
λ = √(r/2m) = log m/√(2m): weights (tanh λ)^k, k-mass peaking at k* ≍ λ²m·O(1) ≍ r =
log²m under squared-weight bookkeeping (display the exact competition:
e^{−λ√(mr)/√2} = e^{−r/2}, (cosh λ)^m ≤ e^{λ²m/2} = e^{r/4} — net budget e^{−r/4},
quasi-polynomial e^{−log²m/4}).
**A2 (CITED-reachable; four-constant cancellation per pattern).** Split g = ν−β in
C_ε: the ββ term is EXACT (2W-periodicity); the νβ/βν terms are periodic-weighted
prime sums = PNT-AP with fixed W: error O_A(2^mL^{−A}) (Siegel–Walfisz at fixed
modulus; even elementary suffices at fixed W); their main terms cancel against the
νν Hardy–Littlewood main term ρ·M_W(h_ε) PROVIDED the νν asymptotic is available —
which it is NOT per-shift (see A3). What IS unconditional per pattern: the SIEVE
upper bound |C_ε(νν)| ≪_W 2^m·(singular-series) (batch-2 per-shift majorant), and
B3-S1's exact model bookkeeping. Mission task: write the four-way split display and
certify the νβ/βν/ββ pieces at e^{−c√m}-quality (CITED, fixed W).
**A3 (THE CORE — GAP).** The surviving object is the **weighted exchange dispersion**
  Δ(λ) := Σ_{S,ε}(tanh λ/2)^{|S|}·|C_ε(νν) − ρ_I(h_ε)M_W(h_ε)·2^m·(normalization)|,
needed at Δ(λ) = o(e^{−r/4}-budget·2^m) — quasi-polynomial average savings
e^{−C log²m} over the k-exchange families at k ≍ log²m (family size C(m,k)2^k =
e^{Θ(log²m·log m)} — quasi-polynomial in Y; shifts h_ε of size up to 2^{m+1}).
HONEST STATUS: this is the (EX) arithmetic wall in its exact post-lift form —
per-shift HL asymptotics unavailable (twin-prime-genre); BV/large-sieve dispersion
gives L^{−A}-savings over DENSE families, ours is Y^{o(1)}-sparse; no known
technology closes it. WHAT THE LIFT BOUGHT (real, but bounded): exact multiplicities
(no carry aliases — CARRY/W13 respected by construction), exact model cancellation
(B3-S1), quasi-poly (not power) target savings, and the k-localization k ≍ log²m.
Sub-decomposition for the mission (sums): A3.1 k ≤ log²m/C and k ≥ C log²m tails
(weight-killed — elementary, verify); A3.2 the central-k dispersion via
second-moment-over-patterns (opens ν-quadruple correlations over structured shift
pairs h_ε−h_ε′ — the Riesz kernel reappears; assess Vaughan Type I/II on the
ε-averaged bilinear forms); A3.3 the W_ℓ → ∞ tail-absorption variant (T5 §120:
p∤W-tail summable via Chen–Sun order bounds — test whether the dispersion CONSTANT
→ 0 along W_ℓ even if each fixed-W dispersion stays open).

### 4.4 LANE B: the φ-averaged digital lane (the M-R lane)

**B1 (PROVED-reachable bookkeeping; the triadic decomposition).** Split φ by triadic
height: 𝔗_k = ∪_{(e,3^k) reduced}{|φ−e/3^k| ≤ 3^{−k}δ}, k ≤ K = O(log m), minor set =
the complement. Over 𝔗_k the twist f_φ degenerates on digits a ≥ k (‖3^aφ‖ small):
the fiber problem is scalar-genre at effective digital height k, diluted by the arc
measure. The k = O(1) cells contain the φ≈0 scalar core: **Lane B does NOT remove
the scalar arithmetic wall either — it QUARANTINES it in O(1)-many φ-cells of total
measure O(δ)** and must beat it there by the F̃-large measure e^{−r/4} + the θ-side
machinery (Lane A applies fiberwise). No free lunch claimed.
**B2 (NEW-IN-GENRE candidate — the strike's most promising novel lemma).** On the
triadic-MINOR set, run the M-R Type I/II decomposition of P̃_ν(·,φ) with the
φ-INTEGRAL KEPT INSIDE and the exact averaged Fourier property of 4.1(c):
  every Type I/II block's digital transform enters as Π_j|cos π(3^jφ+t_j)|, and
  ∫₀¹Π cos²dφ = 2^{−λ} EXACTLY (vs M-R's fixed-φ sup_t ≤ 2^{−ηλ}, small η).
CANDIDATE LEMMA B2 (state for the mission): ∫_{minor}∫_{|F̃|²>mr}|P̃_ν|²dθdφ ≤
2^m·e^{−c·r} + 2^m·2^{−c·m/log m}-type, by (i) the F̃-large set's Riesz-majorant in
the φ-aspect (its φ-marginal at fixed θ is ALSO a height-1 ternary Riesz product —
dissociativity on the 3-side), (ii) carry-free block factorization of f_φ, (iii) the
averaged Gelfond display. Grade target: PROVED-reachable for the ν-ENERGY version
(no per-shift asymptotics needed — energy, not correlation matching!); if it lands,
Lane B closes EJ's minor-φ part OUTRIGHT and the frontier shrinks to B1's
quarantined major-φ cells — a genuine, measurable advance. This is the recommended
FIRST STRIKE of the next window.
**Difficulty class verdict (task item (c)):** LIFT-HARD overall =
**NEW-THEOREM-IN-GENRE** — not CITED-reachable (M-R theorems are fixed-f, pointwise,
N^{1−η}: cannot reach 2^{m/2}-thresholds; Y3), not generic-hard everywhere (the
φ-average buys the exact 2^{−λ} display + quasi-poly targets). The irreducible core
(both lanes) = prime-pair dispersion over sparse exponential shift families = the
EXW-compliant arithmetic wall, now in minimal quarantined form.

### 4.5 Sub-target table (sums to LIFT-HARD) and banked inputs consumed

| # | statement | grade now | consumes |
|---|---|---|---|
| LH-0 | r = log²m, s = log m; off-H̃ fibers o_W(m⁴) | PROVED | B3-L2/L3/L4, B3-L-REC, T1 |
| LH-1 | Ξ ≤ (m⁴/4)2^{−m}·EJ | PROVED (§4.2i) | B3-L2 (S_A distinct) |
| LH-2 | EJ diagonal = o(2^m) | PROVED (§4.2ii) | B3-L3 + Chebyshev Σg² |
| LH-3 | EJ off-diag ≤ Riesz-weighted Σ(tanh λ/2)^k|C_ε| | PROVED-algebra (§4.3 A1) | B3-L1 rigidity |
| LH-4a | νβ/βν/ββ pattern pieces at e^{−c√m}, fixed W | CITED-reachable | B3-S1, SW |
| LH-4b | weighted νν exchange dispersion Δ(λ) | **GAP — the frontier** | (open) |
| LH-4b′ | Lane-B minor-φ energy lemma (B2) | NEW-IN-GENRE, first strike | 4.1(c) display, MMR cites |
| LH-4b″ | major-φ quarantine bookkeeping (B1) | PROVED-reachable | B3-L3/L4 fiberwise |
Sum check: LH-0 + LH-1 + LH-2 + [LH-3 → LH-4a + LH-4b] (Lane A) OR
LH-0 + LH-1 + LH-2 + [LH-4b′ + LH-4b″ + fiberwise Lane A on the quarantine] (Lane B)
⟹ Ξ = o_W(m⁴) ⟹ Lemma R (via banked assembly). Either lane suffices; they share
LH-0..2.

### 4.6 WALLS carried into the LIFT mission

**CARRY/W13 (banked by the carry audit; carried verbatim):** the scalar exchange
integral ∫|P|²|G|² is NOT D₂+D₁+diag — critical-scale carry aliases (Hamming-8/6
families, ≥ m⁴/1024, prime witness 229469/166043); cardinality/majorant/endpoint
arguments provably cannot remove them; the scalar object is the φ = 0 FIBER only.
Any mission display that silently sets φ = 0 or integrates dθ alone is wall-breaking.
**Y-roster (updated for the lift; Y1–Y7 of record for the next window):**
- **Y1 (6^m moment wall — NEW, proved §4.1d):** ∫∫_{T²}|P̃|⁴ hits 6^m; no Hölder/
  moment escalation above L² after φ-averaging; higher moments fiberwise only.
- **Y2 (assembly-bookkeeping wall — from §2.4):** sup×measure, sup×∫|G|², and global
  CS all fail exponentially on spine/peak regions; every assembly must display its
  level-measure bookkeeping explicitly (B3-S-F1 is the cautionary instance).
- **Y3 (pointwise-digital insufficiency — NEW):** M-R-genre pointwise savings N^{1−η}
  (η small) cannot cross the 2^{m/2} threshold; digital technology enters ONLY in
  averaged/L²-in-φ form (the 4.1(c) display is the compliant shape).
- **Y4 (per-shift asymptotics unavailable):** C_ε(νν) has no unconditional per-shift
  main term (twin-prime genre); only upper sieves per shift + dispersion over
  families; four-constant cancellation must be invoked family-wise, never shift-wise.
- **Y5 (leverage inventory):** on H̃ the ONLY unconditional handles are meas ≤
  min(4e^{−r/4}, C_Ws²/m), fiber-Parseval ∫|P̃|²dθ = Σ|g|² (every φ), and the A1
  majorant. Claims using any other property of H̃ must prove it first.
- **Y6 (EXW inheritance, CB-40):** arithmetic input on exchange correlations is
  REQUIRED; the lift does not evade EXW — Lane A's Δ(λ) is the compliant residue;
  any lane claiming closure without arithmetic input on νν is wall-breaking.
- **Y7 (normalization/honesty discipline):** all bounds fixed-W with c_ℓ^{−2}-division
  surviving; frequency-space closure ≠ label-density closure (report both); grades
  per §94; dial untouched by any partial result.

### 4.7 Mission-prompt skeleton (inputs to hand the LIFT window)

Banked inputs: B3-L1..L4, B3-L-REC (lift + localization), B3-S1 (fixed-arc matching),
T1/T2 (§120 D₁ closure + D₂ ceiling), batch-2 Romanoff toolkit, CB-35..42 census.
Statements to prove, in strike order: (1) LH-4b′ (Lane-B minor-φ energy lemma — the
new-genre candidate with the 2^{−λ} display; first strike); (2) LH-4b″ + fiberwise
quarantine; (3) LH-4a (four-way split certification); (4) A3.1 tails; (5) attack
Δ(λ) by A3.2/A3.3 (declare GAP honestly if it holds — expected). Walls: CARRY/W13 +
Y1–Y7 above. Deliverable conventions: §94 grades, label-density ledger line
mandatory, dial-free.

---

## §5. LEDGER

- **B3-S1 (bank):** primorial fixed-arc constant-matching theorem — PROVED (mod CITED
  Selberg-elementary PNT-AP). §1.5.
- **B3-S2 (bank):** Ramanujan assembly = 2M_W(h), h even, with the p = 2 mechanism —
  PROVED exact. §1.4.
- **B3-S3 (bank):** moment bound ∫|F|^{2r} ≤ r^r·r!·m^r with merge-termination
  completion + exact 2nd/4th moments — PROVED. §3.1.
- **B3-S4 (bank):** the φ-averaged Gelfond display ∫Πcos²π(3^jφ+t_j)dφ = 2^{−λ} —
  PROVED exact. §4.1(c).
- **B3-S5 (bank):** the 6^m fourth-moment wall (Y1) — PROVED exact. §4.1(d).
- **B3-S6 (bank):** EJ reduction chain LH-0/1/2 + A1 exact majorant — PROVED. §4.2–4.3.
- **B3-S-F1 (flag):** U3(b) final assembly m⁴L⁻⁴ CONDITIONAL-on-window-display;
  demand list §2.4. Surrogate-side; blocks nothing on the frontier.
- **Vaughan Thm 3.1: CITED-CONFIRMED** (exact form web-checked). MMR/MR/DMR/
  Spiegelhofer citation class: CONFIRMED as listed in §4.1(b) (DMR two-bases volume
  to confirm on sighting).
- **LIFT-HARD: GAP** — frontier of record, now with the reduced form EJ and two
  specified lanes. Label-density of true D₂ closed by this document: **0**.
- DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — **UNMOVED**. Vault only.
