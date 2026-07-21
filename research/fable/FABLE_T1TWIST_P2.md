# FABLE_T1TWIST_P2 — Independent prover P2 (Fourier route): **T1-TWIST IS REFUTED AS STATED**
## Complete twist-class classification: the bound holds with C = 8 on every 2-adic twist class EXCEPT exactly v₂(ξ) = ρ+2, where the diagonal law 2^{2M/3} is resurrected and the ratio to target grows like 2^{(N−ρ)/6} — no absolute constant exists.
(2026-07-18, session b3ba2db7. Fail-closed grade: **REFUTED** (explicit counterexamples with numbers, §5).
Scripts: scratchpad `t1twist_p2.py`, `t1twist_p2_validate.py`, `t1twist_p2_classes.py`, `t1twist_p2_mech.py`.)

Objects as in the banked theorem (FABLE_TIED_V1): H = H₂ the cubically-normalized dyadic Postnikov
germ, A, A′ odd, d = A′−A = 2^ρδ (δ odd), v = 2^{ρ+1}η (η odd, resonant stratum), Φ(x) = A·H(x) −
A′·H(x−v) = 2^ρG(x), G ≡ x³+x⁴ and G′ ≡ x² (mod 2), M := N−ρ,

  T(ξ) := Σ_{x mod 2^N} e_{2^N}(Φ(x) + ξx),   target: |T(ξ)| ≤ C·2^{(N+ρ)/2} uniformly in ξ.

Headline numbers first: the target is FALSE. sup_ξ |T(ξ)| = 2^{ρ + 2M/3 + κ(M mod 3)} ≈ 2^{(2N+ρ)/3},
attained on the single class v₂(ξ) = ρ+2; e.g. at N=20, ρ=1 (A=6829, A′=6887, v=28, ξ=978248=2³·122281)
the sum is |T| = 2^{14} EXACTLY against target scale 2^{10.5} — ratio 11.31 > 8; at N=24 the ratio is
20.91 and the growth law 2^{(N−ρ)/6} is certified across M = 9..23. Everything OFF that class is
PROVED below at C ≤ 8 with three new exact-vanishing subclasses.

---

## 0. Verification of the numerical instrument

Coefficients c_k = (−1)^{k+1}2^{2k−6−v₂(k)}inv(odd(k)) mod 2^64, Horner in uint64 (exact ring
arithmetic), phases masked to N bits are exact integers; FFT of e(Φ/2^N) gives ALL 2^N twisted sums at
once (T(ξ) = F[−ξ]); ifft(|F|²) gives ALL autocorrelations. Validation: V2's published values
reproduced to every printed digit (|T|=11569.943934 at N=20,ρ=3,A=27731,A′=35835,v=1038448; 16383.8265
at the ρ=4 worst draw); direct summation at argmax twists agrees with the FFT to 7+ digits; untwisted
ρ=1,2 sums vanish to 1e−11. The probe is exhaustive in ξ — sup_ξ is computed exactly, not sampled.

## 1. The Fourier frame: what Parseval gives (and pins)

T(·) is the finite Fourier transform of f = e_{2^N}(Φ). Parseval: Σ_ξ |T(ξ)|² = 2^{2N}.
Combined with the case-(i) vanishing below (T ≡ 0 off ξ ∈ 2^ρZ), the transform is supported on
2^{N−ρ} twists and its ℓ²-mean there is EXACTLY 2^{N+ρ} (numerics: ratio 1.0000 in every config).
So T1-twist asserted that f̂ is FLAT on its support; Parseval makes that true in mean square with
constant 1, forces C ≥ 1 in any true version, and gives the free almost-uniform statement
#{ξ : |T(ξ)| ≥ K·2^{(N+ρ)/2}} ≤ 2^{N−ρ}/K². The refutation of §4 says the flatness fails on a
sparse class: the ℓ²-mass is flat, the ℓ^∞ is not.

## 2. Autocorrelation theorem and the honest cap of the vdC route

Ψ_h(x) := Φ(x+h) − Φ(x) = h[A·J_h(x) − A′·J_h(x−v)], J_h(x) = (H(x+h)−H(x))/h (integral divided
difference). Writing A·J_h(x) − A′·J_h(x−v) = 2AηvW(x)/2^{ρ+1}·2^{ρ+1}... concretely
Ψ_h = 2^ρh[2Aη·W(x) − δ·J_h(x−v)] with W = (J_h(x)−J_h(x−v))/v integral; so with h = 2^τθ (θ odd),
Ψ_h = 2^{ρ+τ}G_h, G_h integral.

