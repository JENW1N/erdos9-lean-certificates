# FABLE E251 CONTENT REPORT (content miner, 2026-07-21 ~00:00 local)

Sources: the live workspace `/Users/john/Documents/erdos problems attempt gpt suggestions/`
(read directly), cross-checked against the codex rollout tree
`/Users/john/.codex/sessions/2026/07/**/rollout-*.jsonl`.

Reconstruction provenance: 21,069 `patch_apply` records touching `Erdos251.md` across the
July tree collapse to 504 unique change hashes after dedupe; every `Erdos251.md` patch
event inside tonight's three sessions (23-11-36, 23-12-04, 23-12-26) is a byte-identical
replay of parent history (all stamped 03:12:36-37Z at session load). The latest genuine
patch is 2026-07-21T03:46:56Z in the long-running parent session
`rollout-2026-07-11T23-55-10-019f5476-f4d*`, which matches the on-disk file mtime
(Jul 20 23:46 local). The on-disk `Erdos251.md` (5,875 lines, sha256
`2324a327707c4429d11cd889f3062ccfe83edc048c061215cd8de5f7db367605`) is therefore the
latest version; it is copied verbatim to the scratchpad as `erdos251_md_latest.md`.

---

## 1. Exact problem statement and claimed approach

Erdős Problem 251 as treated here: with zero-indexed primes P_0=2, P_1=3, ...,
decide irrationality of

    S = sum_{n>=0} P_n / 2^(n+1).

The md notes the problem "is still listed as open on the Erdős Problems page"
(erdosproblems.com/251) and that "The page records Erdős's stronger conjecture for every
positive power of P_n." It also records that a July 2026 two-page note (ChatGPT 5.4 Pro,
orchestrated by Vjeko Kovač) disproves the BROADER variable-denominator assertion
(constructing g_n >= 2, g_n = o(p_n), with sum p_n/(g_1...g_n) = 1), which "does not
address the fixed choice g_n = 2 studied here."

