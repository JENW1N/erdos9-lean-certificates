# FABLE_MOAT_VERDICT — fail-closed adjudication of the §102 moat window: resolution audit × strategy audit, the NTM frontier decision, and the moat-import decision
(2026-07-21, session b3ba2db7, adjudicator of the moat workflow. Inputs read in full:
FABLE_MOAT_RESOLUTION.md (7-item grade chain), FABLE_MOAT_STRATEGY.md (placement +
cross-pollination), against MATH_NOTES §102 FIRST, then §97 ((CE) canon), §99 (phase
divide, W4), §101 (GB equivalence), §89–§96 (W6/W10/W11 walls, §94 meta-lesson), §100,
§104; FABLE_DENT_TOTAL.md headline (γ = 0, 𝒟*) and FABLE_CRUX_SYNTHESIS.md §9.5
(two-sided crux) spot-collated. Adjudication hygiene: BOTH prior instruments re-run
LIVE this session and reproduce their claimed outputs — `moat_check.py` C1–C7 ALL PASS
exit 0; `FABLE_MOAT_STRATEGY_check.py` Parts A/B/C ALL PASS exit 0 — plus a FRESH
adjudicator instrument `moat_adjudicator_check.py` (session scratchpad;
/private/tmp/claude-501/-Users-john-arc/b3ba2db7-c59e-4af1-861e-81f8e4888f7c/scratchpad/)
re-verifying the two load-bearing displays independently: new code paths, new census
configs (4,2)/(5,3)/(6,2)/(6,4)/(7,3)/(9,2), Gauss sums in EXACT integer cyclotomic
arithmetic (reduction mod Φ_{2^j}(x) = x^{2^{j−1}}+1 — no floats, no sympy in any
load-bearing zero test) pushed one level beyond the prior audit to j = 2..9, with the
f = 2^{j−1} edge MECHANISM isolated per character. ALL ADJUDICATOR CHECKS PASS.
Grades PROVED / PROVED-numerics / CITED / CONDITIONAL / GAP / REFUTED. DIAL: b* = 30/13
at σ = 7/10, c* = 2/15 — UNMOVED. NO PUBLISHING — vault only.)

## §0. HEADLINE

1. **Resolution audit: RATIFIED — ACCEPTED as filed**, all seven grades confirmed
   (items 1–5 PROVED, item 6 CITED-legitimate, item 7 mechanism PROVED-numerics /
   statement CONDITIONAL on the absent transcript), after independent re-verification
   of the two most load-bearing displays by this adjudicator (§1).
2. **Strategy audit: RATIFIED — ACCEPTED as filed**, and the cross-check (§3) finds
   the resolution result STRENGTHENS the placement rather than changing it: the
   strategy's §1.2 re-run caveat is discharged at mechanism level (C7 exhibits the
   assembled pipeline with ONE arithmetic coefficient vector and no hidden
   auxiliary-weight quantifier), so INCOMPARABLE-with-(CE) now rests on a verified
   mechanism, not only on the ledger compression.
3. **DECISION 1: NTM ENTERS THE FRONTIER LIST** — third front, strike-GATED on the
   pre-strike audit pair (cusp scan; census-interface exhibit), CONDITIONAL-capped on
   transcript collation, with the expected-size normalization clause attached (§5).
4. **DECISION 2: NO DEDICATED MOAT-IMPORT WORKFLOW** — the strong form is REFUTED
   (category error, certified), the weak form is legal but strictly unprofitable;
   what survives is one bounded reverse tool-import line item + the gating audits (§6).
5. One reconciliation issued (§4): the §102 label "W6/D11-type coherent-column sector"
   is fixed as **coherent-genre (analogy)** — TRUE within-route, REFUTED as a
   cross-route identification. One process rule banked: window transcripts must be
   vaulted (FABLE_MOAT_TRANSCRIPT.md owed). Dial UNMOVED.

## §1. Adjudicator's independent re-verification (the two displays)