**Lemma 2.1 (odd shifts die).** For h odd, R(h) := Σ_x e(Ψ_h(x)) = 0 (M ≥ 2). Proof: mod 2,
J_h ≡ H′ + hH^{[2]} + h²H^{[3]} + h³H^{[4]} ≡ x² + x + 1 + 1 = x² + x (Hasse parities H^{[2]} ≡ x,
H^{[3]} ≡ 1, H^{[4]} ≡ 1, H^{[j]} ≡ 0 for j ≥ 5, from v₂(c_k) = 2k−6−v₂(k)); the W-term carries an
explicit 2. So G_h′ ≡ 1 (mod 2) everywhere and the half-period pairing kills the sum. ∎

**Lemma 2.2 (even shifts: terminal lemma with NO ladder).** For τ = v₂(h) ≥ 1:
|R(h)| ≤ 2^{5/2}·2^{(N+ρ+τ)/2}. Proof: h even kills the j ≥ 2 Hasse corrections mod 2, so
G_h ≡ x² (mod 2) as a series: every non-x² coefficient even. Then G_h′ has all coefficients even
(k·c_k even for every k: odd k has even c_k, even k is even), g := G_h′/2 is integral, and
g′ ≡ (x²-coeff) ≡ 1 (mod 2) everywhere since binom(k,2)c_k is even for all contributing k. The
repaired terminal lemma (V1(d)) applies AT THE TOP — differencing collapses the whole two-rung
blow-up — giving |S_m(G_h)| ≤ 2^{5/2}2^{m/2}; lift restoration R(h) = 2^{ρ+τ}S_{N−ρ−τ}(G_h). ∎
(Numerics: max over all h, all configs, of |R(h)|/2^{(N+ρ+τ)/2} = 1.41421 = 2^{1/2} — bound holds
with room; odd-h autocorrelations vanish to 1e−17.)

**Theorem 2.3 (the vdC/Fourier assembly — and its cap).** |T(ξ)|² = Σ_h e(ξh)R(h), so uniformly in ξ
|T(ξ)|² ≤ Σ_h |R(h)| ≤ 2^{N+ρ} (diagonal cluster v₂(h) ≥ N−ρ, 2^ρ terms of size 2^N)
+ 2^{5/2}·1.21·2^{(3N+ρ)/2} (Lemma 2.2 shells), i.e.

  **|T(ξ)| ≤ 2^{3/2}·2^{(3N+ρ)/4} uniformly in ξ**  (N ≥ ρ+2; trivial otherwise).

This is the best the absolute-value Fourier route can do, and the loss is REAL, not slack:
numerically Σ_h|R(h)| / 2^{(3N+ρ)/2} ∈ [1.60, 1.71] over every configuration tested (N ≤ 20,
ρ ≤ 5) — the aggregate genuinely sits at 2^{(3N+ρ)/2} ≫ C²·2^{N+ρ}, so the triangle inequality on
the inversion identity can never reach the target: the route is short by exactly 2^{(N−ρ)/4}.
Moments fare no better (Σ_ξ|T|⁴ = 2^NΣ_h|R(h)|² ≈ 2^{3N+ρ}·O(N) gives sup ≤ O(N^{1/4})·2^{(3N+ρ)/4});
subgroup-averaged vdC (shifts restricted to 2^tZ) yields 2^{N+t} + 9.7·2^{(3N+ρ)/2+t/2}, monotone
worse in t. Recovering the lost 2^{(N−ρ)/4} would require square-root cancellation in h in
Σ_h e(ξh)R(h) itself — a same-family self-similar sum (the constant term of Ψ_h is again a v-difference
of H at h) — i.e. the route closes only by becoming the direct proof. Per the task mandate: **the
Fourier route yields a strictly worse exponent (3N+ρ)/4, a power loss, not a log.** But pushing the
exact rung-folding (Fourier-side evaluation) further reveals the true situation — which is that the
target itself is false:

## 3. Exact rung-folding: the complete classification in v₂(ξ)

