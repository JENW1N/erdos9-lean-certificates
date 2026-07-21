# FABLE E251 VERDICT — fail-closed assessment (2026-07-21 00:05 EDT)

Assessor inputs: `FABLE_E251_CONTENT.md`, `FABLE_E251_BUILDSTATE.md`, the reconstructed
`erdos251_md_latest.md` (5,875 lines, sha `2324a327...`), the live workspace
`/Users/john/Documents/erdos problems attempt gpt suggestions/`, and the parent rollout
`rollout-2026-07-11T23-55-10-019f5476-f4de*` tail (read directly by this assessor,
past the miners' 23:58 EDT cutoff).

## 0. Question being answered

"Is the agent close?" — split three ways per instructions:
(a) close to a COMPILING Lean artifact of what they formalize;
(b) close to a RESOLUTION of Erdős #251;
(c) whether the claimed theorem, even fully formalized, resolves #251.

## 1. New evidence found past the miners' cutoff (this assessor, direct log reads)

The miners' one remaining GAP item is now CLOSED:

- 03:57:45Z — serial `lake -K maxJobs=1 build`: `"exit_code":0`,
  `✔ [2746/2747] Built Erdos251 / Build completed successfully` (in-log display).
- 03:57:52Z — parent launches `lake env lean Erdos251.lean` (direct root source
  elaboration, the check the agents themselves adopted as the trust anchor).
- 03:59:59Z — that cell returns `"exit_code":0`, output empty. **Captured root
  exit-0 on the current sources.**
- 04:00:07-11Z — parent re-hashes: root `Erdos251.lean` = `3589143e...` — matches
  the file on disk right now (re-verified by this assessor at 00:03 EDT).
- ~04:00Z — parent performs the doc integration the miners saw pending:
  `Erdos251.md` diff vs the mined snapshot is exactly two lines — task count
  2,744 → 2,747 and recorded root SHA `996b0869...` → `3589143e...`. The stale-SHA
  discrepancy flagged by miner 0 is resolved; the verdict language is untouched
  (header still "CONDITIONAL (T2)", section 6 still "The verdict therefore remains
  **CONDITIONAL (T2)**").
- 04:02:43Z — parent's own next-step message: "The verified advances sharpen the
  obstruction but do not close T1, so I'm continuing…"

## 2. Statement-fidelity spot-checks (2 of 2 PASS)

**Check 1 — Theorem 7 (headline conditional) vs `PrimeConclusion.lean`.**
- `nthPrime n = Nat.nth Nat.Prime n` (genuine zero-indexed primes, P_0 = 2);
  `weightedTerm q n = q n / 2^(n+1)`. So `∑ weightedTerm nthPrime` IS
  S = Σ P_n/2^(n+1) = Σ p_k/2^k (1-indexed) — the fixed-base series of #251.
- `PrimeHalfBlockConjecture := ∃ U, TailEnvelope primeHalfGap U ∧
  ExactHalfBlockEscape primeHalfGap U`; `ExactHalfBlockEscape` (Escape.lean:88) is
  ∀B>0 ∃N,L>0: −B·blockWeight q N L ≡ 2^(L−1) [ZMOD 2^L] ∧ B·U(N+L) < 2^(L−1) —
  exactly the md's Definition 5, eqs (15)–(16); `blockWeight` Horner recursion
  equals W_{N,L} = Σ_{j<L} 2^(L−1−j) q_{N+j}, eq (13). `TailEnvelope` = md eq (12).
- `primeSeriesValue_irrational_of_halfBlockConjecture : PrimeHalfBlockConjecture →
  IsIrrationalReal primeSeriesValue`, with `IsIrrationalReal x := ¬∃ r : ℚ, x = r`
  (genuine irrationality) and existence supplied by `primeSeriesValue_hasSum`
  (HasSum of the actual prime series to `primeSeriesValue` under the envelope,
  which is part of the conjecture). **Faithful to md Theorem 7. No smuggled
  hypotheses; the conjecture is a hypothesis, not an axiom.**

**Check 2 — Theorem 1 (unconditional classification) vs `Carry.lean`.**
- `hasRationalSum_iff_carry : HasRationalSum q ↔ ∃ B, 0 < B ∧ ∃ c, IsCarry q B c ∧
  CarryVanishes c`, with `HasRationalSum q := ∃ r : ℚ, HasSum (weightedTerm q) r`,
  `IsCarry : ∀ n, B·q n = 2·c n − c (n+1)`, `CarryVanishes : c n / 2^n → 0`.
  **Exactly the md's eq (C)/Theorem 1, including the stated HasSum convention.**

## 3. Verdict

**(a) Compiling Lean artifact: YES — not "close", DONE, with display-grade evidence.**
Root + 110 modules compile from current sources: serial build exit-0 (2,747/2,747)
at 03:57:45Z AND direct root elaboration exit-0 at 03:59:59Z, SHA-pinned to the
files on disk now. Census: 0 `sorry`, 0 `admit`, 0 `axiom` declarations; two exit-0
`#print axioms` audits show `[propext, Classical.choice, Quot.sound]` for the
headline theorems, plus `Lean.ofReduceBool` only on the 5 native_decide lowest-shell
modules (grade those PROVED-numerics-flavored). Their verification hygiene
independently converged on ours (direct-lean over lake-build, SHA pinning,
temp-copy patches).

**(b) Resolution of Erdős #251: NO — and not close.** House rule applied: a
conditional result is not "close to solving". Everything unconditional is
structural (carry classification, equivalences, bridges) or negative (entropy
no-go, countermodels, barriers — including tonight's polylog oscillation barrier,
which KILLS routes rather than opening them). The one load-bearing gap,
`PrimeHalfBlockConjecture` (Lean-equivalent to the odd-arc escape), is graded by
the agents themselves "Lethal: … unproved and may be false." Its sharpest isolated
form — triple-character sums A(M,1), B(M,1) = o(M) over three consecutive primes
mod 8 at the moving critical modulus Q ~ log M — is a hard open analytic-number-
theory estimate; the md itself proves Shiu, Maynard, and Lau each fall short. Nine
days and ~18M tokens have produced an impressive web of ~20 equivalent/sufficient
interfaces and many no-gos, but ZERO unconditional prime-side input; the
trajectory is lateral (mapping the obstruction), not convergent. Their own ledger:
"None of these prime hypotheses is proved."

**(c) Would the claimed theorem resolve #251 if fully formalized? NO — by design,
and they say so.** The header disclaims it in boldface: it "does **not** solve the
fixed-base g_n=2 core of Erdős Problem 251." The series treated IS the correct
fixed-base #251 series (checked above), and the md correctly notes the July 2026
Kovač/ChatGPT note only refutes the variable-denominator variant. The
unconditional Theorem 1 is a genuine new-looking reduction, not a resolution.

**Grades:** Lean artifact = PROVED (exit-0 displays, current sources, kernel
audits; LowestShell cluster PROVED-numerics via ofReduceBool). Headline result =
CONDITIONAL (T2), honestly labeled. Erdős #251 = GAP / open.

**Operational flags for John:** (1) the workspace git repo has ZERO commits —
one bad patch away from losing 9 days of work; (2) the honest-labeling discipline
in the md is exemplary and should be preserved verbatim if any of this is
published or merged into our ledgers.
