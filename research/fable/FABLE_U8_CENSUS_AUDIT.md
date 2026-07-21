# FABLE_U8_CENSUS_AUDIT — Audit C: census, multiplicity, grid spine, phase-alignment [U8(c,d,e)]
(2026-07-21. Auditor window, fail-closed. Subject: FABLE_BATCH3_TRIAGE.md §U8(c)/(d)/(e)
+ MATH_NOTES §126. Window source files not in vault — every claim RE-DERIVED from scratch
and checked numerically; nothing consumed on trust. Banked/under-audit elsewhere (carry
refutation, ternary lift, U5 cross/model closure, U6 walls/HBP, U7 finite-hash/Romanoff
tail) cross-referenced only, per instructions. Numerics:
/private/tmp/claude-501/-Users-john-arc/b3ba2db7-c59e-4af1-861e-81f8e4888f7c/scratchpad/u8_census_check.py
— all checks PASS. §94 discipline observed: no identification adopted without independent
derivation.)

## C1. THE 80/27 EQUAL-LAYER CENSUS [91m window] — VERDICT: **PROVED** (full chain
## re-derived + triple numerical confirmation; one digest-level notation gloss FLAGGED)

SETUP RE-DERIVED. Shift h = 2^{b₁}+2^{b₂}−2^{a₁}−2^{a₂}, x uniform on the cube,
y = x + h as integers.
(i) ADD-BLOCK: adding 2^u to x with initial 1-run length k at u (bits u..u+k−1 = 1,
bit u+k = 0) turns the run off and bit u+k on: weight change 1−k, probability
2^{−k−1}, k ≥ 0 geometric. VERIFIED by exact enumeration (m = 14, all 2^14 states):
P(Δwt = 1−k) = 2^{−k−1} exactly, k = 0..12. ✓
(ii) SUBTRACT-BLOCK: subtracting 2^u with 0-run length k: borrow flips bits u..u+k−1
to 1, bit u+k to 0: change k−1, census 2^{−k−1}. VERIFIED by exact enumeration
(m = 14) AND by the complement symmetry (subtract on x ≡ add on x̄). ✓
(iii) DISJOINTNESS/EXCEPTIONAL BOUND: each block's run extends upward from its base;
blocks interact only if some run reaches the next base, P(run ≥ L) = Σ_{k≥L}2^{−k−1}
= 2^{−L} EXACTLY; union over the four blocks ≤ 4·2^{−L}. ✓ (Also y < 0 global-borrow
events: 0 at the tested geometries.)
(iv) EQUAL-WEIGHT CONDITION: total change = (1−k_{b₁})+(1−k_{b₂})+(k_{a₁}−1)+(k_{a₂}−1)
= 0 ⟺ k_{b₁}+k_{b₂} = k_{a₁}+k_{a₂}. ✓ As stated.
(v) THE CENSUS SERIES: four iid geometric(2^{−k−1}) variables; convolution
P(k₁+k₂ = s) = (s+1)2^{−s−2} (verified exactly s = 0..5); hence
  P(equal layer) = Σ_{s≥0}[(s+1)2^{−s−2}]² = (1/16)Σ_{s≥0}(s+1)²4^{−s}.
Generating function Σ(s+1)²x^s = (1+x)/(1−x)³ at x = 1/4 = (5/4)/(27/64) = **80/27**
(exact rational arithmetic) ⟹ census = (1/16)(80/27) = **5/27**. ✓
(vi) INTENDED SWAP = the s = 0 stratum (all four runs length 0, i.e. x_{a}=1, x_{b}=0,
y = bit-flip, carry-free — verified as an assert in the enumeration): census 1/16
exactly. Ratio (5/27)/(1/16) = **80/27**; alias fraction of equal-layer mass =
1 − 27/80 = **53/80**. All exact. ✓ Conclusion "only 27/80 of equal-layer mass is the
intended swap ⟹ the equal-digit-sum projector repair fails" FOLLOWS: conditioning on
equal layer leaves majority (53/80) alias mass. PROVED.

NUMERICS (three independent confirmations):
- m = 20 exact enumeration (2^20 states), A = {2,7}, B = {12,17}, Δ = 5:
  P(eq) = 0.18769 vs 5/27 = 0.18519 — inside the 4·2^{−5} exceptional budget;
  intended = 0.06250 = 1/16 EXACTLY (carry-free, no truncation error). ✓
- m = 20 interleaved A = {2,12}, B = {7,17}: 0.18692 — census is order-independent. ✓
- 72-bit register Monte Carlo, Δ = 16, N = 2·10⁶: P(eq) = 0.185087 vs 0.185185
  (0.36σ); intended = 0.062504; conditional intended fraction 0.33770 vs 27/80
  = 0.33750. ✓✓