For v₂(ξ) ≥ ρ write ξ = 2^ρξ′, so T(ξ) = 2^ρS_M(G + ξ′x). The twist folds down the banked blow-up
ladder, each rung trading twist-depth 2 against modulus-depth 3. All congruences below are the banked
ones (G ≡ x³+x⁴, G′ ≡ x², G(2Y) = 8K₃(Y), K₃ ≡ Y²+Y³, K₃′ ≡ Y², K₃(2Z) = 4L₄(Z), L₄′ = 2g with
g′ ≡ a ≡ A′η odd); "pairing" = the V1 half-period annihilation, valid at modulus ≥ 4.

**(i) v₂(ξ) = j < ρ: T(ξ) = 0** (N ≥ ρ; else trivial ≤ 2^{(N+ρ)/2}). Proof: split x = u + 2^{N−1−j}t,
t mod 2^{j+1}. All Taylor terms of order ≥ 2 carry 2^{2(N−1−j)+ρ} ≥ 2^N (using j ≤ ρ−1, N ≥ ρ), and
v₂(2^ρG′(u) + ξ) = j exactly, so the inner sum is Σ_t (−1)^{w·t} = 0, w odd. ∎ (Numerics: identically
0, every config, every such ξ.) — NOTE: the earlier probes' "odd twists vanish" refers to THIS case
(ξ odd = v₂ 0 < ρ), not to odd ξ′.

**(ii) v₂(ξ) = ρ (ξ′ odd): |T(ξ)| ≤ 2^{5/2}·2^{(N+ρ)/2}, no vanishing.** G′+ξ′ ≡ x²+1: the EVEN
branch pairs away; recenter the odd branch x = 1+2Z:
T = 2^{ρ+1}e(·)S_{M−2}(φ), φ = λZ + aZ² + 2c₃Z³ + 4(tail), λ = (G′(1)+ξ′)/2, a = G^{[2]}(1),
c₃ = G^{[3]}(1). Since G ≡ x³+x⁴: G^{[2]} ≡ 3x+6x² ≡ x, so **a ≡ 1 odd** — the recentered germ at the
G-level is Gauss-stable. λ odd ⟹ φ′ odd ⟹ T = 0 (half the class); λ even ⟹ φ′ = 2g, g′ ≡ a odd ⟹
repaired terminal lemma ⟹ bound. ∎ (Observed: max EXACTLY 2^{3/2}·2^{(N+ρ)/2} in every config,
zero-fraction 3/4.)

**Rung 1 (exact identity).** For v₂(ξ′) ≥ 2, ξ₂ := ξ′/4: odd branch pairs away (G′+ξ′ ≡ x²), and
G(2Y) + 4ξ₂·2Y = 8[K₃(Y) + ξ₂Y], so **T(ξ) = 2^{ρ+2}·S_{M−3}(K₃ + ξ₂Y) exactly**. (Numerically: the
odd x-branch of T at cusp twists is 0 to 1e−11; T equals its even branch.)

**(iii) v₂(ξ) = ρ+1: T(ξ) = 0** (M ≥ 4). Odd branch pairs away; even branch gives content mismatch
4[2K₃ + (ξ′/2)Y] with ξ′/2 odd ⟹ derivative odd everywhere ⟹ 0. ∎ (Numerics: identically 0.)

**(iv) v₂(ξ) = ρ+3: T(ξ) = 0** (M ≥ 7). After Rung 1, v₂(ξ₂) = 1: odd Y-branch pairs away
(K₃′+ξ₂ ≡ Y²); even branch 4[L₄ + (ξ₂/2)Z] with ξ₂/2 odd ⟹ L₄′ + odd ≡ odd ⟹ 0. ∎ (Numerics:
identically 0.)

**(v) v₂(ξ) ≥ ρ+4: |T(ξ)| ≤ 8·2^{(N+ρ)/2}** — the twist-stable regime the task anticipated. After
Rung 1 and the even-branch Rung 2, T = 2^{ρ+3}e(·)S_{M−5}(L₄ + λZ) with λ = ξ/2^{ρ+3} EVEN; then
φ′ = 2(g + λ/2) with (g+λ/2)′ = g′ ≡ a odd unchanged — the terminal lemma is indeed insensitive to
arbitrary even linear twists — giving |T| ≤ 2^{ρ+3}·2^{5/2}·2^{(M−5)/2} = 8·2^{(N+ρ)/2}. Bonus at
ρ = 1: L₄′ ≡ 1 (V1(e)), so L₄′+λ stays odd and T ≡ 0 on the whole regime (observed: every class
v₂(ξ) ≥ 5 identically zero at ρ=1). At ρ = 2 the twist can flip the Case-A parity (untwisted ≡ 0
becomes nonzero ≤ bound: observed exactly 4.0 at v₂(ξ) = ρ+4, 0 deeper). ∎ (Observed max over all
these classes: 4.0000.)

