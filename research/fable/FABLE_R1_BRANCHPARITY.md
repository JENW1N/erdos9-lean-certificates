# FABLE_R1_BRANCHPARITY — R1: the branch-parity residue lemma, PROVED
(2026-07-20, session b3ba2db7, task R1 of the §85 R-strike. Sources read in full:
FABLE_T1TWIST_P1.md (§0 machinery, (D1)/(D3), Theorems 1–3), FABLE_CUSP_F1.md,
FABLE_CUSP_F3.md (§0 model, §2 valuation law, §4 the 4/4 + 480/480 numerics),
FABLE_CUSP_VERDICT.md, MATH_NOTES §85. Numerics: fresh independent evaluator
`r1_branchparity_check.py`, archived output `r1_branchparity_out.txt` (session
scratchpad) — Fraction-exact symbolic checks + full-object FFT dynamic checks,
no code shared with `f3_cusp.py` / `t1twist_probe.py`. Grades fail-closed:
PROVED / GAP / REFUTED.)

## VERDICT: PROVED — k₁ + τ_loc ≡ 2 (mod 4) for EVERY resonant germ and EVERY cusp-hitting center. Route (a)'s single remaining model-level cancellation lemma is closed. Bonus: the Airy proximity cap is proved symbolically and germ-uniformly, v₂(ξ_loc − ξ*) = ρ+3 exactly (R5's first bullet, no longer numeric-only).

The expected "one-page 2-adic residue computation" turned out to be even less than
that: an exact renormalization identity makes the lemma structural. The completion
twist at a cusp-hitting center IS a value of the K₃-rung derivative at an odd
center — **τ_loc(x₀) = k₁(x₀/2) exactly** — so the branch sum is
k₁ + τ_loc ≡ 2k₁ ≡ 2 (mod 4) because k₁ is odd (P1 §0, banked). No germ-by-germ
computation is needed; the residue formulas below are derived anyway as an
independent second route and to pin the per-germ constants F3 observed.

## 0. Setting (verbatim from the corpus; nothing new introduced)

Resonant germ: A, A′ odd, d = A′ − A = 2^ρδ (δ odd, ρ ≥ 1), v = 2^{ρ+1}η (η odd).
Model phase (F3 §0, the closest-faithful model — SO FLAGGED, T1-ledger unchanged):

  Φ(x) = A·H₂(x) − A′·H₂(x−v),   H_s(X) = Σ_{k≥3} (−1)^{k+1} 2^{s(k−3)} X^k / k,

H = H₂, H_s′(X) = X²/(1+2^sX). Completion twist at ball center x₀:
ξ_loc(x₀) = Φ′(x₀) = A·H′(x₀) − A′·H′(x₀−v) (F3 §0). Twisted full sum
T(ξ) = S_N(Φ + ξx) = Σ_{x mod 2^N} e_{2^N}(Φ(x) + ξx).

K₃-rung objects (P1 §0, banked chain): w := 2^ρη = v/2,
K₃(Y) = A′η·J_{3,w}(Y) − δ·H₃(Y), J_{3,w}(Y) = (H₃(Y) − H₃(Y−w))/w,
k_j(θ) := K₃^{[j]}(θ) (translated Hasse coefficients). Banked parities (P1 §0,
PROVED there, for every odd θ and every resonant germ): k₁ odd, k₂ even, k₃ odd,
k_j even (j ≥ 4).

