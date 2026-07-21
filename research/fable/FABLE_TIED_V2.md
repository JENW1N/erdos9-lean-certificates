# FABLE_TIED_V2 — Exact 2-adic numerics for the tied-leg square-root claim (§68 obstruction)

**Verdict: PROVED-consistent (numerics fully consistent with the claimed theorem; no counterexample; empirical constant C = 4, well inside the claimed C ≤ 8/32).**

Script: `scratchpad/fable_tied_v2.py` (session scratchpad,
`/private/tmp/claude-501/-Users-john-arc/b3ba2db7-c59e-4af1-861e-81f8e4888f7c/scratchpad/fable_tied_v2.py`).
Method: coefficients of H_s computed as exact integers c_k(s) = (−1)^{k+1} 2^{s(k−3)−v₂(k)}·inv(odd(k)) mod 2^64
(integral for all k ≥ 3, s ≥ 2; truncation exact since 2k−6−v₂(k) ≥ 64 for dropped k). Horner evaluation in
numpy uint64 = exact ring arithmetic mod 2^64; phases masked to N ≤ 26 bits are **exact integers**. Only the
final unit-circle summation is float64 (absolute error < 10⁻⁷ per sum; every reported "zero" is < 10⁻⁵ against
a claimed scale ≥ 2^{N/2} ≥ 2⁷ — separation of 10 orders of magnitude).

## (4) Identities I1–I3 — ALL PASS (mod 2³⁰, computed at 96-bit precision)

| Identity | Test | Result |
|---|---|---|
| I1: H_s′(X) = X²/(1+2^s X) | all coefficients k ≤ 40, s = 2,3,4 | PASS (exact) |
| I2: H_s(2X) = 8·H_{s+1}(X) | all coefficients k ≤ 40, s = 2,3,4 | PASS (exact) |
| I3: J_{s,2w}(2X) = 4·J_{s+1,w}(X) | 4000 random (s,x,w), value form ·2w | PASS (exact) |
| germ: H = X³/3 − X⁴ + 16R | c₃·3 ≡ 1, c₄ ≡ −1, v₂(c_k) k=5..11 = 4,5,8,7,12,13,16 ≥ 4 | PASS |

## (2) Sharpness claim (single-character diagonal) — CONFIRMED EXACTLY

S_N(A) = Σ_{x mod 2^N} e_{2^N}(A·H(x)), tested A ∈ {1,3,5,11,101}, N = 2..24. **Identical for every A**:

- N ≡ 0 (mod 3): |S_N| = 2^{2N/3} **exactly** (max float deviation 6.6·10⁻¹⁰ at N=24, |S|=65536).
- N ≡ 1 (mod 3): S_N = 0 exactly.
- N ≡ 2 (mod 3): |S_N| = 2^{(2N−1)/3} exactly.
- Recursion C_M = 4·C_{M−3} verified as **complex** identity (ratio = 4.000000 + 0.000000i for every M ≤ 15),
  seeds C₀=1, C₁=0, C₂=2 confirmed.

So pointwise square-root is indeed FALSE on the diagonal (exponent 2/3), exactly as the companion claim says;
the cross-character difference is essential. Montgomery guardrail respected.

## (1) Main resonant bound |T_N| ≤ C·2^{(N+ρ)/2} — CONFIRMED, empirical sharp constant C = 4

T_N = Σ_{x mod 2^N} e_{2^N}(A·H(x) − A′·H(x−v)), A,A′ odd, d = A′−A = 2^ρδ, v = 2^{ρ+1}η (resonant v₂(v)=ρ+1).

Random sweep (42 draws per ρ across N ∈ {20,22,24}; A < 2¹⁶, |δ|,|η| < 2¹⁰ odd) + N = 26 spot checks:

| ρ | max |T_N| / 2^{(N+ρ)/2} | worst draw |
|---|---|---|
| 1 | **0** (all 42 draws identically zero) | — |
| 2 | **0** (all 42 draws identically zero) | — |
| 3 | 3.99472 | N=20, A=27731, A′=35835, v=1038448, |T|=11569.94 |
| 4 | 3.99996 | N=20, A=21691, A′=37323, v=1027232, |T|=16383.83 = 2^{14.000} |
| 5 | 3.98192 | N=20, A=35741, A′=58109, v=7744 |
| 6 | 3.95303 | N=20, A=55129, A′=111001, v=108160 |

N=26: ρ=3 draw (A=40267, A′=33635, v=14704): |T| = 87788.84, ratio 3.7888; ρ=4: ratio 0.16342;
ρ=5: ratio 3.17018; ρ=6: ratio 3.21214. ρ=1,2 draws: 0.

Adversarial structured scan (A ∈ {1,3,5,7}, δ,η ∈ {±1,±3}, ρ = 3..N−3 — including ρ comparable to N,
2112 sums at N = 14,16,18): **max ratio 3.99970** (at N=16, ρ=3, A=3, A′=27, v ≡ −48). Structured ρ ∈ {1,2}
scan (160 sums, N=20, A up to 997, δ,η ∈ {±1,±3,±5}): max |T| = 4.2·10⁻¹¹ — identically zero.