## 4. THE CUSP — v₂(ξ) = ρ+2 refutes the theorem

After Rung 1 the residual twist ξ₂ is ODD: K₃′ + ξ₂ ≡ Y² + 1, the EVEN branch pairs away, and the
odd-center recentering Y = 1+2Z gives
  T(ξ) = 2^{ρ+3}·e(·)·S_{M−5}(P),  P = λZ + K₃^{[2]}(1)Z² + 2K₃^{[3]}(1)Z³ + 4(tail),
λ = (K₃′(1)+ξ₂)/2 sweeping every residue as ξ ranges over the class. Now the decisive parity flip:
from K₃ ≡ Y²+Y³ (mod 2), the [2]-Hasse is 1+3Y, so

  **K₃^{[2]}(1) ≡ 1+3 ≡ 0 (mod 2)** — the recentered quadratic coefficient DEGENERATES —

while K₃^{[3]}(1) ≡ 1 (genuine cusp: odd cubic). Contrast case (ii): the G-germ x³+x⁴ has
G^{[2]}(1) ≡ 1 (Gauss-stable). Here φ′ = 2g has g′ = 2κ + 6c̃Z + ... ≡ 0 (mod 2) — the repaired
terminal lemma's hypothesis (g′ odd) FAILS, its Case-C rigidity is void, and the Case-C cascades that
V1's repair exists to forbid run free at the diagonal pace 4-per-3-levels. λ odd (⟺ ξ₂ in one fixed
class mod 4) still gives φ′ odd ⟹ T = 0 — verified: 512/512 zeros on ξ₂ ≡ 3 (mod 4) in the probe
config, with the blow-up living entirely on ξ₂ ≡ 1 (mod 4).

**Exhaustive-in-ξ exact numerics** (every ξ mod 2^N, ~70 parameter draws, N ≤ 24, ρ ≤ 6; sup always
attained on this class; ratio := sup_ξ|T|/2^{(N+ρ)/2} depends on M = N−ρ ONLY — verified across
(N,ρ) pairs sharing M and across all draws of A, δ, η):

| M = N−ρ | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 21 | 23 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ratio | 3.923 | 4.000 | 5.226 | 5.548 | 5.657 | 7.391 | 7.846 | 8.000 | 10.45 | 11.10 | 11.31 | 15.69 | 20.91 |

Law: ratio = 2^{M/6 + κ(M mod 3)}, κ(1) = 1/3 EXACTLY (2^{(M+2)/6}: 4.000, 5.657, 8.000, 11.314 at
M = 10, 13, 16, 19), κ(0) = 0.472, κ(2) = 0.553. Equivalently

  **sup_ξ |T(ξ)| = 2^{ρ + 2(N−ρ)/3 + κ} ≈ 2^{(2N+ρ)/3}** — the diagonal exponent, resurrected.

**Explicit counterexamples (fail-closed certificates).**
- N=20, ρ=1: A=6829, A′=6887, v=28, ξ=978248 = 2³·122281: |T(ξ)| = 16384.00 = 2^{14} exactly;
  8·2^{(N+ρ)/2} = 11585.2. Kills C = 8. (FFT and direct summation agree.)
- N=22, ρ=1: A=7477, A′=7479, v=252, ξ=4006248: |T| = 45450.5, ratio 15.69. Kills C ≤ 15.
- N=24, ρ=1: A=6727, A′=6761, v=412, ξ=16397192: |T| = 121094.7, ratio 20.91. Kills C ≤ 20.
- Monotone growth 2^{(N−ρ)/6} across M = 9..23 (13 values, exact arithmetic, sup over ALL ξ):
  no absolute constant exists. **T1-twist as stated is REFUTED.**

