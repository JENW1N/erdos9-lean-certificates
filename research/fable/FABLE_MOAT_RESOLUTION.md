# FABLE_MOAT_RESOLUTION — the §102 MOAT WINDOW resolution chain, adjudicated fail-closed

(2026-07-21, session b3ba2db7. Audit of the moat-window third-front reduction: moated
rectangular shifts, sieve-peeled same-b sector, exact primitive-character resolution,
gap = NTM. Sources read in full this session: MATH_NOTES §102 FIRST, then §97 (canonical
crux (CE)), §99 (phase divide, W4 Lorentz), §101 (GB equivalence), §89–§96 (walls context
incl. W6/D10 hybrid large sieve, the Hadamard R^{1/2} fence, §94 meta-lesson). Fresh
instrument: `moat_check.py` (session scratchpad,
/private/tmp/claude-501/-Users-john-arc/b3ba2db7-c59e-4af1-861e-81f8e4888f7c/scratchpad/moat_check.py)
— 7 check families C1–C7, exact integer arithmetic where feasible (census counts,
Ramanujan closed forms, Lemma 13.2 inequality, sieve local products as exact Fractions,
one sympy-cyclotomic Gauss-sum identity), float verification at 1e-7 elsewhere; includes
one deliberate ALIASING COUNTEREXAMPLE proving the degree condition is load-bearing.
RESULT: ALL CHECKS PASS, 0 failures. Grades fail-closed: PROVED / PROVED-numerics /
CITED / CONDITIONAL / GAP / REFUTED. DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — NOT
TOUCHED. NO PUBLISHING — vault only.)

## §0. SOURCE CAVEAT (read first)

**The moat-window manuscript itself is NOT in the vault.** The only on-disk records are
the §102 ledger digest and the audit brief's per-lemma statements (Lemmas 2.2/2.3,
7.1/7.2, 10.1, (11.1)–(11.2), (12.1), Prop 12.2, Lemma 13.2, Thm 14.1). Every item below
was therefore RECONSTRUCTED from those statements and verified independently — which is
exactly the §94 discipline (identifications verified independently), but it caps what
item 7 can receive: the mechanism is machine-checked end-to-end; the manuscript's own
normalization of TMD cannot be collated. **ACTION OWED: vault the window transcript as
FABLE_MOAT_TRANSCRIPT.md.** Prior-round precedent: §89/§91 windows were graded against
pasted transcripts; this one has none on disk.

Reconstructed standing objects (consistent with §102 and self-consistent): long block
B = [1, L], short block C = [L+K+1, L+2K], L ≍ log X, K ≍ log log X, with 2^{L+2K} ≤ X/8
(so shifts s = 2^b + 2^c fit and the sieve's |d| ≤ X/8 range is exactly the same-b
difference range); g_X supported on odd m ∈ [3X/4, 2X] (prime-type weights);
ĝ_X(θ) = Σ g_X(m)e(mθ), B_X(θ) = Σ_{b∈B} e(2^bθ), C_X(θ) = Σ_{c∈C} e(2^cθ);
integrand |ĝ_X|²(|B_X|² − L)|C_X|²; D_j(χ) = Σ_m g_X(m)χ(m).

## §1. Item 1 — the moat census (Lemma 2.2/2.3): **PROVED**

Two-line ultrametric proof, re-derived: d = s − s′ = (2^b − 2^{b′}) + (2^c − 2^{c′}).
If b ≠ b′: v₂(2^b − 2^{b′}) = min(b,b′) ≤ L−1 < L+K+1 ≤ v₂(2^c − 2^{c′}) (or ∞), so the
strict-inequality ultrametric law gives v₂(d) = min(b,b′) ∈ [1, L−1] — the low/tied
shell. If b = b′, c ≠ c′: v₂(d) = min(c,c′) ∈ [L+K+1, L+2K−1] — the high/same-b shell.
If both tie, d = 0 (and d = 0 occurs ONLY there: blocks disjoint + binary uniqueness).
The moat [L, L+K] (K+1 integers) is EMPTY. Exact counts, ordered pairs:

    N_r = 2(L−r)K²    for r ∈ [1, L−1]        (low shell)
    N_r = 2L(L+2K−r)  for r ∈ [L+K+1, L+2K−1] (high shell)

