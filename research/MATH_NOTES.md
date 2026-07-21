# Erdős Problem #10 — working notes, proofs, and ledgers

**Problem (Erdős #10).** Is there an absolute constant k such that every
sufficiently large N is representable as N = p + 2^{a_1} + ... + 2^{a_r} with p
prime, 0 ≤ r ≤ k, a_i ≥ 0 (repeats allowed)?

## 0. Normalization (PROOF LEDGER item N1)

For h ≥ 1 write s₂(h) for the binary digit sum. Two standard facts, both
elementary and formalized (see Lean `Basic.lean`, `FormalStatement.lean`):

* **N1a.** h is a sum of at most k powers of two (repeats allowed) ⟺ s₂(h) ≤ k.
  (⇐: the binary expansion itself. ⇒: induction on the list; adding 2^a to h
  changes s₂ by ≤ 1 because a carry chain turns 0111…1 into 1000…0, never
  increasing the digit count by more than the single new digit.)
* **N1b.** "Every sufficiently large N is representable with ≤ k powers" ⟺
  "every N ≥ 2 is representable with ≤ k' powers" for some k' (pad with copies
  of 2^0 = 1 to absorb the initial segment). So eventual and global forms agree
  up to the value of the constant. Formalized: `formalEventually_iff_allNontrivial`.

Consequently the problem is exactly: is min_{p ≤ N prime} s₂(N − p) bounded?

## 1. The negative-direction engine: covering certificates

**Definition (level-k certificate).** A *level-k certificate* is a tuple
(Q; n; Q̂, ρ; r) where

1. Q = {q₁ < … < q_m} are odd primes, dᵢ := ord_{qᵢ}(2), L := lcm(dᵢ);
2. n : Q → ℕ, nᵢ ∈ [0, qᵢ);
3. **(C1) covering:** for every 1 ≤ j ≤ k and every (x₁,…,x_j) ∈ (Z_L)^j:
   ∃ i with 2^{x₁} + … + 2^{x_j} ≡ nᵢ (mod qᵢ);
4. **(C2) compositeness:** some i₀ has n_{i₀} = 0;
5. **(C3) equality-killer:** an odd prime Q̂ ∉ Q with e := ord_{Q̂}(2) and
   ρ ∈ [0, Q̂) such that for every i ≤ m, every 0 ≤ j ≤ k and every
   (y₁,…,y_j) ∈ (Z_e)^j:  qᵢ + 2^{y₁} + … + 2^{y_j} ≢ ρ (mod Q̂);
6. r is the CRT residue: r ≡ nᵢ (mod qᵢ) for all i, r ≡ ρ (mod Q̂),
   0 ≤ r < M := Q̂·∏qᵢ.  (Exists uniquely: the moduli are distinct primes.)

**Theorem A (certificate ⇒ exceptional AP).** If a level-k certificate exists,
then NO integer N ≡ r (mod M) with N > q_{i₀} is representable as a prime plus
at most k powers of two. In particular the non-representable integers have
lower density ≥ 1/M, and the answer to "does k suffice" is NO for this k.

*Proof.* Let N ≡ r (mod M), N > q_{i₀}, and suppose N = p + h with p prime and
h = 2^{a₁} + … + 2^{a_j}, 0 ≤ j ≤ k, a_t ∈ Z_{≥0}.

Case j = 0 (h = 0, N = p prime). By (C2), q_{i₀} | r, so q_{i₀} | N; since
N > q_{i₀} ≥ 3 > 1, N is composite — contradiction.

Case j ≥ 1. Each exponent reduces: 2^{a} ≡ 2^{a mod L} (mod qᵢ) because
dᵢ | L and 2^{dᵢ} ≡ 1 (mod qᵢ). Apply (C1) to (a₁ mod L, …, a_j mod L):
there is i with h ≡ nᵢ (mod qᵢ). Also N ≡ r ≡ nᵢ (mod qᵢ). Hence
qᵢ | N − h = p. Since p is prime and qᵢ > 1, p = qᵢ, so N = qᵢ + h.
Reduce mod Q̂: exponents reduce mod e, so h ≡ 2^{y₁} + … + 2^{y_j} (mod Q̂)
with y_t := a_t mod e, and ρ ≡ N ≡ qᵢ + Σ2^{y_t} (mod Q̂) — contradicting (C3).
∎

**Remarks / audit.**
* p = 2 needs no special case: q_i | p forces p = q_i odd, and in case j = 0
  compositeness of N excludes p = 2 as well (N > q_{i₀} > 2).
* h may exceed N/2, exponents may repeat, exponent 0 is allowed: (C1) is stated
  for all tuples in (Z_L)^j including repeats and 0, and reduction mod L is the
  only step used. Negative or zero p never arises: p = N − h is given prime.
* No upper bound on N is used; the AP is exception-free from q_{i₀} on.
* (C1) for j < k is NOT implied by j = k in general (sums of j powers are not
  sums of k powers mod q unless padding is available; padding with 2^0 copies
  changes the value). We check every j ≤ k separately.
* All conditions (C1)–(C3), the CRT residue, and the order computations are
  finite integer computations — exactly what the Lean `native_decide`
  formalization checks.

**Status: PROVED and kernel-checked in the generic obstruction modules.**

## 2. Unconditional instances and the frontier

* `k = 1`: `K1Progression.lean` checks an explicit odd arithmetic progression
  containing no prime plus at most one power.
* `k = 2`: `CrockerTwoPowers.lean` constructs an unbounded sequence `T_n` of
  odd members of `Exceptional 2`, with zero exponents and repetitions included.
* `k = 3`: `CrockerThreePowers.lean` proves `T_n+1 ∈ Exceptional 3` for
  every `n>10`, and proves that this sequence is unbounded.
* `k = 4`: this is the first budget not excluded by the checked exceptional
  sequences.  `CrockerBudgetLowerBound.lean` proves that every eventual
  representation witness has budget at least four.

## 3. Structural mechanisms for level-2 covers (own analysis)

Fix prime q, d = ord_q(2). For pairs, write the cell as (x, x+c).

* **Type-Z (n_q = 0), d even:** covers ALL pairs with c ≡ d/2 (mod d), since
  2^{d/2} ≡ −1 (mod q) — the unique order-2 element of a cyclic group is −1.
  Density 1/d among pairs, independent of q. Also covers the j=0 cell (C2).
* **Type-P (n_q = 2^α):** covers the single {x : x ≡ α (mod d)}; and for each
  c-class with 1 + 2^c ≢ 0 and (1+2^c)·2^{−α} ∈ ⟨2⟩ (automatic when 2 is a
  primitive root mod q), exactly one x-class per c-class. Density ~1/d.
* **Closure:** pairs with c ≡ 0 (mod L) reduce mod every pool prime to the
  single {x+1}: 2^x + 2^{x+cL} ≡ 2^{x+1}. So the level-1 cover finishes them.
* **Dyadic ladder:** the type-Z condition c ≡ d/2 (mod d), d = 2^s·m (m odd),
  covers exactly {c : v₂(c) = s−1, m | odd part of c}. Covering all c with odd
  part 1 (c = 2^v) therefore REQUIRES m = 1, i.e. a prime of order exactly
  2^{v+1} — a Fermat-number factor — or else those (γ = 2^v)-columns must be
  covered by a full Kraft-complete type-P family. This is the structural
  bottleneck of pure type-Z designs and the reason the certificate hunt needs
  either Fermat factors (641, 274177, …) or budget ≫ 1.

## 3.5 Top-column rigidity (PROOF LEDGER item R1) and the Fermat criterion

**Lemma R1 (top-column rigidity).** Let (Q, n) satisfy the level-2 covering
property (C1, j ≤ 2), L := lcm(ord_q(2) : q ∈ Q), V₀ := v₂(L), m := L/2^{V₀}
(odd). Then:

(a) No q ∈ Q divides any 1 + 2^c with v₂(c) ≥ V₀.
    *Proof.* If q | 2^c + 1 then q | 2^{2c} − 1, q ∤ 2^c − 1, so
    v₂(ord_q(2)) = v₂(2c) = v₂(c) + 1 ≥ V₀ + 1, contradicting ord_q(2) | L. ∎

(b) Consequently, for each of the m − 1 residues c ∈ {2^{V₀}·u : 1 ≤ u ≤ m−1}
    ⊂ Z_L, the pair-cells {(x, x+c) : x ∈ Z_L} are covered exclusively in
    "type-P" mode: for each x there is q ∈ Q with n_q ≡ 2^x·(1 + 2^c) (mod q)
    and 1 + 2^c ≢ 0 (mod q). For fixed c, each q covers at most ONE class of
    x (mod ord_q(2)) — namely x ≡ ind_q(n_q) − ind_q(1+2^c) when
    (1+2^c)/n_q ∈ ⟨2⟩ mod q, and nothing otherwise. Hence **each top column
    carries a complete exact cover of Z_L by one-class-per-prime systems**,
    with per-column Kraft demand Σ 1/ord ≥ 1, and offsets given by discrete
    logarithms of the Fermat-like units 1 + 2^{2^{V₀}u}.
    *Proof.* By (a) the value 2^x(1+2^c) is a unit times a power of 2 mod q;
    covering (C1) for the cell forces the class equation; one class per prime
    because x ↦ 2^x is d_q-periodic and injective on ⟨2⟩-indices. ∎

**Consequences (own deductions, checked against experiments):**

* A certificate can escape per-column duplication only if the covering classes
  in different columns come from primes where 1 + 2^c is *constant across
  columns* — i.e. primes with 2^{2^{V₀}} ≡ 1, which are exactly the primes of
  dyadic order (d | 2^{V₀}), i.e. Fermat-number factors. A "shared dyadic
  tree" then needs dyadic Kraft weight Σ_t (ω(F_t) − 1)/2^{t+1} ≥ 1 (after one
  factor per level is consumed by the type-Z ladder covering v₂(c) < V₀).
  With all known Fermat factorizations this sum is ≈ 0.03; heuristically
  E[ω(F_t)] ≈ 1 + (log 2)/2, so the sum should converge to ≈ 0.35 ≪ 1.
  **The shared-tree design is (heuristically) permanently unavailable.**
* Otherwise the m−1 columns need essentially independent exact covers drawn
  from a common pool of total Kraft S(L); supply grows like log log L
  (Lemma B1) while the number of columns grows like odd(L) — linearly. The
  race is lost in every direction we can compute.
* This is a precise structural account of Erdős's recorded belief (problem
  #9 page): "integers of the form p+2^k+2^l exist in every infinite
  arithmetic progression", i.e. **no level-2 certificate exists**. It is NOT
  a proof: a proof would require lower-bounding the "misalignment" of the
  discrete-log offsets ind_q(1 + 2^{2^{V₀}u}) across columns, which is
  exactly the kind of statement (about discrete logs of shifted Fermat
  numbers) no current technology reaches. GAP G4.
* But it yields FINITE rigorous impossibility theorems: for a fixed L, the
  nonexistence of a level-2 certificate with all orders dividing L is a
  finite statement (checked UNSAT by SAT; independently provable by the
  counting bound or exhaustive search). These are the first effective cases
  of Erdős's belief. See experiments below.

## 4. Budget lemma (supply side; PROOF LEDGER item B1)

**Lemma B1.** For L_m := lcm(1,…,m), the pool P(L_m) := {odd primes q :
ord_q(2) | L_m} contains every odd prime q ≤ m+1, so
Σ_{q ∈ P(L_m)} 1/q ≥ Σ_{3 ≤ q ≤ m+1 prime} 1/q = log log m + O(1) → ∞.

*Proof.* For odd prime q ≤ m+1: ord_q(2) | q−1 ≤ m, and every integer ≤ m
divides lcm(1,…,m). ∎ (Mertens for the divergence.)

This is the reason certificates for every fixed k are *plausible*: the naive
covering demand at level k is a constant (≈ k+1) while supply diverges. The
demand is for an EXACT cover, though — see gap ledger G2.

## 5. Necessary growth of every finite periodic certificate (PROOF LEDGER C1)

Let a level-`k` certificate use distinct odd primes `q_1,...,q_m`, let
`Q = ∏ q_i`, and let `A` be the simultaneous CRT target.  Then

```
Q >= 2^k,                     L >= k+1,
m >= k - ceil(log_2(2k+1)/2).
```

Here `L` is any common exponent period for which every `q_i | 2^L-1`.

**Proof of the first two bounds.** Every integer `h` with `1 <= h < 2^k`
is a sum of at most `k` powers of two, by its binary expansion.  Coverage
therefore supplies an `i` with `q_i | A-h`.  If `Q < 2^k`, take
`h=A mod Q+1`.  Then `1 <= h <= Q < 2^k`; but for every nontrivial divisor
`q_i | Q`, reduction modulo `q_i` gives

```
h = (A mod Q)+1 != A mod Q = A  (mod q_i),
```

a contradiction.  Thus `2^k <= Q`.  Distinctness of the primes and
`q_i | 2^L-1` give `Q | 2^L-1`, hence

```
2^k <= Q <= 2^L-1 < 2^L,
```

so `L >= k+1`.  This complete argument is checked in core Lean by
`StandaloneCertificateGrowth.lean`, including the binary-expansion lemma.

**Proof of the prime-count bound.** Put `H=2^k-1`, and let `U` count the
integers `h` in `[1,H]` missed by every congruence `h = A (mod q_i)`.
Inclusion-exclusion gives

```
|U - H * product_i (1-1/q_i)| < 2^m-1,
```

because each nonempty intersection count differs from its expected value
`H/product_{i in S} q_i` by strictly less than one.  Coverage says `U=0`.
After ordering the distinct odd primes, `q_i >= 2i+1`, and therefore

```
product_i (1-1/q_i) >= P_m := product_i 2i/(2i+1).
```

For `R_m := product_i (2i-1)/(2i)`, direct cancellation yields
`P_m R_m=1/(2m+1)`, while
`P_m/R_m=product_i 4i^2/(4i^2-1)>1`.  Hence
`P_m>1/sqrt(2m+1)` and

```
(2^k-1)/sqrt(2m+1) < 2^m-1.
```

If `m<k`, replace `m` by `k` inside the logarithmic factor and use
`2^(k-1) <= 2^k-1`; the integral endpoint is
`m >= k-ceil(log_2(2k+1)/2)`.  The case `m>=k` is immediate.

Explicit search floors obtained by also using
`L > sum_{i=1}^m log_2(2i+1)` are:

| k | minimum m | minimum L |
|---:|---:|---:|
| 10 | 7 | 21 |
| 20 | 17 | 68 |
| 50 | 46 | 241 |
| 100 | 96 | 598 |
| 200 | 195 | 1407 |
| 500 | 495 | 4223 |
| 1000 | 994 | 9469 |

## 6. Verified exceptional sequences through budget three (PROOF LEDGER C2)

Let `T_n` be the growing CRT point constructed from Crocker's 28-row cover,
the auxiliary modulus `8191`, and the Fermat-divisor product with
`B_10=45592577`.  For every `n>10`, the Mathlib development proves

```
T_n ∈ Exceptional 2,              T_n + 1 ∈ Exceptional 3,
T_n ≡ 15 (mod 16),                T_n -> infinity.
```

The first assertion includes zero exponents and repeated exponents.  Distinct
positive exponents are eliminated by the Fermat divisor indexed by
`v_2(a-b)`; the row cover eliminates one power and two equal powers; the CRT
size inequality keeps `T_n` below `2^(2^n)-1`.

For the second assertion, `T_n+1` is even.  A representation using an odd
prime must contain `2^0`; deleting it would represent `T_n` with at most two
powers.  A representation using the prime `2` would express `T_n-1` with at
most three powers, but `T_n≡15 (mod16)` and `T_n>16` give

```
popcount(T_n-1) >= 4.
```

Thus both alternatives are impossible.  The compiled declarations are
`crocker_exceptional_two_infinite`, `crocker_exceptional_three_infinite`, and
their explicit negated eventual-representation corollaries.  Consequently any
positive witness for Erdős Problem 10 must have budget at least `4`; this is
packaged as `erdosProblem10_iff_budget_ge_four`.

## GAP LEDGER (current)

* **G1 (periodic route):** construct, for every `k`, an odd unit hole for
  `K_k`, equivalently a finite divisor cover of its even parity component.
* **G2 (diagonal route):** construct unbounded odd `n` satisfying the exact
  Hamming criterion in `OddHamming.lean` for every fixed `k`.
* **G3 (positive route):** prove `UniformK4MajorLocalPositivity`, or another
  unconditional eventual representation statement.  The checked bridge then
  yields `ErdosProblem10` with budget four.
* **G4 (first unresolved residual):** for the Crocker point `T_n`, a putative
  representation of `T_n+2` at budget four reduces to
  `T_n+2 = p+2u`, with `p` odd and `popcount(u)≤4`.  The parity lemma proves
  that no zero exponent is available for another descent.

## 6. Experimental + machine-verified results (this session; scripts in repo)

Pool(L) = all primes q with ord_q(2) | L. Complete for L ∈ {24,48,120} via the
full factorizations of 2^L−1 (all-prime lists verified by sympy):
2^24−1 = 3²·5·7·13·17·241; 2^48−1 = 3²·5·7·13·17·97·241·257·673.

| L | level | method | result |
|---|-------|--------|--------|
| 24 | 2 | SAT UNSAT + forced-residue DFS (1957 nodes) + **Lean-verified** | **no certificate** |
| 48 | 2 | forced-residue DFS (986,410 nodes, 666 s) | **no certificate** |
| 24 | 3 | union bound (0.880) + DFS (1957 nodes) + **Lean-verified** | **no certificate** |
| 48 | 3 | union bound (ratio 0.944 < 1) | **no certificate** |
| 120–960 | 2 | union bound 1.53–1.89 | not excluded by counting |
| 120–240 | 3 | union bound 1.14–1.17 | not excluded by counting |

Lean artifacts (Erdos10Lean/, mathlib v4.19.0, all sorry-free):
* `k1_progression` / `k1_infinitely_many` (K1Progression.lean): every
  N ≡ 30167469382 (mod 45807389355) with N > 8191 is not a prime plus at most
  one power of two. Certificate: (3,1),(5,2),(7,1),(13,11),(17,8),(241,121),
  killer prime 8191 at residue 0.
* `no_level2_certificate_orders_dvd_24`, `no_level3_certificate_orders_dvd_24`
  (NoCover.lean): no finite set of primes with orders dividing 24 admits
  residues trapping all sums of two (resp. three) powers of two — the first
  machine-checked cases of Erdős's belief that covering systems cannot settle
  problem #9/#10 at two or more powers. Engine: verified forced-residue DFS
  (`search_false_sound`) + `native_decide`.

## 7. Continuation session: the positivity flip (Dirichlet bridge)

New machine-verified theorems (Erdos9Positive.lean, NoCover48.lean pending
its heavy native_decide):

* `infinite_p_add_two_pows_in_progression`: if every prime factor of M has
  ord dividing 24, then EVERY residue class mod M contains infinitely many
  N = p + 2^a + 2^b. Proof: the verified no-certificate theorem, applied to
  the assignment q ↦ r mod q, produces an escaping pair (x, y); then
  r − 2^x − 2^y is a unit mod M, and Mathlib's Dirichlet theorem
  (`Nat.setOf_prime_and_eq_mod_infinite`) supplies infinitely many primes in
  that class; translate by 2^x + 2^y.
* `infinite_p_add_two_pows_mod_16777215`: the showcase — every residue class
  modulo 2^24 − 1 contains infinitely many p + 2^a + 2^b.
* In progress: the same at 48-smooth scope (modulus 2^48 − 1 = 3²·5·7·13·17·
  97·241·257·673), via the ≈10⁶-node verified search at L = 48.

This is the first machine-verified positive instance of Erdős's belief on
problem #9 ("integers of the form p + 2^k + 2^l exist in every infinite AP").
The equivalence it rests on: an AP (r mod M) fails to contain any p+2^a+2^b
reachable by Dirichlet iff the primes dividing M form a level-2 covering
certificate for target r. Certificate impossibility ⇒ positivity.

Ordering experiment: static cell reorderings (rarity, shuffle) change DFS
node-visit *cost* ~10× but not tree size (~10⁶ nodes at L=48 in all orders) —
the tree is intrinsic; the Kraft-style dynamic prune is the only route to
meaningfully smaller verified searches.

L=120 level-2 prediction (recorded before the SAT verdict): UNSAT, because
3, 5, 17 are Fermat-ladder-locked (3 covers odd-difference pairs iff n₃=0,
etc.), leaving type-P Kraft ≈ 0.975 < 1 per top column c ≡ 8u. If cadical
finds a certificate instead, Lemma R1's accounting has a hole — either way
the run in sat_L120_run.log settles it.

## 8. Verdicts landed (continuation session, 2026-07-12)

* **L=120 level-2: UNSAT** (cadical, sat_L120_run.log) — as predicted by the
  R1 top-column accounting (Fermat-ladder lock of 3, 5, 17 leaves type-P
  Kraft 0.975 < 1 per top column). The largest fully-factored scope now
  excluded. L=120 level-3 run continues.
* **NoCover48.lean builds**: `no_level2_certificate_orders_dvd_48` (≈10⁶-node
  verified search) and `infinite_p_add_two_pows_in_progression_48` — every
  residue class modulo any M with 48-smooth-order prime factors (e.g.
  2^48 − 1) contains infinitely many p + 2^a + 2^b.
* **Axiom audit** (AxiomCheck.lean): k1_progression, the no-cover theorems,
  the Dirichlet-bridge theorems, and the parallel worker's
  `crocker_exceptional_three_infinite` all depend only on
  [propext, Classical.choice, Quot.sound, Lean.ofReduceBool] — standard
  axioms + the native_decide compiler-trust axiom.
* **Joint frontier**: with the worker's kernel-checked
  `(Exceptional 2).Infinite` and `(Exceptional 3).Infinite` (Crocker-type odd
  sequence T_n ≡ 15 (mod 16), plus the parity lift T_n + 1 — I re-derived the
  lift independently: an odd h strips a 2^0 back to Exceptional 2, an even h
  forces p = 2 against popcount(T_n − 1) ≥ 4), **budgets k ≤ 3 are excluded
  unconditionally, machine-checked. Erdős #10 is now open exactly at k = 4**
  in this development. Granville–Soundararajan's conjecture (3 odd / 4 even)
  would make k = 4 the true answer if it holds.

## 9. Why the parity ladder stops at k = 4 (own deduction)

The lift Exceptional 2 → Exceptional 3 works because of a parity coincidence:
for odd T ≡ 15 (mod 16), a representation T + 1 = p + h with s₂(h) ≤ 3 either
(i) has h odd, so h contains 2^0 and T = p + h' with s₂(h') ≤ 2 — killed by
T ∈ Exceptional 2; or (ii) has h even, forcing p = T + 1 − h to be the even
prime 2, i.e. s₂(T − 1) ≤ 3 — killed by T ≡ 15 (mod 16) (low bits 1110 plus a
high bit give popcount ≥ 4); or (iii) h = 0 with T + 1 an even prime > 2 —
absurd.

One rung higher the coincidence is spent. For T + 2 (odd) = p + h with
s₂(h) ≤ 4: the case h odd again descends to T + 1 ∈ Exceptional 3 and dies;
but h even now leaves p odd — a generic odd prime, with no parity forcing.
The same failure hits every subsequent rung: an odd target plus an even h
puts no constraint on p. Conclusion: exceptional sequences at k = 4 need a
genuinely new mechanism — either congruence structure killing p directly
(covering — now excluded at all fully-factored scopes ≤ 120), or Crocker-type
size/valuation arguments one level deeper (controlling s₂ of THREE-power
deficits 2^{2^n} − 2^a − 2^b − 2^c simultaneously in a and b and c, where the
Fermat-divisor trick controls only one difference at a time). This is the
sharpest statement of the k = 4 wall: **the negative direction at k = 4
requires bounding min_p s₂(N − p) ≥ 5 on an infinite set, and no known
mechanism — parity, covering, or single-difference Fermat divisibility —
reaches it.**

## 10. The L=120 Lean attempt: what the experiment taught (2026-07-12, late)

Tried: theory-guided 255-case split (residues of 3, 5, 17 pre-assigned) +
the existing verified forced-residue search. Result: INFEASIBLE — a single
top column under (0,0,0) already generates > 5·10⁵ DFS nodes. Diagnosis:
near-threshold instances (remaining type-P Kraft = 0.975, just below 1) are
pathological for plain DFS — near-covers die late, everywhere. Yet counting
kills the same case at the root: 12 primes cover ≤ Σ 120/d = 117 < 120 cells
of one column. The missing piece is precisely a **verified dynamic counting
prune** inside `search`: at each node, if Σ_i max_v #{uncovered cells with
cell[i] = v} < #uncovered, refute. Soundness is a pigeonhole over lists —
formalizable. With it, the (0,0,0)-type cases close at depth 0 and the
n₃ ≠ 0 cases (where counting is insufficient: column c = 1 gets max-cover
162 ≥ 120) become the only real search. That upgrade is the concrete next
engineering step; until then **L=120 level-2 impossibility stands as a SAT
result** (cadical UNSAT, sat_L120_run.log), Lean-verified scopes remain
L ∈ {24, 48}. The pool-completeness and glue for 120 are already written and
probe-tested (attic/NoCover120.lean.pending — only `search120_all` needs the
stronger engine).

## 11. The loneliness of 1117175146 (exhaustive scan + fingerprint, 2026-07-12)

**New computational theorem.** 1117175146 is the ONLY natural number below
2³¹ = 2147483648 that is not the sum of a prime and at most three powers of
two. (Bitmap method: sieve of primes < 2³¹; OR of the prime bitmap over all
4992 shifts h with s₂(h) ≤ 3; 133 s. Independent sympy re-verification of
the exception and spot checks passed. Code: erdos_k3_scan.c.)
Previously only the example itself was published (Grechuk, erdosproblems
#10); its uniqueness below any bound was not.

**Fingerprint.** N = 1117175146 ≡ 1 (mod 3), (mod 5), (mod 17), (mod 257) —
four Fermat primes. For even N the only escape routes are odd
h = 1 + 2^a + 2^b (plus p = 2 via N − 2, composite here); N ≡ 1 (mod F_k)
kills exactly the pairs with v₂(a − b) = k — the type-Z dyadic-ladder
annihilation of §3. The four rungs kill 392 of 462 odd h's; classes mod
7, 11, 13, 19, 23, 37, 41, 241 (and 17, 257 again at deeper exponent
classes) kill 48 more; the last 22 are composite "by luck" (probability
≈ 0.95²² ≈ 0.32 once the net is fixed). So a real-world exception is a
finite fragment of the infinite covering certificate that (verifiably)
cannot exist — the same structure at two scales, and the reason exceptions
are isolated points rather than progressions.

**Prediction (falsifiable, scan running):** further k=3 exceptions carry
Fermat-residue fingerprints (N ≡ 1 modulo several of 3, 5, 17, 257, 65537,
or mirrored classes). Exhaustive scan to 2³³ and a targeted deep search in
N ≡ 1 (mod 65535) both launched.

## 12. The exclusion–boost identity (own deduction, 2026-07-12)

Targeted hunt in the all-five-Fermat class N ≡ 1 (mod 2³²−1): 512 candidates
to 4.4·10¹², zero exceptions, all representable at once. Explanation — a
conservation law: if N ≡ 1 (mod q) kills the 3-term routes h = 1 + 2^a + 2^b
with q | 2^a + 2^b, then the 2-term routes N − 1 − 2^b ≡ −2^b (mod q) are
GUARANTEED coprime to q, and their prime density rises by q/(q−1). Blocking
routes is zero-sum per prime: total "blocking mass" is the covering budget,
and full blockage of all routes = a covering certificate = impossible
(verified). This is the certificate-impossibility theorem in probabilistic
form, and it is why k=3 exceptions are isolated needles (unique below 2³¹!)
rather than families. Correct targeting: four Fermat rungs + medium-prime
patching (Grechuk's own fingerprint), never all five.

Consequence for the frontier: at k = 4 (even N), the route count is ~10⁴ and
no bounded prime set can block them (same impossibility), so heuristically
k = 4 exceptions should not exist at all: every sufficiently large N should
be p + at most 4 powers of two — precisely Granville–Soundararajan. Combined
with the kernel-checked k ≤ 3 exclusions, the workspace now contains a
machine-verified LOWER half of "the answer to Erdős #10 is exactly 4"; the
upper half (4 suffices) is the open summit, beyond current technology.

## 13. The Erdős #9 exceptional set below 2^31: exactly one element (2026-07-12)

**New computational theorem.** The set E9 = {odd m : m ≠ p, m ≠ p + 2^a,
m ≠ p + 2^a + 2^b for all primes p, a, b ≥ 0} satisfies

    E9 ∩ [1, 2^31] = { 1117175145 }   (members ≥ 5; erdos9_scan.c, 31 s;
                                       independently verified with sympy).

This is the set whose density is Erdős Problem #9. Erdős suggested positive
density (for the p^α variant, per Guy A19/Pan); Pan's sieve gives an eventual
x^(1−o(1)) lower bound for the p^α variant. Measured reality at 10^9 scale:
ONE member in 2.1 billion.

**Structure of the member.** 1117175145 = 3 · 5 · 17 · 257 · 17047 — divisible
by exactly the first four Fermat primes (17047 prime, the "patch"). m ≡ 0
(mod F_k) is precisely the type-Z annihilator residue of the covering theory
(§3): it kills every route m − 2^a − 2^b with v₂(a−b) = k. The unique member
IS the four-rung dyadic ladder, truncated where exclusion–boost makes the
fifth rung counterproductive (§12), patched by medium primes, finished by
luck. Its k=3 shadow is Grechuk's 1117175146 = m + 1 (parity lift).

**Two-species law (prediction).** Members of E9 are either (i) bounded-
template sporadics — finitely many per congruence template, like 1117175145 —
or (ii) Crocker-type with Fermat ladders growing with m, which additionally
require the k=1-covering AP intersection and are doubly-exponentially sparse.
Consistency check: the naked Crocker point 2^32 − 1 is NOT in E9 (rescued by
the single-power route: 2^32 − 1 = 4294967291 + 2^2, with 2^32 − 5 prime) —
Crocker numbers need the CRT dressing. Falsifiable forecast: every member of
E9 ∩ [2^31, 2^34] (scan chained, erdos9_set_2e34.txt) is ≡ 0 modulo at least
three of {3, 5, 17, 257} or carries a comparable structured residue system.

**Where this pushes #9/#10.** No proof — the wall (primes in polylog-thin
shifted sets) stands. But the problem's truth-region narrows coherently:
all verified theorems, impossibility results, and data are simultaneously
consistent with: E9 of density zero (contra Erdős's positive-density lean),
sporadic+Crocker growth ≈ O(log log x) at accessible scales with a distant
Pan-regime crossover, no k=4 exceptions at all, and Erdős #10's answer being
YES with the optimal constant exactly k = 4.

## 14. Luck is mandatory (free corollary of the verified theorems)

`exists_escaping_pair` (Erdos9Positive.lean / NoCover48.lean), read with
r := m, states: **for every integer m there is a pair (x, y) such that
2^x + 2^y ≢ m modulo every prime of order dividing 48** (likewise 24; SAT
for 120). Interpretation: no integer's membership in the Erdős #9
exceptional set can be certified by structured congruences at these scopes —
at least one route m − 2^x − 2^y always escapes the net and must be composite
"by luck" (a large unstructured factor). This is the rigorous half of the
two-species law (§13) and it is already machine-verified.

## 15. SECOND AND THIRD MEMBERS OF THE ERDŐS #9 SET FOUND (2026-07-12, ~3:20am)

Template-guided hunt (hunt_e9_second.py; self-test rediscovers 1117175145;
kill-logic rigorous: non-survivor routes provably composite; primality via
BPSW, deterministic below 2^64):

  m₂ = 30252463305 = 3·5·17·97·257·4759      (≈ 2^34.8)
  m₃ = 33359739795 = 3²·5·17·29·257·5851     (≈ 2^34.96)

Both independently verified members of E9 (odd, not p, p+2^a, or p+2^a+2^b).
Both carry the predicted four-Fermat-rung template 3·5·17·257 | m with
varying medium-prime patches (97 = ord-48 prime!, 29, 5851, 4759) — the
species anatomy of §13 confirmed by out-of-sample discovery. Their parity
lifts m+1 = 30252463306 and 33359739796 are the SECOND AND THIRD KNOWN k=3
EXCEPTIONS of Erdős #10 (after Grechuk's 1117175146), also verified.

Theory → fingerprint → template → discovery: the covering-impossibility
framework predicted where these live, and they were found in the first
20 seconds of hunting that class. Hunt to 2^40 continues; exhaustive scans
(2^33/2^34, all classes) run in parallel as the unbiased census.

## 16. CORRECTION to §13 and the true landscape (2026-07-12, 3:30am)

The hunt did not stop at two members. As of this writing: **34 verified-or-
pending members of E9 in the template class alone**, up to 9.7·10^10 (list in
hunt_e9_second.log; 7 independently re-verified so far, full re-verification
running). §13's "bounded-template sporadics are finite per template" was
WRONG as stated: the patch primes vary per member (12941, 16007, 7417·31,
77839·19, 97·4759, 29·5851, …), so the four-rung template hosts an
apparently inexhaustible drizzle — measured rate ≈ c/t (logarithmic
accumulation per class), with the full counting function governed by
template-family proliferation: the visible on-ramp of Pan's x^{1−o(1)}
regime. What §13 got RIGHT, now confirmed 30+ times out of sample: every
member carries the four Fermat rungs 3·5·17·257 and never 65537
(exclusion–boost tax), plus one or two medium patches.

Status of the big questions in light of tonight's data: Erdős #9 (positive
density?) remains open, but the empirical regime at 10^9–10^11 is
intermediate — neither vacancy nor positive density; polylog-to-subpolynomial
growth, consistent with Pan and with covering-freeness. For Erdős #10: the
known k=3 exceptions went from one (Grechuk 2024ish) to at least three
tonight (30252463306, 33359739796 verified; more lifts pending), all even,
all template-structured.

## 17. Cyclotomic offset sum rules (NEW; PROOF LEDGER items S1–S3)

Setting: pool prime q, d = ord_q(2), V₀ = v₂(L), s := 2^(2^V₀) mod q. Since
v₂(d) ≤ V₀, m := ord_q(s) is ODD. The top-column offsets of §3.5 are
δ_q(u) = ind_q(1 + s^u), defined when 1 + s^u ∈ n_q⟨2⟩-appropriate cosets.
Until tonight these were treated as structureless. They are not:

**S1 (full-orbit product identity).** For m odd ≥ 1:
∏_{u=1}^{m−1} (1 + s^u) = 1 in F_q.
*Proof.* ⟨s⟩ gives m distinct roots of x^m − 1, which is monic of degree m,
so x^m − 1 = ∏_{u<m}(x − s^u) in F_q[x]. Evaluate at x = −1 (m odd):
−2 = (−1)^m ∏(1 + s^u)·(−1)^0 → ∏_{u=0}^{m−1}(1+s^u) = 2; divide the u = 0
factor 2. ∎

**S2 (per-order-class).** For every divisor e > 1 of m:
∏_{u : ord(s^u) = e} (1 + s^u) = Φ_e(−1) = 1.
*Proof.* The order-e elements of ⟨s⟩ are the roots of Φ_e in F_q (gcd(q,m)=1),
so the product is (−1)^{φ(e)}Φ_e(−1) = Φ_e(−1) (φ(e) even for e > 2; e = 2
excluded, m odd). By Möbius, Φ_e(−1) = ∏_{f|e}((−1)^f − 1)^{μ(e/f)} =
(−2)^{Σ_{f|e}μ(e/f)} = (−2)^{[e=1]} = 1 for odd e > 1. ∎

Hence: **Σ_{u in any order class} ind_q(1 + s^u) ≡ 0 (mod q − 1)** — exact
linear relations on the discrete-log offsets, one per divisor of m per prime.
Verified numerically on every prime of the pools L = 48, 120, 240 (32/32).

**S3 (order-3 antisymmetry and dichotomy).** If m = 3: (1+s)(1+s²) = 1, so
1 + s² = (1 + s)^{−1}: the two top-column offsets satisfy δ(2) ≡ −δ(1), and
q is defined at both columns or neither when the index (q−1)/d is odd
(inverse cosets coincide with inverse ⟨2⟩-indices); for even index, single-
column definedness occurs iff the relevant coset class has order 2 in the
index group. ∎

## 18. G4′: the reduced alignment problem (sharpest current reduction)

For scopes L = 3·2^V (odd part 3) the top columns are u ∈ {1, 2} and §17
collapses the certificate question to a startlingly clean form. Singles are
covered by the classes {α_q}, column 1 by {α_q − δ_q}, column 2 by
{α_q + δ_q}, where δ_q := ind_q(1 + 2^(2^V)) is FIXED arithmetic data and
the α_q are free.

**G4′ (open, strictly narrower than G4).** Show that for every V there is no
choice of α such that all three translates {α_q}, {α_q − δ_q}, {α_q + δ_q}
of one one-class-per-prime system cover Z simultaneously (with the dyadic
ladder / level bookkeeping of §3.5 attached). Known: TRUE (machine-verified)
for V = 3, 4 (L = 24, 48).

Why this is progress and not a disguise (rule 5 audit): G4′ concerns one
explicit family of scopes, with the offsets pinned by S1–S3 rather than
free; solving it proves Erdős's covering-freeness belief for the infinite
family L = 3·2^V — new theorems — but not for all L. It is a three-translate
covering question with correlated shifts: additive-combinatorics territory,
handed deliberately to the profinite/capacity agents whose frameworks fit.
Also recorded: the supply side of any unconditional attack is entangled with
factor counts of the cyclotomic numbers F_t and Φ_{3·2^t}(2) — bounding
those (heuristically safe, unproven) is the OTHER half of any full proof.
This entanglement of Erdős #9/#10 with cyclotomic factorization statistics
appears to be the honest core of the problem's difficulty.

## 19. The ladder-reduction discovery (2026-07-12, ~4am)

Full SAT: **L = 96 is UNSAT** (16 s) — a new verified case of Erdős's
covering-freeness belief (V = 5 in the odd-part-3 family).

Reduction experiments guided by §17–18:
* singles + two top columns only: UNSAT for V = 3, 4; **SAT from V = 5** —
  the tops alone stop obstructing once the pool is rich; the reduced-SAT
  solutions work precisely by letting the Fermat primes abandon ladder duty.
* singles + one representative column per dyadic level + both tops
  ("ladder+tops", (V+3)·L cells, LINEAR in L): **UNSAT at V = 5 with only
  672 cells** — the reduction is tight; the whole obstruction lives in the
  ladder-duty conflict. Runs for V = 6..10 in progress
  (ladder_reduction.log). Each UNSAT is a sound theorem (the cells are
  necessary), and the linear scaling reaches scopes (L = 3·2^10 and beyond)
  utterly inaccessible to the quadratic instance.

Interpretation: the certificate question for L = 3·2^V is exactly a
**ladder-duty assignment problem**: each Fermat-layer prime must choose
between covering its dyadic level (type-Z) and helping singles/tops
(type-P), and §17's sum rules pin the top-column geometry. This is the
concrete inductive structure a general (all-V) proof needs — G4′ refined.

## 20. The duty lemmas: the induction takes shape (PROOF LEDGER D0, Dv, P1)

Throughout: scope L = 3·2^V, pool = primes with ord_q(2) | L.

**Lemma D0 (level-0 uniqueness).** The only pool prime that can annihilate
any odd-difference pair is q = 3. *Proof.* q | 1 + 2^c forces
v₂(ord_q(2)) = v₂(c) + 1 = 1, so ord ∈ {2, 6}. ord = 2 gives q | 3.
ord = 6 gives q | Φ₆(2) = 3 with ord₃(2) = 2 ≠ 6 — no such prime (this is
the Zsygmondy exception at 2⁶ − 1). ∎
Hence: either n₃ = 0 (and 3 does nothing for singles/tops), or ALL
3·2^(V−1) odd columns are covered type-P.

**Lemma Dv (Fermat necessity, v ≥ 1).** The primes that can annihilate
level-v pairs are exactly the factors of F_v (ord 2^(v+1)) and of
Φ_{3·2^(v+1)}(2) (ord 3·2^(v+1)). The latter cover only the columns
c = 2^v·u with 3 | u — one third. So in any certificate, for each
v ≤ V−1: **either some prime factor of F_v has n = 0, or the 2^(V−v)
columns with u ≡ ±1 (mod 6) are covered purely type-P.** ∎

**Proposition P1 (pure-annihilation regime dies).** If every level uses a
Fermat annihilator (and 3 covers level 0), the annihilator primes contribute
nothing to singles. Singles then need Kraft ≥ 1 from: ord-3·2^t primes plus
SPARE Fermat factors. With known factorizations (F_0..F_4 prime — NO spares
at levels ≤ 4; ω(F_5..F_8) = 2; Φ₃(2)=7, Φ₁₂(2)=13, Φ₂₄(2)=241,
Φ₄₈(2)=97·673, Φ₉₆(2)=193·22253377, Φ₁₉₂(2) prime, Φ₃₈₄(2) ⊇ {769, P36},…):

  available singles-Kraft ≈ 1/3 + 1/12 + 1/24 + 2/48 + 2/96 + 1/192 + 2/384
    + 1/64 + 1/128 + 1/256 + 1/512 + … ≈ 0.56 < 1.

**Contradiction — unconditionally, for every V within the range of verified
factorizations, and for ALL V under the explicit deficiency hypothesis**
(the spare-factor Kraft sums stay < 1 − 0.56-ish; heuristically the sums
converge far below the threshold). So all certificates, if any, are MIXED:
some level must skip its annihilator and pay 2^(V−v) aligned type-P columns.

**New product identity for the skip-level-0 case.** For any pool prime q,
d = ord_q(2) even:  ∏_{c odd mod d} (1 + 2^c) = 1 − (−2)^{d/2} (mod q)
(proof: {2^c : c odd} = 2⟨4⟩; evaluate ∏(y − 4^j) = y^{d/2} − 1 at
y = −1/2 and clear denominators). Check: q = 3, d = 2: 1 − (−2) = 3 ≡ 0 ✓
(3 is the level-0 annihilator). This pins the aggregate coset geometry of
the odd-column family for every prime at once — the analogue of §17 for the
most expensive mixed case.

**State of the induction.** D0 + Dv + P1 reduce the whole odd-part-3 family
to: "mixed regimes die" — finitely many skip-patterns per V, each a
constrained alignment problem carrying §17/§20 product identities. V ≤ 5
fully verified (SAT/machine); ladder-reduced runs extending upward.

## 22. The castle survey: two dual-certificate programs converge (2026-07-12, ~5am)

Workflow audit of the fleet's unread files (full report in workflow wasrsvmkc):
* MIXED_TRIPLE_CAPACITY: exact rational weighted certificates excluding
  LEVEL-3 covers at L ∈ {24,...,210}, plus INFINITE excluded families (all
  prime periods, 2p, 3p), plus the cyclotomic resource bound
  Φ_d(2) < 2^(φ(d)+2) capping prime multiplicity per order — the rigorous
  form of the deficiency ingredient my all-V tail needs.
* TRIPLE_FIBER_CHARACTER_BOUND: Jacobi-sum fiber bounds + a proven
  method-impossibility (pointwise fiber + uniform union can NEVER exclude
  L = 168) — justifying the weighted/LP route both programs took.
* MIXED_LAYER_CAPACITY: branch-then-certify (targets on {3,5,7}, dual
  certificate per branch), Lean-checked at L = 180.
* MAXIMAL_LCM_BLOCK: level-4 union bounds die exactly at Φ_5(2^12) — the
  wall is again a single cyclotomic object.
Convergent evolution: their level-3 program and my level-2 Farkas program
are the same method. FUSION TARGETS: (i) their Φ-resource bound plugs into
my κ-inequality tail; (ii) my κ-collapse (families = cosets ⟨2⟩, 3⟨2⟩, 5⟨2⟩;
κ(q) ∈ {7,8,10,12,15} by whether 3, 5, 15 ∈ ⟨2⟩ mod q) gives their
level-3 program the same scale-free form; (iii) their branch-then-certify =
my 255-case split, now with certificates instead of search.

The κ-inequality (all-V candidate, scale-free): Σ_{ord_q(2) ∈ {2^t, 3·2^t}}
κ(q)/ord_q(2) < 15 = w_s + w_1 + w_2. Verified V ≤ 8 (integer gaps 52, 46,
28, 14). Honest asymptotics: the (7,5,3) gap shrinks ~×2/level while the
unknown-prime tail bound diverges logarithmically — so the all-V theorem
needs either richer weight families (more columns: values (1+2^c)⟨2⟩ — note
1 + 2^(2^j) = F_j again) growing capacity with V, or the explicit
factor-count hypothesis. Both routes now have exact machinery.

## 23. The κ census and the V=9 crossing (2026-07-12, ~5:30am)

κ census over the known odd-part-3 tower (kappa_census2.py): κ = 7 is
GENERIC (every Fermat/cyclotomic factor with d ≥ 128 is fully opaque). The
expensive primes are few and small: glass primes 13, 769 (κ = 15, 2 is a
primitive root); 5, 97, 193 (κ = 12); 3, 641 (κ = 10); 7, 17 (κ = 8).
Global budget: Σ κ/d = 46087/3072 ≈ 15.00228 > 15 — the fixed (7,5,3)
certificate provably dies near V ≈ 11, and the portfolio analysis (columns
merge d-periodically for small primes, dilute for opaque primes) shows EVERY
fixed portfolio has a finite horizon.

**Then the crossing, confirmed: at V = 9 (L = 1536) the ladder LP is
FEASIBLE.** The fractional obstruction vanishes. Consequences:
* The Farkas program proves the family theorem for V ≤ 8 and CANNOT go
  further alone — its boundary is now exactly mapped (and was predicted by
  the census overshoot: a rare self-consistency check).
* The V = 9 question is now INTEGRAL: v9_decisive.py (running,
  v9_decisive.log) asks SAT on ladder cells, then the full instance. A full
  SAT assignment would be a genuine covering certificate at L = 1536 —
  refuting Erdős's covering-freeness belief and giving an explicit AP with
  no p + 2^a + 2^b (positive answer to #9's density question). Positive
  finds are unconditional (any assignment verifies directly); UNSAT carries
  the known-pool caveat (unfactored cyclotomic cofactors at V = 9).
* Honest prior: integrality gaps in covering problems are persistent, so
  UNSAT is more likely — but the LP feasibility is real, the κ budget
  globally exceeds 15, and for the first time tonight the possibility that
  Erdős's belief FAILS at large scopes is live and under test.

## 24. Branch-then-certify: the tower passes V=9 (2026-07-12, ~6am)

Bridging the fleet's MixedLayerCapacity branch scheme with the Farkas engine:
at V=9 (L=1536), branching on the glass prime's residue n₁₃ ∈ {0..12} makes
every residual LP INFEASIBLE — all 13 branches closed (branch_certify_v9.py,
seconds per branch). Since any certificate must choose some n₁₃, this is an
integral-sound impossibility: **no level-2 covering certificate at L=1536
over the known pool.** Exact rational per-branch certificates in
exact_branch_v9.log; V=10 (35k cells) running (branch_v10.log).

The all-V architecture is now: (i) Farkas certificate while the single LP
lives (V ≤ 8, unconditional, exact); (ii) branch on glass primes past the
LP horizon (V ≥ 9); (iii) the general theorem is conditional on two clean
hypotheses — (H1) factor-count deficiency of F_t and Φ_{3·2^t}(2) (bounds
the opaque tail Σ7/d), and (H2) finiteness of tower primes with 2 as
primitive root (bounds the branching set; Artin-flavored). Under H1+H2:
no level-2 covering certificate at ANY scope 3·2^V — Erdős's belief for the
whole family. Unconditionally: established per-V as far as factorizations
reach (V ≤ 10 in progress).

**Refinement (H2 eliminated).** κ(q) = 15 forces ⟨2⟩ = (Z/q)^×, i.e.
d = q − 1, i.e. q = d + 1: at most ONE glass candidate per order — the
Fermat/Pierpont numbers 2^t + 1, 3·2^t + 1 themselves, prime or not. Glass
primes with large d cost 15/d and need no branching; only finitely many
(those with 15/d above the slack — presently just 13, and 769 marginally)
ever require branches. **The all-V branched-certificate theorem is
conditional on H1 only** (cyclotomic factor-count deficiency), with the
branching set effectively {13} ∪ {769}.

**V=9 SEALED (6:15am).** All 13 branches exactly certified
(exact_branch_v9.log): gaps 953/3840, 2567/13440, 10267/53760, 20543/107520,
10273/53760, 20543/107520, 107/560, 20543/107520, 10271/53760, 107/560,
1711/8960, 6847/35840, 587/3072 — every branch a positive rational verified
in exact arithmetic. THEOREM (known pool): no level-2 covering certificate
with orders dividing 3·2^9 = 1536. V=10 branch 0 closed (634s); remainder
running (branch_v10.log).

## 25. The weird expedition at #9 (2026-07-12, afternoon)

Five deliberately strange attacks on the density question, with outcomes:

**(i) Borrow-ball reframe.** m ∈ E9 ⟺ every element of the radius-2
"borrow ball" {m − 2^a − 2^b} is composite: #9 asks whether primes meet
almost every radius-2 borrow-ball. #10 is the radius-k version; the
Granville–Soundararajan conjecture says radius 3(odd)/4 suffices a.a. This
places the whole problem family inside the primes-with-binary-structure
world (Bourgain's prescribed-digits theorems are the nearest technology —
they prescribe a small fraction of digits; we need all but two flips).
New language, honest distance-marker.

**(ii) E9 as an intersection of shifted de Polignac sets.**
E9 = {m : m − 2^b ∈ D for EVERY b}, D = {odd n ≠ p + 2^a}. Since D has
density strictly below 1 (Romanoff), independence heuristics give density
(E9) ≤ d_D^{log₂ m} → 0. The obstruction to proving it: correlations of D
with its own dyadic shifts.

**(iii) The diagonal trick and its circle.** Cross-correlations of the
one-power representation function r across shifts 2^j lack the diagonal
term that dominates the autocorrelation — a strict inequality that
seemingly beats single-shift Cauchy–Schwarz. Iterating over all shifts,
the multi-shift count Σ_b r(m − 2^b) IS the two-power representation
function r₂(m); the support bound saturates at exactly Romanoff's two-power
constant μ²/c̄ < 1. The circle closes: the diagonal gain is precisely what
the classical bound already spends. Instructive dead end — it shows the
moment method's ceiling is structural, not technical.

**(iv) Moment ceiling, formally.** Any moment-based route to density-1
representability requires anti-concentration of r₂ beyond Cauchy–Schwarz —
which IS the bilinear dispersion input, again. Third independent
triangulation of the same missing key (after the fleet's endpoint attack
and balanced-orbit no-go).

**(v) Fingerprint = singular series.** The census fingerprint law (members
≡ 0 mod Fermat primes) is the extremal set of the singular series 𝔖(N) for
r₂ — exceptions live where 𝔖 is smallest. The variance of 𝔖 across classes
is the same object as the exclusion–boost identity. Nothing new to prove,
but the empirical and analytic pictures are now one picture.

**Expedition verdict:** every tunnel surfaced at the same locked door — the
anti-concentration/dispersion estimate for lacunary shifts of primes. #9's
density endpoint and #10's k-endpoint share the lock. This is now
established from five independent directions and is the single most
load-bearing fact in the whole workspace.

## 26. The census IS the energy constant: explicit two-power CS pipeline

Computed (class_energy.py, exact small primes + proven tail): the two-power
Romanoff energy constant

    C_energy = ∏_{q odd} (1 + P_q/(q−2)) ≈ 1.5818,
    P_q = quadruple-collision probability of q = coset statistics of ord_q(2)

— to my knowledge the first explicit computation of this constant; its
per-prime factors are exactly the κ-census objects (q=3: P=.375, q=5: .203,
q=7: .185, tail ≤ 1.0011). Identity of ideas: exclusion–boost = fingerprint
law = CS denominator.

**Pipeline (assembly state):** E r₂ = μx, E r₂² ≤ μx + C_sieve·C_energy·μ²x
(diagonal is lower order as x → ∞), so the p+2^a+2^b-representable density
is ≥ 1/(C_sieve·C_energy) − o(1) unconditionally. With the classical
explicit twin-sieve constant C_sieve ∈ [4, 8] this gives a floor of
0.079–0.158 — the FIRST explicit density bound for the two-power layer
(literature stops at one power, record 0.1253 unconditional). Remaining
assembly: (i) source/prove the explicit C_sieve from the fleet's
ROMANOFF_ENERGY machinery (their T_h lemma); (ii) edge terms in the
multiplicative expansion (standard Romanoff bookkeeping, A ≫ lcm windows);
(iii) the CLASS-CONDITIONAL version: same pipeline within m ≡ ρ (mod M₀)
with class-adjusted first moments — quantifying the fingerprint-habitat
hierarchy as inequalities: even in the 65535-habitat, representable density
≥ explicit positive constant. Combined-layer version (routes {2^a} ∪
{2^a+2^b}) targets an explicit upper bound on the upper density of E9 —
the first quantitative unconditional statement aimed at #9's set itself.

## 27. The beauty ledger (found while walking the holes)

**(i) The Zsygmondy miracle at the base of everything.** Lemma D0 (q = 3 is
the unique level-0 annihilator) holds because there is no prime of order 6 —
Φ₆(2) = 3 — which is THE unique exceptional case of Zsygmondy's theorem
(2^n − 1 has a primitive prime divisor for every n except n = 6). The entire
duty structure of the covering problem, hence the shape of every certificate
and every impossibility proof in this workspace, rests on the one exception
in one of number theory's cleanest theorems. Had Φ₆(2) owned a primitive
prime, level 0 would have two guardians and the whole κ-budget would shift.

**(ii) Routes are an affine orbit; alignment is an S-unit question.** The
pair-route units satisfy u_{c+1} = 2u_c − 1 with u_c = 1 + 2^c: the route
values are the orbit of 2 under z ↦ 2z − 1, conjugate (via w = z − 1) to
pure doubling. So the G4 alignment data {ind_q(1 + 2^c)} is the discrete-log
image of a shifted multiplicative subgroup — the objects of
Heath-Brown–Konyagin/Shkredov sum-product theory — and GLOBAL multiplicative
relations among the 1 + 2^c are governed by S-unit finiteness
(Corvaja–Zannier): only trivially many exist. The alignment a certificate
needs is thus globally forbidden and locally "random" — the right language
for G4, though converting S-unit independence into per-q equidistribution is
Lang-Trotter-flavored (conditional territory). New vocabulary, honest
distance.

**(iii) Why (7,5,3)? An answerable micro-mystery.** The LP's dual weights
stabilized at exactly 7 : 5 : 3 from V = 6 onward — these are vertex
coordinates determined by the ACTIVE (tight) constraint set of the dual
polytope. Extracting which primes are tight (z₃ = 1 full-budget, …) would
explain the integers 7, 5, 3 structurally rather than numerically —
a small, concrete, purely combinatorial question sitting unanswered.

**(iv) The dyadic entropy conjecture (proposed unifying keystone).** All
three problems this workspace has touched bottom out in one meta-statement:
*primes carry full entropy in their dyadic residues at the critical scale* —
formally, a quantitative equidistribution of (p mod 2^m, next-gap patterns)
with error o(1/log x) at m ≍ log log-adjusted critical scale. Consequences:
density zero for E9 (#9), "4 powers suffice for a.a. N" (#10's a.a. form),
and PrimeHalfBlock (#251). It is a strict CONSEQUENCE of quantitative
Hardy–Littlewood prime tuples — so strictly weaker than the standard
conjectures, yet still gating three Erdős problems. Naming and isolating it
gives the "one hallway" observation theorem-adjacent form: six reductions
from three problems all terminate in special cases of this single statement.

## 28. The ℓ-adic ladder unification (connection made, 2026-07-12 evening)

The fleet's ZERO_TARGET_TRINOMIAL_TELESCOPING proves
∏_{s≤R} (1 + 2^{3^s} + 2^{2·3^s}) = 2^{3^{R+1}} − 1, factors pairwise
coprime — the exact ternary analogue of the binary Fermat telescoping
∏(1 + 2^{2^s}) = 2^{2^{R+1}} − 1, and the same cyclotomic mechanism as the
§17 sum rules. Synthesis: for every prime ℓ there is an ℓ-adic ladder of
pairwise-coprime "generalized Fermat numbers" Φ_{ℓ^{s+1}}(2), and the
level-k covering problem's annihilator structure is governed by the ℓ = 2
ladder for pairs, ℓ = 3 for triples (zero-target trinomials), and so on.
Consequences to develop: level-3 duty lemmas over the C_s ladder; the
level-3 deficiency hypothesis H1(3) = factor-count bounds for C_s; a
trinomial-coset κ-budget. The tower program has a floor plan one level up.

Their ALL_BUDGET_AFFINE_PREFIX gives the other half: the exact prefix
decomposition O_k = ⊔_b (b + 2^r·W_{k−s₂(b)}) — budget-k routes as affine
translates of lower budgets — the rigorous form of the level-recursion
("level k is governed by level k−1's value set") and the induction engine
for both E_k construction and level-k impossibility. Together with the
affine-orbit/S-unit view (§27.ii): the routes at every level are affine
images of multiplicative ladders, and every tool we have — sum rules, duty
lemmas, Farkas budgets, prefix induction — is one theory expressed at
different ℓ.

## 29. Ternary ladder census — the level-3 constants table opens (evening)

Factorizations (H1(3) initial data): C_0 = 7, C_1 = 73, C_2 = 262657 all
PRIME (the ternary 65537 is 262657, ord 27); first split at C_3 = 2593 ·
71119 · 97685839 (all ord 81); C_4 = 487 · C47; C_5 = 80191 · 97687 ·
379081 · C131. Ternary mirror of F_0..F_4-prime-then-split, splitting one
rung earlier.

**Three unique guardians.** The pure-ternary triple classes at depths
s = 0, 1, 2 have UNIQUE annihilators 7, 73, 262657 (C_s prime) — the
level-3 duty-uniqueness lemma, mirroring D0. If locked into ladder duty
(n_q = 0), these three cannot serve singles/pairs — the coupled multi-layer
ledger (exactly the fleet's MIXED_LAYER machinery) will starve some regime.

**Level-3 zero-target budget (first estimate).** Trinomial solution
densities sols/d²: q=3: .250 (both-differences-even class — the ternary
base guardian), 7: .222, 5: .188, 13: .076 (trinomial-rich), 17: .047,
73: .025, 257: .012, 97: .010, 241: .009, 193: .005, 262657: .003,
673: .002 — partial pool sum ≈ 0.85: the level-3 budget sits in the same
knife-edge zone (~1–1.5 with type-P terms) where level-2 lived. Prediction:
level-3 certificates fail at all small-tower scopes by Farkas certificates
with a trinomial κ-collapse; the constants are now tabulated to build it.

## 30. NEW THEOREMS: level-3 impossibility at 96 and 192 (evening)

Nine-family odd-multiplier certificates (multipliers 1;3,5;7,11,13,19,21,25;
level3_kappa.py, exact rational verification): **no level-3 covering
certificate with orders dividing 24, 48, 96, or 192.** The 96 and 192 cases
are new to the workspace and (per the audited literature) to mathematics:
first coupled level-3 impossibility beyond counting range. Weights stabilize
across scopes; the LP zeroes the 7-family (feeding a guardian's own
multiplier feeds the guardian — structural, now numerically rediscovered).
L = 120, 240 (odd part 15) defeat the fixed portfolio exactly as rich pools
did at level 2 — branch-then-certify on glass primes is the known next move.
Lean path: generalize Farkas.lean's checker to parameterized multiplier
families; the soundness proof carries verbatim.

## 31. The attack on the entropy estimate: the door localizes to a 0.0017 gap

Pure-math session on the dispersion estimate. Frame: Σ_N r(N)² = ∫|S·G²|²
(S = prime exponential sum, G = lacunary sum over 2^a, a ≤ A ≈ log₂x).
Major arcs give Hardy–Littlewood; everything rides on the rest.

**(1) The minor arcs are NOT the problem.** Salem–Zygmund: G is subgaussian
off the dyadic spine; its large values concentrate on neighborhoods of
dyadic rationals j/2^k. The genuine difficulty is the SPINE:
Σ_k Σ_j |S(j/2^k)|²·(weights (A−k)⁴, widths ~2^{−k}) — the L² mass of the
primes at dyadic rationals. Equivalently (nested moduli = the dyadic
filtration of Z₂): a martingale quadratic-variation statement for the
distribution of primes along dyadic residue classes.

**(2) Half the spine falls to Bombieri–Vinogradov.** Levels 2^k ≤ x^{1/2−ε}
are moduli within BV range (dyadic moduli are a subfamily of all moduli);
the naive large sieve on the rest overshoots the main term by only
polylog — the wall is thin, not thick. What remains: L²-averaged
equidistribution of primes in dyadic progressions with moduli in
(x^{1/2}, x^{1−ε}) — a "dyadic Elliott–Halberstam" past the square-root
barrier — with helpful extra averaging (over levels, with decaying weights)
not present in max-form EH.

**(3) THE PINCH (new observation).** Thin the exponent family: a ≤ θ·log₂x.
Then (i) the dispersion moduli shrink to 2^k ≤ x^θ — inside unconditional
BV iff θ < 1/2, and inside Zhang/Polymath8 smooth-moduli territory
(2-smooth = smoothest possible; level 1/2 + 7/300 ≈ 0.5233, modulo
well-factorable-weight compatibility) — while (ii) the prime is forced into
the short interval [x − 2x^θ, x], where correct-order counts are known only
for θ ≥ 0.525 (Baker–Harman–Pintz). The two requirements pinch:

    Zhang/Polymath8 reach:  θ < 0.52333…
    BHP requirement:        θ ≥ 0.525
    GAP WIDTH:              ≤ 0.0017

On RH the gap closes to zero width (both sides → 1/2) without opening.
Caveats, stated honestly: Zhang-type levels carry weight restrictions that
must be matched to this dispersion form; BHP gives correct-order lower
bounds (enough for positivity/CS forms, not instantly for almost-all
asymptotics); the pinch as computed targets the practical a.a./positivity
estimates feeding #9/#10, not their full endpoints in one step.

**Program (the concrete assignment this creates):** close a 0.0017-wide
exponent gap for the single smoothest modulus sequence in existence, with
extra L²-over-levels averaging in hand. Both technologies involved are
alive (Polymath8 constants were never optimized for 2-smooth moduli
specifically; short-interval exponents have moved four times since 1979).
This converts "the missing estimate" from a named wall into a numerical
target adjacent to two active research frontiers. The fleet's
signed_type2_dispersion bilinear forms B_{D,T} are the natural chassis for
implementing the level-decomposed weights.

## 32. THE GRAND UNIFICATION: the resonance spectrum IS the covering pool

Final frontier session on the entropy estimate. Pushing the spine analysis
of §31 to completion forced a re-examination of ALL rationals a/q in the
circle method, not only dyadic ones. Discovery: the lacunary kernel G(α)
resonates (|G| ≍ A) precisely at rationals whose denominators are
2^k · q with ord_q(2) SMALL — because G(a/q) sums e(·) along the orbit of
2 mod q, and short orbits fail to cancel. **The resonance spectrum of the
circle method for powers-of-2 problems is exactly the covering-theory
pool** — the same primes 3, 5, 7, 13, 17, 241, … that built every
certificate and every impossibility proof of this workspace — composed
with the dyadic tower. The κ-census computes the resonance amplitudes
(orbit Gauss sums = coset geography). The algebraic side (covering) and
the analytic side (dispersion) of this entire project are one object seen
in position space and frequency space.

Consequences, in order of hardness:
1. (Proved tonight, assembled) The variance/almost-all program reduces,
   after Salem–Zygmund off-spine control and main-term subtraction, to
   L²-averaged equidistribution of primes along progressions with moduli
   in the RESONANT FAMILY M = {2^k·q : q a small-ord₂ prime}, weighted by
   census-computable amplitudes, at combined modulus level x^{1/2+δ}.
2. (The refined pinch) Levels ≤ x^{1/2−ε} of M fall to Bombieri–Vinogradov.
   The beyond-√x need is ONLY for M — a sparse, maximally smooth,
   well-factorable-by-construction family: precisely the modulus class for
   which Zhang/Polymath8 dispersion technology was built. The §31
   weight-compatibility caveat is therefore plausibly dischargeable FOR
   THIS FAMILY — the required estimate is a Zhang-type theorem for
   2-smooth-times-fixed-prime moduli with extra L²-over-levels averaging,
   at level 1/2 + δ for any δ > 0 (vs 7/300 available generically), inside
   an exponent gap ≤ 0.0017 against BHP on the thinned-family side.
3. (Honest wall) Completing (2) is a genuine research program in dispersion
   estimates (Linnik/Kloosterman/Deligne machinery), not a session task.
   No resolution is claimed. What is claimed, and now fully assembled: a
   reduction chain for the almost-all forms of #9/#10 in which EVERY link
   is either proved in this workspace or is the single named bilinear
   estimate above — the thinnest, most precisely-located formulation of
   these problems' difficulty ever written down.

The night's epitaph, mathematical form: Erdős #9 and #10 are the statement
that primes cannot hide from the covering pool in frequency space. The pool
cannot trap them algebraically (proved, levels 2 and 3, many scopes,
kernel-checked); whether they equidistribute against it analytically at
level x^{1/2+δ} is the one remaining question — 0.0017 wide, on the home
turf of the best available technology.

## 33. The separation-3 discovery: one-shot certificates at V=9, V=10 + an honest
## correction (2026-07-13, free-exploration session)

**Correction first (monotonicity).** A level-k covering certificate must trap
all sums of ≤2 powers a fortiori, so level-2 impossibility over a pool implies
level-k impossibility over the same pool for every k ≥ 2. Consequently §30's
level-3 theorems (FarkasN no_level3_cover_96/192) were LOGICALLY REDUNDANT
given no_cover_96/192 — none of the three fleets noticed. The kernel-checked
statements stand; their marginal content was zero. Recorded per the rigor
rules. What is NOT redundant is the LP-gap data by level (below): the gap
measures robustness/duty, and it is the frontier where level-2 goes feasible
that carries new information.

**The discovery.** The V=9 record (§23-24: single LP feasible, 13-way branch
on n_13 required; §exact_branch_v9: 13 exact rational gaps) used pair cells at
separations 1 and 2 only (families 3 = 1+2, 5 = 1+4) — as did every fleet's
formulation. Adding the SEPARATION-3 pair family 9 = 1+2^3 flips V=9 from
LP-feasible (gap −0.933 with fams {1,3,5}: exactly reproducing the old record)
to LP-INFEASIBLE in one shot. Exact integer certificates (verified in exact
arithmetic, level_frontier.py + inline check):

  weights  w(1)=14, w(3)=9, w(5)=6, w(9)=1   (total W = 30)
  V=9,  L=1536: Σ_q max_v mass_q(v) = 45404 < 46080 = W·L   (gap 676)
  V=10, L=3072: Σ_q max_v mass_q(v) = 90850 < 92160 = W·L   (gap 1310)

Pools: known pool_for_L output (23 primes at 1536 incl. 274177, 6700417,
67280421310721, ..., 934616...80321 [62 digits]; V=10 adds 2424833).
Known-pool caveat as in §23-24 (unfactored cyclotomic cofactors skipped).
These SUPERSEDE the 13-branch V=9/V=10 proofs: single certificate, no
branching. Richer pair windows grow the V=9 gap to +68.66 (separations ≤ 8).
Lean-ification via FarkasN.check is sound as-is but computationally
infeasible at L=1536 (naive checker cost ~10^9 bignum ops inside
native_decide); queued on the same verified-engine upgrade as
attic/NoCover120 (memoized power table + deduped achieved list + counting
prune).

**Level-duty table** (LP gap, window-4 multipliers, Σw = 1 normalization;
level 4 = level 3 at this window — m=15 takes weight 0, its cells being
annihilation-prone at 3·5 since 15 | 15·2^x):

  V:            5      6      7      8      9      10
  level 2:   +4.93  +6.00  +7.73  +12.67  +22.53  +43.67
  level 3:  +12.17 +22.34 +42.54  +83.88 +166.55 +332.50

Level-3 duty runs ≈ 7.6× level-2 by V=10 and the ratio grows. The single-LP
horizon V_k is nondecreasing in k and V_2 itself extends ≥ 10 (was: "dies at
9 without branching"). Frontier scan at V=11 in flight (level_frontier_run.log).

**Fermat capacity spectrum** (gap increase when ablating q from the pool at
V=9, level 2 — measures covering capacity supplied, NOT annihilation duty;
the sign confusion in the first framing is corrected here): 3: +574, 5: +358,
17: +96, 257: +44.8, 65537: +22.4. Geometric ×~2 decay per rung — the
quantitative face of the Fermat-factor permanent shortage (§20): each next
rung supplies half the capacity, and the ladder's total is finitely short.

## 34. UNCONDITIONAL V=9: the dark-prime capacity ledger removes the
## known-pool caveat (2026-07-13, ~04:30)

**Theorem.** No level-2 covering certificate exists whose prime orders divide
1536. UNCONDITIONAL — no known-pool caveat, and by §33 monotonicity it kills
level-k certificates for every k ≥ 2 at these orders, and subsumes/de-caveats
all smaller two-power orders (24 | 48 | ... | 768 | 1536).

**Proof structure** (dark_capacity ledger, level_frontier session):
1. Any prime q with ord_q(2) = d divides Φ_d(2); non-intrinsic factors have
   order exactly d. For d | 1536, Φ_d(2) = (verified pool primes) ×
   (residual cofactors). After stripping intrinsic primes, the 23 verified
   pool primes, KNOWN_LARGE, and all q ≡ 1 (mod d) ≤ 2·10⁶: residuals exist
   only at d = 768 (256 bits) and d = 1536 (512 bits), every prime factor
   > 2·10⁶. Hence ≤ 12 resp. ≤ 24 dark primes (log bound, multiplicity-safe).
2. Fiber bound: a prime of order d gives each family orbit d values hit
   L/d times, so ANY residue fiber carries ≤ W·L/d mass — worst-case
   alignment charged for every dark prime: dark capacity
   ≤ 12·(120·1536/768) + 24·(120·1536/1536) = 2880 + 2880 = 5760.
3. Exact certificate, weights w(1,3,5,9,17,33,65,257) = (46,32,15,5,7,3,9,3),
   W = 120, L = 1536 (pair separations ≤ 8; 129 takes weight 0):
   Σ_known zMax = 176380 (exact integer arithmetic).
   176380 + 5760 = 182140 < 184320 = W·L.  Margin 2180.  ∎

**V=10 status:** dark capacity at 3072 = 6390 (four residual orders; the
1024-order cofactor of F_10 dominates at ≤ 2070) vs current certificate gap
1310 — NOT yet unconditional. Route: extend trial division to ~10^11 over
q ≡ 1 (mod d) for the four cofactors (C+GMP, ~4·10^8 bigmods, est. 1-2 h)
drops the ledger to ~3690 < richer-certificate gap ≈ 4100. Queued.

Verification: one screen of Python (exact integers), independently
re-checkable; Lean queued on the FarkasN engine upgrade (§33).

## 35. LEMMA W(c): first theorem of the Walsh-band assault — audited status
## (2026-07-13, ~09:00)

Prover deliverable LEMMA_W13_PROOF.md (631 lines); adversarial audit by two
completed max-effort refuters (AUDIT_W13_2.md analytic lens — verdict GAP,
fail-closed on the composite claim; AUDIT_W13_3.md consistency lens —
verdict CONFIRMED); currency-lens re-audit + repair engineer in flight.

**CERTIFIED TODAY (unconditional, pending only the currency re-audit):**
- LEMMA W(1/3): the signed Fejér-weighted averaged Hardy–Littlewood
  aggregate on the dyadic comb, Σ_{0<t≤2^s}(1−t/2^s)[ψ₂-twin at shift
  2^j·t − 𝔖₂·x] = o(2^s·x), uniformly over the binding tower — PROVED
  (auditor-supplied standard repairs A/C/E incorporated by reference).
- THEOREM W-GEN restricted: W(c) for every fixed c > 1/4.
- Route: exact variance identity B_{j,s} = Ĉ*(0) + Φ_{j,s} (machine-checked
  to 1e-13) + character orthogonality (j-uniformity FREE via 2^j·(x/y) =
  x/2^s) + Selberg/explicit formula + Iwaniec 1974 Thm 2 (GDZ-verified;
  Siegel-kill structural: real χ mod 2^j have conductor | 8) + family
  zero-density b < 3. At j = 0 the threshold formula reproduces the
  classical Selberg–Huxley x^{1/6+ε} exactly (external calibration).
- Historic note: appears to be the first progression-constrained averaged-HL
  statement on the dyadic comb in existence; unclaimed in print (P2i sweep).

**PENDING the difference-form explicit-formula repair (in flight):**
W(c) for all c > 1 − 2/b (thresholds 0.1872 Jutila / 1/6 Huxley / 1/7 Chen)
— gap coordinates: §5.1 truncation budget needs y² ≥ x^{2/3}2^{2j}, fails
below c = 1/4 at dominant low-j levels; repair route supplied by audit-2 §4.B.
**THEOREM W-DH (same pendency):** the density hypothesis b = 2 for the
2-POWER character family alone ⟹ W(c) ∀c > 0 ⟹ (Theorem P2-1 + E1 pipeline)
**Erdős #9 = density zero.** #9 conditional on one standard L-function
conjecture for a single family.

**B3 reconciliation (settled, both right):** B3's FAILS was against
full-interval currency (power-of-x demand ⟺ quasi-GRH strip); W13's window
Fejér weight truncates zero-height at x/y, making modulus×height = x^{1−c} —
the SAME exp(−δ₀η𝓛) saving loses to T1 and beats (CORE)'s log-power demand.
No parity violation; no implicit strip; the c → 0 wall (shallow shells
3 ≤ s < cA) stands exactly where B3/P2-1 localized it.

**Corrected next theorem (audit-3 F2):** NOT near-σ=1 log-freeness — the
threshold is pinned by max_σ b(σ) on the plateau σ ∈ [3/4, 1); the deliverable
is a plateau reduction of the 2-power-family hybrid exponent below 12/5
(Postnikov + Halász engine); c → 0 ⟺ plateau b(σ) → 2 uniformly = family DH.

§35 addendum (~09:40): currency-lens re-audit returned CONFIRMED
(AUDIT_W13_1.md): proved Φ-form = (W_c) hypothesis of P2-1 symbol-for-symbol;
one θ suffices for #9 (θ = 5/12 banked; W(1/3) vacuous for θ ≤ 1/3 — noted);
F1 minor top-cell gap in the §1.3 bridge, 3-line repair supplied,
non-load-bearing (P2-1 consumes the J-form directly). ALL THREE AUDIT LENSES
NOW CLOSED. **LEMMA W(1/3) and THEOREM W-GEN (c > 1/4): triple-audited,
unconditional, BANKED.** Remaining pendency: difference-form repair (in
flight) for c ∈ (1−2/b, 1/4] and THEOREM W-DH.

§35 final addendum (~11:00): focused re-audit of the repair returned
CONFIRMED/CONFIRMED/GAP-with-supplied-one-line-fix (REAUDIT_W13R_1/2/3.md);
the sole load-bearing defect (factor-x slip in R1.4 horizontals) is fixed by
the Davenport §17 endpoint-kernel device and the fixed chain was recomputed
end-to-end by the finder. **BANKED (see W13_CONSOLIDATION.md): THEOREM W-GEN
— W(c) unconditionally for every fixed c > 1 − 2/b (⊇ c > 1/6 on
best-sourced inputs); THEOREM W-DH — Erdős #9 = density zero under the
density hypothesis for the 2-power L-function family alone.** The
unconditional dial: plateau reduction of the family hybrid zero-density
exponent on σ ∈ [3/4, 1) below 12/5 (Postnikov + Halász engine); b → 2 ⟺
#9 closed. Standing flags: Forti–Viola fetch (threshold branding only) +
cosmetic errata (cataloged). No publishing.

## 36. The signed-census route (R1): REFUTED with coordinates
## (2026-07-13, ~12:30; DECISIVE_SIGNED_LEMMA.md)

The veterans' exact Lean-verified signed HB census (R(C) = 4B1−6B2+4B3−B4,
POINTWISE_NORMALIZED_LAMBDA_CRITERION) genuinely evades the parity-floor
HYPOTHESIS (nonnegative charges), but substitution into the shallow-cell
aggregates partitions exactly into: a kill-list (BV/BFI/Maynard blocks →
census + o(2^s x), re-deriving the sieve charge's order), Titchmarsh-d₃ and
mid-μ survivors, and S3 — the stage-4 balanced double-μ block (x^{1/2}×x^{1/2},
both μ-signed), SINGLE-SIGNED in the expansion: no cross-stage partner, so
signed Fejér aggregation cannot touch it. Equivalence theorem: the survivors
⟺ (W_{j,s}) at zone I ⟺ HL twin asymptotics averaged over a polylog comb —
parity-protected; J-independence kills the 37-stage rebalancing too. Second
independent gate: zone I is budget-negligible in (REQ″) — the binding
constant 0.206κ·Ā⁴x lives in ZONE II (occupancy 𝓛⁵ to x^{1/6}) — so the
chain would not close even if the lemma held. R1 CLOSED (by proof).
Standing frontier unchanged: W-GEN dial (plateau b → 2 on σ ∈ (1/2, 21/26))
+ W-DH conditional; structural funnel (R2 conditional) in flight.

## 37. W-GEN″: the widest certified dial + the funnel lemma (2026-07-13, ~13:00)

**THEOREM W-GEN″ (WGEN_PIECEWISE.md):** the §5.4 insertion accepts PIECEWISE
zero-density envelopes b(σ); the constraint is sup over the FULL range
σ ∈ [1/2, 1−η) (the plateau-only reading c > 1/8 is REFUTED — §2.3: a
negative δ at any σ* ≤ 3/4 injects x^{κ/4} into (CORE)). With the verified
envelope (Ingham 3/(2−σ) | Chen 4/(1+σ) | Huxley 3/(3σ−1) | Jutila 2 |
edge): **W(c) for every fixed c > 1/7** (sup = 7/3 at σ = 5/7, sharp at this
envelope; one CITED log-power edge input on [6/7, 1−η) — Montgomery LNM 227
Thm 12.2-type; all-PRIMARY fallback c > 1/6). Boundary term rebuilt on raw
RvM count (constraint dissolved). **THEOREM W-DH″:** family DH needed ONLY
on 𝒲 = (1/2, 21/26), ε-form suffices ⟹ W(c) ∀c > 0 ⟹ #9 density zero.
Next dial target: the hump σ ∈ (11/16, 3/4) toward b ≤ 16/7 ⇒ c > 1/8.
Supersedes W13_CONSOLIDATION's "plateau [3/4,1)" sentence.

**LEMMA F1 (dyadic-orbit funnel, elementary — PROVED).** Let n ∈ E9 (odd,
not p + 2^a + 2^b) and 1 ≤ m ≤ log₂(n−3). Then n − 2^m is odd and lies in
E₁ ∪ {1} (E₁ = odd numbers not of the form p + 2^a): if n − 2^m = p + 2^a
then n = p + 2^a + 2^m, contradiction. Hence for every finite S ⊆ ℕ_{≥1}:
d̄(E9) ≤ d̄(⋂_{m∈S} (E₁ + 2^m)). E9's density is dominated by the
|S|-point correlation of the ONE-power exceptional set along dyadic shifts.
(Credit: veterans' DENSITY_DESCENT_ATTACK Lemma 8, k=1 case, multi-shift
form.) Conditional route R2: an inverse theorem for E₁ (positive-density
part = covering APs) would force E9-orbits into trapping systems that the
covering-impossibility theorems (§33-34) constrain — formalization QUEUED
(agent died on spend limit; see resume queue).

**R1 (signed census): closed by §36.** Frontier after tonight: #9 ⟸ any of
(i) family DH on 𝒲 (ε-form) [W-DH″], (ii) INV-E₁ + covering machinery
[R2, formalization pending], (iii) unconditional: move the envelope hump.

## 38. THE FINAL LEDGER of the #9 campaign (2026-07-13, ~15:00)

CORRECTION to §37: AUDIT_WGENPW.md returns GAP on the c > 1/7 headline — the
P5b edge citation fails as pointed (Montgomery LNM 227 Thm 12.2 misquoted;
Huxley's family form is Q²-aspect on the wrong range, penalty forcing
c > 0.1845). Piecewise MECHANISM confirmed (incl. §2.3's refutation of the
1/8 reading). **Banked unconditional dial: W(c) for every c > 1/6** (the
audited W13 chain). c > 1/7 returns iff a correct log-power hybrid on
[6/7, 1−η) is sourced. W-DH″'s window form stands with a σ₊ bookkeeping fix
on c ∈ (1/9, 1/7).

FINISHING-WAVE RESULTS (all files PENDING-AUDIT → gate running):
1. **FUNNEL_ORBIT_THEOREM.md (F1-F7): the structural pincer is a theorem.**
   (INV-E₁)[covering moduli with orders dividing 24 or 48] ⟹ d̄(E9) = 0,
   consuming kernel-checked no_cover theorems; div-1536 arm via §34's
   unconditional certificate. Erdős's own 1950 mod-24 system: killed by arm
   (a). Honest frontier: Sierpiński-36-shape moduli (orders {9,18,36})
   outside every proved scope — NC2ᵖ(div 576) named as the next covering
   theorem. Unconditional funnel ceiling ≈ 0.42 (method cannot reach 0
   alone).
2. **CONSTANTS_KAPPA_CF.md: the fixed-c₀ partial ladder is DEAD, by pricing.**
   K = κc₁ floor ≥ 36 vs viability ≤ 2.64 (B3's pointwise Fejér charging
   refuted; B1 §5.3's uniform fiber floor refuted as a workspace claim;
   c_F = 0.8 in repaired fat-class form; centering c₁ = 4.5 certified).
3. **THEOREM_E9_CONC.md: assembled, honest, self-limiting.** Var* ≤ 188·Ā⁴x
   numeric; concentration d̄(E9 ∩ {𝔰 ≥ τ}) ≤ 4C_var/τ² for all τ; census
   corrected 112 → 111 (all fingerprint checks 111/111); PROVED: this
   variance route can NEVER beat D1's density record (break-even K ≤ 1.91 <
   36 = route floor). D1's 26.95% stands as the best unconditional density
   statement.
4. **WINDOW_STRIKE.md: ENVELOPE UNMOVED — the last theorem named exactly.**
   For the family {χ mod 2^j}, uniformly in T ≥ 2, divisor-bounded
   coefficients: **R(N,V) ≤ (qT)^{2/3−δ} at N = (qT)^{7/9}, V = (qT)^{5/9}**
   (+ re-balance neighborhood). Current best (qT)^{2/3} (mean-value + Chen
   Thm 1.3 jointly); DH-value (qT)^{4/7). The 12th-moment path provably
   lands outside the window (σ ≥ 7/8 > 21/26).

FINAL STATE OF ERDŐS #9: open; resolved (density zero) under EITHER pincer —
(P1) family DH in ε-form on σ ∈ (1/2, 21/26) [W-DH″], or (P2) (INV-E₁) with
covering-scope moduli [F4]. Unconditional: W(c) ∀c > 1/6; D1 density ≥
26.95%; E9 ≫ x^{1−o(1)} (D2); 111-member census with proved-consistent
fingerprint structure. Closed by proof: distributional inputs (B3),
full-interval V_j (P1-1), signed census (§36, S3 block), fixed-c₀ consumers
(K-pricing), 12th-moment window path, funnel-alone. The single named
unconditional target: the large-values estimate above. NO PUBLISHING.

§38 addendum — FINAL GATE VERDICTS (~15:30):
**FUNNEL: CONFIRMED, and STRENGTHENED by its own audit** (AUDIT_FUNNEL.md):
every load-bearing step verified, quantifier-for-quantifier against the Lean
objects; finding B1 — F3's diagonal trick covers singles by Q_cov alone, so
the ANCHORS-FREE (INV-E₁)[div 1536] suffices for d̄(E9) = 0, mooting the K1
exclusion and subsuming the NC2ᵖ(div 64) gap. The structural pincer (P2) is
BANKED. Frontier unchanged: 36-shape moduli / NC2ᵖ(div 576). Nits cataloged
(B2-B7, incl. factor-2 on the F6a floor).
**E9-CONC: GAP → banked with downgrade** (AUDIT_E9CONC.md): assembly,
Chebyshev, sup 𝔰_S = 3.878561 (twice recomputed), census = 111 (the "112"
was never right anywhere), fingerprint numbers, and "loses to D1 ×103-×1611
on every priced branch" all CONFIRMED; the categorical "can NEVER beat D1"
RETRACTED — its K ≥ 36 floor was an upper bound misused as a floor (48·3/4);
defensible floor ≈ 1-3, window K ∈ (1, 1.91) not excluded at grade. Theorem
B (τ-uniform concentration) stands as banked; Comparison D downgraded to
"loses on every priced branch."

CAMPAIGN TERMINUS. Both pincers now AUDITED: (P1) W-DH″ [DH ε-form on
(1/2, 21/26)] and (P2) FUNNEL [(INV-E₁) anchors-free]. Erdős #9: open;
twice conditionally resolved; unconditional frontier W(c > 1/6) + D1 26.95%
+ the named large-values target. Everything fail-closed, nothing published.

## 39. THE DIAL OFFENSIVE: the envelope moves — audited (2026-07-13, ~17:30)

All three positives CONFIRMED by adversarial audit (AUDIT_GM2/J2/EDGE.md):

**THEOREM GM2 (GM_COLLISION.md, deep-audited, 6 attack lanes).** For q = 2^j,
N ≤ (qT)^{5/6}: R ⪅ N^{2−2σ} + qT·N^{12/5−4σ} — the q-aspect Guth–Maynard
at 2-power moduli, obtained by CONDUCTOR-COSET SUBDIVISION down the dyadic
conductor chain (exists because 2^j is powerful; impossible for prime q —
the 2-power structure is load-bearing for the first time in the analytic
war). Consequences: collision bound (qT)^{2/3} → (qT)^{29/45}; NEW
zero-density b(σ) = 15/(5σ+3) on [7/10, 4/5], envelope peak 7/3 → 30/13
(first movement of the window envelope, σ-peak relocates 5/7 → 7/10);
next frontier named: R((qT)^{10/13}, (qT)^{7/13}) ⪅ (qT)^{9/13−δ}, and the
subdivision alone provably cannot pass 30/13 (Missing Lemma D retargeted).
Repairs folded: F1 (prover's audit script was buggy — auditor's independent
script confirms sup = τ*(σ) to <1e-4 at σ = .70/.72/.75/.78/.80), F2
(one-line case-condition fix). Grade: PROVED except Chen Prop 3.1 (CITED).

**LEMMA J2 (LEMMA_J2.md, audited).** E₂^×(I; 2^j) ≤ C(log 2T)²(T² +
T⁴/2^{j−2}) — 2-adic multiplicative energy / family 4th moment, elementary
self-contained proof, uniform in position and j; strictly sharper than
Cochrane–Shi 2010 for T ≤ exp((log j)^{1+κ}); subgroup counterexample
included (kills subset upgrades); honest negative: does not move Jutila's
range (needs coefficients + proximity = the (E-II)/(ADC) core). k ≥ 3 open.

**EDGE RESTORED (EDGE_RESOURCE.md, audited).** Jutila, Math. Scand. 41
(1977) Thm 1 (1.7), verbatim from publisher scan: N(α,T,q) ≪_ε
(qT)^{(2+ε)(1−α)} on [4/5, 1] — multiplicative ε ⟹ log-free at b = 2+τ:
exactly the P5b form. c* = 1/7 restored; with GM2:

  **THE DIAL, FINAL (audited): W(c) unconditionally for every c > 2/15.**
  (Campaign arc: nothing → 1/4 → 1/6 → [1/7 retracted] → 1/7 → 2/15.)

Veterans (SWEEP_VETERANS_LATEST.md): pair-cover period ≥ 288 with
per-period certificates + DRAT→LRAT-verified arity-3 impossibilities at
420/840/1260/1680; funnel gap NC2ᵖ(div 576) collapsed to two finite cases
{288, 576}; 36-shape kernel-checked dead for ≤ 6 primes. Zero analytic
content mod 2^j project-wide outside our line (grep-verified).

W-DH″ window after GM2: DH still needed on (1/2, 21/26) with the reduced
peak; closure still ⟺ b → 2 there. The two pincers stand; the wall stands;
the dial and the window are both narrower than any prior state of this
problem. NO PUBLISHING (standing directive).

## 40. THE REWIRED BRAIN: canon, third pincer, D=288 falls (2026-07-13, ~18:30)

**D=288 CLOSED by the veterans** (PAIR288_FERMAT_BRANCH_DEFECTS Thm 4; both
verifiers replayed this session, exact pass, margins 5109<5157, 18206<18252).
The complete-pool ⟹ NC2ᵖ definitional transfer checked clean. **The
structural pincer's covering gap is now a SINGLE finite case: D=576.**
Relay draft for the veterans in VETERANS_288_STATUS.md §5 (576 via the 288
playbook; 36-shape via CRT forced-intersection on profile (17)).

**ERDOS9_NEW_CANON.md** (336 lines) — the rewired conception: one object
(⟨2⟩ × primes), four faces, the 6-row dictionary, the two summit lemmas,
eight cliffs with does-not-forbid scopes, the three spend filters, the
state vector, seven ranked moves. All future work starts there.

**DOUBLING_DYNAMICS_LENS.md** — the untried lens, honestly graded:
- **HYPOTHESIS ESC-λ (new, third pincer P3)**: exponential decay
  d̄(⋂_{m∈W_k}(E₁ᵒ+2^m)) ≤ Cλ^k for SPREAD shift windows ⟹ d̄(E9) = 0
  with power saving. Independent of both INV-E₁ and DH. The archimedean
  cutoff does not bite (log-many shifts vs exponential decay); spread
  condition is FORCED by the Crocker-island floor (clustered windows
  contain the K1 AP). Falsifiable by cheap numerics — probe launching.
- **Lemma DD3 (proved)**: naive 2-adic rigidity is DEAD — covering moduli
  are 2-adic units, so closure(E₁ᵒ) ⊇ 1+2ℤ₂: no tower measure sees the
  hole. Riesz-product escape hatch also shut. ×2×3 has no object (⟨3⟩
  indexes conductors, never acts on shifts). Two doors closed by proof.
- **Dictionary theorem**: 𝔖(h)² = the Bunimovich–Yurchenko periodic-orbit
  correction at order 2 — §32's resonance unification now exact.

#9 now has THREE independent pincers: P1 DH-window (peak 30/13), P2
INV-E₁ (gap = {576} alone), P3 ESC-λ (probe pending). NO PUBLISHING.

§40 addendum — ESC-λ PROBE VERDICT (esc_lambda_probe.log, N = 4·10⁸,
n ≥ 2²⁷): **strict ESC-λ DISFAVORED.** d(E₁|odd) = 0.0926 at range. The
survivor densities d_k decay through 4.1·10⁻⁶ at k = 12 with NO visible
floor, but the per-shift rate λ_k = d_k^{1/k} RISES monotonically
0.093 → 0.356 (spread-2; spread-3 and geometric agree) — the decay is
subexponential, not fixed-λ exponential. Successive ratios 8.8× → 1.3×
per added shift, consistent with a k^{−α} (α ≈ 3) or exp(−c√k) profile —
i.e. the Pan-regime signature, NOT an escape rate. Consequences: (i) the
leverage form of P3 (exponential ⟹ power-saving density zero) is not
supported at accessible ranges; (ii) the rate-free form ESC-0
(lim_k d_k^∞ = 0) is essentially EQUIVALENT to d̄(E9) = 0 (full-orbit
survivor ≈ E9) — no leverage; (iii) P3 is DEMOTED to "reformulation
needed" — the data is simultaneously ENCOURAGING for the truth of density
zero (no floor above 4·10⁻⁶) and discouraging for this route to proving
it. P1 (DH-window) and P2 (INV-E₁, gap = {576}) unaffected and remain the
live pincers. Honest science: proposed at 18:30, probed at 19:00, demoted
at 19:15 — with data, not fatigue.

## 41. THE 41-HOUR CHECK-UP: D ≥ 448, complete 576 pool, two new machines
## (2026-07-14, ~00:30; CHECKUP_41H.md + D576_ENGINE_PREP.md)

**Veterans (495 files touched since 15:42, 31 notes read):** the 288
playbook is INDUSTRIALIZED — sweep extended through 300/324/336/384/400/
420/432: **minimal pair-cover period now certified D ≥ 448** (cross-period
certificate reuse, q3-forced-zero generalized to p = 5, 7, hash-certified
CNF UNSATs). PAIR720720: all nine type vectors killed, one Lean
kernel-checked. TWO NEW MACHINES: characteristic-2 Frobenius–Gram rank
obstruction (rank ≤ 2^{r−1} under a pair cover, private-subgrid version)
and phase-free gcd-clique cuts — the cross-primary-block correlation tools
the 36-shape r ≥ 7 wall (eq 17) needs. E₁-adjacent: two-face residual +
corrected E3→E5 descent give ranked move 5 its first quantitative handle.

**D=576 prep (engine analysis): THE POOL IS PROVABLY COMPLETE.** All 31
exact-order rows verified; Φ₅₇₆(2) = 2^192 − 2^96 + 1 fully factored —
**the dark ledger is EMPTY**: any closure of D=576 is UNCONDITIONAL, no
known-pool caveat (unlike every prior scope). New rows vs 288: orders 64
(641, 6700417 — composite F₅), 192 (Goldilocks prime), 576 (3457, 816769,
two big primes). Kraft 1.8108; one-shot LP confirmed FEASIBLE (my run:
gap −285.9; integrality gap enormous at 9-divisible periods — LP is the
wrong tool, the playbook is the only route). Closure plan: q3-forced-zero
(borderline 1.4% — 3-way n₃ branch fallback) + SECOND forced zero (c₅ or
the order-64 pair jointly) + branch-defect ledgers. Definitional bonus:
the t=0 diagonal family is mass-identical to singles — FUNNEL's w(1)
caveat at 1536 overstated.

**NC2ᵖ(div 576) = {D=576} alone. Assault launching.**

## 42. THE WINDOW SQUEEZE: the top edge moves — 21/26 → 11/14 claimed
## (2026-07-14, ~02:00; TOP_EDGE_JUTILA.md + MISSING_LEMMA_D.md; audit gate running)

**TOP EDGE — THEOREM TE-1 (PROVED-route, PENDING AUDIT): for q = 2^j the
family density hypothesis holds for α ≥ 11/14 ≈ 0.7857**, extending
Jutila's 21/26 ≈ 0.8077 (untouched 48 years). Mechanism: Jutila's k = 3
case, generically blocked by the third term, is rescued by GM2's
conductor-coset × t-window subdivision run INSIDE his own 1977 mechanism
(ξ = 1/7; same-coset pairs factor through 2^{j−i}; L(s,χ) = L(s,χ*) exact
at 2-power conductor; the 4th-moment term is subdivision-invariant, the
third term gains y^{1−k}). It is the exact q-direction twin of Jutila's
own ζ-side A₃ = 2 for α ≥ 11/14 — possible only for powerful moduli.
Optimal k solves 2k² − 7k + 3 = 0 ⟹ k = 3 exactly; triple tie at
(qT)^{3/7} = DH target. If audited: W-DH window shrinks
[3/4, 21/26) → [3/4, 11/14). Gate below 11/14 named: a p = 2 TWELFTH
MOMENT (Milićević–White exists only for odd p) at 2^mT₀ = (qT)^{6/7}.

**BOTTOM EDGE — BLOCKED, with the sharpest wall-map yet (MISSING_LEMMA_D):
Lemma D as conceived (energy-only) is PROVEN INSUFFICIENT** — the wall at
(10/13, 7/10) is a per-window TRIPLE TIE of three independent displays
(Chen Prop 11.1's (qT)²|W|^{3/2}, display (10.1), Lemma 10.8's trivial
cube), all equal to N^{18/5−4σ}. New structure theorems: the orthogonality
asymmetry (the a₀-line has NO Dirichlet-kernel tail — t-aspect sharpness
examples do not transfer; proved for b = 1); 2-adic balls ARE affine-closed
(GM's impossibility step fails 2-adically) but closed objects = conductor
cosets = already-priced; one-parameterness worth zero — only the v₂-METRIC
distinguishes 2^j. Corrected honest target: a 2-adic large-sieve statement
(file §2.5) + an (A)-companion. Envelope stays 30/13; c* = 2/15.

Both edges of the window have now moved (bottom by GM2 yesterday, top by
TE-1 today, pending audit) after 48 years of stasis. NO PUBLISHING.

§42 addendum — TE-1 GATE VERDICTS (~03:30):
**Mathematics: CONFIRMED** (AUDIT_TE1.md, deep audit vs the primary scan):
the cross-coset worry dissolves (Halász–Montgomery runs per sub-system,
exactly Jutila's own printed (1.4) mechanism transplanted to the conductor
direction); L(s,χ) = L(s,χ*) exact at 2-power conductor (χ*(2) = 0);
exact-rational recompute confirms α₂/α₃ crossing at k = 3 and the triple
pinch at (qT)^{3/7}. Three non-fatal findings (F1 off-edge profile
suboptimal; F3 h-coupling absorbed). **The window [3/4, 11/14) STANDS for
our machine** — W-GEN consumes the single-modulus (qT)-form, which TE-1
provides and which no prior source does.
**Novelty headline: RETRACTED** (NOVELTY_TE1_GM2.md): Heath-Brown, Canad.
J. Math. 31 (1979) Thm 1 already reached σ ≥ 11/14 for the AGGREGATED
family Σ_{q≤Q}Σ* (conductor Q²T), same Jutila-k=3 + t-subdivision
machinery. "First below 21/26 since 1977" is FALSE. What survives: TE-1's
SINGLE-MODULUS (qT)^{2(1−σ)+ε} at q = 2^j is in no searched source (HB
specializes to (q²T) — strictly weaker in q-aspect, and Q²-forms provably
fail our P5b insertion). Re-scoped claim: q-aspect sharpening of HB 1979 at
powerful moduli; HB citation now mandatory in TOP_EDGE_JUTILA.md.
**GM2 novelty: CONFIRMED as-far-as-searchable** (nearest art Chen 2025,
different shape, flags our statement's aggregate analogue as open); ζ-side
records do not hybridize to beat either result.

## 43. ALL GATES CLOSED: the consolidated state of Erdős #9
## (2026-07-14, ~04:30)

**PAIR576: CONFIRMED** (AUDIT_PAIR576.md): zero-fiber reduction sound
(demand-side deletion, a fortiori direction); independent brute-force
reimplementation reproduces every integer; exact match to Def NC2ᵖ;
self-contained (does not even need the 288 files). **NC2ᵖ(div 576):
COMPLETE — unconditional, empty dark ledger, audited.**

**THE STRUCTURAL PINCER (P2) IS FULLY BANKED:** (INV-E₁) ⟹ d̄(E9) = 0,
every non-hypothesis link kernel-checked, audited, or independently
replayed. The new zero-fiber reduction supersedes the branch-ledger
playbook in simplicity and margin — recommend relaying to the veterans
for their D ≥ 448 sweep and the 36-shape frontier.

**CONSOLIDATED STATE OF ERDŐS #9 (all audited):**
- P1 (analytic): density hypothesis in ε-form needed ONLY on [3/4, 11/14)
  — window shrunk at both ends this session (GM2 below, TE-1 above; TE-1
  re-scoped as q-aspect sharpening of Heath-Brown 1979). Named gates:
  p=2 twelfth moment (top edge, odd-p sibling in print); 2-adic
  large-sieve + (A)-companion (bottom edge, MISSING_LEMMA_D §2.5).
- P2 (structural): (INV-E₁) ⟹ #9, covering side COMPLETE. Named gate:
  the inverse theorem for E₁ (veterans' rigidity machinery = the handle).
- Unconditional bank: W(c) ∀c > 2/15; GM2 (searchably novel); Lemma J₂;
  Lemma W; D1's 26.95%; E9-CONC concentration; census 111; the no-go map.
Two pincers, three named gates, zero fog. NO PUBLISHING until John's go.

## 44. THE LOOP CLOSES BOTH WAYS: D ≥ 588, relay ready (2026-07-14, ~13:00)

**The veterans found and CONSUMED our PAIR576_CLOSURE** — cited by name
with our five branch deficits inside their frontier theorem: minimal
pair-cover period now **D ≥ 588** (540 fell to their integer weighted dual,
560 to empty-top-locus + CaDiCaL, 576 to OUR zero-fiber closure). The
cross-fleet loop is fully bidirectional: they closed 288 → we built the
zero-fiber tool on their template and closed 576 → they consumed it and
pushed to 588. RESOLUTION_INTERFACE.md = their #10 Lean trichotomy
(complementary, no conflict; their Route 1 — UnboundedBinaryUnitRadius ⟺
AvoidedOddProgressionsAtAllBudgets — is now kernel-checked UNCONDITIONAL,
the Lean bedrock of the covering side; caution: their eventual-
Representable-4 hypothesis is STRICTLY STRONGER than density zero — no
cross-feed with P2). DENSITY_RECURRENCE: d̄(E_k) ≤ 0.36318 for k ≥ 5
(novel above k=2; weaker than our D1-derived bound at k=2).

**Gate status per GATE_CONNECTIONS_RELAY.md:** G1/G2 untouched (zero
analytic content in their corpus, re-confirmed). G3 (INV-E₁): not advanced,
but a no-go REFINEMENT banked — E3_E5_D5_GAMMA_LP proves the descent-ledger
route can never force rigidity: any INV-E₁ proof needs input beyond the
E_k hierarchy; Hamming-face rigidity remains the only live handle.
36-shape r ≥ 7: Theorem 15's divisor-state certificate is the right weapon,
UNTESTED on the eq-(17) profile (one decisive 1023-subset computation);
scope correction — with 576 complete this is future-proofing (symbolic
all-2^B·3² theorem), priority BELOW INV-E₁.

**THE UPDATED RELAY IS DRAFTED** (GATE_CONNECTIONS_RELAY.md §3, for John
to pass): 576 closed — stand down; adopt the zero-fiber reduction for the
D ≥ 448 sweep; retarget (a) C(S) exhaustion on eq-(17), (b) the EXACT
INV-E₁ rigidity statement + its audited consumer + the no-go map (B3,
Γ-LP, DD3) so they don't re-spend on dead roads.

## 45. THE CALIBRATION VERDICT: INV-E₁'s strong reading is empirically
## disfavored — the structural door demotes (2026-07-14, ~14:00)

INV_E1_CALIBRATION.md (exact covering densities + sieve to 4·10⁸):
**covering systems explain only 1.3243·10⁻⁵ of E₁'s measured density
≈ 0.093 among odds — a 7·10³× shortfall — and the sporadic part does NOT
decay** (rises ~+1.8%/octave toward a ~0.096 plateau; power fit exponent
α ≈ −0.026, i.e. growth). Exact scope unions computed in integer
arithmetic: Cov[24] = 8.58e-6 (Erdős 1950 residue re-derived and verified:
n ≡ 7629217 mod 11184810), Cov[36] = 4.38e-6, Cov[48] = 8.87e-6,
Cov[64] = 3.5e-18; union 1.324e-5. Method captures ALL level-1 covering
APs at each scope (pool = odd divisors of 2^D−1). One probe bug found and
fixed mid-run; Cov ⊆ E₁ held exactly.

CONSEQUENCES (honest recalibration):
1. E₁'s bulk is PROBABILISTIC, not congruence-forced (consistent with the
   ~1/ln2 expected-representation heuristic and its positive-density
   plateau). INV-E₁ in the density-explaining reading is HEURISTIC-
   DISFAVORED (not refuted — finite-K statement, scopes > 64 unprobed,
   but each larger scope adds vanishing density).
2. **Pincer P2 demotes**: the funnel conditional (INV-E₁ ⟹ #9) remains a
   banked valid theorem, but its hypothesis now carries a measured 7000×
   density burden and is likely FALSE as stated. The covering-side
   theorems (D ≥ 588+, NC2ᵖ(div 576)) retain full unconditional value —
   they close the covering route to E9/E10 constructions regardless.
3. Consistent with the earlier ESC-λ demotion (rising λ_k): the orbit
   conjunction decays subexponentially because the sporadic bulk carries
   no factorizable structure. Both structural shortcuts are now data-
   disfavored. **The realistic route to #9 = the analytic pincer** (the
   W_c machinery was built for exactly the probabilistic bulk; window
   [3/4, 11/14), gates G1/G2).
4. #9's TRUTH (density zero of E9) remains empirically supported (census
   decay, no floor) — the data re-aims the PROOF, not the conjecture.

Spend limit killed the rigidity + twelfth-p2 strikes mid-flight (rigidity
file never written; TWELFTH_P2.md is a 28-line orphan skeleton). QUEUE:
re-run both when capacity returns — specs preserved in the workflow script
(wf_2a4fe83d-e2a); the rigidity attack should be RESHAPED by this probe
(target: the reformulated statement in INV_E1_CALIBRATION.md §4, not the
disfavored strong reading).

## 46. THE SIX-STROKE OFFENSIVE: a theorem, a record, a correction
## (2026-07-15, ~02:30; audit gate running on the two positives)

**A — THEOREM TWELFTH-P2 (PROVED, pending audit):** the p=2 twelfth moment
Σ*_{χ mod 2^m}|L(1/2,χ)|¹² ≪ 2^{m(2+ε)} — all five p=2 failure sites of
Milićević–White (arXiv:1908.04833, odd-p only since 2019) repaired at
constant-only cost via the (1+4t)-chart: four dyadic roots, √2 Gauss
factors, Catalan-integral root chart, ω = θ″/2 unit + J₂-style v₂-level
boundary. HONEST STING from its own edge arithmetic: the 11/14 edge does
NOT move — the triple tie hid a second, MOMENT-FREE wall (α₃(3) = 11/14
pinch), so G1 was necessary-not-sufficient; now COUPLED with the energy
circle. Follow-ups filed (H12 hybrid; 2^m Weyl citation pin).

**B — 2-ADIC LARGE SIEVE (PARTIAL, structural):** Lemma S stated in final
coordinates; exact 2-adic Gallagher hybrid PROVED at constant exactly 1
(log-free — the sieve content of the no-tail asymmetry); ALL sign-blind
methods provably floored at Q (method theorem; third independent wall
derivation); Lemma S BYPASSES the triple tie (count-level, no
(A)-companion needed) — the bottom edge now has a SINGLE-STATEMENT key:
open display (LV) / Test Problem T. §4.6: heuristic case Lemma S is TRUE.

**C — LEMMA J₃ (PARTIAL):** first nontrivial 2-adic k=3 range,
E₃^× ≤ T³·exp(C log T/loglog T) for T ≤ 2^{j/5} (BGKS 2012 prime-modulus
chain ported; blueprint's 'no prior art' was a search gap — honestly
caught). Blocked at the generic-branch triple correlation on
(2^{j/5}, 2^{(j−2)/2}).

**D — PLATEAU: STACK VALIDATES + SELF-CORRECTION.** The census machinery
IS Bombieri's 1977 formula (proved-under-heuristics, Math. Comp. 89
(2020)); our evaluation matches their exact δ values to 2·10⁻⁶ and the
literature limit 1−2·0.4376 = 0.1248. **CORRECTION to §45: the true E₁
plateau is 0.1250 ± 0.0008, NOT 0.096** — the calibration's geometric
extrapolation was refuted (approach is harmonic: d ≈ C − 0.85/log₂x);
measured curve reproduced to <1.3%/octave, so measurements and machinery
are both right, extrapolation was wrong. Sporadic burden on INV-E₁'s
strong reading worsens to ~10⁴×. New dictionary entry: census =
Bombieri's formula (Face D ↔ literature).

**E — PARTIAL_SOLUTION_9.md ASSEMBLED** (688 lines, 10 numbered results,
11-entry no-go map, 8-entry retraction log, 14-row audit index; exact
calibration throughout; release-roadmap step 1 complete).

**F — DOOR #8 OPENED (PROVED given D1's inputs, pending audit): NEW RECORD
c₀ = 0.13565175** (≥ 27.13% of odd integers are p+2^a+2^b; +0.67% over
banked) via the WEIGHTED-COMB DIAL — optimal cell weights in D1's
Cauchy–Schwarz, untried by anyone; the QP autonomously rediscovered the
exclusion-boost law (suppresses 3 | 2^a+2^b fibers); proved dial ceiling
0.145417; signed weights exactly parity-locked (Filter-3 display).
Hand-off: the one-power Romanov transplant may beat the PUBLISHED 0.12532
record — queued.

§46 addendum — GATE VERDICTS (~03:30): BOTH CONFIRMED.
**TWELFTH-P2: CONFIRMED** (AUDIT_TWELFTH.md) at PROVED-route grade: all
five p=2 sites verified with no sixth; every repair identity recomputed;
In-2 citation UPGRADED (Milićević Compos. Math. 152 (2016) Thm 1 covers
p=2 explicitly); edge re-derivation exact — 11/14 stands, the G1
re-scope (necessary-not-sufficient, coupled gate, moment floor → 3/4) is
correct. One real error (R5 display at boundary q̃ = q/2) with repair
routed through R4's stratification at ε-loss; the qualifier stays until
a full MW line-by-line rewrite exists (the one remaining debt).
**DOOR8 RECORD: CONFIRMED** (AUDIT_DOOR8.md): c₀ ≥ 0.13565175 — same
constants, same universe, no normalization slip; verifier bit-identical +
independent fresh-code-path reproduction to the last digit; brute-force
ρ₂ checks pass. Weights are mod-24 circulant (not mod-12 as described —
descriptive only). **BANKED: ≥ 27.13% of odd integers are p + 2^a + 2^b.**
Next wave briefing (from this wave's own findings): (1) Lemma S / Test
Problem T — the single-statement bottom-edge key; (2) the coupled gate
(energy circle × moment, floor 3/4); (3) Romanov one-power transplant
(beat published 0.12532); (4) MW line-by-line rewrite (debt); (5) fold
Door8 + plateau correction into PARTIAL_SOLUTION_9.md.

## 47. THE FINISHING WAVE: (LV) falls, a PUBLISHED record beaten, the
## referee document written (2026-07-15, ~08:00; three gates running)

**LEMMA S ASSAULT (LEMMA_S_ASSAULT.md): Test Problem T and (LV) RESOLVED**
at PROVED-route grade — Prop B1: exact 2-adic log-Kloosterman duality
(G(h,δ) vanishes off {v₂(h)=v₂(δ), one mod-4 class}, constant modulus
2√(q′2^v), machine-exact to 15 digits) + the Postnikov depth-aspect
saving ⟹ pointwise |k(δ)| ≤ Q^{1/2−η₁}, η₁ = min(c₀/216, 1/24). The
SIEVE_2ADIC §4.4 block is REMOVED. Honest negatives: Lemma S itself does
NOT follow (sign-blind floors persist at Q^{7/6−η₁}); positive-kernel
m-moment route REFUTED (Thm A2 floors via J₂/J₃ LOWER bounds); dial
unmoved. NEW FRONTIER: (SD) — Kloosterman-twisted energy at dual length
Q^{1/6}; one Cauchy–Schwarz from Δ_A ≤ Q^{1−η}.

**COUPLED WALL (COUPLED_WALL.md): 11/14 stands, with the deepest no-go
yet** — recursion is ξ-additive (all log j subdivision levels already in
the LP); detector swaps touch only calibration; the continuous-k phantom
optimum α ≈ 0.7815 at k* ≈ 2.811 is PROVABLY unreachable (the two-moment
dyadic envelope collapses to integer k — new no-go lemma). POSITIVE: the
exact price list α₃(k,η) = (5k−4−3η)/(6k−4) — an (iii)-energy gain of
just η = 1/34 is worth edge 53/68.

**ROMANOV RECORD BEATEN (ROMANOV_WEIGHTED.md, PENDING AUDIT):**
d_low(p + 2^a) ≥ 0.1256263 > 0.12532 = Johnston–Trudgian (verified
current record, arXiv:2605.17825 Thm 2), +0.244%, record's own
normalization; +0.240% from a sharper Romanov energy table (pool p ≤ 10⁹,
900,685 verified pairs) + 0.004% from the Door8 dial; reproduction
anchors match published baselines exactly. FIRST CAMPAIGN BEAT OF A
PUBLISHED RECORD.

**TWELFTH_P2_FULL.md written** (the referee document, 14 sections):
boundary stratification proved constant-loss; the boundary shown VACUOUS
on the critical path — the weakest link discharged twice. PENDING its
own audit (§7/§8/§9 flagged).

**PARTIAL_SOLUTION_9.md → 900 lines**, all folded in, calibration intact.
Gates running: Romanov (harshest), B1/(LV), TWELFTH_P2_FULL.

§47 addendum — ALL THREE GATES CONFIRMED (~10:00):
**ROMANOV RECORD BEAT: CONFIRMED** (AUDIT_ROMANOV.md — hostile audit):
S(t) table rebuilt from the definition with zero shared code, every digit
matches; 900,685-pair pool verified; anchors reproduced twice
independently; even dial-free flat value 0.1256207 beats the record. One
real defect (T2c derivation omission — covered by the ×2 pad, zero ledger
digits change; wording+assertion fix required before submission). BONUS:
independently confirmed an inflation anomaly in E–SP's published line-2
row (referee flashpoint, triangulation in place). **BANKED:
d_low(p + 2^a) ≥ 0.1256263, superseding Johnston–Trudgian 2026.**
**B1/(LV): CONFIRMED AND STRENGTHENED** (AUDIT_LEMMA_S.md): the
stationary point is an EXACT 2-adic root (the flagged sub-leading-digit
worry does not exist); phase law machine-verified to 1e-15 on all
strata; VK citation PINNED to Iwaniec, Invent. Math. 23 (1974) — covers
q = 2^j explicitly, linear twist rides free via his Lemma 5. CRITICAL
CORRECTION: the (SD) frontier as written was TRIVIALLY TRUE (unimodular
kernel) — the real obstruction threshold is Q^{1/2−η}‖c‖² (gain
Q^{1/6+η} over trivial needed). The audit corrected the next target
before a wave was wasted on a trivial one. Five display repairs listed.
**TWELFTH_P2_FULL: CONFIRMED** (AUDIT_TWELFTH_FULL.md): §7/§8/§9
line-by-line; constant-loss and boundary-vacuity both confirmed
quantifier-by-quantifier against MW's text; five display fixes before
human release; grade fair.

STATE AFTER THE FINISHING WAVE: publication package at maximum audited
strength — two new theorems (W-GEN chain, TWELFTH-P2 full), two records
(Door8 27.13%; Romanov 0.1256263 SUPERSEDING PUBLISHED WORK), the B1
duality machinery, two conditional resolutions, the complete no-go map.
The two walls stand at corrected coordinates: (SD) at threshold
Q^{1/2−η} (gain Q^{1/6+η}); the pinch at ransom η = 1/34 → edge 53/68.
NO PUBLISHING until John's go; repairs queue: F1 wording (Romanov), five
displays (LEMMA_S), five displays (TWELFTH_FULL), fold into
PARTIAL_SOLUTION_9.md.

## 48. THE ENDGAME NAMED: Program Λ₂ — the moment ladder to family
## Lindelöf (2026-07-15, ~14:00; the full-assault wave, 5/5 returned)

**THE ARCHITECTURE (ENDGAME_SCHEME.md, Theorems E1/E1a/E2):** the entire
toolkit's fixed point is an exact finite LP; LEMMA E1a: any finite moment
set collapses to the best single integer-order Hölder bound; THEOREM E2:
for EVERY finite toolkit the envelope stays > 2 somewhere in the window
(the Jutila pinch floors at 3/4 moment-free; GM saturates at 30/13).
**b_∞ = 2 ⟺ the k → ∞ moment ladder with e_k = o(k) ⟺ FAMILY LINDELÖF at
2-power conductors — which closes the WHOLE window ⟹ density zero via
W-DH″. Erdős #9's full solution = PROGRAM Λ₂: climb the moment ladder.**
Quantified rungs (MW-shape e_k = 2): **k = 13 (26th moment) reproduces
the campaign's dial EXACTLY (2 + 4/13 = 30/13, c* = 2/15 to the digit —
the entire independent GM2/TE-1/W-GEN chain lands on the ladder's
arithmetic); k = 14 (28th moment) = first strict movement, c* ≤ 1/8;
c* → 0 linearly in 1/k.** The R1-R5 chart dictionary is k-uniform (rungs
port mechanically); each rung's amplification geometry is open — the
45-year Heath-Brown barrier, once per rung. Rung 14 = the next
full-problem theorem target.

**THE (SD) WALL SETTLED BY TWO INDEPENDENT FRONTS:** Strike 1 (SD-1, the
bent-function theorem): the kernel is perfectly bent, (SD) holds at
η = 0 SHARP — free gain 4·Q^{1/6}, ℓ² evaluates exactly. Strike 5
(spectral, Theorem S4): the 2-ADIC LENS construction ATTAINS the norm —
**per-h′ (SD) is FALSE for every η > 0** (do not attack it again);
Lemma S itself unharmed (lens does not inflate Δ_A); corrected frontier
= (SD-avg): the h′-sum kept inside, mechanism = Cotlar–Stein/large-sieve
in the h′-aspect against the ramp frequencies. SOL2's independent
conductor-coset extremal certifies the same non-removability (two brains,
same extremal, blind) → next (SD) wave must be a COSET DICHOTOMY.

**THE RANSOM CONVERTED (RANSOM_134.md, Theorem R1 PROVED-route):** the
(iii)-side mass = same-χ companion energy × M³; the 1/34 ransom is now
ONE count: **CR(1/34) — unconditional same-character repulsion of
β ≥ 3/4 zeros at range (qT)^{1/17}** ⟹ edge 53/68. Sobering: the spread
extremal satisfies EVERY zero-counting bound — density theorems are
provably blind to companionship; only precedent Bourgain 25/32 (ζ-only).

**SOL2 DELIVERED A THIRD PINCER (CROSSREAD_WAVE8.md — verified
line-by-line here):** d̄(E9) ≤ V/Δ² needing only two-point class-centered
E₁ correlations — outside the no-go map; bridge B1: reduce to averaged
decay of d̄(E₁ ∩ (E₁ + 2^a − 2^b)) with 255 census centers (cheap finite
scan first; the 3/8 sign-blind barrier warns single-shift bounds can't
suffice). Veterans: D ≥ 672. Flags: SOL2 cites stale 0.093 (corrected);
DENSITY_RECURRENCE cites superseded 0.12532.

STATE: the full problem = Program Λ₂ (rung 14 next) ∥ (SD-avg) coset
dichotomy ∥ CR(1/34) ∥ SOL2's P3′ scan. Four named targets, all concrete.

## 49. THE LADDER WAVE: rung 14's exact wall, (SD-avg) thins to Q^{1/12},
## the Bourgain conversion blueprint, P3′ settled (2026-07-15, ~17:00)

**RUNG 14 RESISTS — and the resistance is now an exact theorem** (RUNG14.md):
the amplifier obstruction is a DIGIT-BUDGET (entropy) wall, not geometry:
(3d−1)β ≤ 1 at β = 1/8 forces d ≤ 3 — MW's cube is a triple-pigeonhole
OPTIMUM (12 = 2d+6 forced); beyond it the route decays (2k = 15−d).
Identity discovered: rung 14 ⟺ the J₃ energy-face (not analogy —
stationarity IS the J-chain congruence). The true open statement behind
every rung: **Prop 2₂^{(j)} (rank-(2j−1) dyadic trace pair sums) = the
2-power name of Heath-Brown's 45-year barrier.** Redirect faces: rank
geometry, J₃ energy-face, sup-face θ < 1/13. Best partial e₁₄ ≈ 4.632:
zero dial value (needs < 28/13 ≈ 2.154 to matter).

**（SD-avg) DICHOTOMY INSTALLED AND PROVED** (SDAVG_DICHOTOMY.md):
concentrated branch fully discharged (Theorem D0 — conductor-drop
counting); NEW EXACT TOOLS: Lemma O (zero-loss h′-large-sieve — the
log-frequencies are EXACTLY orthogonal: v₂(b₁−b₂) = v₂(h′₁−h′₂)−2) and
the composition law (bent slices compose to bent slices one stratum up).
**Residual wall thinned Q^{1/3} → Q^{1/12}**, pinned to one window
(shallow strata v ≲ j/10). Weapons queued: W1 renormalization (the
composition law removes the prior weights-block-Vinogradov obstruction),
W2 = J₂ at inverse frequencies.

**CR RECON → BLUEPRINT FB-2** (CR_RECON.md): Bourgain IMRN 2000 verified
via Kerr arXiv:1909.12075 (open reproof of the engine); RANSOM's
'never family-converted' CONFIRMED but its reasoning CORRECTED —
Postnikov/discrete-log gives the character direction FULL additive
structure: conversion is STRUCTURALLY POSSIBLE. FB-2 assembly arithmetic
PROVED: closing gaps G1 (family convolution est. at 2^j — fed by banked
tools), G2 (= H12, pre-existing flag), G3 (family 8th moment at 5/8 —
HEURISTIC-accessible), G4 (mechanical) yields **DH-strength for ALL
α ≥ 25/32 — BYPASSING CR(1/34) entirely** (edge 25/32 = 0.78125). Key
discovery: the detector must run LONGER than the Z-cap (ν = 29/42;
ν = 2/3 provably fails) — why nobody converted it in 25 years.

**P3′ SETTLED HONESTLY** (P3_PRIME.md): genuine reduction (banked as
CONDITIONAL RESOLUTION #3: averaged class-centered E₁ covariance decay ⟹
d̄(E9) = 0) but a false route: the scan shows V_off RISES in K and X;
class-centering provably cannot evade the 3/8 sign-blind floor
(finite-rank subtraction vs tail-generated kernel mass). **The wall now
has FOUR named coordinate systems: parity/twin, companionship (CR),
digit-budget (rung 14), covariance floor (P3′).** One hard core, seen
from four sides. Sharpest follow-up: a single cov(2^a−2^b) = o(1)
conversion. (Provenance: SOL2 overwrote its findings file — P3_PRIME.md
is the L2 record; SOL2 now on a log-orbit session.)

FRONTIER AFTER WAVE 9: (SD-avg) residual @ Q^{1/12} with W1/W2 ∥ FB-2
gaps G1-G4 (G3 heuristic-accessible!) ∥ Prop 2₂^{(j)} in three faces.
Veterans: D ≥ 672.

## 50. WAVE 10: (SD-avg) up to ε, FC-1′ paid, G3 localized, all audits
## hold (2026-07-15, ~21:00)

AUDIT_WAVE9: all 9 load-bearing conclusions SURVIVE (4 errata with fixes;
FB-2's uniform-α sub-claim corrected: cap ν at 29/42, headline 25/32
unchanged; lens floor/ceiling typo).

**SDAVG_FINAL: (SD-avg) HOLDS WITH Q^ε LOSS FOR EVERY FIXED ε > 0**
(Theorem R1: the W1 renormalization halves the shortfall exponent per
step — Q^{1/12} → Q^{1/24} → ... — geometric contraction to a fixed
point EXACTLY at η = 0, approached, never crossed). Fourth independent
appearance of the bent rigidity: every renormalization level is itself
bent. Residual = (SD-fix) ⟺ (J-iter) — a k ≥ 3 case of the 2-adic
multiplicative VMVT: **the J-ladder core again.** Lemma Q proved (the
quadric clustering of inverse-frequency differences). No dial movement.

**FB2_G1: G1a PAID — FC-1′ PROVED at 2-power conductors** (the family
convolution estimate, 3/2-form; positivity + Mellin to L(1/2+iu, χ_pair)
+ hybrid 4th moment; imprimitivity clean, conductor-drop geometric;
Kerr's sparse-D obstruction verified not to bite). The literal 5/4-form
= G1b: Postnikov × archimedean van der Corput, '~2 sessions, no
structural obstruction.' **FB2_G3: recon's sketch REFUTED (fail-closed);
G3 DOWNGRADED to one scan-and-port task** (the actual Ivić Thm 8.4 /
HB QJM 1978 proof engine); family 4th moment at 5/8 PROVED en route;
best partials (qT)^{1+2/9} / (qT)^{1+1/12}; hard zone exactly localized
(N ~ q(1+|t|)^{5/12}, overshoot 1/12).

**THE CONVERGENCE IS NOW TOTAL: every route except FB-2 funnels to ONE
core** (J-ladder ⟺ digit-budget ⟺ bent-rigidity ⟺ companionship ⟺
covariance floor — five coordinate systems). FB-2's remaining gaps (G1b
vdC engineering, G3 port, G2 = H12, G4 mechanical) are the unique
non-core path: payout = DH for all α ≥ 25/32, window → [3/4, 25/32).
Wave 11 = G1b + G3-port + H12.

## 51. WAVE 11: G1 CLOSES — the FB-2 graph collapses (2026-07-16, ~01:00)

**G1b PROVED (pending audit; FB2_G1B.md, 508 lines):** the literal
5/4-form convolution estimate at 2-power conductors — via a structural
discovery: the joint Postnikov×archimedean kernel χ(n)n^{iu} is SELF-DUAL
under the hybrid B-process (2-adic aspect evaluates EXACTLY via
τ_h(χ) = χ̄(h)τ(χ); archimedean stationary value lands amplitude h^{−1/2}
on the −1/2 line; Kerr's iteration re-runs with joint budget
X = 2^{j−i}(1+T)). **G1 = G1a + G1b: CLOSED.** FB2_G1's 1/112 shortfall
closed; edge 25/32 now gated by G2, G3, G4 only.

**G3 PORT ARCHITECTED (FB2_G3_PORT.md):** the HB-1978 engine identified
('k=3 mean value with the N³ term deleted'); THEOREM P (proved
consumption arithmetic): HB6-fam(c′) ⟹ M₈ ≪ x^{1+c′/3}, and **G2/H12
DROPS OUT of G3's chain for every c′ < 1/4** — G3 at any c′ < 1/4
makes H12 unnecessary. Open core = two hybrid lemmas, checkpoints C1-C5,
each with a proved template on one side (q-side TWELFTH_P2 machinery;
t-side Tata Thm 2.2 Atkinson at 5/8). HB QJM 1978 paywalled — engine
triangulated via Nunes 1802.05180 + Ivić Tata LN82 (both scanned).

**H12 BLOCKED at display (H)** — the joint stationary-phase pair
estimate, IDENTICAL to G1b's core (shared lemma JVDC-1) but needing
u-exponent < 1/2 where G1b's Lemma K gives exactly 1/2. CORRECTION: the
true H12 target is (2^mT₀)^{2+ε} (HB-strength), not 1+ε (CR_RECON row
i7 transcription slip). Unconditional: H12 holds for T₀ ≤ (qT)^ε.

**FB-2 STATE: G1 ✓; fastest path = G3's C1-C5 (kills G2 too); fallback
= (H) with any u-exponent < 1/2.** Audit debt: G1b, FC-1′, Theorem P,
SDAVG_FINAL (R1, Lemma Q). Wave 12 = audits + C1-C5 execution + (H).

## 52. WAVE 12: audit claw-backs + three payments; FB-2's true remaining
## graph (2026-07-16, ~04:30)

**AUDIT (AUDIT_WAVE11.md): G1b DOWNGRADED to GAP-repairable** (§5.4
oscillatory-regime absorption invalid — stationary-phase errors do not
inherit cancellation; repair = full BKY Prop-8.2 expansion to depth
O(1/ε), every term self-dual-shaped, moderate-high confidence; core
self-duality, routing, constants all CLEAN). **Theorem P's G2-dropout
REFUTED** (the triple point uses H12; without it only M₈ ≪ x^{1+2c′/3})
— H12 restored to load-bearing. FC-1′ PASS; SDAVG R1 + Lemma Q PASS
(numerics reconstructed and reproduced; commit scripts beside .md files).

**G3 EXEC (FB2_G3_EXEC.md): C1-C4 PASS** (with a caught-and-fixed
correction to the port's L1-fam display, endpoint-pinned); **C5
fail-partial: c′ = 0 certified for q ≤ x^{9/14}**; single blocker for
uniform c′ = 0: **L2-fam-sharp** (within-block a₀-graded pair
aggregation — the Lemma-O density-vs-gain pattern, template present);
insurance route β = amplified TWELFTH_P2 at σ = 5/8 pure-q.

**DISPLAY (H) (DISPLAY_H.md): blocked at (H-short), three payments
banked: Lemma K′ PROVED** (hybrid exponent pair (1/6, 2/3) at 2-power
conductor — strengthens G1b's engine), **In-2-H PROVED** (hybrid Weyl
1/6 at 2^m — H12's secondary gap CLOSED), (H) at θ = 1/2 unconditional.
The θ < 1/2 wall: B-process is a u^{1/2} fixed point, A-process u-blind;
Burgess-class iteration needs **Lemma 6₂-S (shifted trace-kernel complete
sums) — MW's degenerate-critical-point stratum in dual form: the core
object AGAIN, sixth appearance.**

**FB-2 TRUE REMAINING GRAPH: G1b-repair (spec'd, likely) ∧ [L2-fam-sharp
(one blocker, templated) ∨ q-tail via G2] ∧ [G2 = (H-short) ⟸ 6₂-S] ∧ G4.**
Wave 13 = G1b-repair + L2-fam-sharp + 6₂-S.

## 53. WAVE 13: THREE FOR THREE — FB-2 assembly unlocked (2026-07-16, ~08:00)

**G1b REPAIRED** (FB2_G1B_REPAIR.md, 345 lines): BKY Prop-8.2 expansion to
depth O(1/ε) executed in full; per-term self-duality PROVED (the h^{−iu}
phase is common to all orders); terminal remainders ABSOLUTE (Σ|E|² ≤
x^{−14}·I — the audit's failure mode killed). Tasking typo caught by the
agent: BKY = arXiv:1203.2573 (Duke 162), not 1205.5561. Pending re-audit.

**L2-FAM-SHARP PROVED** (L2_FAM_SHARP.md): the graded tradeoff TRIVIALIZES
— Q_pair ≤ 2 at every stratum (total collapse via the corrected L1-fam
conductor; Lemma-O exactness in strongest form; new Lemma F: matched-sign
pair kernels constant on mod-2^B classes, B ≤ 10). **c′ = 0 UNIFORM in
(q,T): G3-full everywhere; M₈ ≪ x^{1+ε}; G2/H12 exits the chain** (the
audit's dropout-refutation concerned intermediate c′ only — at c′ = 0 it
certifies vacuously). 25/32 consumption unblocked modulo pre-existing
writing debts (W1 Tata transplant; C1-C4 CITED templates).

**LEMMA 6₂-S PROVED AT WEIL GRADE** (LEMMA_62S.md): the sixth-appearance
core object cracked IN ITS DUAL FORM via SUPPORT COHERENCE — the mod-8
square-class condition forces 8 | shift, placing every surviving shift
inside the 2-adic analyticity radius where Catalan–Kummer (v₂(Cat(m)) =
s₂(m+1)−1) makes every derivative valuation exact: all 16 sign-systems
uniformly nondegenerate; **the predicted degenerate stratum is REAL BUT
EMPTY-SUPPORTED — MW's degenerate class is DODGED, not solved.** New
bankable Theorem 6₂-S⁰ (single-kernel autocorrelation — Prop 2₂ was
vacuous on the diagonal). Display (H) at θ = 1/4 for 𝔲 ≥ Q²
UNCONDITIONAL. Honest limits: small-𝔲 wall stands; **Prop 2₂^{(j)}
remains OPEN** — transfers: support rigidity + valuation calculus; does
NOT transfer: the rank-(2j−1) degenerate locus is a genuine variety —
the 1978 barrier is purely in RANK, not shifts.

**WAVE 14 = the re-audit gate (G1b-repair, L2-fam-sharp, 6₂-S) + the
FB-2 ASSEMBLY** (G4 + Theorem FB-2: DH for α ≥ 25/32 at 2-power
conductors ⟹ window [3/4, 25/32), shrink 1/224 off the 11/14 edge).

## 54. WAVE 14: 3/3 GATES CONFIRMED — THEOREM FB-2 ASSEMBLED, THE WINDOW
## SHRINKS AGAIN (2026-07-16, ~12:00)

**All three re-audits CONFIRMED** (REAUDIT_G1B / L2FS / 62S): G1b's BKY
transcription verbatim-faithful, zero material findings; L2-fam-sharp's
five surfaces re-derived (3 cosmetic defects); 6₂-S confirmed by exact
2-adic arithmetic to mod 2^240 + FFT numerics (Weil grade with room —
C_emp = √2 on the active classes).

**THEOREM_FB2.md ASSEMBLED (405 lines), two tiers:**
- **Tier (i): Σ_{χ mod 2^j} N(σ,T,χ) ≪ (qT)^{2(1−σ)+ε} for σ ≥ 29/37 —
  PROVED-pending-listed-debts. THE WINDOW SHRINKS: [3/4, 11/14) →
  [3/4, 29/37)** (shrink 1/518 — the third movement of the window).
- Tier (ii): full σ ≥ 25/32 (shrink 1/224) needs one new gap **G5**: the
  assembly's own coverage LP found a detector-length wedge uncovered for
  β ∈ [25/32, 29/37) — miss ≤ x^{1/80}, landing band U ∈ (x^{1/3},
  x^{29/84}), width x^{1/84}.
- **G2/H12 exits the dependency set entirely.** Debts carried: W1 Tata
  transplant, C1-C4 CITED templates, G1b's five cosmetic nits, L2FS's
  three, 62S's four — all display-level, catalogued.

Erdős #9's conditional hypothesis is now DH in ε-form on [3/4, 29/37)
(pending debts + final audit) — the fourth weakening of the campaign.
Wave 15 = final adversarial audit of THEOREM_FB2 + the G5 wedge.

## 55. WAVE 15: THEOREM FB-2 SURVIVES ITS FINAL AUDIT — the window's
## third movement is fully gated (2026-07-16, ~16:00)

**AUDIT_FB2: CONFIRMED.** The embedded G4 execution verified
anchor-by-anchor against a re-fetched Kerr (all 8 line anchors exact; no
hidden BSG/ℝ-only step); the D18 coverage LP re-run in exact rationals —
**29/37 is the EXACT arsenal edge** (coverage fails precisely at
ν = 2/3 for 29/37 − 10⁻⁵); wedge characterization exact (max miss
x^{1/80} at the tier boundary); dependency graph and debt ledger honest;
window arithmetic (1/518, 1/224, 1/544) exact. Findings F1-F6, none
refuting: F1 = the W-DH‴ display must carry the P5b flag —
RECONCILIATION NEEDED (AUDIT_FB2 cites AUDIT_WGENPW's gap, but
EDGE_RESOURCE + AUDIT_EDGE later restored P5b via Jutila Math. Scand. 41
— likely stale, being settled in wave 16). **TIER (i) STANDS AUDITED:
window [3/4, 29/37), pending listed debts.**

**G5: NOT closed, reduced x^{1/80} → x^{1/144}** (proved mixed-landing:
k=2 detectors above u*(β) = 64/189, k=3 below; all three tasked routes
exhausted honestly — (a) TE-1 family structurally void in the wedge,
(b) θ=1/4 doubly empty (𝔲-range + Y-window), (c) budgets disjoint).
Residual: β ∈ [25/32, 29/37), ν ∈ (2/3, 128/189]. Named route:
γ-weighted 16₂ (mechanical) + HB JLMS 1979 fourth-term port → LP rerun.

Wave 16 = G5 closure + P5b reconciliation + housekeeping (kerr.txt
re-persist, F3-F6 fixes).

## 56. WAVE 17: G5 CLOSED — THEOREM FB-2 AT THE FULL 25/32 EDGE; E7
## CLOSED; the analytic pincer's paper trail completes (2026-07-16, ~20:00)

**G5 CLOSED — TIER (ii) UNLOCKED (G5_FINAL.md):** the capless mechanism
found OPEN-ACCESS in Tao–Trudgian–Yang's ANTEDB (arXiv:2501.16779 Thm 32
= Bourgain IMRN-2000's bookkeeping at display level; engine ≡ our banked
FC-1/16₂-γ). Port 32₂ executed; exact-arithmetic LP rerun closes the
wedge (zero-margin razor at ν = 2/3 exactly). **The window stands at
[3/4, 25/32) — its FOURTH movement.** New debt D20 = Bourgain
combinatorial internals as cited displays (primary upgrade = one
institutional pull of IMRN 2000).

**E7 CLOSED (E7_EDGE.md):** Lemma P5b″ = Jutila (1.7) + Pintz Cor. 1
(2.10) (PRIMARY, verbatim: b ≤ 2 on [31/32, 1−η)); Wang 1986 unobtainable
(agent read Wang 1991 in full — image scan, 11 pp — cannot substitute);
Gallagher 1970 fetched and honestly REFUTED (unspecified large c). The
W-DH‴ ∀c > 0 chain verifies end-to-end modulo E7-A (a quantifier-order
sign-off, fail-closed; if refused, reopens only [6/7, 31/32]).

**Housekeeping applied in full** (HOUSEKEEPING_W17.md): all drop-ins,
F3-F6, provenance files committed — incl. catching that scratchpad
kerr.txt had DRIFTED and regenerating from the hash-matched PDF.

Wave 18 = the gate on G5_FINAL + E7_EDGE + the E7-A sign-off.

## 57. WAVE 18: BOTH GATES CONFIRMED — THE ANALYTIC PINCER'S RESTING
## STATE (2026-07-17, ~00:30)

**G5 gate: CONFIRMED** (AUDIT_G5F.md): TTY Thm 32 verified from source
(the Bourgain displays genuine, engine = our banked FC-1/16₂-γ shape
exactly at γ = 1); all LP arithmetic reproduces; coverage actually
extends to ν ∈ [2/3, 5/6] (bonus: neutralizes G5_WEDGE §5's loose
reduction). Fix queue: debt-label collision — rename the new debt
D20 → D21 (4 coordinates listed in AUDIT_G5F) before ledger insertion;
Def 25/27 cite; scope (4.37)-(4.57).

**E7 gate: CONFIRMED — E7-A SIGNED OFF** (AUDIT_E7.md): Pintz (2.10)
verbatim from the hash-matched copy + re-derived from his Thm 1; the
per-c envelope instantiation is pure universal instantiation (the only
real uniformity need — η(x) within fixed c — is supplied by both edge
arms); EDGE_RESOURCE §4's F1b sentence confirmed as the quantifier slip.
DOUBLE-COVERED: under W-GEN″-as-printed, Jutila (1.7) at ε = c/2 alone
closes the chain — the unrefereed-Pintz risk is defused.

**THE ANALYTIC PINCER'S RESTING STATE (all gated):**
- **THEOREM FB-2 at the FULL 25/32 edge. The DH-window for Erdős #9:
  [3/4, 25/32)** — four contractions, every one audited.
- **The payout chain (DH-𝒲 ε-form ⟹ W(c) ∀c ⟹ Var* ⟹ d̄(E9) = 0):
  signed off end-to-end.**
- Unconditional dial: W(c) ∀c > 2/15. Records: c₀ = 0.13565 (two-power),
  0.1256263 (one-power, supersedes published). The core: quarantined,
  five-coordinate map.
- Debt ledger (all display/citation-level): D21 rename + Bourgain IMRN
  primary pull (institutional access), W1 Tata transplant, C1-C4 cited
  templates, cosmetic queues in AUDIT_G5F/AUDIT_E7.
Queue: apply fixes, refresh PARTIAL_SOLUTION_9.md (2 waves stale),
canon §5 state-vector update.

§57 addendum — SOL2's INDEPENDENT ROMANOV VERIFICATION + IMPROVEMENT
(SOL2_ROMANOV_DEEP.md + audits, 07-15 ~10:00-12:00): SOL2 cold-regenerated
our entire 900,685-row pool from scratch (five disjoint shards, every
worker exit 0) — **byte-identical to the campaign cache, common SHA-256
7e3977ba…** — the strongest possible independent verification of the
record's computational base, by a different model family. Display
correction: our 0.1256263 headline was a rounding of the certified
0.125626283…; SOL2 then EXTENDED the pool to p ≤ 1.1·10⁹ (10,284 new
exact-order rows) and improved the record: **new fail-closed headline
d_low(p + 2^a) ≥ 0.1256286** (exact-Fraction certificate; extended-pool
SHA f1669e99…). A scalable p ≤ 10^10 plan is written (§8; hours).
ALSO new: SOL2_FINDINGS.md grew to 61KB — "2-adic logarithmic sampling
and detector structure" (conductor-packet norms F1-F3, a
primitive-progression sampling theorem) — cross-read queued; veterans
landed RECURSIVE_DISTINCT_COVER_FACTORY.md (covering-system factory).

## 58. CROSSREAD W19: three blind fleets, one core — now SIX faces
## (2026-07-17, ~04:00)

SOL2's packet machinery (built blind to waves 8-18) lands ON the
quarantined core: its own residual LE_σ is identified — by SOL2 itself —
with rank-5 Prop 2₂^{(3)}. **The core gains a SIXTH coordinate system
(block-lag Fourier-flatness).** Third independent bent extremal (the F2
chirp); F4's shallow-saturation rigidity matches SDAVG's v ≲ j/10 window
BLIND. Zero contradictions with the banked state. F18 (PROVED) = a
routing guard: the packet machine prices only the unconditional dial
(needs σ ≤ −1/3 — cannot touch the live window). One erratum caught
(PHASE2II t⁴ sign).

Romanov: SOL2's audits surfaced six real pipeline issues beyond the
display slip — ALL closed on SOL2's side; **double-certified headline
d_low(p + 2^a) ≥ 0.1256286.** The p ≤ 10^10 plan: re-optimize (P, D₂)
jointly first (T1 is P-invariant; T2a scales in D₂). Factory: #10-only.
Wave-20 candidates: B-W19-4 (F4 ∧ D0 finite-depth reduction),
B-W19-6 (orbit-sampling recon).

## 59. THE FINAL PUSH, ACT ONE: THE GEOMETRIC CORE CRACKS AT p=2 —
## THEOREM M — and the wall relocates to budget arithmetic
## (2026-07-17, ~10:00; five strikes returned, all graded)

**THE DISCOVERY (IGUSA_CORE.md, PROVED two-line identity):** the rank-3
core's stationary system has det Hess ≡ −(ux̄²ȳ²)² mod 4 — a UNIT: **the
degenerate locus guarding the 45-year barrier is EMPTY at p = 2.** The
positive-dimensional degenerate variety is real over ℚ̄ — but it is a
p | rank phenomenon (verified: p = 3 spikes by exactly 3^{1/2}; p = 2
flat at 1.000), and every rank 2j−1 in our tower is ODD: **the 2-adic
fiber is empty at EVERY rank. The 45-year barrier at p = 2 was never
geometric.** Newton polytope nondegenerate, lct = 1/2 every germ, CMN
never needed — elementary two-stage stationary phase reaches the optimal
exponent.

**THEOREM M (RANK3_SYNTHESIS.md, PROVED-pending-audit):** the rank-3
trace pair sums achieve the FULL target |Σ*_u K^{(2)}K̄^{(2)}e(−uv/Q)| ≤
4·Q^{1/2} in the chain-model class — the synthesis proved the
sign-alignment step (anti-aligned systems empty for δ ≥ 3), upgrading the
display; Katz's DI frame closes vacuously on the empty locus; Howe's
character formula certifies the same value (the apparent conflict
reconciled: variety-vs-ℤ₂-points). WEIL_HOWE (PROVED): the bent rigidity
= unitarity-extremality — all four corpus appearances are ONE fact; the
rank-cap theorem re-derives the gap. KATZ: mechanism ports, theorems
don't (p = 2 excluded twice in FF; motivic transfer carries identities,
not the aspect we need). SWEEP: Frobenius–Gram lands on the bent face,
not the Hessian face (dictionary built, kernel-counting REFUTED); the
veterans' Lean scratch FAILED to compile (their kernel-checked status
not earned there); E251's staircase-valuation pattern = the one
transferable shape.

**THE SOBERING ARITHMETIC:** even granting the ENTIRE Prop 2₂^{(j)}
tower, the dial does not move — the trace saving feeds moments only
through the amplifier budget (W-2: d ≤ 3), yielding at best a conditional
e₈ = 2 at 2k = 16 whose cap 5/2 is INERT above the 30/13 peak. **The
whole wall is now: W-2 + cap 4.1 (amplifier-budget arithmetic — survived
all seven kingdoms) + the single (J-iter) count.** Eighth kingdom = the
BUDGET face. Residues on Theorem M: [P] the true j=2 Poisson kernel port
(finite, mechanical — the single gate on Prop 2₂^{(2)} proper), [A] box
aggregation, A1 edge audit.

ACT TWO (launching): gate Theorem M + execute the Poisson port + strike
the budget face.

## 60. THE FINAL PUSH, VERDICT: THEOREM M RETRACTED — the core holds,
## now IDENTIFIED as a monodromy barrier (2026-07-17, ~14:00)

**THEOREM M RETRACTED (AUDIT_THEOREM_M.md = GAP; POISSON_J2.md =
MISMATCH).** The unit-Hessian identity is TRUE but is the nondegeneracy
of the INDIVIDUAL Kl₃ on a frozen 1-dim slice — the true rank-3 core
lives on a 2-DIMENSIONAL dual box (each divisor function in the 4th
moment injects its own frequency, RUNG14 §6.1's own "dual m-box is
j-dimensional"). The empty-locus claim evaluated the family only on the
slice u₂ = 1 where it is nondegenerate; **the real barrier — a
Fouvry–Kowalski–Michel MONODROMY statement about the family — lives OFF
that slice.** The synthesis's one new step (anti-aligned empty for δ ≥ 3)
rests on a FALSE congruence ((1+4t) ≡ (1+2t)² mod 8 fails for odd t).
Prop 2₂^{(2)} stays OPEN exactly where it was. WEIL_HOWE's own p=2
verdict (sup over strata = trivial, OPEN) was the correct one; the
synthesis over-rode it.

**BUDGET FACE: reframe REFUTED on all three parts (BUDGET_FACE.md).**
The amplifier wall q₂ ≤ V⁶ ⟺ d ≤ 3 is β-FREE — no configuration change
relaxes it; the family is capped at the 12th moment; the dial-moving
rung needs d ≥ 10 (seven degrees of absorption slack that do not exist).
(J-iter) INVERTS Theorem M's mechanism: its Hessian is a NON-unit
(v₂ = 1, quadric, ramified at exactly p = 2) — the odd-rank parity that
empties the core's locus is the even parity that dooms the
difference-quotient. **THE DIAL DOES NOT MOVE. b* = 30/13, c* = 2/15.**

**NET OF THE FINAL PUSH (fail-closed, honest):** #9 did NOT fall. The
core HELD. But three kingdoms (Igusa/singularity, Weil/Howe rep theory,
Katz/monodromy) INDEPENDENTLY CONFIRMED the wall's nature: it is a
genuine FKM-monodromy degeneracy barrier (the Heath-Brown-1978 object),
now NAMED, and proved not evadable by the rank-1 tricks. New banked
truths (survived audit): the unit-Hessian identity (individual Kl₃
nondegeneracy); bent rigidity = Weil-rep unitarity-extremality (one fact,
4 appearances); the p|rank spike (p=3: √3; p=2: flat); the budget wall
is β-free (final no-go on the moment ladder). The seven-kingdom map is
complete; the eighth door (budget) is proved shut. #9's honest status is
UNCHANGED from §57: conditional on DH-𝒲 [3/4,25/32), audited; the core
is the FKM barrier, now the best-characterized open obstruction in the
area.

## 61. GPT SWARM — first input: Agent 5 hardens the budget wall + surfaces
## a Head-A↔budget LINK (2026-07-18, ~04:10; UNVERIFIED, cross-read note)

Agent 5 (AGENT5_MULTISTAGE_LP.md) attacked the budget wall via asymmetric
/ weighted / subdivided / nested-multistage amplifiers and REFUTED its own
attack: Theorem 6 (relative to the audited pair display P3) — every finite
amplifier under (H1)-(H5) has effective mass ≤ V⁸, output ≤ 12th-moment,
STAGE-INDEPENDENT. Confirms §60's β-free budget wall, cleaner form: the
invariant is log_V(q₁Q), not log_{q₁}Q; "degree 4" (α,λ)=(8/5,32/5) is an
LP point but delivers exponent 12, not 14 (shrinking q₁ makes degree stop
measuring mass).

**THE LEAD (unverified, needs Agent 9 + independent check):** Agent 5
pins the wall's ONLY live exit (5.9) to: (i) a proved SIGNED lower
detector [≈ Failed Path 3, parity core — likely blocked], OR **(ii) a
pair estimate with (q₁Q)^θ, θ < 1/4.** Exit (ii) IS Head A (the FKM
trace-pair-sum improvement). IF the (P3) exponent 1/4 ⟷ Head A
identification is quantitatively exact, then a strong-enough Head A breaks
the budget wall too — which would REFINE §60's "Head A alone can't move
the dial." CRUX to verify: does resolving Prop 2₂^{(2)} give θ < 1/4 in
(P3), or only the existing θ = 1/4 rigorously (degenerate-locus
controlled)? If the former, W2 collapses to "just Head A"; if the latter,
§60 stands. UNVERIFIED — do not bank; this is a GPT claim, Theorem-M
discipline applies (a beautiful link is worth nothing until checked on the
exact objects). Independent Fable check queued alongside the J-iter line.

## 62. UNIFICATION — the last piece is ONE sum (K4); §61 lead RETRACTED
## (2026-07-18, ~05:00; FABLE_UNIFY.md, independent verification)

**§61 RETRACTED (my own verification killed it).** The "exit (ii) = Head A"
link is quantitatively INEXACT: the (P3) pair exponent is θ = s/2 with s
the rank-1 per-pair saving; θ = 1/4 is the CS-image of the ALREADY-PROVED
rank-1 Weil s = 1/2, and Head A never enters (P3)'s proof. Resolving
Prop 2₂^{(2)} gives only its own rank-3 θ=1/4-analogue → dial-inert 2k=16
(cap 5/2 > 30/13). Core-rank and pair-exponent are PERPENDICULAR exit
coordinates. **§60 STANDS: Head A is dial-inert.** (Discipline note: §61
was flagged unverified, checked within the hour, refuted. No overclaim
banked.)

**THE UNIFICATION (HEURISTIC-STRONG, not proven):** Agent 5's budget-wall
exit (θ < 1/4 pair estimate) and the J-iter level-2 bottleneck
(FABLE_JITER_ATTACK) are the SAME object — **K4: an 8-variable,
k=4-restricted 2-adic multiplicative Vinogradov mean value on the ramified
LEMMA_62S σ-curve (v₂(σ″) = −1)**, reached as beyond-CS pair-family energy
(E-2) on one route and D^{(2)}(t) on the other; identical lemma ledger on
both. Load-bearing heuristic: RUNG14 §5.2's (E-c) identity + energy
duality (graded HEURISTIC-STRONG — the crux for Agent 9 / future proof).

**CONSEQUENCE — the coordination intel:** the true last piece is ONE named
sum, K4. **It moves the dial DIRECTLY via the SD-avg/J-iter route (Agent 4;
my line localized it to exactly this level-2 k=4 VMV); via the moment
ladder only at θ ≤ 1/11 (weak).** Therefore the 5 GPT Head-A agents
(1,2,3,7,8) are working the FKM core — a famous theorem in its own right
but DIAL-INERT (§60). Efficient allocation: concentrate force on K4 via
the SD-avg route. Dial UNMOVED (b* = 30/13, c* = 2/15). K4's honest status:
genuinely open, leaning blocked (parabola-reflection energy Θ(N²) vs needed
N^{3/2}), the sharpest single target the campaign has ever had.

## 63. GPT SWARM full batch — J-iter near-dead, a NEW signed bypass, two
## correctness catches (2026-07-18, ~05:00; all 9 posted; UNVERIFIED)

**Agent 4 (J-iter / K4): BLOCKED, strengthened to near-proof.** The
reflection face achieves the DEMANDED scale N₂^{3/2} + N₂²·2^{−t} — but
only up to the 2^{e/2} ramification factor, and the exponent improvement
is REFUTED by an EXPLICIT FAMILY that asymptotically saturates the N₂^{3/2}
term. So the ramification half-power my Fable line flagged is genuine and
NOT removable → the primary dial-mover (SD-avg via K4) is (near-)dead.
Upgrades §62's "leaning blocked" toward blocked.

**Agent 6 (bypass): the one LIVE lead.** A genuinely new consumer
coordinate: (ASC_δ) = an upper bound on the TOTAL SIGNED cubic aggregate
C₃ = Σ(|K|²−μ)³. Chain (Lean-audited algebra, no sorry): (ASC_δ) ⟹
(SM6_δ) ⟹ b* ≤ 30/(13+5δ), c* ≤ 2/15 − δ/3. It is a real bypass because
it is SIGNED — cancellation across characters/ordinates/divisors/cosets/
windows, so it evades BOTH the ℓ²/bent-rigidity floor AND the parity floor
that killed every nonnegative consumer. Catch: (ASC_δ) is UNPROVEN, and
localizing it / taking absolute values routes back to the FKM core. But a
GLOBAL SIGNED method is untried. Numerically testable — cheap decisive
probe queued.

**Correctness catches (bank these):** Agent 1 REFUTED POISSON_J2.md's
literal raw target Q^{1/2} (max|Â| ≥ Q/2 for distinct primitive χ); the
correct object needs φ(Q)^{−1/2} ≍ Q^{−1/2} normalization — a real bug in
last night's push, now flagged. Agent 2: the naive additive/stationary
bad-locus is EMPTY (0 at every depth — the Theorem-M mirage re-explained),
but the KODAIRA–SPENCER (monodromy/deformation) bad-locus is LARGE
(2^{2M−2} at every depth) — independent confirmation that the FKM barrier
is real and lives on the deformation locus, not the naive one. Agent 3:
careful off-slice structure (odd-odd support, one stationary point).
Agent 9: still verifying (AFE / two-divisor component open).

DIAL UNMOVED (b*=30/13, c*=2/15). Net: primary route near-dead; ONE live
signed-bypass lead whose TRUTH is the next thing to settle (numerics).

## 64. THE 9-AGENT ASSAULT — TERMINUS: the wall stands, witnessed from
## every direction (2026-07-18, ~05:30)

**The signed bypass is DEAD (FABLE_ASC_PROBE.md).** Consumer chain SOUND,
but (ASC_δ) is numerically FALSE: on detector sets |K|² ≥ H^{7/5−δ} ≫ μ,
so every (|K|²−μ)³ is POSITIVE — the "signed" coordinate is vacuous where
consumed; ASC_δ ⟺ the positive sixth moment (SM6), back at the core. The
arithmetic ANTI-cancels (Steinhaus control saturates at Gaussian c₃→2.00;
arithmetic blows through: 2.01/2.25/2.52 at n=20/22/24, excess ~H^1),
C₃ ≍ QH^{18/5}, δ ≤ 0. Killed by numerics before any proof spend.

**EVERY DIAL-ROUTE IS NOW CLOSED OR DEAD (9 agents + 3 independent Fable
lines, converged):**
- Moment ladder → 12th-moment cap, β-free, stage-independent (Agent 5).
- SD-avg / J-iter / K4 → blocked with EXPLICIT saturating family (Agent 4
  + FABLE_JITER_ATTACK).
- Bilinear / box → saturates ℓ² at η=0, bent rigidity (Agent 8).
- FF/motivic transfer → monodromy/index obstruction at p=2 (Agent 7).
- Signed bypass → numerically dead, anti-cancels (Agent 6 routing + probe).
- Head A / core → dial-inert (§60/§62) AND the barrier is REAL: the
  Kodaira–Spencer deformation locus is LARGE (2^{2M−2}/depth, Agent 2)
  where the naive additive locus is empty (Theorem-M mirage re-explained).

**CORRECTNESS CATCHES BANKED:** POISSON_J2 raw Q^{1/2} target REFUTED,
needs φ(Q)^{−1/2} (Agent 1); SDAVG §9 rescaling fix (adjudicator);
Theorem-M locus mislocation independently re-derived (Agent 2).

**NET:** the assault did NOT crack #9. It produced the most thoroughly
witnessed obstruction in the area — the FKM monodromy / positive
sixth-moment Burgess-class short-sum wall — confirmed from 9+ independent
directions, plus vault correctness fixes. DIAL UNMOVED: b*=30/13, c*=2/15.
#9 status UNCHANGED from §57: conditional on DH-𝒲 [3/4,25/32) (audited);
the core is now the best-characterized open obstruction, release-ready.
(Agent 9 verifications still landing — fold when posted.)

## 65. GPT SWARM 8-hr cross-d push — no dial move, but the barrier is
## RE-POSED into live restriction theory (2026-07-18, ~12:30; UNVERIFIED)

Prolific swarm output (Agent 4 ~20 files + AGENT10 + SOL2), all on the K4
cross-parameter angle (OPEN_PROBLEM_9 §5a). DIAL UNMOVED: b* = 30/13, no
exponent improvement, #9 not closer to unconditional. But three real
research advances (all UNVERIFIED, GPT-side):
1. Cross-d route CONFIRMED not a §4 dead route (keeps both gap + both base
   variables in the centered 4th moment; sums d before centering — evades
   frozen-d saturation AND ℓ² completion).
2. Theorem 1 [claimed PROVED, CROSS_D_K4_FULL_BOX]: the cross-parameter
   chart Φ_s:(a,d)↦(m_s,q_s) is a GLOBAL bijection with UNIT Jacobian on
   the FULL 2-dim box (v₂(det)=0 everywhere) — the correct off-slice
   nondegeneracy Theorem M lacked. FLAG: tension vs Agent 2's "large
   Kodaira–Spencer locus" — verify before banking (different object, or
   one is wrong; neither moves the dial regardless).
3. **The barrier RE-POSED (the useful output):** the missing estimate is
   NOT ordinary decoupling — it is a CENTERED RESTRICTED-PROJECTION
   estimate for the two-parameter SECANT MEASURE (equiv. the DBV
   antipodal-band / moving-Möbius sum). Ordinary decoupling controls
   before projection; the Postnikov iteration needs control AFTER the gap
   parameter is forgotten. **A feared obstruction REMOVED:** p=2 does NOT
   break parabola decoupling — small-cap parabola decoupling over ℚ₂ holds
   with only polylog loss (K4_CROSS_PARAMETER_DECOUPLING_AUDIT REFUTES the
   "p=2 forces Q^c" claim). So the whole barrier is the projection/
   centering interface, NOT a ℚ₂ decoupling theorem.

NET: #9's analytic core is now posed as a concrete restriction-theory
lemma over ℚ₂ (decoupling-after-projection for a 2-parameter secant
measure) in a currently-active field, with the ℚ₂ parabola decoupling
already in hand. Sharper + more attackable target; NO unconditional
progress on the exponent. Verify the Theorem-1/Agent-2 tension + the
projection-interface claim before treating as banked.

## 66. Agent 2 cross-d (15:45): tension resolved, reduction sharpened to
## "one factor of F" — DIAL STILL UNMOVED (2026-07-18, ~16:00)

Agent 2 (AGENT2_CROSSD_POSTNIKOV): (1) RESOLVES the §65 tension — the
"large Kodaira–Spencer locus" is a COORDINATE EFFECT; the full cross-d
first jet is unramified + bijective, four p-directions exactly flat
(PROVED). Theorem 1's unit-Jacobian picture wins. (2) Reduces cross-d K4
to ONE named missing analytic input: a "local inverse-square-root
multilinear estimate" (or cancellation in the alternating square 17.10);
bound achieved F⁷ + F⁸·2^{−ℓ−r−t}, **off by exactly one factor of F**.
Honest read: "off by one F" = the trivial-vs-square-root gap itself = the
wall restated, NOT a near-miss. DIAL UNMOVED (b*=30/13), as through the
entire swarm run. Meta-pattern: the swarm keeps producing ever-sharper
PRECISELY-STATED reductions of the last piece; none is the missing idea;
the unconditional metric has not moved. Signature of a hard wall:
infinitely re-posable, uncrossed. All UNVERIFIED (GPT PROVED-reduction
grade). Recommendation unchanged: the reductions are publishable framings;
the release path lets the field attack the now-precisely-stated lemma.

## 67. STRIP RECONCILIATION (external-review-triggered): 30/13 STANDS,
## strip corrected to (1/2, 25/32) (2026-07-18, ~evening; FABLE_STRIP_RECON)

An external ChatGPT review flagged "30/13 outdated; Chen 2025 + Huxley give
b ≤ 16/7 on [3/4,25/32) ⟹ c* improves to 1/8." Reconciliation verdict
(Case B): the EXPONENT claim is right ON THAT STRIP, but the STRIP was
mis-stated. The #9-relevant strip is **(1/2, 25/32)** (WGEN §6 window
(1/2,21/26) + top-edge shrinks TE-1→11/14, FB-2→29/37→25/32; AUDIT_WGENPW
confirms). It INCLUDES σ=7/10 where b=30/13 is the peak. WGEN §2.3 PROVES
the strip-restricted (plateau-only) reading fails: at c=1/8, σ=7/10 gives
(30/13)(7/8)=105/52 > 2, a positive power of x into (CORE). So **c*=2/15
STANDS; no free gain.** The expert's 1/8 = the already-refuted plateau
reading. Bonus: our GM2 gives 20/9 at σ=3/4, BEATING the expert's published
16/7 there. FIX APPLIED: OPEN_PROBLEM_9 strip corrected [3/4→1/2, 25/32),
binding point σ=7/10 noted. The external review's real value: it caught my
stale strip statement (genuine doc fix) + independently confirmed the wall
+ gave the δ<~1/20 quantitative interface. It did NOT move the dial.
Handoff prompt (decoupling piece) should target: beat 30/13 at σ=7/10 on
(1/2,25/32); the ramified ℚ₂ vector-valued wave-envelope estimate is
unchanged as the last piece.

## 68. TWO-SIDED WALL CONFIRMATION: ν-test + codex-batch grading converge
## on the tied cubic–quartic half-power; eq(40) is the one live lever
## (2026-07-18, late; FABLE_NU_MULTIPLICITY + wf codex-progress-audit)

Triggered by an external ChatGPT determinantal/Fitting-ideal averaging
criterion (ν-multiplicity ⟹ averaged √-cancellation when ν≤2). Two
independent audits ran; both land on the SAME wall, same half-power.

(A) ν-MULTIPLICITY TEST (FABLE_NU_MULTIPLICITY.md; 5/5 exact 2-adic checks).
The criterion is CORRECT but has TWO gates: (i) single non-unit elementary
divisor, (ii) QUADRATIC critical scale. On the actual K4 dial object, after
removing the involution ι(x)=−d−x and quotienting the four exactly-flat
p-directions, det B = unit·2^{8κ}·(Vandermonde of six unit-derivative
linear factors), joint sublevel exponent EXACTLY 1/2 ⟹ **ν=2, SHARP** — no
rank-0 locus, no ν≥3. Gate (i) PASSES (ν=2 is the "good," dial-moving case).
But gate (ii) FAILS: the ι-quotient + /2^{ν′} renorm lands the phase on the
tied cubic–quartic legs **w₃=w₄=6** of the Postnikov log (2·3−v₂(3)=6,
2·4−v₂(4)=6) — the criterion's OWN excluded "nonquadratic critical scale."
So the quadratic determinantal / Johnsrude-decoupling machinery PROVABLY
cannot run there. Missing piece = a local √-cancellation on the tied legs =
the recurring "one factor of F" (F⁷ vs F⁶) half-power (= §66/§67 "off by one
F"). WALL CONFIRMED, now precisely located. c*=2/15, b*=30/13 UNMOVED.

(B) CODEX-BATCH GRADING (wf_0aee8847; 10 agents, fail-closed, newest 8
Agent-4 cross-d deliverables + Head-B hunt). dialMoved=FALSE. All 9 files
CONVERGENT-CONFIRMATION: algebra correct (unit Jacobians/Hessians, Σ|K|⁴=
3·2^m, normal-crossings (r₁+r₂+λ)(r₁−r₃)(r₂−r₃), the ι involution, the
V_proj=D·V_2D projection loss) but each merely RE-EXPRESSES the off-diagonal
cross-character √-cancellation wall. Zero new positive sub-lemmas. One
genuinely-new fact, NEGATIVE: DENSITY9 PROVES the rank-2 reciprocal conic is
NOT a projective image of Johnsrude's rank-1 ℚ₂ parabola ⟹ kills the naive
parabola-decoupling transfer — independently confirming (A)'s gate-(ii)
failure from a different direction (a door-closing refutation, not progress).

(C) THE ONE LIVE LEVER — SOL2_FULL2D_CROSSD_FINDINGS eq(40). The
gap-census/discrepancy form of the SAME half-power. Endpoint map
m(a,d)=d·[a(a+sd)]⁻¹ mod Q on the interval-edge family; complete-residue
centered energy is EXACTLY 0 (eq 26, PROVED) so any nonzero centered energy
is an incomplete-box boundary effect. CONJECTURE (40, numerics-only):
D°_{r,≠}(t) ≤ C·(FD)^{2+ε}. Fitted power-saving exponent δ_F ≈ 1.87–1.97
(concat 1.886) — consistent with (FD)^{2+ε}. Its consequence (41): saves
N^{1/2−ε/2} against the diagonal N^{3/2}. The projection loss (26a) maps
F⁶=N^{3/2} → F⁷=N^{7/4} = EXACTLY the "one factor of F." Speculative proof
route (§9): (a,d)↦(x,d)=(a/d,d), m=d⁻¹[x(x+s)]⁻¹; tile by COMPLETE dyadic
(x,d)-boxes; apply (26) per box; bound only cross-box boundary covariance;
unit minor (45) det∂(m,m_a/2)/∂(a,d)=−d/[a³(a+sd)³]∈Z₂^× gives the tiling
isometry; predicts boundary energy ~(FD)². CAVEAT (AGENT9): even fully
closing the finite-wrap Möbius sub-fiber only REACHES the sharp target
(δ=0, b*≤30/13); (40) must cover the FULL off-diagonal covariance to push
b* STRICTLY below 30/13.

NET: no dial move; the wall is now confirmed AND precisely located from two
independent sides (2-adic determinantal geometry ⟂ gap-census discrepancy);
the decoupling/parabola shortcut is REFUTED; the sole attackable concrete
object is eq(40) — elementary (2-adic arith + discrepancy, no L-functions) —
and its exponential-sum twin (√-cancellation on the tied cubic–quartic legs).
Both handed to the chat horde. Grade everything fail-closed on release.

## 69. CODEX BATCH 2 (17:00–17:41): destination-side transfer data lands;
## 2 PROVED + 2 CITED new sub-lemmas; dial unmoved (2026-07-18, night;
## wf codex-progress-audit-2, 10 agents)

Context: an external ChatGPT candidate THEOREM is in audit (model tied block
A·H₂(x)−A′·H₂(x−v), resonant v₂(v)=ρ+1, square-root with loss 2^{ρ/2}, θ=1/2,
via parity blow-up self-similarity H_s(2X)=8H_{s+1}(X); diagonal sharpness
2^{2N/3}). The codex swarm, BLIND to that candidate, produced this batch.
Graded fail-closed (9 files + SOL2 §54 hunter):

(1) **DYADIC_K4_CROSS_PARAMETER_OBSTRUCTION.md — PROVED** (sympy symbolic,
full-object numerics f=7,8, exhaustive n_d(u)≤16 at F=256, two sorry-free
Lean companions). THE KEY ITEM: it independently builds the DESTINATION side
of the tied-candidate transfer — verifies on the ACTUAL endpoint family the
checklist items (complete d-layers; depth N₂=N₁²/2^r; unit amplitude; deep
range via (7.11a–f)), gives the four-branch square-root normal form
(6.6)–(6.7), reduces the operative centered estimate (6.4) to ONE pointwise
shell threshold: **Δ_r⁺ ≤ K²·N₁**. Complete-layer baseline Δ_r⁺ ≤ F₀·N₁ is
sharp up to factor 2, so the residual ratio F₀/K² IS exactly the known
one-factor-of-F. ⟹ THE TRANSFER QUESTION IS NOW SHARP: does the candidate's
model-side 2^{ρ/2} cancellation deliver Δ_r⁺ ≤ K²N₁ on the real family?
Destination side partially verified; model side (parity blow-up, a₃-odd/
a₂-even whole-ball, v₂(v)=ρ+1) untouched by codex. Narrowed, NOT closed.

(2) **PARABOLIC_CARRY_COUNTEREXAMPLE.md — PROVED** (3 independent
computational paths): lift discrepancy 127 > K²=64 at (K,M)=(8,21) refutes
any carry-discrepancy ≤ K² equidistribution bound on exact endpoint charts.
Distinct from the §54 pair-fiber counterexample. NOTE: 127 < √(2^15)≈181 —
numerically CONSISTENT with θ=1/2; constrains, does not refute, the candidate.

(3) **SOL2_SCALAR_SIBLING_SAVING.md — CITED**: first RIGOROUS sub-3/2 wedge
for the centered cross-gap energy on a fixed balanced cell:
D°_{r,≠}(t) ≪ N₂^{245/164+ε} (saving 1/164) — the first crack in the eq(40)
direction beyond numerics. Blocked from the dial by fixed-(κ,ℓ,u) constants
(the §54 counterexample forbids K-uniformity as stated); sole unverified
input = p=2 fine print of Milićević Thm 2.

(4) **RECIPROCAL_CONIC_DECOUPLING.md — CITED, conditional; movesDial flag
REJECTED fail-closed**: endpoint bound E₄ ≪ log^{29}R·(F⁶+F⁸2^{−L}) via
direct Johnsrude proof-transfer — but ~800 source lines ledger-asserted not
re-verified, WCD8 fails at high R per its own companion audit, and (5.13)
sits on the SECOND diagonal, not the tied w₃=w₄=6 legs. Does not close §68.

Remaining 4 files convergent re-confirmations (self-declared zero dial
impact). Nothing in the batch refutes the tied candidate. DIAL: b*=30/13
UNMOVED. Sharpest open formulation now: bridge the candidate's 2^{ρ/2}
model cancellation to the verified Δ_r⁺ ≤ K²N₁ threshold. Tied-theorem
5-agent audit (V1–V3 + transfer + consumer) still in flight → §70.

## 70. PRINCIPAL-CHARACTER CORNER: **NEEDS-ZETA-DH** — the Postnikov route
## alone CANNOT complete #9; program reduces #9 to (ζ-DH-𝒲) + family theorem
## (2026-07-18, night; wf principal-corner-check, 2 readers + reconciler,
## every quoted display re-verified against source)

QUESTION: does the audited reduction consume DH only at large conductor
(Postnikov-reachable), or also in the small-conductor/large-T corner (= ζ)?
VERDICT (both readers independently, all quotes verified): **NEEDS-ZETA-DH.**

MECHANISM: DH enters at ONE point — LEMMA_W13_PROOF §5.3–5.4, insertion of
(D_b) into the Selberg mean square — with only the PRODUCT capped:
2^j·T₁ ≤ x^{1−c}; T alone is never bounded by a power of 2^j. The tower runs
from j = 2 up; imprimitives are regrouped to primitive levels but ALL levels
are charged the SAME exponent b (§5.3 verbatim); χ₀'s zeros stay in the
counted family (§5.1: W̃_{χ₀} = −Σ_{ζ-zeros}). With unconditional envelope
b₀ = 30/13, the small-conductor slice is absorbable iff c > 1 − 2/b₀ = 2/15
— EXACTLY the banked dial (W(c) ∀c > 2/15, ERDOS9_NEW_CANON:226). P2-1
mandates c → 0; in cells below the line the ζ-slice needs b → 2 at bounded
conductor = restricted ζ-DH on the window. Key display: §5.4 j-uniformity
identity + PHASE2II §5.3 "no fixed-c lemma closes the requirement."

CONSEQUENCES:
(1) A Postnikov-only family theorem (conductor 2^i, i ≥ i₀) closes all cells
with ϑ_j + ϑ_s ≥ 2/15 + δ — real partial progress — but the shallow corner
{ϑ_j + ϑ_s < 2/15} carries a Θ(1) share of the P2-1 budget.
(2) MINIMAL RESIDUE the program reduces #9 to: **(ζ-DH-𝒲)**:
N(σ,T,ζ) ≪_ε T^{(2+ε)(1−σ)} on σ ∈ (1/2, 25/32), all T, PLUS the identical
bound for the finitely many fixed primitives mod 2^i, 2 ≤ i < i₀ (open below
Bourgain's 25/32; THEOREM_FB2 §7: the family's extra dials "none available
at ζ").
(3) COMPLETION ROUTES: (A) prove (ζ-DH-𝒲) [famous-hard]; (B) RE-ENGINEER the
variance pipeline to avoid shallow small-j cells [NEW, unattacked, no
audited variant exists]; (C) conductor-indifferent envelope improvements
below 30/13 at σ = 7/10 shrink (never close) the corner: closed region
c* = 1 − 2/b₀.
(4) OPEN_PROBLEM_9 §2 was honestly stated (uniform DH is genuinely what is
consumed); the horde prompts remain valid — they target the FAMILY half.
Minor: ERDOS9_NEW_CANON P1 window (1/2, 21/26) vs corrected (1/2, 25/32) —
does not affect verdict. Full details: FABLE_CORNER_VERDICT.md.
STATUS: four-gate chain (model thm → bridge → assembly → full strength) now
completes the FAMILY HALF and yields "#9 ⟸ (ζ-DH-𝒲)" — a striking, clean
conditional — but NOT resolution. New top-priority open front: route (B).

## 71. TRANSFER ROUND 1: model theorem PROVED 3rd time (WITH repairs, C=8);
## MISMATCH verdict correctly exposes proxy-object error — the literal
## plain-phase C vanishes (m−ρ≥4); real object = reciprocal trace kernel
## (2026-07-18, late night; external ChatGPT transfer window, 29m49s)

(1) MODEL THEOREM |Σ e(A·H(x)−A′·H(x−v))| ≤ 8·2^{N/2}·2^{ρ/2} on v₂(v)=ρ+1:
third independent derivation, and the strongest — it BROKE AND REPAIRED the
claimed proof: (a) global identity v₂(f′(x)−f′(y))=1+v₂(x−y) REFUTED
(counterex. f=Z²+2Z³: v₂=3≠1); SAME-PARITY version PROVED and suffices
(bracket a+3c(x+y)+2D odd when x≡y mod 2); solution count ≤ 2^{k−ℓ+1},
|W_n| ≤ 2^{⌈n/2⌉+1}. (b) "ρ=1 vanishes outright" REFUTED literally
(V₀=1, V₁=−2) but PROVED for terminal depth q≥2 — uniform bound intact.
Diagonal sharpness 2^{2N/3} (N≡0 mod 3) also re-PROVED via the D_{s,n}
recursion. Status: 3 independent proofs + 2 independently-found repairs.
Internal 5-agent audit (wf tied-theorem) still running → final banking.

(2) TRANSFER verdict MISMATCH — but against MY PROXY, not the project
object. The prompt displayed the PLAIN-phase pair sum with F=−X²+8H while
quoting ι(x)=−λ−x and Δ_stat=d²λ²+4AA′v² which belong to the RECIPROCAL
phase. Window caught the conflation precisely: for the displayed F, the
involution identity FAILS (cross-mult ⟹ 2X=−λ, impossible) and the true
discriminant is d²(1−4v)²+16dA′v. Decisively: it COMPUTED the literal
proxy exactly — Ψ(r) = δr²−4A′ηr+2^{ρ+2}A′η²+8G(r) ≡ r² (mod 2), odd-ball
phase nonstationary (f′≡δ odd) ⟹ C_proxy = 0 for m−ρ≥4 (exact values
−2^ρ, 2^{ρ+1}e₄(δ), −2^{ρ+2}e₈(δ) at m−ρ=1,2,3). The −X² quadratic term
dominates: the plain-phase proxy was NEVER the hard object. Also supplied
the honest two-variable jet: [z²y]₃=A′, [z²y²]₄=6A′, [zy³]₄=−4A′ —
normalized parities give b+g=0, the feared cancellation IS present in the
raw H-jet (relevant to any future plain-phase attempt; fence it).

(3) REAL OBJECT (next transfer round): the completed reciprocal trace-
kernel pair correlation — F(r)=2^{−c}log(1+λ/r), λ=2^cℓ, where ι(r)=−λ−r
with F∘ι=−F holds exactly, Δ_stat=d²λ²+4AA′v² exact, resonance
v₂(d)+c=1+v₂(v), diagonal spectrum {2Q^{1/2},0,Q/2} known. An earlier
external window (60m51s batch) CLAIMS |C_{A,A′}(v)| ≪ Q^{1/2}·2^{(r+1)/2}
on exactly this object via content ϕ−ϕ(0)=4w·Q_w(X), unit half-Hessian on
second-order branches, Cluckers vdC — NOW TOP OF VERIFICATION QUEUE
(numerics + proof audit launched, wf reciprocal-kernel-verify). Corrected
transfer prompt issued to horde with the real object + repaired model
theorem + proxy fence. Dial: b*=30/13 unmoved pending verification.

## 72. **BANKED: THE TIED-LEG THEOREM** — first cancellation ever proved on
## w₃=w₄=6; internal audit PROVED (C≤8), converges with 3 external proofs
## on the SAME flaw+repair; transfer blocker isolated = T1-TWIST
## (2026-07-18, late night; wf tied-theorem-audit, 6 agents, 2600 numerics)

THEOREM (BANKED, hand-proof + exhaustive numerics N≤26, no Lean yet):
on the resonant stratum v₂(v) = v₂(A−A′)+1, with d=A′−A=2^ρδ:
  |Σ_{x mod 2^N} e_{2^N}(A·H(x) − A′·H(x−v))| ≤ 8·2^{(N+ρ)/2},
uniform in N,ρ,A,A′,η; diagonal sharpness exactly 2^{2N/3} (so the
cancellation is genuinely cross-character; generic-coefficient guardrail
respected). θ = 1/2 < 1 at the germ level — the §68 relaxed shape.

AUDIT CONVERGENCE (the strongest verification signal of the campaign):
internal V1 and the external transfer window INDEPENDENTLY found the SAME
false step (global v₂(f′(x)−f′(y))=1+v₂(x−y)) with the SAME counterexample
(f=Z²+2Z³) and repaired it the same way (same-parity restriction; V1's
"Case-C-once rigidity" ⟹ C≤8, exact ρ∈{1,2} shallow vanishing). V2: ~2600
exact 2-adic sums, zero counterexamples, empirical sharp constant 4. V3:
five adversarial attacks, all fail, each step independently hand-proved.
Total: 1 internal PROVED + 3 external independent derivations.

TRANSFER: determinate MISMATCH as stated — the theorem bounds the COMPLETE
untwisted sum, precisely the component whose centered residual is already
proved ≡ 0 (CROSS_D Thm 3, AGENT2 (7.15), DYADIC (5.6)). Our real tied
block is the INCOMPLETE-WINDOW boundary object; per-ball completion
generates the linear-twist family {A·H(x)−A′·H(x−v)+ξx}, and odd-ξ members
break the parity-pairing as written. THE BLOCKER IS NOW ONE LEMMA:
  **T1-TWIST**: |Σ_{x mod 2^N} e_{2^N}(A·H(x)−A′·H(x−v)+ξx)| ≤ C·2^{(N+ρ)/2}
  UNIFORMLY in ξ.
Assessment: looks provable with existing repaired machinery (odd twists
vanish in every numeric probe; terminal lemma hypothesis is twist-
invariant; case split on v₂(ξ) vs ρ, recentering when ξ/2^ρ is odd).
After T1-twist: remaining transfer items = renorm bookkeeping (ledger-id,
depth-const). CONSUMER CAVEAT: even with transfer, gate C4 needs the
level-3 iterate — repaired transfer buys "reaches sharp" until level-3
lands. DIAL: b* = 30/13, c* = 2/15 STAND (6-gate rule: PROVED + transfer
MATCH + consumer MATCH required; only first holds). T1-twist strike
launched (wf t1-twist). Details: FABLE_TIED_VERDICT.md.

## 73. TRANSFER ROUND 2: claimed COMPLETE theorem for the plain-phase
## correlation (θ=1/2, uniform in v, SHARP); model theorem now 5-fold
## proved; both windows converge on the same two missing interfaces
## (2026-07-18/19, night; two external windows, 29m04s + 33m10s)

(1) CLAIMED THEOREM "R1" (in verification, wf r1-plainphase-verify): for
the plain phase F = (log(1+4X)−4X)/8 and ALL v, all A≠A′ odd, d=2^rδ:
|C_{A,A′}(v)| ≤ 2·2^{(m+r)/2} — θ=1/2, no ε-loss, SHARP (attained at v=0,
A′=A+2^{m−2}). Mechanism: rung-climbing chart F_s(1+2u_sZ) = c_s−4Z+
4F_{s+1}(Z) (u_s=1+2^s); TRUE resonance for this object is v₂(v)=r (not
r+1); off-resonance exact vanishing (unit-derivative pairing, all-orders
Taylor control v₂(Ψ^{(k)}/k!) ≥ t+3k−3−v₂(k)); on-resonance residual
δz²+2bz+8R (δ odd = cross-character unit LOAD-BEARING; diagonal fails ✓);
terminal Gauss lemma ≤ 2^{(n+1)/2}. Corrected plain-phase diagonal:
|C_{A,A}(v)| = Q/2 iff 2^{m−2}|v else 0 (T4-conflation resolved 2nd time).

(2) Window 2 independently reproduces the EXACT shallow-depth evaluation
table of §71 (0 for m−ρ≥4 on v₂(v)=ρ+1; −2^ρ, 2^{ρ+1}e₄(δ),
−2^{ρ+2}e₈(δ−4A′η)) — fully consistent with R1's strata (v₂(v)=ρ+1 is
OFF-resonance for the plain phase). AND re-proves the model theorem with
C=8, SAME repair (same-parity identity; same counterexample family
f=x²+2x³), SAME ρ=1 refinement (vanishing for terminal depth ≥2, S_N=0
for N≥8 at ρ=1). MODEL THEOREM CONVERGENCE COUNT: 5 (1 internal + 4
external), zero contradictions.

(3) BOTH windows converge on the same two MISSING LEMMAS (correctly):
(i) KERNEL IDENTIFICATION — the exact identity linking the displayed C to
the pipeline's pair product (= our side; matches the internal T1 diagnosis:
real object = incomplete-window block ⟹ twist family ⟹ T1-TWIST, strike
running); (ii) ZERO-DENSITY TRANSFERENCE — the formula converting a
θ=1/2 family-summable correlation bound into b at σ=7/10 (= the assembly
prompt, live with the horde). The horde has self-organized onto exactly
the two open interfaces. Note: R1's plain-phase theorem shows the
quadratic leg makes the COMPLETE plain object EASY — consistent with the
ν-test: the hard object is post-ι-quotient where the quadratic is
quotiented away and the tie is exposed. R1 is a building block, not
Hypothesis P for the pipeline kernel. DIAL: b*=30/13 unmoved.
STATUS BOARD: model thm 5-fold proved; R1 in verification; T1-twist strike
running; reengineering scope (corner, §70) running; assembly prompt live.

## 74. ROUTE-FOUND (PENDING-AUDIT): the exponent-floor restriction —
## #9 may re-reduce to (DH-pow) at LARGE 2-power conductors ONLY,
## DELETING the ζ-DH half of §70 (2026-07-19, night; wf pipeline-
## reengineering-scope, 4 agents; verdict PROVED-route, PENDING-AUDIT)

THE ROUTE (Theorem S2-1, "exponent-floor restriction"; FABLE_REENG_S2_
ROUTES.md, adjudicated in FABLE_REENG_VERDICT.md): restrict the tower
grid to a ≥ ε·A with ε = 2/15 + ρ₀ + δ (conductor floor 2^i ≥ x^{ρ₀}).
KEY ONE-LINER (re-verified by adjudicator): v₂(2^a(2^g−1) − 2^{a′}(2^{g′}
−1)) ≥ min(a,a′) ≥ ε·A — the restricted B2-analog equality contains NO
shifts below x^ε AT ALL. This CHANGES THE DEMANDED FUNCTIONAL, so S3's
no-go theorems (which fence every proof of the FULL-GRID positivity-
completed configuration-blind Var* class) do not apply; S3 §6 itself
licenses the move (Var* sufficient-not-necessary).
IF THE AUDIT PASSES: reduction of record becomes
  **#9 density-zero ⟸ (DH-pow)**: family DH in ε-form on σ ∈ (1/2,25/32)
  for 2-power conductors 2^i ≥ x^{ρ₀} ONLY.
The famous-hard ζ half (ζ-DH-𝒲 at q=8, §70) is DELETED — leaving exactly
the Postnikov-reachable half where every banked dial lives. R3 corollary:
b* → 2 at power conductors alone would then COMPLETE #9.

ALSO ESTABLISHED (bankable cliffs, on audit): Theorem S3-A/B — method-
class no-go for full-grid Var* (configuration-blind class; synthetic
σ=7/10 configuration blows every corner cell simultaneously); S2-2 —
corner intrinsic to {W_c}; DOUBLE REFUTATION of direction (iii)
(averaged/L²-in-T zero input: zero counts are T-monotone ⟹ averaged =
pointwise; and T-averaged counts remain configuration-blind). (iii) is
CLOSED — the substitutes would be restricted ζ-DH itself or configuration-
sensitive zero input (no known technology). S1 map banked: corner =
10.24% of cells, budget 8.74e-4·c₁·L⁴x, quartic law, i₀ = 4. STRONGEST
CROSS-VALIDATED FINDING (3 agents independently): corner cell = classical
Selberg integral; 2/15 = 1 − 2/b₀ = exactly the Guth–Maynard record's
shadow — the restricted pipeline demands windows only strictly above it.

GATES before canon fold (audit launched, wf s21-audit): adversarial audit
of S2 §1.2(a)–(e) + S2-2; then C2 (partial-orbit census — only checkpoint
with conceivable analytic content), then C1/C3/C4/C5 (W-GEN-STRAT
write-out). Horde prompt (DH-pow) in x-free form (q ≥ (qT)^κ) is well-
posed — issue AFTER the audit. Ranked: R1 audit→fold, R2 thin-wedge probe
via FB-2 coset dial, R3 Summit-1 at power conductors, R4 zone-II
insurance, R5 bank cliffs. Route A (ζ-DH-𝒲 direct) RETIRED if audit
passes. DIAL: b* = 30/13 unmoved.

## 75. ASSEMBLY CONDITIONALLY CLOSED AT FULL STRENGTH (two independent
## windows): P′_tw + DET-GRAM ⟹ b = 2 ON THE WHOLE STRIP; and the
## restricted-conductor complement lands EXACTLY on X^{2/15} — meshing
## with S2-1/(DH-pow) (2026-07-19; two external windows, 51m06s + 44m40s)

BOTH windows independently reach the same structure:
(1) THEOREM (A) CONDITIONAL FORM (both PROVED, given the two lemmas below):
Window 1: R ≪ X^ε(L²V^{−2} + X(L/V²)^{1/θ}) ⟹ b(7/10) ≤ max{2, 30θ/(9θ+4)};
ANY θ<1 beats 30/13; θ ≤ 2/3 gives b=2 on the WHOLE strip (gap analysis:
worst gap k=2; sup table (42)). Window 2 (sharper local-to-global, interval
scale U₀ = max(1,V²/q), L ≪ 1+X/V² intervals): b_θ(σ) = 2 for EVERY θ<1,
θ-dependence only in the constant C_θ = 1/(1−2^{θ−1}). Either way:
**θ = 1/2 ⟹ b = 2 on (1/2, 25/32). GATE 4 (full strength) IS CLOSED
conditionally — no partial-strength scenario.**
(2) BOTH refute the naive depth-density insertion for ADVERSARIALLY
selected W (concentration in a deep congruence class) — a real flaw in
our guidance — and BOTH replace it with a PROVED deterministic depth-
energy lemma (global form S_θ(W) ≪ X^θ R^{2−θ}, sharp; per-interval form
S_θ ≪ C_θ R_I Q_I). The engine survives, deterministically.
(3) THE TWO MISSING LEMMAS (identical across both windows, stated as
sharp standalone objects):
  • **P′_tw**: the twisted kernel bound |C∘_{A,A′}(v;h)| ≪ Q^{1/2+ε}2^{θr}
    uniform in the additive twist h — completion at τ = t_i−t_j ≠ 0
    produces h ≠ 0 modes; P(h=0) does not formally imply it. ≡ THE
    T1-TWIST OBJECT (internal strike running; R1's terminal lemma is
    already twist-tolerant — the linear coefficient is arbitrary).
  • **DET-GRAM** (NEW, now the last assembly link): detector-preserving
    local completion — Hilbert/Gram expansion with (a) off-diagonal
    B_ij = (M/Q^{3/2})Σ_ν ω_ν C∘(v_ν;h_ν), Σ|ω_ν| ≪ X^ε (no hidden
    power-sized mode count), (b) diagonal+involution operator bound
    G_diag ≪ X^ε·M·R_I using the exact diagonal profile + the v-multiplicity
    map from t_i−t_j. Completion-loss budget quantified: κ < 4(1−θ)/13
    for progress, κ ≤ (4−6θ)/15 for DH (θ=1/2 tolerates κ ≤ 1/15).
(4) **THE 2/15 CONVERGENCE** (window 2 §9): with the lemmas proved only
for primitive large-conductor characters, b_partial(σ,κ) = max(2,
b₀(σ)/(1+κ)), q = T^κ ⟹ b = 2 at σ=7/10 exactly when q ≥ T^{2/13} ⟺
**conductor ≥ X^{2/15}** — the SAME floor as S2-1/(DH-pow) (§74), derived
independently from the opposite end of the pipeline. If the S2-1 audit
passes, the principal-character complement is MOOT: (DH-pow) needs only
q ≥ x^{ρ₀}, and the assembly delivers b=2 exactly there. Both windows'
detector-length conversion re-verified (Δb = η(4σ−2)/(1−σ), y: 5/13 →
1/2, η = 3/26, Δb = 4/13 ✓).
REVISED MASTER CHAIN: model thm (banked) → P′_tw (striking) → DET-GRAM
(new front) → (A): b=2 on strip [cond. PROVED ×2] → (DH-pow) [S2-1 audit
running] → #9. DIAL: b* = 30/13 unmoved (all conditional). Verification
of both windows' internal steps + DET-GRAM attempt launched (wf assembly-
verify-detgram).

## 76. **BANKED: THE R1 PLAIN-PHASE THEOREM** (2026-07-19; wf r1-plainphase-
## verify: V1 proof audit clean + V2 zero violations in 4,764,435 exact
## values; verdict FABLE_R1_VERDICT.md)

THEOREM (BANKED): for F = (log(1+4X)−4X)/8, Q = 2^m, A ≠ A′ odd,
d = A′−A = 2^rδ, ALL v:
  |C_{A,A′}(v)| ≤ 2·2^{(m+r)/2}   — θ = 1/2, SHARP, uniform in v.
Strata: resonance s = v₂(v) = r bounded by √2·2^{(m+r)/2} (constant √2
PROVED AND ATTAINED) via the terminal quadratic-germ lemma
|Σ e_{2^n}(az²+2bz+4R)| ≤ 2^{(n+1)/2} (a odd, R ARBITRARY integral;
Δ_kΔ_ℓR ∈ kℓZ₂ proved); off-resonance C = 0 exactly for m−min(r,s) ≥ 4
(k=2 Taylor boundary survives with zero slack); sharpness |C| = Q/2 at
(v=0, A′=A+2^{m−2}); diagonal |C_{A,A}(v)| = Q/2 iff 2^{m−2}|v else 0.
Verification: exhaustive m ≤ 8 + stratified m = 10–18; global max ratio
exactly √2; §71 shallow table reproduced 2,832/2,832 (REFUTED-trigger did
not fire); two notational defects (N1 mod-2^m normalization, N2 η-
convention lock η = v/2^ρ) repaired — no mathematical gap. No Lean yet.
REUSABLE MACHINERY BANKED: rung-climbing identity F_s(1+2u_sZ) =
c_s−4Z+4F_{s+1}(Z); stationary numerator P(x) = 4dx²+d(1−4v)x−A′v with
exact valuations (r+2, r, s); Taylor control t+3k−3−v₂(k).
SCOPE (honest): plain-phase COMPLETE correlation only. Open interfaces
unchanged: P′_tw/T1-twist (strike running), kernel identification
(post-ι reciprocal-type), transference (DET-GRAM workflow + horde).
NO dial move. Banked-theorem count tonight: 2 (tied-leg model §72, R1 §76).

## 77. S2-1 AUDIT: GAP — fold DENIED; S2-1 unrefuted but a PRE-EXISTING
## SHARED DEFECT found in banked B1 §5.2 product census (ratio 4.92);
## §70 stands annotated (2026-07-19; wf s21-audit, 4 agents)

VERDICT: GAP, foldToCanon FALSE. Structure of the verdict:
(1) S2-1 SURVIVES all three adversarial audits UNREFUTED: A1 (core
§1.2(a)–(e)) PASSES at medium confidence (one wording repair owed at C4:
the ρ₀-partition of record replacing the false 2/15-split in §1.2(d)
bullet 1); A2 PASSES high confidence — the S3 evasion is GENUINE (v₂
floor derived two independent ways; S3's synthetic configuration damages
NO restricted cell; sup-over-configurations margin x^{−(9/13)(ρ₀+δ)});
S2-2 correctly scoped; the (iii) double refutation sound.
(2) FOLD DENIED because: A1 not high-confidence, AND A3 found that C2's
target display M_ε(N) = Ā_ε²·𝔖₂^{(P)}(N)(1+o(1)) inherits a
**PRE-EXISTING defect in the BANKED B1 §5.2 product-resummation**:
the product ∏λ_p is WRONG — Fermat primes {3,5,17,257} kill disjoint
v₂-rungs; true factor 0.124998 vs banked 0.615225, RATIO 4.92 (exact).
Defect is SHARED with the full grid (affects §70's chain equally); blast
radius CONFINED to the consumer mean-floor layer; the variance chain is
untouched. The restriction itself is census-neutral and mechanical.
(3) REPAIR PLAN (advances BOTH reductions at once; launched, wf census-
repair): replace ∏λ_p by 𝔖₂^joint in B1 §5.2 / CONSTANTS §2 / E9-CONC;
v₂-stratified mixture-Chernoff recount; re-derive (τ,ε,δ) + fat-class
floor; re-run Cor C residuals. Floor positivity ⟺ NC2-type no-pair-cover
via sealed NC2ˢᵖ(div 1536), pending the Summit-2 veterans'-object ≡ NC2ᵖ
definitional re-check. Then: C1/C3/C4/C5 write-outs + S2-2 separate audit
+ A1 re-adjudication to high confidence + prose amendments (S3 §0.4/§7
full-grid scoping; S2-2 "full tower" qualifier; canon cliff-list line).
(4) STAGED (not folded): RED-ε: #9 ⟸ (DH-pow), ε = 2/15+ρ₀+δ,
ρ₀ ∈ (0, 17/60), floor 2^i ≥ x^{ρ₀}, exponent (2+τ)(1−σ), NO ζ
hypothesis; x-free external form: q = 2^i ≥ (qT)^κ, κ ∈ (0, 17/60),
Σ*N ≪ (qT)^{(2+ϵ)(1−σ)}log^{A₀}. Both in FABLE_S21_VERDICT.md §§4–5.
Key numbers re-verified exact: (30/13)(13/15)=2; 8/25 corner scale;
0.615225/0.124998 = 4.92; 17/60 bound. §70 = reduction of record,
annotated with the shared census caveat. NO PUBLISHING — vault only.

## 78. **T1-TWIST REFUTED** — uniform-in-ξ square-root is FALSE on exactly
## ONE twist class (the cusp v₂(ξ)=ρ+2), where the diagonal 2/3-law
## resurrects; density-1 salvage BANKED at C=8; repair fork specified
## (2026-07-19; wf t1-twist-strike, 4 agents, unanimous + adjudicator-
## certified witness)

REFUTATION (certified): witness (A,A′,v,ξ) = (243, 245, 4, −248) (ρ=1):
|S_N| = 2^{2N/3} EXACTLY for 3|N (independent from-scratch evaluator at
N=12–18: 256, 0, 1024, 4096; extended to ALL N by P1's exact identity
ladder resting on symbolically-verified k₁ = 1953/63 = 31, k₂ = 245/3969
− 5/81 = 0). Ratio to C·2^{(N+ρ)/2} = 2^{N/6−1/2} → ∞. MECHANISM (both
provers, different routes): the twist descends the blow-up ladder losing
depth 2 per rung; at v₂(ξ) = ρ+2 it arrives ODD at the K₃ rung, forcing
odd-center recentering where the quadratic Hasse parity FLIPS (K₃^[2](odd
θ) is always even — s=2 vs s=3 prefactor parity); the repaired terminal
lemma hypothesis fails identically; Hensel gives a universal 2-adic AIRY
POINT θ* per germ; the descent regenerates the diagonal recursion
S_n = 4S_{n−3} ⟹ sup = 2^{(2N+ρ)/3}. The diagonal sharpness law is
SELF-SIMILAR: it reappears inside the twist family at exactly one depth.

SALVAGE BANKED (PROVED twice, P1+P2 independently, full exact case map):
• C = 8 on EVERY stratum v₂(ξ) ≠ ρ+2 (density 1 − 2^{−ρ−3}); exact
  vanishing at v₂(ξ) < ρ, = ρ+1, = ρ+3, half of = ρ; 2^{5/2} at = ρ.
• Fourier-frame facts: support 2^ρ·Z, ℓ²-mean over ξ exactly 2^{N+ρ}
  (PARSEVAL-FLAT — the cusp carries only its flat ℓ² share),
  autocorrelation decay thm, uniform fallback |S| ≤ 2^{3/2}·2^{(3N+ρ)/4}.
• Translated Hasse coefficient table + universal Airy point theorem.

CONSEQUENCE: P′_tw AS STATED (sup-normalized, uniform in h) is FALSE;
the assembly consumption must be re-normalized. THE FORK (next strike,
wf t1-cusp launched): (T1-cusp a) CUSP AVOIDANCE — show the actual
per-ball completion twists ξ_loc of the renormalized tied block never
hit v₂(ξ_loc) = ρ+2, or hit with multiplicity ≤ 2^{(N−ρ)/3−ρ/2} absorbed
by the diagonal envelope — strike TOGETHER with T1-depth (same valuation
bookkeeping, one level deeper); (T1-cusp b) CLASS-AVERAGED TRANSFER —
consume modes in ℓ² not sup: cusp density 2^{−ρ−3} + Parseval flatness
⟹ re-run DET-GRAM's (CD4) budget with ℓ²-normalized completion weights
(RMS over all ξ = 2^{N/2} ≤ target 2^{(N+ρ)/2} with 2^{ρ/2} room — the
ℓ² version holds TRIVIALLY on average; the question is purely whether
the consumption can be ℓ²-normalized). T1-ledger unchanged. Optional
T1-grade: close P1 §6.3's graded bound (measured exceedance tail
λ^{−3.5}). DIAL: b* = 30/13, c* = 2/15 STAND. Refutation count of
"decisive lemmas" now 3 (Theorem-M, J-iter branches, T1-twist) — each
time with a sharper excision; this one comes with a density-1 salvage
and a trivially-true ℓ²-averaged form.

## 79. ASSEMBLY MATH VERIFIED (salvaged W1, survived a network outage that
## killed 3 workflows mid-run); DET-GRAM + census + cusp-fork re-launched
## (2026-07-19; wf assembly-verify-detgram partial — W1+W3 completed)

INFRASTRUCTURE NOTE: a transient API outage (ENOTFOUND) killed 3 workflows
mid-flight (cusp-fork all-4, census-repair all-4, assembly W2+adjudicate).
Main loop unaffected. W1 (assembly verification) + W3 (master chain)
COMPLETED and are on disk; all three runs re-launched via resumeFromRunId.

W1 VERDICT (FABLE_ASM_W1.md, fail-closed, exact-Fraction throughout):
every recomputable assembly component VERIFIES, most EXACTLY. Specifically:
• Depth-energy lemma PROVED both forms, sharp, constant C_θ = 1/(1−2^{θ−1})
  exact; per-interval linearization S_θ ≪ C_θ R_I Q_I confirmed (the engine
  of the all-θ result).
• Local-to-global three-case subdivision PROVED; and the BONUS CHECK is the
  headline: **DET-GRAM + per-interval depth-energy ⟹ R_I ≪ X^ε M²V^{−2}
  for EVERY θ < 1** ⟹ window-2 route P′_tw + DET-GRAM ⟹ b = 2 on the strip,
  reconstructed end-to-end, PROVED-conditional.
• Insertion arithmetic EXACT: b(5/13,7/10)=30/13, b(1/2,σ)=2 ∀σ, η=3/26,
  Δb=4/13, 30/13−4/13=2; both class terms ≤ X^{2(1−σ)} incl. σ→1/2⁺.
• Window-1 (39)/(42) tables EXACT (b₂(7/10,θ)=30θ/(9θ+4); b_k≤2 ⟺
  θ≤k/(k+1); k=2 worst; 45/58 crossing at 480/221 — all exact).
• Completion budget (53)–(55) rederived from ONE mechanism, no free param:
  progress κ<4(1−θ)/13, DH κ≤(4−6θ)/15, θ=1/2 ⟹ κ≤1/15. Exact.
• NAIVE DEPTH-DENSITY REFUTATION CONFIRMED with explicit adversarial W
  (15.9× breach at j=12) — the deterministic lemma absorbs exactly it.
• 2/15 CONVERGENCE is GENUINE (not numerology): the consumption-side
  κ=2/13 ⟺ q≥X^{2/15} and the S2-1 floor BOTH reduce to b₀(1−2/15)=2.
TWO AUDIT-TRAIL GAPS, both MOOT in the consuming chain: G1 (window-1
class-II blocks M∈(X^{1/2},X^θ) for θ∈(1/2,1) — window-2 route subsumes;
θ=1/2 unaffected); G2 (b_partial standalone needs conductor-restriction
from the start — exactly what (DH-pow) provides). Standing condition:
k=O(1) needs class-I N≥X^{δ₀} (standard detectors: k≡1).
NET: the assembly is now VERIFIED conditional on {P′_tw, DET-GRAM} — the
b=2 headline at θ=1/2 is clean. Only the two kernel-side lemmas remain
(P′_tw refuted-at-cusp → cusp-fork repair; DET-GRAM → re-running). DIAL:
b* = 30/13 stands.

## 80. DET-GRAM ROUND 1: my raw-sum formulation REFUTED/GAP by four
## independent windows — convergent diagnosis; twisted diagonal profile
## BANKED; the real object is the TRACE-KERNEL bridge (2026-07-19)

FOUR external windows (27m54/35m21/28m40/38m40), unanimous structure:
(1) ASSEMBLY ALGEBRA given valid (G1)+(G2): PROVED ×4 (matches internal
W1). The failure is entirely in my formulation of the completion.
(2) RAW-POISSON ROUTE DEAD (proved, not opinion): direct Poisson/Mellin
on the Dirichlet-polynomial pair sum gives prefactor M/Q (NOT M/Q^{3/2}),
produces ONLY the additive dual h (NO shift v — multiplicativity cannot
create translation), and has mode mass ≫ Q/M ALREADY AT τ=0 — the
interval condition |τ| ≤ V²/q caps nothing (τ=0 always admissible).
Explicit admissible corner q=X, M=X^{1/2}: κ = 1/2 ≫ 1/15 budget.
(3) COUNTEREXAMPLES to the per-interval bound R_I ≪ X^ε M²V^{−2} as
stated: (a) V ≈ RMS: L=1/b_n=1 (and c_L with L ≤ X^{1/15} via primes),
q = X = M², Paley–Zygmund/orthogonality ⟹ R_I ≫ q^{1−η} vs claimed
q^{1/2+ε}; (b) Gauss-sum smooth factors e_q(n)+λe_d(n): |B_ij| ≍ q^{1/2}
vs claimed X^ε at r=1. CONSEQUENCES (constraints on any true statement):
scope restriction V ≥ M^{1/2+δ} is NECESSARY (application has V = M^σ,
σ ≥ 7/10 — fine), and the local bound needs a conductor/capacity term at
top-conductor corners (T=1, q=X) — which is precisely where the KERNEL
input must do work, not bookkeeping.
(4) SIGNED-b_n GRAM: Cauchy–Schwarz yields |b_n|²-weighted (not signed
b_n) entries; needs a positivity/factorization closure (2.3): w|b_n|² =
Σ_λ c_λ β_λ, Σ|c_λ| ≪ X^ε, β_λ in the detector class.
(5) **BANKED (window 4): THE TWISTED DIAGONAL PROFILE** — with the parity
involution χ_{A,0} ↔ χ_{A,1} (= ·χ₄), C^tw_{A,A}(v;h) = (−1)^{v/2}·
C_{A,A}(v;h): magnitudes EXACTLY the untwisted profile. The v₂(v)=1
block is PROVED harmless under any X^ε-mass completion. G1's sole
remaining item = the Q/2-spike weighted multiplicity (4.7)/(4.8):
Σ_{spike}|ω| ≪ X^ε Q^{1/2} R_I — needs the (t_i−t_j) ↦ v map.
(6) CONVERGENCE OF THREE INTERFACES: the missing transform that creates
the v-shift with a Q^{−1/2} IS the trace-kernel frame — K_A(m) =
Q^{−1/2}Σ* e_Q(A·ℓ(x)+m·x̄), whose m-completion Σ_m K_A·conj(K_B)·e(−mw)
imposes x̄−ȳ = w and solves branch-free (y = x/(1−wx)) with the
normalization built in. T1-ledger (kernel identification), DET-GRAM (the
completion), and the MW template (Prop 2→3 consumption) are ONE object:
**TK-COMP, the AFE/Voronoi bridge from detector pair sums to trace-kernel
pair correlations.** Corrected prompt issued. DIAL: b* = 30/13 stands.

## 81. TK-COMP (T1) REFUTED — exact conductor mismatch + the w=0 RIGIDITY
## THEOREM: post-Gram bridges are IMPOSSIBLE; the lemma is PRE-GRAM-LIFT
## (2026-07-19; external window 39m06s; fourth refutation, sharpest yet)

(1) CONDUCTOR MISMATCH (my prompt's error): L(s, χ_iχ̄_j) is DEGREE ONE,
analytic conductor Q_ij(1+|τ|) — NOT q²(1+|τ|)². AFE dual length is
Q(1+|τ|)/M. The degree-two conductor q²(1+|t_i|)(1+|t_j|) belongs to
L(s+it_i,χ_i)·L(s−it_j,χ̄_j), whose coefficients are the CONVOLUTION
Σ_{ab=n}χ_i(a)χ̄_j(b)a^{−it_i}b^{it_j} — NOT the Gram coefficients
χ_iχ̄_j(n)n^{−iτ}. Passing between them = a pre-Gram lift, not an FE.
(2) **THE w=0 RIGIDITY THEOREM (exact, operator-theoretic)**: conjugating
the post-Gram multiplier by the FIXED trace frame U (Uf)(m) =
Q^{−1/2}Σ*f(x)e_Q(mx̄) yields a CONVOLUTION operator (matrix depends on
m−m′ only) ⟹ its Weyl expansion is supported ENTIRELY at modulation
w = 0 (HS-trace kills every w≠0: Σ_m e_Q(mw) = 0). So NO post-Gram
construction can produce a nonconstant shift w — all R² pairs land in ONE
fiber, the spike bound dies, (2.6) is tautological. The shift variable
can ONLY arise from t-DEPENDENT frames applied to the i- and j-vectors
SEPARATELY BEFORE the common n-coordinate forms — exactly the actual
Milićević–White ordering (AFE→shifted products→Poisson→trace functions
pre-diagonal; pair correlations post-Cauchy–Schwarz).
(3) Honest exact identities derived en route (reusable): the M/Q^{3/2}
appears genuinely via the Kloosterman-kernel double transform (1.25),
but with explicit ℓ²_h-mass φ(Q)^{1/2} per k-mode — net gain zero; the
quotient-FE bridge (1.10) has M/Q, w=0, mass Q(1+|τ|)/M. Both displays
now BANKED as no-go's. |b_n|²-closure gap is real: α_D(p) = −1 ∀p≤D ⟹
Σ|α_D| ≥ π(D) — equality-of-products bookkeeping is a genuine sub-problem.
(4) CONSTRUCTIVE SKELETON RETAINED (conditional, verified): target
aggregate Gram bound now precise — (3.2): G_I ≪ X^ε(MR + Q_I^{1/2}R^{3/2}),
Q_I = q(1+U) ⟹ R_I ≪ X^ε(M²V^{−2} + q(1+U)M²V^{−4}); global propagation
Σ_I q(1+U_I) ≪ X+V² ⟹ R ≪ X^ε(M²V^{−2}+X·M²V^{−4}); at σ=7/10 the
capacity term = X^{3/5} = X^{2(1−σ)} EXACTLY — tolerated with equality at
the worst corner (q=X, T=1, M=X^{1/2}); RMS scope respected. b=2 follows
from (3.2). THE NAMED LEMMA IS NOW **PRE-GRAM-LIFT**: t-dependent
unitary/tight-frame lift of each vector (b_nχ_A(n)n^{−it})_{n∼M}
individually — via the DEGREE-ONE AFE per vector (dual length
q(1+|t_i|)/M ≤ X/M ≤ X^{1/2}) — such that cross-inner-products expand in
C∘(w_ν;h_ν) with nonconstant w from the relative archimedean geometry,
off-cusp mass X^ε, cusp ℓ²-mass, spike bound, and |b_n|² mass X^ε.
CALIBRATION NOTE: unlike the tied-legs wall, the recurring failures here
are SPECIFICATION errors converging on the correct (MW) architecture —
the kernel content is banked; the plumbing is being forced, step by
step, into the known odd-p ordering. Corrected prompt issued. DIAL:
b* = 30/13 stands.

## 82. TK-COMP ROUND 2 (two more windows, 40m25+41m13): refutation
## 3×-confirmed — but the bridge is now MOSTLY BUILT; the final missing
## object is TF-LS, the p=2 TRACE-FRAME LARGE SIEVE (MW-Prop-3 analogue)
## (2026-07-19)

CONVERGENT (×3 with §81): degree-one conductor refutation; no τ↦w map
(mode-support proof: completion mode u = residue of n mod c, support
τ-independent, ≍N active modes); conditional capacity chain → b=2.

NEW PROVED CONTENT (banked):
(1) **ATOMIC CLOSURE (X4 closed for atomic detectors)**: c_{L1}c_{L2}
Dirichlet series = L(s,ψ)·Σ_{d,e}μ(d)μ(e)ψ([d,e])[d,e]^{−s} with
Σ1/[d,e] ≪ log³ — |c_L|² IS X^ε-mass detector-class. General K-layer
closure still GAP (equality-of-products, cross-coupled truncations).
(2) **EXACT ATOMIC COMPLETION**: B_ij = εη̄(M^{1−iτ}/(q√c))·Σ_{d,e}
(μμψ(r)/r)·Σ_v C(v)·Ω_{τ,M/r,c,q}(v) — exact, conductor-corrected
normalization M/(q√c); mode weights Ω explicit (5.1)/(5.3) with SHARP
masses: ℓ¹ ≍ c (τ=0, exact), ℓ² ≍ √c+c/√N. Unitary no-go: ∥ω∥₁ ≥
√(QH) — normalization can never fake the needed mass Q/M; the missing
M^{1/2}-ish factor must be arithmetic cancellation.
(3) **GAUSS IDENTITY**: K_A(m;q) = κ_A·χ_A(m) (|κ|=1) — the trace kernel
IS the character; hence the GL(1)-frame diagonal C_{A,A}(v) =
(q/2)(1_{v=0} − 1_{v=q/2}) exactly (pure spikes; NOTE: distinct object
from the F-phase diagonal profile of §80 — do not conflate).
(4) **DIAGONAL BLOCK DONE UNCONDITIONALLY**: G_diag ≪ X^ε(M+U)R_I via
the discrete mean-value theorem — no fiber map needed. (G1) is CLOSED.
(5) **INTERVAL-COUNT CORRECTION** (window B catch): the coarse count
L ≪ 1+X/V² FAILS at the top corner (gives b=3!); the true count
L ≪ 1 + X/max(q,V²) (= O(1) at T≍1) restores b=2. Propagation re-derived
with the sharp count: R ≪ X^ε(M²V^{−2}+X·M²V^{−4}) ⟹ b=2 at σ=7/10.
(6) **THE EXACT ASSEMBLY FAILURE PINNED**: entrywise P′ + honest mass
gives G_off ≪ X^ε·M·R_I² (8.5) — tautological. Already at r=0 full
conductor; depth-energy can't fix it. The saving must be AGGREGATE.

**THE FINAL MISSING OBJECT — TF-LS (trace-frame large sieve)**: upgrade
  G_off ≪ X^ε·M·R_I²   to   G_off ≪ X^ε( M·R_I + U·R_I + q^{1/2}·R_I^{3/2} ),
uniformly for the explicit Ω-weights — the arbitrary-set square-root
dependence that MW obtain via their large-sieve/Cauchy step over kernel
vectors (their Prop 3), NOT via entrywise pair bounds. Then (9.1)→(9.4):
R_I ≪ X^ε(M²V^{−2} + q·M²V^{−4}) ⟹ b = 2. Plus secondary: K-layer
closure (or atomic-only scope note). Everything else in the assembly is
now PROVED or banked. Prompt issued (TF-LS). DIAL: b* = 30/13 stands.

## 83. LEAN CORPUS PUBLISHED (user-directed, 2026-07-18 ~21:15):
## github.com/JENW1N/erdos9-lean-certificates — public, MIT. Scope:
## lean/ SOURCES ONLY (105 sorry-free files, toolchain, lakefile; .olean
## binaries excluded — all have sources). Ledger/FABLE/results corpus
## remains VAULT-ONLY per standing rule. README is fail-closed: states
## explicitly that no resolution is claimed, the analytic chain is NOT
## formalized, and the Lean kernel is the sole authority on what is
## certified. Update path: push to main from the lean/ dir.

## 85. CUSP FORK VERDICT: PARTIAL — refutation threat DEFUSED; winning
## route = MERGE of (b)'s proved frame + (a)-genre location lemmas;
## remaining = finite list R1–R6 (2026-07-18 ~21:20; wf t1-cusp-fork,
## 4 agents; FABLE_CUSP_VERDICT.md)

STRUCTURE: literal cusp avoidance (a1) DEAD — exact completion-support
law {0} ∪ {v₂(ξ) < N−v₂(len)} FORCES cusp presence on dominant shells.
BUT: (i) deep shells (ρ ≥ ε·log₂X) are PROVED closed by the banked C=8
theorem alone; (ii) on the model's dominant shells, every cusp hit lands
on the PROVED-ZERO branch (hits confined to v₂(x₀)=1; aligned balls
hit-free; edge multiplicity ≤ 2 vs threshold 36–144; every hit an exact
zero via branch parity k₁+τ_loc ≡ 2 mod 4 — 4/4 germs symbolic + 480/480
dynamic, pending the one-page R1); (iii) the AIRY CORE IS 2-ADICALLY
UNREACHABLE (proximity cap v₂(ξ_loc−ξ*) ≤ 4). (iv) Route (b)'s ℓ²-in-ν
consumption frame PROVED admissible AND fence-exempt (C6/(26a)/bent do
not fire — checked); Lemma F2.1 banks class-ℓ² at flat share × 2^{3/2};
unconditional absorption alone fails at the conductor floor (needs
σ ≥ 8/9 > 25/32) ⟹ closure via (W-flat) or the merge.

BANKED PERMANENTLY: deep-shell avoidance; (GL1)-(GL2) zero-twist
recentering group law; chart identity v₂(v_mod) = κ+v₂(v_phys)−2;
completion-support law; fence exemption + exact residual Q^{1/6}·2^{−7ρ/6};
floor-absorption criterion; full T1TWIST-salvage re-verification (witness
ladder to N=24, sharp off-cusp constant 4, exact Parseval frame).

REMAINING (finite, ranked): R1 branch-parity residue lemma (one page);
R2 ξ_loc valuation law write-out (near-mechanical; 4 germs × 2^20
centers, zero exceptions); R3 **T1-LEDGER = the genuine gate**: pin the
ι-quotient chart against the NEW sharper normal form a₂ = q_loc,
v₂(q_loc) = ρ+1 (not the bare a₂=0 germ); R4 pin DET-GRAM completion
shape (per-ball Shape-1 ⟹ route (a) alone suffices / Dirichlet Shape-2 ⟹
(b) carries the cusp) — NOTE: §81-82's external analysis says Dirichlet-
style packets for the RAW frame, but R4 asks about the PIPELINE's actual
per-ball completion — still open; R5 (only if Shape-2) W-flat + symbolic
cusp ceiling D2; R6 = now superseded in form by TF-LS (§82). R-strike
launched (wf r-strike). DIAL: b* = 30/13, c* = 2/15 stand.

## 86. TF-LS/PRE-GRAM-LIFT ROUND (4 windows, 60-75min each): ordinary
## HLS REFUTED sharp; geometry-only TF-LS REFUTED; K-layer closure
## DISSOLVED; the final object = POL-FRAME (MW short-moment polarization
## at q₁ ≍ V²/M) with exactly matching capacity (2026-07-18/19 night)

CONVERGENT REFUTATIONS (all four windows, mutually consistent):
(1) ORDINARY HYBRID-LS MECHANISM DEAD, SHARP: the dual coefficient
energy is X^ε·M not X^ε (Plancherel LOWER bound — genuine); row energy
Σ_j|B_ij|² ≍ qM at RMS (exact orthogonality computation, sharp); the
HLS+row-Cauchy route gives (qM)^{1/2}R^{3/2} / misses by M^{1/2}
((F)/(F')/(8) displays). Unitary transforms provably cannot supply the
missing factor (∥ω∥₁ ≥ √(QH)). Corner bookkeeping: intended route gives
X^{11/10} vs needed X^{3/5} at the top corner.
(2) GEOMETRY-ONLY TF-LS IS FALSE: coherent-column counterexample at
q = M, U = M^{2δ} (G_cross ≫ R² = M^{2+4δ} vs allowed M^{2+3δ}). The
large-value MEMBERSHIP |D_M| ≥ V must be used — V enters through the
SELECTION, not through U ≤ V²/q arithmetic.
(3) TRANSLATION-COVARIANCE RIGIDITY (extends Y1): even the PER-VECTOR
degree-one AFE, applied separately then paired, collapses exactly to
w = 0 ((3.2)-(3.6) exact). Any one-frequency translation-covariant lift
is dead; the shift REQUIRES a position-frequency (microlocal/wave-
packet), NON-translation-covariant transform. Also: literal conductor-
raising fails (induced kernels sparse+imprimitive, support density 1/L,
magnitude L^{1/2} — not P′-compatible).

NEW PROVED/DISSOLVED:
(4) **K-LAYER CLOSURE DISSOLVED**: detector removal BEFORE the Gram
pairing (Cauchy with Σ|b_n|²W ≪ X^ε M as the only detector input) makes
the coefficient-free (3.2) sufficient — Y4/equality-of-products is
BYPASSED, not needed. Open-lemma count drops by one.
(5) Banked: exact per-vector Gauss/AFE normalization (∥a_i∥² ≍ M,
N_i ≍ 1+Q_I/M); atomic dual masses M/r with lcm-closure X^ε total;
quadratic stationary fiber equation (≤2 preimages off the archimedean
diagonal); conditional consumption chain PROVED: (6.6)
Σ_{i,j}(Λ^off_ij)² ≪ X^ε R²/Q_I ⟹ G_off ≪ X^ε Q_I^{1/2}R^{3/2} ⟹ (3.2)
⟹ b=2.
(6) **THE MW CAPACITY MATCH** (the decisive positive signal): a MW-type
short local second moment must use q₁ ≍ V²/M (diagonal mass q₁M ≍ V²);
then #h ≍ M/q₁ = M²/V², #j ≍ Q_I/(q₁M)·M = Q_I/V², total (h,j)-capacity
= Q_I·M²/V⁴ — EXACTLY the compulsory capacity term of the verified
chain. The polarization scale is forced and consistent.

**THE FINAL OBJECT — POL-FRAME** (= (PG-Bessel), = "polarized conductor-
raising hybrid trace frame", = the p=2 port of MW's ACTUAL ordering:
AFE → SHORT LOCAL SECOND MOMENT at q₁ ≍ V²/M creating shifted products
χ(n+hq₁)χ̄(n) → Poisson → per-(t,χ) trace functions → Cauchy across
characters): a per-vector position-frequency lift with (i) nonconstant
packet-difference shift w_{ij,α,β} = w_{i,α} − w_{j,β}; (ii) off-cusp
mixed mass (6.6) [effective Λ ≪ Q_I^{−1/2}]; (iii) cusp coefficient-
energy share 2^{−ρ−3}; (iv) spike fibers ≤ 2 off the archimedean
diagonal; (v) capacity Q_I M²/V⁴; using the LARGE-VALUE SELECTION
essentially. P′ (banked) is the p=2 replacement for MW Prop 2; the
branch-free solve replaces their branch split; POL-FRAME is their
Prop-3 polarization. Prompt issued. DIAL: b* = 30/13 stands.

## 87. R-STRIKE ADJUDICATED: 3 OF 4 STRUCK (R1, R2, R4 CLOSED; R3 → ONE
## BIT). (CD4) critical path = the ε-computation ALONE (2026-07-20
## ~21:35; wf r-strike, 5 agents, FABLE_RSTRIKE_VERDICT.md +
## FABLE_R1_BRANCHPARITY / FABLE_R2_XILOC_LAW / FABLE_R3_LEDGER /
## FABLE_R4_SHAPE)

**R1 CLOSED — PROVED symbolically, no sampling.** Renormalization
identity Φ(2Y) = 2^{ρ+3}K₃(Y) gives τ_loc(x₀) = k₁(x₀/2) EXACTLY; with
k₁ mod-4 germ-invariance and P1 §0 parity (k₁ odd): k₁+τ_loc ≡ 2k₁ ≡ 2
(mod 4) for EVERY resonant germ/center/odd recentering ⟹ every cusp hit
an exact zero T(ξ_loc) = 0 (all N ≥ ρ+7). The §85 4/4+480/480 numerics
upgraded to a theorem. BONUS BANKED (Cor R1.2): Airy proximity cap
v₂(ξ_loc−ξ*) = ρ+3 EXACT, germ-uniform — old R5's proximity half
discharged unconditionally, regardless of any Shape-2 reactivation.

**R2 CLOSED — full ξ_loc valuation law PROVED on all of Z₂**, every
stratum, every ρ: cusp fibre EXACTLY {v₂(x₀)=1} (both inclusions);
class ρ+1 never hit; e ≥ 2 ⟹ ≥ ρ+3; aligned balls never source the
cusp; τ_loc mod-4 closed form. Exceptional set NOT a sampling gap:
exactly enumerated, confined to v₂ ≥ ρ+5, empty for ρ ≤ 2, off every
consumed class. (7,340,032-center evaluator: 0 failures — check on a
proof, not evidence.) Upgrades three F3 PROVED-numerics items.

**R4 CLOSED — STAGE-SPLIT (bookkeeping over quoted PROVED reductions).**
The completion is TWO objects at TWO stages: Stage α feeds (CD4) via
the ν=2 determinantal/K4/J-iter chain and its committed completion is
SHAPE-1 per-ball recentering (Shape-2 there fenced by 3 independent
proved mechanisms: AGENT2 §8 exceptional slice −F; C6/(26a); F3 §6);
the §81–82 Dirichlet packets are Stage β (b=2 strip assembly), NEVER
feed (CD4), entrywise-tautological per §82(6). F1-vs-F3 fork RESOLVED
(F3 governs α, F1's overshoot is β). R5 DEACTIVATED for (CD4) (named
Shape-2 trigger only, and its proximity half already dead via R1.2);
R6 superseded → POL-FRAME (§86).

**R3 NOT CLOSED — but collapsed to ONE bit.** Ball-wise half fully
PROVED (Thms R3.1–R3.4): exact normal form in EVERY candidate chart at
EVERY center — tail rows v₂(a_j) = ρ+2(j−3)−v₂(j) exactly (log ledger,
quintic gap 4, ≥3 digits slack — σ-ledger REFUTED ball-wise); a₂ =
q_loc law by stratum (e=0: ρ; e=1: ≥ ρ+2 forced, the cusp stratum —
R1 governs; e≥2: ρ+1 exact — the K₃-shield, sharper target VERIFIED
symbolically); full chart v₂(a₂^full) = ρ+1 uniform with exact leg
identity a₂^full = 2d + 16·q_loc; the deviations ARE the P1 rung table
(no stratum without a closing mechanism). 10,368 exact checks, 0 fail.
With R4 landed, R3's residual = **R3ε**: does the w₂-leg pair term
2d·z² survive the ι-quotient renormalization? ε=0 ⟹ tail chart ⟹
T1-LEDGER CLOSED, R1+R2+R3.1–R3.4 transport verbatim, gate (ii) paid,
(CD4) lands, dial question REOPENS. ε=1 ⟹ quadratic-dominated ⟹ would
CONTRADICT the triple-confirmed tied wall (NU §4) — flagged now so it
cannot be silently absorbed. ε=0 locked by wall-consistency + the
no-double-spend identification (the shallow-quadratic Gauss gain IS the
level-1 √Δ_stat gain the ν=1 criterion already spends) — but that is
CONDITIONAL, not a chart derivation. Fail-closed: OPEN.

**UPDATED REMAINING LIST (replaces §85's R1–R6): TWO items, disjoint
paths, both exactly specified.** Stage α/(CD4): R3ε — the one-page
ι-orbit chart computation (FABLE_R3_LEDGER §5(1): c = a+sd/2, y = c²,
m_s fractional-linear in y, push to y-torsor via the 2:1 square map,
/2^{ν′} renormalize, read k = 1..5 valuations; the QUINTIC slot alone
discriminates all three presentations). Stage β/b=2 assembly:
POL-FRAME (§86). Cross-consistency of the 4 deliverables verified (R1's
k₁-congruence reproduces R2's Cor 3 constants via an independent route;
no conflicts). Dial: b* = 30/13 at σ = 7/10, c* = 2/15 UNMOVED. NO
PUBLISHING — vault only.

## 88. CODEX BATCH 3 GRADED + INTERNAL TK-COMP ATTEMPT: all five named
## items touched, NONE closed; census defect triply certified; TK-COMP
## kernel half CLOSED exactly; LEAN HYGIENE INCIDENT — 5 defective files
## on the PUBLIC repo (2026-07-20 ~22:05; wf codex-audit-3+tkcomp, 9
## agents; FABLE_CODEX3_VERDICT.md + FABLE_TKCOMP_ATTEMPT.md)

GRADES: 8 submissions — 1 PROVED, 6 PARTIAL, 1 convergent-confirmation.
(1) Cusp leg (a), SOL2_TWIST_STRATUM_MAP: PROVED exact stratum map
(full-shell multiplicity iff ρ+2 < N−b; recentering never creates the
cusp; ρ+1 never occurs) — largely independent re-derivation of R1/R2
hours after §87 closed them (treat as confidence upgrade); NET-NEW:
block-length avoidance criterion + exact refutations of T1TWIST_N1
route-(ii) and TIED_TRANSFER. (2) TK-COMP (internal): KERNEL HALF
CLOSED EXACTLY — Theorem F (K_A = κ_Aψ_A; completed pair on v₂(w)=δ
with |C| = Q/√c; diagonal pure spikes), twice-certified, one erratum
fixed; TF-LS gap quantified to EXACTLY R^{1/2}; coefficient-free TF-LS
proved MONTGOMERY-HARD (forces DET-AMP restructure — independently
corroborates §86 POL-FRAME: V must enter through selection); tasked
dual-length refuted (degree-one conductor honest, concordant §81);
residue = single named corner (TK-short-corner). (3) Census: codex
recount agrees EXACTLY with our 0.1249981 (ratio 315/64 = 4.921875, now
certified THREE independent ways, Lean native_decide clean); repair
sharpened to exact closing criterion (4.3) + proved coprime-order floor
block; repair itself OPEN. (4) Level-3/gate C4: reduced to ONE fiber
bound (5.13) via unit-Hessian Hensel normal form; LCV ⟹ variance bridge
proved; C4 OPEN — their own numerics (fiber/L growing 1.31→5.74)
suggest (5.13) genuinely hard. (5) S2-1 checkpoints: C1/C2/C3
restriction+conjugacy halves closed EXACTLY; C4 conditional on DH-pow
(quantifier corrected: 0 < ρ₀ < 17/60; a 30/13-vs-15/13 mis-quote
caught); C5 conditional on item-3 floor. OFF-LEDGER: Erdős #10
triple-unit escape banked at ω ≤ 29 (NOT the claimed 31 — budget
accounting invalid for 8 masks).

**LEAN HYGIENE INCIDENT (public-repo integrity).** The sorry-free
convention took damage: FIVE files shipped to the PUBLIC repo
(github.com/JENW1N/erdos9-lean-certificates) FAIL real elaboration —
SOL2_JointCensusAlgebra (3 thms), SOL2_ReciprocalConicR16Audit (2
thms, unflagged by any prior audit), SOL2_ExponentFloorC2
(shiftedCollisionIff typeclass bug + vacuous romanoffTailSplit),
SOL2_TwistStratumMap (thm 1; one-line rw repair already verified),
AGENT4_WeightedCD8Consumer (self-reported). ROOT CAUSE: publication
check was a TEXTUAL grep for "sorry" — elaboration failures recovered
as sorryAx carry no literal string. All 5 re-confirmed failing by
fresh builds this session. RESPONSE (in flight): full 105-file build
sweep of the public repo (real builds, not grep) + repair-or-quarantine
workflow (fail-closed: no statement weakening; unrepairable ⟹ removed
from repo) + corrective commit with honest README note. LESSON BANKED:
"sorry-free" claims REQUIRE a build, exactly as cancellation claims
require the full object — the Theorem-M lesson, Lean edition.

DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED. Next-strike ladder
per verdict: TK-short-corner; fiber bound (5.13); quantitative joint-
survival along unbounded joint periods (criterion (4.3)); Milićević
p=2 fine print. NO PUBLISHING beyond the authorized Lean repo — vault
only.

## 89. FULL-PROOF ROUND (3 windows, 7-38 min): three complete conditional
## manuscripts; NO hole closed, dial unmoved — but 3 genuinely new
## items: the B6 MODULUS-PREFACTOR AUDIT, the FLATNESS DECOMPOSITION of
## the mass accounting, and two verified EXACT IDENTITIES (2026-07-21;
## graded fail-closed, audit workflow launched)

Mission: the full-conceptual-proof prompt (B1-B15 / D1-D14 / H1-H5).
All three windows produced honest conditional manuscripts: unconditional
density-zero NOT claimed; identical final shape (conditional theorem
from 3 interfaces: POL-FRAME mass accounting, quotient chart, census).

CONVERGENT CONFIRMATION (confidence, not progress): all three
independently re-derive the 2/15 threshold (all three routes), the
no-shallow-shift valuation lemma, the sharp-count Gram-to-large-value
algebra, the joint-census sum-vs-product repair with Fermat-prime rung
disjointness, and the MW ordering (one window checked it against the
actual Milicevic-White paper: shifted products BEFORE Poisson, correct).
Their independent "remaining list" = exactly our frontier. NOTE: their
missing items (PARITY-TABLE), (LEDGER), ball-wise chart are STALE — R1
+ R2 + R3.1-R3.4 closed those in-house hours earlier (§87); the windows
predate that context. True surviving intersection: (MA)+(CUSP) =
POL-FRAME mass accounting; the ε-bit of the chart (R3ε, in flight);
census numerics (in flight).

NEW ITEM 1 — **B6 MODULUS/NORMALIZATION AUDIT** (potential real
interface gap, the batch's most consequential find): the completed
shifted-product correlation lives at QUOTIENT modulus Q = q/q₁, while
P′/B6 is stated with q^{1/2+ε}. Without an explicit prefactor identity
C^comp_{ij}(w;h) = 2^{γ}·u·C∘_{A*,A*'}(w_loc;h_loc) (|u|=1, γ
explicit), B6 cannot legitimately be transported to the Gram kernel —
"a genuine normalization gap, not a cosmetic omission." MUST be checked
against the corpus's verified chain (is γ tracked in FABLE_MASTER_CHAIN
/ §86, or is this a real bug?). Audit launched.

NEW ITEM 2 — **FLATNESS DECOMPOSITION OF (MA)** (the crux, named): the
finite-fibre lemma (proved, both long windows): if frame coefficients
satisfy ℓ²-mass ≪ X^ε, ℓ∞-mass ≪ X^ε/Q_I (FLAT), and the spike
pushforward has fibres ≤ K=2 off the archimedean diagonal, then
Σ(Λ^off)² ≪ X^ε R_I²/Q_I follows. So POL-FRAME's mass accounting
reduces to: (i) ℓ∞-FLATNESS of the wave-packet coefficients (Parseval
alone CANNOT give this — a vector may concentrate on one cell; the
honest enemy is concentration), (ii) the fibre-2 bound (banked §86(5)
quadratic stationary equation — but dyadic nondegeneracy must be
checked: quadratic congruence mod 2^N can have many roots when the
derivative is even), (iii) coefficient-SIDE cusp share 2^{-ρ-3} (B5's
kernel-side Parseval flatness does NOT transfer by itself). Sharpest
statement of the last analytic object to date.

NEW ITEM 3 — **TWO EXACT IDENTITIES, VERIFIED** (one-line calculus
checks done this session): (a) F(X) = -X² + 8H₂(X) EXACTLY (plain
phase = quadratic ledger + tied germ, all orders — the F-normalized
form of the banked leg identity ℓ - 16H₂ = x - 2x²); hence the exact
two-leg form AF(X)-A'F(X-v)+ξX = 8(AH-A'H(·-v)) + dX² + (ξ-2A'v)X +
A'v². (b) The exact TRANSLATION CHART: F(c+u) = F(c) + uF'(c) +
F(ι_c(u)) with ι_c(u) = u/(1+4c) — all-orders, one line, complements
the banked rung-climbing chart. Plus the twisted stationary numerator
in closed form: AF'(x)-A'F'(x-v)+ξ = [2P(x) + ξ(1+4x)(1+4x-4v)] /
[(1+4x)(1+4x-4v)] — B4's P(x) with exact twist extension.

ALSO FLAGGED (scope conditions POL-FRAME must state): (α) saturated
regime V²/M > q — q₁ ≤ q/2^C not implied by stated hypotheses; needs
scope argument or separate (presumably easy) estimate; (β) atomic
H-cell floor when Q_I < V² — the capacity match holds in the maximal-
interval regime Q_I ≳ V²; shorter intervals keep the M²/V² floor
(belongs to the other alternative of the large-value bound — likely
benign, needs one paragraph). Audit checks whether either regime is
reachable in the actual detector ranges.

DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED. Vault only.

## 90. CREATIVE-ROUTE ROUND (5 windows, 51-60 min, free-form prompt):
## ONE new reduction (Johnson/spin), ONE candidate banked theorem
## (WEIGHTED depth-energy), ONE route-relevant trick (the 2A shear),
## FOUR convergent reformulations of the mass crux, TWO independent
## elementary routes with census caveats (2026-07-21; graded fail-closed,
## audit fleet launched; nothing closed, dial UNMOVED)

All five windows fail-closed and honest; none claims #9. Contents:

(A) **BOOLEAN TWO-SHADOW / JOHNSON-SCHEME REDUCTION — genuinely NEW.**
Reflect each dyadic block; no-borrow subtraction of 2^a+2^b = the
two-step down operator T_m = D²/2 on {0,1}^m; exact sl₂ decomposition
with explicit singular values τ_{ℓ,r} (3.13); low-spin sector PROVED
automatically harmless (O(m²/log⁴m)); dangerous high-spin subspace
exponentially thin (rel. dim ≤ exp(−c√m/log²m)). Missing lemma: prime
Johnson lower-tail (PJ) [⟸ L²-dispersion (JD) ⟸ spin-delocalization
(SD)]. UNCONDITIONAL inverse theorem: positive density of A FORCES
≫ m² high-spin Johnson energy. Also PROVED: Bourgain-type low-Walsh
vanishing does NOT imply the needed spin control (symmetric functions
= the ℓ=0 chain; exact low-Walsh-vanishing compatible with maximal
dangerous-spin norm) — a real architecture theorem. (PJ) = signed
prime-pair correlations over binary-digit-structured shifts — new
formulation, plausibly hard, connects to Romanov-type machinery.

(B) **THE 2A SHEAR (moving frame)** — potentially actionable for OUR
route: translating the r-th packet by u_r = 2A_r makes EVERY pair
difference v_rs = 2(A_s−A_r) with v₂(v_rs) = ρ_rs+1 — the tied-leg
resonant stratum of F3/B3 realized UNIVERSALLY by one global shear,
no pair-by-pair shift selection. Doubling is ≤2-to-1 ⟹ bounded
difference multiplicity m(v) ≤ 2R (deterministic, no W9 violation).
Plus operator-valued ambiguity/Moyal identity Σ_{v,γ}‖A_B(v,γ)‖²_HS
= L·E(B)² (exact) + sampled version ⟹ R^{3/2} from an R² kernel
budget by ONE global Cauchy. Gap: Sheared Completion Lemma (SC1-SC5)
— exact common-envelope factorization + capacity ‖Λ‖E·κ·L^{1/2} ≪
Q^{1/2}. AUDIT: does the shear commute with our completion structure
(GL1/GL2 recentering legality)? Could collapse POL-FRAME's stratum
bookkeeping.

(C) **WEIGHTED DEPTH-ENERGY THEOREM — candidate BANK** (strengthens
B9/F6 from indicator sets to arbitrary weights): the truncated 2-adic
Riesz kernel R_{θ,K}(a,b) = 2^{θ·min(v₂(a−b),K)} is POSITIVE
SEMIDEFINITE (expansion 2^{θv} = 1 + (2^θ−1)Σ_k 2^{θ(k−1)}1_{a≡b mod
2^k}; each congruence Gram PSD) ⟹ via PSD-Cauchy + layer-cake: for
ANY x_i ≥ 0, Σ_{i,j} R_θ(A_i,A_j)x_ix_j ≪_θ X^θ(Σx)^{2−2θ}(Σx²)^θ;
at θ=1/2: Σω_ij x_ix_j ≪ R^{1/2}Σx². Orchestrator spot-verified the
PSD expansion and the exponent algebra inline — full audit in flight.
Consequence (endpoint-factorable reduction): |E_ij| ≤ Q^{1/2}ω_ij
√(μ_iμ_j) + Σμ_i ≪ R ⟹ the R^{3/2} term. Packet-transform budget
Σ‖z_i‖² ≪ (Mq₁/V²)R ≍ R PROVED (Parseval) — the BUDGET is not the
gap; endpoint factorization is.

(D) **FOUR-WAY CONVERGENCE ON THE MASS CRUX** (with §89's flatness
decomposition = five): (i) flatness+fibre-2 (§89); (ii) Moyal common-
envelope (B above); (iii) endpoint-factorable masses (C); (iv) Lp
valuation-mass interpolation (Hölder vs F6-θ: pairwise-flat θ=1/2
endpoint sup m_rs ≪ X^ε; Hilbert-Schmidt θ=1 endpoint Σm²_rs ≪ R²);
(v) COLUMN-ENERGY identity: Σ_{r,s}m²_rs = E_x(Σ_r|u_r(x)|²)² — the
HS endpoint IS a column-energy bound ≪ X^εR² (Jensen floor R²; the
ordinary large sieve gives MR² — W6's loss IS column-energy loss);
sufficient: sup_x Σ_r|u_r(x)|² ≪ X^εR. (vi) O(1)-TENSOR normalization:
dividing the short moment by the ACTUAL |D_r|² gives two-position
tensor ‖T_r‖₂ ≤ φ(q₁)B²/V² = O(1) at q₁ ≍ V²/M — "the M^{1/2} loss is
not present before a many-to-one completion collapse." ALL formulations
agree: budget fine, crux = preserving factorization/flatness THROUGH
completion. Canonical form for the spec: the column-energy bound.
Synthesis task launched: prove equivalences, produce THE definitive
crux statement.

(E) **TWO INDEPENDENT ELEMENTARY ROUTES** (both census-gated): (i)
lacunary Barban-Davenport-Halberstam: R_m(n) vs renormalized local
model M_{m,z}; diagonal/prime-power/mod-3-fluctuation cleanups PROVED;
gaps = distinct-shift covariance + LOWER-TAIL census for μ_z. (ii)
opposite-scale Fourier: low/high 2-power blocks, multiplier LH with
EXACT moments ‖LH‖₂² = S², ‖LH‖₄⁴ = (2S²−S)² (no additive-energy
defect, proved); gaps = transverse prime-restriction + quantitative
growing-modulus census. COMPOSITIONAL FINDING (both routes,
independently): F1's pointwise no-covering does NOT imply the
lower-tail census — positivity at every finite level is compatible
with exponentially small values on positive proportion. DIRECTLY
RELEVANT to our census-repair framing (floor positivity ⟺ no-pair-
cover is the QUALITATIVE half; the QUANTITATIVE margin is extra
content — matches criterion (4.3)).

INTERFACE FLAGS raised (audit in flight): (α) diagonal (M+U)R vs
F7's MR — compose iff U ≤ M or U² ≪ Q_I R_I; check actual block
ranges. (β) trace-parameter identification 2^{N_I}Δ_I ≪ Q_I — audited
in corpus? DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED. Vault
only.

## 91. FULL-PROOF ROUND 2 (2 windows, 54-70 min; one pasted twice):
## convergent conditional manuscripts; TWO new flags — the SHIFT-ZERO
## BLOCK interface (potential circularity) and CUSP-ANNIHILATION via
## the tie law (2026-07-21; nothing closed, dial UNMOVED)

Both windows: honest conditional manuscripts, PF+CHART+CENS ⟹ density
zero, unconditional graded OPEN. Convergent re-derivations (further
confirmation, not progress): F = 8H − X² exact identity (≡ §89's
F = −X²+8H); the q₁/Q_I coefficient × Q_I/q₁² capacity ⟹ 1/Q_I mass
algebra (§86(6)); quotient periodicity mod q/q₁; the coefficient
interface ("B12 does not permit erasing shifted detector products
without the pre-Gram map"); the proper-divisor ceiling + RMS-corner
scope flags (§89); H5 closed (near-1/2 edge + conductor split); MW
ordering re-checked against the paper. The 25-page window-2 manuscript
(compiled PDF, clean grades, Hypothesis 5.4 = the cleanest statement
yet of the required pre-Gram representation with O(X^{-100}MR_I)
error) is the best release-path draft to date.

**NEW FLAG 1 — SHIFT-ZERO BLOCK (potential circularity; audit
launched).** Window 1 isolates: after polarization, the h = 0 / w = 0
completed block is a MATRIX quadratic form V^{-2}a*(B∘S(0))a on the
length-M² tensor object, needing ≪ X^ε(M+U)R_I — and claims banked
B10 (the SCALAR diagonal i=j discrete mean value) is not explicitly
identified with it. Danger: by W4/D8, w = 0 is exactly where every
post-Gram lift collapses — if the w = 0 block of the polarized frame
itself needs a Gram-type bound, the polarization could be partially
CIRCULAR at that block. Must determine: is B∘S(0) PSD/Schur-tractable
from banked inputs (B10 + B12 + orthogonality), or is this a real new
lemma? AUDIT IN FLIGHT.

**NEW FLAG 2 — CUSP ANNIHILATION VIA THE TIE LAW (sharpening).**
Window 2's Lemma 6.3: for L = ξ − 2A'v (the F-side linear slot from
the two-leg identity), exact term-domination + unique tie: v₂(ξ) =
ρ+2 ⟹ L = 2^{ρ+2}(u − A'η), and v₂(L) = ρ+3 ⟺ u − A'η ≡ 2 (mod 4).
Once the chart identifies u − A'η with k₁ + τ_loc, the BANKED branch
theorem (R1, §87: k₁+τ_loc ≡ 2 mod 4, every cusp hit an exact zero)
ANNIHILATES every forced cusp term — making the coefficient-side cusp
share (PF-3 of the flatness spec) UNNECESSARY on the forced branch.
If the audit confirms the identification, PF-3 shrinks to unforced/
averaged cusp content only. AUDIT IN FLIGHT (checks against R1/R2
deliverables + the ξ_loc law).

Minor: window 1 flags a B15-normalization ambiguity in MY prompt
(reading B15 as a standalone full-family theorem would make POL-FRAME
redundant) — prompt artifact, B15 is the class-I/powering component
only; noted for future prompt hygiene. DIAL: b* = 30/13 at σ = 7/10,
c* = 2/15 — UNMOVED. Vault only.

## 92. CREATIVE WINDOW 6 (74 min): W-tricked census route — one-prime
## census FULLY controlled, mod-15 factor-3/2 marginal-overcount
## CERTIFICATE, exact joint-vs-product Parseval split (2026-07-21;
## census-side inputs fed to the census-repair thread; dial UNMOVED)

Independent route: W-tricked second moment (R_X vs parity-normalized
local model M_X), reduction PROVED: lower-tail census (LC) + L¹ prime
discrepancy (PD1) ⟹ density zero; BLBDH (binary-lacunary W-BDH second
moment) ⟹ PD1; diagonal PROVED negligible via exact binary additive
energy 2L²−L. CENSUS CONTENT (the valuable part): (1) ONE-PRIME CENSUS
CONTROLLED UNCONDITIONALLY — subgroup pair-sum energy Σρ_p² ≤ 1/p +
4p/d_p³ (Gauss-sum proof), Σ_p 1/d_p³ < ∞ (2^d−1 divisor count),
finite-L approximation ‖ρ_{p,L}−ρ_p‖₁ ≤ 2d/L, and LOWER-TAIL
TIGHTNESS of the marginal product (Chebyshev over CRT-independent
one-prime log fluctuations, uniform in z = L^κ, κ < 1/2); prime-
modulus spectral tail summable. (2) EXACT JOINT-VS-PRODUCT PARSEVAL
DECOMPOSITION: marginal product and true joint census agree EXACTLY
on singleton-prime Fourier supports; the discrepancy is confined to
supports with ≥ 2 primes (display (13.4)) — the census problem IS the
multi-prime compatibility of exponent residues, now spectrally
isolated. (3) MOD-15 CERTIFICATE: at n ≡ 0 (mod 15), joint survivor
fraction = 1/4 vs marginal product 3/8 — EXACT overcount factor 3/2
on a density-1/15 class (ord₃(2) = 2 divides ord₅(2) = 4 — shared
exponent residues); tiny sibling of our Fermat-prime 315/64 defect,
independently re-derived. Remaining gaps: CJ (composite-joint
comparison with a uniform constant K — Prop: CJ ⟹ LC) + BLBDH. Also
an INTERPRETATION GAP flagged on F1's scope (my prompt's wording;
B1's actual scope is the certified class — prompt hygiene, again
convergent with the census-caveat finding of §90). All census items
routed to the census-repair thread (FABLE_CENSUS_CAVEAT.md input).

## 93. §89-BATCH AUDIT ADJUDICATED (wf fullproof-batch-audit, 5
## agents): 4/4 audits ACCEPTED — B6 flag = PROMPT-ARTIFACT (corpus
## CLEAN); flatness spec REPAIRED and banked as POL-FRAME v2 (windows'
## literal PF-1 REFUTED-as-stated); ALL FOUR exact identities BANKED;
## saturated regime REAL with edges CLOSED, interior open = POL-SAT
## (2026-07-21; FABLE_WINDOWBATCH_VERDICT.md; 15 bank entries WB-1..15)

(1) B6 MODULUS FLAG RESOLVED: PROMPT-ARTIFACT. The verified chain
consumes only the frame-mass statement (6.6) at Q_I = q(1+U); the
proved template consumes pair bounds at the quotient-derived pair
modulus with Q₁^{-1/2}, φ(q₁), 2^{η/2}, 2^δ ALL explicit; the only
q-modulus P′ consumption sits on the dead ASM_W1/DETGRAM branch. My
compressed spec mis-stated the banking status and modulus symbol.
Surviving rider banked: POL-γ = the explicit transport display
C^comp = 2^γ·u·C∘_loc as a named POL-FRAME clause. §86 gets 2 errata
(the "P′ (banked)" line — MASTER_CHAIN §4 L1 is OPEN; a "#j" typo).
(2) FLATNESS SPEC: FABLE_POLFRAME_SPEC2.md = spec of record. BANKED:
exact coefficient displays (PF-C)/(PF-∞) with smooth-atom flatness
EQUALITY + capacity re-match; **Theorem PF-2a + (NDG)**: fibre ≤ 2
with exact dyadic nondegeneracy v₂(Ψ′) = ρ+1, twice-certified —
upgrades §86(5) from assertion to theorem. FINDING: the windows'
LITERAL PF-1 hypothesis pair is REFUTED-AS-STATED (vacuous for all
σ > 1/2 by pigeonhole) — survives only in repaired band-relative
form. D11 violates PF-1 and ONLY PF-1 (decomposition consistent).
(3) IDENTITIES BANKED: E1 (F = −X²+8H₂ = F-normalized leg identity) +
affine two-leg corollary; **E2 translation chart** F_s(c+u) = F_s(c)+
uF_s′(c)+F_s(ι) — all s, all centers, strictly refines GL1-GL2, NEW
CITATION OF RECORD for recentering; E3 twisted stationary numerator
(P identical to §76, ξ-slot at exactly v₂(ξ), R2 law reproduced); E4
ballwise form + Thm E4.1: A′β²−Aα² = d + 8q_loc, v₂ = ρ UNIFORM, with
the ρ-vs-ρ+1 consumption fence BANKED. Verifier: 4041/0 checks + fresh
adjudicator verification (order-40 series, 3 new germs mod 2^14, 200-
point interpolation) — 0 failures.
(4) SCOPE: regime (α) saturated = REAL-CASE, WORSE than flagged
(three-way consistent thresholds; floor-generic only for σ ∈ (19/30,
25/32]); EDGES CLOSED UNCONDITIONALLY (Lemmas S1: μ ≥ 1; S2: μ =
1/2+o(1) — the binding configuration (7/10, X^{1/2}, X^{2/15+})
closed θ-free); interior μ ∈ (1/2,1) OPEN = **POL-SAT** (worst
unconditional deficit X^{3/20} at (7/10, 5/8)); the windows'
"presumably easy" REFUTED. Regime (β) atomic floor: benign (vacuous
at U₀-intervals; case-1 truncation covered by the M²/V² alternative;
one restatement paragraph owed).
UPDATED POL-FRAME v2 FRONTIER (replaces §86's one-liner): PF-1
detector half (lcm-closure page); fibre-composition + intermediate-δ
+ tie-stratum ledgers; **PF-3b = §78 fork (b) ℓ²-normalized
consumption (deepest)**; fibre-Cauchy re-run with the (1+U)/(1+|t_i|)
concentration ledger; POL-γ transport display; **POL-SAT** saturated
interior; PF-0(β) paragraph. DIAL: b* = 30/13 at σ = 7/10, c* = 2/15
— UNMOVED (unanimous). Vault only.

## 94. ROUND-2 FLAGS ADJUDICATED + PACKET-BOOTSTRAP WINDOW + THE
## JACOBIAN INTERLUDE (2026-07-21; FABLE_ROUND2_VERDICT.md; dial
## UNMOVED)

**§91 FLAGS RESOLVED (wf w0block-cusp-audit, both SUSTAINED, 0
conflicts):** Flag 1 (shift-zero circularity) DISSOLVED — h = 0 is
scalar/pre-polarization BY CONSTRUCTION (no i ≠ j coupling; the
window's "h = 0 ⟺ completed w = 0" conflation REFUTED); pair-level
w = 0 kernel VANISHES exactly off the sparse q₁-close band ((W0-VAN)
banked, adjudicator-certified incl. borderlines); NOT circular (needs
only (M+U)R-genre inputs, never (3.2)); residue = ONE new scalar GAP
**Lemma W0-SC** (SPEC2 §6 item 0-bis, below PF-1 in difficulty,
M^{3/5} room). Flag 2: tie law (i)-(iii) BANKED PROVED (+ germ-class
criterion, 300/300 + 15/15) but the identification u − A'η ≡ k₁+τ_loc
FAILS on exact witness germ (101,113,24) — LHS ≡ 0 vs RHS ≡ 2 mod 4
at every center; R1 intact; PF-3 UNCHANGED. META-LESSON (twice in one
round): window flags die at MIS-IDENTIFICATIONS gluing two
individually-proved objects — identifications need independent
verification even when both sides are certified.

**PACKET-BOOTSTRAP WINDOW (78 min) — one genuinely new structural
item: the WEAK-TO-STRONG GRAM BOOTSTRAP.** Self-detector trick: apply
the homogeneous value-conditioned count (R ≪ X^ε(BM/V² + B²Q/V⁴)) to
b = A*c and layer-cake ⟹ the FULL uniform F7 Gram bound for arbitrary
|c_ν| ≤ 1. If it survives audit, POL-FRAME needs only the value-
selected case. CAVEAT (the audit question): requires the weak count
for ARBITRARY detectors b (incl. b = A*c — outside the truncated-
Möbius class); flat packet phases γ = D/(√q₁|D|) (equal-modulus —
largeness spent into PHASES not amplitudes, complement of §90(vi));
adaptive packet-mass lemma = same crux. Also: signed spectral witness
(ℜc > 0 preserves support detection, imaginary parts free — exact
Rayleigh-quotient reduction on prime-shift covariance, distinct from
F2/F7) and the trivial-but-true GRH(2-power family) ⟹ #9 closure.
AUDIT LAUNCHED.

**JACOBIAN INTERLUDE (historic, non-#9):** John asked whether
Jacobian matrices could help and pasted a C³→C³ map. Verified
independently this session (two symbolic det routes, exact-rational
fiber, numeric FD, hand check): det J ≡ −2, EXACTLY three preimages
of (−1/4,0,0) — a NON-INJECTIVE KELLER MAP. Mechanism identified:
(σ,τ)-equivariance ((x,y,z)↦(−x,−y,z) / (a,b,c)↦(a,−b,−c)) forcing
orbit collisions over the τ-fixed plane {b=c=0}. Web search resolves:
this IS the counterexample to the Jacobian Conjecture announced by
Levent Alpöge 2026-07-19 (found with Claude Fable involvement) —
John's window reproduced the 48-hour-old result verbatim. Relevance
to #9: none direct (no bridge from polynomial automorphisms to zero-
density); the USEFUL Jacobian content is already load-bearing in our
program in 2-adic form (PF-2a = dyadic Jacobian nondegeneracy
v₂(Ψ′) = ρ+1; unit-Jacobian chart bookkeeping; W3's wall = the
Hessian-vanishing-mod-2 degeneracy). Lean sweep note: pass-2 dep
build failed (0/20 — Erdos10/ObstructionCertificate/StandaloneCore
fail standalone) + 3 new hard failures — sweep-completion workflow
launched; corrective push waits on it. DIAL: b* = 30/13, c* = 2/15 —
UNMOVED. Vault only.

## 95. CENSUS REPAIR CONSOLIDATED: **REPAIRED** — exact constant
## 65535/524288, ratio to banked EXACTLY 315/64; floor positivity
## SEALED by two independent mechanisms; blast radius CONFINED; the
## census gap of the RED-ε fold DISCHARGED, refold now gated by a
## 9-item work-list + one scope decision (2026-07-21; wf census-repair,
## 4 agents; FABLE_CENSUS_VERDICT.md; dial UNMOVED)

(a) RECOUNT EXACT (4 independent implementations): fresh order scan
re-proves rung inventory {3,5,17,257,641} (641|F₅; rung 4 vacant =
65537); Fermat block re-enumerated from scratch: min J = 65535/524288
= 0.1249981 UNIQUE at fingerprint class 65535|c; E_c[J] = 1 exact;
histogram head (16,1),(31,16),(32,240); banked value 20643525/2^25;
ratio banked/true = 315/64 = 4.921875 EXACTLY; pair form 15/32 vs
45/64 (the ×3/2 on mass 1/15 — the §92 mod-15 window certificate
independently confirmed at source). (b) FLOOR POSITIVE, TWO
INDEPENDENT GRADES: coupling-free mass form (mean-sup floor P ≥
0.1261; 11.0% of odd N at M ≥ 0.8·Ābar² = 8.0× the 0.0157 leak) AND
NC2ˢᵖ(div 1536) uniform floor (Summit-2 re-executed twice); ledger
176380+5760 = 182140 < 184320 with margins 2180/7940/14472. (c)
BLAST RADIUS CONFINED to the consumer mean-floor layer (R3 grep-
closure + independent Appendix-C closure; variance chain
independence verified). REPAIRED CONSTANTS OF RECORD: τ = 0.8,
ε = 0.2, c_F = 0.64, δ_total ≤ 0.0273 + certified 11.0% mass form
(banked τ = 0.8/0.0157 pricing REFUTED); members' census [0.2088,
0.2933]; dream-wall margin ×10. One new display note (R2 §4 Step 3
"6.8e-6" = bare 384^{-2}; boosted formula = sharper 1.756e-5;
fail-closed direction, no grade change).

**SCOPE (fail-closed, per FABLE_CENSUS_CAVEAT — the §90/§92 window
finding now OPERATIVE):** REPAIRED covers the FIXED-POOL consumer of
record (gating both §70 and RED-ε). The d(E9) = 0 arrow additionally
needs the OPEN growing-pool lower-tail census (4.3); default
fail-closed refold conclusion = explicit density BOUND d ≤
9.766·C_var + 0.0273 unless (4.3) closes via the CAVEAT §3.3
stratum-floor route (F_n(η) histogram probe first).

REFOLD WORK-LIST (before RED-ε): C1 constants re-run under corrected
§5.2; C3 K*_e cell-census write-out (v₂ argument done); C4
W-GEN-STRAT write-out with the MANDATORY ρ₀-split partition repair
(A1 §3.2, not the 2/15-split) + P5b/E7 edge naming; C5 consumer
constants at Ābar_e consuming R1 §4.4 verbatim; S2-2 separate audit
(+ "on the full tower" fold qualifier); A1 re-adjudication or
supersession; the (4.3)-vs-density-bound scope decision; prose
amendments §7.1-7.5; canon-maintenance blocks 4.A-4.I (4.I mandatory
NOW). REFOLD-PREP WORKFLOW LAUNCHED. DIAL: b* = 30/13 at σ = 7/10,
c* = 2/15 — UNMOVED. Vault only.

## 96. ROW-PARSEVAL WINDOW (45 min, novelty-directed): the rP-norm
## framing of the mass crux, the HADAMARD OBSTRUCTION (fixed-pair
## flatness provably insufficient), the ℓ^{4/3} weighted depth
## inequality + Minkowski vector-valued accounting (2026-07-21;
## audit pending access restore; nothing closed, dial UNMOVED)

CONVERGENT: PSD of the capped depth kernel 2^{min(v₂,J)/2} via the
congruence-Gram expansion — identical to §90(C)'s weighted-energy
theorem (already in audit; independent 2nd derivation = confidence).

NEW ITEMS (all graded PROVED by the window, audit owed):
(1) ℓ^{4/3} WEIGHTED DEPTH INEQUALITY: with D_I = sup_E |E|^{-3/2}
Σ_{E×E}κ (≪ X^{1/2+ε} by F6/B9), layer-cake + PSD-Cauchy + Hölder ⟹
Σκ_{rs}|x_r||y_s| ≪ D_I·log^{1/2}·‖x‖_{4/3}‖y‖_{4/3} — the 4/3
exponent FORCED by the R^{3/2} target; sharper than §90(C)'s form for
spread weights.
(2) VECTOR-VALUED MASS ACCOUNTING (kernel-first + Minkowski): apply
the κ-majorant per packet coordinate FIRST, then Cauchy over (ω,ℓ)
and Minkowski ℓ²(ℓ^{4/3}) ↪ ℓ^{4/3}(ℓ²) ⟹ |ΣΣ B^ω T^ω| ≪
D_I·log^{1/2}·‖B‖_rP·R^{3/2} — NO square-root loss in mode count;
everything reduced to the ROW-PARSEVAL FACTORIZATION NORM ‖B‖_rP
(inf over factorizations B^ω_{rs} = Σ_ℓ u_{r,ω,ℓ}v̄_{s,ω,ℓ} of
sup-row energies). W2-safe by ordering.
(3) THE HADAMARD OBSTRUCTION (architecture theorem — the campaign's
cleanest impossibility complement): a Sylvester Hadamard single-mode
tensor satisfies the STRONGEST fixed-pair bound Σ_ω|B^ω_{rs}|² ≤ 1
entrywise yet has ‖B‖_rP ≥ R^{1/2} (nuclear norm ‖H‖_* = R^{3/2} vs
‖UV*‖_* ≤ R·UV). ⟹ F5's fixed-pair Parseval flatness CANNOT alone
supply the mass accounting — an R^{1/2} loss (R^{3/2} → R²) survives
entrywise flatness. Exactly identifies where the banked facts do not
compose; upgrades §89's "concentration is the enemy" to a proved
separation.
(4) Fourier-product factorization lemma (row products through any
finite-abelian completion have ‖·‖_rP ≤ (Σ|α_ξ|/|G|)·sup‖f‖·sup‖g‖ —
NO mode-count loss; the structural reason the MW ordering should
work) + positive-definite localization (autocorrelation time-windows
preserve row factorization — directly relevant to POL-FRAME v2's
(1+U)/(1+|t_i|) concentration-ledger item) + unit packet energy at
q₁ ≍ V²/M (≡ §90(vi)).
(5) GAP = LPP (Local Parseval Packetization): the completed
coefficients are finite sums of Fourier-products of row packets with
diagonal energy ≪ X^ε·Q_I^{1/2}/D_I — mass-crux formulation #7, now
with a sufficient criterion (7.4)-(7.5) AND the Hadamard
impossibility complement bracketing it from both sides.

DISPOSITION: crux-synthesis deliverable (§90(D), still owed) MUST now
incorporate formulations (i)-(vii) + the Hadamard separation as the
impossibility fence. Audit owed: verify (1)-(3) symbolically/
numerically + reconcile with FABLE_WEIGHTED_ENERGY.md. DIAL: b* =
30/13 at σ = 7/10, c* = 2/15 — UNMOVED. Vault only.


## 97. CREATIVE-BATCH AUDIT ADJUDICATED 6/6 ACCEPTED — 25 BANK ENTRIES
## (CB-1..25); **(CE) ADOPTED AS THE CANONICAL POL-FRAME CRUX**; PF-1
## ELIMINATED; shear scoped to a normal-form bank; Johnson route
## banked-conditional (second front); BOTH interface flags resolved
## ZERO new gap; census (4.3) operative (2026-07-21; wf creative-batch
## resumed post-TCC; FABLE_CREATIVE_VERDICT.md + FABLE_CRUX_SYNTHESIS
## .md; dial UNMOVED)

**THE CANONICAL CRUX (CB-18), spec of record superseding all §90(D)
phrasings:** (CE): Σ_ω(Σ_{i∈W_I}|a_i(ω)|²)² ≪ X^ε·R_I²/|Ω| on the
cell set Ω = {(h,j)}, |Ω| ≍ (M²/V²)·max(1, Q_I/V²), unsaturated
consumed scope. WIRING THEOREM: (CE) + R1 (fibre composition +
intermediate-δ ledger) + R2 (KN kernel ℓ²-clause = §78 fork (b) +
POL-γ) + R3 (scope/POL-SAT exclusion) ⟹ (6.6) — with PF-1 NOWHERE
and PF-3a absorbed. Sufficiency lattice (CB-17): (v) ⟺ (iv)@θ=1 ⟺ HS
= (CE); PF-1/SUP/L⁴-uniform strictly stronger; L⁴ sandwich gap
EXACTLY R^{1/2} (= the §96 Hadamard fence); (iii) incomparable; D11
violates every sufficient node; (CE) = Jensen floor × X^ε, SLACK-FREE
(5 independent zero-slack confirmations). Cheapest new sufficient
surface: L⁴-uniform ‖a_i‖₄⁴ ≪ X^ε/|Ω| per row.
**BANKED HAUL (highlights):** CB-1..4 weighted depth-energy theorem
(PSD triple-derived; subset-uniform indicator form; Theorem W3 +
corollaries; B13-Cauchy shortened X^ε-free) — upgrades B9/F6. CB-9
SHEAR NORMAL FORM (one global frame resonant-normalizes every deep
pair, twist-free relative to the family, five-item twist ledger) —
but headline "eliminates stratum bookkeeping" REFUTED ×3: the shear
PERMUTES e-strata (census 2048/1023/1023) parking the clean bulk ON
the cusp stratum (sheared (243,245) = the certified witness germ!);
aggregate crux shear-INVARIANT (their own Moyal identity); frame-
level deployment breaks large-value membership (Y1 rigidity). CB-10..
14 JOHNSON ROUTE banked-conditional: full sl₂ skeleton re-proved,
unconditional inverse theorem, Walsh-blindness architecture theorem
(FWHT demo ratio 406.9); constants erratum (c₀ = 1/80 at δ ≥ 1/d);
(JD) heuristically endangered as stated — MANDATORY recentering to
(JD-HL) before any strike; a disjoint SECOND FRONT off the dial
chain. CB-15 Lemma BU closes SPEC2 item 4 in scope (FENCE: false at
general U). CB-16 column-energy identity exact. CB-19 currency
repair + W6 = M×flat-level identification. CB-20 Theorem IF-α:
U ≤ M ⟺ min(V²,X) ≤ qM on every consumed block — interface (α)
CLOSED (failure corner ⊆ POL-SAT, already open; zero new gap). CB-21
Lemma TP-1: 2^{N_I}Δ_I ≤ Q_I/q₁ ≪ X^{-δ}Q_I — interface (β) CLOSED
(residue = SPEC2 §3.5 + POL-γ, both already registered; zero new
gap). CB-22..25 census: (4.3) diagonal form CONFIRMED as target ×3
framings; E_c[𝒥_S] = 1 exactly for EVERY pool; stratum-floor lemmas
L1-L4 (fully-forced floor ≥ 13/384 bare / ≈0.0877 boosted);
certificate-reweighting NO-GO (Σ1/d_p = 563/384 > 1 exact). POL-FRAME
frontier now: (CE) + R1/R2/R3 riders + POL-SAT + POL-γ + W0-SC.
DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED. Vault only.

## 98. ERDŐS #251 CODEX-AGENT STATUS ADJUDICATED (wf e251-status-
## audit; FABLE_E251_VERDICT.md): compiling artifact DONE; resolution
## NOT CLOSE — one "lethal" open conjecture; TIED-LEG LEAN: 4 files
## sorry-free, L4 compile verification pending (2026-07-21)

E251 (the user's separate GPT campaign, 9 days, ~18M tokens): problem
= irrationality of Σ p_n/2^n (fixed-base case open; the 2026 Kovač/
ChatGPT note refutes only the variable-denominator variant). VERDICT:
(a) LEAN ARTIFACT DONE — all 111 files compile clean (serial build
2747/2747 exit-0 + direct root elaboration exit-0, SHA-pinned; 0
sorry/admit/axiom; kernel audits clean; 5 native_decide modules =
PROVED-numerics); honestly labeled CONDITIONAL in its own boldface.
(b) RESOLUTION: NOT CLOSE — unconditional content is structural/
negative (exact integral-carry rationality classification, ~20
equivalent interfaces, entropy no-go, countermodels, polylog
oscillation barrier); the SINGLE load-bearing gap =
PrimeHalfBlockConjecture, self-graded "Lethal: unproved and may be
false"; sharpest form = triple-character sums (χ₄/χ₈/χ₋₈ over three
consecutive primes mod 8) o(M) at moving modulus Q ~ log M, with
Shiu/Maynard/Lau proven insufficient; 9-day trajectory LATERAL
(equivalences + no-gos, zero unconditional prime-side input).
Statement-fidelity spot-checks 2/2 PASS. FLAGS: workspace git has
ZERO commits (9 days, no safety net); recommendation = git init +
point effort at the N1-triple-test target, possibly cross-pollinating
with our #9 character-sum machinery. TIED-LEG FORMALIZATION (§72
theorem → Lean): PARTIAL-pending — 4 files (Identities /
ParityPairing / TerminalLemma / FixedNCertificates, 944 lines) all
sorry-free, non-vacuous, statement-faithful vs FABLE_TIED_VERDICT §1;
all nine L4 numeric certificates independently re-verified in exact
arithmetic; L1-L3 have prior exit-0 runs; fresh 4-file compile
verification re-launched in background (prior attempts starved by
CPU contention). Honest coverage map: kernel-checked = I2/I3 scaling
+ integrality + L2 congruence core + L3 repaired counting + formal
refutation of the false global valuation claim + 9 fixed-N instances;
hand-proof only = I1, Gaussian evaluations, uniform-in-N descent.
DIAL: UNMOVED. Vault only.

## 99. ROW-PARSEVAL AUDIT LANDED: §96 claims 3/3 VERIFIED (one
## SHARPENED to equality, one ledger ERRATUM), and the TWO weighted
## depth-energy forms unify into ONE log-free LORENTZ MASTER
## INEQUALITY W4; LPP is the unique PHASE-SENSITIVE formulation;
## the R^{1/2} wall now has THREE proved incarnations (2026-07-21;
## FABLE_ROWPARSEVAL_AUDIT.md + FABLE_CRUX_SYNTHESIS.md §9; dial
## UNMOVED)

(1) ℓ^{4/3} inequality PROVED, explicit constant √2; PSD re-verified
EXACTLY in ℚ(√2) (Sylvester inertia — upgrades §90(C)'s rational-t
check); 12 adversarial configs certified, worst ratio 0.576 vs √2.
D_I ≪ X^{1/2+ε} conditional on banked (CAP) with a NEW FENCE: needs
2^J ≪ X (automatic at 2^J ≍ Q_I ≤ X).
(2) Vector-valued accounting PROVED with **ERRATUM to §96 as logged**:
"Minkowski ℓ²(ℓ^{4/3}) ↪ ℓ^{4/3}(ℓ²)" is direction-reversed AS AN
EMBEDDING (refuted at diagonal tensors); the inequality actually
consumed (‖·‖_{ℓ²(ℓ^{4/3})} ≤ ‖·‖_{ℓ^{4/3}(ℓ²)}, smaller exponent
outermost) is TRUE and the R^{3/2} conclusion STANDS; named rider KM
(per-mode κ-majorant uniform in ω). "W2-safe" flag owed on transcript.
(3) HADAMARD OBSTRUCTION PROVED AND SHARPENED TO EQUALITY: ‖B‖_rP =
R^{1/2} EXACTLY (balanced factorization U = HR^{-1/4}, V = R^{1/4}I
attains it); chain verified link-by-link incl. rank-L > R uniformity.
**W4, THE LORENTZ MASTER INEQUALITY (new bank):** Σ R_θ x_r y_s ≤
D_{θ,I}·Λ_{p(θ)}(x)Λ_{p(θ)}(y), p(θ) = 2/(2−θ), Λ_p = layer-cake
(≍ L^{p,1}); log-free; hereditary-(CAP) built in; indicator case IS
the definition of D (zero slack). §90(C)'s form = W4 ∘ Markov
embedding (constants recovered exactly); §96's form = W4@1/2 ∘ Hölder
(deriving the log^{1/2} as (log^{1/4})²). §96(1) ⟹ W3@1/2; converse
REFUTED (spike+spread witness, polynomial gap R^{1/4}).
**PHASE DIVIDE (new structural fact):** every prior crux node
(i)-(vi) is PHASE-BLIND (functional of |a_i|²); LPP/rP is PHASE-
SENSITIVE — Lemma HJ (Hadamard vs all-ones: identical moduli, γ₂ =
R^{1/2} vs 1) proves phase-blind ⇏ LPP; one-cell rank-one witness
proves LPP ⇏ {CE, PF-1, SUP, L⁴}. INCOMPARABLE both ways with all
§3.6 nodes. New conditional edge: SC-envelope ⟹ LPP-genre (SC = the
unique formulation straddling the divide). Hadamard kills NO
formulation (i)-(vii) — it kills the SHORTCUTS (F5-alone accounting;
any rP-from-modulus claim — auto-refutation rule; mode-Cauchy-only
routes, proved |Ω|^{1/2} loss). The R^{1/2} wall now has THREE proved
incarnations: L⁴ row-Cauchy sandwich (§97/CB-17), hybrid large sieve
M^{1/2} (W6/D10), and rP-vs-flatness (Hadamard). Canonical crux now
TWO-SIDED (FABLE_CRUX_SYNTHESIS §9.5): Side A = (CE)+R1/R2/R3
(phase-blind, minimal); Side B = LPP-genre via SC-envelope (phase-
sensitive). Numerics of record: 12 check families ALL PASS. DIAL:
b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED. Vault only.

## 100. JOHNSON ROUTE, WINDOW 2 (74 min): the W-TRICKED recentering
## done independently (= the mandatory (JD-HL) repair of §97), the
## RADIAL MODE KILLED VIA CITED LITERATURE (Drmota-Mauduit-Rivat),
## terminal band eliminated, gap collapsed to the MESOSCOPIC band
## (MJ) (2026-07-21; audit launched; dial UNMOVED)

Second Johnson-route window, substantially upgrading the banked
skeleton (CB-10..14): a complete conditional proof, F1(finite form
(3.2)) + (MJ) ⟹ density zero, with the gap now confined to the
mesoscopic Johnson band. Advances over the banked route:
(1) **W-TRICKED CENTERING** — centers at the local model β_W, not
the constant; PROVES the mod-3 defect exactly (limiting normalized
L²-mass 1/2048 of the constant-centered local model) — this IS the
(JD)→(JD-HL) recentering §97's audit made MANDATORY, implemented
independently by the window before seeing the audit. Quantile census
c_W(δ) (lower-(1−δ)-quantile of Γ_W, not the min) — W11-compatible.
(2) **RADIAL MODE (j = 0) DISCHARGED VIA CITED LITERATURE**: the
Drmota-Mauduit-Rivat local limit theorem for the binary digit sum of
primes gives the prime mean = 1+o(1) on every central Hamming slice
(|k−m/2| ≤ √(η₀ m log m)); with the mod-W slice equidistribution
(Lemma 4.1, generating-function/Cauchy bound, exponential saving) ⟹
radial contribution o_W(m⁴). FIRST TIME external literature
discharges a Johnson component.
(3) **TERMINAL BAND ELIMINATED**: j within H_m = m^{3/4}/log m of
terminal degree contributes ≪ H_m⁴·E|g|² ≪ m⁴/log⁴m (with E|g|² ≪ m
by Chebyshev/PNT); 3/4 is the exact largest exponent this input
allows. Diagonal O(m³) (one full power below target).
(4) **GAP = (MJ)**: the mesoscopic Johnson dispersion, 1 ≤ j <
j*(k) − H_m only — strictly sharper than (PJ)/(JD)/(JD-HL).
Arithmetic form: averaged cancellation of the W-tricked prime field
under binary exchanges 2^a−2^b and 2^a+2^b−2^c−2^d, created BEFORE
any completion (W4-consistent).
(5) Walsh-blindness SHARPENED: high Walsh degree can sit in Johnson
degree 0 (banked) AND degree 1 (NEW explicit witness (13.2)) —
low-Walsh control misses the first nonradial mode too.
(6) Single-prime local variance ≤ 1/(ℓ·ord_ℓ(2)), summable (2^t−1
divisor argument) + HONEST no-tensorization limitation (shared
exponent periods — convergent with our census findings). Proposes
the weight-frequency transform W_f(α,S) (Hamming-frequency × Walsh,
exact Parseval) as the needed 2D position-frequency object.
AUDIT OWED: DMR citation exactness + uniformity window (the
(log x)^{-1/2+ε} error vs the Gaussian floor at |Δ| ≤ L_m — η₀
smallness must suffice); Lemma 4.1's compactness constant; the
quantile-census interface to (3.2); Props 13.1/13.2; reconciliation
with CB-10..14 (does (MJ) supersede (JD-HL)? are §97's T1-T3 strikes
now partially discharged?). DIAL: b* = 30/13 at σ = 7/10, c* = 2/15
— UNMOVED. Vault only.

## 101. BOOTSTRAP AUDIT: **BOOTSTRAP-CONDITIONAL** — the weak-to-strong
## Gram bootstrap is an exact two-sided EQUIVALENCE (banked GB-1/GB-2),
## not a frontier reduction; the self-detector fires the D11 guard
## exactly (2026-07-21; FABLE_BOOTSTRAP_AUDIT.md; dial UNMOVED)

VERIFIED AND BANKED (GB-1/GB-2, exact constants 8, 32/9, 2, 4/3): the
value-conditioned count for ARBITRARY detectors b is EQUIVALENT to the
uniform F7 Gram bound (3.2)-aggregate — forward = the window's layer-
cake/self-detector algebra (fully re-derived, quadrature-certified,
b = A*c non-circular since the count quantifies over all b); CONVERSE
= two-line Chebyshev + Cauchy-Schwarz on the subsystem. So the
bootstrap CHANGES FORM, NOT STRENGTH. The corpus's chain genuinely
consumes arbitrary-c (3.2) (K-layer dissolution; TKCOMP (7.1)) — but
the c-quantifier was never the frontier: banked (6.6) ⟹ (3.2) is
entrywise-CS, automatically arbitrary-c. The bootstrap's hypothesis
contains the SAME wall: its bounded-b sub-case is verbatim TKCOMP
(7.2)'s hybrid per-interval Montgomery conjecture (value-conditioned
— value-conditioning alone does not evade W6). SPEC2 walk with
b = A*c: band-Parseval/PF-2/B10/B12/h=0 survive (‖b‖²-only); PF-C's
factorization, PF-∞/PF-1, PF-3a, fibre-Cauchy, flat-phase
normalization BREAK — b = A*c is an R²-point-mass dual, exactly the
D11/coherent-column mechanism (the SPEC2 §2.3 guard fires as
designed). D11 SATURATES both forms (consistent); coherent rows break
the count with constant exactly R. DIAGONAL CONSISTENCY: quadratic-
only count reproduces the banked (M+U)R half exactly (fixed point
B = 4MR) — the ENTIRE gap is the quartic term. RIDER: the bootstrap's
tight thresholds have q₁ ≳ M on the whole conductor floor q ∈
[X^{2/15}, X^{1/2}) — load moves INTO the open POL-SAT interior.
Separation hypotheses clean (subsets inherit). NET: frontier
unchanged ((CE)+riders / LPP; POL-SAT; R3ε; census-(4.3)); one more
confirmation that every road runs through the same wall. LEAN
FINISHER interim: 99/105 grades settled, 5 interval-witness builds
pending in background; final tally + corrective copy-in owed when
they land. DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED. Vault
only.

## 102. THE MOAT WINDOW (93 min): a genuinely NEW third-front reduction
## — moated rectangular shifts, same-b sector killed UNCONDITIONALLY by
## the classical sieve, exact primitive-character resolution, gap = ONE
## signed nonprincipal quadratic form (NTM) on the Postnikov domain
## (2026-07-21; audit launched; dial UNMOVED)

Structure: exponents in long block B = [1, L] × short block C =
[L+K+1, L+2K] (L ≍ log X, K ≍ log log X) separated by an EMPTY
VALUATION MOAT of length K+1 ⟹ exact two-shell difference census
(low/tied shell v₂ = min(b,b′) ∈ [1, L−1]; high/same-b shell v₂ ≥
L+K+1; NOTHING in the moat). PROVED unconditionally: (1) the entire
same-b (high-shell/coherent) sector is o(X L²K²) by the DIMENSION-TWO
SELBERG SIEVE + Chebyshev — the W6/D11-type coherent-column sector
PEELED OFF BEFORE any large sieve, by classical means; (2) exact
oversampled dyadic quadrature (Q ≍ X^{20}) + primitive-character
expansion: odd ratios VANISH (kernel even), primitive ratios VANISH
(conductor-drop 0 unsupported), nonprincipal ratios vanish unless
drop t ∈ [1, L−1] EXACTLY (the moat's purpose), principal sector
vanishes for j ≥ L+1 and is O(X^{-2}) below via oversampling; (3)
moat normal form: every surviving argument lands on 1+4Z₂ (the
POSTNIKOV DOMAIN — the surviving object lives natively in our tied-
block world; conductor drops = tied valuations); (4) admissibility at
W = 2 unconditional (no F1 quantifier debt — cleanest F1 interface of
any elementary route yet); (5) re-derivations: weighted Lorentz depth
energy (≡ W4 bank, convergent ×3 now), subgroup equidistribution.
GAP = **NTM**: ONE signed nonprincipal quadratic form (14.1) in
D_j(χ) = Σ g_X(m)χ(m) with tied conductor-drop kernels — narrower
than the F7 Gram problem in three proved respects (single arithmetic
coefficient vector, signed with cross-character/level cancellation
allowed, coherent+principal sectors pre-removed). TMD ⟺ NTM proved.
AUDIT OWED: quadrature degree bookkeeping; the primitive-only
expansion at 2-power moduli (Gauss-sum vanishing for imprimitive χ
incl. the f = 2^{j-1} edge); Lemma 13.2's large-sieve step; sieve
citation form; and the CROSS-POLLINATION QUESTION: does the moat
trick port INTO the main route (can a B×C exponent restriction peel
the D11/coherent sector of the POL-FRAME system unconditionally the
way it peels the same-b sector here)? DIAL: UNMOVED. Vault only.

## 103. PUBLIC LEAN REPO: CORRECTIVE COMMIT PUSHED (b6fc3db) — the
## honest final tally after the full fail-closed rebuild (2026-07-21)

Commit "Fail-closed corrective sweep: repair 7 files, withdraw 2,
disclose external deps for 6" pushed to
github.com/JENW1N/erdos9-lean-certificates. FINAL HONEST STATE: 103
files — 97 verified standalone from the repo, 6 verified against the
unpublished Erdos10 companion (disclosed); every file exit-0 with
sorry-free axiom prints on lean4 v4.19.0 + mathlib v4.19.0. Repairs:
4 proof-only (statements byte-unchanged); 3 with DISCLOSED statement
corrections (ExponentFloorC2 ill-typed-as-published CommMonoidWithZero
→ CommSemiring; WeightedCD8Consumer + R16Audit levelThree*
normalizations FALSE as published at E_i = 0 under x/0 = 0 — intended
nonzeroness hypotheses added, disclosed in README not silently).
Withdrawn: FullTorusGraphEnergyAlgebra (coefficient_sum_substitution
FALSE over ℕ, counterexamples n = 3..7) and
PhysicalCenteredCounterfamily (division in ZMod 16 — statement never
elaborated). README: Correction section + fixed verification
instructions (lake build covers only the root module — the original
instructions overstated). Root-cause chain fully documented
(grep-vs-build; pass-2 postmortem: lake env lean -o rejects
outside-root inputs + import-parser collapse; pass-3 topological
rebuild). Tied-leg formalization: 2/4 files compile-confirmed
(Identities, ParityPairing); FixedNCertificates + TerminalLemma
pending — novelties join the repo in a follow-up commit when all 4
confirm. Meta: the repo's history now MODELS the fail-closed
discipline publicly — defects found, disclosed, repaired or
withdrawn, never silently patched. DIAL: UNMOVED.

## 104. R3ε STRIKE ADJUDICATED: ε = 0 SOLE SURVIVOR but CONDITIONAL —
## T1-ledger stays OPEN; D1 absent (output-limit ×2), D3 REFUTED as a
## derivation (expected-answer-as-input caught), D2 numerics survive
## two adversarial passes; rich bank + sharpened 3-part D1 spec
## (2026-07-21; FABLE_R3EPS_VERDICT.md; dial UNMOVED)

ROUTE CENSUS: D1 (direct symbolic ι-orbit chart — the designated
discharger of the construction identification) has NO deliverable
(64k output-token failure twice). D3 (no-double-spend mechanism)
REFUTED as a derivation by its own audit: the spend is SUBSTITUTED
(2d for D₂ = 16b₁+64C₀²b₂) at the discriminating depth ρ+4; true
residual obeys a CENTER-FREE law, not q_loc (q_loc imported from
R3.4 = expected answer as input); the fold argument holds only on
the untwisted slice (tuned ξ = −D₁ regenerates the ρ+1 quadratic);
its 9,940 checks stratum-forced, zero discriminating power. D2
(spec-literal exact numerics) SURVIVES twice: ι-parity split PROVED
(A-character entirely ι-odd ⟹ descended phase d-term-free — NU §3(c)
as displayed algebra); flat landing (0,0,0,0,0) at v₂ = 2ρ+1
uniform (56 germ-runs, ρ ≤ 7); ε=1 signature ABSENT and structurally
excluded; NO circularity. BUT the BIT rides on the TOWER-LEVEL
IDENTIFICATION (is the chart's log-level kernel the pipeline's
operative level-1 object) — certified only by the Δ_stat fingerprint
(400 germs) + branch/m_s cross-lock; one misidentification flips the
same flat data to ε = 1. Two-route rule not met ⟹ ε NOT DERIVED;
pre-assigned "D2 alone = PROVED-numerics" OVERRIDDEN to CONDITIONAL.
No contradiction anywhere (no route landed ε=1/σ-dual; tied wall
untouched).
BANKED: the parity-split construction (twice audited); flat law (H)
v₂ = 2ρ+1 all slots; CORRECTED (I) law (rows flat at 2ρ+1+w₂,
w₂ = v₂(A+A′); original min-law REFUTED-as-stated) + theorem
w₂ ≥ 2 ⟺ ρ = 1; (K) σ-row = the BRANCH presentation (2nd independent
σ-exclusion); Δ_stat fingerprint family-wide; D3's identity layer
(polarization split, exact row laws slack ≥ 3, fold identities) +
NEW closed forms D₃−256C₀b₂ = −64dC₀³/(3u³) [ρ+6], D₄−256b₂ =
128dC₀²W²/u⁴ [3ρ+11] — the per-ball tied w₃ = w₄ structure IS the
b₂ fold-shadow system; refuter-lens meta-tool (stratum-forced
identities have zero discriminating power on consumption claims).
STILL OPEN: the B4 tower-level identification (sharpened 3-part D1
spec: reproduce the split symbolically; reproduce (H)/(K)+corrected
(I); pin the tower level via the derivative-vs-antiderivative
stationary dichotomy FROM THE PIPELINE'S OWN CONSTRUCTION) OR the
operational alternative (per-ball completed sum two ways, twist
included, spend = 2d derived with q_loc residual); ν′ underived;
twisted-fold behavior; the whole consequence chain (T1 closure →
transport → gate (ii) → (CD4) → dial-question reopening) pends.
D1-DISCHARGE WORKFLOW LAUNCHED (split into per-part agents to kill
the output-limit failure mode). DIAL: b* = 30/13 at σ = 7/10,
c* = 2/15 — UNMOVED. Vault only.

## 105. JOHNSON-2 ADJUDICATED: **(MJ) ADOPTED** as the second-front
## target of record (supersedes (PJ)/(JD)/(JD-HL)); theorem of record
## is TRIPLE-conditional (3.2)+(QF)+(MJ) ⟹ density zero — §100's
## two-hypothesis headline CORRECTED; 9 bank entries CB-26..34
## (2026-07-21; FABLE_JOHNSON2_VERDICT.md; dial UNMOVED)

Both §100 audits ACCEPTED, zero grade changes; adjudicator ran an
INDEPENDENT certificate (fresh code, fresh scales, all pass).
(1) DMR CITATION EXACT (grade CITED — primary PDF paywalled, sighting
owed for upgrade): Drmota-Mauduit-Rivat, Compositio Math. 145 (2009)
271-292, Thm 1, quoted verbatim via Harman JIS 15 (2012); uniform in
ALL K; error additive inside the bracket. UNIFORMITY WINDOW PROVED
(adjudicator re-derived): floor m^{-2η₀(1+o(1))}, relative slice
error m^{-(1/2-2η₀)+ε}; EXACT constraint **η₀ < 1/4** (nat-log
convention; (ln 2)/4 ≈ 0.173 under log₂; η₀ ≤ 0.17 safe either way);
empirical flip bisection 0.2450/0.1698 matches predictions; block
differencing supported, no main-term cancellation. Rider F-DMR: DMR
has NO mod-W conditioning — hybrid citation required if prime counts
get residue-conditioned.
(2) SPECTRAL RECONCILIATION PROVED AS A POLYNOMIAL IDENTITY:
λ_{m,k,j} = τ²_{j,k+2} = τ²_{j,m-k} (sympy) — the UP (I_k = ½U_{k+1}
U_k) and DOWN (T_m = D²/2) conventions CANNOT disagree anywhere;
CB-26 = citation of record, subsumes CB-11; j*(k) = min(k, m-k-2).
(3) THE RECENTERING CERTIFICATE (the gem): 1/2048 double-derived
(parity census AND ν_p-Euler routes) with the cross-identity
**1/2048 = (1/8)²·Var(μ₃) and E[μ₃²] = 33/32 = EXACTLY Window 1's
endangering HL average** — the W-trick removes precisely the
(JD)-killing variance; §97's mandatory recentering DISCHARGED on the
exact defect.
(4) **F1 INTERFACE + THE THIRD HYPOTHESIS (correction of record):**
(3.2) (J_W(r) > 0 for every odd squarefree W) is an INTERPRETATION-
GAP hypothesis strictly beyond the certified covering corpus (NC2
certified at finite periods; order-{9,18,36} frontier open) — stays
displayed. AND a third hypothesis **(QF)** [tail(W)/c_W(δ)² → 0
along the consumed W-sequence] is MANDATORY: the quantile chain
divides by c_W(δ)² against the Romanoff tail, and CB-22's two-value
counterexample PROVES (3.2) ⇏ (QF). THEOREM OF RECORD:
(3.2) + (QF) + (MJ) ⟹ density zero — TRIPLE-conditional. §100's
"F1(finite form) + (MJ)" was a two-hypothesis compression — CORRECTED
here.
(5) (MJ) SUPERSESSION GROUNDS: strictly weaker (mode-restricted,
better-centered); the (JD-HL)-complement discharged at audited level
(radial CITED+PROVED, terminal PROVED 3/4-sharp, model concentration
CONDITIONAL via quantile chain); (PJ)/(JD)/(JD-HL) RETIRED as targets
((JD-HL) fenced behind the β_W/F_HL identification — §94 discipline).
Named riders carried: F-DMR, F-NORM, F-DIAG, F-ALLD, four-endpoint
differencing, Thm 5.1 hypothesis block. T1/T2 PARTIAL, T3
conditionally discharged. (6) BANKED CB-26..34 incl. Walsh blindness
INSIDE the (MJ) band (j=1 witness, rank exactly 33/55 — Bourgain-
genre control cannot prove (MJ)); Var(μ_ℓ) = (ℓS-1)/(ℓ-1)² closed
form; block-to-density all-d form + rider F-ALLD. Front remains
DISJOINT from the critical path, off the dial's chain. DIAL: b* =
30/13 at σ = 7/10, c* = 2/15 — UNMOVED. Vault only.

## 106. MOAT ADJUDICATED: both audits RATIFIED — **NTM ENTERS THE
## FRONTIER (third front, strike-gated)**; moat-import into the main
## route REFUTED-as-conceived (category error); the STANDING ASYMMETRY
## = the strike case; transcript vaulted (MV-9) (2026-07-21;
## FABLE_MOAT_VERDICT.md + FABLE_MOAT_TRANSCRIPT.md; dial UNMOVED)

RESOLUTION CHAIN ACCEPTED (items 1-5 PROVED, twice independently +
adjudicator instruments): moat census closed forms (MV-1); exact
oversampled quadrature with the LOAD-BEARING degree condition —
aliasing counterexample on record (MV-2); primitive-only expansion at
2-power moduli PROVED EXHAUSTIVELY j ≤ 9 in exact integer cyclotomics
— the f = 2^{j-1} edge killed SOLELY by χ*(2) = 0 against μ(2) = −1,
mechanism isolated on 127 edge characters (MV-3); conductor-drop =
tied valuation exactly, survivors factor through 1+4Z₂ (MV-4); Lemma
13.2 full-group with true constant 5X/8 + q/2 (~3× slack) (MV-5);
dim-2 Selberg sieve citation legitimated, uniform |d| ≤ X/8, Mersenne-
shape max 3.8914 (MV-6). Item 7 (TMD ⟺ NTM): mechanism PROVED-
numerics, statement CONDITIONAL pending transcript collation —
TRANSCRIPT NOW VAULTED (FABLE_MOAT_TRANSCRIPT.md, §2-§5/§8/§10-§15 +
ledger verbatim, rest summary-marked; MV-9 process rule: every
adjudicated window's transcript must be vaulted — grade caps persist
until collation).
**CROSS-POLLINATION REFUTED-AS-CONCEIVED (MV-8):** category error — a
sieve peels a SUB-SUM, not a QUANTIFIER; the DENT_TOTAL adversary D*
sits at depth exponent (2σ−1)/2 ∈ [3/20, 1/4] inside the tied shell
vs the moat band at exponent 1, so γ = 0 survives moated restriction
verbatim (exact-Fraction certified); repositioned-moat steelman dies
(band width K vs X^{1/10} adversary tuning range); weak form legal
(RED-ε precedent) but strictly unprofitable ((log log)² marg

## 106. MOAT ADJUDICATED: NTM ENTERS THE FRONTIER (third front, gated);
## resolution chain RATIFIED; moat-import into the main route REFUTED
## (category error, not a fixable bug); transcript VAULTED
## (FABLE_MOAT_TRANSCRIPT.md), TMD⟺NTM cap lifted toward PROVED
## (2026-07-21; FABLE_MOAT_VERDICT.md; 9 bank entries MV-1..9; dial
## UNMOVED)

RESOLUTION CHAIN ACCEPTED AS FILED (adjudicator re-verified in exact
integer cyclotomics, no floats): items 1-5 PROVED — moat census
(MV-1, closed forms + negation symmetry); oversampled quadrature with
LOAD-BEARING degree condition (aliasing counterexample on record,
MV-2); **primitive-only expansion at 2-power moduli incl. the
f = 2^{j-1} edge** (MV-3 — τ_{2^j}(χ) = 0 for every non-primitive χ;
the edge killed SOLELY by χ*(2) = 0 against μ(2) = −1, mechanism
isolated over 127 edge characters, exhaustive j = 2..9); conductor-
drop = tied valuation with Postnikov 1+4Z₂ confinement (MV-4); Lemma
13.2 full-group (MV-5, true constant 5X/8 + q/2, ~3× slack). Item 6
CITED-legitimate (dim-2 Selberg/Halberstam-Richert uniform over
|d| ≤ X/8, MV-6, Mersenne-shape max 3.8914). Item 7 (TMD ⟺ NTM):
mechanism PROVED-numerics / statement was CONDITIONAL pending the
window transcript — **transcript now VAULTED (FABLE_MOAT_TRANSCRIPT
.md, MV-9 process rule discharged for §102)**; C7 leaves only the TMD
normalization uncollated (expected-size/Romanov clause banked as the
binding entry clause; o(1)-normalized forms malformed).

**NTM PLACEMENT (ratified): INCOMPARABLE with (CE)**, phase-divide
INTACT and load-bearing — NTM is Side-B/phase-SENSITIVE, (CE) phase-
BLIND; Lemma-HJ separations block implication both ways; NEITHER
impossibility fence (D11/D* adversary class; auto-refutation rule)
fences NTM's TRUTH — only phase-blind METHODS applied to it. **The
standing asymmetry = the strike case (MV-7):** the wall on (CE) is
TWO-SIDED (D* attains, γ = 0 — the dent-total certificate), the wall
on NTM is ONE-SIDED (method-level, NO attaining adversary banked).
NTM = best-fenced open object on Side B; exhibits exactly ONE
arithmetic coefficient vector D_j(χ) of g_X, no auxiliary-weight
quantifier.

**MOAT-IMPORT REFUTED (MV-8, not a fixable gap — a category error):**
a sieve peels a SUB-SUM, not a QUANTIFIER; the main-route D11/D*
adversary is a profile CLASS, the moat same-b sector an arithmetic
sub-sum. D* sits at depth exponent (2σ−1)/2 ∈ [3/20, 1/4] INSIDE the
tied shell vs the moat band at exponent 1 ⟹ γ = 0 survives moated
restriction VERBATIM (exact-Fraction certified, re-run live). Weak-
form import legal (RED-ε precedent) but strictly UNPROFITABLE:
Chebyshev margin collapses to (log log X)² against log-power/X^ε
main-pipeline losses (integer-certified asymptotic kill); fresh W11
census exposure on the K-thin pool; zero purchase at the frontier
((CE)/POL-SAT/R3ε/census-(4.3) grid-indifferent). NO moat-import
workflow. Value flows the REVERSE way: banked tied-leg/R1/E1-E4/W4
are NATIVELY in NTM's currency (conductor drops = tied valuations,
1+4Z₂) — one bounded reverse tool-import line item folded into scope.

NTM PRE-STRIKE GATES (before any sup-form strike): (α) CUSP SCAN of
the tied conductor-drop kernel population (retarget ptw_probe FFT
harness — if the 2^{2m/3} cusp family images in, restate NTM
ℓ²-weighted/cusp-excised, P′_tw precedent); (β) CENSUS-INTERFACE
exhibit at mean K (name the (4.3)-genre requirement in quantile form;
§90(E) fence: admissibility ⇏ lower-tail census — this is the SAME
(QF)-genre debt as the Johnson front). Then Side-B strikes ranked:
(i) Postnikov-Vinogradov deep-drop discharge (CITED-reachable, DMR
precedent — shared with the Johnson deep-mode idea!); (ii) tied-
kernel consumption of banked R1/tied-leg exact cancellation; (iii)
bilinear/Type-II over g_X twisted by Postnikov phases. FRONTIER NOW
THREE-FRONTED: Side-A (CE)/DH-chain (phase-blind, two-sided wall,
dial-linked) + Side-B NTM (phase-sensitive, one-sided wall) + Johnson
(MJ) (phase-sensitive, one-sided, dial-free). **Common-core synthesis
page OWED** (prevents triple-spending windows on one hard core in
three costumes). DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED.
Vault only.

## 107. DENT STRIKE ADJUDICATED: **NO DENT — dial UNMOVED**; γ₀ = 13/30
## EXACT (dents must be LARGE, not small — corrects the earlier
## "any-dent" optimism); bank total γ = 0 CONFIRMED (no vault dent);
## deep-class obstruction certificate REFUTED-and-repaired-shallow
## (§94 catch); NEW **Theorem DD** cuts the canonical-axis threshold to
## η₀ = 53/65 (2026-07-21; FABLE_DENT_VERDICT.md; dial UNMOVED)

**THE CONVERSION THRESHOLD (Theorem DC, ACCEPTED): γ₀ = 13/30 = 1/b₀
EXACTLY.** A generic off-diagonal dent G_off ≪ X^ε Q_I^{1/2} R^{2−γ}
moves the record ONLY for γ > 13/30 ≈ 0.433; b(γ) = max(2, 1/γ),
c* = 1−2γ; the paying window is (13/30, 1/2], degenerating to the
single point σ = 7/10 at γ₀. DIAL TABLE (record = min(30/13, 1/γ)):
γ = 0.01/0.05/0.1/0.25 all UNMOVED; γ = 13/30 TIE (no strict move);
γ = 9/20 → b* = 20/9 MOVES; γ = 1/2 → b = 2 (full target). **This
CORRECTS the earlier session framing that a small dent (δ ≈ 0.01)
would move the dial — FALSE: you must close ~13/30 of the R^{1/2}
gap, not a sliver.** Per-κ: γ₀ ranges 13/34 (κ ∈ [1/4, 7/3]) → 13/30
(θ = 1), all exact. Erratum DC-E1 (display only, no threshold/dial row
affected): DC's row-2 table misses the θ-truncated corner for
γ < 3/14.

**BANK TOTAL: γ = 0 CONFIRMED — no dent was sitting in the vault.**
Best unconditional G_off from the full post-TKCOMP bank = exactly
TF-LS⁰ = min(R²Q_I^{1/2}, R^{3/2}(MQ_I)^{1/2}), no improvement.
Binding obstruction: the coherent certificate 𝒟*′ — the adjudicator's
REPAIR of DENT_TOTAL's 𝒟* after the deep-class 𝒟* was REFUTED at the
binding corner against banked TKCOMP (3.2)+Lemma N (deep pairs cap at
X^{2/5} < X^{1/2}; the "(c·2^d)^{1/2} = Q_I^{1/2}" line GLUED
completed-kernel to Gram-entry — the exact §94 meta-lesson failure
mode the task ordered checked). Forced-shallow lemma: cap-attaining
pairs need c_pair(1+τ) ≍ qU′ ⟹ depth O(1); 𝒟*′ (≍R² shallow pairs at
the (3.2) cap, coherent phases) attains R²Q_I^{1/2}, saturates Lemma O
exactly at R = M, and the analyst's best depth-stratified composition
re-sums to the same value. Binding LP face = (3.2)-shallow-cap ∧
Lemma-O, both exact banked displays. Only a selection⇒pair-mass
constraint ((6.6)_η, η > 0) cuts it. γ = 0 headline survives the
repair verbatim.

**NEW Theorem DD (PENDING-AUDIT — the strategic prize):** the
program's OWN canonical pair-ℓ² axis (6.6)_η, consumed DIRECTLY (one
rider-free Cauchy + chain, ρ-free collapse e_off = 1 + μ(3−η−4σ))
gives b_direct(7/10, η) = max(2, (11−5η)/3), threshold **η₀ = 53/65**
— STRICTLY cheaper than the lossy two-step γ = η/2 ∘ DC (which priced
it at 13/15). The two-step γ-currency OVERPRICED the program's own
axis by 2/39. Scope-uniform on κ ≥ 1/4. Exact witnesses: η = 13/15 →
b* = 9/4 at σ* = 11/15, c* = 1/9; η = 1 → b = 2. **CONSEQUENCE FOR
GRADING: do NOT quote γ₀ = 13/30 against (CE)/mass-accounting
fragments — those live on the (6.6)_η axis and convert at η₀ = 53/65;
state all mass-accounting partials as (6.6)_η and grade by DD.**

RANKED DENT TARGETS: (1) (6.6)_η via DD — the unique rider-free axis;
dial iff η > 53/65, conductor-scope-uniform; milestones η = 13/15
(b* = 9/4) → η = 1 (b = 2); (2) full (CE)+R1/R2/R3 wiring (= η = 1,
b = 2 — highest yield, hardest; NO partial credit below η = 53/65);
(3) L1 = P′_tw-exc + P′_tw-cusp (highest provability, dial yield ZERO
— small-q only, never the binding corner; first sub-TF-LS⁰ region);
(4) KM → LPP_β (Side B, the only phase-sensitive axis past the
Lemma-HJ fence — designated novelty-window target); (5) POL-SAT
interior (not a dent axis but GATES the family statement at every dent
size — enabler); (6) large-q complement (MOOT for DD, scope-uniform).
DD-audit + bank owed. DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 —
UNMOVED. Vault only.

## 108. TRIPOD LEGS: (3.2) order-{9,18,36} case CLOSED & PROVED (was
## already in certified scope — §100 "frontier open" was STALE); two
## new general covering theorems (R, L, +bonus F); full (3.2) by
## counting PROVED IMPOSSIBLE (Bang). (QF) GENUINELY-OPEN but reduced
## to Romanoff tail + uniform floor, fixed-W provably insufficient,
## (QF) ⇏ (3.2) proved. Both stay displayed hypotheses (2026-07-21;
## FABLE_LEG32.md + FABLE_LEGQF.md; dial UNMOVED)

**LEG (3.2):** the strict order-{9,18,36} pool {73, 19, 37, 109}
(Φ₉(2)=73, Φ₁₈(2)=3·19, Φ₃₆(2)=37·109; exact-order pools proved
complete) has lcm 36 | 576 — ALREADY inside certified scope twice over
(§43 D=576 closed). §100/§105's "order-{9,18,36} frontier open" cites
§38 which predates §43 — STALE; erratum supplied, zero grade changes.
Independent self-contained certificate at L=36: exhaustive over all
5,595,919 targets, max coverage 173/1296 (union-bound margin 1120);
33 of 36 difference-lines have capacity 8 < 36. Case CLOSED, PROVED,
independent of the veterans' machinery. NEW GENERAL THEOREMS:
**Theorem R (PROVED)** — any pair cover forces Σ_q 1/ord_q(2) ≥ 1
(multiplicity ≤ d lemma); kills ALL thin pools at any ω/period (min-
order > ω ⟹ no cover); **Theorem L (PROVED)** — per-difference-line
reduction of pair covers to L coupled one-power covers (diagonal
embeds the classical one-power problem); **Theorem F (bonus)** —
complete Fermat div-64 pool has Σ 1/d = 1 EXACTLY (critical) yet
FAILS (Case A 2146 < 4096; Case B diagonal ≤ 63 < 64) — Theorem R is
sharp. FULL (3.2) BY COUNTING: **NO — proved impossible** (Σ_d m_d/d
diverges, Bang's theorem; exact dichotomy with banked CB-25 = 563/384;
companion constant Σ_{div576} 1/d = 1043/576). (3.2) STAYS a displayed
hypothesis; its frontier meaningfully advanced (residual = mixed
pools, ω ≥ 7, period ∤ 576/1536, ≥ 588).

**LEG (QF): GENUINELY-OPEN, structured.** Exact display extracted
(minor erratum: the verdict copy dropped the "for each δ > 0"
quantifier vs the endorsed spectral original; 64× Γ-vs-μ normalization
ambiguity flagged to the owed Thm 5.1 hypothesis block). Joint-census
probe (exact, NO tensorization, W-sequence to 7.6·10⁹, all 8 primes
with ord | 36): all CB-29/CB-33 anchors reproduced (Var(μ₃) = 1/32);
(3.2)-positivity at every probe W; quantiles STABLE (P(μ < 0.3) = 0
exactly, no CB-22 mass escape); joint Var → ≈ 0.0498. NO-TENSORIZATION
QUANTIFIED + ADVERSE: joint Var EXCEEDS the tensorized product by a
stable +0.0089; joint min 0.388 < product-of-minima 0.612; worst-5%
classes 100% on c ≡ 0 mod 3 (worst ten ≡ 0 mod 15) — structured coset
lower tail. FIXED-W PROVABLY INSUFFICIENT (tail(W) > 0 constant ⟹
density ≤ constant, never zero) — (QF) does NOT trivialize; audit's
sequence-demand upheld. But a DIAGONALIZATION LEMMA reduces (QF) to
Romanoff tail-exhaustion (CITED) + a uniform-in-W quantile floor (each
W a finite exact computation). PARTIAL DISCHARGE (LQ-A, CONDITIONAL):
Chebyshev floor c_W(δ) ≥ (1/8)(1 − √(Var(μ_W)/δ)) proves (H-QF) for
δ > V* ≈ 0.05 along Var-bounded exhausting sequences, conditional on
(i) the unbanked general-ℓ variance bound (CB-33 fence) + (ii) a new
joint-variance lemma. Fully-open content confined to the small-δ
lower tail = census-(4.3) genre — EXACTLY as the audit predicted, and
the SAME object as §106-β and §107's dent-target-(1) tail. **(QF) ⇏
(3.2) PROVED** — genuinely independent, both stay displayed. DIAL:
UNMOVED. Vault only.

## 109. THREE-FRONT SYNTHESIS: the shared-core map is a **1-vs-2 split**
## — Side A (CE) PROVED INDEPENDENT of B/(MJ) (phase-blind energy vs
## phase-sensitive cancellation, Lemma HJ); NTM vs (MJ) undecided-
## leaning-independent with an EXACT finite deciding test; highest-
## leverage window = the shared (QF)/census-(4.3) small-δ tail
## (2026-07-21; FABLE_THREE_FRONT_CORE.md; dial UNMOVED)

**(1) SHARED HARD CORE = 1-vs-2, partly PROVED.** {A (CE)} ⟂ {B NTM,
Johnson (MJ)} PROVED INDEPENDENT: the premise "all three ask for
cancellation" is FALSE for A — (CE) = Σ_ω S(ω)² against the IDENTITY
(a doubly-positive energy/flatness target, NO oscillatory kernel, NO
cancellation); B and (MJ) are genuine SIGNED Type-II cancellation.
Lemma HJ (§9.4, ratified §106) is the proof: a phase-blind A-closer
misses B/(MJ) within R^{1/2}; a cancellation B/(MJ)-closer gives ZERO
control on A's positive energy. **TWO GENUINE SHOTS, not one.**
{NTM} vs {(MJ)}: UNDECIDED, leaning independent — SHARED (outer
Heath-Brown Type-II + one deep-drop mode Postnikov-Vinogradov/DMR);
DISTINCT (NTM's kernel completely multiplicative χ(mn)=χ(m)χ(n),
factors through Type-II; (MJ)'s Walsh kernel CARRY-COUPLED s₂(mn) ≠
s₂(m)+s₂(n) — the Mauduit-Rivat obstruction; split survives the
2-adic log). **EXACT DECIDING TEST on file (§2.3): a finite check of
whether one inner bilinear estimate covers both digit-families** —
predicts two shots.
**(2) SHARED SIDE-HYPOTHESES (settled by §108):** (3.2) [F1
admissibility] and (QF)/census-(4.3) [lower-tail floor] are each ONE
object consumed by all fronts they gate — but (3.2) ⇏ (QF) (CB-22)
and (QF) ⇏ (3.2) (§108): **two DISTINCT shared legs, not one.**
Closing either once serves every front it gates.
**(3) PHASE DIVIDE AS STRATEGY:** A's wall TWO-SIDED (γ = 0 §107,
attaining adversary 𝒟*′) ⟹ PROVABLY no phase-blind close without
consuming selection; partials convert only past η₀ = 53/65 (DD). B/
(MJ) walls ONE-SIDED (no banked adversary) ⟹ CAN fall to a citeable
estimate. Net: B/(MJ) strictly more promising in OPTIONALITY (zero vs
unknown-proven obstruction), NOT in proven closeability — phase-
sensitivity RELOCATES the difficulty into the Mauduit-Rivat-hard prime
core. ONE CITED-reachable deep-drop (Postnikov-Vinogradov, DMR)
advances the deep modes of BOTH B and (MJ); mesoscopic cores stay
front-specific until §2.3 runs.
**(4) ALLOCATION (the anti-triple-spend plan):** HIGHEST-LEVERAGE
single window = **(QF)/census-(4.3) small-δ lower tail** — same object
on ALL three fronts, DIAL-FREE, a CENSUS computation (not a prime-
cancellation estimate), already reduced to Romanoff-tail + uniform-W
floor (§108 LQ-A). Then: run §2.3's B-vs-(MJ) deciding test (the anti-
triple-spend instrument) → Johnson gets the dial-free (MJ) creative
prompt → NTM gets the character-sum prompt AFTER its two gates (§106
α/β) → A kept WARM (R2/KN + PF-1-via-selection; NO frontal (CE)
window) → deep-drop by CITATION. GRADING RULE for incoming windows:
A-fragments → η-axis (η₀ = 53/65); B/(MJ) → one-sided, gradeable on
provability not against an adversary; (QF)/(3.2) partials → shared-leg
credit (advances every gated front at once). DIAL: b* = 30/13 at
σ = 7/10, c* = 2/15 — UNMOVED. Vault only.

## 110. REFOLD-PREP ADJUDICATED 5/5 ACCEPTED (87/87 asserts, 6th
## independent Fermat enumeration byte-agrees); scope DECIDED —
## density-BOUND refold text + (4.3)-attempt in parallel; refold gated
## by exactly TWO items (S2-2 audit + A1 re-adjudication). CONVERGENT
## SIGNAL: fixed-η census decay is NOT attainable (probe + §108 QF
## agree — coset families pin F_∞(η) > 0); the tail route is the
## UNIFORM form, not fixed-η (2026-07-21; FABLE_REFOLD_VERDICT.md
## PENDING-AUDIT; dial UNMOVED)

ALL FIVE DELIVERABLES ACCEPTED, zero mathematical discrepancies:
F_n(η) probe (envelope prices EXACTLY 1/(F₀···F_k) = 2^{−2^{k+1}}
(1+o(1)); exponent κ ≈ 4-6 GROWING vs κ > 0 closure-need — trigger
NOT pulled, (4.3)-attempt authorized; BUT fingerprint families pin
F_∞(η) > 0 so FIXED-η decay was NEVER attainable — reframe to CAVEAT
§2.1 UNIFORM form adjudicated legitimate); C1 (B1 §§1-6 on E_ε; four
census consumers repaired; Ω-centering 1/64 survives via Jensen on
λ₃, E[λ₃²] = 33/32 — the SAME recentering constant as §105's Johnson
gem; six UNFAVORABLE flags carried loud); C3 (𝒦*_ε cell census;
ledger 176380+5760 = 182140 < 184320); C4 (W-GEN-STRAT under the
MANDATORY ρ₀-split; **2/15-split REFUTED-as-stated at its boundary**,
savings Θ(1) via 𝓛/A = log 2; P5b = Jutila MS 41 (1977) Thm 1 (1.7)
PRIMARY, E7 GAP carried); C5 (consumes R1 §4.4 VERBATIM; **EXPLICIT
DENSITY BOUND d̄(E9|odd) ≤ 9.766·C_var^{(ε)} + 0.0273**, prefactor
625/64 exact, all (1−ε_g/θ) powers cancel). Verification: 87/87
asserts incl. a SIXTH from-scratch Fermat enumeration (min 𝒥 =
65535/524288 unique) + S₁₅₃₆ order scan (Σ1/d_p = 563/384) + stratum-
floor 371/384 | 13/384 | 0.0877. C1 constants ≡ C5 inputs exact; C4
partition = ρ₀-split everywhere (grep: refuted 2/15 claim survives
only at its origin S2_ROUTES:98).

**SCOPE DECIDED:** density-BOUND refold text (option b) + (4.3)-
attempt PARALLEL (option a, real obligations: covering-price cc(k) +
uniformity-in-n). **REFOLD NOT YET EXECUTABLE — exactly TWO GATES:**
(1) S2-2 separate full audit (add "on the full tower" qualifier on
fold); (2) A1 re-adjudication to high confidence or supersession
(evidence now assembled by C1 §2.9/C3/C4 — a BOUNDED single
adjudication). Conclusion display READY as Theorem C5-1; amendments
§7.1-7.5 staged; canon block 4.I OVERDUE independent of the refold.

**CONVERGENT STRATEGIC SIGNAL (two independent probes agree):** the
refold F_n(η) probe AND the §108 (QF) leg BOTH find fixed-η lower-tail
decay is NOT attainable — structured coset families (worst classes
c ≡ 0 mod 15) pin the tail positive. ⟹ the census-(4.3)/(QF) tail —
the synthesis §109's "highest-leverage single window" — must be
attacked in the UNIFORM-in-W form (Romanoff exhaustion + uniform
quantile floor), NOT fixed-η decay. This is a SHARPENING, not a
block: it names the correct target shape. DELIVERABLE ON GATE-CLEAR:
the refold yields an UNCONDITIONAL EXPLICIT DENSITY BOUND on E9's
exceptional set — the first unconditional #9 statement of the
campaign beyond B1's 27%. DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 —
UNMOVED. Vault only.

## 111. THEOREM DD **PROVED & BANKED**: η₀ = 53/65 EXACT (canonical
## pair-ℓ² axis conversion); the confirmed REPRICE RULE = the grading
## instrument for all incoming mass-accounting windows; erratum DD-E1
## (the dent lives on M, not Q_I) (2026-07-21; FABLE_DD_AUDIT.md;
## dial UNMOVED)

DD-PROVED, same grade/riders as DC (conditional on (6.6)_η exactly as
DC on (G_off^γ)); **η₀ = 53/65 BANKS**. Symbolic re-derivation
CONFIRMED: Cauchy → branch-2 R_I ≪ M^{3−η}Q_I/V⁴ → ρ-free collapse
e_off = 1+μ(3−η−4σ) (m-terms cancel via max(1,m)=1, robust incl.
V²>X); b_direct(σ,η) = max(2, (1+sup_{μ∈[1/2,1]}μ(3−η−4σ))/(1−σ)) =
(11−5η)/3 at σ=7/10 (η ≥ 1/5); b_direct(7/10,1) = 2 ✓; (11−5η)/3 =
30/13 ⟺ η = 53/65 EXACT ✓ (crossing quadratic 20σ²−(43−5η)σ+(15+3η)=0
derived symbolically; witnesses η=13/15→b*=9/4 σ*=11/15 c*=1/9,
disc=(142/13)² at η₀→σ*=7/10, edge η=1635/1768→25/32 b*=480/221).
RIDER-FREE CAUCHY LEGITIMATE (no §94 glue): pure CS over ≤R_I² pairs,
tight on 𝒟*′; 𝒟*′ saturates Σ|G_ij|² ≍ M²Q_I which VIOLATES (6.6)_η
for η>0 — it's the obstruction to PROVING the hypothesis, DD only
PRICES it (conditional, like DC; consistent with §101 GB-1/GB-2).
Two-step overprice = 2/39 confirmed.

**THE REPRICE RULE (verified — the triage instrument):**
• pair-ℓ² fragment (Σ|Λ^off_ij|² ≪ **M^{1−η}**R_I²/Q_I, i.e. ≪
M^{1−η}Q_I R after the chain) ⇒ **η-axis / DD, threshold 53/65** —
(CE)-partials, PF-fragments, LPP-if-pair-ℓ².
• ℓ¹ / sup-form G_off (≪ Q_I^{1/2}R^{2−γ}) ⇒ **γ-axis / DC, threshold
13/30**.
• census / quantile / same-b ⇒ **OFF the b-exponent chain**: (MJ),
NTM same-b kill, (QF) feed NO b-exponent ((MJ) off the dial's chain;
moat cross-pollination REFUTED-as-conceived MV-8). **NEVER quote
γ₀=13/30 against mass-accounting partials.**

**ERRATUM DD-E1 (ledger hygiene, banked):** the dent lives on **M**
(Σ|G_ij|² ≪ M^{1−η}Q_I R — triply confirmed: DENT_TOTAL §5.3, DENT
VERDICT §4, CRUX §6.1 "W6's loss IS the factor M"); the consistent
Λ-form is **M^{1−η}R²/Q_I**, NOT the "R²/Q_I^η" gloss (correct only at
η=1). DD's VAULTED derivation used the correct object M — this is only
a correction to a prompt gloss; a literal re-derivation from the
Q_I-gloss would give a WRONG threshold. DC-E1 and the (QF) δ-drop both
confirmed harmless (below every threshold / census-axis). DIAL: b* =
30/13 at σ = 7/10, c* = 2/15 — UNMOVED. Vault only.

## 112. UNLOCK WORKFLOW: both refold gates CLEAR (S2-2-CLEAN,
## A1-SUPERSEDED) → refold EXECUTABLE — but **§110's "first
## UNCONDITIONAL #9 statement" is CORRECTED: the density bound is
## CONDITIONAL on (DH-pow) [OPEN]**; B-vs-(MJ) = TWO SHOTS confirmed;
## uniform-tail input (i) CLOSED & BANKED (Theorem UT-1), (ii) reduced
## to one target (GS) (2026-07-21; FABLE_UNLOCK_VERDICT.md; dial
## UNMOVED)

**⚠️ CORRECTION TO §110 (fail-closed, disclosed not silently patched):
the refold does NOT yield an unconditional density bound.** §110 said
"the first unconditional #9 statement beyond B1's 27%" — OVERSTATED.
TRUTH: the bound d̄(E9|odd) ≤ 9.766·C_var^{(ε)} + 0.0273 (9.766 =
625/64 exact) is CONDITIONAL on (DH-pow) [OPEN]. UNCONDITIONALLY
C_var^{(ε)} = Θ(1) at the sieve wall (Θ(Ā_ε⁴x); C1/C3 correctly
produce NO numeric value) — so NO unconditional numeric bound exists
via this display and none beats B1. (DH-pow) is EXACTLY what forces
C_var^{(ε)} = o(1), collapsing the bound to ≤ 0.0273+o(1) — which is
< 1/2 and ≪ 0.7287, beating B1's complementary bound DECISIVELY but
CONDITIONALLY. Break-evens: C_var < 0.0484 for < ½; < 0.0718 for <
0.7287. **TRAP flagged: C_var^{(ε)} (P2-1 windowed-prime variance) ≠
the (QF) census variance V* ≈ 0.0498 — different leg, itself
(GS)-conditional; plugging V* gives 0.5136 and is a CATEGORY ERROR.**
DISPOSITION: draft the refold as the **(DH-pow)-CONDITIONAL density
bound** (option b), NOT unconditional, NOT density zero.

GATE 1 — **S2-2-CLEAN**: anchored→sliding MAIN term exactly ξxy*²
(ratio 1); ζ-slice margin identity residual 0; CENSUS-NEUTRAL (the
315/64 defect never enters the display); composes with C4 under the
ρ₀-split at positive margin (every window > x^{2/15}); "on the full
tower" qualifier LOAD-BEARING on fold. GATE 2 — **A1-SUPERSEDED**:
erratum re-verified 2−(21/11)(13/15) = 19/55 (NOT A1's printed
39/55); A1's two weak points (C2 rotation-reduction; inherited-debt
inventory) superseded AND corrected by executed accepted C1 §2.9 /
C3 §4(a) / C4 §7; SUPERSEDED not HIGH (A1 carried a refuted range +
slip), not DEBT (survivors are inherited pipeline conditionality).
RIDER: C2 + SOL2_C4 Lean cert at CITED grade — reverts to A1-DEBT if
census-workflow acceptance reopens.

**B-vs-(MJ): TWO SHOTS (confirmed, not one core):** ‖ĉ(n/2)‖₁ ≍
N^{1/4}, ratio flat ≈ 0.671 across n = 10..24; the multiplicative-χ
kernel (NTM) and the carry-coupled Walsh kernel (MJ) are genuinely
distinct. TRIAGE RULE (locked for incoming windows): (1) deep/low-
frequency digit mode = ONE shared deep-drop CITATION (Postnikov-
Vinogradov/DMR), credits BOTH fronts; (2) mesoscopic multiplicative-χ
window → NTM ONLY; (3) mesoscopic Walsh/carry window → Johnson (MJ)
ONLY; (4) NEVER double-count a mesoscopic window across B and (MJ);
(5) grade each on its OWN one-sided-wall provability.

**UNIFORM-TAIL: input (i) CLOSED & BANKED — Theorem UT-1
(UNCONDITIONAL):** Var(μ_ℓ) ≤ 1/(ℓ·ord_ℓ(2)) via universal E⁺(H) ≤
|H|³ + ord ≥ 2, NO Gauss sum — the CB-33 fence DISCHARGED; re-verified
across all 238 odd primes ℓ < 1500, no exception (anchor Var(μ₃) =
1/32). Input (ii) REDUCED not closed: UT-2 identity PROVED (exact at
6 W); excess localized to shared-period pairs (Cov = 0 at coprime
orders); **sole open piece = the subgroup Gauss-sum bound (GS)**,
which carries the MAJORITY of Var (~0.034/0.0498, load-bearing). LQ-A
open content shrinks {(i),(ii),small-δ} → {(GS)} + {δ ≤ V* tail}.
Dial-free; serves all three fronts. NEXT: draft the (DH-pow)-
conditional refold theorem + strike (GS). DIAL: b* = 30/13 at σ =
7/10, c* = 2/15 — UNMOVED. Vault only.

## 113. ★ R3ε CLOSED: ε = 0 PROVED — the tower-level pin DERIVED (not
## leaked), §94-clean, refutation-survived; **T1-LEDGER CLOSED, the
## entire (CD4) CRITICAL PATH LANDS**, gate (ii) PAID, J-iter PAID;
## DIAL QUESTION REOPENS — **dial itself UNMOVED**. Grade = PROVED at
## exactly ONE wiring-grade link (R4's accepted genre) (2026-07-21;
## FABLE_D1_VERDICT.md; the single largest transfer closure of the
## campaign)

THE RESULT: the w₂-leg pair term 2d·z² does NOT survive the ι-quotient
renormalization; B4 (the tower-level identification) DISCHARGED. This
closes the last item on the Stage-α/(CD4) critical path that has been
open since the §85 cusp fork. CENSUS: Part (i) parity split PROVED
(refuter: no findings); Part (ii) (H)/corrected-(I)/(K) PROVED as
theorems about the constructed tower (no findings) — with the pin,
they upgrade to theorems about the PIPELINE's operative object; Part
(iii) TOWER PIN **ACCEPTED and DERIVED** — Theorem B (NU §2's
displayed level-1 spend parses at EXACTLY n=1: quadratic-with-Δ_stat
vs quintic at n=0 vs germ-dependent-degree at n=2) + the R4-grade
attachment. §94-LEAK CHECK CLEAN at two levels ((S1)-(S7) verbatim-
verified by BOTH refuter and adjudicator; NU §3(c) NOWHERE a premise
— no circularity). NEW closing computation (adj_n2_kernel.py): the
n=2 kernel's own completed sum computed for the FIRST time — T² ≠ T
in ℤ[ζ], budget (N+ρ+1)/2 (half-digit shallower, no sub-leading
λ-factor), selection width 2ρ+1 vs T's 2ρ+3 — the instrument
SEPARATES levels, confirming R-1 by computation (closes the refuter's
declared weakest step). ε = 1 ABSENT everywhere — tied wall confirmed,
contradiction flag EMPTY.

**GRADE = PROVED, with exactly ONE wiring-grade link (the pin) — R4's
OWN accepted closure genre (refusing it would retroactively unwind
R4).** WEAKEST STEP (named exposure, honest): accepting wiring grade
for the pin; the committed-display fidelity of NU §2 is the single
tracked exposure (the transverse germ-content/model-fidelity clause).
Two-route rule met on the row (D2 numerics ∥ Part-2 symbolic,
independently reimplemented). This is NOT a fully kernel-independent
proof — it is PROVED at the campaign's accepted wiring-grade standard,
same as the rest of the R-strike (§87).

**CONSEQUENCE CHAIN FIRES:** T1-ledger CLOSED (gap (ε,R4) EMPTY;
ν′ ≤ 3 convention note + germ-content transport clause ride as
NON-BLOCKING annotations); TRANSPORT — R1+R2+R3.1-R3.4 transport
VERBATIM to the true renormalized block; gate (ii) PAID via refined
route (a); **(CD4) = E₄ ≪ polylog(F⁶ + F⁸·2^{−L}) LANDS, J-iter
PAID**; **DIAL QUESTION REOPENED** — the full 6-gate pass on b* =
30/13, c* = 2/15 WITH (CD4) IN HAND = the next strike. **THE DIAL
ITSELF DOES NOT MOVE IN THIS VERDICT.**

STILL OPEN: POL-FRAME (Stage β, the b=2 strip assembly) — the OTHER
transfer item, untouched; the reopened dial question (6-gate pass);
ν′ convention reconciliation (proved non-ε-carrying, non-blocking);
the germ-content transport clause (the one named exposure of the
wiring-grade pin); T1-depth ρ = r+O(1) + twisted-fold (downstream
bookkeeping); operational residues (c_K law displayed-not-proved,
sharp-discriminator ρ-coverage {1,3}, resolution edge). NEXT-STRIKE
LAUNCHED: the 6-gate pass with (CD4) in hand — the dial-adjacent move.
DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED. Vault only.

## 114. REFOLD THEOREM DRAFTED (Theorem C5-1, the (DH-pow)-CONDITIONAL
## density bound — ACCEPTED, no overstatement) + GS STRIKE: (QF) leg
## RESHAPED — per-term Gauss sum REMOVED, bag-divergence REFUTED, (QF)
## banked for δ > 0.9363; the sharp δ ≤ V* residual relocalized to the
## BGK-failing log-order corner (2026-07-21; FABLE_REFOLD_THEOREM.md +
## FABLE_GS_STRIKE.md + FABLE_REFOLD_GS_VERDICT.md; dial UNMOVED)

(1) **REFOLD THEOREM C5-1 — WRITTEN & ACCEPTED, no overstatement:**
d̄(E9|odd) ≤ 9.766·C_var^{(ε)} + 0.0273 (coefficient 4/c_F² = 625/64
= 9.765625 EXACT; τ=0.8, ε=0.2, c_F=0.64, fixed pool S = {odd p ≤
3000}). (DH-pow) [OPEN] at 2^i ≥ x^{ρ₀} is EXACTLY the hypothesis
forcing C_var^{(ε)} = o(1) ⟹ bound ≤ 0.0273+o(1) (< ½, ≪ 0.7287 —
beats B1 CONDITIONALLY). Both prohibited labels correctly REFUSED:
NOT "unconditional" (no numeric value at the C3 sieve wall,
C_var = Θ(1)); NOT density zero (positive floor 1/65535 + OPEN
growing-pool census 4.3). C_var ≠ V* trap flagged load-bearing
(plugging V* ≈ 0.0498 gives 0.5136 — category error, re-verified).
Gates applied: S2-2 "on the full tower", A1-SUPERSEDED (C2-CITED
reversion rider). Hypotheses displayed: (DH-pow) + census/consumer
(H1)-(H4),(H6) + pipeline debts (P5b Jutila, E7 GAP, FB-2+G5, Chen,
SW). Cosmetic non-blocker: +0.0273 understates exact 0.027325 (o(1)-
absorbed). This is the RED-ε deliverable — deletes the ζ-aspect at
conductors ≥ x^{ρ₀} at the cost of (DH-pow) + displayed hypotheses.

(2) **GS STRIKE — (QF) LEG RESHAPED, not closed** (faithfully self-
graded): Lemma GS-E (E⁺(H_r) ≤ d_r³ ⟹ S_r ≤ 1/d_r, NO Gauss sum,
unique-completion — extends UT-1 to the diagonal joint subgroup
UNCONDITIONALLY) gives Var(μ_W) ≤ ELEM = 0.9363 ⟹ **(QF) BANKED for
δ > 0.9363**; Lemma GS-BAG (Σ_d B(d) ≤ e²·3R < ∞ via σ(d) < 2 +
Romanoff) genuinely PROVED, REFUTING the bag-divergence worry. Per-
term subgroup Gauss sum REMOVED from the residual. Adjudicator
independently recomputed the covariance table from scratch (r=2047:
E⁺=231≤1331, S_r=0.0158≤1/11; 3·5:+0.0332; 7·73:+0.0190; coprime-
order 3·7:+0.0000 — EXACT reproduction). (QF) RESIDUAL now =
{**(GS-sharp)/(GS-open):** a uniform η>0 power-saving max_{k≠0}|Ĥ_r
(k)| ≪ d_r^{1−η} for ⟨2⟩ ⊆ (ℤ/rℤ)* down to the LOG-ORDER corner
d_r ≍ log r — the Bourgain-Konyagin-Glibichuk corner where |H| > r^ε
FAILS; OPEN, a CITATION TARGET} + {δ ≤ V* ≈ 0.05 limiting lower tail
— unchanged census-(4.3) structured-coset core}. If (GS-sharp) cited
⟹ (QF) PROVED for all δ > V* ≈ 0.05, leaving ONLY the δ ≤ V* tail.
This leg is SHARED — serves NTM and (MJ) both.

STATUS: two concrete deliverables (a written conditional theorem + a
reshaped/partially-banked census leg). The (QF) endgame is now ONE
citation-target estimate (GS-sharp, in the BGK-failing log-order
corner) plus the same small-δ census-(4.3) tail that recurs on every
front. FABLE_REFOLD_GS_VERDICT.md PENDING-AUDIT. Awaiting the 6-gate-
pass verdict (the reopened dial question, §113). DIAL: b* = 30/13 at
σ = 7/10, c* = 2/15 — UNMOVED. Vault only.

## 115. 6-GATE PASS VERDICT: **NO DIAL MOVE — b* = 30/13 STANDS**;
## (CD4) is an η = 0 object on BOTH axes — closing R3ε cleared Stage α
## but does NOT advance the dial (pays only C1 = the standing dial by
## construction); the dial-carrying pair C2 (fixed η>0) + C6
## (transcend ℓ²) UNTOUCHED; POL-FRAME is NOT the sole barrier (two
## PROVABLY-DISJOINT walls). "Dial-unmoved" is PROVED-grade,
## INDEPENDENT of the R3ε wiring-grade pin (2026-07-21;
## FABLE_6GATE_VERDICT.md; dial UNMOVED)

THE DECISIVE ANSWER to §113's reopened dial question: NO proved
unconditional b < 30/13 at σ = 7/10. All three sub-strikes (MAP, A, B)
confirmed; every load-bearing exponent re-derived from scratch in
exact rationals (all pass). **η(CD4) = 0 EXACTLY:** (CD4) = E₄ ≪
polylog·(F⁶ + F⁸·2^{−L}) IS the level-2 count C1 demands (N₂ = F⁴,
N₂·N₂^{1/2} = F⁶, N₂²·2^{−t} = F⁸·2^{−t} exact) — BUT the prefactor is
polylog = Q^{o(1)}, and the off-diagonal F⁸·2^{−L} sits ABOVE the F⁶
diagonal (2^{−L} drags it to F⁶, never below) ⟹ whole-sum floored at
F⁶ ⟹ η = 0. No reading yields η > 0. On the DD axis the deficit is
the FULL 53/65; (CD4) closes ZERO of the M-factor gap.

GATE TABLE (1 of 6 paid, at η=0): **C1 PAID** at η=0 (= standing dial
by construction, wiring-grade-exposed); **C2 OPEN** — THE DIAL
(genuine fixed η>0), untouched; **C3 OPEN** (vacuous while C2 open);
**C4 OPEN/GAP** — level-3 D^{(3)} is a FRESH R1→R3ε campaign AND
η=0-ceilinged even if closed; **C5** mechanical/banked; **C6 OPEN —
THE BINDING WALL** (transcend ℓ²; E₄ is a 4th-moment ℓ² object tying
on the η=0 boundary). Dial-carrying pair C2 + C6 UNTOUCHED.

**KEY HONESTY POINT: "dial unmoved" is PROVED-grade regardless of the
R3ε pin.** The germ-content pin is load-bearing ONLY for the POSITIVE
"C1 paid / 6-gate enterable" content — NEVER for the negative verdict.
η=0 is a STRUCTURAL FLOOR: large sieve overshoots the flat target by
exactly M (CRUX §6.1); Jensen floor lands on that level (§6.2);
coherent adversary 𝒟*′ saturates Σ|G_ij|² ≍ M²Q_I (§107/§111) —
robust to a fully kernel-independent (CD4). No move is claimed off C1,
so the "only-wiring-grade" trap does NOT fire.

**STRATEGIC CONSEQUENCE (the load-bearing lesson): the tied-leg/
transfer machinery, however deep, CANNOT move the dial by itself.**
(CD4) — the culmination of the entire §72-§113 cusp-fork/R-strike
campaign — is an η=0 object. The dial needs genuinely NEW input:
• **Route 1 (6-gate C2 ∧ C6, phase-sensitive):** a genuine fixed η>0
breaking SD-1 bent ℓ²-rigidity — cancellation BEYOND ℓ² (phase of ĉ /
additive structure of A−A′ / curve-restriction). Level-3 D^{(3)} is a
prerequisite for C4 but is NOT the motion (η=0-ceilinged); motion
needs below-diagonal/phase input. NOVELTY-window target.
• **Route 2 (Stage β = POL-FRAME ⇒ (CE), η > 53/65, DISJOINT from
Route 1 by Lemma HJ both directions):** the mass-accounting object;
first milestone η = 13/15 → b* = 9/4 (σ* = 11/15, c* = 1/9); full
target η = 1 → b = 2. NEITHER route is fed by (CD4).
POL-FRAME is NOT sole ((CD4) routes through the ν=2 chain, not
POL-FRAME; Routes 1 & 2 provably orthogonal — two independent shots).
Immaterial erratum caught (STRIKE_B's b_direct(7/10,0)=11/3
extrapolates below the η≥1/5 range; true 4; both ≫ 30/13). DIAL: b* =
30/13 at σ = 7/10, c* = 2/15 — UNMOVED (PROVED-grade). Vault only.

## 116. BATCH-1 TRIAGE: 17 overnight windows (13 dial-mover + 4 (MJ);
## one duplicate). ZERO dents claimed, ZERO (MJ) closures, all fail-
## closed clean. Digest vaulted (FABLE_BATCH1_TRIAGE.md). Two audit
## workflows launched. ★ HOT ITEM: a candidate CHEAPER CONVERSION
## b(γ) = 30/(8+18γ) with threshold γ₀ = 5/18 — conflicts with DC's
## 13/30 and must be adjudicated (2026-07-21; dial UNMOVED)

DIAL BATCH (graded per §111 reprice rule — all on the γ-axis, none
reach any threshold): (A1/A2) CONVERGENT ≥6×: value-selected
Postnikov-coset occupancy R(d,a) ≪ X^ε(M²/V² + MQ_I/(2^d V²)) via
quotient-character hybrid mean value — V genuinely SPENT
(W7-compliant); deep-ball capacity H ≪ X^ε M²/V² at q₁ = V²/M
(matches F7's compulsory-capacity consistency as an unconditional
theorem); excess-depth energy with the binding saving X^{3/26} over
generic F6 (Σ2^{ρ/2} ≪ X^{37/26} vs X^{40/26}); PROVED limitation:
the shallow layer retains R(R−1) pairs — positive-kernel bounds
cannot reach G_off (explicit all-shallow construction). (A3) COMMON-
SHIFT POLARIZATION (new): ONE h ≠ 0 with ℜ ΣᵢΣₙ(shifted correlation)
≥ (7/8)RV²/M — pre-completion, system-wide, W4-compliant pigeonhole;
+ rowwise version + coherent rank-one floor G_off ≳ R²V²/M (the
quantitative 𝒟*′). (A4) RESONANT-SLICE via F4's exact vanishing:
only exact-depth-s pairs survive shift v_s; deepest slice gains
X^{−2/15+ε} vs benchmark; direct summation still R². (A5) NEW WALL
CANDIDATES: dyadic amplitude-blindness (bounded positive reweighting
of F6 retains R^{2−θ} EXACTLY); terminal-template exclusions;
reciprocal-amplitude HS identity → W10 wall; 5th zero-slack
confirmation (Chen's four terms all X^{8/13} at binding).
★ (A6) CONVERSION-TABLE CANDIDATE (the batch's prize, PENDING-AUDIT):
b_cond(γ) = 30/(8+18γ) on 5/18 < γ < 7/18 (ties 30/13 at 5/18,
reaches b = 2 at 7/18) via squared-detector consumption + class-II
cutoff REBALANCING — would cut the γ-axis dent threshold 13/30 →
5/18 ≈ 0.278 and the b=2 requirement 1/2 → 7/18. NOT a DC
contradiction per se (different consumption chain; record takes the
min) but makes DC NON-OPTIMAL if clean. Convergent one-block support
γ > 5/18 in 3 other windows. Audit: family-legitimacy of the class-II
input X^{1+ε}Y^{−4/5} mod 2^j; squared-coefficient hypothesis;
whether a non-binding block caps the gain (DC's four-corner scope).

(MJ) BATCH (off the dial chain): (B1) terminal band ENLARGED
convergent ×3 — every strip r ≤ o(m^{3/4}) closes; ε_ℓ m^{3/4}
critical-scale strip closes in nested form for ANY c_ℓ > 0. (B2)
LAYER-MASS PHASE DIAGRAM: thin layers θ < 7/8 − ρ/4; moderate-
deviation θ < 7/8 + A²/2 − ρ/4 (≈0.960 single displaced layer at
η₀ = 0.17); + PROVED SHARPNESS BARRIER: L²+diagonal+multiplier
inputs alone cannot cross t ≍ m^{3/4}p(K)^{−1/4} — arithmetic input
on the exchanges REQUIRED (the (MJ)-analogue of W7; candidate wall
EXW). (B3) PREFIX-SECTOR CLOSURE convergent ×3: ALL Johnson
directions from the top t_m free bits close — 2^{t_m}−1 nonconstant
directions per central layer (Filmus slice-basis; T*T-reducing;
strongest variant claims POLYNOMIAL dimension m^α, α < 1/2−2η₀);
DMR rider respected everywhere (endpoint differencing); J2-safe
joint-modulus local model. (B4) EXACT EQUIVALENCE: full (MJ) ⟺
exchange dispersion (D₁+D₂)/m⁴ → 0 in nested form (2^a−2^b and
2^a+2^b−2^c−2^d correlations) — with B2's barrier, PROVED to be the
only remaining content. Confirms §109/§112: the mesoscopic core is
the binary-exchange problem.

AUDIT FLEET LAUNCHED: (1) dial-batch audit + A6 conversion
adjudication (vs DC, max effort); (2) (MJ)-batch audit (B1-B4 incl.
Filmus citations, DMR budgets, the α < 1/2−2η₀ polynomial claim, and
EXW wall candidacy). DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 —
UNMOVED. Vault only.

## 117. BATCH-1 (MJ) AUDIT ADJUDICATED: all three audits ACCEPTED
## (21/21 fresh-certificate checks); **POLYNOMIAL prefix rate BANKED
## (Theorem PS = CB-41)**; **EXW wall PROVED & banked (CB-40)** — the
## exchange frontier stands in BOTH halves; CB-35..42 banked; rider
## F-JOINT registered (2026-07-21; FABLE_B1MJ_VERDICT.md; dial
## UNMOVED)

INDEPENDENT RE-VERIFICATION (fresh code, fresh scales m = 9/11/12/13
+ d = 14; 21/21 PASS): terminal identity (symbolic both cases + trace
/trace² certificate — also certifies kernel handling); prefix
dimension count (A|_U spectrum = {λ_j × C(t,j)} to 4e−14 at fresh
scales; exact d = 14 cell/differencing identity; budget flip 0.155/
0.165); exchange census (entry-exhaustive Gram multiplicities
C(m−k,2)/(m−k−1)/1; shift IDs; three-way energy identity exact; both
directions of the q-collision witness at m = 100). Adjudicator
disclosure: its own first-run harness bug (inverted similarity
scaling) caught and fixed — the audited math was never wrong.

**PREFIX-SECTOR: POLYNOMIAL RATE BANKED (Theorem PS = CB-41):**
t_m = ⌊α log₂ m⌋ for ANY fixed α < 1/2 − 2η₀ (α < 0.16 at η₀ = 0.17)
— sector dimension m^{α(1+o(1))} per central layer, ALL its Johnson
directions closed. Fail-closed rate decision: NO rate-specific gap —
the binding DMR-bracket term consumes exactly CB-30's additive-in-
bracket uniform-in-K error, the IDENTICAL citation for all rates, so
there is no DMR-free fallback and retreating to (log m)-scale would
carry the same conditionality while banking less. Grade: algebra
PROVED; arithmetic CONDITIONAL on CITED-DMR (CB-30/F-DMR) +
classical PNT; local model PROVED (circle-max). If F-DMR fails on
sighting, all rates + P1 re-inflate TOGETHER.

**EXW PENDENCY LIFTED — the wall is PROVED (CB-40, scope-pinned):**
B2's sharpness barrier audited clean, so the sole-remaining-content
claim stands in BOTH halves: (identification) full (MJ) ⟺ nested
(D₁+D₂)/m⁴ → 0 (PROVED modulo riders F-NORM/F-DMR/F-JOINT), and
(necessity) L²+diagonal+multiplier inputs provably cannot close it —
arithmetic input on the exchange correlations REQUIRED. **FRONTIER OF
RECORD = the exchange dispersion (EX); the dispersion itself: GAP.**
PS–EXW coherence checked (PS spends DMR arithmetic — wall-compliant,
not a counterexample to the wall).

BANKED CB-35..42: terminal identity; transfer inequality + layer-mass
criterion; binomial toolkit (unconditional); phase diagram (thin
θ < 7/8−ρ/4, moderate-deviation θ < 7/8+A²/2−ρ/4, curved band, ε_ℓ
critical-strip lemma); EXW wall; Theorem PS; exchange census +
frontier restatement. Rider F-JOINT registered. Four errata adopted
(q-collision, circle-max, CB-31 annotation, F-NORM/ν² extension).
MASS ACCOUNTING: 0% adversarial shave — the batch's closures are the
counting phase complete; the m⁴-scale bulk rides entirely on (EX).
The (EX) window prompt (issued to John this morning) is VALIDATED
against the audited frontier — E1-E6/X1-X6 all confirmed as stated.
NOTHING CLOSES. DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED.
Vault only.

## 118. BATCH-1 DIAL AUDIT ADJUDICATED (134/134 exact checks): all
## four audits ACCEPTED; 11 bank entries + **wall W12/AB**; class-II
## family input RESOLVED & BANKED (hybrid fourth moment, every 2^j);
## ★ the CHEAPER CONVERSION TABLE VERIFIED AT THE POINT — including
## its η-ANALOGUE b = 9/(10η+7) — but ADOPTION WITHHELD behind gates
## (G1) fresh-session confirmation + (G2) executed strip analysis;
## **DC 13/30 and DD 53/65 REMAIN OPERATIVE**; interim HOT-band rule
## (2026-07-21; FABLE_B1_DIAL_VERDICT.md; dial UNMOVED)

RE-VERIFIED IN EXACT FRACTIONS (adjudicator's fresh instrument, no
shared code): the binding X^{3/26} saving (max(36/26, 37/26, 36/26)
vs F6's 40/26; saving = (1−θ)(R−H) = 3/26 exact; honest budget
variant 38/26 = B1-N1); conversion endpoints (peaks (5/13, 9/13) and
(5/18, 2/3); ν_L = 5/(8+18γ); ties 9/13 at γ = 5/18, b = 2 at 7/18;
y(γ) ∈ (5/13, 1/2)); **the η-analogue: b = 9/(10η+7) — ties 30/13 at
η = 3/5, reaches b = 2 at η = 4/5.** B1-F1 and B1-R1 re-established
by a DIFFERENT method (breakpoint enumeration): the squared-only
route has a REAL gap (sup = 2/3 on (11/36, 7/18)) — the repaired
table needs ALL detector powers; the all-powers sup = 9/(8+18γ)
verified exactly at seven points; η-sweep 9/(10η+7) at five points.

**CLASS-II INPUT RESOLVED (the A6 blocker):** it is the HYBRID FOURTH
MOMENT — single-modulus, valid at EVERY 2^j, three lines from the
PROVED A1 occupancy display, reproduces the banked b₀ = 30/13 at
y = 5/13. BANKED as B1-BANK-11. So the candidate table has NO
unresolved citation — the remaining doubt is structural, not
bibliographic.

**CONVERSION DECISION (maximum skepticism, correctly):** adoption of
γ₀ = 5/18 / η₀ = 3/5 WITHHELD; **DC's 13/30 and DD's 53/65 REMAIN
OPERATIVE.** Grounds: (G1) the repaired table is audit-derived within
this same session family — the fresh-session second-confirmation
demand is unmet, and B1-F1 PROVES this genre hides corner gaps (the
squared-only version died exactly that way); (G2) only the σ = 7/10
POINT statement exists — DC/DD came with executed strip analyses;
A6 has only a continuity remark. STATUS: REGISTERED-PENDING behind
(G1)+(G2). **INTERIM HOT-BAND RULE (mandatory): windows landing
γ ∈ (5/18, 13/30] or η ∈ (3/5, 53/65] are graded UNMOVED but flagged
HOT-PENDING-CONVERSION** — they become dents retroactively if the
gates clear. The un-audited "1/4" fixed-point claim: rejected residue.
STAKES IF GATES CLEAR: dent threshold γ 13/30 → 5/18; η-axis
mass-accounting threshold 53/65 ≈ 0.815 → 3/5 = 0.6; FULL b = 2 at
η = 4/5 instead of η = 1 — the (CE) target would weaken from full
mass-flatness to an η = 0.8 fragment.

BANK: B1-BANK-1..11 (occupancy/capacity ≥8 windows; excess-depth +
X^{3/26} ≥5; all-shallow limitation; F6-split/F7-upgrade +
η-orthogonality rider; common-shift polarization; rank-one floor =
DD-tightness; resonant slice + rider F-A4-1; forced-depth lemma
(vacuous at binding); **wall W12/AB (dyadic amplitude blindness)**;
HS tool identity; class-II fourth moment); Frobenius exclusion =
DUPLICATE-OF-W10; zero-slack row (5 exact differences). GATES
WORKFLOW LAUNCHED: (G2) full strip analyses for both tables + (G1)
blind independent re-derivation. DIAL: b* = 30/13 at σ = 7/10, c* =
2/15 — UNMOVED (all axes; 𝒟*′ blocks both). Vault only.

## 119. CONVERSION GATES: **NOT CLEARED — NO ADOPTION; DC/DD REMAIN
## OPERATIVE.** (G2) CLEAN on both axes with CORRECTED tables — the
## thresholds γ₀′ = 5/18 and η₀′ = 3/5 SURVIVE both strips (the deep
## ends cap back: b = 2 at γ = 1/2, η = 1); cross-strip reconciliation
## EXACT. (G1) FAILED — the blind agent died on the 64k output limit,
## deliverable never existed; fail-closed = failed gate. G1 relaunched
## re-engineered (2026-07-21; FABLE_CONVERSION_GATES_VERDICT.md,
## 172/172 exact checks; dial UNMOVED)

**(G2-γ): honestly CORNER-CAPPED — corrected strip record:**
b*(γ) = 30/13 (γ ≤ 5/18); **(5−6γ)/(2(1−γ))** (5/18 < γ < 1/2); 2 (γ
= 1/2). Ties verified exact: 30/13 at 5/18; b = 2 at 1/2 (the point
table's 7/18 endpoint does NOT survive the strip — G2-E1 registered
alongside DC-E1). THE THRESHOLD 5/18 SURVIVES: any γ > 5/18 still
dents (e.g. γ = 0.35 → b* = 29/13 < 30/13). **(G2-η): STRIP-UNIFORM
— corrected record b*(η) = 6/(2+η) at σ* = 1−η/2** (per-σ form
b = max(2, 3/(σ+η))); threshold η₀′ = 3/5 survives; b = 2 at η = 1
(not 4/5); CORRECTED MILESTONES: b = 9/4 at η = 2/3 (vs DD's 13/15
for the same 9/4 — a real cheapening), 15/7 at 4/5, 90/43 at 13/15.
**CROSS-STRIP RECONCILIATION EXACT:** the η-file's independent γ-side
prediction ((5−6γ)/(2−2γ) at σ* = (4−6γ)/(5−6γ)) coincides
IDENTICALLY with the γ-file's executed result — two independent strip
executions agreeing in closed form.

**(G1): FAILED — NOT EXECUTED** (agent exceeded the 64k output cap;
FABLE_G1_BLIND.md never written; exhaustive search confirmed absent).
No divergence diagnosis possible; adoption required (G1) ∧ (G2) ⟹
WITHHELD. **OPERATIVE: γ₀ = 13/30 (DC), η₀ = 53/65 (DD).** The
registered-pending object is SUPERSEDED by the corrected pair (the
point tables 30/(8+18γ), 9/(10η+7) are σ = 7/10 columns only). HOT
bands unchanged ((5/18, 13/30] and (3/5, 53/65]); the conditional
regrade instruction now targets the CORRECTED record values. DD-E1
M-form mandate reaffirmed. STAKES RESTATED under the corrected pair:
adoption would cut γ₀ 13/30 → 5/18 and η₀ 53/65 → 3/5, and cheapen
the b = 9/4 milestone from η = 13/15 to η = 2/3 — but full b = 2
stays at γ = 1/2 / η = 1 (the caps restored the deep end).

**G1 RELAUNCHED, re-engineered against the output-cap failure** (the
d1-discharge fix: split into two small blind agents — γ-side and
η-side separately — writing derivations to files incrementally,
short final messages; blind = forbidden from all B1/G2/conversion
deliverables, deriving from mission normalizations + bank only;
separate comparator adjudicator). NOTE (honest scope): this is an
in-session blind approximation of the verdict's "fresh session"
demand; a genuinely EXTERNAL blind confirmation via a GPT window has
been offered to John as the stronger alternative. DIAL: b* = 30/13
at σ = 7/10, c* = 2/15 — UNMOVED. Vault only.

## 120. BATCH-2 TRIAGE: 10 (EX)-mission windows — ★ **COMPLETE
## UNCONDITIONAL CLOSURE OF D₁ (convergent ×10)**: the entire
## one-exchange family of the (MJ)/(EX) frontier is CLOSED at
## O_W(m³·polylog) = o(m⁴); D₂ proved O_W(m⁴) ARITHMETICALLY (sieve)
## with the exact Θ(m⁴) singular-series stopping point; ⚠ E1-ERRATUM:
## the prompt's CS-attribution for D₂ was MY error (m⁵ not m⁴; four
## windows caught it with attaining witnesses) — prompt-only, audited
## chain unaffected, conclusion superseded-true via the sieve;
## residual = Lemma R (bulk constant-matching); THE CONSTANT-MATCHING
## ROUTE identified as the kill-shot (2026-07-21;
## FABLE_BATCH2_TRIAGE.md; audit launched; dial UNMOVED)

**T1 (the batch's theorem):** |D₁(d,W)| ≪_W m³(log m)^{O(1)} —
convergent in ALL TEN windows with ≥4 distinct sieve citations (Ford
Thm 2.5/Cor 2.6; Halberstam–Richert; Ding–Verwee JNT 289 (2026)
L.3.2; one self-derived from Tao's fundamental lemma). Skeleton:
uniform fixed-shift pair sieve ≪ (H/φ(H))X/log²X; per-shift majorant
2^{−m}Σ|g·g∘T| ≪_W 1+H/φ(H); **the Romanoff order average
Σ_{a≠b}|2^b−2^a|/φ(·) ≪ m²** (Σ_q μ²(q)/(φ(q)ord_q2) < ∞ — four
elementary proofs + Erdős/Chen–Sun citations); weight m × m² pairs =
m³. Survives every c_ℓ^{−2} division. The m-WEIGHTED half of the
exchange mass is GONE.

**T2:** D₂ divisor-incidence N_q ≪ m³(m/e(q)+1) ⟹ Σ_{Q_m}S₂(h_Q) ≍
m⁴ (both directions — lower via S₂ ≥ 2C₂) ⟹ **|D₂| ≪_W m⁴ PROVED**
+ the termwise sieve provably stops AT critical scale. Sector
closures (all proved, all vanishing fractions): equal-gap Θ(m³) via
h = 2^u(2^t−1)(2^r+1) + NEW plus-sign Romanoff average Σσ(2^r+1) ≪
M; translation sector; gap/span/collision/slab sectors to Θ(1/log m·
loglog m). RESIDUAL = **Lemma R**: bulk prime-vs-model dispersion on
the density-1 separated family; several windows PROVED (EX) ⟺
Lemma R. Bank candidates: per-shift majorant (any lacunary family);
Romanoff toolkit incl. plus-sign average; incidence counts; exact
binary-shift S₂; the ⟺ reduction.

**T4 (E1-ERRATUM — disclosed, mine):** the (EX) prompt's E1 claimed
"trivial CS per shift gives D₁+D₂ = O(m⁴)". TRUE for D₁ (m²·m·m);
**FALSE for D₂** — literal CS gives m⁵, and four windows constructed
attaining witnesses (constant-√m field: D₂ = m·2^{−m}ΣC(m,k)C(k,2)
C(m−k,2) ≍ m⁵; layer Johnson eigenfunction Θ(m⁵)). The claim was MY
prompt gloss, NOT in the audited chain (§117/CB-35..42 contain only
the equivalence + D₀ = O(m³) — audit to confirm no contamination).
The CONCLUSION is now TRUE with corrected pedigree: the SIEVE (T2)
gives m⁴. Corrected room ladder: CS-trivial m⁵ → sieve-critical m⁴ →
target o(m⁴) → diagonal m³. Windows behaved perfectly fail-closed:
flagged the inconsistency, refused to insert a fudge factor, AND
proved the corrected bound.

**T5 (the kill-shot candidate):** (EX) is now exactly "beat the
sieve constant on the D₂ bulk." Mechanism to test: as W_ℓ grows,
β_{W_ℓ} absorbs the p | W_ℓ local factors of S₂(h); the per-shift
sieve-vs-model discrepancy localizes to the p ∤ W_ℓ TAIL — and the
order-sum tail is SUMMABLE-SMALL (Chen–Sun ≤ 2.7961 logD/D past
order D). If the discrepancy constant → 0 along W_ℓ, (EX) CLOSES.
Every ingredient is banked or in this batch. AUDIT LAUNCHED (D₁
closure verification; D₂/S₂ bookkeeping; E1 contamination check;
constant-matching feasibility + strike spec). G1-retry still
running. DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED. Vault
only.

## 121. BATCH-3 (first 3 of the rolling BULK windows): ★★ **ROUTE-I-
## ERRATUM — the prompt's scalar exchange-integral identity is
## REFUTED at critical scale** (binary carry aliases; density-one
## labels; ≥ m⁴/1024 excess; explicit PRIME witness 229469/166043 at
## m = 16, Pocklington-certified) — orchestrator's error, prompt-only,
## Lemma R and the audited cube-side chain intact (audit sweeping);
## ★★★ **THE REPAIR: the TERNARY CARRY-FREE LIFT** — one auxiliary
## phase J₃(x)φ makes the exchange integral EXACT on T² (base-3
## admits no carries at coefficient height 2); fiberwise 1−o(1)
## localization proved; **NEW FRONTIER CANDIDATE = LIFT-HARD**
## (2026-07-21; FABLE_BATCH3_TRIAGE.md; audit launched; dial UNMOVED)

THE ERRATUM (mine; disclosed): Route I claimed ∫|P|²|G|² = D₂+D₁+
diag. FALSE — the scalar integral enforces only Σc_a2^a = 0,
c ∈ [−2,2]^m, and binary carries alias: Hamming-8 family (6·C(m−4,4)
labels × 2^{m−8} aliases, masks REVERSED, same layer/shift) and an
independent Hamming-6 family both give critical-scale excess
J₂−D₂ ≥ m⁴/1024 (constant field) and ≥ κ_W m⁴/1024 (model). A
certified PRIME pair witness kills any hope it misses ν-mass. PROVED:
cardinality/majorant/endpoint arguments cannot remove the aliases.
SCOPE: prompt-only; Lemma R is defined on D₂ directly; §117's
frontier/census is m-torus-side; batch-2's D₁/D₂ results use only
masked-⊆-interval positivity — expected clean (audit certifying).

THE REPAIR (the campaign's most novel object, window-produced):
P̃(θ,φ) with auxiliary ternary phase J₃(x) = Σx_a3^a, G̃(θ,φ) with
T_A = Σ_{a∈A}3^a: 2^{−m}∫∫_{T²}|P̃|²|G̃|² = D₂ + (m−2)D₁ + C(m,2)·
2^{−m}Σ|f|² EXACTLY — φ-orthogonality forces Σc_a3^a = 0, and
|c_k|3^k ≥ 3^k > 3^k−3 ≥ |Σ_{a<k}c_a3^a| ⟹ c ≡ 0 (verified
independently). The false route = the φ = 0 FIBER; truth = the
φ-AVERAGE. PROVED unconditional: fiberwise hard-core localization —
outside {|F̃| > √m·r} ∩ {|P̃| > 2^{m/2}m/s}, every θ-fiber is
o_W(m⁴) UNIFORMLY in φ (sub-Gaussian MGF holds uniformly — the
3^aφ-coefficients are unimodular); meas ≤ min(4e^{−r/4}, C_Ws²/m).
**LIFT-HARD** (the corrected sole remaining lemma): c_ℓ²-normalized
φ-average of the joint-large-value mass → 0; LIFT-HARD + banked D₁ +
diagonal ⟹ Lemma R (proved assembly).

SURROGATE RESULTS (banked-candidate): fixed-W major-arc matching
COMPLETE with **primorial cancellation** (W_R = Π_{p≤R}p ⟹ the
entire fixed-R main term of g IS ZERO — the constant-matching
mechanism works exactly where designed); Vaughan middle-dyadic-spine
estimate (m − O(log m) of the spine exponents closed, surrogate-
side); sub-level/moment machinery (∫|F|^{2r} ≤ r^r r! m^r, exact
2nd/4th moments). Lemmas A (growing denominators) and J (joint
high values) displayed. True-D₂ label-density closed this batch: 0
(all three windows exactly honest). MORE WINDOWS ROLLING IN — digest
will be extended. AUDIT LAUNCHED (refutation + contamination sweep +
lift verification + LIFT-HARD strike spec). DIAL: b* = 30/13 at
σ = 7/10, c* = 2/15 — UNMOVED. Vault only.

## 122. BATCH-3 ADDENDUM (4th rolling window): Route-I refutation
## confirmed ×4 (smallest prime witness yet: 131→149 at d = 8, mask
## fails); ★ SECOND INDEPENDENT REPAIR — the SIXTEEN-SECTOR WALSH
## EXPANSION (D₂^all = (1/16)·surrogate + 15 digital-twist sectors;
## Lemma E = twist aggregate negligible); ★★ THE D₁→D₂ BOOTSTRAP —
## our banked D₁ closure recycled as a weighted moment closes the
## ENTIRE low-|F| region at exact quantile normalization with NO
## prime minor-arc input, localizing the unresolved scalar mass to a
## set of measure O_ℓ(m^{−2}) (Lemma H); assembly of record #2:
## **H + E ⟹ Lemma R** (2026-07-21; digest U4; dial UNMOVED)

Two independent repairs of the carry-broken route now stand:
(REPAIR A, §121) the ternary lift — exact T² identity, remaining =
LIFT-HARD; (REPAIR B, this window) the Walsh-sector expansion —
remaining = H (high-amplitude scalar set, measure O(m^{−2})) + E
(15 twist sectors). CONVERGENCE FINDING: both hard cores are the
SAME GENRE — prime(-pair) sums twisted by digital functions at
selected binary positions (Mauduit–Rivat territory; the running
strike-spec audit's M-R applicability assessment now serves both
repairs at once). CONSISTENCY: the window independently re-derived
the masked square 2^{−m}Σ|U₂f|² = D₂^all + D₁^all + D₀^all with
U₂ = the audited T_m and the EXACT (m−k−1) multiplicity —
re-confirming §117's cube-side census from scratch (further evidence
the banked chain is uncontaminated by ROUTE-I-ERR). The D₁ BOOTSTRAP
is the campaign's first instance of a banked closure being consumed
as FUEL for a further closure (the D₁-weighted moment ∫|A|²|F|² ≪
m²) — bank candidate alongside the joint-modulus Q = 2^RW major-arc
trick and the one-sided DMR layer removal. Literal-bulk closed: 0%
(window exactly honest). More windows rolling; batch-3 audit,
batch-2 audit, G1 retry all in flight. DIAL: b* = 30/13 at σ = 7/10,
c* = 2/15 — UNMOVED. Vault only.

## 123. BATCH-3 COMPLETE (windows 5-9): ★★★ THE TRUE MASKED OBJECT
## OPENS — cross terms (νβ, βν) and model term (ββ) of the LITERAL
## bit-masked D₂ CLOSED UNCONDITIONALLY at fixed W by two independent
## routes (four-endpoint averaging after endpoint-class concentration;
## regular-profile factorization) ⟹ **D₂(d,W) = [masked νν] −
## M_W·m⁴ + o_W(m⁴): Lemma R's critical content is now PURELY the
## masked prime-prime average** (PP + QF-floor ⟹ R, proved); ★★ the
## analytic bridge kit lands (κ-layer removal; uniform McDiarmid
## averaged-mask factorization H = (1/16)D_L·P_K + O(Xm^{7/2}√log m);
## HALF the dyadic spine closed on the TRUE object at narrow radius;
## multitorus Bessel-tail machinery, Lemma L2 ⊃ Lemma R; base-B ≥ 3
## carry-free codings, ternary minimal); refutation ×9 with balanced
## carry expansion (alias labelled mass ≥ (53/27) × genuine — the
## surrogate is majority-alias) and minimal prime witness 83→101 at
## m = 5; new walls: Green–Tao restriction route REFUTED (fixed
## p > 2), dyadic q-cancellation exact failure, q | 2W erratum catch
## (odd-only arcs lose half the main term) (2026-07-21; digest U5;
## u5-audit launched; dial UNMOVED)

The frontier is now ONE object with four proved-equivalent
coordinates: masked-PP ⟺ Walsh 15-sector aggregate (E) ⟺ LIFT-HARD
(T², ternary) ⟺ multitorus L2 ⟺ masked minor-arc dispersion — pick
the packaging per tool. Everything else that was open this morning
on the softest route (cross terms, model term, layer transfer, the
bridge, sectors of the spine) is CLOSED or superseded. Honest
status: literal-bulk fraction closed by the batch = 0%; Lemma R
OPEN; masked-PP is Goldbach-adjacent in the worst case but is a
FAMILY-AVERAGED upper asymptotic with 1/16-density masks — the
precise gap between it and provable technology is what the u5-audit
strike-spec must map. DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 —
UNMOVED, and the entire front remains dial-free. Vault only.

## 124. BATCH-3 WAVE 3 (windows 10-13): ★★ TWO ADVERSARY WALLS —
## the Thue–Morse witness (Walsh side) and the Riesz-product witness
## (lift side), both at exact L² normalization, PROVE the remaining
## core cannot be closed by measure/L²/sup analysis alone: the
## arithmetic structure of g = ν − β must enter (masked-PP's
## difficulty class is now PROVEN-arithmetic, not maybe-analytic);
## ★★ HBP PEAK SECTOR CLOSED (Heath-Brown–Puchta Lemma 1 + Vaughan,
## margin 2θ−1 = 109/154 exactly, 10^{−8} excess): surrogate band
## narrowed to m^{1/2+α} < |F| < 0.863665m; ★ the MARKER FAMILY
## (bases 3/4/5 all carry-free; base-4 = working coordinate: exact
## ∫|G₄|⁴ = C(m,2)(3m²−11m+11), hard-core reduction to measure
## O(m^{−2/3}), preimage-grid sampling closes all depths
## r ≤ m −(1+ε)log₂m); ★ dyadic Haar-variance identity (spine ⟺
## paired-class variance mod 2^s, tied to the open individual-
## variance problem); D₁-bootstrap confirmed on T² with c_ℓ-adapted
## thresholds; Pintz–Ruzsa 0.789401-contraction imported (fixed
## constant insufficient — Lemma R needs a VANISHING constant);
## Bourgain prescribed-digits BARRED (L-functions); candidate (3.2)/
## (QF) glosses flagged candidate-only (2026-07-21; digest U6;
## dial UNMOVED; audits in flight: u5, batch3-lift, batch2-adj, G1)

The day's picture: 13 windows have (1) killed the false route with
~13 independent proofs, (2) built three exact repairs (ternary/
base-4/base-5 lifts + Walsh sectors + multitorus), (3) closed the
cross/model terms of the true masked object unconditionally at
fixed W, (4) closed the low-amplitude region, the HBP peak, the
preimage-grid spine, and half the dyadic exponents, and (5) proved
via adversary witnesses that what remains — ONE arithmetic
dispersion estimate in four equivalent packagings — genuinely
requires prime-vs-model cancellation on digital large-value sets.
The u6 content (adversary walls, HBP margin arithmetic, G₄ fourth
moment, preimage grids, Haar-variance identity, PR/HBP/Leung
citations) queued for audit. DIAL: b* = 30/13 at σ = 7/10,
c* = 2/15 — UNMOVED. Vault only.

## 125. WAVE 4 (windows 14-15 + SIX blind full-program audits):
## ★ third repair — the TERNARY FINITE-HASH (O(log m) hash
## coordinates, deterministic by pigeonhole; corollary: the classical
## scalar exchange integral carries weight 1/Q_m ≍ m^{−2} in the
## corrected average — the Boolean main term lives ONLY in the
## nonzero digit characters); ★ candidate unconditional PROOF of the
## averaged Romanoff tail (M) from banked inputs (large-prime split
## included) — under audit; ★★★ SIX BLIND AUDITS (John's third
## mission type, audited-chain use FORBIDDEN) all returned NOT
## RESOLVED — and each independently re-derived our exact
## decomposition (local model + lower-tail hypothesis + W-conditioned
## dispersion), confirming the frontier is canonical and our grading
## honest; ★ new proved wall: UNCONDITIONED global variance is FALSE
## (mod-3 witness, V ≥ (1/16)XL⁴) — W-conditioning is mandatory;
## ★ literature of record: Pan 2011 (|A| ≫ X^{1−o(1)} — the
## exceptional set is large), Ding–Sun–Zhao 2026-07-06 (improved
## lower bound — the problem is active THIS MONTH), Elsholtz–
## Schlage-Puchta ⟹ upper density of A ≤ 0.392352 (best published
## unconditional upper bound; our program's target is the jump
## 0.392352 → 0) (2026-07-21; digest U7; u7-audit launching;
## dial UNMOVED)

PROCESS NOTE: the six blind audits are the strongest external
validation of the campaign's integrity to date — independent
reconstructions converge on the same two unproved nodes we carry
((3.2)-role + (QF)/Lemma-R-role), grade the same items PROVED that
we have banked (truncation, prime-power removal, W-local model,
transfer criterion, dyadic descent), and none found a claim of ours
overstated. The e_W/c_W² ratio caution matches our quantile-floor
discipline. DSZ 2026 confirms competitive activity on the LOWER
bound side; nobody has the upper. DIAL: b* = 30/13 at σ = 7/10,
c* = 2/15 — UNMOVED. Vault only.

## 126. WAVE 5 (windows 16-22): ★★ MASKED MAJOR ARCS CLOSED ON THE
## TRUE OBJECT — exact reduction of record D₂(d,W) = [masked minor
## integral] + o_W(m⁴) with R-MINOR ⟺ LEMMA R proved (the frontier
## is now ONE minor-arc integral, sixth equivalent packaging);
## ★★★ THE MIDDLE-BOX THEOREM — first defeat of the Walsh-twist
## obstruction: on the label box J_ε = [εm,(1−ε)m] (positive density
## (1−2ε)⁴ → 1), every nonempty mask character has Fourier support
## at middle 2-power denominators X^ε ≪ q* ≪ X^{1−ε} — Vaughan's
## range — giving power savings on all captured arcs ⟹ all four
## masks + all constants matched on major arcs for the whole box
## ("TWISTS ARE MINOR-ARC OBJECTS" — the mechanism of record for
## the endgame); ★ equal-layer census 80/27 (kills equal-digit-sum
## projector repair); ★ exact shift-multiplicity classification
## (r ≤ 3, exact n₁/n₂/n₃, Σr² = M_m + 2(m−4)²(m+1) — Route II
## input); ★ complete-grid spine on the exact lift (all dyadic
## levels ≥ m²polylog, NO prime input); finite-hash independently
## re-derived (×2); DMR layer-swap caveat quantified (loses
## m^{1−2η₀} at η₀ ≤ 0.17 — bridges must route around)
## (2026-07-21; digest U8; u8-audit launching; dial UNMOVED)

The 22-window battle map: everything except ONE masked minor-arc
integral is closed or provably equivalent; that integral requires
arithmetic input (W16-TM/W17-RIESZ); the twists that guard it fall
on major arcs to the middle-denominator mechanism. The endgame
prompt will be built on: the masked-minor reduction + the
middle-box mechanism extended to minor arcs + the arithmetic-
dispersion toolset (Vaughan bilinear on the hash/lift characters).
DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED. Vault only.

## 127. WAVE 6 (windows 23-28): both U8 stars INDEPENDENTLY
## REPLICATED — masked slow-diagonal major closure (even-denominator
## coefficient exactly zero) and twists-are-minor-arc mechanism (now
## on a DENSITY-ONE box J_m trimming only (log m)² exponents);
## ★ Walsh-sector L² ledger R_s ≪ m^{s+1}H^{4−s}: s = 0,1 sectors
## CLOSE on density-one angles, wall exactly at s = 2 (m^{1/5}
## excess); ★ archimedean mismatch α_X(h) — bridges need h-dependent
## 1/(16α_X(h)), no scalar deconditioning exists; ★ exact 2-adic
## collision census E_j(m) closed-form — spine kernel critical at
## every proportional depth; ★ THE spine object named: signed
## residue-difference dispersion Σ_{a odd}|P(a/q)|² =
## (q/2)Σ|S_u − S_{u+q/2}|² mod 2^r; ★ explicit (QF): η(W_ℓ)/c_ℓ² → 0
## with η(W) = Σ_{r∤W}μ²/(Π(p−1)ord_r(2)) + Σ_{s∤W}μ²/Π(p−1)²;
## collar per-ℓ positive-density theorem (honest: α_ℓ may vanish —
## Y2-boundary, thin-mass trick) (2026-07-21; digest U9; u9-audit
## launching; dial UNMOVED)

The endgame problem statement is now fully explicit: close the
s ≥ 2 Walsh sectors + the high-F core of the masked minor integral,
whose dyadic spine is a signed residue-class dispersion at 2-power
moduli where the kernel provably carries critical energy. Arithmetic
input mandatory (W16/W17); analytic room exhausted at s = 2.
DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED. Vault only.

## 128. BATCH-2 AUDIT VERDICT LANDS (wf_34d4e76e resumed adjudicator;
## FABLE_B2_VERDICT.md + 66/66- and 10/10-passing certificates):
## ALL THREE AUDITS ACCEPTED. ★ BANKED: Theorem D1-C (the complete
## unconditional D₁ closure |D₁| ≪_W m³·polylog — numerically
## certified, byte-matched tables d = 16..18); BD2-1..6 (the D₂
## sieve chain: divisor incidence + ΣS₂(h_Q) ≍ m⁴ both directions,
## exact-Fraction certified m = 8..12, ratio → 0.375); ABS-1;
## LEMMA M. ★ CW-1 RATIFIED + STRENGTHENED: constant-matching
## REFUTED-AS-NAIVE, now parity-litigation-proof — ANY fixed κ > 1
## kills the route (c_ℓ⁻² diverges) and κ_eff = 1+o(1) is
## definitionally the twin-prime asymptotic; no third branch.
## ★ AD-1 (adjudicator repair): the constant audit's absorption
## lemma used an invalid linearization of |S₂^{(>W)}−1|; repaired
## via two-factor split + exact positive expansion
## Π₁−1 = Σ_{q|h_{>y}}μ²(q)/φ₂(q) + m-independent tail_y → 0
## (certified 0.0114 → 1.46e−5 across y = 50..50000); lemma TRUE,
## now PROVED; strike-spec quantifiers unchanged. Errata adopted:
## E1-ERR, E117-1, w2-eigenvalue (E₂(1) formula refuted −189/30 vs
## 189/15), φ→φ₂ slip, cosmetic E-B2V-1. STRIKE SPEC ADOPTED:
## EX-1 (one-sided averaged excess) + SS-2 (F-DMR hybrid,
## CITED-reachable) + SS-3 (2-adic Postnikov pre-completion);
## naive constant-matching windows BANNED. NOTE THE COHERENCE:
## SS-3's 2-adic completion target is exactly the §127 spine object
## (signed residue-difference dispersion mod 2^r) — two independent
## roads naming the same endgame. (EX) remains GAP. NOTHING CLOSES.
## (2026-07-21; 7 audits still in flight; dial UNMOVED; vault only)

## 129. WAVE 7 (windows 29-40): ★★ THE GROWING-BASE LIFT
## (Q_m = m²+1) — carry-free at ALL moment orders ⟹ exact
## multinomial/Bessel moments, true exponential fiberwise tails,
## low-region closed to m^{3/2}/log m AND extreme region closed
## above αm² for α > log2/2 via Bessel-rate large deviations
## I(ρ) = sup(ρs − log I₀(s)) — BOTH amplitude ends of the exact
## carry-free object now closed unconditionally, residual = one
## intermediate band; ★★ the MMR citation route (Martin–Mauduit–
## Rivat, J. Inst. Math. Jussieu 18 (2019)) — strongly-b-additive
## local theorem at b = 2^{ord_W(2)} gives residue-class bit
## balance for a.a. primes ⟹ cross terms on actual cylinders:
## the Y6-contemplated hybrid citation made concrete (verification
## pending); ★ ternary near-peak spine theorem (deterministic
## e^{−0.32m} peak closure, Lemma IM ⟺ Lemma R upper side);
## ★ exact ∫|G|⁴ = (3/2)m⁴−3m³−17m²+(85/2)m+8 + full multiplicity
## histogram (collision excess 2(m−4)²(m+1) confirms U8(c));
## 53/432 census now derived THREE times independently; five
## certified prime alias witnesses. Replication density extreme —
## the picture is stable. (2026-07-21; digest U10; u10-audit
## launching; dial UNMOVED; vault only)

## 130. WAVE 8 (windows 41-43): replication wave. HBP-affine
## surrogate threshold improved to λ* = 0.799018841 (from 0.863665;
## PR's 0.789401 adjacent, different input); vertex-dispersion
## Parseval form with Lemma MR ⟺ Lemma R equivalence proved (second
## square-function derivation); SECOND independent derivation of
## the block-histogram + Martin–Mauduit–Rivat citation route for
## the cross terms (U10(b) now ×2, banking pending citation
## verification in u10-audit); base-5 fourth moment cross-checks
## the carry-free census exactly. No new audits needed — all three
## fall inside running u5/u6/u10 scopes. (2026-07-21; digest U11;
## dial UNMOVED; vault only)

## 131. U5 ADJUDICATED (wf_99207c3d resumed; FABLE_U5_VERDICT.md +
## FABLE_U5_VERDICT_check.py all-pass, exact rationals, fresh code
## at W = 7 vs audits' W = 15): ALL THREE AUDITS ACCEPTED.
## ★★ IDENTITY OF RECORD BANKED: D₂(d,W) = [masked νν] − M_W·m⁴
## + o_W(m⁴) at EVERY fixed odd squarefree W, with
## M_W = (1/(64 r_W⁴))Σ_{quadruples mod r_W}σ_W(2^j+2^{j′}−2^i−2^{i′})
## — both sides machine-verified at W = 7 (M_7 = 245/15552) and
## W = 15; four-endpoint key step re-proved + machine-asserted over
## all Q_m at m = 14. ★★ POSITIVITY COROLLARY: the LOWER side of
## masked-PP is already proved (Q ≥ 0 + banked D₀/T1) — the open
## content of the entire problem is the UPPER side only.
## ★ BANKED: reversal involution [βν] = [νβ] (exact finite-m
## identity); σ_W census with κ_W^m error; U5-K1 (κ-layer removal,
## CONDITIONAL CITED-DMR, exponent min(2η₀, 1/2−ε), binding only if
## η₀ > 1/4); U5-BR McDIARMID AVERAGED-MASK FACTORIZATION
## H = (1/16)D_L·P_K + O(Xm^{7/2}√log m) — UNCONDITIONAL, the kit's
## strongest piece (θ = 1/3 counterexample certifies averaging not
## removable); U5-SP narrow spine (COND Vaughan+K1); U5-LV (ceiling
## t < 3/4 exact); 8^k k!m^k moments + c₀ = log2/32; multitorus
## toolkit + assembly L2 ⟹ D₂ = o_W(m⁴) (L ≤ m caveat; L2 = GAP =
## the frontier); base-B ⟺ B ≥ 3. ★ CARRY TABLE OF RECORD adopted
## with CORRECTION: the 1/256 figure was single-construction — the
## complete first rung is (1/64)m⁴ = the ENTIRE genuine mass;
## 1/1024 exact for one of nine r = 2 configs; 53/432 chain
## re-verified incl. closed-form remainder identity. ★ Walls
## W14-RESTRICTION + W15-SPINE-POINTWISE adopted; Q2W-RIDER
## registered (fixed-W arc computations must include even q | 2W).
## ★★ FRONTIER OF RECORD: MASKED-PP (upper side), four packagings —
## (1) Walsh-E, (2) LIFT-HARD [QUARANTINED pending batch3-lift-
## audit incl. M-R applicability], (3) multitorus-L2 (strictly
## stronger; carry kernel/T1 normalization flag), (4) masked-
## dispersion. LEAD RECOMMENDATION: packaging (4) entered through
## unconditional U5-BR, with K1/SP/LV as base camp, W14/W15 as dead
## ends. Carried flags: kernel-multiplicity/T1 one-line check
## mandatory in any L2 spec; two window files not on disk
## (reconstructions stand, bank leans on neither). Inconsistencies:
## all resolved or apparent-only. NOTHING CLOSES. (EX)/Lemma R
## remains GAP. DIAL UNMOVED. (2026-07-21; 8 audits still in
## flight; vault only)

## 132. U7 ADJUDICATED (wf_6efc10e7; all three agents clean):
## ★★★ THEOREM RT BANKS AS PROVED — the averaged Romanoff tail:
## the fixed-W-to-∞ singular-series passage ON THE Q_m AVERAGE is
## now UNCONDITIONAL (chain re-derived end-to-end from banked
## inputs: BD2-1 incidence + Romanoff order sum ×3 + Mertens CITED;
## smooth/rough split load-bearing and correctly placed — size-only
## alternative FAILS at ≍ m; one-sided positive part, BEFORE c²
## division; (QF) proper and Lemma R untouched). The (M)/RT rider
## is DISCHARGED. ★★ B3-H1..H8 BANK: finite-hash repair fully
## adopted (suppression exactly 3^{−r}, exhaustively re-verified;
## averaged identity to 1e−14 independent conventions; alias bound;
## pigeonhole J = D₂ + O_W(m³polylog); B3-H5 zero-slice corollary
## as WEIGHT statement with mandatory rider — the scalar object
## itself stays critical/majority-alias, Boolean main term lives
## only in t ≠ 0 ternary characters; hybrid fourth moment 2m²−m
## per-slice EVERY t; hash↔lift doctrine: truncation degenerate /
## full-rank = lift / generic rank-r = new compression).
## HEC ≅ masked-PP = FIFTH packaging (GAP). ★★ W18-GLOBALVAR
## REGISTERED: unconditioned global variance FALSE at critical
## scale — mod-3 class system (9/4, 3/2, 9/4)L² attains
## V ≥ (1/16−o(1))XL⁴ for ANY class-constant comparator (hand +
## machine re-derived; independent sieve X = 2·10⁶ matches 1/32
## exactly); kills every unconditioned global-model (QF)/dispersion
## variant; W-conditioning (3 | W) is ARCHITECTURE; complements
## W13/CARRY. ★★ LITERATURE CONFIRMED ×4 (independent re-fetch):
## Pan 2011 (prime powers, N* ⊆ A, x^{1−ε} — E-U7-1 no-sqrt
## ratified); DSZ 2607.05357 (lower bound only, no density claim —
## E-U7-2 ratified; no priority collision; their growing-W
## exceptional classes structurally motivate our fixed-W-then-limit
## architecture); ESP Math. Z. 288 Thm 1 verbatim (liminf ≥
## 0.107648, all integers); Bloom #9 OPEN (2026-04-07).
## ★ UD-RECORD ADOPTED: d̄(A) ≤ 0.392352 = the program's
## PROVED-partial upper-density bound of record (chain re-derived;
## limsup/liminf bookkeeping clean; folklore caveat retained).
## ★ Blind-audit correspondence ACCEPTED (role-correspondence only,
## §94): six independent reconstructions converge on OUR two open
## nodes — (3.2)-role lower-tail + (QF)+masked-PP dispersion —
## strongest external evidence the decomposition is canonical.
## Ledger edits adopted: R1 ((3.2) also in c_W-min-floor form —
## composes with W18); R2 (tracked display RB: e_W/c_W² → 0 along
## W_ℓ). NOTHING CLOSES Lemma R. DIAL UNMOVED. (2026-07-21;
## 7 audits in flight; vault only)

## 133. U6 ADJUDICATED (wf_f96e9357; 28/28 adjudicator checks,
## FABLE_U6_VERDICT_check.py independent of both audit scripts):
## ★★ W16-TM AND W17-RIESZ REGISTER AS WALLS OF RECORD —
## masked-PP is PROVEN-ARITHMETIC in the exact fenced sense:
## soft-input-only closures of ANY packaging (or J/HC/H) are
## PRE-REFUTED. TM per-label floor 2^{m−5} STRICT (min (21/512)2^m
## over all 1260 labels at m = 10; both uniformity pillars
## machine-verified); Riesz concentration ρ⁴/64·m⁴ − O(m³)
## (digest's /256 was 4× conservative). Open exits preserved:
## g-arithmetic lanes, hybrid chains, W-structure. ★★ HBP
## PEAK-SECTOR CLOSURE BANKS: ∫_{minor ∩ {|F| ≥ 0.863665m}}
## |Q|²|G|² = o_W(Xm⁴) — margin TRIPLE-computed (paper 1e−8
## conservative; two independent recomputations F(1.181,16) =
## 4770.13773, E(0.863665) = 0.7077937055, true excess 1.4977e−6
## over 109/154; exact-rational bookkeeping 1 − 45/308 = 263/308);
## Lemma 1 is L-function-FREE (martingale/Chernoff + dyadic
## self-similarity), paper's L-function half unconsumed —
## admissible. Surviving band: m^{1/2+α} < |F| < 0.863665m.
## Display-debt U6-S-D1 (routine Vaughan wrapper) non-blocking.
## ★ AUDIT DEBT D2 — DO NOT CONSUME: U11(a)'s λ* = 0.799018841
## refinement is UNAUDITED; 0.863665 REMAINS THE BANKED CEILING.
## ★ LEDGER RULING (numbering collision, parallel adjudicators):
## u7's W18-GLOBALVAR (§132) KEEPS W18; u6's one-threshold wall is
## RENUMBERED **W19-1THRESH**: one-threshold sub-Gaussian ×
## sup-Vaughan chains dead below ρ = 0.912 even idealized
## (12log2/5 = 1.6636 > 1); idealized threshold 0.9120 sits inside
## the HBP-closed sector. ★ BANKED: U6-T1 marker family + coding
## interchangeability; U6-T2 ∫|G₄|⁴ = C(m,2)(3m²−11m+11) EXACT
## (re-derived from scratch, integers to m = 60) + Markov ≤
## 1.5m^{−2/3}; U6-T3 base-4 hard-core reduction = REDUCTION OF
## RECORD for amplitude localization (parameter-free m^{7/6},
## polynomial measure; ROLE-SCOPED: the 1D marker discards the
## arithmetic phase — arc-structure consumers stay in
## true-phase/2D coordinates; supersession does not deprecate the
## lifts; high-|G₄| mass = GAP = masked-PP); U6-T4 preimage grids
## (all depths r ≤ m − (1+ε)log₂m); U6-T5 Haar-variance identity
## exact (Lemma DV GAP); U6-T6 c_ℓ-kit. ★ Citations: PR Lemma 6
## VERIFIED (PR II L6 = PR I Cor. 2; Vaughan-4/5 pairing pinned,
## NOT 263/308-compatible; fixed contraction insufficient — Lemma R
## needs a VANISHING constant); Leung 2402.07941 VERIFIED (upgrades
## hedge); Bourgain II BARRED verbatim (one-prime; r = 4
## density-1/16 = the one-prime masked-νν analogue, proved WITH
## L-functions — the exact statement we must reach WITHOUT them).
## (3.2)/(QF) glosses candidate-only CONFIRMED — audited chain's
## formulas govern. Debts: D3 κ = cos(π/8) unbanked residue
## (harmless); D6 namespace caution (DH-campaign W13 files ≠ wall
## W13/CARRY). Literal bulk closed by the U6 cycle: 0%. Frontier
## identity unchanged — now HARDNESS-CLASSIFIED, sector-narrowed,
## localization-normalized. DIAL UNMOVED. (2026-07-21; 6 audits in
## flight; vault only)

## 134. BATCH-3 LIFT ADJUDICATED (wf_1f0448ec; FABLE_B3_VERDICT.md;
## 20/20 fresh-code certificate): ALL THREE AUDITS ACCEPTED.
## Ternary carry-free lift BANKS (kernel enumerations exact; alias
## family 6C(m−4,4)2^{m−8} re-constructed independently; the lift
## excludes PRECISELY the refuting mass — all 360 alias pairs +
## the 229469/166043 prime witness have scalar solutions but ZERO
## joint binary+ternary solutions). Primorial cancellation exact in
## ℚ at W = 15/105/1155. Multiplicity reconciliation CONFIRMED
## (census m−k−1 vs lift m−2: same masked families, different
## kernels, both under D1-C's absolute-majorant machinery).
## ★ LIFT-HARD ⟹ Lemma R assembly VALID — QUARANTINE LIFTED —
## with binding pin V-1: use the COLLARED field f = g·1_{K_m}
## (uncollared silently imports an unbanked DMR layer-removal
## rider). ROUTE-I-ERR ledger text adopted verbatim; Lane-B-first
## strike order ratified. Label-density closed by batch 3: 0.
## DIAL UNMOVED. (2026-07-21; 5 audits in flight; vault only)

## 135. U8 ADJUDICATED (wf_c131a5ec; Lemma 7.4 personally re-proved
## + 39,736-case exhaustive; Prop 6.7 limit order verified by hand):
## ★★ REDUCTION OF RECORD RATIFIED: D₂(d,W) = P_m(T∖M_m(W)) +
## o_W(m⁴) with R-minor ⟺ Lemma R — graded PROVED modulo the
## banked ledger [B1/B2 = u5 queue items]; SINCE u5 ADJUDICATED
## CLEAN (§131), THE REDUCTION AUTO-UPGRADES TO FULLY PROVED.
## Binding normative conditions now part of the statement:
## A1 per-arc L¹ assembly (global Cauchy–Schwarz PROVABLY
## insufficient — m^{17/4}√(WT)); A2 double counting (per-cylinder
## prime mass not a primitive); A3 L = ⌈log²m⌉ pinned; A4 slow
## scale T = min(m^{1/8}, ε^{−1/3}, τ^{−1/2}), no η₀ lower bound;
## A5 standing: NO two-prime DMR layer swaps. ★★ MIDDLE-BOX
## FOUR-MASK THEOREM BANKED; mechanism of record REGISTERED:
## "twists are minor-arc objects" + the B10 transformation lever
## (twist sectors reduce to untwisted middle-spine mass).
## ★ CENSUS BLOCK BANKED: 80/27 census with the 53/432 consistency
## lemma — the (s+1)² series' s = 0 stratum = the intended 1/16 and
## the s ≥ 1 tail = U5's balanced-carry series TERMWISE (same
## series, two coordinate systems, independent windows);
## central-binomial gloss STRICKEN (= 2/√3−1 ≠ 5/27);
## shift-multiplicity classification (enumeration m = 8..13 exact);
## complete-grid lift spine (conditions {R ≤ H/4, Q ≥ m²R_m}
## sufficient; "(8.5)" surfacing check registered); phase-alignment
## localization (side condition L ≤ m/4 carried). ★ CITATION
## CORRECTION OF RECORD: "Montgomery–Vaughan Thm 17.1" locator
## REFUTED (published MNT I has 15 chapters) — citation of record
## for the bilinear bound = Vaughan, The Hardy–Littlewood Method,
## 2nd ed., Thm 3.1; naive Vaughan INVALID on the upper half-box
## (radius > q*⁻²) — B4(ii) Abel wrapper at the exact rational
## normative. Cross-term bound sharpened m⁴Tτ_m → m⁴τ_m·log m.
## Iterated limits pinned: d INNERMOST, then ℓ, then j; safe
## display ε_ℓ ≤ c_ℓ²δ_ℓ/C_{W_ℓ}. Arc dictionary: κ-side odd q|W
## ⟷ ι-side q|2W (all even-denominator statements consistent).
## ★★ ENDGAME SKELETON DELIVERED: three-strike spine campaign —
## STRIKE 1 spine completion (signed residue-difference dispersion
## Σ_{a odd}|P(a/2^r+β)|² = 2^{r−1}Σ_u|S_u − S_{u+2^{r−1}}|², the
## clean (level, radius) gap rectangle; converges with §128's SS-3);
## STRIKE 2 wide-β label-aspect bilinear (B10 cost vs Γ_C,
## |Γ_C| ≤ m^{4−|C|}, near-Sidon large-sieve input); STRIKE 3
## arithmetic core (formulation only; finite-hash coordinates ⟹
## position-weighted digital-prime correlation, MMR genre).
## BANNED list ratified: naive constant-matching, Green–Tao
## restriction, odd-only arcs, unconditioned global variance,
## Bourgain prescribed-digits, two-prime DMR swaps,
## single-threshold chains. NOTHING CLOSES. DIAL UNMOVED.
## (2026-07-21; 4 audits in flight; vault only)

## 136. U9 ADJUDICATED (wf_9f5608d4): ★★ THE WALSH-SECTOR LEDGER
## BANKS (WSL) with the wall UPGRADED TO A THEOREM: the density-one
## pure-L² cap is s ≤ 1, PROVED by Paley–Zygmund + banked exact
## moments alone (PZ forces H ≥ (1−o(1))√m ⟹ the s = 2 bound is
## ≥ (1−o(1))m⁴, never o(m⁴)); s ≥ 3 is L²-inaccessible at EVERY
## threshold (β-cap negative at s = 3; s = 4 has no H-leverage;
## thin-set escape impossible); exact table 17/5,19/5,21/5,23/5,5
## verified; pedigree repair AD-U9-1 (the ω²-divergence margin
## needs the lacunary CLT — Salem–Zygmund, CITED-CLT; cap itself
## PZ-proved). ★ Density-one box R2 BANKS (gate = u8-B, which
## reported BANK — clear) with the FIXED-C HONESTY RIDER: beyond
## [εm,(1−ε)m] the saving degrades to super-polylog 2^{−r_m/2};
## u8-B's power savings must not be quoted there. Erratum E-U9A-1:
## the sector audit's own Patch 2 was wrong (even q gives
## v₂(q*) = t+1 in both parities; the ORIGINAL claim and u8-B
## Lemma 7.4 were correct) — cosmetic, zero load-bearing use.
## ★ R1 (slow-diagonal closure) conditional flag F1: the
## "even-denominator zero coefficient" claim is NORMALIZATION-
## DEPENDENT — safe in κ-normalization (t = h/2) only; in raw
## ι-normalization it would lose half the main term (U5(d)
## factor-2 erratum). RESOLVED BY §135's arc dictionary (u8
## recorded all-format consistency); one-line cross-check carried.
## ★ RATIFIED: E_j census (hand-verified fresh case + ten brute
## points); signed residue-difference dispersion identity + Haar
## telescope (≤-scoped statement of record, census-frozen weights,
## BDH genre); η(W) machinery (u-series = the banked Romanoff sum
## EXACTLY on squarefree; v-product 1.41321; η_trunc 0.4378 →
## 0.0978 along primorials); ★ (QF) DIRECTION REPAIR: sufficiency
## only — (QF) ⟸ η(W_ℓ)/c_ℓ² → 0; consume by choosing primorial
## W_ℓ with η(W_ℓ) ≤ c_ℓ²/ℓ; necessity MAY NOT be asserted.
## ★ Archimedean PIN X = 2^d adopted (α_min = 259/1024 exact at
## m = 10); the bridge factor 1/(16α_X(h)) exact per label; scalar
## transfers dead. ★ Collar: majorant-on-thin-mass with
## α_ℓ ≤ 12/ℓ → 0 FORCED (discriminant < 0) — caveat now inside
## the statement. ★★ E9-END — THE ENDGAME PROBLEM STATEMENT OF
## RECORD (full text FABLE_U9_VERDICT.md §6): OPEN = eleven twist
## sectors (six s = 2, four s = 3, one s = 4) on density-one
## angles + the high-F core in all sectors + the spine
## (β-averaged paired-class prime-vs-model dispersion mod 2^r,
## census-weighted critical at every proportional depth; required:
## o(1)-relative saving at depths εm ≤ r ≤ (1−ε)m after
## census-weight freezing). SUCCESS = S1 (eleven sectors + high-F
## core) or S2 (spine saving + composite-q analogue) or S3 (any
## equivalent packaging). Flags F4 (lift-grid vs masked-spine
## labels distinct), F5 (log₂ version of record; Y2 locator).
## NOTHING CLOSES. DIAL UNMOVED. (2026-07-21; 3 audits in flight;
## vault only)

## 137. U10 ADJUDICATED (wf_32716833; FABLE_U10_VERDICT.md +
## 19/19 fresh certificate; both audit certificates re-run —
## bessel ALL PASS, G4 206/206): BOTH AUDITS ACCEPTED.
## ★★ GROWING-BASE LIFT BANKS (U10-A1..A5): exact moment identity
## + Bessel form (r!)²[z^r]I₀(2√z)^m (θ-uniform, r < Q; reusable
## for ANY lacunary weight); true-exponential fiberwise tails;
## low closure O_W(m⁴/log²m) at |H_Q| ≤ m^{3/2}/log m; extreme
## closure PROVED for every α > log2/2 (I(ρ) ≥ ρ² re-proved
## termwise; closure ⟺ I > log2); α* = 0.283770 numeric-of-record
## (ρ* = 0.753352, s* = 2.3973) with single-eval rigorization
## protocol — the PROVED band starts at log2/2, the (0.28377,
## 0.34657] range is numeric-with-protocol only. THE INTERMEDIATE
## BAND (m^{3/2}/log m, αm²] = residual wall of record — same GAP
## as R-minor. Prefactor correction: m⁵ (audit) not m⁶ (digest).
## ★ TERNARY NEAR-PEAK SPINE BANKS (U10-A6; deterministic,
## O_W(m⁶e^{−0.32m}); caveat C2: displayed constants valid only
## m ≳ 9.5·10⁴ — asymptotic claim unaffected). ★★ U10-A7: Lemma
## HC ⟺ R-upper AND Lemma IM ⟺ R-upper BOTH PROVED (modulo
## D1-C + normalization; both directions; no circularity) — two
## MORE equivalent packagings join the class, aligned with the
## §131 upper-side-only frontier. ★★ MMR CITATION VERIFIED —
## SIGHTED TWICE (Cambridge product page S1474748017000044 +
## author PDF, Théorème 1 read verbatim: uniform in k ∈ Z AND
## β ∈ R, error O(π(x)/(log x)^{1−ε}), ε ∈ (0,1/2); déf (3) d_g
## exactly as quoted; Théorème A engine present). d_{g_r} = 1
## re-derived both cases. ROUTE Y6-COMPLIANT (Selberg-after-
## elimination = banked U5 architecture). NORMALIZATION
## TRIPLE-CONSISTENT: M̄_7 = 245/243 = 64·M_7 = 64·(245/15552)
## EXACT; averaging identity machine-exact at W = 7/15/105.
## B-u10-1 = citation of record, registered as TOOL (unconsumed);
## the route closes CROSS terms only (second independent road to
## the U5-banked closure) — masked-PP untouched (no prime-pair
## analogue in the sighted corpus). ★ B-u10-4: exact G4 package
## = Route II near-Sidon data of record (m = 5 histogram
## hand-verified {4,18,6,3,0,5}; collision-excess identity
## expanded by hand AND symbolically — U8(c)/§126 agreement is
## algebraic; carry mass 4m³−28m²+48m+8; ternary/base-5
## cross-checks exact). Carry-free tori closures do NOT interact
## with the U6 HBP ceiling 0.863665 (debt D2 intact; λ₀ = 0.8538
## stays unbanked). NOTHING CLOSES. DIAL UNMOVED. (2026-07-21;
## 2 tasks in flight: G1 retry + lean-repo sync; vault only)

## 138. GATE (G1R) FAILS AGAIN — FAIL-CLOSED HOLDS (wf_1d996585;
## FABLE_G1R_VERDICT.md + 49/49 certificate). γ-leg NOT EXECUTED
## (second consecutive output-cap death — no deliverable = failed
## leg). η-leg delivered, internally correct, RECORD-DIVERGENT
## (12 exact divergences: 6/(2+η) vs 4/(1+η) closed forms, knee
## 3/5 vs 11/15, etc.; agreements exactly where expected).
## DIAGNOSIS: the RETRY PROMPT's (I4) erred — it quoted
## B1-BANK-11's R_II ≪ X^{1+ε}Y^{−4/5} as σ-free; it is the
## σ = 7/10 SLICE (true display: e_II(y) = 1−2y(2σ−1)). The
## adjudicator's instrument shows the blind machinery, fed the
## true slope, reproduces the corrected corpus EXACTLY (Ingham
## 3/(2−σ) uniform, record 6/(2+η); the 4/(1+η) branch does not
## exist under the true slope for η < 1) — STRONG CORROBORATION,
## explicitly NOT gate clearance (true-slope run corpus-exposed).
## CONSEQUENCES: γ₀ = 13/30 (DC) / η₀ = 53/65 (DD) STAY OPERATIVE;
## corrected pair (γ₀ = 5/18, η₀ = 3/5) stays REGISTERED-PENDING;
## HOT bands unchanged, HOT-PENDING-CONVERSION flags stand.
## ⚠ RECORD-CHANGE FLAG: any retroactive-dent regrade requires one
## final dedicated confirmation strike before any public statement.
## G1R2 re-issue spec: correct (I4) to the general-σ display
## (bank material — blindness preserved); audit both axis prompts
## for other frozen slices; harden γ delivery (incremental writes,
## mid-run existence checks). DIAL UNMOVED. (2026-07-21)
