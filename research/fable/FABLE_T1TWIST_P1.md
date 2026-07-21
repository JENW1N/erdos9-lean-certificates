# FABLE_T1TWIST_P1 — Primary prover report on T1-twist
## (2026-07-18, session b3ba2db7; scripts: scratchpad `t1twist_probe.py`)

**VERDICT: REFUTED.** T1-twist as stated — |Σ_{x mod 2^N} e_{2^N}(A·H(x) − A′·H(x−v) + ξx)| ≤ C·2^{(N+ρ)/2}
uniformly in ξ ∈ Z/2^N with C absolute, on the resonant stratum v₂(v) = ρ+1 — is **FALSE**,
with an explicit fixed-coefficient counterexample verified exactly on the full object:

> **A = 243, A′ = 245 (ρ = 1, δ = 1), v = 4 (η = 1), ξ = −248:**
> **|S_N| = 2^{2N/3} exactly for every N ≡ 0 (mod 3), N ≥ 12.**
> Ratio to the target bound = 2^{N/6 − 1/2} → ∞. No absolute C exists.

Moreover the failure is **universal, not exceptional**: for *every* germ (A, A′, η, ρ) on the
resonant stratum there is a critical twist ξ* (on the stratum v₂(ξ) = ρ+2) with
|S_N(ξ*)| = 2^{(2N+ρ)/3 + O(1)} — the twist family always contains a 2-adic Airy point.
Diagonal-type 2/3-power growth, which the banked theorem proudly excludes at d = 0, is
**re-imported on the off-diagonal stratum by the linear twist**. The theorem survives, with
the banked constant C = 8, on every twist stratum **except** v₂(ξ) = ρ+2 (Theorem 1 below —
this part is PROVED and is most of what the expected case structure predicted).

Fail-closed grades: Theorem 1 (all strata v₂(ξ) ≠ ρ+2, C = 8): **PROVED.**
Theorem 2 (explicit counterexample): **PROVED (exact ladder + full-object numerics N = 12..24).**
Theorem 3 (universality of the Airy twist): **PROVED (Hensel) + numerics.**
Salvage bound on the bad stratum (§6): partially proved, gap stated exactly.

---

## 0. Notation

H = H₂ throughout; H_s(X) = Σ_{k≥3} (−1)^{k+1} 2^{s(k−3)} X^k / k, H_s′(X) = X²/(1+2^sX) (I1).
S_N(φ) := Σ_{x mod 2^N} e_{2^N}(φ(x)) for Z₂-integral convergent φ (well defined: φ mod 2^N is a
function of x mod 2^N since divided differences of integral series are integral).
Φ_ξ = A·H(x) − A′·H(x−v) + ξx = 2^ρ G(x) + ξx, G = 2A′η·J_{2,v} − δH (banked (i)).
M := N − ρ. Banked chain (V1, used freely): G ≡ x³+x⁴, G′ ≡ x² (mod 2); G(2Y) = 8K₃(Y),
K₃ = A′η·J_{3,2^ρη} − δH₃, K₃ ≡ Y²+Y³, K₃′ ≡ Y² (mod 2); K₃(2Z) = 4L₄(Z),
L₄ = const + 2bZ + aZ² + 2cZ³ + 4R̃ with a, c odd, v₂([Z]L₄) = ρ−1; repaired terminal lemma:
φ′ = 2g, g integral, g′(z) odd ∀z ⇒ |S_m(φ)| ≤ 2^{5/2}·2^{m/2}.

**Pairing principle** (used at every rung): for M ≥ 2 and integral φ,
S_M(φ) = Σ_{x∈[0,2^{M−1})} (1 + (−1)^{φ′(x)}) e_{2^M}(φ(x)); terms with φ′(x) odd cancel.
(Hasse tail: φ(x+2^{M−1}) ≡ φ(x) + 2^{M−1}φ′(x) mod 2^M since (2^{M−1})² ≡ 0.)

**Translated Hasse coefficients (new, exact).** From H_s‴(X) = 2/(1+2^sX)³ (a one-line
computation from I1, valid for all s) one gets, for any center c ∈ Z₂ with 1+2^sc a unit:

