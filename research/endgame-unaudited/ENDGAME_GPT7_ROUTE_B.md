# ENDGAME_GPT7_ROUTE_B — native masked vertex dispersion and complete-family incidence

Date: 2026-07-21. Callsign: GPT-7. Route: B.

## Fail-closed result ledger

- **RB-1 (PROVED):** the native upper-vertex square expands with coefficients
  `C(m-k,2)`, `m-k-1`, and `1` in the diagonal, one-exchange, and disjoint
  two-exchange sectors.  Thus the `|B∩C|=1` term in native T4 is literally the
  banked T1 normalization.  It is distinct from the multitorus/lift overlap
  coefficient `m-2`; the latter is nevertheless `O_W(m^3)` by the same
  absolute one-shift majorant.
- **RB-2 (PROVED):** replacing the prime weight `nu` by `Lambda/2` changes the
  collared native vertex square by `o_W(m^4)`.  This makes an exact Vaughan
  expansion legal without changing T4.
- **RB-3 (PROVED):** Vaughan's identity packetizes natively under the deletion
  operator.  Squaring a packet produces the true masked shifted convolutions;
  no scalar carry bridge is used.
- **RB-4 (PROVED, new family estimate):** for every odd `q` and every residue
  `c mod q`, the binary two-exchange shifts satisfy

  `N_q(c) <= (m^3/4) ceil(m/ord_q(2))`.

  Consequently a complete residue average of the shift family has operator
  cost at most this quantity for arbitrary label coefficients, including
  coefficients containing the bit masks.  If `ord_q(2)>m`, this gains a full
  factor `m` over the trivial family bound.  If
  `q>3*2^m-12`, exact near-Sidon data improves the cost to `3`.
- **RB-5 (PROVED failure display):** the mean-zero Thue--Morse field has native
  T4 mass `(1/64+o(1))m^4`.  Hence `r_m(h)<=3`, exact `sum r_m(h)^2`, divisor
  incidence, centering, and an L2 bound cannot by themselves close T4.
- **RB-6 (GAP):** Vaughan completion does not automatically put every masked
  Type-I/II term into the nonnegative complete-average-dominated form of RB-4.
  Signed/linear incomplete residue sums, residue-dependent completed
  coefficients, and low-order moduli outside the fixed `2W` local model
  remain.  No positive-density label sub-bulk and none of T1--T5 is closed
  here.

No statement below uses an L-function, a zero-density estimate, a Gram-matrix
argument, the false scalar identity, an unconditioned variance, or T2.

## 1. Setup and the exact native T4 expansion

**[PROVED definitions.]** Put `I_m={1,...,m}` and

`iota(x)=2^(m+1)+1+sum_{a in I_m} x_a 2^a`.

**[CITED/BANKED convention.]** Throughout, `W` is fixed, odd, squarefree, and
contains `3`.  This is the W-conditioned architecture required by
W18-GLOBALVAR; no unconditioned variance is used.

Thus the cube has `2^m` points in an odd dyadic interval with ambient scale
`X=2^(m+2)`.  For a two-set `A`, write `S_A=sum_{a in A}2^a`.  For an upper
vertex `u`, define

`U_2 f(u)=sum_{B subset supp(u), |B|=2} f(u-1_B)`.

The field is always collared: `f(x)=g(x)1_{|x| in K_m}`.  This is the binding
V-1 convention in `MATH_NOTES.md` section 134.

**Lemma RB-1 (PROVED).** For every complex field `f` supported on a union of
layers,

`2^(-m) sum_u |U_2 f(u)|^2 = D_0(f)+D_1(f)+D_2(f)`,                                      (1.1)

where only rows with `|u|-2 in K_m` are included and

`D_0(f)=2^(-m) sum_{k in K_m} C(m-k,2) sum_{|x|=k}|f(x)|^2`,                              (1.2)

`D_1(f)=2^(-m) sum_{k in K_m}(m-k-1)
          sum_{a!=b} sum_{|x|=k, x_a=1, x_b=0}
          f(x) conjugate(f(x-1_a+1_b))`,                                                   (1.3)

and

`D_2(f)=2^(-m) sum_{(A,B) in Q_m}
          sum_{|x| in K_m} M_{A,B}(x)
          f(x) conjugate(f(x-1_A+1_B))`.                                                   (1.4)