Caveat for the ledger: the upper-bound side of the cusp law (sup ≤ C·2^{ρ+2M/3}) and the symbolic
lower-bound cascade (a greedy digit-steering induction on λ through the Case-C tree) are not proved
here; what is proved is the exact reduction to the cusp germ, the failure of the terminal hypothesis
on exactly this class, and the certificates above; the growth law is certified by exhaustive exact
computation. None of that affects the refutation, which needs only the certificates.

## 5. What survives, and what the program should do

**PROVED (this file), package "T1-twist-excised":** for all ξ with v₂(ξ) ≠ ρ+2,
  |T(ξ)| ≤ 8·2^{(N+ρ)/2},
with the sharper per-class facts: ≡ 0 for v₂(ξ) < ρ, at v₂(ξ) = ρ+1, ρ+3, and (ρ=1) all
v₂(ξ) ≥ 4 except the cusp; ≤ 2^{5/2}·2^{(N+ρ)/2} at v₂(ξ) = ρ. The bad set is ONE class of density
2^{−ρ−3}, half of it (one class of ξ₂ mod 4) also identically zero.

**Consequences for the transfer (FABLE_TIED_TRANSFER/VERDICT).** The per-ball completion of the
incomplete-window tied block generates twists ξ with Dirichlet-kernel weights ~ 1/|ξ|. Since the cusp
class contributes sup-norm 2^{ρ+2M/3} ≫ 2^{(N+ρ)/2}, a completion argument that needs the UNIFORM
bound is dead — not because the proof is missing, but because the uniform statement is false. The two
live repair routes are: (a) **cusp avoidance** — show the completion twists of the actual renormalized
block never (or with small weight) hit v₂(ξ_loc) = ρ+2 — a window-geometry/bookkeeping question of
the same nature as T1-depth, now with a concrete target; or (b) **class-averaged transfer** — the
cusp class carries only an O(2^{−ρ−3}) share of ξ's and Parseval-flat ℓ²-mass, so any consumer that
integrates |T| against ℓ²-normalized (not sup-normalized) completion weights survives; the Fourier
frame of §1–§2 (exact support + flat ℓ² + autocorrelation decay) is the right toolkit for (b).
Note V2's off-stratum map foreshadowed this: losses governed by a deeper 2-adic parameter than ρ;
the twist scan reaches that deeper stratum from inside the resonant one.

**On the task's expected case structure:** case (i) proved as expected; case (ii)-even is NOT uniformly
fine — it splits into two zero classes, one bounded class, and the cusp class where "the terminal
lemma tolerates the folded linear coefficient" fails precisely because the fold lands on an odd
residual at the K₃ rung, forcing an odd-center recentering where the quadratic Hasse parity flips;
case (ii)-odd (ξ′ odd) does NOT vanish (max exactly 2^{3/2}·2^{(N+ρ)/2}) but is safely bounded — the
"odd twists vanish" numerology in the verdict file refers to ξ odd (case (i)), not ξ′ odd.

## 6. Verdict table

| Claim | Status |
|---|---|
| Fourier route to target constant (Parseval/autocorrelation/vdC) | **GAP — provably capped at 2^{3/2}·2^{(3N+ρ)/4}** (Σ_h|R(h)| ≍ 2^{(3N+ρ)/2}, lower bound numeric, upper proved) |
| Autocorrelation theorem (R(h)=0 odd h; ≤ 2^{5/2}2^{(N+ρ+τ)/2} even h) | PROVED (no ladder needed) |
| Case (i) v₂(ξ)<ρ ⟹ T=0 | PROVED |
| v₂(ξ)=ρ: ≤ 2^{5/2}·2^{(N+ρ)/2} | PROVED (recentered terminal lemma, G^{[2]}(1) odd) |
| v₂(ξ)=ρ+1 and ρ+3: T=0 | PROVED |
| v₂(ξ)≥ρ+4: ≤ 8·2^{(N+ρ)/2} (≡0 at ρ=1) | PROVED (twist-stable terminal lemma) |
| v₂(ξ)=ρ+2: uniform square-root bound | **REFUTED** — cusp: K₃^{[2]}(1) ≡ 0 mod 2, terminal hypothesis fails, sup = 2^{ρ+2(N−ρ)/3+κ}, certificates §4 |
| **T1-TWIST (uniform in ξ, absolute C)** | **REFUTED** |