- H_s^{[1]}(c) = c²/(1+2^sc)  — odd for c odd;
- H_s^{[2]}(c) = (c + 2^{s−1}c²)/(1+2^sc)²  — odd for c odd (s ≥ 2);
- H_s^{[j]}(c) = (−2^s)^{j−3} / ( j·(1+2^sc)^j )  for j ≥ 3
  ⇒ v₂ = s(j−3) − v₂(j): cubic always odd; for s = 2 the quartic is odd and j ≥ 5 even;
  for s = 3 all j ≥ 4 are even.

These are the "recentered Hasse coefficients computed honestly" demanded by the task brief.
The s = 2 vs s = 3 discrepancy at j = 2, 4 is what decides the whole problem: at level G
(s = 2 germ, twist prefactor 2A′η on the J-term) the odd-center quadratic is **odd** and the
terminal lemma applies; at level K₃ (s = 3 germ, J-prefactor A′η **odd**) the odd-center
quadratic is **always even** — and can vanish identically. That is the hole.

**Parities of K₃'s Hasse coefficients at an arbitrary odd center θ** (used repeatedly).
For w = 2^ρη even and any integral F: (F(θ) − F(θ−w))/w ≡ F^{[1]}(θ) (mod 2). Applying this
to F = H₃^{[j]} and using (H^{[j]})′ = (j+1)H^{[j+1]}:
  K₃^{[j]}(θ) ≡ A′η·(j+1)H₃^{[j+1]}(θ) + δ·H₃^{[j]}(θ) (mod 2), whence for θ odd:
  **k₁(θ) := K₃^{[1]}(θ) ≡ 1; k₂(θ) := K₃^{[2]}(θ) ≡ 3H₃^{[3]} + H₃^{[2]} ≡ 1+1 ≡ 0;
  k₃(θ) := K₃^{[3]}(θ) ≡ 1; k_j(θ) ≡ 0 for j ≥ 4 (mod 2).**
The even quadratic k₂(θ) — for every odd center, every germ — is center-independent and
unavoidable.

---

## 1. Theorem 1 (PROVED): square-root with C = 8 off the stratum v₂(ξ) = ρ+2

**Theorem 1.** For all N ≥ 1, ρ ≥ 1, A, A′ odd with d = A′−A = 2^ρδ (δ odd), v = 2^{ρ+1}η
(η odd), and every ξ ∈ Z/2^N with v₂(ξ) ≠ ρ+2:
  |S_N(Φ_ξ)| ≤ 8·2^{(N+ρ)/2},
with exact vanishing S_N = 0 in the cases v₂(ξ) < ρ (N ≥ v₂(ξ)+2), v₂(ξ) = ρ+1 (N ≥ ρ+4),
v₂(ξ) = ρ+3 (N ≥ ρ+7), and in half of the stratum v₂(ξ) = ρ (see (b)).

*Proof.* If N ≤ ρ+6 the trivial bound gives |S_N| ≤ 2^N = 2^{(N+ρ)/2}2^{(N−ρ)/2} ≤ 8·2^{(N+ρ)/2}.
Assume N ≥ ρ+7; all moduli below are then ≥ 2 where needed.

**(a) v₂(ξ) = t < ρ: exact vanishing.** Write ξ = 2^tξ₀, ξ₀ odd. Φ_ξ = 2^t(2^{ρ−t}G + ξ₀x), so
S_N = 2^t·S_{N−t}(G₁), G₁ = 2^{ρ−t}G + ξ₀x. Since ρ−t ≥ 1, G₁′ ≡ ξ₀ ≡ 1 (mod 2) everywhere:
unit derivative. Pairing kills every pair: S_{N−t}(G₁) = 0 for N−t ≥ 2. ∎
(This is the numerically observed "odd twists vanish exactly": every probe in the corpus had
v₂(ξ) = 0 < ρ.)

**(b) v₂(ξ) = ρ: the G-level odd-center case — bound 2^{5/2}·2^{(N+ρ)/2}.** ξ = 2^ρξ′, ξ′ odd;
S_N = 2^ρS_M(G + ξ′x). Derivative parity (G+ξ′x)′ ≡ x² + 1: the EVEN branch has odd
derivative and cancels (the parity flip predicted by the brief). Survivors x = 1+2Y:
  G(1+2Y) + ξ′(1+2Y) = C₀ + 2(g₁+ξ′)Y + 4g₂Y² + 8g₃Y³ + Σ_{j≥4} 2^jg_jY^j,
