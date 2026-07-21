# FABLE_LEG32 — LEG (3.2): the order-{9,18,36} covering frontier CLOSED (twice over), a NEW reciprocal-sum no-cover theorem extending the corpus beyond every divisor scope, and the honest NO on closing (3.2) by counting (2026-07-21)

**Verdict in one paragraph.** The strict order-{9,18,36} pair-cover case is
(i) discovered to be ALREADY INSIDE the certified corpus — the Johnson-2
verdict's "order-{9,18,36} frontier open" line is stale on its strict reading
(it cites §38, which predates §43's NC2ᵖ(div 576) completion; the 31-row
PAIR576 pool explicitly contains (73,9), (19,18), (37,36), (109,36)) — and
(ii) now ALSO closed by a new, self-contained, sub-second exact certificate
independent of the entire 288/576/keystone machinery (`leg32_check.py`, all
integer arithmetic, exit 0): maximum joint coverage 173 of 1296 cells, margin
1123. The engine is **Theorem R** (reciprocal-sum necessary condition): a
pure-pair cover forces Σ_q 1/ord_q(2) ≥ 1, and the order-{9,18,36} pool has
Σ 1/d = 2/9. Theorem R is NEW SCOPE: it kills every "thin" pool — arbitrary
orders, arbitrary ω, arbitrary period — including pools outside div(576),
div(1536), the ω ≤ 6 kernel checks, and the D ≤ 587 keystone simultaneously
(demonstrated at an ω = 9, period-180180 pool). It is the exact mirror of the
banked CB-25 no-go (Σ_{S₁₅₃₆} 1/d_p = 563/384 > 1): counting closes a pool
iff its reciprocal sum is < 1; above 1 structure is provably required. For
that reason the answer to the leg's full-closure question is **NO**: (3.2)
does NOT reduce to finitely many checkable cases by any density/counting
argument — Σ_d m_d/d diverges over orders, so arbitrarily rich order-sets
pass the necessary condition — and the corpus's own 563/384 (CB-25) plus the
new exact 1043/576 (div-576 pool) are the in-house witnesses that the live
part of (3.2) sits strictly on the structural side. Bonus **Theorem F**: the
complete Fermat div-64 pool sits at Σ 1/d = 1 EXACTLY — the critical
boundary — and still fails (two-case exact certificate), closing
FUNNEL_ORBIT §3.1's named finite task NC2ᵖ(div 64) and proving Theorem R's
strict inequality sharp. Grades: every new claim
here PROVED (elementary proofs written out below + exact scripted
verification); the frontier finding is a documentation-level clarification
for the ledger, zero grade changes to §100/§105. Dial UNMOVED. Vault only.

Deliverable of: LEG (3.2) tasking (extend the covering-impossibility
frontier). Inputs read: MATH_NOTES §38/§40/§43/§44/§100/§105,
FABLE_JOHNSON2_VERDICT.md, FABLE_JOHNSON2_SPECTRAL.md §3,
FABLE_JOHNSON_ROUTE.md, ERDOS9_NEW_CANON.md §2/§3, PAIR576_CLOSURE.md,
AUDIT_PAIR576.md (via §43), VETERANS_288_STATUS.md, FUNNEL_ORBIT_THEOREM.md
§3.1, FABLE_CENSUS_CAVEAT.md §3.4, FABLE_CREATIVE_VERDICT.md (CB-25).
Verifier: `leg32_check.py` (this directory, replayed here — exit 0, 0.5 s,
transcript `leg32_check_output.txt`; original at
`/private/tmp/claude-501/-Users-john-arc/b3ba2db7-c59e-4af1-861e-81f8e4888f7c/scratchpad/leg32_check.py`).

---

## §1. TASK 1 — the exact certified frontier, located

Object of record (Def NC2ᵖ, matching PAIR576_CLOSURE.md): a **pure-pair
cover** by a finite pool Q of odd primes, d_q = ord_q(2), is a choice of ONE
target a_q (mod q) per prime such that every exponent-pair cell (x, y) has
2^x + 2^y ≡ a_q (mod q) for some q ∈ Q. Cells live on (ℤ/L)², L = lcm of the
participating orders; values depend on exponents mod d_q only; coverage sets
are symmetric under (x,y) ↦ (y,x), so ordered-cover ⟺ unordered-cover
(diagonal included per Def NC2ᵖ). (3.2)'s J_W(r) > 0 for a fixed r is the
SPECIAL case a_q = r mod q (CRT-consistent targets); NC2ᵖ impossibility
(free targets) is stronger and is what the corpus certifies.