Approach (title: "an exact carry classification and a conditional dyadic-block
criterion"):

1. Exact reduction to half-gaps: S = 5/2 + H_0 where a_n = (P_{n+2}-P_{n+1})/2 and
   H_N = sum_j a_{N+j}/2^(j+1). (Abel summation; the boundary P_N/2^N -> 0 is proved
   automatic from summability of either series, no PNT needed.)
2. Theorem 1 (unconditional, "T3"): exact integral-carry classification. For any
   nonnegative integer sequence q,
   X(q) = sum q_n/2^(n+1) is rational  <=>  exist B >= 1 and integer carries c_n with
   B q_n = 2 c_n - c_{n+1} and c_n/2^n -> 0. The carry path is unique for fixed B;
   residues mod B are eventually periodic (finite automaton) but the carry quotient
   lives in an unbounded state space, which is exactly why no gap recurrence follows.
3. Conditional theorem ("T2"): Definition 5 defines `ExactHalfBlockEscape` (for every
   B there are N, L with -B W_{N,L} = 2^(L-1) mod 2^L and B U_{N+L} < 2^(L-1), where
   W_{N,L} = sum_{j<L} 2^(L-1-j) a_{N+j} and U is a positive tail envelope).
   `PrimeHalfBlockConjecture` asserts such an envelope exists for the prime half-gaps.
   Theorem 7: PrimeHalfBlockConjecture => S exists and is irrational. This implication
   (and a large web of equivalent or sufficient finite interfaces) is Lean-verified.
4. A large derived interface layer: denominator-free `DominantHalfBlocks`, odd-residue
   arc conditions exactly EQUIVALENT to irrationality (given summability), history-
   adaptive next-prime bad-set avoidance, moving-window nonsaturation counts (target
   N1), collision/variance/top-mass/discrepancy/representative "bridge" criteria
   (targets N1v, N1h, N1hr, N1t, N1a, N1d, N1r, N1rv, N1rd, N1rt, N1w, N2, N3), and
   congruent-prime-string routes. All bridges are Lean-verified implications; all
   prime-side analytic inputs are open.

## 2. Theorem map per the md's own ledger

Header verdict (exact quote, lines 3-7):

> **CONDITIONAL (T2, Lean-verified implication).** The irrationality of the prime
> series is proved from the explicit `PrimeHalfBlockConjecture` below.  Unconditionally,
> the work closes the T3 exact carry classification and identifies the remaining
> prime-gap obstruction; it does **not** solve the fixed-base \(g_n=2\) core of
> Erdős Problem 251.

Section 6 "Outcome ranking" (the md's own status ledger):

- PROVED, unconditional (T3/structural): Theorem 1 exact carry classification,
  uniqueness, prime specialization, finite-state residue periodicity (explicitly NOT
  finite-state gaps), automatic summation boundary; rational countermodels/barriers
  (log-order gap countermodel with qualitative divisible runs; oscillating carries with
  unit-gap runs; polylog-bounded refinement q_n = O((log n)^2), q_n <= 16 sqrt(n+2));
  rigidity, obstruction, no-go and countermodel theorems (entropy no-go killing the
  path/dense-cluster certificate for every odd b >= 3; pair-uniform cyclic countermodel;
  clustered and periodic countermodels; automatic-feasibility barrier; odd-affine
  invariance; exact Haar/Fejer/lag/pair/triangular identities).
- PROVED, conditional implications ("closed implications"): about twenty named prime
  hypotheses each with a Lean-verified implication chain to canonical irrationality
  under explicit summability, including `PrimeHalfBlockConjecture`,
  `PrimeAdaptiveHalfBudgetOccupancy`, `PrimeAdaptiveQuarterWindowEstimate`,
  `PrimeAdaptiveCollisionWindowEstimate`, `PrimeAdaptiveUnscaledCollisionTailProductEstimate`,
  `PrimeAdaptiveOptimalCollisionVarianceEnvelopeEstimate`, `PrimeAdaptiveTopMassEnvelopeEstimate`,
  `PrimeAdaptiveTrimmedPositiveDiscrepancyEnvelopeEstimate`,
  `PrimeAdaptivePositiveRepresentativeEnvelopeEstimate`,
  `PrimeAdaptiveExactRepresentativeCollisionVarianceEnvelopeEstimate`,
  `PrimeAdaptiveRepresentativeHighModeVarianceEnvelopeEstimate`,
  `PrimeAdaptiveRepresentativeCollisionVarianceEnvelopeEstimate`,
  `PrimeAdaptiveRepresentativePositiveDiscrepancyEnvelopeEstimate`,
  `PrimeAdaptiveRepresentativeTopMassEnvelopeEstimate`,
  `PrimeAdaptiveWeightedTransversalEnvelopeEstimate`, `TailDominatingPowerDivisibleRuns`,
  `PrimeTailDominatingCongruentStrings`. The ledger states plainly: "None of these
  prime hypotheses is proved."
- PROVED, exact equivalences: given summability, irrationality is Lean-verified
  EQUIVALENT to the canonical odd-arc escape in several normalizations (exact-base,
  cofinal-base, joint-cofinal, eventual avoidance, moving-window nonsaturation);
  `PrimeMomentCountConjecture` and `PrimePrefixTailEscapeConjecture` are Lean-verified
  exactly equivalent to `PrimeHalfBlockConjecture`.
- OPEN (all of them prime-side analytic estimates): every occupancy/collision/support/
  discrepancy/location input above; the near-uniform collision estimate; F_j = o(M^2)
  high-shell cancellation (at j=1 this REQUIRES the explicit fixed-modulo-eight
  three-consecutive-prime triple-character sums A(M,1), B(M,1) = o(M)); the
  tail-dominating congruent-string existence (N3); Shiu/Maynard/Lau are each shown to
  fall short of the critical dyadic modulus Q = 2^(K+1) ~ log M.
- The md's own bottom line (section 6, exact quote): "The verdict therefore remains
  **CONDITIONAL (T2)**.  The requested half-block route and the exact canonical
  diagonal arc condition are both unproved for prime half-gaps.  The unconditional
  structural content does not include finite-automaton rigidity of the gaps."

## 3. Intended final theorem: full, partial, or conditional?

CONDITIONAL, and the write-up is explicit and repeatedly honest about it. There is no
claim of resolving #251. The abstract's operative claims (exact quotes):

> "The T2 conjecture implies that \(S\) is irrational.  The implication, the exact
> normalization, the carry classification, the prime specialization, the automatic
> summation boundary, convergence under the stated tail envelope, and the finite-state
> assertions are all checked in Lean 4 with no `sorry`, `axiom`, or `admit`."

Honest-status sections exist and are prominent: the boldface header verdict (quoted in
section 2 above), section 6 "Outcome ranking", section 7 "What remains open and the next
idea" (single remaining T2 gap = `PrimeHalfBlockConjecture`, equivalently
`PrimePrefixTailEscapeConjecture`; the "single most promising next idea" is a
"predictable-shift consecutive-prime large-sieve estimate" giving F_1 = o(M^2) at
Q = 2^(K+1) ~ log M, first concrete test N1-triple-test: the two chi_4/chi_8/chi_-8
triple-character sums o(M)), and section 8 "Ranked failure audit", whose first item is:

> "**Lethal: `PrimeHalfBlockConjecture` is unproved and may be false.**  The T2 verdict
> is conditional; no wording in this paper upgrades it to T1."

Audit items also flag: the proposed Lau-v1 dyadic modification is "a proposed
modification, not a quoted theorem"; BHP tail envelope is a paper-level input (not
formalized); tautology risk (equivalent reformulations are not evidence); the diagonal
arc scan used a finite-tail ceiling (numerics-grade only); `native_decide` finite
certificates rely on Lean's compiler-backed `Lean.ofReduceBool` (disclosed; no
user-declared axiom).