★★ THE 53 CROSS-CHECK (the prompt's requested documentation) — EXACT CONSISTENCY OF
TWO INDEPENDENT WINDOWS' CONSTANTS:
  alias mass = census − intended = 5/27 − 1/16 = (80−27)/432 = **53/432**,
and U5's balanced-carry expansion (§123, windows 5-9) claims per-label alias mass
  Σ_{r≥1}(r+1)²2^{−2r−4} = 53/432.
These are THE SAME SERIES: the equal-layer census Σ_{s≥0}(s+1)²2^{−2s−4} has s = 0
term = 1/16 = the intended swap and s ≥ 1 tail = the balanced-carry alias mass —
verified in exact rational arithmetic (partial sums to s = 120, agreement < 10⁻⁶⁰).
The two windows computed the same object in different coordinates (per-label carry
expansion vs equal-layer conditioning) and their constants interlock exactly:
53/432 = (53/80)·(5/27); alias/intended = (53/432)/(1/16) = 53/27 (U5's
"majority-alias" ratio ✓); labelled contamination (53/432)·|Q_m| = (53/432)(m⁴/4) =
53m⁴/1728 (U5's constant ✓). This is a genuine independent cross-validation, not a
shared derivation.

⚠ FLAG (notation gloss, no content damage): the triage line "exact infinite census
Σ_s C(2s+2,s+1)-run computation" does NOT literally evaluate to 5/27 under the natural
weighting: Σ_s C(2s+2,s+1)16^{−s−1} = 2/√3 − 1 ≈ 0.15470 ≠ 5/27 ≈ 0.18519 (computed).
The correct census series is the (s+1)²-form above. Whatever bookkeeping the window
used internally, the BANKED formula must be Σ_{s≥0}(s+1)²2^{−2s−4} = 5/27; the
central-binomial phrasing should not be carried into the notes. All downstream
constants (5/27, 80/27, 53/80, 53/432) are correct and verified.

## C2. EXACT SHIFT-MULTIPLICITY CLASSIFICATION [91m window] — VERDICT: **PROVED**
## (template mechanism independently re-derived; exhaustive enumeration m = 8..16;
## count formulas pinned by polynomiality)

OBJECT: labels = ordered pairs (A,B) of disjoint 2-subsets of {0..m−1}; M_m = 6C(m,4);
r_m(h) = #labels with 2^{b₁}+2^{b₂}−2^{a₁}−2^{a₂} = h.

(i) STRUCTURE RE-DERIVED (audit's own route): each label is a signed-binary
representation of h with exactly four nonzero digits ±1 at DISTINCT exponents, two of
each sign (distinctness from A∩B = ∅, a₁≠a₂, b₁≠b₂; in particular h ≠ 0 — confirmed:
h = 0 unattained at every tested m). Multiple representations arise only from the
digit-splitting identities 2^{x+1}−2^x = 2^x and 2^{x+2}−2^{x+1}−2^x = 2^x applied to
a low-weight core. The multiplicity-3 class is exactly h = ±(2^s+2^t) (weight-2,
equal signs), whose three (2,2)-signed representations are the three templates:
  −(2^s+2^t) = [−2^s−2^{t+2}+2^{t+1}+2^t] = [−2^{s+1}−2^{t+1}+2^s+2^t]
             = [−2^{s+2}−2^t+2^{s+1}+2^s]   (split one digit twice / each once / other twice).
Verified against the enumeration's multiplicity-3 fibers, e.g. m = 10, h = −72
= −(2³+2⁶): labels (A,B) = ({3,8},{6,7}), ({4,7},{3,6}), ({5,6},{3,4}) — precisely
the three templates; same for h = −129 = −(2⁰+2⁷). ✓
(ii) ENUMERATION (exhaustive, m = 8..16, all 6C(m,4) labels): max_h r_m(h) = 3 at
EVERY m ✓; multiplicity counts match the claimed formulas EXACTLY at all nine m:
  n₃ = (m−4)(m−5), n₂ = (m−4)(m²−6m+11), n₁ = (m−1)(m³−13m²+66m−112)/4
(m = 8: 168/108/12 … m = 12: 1474/664/56 … through m = 16). ✓
(iii) IDENTITIES — ALGEBRAIC (sympy polynomial arithmetic, exact):
  n₁ + 2n₂ + 3n₃ ≡ 6C(m,4) = M_m  and  n₁ + 4n₂ + 9n₃ ≡ M_m + 2(m−4)²(m+1)
as polynomial identities in m ✓; AND both confirmed against the raw enumeration
tallies Σr, Σr² at every m = 8..16. ✓
(iv) PINNING ARGUMENT (upgrades enumeration to proof of the formulas): the three
counts are polynomials in m of degree ≤ 4 for m ≥ 8 (template/coincidence constraints
involve only bounded exponent offsets, so the fibers are counted by integer tuples in
a fixed system of bounded-offset inequalities — polynomial once m clears the largest
template extent). Nine consecutive agreement points m = 8..16 over-determine a
degree-4 polynomial by 4 points. Combined with the template derivation of r ≤ 3 in
(i), the classification is PROVED. Near-Sidon data of record for Route II:
Σr² = M_m(1 + o(1)) — the label map is injective on all but O(m³) of the m⁴ mass.

## C3. COMPLETE-GRID LIFT SPINE [66m window, U8(d)] — VERDICT: **PROVED AS
## RECONSTRUCTED** (elementary chain fully re-derived; the window's own "(8.5)"
## numbering unavailable — flag CONDITIONAL only on the identification of its
## parameter names, not on any mathematics)

(i) LEMMA 8.1 (grid L² identity) — PROVED, standard: for Q(θ) = Σ_{n<H}c_ne(nθ),
  Σ_{a<q}|Q(a/q+β)|² = Σ_{n,n'}c_n c̄_{n'}e((n−n')β)·[q·1_{q|n−n'}]
  = q Σ_{r mod q}|Σ_{n≡r}c_ne(nβ)|².
Verified numerically (H = 60, q = 7, random complex c: relative error 4·10⁻¹⁵). ✓
Per-class Cauchy–Schwarz: each class has ≤ H/q+1 support points ⟹
Σ_{a<q}|Q(a/q+β)|² ≤ q(H/q+1)Σ|c|² = (H+q)Σ|c|². Verified. ✓ NO prime input, no Gram.
(ii) DISJOINTNESS: arcs a/q ± R/(qH), same-q spacing 1/q; disjoint iff 2R/(qH) < 1/q
⟺ R < H/2; R ≤ H/4 gives factor-2 margin. ✓ (Needed only within a level; levels are
summed, not unioned.)
(iii) ASSEMBLY — RE-DERIVED (this fixes the audit-prompt's own arithmetic worry):
integrating (i) over the union S(q;R) of q arcs of radius R/(qH):
  ∫_{S(q;R)}|P̃|² ≤ 2(R/(qH))·(H+q)Σ|f|² = (2R/q + 2R/H)·Σ|f|².
KEY POINT: (2R/(qH))·q = 2R/H — the second term is q-INDEPENDENT and H⁻¹-small, NOT
2Rq/H. With sup|G̃|² ≤ C(m,2)² ≍ m⁴/4 and the normalization 2^{−m}Σ|f|² ≍ m
(f = ν−β: |ν|² ≍ m²/4 on primes of density ≍ 1/m), each dyadic level contributes
  2^{−m}∫_{S(q;R)}|P̃|²|G̃|² ≪ Rm⁵/q + Rm⁵/H,
and summing ≤ m dyadic levels q ∈ [Q, H_m] (geometric in the first term):
  ≪ **Rm⁵/Q + Rm⁶/H** — exactly the claimed assembly. ✓
(iv) CONDITIONS AND CONCLUSION: with R = R_m polylog, Q ≥ m²R_m: first term ≪ m³ =
o(m⁴) ✓; H ≍ X ≍ 2^m: second term exponentially negligible ✓; R ≤ H/4 trivially ✓.
CONCLUSION VERIFIED: every dyadic level q ∈ [m²R_m, H_m] is closed on the EXACT lift
(radius R/(qH) arcs, all numerators), by pure L² grid orthogonality — no prime input,
no Gram, m − O(log m) of the levels. Matches the triage's (2R/qH)(H+q) bound verbatim.
(v) RECONCILIATION WITH U6 PREIMAGE-GRID SAMPLING (different mechanisms, overlapping
conclusions — as instructed, cross-referenced not re-audited): U6(d)(ii) closes
radius C·4^{−m} neighborhoods of depth-r base-4 preimages of a FIXED finite target
set, for ALL depths r ≤ m−(1+ε)log₂m — including SMALL denominators 4^r, where the
U8 spine cannot go. U8(d) closes ALL numerators at every dyadic q ≥ m²R_m at radius
R/(qH) — larger by a factor ≈ R·2^m/q ≫ 1 than U6's radius in the overlap range, and
with no target-set restriction. STRONGER-WHERE: U8 for q ≥ m²polylog (coverage +
radius); U6 for q ≤ m²polylog (existence of ANY closure there, albeit ultra-narrow
and target-restricted). Together: the structured (rational-spine) part of the
exceptional set is squeezed from both ends; the surviving object remains the
unstructured minor-arc mass — consistent with the U8 frontier statement.

## C4. PHASE-ALIGNMENT LOCALIZATION [79m window, U8(e)] — VERDICT: **PROVED**
## (algebra verified line-by-line; constants safe; consistent with U5 tails)

(i) K₂ BOUND: K₂ = |Σ_{a<b}e(θ_a+θ_b)|² with Σ_{a<b}z_az_b = (S²−D)/2, S = Σz_a,
D = Σz_a², |D| ≤ m ⟹ K₂ ≤ ((|S|²+m)/2)² = (|S|²+m)²/4 — the window's +m² is pure
slack (harmless; covers diagonal-inclusive variants). Random test m = 40, 3000
samples: max ratio to bound 0.744. ✓
(ii) THE 3t²−2t−5 STEP: want |S| ≤ T^{1/4} ⟹ K₂ ≤ T. With t = √T/m:
(√T+m)²/4 + m² ≤ T ⟺ (t+1)² + 4 ≤ 4t² ⟺ 3t²−2t−5 ≥ 0 ⟺ (3t−5)(t+1) ≥ 0
(factorization verified symbolically) ⟺ t ≥ 5/3. T ≥ 4m² gives t ≥ 2 > 5/3 with
margin (at t = 2 the bound is 13T/16 < T). ⟹ {K₂ > T} ⊆ {|S| > T^{1/4}} for
T ≥ 4m². PROVED. Applied to T = m³/L this requires L ≤ m/4 — a condition the notes
should carry (satisfied in all intended uses, L = polylog).
(iii) I₀/CHERNOFF TAIL: I₀(λ) = Σ(λ/2)^{2k}/(k!)² ≤ Σ(λ/2)^{2k}/k! = e^{λ²/4}
termwise ((k!)² ≥ k!) — verified numerically λ = 0.1..15. Haar-independent
coordinates: E e^{λℜ(Se^{−iα})} = I₀(λ)^m ≤ e^{mλ²/4}; Chernoff at λ = 2r/m:
P(ℜ(Se^{−iα}) > r) ≤ e^{−r²/m}. 8-direction union: |S| > r ⟹ some direction exceeds
r·cos(π/8) ⟹ meas{|S| > r} ≤ 8e^{−cos²(π/8)r²/m} ≤ 8e^{−0.85r²/m} — the claimed
8e^{−r²/4m} is a SAFE weakening (factor > 3 of slack in the exponent). ✓
(iv) CONCLUSION: {K₂ > m³/L} ⊆ {|S| > (m³/L)^{1/4}}, measure ≤ 8e^{−√(m/L)/4}
(exponent bookkeeping: r² /4m = √(m³/L)/(4m) = √(m/L)/4 ✓). PROVED.
(v) CONSISTENCY WITH U5 MULTITORUS TAILS: U5's meas{|S_m| ≥ t} ≤ 4e^{−t²/2m} is the
J = 4 direction count with cos²(π/4) = 1/2 — same I₀ mechanism, different
union/projection trade; both valid; neither contradicts the other (U8's stated
constant is deliberately conservative). ✓ The hard core is thereby an exponentially
small phase-alignment event, and the Dirichlet-kernel witness (U8 triage) shows L²
alone cannot clear it there — consistent with the U6 adversary walls.

## VERDICT SUMMARY
- C1 (80/27 census): **PROVED**; ★ the 53-cross-check (5/27 − 1/16 = 53/432 = U5's
  balanced-carry series, same series different coordinates) DOCUMENTED — bank it as
  the census/carry-expansion consistency lemma. One notation gloss flagged
  (central-binomial phrasing evaluates to 2/√3−1, not 5/27 — bank the (s+1)² form).
- C2 (r ≤ 3 + n₁/n₂/n₃ + Σr²): **PROVED** (templates re-derived, m = 8..16 exhaustive,
  polynomial pinning). Route II near-Sidon input is safe.
- C3 (complete-grid lift spine): **PROVED AS RECONSTRUCTED** — every mathematical
  step re-derived; the assembly's Rm⁶/H term traced to the exact algebra
  (2R/(qH))(H+q) = 2R/q + 2R/H; conditions Q ≥ m²R_m, R ≤ H/4, H ≍ 2^m verified
  sufficient. Residual caveat: the window's internal "(8.5)" list could not be
  compared verbatim (file not vaulted) — if it surfaces, check it names exactly
  {R ≤ H/4; Q ≥ m²R_m; q ≤ H_m; sup|G̃| ≤ C(m,2); 2^{−m}Σ|f|² ≪ m}.
- C4 (phase-alignment localization): **PROVED**; carry the side condition L ≤ m/4
  (equivalently T ≥ 4m²) into the notes.
No contamination of banked items found; no dial-relevant content. Vault only.