Per tasking, two load-bearing displays were re-derived and re-verified from scratch,
with implementations deliberately disjoint from both prior instruments.

**1.1 The moat census (Lemma 2.2/2.3) — CONFIRMED PROVED.** Re-derivation: for
s = 2^b + 2^c, s′ = 2^{b′} + 2^{c′} (b, b′ ∈ B = [1, L]; c, c′ ∈ C = [L+K+1, L+2K]),
the strict-ultrametric law gives v₂(s − s′) = min(b, b′) ∈ [1, L−1] when b ≠ b′ (low/
tied shell) and = min(c, c′) ∈ [L+K+1, L+2K−1] when b = b′, c ≠ c′ (high/same-b
shell); the moat [L, L+K] (K+1 integers) is EMPTY; d = 0 only on the full tie
(binary uniqueness). Exact counts re-proved by hand and by machine: N_r = 2(L−r)K²
(low), N_r = 2L(L+2K−r) (high); closures Σ_low = K²L(L−1), Σ_high = LK(K−1), total
LK(LK−1) — verified symbolically (sympy summation) AND brute-force on six fresh
configs incl. (6,2), (6,4), (7,3), (9,2) not used by the prior instrument; the
negation symmetry of the nonzero difference multiset (the input to ω-evenness, item
4) verified per config. 0 failures.