Closure identities: Σ N_r = K²L(L−1) + LK(K−1) = LK(LK−1) (all ordered non-identical
pairs — algebraic check: LK[K(L−1) + (K−1)] = LK(KL−1)); the low-shell subtotal
K²L(L−1) equals exactly the (|B|² − L)-expansion mass. Instrument C1: brute force over
six (L,K) configs incl. (7,4), (8,2) — every valuation law, both N_r formulas, moat
emptiness, and both totals EXACT. No defect.

## §2. Item 2 — the quadrature (Lemma 10.1): **PROVED**

Frequency bookkeeping (degrees ADD under products of trig polynomials): |ĝ_X|² has
frequencies m − m′ ∈ [−5X/4, 5X/4] (support [3X/4, 2X] — the brief's "~2X each factor"
is generous; the true count is 5X/4); (|B_X|² − L) has frequencies 2^b − 2^{b′}, b ≠ b′,
|·| ≤ 2^L − 2; |C_X|² has frequencies 2^c − 2^{c′}, |·| ≤ 2^{L+2K} − 2^{L+K+1}. Total
degree ≤ 5X/4 + (2^L − 2) + (2^{L+2K} − 2^{L+K+1}) < 2X in the operative regime
2^{L+2K} ≤ X/8 (and ≤ X^{1+o(1)} under any L ≍ log X convention). Against Q ≍ X^{20}
the margin is ~X^{18} — the degree condition holds with enormous room; even Q ≍ X²
would suffice. The identity (1/Q)Σ_{a mod Q} T(a/Q) = ∫₀¹T for deg T < Q is the exact
DFT/aliasing orthogonality ((1/Q)Σ_a e(ka/Q) = 1_{Q|k}, and |k| < Q forces k = 0).
Taking Q = 2^J makes every node a/Q a reduced 2-power rational u/2^i, i ≤ J, each
appearing EXACTLY ONCE with weight EXACTLY 1/Q — the "1/Q weight on low-denominator
points" is as claimed, and the Farey layer at 2-power denominators is complete (no
other denominators occur — the structural reason the whole analysis lives at 2-power
moduli). Oversampling bookkeeping for the sub-L principal levels re-derived: ≤ 2^{L+2}
≪ X nodes at levels i ≤ L+1, each |F| ≪ X^{2+ε}L²K², total ≪ X^{3+ε}/X^{20} = O(X^{−2})
— the §102 "O(X^{−2}) below via oversampling" claim is sound (my constant is even
O(X^{−16})). Instrument C2: exact match brute-count = node-mean on three configs
(e.g. X=64: 7464 = 7464.000000), degree formula tight (claimed bound met with equality
in the toy), AND the aliasing fence: Q′ = 256 < deg = 366 yields 14928 ≠ 7464 — the
deg < Q hypothesis is load-bearing, not decorative. No defect.

## §3. Item 3 — primitive-only expansion (11.1)–(11.2): **PROVED**

For q = 2^j, j ≥ 2, and χ mod q induced by primitive χ* mod f: τ_q(χ) =
μ(q/f)χ*(q/f)τ(χ*) (standard; validated in the instrument at a modulus where it is
NONZERO, q = 12, f = 4: both sides 2i). Imprimitive nonprincipal χ: f = 2^s with
2 ≤ s ≤ j−1 (s = 1 impossible — no nonprincipal character mod 2), q/f = 2^t, t ≥ 1:
- t ≥ 2: μ(2^t) = 0 ⟹ τ_q(χ) = 0.
- t = 1 (the f = 2^{j−1} EDGE): μ(2) = −1 ≠ 0, but χ*(q/f) = χ*(2) = 0 since 2 divides
  the conductor ⟹ τ_q(χ) = 0. The edge is killed by the χ*-factor, exactly as briefed.
So the Gauss sum vanishes for EVERY imprimitive nonprincipal χ mod 2^j; moreover
τ_q(χ₀) = c_{2^j}(1) = 0 for j ≥ 2 (the principal drops out of the ĝ-expansion too —
at levels i ≥ 2 the expansion is PURELY PRIMITIVE; the principal re-enters only as the
diagonal product ψ = χχ̄ against the shift kernel, i.e. via Ramanujan sums — the
"handled separately" clause, confirmed correct). Principal/Ramanujan: c_{2^j}(d) = 0
for v₂(d) ≤ j−2 (exact sign-pairing u ↔ u + 2^{j−1−v₂(d)}, an involution on odd
residues with factor e(d·2^{j−1−v₂(d)}/2^j) = −1 exactly), c = −2^{j−1} at v₂(d) = j−1,
c = φ(2^j) = 2^{j−1} at v₂(d) ≥ j. Instrument C3: exhaustive over ALL characters mod
2^j, j = 2..8 (τ = 0 iff not primitive; |τ| = √q when primitive), the j = 3, f = 4 edge
witness EXACT in sympy cyclotomics, Ramanujan tables exhaustive j = 2..8 exact, and the
pointwise expansion e(mu/q) = (1/φ)Σ_χ χ(m)τ(χ̄)χ(u) exhaustive j = 2..6. No defect.

