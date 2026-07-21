# FABLE_TIED_V3 — adversarial audit of the tied-leg (w3=w4=6) resonant square-root claim

**Task:** kill the claimed theorem |Σ_{x mod 2^N} e_{2^N}(A·H(x) − A′·H(x−v))| ≤ C·2^{N/2}·2^{ρ/2}, C ≤ 8, on the resonant stratum d = A′−A = 2^ρδ (δ odd), v = 2^{ρ+1}η (η odd), H = H₂ the cubically-normalized Postnikov germ.

**VERDICT: PROVED (fail-closed). All five commissioned attacks fail. The theorem is correct with C = 8; empirical sharp constant is 4.**

Checker script: `FABLE_TIED_V3_check.py` (also in session scratchpad, `tied_v3.py`). All sums computed by brute force mod 2^64 (Horner on the exact 2-adic coefficient expansion, coefficients c_k = (−1)^{k+1}2^{sk−3s−v₂(k)}/odd(k) — NOT via the claimed decomposition, so the full chain is tested end-to-end per the Theorem-M rule).

## 1. Numerical results (brute force, full object)

- **Identities (I1)–(I3):** (I1) verified symbolically (exact telescoping of the derivative). (I2) H₂(2X)=8H₃(X) and (I3) J_{s,2w}(2X)=4J_{s+1,w}(X) verified at 40 random 2-adic points mod 2^40, s ∈ {2,3,4}. Exact.
- **Main bound:** sweep N ∈ {10,12,14,16}, ALL ρ ∈ [1,N−1], δ ∈ {±1,±3,5,7}, η ∈ {±1,3,5,−7}, A ∈ {1,3,5,9,15}; plus N=14 **exhaustive η over the full residue range** odd η mod 2^{N−ρ−1} (ρ=2,3,4); plus N=18,20 spot checks. Max ratio |S|/2^{N/2+ρ/2} = **3.9997** (N=16, ρ=3). Never ≥ 4. Claimed C ≤ 8 holds with a factor-2 margin.
- **ρ=1 vanishing:** |S| = 0 exactly (< 10⁻⁹ float noise) for every tested (N ≥ 8, A, δ, η) — 30/30 cases, N up to 20.
- **Boundary ρ → N (attack e):** ρ = N−3, N−2, N−1: ratio ≤ √2 (sum degenerates to 2^{N−1} or 2^N; bound is trivial there, as it must be — for N−ρ ≤ 6 the trivial bound 2^N ≤ 8·2^{N/2+ρ/2} already closes). A = A′ (d = 0) is **excluded** by δ odd; no boundary inconsistency with the sharpness claim.
- **Sharpness companion:** |Σ e_{2^N}(A·H(x))| = 2^{2N/3} **exactly** for N ∈ {6,9,12,15,18}, all odd A tested; = 0 for N ≡ 1 (mod 3), = 2^{(2N−2)/3}·... (nonzero, below 2^{2N/3}) for N ≡ 2. Diagonal really is 2^{2N/3}: pointwise square-root is false at d=0 and the cross-character δ is essential. Consistent.

## 2. Why each attack fails (hand verification, closes the skeleton to a proof)

**(a) ρ=1 / J₄ congruence.** For odd shift w: (Z^k−(Z−w)^k)/w ≡ Σ_{i<k} Z^i(Z−w)^{k−1−i} ≡ (Z+1)^k + Z^k (mod 2) (geometric sum with ratio-difference 1). The level-4 coefficients c_k^{(4)} have v₂ = 4k−12−v₂(k): only k=3 (coeff 1/3, odd) survives mod 2. Hence J_{4,η}(Z) ≡ Z³+(Z+1)³ ≡ **Z²+Z+1 (mod 2), coefficient-wise** (all k≥3 coefficients of the difference are even). So L₄ = A′ηJ_{4,η} − 2δH₄ ≡ Z²+Z+1 and L₄′ ≡ 1 (mod 2) at **every** point; the pairing Z ↦ Z+2^{n−1} kills S_n(L₄) exactly for n ≥ 2 (Taylor error 2^{2n−2}·(L₄″/2) ∈ 2^nZ₂ since binomial-normalized derivatives (k choose j)a_k stay 2-integral). The claimed vanishing is real — confirmed exactly by brute force. Attack fails.