with g_j := (G at center 1)^{[j]}. The J₂-part of G carries the explicit prefactor 2A′η, so
g_j ≡ −δ·H₂^{[j]}(1) (mod 2); by §0, **g₁ ≡ 1/5 ≡ 1, g₂ ≡ 3/25 ≡ 1** (mod 2). Since g₁, ξ′
both odd, β := (g₁+ξ′)/2 ∈ Z₂ and the phase is C₀ + 4ψ(Y),
  ψ = βY + g₂Y² + 2g₃Y³ + Σ_{j≥4} 2^{j−2}g_jY^j,   S_M = 2·e_{2^M}(C₀)·S_{M−2}(ψ).
Dichotomy on β:
- β odd: ψ′ ≡ β ≡ 1 (mod 2) everywhere ⇒ S_{M−2}(ψ) = 0. **Exact vanishing** (this is the
  sub-stratum ξ′ ≡ −g₁ + 2 mod 4).
- β even: ψ′ = 2g, g = β/2 + g₂Y + 3g₃Y² + …, g′ ≡ g₂ ≡ 1 (mod 2) everywhere ⇒ the repaired
  terminal lemma applies **because H₂'s odd-center quadratic Hasse coefficient 3/25 is odd**:
  |S_{M−2}(ψ)| ≤ 2^{5/2}2^{(M−2)/2}.
Total: |S_N| ≤ 2^ρ·2·2^{5/2}·2^{(M−2)/2} = 2^{5/2}·2^{(N+ρ)/2} ≤ 8·2^{(N+ρ)/2}. ∎
Numerics: stratum max ratio observed 2^{3/2} = 2.828 (all germs, all N tested); the mod-4
dichotomy verified pointwise (e.g. A′ = 245, N = 18: ξ′ ≡ 3 mod 4 all give S = 0 exactly).

**(c) v₂(ξ) = ρ+1: exact vanishing.** ξ′ = ξ/2^ρ ≡ 2 mod 4. Even branch survives (derivative
≡ x²), x = 2Y: phase = 8K₃(Y) + 2ξ′Y = 4(2K₃(Y) + ξ₁Y), ξ₁ = ξ′/2 odd:
S_M = 2Σ_{Y∈[0,2^{M−2})} e_{2^{M−2}}(2K₃+ξ₁Y) = 2S_{M−2}(2K₃+ξ₁Y). Derivative
2K₃′+ξ₁ ≡ 1: unit ⇒ 0. ∎

**(d) v₂(ξ) ≥ ρ+2: descent to K₃, then (for v₂(ξ) ≥ ρ+3) to L₄.** With τ := ξ/2^{ρ+2} ∈ Z₂:
even branch survives at level M, phase 8(K₃ + τY), and Y ∈ [0,2^{M−2}) covers two periods:
  **S_N = 2^{ρ+2}·S_{M−3}(K₃ + τY)   (exact).**   (D1)
If τ is odd — v₂(ξ) = ρ+2 — see §2–§4: this is the broken stratum. If τ even: survivors of
S_{M−3}(K₃+τY) are even (K₃′+τ ≡ Y²), Y = 2Z gives 4(L₄ + ξ₃Z), ξ₃ = τ/2, one period:
  **S_N = 2^{ρ+3}·S_{M−5}(L₄ + ξ₃Z)   (exact).**   (D2)
- ξ₃ odd (v₂(ξ) = ρ+3): (L₄+ξ₃Z)′ ≡ ξ₃ ≡ 1 (L₄′ = 2b+2aZ+6cZ²+4R̃′ ≡ 0 mod 2) ⇒ **0**. ∎
- ξ₃ even (v₂(ξ) ≥ ρ+4, including ξ = 0): the twist folds into the linear coefficient,
  b ↦ b + ξ₃/2, exactly as the brief predicted; g = (b+ξ₃/2) + aZ + 3cZ² + 2R̃′ has g′ ≡ a odd
  ⇒ terminal lemma ⇒ |S_N| ≤ 2^{ρ+3}·2^{5/2}·2^{(M−5)/2} = **8·2^{(N+ρ)/2}**. ∎
(For ρ = 1 the stronger L₄′+ξ₃ ≡ 1 argument still gives exact 0 for all even ξ₃, matching the
banked ρ=1 vanishing; the banked ρ=2 Case-A vanishing survives for ξ₃ ≡ 0 mod 4 but
degrades to the ≤ 8 bound for ξ₃ ≡ 2 mod 4.)

This proves Theorem 1: every stratum except v₂(ξ) = ρ+2 is closed with the banked constant. ∎