## §4. Item 4 — conductor-drop (12.1) + Prop 12.2: **PROVED**

Closed form re-derived and machine-verified: for ψ mod 2^i and d = 2^r d′ (d′ odd,
r ≤ i−2), splitting u = v + 2^{i−r}w collapses the w-sum onto the subgroup
1 + 2^{i−r}Z₂, giving

    Σ′_u ψ(u) e(du/2^i) = 2^r · ψ̄_low(d′) · τ_{2^{i−r}}(ψ_low)  if cond(ψ) | 2^{i−r},
                        = 0                                       otherwise,

and by item 3 the surviving τ forces ψ primitive mod 2^{i−r}: NONVANISHING ⟺
cond(ψ) = 2^{i−r} EXACTLY — **the conductor drop t equals the tied valuation r**, on
the nose. Edges: r = i−1 and r ≥ i survive only for principal ψ (values −2^{i−1}, φ(2^i)
resp.) — the Ramanujan sector of item 3. With the census (item 1) feeding r ∈ [1, L−1]
after the −L subtraction removes all same-b pairs, the surviving nonprincipal drops are
confined to t ∈ [1, L−1] EXACTLY — the §102 "the moat's purpose" clause, confirmed at
kernel level (C7 asserts it inside the full pipeline: every nonprincipal ψ with
nonvanishing kernel weight has cond(ψ) = 2^{i−t}, t ∈ [1, L−1]).
Parity: the kernel K_i(u) = (|B|²−L)|C|²(u/2^i) is REAL and EVEN in u structurally
(modulus-squares), and the census difference multiset is negation-symmetric (ordered
swap (s,s′) ↔ (s′,s) sends d ↦ −d preserving r and negating the odd part) — so
ω_j(−u) = ω_j(u) EXACTLY, and Σ′_u ψ(u)K_i(u) = ψ(−1)·Σ′_u ψ(u)K_i(u) kills every odd
ψ. Surviving even characters are trivial on ⟨−1⟩, i.e. characters of ⟨5⟩ — every
surviving argument factors through **1 + 4Z₂, the Postnikov domain**, as claimed.
Instrument C4: closed form vs direct sums exhaustive (i = 3..7, all ψ, all r ≤ i+1,
d′ ∈ {1,3}); ω-evenness exact per (r, j) on three census configs; odd-ψ annihilation on
the actual kernel at i = 4,5,6. No defect.

## §5. Item 5 — Lemma 13.2: **PROVED** (as stated, for ALL characters mod 2^j)

The step is NOT a primitive-family large sieve (no Farey spacing, no Gallagher): it is
single-modulus dual-group orthogonality plus per-class Cauchy–Schwarz, and therefore
valid for the FULL character group mod 2^j, imprimitive and principal included:

    Σ_{χ mod q} |D_j(χ)|² = φ(q) Σ_{(a,q)=1} |Σ_{m≡a} g(m)|²
                          ≤ φ(q) · max_a N_a · ‖g‖²,   N_a ≤ 5X/(4q) + 1,

giving ≤ (q/2)(5X/(4q) + 1)‖g‖² = (5X/8 + q/2)‖g‖² ≤ (2X + q)‖g‖². The stated constant
(2X + q) is correct with ~3× slack (support length 5X/4 ≤ 2X). Two hygiene notes, both
harmless: (i) even-m mass is invisible to the left side (χ(m) = 0), so the inequality
only strengthens if g had even support — here g is odd-supported anyway; (ii) the bound
is used per-level with q = 2^j up to j = J — at q > X it degrades gracefully to
≍ q‖g‖², still what the oversampling bookkeeping consumes. Instrument C5: orthogonality
identity verified in floats AND the inequality verified in EXACT INTEGERS (the identity
form φ(q)ΣS_a² is integral) over X ∈ {40, 64}, j ∈ {3,4,5}, random and adversarial
one-class-concentrated g. The multiplicative large-sieve step is correct AS STATED. No
defect.

