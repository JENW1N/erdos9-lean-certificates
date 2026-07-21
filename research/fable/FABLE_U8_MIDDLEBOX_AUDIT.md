# FABLE_U8_MIDDLEBOX_AUDIT — Audit B: the middle-box four-mask theorem [79m window, U8(b)]
(2026-07-21. Auditor window, fail-closed, maximum rigor. Subject: FABLE_BATCH3_TRIAGE.md
U8(b) + MATH_NOTES §126 — the mechanism of record for the endgame. Banked items
(carry refutation, ternary lift, cross/model closure [u5], adversary walls + HBP [u6],
finite-hash + Romanoff tail [u7], fixed-modulus matching [U3a/U8a]) are CROSS-REFERENCED,
not re-audited. §94 discipline: every identification between separately-proved objects
independently verified. Numerics: scratchpad/u8_walsh_check.py — 8/8 checks pass,
including 39,736-case exhaustive verification of Lemma 7.4. Grades: PROVED / CITED /
CONDITIONAL / GAP / REFUTED.)

## B0. OBJECTS AND CONVENTIONS (identification layer, verified)

m = d−2; ι_d(x) = 2^{d−1} + 1 + Σ_{a=1..m} x_a 2^a; bits 1..m of n = ι_d(x) ARE x
(bit 0 = 1 and bit d−1 = 1 fixed; no interference since Σx_a2^a < 2^{d−1}) — so the
cube character χ_C(x) = (−1)^{Σ_{j∈C}x_j} equals the PERIODIC function of the integer
ξ_C(n) = Π_{j∈C}(−1)^{bit_j(n)}, period 2^{t+1}, t = max C, restricted to the odd
interval I = ι(cube). VERIFIED: this identification is exact for C ⊆ {1..m}; it is what
lets harmonic analysis mod 2^{t+1} act on the mask. Mask convention (matches U1: exchanges
(1,0)→(0,1) at a∈A, b∈B): M_{A,B}(x) = Π_{a∈A}x_a·Π_{b∈B}(1−x_b); the mask on x alone
suffices (y = x − Σ_A e_a + Σ_B e_b automatically has the complementary pattern; the
masked pair addition is carry-free — consistent with the audited T_m census, §117/U4(c)).
X ≍ 2^m (log₂X = m + O(1), so 2^{εm} = X^{ε+o(1)}). All P/B sums below are UNLAYERED
(full cube) — the layer/endpoint bridge is Lemma 8.4's job and is OPEN (see B8); this
scope boundary is load-bearing because Vaughan does not apply to layer-restricted prime
sums (digit-sum conditions are not multiplicative; cf. the U8(a) DMR layer-swap caveat).

## B1. LEMMA 7.1 (Walsh 16-sector expansion) — **PROVED**

With ε_j = (−1)^{x_j}: x_a = (1−ε_a)/2, 1−x_b = (1+ε_b)/2, |A|+|B| = 4 ⟹
  M_{A,B} = (1/16)Π_{a∈A}(1−ε_a)Π_{b∈B}(1+ε_b)
          = (1/16)Σ_{U⊆A}Σ_{V⊆B}(−1)^{|U|}χ_{U∪V}.
Elementary binomial expansion; A∩B = ∅ makes (U,V) ↔ U∪V bijective, so the 16 sectors
are the 16 subsets J ⊆ A∪B with sign (−1)^{|J∩A|} — EXACTLY the U4(b) form (consistency
✓). Numerically verified exhaustively (m = 8, three label choices, all 256 x). The C = ∅
sector is (1/16)·(scalar surrogate); 15 nonempty twist sectors remain. No defect.

## B2. LEMMA 7.2 (★ support + ℓ¹ of the Walsh character) — **PROVED** (all three parts)