**1.2 Gauss-sum vanishing incl. the f = 2^{j−1} edge ((11.1)–(11.2) core) —
CONFIRMED PROVED, exhaustion extended.** Fresh exact-integer method: every Gauss sum
τ_q(χ) = Σ′ χ(u)e(u/q), q = 2^j, computed as an integer vector over ζ_q and
zero-tested by reduction mod Φ_q(x) = x^{q/2} + 1 (complete exact test; no floats).
Exhaustive over ALL characters mod 2^j, j = 2..9 (prior audit: 2..8), conductors
computed independently from kernel-triviality: τ = 0 for EVERY non-primitive χ
(imprimitive nonprincipal AND principal), and |τ|² = q EXACTLY for every primitive χ.
THE EDGE, mechanism isolated: for all 127 edge characters (cond = 2^{j−1}, j = 3..9),
the primitive inducer's Gauss sum was certified NONZERO exactly (|τ(χ*)|² = f), and
μ(2) = −1 ≠ 0 — so in τ_q(χ) = μ(q/f)χ*(q/f)τ(χ*) the SOLE vanishing factor is
χ*(2) = 0, exactly as the resolution states: the edge dies by the χ*-factor, not by μ.
Ramanujan classification c_{2^j}(d) ∈ {0, −2^{j−1}, +2^{j−1}} by v₂(d) ≤ j−2 / = j−1 /
≥ j: exact, j = 2..9. Induced formula validated where NONZERO (q = 12: both sides 2i,
reproducing the resolution's witness; q = 24 vs direct sum; q = 16 μ-killed branch).
0 failures.

**1.3 Spot-collations.** The 13.2 constant re-derived by hand: φ(q)·(5X/(4q) + 1) =
5X/8 + q/2 ≤ 2X + q with ~3× slack — as filed. The quadrature degree re-summed:
5X/4 + 2^L + 2^{L+2K} ≤ 5X/4 + X/8 + X/8 = 3X/2 < 2X in the operative regime — as
filed. Strategy Part B depth exponents (2σ−1)/2 = {3/20, 1/5, 1/4} on σ ∈
{0.65, 0.7, 0.75}, spread 1/10, and the Part C margin arithmetic ((log X)^{1/100} =
2^{40} > K² at log₂log₂X = 4000) — reproduced in the live re-run. DENT_TOTAL's γ = 0
headline (adversary max = analyst min, 227 configs) and CRUX §9.5's two-sided spec
read from disk — the strategy's two decisive citations are as represented.

## §2. The resolution audit, adjudicated: ACCEPTED AS FILED

Grade table ratified verbatim (items 1–5 PROVED; item 6 CITED-legitimate; item 7
mechanism PROVED-numerics, statement CONDITIONAL). Three adjudicator's notes, all
confirming rather than amending:

- **The conditional cap on Thm 14.1 is correctly placed and correctly narrow.** C7
  proves the exact end-to-end resolution identity (brute count = quadrature =
  drop-classified primitive resolution, two configs, principal sector = 0 at every
  level i ≥ L+1) — so what remains conditional is ONLY the collation of the window's
  own TMD normalization, not the mechanism. This is the §94 discipline applied
  correctly: one side of the identification is not on disk, so the equivalence is not
  glued.
- **The size-bookkeeping note is MATERIAL and enters the NTM entry spec (§5):** with
  levels 0–1 and sub-L principal masses O(X^{−2}) by oversampling, NTM carries the
  ENTIRE off-b-diagonal tied count — so NTM must be normalized as an EXPECTED-SIZE
  Romanov-type second-moment bound (Σr² ≪ (Σr)²/X-genre), never an o(1) claim. Any
  future window pasting an o(1)-normalized NTM is refuted at the normalization line.
- **The process defect (transcript not vaulted) is upgraded to a banked rule (§7,
  MV-9).** All seven items were auditable only because the audit brief carried the
  lemma statements. That was luck, not process.

## §3. The strategy audit, adjudicated: ACCEPTED AS FILED — and the cross-check

**Does the resolution verdict change the strategic placement? NO — it strengthens
it.** Point by point:

- **INCOMPARABLE stands, upgraded.** The placement rested on (a) the §99 phase divide
  — untouched by the resolution — and (b) the quantifier collapse, which the strategy
  could grade only against the ledger compression, with an explicit §1.2 caveat
  ("re-run if the primitive resolution alters the quantifier structure, e.g. an
  implicit sup over auxiliary weights"). C7's assembled pipeline exhibits the
  surviving form with exactly ONE arithmetic coefficient vector (D_j(χ) of the one
  function g_X) and NO auxiliary-weight quantifier. The caveat is DISCHARGED at
  mechanism level; residual exposure = transcript normalization only (same cap as
  §2). Placement: NTM vs (CE) = INCOMPARABLE, now mechanism-verified.
- **The three claimed advantages harden.** Advantage 3 (coherent + principal sectors
  pre-removed) moves from CITED-against-compression to PROVED/CITED-legitimate
  (resolution items 1–6). Advantages 1–2 (single vector; signed permission) inherit
  the C7 mechanism. The standing asymmetry (§2.3: two-sided wall on (CE) via 𝒟*,
  one-sided method-level wall on NTM) is unaffected by the resolution and remains the
  real case for striking NTM.
- **The gates do NOT lift.** The resolution did not perform the cusp scan (out of
  scope) and explicitly flags the W = 2/census clause for transcript collation — so
  both pre-strike gates (§4(e) cusp scan; §4(d) census-interface exhibit) survive the
  cross-check intact. Note the convergence: both audits independently arrive at the
  census-interface exhibit as owed (resolution §8 second bullet; strategy §4(d)).
- **Does the strategy change the resolution's verdict? NO.** The strategy's five §4
  flags cap and gate; none refutes items 1–6. Flag (b) (TMD ⟺ NTM) is exactly the
  resolution's conditional cap — consistent. Flag (c) (κ-currency of the "≡ W4"
  re-derivation claim) remains OPEN and owed — neither audit performed the indicator
  test; it transfers to the moat-audit scope (§7).

## §4. One reconciliation: the "W6/D11-type" label (canonical language fixed)

Apparent tension: the resolution (§6, §8) calls the sieve-removed same-b sector
"genuinely the W6/D11-type coherent sector"; the strategy (§3.1, §4(a)) proves the
same-b sector and the D11 class are DIFFERENT CATEGORIES of object (arithmetic
sub-sum of a fixed-coefficient second moment vs adversarial profile class inside a
detector-quantified statement) and demands the label be justified mechanically or
downgraded. Adjudicated — BOTH are right at their own scope, and the canonical
reading is:

- WITHIN-ROUTE (resolution's actual content): TRUE and verified — the high shell
  v₂ ≥ L+K+1 is the moat object's own coherent-genre stratum (near-diagonal, b = b′),
  and it is removed unconditionally by classical means before any character appears.
  Nothing in the resolution's mechanics consumes the D11 identification.
- CROSS-ROUTE (the identification the label invites): REFUTED — a sieve cannot peel
  a quantifier; 𝒟* sits at depth exponent (2σ−1)/2 ∈ [3/20, 1/4], inside the tied
  shell, untouched by moated restriction; γ = 0 survives verbatim (strategy Part B,
  re-run live).

**Canonical phrasing of record (supersedes §102's label): "same-b sector = the moat
route's own coherent-genre stratum (analogy to W6/D11 vocabulary only; the cross-route
identification is REFUTED — see FABLE_MOAT_STRATEGY §3.1)."** §102 needs no erratum —
its "W6/D11-type" reads naturally as genre — but every future consumption must use
the fixed phrasing. This is the §94 meta-lesson enforced at the vocabulary level
before it could become a glued identification.

## §5. DECISION 1 — NTM enters the frontier list (entry spec)

**ENTERED.** The frontier list of record becomes: the two-sided canonical crux —
Side A (CE)+R1/R2/R3, Side B LPP-genre via SC-envelope — POL-SAT interior, R3ε/
T1-ledger (per §104: ε = 0 sole survivor, conditional), census-(4.3), (MJ) (second
front, §100), **+ NTM (third front)**. Entry carries, as binding clauses:

1. **Status:** the sole gap of the moat route, real and singular as reconstructed
   (resolution items 1–6 PROVED/CITED around it), SUBJECT TO the conditional cap: if
   transcript collation of Thm 14.1 fails, or the census-interface exhibit surfaces a
   debt, NTM's standing drops to "one of two gaps" — placement (§3) unchanged either
   way.
2. **Normalization clause (binding):** NTM is an expected-size Romanov-type
   second-moment bound (Σr² ≪ (Σr)²/X-genre); o(1)-normalized statements of NTM are
   malformed (§2).
3. **Strike gating (binding):** NO NTM strike windows until BOTH pre-strike audits
   land: (α) the cusp scan of NTM's tied conductor-drop kernel population (does the
   2^{2m/3} cusp family image in? if YES — restate ℓ²-weighted/cusp-excised BEFORE
   any sup-form window; P′_tw precedent), (β) the census-interface exhibit at mean K
   (name the (4.3)-genre requirement explicitly, quantile form; §90(E) fence:
   admissibility ⇏ lower-tail census).
4. **Side-B discipline (standing rule, extended to NTM):** any proposed NTM estimate
   whose inputs are functionals of |D_j(χ)| alone (moduli, Parseval masses,
   large-sieve counts) is refuted in advance — reject without audit. The W6/W7/W10
   walls bite NTM's naive consumption in main-route form; the wall on NTM is
   ONE-SIDED (method-level, no attaining adversary banked) — that asymmetry is the
   strike case, and it dies the moment a phase-blind route is attempted.
5. **Currency note (the main→moat prize):** NTM's kernels (conductor drops = tied
   valuations; arguments on 1+4Z₂) are natively in the currency of the banked
   cancellation theorems (tied-leg §72, R1 §76/§87, E1–E4, W4) — the first frontier
   object needing no transport dictionary; consumption is CONDITIONAL on gate (α)
   passing.