## §6. Item 6 — the dimension-two sieve (Lemma 7.1/7.2): **CITED** (legitimate)

Citation form: the Selberg (or Brun) dimension-two upper bound for the pair (n, n+d):
#{p ≤ x : p, p+d prime} ≪ Π_{p|d, p>2} (p−1)/(p−2) · x/log²x with ABSOLUTE implied
constant, UNIFORM in 0 < |d| ≤ x — classical (Halberstam–Richert, Sieve Methods, Thm
3.12-type; the local densities depend on d only through the displayed product, which is
the entire d-dependence — the uniformity over |d| ≤ X/8 is legitimate, and X/8 is
exactly the same-b difference range 2^{L+2K} ≤ X/8 of the reconstructed parameters).
Local product: ≪ d/φ(d)-type ≪ log log |d| — the "(log log)^C" claim holds with C = 1.
Instrument C6 grounds it on the ACTUAL differences in play (d = 2^{min}(2^Δ − 1),
Mersenne odd parts): exact Fraction products for Δ = 1..36, max = 967458816/248611825
≈ 3.8914; generic 40-prime ceiling ≈ 7.096. Prime-power cleanup: O(√X log X) — trivial
against X/log²X. Same-b total re-derived: Σ_{b} Σ_{c≠c′} π₂ ≪ L·K²·X(loglog X)/log²X,
plus the Chebyshev diagonal (b=b′, c=c′): ≪ LK·X log X-genre; both are o(XL²K²) with
~log³X of room — the §102 "same-b sector killed UNCONDITIONALLY" is sound and is
genuinely the W6/D11-type coherent sector removed by CLASSICAL means before any large
sieve (the high shell v₂ ≥ L+K+1 = the coherent-column stratum; compare §101's finding
that coherent rows are exactly what breaks Gram-type counts — here they never reach the
character stage). Graded CITED, not PROVED, because the sieve theorem itself is
consumed from literature; the citation form, uniformity, and cleanup are all verified
correct.

## §7. Item 7 — TMD ⟺ NTM (Thm 14.1): mechanism **PROVED-numerics**, statement **CONDITIONAL**

What is verified (instrument C7, two configs, end-to-end): the EXACT resolution
identity underlying the equivalence. Brute-force integer count T (off-b-diagonal
solutions of m + 2^b + 2^c = m′ + 2^{b′} + 2^{c′}) = quadrature node-mean = level-by-
level primitive-character resolution
T = [levels i ≤ 1] + Σ_{i≥2} (1/φ_i²Q) Σ_{χ₁,χ₂ primitive} τ(χ̄₁)τ̄(χ̄₂)D(χ₁)D̄(χ₂)·Ŵ_i(χ₁χ̄₂),
with Ŵ_i computed from the CLOSED drop-classified form of item 4 (not direct sums) —
e.g. X=64: 7464 = 2880.0000 + (−66.0000) + 4650.0000 exactly across the
levels-0/1 + principal + nonprincipal split. Within the pipeline the three §102
"narrower than F7" structural claims check out mechanically: single coefficient vector
(only D_j(χ) of the ONE arithmetic function g_X appears), signed with cross-character/
cross-level structure (the form is a genuine signed bilinear aggregate, principal
sector can be negative), and coherent+principal sectors pre-removed (same-b gone by
−L + sieve; principal Ŵ_i(ψ₀) = 0 for ALL i ≥ L+1 — asserted numerically at every
level, the kernel-level moat law). The u ↦ −u parity, the Postnikov confinement, and
the drop-support confinement t ∈ [1, L−1] all hold inside the assembled object.
What CANNOT be verified: the manuscript's own statement of TMD (its normalization —
raw second moment vs deficit vs W-tricked comparison — lives in the absent transcript,
cf. §0), hence the equivalence AS A NAMED THEOREM is graded CONDITIONAL on transcript
collation, per the §94 meta-lesson (never glue two individually-proved objects without
independently verifying the identification — here one side of the identification is
not on disk). Note the size bookkeeping is normalization-sensitive: in the real regime
the levels-0/1 and sub-L principal masses are O(X^{−2}) by oversampling (§2), so the
surviving NTM form carries the ENTIRE off-b-diagonal tied count — NTM must therefore be
an EXPECTED-SIZE upper bound (Romanov-type Σr² ≪ (Σr)²/X target), not an o(1) claim;
nothing in the ledger contradicts this, but it is exactly the kind of clause the
transcript must fix.