The certified corpus, exactly (all grades as recorded at source):

| certificate | scope | status | source |
|---|---|---|---|
| Veterans' keystone PAIR_GLOBAL_MINIMUM_CONSEQUENCE | every minimal pair-cover period D ≤ 287 excluded, per-D named certificates | banked, transfer def-checked | ERDOS9_NEW_CANON §2; PAIR576_CLOSURE header |
| PAIR288_FERMAT_BRANCH_DEFECTS | D = 288, complete 24-row pool | CLOSED, verifiers replayed | VETERANS_288_STATUS §1/§6 |
| PAIR576_CLOSURE | D = 576, complete 31-row pool (no dark primes) | CLOSED, audited (AUDIT_PAIR576), self-contained | MATH_NOTES §43 |
| ⟹ **NC2ᵖ(div 576)** | ALL pools with orders dividing 576 | **COMPLETE, unconditional** | MATH_NOTES §43 |
| NC2ˢᵖ(div 1536) | orders dividing 1536 (= 2⁹·3; odd part ≤ 3) | sealed-PENDING (veterans'-object definitional re-check, §77/§95) | MATH_NOTES §34/§77/§95 |
| ω ≤ 6 kernel checks | ≤ 6 primes, ANY orders | kernel-checked | ERDOS9_NEW_CANON §3 |
| arity-3 LRAT | periods 420/840/1260/1680 | LRAT-verified | ERDOS9_NEW_CANON §3 |
| demand-side D ≥ 588 | minimal periods 288–587 excluded (veterans, consuming our 576) | veterans-banked | MATH_NOTES §44 |

**Finding F-LEG32-1 (documentation, action for the ledger).** The exact-order
pool for orders {9,18,36} is {73, 19, 37, 109} (proof in §2), all four rows
of the PAIR576 31-row pool, and lcm(9,18,36) = 36 divides 576. Hence the
STRICT order-{9,18,36} case is inside certified scope twice over: (a) by the
keystone at minimal period 36 ≤ 287, and (b) by subpool monotonicity from
NC2ᵖ(div 576) — a subpool cover extends to a full-pool cover by giving the
unused rows arbitrary targets, so full-pool impossibility kills every
subpool. The Johnson-2 verdict's line "the order-{9,18,36} frontier is
explicitly open" (FABLE_JOHNSON2_VERDICT §"F1-interface", repeated in the
theorem-of-record display; FABLE_JOHNSON2_SPECTRAL §3.1) cites §38
(2026-07-13), which predates §43's completion (2026-07-14). On the strict
reading the line is STALE. The defensible reading — and the one the spectral
audit's own example "any W containing 73" points at — is the MIXED-pool
frontier: W containing 3²-order primes together with primes of orders
outside div(576)∪div(1536), at ω ≥ 7 and minimal period ≥ 588. Recommended
erratum wording for the next ledger entry: replace "order-{9,18,36} frontier
open" by "mixed pools of period ∤ 576, ∤ 1536, ω ≥ 7, period ≥ 588 open;
strict order-{9,18,36} closed (§43; independently FABLE_LEG32)". This is a
CLARIFICATION, not a grade change: (3.2) remains an interpretation-gap
hypothesis regardless (the general-W quantifier is genuinely open), so the
triple-conditional theorem of record is UNTOUCHED.

## §2. TASK 2 — the order-{9,18,36} finite check, run to completion

**Pool completeness (PROVED, scripted).** A prime with ord_q(2) = d divides
2^d − 1. Exact factorizations (verified by multiplication and primality in
`leg32_check.py` Step 0):

- 2⁹ − 1 = 511 = 7 · 73, with ord(7) = 3, ord(73) = 9 → order-9 pool {73};
- 2¹⁸ − 1 = 262143 = 3³ · 7 · 19 · 73, ord(3) = 2, ord(19) = 18 → order-18 pool {19};
- 2³⁶ − 1 = 68719476735 = 3³ · 5 · 7 · 13 · 19 · 37 · 73 · 109, ord(5) = 4,
  ord(13) = 12, ord(37) = 36, ord(109) = 36 → order-36 pool {37, 109}.

