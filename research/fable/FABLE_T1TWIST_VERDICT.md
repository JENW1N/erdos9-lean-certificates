# FABLE_T1TWIST_VERDICT — fail-closed adjudication of T1-twist
(2026-07-18, adjudicator pass over FABLE_T1TWIST_P1 + FABLE_T1TWIST_P2 + FABLE_T1TWIST_N1,
against the target set in FABLE_TIED_VERDICT §5. Grading: PROVED / GAP / REFUTED.)

## Headline

**T1-TWIST AS STATED: REFUTED.** The uniform-in-ξ square-root bound
|Σ_{x mod 2^N} e_{2^N}(A·H(x) − A′·H(x−v) + ξx)| ≤ C·2^{(N+ρ)/2} with an absolute C
is FALSE on the resonant stratum v₂(v) = ρ+1: on the single twist class
**v₂(ξ) = ρ+2** the sum obeys the diagonal law sup_ξ|S_N| = 2^{(2N+ρ)/3+O(1)},
so the ratio to the target grows like 2^{(N−ρ)/6} — unbounded. The gate-(ii)
repair route envisioned in FABLE_TIED_VERDICT §5 ("closest item... looks provable
with existing machinery") is dead in its pointwise form. What survives — PROVED by
both provers independently — is the **stratum-excised theorem**: C = 8 on every
twist class with v₂(ξ) ≠ ρ+2 (density 1 − 2^{−ρ−3}), with a sharp per-class map of
exact vanishings. The transfer must now be re-run through cusp-avoidance or
class-averaged completion, not a uniform twist bound.

## 1. Agreement of the three reports (no disputed step)

P1 (direct-descent prover), P2 (Fourier-route prover), and N1 (exact numerics)
return REFUTED with the **identical** stratum classification:

| stratum | P1 | P2 | N1 (observed) |
|---|---|---|---|
| v₂(ξ) < ρ (incl. all odd ξ) | exact 0, PROVED | exact 0, PROVED | identically 0 |
| v₂(ξ) = ρ (ξ′ odd) | ≤ 2^{5/2}·2^{(N+ρ)/2}, PROVED; exact 0 on half (β odd) | same | max 2√2 exactly |
| v₂(ξ) = ρ+1 | exact 0, PROVED | exact 0, PROVED | identically 0 |
| **v₂(ξ) = ρ+2** | **REFUTED**: Airy twist, 2^{(2N+ρ)/3} | **REFUTED**: cusp, same law | diagonal blow-up, ratio 20.9 at N=24 |
| v₂(ξ) = ρ+3 | exact 0, PROVED | exact 0, PROVED | ≤ 4, mostly 0 |
| v₂(ξ) ≥ ρ+4 (incl. ξ=0) | ≤ 8·2^{(N+ρ)/2}, PROVED | same (≡ 0 at ρ=1) | ≤ 4 |

Both provers identify the **same broken mechanism**, reached by different routes:
the twist rides the blow-up ladder losing depth 2 per rung against modulus depth 3;
at v₂(ξ) = ρ+2 exactly, the residual twist τ = ξ/2^{ρ+2} arrives ODD at the K₃ rung,
flipping the surviving branch to the odd centers, where the recentered quadratic
Hasse coefficient degenerates: **K₃^{[2]}(θ) ≡ 0 (mod 2) for every odd center θ and
every germ** (center-independent parity: 3H₃^{[3]} + H₃^{[2]} ≡ 1+1 ≡ 0, because the
K₃-level J-prefactor A′η is odd, unlike the G-level prefactor 2A′η — this is the
s = 2 vs s = 3 parity discrepancy of the translated Hasse coefficients). The repaired
terminal lemma's hypothesis (φ′ = 2g, g′ odd everywhere) fails identically there;
Hensel then gives an exact 2-adic zero θ* of K₃^{[2]} on the odds (f even-valued,
f′ = 3K₃^{[3]} an odd unit), and the twist choice ξ ≈ −2^{ρ+2}K₃′(θ*) kills the
linear term too, leaving a cubically degenerate phase whose exact descent is the
diagonal recursion S_n = 4·S_{n−3} — the 2^{2/3} law the banked theorem excludes at
d = 0, re-imported on the off-diagonal stratum by the linear twist (P1 Thm 3:
universal for every germ; the failure is structural, not an exceptional tuple).

The earlier corpus numerology "odd twists vanish exactly" is resolved as a sampling
artifact: literal odd ξ is v₂(ξ) = 0 < ρ = case (i), which does vanish; the killer
stratum has density 2^{−ρ−3} with a far thinner bad core and was never probed.

## 2. Adjudicator's independent verification (fail-closed discharge)

Since PROVED requires no counterexample and all three reports supply counterexamples,
I verified the decisive witness with an **independent instrument** (pure-Python exact
modular Horner from the coefficient definition c_k = (−1)^{k+1}2^{2k−6−v₂(k)}·inv(odd k),
direct summation, no FFT, no shared code with P1/P2/N1; script
`adjudicate_t1twist.py`, session scratchpad):

**Witness (P1 Thm 2): A = 243, A′ = 245 (ρ=1, δ=1), v = 4 (η=1), ξ = −248.**

| N | my |S_N| | P1 claimed | ratio to 2^{(N+ρ)/2} |
|---|---|---|---|
| 12 | 256.0000 | 2^8 | 2.828 |
| 14 | 0.0000 | 0 | 0 |
| 15 | 1024.0000 | 2^10 | 4.000 |
| 18 | 4096.0000 | 2^12 | 5.657 |

Exact match to the ladder law |S_N| = 2^{2N/3} (N≡0 mod 3), 2^{(2N+1)/3} (N≡1), 0 (N≡2).
Controls at N = 18 off the bad stratum (ξ = −2, −16, 0) all vanished, consistent with
Theorem 1's case map. I additionally verified the two load-bearing rational identities
**symbolically**: k₁ = 245·(1/9 + 1/7)/2 − 1/9 = 1953/63 = **31** exactly (so
ξ = −2³·31 = −248 has v₂ = 3 = ρ+2 and γ = 0 exactly), and
k₂ = 245·(5/81 − 3/49)/2 − 5/81 = 245/3969 − 245/3969 = **0** exactly (3969 = 81·49).
Since P1's growth proof is an exact identity ladder (D1)–(D4) needing only these
values plus banked parities, the unboundedness holds for ALL N ≥ 12, not merely the
computed range: ratio = 2^{N/6−1/2} → ∞ along 3|N. **No absolute C exists. REFUTED.**

## 3. What is BANKED from this strike (new, permanent)

1. **Stratum-excised T1-twist (PROVED, two independent proofs — P1 Thm 1, P2 §3):**
   for all ξ with v₂(ξ) ≠ ρ+2: |S_N(ξ)| ≤ 8·2^{(N+ρ)/2}, with exact vanishing at
   v₂(ξ) < ρ, = ρ+1, = ρ+3, on half of v₂(ξ) = ρ (β odd), and (ρ=1) all deep classes
   off the cusp; sharper 2^{5/2} constant at v₂(ξ) = ρ. Observed constants: 2√2 and 4.
2. **The translated Hasse coefficient table** (P1 §0) — H_s^{[j]}(c) closed forms; the
   decisive s=2/s=3 parity split at j=2 (odd-center quadratic odd at G-level, even at
   K₃-level) and the center-independent K₃ parities k₁≡1, k₂≡0, k₃≡1, k_{≥4}≡0.
3. **Universal Airy point (P1 Thm 3):** every resonant germ has a unique odd θ* with
   K₃^{[2]}(θ*) = 0; the critical twist −2^{ρ+2}K₃′(θ*) realizes 2^{(2N+ρ)/3} exactly
   (one bad point per modulus, germ-computable by Newton).
4. **Fourier frame (P2 §1–2, PROVED):** support ξ ∈ 2^ρZ; ℓ²-mean on support exactly
   2^{N+ρ} (flatness true in mean square, C ≥ 1 forced); autocorrelation theorem
   R(h) = 0 for odd h, |R(h)| ≤ 2^{5/2}·2^{(N+ρ+τ)/2}; uniform fallback
   |S_N(ξ)| ≤ 2^{3/2}·2^{(3N+ρ)/4} for ALL ξ, with a proof that the absolute-value
   Fourier route is structurally capped there (Σ_h|R(h)| ≍ 2^{(3N+ρ)/2}).
5. **Bad-set thinness (numerics, P1 §6.4):** #{ξ : |S| > λ·2^{(N+ρ)/2}} ≲ 2^N·λ^{−3.5±0.5};
   ~2^{−12} fraction above λ = 8 at N = 20; Parseval exact to 4 digits.

Open formalities flagged in-file (do NOT affect this verdict): P1 §6.3 graded tree
bound |S| ≤ C·2^{(N+ρ)/2+d(ξ)/2}; P2's cusp-class symbolic upper bound
sup ≤ C·2^{ρ+2M/3} (certified numerically M = 9..23, not symbolically).

## 4. Consequence for the transfer ledger (FABLE_TIED_VERDICT §5 rewrite)

The three-part gap (T1-twist, T1-ledger, T1-depth) becomes **four-part, with T1-twist
replaced by a fork** — the per-ball completion of the incomplete-window tied block
cannot cite a uniform twist bound, because none exists:

- **(T1-cusp) — NEW, replaces T1-twist.** Either (a) *cusp avoidance*: show the
  completion twists ξ_loc of the actual renormalized block never hit v₂(ξ_loc) = ρ+2
  (or hit it with per-block multiplicity ≤ 2^{(N−ρ)/3−ρ/2}, which the diagonal envelope
  2·2^{2N/3+ρ/2} then absorbs); or (b) *class-averaged transfer*: the cusp class has
  density 2^{−ρ−3}, carries only its Parseval-flat ℓ² share, and Dirichlet-kernel
  completion weights are ℓ²-summable — run the consumer against the excised C = 8 bound
  plus ℓ²-weighted cusp contribution, using P2's Fourier frame. Route (a) is the same
  bookkeeping genre as T1-depth (2-valuation tracking through the renorm — now of the
  recentering twists, not just the shift); route (b) changes the consumer's gate-(ii)
  insertion from sup-norm to ℓ²-norm and must be re-checked against the (CD4) budget.
- **(T1-ledger) — unchanged.** Identify the renormalized tied-block phase as the
  Postnikov-log ledger (quintic gap 4, ν′ ≤ 3), not the L-4 σ-ledger (gap 2), in a
  complete effective coordinate on O(1) balls per block.
- **(T1-depth) — unchanged, now doubly load-bearing.** ρ = r + O(1) and
  v₂(v_loc) = ρ+1 through the renorm (level-1 tie v₂(v) = δ−1 shifted by exactly +2).
  Note: T1-cusp(a) needs this SAME valuation bookkeeping extended one level deeper
  (to ξ_loc), so the two items should be struck together.
- **(T1-grade) — optional, only if route (b) is chosen and its budget is tight:** close
  P1 §6.3 (graded loss in 2-adic proximity to the Airy twist) to upgrade the measured
  λ^{−3.5} tail to a proved one.

## 5. Dial ruling

Theorem (T1-twist as stated): REFUTED ⇒ transfer gate (ii) remains open ⇒
**no dial move. b\* = 30/13 at σ = 7/10, c\* = 2/15 stand**, exactly as after
FABLE_TIED_VERDICT. The banked §72 theorem itself is untouched (the refutation
lives strictly on the twist extension; ξ = 0 is in the PROVED deep class).

**Next strike (highest value):** T1-depth + T1-cusp(a) as a single bookkeeping pass —
compute the renormalized (ρ, v₂(v_loc), v₂(ξ_loc)) triple for the actual tied-block
completion; if the completion twists provably miss v₂(ξ_loc) = ρ+2, the excised C = 8
theorem (banked above, PROVED) drops into gate (ii) verbatim and only T1-ledger stands
before the consumer chain. If they hit it, fall to route (b) with the Fourier frame.