Here `Q_m` consists of ordered pairs of disjoint two-sets and
`M_{A,B}(x)=1_{x=1 on A, x=0 on B}`.  In particular, the multiplicity of a
two-exchange is exactly one.

**Proof [PROVED].** Expand the square and classify the ordered deletion pairs
`(B,C)` by `|B∩C|`.

- If `B=C`, put `x=u-1_B`.  For fixed `x` of weight `k`, the added pair can be
  any two zeros of `x`, giving exactly `C(m-k,2)` choices and (1.2).
- If `B={j,b}` and `C={j,a}` with `a,b,j` distinct, put `x=u-1_B`.
  Then `x_a=1`, `x_b=x_j=0` and the other lower endpoint is
  `x-1_a+1_b`.  For fixed `(x,a,b)`, the common added coordinate `j` is a
  zero of `x` different from `b`, giving exactly `m-k-1` choices.  This is
  (1.3).
- If `B∩C` is empty, put `A=C` and retain the name `B` for the first deleted
  pair.  Then `x=u-1_B` has ones on `A`, zeros on `B`, and the second lower
  endpoint is `x-1_A+1_B`.  Conversely `(x,A,B)` determines `u`, so the
  multiplicity is one and (1.4) follows.

These three cases exhaust the expansion.  Every subtraction is made only at
a bit equal to one, so there is no borrow and no carry alias.  This proves
(1.1).  QED.

**[CITED/BANKED consequence.]** The audited D1-C estimate gives
`D_1(g)=O_W(m^3 polylog(m))`, and the coefficient-mass bound gives
`D_0(g)=O_W(m^3)`.  Thus the open `m^4` content of (1.1) is exactly the
disjoint masked term (1.4).

### 1.1 The required `|A∩B|=1` kernel check

**[PROVED reconciliation.]** There are two different overlap kernels in the
ledger, and their coefficients must not be conflated.

1. In the native upper-vertex square (1.1), the common coordinate must be a
   zero of the lower vertex.  Its coefficient on layer `V_k` is exactly
   `m-k-1`, which is literally T1/D1.
2. In the multitorus or lift expansion, a pair of two-sets with one common
   coordinate has the form `{j,a},{j,b}`.  The phase at `j` cancels, so `j`
   is not required to be a zero of the lower vertex.  There are exactly
   `m-2` choices.  Hence that kernel is `(m-2)` times the unweighted ordered
   one-exchange correlation, not literal D1.

**[CITED/BANKED bound.]** The absolute per-shift majorant used in D1-C is
applied before the layer weight.  Therefore either coefficient, both bounded
by `m`, gives `O_W(m^3)` after the Romanoff average over the `m(m-1)` ordered
one-exchanges.  This is independently banked in `MATH_NOTES.md` section 134
and in `ENDGAME_GPTCB_KERNEL_RIDER.md`.  The normalization rider is therefore
discharged, while the two exact coefficients remain distinct.

## 2. Opening the prime weight without changing T4

Let `lambda_0(n)=Lambda(n)/2` and let
`rho(n)=lambda_0(n)-nu(n)` on the embedded odd interval.

**Lemma RB-2 (PROVED).** For each fixed `W`, replacing `g=nu-beta_W` by
`g_tilde=lambda_0-beta_W` in the collared square (1.1) changes its value by
`o_W(m^4)`.

**Proof [PROVED].** The field `rho` is supported on prime powers `p^j`,
`j>=2`.  There are `O(X^(1/2))` such integers in the dyadic interval and
`|rho|<=log X`, so

`||rho||_2^2 << X^(1/2)m^2`.                                                            (2.1)

The incidence operator `U_2` has maximum row degree and maximum column degree
at most `C(m,2)`.  Two applications of Cauchy--Schwarz to its incidence sum
give

`||U_2 h||_2 <= C(m,2)||h||_2`.                                                         (2.2)

The banked coefficient-mass estimate gives
`||g_tilde||_2^2 <<_W 2^m m`.  Restricting the rows to the collar cannot
increase (2.2).  Since `X=4*2^m`, (2.1)--(2.2) yield

`2^(-m) | ||U_2(g_tilde)||_2^2-||U_2(g)||_2^2 |
 <<_W 2^(-m/4)m^(11/2)+2^(-m/2)m^6=o(1)`.                                               (2.3)

In particular (2.3) is `o_W(m^4)`.  QED.