(The task memo's "511 = 7·73?" caution resolved: 7 has order 3, NOT 9 —
equivalently 73 = Φ₉(2), 3·19 = Φ₁₈(2), 37·109 = 4033 = Φ₃₆(2).) So the
complete exact-order-{9,18,36} pool is Q* = {73, 19, 37, 109}, L = 36,
|cells| = 1296 ordered (666 unordered incl. diagonal).

**The certificate (PROVED, exact, self-contained).** Per-row exact maximum
coverage over ALL q targets (Step 1; (L/d)² lift × max multiplicity on
(ℤ/d)²):

| q | d | max mult (at a) | max cells | trivial bound L²/d |
|---|---|---|---|---|
| 73 | 9 | 2 (a = 3) | 32 | 144 |
| 19 | 18 | 18 (a = 0) | 72 | 72 |
| 37 | 36 | 36 (a = 0) | 36 | 36 |
| 109 | 36 | 36 (a = 0) | 36 | 36 |

Union bound: 32 + 72 + 36 + 36 = **176 < 1296**, margin 1120 — no cover, by
counting alone, with a factor-7.4 slack. (Note how far below even the
Theorem-R bound 1296 · (2/9) = 288 the true capacity sits: 73's odd-order
subgroup has no −1, so its a = 0 target covers NOTHING and its best nonzero
target has multiplicity just 2.)

**Exhaustive exact maximum (PROVED, scripted, Step 3).** Over all
73 · 19 · 37 · 109 = 5,595,919 target choices the exact maximum of
|C₇₃(a) ∪ C₁₉(b) ∪ C₃₇(c) ∪ C₁₀₉(e)| is **173 of 1296 cells** (attained at
a₇₃ = 3, a₁₉ = 0, a₃₇ = 2, a₁₀₉ = 0); minimum uncovered = 1123. All 15
subpools fail a fortiori (monotonicity). Runtime 0.5 s; no floats anywhere.

**Second, structural proof (Theorem L below, Step 4).** Only 3 of the 36
difference-lines are band-coverable at all (c ∈ {9, 27} by q = 19; c = 18 by
q = 37 or 109, via 2^c ≡ −1, a_q = 0); each of the other 33 lines — the
diagonal c = 0 included — can receive at most 4 + 2 + 1 + 1 = 8 of its 36
cells from the whole pool. One line kills the cover; we have 33.

**Status: the order-{9,18,36} case of (3.2) is CLOSED — unconditional,
independent of the veterans' corpus, doubly proved, exhaustively certified.**

## §3. TASK 3 — Theorem R, Theorem L, and what counting can and cannot do

### Theorem R (reciprocal-sum no-cover criterion) — PROVED

**Theorem.** Let Q be ANY finite pool of odd primes, d_q = ord_q(2). If
Σ_{q∈Q} 1/d_q < 1, then no pure-pair cover by Q exists (at any period).

*Proof.* Work on (ℤ/L)², L = lcm d_q. Fix q and a target a. For each of the
d_q values of x mod d_q, the cell equation 2^y ≡ a − 2^x (mod q) determines
y mod d_q uniquely when a − 2^x lies in ⟨2⟩ ⊆ 𝔽_q*, and has no solution
otherwise (discrete log in a cyclic group is unique; a − 2^x = 0 gives no y
since 2^y ≠ 0). So the multiplicity of every target on (ℤ/d_q)² is ≤ d_q,
and row q covers at most (L/d_q)² · d_q = L²/d_q cells. A cover needs
Σ_q L²/d_q ≥ L², i.e. Σ_q 1/d_q ≥ 1. ∎

(The multiplicity lemma is additionally verified EXHAUSTIVELY for all
targets of all four Q* rows in Step 1 of the script.) Refined form, same
proof: Σ_q w_q ≥ 1 with w_q = (max_a mult_q(a))/d_q² ≤ 1/d_q; for Q* this
gives 176/1296. Note w_q = 1/d_q is attained by a = 0 iff d_q is even
(−1 ∈ ⟨2⟩); odd-order rows are strictly weaker — a structural fact the
divisor-scoped certificates never isolated.

Applications:
- **Q*: Σ 1/d = 1/9 + 1/18 + 1/36 + 1/36 = 2/9 < 1** — the leg's case, closed
  in one line.