**(a) Single-digit coefficients.** ξ_j(n) = (−1)^{bit_j(n)} on Z/q_j, q_j = 2^{j+1}:
ξ_j = +1 on [0, 2^j), −1 on [2^j, 2^{j+1}). DFT (convention f̂(k) = q^{−1}Σf(n)e(−kn/q)):
  Σ_n ξ_j(n)e(−kn/q) = (1−(−1)^k)·Σ_{n<q/2}e(−kn/q)
  ⟹ ξ̂_j(k) = 0 (k even);  |ξ̂_j(k)| = 4/(q_j|1−e(−k/q_j)|) = 2/(q_j sin(πk/q_j)) (k odd).
Both the vanishing and the modulus formula re-derived and numerically confirmed to
10^{−10} for j = 0..7; Parseval Σ|ξ̂_j|² = 1 confirmed (csc² identity).

**(b) Support = ODD numerators only — the sign-flip argument, verified.** For the full
character: t = max C, Q = 2^{t+1}. Translation by Q/2 = 2^t: mod Q, adding 2^t flips
bit t exactly and (for j < t) leaves bits j unchanged since 2^t ≡ 0 mod 2^{j+1}. Hence
  χ_C(n + Q/2) = −χ_C(n)   (uses ONLY t = max C and C ≠ ∅ — both hypotheses necessary).
For any f with f(·+Q/2) = −f: f̂(k) = (−1)^k f̂(k) ⟹ f̂(k) = 0 for k even. So χ̂_C is
supported on ODD k mod 2^{t+1} — i.e. every frequency of χ_C is a REDUCED fraction with
denominator exactly 2^{t+1}. Verified numerically for C = (1,3),(2,5),(0,4,6),(1,2,5,7),
(3,),(0,1,2,3). Independent cross-check: the sumset-of-supports argument (level-j support
= odd·2^{t−j}; the j = t factor contributes odd, all j < t contribute even; odd+even = odd)
agrees.

**(c) ℓ¹ norm.** Harmonic bound: |ξ̂_j(k)| ≤ 1/min(k, q−k) (via sin πu ≥ 2min(u,1−u)),
so ‖ξ̂_j‖₁ ≤ 2Σ_{k odd ≤ q/2}1/k ≤ log q_j + O(1) ≪ j+1. Numerics: max_j ‖ξ̂_j‖₁/(j+1)
= 1.0000 (attained j = 0; asymptotic constant 2ln2/π ≈ 0.44). Product: χ_C = Π_{j∈C}ξ_j
pointwise on Z/Q ⟹ χ̂_C = convolution of the (lifted) ξ̂_j ⟹ by ℓ¹ submultiplicativity
(Young/triangle, elementary):
  ‖χ̂_C‖₁ ≤ Π_{j∈C}‖ξ̂_j‖₁ ≪ Π_{j∈C}(j+1) ≤ (C₀m)^{|C|} ≤ (C₀m)⁴,
the last since |C| ≤ 4 ALWAYS (C ⊆ A∪B) — so the ℓ¹ constant is polylog(X); this is
what makes it affordable against any X^{−η} saving. Submultiplicativity confirmed
numerically (e.g. C=(1,3): 2.449 ≤ 3.234; C=(0,4,6): 4.312 ≤ 9.848). No defect.

## B3. LEMMA 7.4 (★★ THE KEY: middle-denominator forcing) — **PROVED**

CLAIM: γ with reduced denominator K′ | K (K fixed), k odd, t ≥ v₂(K). Then γ + k/2^{t+1}
has reduced denominator q* with 2^{t+1} | q*, and 2^{t+1} ≤ q* ≤ 2^{t+1}K.

PROOF (parity argument, verified line by line). Write γ = u/(2^s v), gcd(u, 2^s v) = 1,
v odd, s = v₂(K′) ≤ v₂(K) ≤ t. Over the common denominator Qv (Q = 2^{t+1}):
  γ + k/Q = (u·2^{t+1−s} + kv)/(Qv).