## §6. DECISION 2 — no dedicated moat-import workflow

**NOT LAUNCHED.** Grounds ratified after cross-check (§3, §4): the strong form
("sieve the main route's D11 sector via a B×C restriction") is REFUTED-as-conceived
— category error, certified by the 𝒟*-depth arithmetic (depth 1/5 vs band at 1,
spread 1/10 kills the repositioned-moat steelman); the weak form (moated grid as
consumed representation) is LEGAL (RED-ε precedent) but strictly unprofitable:
Chebyshev margin collapses to (log log X)² against log-power-priced main-route
bookkeeping (integer-certified asymptotic kill), fresh W11 exposure on a K-thin pool
(b mod d_p non-equidistribution for d_p ≳ K forces a census re-run; §95's repair is
fixed-pool full-tower), and zero purchase at the actual frontier ((CE)/POL-SAT/R3ε/
census-(4.3) are grid-indifferent). The resolution's C1–C6 all passing does not
revive the import: the refutation never doubted the moat machinery — it is about
what a sieve can peel (a sub-sum, not a quantifier). What survives instead: the
REVERSE tool-import (moat's exact primitive-resolution machinery → the main route's
R2/KN + POL-γ transport displays) as ONE line item in the moat-audit scope, plus the
gating audits of §5.3.