Cusp descent (P1 §2, PROVED): for v₂(ξ) = ρ+2, τ := ξ/2^{ρ+2} odd, N ≥ ρ+7:
S_N(Φ_ξ) = 2^{ρ+2}·S_{M−3}(K₃ + τY) (M = N−ρ, display (D1)); survivors are odd Y;
recentering at ANY odd θ̂ gives (D3) with γ = (k₁(θ̂) + τ)/2 (= F3's λ), and
**γ odd ⟹ ψ′ ≡ 1 (mod 2) ⟹ S = 0 exactly** (pairing — the PROVED zero branch).
γ odd ⟺ k₁(θ̂) + τ ≡ 2 (mod 4). R1 = prove this congruence for τ = τ_loc(x₀)
at every cusp-hitting center (F1 §1d / F3 §2: hits are exactly v₂(x₀) = 1).

## 1. Lemma 1 (exact renormalization identity — the whole point)

**Lemma 1.** For every resonant germ, as an exact identity of Z₂-convergent series,

  Φ(2Y) = 2^{ρ+3}·K₃(Y),   and hence   Φ′(2Y) = 2^{ρ+2}·K₃′(Y).

Consequently, for every x₀ with v₂(x₀) = 1, writing x₁ = x₀/2 (odd):

  **ξ_loc(x₀) = 2^{ρ+2}·k₁(x₁)   exactly;   i.e.   τ_loc(x₀) = k₁(x₁).**

*Proof.* Coefficientwise, 2^{s(k−3)}(2Y)^k = 8·2^{(s+1)(k−3)}Y^k, so
H_s(2Y) = 8·H_{s+1}(Y) — exact for the formal series and for their Z₂-sums
(integral coefficients, valuations → ∞). Since v = 2w with w = 2^ρη,
2Y − v = 2(Y − w), hence

  Φ(2Y) = A·H₂(2Y) − A′·H₂(2(Y−w)) = 8[A·H₃(Y) − A′·H₃(Y−w)]
        = 8[A′·(H₃(Y) − H₃(Y−w)) − 2^ρδ·H₃(Y)]      (A = A′ − 2^ρδ)
        = 8[A′·w·J_{3,w}(Y) − 2^ρδ·H₃(Y)] = 8·2^ρ[A′η·J_{3,w}(Y) − δ·H₃(Y)]
        = 2^{ρ+3}K₃(Y),

the SAME K₃ as P1 §0's banked chain (there via Φ = 2^ρG, G(2Y) = 8K₃). The
derivative identity is the chain rule: (d/dY)Φ(2Y) = 2Φ′(2Y) = 2^{ρ+3}K₃′(Y).
Substituting Y = x₁: ξ_loc(2x₁) = Φ′(2x₁) = 2^{ρ+2}K₃′(x₁) = 2^{ρ+2}k₁(x₁). ∎

**Corollary 1.1 (the e = 1 row of F3 §2's valuation law, now PROVED).** x₁ odd and
the banked parity k₁(odd) ≡ 1 (mod 2) give v₂(ξ_loc(x₀)) = ρ+2 EXACTLY on every
center with v₂(x₀) = 1: every such center is a cusp hit, τ_loc = k₁(x₁) is odd,
and this is the only input the descent needs. (This also delivers, gratis, one row
of R2.)

**Structural reading.** The cusp completion twists are not external data: they are
the germ's own next-rung derivative values at odd centers. F3's observed
coincidences are now identities: witness τ_loc(2) = k₁(1) = 31; "nearest miss"
ξ_loc(2) = +248 = −ξ*; and the branch parity is the statement that the germ meets
its own derivative on the opposite mod-4 branch from the Airy point.

## 2. Lemma 2 (center drift — k₁ mod 4 is a germ invariant)

**Lemma 2.** K₃^{[i]}(θ) ∈ Z₂ for every odd θ and i ≥ 1, and for every odd θ:

  k₁(θ+2) ≡ k₁(θ) (mod 4).

Hence k₁ mod 4 is the same at every odd center — call it k₁ mod 4, the germ's
branch invariant.

*Proof.* Integrality: by P1 §0's closed forms, v₂(H₃^{[i]}(c)) = 3(i−3) − v₂(i) ≥ 0
for i ≥ 3 and H₃^{[1]}, H₃^{[2]} are odd-denominator rationals of v₂ ≥ 0 at odd c;
the J-part's coefficients (J_{3,w})^{[i]}(θ) = (H₃^{[i]}(θ) − H₃^{[i]}(θ−w))/w =
Σ_{j≥1} (−1)^{j−1} w^{j−1} \binom{i+j}{j}-weighted H₃^{[i+j]}-terms are Z₂-sums of
integral terms (each summand has v₂ ≥ (j−1)ρ ≥ 0), so K₃^{[i]}(θ) ∈ Z₂.
Drift: Taylor with divided-difference coefficients and (F′)^{[j]} = (j+1)F^{[j+1]}
(checked on monomials, extended linearly; 2-adically convergent):

  k₁(θ+2) − k₁(θ) = Σ_{j≥1} 2^j·(j+1)·K₃^{[j+1]}(θ).

Every term is ≡ 0 (mod 4): j = 1 gives 4·K₃^{[2]}, j = 2 gives 12·K₃^{[3]},
j ≥ 3 gives 2^j | term with 2^j ≥ 8 — using only integrality. ∎

(Sharper, not needed: the j = 1 term is ≡ 0 mod 8 since k₂ is even and the j = 2
term is ≡ 4 mod 8 since k₃ is odd, so k₁(θ+2) ≡ k₁(θ) + 4 (mod 8): k₁ mod 8
alternates with θ mod 4 — exactly the 2A′ηθ dependence of §4's formula. Mod 4 is
the stable invariant, and mod 4 is all the branch criterion consumes.)

## 3. Theorem (R1) and the vanishing corollary

**Theorem R1 (branch parity).** For every resonant germ (A, A′, v) on the resonant
stratum, every center x₀ with v₂(x₀) = 1, and every odd recentering θ̂:

  **k₁(θ̂) + τ_loc(x₀) ≡ 2 (mod 4).**

*Proof.* τ_loc(x₀) = k₁(x₁) with x₁ = x₀/2 odd (Lemma 1). k₁(θ̂) ≡ k₁(x₁) (mod 4)
(Lemma 2; both odd centers). Hence k₁(θ̂) + τ_loc ≡ 2·k₁(x₁) ≡ 2 (mod 4), since
k₁(x₁) is odd (banked parity). ∎

Note the uniformity in θ̂: the congruence holds for WHATEVER odd recentering the
descent uses, so no convention has to be fixed.

**Corollary R1.1 (every cusp hit is an exact zero).** For every resonant germ,
every x₀ with v₂(x₀) = 1, and every N ≥ ρ+7:

  T(ξ_loc(x₀)) = S_N(Φ + ξ_loc(x₀)·x) = 0   exactly.

*Proof.* v₂(ξ_loc) = ρ+2 (Corollary 1.1) puts ξ_loc on the cusp stratum; (D1)/(D3)
apply (P1 §2, PROVED); λ_loc = γ = (k₁(θ̂) + τ_loc)/2 is odd by Theorem R1; the
pairing step (PROVED) kills the sum. For N < ρ+7 nothing is claimed (trivial bound
regime); numerically the vanishing is observed from N = 12 on. ∎

This is the general statement behind F3 §4 item 2 (previously 4/4 germs
symbolic-assisted + 480/480 dynamic zeros): now ALL germs, ALL cusp centers, no
sampling.

## 4. Explicit residues (second, independent derivation — and F3's constants)

Not needed for Theorem R1, but derived to cross-validate and to pin the per-germ
constants. With f = H₃′, f(θ) = θ²/(1+8θ), backward-Taylor over the gap w:

  J_{3,w}^{[1]}(θ) = (f(θ) − f(θ−w))/w = Σ_{j≥1} (−1)^{j−1} w^{j−1} f^{[j]}(θ),

with f^{[1]} = 2H₃^{[2]}(θ) = 2θ(1+4θ)/(1+8θ)² ≡ 2θ (mod 8); the j = 2 term
−w·3H₃^{[3]} = −w/(1+8θ)³ ≡ −2^ρη (mod 2^{ρ+3}); and j ≥ 3 terms have
v₂ = (j−1)ρ + 3(j−2) ≥ 2ρ+3 ≥ 5. And f(θ) ≡ 1 (mod 8) for θ odd. Hence, for every
odd θ:

  **k₁(θ) ≡ 2A′ηθ − 2^ρA′η² − δ (mod 8)**,

so mod 4 (2·odd ≡ 2):

  **k₁ ≡ τ_loc ≡ −δ (mod 4) [ρ = 1];   k₁ ≡ τ_loc ≡ 2 − δ (mod 4) [ρ ≥ 2].**

Consistency with Lemma 1's identity: evaluating the ξ_loc-numerator of F3 §2
directly at x₀ = 2x₁ gives τ_loc ≡ −δx₁² + 2A′ηx₁ − 2^ρA′η² (mod 8), which agrees
with k₁(x₁) mod 8 because x₁² ≡ 1 (mod 8). Sum: k₁ + τ_loc ≡ −2δ or 4−2δ ≡ 2
(mod 4) — Theorem R1 again, by residue computation this time.

Per-germ constants (proves F3 §4 item 1, "τ_loc mod 4 constant per germ", and
matches all four observed values): witness (243,245,4): ρ=1, δ=1 ⟹ τ_loc ≡ 3 ✓;
generic-ρ1 (7,9,12): δ=1 ⟹ 3 ✓; ρ2-germ (3,7,8): δ=1 ⟹ 2−1 = 1 ✓; ρ3-germ
(5,29,80): δ=3 ⟹ 2−3 ≡ 3 ✓. Also k₁ checks: witness k₁ = 31 ≡ 7 (mod 8) =
2·245−2·245−1 ✓; ρ2-germ k₁ = 53/69 ≡ 1 (mod 8) = 14−28−1 ✓.

## 5. Corollary (Airy proximity cap — R5's first bullet, now symbolic and uniform)

**Corollary R1.2.** Let ξ* = −2^{ρ+2}·K₃′(θ̂*) be the Airy twist (P1 Thm 3, θ̂* odd,
θ̂* ≡ θ* to working depth). Then for every resonant germ and every x₀ with
v₂(x₀) = 1:

  **v₂(ξ_loc(x₀) − ξ*) = ρ + 3   exactly.**

*Proof.* τ_loc − τ* = k₁(x₁) + k₁(θ̂*) ≡ 2·k₁ ≡ 2 (mod 4) (Lemmas 1–2, k₁ odd), so
v₂(τ_loc − τ*) = 1 exactly, and v₂(ξ_loc − ξ*) = (ρ+2) + 1. ∎

This upgrades F3 §4 item 3 (numeric, witness-only, "cap = 4") to a proved,
germ-uniform identity: at ρ = 1 the cap is 1+3 = 4, matching the exhaustive
measurement on all 262144 e = 1 centers. Consequence for P1 §6.3's graded bound:
the completion twists' 2-adic proximity depth d(ξ_loc) to the Airy core is an
absolute constant — the deep-proximity regime is 2-adically unreachable, now
symbolically, not just empirically. (The full (W-flat) statement, if R4 selects
Shape-2, still needs the weight-measure side — this corollary supplies its
proximity half.)

## 6. Numerical verification (fresh instrument, full objects, exhaustive)

Script `r1_branchparity_check.py` (session scratchpad; Fraction-exact symbolic
layer + numpy-uint64/FFT dynamic layer, written independently of the F3/P1
scripts; archived output `r1_branchparity_out.txt`). ALL CHECKS PASS:

1. **Identity ξ_loc(2x₁) = 2^{ρ+2}k₁(x₁): 700/700 exact** (Fraction equality) over
   35 germs (the 4 F3 germs, the P2-certificate germ (6829, 6887, 28), and 30
   random germs with ρ ∈ 1..5, |δ|, |η| up to 2^21, A up to 2^24, signs mixed) ×
   20 random centers each (x₁ up to 2^41, signs mixed). Same 700/700 for
   v₂(ξ_loc) = ρ+2, for the τ_loc mod-4 constants, for the k₁ mod-8 formula, and
   for k₁(1) + τ_loc ≡ 2 (mod 4).
2. **Drift lemma: 450/450** (k₁ mod 4 center-independent, centers to 2^31);
   banked parities k₁ odd / k₂ even / k₃ odd: 180/180.
3. **Dynamic zeros, EXHAUSTIVE (superseding the 480-sample requirement):** for
   the 4 F3 germs × N ∈ {15, 18, 21}, T evaluated by full-object FFT and tested
   at ξ_loc(x₀) for EVERY center with v₂(x₀) = 1 in [0, 2^N) — 8192 / 65536 /
   524288 centers per germ per N, in total **6,291,456 predicted zeros, max
   |T|/2^{(N+ρ)/2} ≤ 6.1e−16** (float noise), and v₂(ξ_loc) = ρ+2 on every single
   center. The literal 480-point replication (40 random big centers × 4 germs ×
   3 N) also run: **480/480 exact zeros.**
4. **Positive controls (instrument not degenerate):** witness N = 18:
   |T(−248)| = 4096.0 exactly (Airy, nonzero) vs |T(+248)| = 0 (zero branch);
   wrong-branch cusp twists nonzero in 54/300 samples with max ratio 10.453 (the
   known cusp-class ceiling — nonzero exactly where proximity to τ* allows).
5. **Proximity corollary:** Newton root θ* of k₂ (derivative 3k₃, odd unit) to
   2^48 for 8 germs (incl. randoms); v₂(ξ_loc − ξ*) = ρ+3 in 25/25 random centers
   per germ; witness ξ* ≡ −248 (mod 2^48) reproduced (θ* = 1, k₁ = 31 exact).

## 7. Fail-closed ledger and consequences for the R-list

- **R1: PROVED** (Theorem R1 + Corollary R1.1). Inputs consumed: P1 §0 parities,
  P1 §2 (D1)/(D3) + pairing (all PROVED in P1), and the two lemmas proved here
  from scratch. Scope: the closest-faithful model of F3 §0, as specified by the
  task — the T1-ledger identification (R3) is untouched and remains the gate to
  consuming this in (CD4).
- Bonus banked: **Corollary R1.2** — Airy proximity cap v₂(ξ_loc − ξ*) = ρ+3,
  exact, germ-uniform (discharges the proximity half of R5's first bullet
  regardless of R4's outcome; makes P1 §6.3's graded-loss depth an absolute
  constant on completion twists).
- Also banked en route: Corollary 1.1 = the e = 1 row of F3 §2's valuation law
  (one row of R2, proved rather than term-dominated).
- Refined route (a) at model level now rests on: R2 (remaining rows, mechanical),
  then R3 (the genuine gate), with R4 deciding the wiring. Nothing here moves the
  dial: **b\* = 30/13 at σ = 7/10, c\* = 2/15 stand. NO PUBLISHING — vault only.**