## §8. Cross-references and flags

- **Consistency with the walls:** the moat route does not evade the program's proved
  walls — it RELOCATES them. The same-b/coherent sector (the D11/W6 shadow) is removed
  by the sieve rather than by Gram machinery; what remains (NTM) is a signed
  character-sum form, i.e. the wall content now sits in cross-character cancellation
  of ONE arithmetic vector, which is genuinely narrower than F7's arbitrary-c Gram
  problem in the three §102 respects (verified above) and is NOT touched by the
  Hadamard fence (§96/§99 — that fence kills flatness-only shortcuts for arbitrary
  row systems; NTM has a single fixed coefficient vector) nor by GB (§101 — no
  bootstrap consumed). Genuinely a third front.
- **Cleanest F1 interface:** the §102 claim "admissibility at W = 2 unconditional"
  is consistent with the reconstruction (the route needs no growing-pool census, no
  (4.3); its census is the PROVED item 1) — but this clause too should be collated
  against the transcript when vaulted.
- **Open (out of audit scope):** the §102 cross-pollination question — whether a B×C
  exponent restriction can peel the D11/coherent sector of the POL-FRAME system
  unconditionally the way the moat peels same-b here. Not adjudicated; flagged as the
  natural next strike given C1–C6 all held.
- **Process defect (the audit's only real finding beyond grades):** the window
  transcript is not vaulted (§0). All seven items were auditable only because the
  brief carried the lemma statements; the next auditor would not be so lucky.

## §9. Grade table

| Item | Object | Grade |
|---|---|---|
| 1 | Moat census, Lemma 2.2/2.3 (two shells, empty moat [L, L+K], exact N_r) | **PROVED** |
| 2 | Quadrature, Lemma 10.1 (deg < Q ≍ X^{20}, 1/Q weights, oversampling) | **PROVED** |
| 3 | Primitive-only expansion (11.1)–(11.2) incl. f = 2^{j−1} edge + Ramanujan | **PROVED** |
| 4 | Conductor-drop (12.1) + Prop 12.2 (drop = tied valuation; ω_j even; Postnikov) | **PROVED** |
| 5 | Lemma 13.2, Σ_χ|D_j(χ)|² ≤ (2X+q)‖g‖² for ALL χ mod 2^j | **PROVED** |
| 6 | Dimension-two sieve, Lemma 7.1/7.2 (uniformity in d, local product, cleanup) | **CITED** (legitimate) |
| 7 | TMD ⟺ NTM, Thm 14.1 | mechanism **PROVED-numerics**; statement **CONDITIONAL** (transcript absent) |

## §10. VERDICT

**ACCEPTED, with one conditional cap and one process flag.** The §102 moat-window
resolution chain survives a full independent reconstruction: the two-shell census with
its empty K+1 moat and exact counts N_r is proved outright; the oversampled dyadic
quadrature is exact with ~X^{18} of degree margin and a demonstrated load-bearing
degree condition; the Gauss-sum vanishing for every imprimitive nonprincipal character
mod 2^j — including the f = 2^{j−1} edge, killed by χ*(2) = 0 against μ(2) = −1 — is
verified exhaustively together with the correct separate Ramanujan handling of the
principal (c_{2^j}(d) = 0 for v₂(d) ≤ j−2); the conductor-drop support classification
(drop = tied valuation, exactly; odd ψ annihilated by the even kernel; survivors on
1 + 4Z₂) holds mechanically inside the assembled pipeline; Lemma 13.2 is a correct
single-modulus orthogonality bound valid for all characters with slack to spare; and
the dimension-two sieve citation is legitimate, uniform over the exact difference range
the construction produces, killing the same-b/coherent sector before any large sieve —
so the route's headline structural claims (coherent + principal sectors pre-removed
unconditionally, surviving object = ONE signed nonprincipal quadratic form on the
Postnikov domain with drops confined to [1, L−1]) are all TRUE as reconstructed.
The only cap: Thm 14.1's equivalence is verified at mechanism level (exact end-to-end
identity, machine-checked twice) but graded CONDITIONAL pending collation with the
window transcript, which is NOT on disk — vaulting it is the one action owed. Nothing
in this audit closes NTM itself: the gap is real, singular, and exactly where §102 put
it. DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED. Vault only.