Magnitude spectrum (120 draws each, N=18): continuous accumulation at exactly log₂|T| = (N+ρ)/2 + 2,
i.e. the bound 4·2^{(N+ρ)/2} is approached but never exceeded. C = 4 ≤ 8: the claimed constant holds with room.

**ρ = 1 vanishing claim** (proof step iv): 60 additional random resonant ρ=1 draws at N=18: max |T| = 1.06·10⁻¹¹.
T_N ≡ 0 exactly. CONFIRMED. Numerics show ρ = 2 resonant also vanishes identically (stronger than claimed,
not in contradiction).

**Growth exponent** (fixed draw, N = 12..25): ρ=3: slope 0.599, ρ=4: slope 0.439 — oscillatory magnitudes but
the ratio |T_N|/2^{(N+ρ)/2} stays ≤ 4 at every single N (e.g. ρ=3 endpoint log₂|T_25| = 15.88 = (25+3)/2 + 1.88).
The correct reading is |T_N| = c(N)·2^{(N+ρ)/2}, c(N) ∈ [0,4]: exact square-root growth, uniformly.

## (3) Non-resonance map: t = v₂(v) vs ρ = v₂(d) — the bound is genuinely a stratum phenomenon

Ratios |T_N|/2^{(N+ρ)/2}, max over 8 draws, N ∈ {16, 22} (resonant row t = ρ+1 marked):

- ρ = 1: t = 0..4 → all sums identically 0 (both N).
- ρ = 2: t = 0..4 → all 0; t = 5: nonzero at N=16 (ratio 7.39), 0 at N=22.
- ρ = 3: t=1: 0.707 | t=2: 1.83–1.87 | t=3: 2.83 | **t=4 (resonant): 4.00** | t=5: 5.41–5.64 | t=6: 4.0 → 7.95 (growing).

Sub-resonant (t ≤ ρ+1): square-root holds with constant ≤ 4, monotone in t. Super-resonant (t > ρ+1): the loss
is governed by **t, not ρ**. Deep-t probe (max of 6 draws, log₂|T_N|):

| (ρ,t) | N=15 | N=18 | N=21 | N=24 | reading |
|---|---|---|---|---|---|
| (1,5) | 10.00 | 0 | 0 | 0 | diagonal 2^{2N/3} for N ≤ 3t, then ≡ 0 |
| (1,6) | 10.00 | 12.00 | 0 | 0 | " |
| (1,7) | 10.00 | 12.00 | 14.00 | 0 | exactly 2^{2N/3} up to N = 3t, zero for N ≥ 3t+3 |
| (2,7) | 0 | 13.00 | 14.50 | 0 | ≈ 2^{(N+t)/2} window, then 0 |
| (2,8) | 0 | 0 | 15.00 | 16.50 | ≈ 2^{(N+t)/2 (+½)} |
| (3,7) | 11.00 | 0 | 15.47 | 16.87 | ≈ 2^{(N+t)/2 + 1.5} |
| (3,8) | 11.00 | 13.00 | 0 | 17.47 | " |

Map: for v₂(v) = t > ρ+1 the sums obey square-root in N with conductor loss 2^{t/2} (not 2^{ρ/2}) until the
crossover t ≈ N/3, where they merge into the exact diagonal law 2^{2N/3}; for ρ ∈ {1,2} they die (≡ 0) once
N ≥ 3t+3. Consequently the ρ-normalized ratio grows like 2^{(t−ρ)/2} off-stratum and is unbounded over the full
parameter space — the uniform-in-everything bound with loss 2^{ρ/2} is **specific to the resonant stratum
v₂(v) = v₂(d)+1**, exactly the stratum the §68 relaxed target needs. On that stratum θ = 1/2 < 1, family-summable.

## Verdict

- Identities I1–I3: PASS (exact).
- Resonant bound |T_N| ≤ 32·2^{(N+ρ)/2}: **no counterexample in ~2600 exact sums** (random + adversarial,
  ρ = 1..12, N ≤ 26); empirical sharp constant 4; ρ=1 (and ρ=2) vanish identically as the proof skeleton predicts.
- Sharpness |S_N| = 2^{2N/3} at N ≡ 0 (3): exact, uniform in A, recursion C_M = 4C_{M−3} exact.
- Non-resonant: bound fails off-stratum in the predicted direction (loss driven by v₂(v)), confirming the
  resonance condition is not an artifact of the proof but the true boundary of the phenomenon.

Caveat (Theorem-M discipline): numerics at N ≤ 26 cannot certify uniformity for all N; they confirm every
checkable consequence of the claimed proof skeleton (vanishing at ρ=1, terminal-Gauss constant 4 ≤ 8, exact
recursion, stratum boundary). Grading vocabulary: numerics fully consistent ⇒ **PROVED** (per task convention);
the proof itself still deserves a symbolic pass on step (iv) for ρ = 2 (numerics say the terminal sum vanishes
there too, which the skeleton does not predict — benign but unexplained).