Full-object numerics (FFT over all ξ ∈ Z/2^N simultaneously; script `t1twist_probe.py`):
stratum-maxima of |S|/2^{(N+ρ)/2}, e.g. (N=18, A′=7, ρ=1): v₂(ξ) = 0:0.000, 1:2.828,
2:0.000, 3:**10.453**, 4:4.000, 5:0.000, 6:0.000; (N=18, A′=11, ρ=2): 0:0, 1:0, 2:2.828,
3:0, 4:**8.000**, 5:0, 6:4.000; (N=20, A′=13, ρ=3): 3:2.828, 4:0, 5:**10.453**, 8:4.000,
untwisted 3.970. Every non-(ρ+2) stratum ≤ 4 ≤ 8, in exact agreement with (a)–(d).

---

## 2. The stratum v₂(ξ) = ρ+2: where and why the proof MUST break

By (D1), S_N = 2^{ρ+2}S_m(K₃ + τY), m = M−3, τ = ξ/2^{ρ+2} odd. Derivative K₃′+τ ≡ Y²+1:
the parity roles flip a second time — the EVEN branch cancels and the odd branch survives.
Recenter at any odd θ̂ (survivors Y = θ̂+2Z): with k_j = K₃^{[j]}(θ̂),
  K₃(θ̂+2Z) + τ(θ̂+2Z) = C₀ + 2(k₁+τ)Z + 4k₂Z² + 8k₃Z³ + 16k₄Z⁴ + …
Since k₁ is odd (§0) and τ is odd, the linear coefficient is ≡ 0 mod 4 — the recentring is
always into the "phase-content" regime — and
  **S_m(K₃+τY) = 2·e(⋯)·S_{m−2}(ψ),  ψ = γZ + k₂Z² + 2k₃Z³ + 4k₄Z⁴ + …,  γ = (k₁+τ)/2.** (D3)
Wanted: ψ′ = 2g with g′ odd — but g′ ≡ k₂ (mod 2), and **k₂(θ̂) ≡ 0 (mod 2) for every odd
center and every germ** (§0). *The terminal-lemma hypothesis fails identically on this
stratum.* This is the exact breaking point. Nothing in the banked machinery protects the
quadratic coefficient here: the twist parameter γ can be tuned by ξ to arbitrary 2-adic
depth (γ = 0 included), and the quadratic k₂(θ̂) genuinely vanishes at a 2-adic point θ*
(Theorem 3), leaving a **cubic-degenerate phase** (k₃ odd — protected, but that protection
is exactly what produces diagonal-type 2^{2/3} behaviour, cf. the sharpness companion).
When γ = κ = 0 the exact descent is the diagonal recursion:
  u₀ := k₃Z³ + 2k₄Z⁴ + Σ_{j≥5}2^{j−3}k_jZ^j (tail v₂ ≥ 2),  ψ = 2u₀·? — precisely:
  ψ = 8u₀/4 …; assembled: **S_N = 2^{ρ+4}·e(⋯)·S_{M−6}(u₀)** and
  **S_n(u_j) = 4·S_{n−3}(u_{j+1})   (exact; u_{j+1} same class, tail deepens),**   (D4)
the 4-per-3-moduli rate 2^{2/3}, with bases S₀ = 1, S₁ = 0 (u_j(1) ≡ k₃ ≡ 1), |S₂| = 2
(pure cubic Gauss sum mod 4; tail ≡ 0 mod 4).

---

## 3. Theorem 2 (PROVED): explicit counterexample — T1-twist is false

**Theorem 2.** Let A = 243, A′ = 245 (so d = 2, ρ = 1, δ = 1), v = 4 (η = 1), ξ = −248.
Then for all N ≥ 12:
  |S_N(Φ_ξ)| = 2^{2N/3} (N ≡ 0 mod 3);  = 2^{(2N+1)/3} (N ≡ 1);  = 0 (N ≡ 2).
Consequently |S_N|/2^{(N+ρ)/2} = 2^{N/6−1/2} → ∞ along 3|N, refuting T1-twist for every C.

