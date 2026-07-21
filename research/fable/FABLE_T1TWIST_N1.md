# FABLE_T1TWIST_N1 — exact numerics for the T1-twist uniform bound

**Verdict: REFUTED.** The target bound
|T_N(ξ)| = |Σ_{x mod 2^N} e_{2^N}(A·H(x) − A′·H(x−v) + ξ·x)| ≤ C·2^{(N+ρ)/2}
uniformly in ξ with an absolute C is **false on the resonant stratum**: there is a thin twist
stratum, **v₂(ξ) = ρ+2 (= v₂(v)+1)**, on which the twisted sum obeys the DIAGONAL law
max|T_N| ≈ 2^{2N/3 + ρ/2}, so the ratio to 2^{(N+ρ)/2} grows like **2^{N/6}** — unbounded.
The ratio already exceeds the banked constant C = 8 at N = 18 (ratio 10.45) and reaches
20.9 at N = 24. Everywhere OFF that stratum the numerics support the bound with the
untwisted constant C = 4 (and 2√2 on the ξ′-odd stratum), so a repaired statement must
either excise v₂(ξ) = ρ+2 or accept the diagonal envelope there.

Scripts (session scratchpad `/private/tmp/claude-501/-Users-john-arc/b3ba2db7-c59e-4af1-861e-81f8e4888f7c/scratchpad/`):
`t1twist_n1.py` (main sweep), `t1twist_growth.py` (growth law + independent verification).
Method: phases f(x) = A·H(x) − A′·H(x−v) computed as **exact integers** mod 2^N
(coefficients c_k = (−1)^{k+1}2^{2k−6−v₂(k)}·inv(odd k) mod 2^64, Horner in uint64 = exact
ring arithmetic, truncation exact — identical to the validated FABLE_TIED_V2 evaluator,
re-cross-checked here against the 96-bit integer evaluator on the counterexample tuple,
2000 points, exact match). Then T_N(ξ) = 2^N·ifft(e(f/2^N))[ξ] gives **every** twist class
ξ ∈ Z/2^N per draw in one FFT (float64; absolute error ≲ 1e-8 vs claimed scale ≥ 2^{5.5};
zero threshold 1e-3). Every FFT extreme was re-verified by direct summation (two different
accumulation orders agree to 10 digits) — 0 discrepancies in all spot checks.

Coverage: N = 10..22 (plus N = 24 shots), ρ = 1..5, random draws (A < 2^16 odd,
|δ|,|η| < 2^10 odd, v = 2^{ρ+1}η) with ALL 2^N twist classes each — ~10^8 individual sums
organized as ~200 full-spectrum FFTs — plus a 1024-config structured adversarial scan
(A ∈ {1,3,5,7}, δ,η ∈ {±1,±3}, ρ ≤ 4, N = 14,16, all ξ).

## 1. Case structure observed (task's expected split, verified on the full object)

| case | stratum | observed behavior | max ratio |T|/2^{(N+ρ)/2} |
|---|---|---|---|
| (i) | v₂(ξ) < ρ | **identically 0** in every configuration tested (all draws, all N ≤ 22, ρ ≤ 5, every ξ class; 0 nonzero out of all structured configs too) | 0 |
| (ii)-odd | v₂(ξ) = ρ (ξ′ odd) | does **NOT** vanish (165 random + 512/512 structured configs nonzero) but uniformly bounded; max ratio = 2.828427 = **2√2 exactly**, stable across all N, ρ | 2√2 |
| (ii)-even, generic | v₂(ξ) ≥ ρ+1, ≠ ρ+2 | bounded, ≤ 4.000 everywhere (with exact-vanishing sub-patterns: v₂(ξ) = ρ+1 gives 0; deep classes vanish for ρ ∈ {1,2} as in the untwisted theorem) | 4 |
| (ii)-even, **BAD** | **v₂(ξ) = ρ+2** | **diagonal blow-up**: max|T| ≈ 2^{2N/3+ρ/2}, ratio ≈ 2^{N/6} → ∞ | 20.9 at N=24, growing |

Note on the earlier probes ("odd twists vanish exactly"): those probes used literally odd ξ,
which for ρ ≥ 1 is case (i) — and case (i) does vanish identically. The ξ′-odd stratum
v₂(ξ) = ρ was untested; it does not vanish but is square-root bounded (2√2).

## 2. Depth table — max ratio |T_N(ξ)|/2^{(N+ρ)/2} by (ρ, t = v₂(ξ)), max over all N ≤ 22 and draws

| ρ \ t | ρ−1≥t (case i) | ρ | ρ+1 | **ρ+2** | ρ+3 | ρ+4 | deeper |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 2.83 | 0 | **15.69** | 4.00 | 0 | 0 (untwisted ρ=1 vanishing) |
| 2 | 0 | 2.83 | 0 | **14.78** | 0 | 4.00 | 3.70 then 0 deep |
| 3 | 0 | 2.83 | 0 | **11.31** | 0 | 2.00 | ≈ 4.00 (all deep t) |
| 4 | 0 | 2.83 | 0 | **11.10** | 2.00 | 3.70 | ≈ 4.00 |
| 5 | 0 | 2.83 | 0 | **10.45** | 1.41 | 2.00 | ≈ 4.00 |

The single bad column is exactly t = ρ+2 = v₂(v)+1 — the twist depth resonant with the
shift depth, one deeper, mirroring the resonance v₂(v) = v₂(d)+1 itself.

## 3. Growth law on the bad stratum (fixed draw, v reduced mod 2^N; max over ξ with v₂(ξ)=ρ+2)

