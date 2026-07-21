# Lean 4 certificates — Erdős p + 2^a + 2^b density program

Machine-checkable Lean 4 certificates produced during an ongoing AI-assisted
research program on Erdős's question about the density of odd integers **not**
representable as `p + 2^a + 2^b` (p prime, a, b ≥ 0).

## What this repository contains

103 Lean source files (see the Correction section below) certifying
**finite and discrete components** of the
program, including:

- exact 2-adic valuation identities and parity lemmas for dyadic Postnikov
  phases (`AGENT*`, `SOL2_*`, `T12_*` files);
- covering-system impossibility certificates and periodic-cover checkers
  (`Standalone*`, `GeneratedIntervalWitness*` files);
- exact algebraic identities used in variance/census computations, including
  counterexample certificates that *refuted* candidate lemmas during the
  campaign (files with `Counterexample` / `Obstruction` in the name);
- `#print axioms` audits in several files for axiom-hygiene verification.

Every file is `sorry`-free. The formal statements in the `.lean` files are the
ground truth for what is certified; no prose claim outside those statements is
part of this repository.

## Correction (2026-07-21)

A post-publication fail-closed rebuild of every file falsified the original
blanket "105 sorry-free files" claim. This commit makes the repository
honest:

- **9 files did not compile as published.** Seven are repaired in place;
  two are withdrawn (below). Of the seven repairs, four are purely
  proof-level with statements byte-unchanged
  (`SOL2_TwistStratumMap`, `SOL2_JointCensusAlgebra`,
  `SOL2_FreshSwarmFKMCrossreadAudit`, `StandaloneDyadicRecurrence`), and
  three required **statement-level corrections**, disclosed here rather
  than made silently:
  - `SOL2_ExponentFloorC2.lean`: `shiftedCollisionIff` was stated over a
    `CommMonoidWithZero`, which has no addition — the published statement
    never elaborated, so it never certified anything. Corrected to
    `CommSemiring` (every other token unchanged). The trivial lemma
    `romanoffTailSplit` was dropped in the same repair.
  - `AGENT4_WeightedCD8Consumer.lean`: `levelThreeDiagonalNormalization`
    and `levelThreeExactDiagonalSquared` were **false as published** at the
    degenerate values `Eᵢ = 0` (Lean's `x/0 = 0` convention; e.g. `F = 1,
    E₁ = E₂ = 1, E₃ = 0` reduces the claim to `1 = 0`). Corrected by adding
    the intended `E₁ ≠ 0, E₂ ≠ 0, E₃ ≠ 0` hypotheses.
  - `SOL2_ReciprocalConicR16Audit.lean`: same missing-nonzeroness
    correction in its `levelThreeDiagonalNormalization`.
- **2 files are withdrawn** rather than restated:
  `SOL2_FullTorusGraphEnergyAlgebra.lean` contained
  `coefficient_sum_substitution` — `(8n² − 16n) + (n² − 8n) = 9n² − 24n`
  over ℕ — which is **false as stated** (natural-number truncated
  subtraction; counterexamples n = 3..7, e.g. n = 3 gives 24 ≠ 9).
  `SOL2_PhysicalCenteredCounterfamily.lean` declared
  `endpoint_value_eq_gap` using division in `ZMod 16`, which has no
  division — the statement never elaborated, so nothing was ever certified.
  Per our fail-closed policy we withdraw rather than weaken or silently
  restate published claims.
- **6 files are not checkable from this repository alone**:
  `SOL2_AffineCubeCircleAudit`, `SOL2_LargeModulusAggregateAudit`,
  `SOL2_LargeModulusOccupancyAudit`, `SOL2_SignedResidualMeanAudit`,
  `SOL2_SixthPowerDiameterCollapseAudit`,
  `SOL2_SixthWindowGlobalBridgeAudit` import `Erdos10.*` modules from a
  companion formalization that is not yet public. They are machine-verified
  against that library on the same toolchain and mathlib pin, and will
  become independently checkable when the companion library is published.

Current honest count: **103 files — 97 verified from this repository alone,
6 verified against the companion library; every file rebuilds with exit 0
and `sorry`-free axiom reports on `leanprover/lean4:v4.19.0` + mathlib
`v4.19.0`.**

## Research corpus (added 2026-07-21)

The full prose research record behind these certificates is now published in
`research/` — the master audit ledger (`research/MATH_NOTES.md`, §0–§138), 162
audit/verdict documents (`research/fable/`), 257 exact-arithmetic check scripts
(`research/checks/`), and the current solver-team working corpus
(`research/endgame-unaudited/`, **unaudited — see its `00_UNAUDITED.md`**).
Start with [`FINDINGS.md`](FINDINGS.md), which maps the results of record and
states precisely what is and is not proved. The fail-closed rules below apply
to the prose corpus exactly as to the Lean files: nothing in it claims a
resolution of the problem.

## What this repository does NOT contain or claim

- **No resolution of the Erdős problem is claimed.** The problem is open.
- The analytic chain of the program (zero-density estimates, exponential-sum
  theorems over Z_2, assembly arguments) is **not formalized here**; those
  results rest on ordinary mathematical proofs and extensive exact numerics,
  and are work in progress under adversarial internal audit.
- The certificates here verify discrete/algebraic substrate lemmas — some of
  which are interesting mainly as *refutations* of natural-looking claims.

## Verification

Toolchain: `leanprover/lean4:v4.19.0` with mathlib `v4.19.0` (see
`lean-toolchain`, `lakefile.toml`).

```
lake env lean <File>.lean    # per-file check (recommended)
lake build                   # NOTE: builds only the Erdos10 root module —
                             # it does NOT check every file in this repo
```

Files were developed and checked individually. Most are standalone against
mathlib; the `Standalone*` / `Generated*` covering-system chain must be
checked in dependency order (imports are explicit in each file), and the six
files listed in the Correction section additionally require the unpublished
companion library.

## Provenance

These certificates were produced by a multi-agent AI research campaign
(Claude and GPT-family agents working in parallel with a shared audit ledger),
orchestrated and directed by the repository owner. All formal content is
machine-verified; treat the Lean kernel, not any AI or human participant, as
the authority on what is proved.

## License

MIT — see `LICENSE`.