*Proof.* Here w = 2^ρη = 2 and K₃ = 245·J_{3,2} − H₃. Exact rational evaluations at the
center θ = 1 (2-adically legitimate: all denominators odd; H₃^{[j]} formulas of §0):
- k₁ = 245·(H₃′(1)−H₃′(−1))/2 − H₃′(1) = 245·(1/9+1/7)/2 − 1/9 = 1960/63 − 7/63 = **31**;
- k₂ = 245·(H₃^{[2]}(1)−H₃^{[2]}(−1))/2 − H₃^{[2]}(1) = 245·(5/81−3/49)/2 − 5/81
     = 245/3969 − 5/81 = (245−245)/3969 = **0 exactly**  (the miracle 3969 = 81·49,
       H₃^{[2]}(1)/J₃^{[2]}(1) = (5/81)·3969 = 245 — an odd integer);
- k₃ = 245·(1/2187+1/1029)/2 − 1/2187 = **11/63** (odd unit);  k₄ = 245·(2/2401−2/6561)/2 + 2/6561:
  v₂(k₄) = 1 ≥ 1; k_j even for j ≥ 4 with v₂(2^{j−3}k_j) ≥ 2 (§0 valuations).
The twist: ξ = −248 = −2^3·31, so v₂(ξ) = 3 = ρ+2 and τ = −31 = −k₁ **exactly**. In (D3)
therefore γ = 0 exactly, and k₂ = 0 exactly kills the quadratic: the phase at center 1 is
C₀ + 8u₀(Z) with u₀ = (11/63)Z³ + 2k₄Z⁴ + … in the class of (D4). Assembly of the exact
identities (D1), (D3), (D4) with the bases S₀ = 1, S₁ = 0, |S₂| = 2:
  |S_N| = 2^{ρ+4}·4^t·|S_r(u_t)|,  r = (M−6)−3t ∈ {0,1,2},  M = N−1,
which evaluates to the three displayed formulas (r = 2 ⇔ N ≡ 0, r = 0 ⇔ N ≡ 1, r = 1 ⇔ N ≡ 2
mod 3; each step requires only modulus ≥ 2, i.e. N ≥ 12 with room to spare). ∎

**Full-object numerical verification (Theorem-M discipline — the complete 2^N-term sum,
no slices), exact to float precision:**

| N | |S_N(−248)| computed | predicted | ratio to 2^{(N+ρ)/2} |
|---|---|---|---|
| 12 | 256.000 | 2^8 | 2.828 |
| 13 | 512.000 | 2^9 | 3.363 |
| 14 | 0.000 | 0 | 0 |
| 15 | 1024.000 | 2^10 | 4.000 |
| 16 | 2048.000 | 2^11 | 4.756 |
| 17 | 0.000 | 0 | 0 |
| 18 | 4096.000 | 2^12 | 5.657 |
| 19 | 8192.000 | 2^13 | 6.727 |
| 20 | 0.000 | 0 | 0 |
| 21 | 16384.000 | 2^14 | 8.000 |
| 24 | 65536.000 | 2^16 | 11.314 |

At N = 21 the banked constant 8 is already reached; at N = 24 it is exceeded; the growth
2^{N/6} is unbounded. (The FFT max over ALL ξ at N = 24 is even larger: 20.9 at
ξ = −24824 ≡ −248 mod 2^10 — upper-bit tuning of ξ optimizes the base constants.)

---

## 4. Theorem 3 (PROVED): the Airy twist exists for EVERY germ — universality

**Theorem 3.** For every ρ ≥ 1 and odd A′, δ, η there is a unique θ* ∈ 1+2Z₂ with
K₃^{[2]}(θ*) = 0. Setting ξ_N := −2^{ρ+2}·τ_N where τ_N ≡ K₃′(θ*_N)·(−1) — precisely, take
θ̂ ≡ θ* mod 2^{M−3} and τ ≡ −K₃′(θ̂) mod 2^{M−3} — one has v₂(ξ_N) = ρ+2 and, for
N ≡ ρ (mod 3), N ≥ ρ+12:
  |S_N(Φ_{ξ_N})| = 2^{(2N+ρ)/3}.
Hence NO germ on the resonant stratum admits a ξ-uniform square-root bound.