log₂ max|T_N|, with 2N/3 + ρ/2 for comparison:

| N | ρ=1 (law 2N/3+.5) | ρ=2 (law 2N/3+1) | ρ=3 (law 2N/3+1.5) |
|---|---|---|---|
| 10 | 7.000 (7.17) | 7.000 (7.67) | 8.000 (8.17) |
| 12 | 8.886 (8.50) | 9.000 (9.00) | 9.000 (9.50) |
| 14 | 10.000 (9.83) | 10.472 (10.33) | 10.886 (10.83) |
| 16 | 11.472 (11.17) | 11.886 (11.67) | 12.000 (12.17) |
| 18 | 12.886 (12.50) | 13.000 (13.00) | 13.472 (13.50) |
| 20 | 14.000 (13.83) | 14.472 (14.33) | 14.886 (14.83) |
| 22 | 15.472 (15.17) | 15.886 (15.67) | 16.000 (16.17) |
| 24 | 16.886 (16.50) | 17.000 (17.00) | 17.472 (17.50) |

Slope per ΔN=2 cycles through {0.943, 0.557, 0.736} with period 3 — total exactly 4 bits per
6 levels, i.e. the **diagonal recursion C_M = 4·C_{M−3}** signature (|S_N| = 2^{2N/3}).
Empirical envelope on the bad stratum: |T_N(ξ)| ≤ 2·2^{2N/3+ρ/2} at every tested point.
Ratio to the target scale = 2^{N/6+O(1)}: **no absolute constant exists.**

## 4. Explicit counterexamples (all verified by direct summation, FFT-independent; phases exact integers)

All tuples satisfy A, A′ odd, v₂(A′−A) = ρ, v₂(v) = ρ+1 (resonant stratum), v₂(ξ) = ρ+2:

| N | ρ | A | A′ | v | ξ | |T_N(ξ)| | ratio vs 2^{(N+ρ)/2} |
|---|---|---|---|---|---|---|---|
| 22 | 1 | 41803 | 42849 | 4194268 | 97272 | 45450.522 = 2^{15.472} | **15.6926** |
| 22 | 1 | 52501 | 51115 | 4192780 | 59800 | 45450.522 | 15.6926 |
| 20 | 1 | 37373 | 36167 | 980 | 27080 | 16384.000 = 2^{14} | 11.3137 |
| 20 | 2 | 10453 | 7137 | 1042392 | 19728 | 22725.261 = 2^{14.472} | 11.0963 |
| 22 | 3 | 21613 | 17109 | 4189968 | 267616 | 65536.000 = 2^{16} | 11.3137 |
| 24 | 1 | 2433 | 1199 | 16776660 | 257912 | 121094.74 = 2^{16.886} | 20.9050 |

Every ratio above exceeds the banked untwisted constant 4; N ≥ 18 exceeds C = 8; the
N = 22, ρ = 1 tuples exceed 8·2^{11.5} = 23170.5 by a factor 1.96. Not isolated points:
at N = 22, ρ = 1 there are **960 twist classes** with ratio > 8 for a single draw, all with
v₂(ξ) = 3 and ξ′ = ξ/2 in one locked class mod 16 (ξ′ ≡ 4 or 12 mod 16, tuple-dependent) —
i.e. ξ = 2^{ρ+2}·(odd, half of a fixed class mod 4 free), an unbounded family.

## 5. Where the expected proof sketch breaks

The task's case-(ii)-even mechanism — "the twist folds into the linear coefficient at each
rung and the terminal lemma tolerates arbitrary linear coefficient" — is exactly the step
that fails, and only at one depth. Writing ξ = 2^ρξ′, the fold at the first rung x = 2Y
sends the twist ξ′x → 2ξ′Y against the extracted 8, i.e. the K₃-level linear coefficient
picks up ξ′/4: for v₂(ξ′) ≥ 3 this stays even down the ladder (terminal lemma hypothesis
g′ odd survives — and indeed those depths are bounded by 4 or vanish); for v₂(ξ′) ≤ 1 the
derivative stays unit/odd early (vanishing or 2√2-bounded, observed). But at **v₂(ξ′) = 2
exactly** the folded coefficient turns **odd at the K₃/L₄ rung**: the terminal derivative is
no longer of the form 2g with g′ odd, the parity-pairing split degenerates, and the descent
regenerates the diagonal recursion 4× per 3 levels instead of terminating — precisely the
observed 2^{2N/3+ρ/2} law. (Mechanism inferred from the exact recursion signature in §3;
not derived symbolically here — the refutation itself rests only on §4.)

## 6. Consequence for the transfer program

T1-twist **as stated is dead**: no absolute-constant twist-uniform extension exists on the
resonant stratum. Two live repair routes, both now sharply quantified:
(a) **stratum-excised T1-twist**: |T_N(ξ)| ≤ 4·2^{(N+ρ)/2} for all ξ with v₂(ξ) ≠ ρ+2
(numerics fully support this; the 2√2 / 4 / exact-0 sub-structure of §1–§2 is the case map
a proof must reproduce), plus the diagonal envelope |T_N(ξ)| ≤ 2·2^{2N/3+ρ/2} on
v₂(ξ) = ρ+2; a consumer can survive iff the incomplete-window completion either (i) never
generates twists with v₂(ξ) = ρ+2, or (ii) generates ≤ 2^{N/3−ρ/2}-few of them per block.
(b) accept the bad-stratum loss and re-run the (CD4) bookkeeping with the mixed envelope.
Either way the per-ball completion analysis (T1-ledger/T1-depth) must now track the
2-valuation of the recentering twists, not just their existence.