Since s ≤ t, the first summand u·2^{t+1−s} is EVEN (exponent ≥ 1); k odd and v odd make
kv ODD; even + odd = ODD numerator ⟹ gcd(numerator, 2^{t+1}) = 1 ⟹ no 2-cancellation:
reduction can only cancel odd factors of v. Hence q* = 2^{t+1}·(v/gcd) with v/gcd an odd
divisor of v: 2^{t+1} | q* and 2^{t+1} ≤ q* ≤ 2^{t+1}v ≤ 2^{t+1}K. ∎
The reduced fraction is automatically in lowest terms with (numerator, q*) = 1 — exactly
the coprimality Vaughan's hypothesis needs (checked; no hidden gap).

HYPOTHESIS IS LOAD-BEARING (audit-constructed counterexample): K′ = 8, t = 2 < v₂(8) = 3,
k = 1: 1/8 + 1/8 = 1/4, q* = 4, and 2^{t+1} = 8 ∤ 4 — the conclusion FAILS when t < v₂(K).
In application K = O_W(1) (arcs a/q, q | 2W ⟹ v₂(K) = 1 ≤ t for every t ≥ 1 ✓ trivially
satisfied on the box, t ≥ εm).

RANGE: t ∈ J_ε = [εm, (1−ε)m] ⟹ q* ≥ 2^{εm} = X^{ε+o(1)} and q* ≤ K·2^{(1−ε)m+1} =
X^{1−ε+o(1)} (K fixed) — EXACTLY Vaughan's power-saving window. ✓

EXHAUSTIVE NUMERICS: all K ≤ 12, all reduced γ with denominator | K, all t ∈ [v₂(K), 8],
all odd k < 2^{t+1}: 39,736 cases, zero failures; q*/2^{t+1} always an odd divisor of the
odd part of K′. Lemma 7.4 is unconditionally sound.

## B4. THEOREM 7.5 (Vaughan at the middle denominators) — **PROVED, with (i) a
## CITATION-LOCATOR CORRECTION and (ii) one AUDIT-SUPPLIED mandatory step**

**(i) CITATION FORM — the quoted locator is WRONG; the inequality is standard.**
The window cites "Montgomery–Vaughan Thm 17.1: S(α) ≪ (Nq^{−1/2} + N^{4/5} +
N^{1/2}q^{1/2})(log N)^{5/2}". VERIFIED AGAINST THE PUBLISHED RECORD: Montgomery &
Vaughan, *Multiplicative Number Theory I: Classical Theory* (CUP 2007) has EXACTLY 15
chapters (1. Dirichlet series I ... 15. Oscillations of error terms; TOC confirmed from
the publisher/catalog listings this session). **There is no Theorem 17.1 in the published
book**; MNT II is unpublished and inadmissible under fail-closed citation rules. Probable
provenance of the mutation: HBP's own citation "Vaughan [17, Thm 3.1]" (their reference
17 = Vaughan's book) — already primary-verified verbatim in FABLE_U6_SECTOR_AUDIT S1(ii)
— transcribed as "Thm 17.1". CORRECT CITATION OF RECORD: R. C. Vaughan, *The
Hardy–Littlewood Method* (2nd ed.), Theorem 3.1: for |α − a/q| ≤ q^{−2}, (a,q) = 1,
  Σ_{n≤N}Λ(n)e(nα) ≪ (Nq^{−1/2} + N^{4/5} + N^{1/2}q^{1/2})(log N)^4
(log-power 4; some standard treatments give (log N)^3 for the p-sum; the window's 5/2 is
not locatable and does not matter). IMMATERIALITY OF THE LOG POWER, verified: with q* ∈
[X^{ε+o(1)}, X^{1−ε+o(1)}] the three terms give max(X^{1−ε/2}, X^{4/5}, X^{1−ε/2})·X^{o(1)}
= X^{1−min(ε/2,1/5)+o(1)}; the claimed η < min(ε/2,1/5)/2 = min(ε/4,1/10) (identity
checked numerically; matches the U8(b) digest) leaves HALF a power of X^{min(ε/2,1/5)}
of headroom — any polylog (and the ℓ¹ factor (C₀m)⁴ ≤ polylog X, and the slow arc scale
T_{m,W} ≤ m^{1/8}) is absorbed. Grade: CITED (Vaughan Thm 3.1, campaign-verified) +
REFUTED-as-located (the "MV Thm 17.1" locator must be corrected in the window file).

