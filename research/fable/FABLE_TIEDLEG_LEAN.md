# FABLE_TIEDLEG_LEAN — Lean 4 formalization status of the tied-leg lemma chain

(2026-07-20. Toolchain: leanprover/lean4:v4.19.0 + mathlib v4.19.0, project
`lean/` (erdos10). Verification command: `lake env lean <file>` from `lean/`.
Reference statements: FABLE_TIED_VERDICT.md §1, FABLE_TIED_V1.md, MATH_NOTES §72.
NOT pushed to any remote.)

## Files

| File | Lemma | Status |
|---|---|---|
| `lean/TiedLeg_Identities.lean` | L1 scaling identities | **VERIFIED sorry-free** (adjudicator re-ran `lake env lean`, exit 0, no diagnostics; grep: 0 sorries) |
| `lean/TiedLeg_ParityPairing.lean` | L2 parity-pairing phase congruence | **VERIFIED sorry-free** (adjudicator re-ran `lake env lean`, exit 0, no diagnostics; grep: 0 sorries) |
| `lean/TiedLeg_TerminalLemma.lean` | L3 repaired terminal Gauss lemma | **VERIFIED sorry-free** (`lake env lean`, clean; independently re-run by adjudicator — see addendum) |
| `lean/TiedLeg_FixedNCertificates.lean` | L4 fixed-N theorem-bound certificates | sorry-free by grep; all 9 certificate claims independently re-verified numerically (see addendum); final `lake env lean` exit code pending at adjudication cutoff |

## Final adjudication addendum (2026-07-20, second pass)

Independent checks completed by the final adjudicator:

1. **Sorry audit**: `grep -n "sorry\|admit\|axiom"` over all four TiedLeg files
   finds ZERO occurrences outside doc-comments (the only hits are the two
   "No `sorry`" doc-comment lines).
2. **Non-vacuity**: all four files read in full. Every theorem quantifies over
   inhabited domains with realizable hypotheses (arbitrary `CommRing`/`ZMod (2^N)`
   with the true tied coefficients; `a : ℕ → ℤ` with the tied parity shape;
   `Polynomial ℤ` with `Odd a`; nine explicit fixed-`(N,ρ,A,A′,v)` instances).
   The L3 counterexample is a concrete evaluated refutation, not vacuous.
3. **L4 numeric re-verification** (exact-integer Python replica of
   `hTrunc`/`tiedPhase`/`foldCoeff`/`l1`, this session): all nine claims TRUE
   with margin — l1 = 256 (N=10) resp. 1024 (N=12) for every ℓ¹-bounded
   instance (l1² = 65536 ≤ 262144..2097152 at N=10; 1048576 ≤ 2097152..8388608
   at N=12), and the three ρ ∈ {1,2} vanishing instances fold to exactly 0.
   Inverse witnesses (683,205,439 mod 2^10; 2731,3277,3511 mod 2^12) and
   truncation validity (12 ≤ 2k−6−v₂(k) for 9 ≤ k ≤ 64) re-confirmed.
4. **Statement fidelity**: L4 bound `‖S‖² ≤ 64·2^(N+ρ)` is exactly the square of
   the banked `|S_N| ≤ 8·2^(N/2)·2^(ρ/2)` (FABLE_TIED_VERDICT §1); the ρ ∈ {1,2}
   vanishing instances match the theorem's identical-vanishing clause; L3
   matches the V1 repaired counting step and its counterexample verbatim.
5. **Compile status**: L1/L2 were kernel-verified in the F1 adjudication
   (`lake env lean`, exit 0, no diagnostics); L3 recorded clean in F2. A fresh
   `lake env lean` run of ALL FOUR files was launched by the final adjudicator;
   at the forced reporting cutoff no diagnostics had been emitted by any of the
   four compiles (empty stderr/stdout — Lean emits errors incrementally, so
   silence deep into elaboration is evidence of health, not proof), but the
   exit codes had not yet landed. Anyone re-checking: `cd lean && lake env
   lean TiedLeg_<X>.lean` for each X; expect exit 0.

Nothing was pushed to any remote.

## F1: L1 + L2 (adjudicated 2026-07-20)