**(b) intermediate valuation of b.** The terminal lemma never inducts on b. Write L₄′ = 2u; u = aZ + b + (3/2)a₃Z² + … ∈ Z₂[[Z]] (a₃ even, all a_k (k≠2) even because L₄ ≡ aZ² mod 2 coefficient-wise), and u′ ≡ a ≡ 1 (mod 2) as a function (k(k−1)a_k/2 is even for every k ≥ 3: k(k−1)/2 odd forces k ≡ 2,3 mod 4 and then a_k is even). Stationary-phase count with m = ⌈n/2⌉: f(z+2^m t) ≡ f(z)+2^m t f′(z) (mod 2^n), inner t-sum vanishes unless u(z) ≡ 0 (mod 2^{n−m−1}); on each parity class u(z₁)−u(z₂) = (z₁−z₂)·(divided difference ≡ u′ ≡ 1 mod 2), so u is a class-wise isometry and the solution count is ≤ 2^{m−(n−m−1)+1}, giving |S_n(L₄)| ≤ 2^{m+2} ≤ 4√2·2^{n/2} **uniformly in b** (b only relocates the critical point; it never degenerates it). Assembly: S_N = 2^ρ·S_{N−ρ}(G) = 2^{ρ+3}·S_{N−ρ−5}(L₄) ≤ 2^{ρ+3}·2^{(N−ρ−4)/2+2} = **8·2^{N/2+ρ/2}** — exactly the claimed C. Attack fails.

**(c) uniformity in η / affine position.** The sum is complete mod 2^N, hence exactly invariant under x → x+b; "position within the residue class" cannot matter. η enters only (i) as an odd unit multiplying the level-3/4 quadratic coefficient (only its parity is used) and (ii) through the shift w = 2^ρη inside divided differences, where every congruence used is coefficient-wise mod 2 and w-independent (w even) or depends on w mod 2 only (ρ=1). Exhaustive sweep over ALL odd η mod 2^{N−ρ−1} at N=14 found max ratio 3.9952 — no η-drift. Attack fails.

**(d) guardrail / generic coefficients.** Honest finding: the proof does **not** need the full Postnikov tail. Rerunning the argument abstractly, the irreplaceable inputs are: (1) 2-integral coefficients with cubic coefficient ODD (gives G′ ≡ x² mod 2 → odd-branch pairing, and J ≡ H′ ≡ x²·unit mod 2 at each level — this is (I1)'s only real content); (2) dilation closure P(2X)/8 (automatic for ANY power series — (I2)/(I3) are bookkeeping, not magic); (3) **the resonance v₂(v) = v₂(d)+1**, which is what makes the level-3 quadratic coefficient A′η odd, converting the degenerate cubic germ into a nondegenerate quadratic one. Numerics confirm the theorem is TRUE for generic analogues (x³; x³/3−x⁴; x³/3−x⁴+x⁵; 5x³+7x⁴+3x⁵: max ratios 3.83–3.98) — so the extra generality is genuine, not a symptom of error. No Montgomery violation: the statement is confined to complete sums on the resonant two-parameter difference stratum, and the dangerous single-character case (d=0) is excluded and provably of size 2^{2N/3} (sharpness verified exactly). Attack fails.

**(e) boundary ρ → N.** d=0 means δ odd fails — the diagonal is outside the theorem, ρ is finite by hypothesis. For ρ ≥ N−6 the claimed bound is weaker than the trivial bound 2^N, so degeneration is graceful; verified numerically (ratios ≤ √2 at ρ = N−1, N−2, N−3). The diagonal-type growth 2^{2(N−ρ)/3+ρ} stays below 2^{N/2+ρ/2} for all ρ ≤ N. No inconsistency. Attack fails.

## 3. Statement certified

On the resonant stratum v₂(v) = v₂(d)+1, uniformly in N, ρ, A, A′, η:
  |Σ_{x mod 2^N} e_{2^N}(A·H(x) − A′·H(x−v))| ≤ 8·2^{N/2+ρ/2},
with the sum **identically zero** for ρ = 1 (N ≥ 8), and the diagonal sharpness |Σ e(A·H)| = 2^{2N/3} (N ≡ 0 mod 3) exact. Conductor-loss exponent θ = 1/2 < 1: the relaxed §68 target on the tied legs w₃=w₄=6 is met. This is the local square-root input the F⁷-vs-F⁶ obstruction was waiting for; downstream dial movement still goes through the FABLE_DIAL_ADJUDICATOR 6-gate.

**Caveats (honesty ledger):** verification is (i) an independent hand-proof of every skeleton step with explicit constants (no gaps found; the skeleton's "C ≤ 8 (or 32)" resolves to 8), plus (ii) brute-force numerics to N=20. No Lean formalization yet. The proof's dependence on "Postnikov structure" as advertised is overstated (see (d)) — it needs only 2-integrality + odd cubic coefficient + resonance; this is a feature (robustness), not a flaw.
