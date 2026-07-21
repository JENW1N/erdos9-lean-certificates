# FABLE_TIED_V1 — Line-by-line verification of the tied-leg square-root theorem
## (external ChatGPT claim; fail-closed audit + repair; 2026-07-18)

**VERDICT: PROVED** (theorem TRUE, uniform constant C ≤ 8), **with one genuinely
false step in the claimed proof of the terminal lemma — refuted by explicit
counterexample and fully REPAIRED here.** The repaired proof is complete and
elementary; heavy exact numerics confirm every link on the FULL object
(Theorem-M discipline). Bonus: for ρ ∈ {1,2} the sum is EXACTLY 0 (stronger
than square-root); the claimed skeleton only noticed ρ=1.

Scripts: scratchpad `tied_v1_formal.py`, `tied_v1_sums.py`, `tied_v1_terminal.py`,
`tied_v1_L4.py` (session b3ba2db7).

---

## (a) Identities I1–I3 — CORRECT (exact)

- **I1** H_s′(X) = X²/(1+2^sX): one-line proof — 2^{3s}H_s′ = 2^s[(1+2^sX)^{-1} − 1 + 2^sX]
  = 2^{3s}X²/(1+2^sX). Verified formally to order 40, s = 2..7.
- **I2** H_s(2X) = 8H_{s+1}(X): numerator of H_s(2X) is literally the numerator of
  H_{s+1} at X (the middle term 2^{2s+1}X² = 2^{2(s+1)−1}X² matches); ratio of
  normalizers 2^{3(s+1)}/2^{3s} = 8. Verified formally, s = 2..7.
- **I3** J_{s,2w}(2X) = 4J_{s+1,w}(X): immediate from I2 (both sides = (8H_{s+1}(X) −
  8H_{s+1}(X−w))/(2w)). Verified 2-adically mod 2^60, 200 random (s,x,w). PASS.

## (b) Content factorization (i) — CORRECT

Φ = A·H(x) − A′·H(x−v) = −dH(x) + A′(H(x)−H(x−v)) = 2^ρ[2A′η·J_{2,v}(x) − δ·H(x)] = 2^ρG(x).
Integrality: H₂ has Z₂ coefficients (k=3: 1/3 unit; k=4: −1; k≥5: v₂ = 2k−6−v₂(k) ≥ 4),
divided differences of Z₂-coefficient series are Z₂-integral, so J and G are integral,
convergent series. Verified exactly mod 2^60, 200 random instances. PASS.

## (c) Mod-2 congruences (ii),(iii) on the FULL phase — CORRECT, all ρ ≥ 1

- G-level: the J-term carries an explicit factor 2 ⇒ G ≡ −δH ≡ x³+x⁴, G′ ≡ x² (mod 2)
  as SERIES congruences (legitimate to differentiate). Odd branch dies by the
  x ↦ x+2^{M−1} pairing (M ≥ 2; Hasse-Taylor tail 2^{2M−2} ≡ 0 mod 2^M).
- K₃ = A′η·J_{3,2^ρη} − δH₃: shift 2^ρη is even for ALL ρ ≥ 1, and H₃'s only odd
  coefficient is Z³ (k=4 coeff −2; k≥5 have v₂ = 3(k−3)−v₂(k) ≥ 6), so
  J_{3,2^ρη} ≡ Y² and K₃ ≡ Y²+Y³, K₃′ ≡ Y² (mod 2). Odd branch dies. No boundary
  failure at ρ=1 (shift 2η still even). CORRECT.
- Blow-ups G(2Y) = 8K₃(Y), K₃(2Z) = 4L₄(Z) are exact by I2/I3 (checked; the second
  needs ρ ≥ 1 so the J₃-shift is even — satisfied).

## Exact structure of L₄ (drives (d),(e)) — verified symbolically (exact rationals, all ρ ≤ 8)