**[PROVED nested-limit consequence.]** For each fixed `ell`, (2.3) has inner
`limsup_m m^(-4)` equal to zero before division by the fixed `c_ell^2`.

### 2.1 Exact Vaughan packetization

For a cutoff `U`, write `mu_<=U=mu 1_{n<=U}` and
`mu_>U=mu-mu_<=U`; define `Lambda_<=V` and `Lambda_>V` similarly.

**Lemma RB-3 (PROVED).** The convolution identity

`Lambda = mu_<=U * log + Lambda_<=V
          - mu_<=U * 1 * Lambda_<=V
          + mu_>U * 1 * Lambda_>V`                                                     (2.4)

holds exactly.  If `V<X/2`, the second term vanishes on every cube integer.
Applying `U_2` to (2.4) is an exact decomposition of the native vertex packet.

**Proof [PROVED].** Start with `Lambda=mu*log` and `log=1*Lambda`.  Splitting
`mu=mu_<=U+mu_>U` and `Lambda=Lambda_<=V+Lambda_>V`, then using
`mu_>U*1=epsilon-mu_<=U*1`, gives (2.4).  Every cube integer exceeds `X/2`,
so `Lambda_<=V(n)=0` there.  Linearity gives the packet identity.  QED.

**[PROVED mask/carry statement.]** For any arithmetic packet `F`, squaring

`sum_{B subset supp(u), |B|=2} F(iota(u)-S_B)`                                           (2.5)

and using Lemma RB-1 produces diagonal terms, the banked one-exchanges, and
the true masked shifted convolutions

`sum_{Q=(A,B)} sum_x M_{A,B}(x)
 F(iota(x)) conjugate(F(iota(x)+h_Q))`,                                                   (2.6)

where `h_Q=S_B-S_A`.  Formula (2.6), not an unmasked scalar integral, is the
object on which a Type-I/II estimate must act.

## 3. Uniform residue incidence for the exact near-Sidon family

Let

`M_m=|Q_m|=C(m,2)C(m-2,2)=6C(m,4)`

and, for odd `q`, let `e(q)=ord_q(2)` and

`N_q(c)=#{Q in Q_m: h_Q=c (mod q)}`.                                                   (3.1)

**Lemma RB-4a (PROVED).** For every odd `q>=3` and every `c mod q`,

`N_q(c) <= (m^3/4) ceil(m/e(q))
          <= (m^3/4)(m/e(q)+1)`.                                                        (3.2)

Consequently

`E_q:=#{(Q,Q'): q divides h_Q-h_Q'}
     =sum_c N_q(c)^2
     <= M_m (m^3/4)ceil(m/e(q))`.                                                       (3.3)

**Proof [PROVED].** Order the two elements inside each of `A` and `B`.
Fix three ordered exponents, say `(a_1,a_2,b_1)`.  The congruence for the
fourth is

`2^(b_2)=c+2^(a_1)+2^(a_2)-2^(b_1) (mod q)`.                                           (3.4)

If the right side is zero or is outside the subgroup generated by `2`, there
is no solution.  Otherwise the solutions `b_2` form exactly one residue
class modulo `e(q)`, hence there are at most `ceil(m/e(q))` in `I_m`.
There are at most `m^3` ordered triples.  Each label in `Q_m` has exactly
`2!*2!=4` internal orderings, proving (3.2).  Equation (3.3) follows from
`sum N_q(c)^2 <= (max_c N_q(c))sum_c N_q(c)` and `sum_cN_q(c)=M_m`.  QED.

**Corollary RB-4a' (PROVED, native divisor selector).** For every cube point
`x`, every odd `q`, and every nonnegative family of weights `lambda_q`,

`#{Q: M_{A,B}(x)=1, q | iota(x)+h_Q} <= max_c N_q(c)`,                         (3.3a)

and therefore

`sum_Q M_{A,B}(x) sum_{q: e(q)>m, q|iota(x)+h_Q}lambda_q
 <=(m^3/4)sum_{q:e(q)>m}lambda_q`.                                           (3.3b)

**Proof [PROVED].** In (3.3a), every admitted label belongs to the single
shift class `h_Q=-iota(x) (mod q)`; imposing the mask can only remove labels.
Apply (3.2), interchange the two finite nonnegative sums, and use
`ceil(m/e(q))=1` when `e(q)>m`.  QED.