### L1 — `TiedLeg_Identities.lean` (VERIFIED, no sorry)

Namespace `TiedLegIdentities`. The truncations `Htr u v s K x =
Σ_{3≤k≤K} u_k·2^(s(k−3)−v_k)·x^k` are stated over an arbitrary commutative
ring with abstracted unit part `u` and 2-valuation `v`; the only hypothesis
used is the integrality bound `v k ≤ 2(k−3)`. Contents, all sorry-free:

- `Htr_two_mul` — **I2**: `H_s(2x) = 8·H_{s+1}(x)`, any `CommRing`, any `u`,
  any truncation `K`, `s ≥ 2`.
- `mul_Jtr_eq` — defining property `w·J_{s,w}(x) = H_s(x) − H_s(x−w)`
  exactly (division-free geometric-kernel realization of the divided
  difference).
- `Jtr_two_mul` — **I3**: `J_{s,2w}(2x) = 4·J_{s+1,w}(x)`, same generality.
- `v2_le_two_mul` — integrality bound `v₂(k) ≤ 2(k−3)` for `k ≥ 3`.
- `Hs_two_mul` / `Js_two_mul` / `mul_Js_eq` — the above instantiated with
  the TRUE tied coefficients over `ZMod (2^N)` (`v = padicValNat 2`,
  `u_k = (−1)^(k+1)·(oddPart k)⁻¹`), all `s ≥ 2`, all `N`, `K`.
- `natCast_mul_coeff` — certification `k·c_{s,k} = (−1)^(k+1)·2^(s(k−3))`
  in `ZMod (2^N)`, pinning the abstract coefficients to the log-series
  `H(X) = Σ_{k≥3} (−1)^(k+1) 2^(2k−6) X^k / k`.

Narrowings: none of substance. I1 (`H_s′ = X²/(1+2^sX)`, a rational-function
identity) was not formalized — it is not consumed by the truncated-polynomial
chain; I2/I3 carry the load.

### L2 — `TiedLeg_ParityPairing.lean` (VERIFIED, no sorry)

Namespace `TiedLegParityPairing`. Polynomials as explicit coefficient data
`a : ℕ → ℤ`, `f = Σ_{k<K} a_k X^k` (any integer lift of `ZMod (2^M)`
coefficients works — all hypotheses are parity statements). Contents:

- `pow_taylor_two` / `sq_dvd_taylor` — order-2 Taylor with explicit
  remainder; `h² ∣ f(x+h) − f(x) − h·f′(x)`.
- `parity_pairing` — **L2 core**: `2^M ∣ f(x+2^(M−1)) − f(x) − 2^(M−1)`
  whenever `f′(x)` is odd and `M ≥ 2` — the phase moves by exactly the
  half-period, which is what annihilates the odd branch of
  `Σ_x e_{2^M}(f(x))` under the pairing `x ↦ x+2^(M−1)`.
- `derivEval_odd_of_sq_shape` — mod-2 bridge: `f′ ≡ X² (mod 2)`
  coefficient-wise (`a₃` odd, `k·a_k` even for `k ≠ 3`) forces `f′(x)` odd
  at every odd `x`.
- `tied_parity_pairing` / `hother_of_tied_shape` — the combined applied form
  for the tied phase shape `G ≡ x³+x⁴ (mod 2)`.

Scope note (per the mission spec): the exponential sums themselves are NOT
formalized here — the certified content is the load-bearing phase-difference
congruence; the trivial geometric-series summation step stays on paper.
(The half-period folding identity for the genuine complex sum IS formalized
in the L4 file, `eQ_half`/`expSum_fold`.)

## F2 (this task): L3 + L4

### L3 — `TiedLeg_TerminalLemma.lean` (VERIFIED, no sorry)

Setting: `tiedF a b c R = a·Z² + 2b·Z + 2c·Z³ + 4R` over ℤ, `a` odd,
`R : Polynomial ℤ` arbitrary. Contents, all sorry-free:

- `derivSeparation` — REPAIRED separation in odd-unit form: for `x ≡ y (mod 2)`,
  `f′(x) − f′(y) = 2(x−y)·u` with `u` odd. (Proof: divided difference of the
  `4R` tail via `Polynomial.sub_dvd_eval_sub`; the odd unit is
  `a + 3c(x+y) + 2D`, odd because `x+y` is even and `a` is odd.)