**(ii) THE DIOPHANTINE WRINKLE — naive application is INVALID on half the box; the
partial-summation wrapper is mandatory (audit supplies it).** Vaughan's hypothesis is
|α − a/q| ≤ q^{−2}. On an arc {θ = a/q + β, |β| ≤ T/X} the twisted frequency is
θ' = N*/q* + β, and for 2^{t+1} > (X/T)^{1/2} — i.e. t+1 > (m − log₂T)/2, the UPPER HALF
of the box — the arc radius EXCEEDS q*^{−2}: applying Vaughan directly at θ' is
unjustified there. CORRECT ASSEMBLY (standard, but load-bearing and it must be displayed):
Abel/partial summation off the exact rational. With w = ν-weight and A(Y) =
Σ_{n∈I, n≤Y}w(n)e(nN*/q*):
  Σ_{n∈I}w(n)e(nθ') = A(2X₀)e(2X₀β) − 2πiβ∫ A(Y)e(Yβ)dY ⟹
  |S(θ')| ≤ (1 + 4π|β|X₀)·sup_{Y}|A(Y)| ≤ (1 + 4πT)·sup_Y|A(Y)|,
and every prefix sum A(Y) is bounded by Vaughan AT THE EXACT RATIONAL α = N*/q* (where
|α − N*/q*| = 0 ≤ q*^{−2} holds trivially), each term monotone in length: sup_Y|A(Y)| ≪
(Xq*^{−1/2} + X^{4/5} + X^{1/2}q*^{1/2})log^4X. Cost of the wrapper: factor 1 + 4πT =
X^{o(1)} at the slow arc scale T ≤ m^{1/8} (U8(a)) — absorbed. Prime powers (Λ vs
(log n)/2·1_prime): difference ≪ X^{1/2}log²X, absorbed; the interval restriction is a
difference of two prefix sums, inside the sup; parity restriction is VACUOUS on the
ν-side (all primes > 2 are odd). CONCLUSION: sup over every captured arc of |P_C| ≤
‖χ̂_C‖₁·sup_{k odd}|S(θ + k/2^{t+1})| ≪ X^{1−min(ε/2,1/5)+o(1)} ≤ X^{1−η}. The Fourier
expansion step (P_C = Σ_k χ̂_C(k)·S(θ+k/2^{t+1})) is exact for ANY weight supported on I
— Lemma 7.2's odd support guarantees Lemma 7.4 applies to EVERY term uniformly in k. ✓
If the window's internal text applied Vaughan naively at θ' with β ≠ 0, that step was
incomplete on the upper half-box; the theorem STANDS via this audit's route. Grade of the
P_C bound: **PROVED** (audit-completed assembly).

**(iii) THE B_C CASE — scrutinized as ordered; it does NOT break, and is in fact
STRONGER.** B_C(θ) = (W/φ(W))Σ_{n∈I odd}ξ_C(n)e(nθ). Here the parity factor is NOT
vacuous (all odd n, prime or not). Structure verified: G := 1_{odd}·ξ_C on Z/2^{t+1}
still satisfies the sign-flip G(n+2^t) = −G(n) (parity of n+2^t = parity of n for t ≥ 1;
t ≥ εm ≥ 1 ✓) ⟹ odd support persists (numerically confirmed); ‖Ĝ‖₁ ≤ ‖1̂_odd‖₁‖χ̂_C‖₁ =
‖χ̂_C‖₁. Each Fourier term is a GEOMETRIC SUM over the consecutive integers of I at
frequency γ' = N*/q* + β: |Σ_{n∈I'}e(nγ')| ≤ min(|I|, ½‖γ'‖^{−1}) for EVERY subinterval
I' ⊆ I (partial sums included — no Abel wrapper even needed). Since N*/q* is reduced
with q* ≥ 2 : ‖N*/q*‖ ≥ 1/q*, so ‖γ'‖ ≥ 1/q* − T/X ≥ (1/(2q*))(1 − o(1)) (as q* ≤
2KX^{1−ε} ≪ X/T) ⟹ geometric sum ≪ q* = O_W(2^{t+1}) = O_W(Q) — the window's
"geometric-sum O(Q) partial sums" claim VERIFIED — and |B_C| ≪_W m^{O(1)}X^{1−ε} ≤
X^{1−η} with a FULL ε of saving (vs ε/2 for P_C). The mixed and model quadrants are
safe. Grade: **PROVED**.