**[PROVED scope.]** Formula (3.3b) is a direct Type-I-ready incidence bound
for large-order divisor selectors.  It gives no cancellation for signed
Vaughan coefficients and no control if the total variation
`sum_q|lambda_q|` is too large.

**[CITED/BANKED exact endpoint.]** The audited near-Sidon classification gives

`r_m(h)<=3`,

`sum_h r_m(h)^2=M_m+2(m-4)^2(m+1)
 =(m^4+2m^3-45m^2+58m+128)/4`.                                                        (3.5)

**Lemma RB-4b (PROVED complete-family inequality).** For arbitrary complex
coefficients `z_Q`,

`(1/q)sum_{a mod q}|sum_Q z_Q e(a h_Q/q)|^2
 <= (max_c N_q(c))sum_Q|z_Q|^2`.                                                       (3.6)

In particular, if `e(q)>m`, then the right side is at most
`(m^3/4)sum_Q|z_Q|^2`, a factor comparable to `m` below the trivial family
cost `M_m sum_Q|z_Q|^2`.

**Proof [PROVED].** Additive orthogonality turns the left side into

`sum_c |sum_{Q:h_Q=c (mod q)}z_Q|^2`.

Cauchy--Schwarz inside each residue class bounds this by
`(max_cN_q(c))sum_Q|z_Q|^2`.  Apply (3.2).  QED.

**[PROVED weighted/subset form.]** More generally, for weights `omega_a>=0`,

`sum_{a mod q}omega_a|sum_Qz_Qe(a h_Q/q)|^2
 <=q||omega||_infinity (max_cN_q(c))sum_Q|z_Q|^2`.                              (3.6a)

This follows by enlarging to the full nonnegative numerator sum and applying
(3.6).  In particular, an arbitrary subset of numerators with weight `1/q`
has the same bound; what is not covered is a signed linear numerator sum or
weights larger than the complete-average scale.

**[PROVED sharpness.]** The constant `max_cN_q(c)` in (3.6) is optimal for
arbitrary label coefficients: take `z_Q=1` on a largest residue fiber and
zero elsewhere.  Both sides of (3.6) then equal the square of that fiber's
cardinality.  Any further gain must therefore use arithmetic information in
the completed coefficients, not only shift occupancy.

**[PROVED mask stability.]** Inequality (3.6) is uniform in the coefficients.
Thus one may take `z_Q=M_Q(x)w_Q(x)` for each fixed cube point `x`; the bit
masks remain inside the coefficients.  No deconditioning and no carry-prone
scalar identity is used.

**[PROVED Q2W extension.]** Every `h_Q` is even because all free exponents are
at least one.  If `q=2q_0` with `q_0` odd, then
`2q_0 | h_Q-h_Q'` is equivalent to `q_0 | h_Q-h_Q'`.  Hence the normalized
complete average at modulus `2q_0` has the same collision count as the odd
modulus `q_0`.  This covers the mandatory even divisors `q|2W`; it does not
license omitting them from an arc main term.

### 3.1 A positive-width top-modulus improvement

**Lemma RB-4c (PROVED).** For `m>=4`,

`max_Q |h_Q|=2^m+2^(m-1)-6`.

Therefore, if an odd modulus satisfies

`q>3*2^m-12=(3/4)X-12`,                                                           (3.7)

then congruence modulo `q` is the same as equality for two family shifts and

`(1/q)sum_{a mod q}|sum_Q z_Qe(a h_Q/q)|^2 <=3sum_Q|z_Q|^2`.                         (3.8)

**Proof [PROVED].** The largest two-power pair sum is
`2^m+2^(m-1)` and the smallest is `2+4=6`, giving the first statement.
The diameter of the shift set is twice this number.  Under (3.7), two shifts
congruent modulo `q` are equal as integers.  Each equality fiber has size at
most three by (3.5), and the residue-class proof of (3.6) gives (3.8).  QED.

**[PROVED complete-block corollary.]** If a completed Vaughan block has the
literal form, or is a nonnegative `1/q`-weighted numerator subset of the form,

`B_q=sum_n omega_n (1/q)sum_{a mod q}
       |sum_Q z_Q(n)e(a h_Q/q)|^2`,                                                   (3.9)

