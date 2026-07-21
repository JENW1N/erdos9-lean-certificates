# FINDINGS — the research corpus behind the certificates

**Status: Erdős problem #9 (density of odd integers not of the form p + 2^a + 2^b)
is OPEN. Nothing in this repository claims otherwise.** This document maps the full
research record published in `research/` on 2026-07-21 so a reviewer can find the
load-bearing results without reading 300 files. The prose corpus is the honest working
record of an AI-assisted campaign: it contains proofs, refutations, dead ends, and
audit verdicts, graded fail-closed throughout.

## Grading discipline (used everywhere)

Every claim in the corpus carries one of: **PROVED** (unconditional, audited),
**CITED** (rests on an exactly-located literature theorem, sighted and load-stated),
**CONDITIONAL** (correct modulo a stated unproved input), **GAP** (incomplete),
**REFUTED** (false, with witness). Results enter the record only through adversarial
audit: independent verifier agents attempt to refute each claim, an adjudicator rules,
and the ruling plus a numeric certificate script is filed. The master ledger
`research/MATH_NOTES.md` (§0–§138) is the chronological record of every ruling.

## Headline results of record (all PROVED / audited unless marked)

**Density and upper-density partials (unconditional):**
- An explicit lower density **c₀ = 0.1348** for odd integers representable as
  p + 2^a + 2^b — the two-power explicit-density record (ledger: the D1 theorem;
  files `research/fable/FABLE_D1_*`).
- Upper density of the exceptional set **d̄(A) ≤ 0.392352**, via ESP liminf
  ≥ 0.107648 (carries a stated folklore-input caveat; ledger §132).

**Analytic dial (the metric the campaign optimizes):**
- Family zero-density record **b\* = 30/13 at σ = 7/10** for characters mod 2^j
  (Theorem GM2, conductor-coset subdivision — the campaign's single dial movement,
  2026-07-13). Conversion gates for two candidate improvements are under blind
  re-verification and are NOT adopted (ledger §119, §128, §138).

**The bulk program (the route to density zero):**
- **Reduction of record** (fully proved): the two-exchange dispersion D₂ reduces to a
  single open lemma ("Lemma R"), with the one-exchange family D₁ closed unconditionally
  at o_W(m⁴) and all structured D₂ sectors (equal-gap, translation, pair-generated,
  gap-value, span/collision, index-sum) closed. Ledger §131, §135;
  `research/fable/FABLE_U5_VERDICT.md`, `FABLE_U8_VERDICT.md`, `FABLE_BATCH2_TRIAGE.md`.
- **Identity of record**: D₂ = (masked prime–prime part) − M_W·m⁴ + o_W(m⁴) with
  explicit local constant (M_7 = 245/15552), plus the positivity corollary proving the
  lower side of Lemma R. Only the upper side remains open.
- **Cross terms closed** via Martin–Mauduit–Rivat, J. Inst. Math. Jussieu 18 (2019)
  189–224, Théorème 1 (citation sighted and verified; applies to cross terms only —
  the record explicitly documents that it does not stretch to prime pairs;
  `FABLE_U10_MMR_G4_AUDIT.md`).
- **Theorem RT**: an averaged Romanoff-tail theorem, unconditional (ledger §132),
  plus a Romanoff toolkit (order-sum convergence, Mersenne and plus-sign averages,
  divisor-incidence counts) reusable for any lacunary shift family.
- **The wall map**: proved impossibility results delimiting the open lemma —
  W13-CARRY, W14-RESTRICTION, W15-SPINE-POINTWISE, W16-TM (per-label floor),
  W17-RIESZ, W18-GLOBALVAR (global variance FALSE, explicit mod-3 witness),
  W19-1THRESH, the Paley–Zygmund s ≤ 1 cap, and L²-inaccessibility of s ≥ 3 sectors.
  These are results: they prove entire method families cannot close the lemma.
- **Problem statement of record** for the remaining work: `FABLE_U9_VERDICT.md` §6
  ("E9-END") — the open content is one lemma with ~7 proved-equivalent packagings
  (masked dispersion / collared lift / multitorus-L² / Walsh / vertex dispersion /
  finite-hash / growing-base band), currently 11 open sectors + a spine + a high-F core.

**Refutations and corrections of record (fail-closed in action):**
- A published citation locator refuted and corrected (the bilinear bound is Vaughan,
  *The Hardy–Littlewood Method* 2nd ed., Thm 3.1; ledger §135).
- Two conversion-gate retries failed and are recorded as failures (§128, §138).
- Numerous refuted routes with witnesses throughout `research/fable/*_AUDIT.md`.

## What is NOT settled

- **Lemma R** (equivalently any of its packagings) is open; therefore density zero
  is open. The literal bulk objective is closed 0%.
- Claims marked CONDITIONAL anywhere in the corpus are consumed nowhere in the
  results above.
- `research/endgame-unaudited/` is a live 9-agent working corpus (~80 files) whose
  claims — including a "middle-pocket" positive-density theorem, a 727/4000 amplitude
  cutoff, and an exact identification of the s = 2 sector — are **UNDER ADJUDICATION
  and are not results of record**. See `research/endgame-unaudited/00_UNAUDITED.md`.

## Map

- `research/MATH_NOTES.md` — master ledger, §0–§138, chronological, every ruling.
- `research/fable/` — 162 audit/verdict/triage/strike documents by the lead auditor
  ("Fable"). Naming: `*_VERDICT.md` = adjudicated rulings (start here);
  `*_AUDIT.md` = single-target verification runs; `FABLE_BATCH*_TRIAGE.md` =
  graded digests of external solver batches; `FABLE_STRIKE_PROMPTS.md` and
  `*_SPEC*.md` = mission specifications (methodology, not results).
- `research/checks/` — 257 exact-arithmetic Python certificates referenced by the
  verdicts (`fractions.Fraction` computations; rerunnable, no dependencies beyond
  the standard library).
- `research/endgame-unaudited/` — the current agent-team blackboard corpus. Unaudited.
- `lean/` root files — the 103 machine-checked certificates (see `README.md`).

The Lean kernel remains the authority for everything in `.lean` files; for the prose
corpus the authority is the audit trail itself — every result of record names its
verdict file and its check script, and a reviewer is invited to re-run both.