## §7. Banked by this adjudication (MV-1..MV-9)

- **MV-1 (PROVED, ×2 independent):** the moat census closed forms — two-shell law,
  empty moat [L, L+K], N_r = 2(L−r)K² / 2L(L+2K−r), closures K²L(L−1) + LK(K−1) =
  LK(LK−1), negation symmetry of the difference multiset.
- **MV-2 (PROVED):** exact oversampled dyadic quadrature with LOAD-BEARING degree
  condition (aliasing counterexample on record: Q′ < deg fails); sub-L principal
  mass O(X^{−2}) by oversampling.
- **MV-3 (PROVED, ×2 independent, adjudicator-exhaustive j ≤ 9 exact):**
  primitive-only expansion at 2-power moduli — τ_{2^j}(χ) = 0 for every non-primitive
  χ, the f = 2^{j−1} edge killed SOLELY by χ*(2) = 0 against μ(2) = −1 (mechanism
  isolated per character, 127 edge characters certified); |τ|² = q for primitive;
  Ramanujan classification c_{2^j}(d) ∈ {0, −2^{j−1}, +2^{j−1}}.
- **MV-4 (PROVED):** conductor-drop classification — S(ψ, d) ≠ 0 ⟺ cond(ψ) =
  2^{i−v₂(d)} (drop = tied valuation, exactly); odd ψ annihilated by the even kernel;
  survivors factor through 1+4Z₂ (the Postnikov domain).
- **MV-5 (PROVED):** Lemma 13.2 for the FULL character group mod 2^j, true constant
  5X/8 + q/2 (stated 2X + q, ~3× slack) — single-modulus orthogonality, no Farey
  input, no primitivity needed.
- **MV-6 (CITED-legitimate, citation of record):** dimension-two Selberg/
  Halberstam–Richert pair sieve, uniform in 0 < |d| ≤ X/8, entire d-dependence in the
  local product ≪ log log |d| (C = 1); Mersenne-shape max 3.8914 at Δ ≤ 36; same-b
  total o(XL²K²) with ~log³X room.
- **MV-7 (PROVED from banked objects):** the standing asymmetry — wall on (CE)
  two-sided (𝒟* attains, γ = 0); wall on NTM one-sided (method-level, no attaining
  adversary); NTM is the program's best-fenced open object on Side B.
- **MV-8 (PROVED / REFUTED pair):** the category distinction (sub-sum vs adversarial
  profile class; a sieve cannot peel a quantifier) + the strong-form moat-import
  REFUTED-as-conceived; 𝒟* survives moated restriction untouched.
- **MV-9 (process rule, banked):** every adjudicated window's transcript must be
  vaulted before or with its audit; grade caps persist until collation.
  FABLE_MOAT_TRANSCRIPT.md is OWED for §102.

## §8. Actions owed (ranked)

1. **Vault FABLE_MOAT_TRANSCRIPT.md** + collate Thm 14.1's TMD normalization, the
   expected-size clause, and the W = 2/census clause against it (lifts the
   CONDITIONAL cap; MV-9).