with `omega_n>=0` and `z_Q(n)` independent of `a`, then (3.6) holds pointwise
in `n`.  Its family cost is at most `m^3/4` for `e(q)>m`, and at most `3` in
the top range (3.7).  This is the exact place where the near-Sidon and divisor
incidence data beat the naive label count.

## 4. What the proved family estimate does not supply

**[PROVED diagnostic identity.]** With `S_q(a)=sum_Qe(a h_Q/q)`,

`qE_q-M_m^2=sum_{a=1}^{q-1}|S_q(a)|^2 >=0`.                                           (4.1)

Thus an occupancy upper bound such as (3.3) is not an estimate for the
centered nonprincipal energy in (4.1).  The latter is what appears after a
local main term is subtracted.

**[GAP, exact interface.]** Vaughan's convolution identity (2.4) alone does
not turn every term in the masked square into (3.9).  A usable completion must
simultaneously establish all of the following:

1. the residue-variable contribution is a nonnegative square average whose
   numerator weights are `O(1/q)` (a subset is allowed by (3.6a));
2. the label coefficient is independent of `a`, or its `a`-dependence has a
   separately proved complete-sum bound;
3. the cylinder product coming from (2.6) remains inside `z_Q(n)`;
4. fixed local terms are centered against the `W`-model with `3|W`, and every
   fixed arc includes all `q|2W`;
5. the sum of the incomplete, low-order, and boundary remainders is
   `o_W(2^m m^4)` before the outer `c_ell^(-2)` division.

No audited input proves this five-part interface.  Treating one numerator at
a time re-enters W15-SPINE-POINTWISE; taking absolute values of the local
prime-pair terms re-enters Y1/CW-1; discarding the masks re-enters W13/CARRY.
Accordingly RB-4 is a genuine completed-block gain but not a T4 closure.

## 5. Exact saturation: why the arithmetic of `g` is indispensable

Let `tau(x)=(-1)^{|x|}`.

**Lemma RB-5 (PROVED).** The field `tau` has cube mean zero and normalized L2
mass one, but

`2^(-m)sum_{u: |u|-2 in K_m}|U_2tau(u)|^2
 =(1/64+o(1))m^4`.                                                                     (5.1)

Its disjoint masked two-exchange sector alone is
`(1/64+o(1))m^4`.

**Proof [PROVED].** Deleting two bits preserves parity, so

`U_2tau(u)=(-1)^{|u|}C(|u|,2)`.                                                        (5.2)

For a full cube and `K~Bin(m,1/2)`, falling-factorial moments give the exact
identity

`E C(K,2)^2=(m)_4/64+(m)_3/8+(m)_2/8
            =m^4/64+O(m^3)`.                                                          (5.3)

For every fixed `eta_0>0`, the collar in the mission has probability
`1-o(1)`; the discarded contribution is at most `m^4` times its vanishing
probability.  This proves (5.1).  Alternatively, in (1.4) the product of the
two `tau` values is one, every label mask has full-cube density exactly
`1/16`, and `M_m~m^4/4`; the collar changes this by `o(m^4)`.  Hence the
disjoint term is `M_m/16+o(m^4)=(1/64+o(1))m^4`.  QED.

**[PROVED interpretation.]** The constant `1/64` here is the complete native
genuine two-exchange mass, consistent with the audited carry table.  It is
not an alias constant: (5.1) was derived entirely from the vertex masks.
The shift family of `tau` has exactly the same `r_m`, `sum r_m^2`, and divisor
incidence as the prime field.  Therefore those combinatorial inputs plus
mean-zero and L2 control cannot force an `o(m^4)` answer.  A signed arithmetic
estimate for the Vaughan blocks is indispensable, in agreement with walls
W16-TM and W17-RIESZ.

## 6. Status and theorem hygiene

**[GAP.]** No positive-density label family is closed.  The proved new content
is the uniform complete-family estimate (3.6), including a factor-`m` gain for
`ord_q(2)>m` and the constant-cost top range (3.7), together with the exact
native Vaughan interface and its obstruction.

**[STATUS.]** T1: open. T2: not used. T3: not addressed. T4: open. T5: not
addressed. Thus the fraction of T1--T5 closed by this manuscript is `0/5=0%`.

**[CONDITIONAL theorem statement only.]** The only theorem-level implication
available remains the audited chain

`(3.2)+(QF)+(LEMMA R) => Erdos #9 has density-zero exceptional set`.

Lemma R is not proved here.