## B5. THEOREM 7.6 (assembly) — **PROVED modulo banked inputs (cross-referenced)**

Per masked pair-correlation at label (A,B), Lemma 7.1 splits the arc integral into the
untwisted sector + 15 twisted sectors, in each of the four quadrants of gḡ = νν − νβ −
βν + ββ (signs +,−,−,+ — re-derived, it is just the expansion of the centered weight).
  • UNTWISTED: (1/16)·(fixed-modulus matching). Input = BANKED U3(a)/U5/U8(a) machinery
    (all four quadrant constants equal on q | 2W arcs; Selberg fixed-modulus PNT-APs +
    Ramanujan assembly + overlap kernel J). Cross-referenced, not re-audited. The
    four-way cancellation (+1 −1 −1 +1)·(same main term) = 0 kills the centered main
    term per shift; what survives matching is (1/16)Σ_box S_{2W}(h_Q)·J for the
    uncentered νν normalization — the theorem's displayed main term. The 2-adic factor:
    h_{A,B} is always EVEN (positions ≥ 1), so the q | 2W (even-q) arcs are REQUIRED —
    consistent with the U5(d) Q-erratum catch; the S_{2W} notation is the correct one. ✓
  • TWISTED: per label and sector, |∫_M P_C·P̄·e(−hθ)dθ| ≤ sup_M|P_C|·sup|P̄|·meas(M)
    ≪ X^{1−η}·X·X^{−1+o(1)} = X^{1−η+o(1)} (sup|P̄| ≤ Σν ≪ X Chebyshev; meas(M) =
    O_W(T/X) = X^{−1+o(1)}); same for the B-quadrants by B4(iii). Total: 15 sectors ×
    O(m⁴) labels (C(m,2)C(m−2,2) ≈ m⁴/4; shift multiplicity r_m(h) ≤ 3 [U8(c)] keeps
    label↔shift bookkeeping bounded) × X^{1−η+o(1)} = m⁴X^{1−η+o(1)} = o(Xm⁴)·X^{−η/2}.
    The window's accounting line "X^{1−η} each × O(m⁴) pairs × arc measure O(X^{−1})"
    VERIFIED with the correct reading (the X^{−1} measure is already inside the
    per-label X^{1−η}; the total is o(Xm⁴) with X^{−η+o(1)} to spare). ✓
SCOPE (load-bearing, restated): the theorem as proved is for the UNLAYERED masked
object on the captured (fixed-modulus, slow-scale) major arcs, labels in the box J_ε.
Layers/endpoints = Lemma 8.4 (open); minor arcs = Lemma 8.3 (open).

## B6. BOX DENSITY (1−2ε)⁴ + O_ε(m^{−1}) — **PROVED**

Labels with all four endpoints in J_ε: C(J,2)·C(J−2,2) with J = |J_ε ∩ Z| = (1−2ε)m +
O(1), over C(m,2)·C(m−2,2) total: ratio = (1−2ε)⁴(1 + O_ε(1/m)). Elementary; numerics
at m = 50..400, ε = 0.05..0.15 confirm |ratio − (1−2ε)⁴| < 8/m throughout. As ε → 0 the
captured label density → 1 — the "positive density, tending to full" claim of §126. ✓