2. **NTM pre-strike audit pair** (bounded, gating): (α) cusp scan (ptw_probe.py FFT
   harness retargeted to the tied conductor-drop kernel population); (β)
   census-interface exhibit at mean K, quantile form.
3. **Fold into the in-flight moat audit:** strategy flags (a)–(e) with (a) resolved
   here (§4), (b) narrowed to normalization (§2/§3), (c) the κ-currency indicator
   test (still fully open), plus the reverse tool-import line item (§6).
4. **Three-front common-core synthesis page** ((CE)-selection-consumption / (MJ) /
   NTM) — one page, prevents triple-spending windows on one hard core in three
   costumes; fixes each front's Side-A/Side-B declaration.
5. **After gates: NTM strikes under Side-B discipline,** ranked: Postnikov–Vinogradov
   deep-drop sector (CITED-reachable, §100 DMR precedent); tied-kernel consumption of
   banked R1/tied-leg exact cancellation; bilinear/Type-II over g_X's support twisted
   by Postnikov phases.

## §9. Fail-closed inventory

- PROVED this file: nothing new mathematical — this is an adjudication layer; the
  independent re-verifications (§1) CONFIRM prior grades (MV-1, MV-3 gain a second
  independent instrument each).
- RATIFIED: all seven resolution grades; the strategy's placement (INCOMPARABLE),
  wall analysis (one-sided vs two-sided), cross-pollination NO (strong REFUTED, weak
  unprofitable), and ranked program.
- CONDITIONAL (unchanged): Thm 14.1 as a named theorem (transcript collation);
  main→moat tool consumption (on the cusp scan); moated-census repairability sketch.
- GAP/OPEN (unchanged): NTM itself; (CE)+riders; POL-SAT; R3ε/T1-ledger;
  census-(4.3); strategy flags (c), (d), (e).
- REFUTED (unchanged): strong-form moat-import; repositioned-moat steelman;
  o(1)-normalized NTM statements (malformed per §2, new).
- NOT claimed: any proof or refutation of NTM; any census result on the moated pool;
  any statement about the window's full text beyond the compression; any dial motion.
- Instruments of record: `moat_check.py` (C1–C7), `FABLE_MOAT_STRATEGY_check.py`
  (A/B/C), `moat_adjudicator_check.py` (CHECK A/B) — ALL PASS, re-run or run live
  this session, exit 0.

## VERDICT

The moat window survives full fail-closed adjudication at every level it can be
tested without its own transcript, and the program gains a genuine third front. The
resolution chain is RATIFIED as filed — census, quadrature, primitive-only expansion
(with the f = 2^{j−1} edge killed exactly by χ*(2) = 0, now certified by two
independent exact instruments through j = 9), conductor-drop classification, and
Lemma 13.2 all PROVED; the sieve step legitimately CITED; TMD ⟺ NTM verified as a
mechanism and correctly capped CONDITIONAL pending the owed transcript. The strategy
audit is RATIFIED as filed, and the cross-check runs one way only: the resolution
STRENGTHENS the placement (the quantifier-collapse caveat discharged at mechanism
level; the three advantages hardened) and nothing in either audit undermines the
other once the "W6/D11-type" label is fixed at coherent-genre (analogy) — TRUE
within-route, REFUTED cross-route. Accordingly: **NTM ENTERS the frontier list** as
the third front's gap — expected-size normalization binding, strikes GATED on the
cusp scan and the census-interface exhibit, Side-B discipline with the auto-refutation
rule extended — and **the moat-import into the main route gets NO dedicated
workflow** (category error at the strong form, margin collapse + W11 exposure +
frontier irrelevance at the weak form; one reverse tool-import line item folded into
existing scope instead). Nothing here closes NTM, (CE), POL-SAT, R3ε, or the census;
the gap census of the program is unchanged in content and enlarged by one well-fenced
object in form. DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED. NO PUBLISHING —
vault only.