*Proof of existence of θ*.* Let f(θ) := K₃^{[2]}(θ) on odd θ. By §0, f(θ) ≡ 0 (mod 2) for all
odd θ, while f′ = 3K₃^{[3]} is an odd unit everywhere on odds. Hensel/Newton: |f(1)|₂ ≤ 1/2 <
1 = |f′(1)|₂², so there is a unique root θ* with |θ*−1|₂ ≤ |f(1)/f′(1)|₂ ≤ 1/2, i.e. θ* odd. ∎
*Proof of the growth.* With θ̂ ≡ θ* mod 2^{M−3}: v₂(K₃^{[2]}(θ̂)) ≥ M−3 (mean value +
f′ unit), the recentered linear coefficient γ ≡ 0 mod 2^{M−4}, and k₃(θ̂) is odd, k_j(θ̂)
even (j ≥ 4) (§0, center-independent). The descent (D3)–(D4) then runs exactly as in
Theorem 2 for the ⌊(M−6)/3⌋ available rungs (the quadratic and linear coefficients stay
even throughout: their 2-adic depth exceeds the total number of extractions, which is
≤ (M−6)/3 + 2 ≤ M−4), terminating in base r = 0, S₀ = 1 when N ≡ ρ (mod 3). Assembly:
|S_N| = 2^{ρ+4}·4^{(M−6)/3} = 2^{(2N+ρ)/3}. ∎
(v₂(ξ_N) = ρ+2 because K₃′(odd) is odd, §0.)

Numerical confirmation for a generic germ, A′ = 7, δ = η = ρ = 1: Newton on f mod 2^26 gives
θ* ≡ 4321315, τ* = −K₃′(θ*) ≡ 4150317 (mod 2^26); then at N = 18:
  **|S_18(8τ*)| = 4096.000 = 2^{2·18/3} exactly** — same magnitude as the tuned A′ = 245 germ.
Consistently, the FFT stratum maxima on v₂(ξ) = ρ+2 are germ-independent
(10.4525 at N = 18 for A′ ∈ {7, 45, 245}; 11.3137 at N = 20), and the observed argmax twist
agrees with −K₃′(θ*) in its low bits (mod 2^6 at N = 18; upper bits re-tuned for base
constants). The Airy point is not a coincidence of A′ = 245 — A′ = 245 merely makes θ* = 1
and ξ* = −248 exact integers, giving the cleanest witness.

---

## 5. Where the expected case structure was right, and where it broke