L₄ = A′η·J_{4,w}(Z) − 2δ·H₄(Z), w = 2^{ρ−1}η, equals const + 2bZ + aZ² + 2cZ³ + (⋯≥Z⁴, ≡0 mod 4) with
- **a = A′η(1+24w) + O(2^7) — ODD** ✓ (claimed "a = A′η" is cosmetically off but parity right);
- **c = −δ/3 − 8A′η + O(2^7) — always ODD** (the skeleton's generic-c framing hides this);
- **b = −A′η²·2^{ρ−2}(1+16w) + O(2^7): ODD for ρ=2, EVEN for ρ≥3** (v₂([Z]L₄) = ρ−1, PASS all cases);
- ρ=1 (w odd): L₄ ≡ const + Z + Z² (mod 2), so L₄′ odd everywhere. PASS.

## (d) Terminal quadratic lemma — STATEMENT TRUE, claimed PROOF STEP FALSE, REPAIRED

**Refutation of the counting step.** The claim v₂(f′(x)−f′(y)) = 1+v₂(x−y) FAILS
whenever c is odd and x ≢ y (mod 2): f′(x)−f′(y) = (x−y)·2[a + 3c(x+y) + 2(⋯)] and
a + 3c(x+y) is EVEN for x+y odd. Counterexample f = Z²+2Z³: f′(1)−f′(0) = 8, v₂ = 3 ≠ 1.
And c IS odd in the actual application (c ≡ δ/3 mod 2). So the claimed proof of the
lemma is broken exactly on the object it must handle. The Montgomery/Theorem-M reflex
was warranted — but this time the CONCLUSION survives:

**Repaired lemma.** Let φ be any Z₂-integral convergent series with φ′ = 2g and
g′(z) odd for all z (our f: g = aZ + b + 3cZ² + 2R̃′, g′ ≡ a odd — arbitrary R̃ allowed).
Then |S_m(φ)| ≤ 2^{5/2}·2^{m/2} for all m ≥ 0. Proof:
1. (Localization) For m ≥ 4, splitting Z = u + 2^{m−2}s, s mod 4:
   S_m = 4·Σ_{u mod 2^{m−2}, g(u) even} e_{2^m}(φ(u)). (Taylor tails 2^{2(m−2)} ≡ 0 mod 2^m.)
   Parity of g(u) depends only on u mod 2 ⇒ classes live/die wholesale.
2. (Descent) On a live class ε write u = ε+2W: φ(ε+2W) = φ(ε) + 4φ̃(W) with φ̃ integral,
   φ̃′ = 2g̃, g̃(W) = g(ε+2W)/2 integral (class live), g̃′(W) = g′(ε+2W) odd — SAME class.
   Periodicity gives the exact relation: contribution = 2·e(φ(ε))·S_{m−2}(φ̃).
3. (Case analysis) g mod 2 on {0,1}: both odd ⇒ S_m = 0 (Case A); exactly one even ⇒
   |S_m| = 2|S_{m−2}(φ̃)| (Case B, exactly the √-factor); both even ⇒
   |S_m| ≤ 2(|S_{m−2}(φ̃₀)|+|S_{m−2}(φ̃₁)|) (Case C).
4. (Key rigidity — kills Case-C cascades) For x ≡ y (mod 2) the divided difference
   h(x,y) = g′(y) + (x−y)(⋯) is odd, so g̃(1)−g̃(0) = [g(ε+2)−g(ε)]/2 = h(ε+2,ε) is ODD:
   after any descent the two sub-classes have opposite parity. **Case C can occur only
   at the top level, once.** Unrolling: pure Case-B chains give |S_m| ≤ 2^{3/2}·2^{m/2}
   (base m ≤ 3 trivial, |S_m| ≤ 2^m); one top Case C gives ≤ 2^{5/2}·2^{m/2}. ∎
Numerics: 400 random f + 150 adversarial (c odd, b even, deg-8 R̃, n up to 18):
max observed ratio = 2.8284 = 2^{3/2} exactly. The b-odd-and-c-odd family (= ρ=2!) is
Case A: all 80 random instances give S_n = 0 exactly (n ≥ 4), as the repair predicts.

## (e) ρ=1 vanishing — CORRECT (and ρ=2 also vanishes, unclaimed bonus)

ρ=1: L₄′ ≡ 1 (mod 2) everywhere ⇒ S = 0 for modulus ≥ 4 (pairing at half-period). ✓
ρ=2: a, b, c all odd ⇒ g odd on both classes (g(0)≡b, g(1)≡a+b+3c ≡ 1) ⇒ Case A ⇒ S = 0.
Both confirmed by brute force on the FULL sum: all ρ=1 (N≥10) and ρ=2 (N≥12) grid points
vanish to 1e−10 relative (float floor of a 2^N-term sum).

## (f) Lift restoration (v) — CORRECT

G integral ⇒ G(x) mod 2^{N−ρ} depends only on x mod 2^{N−ρ}; e_{2^N}(2^ρt) = e_{2^{N−ρ}}(t);
hence S_N(2^ρG) = 2^ρ·S_{N−ρ}(G) exactly (N ≥ ρ; N < ρ trivial). Same bookkeeping inside
the chain: S_M(G) = 4·S_{M−3}(K₃) = 8·S_{M−5}(L₄) (M ≥ 5), with the intermediate
odd-branch annihilations at levels M and M−3.

## (g) Constant — C ≤ 8 CONFIRMED (claimed "C ≤ 8 (or 32)")

M := N−ρ ≥ 7: |S_N| = 2^ρ·8·|S_{M−5}(L₄)| ≤ 2^ρ·8·2^{5/2}·2^{(M−5)/2} = 8·2^{(N+ρ)/2}.
Wait—sharper: 8·2^{5/2}·2^{−5/2} = 8. M ≤ 6: trivial |S_N| ≤ 2^ρ·2^M ≤ 8·2^{(N+ρ)/2} iff
2^{M/2} ≤ 8 ✓. So **|S_N| ≤ 8·2^{N/2}·2^{ρ/2} uniformly in N, ρ, A, A′, η** — and by the
Case-A/B refinement the generic (ρ≥3) constant is ≤ 2^{3/2}·(chain factor), observed max
over the full brute-force grid (N ≤ 22, ρ ≤ 6, δ ∈ {±1,3,5}, η ∈ {±1,3}, A′ ∈ {1,3,7,11},
~1400 full sums): **3.9997** — the true constant appears to be 4.

## Companion sharpness claim — CONFIRMED EXACTLY

Odd branch: H′(x) = x²/(1+4x) is a 2-adic unit for x odd ⇒ pairs cancel. Even branch:
exact recursion C_M^{(s)} = 4·C_{M−3}^{(s+1)} (H_s(2Y) = 8H_{s+1}(Y)); bases C₀ = 1,
C₁ = 0, |C₂^{(s)}| = 2. Note the recursion moves s → s+1 (the claimed "C_M = 4C_{M−3}"
elides this) but terminates at C₀/C₁/C₂ regardless of s, so |Σ e_{2^N}(A·H(x))| = 2^{2N/3}
EXACTLY for 3|N — brute force: exact to 9 digits for N = 3..18, all A ∈ {1,3,5,7,11};
0 for N ≡ 1, 2·4^{(N−2)/3} for N ≡ 2 (mod 3). Pointwise √ is FALSE on the diagonal
(2^{2N/3} ≫ 2^{N/2}); the theorem lives strictly on the cross-character resonant stratum
d ≠ 0, v₂(v) = v₂(d)+1 — no Montgomery-guardrail conflict.

## Consequences for §68

The relaxed sufficient target — square-root with conductor loss 2^{θρ}, θ < 1, on the
resonant stratum — is met with **θ = 1/2, C ≤ 8 (observed 4), and exact vanishing for
ρ ∈ {1,2}**, at the level of the single tied-leg Postnikov germ H = H₂. This is the
local √-cancellation on the w₃=w₄=6 tied legs in its cleanest form. What it does NOT
yet do by itself: run the full K4 dial pipeline (that needs the statement wired back
through the ι-quotient renormalization and the family sum over strata — a separate
consumer audit before any 6-gate adjudication). No dial move claimed here.

## Verdict summary

| Step | Status |
|---|---|
| I1, I2, I3 | PROVED (exact) |
| (i) factorization + integrality | PROVED |
| (ii),(iii) mod-2 congruences incl. J-terms, all ρ≥1 | PROVED |
| (iv) L₄ form, a odd | PROVED (a = A′η(1+24w)+…, parity as claimed) |
| (iv) terminal lemma STATEMENT | PROVED (repaired; C_term = 2^{5/2}) |
| (iv) terminal lemma claimed PROOF (v₂ counting step) | **REFUTED** (f = Z²+2Z³: v₂(f′(1)−f′(0)) = 3 ≠ 1; c is odd in application) |
| (e) ρ=1 vanishing | PROVED (+ ρ=2 vanishing, new) |
| (f) lift restoration | PROVED |
| (g) constant C ≤ 8 | PROVED (observed 4) |
| Sharpness 2^{2N/3} | PROVED (exact recursion + numerics) |

**THEOREM: PROVED (with repaired terminal lemma). Fail-closed grade: PROVED.**
