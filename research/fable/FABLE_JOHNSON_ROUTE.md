# FABLE_JOHNSON_ROUTE — audit of the Boolean Johnson/spin reduction (creative window A, §90(A))

Auditor: Fable 5 (fail-closed). Date: 2026-07-21 session.
Numeric certificate: `/Users/john/Documents/Erdos Problems Attempt/FABLE_JOHNSON_ROUTE_check.py`
(vault copy; original run at `/private/tmp/claude-501/-Users-john-arc/b3ba2db7-c59e-4af1-861e-81f8e4888f7c/scratchpad/johnson_check.py`).
All checks PASS; key outputs quoted inline below.

## 0. Provenance and audit standard

The window's manuscript is NOT in the vault; the audited object is the route as
specified in the §90(A) ledger entry plus the orchestrator's task spec (which
quotes the operative formulas, including (3.13) verbatim). Per the fail-closed
rule — a window "PROVED" enters the bank only if the audit re-proves it — every
graded item below is re-derived from scratch in this document, in the auditor's
own formalization, and cross-checked numerically on the FULL object at small
scale (every point of every fibre; every layer block; exact integer identities).
Equation labels (3.7), (3.13), Lemma 1.1, Lemma 2.2, Prop 10.1 refer to the
quoted claims. Where the spec is ambiguous, my formalization is stated
explicitly and the ambiguity is flagged.

Convention: A = the exceptional set (odd n with NO representation n = p + 2^a +
2^b). I define A **generously** (any a, b >= 0, a = b allowed, any prime p >= 2):
this is the smallest candidate A, and Lemma 1.1's inclusion for the generous A
implies it for every stricter representation convention, since the window uses a
sub-family of representations either way.

---

## 1. Setup and Lemma 1.1 (no-borrow bookkeeping) — PROVED

### 1.1 Formalization

Fix d, N = 2^d, I_d = [N/2, N), m = d - 4. For odd n in I_d write its binary
digits at positions 0..d-1. Positions are partitioned:

- position 0: forced 1 (n odd);
- positions 1..m: the ACTIVE window, x = x(n) in {0,1}^m;
- positions d-3, d-2: the fibre label e = e(n) in {0,1}^2 (4 fibres);
- position d-1: forced 1 (n in [N/2, N)).

Count: 1 + m + 2 + 1 = d with m = d - 4. Each fibre F_{d,e} = { base(e) + 2*x :
x in {0,1}^m }, base(e) = 1 + e*2^{d-3} + 2^{d-1}, is a bijective copy of the
cube. Let f_{d,e}: {0,1}^m -> {0,1} be the prime indicator on the fibre.

Two-step operator (T_m g)(x) = sum over pairs a < b with x_a = x_b = 1 of
g(x - e_a - e_b). In terms of the down/up maps D, U of the Boolean lattice this
is the two-step down-shadow sum; as a matrix identity, D applied twice visits
each unordered pair exactly twice and never a diagonal a = b term (after
removing bit a, position a is 0), so T_m = D^2/2 exactly — the factor 1/2 is
correct and no a = b terms exist in D^2 at all. (Certified: every entry of the
integer matrix product for every layer block is even; check A3.)

The reflection y = N - 1 - n in the ledger phrasing is pure relabeling: bits of
y are complements of bits of n, complementation is an isometry of the cube
conjugating D and U, so "down in y" = "up in n". Spectra and all claims are
invariant; I work in n-coordinates throughout.

### 1.2 Lemma 1.1 (statement re-proved)

**Lemma 1.1.** A ∩ I_d ⊆ ∪_{e in {0,1}^2} { n in F_{d,e} : (T_m f_{d,e})(x(n)) = 0 }.

**Proof.** Let n in I_d be odd, with fibre e and active vector x. For any pair
1 <= a < b <= m with x_a = x_b = 1, the subtraction p = n - 2^a - 2^b is
borrow-free: it flips bits a, b from 1 to 0 and changes nothing else. Hence
p has the same bits at positions 0 (so p is odd), d-3, d-2 (same fibre e) and
d-1 (so p >= N/2; since N/2 = 2^{d-1} is even and p is odd, p > N/2 strictly,
in particular p > 2). So p in F_{d,e} and its active vector is x - e_a - e_b.
Therefore (T_m f_{d,e})(x) = #{ borrow-free window representations n = p + 2^a
+ 2^b, p prime }. If n in A, n has NO representation of any kind, a fortiori no
borrow-free window one, so the count is 0. QED.