## B7. SCOPE CHECK AGAINST W16-TM — **COMPATIBLE; the exact statement**

Where does the Thue–Morse witness live? THREE independent compatibility mechanisms,
each sufficient:
  (1) LABEL SCOPE: the theorem's twist characters come from box labels, so t = max C ∈
      J_ε always. TM's character is χ_{[m]} (C = {1..m}, t = m > (1−ε)m) — an ENDPOINT
      character the box never produces. The 7.4 mechanism would fail for it (q* ≈ 2^{m+1}
      ≈ 2X is beyond Vaughan's range: N^{1/2}q^{1/2} ≥ X) — and is never asked to work.
  (2) INPUT CLASS: W16-TM proves the twist sectors cannot be closed by measure/L²/sup
      analysis ALONE. Theorem 7.5 consumes Vaughan — i.e. the ARITHMETIC of primes
      (bilinear/Type-II structure of Λ) — precisely the input class W16 exempts. For the
      TM FIELD t_m there is no ν to Vaughan-ize: the theorem makes no claim about it.
  (3) FREQUENCY LOCATION (quantitative, this audit): TM's twist mass is provably
      MINOR-ARC. At every rational a/q (q odd, the fixed-modulus arc centers), the TM
      generating product satisfies |Π_{a≤m}(1−e(2^a·a₀/q))| ≤ (√3)^m — per-digit
      geometric-mean base ≤ √3, maximum attained at q = 3 (verified numerically over
      q ≤ 23, m = 48; max base 1.732051 = √3 exactly). So sup over captured arcs of the
      TM sum is ≤ X^{log₂√3} = X^{0.7925}, and per shift the TM major-arc correlation
      mass is ≤ sup²·meas(M) = X^{1.585}·X^{−1+o(1)} = X^{0.585+o(1)} = o(X). TM's
      Θ(m⁴·2^m) sector discrepancy (W16) therefore sits ENTIRELY on the minor arcs —
      exactly the region Theorem 7.6 does NOT touch.
EXACT COMPATIBILITY STATEMENT OF RECORD: "The middle-box theorem closes captured
major arcs for box-label twist characters using prime-arithmetic input; W16-TM shows the
complementary minor-arc twist mass can be Θ(m⁴) at exact L² normalization for adversary
fields and box-independent characters. No overlap, no contradiction; together they
LOCALIZE the surviving difficulty to minor arcs with arithmetic input mandatory." ✓

## B8. LEMMAS 8.3 / 8.4 (displayed remainders) — **GAP (correctly quarantined open);
## quantifier hygiene audited**

Lemma 8.3 (minor Walsh remainder W_{ε,m} + high-F scalar term) and Lemma 8.4
(layer/endpoint bridge, (80)-window w_j endpoint weights, iterated j→ℓ→d limits) are
DISPLAYED as open, not claimed — grading them GAP is correct and honest. Hygiene
findings on the displays as digested:
  (a) REQUIRED quantifier order (verified coherent with the banked assembly): for every
      fixed (ε, ℓ, j): limit in m(=d−2) FIRST, with all constants C(ε, ℓ, j) independent
      of m; THEN the smoothing/endpoint parameter, THEN ℓ (model level), with the box
      complement absorbed by ε → 0 OUTSIDE the m-limit. The box-complement loss is
      O(ε)·m⁴ labels × the BANKED batch-2 per-shift sieve majorant (uniform in the
      shift, ≪_W 1 + H/φ(H)) ⟹ limsup_m [complement]/m⁴ ≤ C_{W_ℓ}·ε — legitimate,
      PROVIDED ε is sent to 0 at fixed ℓ before ℓ grows. FLAG (hygiene, not defect):
      because C_{W_ℓ} depends on ℓ, the sector file MUST either display ε = ε_ℓ chosen
      after ℓ (with C_{W_ℓ}·ε_ℓ → 0) or keep the iterated order ∀ℓ∀ε explicit. Under
      the e_W/c_W² ratio discipline (U7), the same choice must survive the c_ℓ²
      quantile floor: ε_ℓ ≤ c_ℓ²·δ_ℓ/C_{W_ℓ} is the safe display.
  (b) AMBIGUITY FLAGGED: "iterated j→ℓ→d limits" is order-ambiguous as written (listed
      order vs nesting order). The only hygienic reading: d → ∞ INNERMOST (at fixed
      j, ℓ), then ℓ, then j (or j before ℓ if the w_j weights are ℓ-free) — each limit's
      hypothesis depending only on parameters still fixed. The window file must pin this.
  (c) LAYER-BRIDGE CONSTRAINT (inherited, load-bearing): 8.4 may NOT consume a
      two-prime DMR layer swap — the U8(a) caveat is quantitative (loses m·τ_m ≍
      m^{1−2η₀} ↛ 0 at η₀ ≤ 0.17). The bridge must route via one-sided/averaged
      mechanisms (κ-layer removal on ONE factor + endpoint weights), as the U8(a)
      construction does. Any 8.4 draft that swaps layers inside the prime-PAIR term
      fails closed.
  (d) The endpoint weights w_j must be displayed summable uniformly in d (Σ_j w_j ≪ 1)
      and the (80)-window support must stay inside J_{ε/2} so that B4's mechanism
      applies verbatim on the widened box. No other hidden quantifier risks found.

## B9. VERDICT — **BANK the middle-box four-mask theorem** (as scoped) + register the
## mechanism of record

  • Lemma 7.1 PROVED. Lemma 7.2 PROVED (support + coefficient formula + ℓ¹; numerics).
    Lemma 7.4 PROVED (parity argument verified; hypothesis t ≥ v₂(K) load-bearing with
    explicit counterexample; 39,736-case exhaustive check). Box density PROVED.
  • Theorem 7.5 PROVED with two audit adjustments now part of the record: (i) citation
    corrected to Vaughan, The Hardy–Littlewood Method 2nd ed., Thm 3.1 ("Montgomery–
    Vaughan Thm 17.1" REFUTED as a locator — the published MNT I has 15 chapters; the
    5/2 log-power is unlocatable and immaterial, headroom = half a power of X^{ε∧2/5});
    (ii) the partial-summation-at-the-exact-rational wrapper is MANDATORY on the upper
    half-box (arc radius exceeds q*^{−2} there) and is supplied in B4(ii). B_C case
    scrutinized: does not break; full-ε saving via geometric sums (B4(iii)).
  • Theorem 7.6 PROVED modulo banked inputs (fixed-modulus matching U3a/U5/U8a;
    four-way (+,−,−,+) cancellation; o(Xm⁴) accounting re-derived with X^{−η+o(1)} to
    spare). SCOPE: unlayered masked object, captured slow-scale arcs, box labels.
  • BANKED STATEMENT OF RECORD (the theorem): on the label box J_ε (density (1−2ε)⁴ →
    1), ALL FOUR digit masks and all prime/model constants are matched on the captured
    major arcs: masked centered major-arc term = o_{W,ε}(Xm⁴); untwisted main term
    (1/16)Σ_box S_{2W}(h)·J. First defeat of the Walsh-twist obstruction (W16-compatible
    because it spends ARITHMETIC input, and only on major arcs).
  • MECHANISM OF RECORD, registered for the endgame: **"TWISTS ARE MINOR-ARC OBJECTS"**
    — a nonempty box character moves every captured frequency to a reduced denominator
    divisible by 2^{t+1} ∈ [X^ε, X^{1−ε}] (Lemma 7.4), where Vaughan bites; the Walsh
    corrections cannot contaminate fixed-modulus arcs.
  • Erdős #9 remains OPEN; nothing here claims otherwise. Literal-bulk fraction closed
    by this theorem: 0 (it is a major-arc + label-density statement; R-MINOR ⟺ Lemma R
    unchanged). Dial untouched.

## B10. CAN THE SAME TRICK BITE ON MINOR ARCS? — honest map for the strike spec

The question ordered: the twist moves θ by k/2^{t+1}; on minor arcs what does Vaughan
give? Findings (derived this audit, graded):
  (1) TWISTING NEVER HURTS, AND 7.4 GENERALIZES (PROVED): for θ near ANY approximant
      a′/q′ with v₂(q′) ≤ t (K = q′ now growing), the twisted frequency has reduced
      denominator q* with 2^{t+1} | q*: the LOWER bound q* ≥ 2^{t+1} ≥ X^ε is
      K-INDEPENDENT. Consequence: **P_C has NO major arcs at all** — its large-value
      set is the translate of the untwisted arc structure to the level-2^{t+1} dyadic
      spine (θ ≈ rational − k/2^{t+1}), of total measure ≤ m^{O(1)}·2^{t+1}/X ≤
      X^{−ε+o(1)}. The trick extends verbatim to narrow intermediate pockets q′ ≤
      X^{ε/2}, radius m^{O(1)}/X (the Abel wrapper's validity range), with saving
      X^{1−ε/4+o(1)}.
  (2) THE EXACT OBSTRUCTION ON GENUINE MINOR ARCS (PROVED failure shape, matches the
      banked U5(d) wall): the twisted-sup route bounds ∫_{minor}|P_C||P̄|-type mass by
      sup·L¹, and per unit measure the untwisted companion carries L²-scale X^{1/2+o(1)}
      ≫ any X^{1−η} sup saving × X^{−1/2}: sup-based accounting only wins where measure
      ≈ X^{−1}. On the measure-≈1 minor region the q-cancellation wall reappears
      EXACTLY (measure q/X × sup² X²/q — q cancels); twisting is neutral there: for
      wide |β| the wrapper costs |β|X and Vaughan on θ′ generic returns the same
      (log X)^8-stopping chain. No free minor-arc extension exists. This is consistent
      with (and now mechanistically explains) W16/W17: the surviving object needs
      prime-vs-model dispersion, not repositioned sup bounds.
  (3) THE TRANSFORMATION LEVER (new; register for the spec): by (1), the C-sector
      minor-arc mass REDUCES, up to m^{O(1)} ℓ¹ constants + the wide-β transfer cost,
      to UNTWISTED masked-|P| mass on the level-2^{t+1} middle dyadic spine, t+1 ∈
      [εm+1, (1−ε)m+1] — the exact territory of the banked narrow-spine closure (U5(c):
      levels εm ≤ r ≤ (1/2−ε)m closed at narrow radius) and the U8(d) complete grid
      (exact lift, all levels ≥ m²polylog). REMAINING EXACT GAP for R-minor's twist
      sectors, in spine coordinates: (a) spine levels r ∈ ((1/2−ε)m, (1−ε)m] at natural
      radius X^{−1} on the true masked object; (b) the wide-β regime (|β| > m^{O(1)}/X)
      — needs Gallagher/L² treatment against the shift-family weight Γ_C(θ) =
      Σ_{labels ⊇ C}e(−h_{A,B}θ), |Γ_C| ≤ m^{4−|C|}, i.e. bilinear dispersion in the
      label aspect; (c) the genuine minor core — unchanged, provably arithmetic. STRIKE
      SPEC DIRECTION: Vaughan Type-I/II bilinear on the twisted ν against the shift
      family (§126 endgame note), zones: narrow pockets DONE (this mechanism), middle
      spine EXTEND (upper half + natural radius), genuine minor = the arithmetic
      dispersion core where W16/W17 live.

(End of audit. Numerics: /private/tmp/claude-501/-Users-john-arc/b3ba2db7-c59e-4af1-861e-81f8e4888f7c/scratchpad/u8_walsh_check.py — 8/8 PASS. Vault only.)
