# Lean 4 certificates — Erdős p + 2^a + 2^b density program

Machine-checkable Lean 4 certificates produced during an ongoing AI-assisted
research program on Erdős's question about the density of odd integers **not**
representable as `p + 2^a + 2^b` (p prime, a, b ≥ 0).

## What this repository contains

105 Lean source files certifying **finite and discrete components** of the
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
lake build            # full build (downloads mathlib; slow on first run)
```

Files were developed and checked individually; most are independent of each
other and can be checked one at a time against the same toolchain.

## Provenance

These certificates were produced by a multi-agent AI research campaign
(Claude and GPT-family agents working in parallel with a shared audit ledger),
orchestrated and directed by the repository owner. All formal content is
machine-verified; treat the Lean kernel, not any AI or human participant, as
the authority on what is proved.

## License

MIT — see `LICENSE`.