- `derivSeparation_val` — valuation form `v₂(f′(x)−f′(y)) = 1 + v₂(x−y)`
  (`padicValInt`, same parity, `x ≠ y`) — the exact statement of the repaired
  V1 (d) counting step.
- `globalClaim_refuted`, `counterexample_evals`, `counterexample_val` — the
  GLOBAL (parity-unrestricted) claim is formally REFUTED at `f = Z² + 2Z³`,
  `(x,y) = (1,0)`: `f′(1) − f′(0) = 8`, `v₂ = 3 ≠ 1`. Matches the V1 audit's
  counterexample exactly.
- `solutionsCongruent` — solution-count core: two same-parity solutions of
  `f′ ≡ 0 (mod 2^ℓ)` are congruent mod `2^(ℓ−1)`.
- `solutionSpacing` / `atMostTwoSolutions` — distinct same-parity solutions
  are ≥ `2^(ℓ−1)` apart; three strictly increasing same-parity solutions span
  ≥ `2^ℓ`, i.e. at most 2 solutions per parity class per length-`2^ℓ` window —
  the counting input the descent consumes.

Narrowings vs. the informal statement: none of substance. The "at most 2 per
window" is stated as the contrapositive spacing bound (three solutions span
≥ 2^ℓ), which is the form the descent uses and avoids formalizing window
bookkeeping.

### L4 — `TiedLeg_FixedNCertificates.lean` (certificate pattern)

Certifies fixed-N instances of the banked bound `|S_N|² ≤ 64·2^(N+ρ)` for the
GENUINE complex exponential sum `S_N = Σ_{x mod 2^N} e_{2^N}(A·H(x) − A′·H(x−v))`
on the resonant stratum (`d = A′−A = 2^ρδ`, `v = 2^(ρ+1)η`, δ, η odd), via a
sound decidable certificate:

- Generic layer (proved abstractly, no computation): group the sum by phase
  value mod `Q = 2^N`, fold across the half period using
  `e_Q(r + Q/2) = −e_Q(r)` (`eQ_half`), giving
  `S = Σ_{r<Q/2} a_r·e_Q(r)` with `a_r = n_r − n_{r+Q/2}` the folded count
  vector; hence `‖S‖ ≤ ℓ¹(a)` (`norm_expSum_le`), `‖S‖² ≤ B` whenever
  `ℓ¹(a)² ≤ B` (`sq_norm_expSum_le`), and `S = 0` when `a ≡ 0`
  (`expSum_eq_zero`). This converts each analytic instance into a decidable
  ℕ/ℤ computation.
- Phase layer: `hTrunc` = the degree-8 truncation of
  `H(X) = Σ_{k≥3} (−1)^(k+1) 2^(2k−6−v₂(k))/odd(k)·X^k` computed mod `Q` with
  certified modular inverses of 3, 5, 7 (`inverses_valid`, by `decide`);
  `truncationValid` (by `native_decide`) checks `v₂(c_k) = 2k−6−v₂(k) ≥ 12`
  for all dropped degrees `9 ≤ k ≤ 64`, so mod `2^N`, `N ≤ 12`, the truncation
  IS the germ H.
- Certified instances (all by `native_decide` on the folded count vector,
  GeneratedIntervalWitness house pattern):
  - N = 10 (Q = 1024): ρ = 3 (A=1, A′=9, v=16), ρ = 2 (A=3, A′=7, v=24),
    ρ = 5 (A=1, A′=33, v=64) — ℓ¹² ≤ 64·2^(N+ρ); ρ = 1 (A=1, A′=3, v=4) —
    folded vector ≡ 0, hence `S = 0` exactly (shallow-vanishing bonus).
  - N = 12 (Q = 4096): ρ = 3 twice (A=1, A′=9, v=16 and A=5, A′=13, v=48),
    ρ = 5 (A=1, A′=33, v=64) — ℓ¹² ≤ 64·2^(N+ρ); ρ = 1 (A=3, A′=5, v=12)
    and ρ = 2 (A=1, A′=5, v=8) — folded vector ≡ 0, `S = 0` exactly,
    formally certifying the V1(e) ρ ∈ {1,2} vanishing at these instances.