## 4. Lean file inventory (root + 110 modules under Erdos251/)

Root `Erdos251.lean` (212 lines, 105 imports) re-exports all modules so the default
build verifies everything; `NewAxiomAudit.lean` (#print axioms for the six newest
theorems). One line per module:

- AdaptiveAllBad.lean: fixed-pair all-bad classification: bad at every length iff b*H_T is an integer; witness tower collapse.
- AdaptiveEscape.lean: adaptive escape / eventual-avoidance equivalences; same-endpoint rebasing, cofinal-base equivalence, no-reentry monotonicity.
- AdaptiveQuarter.lean: quarter-scale interface: low sliding-block witness count vs large-tail exceptions => nonsaturation (T2 bridge).
- AdaptiveQuarterCollisionAggregatePacking.lean: partition into lag-blocks; aggregate return bounds => collision control (packing theorem).
- AdaptiveQuarterCollisionAggregateProduct.lean: aggregate return feed into the cutoff-free product route for the native prime-prefix word.
- AdaptiveQuarterCollisionClusteredCountermodel.lean: clustered word with optimal global collision violating the near-uniform Fejer target (sufficiency-not-necessity witness).
- AdaptiveQuarterCollisionDyadic.lean: residue-fiber sizes modulo 2^k; adjacent-scale collision bookkeeping.
- AdaptiveQuarterCollisionDyadicTelescope.lean: one-step dyadic/Haar telescope identity across adjacent powers of two.
- AdaptiveQuarterCollisionFejer.lean: Fejer-weighted moving-window collision decomposition (A10n-fejer).
- AdaptiveQuarterCollisionFejerConclusion.lean: cofinal Fejer lag balance => moving-window nonsaturation => canonical irrationality.
- AdaptiveQuarterCollisionFejerProduct.lean: calibrated Fejer ratio Gamma_B and its product-route threshold.
- AdaptiveQuarterCollisionFourierFejer.lean: additive-character formula isolating the nonzero-frequency Fejer term.
- AdaptiveQuarterCollisionFourierModes.lean: primitive character mode sums S_J(t) (input to the N1 large-sieve identity).
- AdaptiveQuarterCollisionLags.lean: exact lag decomposition of collision mass; overlapping vs disjoint-block lags (A10n-lag).
- AdaptiveQuarterCollisionLongLagSuffix.lean: long-lag shifted block = translated native endpoint-prefix fiber (marginal equidistribution is circular).
- AdaptiveQuarterCollisionPacking.lean: occurrence counts and same-fiber return packing bounds (A10n-pack).
- AdaptiveQuarterCollisionPackingLimit.lean: dyadic-scale schedule limit form of packing.
- AdaptiveQuarterCollisionPackingPrime.lean: ordered equal-value pair counts for the prime word.
- AdaptiveQuarterCollisionPackingProduct.lean: lag-dependent return bounds feeding the product criterion.
- AdaptiveQuarterCollisionPackingRate.lean: summed shifted-block budget => packing rate.
- AdaptiveQuarterCollisionPairs.lean: ordered-pair form of collision mass; exact pair identity (A10n-pair).
- AdaptiveQuarterCollisionParity.lean: parity of binary prefix numerators; all-mode parity identities.
- AdaptiveQuarterCollisionPeriodicCountermodel.lean: periodic residue word countermodel.
- AdaptiveQuarterCollisionPrimeEndpoint.lean: clearing the half-gap denominator = doubled-modulus collision of an augmented K+2 prime window.
- AdaptiveQuarterCollisionPrimeTriangular.lean: nested triangular tower collapses to terminal half-gap blocks bit by bit (no-gain theorem).
- AdaptiveQuarterCollisionProduct.lean: cutoff-free product inequality 27 b S C <= 4 M^3 => nonsaturation (A10n*).
- AdaptiveQuarterCollisionProductNecessary.lean: diagonal lower bound; exact necessary condition 27 b S <= 4 M^2.
- AdaptiveQuarterCollisionRepresentativeFourier.lean: cyclic least-positive rank via translation; representative Fourier setup.
- AdaptiveQuarterCollisionRepresentativeHighModes.lean: two-level histogram rank-sensitive high-mode variance theorem (deletes shells below j, keeps kappa > b).
- AdaptiveQuarterCollisionRepresentativeHighModesAffine.lean: odd-affine invariance at every dyadic quotient (shifted shell = fixed-prefix shell).
- AdaptiveQuarterCollisionRepresentativeHighModesBridge.lean: exact representative split/Haar-tail bridge (collision-counting helper).
- AdaptiveQuarterCollisionRepresentativeHighModesConditional.lean: exact conditional chi-square form of the high-mode excess.
- AdaptiveQuarterCollisionRepresentativeHighModesLowestShell.lean: lowest retained shell = fixed-modulo-eight three-consecutive-prime statistic, necessary part of F_1.
- AdaptiveQuarterCollisionRepresentativeHighModesLowestShellCharacters.lean: exact chi_4, chi_8, chi_-8 triple-character form and energy identity.
- AdaptiveQuarterCollisionRepresentativeHighModesLowestShellCohomology.lean: divergence-free/coboundary-orthogonality of the shell weights; phase-mass reduction to P0-P2, P1-P3.
- AdaptiveQuarterCollisionRepresentativeHighModesLowestShellConstantTripleBarrier.lean: constant residue triples lie in phase class zero; small real correlation forces nonconstant phase-two mass (Maynard-style constant strings cannot cancel the shell).
- AdaptiveQuarterCollisionRepresentativeHighModesLowestShellMultiplicativeCoboundary.lean: pair potential z = i^(2a+b) telescopes only multiplicatively; additive sum = centered chordal variation; additive no-go.
- AdaptiveQuarterCollisionRepresentativeHighModesLowestShellPairCountermodel.lean: pair-uniform cyclic word (every letter 4x, every ordered pair once) with macroscopic triple coefficient; 1- and 2-point equidistribution insufficient.
- AdaptiveQuarterCollisionRepresentativeHighModesLowestShellShift.lean: shell stationarity: depth change costs at most 2(K-1) endpoint terms.
- AdaptiveQuarterCollisionRepresentativeHighModesPrime.lean: prime mixed-radix digit coding of representatives; prime specialization of high-mode escape.
- AdaptiveQuarterCollisionRepresentativeScale.lean: generic least-positive representative at vertical scales; exact recurrences.
- AdaptiveQuarterCollisionRepresentativeScaling.lean: rescaling cannot improve normalized representative escape (obstruction).
- AdaptiveQuarterCollisionRepresentativeTopMass.lean: rank-weighted mass; cumulative top-mass (Lorenz-profile) bridge to escape.
- AdaptiveQuarterCollisionRepresentativeVariance.lean: exact centered rank moment 3(2W - n(q+1))^2 <= (q^2-1)E; kappa > b near-uniform threshold.
- AdaptiveQuarterCollisionRestricted.lean: restricted-base-set collision product theorem (discard long-span blocks without cross terms).
- AdaptiveQuarterCollisionReturnAggregate.lean: joint prefix/block return fibers, aggregate class returns.
- AdaptiveQuarterCollisionReturns.lean: exact prefix concatenation and return identities.
- AdaptiveQuarterCollisionShiftedSuffix.lean: long block mod 2^L = terminal suffix (shift reduction).
- AdaptiveQuarterCollisionSupport.lean: occupied residue support R > bB pigeonhole route (N1s).
- AdaptiveQuarterCollisionSupportAllocatedModes.lean: allocation-sharp two-level mode statistics preserving coarse-fiber capacity.
- AdaptiveQuarterCollisionSupportDiscrepancy.lean: positive centered discrepancy P_+ bridge (positive-L^1 certificate, N1d).
- AdaptiveQuarterCollisionSupportHighModes.lean: support-only high-mode variance (deletes first Haar shell at cost 2b -> 4b).
- AdaptiveQuarterCollisionSupportPaths.lean: r+1 consecutive scaled residues as decoded paths (dense-cluster certificate).
- AdaptiveQuarterCollisionSupportPathsEntropyBarrier.lean: entropy no-go: canonical cutoff gives #s <= V(2B)^r, killing the path certificate for odd b >= 3.
- AdaptiveQuarterCollisionSupportProfile.lean: bounded-envelope subset profile; monotone ambient cutoff, minimum-envelope transversal.
- AdaptiveQuarterCollisionSupportTopMass.lean: top-bB class mass certificate T_bB + H < n (N1t).
- AdaptiveQuarterCollisionSupportTrimmedDiscrepancy.lean: trimmed positive-discrepancy certificate (N1a), Q T_bB <= (bB)n + P_bB.
- AdaptiveQuarterCollisionSupportVariance.lean: near-uniform histogram variance => support (one-sided fallback).
- AdaptiveQuarterCollisionSupportVarianceBalanced.lean: two-sided centered-variance lemma under 2bB <= q.
- AdaptiveQuarterCollisionSupportVarianceOptimal.lean: optimal two-sided variance criterion, only bB < q (removes first-half restriction).
- AdaptiveQuarterCollisionSupportWeighted.lean: weighted transversal: distinct positive witnesses => triangular-number bound (N1w).
- AdaptiveQuarterCollisionTopMassReturns.lean: same-value return starts within top-mass classes (feeds N1t).
- AdaptiveQuarterEnergy.lean: scaled finite-block residue mod 2^(K+1); collision-energy criterion at arbitrary cutoff.
- AdaptiveQuarterEnergyOdd.lean: odd-multiplier scaling invariance of the energy criterion.
- AdaptiveResidue.lean: binary append recurrence; history-adaptive next-prime bad-set identities and sharp finite bad-class count.
- AdaptiveWindow.lean: moving-window bad-hit counting (the N1 nonsaturation interface).
- AdaptiveWindowDensityRigidity.lean: neighboring no-wrap bad endpoints obey an exact integer equation below half modulus.
- AdaptiveWindowOccupancy.lean: exact occupancy mass, flexible-weight audit (tautology guard), substantive half-budget implication (A10c').
- AdaptiveWindowPrefix.lean: prefix-window/actual-prime-window equality.
- AdaptiveWindowRigidity.lean: exact one-step sliding recurrences; saturated-window near-integer rigidity (A10i) and automatic feasibility (A10i').
- AdaptiveWindowTail.lean: exact telescoping of normalized dyadic tails; deterministic tail budget (A10d).
- BlockCore.lean: binary-weighted block value W_{N,L}; concatenation, reindexing, suffix reduction, dyadic-ramp factorization and parity criterion.
- CanonicalTailEnvelope.lean: canonical ceiling envelope ceil(H_E): recurrence, decay, exact criteria.
- Carry.lean: weighted series terms, carry recurrence and boundary, telescoping identity (6), Theorem 1 classification, uniqueness, finite-state residue periodicity.
- CarryDyadicMirror.lean: dyadic carry filtration and aggregate reverse bounds (valuation mirror).
- CriticalCongruentCofinalBreak.lean: b=3 specialization: every critical string ends at an immediate residue break with 3g < 2Q.
- CriticalCongruentNextGap.lean: forced next-gap bound < 2Q/b after a tail-dominating string.
- CriticalCongruentStringHalfBlocks.lean: 2^K-divisible K+1 blocks agree with prescribed half-blocks (string => run bridge).
- CriticalCongruentStrings.lean: consecutive primes congruent mod 2^(K+2) <=> divisible half-gap runs (A10m bridge).
- CriticalCongruentTailSplit.lean: reverse one-step recurrence for the canonical integral tail envelope.
- CriticalCongruentTransitionCriterion.lean: parity-completed transition criterion (N3): b(m_E + (m_E mod 2)) < Q form, Lean-equivalent restatement.
- CriticalDivisibleRuns.lean: TailDominatingPowerDivisibleRuns => escape => canonical irrationality (A10l).
- DyadicDivisorMass.lean: exact two-adic factorization of prefix numerators; multiscale divisor-mass escape route.
- DyadicMomentCount.lean: ambient p-moment + unweighted fiber count => escape (moment/count interface).
- DyadicTailAverage.lean: conditional first-moment escape on a divisible-prefix fiber => dominant half-blocks.
- EndpointDesign.lean: endpoint-design involution and parity kernels; forbidden affine values after label lists.
- EndpointReachability.lean: forbidden-set recurrence, saturation, and the G <= 2^(d-1) + d design bound.
- EndpointRigidity.lean: normalized endpoint scaling/padding; prescribed-endpoint half-block lifting.
- Escape.lean: normalized tails H_N, ResidueEscape/ExactHalfBlockEscape/DominantHalfBlocks, Lemma 6 and Theorem 7 generic forms.
- LogCarryBarrier.lean: rational countermodel with log-order gaps and full qualitative divisible-run property (Shiu-style runs insufficient).
- LogCarryOscillationBarrier.lean: rational carry with arbitrarily long unit-gap runs and arbitrarily large log-relative exit gaps.
- LogCarryOscillationBarrierAverage.lean: adds logarithmic-order dyadic block means to the oscillation countermodel.
- LogCarrySublinearOscillationBarrier.lean: newest barrier: same properties plus global polylog bound q_n = O((log n)^2), q_n <= 16 sqrt(n+2), with exact dyadic block-mean bounds.
- MomentBarrier.lean: full-ambient moment maximal-gap barrier (whole-interval moment/count would imply x^o(1) gap bounds).
- OddResidueEscape.lean: odd denominator stripping; odd-prefix-arc escape, exact irrationality equivalences (the "less restrictive exact characterization").
- PackingObstruction.lean: bounded-residue-class packing obstruction (finite sets below Z vs residue classes).
- PointEscape.lean: threshold-free one-endpoint escape (PrimePrefixTailEscapeConjecture), Lean-equivalent to the half-block conjecture.
- PrimeBlockSpanTail.lean: exact consecutive-prime block-span tails; span-tail bound keeping positive density at full critical dimension.
- PrimeConclusion.lean: THE headline: conditional irrationality of S from PrimeHalfBlockConjecture (and the canonical prime packages).
- PrimeDenseClusterEnvelope.lean: reverse canonical-ceiling iteration; future-only dense-cluster envelope split.
- PrimeDenseClusterSupportEscape.lean: dense-cluster support escape certificate (now superseded by the entropy no-go for odd b >= 3).
- PrimeGaps.lean: prime/half-gap specialization: S = 5/2 + H_0, exceptional gap 3-2=1, automatic boundary lemmas.
- PrimeMomentConclusion.lean: PrimeMomentCountConjecture <=> PrimeHalfBlockConjecture and its T2 conclusion.
- Qualitative.lean: natural prefix numerators; qualitative HasPowerDivisibleRuns (Shiu interface).
- QualitativeBarrier.lean: paired power-of-two rational countermodel: qualitative runs do not imply irrationality.
- RationalValuationLock.lean: valuation lock: odd multiples of exact powers cannot cancel dyadically.
- ShortBlockRigidity.lean: more than L dyadic classes in a consecutive-prime word force a block of length <= L (two-scale rigidity).
- SubsetObstruction.lean: universal subset-forcing obstruction (> m 2^L numbers contain m+1 in one class).
- TailSplitting.lean: summability preserved under splitting; exact future-tail budget.
- UniversalTransitionSelectionObstruction.lean: universal constant-prefix/exit selection obstruction.

## 5. Build/verification evidence found in rollouts (graded)

- PROVED (exit-0 in logs): full serial build of the whole project completed in parent
  session `rollout-2026-07-18T15-55-52*` at 2026-07-21T01:59:58Z:
  output `"exit_code":0 ... "✔ [2740/2741] Built Erdos251\nBuild completed successfully."`
  This predates tonight's final edits.
- PROVED (module level): the FINAL on-disk `LogCarrySublinearOscillationBarrier.lean`
  (last patch 03:43:23Z, mtime 23:43) built successfully at 03:53:17Z in the parent
  session: `"✔ [1818/1818] Built Erdos251.LogCarrySublinearOscillationBarrier\nBuild
  completed successfully."` Earlier failures tonight (03:28Z, 03:39Z, 03:42Z errors at
  lines 40/182) were on intermediate versions since repaired.
- GAP at mining time: a fresh full `lake -K maxJobs=1 build` + root elaboration AFTER
  all of tonight's edits was still pending; the parent session's last agent message
  (03:47:23Z) says: "I'm in final integration: compiling all three new modules,
  auditing their axiom footprints, then running the serial project build and direct
  root elaboration."
- Discrepancy (stale metadata, expected mid-integration): the md's recorded
  root-module SHA-256 `996b0869...` does NOT match the current on-disk root
  `Erdos251.lean` (`3589143e...`, mtime 23:28). The md's per-module SHA claims for the
  two newest audited modules DO match disk (`704290396ba0...` sublinear barrier,
  `3ce54d493f62...` multiplicative coboundary).
- Textual scan (NOT build evidence, per fail-closed discipline): no `sorry`, `admit`,
  or `axiom` declarations anywhere in project Lean source (one false positive: the word
  "admits" in a doc comment). `native_decide` used in 5 lowest-shell modules,
  consistent with the md's `Lean.ofReduceBool` disclosure. `NewAxiomAudit.lean`
  (mtime 23:48) #print-axioms the six newest theorems; its output postdates the mined
  rollout window.

## VERDICT

The write-up claims a CONDITIONAL result, not a resolution of Erdős 251, and says so
in boldface in its own header, abstract, outcome ranking, and failure audit ("Lethal:
PrimeHalfBlockConjecture is unproved and may be false"; "The verdict therefore remains
CONDITIONAL (T2)"). Unconditional content = the exact carry classification (T3), a web
of Lean-verified equivalences/bridges, and countermodel/no-go theorems; the sole
remaining gap for the headline theorem is the unproved prime-distribution hypothesis
(equivalently the odd-arc / moving-window escape), with the isolated sharpest open
target being triple-character cancellation A(M,1), B(M,1) = o(M) at the critical
modulus Q ~ log M. Grading the project by its own evidence: the implication chains are
PROVED (full build exit-0 at 2026-07-21T01:59:58Z, 2740/2741 tasks), the final newest
module is PROVED at module level (exit-0 03:53:17Z), but the post-edit full root build
was still in progress at mining time, so the CURRENT tree as a whole is
PROVED-pending-reverification; the mathematical status of Erdős 251 itself per this
work is CONDITIONAL/GAP (open).