- **Beyond every certified scope (Step 5, scripted):** the complete
  order-{5,7,9,11,13,18,36} pool {31, 127, 23, 89, 8191, 73, 19, 37, 109}
  has ω = 9 (> 6), period lcm = 180180 (∤ 576, ∤ 1536, > 588, not an arity-3
  period), and Σ 1/d = 37109/45045 < 1 → NO pair cover. No prior certificate
  touches this pool; Theorem R kills it and every other thin pool instantly.
- **Clean corollary:** any pool with min_q d_q > |Q| has no pair cover
  (Σ 1/d_q ≤ |Q|/min d < 1) — arbitrary orders, uniform in everything.

### Theorem L (per-difference-line criterion) — PROVED

**Theorem.** If (a_q) is a pure-pair cover at period L, then for EVERY
c ∈ ℤ/L, either (i) some q ∈ Q has 2^c ≡ −1 (mod q) and a_q = 0 (possible
only when d_q is even and c ≡ d_q/2 mod d_q), or (ii) the compatible subpool
Q_c = {q : q ∤ 2^c + 1, a_q · (2^c + 1)^{-1} ∈ ⟨2⟩ mod q} satisfies
Σ_{q∈Q_c} 1/d_q ≥ 1.

*Proof.* The line {(y + c, y)} has L cells and the cell equation is
2^y (2^c + 1) ≡ a_q (mod q). If q | 2^c + 1 the left side is 0: row q covers
the whole line iff a_q = 0, else nothing. Otherwise y mod d_q is determined
(≤ L/d_q cells) and solvability requires exactly the Q_c membership. Count
along the line. ∎

Theorem L reduces any putative pair cover to L coupled ONE-power
(Crocker/Erdős-1950–type) covering conditions — one per difference class —
with the bands as the only bulk mechanism. It is strictly sharper than
Theorem R on structured pools and is the right hand tool for the residual
mixed-pool frontier (each line criterion is again a finite check). At c = 0
(the diagonal, 2^c + 1 = 2 never ≡ −1 mod odd q) clause (ii) is forced, so
every cover embeds a genuine one-power cover on the doubled diagonal — the
pair problem always contains the classical one-power problem.

### The closure question: does counting reduce (3.2) to finitely many cases? — NO, with proof and with the exact dichotomy

### Theorem F (bonus: the critical Fermat pool, Σ 1/d = 1 EXACTLY) — PROVED

The complete div-64 pool {3, 5, 17, 257, 65537, 641, 6700417} (row product
= 2⁶⁴ − 1, no dark primes; orders {2,4,8,16,32,64,64}) has
**Σ 1/d = 1 exactly** — it sits precisely ON the Theorem-R boundary, so
counting alone is silent. It still admits no pure-pair cover (Step 6,
exact): every row has −1 ∈ ⟨2⟩, so a = 0 gives the full band x − y ≡ d/2
(mod d); the exact nonzero-target maxima are (1024, 768, 256, 64, 16, 14, 4)
cells of 4096. Case A (all targets nonzero): total ≤ 2146 < 4096. Case B
(some a_q = 0): that row's band never meets the diagonal c = 0, and each
other row covers ≤ 64/d diagonal cells, so the diagonal receives ≤
64 − 64/d_q ≤ 63 < 64 cells. Dead both ways. Three consequences: (1)
Theorem R's strict inequality is SHARP — a critical pool exists and fails
only by overlap/diagonal structure, one ε past counting; (2)
FUNNEL_ORBIT §3.1's named finite task NC2ᵖ(div 64) is CLOSED, independently
of §43 (and note 64 | 576, so — same F-LEG32-1 pattern — that named task was
itself already mooted by §43: BOTH literature shapes, Sierpiński-36 and
Fermat-64, are inside NC2ᵖ(div 576); the funnel's "named finite task" line
is stale too); (3) the classical Fermat one-power cover (which DOES exist,
using the same primes on single exponents) fails for pairs precisely at the
diagonal — the pair problem's extra dimension is load-bearing.