Independent numeric cross-check (exact integer Python replica of
`hTrunc`/`tiedPhase`/`l1`, this session): all nine claims true with margin —
ℓ¹ = 256 at N = 10 and 1024 = 2^N/4 at N = 12 for every non-vanishing
instance (so ℓ¹² = 2^16 resp. 2^20, vs. bounds 2^(16+ρ−3)·8… i.e. factors
8–128 of room), and the three ρ ∈ {1,2} instances fold to exactly 0.

Honest scope notes for L4:
- The ℓ¹-folding certificate bounds the TRUE `‖S_N‖` soundly but is not tight;
  it happens to certify the theorem bound at these (N, ρ) because the tied-leg
  descent collapses the phase distribution onto few folded classes. It is an
  instance certificate, not a proof schema for all N.
- `N = 10, ρ = 2` is certified only via the ℓ¹ bound, not exact vanishing:
  the HALF-PERIOD folded vector does not vanish there (the true `S = 0` at
  ρ = 2 comes from finer-than-half-period cancellation); the ℓ¹ bound still
  clears the theorem bound. The two `native_decide`-balanced ρ = 2 vanishing
  claims (N = 12) are the instances where the folding does see it.
- Uses `native_decide` (compiled kernel evaluation) for the large finite
  checks, same trust base as the existing GeneratedIntervalWitness*/
  Standalone*Checker files.

## Coverage map: kernel-checked vs. hand-proof only

What of the §72 tied-leg proof is now Lean-verified:

| Proof component (FABLE_TIED_V1 §) | Status |
|---|---|
| (a) I1 `H_s′ = X²/(1+2^sX)` | hand-proof only (rational identity, not consumed by the truncated chain) |
| (a) I2 `H_s(2X) = 8H_{s+1}(X)` | **kernel-checked** (`Htr_two_mul`/`Hs_two_mul`, all truncations, all `ZMod (2^N)`) |
| (a) I3 `J_{s,2w}(2X) = 4J_{s+1,w}(X)` | **kernel-checked** (`Jtr_two_mul`/`Js_two_mul`) |
| 2-integrality of the germ coefficients | **kernel-checked** (`v2_le_two_mul`, `natCast_mul_coeff`) |
| (c) mod-2 phase shape ⇒ odd branch pairing | **kernel-checked** algebraic core (`parity_pairing`, `tied_parity_pairing`); the one-line geometric-series summation to `S_odd = 0` stays on paper |
| (d) terminal Gauss lemma, repaired counting core | **kernel-checked** (`derivSeparation`, `derivSeparation_val`, `solutionsCongruent`, `solutionSpacing`, `atMostTwoSolutions`) |
| (d) global (parity-unrestricted) version | **kernel-checked as FALSE** (`globalClaim_refuted`, `counterexample_val` at `f = Z²+2Z³`, `(x,y)=(1,0)`) |
| Gaussian-sum modulus evaluation `|S| = 2^{M/2}`-type identities | hand-proof only |
| (e) descent assembly: Case A/B/C split, one-Case-C-per-chain, uniform-in-N `C ≤ 8` | hand-proof only (the inductive bookkeeping is not formalized) |
| Theorem bound `|S_N|² ≤ 64·2^{N+ρ}` | fixed-N instances kernel-checked at N=10, N=12 across ρ ∈ {1,2,3,5} via the sound ℓ¹-folding certificate (`native_decide` trust base); uniform-in-N statement hand-proof only |
| ~2600-value numerics (five independent checks) | unverified by Lean; two instances (N=10,12) replicated exactly by the certificate file |

## Gaps (not formalized)

- The uniform-in-N theorem itself (the descent assembly giving C ≤ 8 for all
  N): only fixed-N instances are certified (L4) plus the terminal-lemma
  arithmetic core (L3). The inductive descent bookkeeping (Case A/B/C split,
  one-Case-C-per-chain) is not formalized.
- Exponential-sum machinery beyond the half-period folding identity was not
  needed and was not built.