The briefing's case (i) (v₂(ξ) < ρ ⇒ unit derivative ⇒ exact vanishing): **correct, proved**
(Theorem 1a). Case (ii) ξ′ even ("twist folds into the linear coefficient at each rung;
terminal lemma tolerates arbitrary linear coefficient"): **correct at the L₄ rung** —
b ↦ b+ξ₃/2 is harmless because the terminal lemma's hypothesis g′ = a odd is twist-invariant
(Theorem 1d) — **but the fold-down is only possible while the twist stays even at each rung.**
The rung-by-rung divisions ξ → ξ/2^ρ → /4 → /2 mean the twist arrives at the K₃ rung as
τ = ξ/2^{ρ+2}, and when τ is ODD it stalls there: the parity flip predicted for "ξ′ odd"
at the G-level happens instead at the K₃-level. Case (ii)-odd at the G-level: the briefing
guessed "vanish or small" — in fact it closes with constant 2^{5/2} via the recentered
H₂-expansion, because H₂^{[2]}(1) = 3/25 is odd (Theorem 1b). The un-anticipated case is
v₂(ξ) = ρ+2, where the recentered K₃-expansion has H₃-parities, k₂(θ) ≡ 0, and no rung
below it can restore the quadratic: the descent degenerates to the diagonal recursion.
**Broken step, precisely: the terminal Gauss lemma's hypothesis "g′ odd everywhere" is
identically false for the K₃-rung odd-center object of the stratum v₂(ξ) = ρ+2, and at the
Hensel point θ* of K₃^{[2]} there is no quadratic term at any depth — the phase is cubically
degenerate and the true growth is 2^{(2N+ρ)/3}, not 2^{(N+ρ)/2}.**

The numerics guidance in the brief ("odd twists vanish exactly in every probe — case
(ii)-odd expected to VANISH") was a sampling artifact: the corpus probes took ξ odd
(v₂ = 0 < ρ, case (i)); the killer stratum v₂(ξ) = ρ+2 is measure 2^{−ρ−3} of all twists and
its bad core is far thinner (see §6), so random probing missed it.

---

## 6. Salvage: what is true instead (for the T1-transfer consumer)

T1-twist is dead as stated, but the failure is sharply localized and quantified:

1. **(Proved, Thm 1)** Uniform |S_N| ≤ 8·2^{(N+ρ)/2} for all ξ with v₂(ξ) ≠ ρ+2 — a set of
   twists of density 1 − 2^{−ρ−3}.
2. **(Proved, Thm 2/3)** On v₂(ξ) = ρ+2 the sharp worst case is diagonal-type:
   sup_ξ |S_N| = 2^{(2N+ρ)/3+O(1)}, attained exactly at the Airy twist; no better exponent
   than 2/3 is available on this stratum.
3. **(Partially proved)** Graded loss on the bad stratum: writing the descent of §2 with
   general γ = (k₁+τ)/2 and κ-cascade, each halving of the quadratic coefficient costs a
   factor 2^{1/2} against the square-root budget: along the pure cascade,
   |S_N(ξ)| ≤ 2^{5/2}·2^{(N+ρ)/2}·2^{j/2} where j is the number of even-quadratic
   extractions (j ≤ (M−6)/3, recovering item 2 in the worst case; j is controlled by
   v₂(τ + K₃′(θ*)) and v₂(K₃^{[2]} at the working center)). The fully interleaved
   (γ, κ)-tree bound — a single clean statement |S| ≤ C·2^{(N+ρ)/2}·2^{d(ξ)/2} with
   d(ξ) an explicit 2-adic proximity of ξ/2^{ρ+2} to the critical value −K₃′(θ*) — is the
   one remaining unproved piece (stated here as the exact gap; the exact descent identities
   (D1)–(D4) are all proved, what is missing is only the bookkeeping of the general tree).
4. **(Numerics)** The bad set is thin at every threshold: at N = 20, ρ = 1 (both A′ = 7 and
   245): #{ξ : |S| > 4·2^{(N+ρ)/2}} = 3120 ≈ 2^{−8.4}·2^N; #{ξ : |S| > 8·2^{(N+ρ)/2}} ≈ 264 ≈
   2^{−12}·2^N; none above 16·2^{(N+ρ)/2} at this N. Empirically #{|S| > λ·2^{(N+ρ)/2}} ≲
   2^N·λ^{−(3.5±0.5)}, consistent with the graded loss + Parseval (mean of |S|² over ξ is
   exactly 2^N — verified to 4 digits).

**Consequence for the transfer (T1 §6 of FABLE_TIED_VERDICT):** the per-ball completion of
the incomplete-window tied block generates twists ξ ranging over an arithmetic family. A
POINTWISE twist-uniform square-root input does not exist — gate (ii) cannot be repaired by
this route as envisioned. What survives for the consumer: square-root for all but a
2^{−ρ−3}-density of twists, with an ℓ²/ℓ⁴-friendly tail distribution (item 4) — i.e. the
transfer must be run in an averaged form (almost-all balls + worst-case 2/3-power on the
thin bad set), or the window geometry must be shown to avoid the Airy twists
(ξ ≈ −2^{ρ+2}K₃′(θ*) mod 2^{M−3} — a single point per modulus). Whether the tied-block's
completion twists hit the bad core is now a T1-ledger/T1-depth-type computation on the
renormalization, not a cancellation question.

---

## 7. Verdict table

| Item | Status |
|---|---|
| Case v₂(ξ) < ρ (incl. all odd ξ) | PROVED: exact 0 (N ≥ v₂(ξ)+2) |
| Case v₂(ξ) = ρ | PROVED: ≤ 2^{5/2}·2^{(N+ρ)/2}; exact 0 for ξ′ ≡ −g₁+2 (mod 4) |
| Case v₂(ξ) = ρ+1 | PROVED: exact 0 (N ≥ ρ+4) |
| Case v₂(ξ) = ρ+3 | PROVED: exact 0 (N ≥ ρ+7) |
| Case v₂(ξ) ≥ ρ+4 (incl. ξ = 0) | PROVED: ≤ 8·2^{(N+ρ)/2} (twist folds into b; banked) |
| Case v₂(ξ) = ρ+2 | **REFUTED as √-bounded**: universal Airy twist, |S_N| = 2^{(2N+ρ)/3} exactly |
| T1-twist as stated (C absolute, all ξ) | **REFUTED** — witness (A,A′,v,ξ) = (243, 245, 4, −248), |S_N| = 2^{2N/3} for 3|N |
| Salvage graded/measure bound on bad stratum | Partial (§6.3 gap stated) |

Scripts: `t1twist_probe.py` (FFT full-spectrum probe, exact-ladder checks, Newton for θ*,
bad-set census) in session scratchpad. All numerics on the FULL object (Theorem-M).