**Divergence (the honest obstruction).** Primes of order d contribute m_d/d
to the reciprocal sum, m_d = #{primitive prime divisors of 2^d − 1} ≥ 1 for
all d > 6 (Bang), so Σ_d m_d/d ≥ Σ_{d>6} 1/d diverges: arbitrarily rich
order-sets pass Theorem R's necessary condition, and no reweighting fixes
this — that is EXACTLY the banked CB-25 certificate-reweighting NO-GO,
whose constant Σ_{p∈S₁₅₃₆} 1/d_p = 563/384 > 1 (monotone in the pool) is
the div-1536 instance. New exact companion constant, same genre: the
complete div-576 pool has Σ 1/d = **1043/576** > 1; even the three smallest
rows alone ({3, 7, 5}, orders {2, 3, 4}) give 13/12 > 1. Consistency check
this leg supplies: counting could never have closed 288/576 — which is
precisely why PAIR288/PAIR576 needed c₃-forcing, Fermat-tower normalization
and zero-fiber ledgers — while at Q* counting alone suffices. **Exact
dichotomy: uniform-cell-weight counting closes a pool iff Σ 1/d_q < 1
(Theorem R below 1; CB-25's mechanism above 1).**

**What survives as the true (3.2) frontier after this leg.** A pool
admitting a cover must have Σ 1/d_q ≥ 1, hence must contain a rich core of
small orders (quantitatively: the orders ≤ N part must already contribute
≥ 1 − Σ_{d>N, rows} 1/d); it must have ω ≥ 7 (kernel checks), minimal
period ≥ 588 (veterans), period ∤ 576 (§43) and — pending the definitional
re-check — period ∤ 1536. The {9,18,36}-order primes can only ever DECORATE
such a pool (their total counting weight is 2/9, and by the refined weights
73 contributes at most 2/81). (3.2) itself remains OPEN and must stay a
displayed hypothesis of the theorem of record — nothing in this leg alters
the triple-conditional (3.2) + (QF) + (MJ) ⟹ density zero.

## §4. Grades ledger

| item | grade |
|---|---|
| Exact-order pools {73}/{19}/{37,109}, completeness | PROVED (scripted, exact factorizations + order computations) |
| Order-{9,18,36} no-cover, union-bound certificate 176 < 1296 | PROVED (exact integer arithmetic) |
| Exhaustive maximum 173/1296 over all 5,595,919 target choices | PROVED-numerics (exhaustive, exact, deterministic) |
| Theorem R (Σ 1/d_q ≥ 1 necessary; refined w_q form) | PROVED (proof above; multiplicity lemma exhaustively cross-checked) |
| Theorem L (per-line criterion; diagonal ⟹ embedded one-power cover) | PROVED (proof above; bands enumerated by script) |
| ω = 9 / period-180180 demo pool no-cover | PROVED (Theorem R + scripted completeness of the demo pool) |
| Theorem F: NC2ᵖ(div 64) closed; Σ 1/d = 1 critical pool fails (sharpness) | PROVED (two-case, exact nonzero maxima scripted) |
| "Counting cannot reduce (3.2) to finitely many cases" | PROVED (Bang divergence + CB-25/563-384 + 1043/576 witnesses) |
| F-LEG32-1 (verdict's strict-reading frontier line stale; mixed-pool rewording) | Documentation finding — adjudicator sign-off requested; zero grade changes |
| Strict order-{9,18,36} inside certified scope via §43 + monotonicity | CITED (PAIR576_CLOSURE/AUDIT_PAIR576/§43) + PROVED (monotonicity one-liner) |

Bank candidates: Theorem R (+ refined weights + min-order > ω corollary);
Theorem L; Theorem F (critical-pool sharpness + NC2ᵖ(div 64)); the
dichotomy statement; exact constants 176/1296, 173/1296, 2/9, 1043/576,
Σ_{div64} 1/d = 1, Case-A total 2146/4096; F-LEG32-1 erratum wording
(covers both stale lines: the Johnson-2 verdict's "order-{9,18,36} open"
and FUNNEL_ORBIT's "NC2ᵖ(div 64) named task"). Named next targets for this
front: (a) the div-1536 definitional re-check (unchanged, still the gate for
NC2ˢᵖ); (b) Theorem-L-driven finite checks on candidate mixed pools with
Σ 1/d ≥ 1 (the only place a (3.2) counterexample could live). FUNNEL_ORBIT
§3.1's named task NC2ᵖ(div 64) is closed here (Theorem F) — and was already
inside §43's scope (64 | 576); strike it from the open-task list.

DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED. Vault only. No
publishing. (2026-07-21)