### 1.3 Edge cases (task checklist (a))

- **a = b excluded?** Yes, the window uses only 1 <= a < b <= m, and this is
  harmless for the ⊆ direction: A is defined against ALL representations
  (including a = b, a = 0, b > m, borrows, p <= N/2), and Lemma 1.1 needs only
  "unrepresentable => no window representation". Numerically the exclusion is
  even load-bearing for the CONVERSE: at d = 14 there is 1 odd n in I_d, and at
  d = 16 there are 4, whose ONLY representations use a = b. So the inclusion
  cannot be reversed, and no step of the route uses the converse. Confirmed:
  the route only needs ⊆ (the count bound |A ∩ I_d| <= sum_e #zeros).
- **Oddness**: a, b >= 1 keeps p odd. Position 0 is outside the window —
  correct, since a = 0 would break p's parity.
- **p > N/2**: automatic and strict (above). No separate size hypothesis needed.
- **Fibres**: 4 fibres; every odd n in I_d lies in exactly one; borrow-free
  subtraction preserves the fibre. The union over e is a partition-wise
  statement, not a wasteful union.
- **Inclusion strict**: at d = 14: |A| = 0 vs 762 zeros; d = 16: |A| = 0 vs
  2169 zeros. (A itself is empty at these tiny scales — exceptional n are
  rare — so the A-level test is logically vacuous there; the real content
  certified is the bookkeeping, next item.)

### 1.4 Numeric certificate (full object, no slice)

For d = 14 and d = 16, for EVERY point x of EVERY fibre (4 * 2^m points), the
abstract cube-operator value (T_m f_{d,e})(x) was computed via the cube pair
loop and independently the borrow-free count was computed directly on integers
(loop over bits of n, primality of n - 2^a - 2^b via sieve); they agree
everywhere (checks B1), and every counted p was asserted odd, > N/2, same fibre
(checks B2). This simultaneously certifies digit positions, fibre bookkeeping,
oddness, and the p > N/2 claim. Fibre prime densities: d = 14: 0.207–0.221 vs
1/d = 0.071; d = 16: 0.178–0.190 vs 1/d = 0.0625 (checks B4).

**Grade: PROVED** (audit re-proof + exhaustive small-scale certificate).

---

## 2. sl2 / Johnson machinery, (3.7) and (3.13) — PROVED

### 2.1 Algebra (task checklist (b))

With (Df)(w) = sum_{a not in w} f(w + e_a) (layer r -> r-1) and U = D^T:

- **Commutator**: DU - UD = (m - 2r) I on layer r. Certified exactly in integer
  arithmetic on all 13 layers at m = 12 (check A1).
- **Harmonics**: H_l = ker(D) ∩ layer l has dim C(m,l) - C(m,l-1) (D is
  surjective layer l -> l-1 for l <= m/2; check A2 certifies rank D =
  min(C(m,r), C(m,r-1)) on every layer).
- **Chain norms ("(3.7)")**: for h in H_l, by induction from the commutator,
  ||U^k h||^2 = k! * (m-2l)(m-2l-1)...(m-2l-k+1) * ||h||^2.
  Certified EXACTLY (integer arithmetic) for l = 0..3, all k, on explicitly
  constructed harmonics (tensor-of-differences vectors; check A4a).
- **T-eigen relation**: D U^k h = k(m-2l-k+1) U^{k-1} h gives
  2 T_m U^k h = k(k-1)(m-2l-k+1)(m-2l-k+2) U^{k-2} h.
  Certified EXACTLY for l = 0..3, all k (check A4b).
- **(3.13)**: combining the two displays, in the ORTHONORMAL chain basis the
  singular value of T_m from layer r = l + k to layer r - 2 is
  tau_{l,r} = (1/2) sqrt( (r-l)(r-1-l)(m-r+1-l)(m-r+2-l) ),
  exactly the quoted formula. Independently certified at m = 12 by SVD of every
  layer block r -> r-2 of the assembled matrix D^2/2: the full singular-value
  multiset equals { tau_{l,r} with multiplicity C(m,l) - C(m,l-1), l <=
  min(r-2, m-r) } to 8.7e-13 (check A3). Chains with l in {r-1, r} are the
  kernel of the block, as they must be.
- **Dimension bookkeeping (Vandermonde)**: sum_l (C(m,l) - C(m,l-1))(m-2l+1)
  = 2^m verified for m = 1..60 (check A5).
- **Spin envelope**: with spin s = (m-2l)/2, max_r tau_{l,r} = s(s+1)/2
  EXACTLY (maximum at the chain middle k = s+1); certified for all l at m = 12
  (check A6). Hence tau_{l,r}^2 <= s^2(s+1)^2/4 <= (s+1)^4/4 uniformly on the
  chain — the low-spin envelope used in §4.

**Grade: PROVED** (standard sl2 material, but re-derived and certified exactly;
the D^2/2 normalization and the (3.13) indexing — r = upper layer — both
confirmed).

---

## 3. Lemma 2.2 constants — PROVED (asymptotic; explicit thresholds documented)

**Claim audited**: delta >= 1/d; C(z,2) >= m^2/20 at z >= m/3; mean lower bound
E_x[T_m f] >= c0 * m with c0 = 1/40.

(i) **delta >= 1/d.** Each fibre is the odd integers of an interval of length
2^{d-3} = N/8 inside [N/2, N). By PNT in intervals of positive proportion
(unconditional; effective versions Rosser–Schoenfeld/Dusart), the prime count
is (1+o(1)) (N/8)/log N, so delta = (primes in fibre)/2^m = (2/ln 2)/d (1+o(1))
= (2.885/d)(1+o(1)) >= 1/d for d >= d0. Also the matching UPPER bound delta <=
(4/ln 2)/d (1+o(1)) <= 6/d by Brun–Titchmarsh — needed in §4. Toy check: at
d = 16, delta in [0.178, 0.190] vs 1/d = 0.0625 (check B4).

(ii) **C(z,2) >= m^2/20 at z >= m/3.** With real z >= m/3, z(z-1)/2 >= m^2/20
iff m^2 - 30m >= 0 iff m >= 30 — exact threshold, certified (check D1; fails
at m = 29).

(iii) **c0 = 1/40.** Double count: E_x[T_m f] = 2^{-m} sum_w f(w) C(m - |w|, 2)
(each prime w is seen from C(z,2) points above it, z = m - |w| = its free pair
positions). Split off primes with z < m/3, i.e. |w| > 2m/3: their number is at
most #{w : |w| > 2m/3} <= 2^m e^{-m/18} (Hoeffding), regardless of primality.
Hence E_x[T_m f] >= (m^2/20)(delta - e^{-m/18}). Using delta >= 1/d together
with the crude-tail requirement e^{-m/18} <= 1/(2d) (holds for all m >= 96,
check D2; sharper tails lower this threshold), and then d <= 2m (i.e. m >= 4):
E_x[T_m f] >= (m^2/20)(1/(2d)) >= (m^2/20)(1/(4m)) = m/80.
To get the quoted 1/40, use PNT-strength delta >= 2/d instead (true
asymptotically, since delta -> 2.885/d): then E_x[T_m f] >= (m^2/20)(1/d) >=
m/40. Either constant works for the route (only c0 > 0 matters); the quoted
1/40 is legitimate with delta >= 2/d, and 1/80 is available from the weaker
quoted hypothesis delta >= 1/d. Asymptotics unaffected either way.

Toy check (d = 16, m = 12, far below thresholds): E[T f] = 2.98–3.15 per fibre
vs m/40 = 0.30 — comfortable (Part E output).

**Grade: PROVED** (with explicit thresholds m >= 30 resp. m >= 96, and the
note that c0 = 1/40 uses PNT-strength delta >= 2/d while 1/80 follows from the
quoted delta >= 1/d; a constants erratum of no structural consequence).

---

## 4. Spin-sector bounds — PROVED

Normalize ||g||^2 = E_x[g^2]. Let L_m = m^{3/4}/log m; low spin = chains with
s = (m-2l)/2 <= L_m, high spin = the rest.

(i) **Low-spin harmlessness.** T_m preserves each chain, multiplying the
layer-r coefficient by tau_{l,r} <= s(s+1)/2 (§2, exact). Chains are mutually
orthogonal, so ||(T_m f)_low||^2 <= max_{s <= L_m} (s(s+1)/2)^2 * ||f||^2 <=
(L_m+1)^4/4 * delta <= (6/d) L_m^4 (1+o(1)) = O(m^3 / (m log^4 m)) =
O(m^2/log^4 m) = o(m^2), using ||f||^2 = E[f^2] = E[f] = delta <= 6/d
(Brun–Titchmarsh; indicator). Matches the ledger's O(m^2/log^4 m). The only
arithmetic input is the Chebyshev-type upper bound on delta — the "||h||^2 <<
1/m" of the spec is exactly this density statement.

(ii) **High-spin thinness.** dim(high) = sum_{l <= m/2 - L_m} (C(m,l) -
C(m,l-1))(m - 2l + 1) <= (m+1) sum_{l <= m/2 - L_m} C(m,l) <= (m+1) 2^m
exp(-2 L_m^2/m), so the relative dimension is <= exp(-(2 - o(1)) sqrt(m)/
log^2 m) — the claimed exp(-c sqrt(m)/log^2 m) with c -> 2 (natural-log
units). Numerically certified trend: effective c = 1.24, 1.41, 1.59, 1.74 at
m = 10^3, 10^4, 10^5, 10^6 (check D3).

**Grade: PROVED.**

---

## 5. The unconditional inverse theorem — PROVED

**Theorem (re-proved).** Suppose limsup_d |A ∩ I_d| / 2^{d-2} = eta > 0. Then
along that subsequence there is a fibre e with:
||(T_m f_{d,e})_{high} - E[T_m f_{d,e}]||^2 >= eta c0^2 m^2 (1 - o(1)) >> m^2.

**Proof (inequality chain, task checklist (e)).**
1. *Fibre pigeonhole.* |odd ∩ I_d| = 2^{d-2} = 4 * 2^m. If |A ∩ I_d| >= eta
   2^{d-2}, some fibre e contains >= eta 2^m elements of A; by Lemma 1.1 the
   zero set Z = {x : F(x) = 0}, F = T_m f_{d,e}, has density >= eta in {0,1}^m.
2. *Chebyshev support.* F = 0 on Z, so ||F - EF||^2 >= E[(F - EF)^2 1_Z] =
   (EF)^2 dens(Z) >= eta (c0 m)^2 by Lemma 2.2.
3. *Orthogonal split.* The constant function is symmetric, i.e. lies in the
   l = 0 chain span (high spin, s = m/2 > L_m). So F - EF splits orthogonally
   as (F)_low + ((F)_high - EF), giving ||F - EF||^2 = ||(F)_low||^2 +
   ||(F)_high - EF||^2.
4. *Low-spin removal.* ||(F)_low||^2 = O(m^2/log^4 m) = o(m^2) by §4(i).
5. Conclusion: ||(F)_high - EF||^2 >= eta c0^2 m^2 - o(m^2) >> m^2. QED.

Remark (cheap zeros): x with |x| <= 1 are zeros for free; more generally
non-central x are cheap. This does not enter the proof above (step 2 is
location-blind), but since non-central layers hold o(2^m) points, any
positive-density zero set is automatically (1 - o(1))-supported on central
layers — the sharper "central zeros" form is available if needed.

**Grade: PROVED** (unconditional). Positive density of A forces >> m^2 of
high-spin Johnson energy in some fibre sequence — the dangerous sector is
exponentially thin (§4(ii)) yet must carry macroscopic energy.

---

## 6. Prop 10.1 (Walsh blindness of the dangerous sector) — PROVED

**Claim audited**: a unit vector g in the l = 0 (symmetric) chain, supported on
central layers, with ALL Walsh coefficients through degree n0 = o(m) vanishing,
yet ||T_m g||^2 >> m^4.

(i) *Symmetric = l = 0 chain span* (task sub-check): the symmetric functions
(invariant under S_m) are exactly the span of the layer indicators, which is
the orbit of the layer-0 constant under U — the l = 0 chain span, dim m + 1.
Note this is the MAXIMAL spin s = m/2: "symmetric" is the most dangerous
sector, not a degenerate one.

(ii) *Construction.* Take the window of central layers r in [m/2 - w/2, m/2 +
w/2] ⊂ [m/3, 2m/3], giving a (w+1)-dimensional symmetric subspace. For
symmetric g the Walsh coefficient at S depends only on |S| (Krawtchouk
transform), so "all coefficients of degree <= n0 vanish" is n0 + 1 scalar
linear constraints. If w + 1 > n0 + 1 (task sub-check "dim C_m > n0 + 1" —
confirmed as the operative condition) a nonzero solution exists; normalize.
Since the window allows w up to ~m/3, n0 can even be taken ~m/6 — anything
o(m) is comfortably available.

(iii) *Energy.* T_m maps the normalized chain vector at layer r to tau_{0,r}
times the one at layer r-2 (distinct targets, orthogonal), so ||T_m g||^2 =
sum_r tau_{0,r}^2 c_r^2 >= min_{r in window} tau_{0,r}^2. On [m/3, 2m/3],
tau_{0,r} = (1/2) sqrt(r(r-1)(m-r+1)(m-r+2)) >= (m^2/9)(1 - O(1/m)), so
||T_m g||^2 >= m^4/81 (1 - o(1)) >> m^4 (task sub-check "tau_{0,r} >> m^2 on
central layers" — confirmed with constant 1/9).

Numeric demo (m = 12, layers 4..8, degrees 0..3 killed): Krawtchouk residual
1.1e-13; FWHT over the whole cube confirms every |S| <= 3 coefficient vanishes
(max 1.2e-13 against overall scale 1.6e+3); energy ratio ||Tg||^2/||g||^2 =
406.9, inside the exact window [270, 441] = [min, max] tau_{0,r}^2 and above
m^4/80 = 259 (checks C1–C3).

**Consequence (architecture theorem, confirmed):** any hypothesis of the form
"the relevant function has small/vanishing Walsh coefficients up to degree
o(m)" is COMPATIBLE with maximal dangerous-spin energy: low-degree Walsh
(Bourgain-type) control CANNOT prove (JD)/(PJ). The spin filtration and the
Walsh-degree filtration are genuinely transverse. Route attempts via
Fourier–Walsh regularity of the prime indicator are dead on arrival; this is a
real and useful negative theorem.

**Grade: PROVED.**

---

## 7. The gap (PJ) — displayed, sharpened, and one AUDIT FINDING

### 7.1 What is missing, precisely

Let f = f_{d,e}, F = T_m f. The route closes (density zero of A) given, for
every fibre sequence:

- **(JD) L2-dispersion**: ||(F)_high - EF||^2 = o(m^2); which implies
- **(PJ) prime Johnson lower tail**: dens{x : F(x) = 0} = o(1),
  via §5 steps 2–4 read backwards (Chebyshev: dens(Z) <= ||F - EF||^2/(EF)^2
  <= o(m^2)/(c0 m)^2 = o(1)); and (SD) spin-delocalization is the stronger
  heuristic "primes put only their fair (dimension-proportional) share of
  energy into the thin high-spin subspace". (SD) => (JD) => (PJ) => theorem.

By §5 the implication is sharp: (PJ) failing on a positive-density set is
EQUIVALENT to >> m^2 high-spin energy. The whole problem is compressed into
the exponentially-thin (rel. dim exp(-c sqrt(m)/log^2 m)) high-spin sector.

### 7.2 Arithmetic content of (JD)

Expanding ||F - EF||^2 gives signed prime-pair sums: for pairs of cube points
w, w' (the prime arguments), the kernel depends only on the Johnson statistics
(|w|, |w'|, |w ∧ w'|), and the integer difference of the arguments is
w - w' = sum_j (w_j - w'_j) 2^j — binary-digit-structured shifts. On the
diagonal-in-x part the shifts specialize to the 4-power family
h = 2^a + 2^b - 2^{a'} - 2^{b'} (~m^4 shifts). So (JD) is a variance/
dispersion statement for primes along a FULL-DIMENSIONAL family of
digit-structured shifts, weighted by an association-scheme kernel. This is a
genuinely new formulation in our program — no banked item states anything of
this shape.

### 7.3 AUDIT FINDING: (JD) as stated is heuristically endangered — recenter before attacking

Hardy–Littlewood heuristics make the off-diagonal variance main term
~ c * m^2 * (avg over the shift family of (S(h) - 1)), where S is the twin-type
singular series. Over the 4-power family the average of S is NOT 1: e.g. mod 3,
2^a ≡ (-1)^a, and P(3 | h) over random position parities is 3/8 (probability
that eps_a + eps_b = eps_a' + eps_b' with iid signs), not 1/3; the p = 3 Euler
factor alone contributes avg excess (3/4)(2 * 3/8 + 5/8) = 33/32 > 1, and every
prime p contributes a computable deviation through the period of 2 mod p. So
the variance of F is expected to be Theta(m^2) — same order as (EF)^2 — and
Chebyshev then gives only dens(Z) <= constant < 1, NOT o(1). Moreover the
S-induced structure (functions of digit sums like sum_j (-1)^j x_j mod ord)
is invariant under parity-preserving permutations S_{m/2} x S_{m/2}, and such
invariants intersect EVERY harmonic level l — so one cannot assume the excess
is confined to low spin; part of it plausibly lands high-spin, in which case
(JD) as literally stated is FALSE.

**Repair (statement-level, does not damage the skeleton):** center against the
computable Hardy–Littlewood local model F_HL(x) (the S-weighted prediction, a
low-complexity explicit function) instead of the constant EF:
(JD-HL): ||F - F_HL||^2 = o(m^2), plus concentration of F_HL itself away from
0 on central layers. The inverse theorem (§5) survives verbatim with EF
replaced by F_HL wherever F_HL >= c0 m holds. Heuristically the residual
variance after HL-centering is diagonal-dominated, ~ EF ~ m = o(m^2), so
(JD-HL) is heuristically TRUE with a full power of m to spare, and would give
dens(Z) = O(1/m).

This finding does not refute anything the window PROVED; it identifies the
correct formulation of the missing lemma before effort is spent on the wrong
target. It is exactly parallel to the §90(E) compositional finding (pointwise
positivity vs quantitative lower-tail census) and to the D1-thread's mod-3
fluctuation analysis.

### 7.4 Connection to the banked toolbox — partial, and honestly categorized

- **CONNECTS (main-term arithmetic):** the singular-series averages over
  power-of-2 shift families are exactly what the D1-thread S2/Romanov
  machinery and the mod-3 fluctuation analysis compute. Concretely
  dischargeable with existing tools: (T1) the exact Euler product for avg S
  over the 4-power family; (T2) the spin decomposition of F_HL (a pure
  Johnson-harmonic computation, no arithmetic); (T3) concentration of F_HL.
  These three decide the correct form of (JD-HL) and are the right next
  strikes on this route.
- **CONNECTS (upper-bound regime):** B3–B6 correlation bounds give
  constant-level UPPER bounds for prime correlations at two-power-difference
  shifts; they bound individual terms of the variance but cannot produce the
  needed o(1) relative-error matching of second moment against mean squared.
- **DISJOINT (the hard core):** (JD-HL) itself is a Montgomery/Hooley-type
  variance asymptotic at ~(log N)^4 sparse structured shifts — far below the
  averaging ranges where Barban–Davenport–Halberstam-type technology operates,
  and outside anything banked. The route shares NO interface with the main
  critical path (POL-FRAME mass accounting, R3-epsilon, census): no circle
  method, no large sieve, no wave packets. Its success or failure is
  independent of (CD4).

### 7.5 Toy-scale diagnostic (not evidence)

At d = 16 (m = 12), the actual prime fibres and Bernoulli sets of equal
density have indistinguishable spin energetics (Var 6.3–6.6 vs 5.2–6.8;
"high-spin" fraction 96–97% in both — at m = 12 the high-spin sector is
nearly the whole space, so this only certifies no gross anomaly; the L_m
threshold is meaningless at this scale). Part E of the script.

---

## 8. Grades and verdict

| Item | Claim | Grade |
|---|---|---|
| Lemma 1.1 | reflection/no-borrow reduction, 4 fibres, ⊆ only | PROVED (re-proved + exhaustive d = 14, 16 certificate) |
| sl2 block | commutator, (3.7), (3.13), D^2/2 factor, dims | PROVED (symbolic re-derivation + exact m = 12 certificates) |
| Lemma 2.2 | delta >= 1/d, C(z,2) >= m^2/20, c0 = 1/40 | PROVED asymptotic; thresholds m >= 30 / m >= 96; c0 = 1/40 needs delta >= 2/d (PNT), else 1/80 — cosmetic erratum |
| Low-spin sector | O(m^2/log^4 m) | PROVED (envelope s(s+1)/2 exact) |
| High-spin thinness | rel. dim <= exp(-c sqrt(m)/log^2 m) | PROVED (c -> 2, nats) |
| Inverse theorem | positive density => >> m^2 high-spin energy | PROVED (unconditional) |
| Prop 10.1 | Walsh-blind maximal-energy symmetric vector | PROVED (+ numeric demo, ratio 406.9 in [270, 441]) |
| (PJ)/(JD) | prime Johnson lower tail | OPEN — the gap; audit finding: recenter to (JD-HL) first (§7.3) |
| Route total | density zero of A | CONDITIONAL on (PJ) |

Dial: b* = 30/13 at sigma = 7/10, c* = 2/15 — UNMOVED (this route does not
touch the dial's chain). Vault only; no publishing.

Next strikes if this route is pursued: (T1)–(T3) of §7.4 (all dischargeable
with in-house machinery), then reassess whether (JD-HL) deserves a dedicated
window.
