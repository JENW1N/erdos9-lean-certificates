# ENDGAME GPT-8 / SQUAD10-W — exact Walsh compression and a sharp pointwise-majorant wall

Date: 2026-07-21. Route: Walsh-E / adversarial breaker.  This file uses the
conventions and banked inputs of `FABLE_U5_VERDICT.md`,
`FABLE_U8_MIDDLEBOX_AUDIT.md`, `FABLE_U9_SECTOR_AUDIT.md`, and
`FABLE_B2_VERDICT.md`.  Grades are PROVED / CITED / CONDITIONAL / GAP /
REFUTED.  No L-functions, zero-density estimate, Gram matrix, or quarantined
T2/LIFT-HARD statement is used.

## 0. Result and honest scope

This note proves three algebraic statements about the open Walsh remainder.

1. **PROVED (four-bit compression).**  The entire sector of Walsh degree `s`
   is the elementary symmetric polynomial `e_s` in four signed endpoint bits.
   In particular the six `s=2` sectors equal `(L^2-4)/2`, while all `s>=2`
   sectors equal `(L^2-4)/2 + P(L+1)`.
2. **PROVED (optimal pointwise-majorant wall).**  A real multilinear
   polynomial of Walsh degree at most `k` which pointwise majorizes the
   four-bit mask has constant Walsh coefficient at least

       C_0=1, C_1=1/2, C_2=1/6, C_3=1/8, C_4=1/16.

   All five constants are sharp.  Thus any pointwise nonnegative-majorant
   route that makes the nonconstant sectors `o(m^4)` pays, through degrees
   `0,1,2,3`, respectively, a factor at least `16,8,8/3,2` over the exact
   mask density `1/16`.  By banked wall CW-1, every such fixed factor greater
   than one is fatal after the `c_l^{-2}` division.  Degree four cannot be
   bypassed by a soft pointwise majorant.
3. **PROVED (quadratic kernel identity).**  After harmlessly restoring the
   intersecting two-subset pairs, the aggregate `s=2` label kernel is

       Re((R_x(theta)^2-F_2(theta))*conj(G(theta)))
       - |F(theta)R_x(theta)-R_{2,x}(theta)|^2.                 (K2)

   The intersecting-pair contribution is `O_W(m^3)` in the normalized
   prime/model correlation, by the banked per-shift majorant and Romanoff
   average.  However, the negative square in (K2) cannot be dropped: on every
   genuinely masked label its physical-space coefficient is `+4`.
   Pointwise order is not preserved by Fourier inversion.

These are exact bookkeeping and route-elimination results.  They close **0%**
of T1--T5 and no positive-density label family.  The surviving arithmetic
task is still cancellation in (K2), equivalently the native `s=2` Walsh
remainder; no claim to Lemma R is made.

## 1. Setup

Let `Q=(A,B)` with `A,B` disjoint two-subsets of `{1,...,m}` and put

    epsilon_j(x)=(-1)^{x_j},
    u_j=-epsilon_j(x) for the two A-roles,
    u_j=+epsilon_j(x) for the two B-roles.

There are four *roles*, even when a later all-pairs extension permits the
same coordinate to occur once in A and once in B.  Write

    E_{s,Q}(x)=e_s(u_1,u_2,u_3,u_4),
    L_Q(x)=u_1+u_2+u_3+u_4,
    P_Q(x)=u_1u_2u_3u_4.

The native mask is

    M_Q(x)=prod_{a in A} x_a prod_{b in B}(1-x_b).

The normalized raw degree-two Walsh contribution for a real field `g` is

    R_2(g)=(1/16) sum_{Q disjoint} 2^{-m} sum_x
              g(x)g(x+h_Q) E_{2,Q}(x),

with the usual zero extension outside the dyadic block and
`h_Q=sum_{b in B}2^b-sum_{a in A}2^a`.  Layer restriction can be inserted in
the `x`-sum; all error bounds below remain valid by positivity of the absolute
majorant.

## 2. Exact four-bit sector compression

### Proposition 2.1 [PROVED]

For every disjoint label Q and every x,

    16 M_Q(x)=sum_{s=0}^4 E_{s,Q}(x),
    E_0=1,
    E_1=L,
    E_2=(L^2-4)/2,
    E_3=PL,
    E_4=P.                                                     (2.1)

Consequently

    E_2+E_3+E_4=(L^2-4)/2+P(L+1).                             (2.2)

#### Proof

The banked sixteen-sector identity is

    M_Q=2^{-4} prod_{a in A}(1-epsilon_a)
                 prod_{b in B}(1+epsilon_b)
       =2^{-4} prod_{i=1}^4(1+u_i).

Expanding by degree gives the first equality.  Since `u_i^2=1`,
`L^2=4+2e_2`, proving the formula for `E_2`.  Also
`e_3=(u_1u_2u_3u_4) sum_i u_i^{-1}=P L`, because `u_i^{-1}=u_i`.
The remaining identities are definitions.  This proves (2.1)--(2.2).  ∎

For reference, if `t` is the number of `+1` roles, the exact table is

| t | E0 | E1 | E2 | E3 | E4 | sum |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 1 | -4 | 6 | -4 | 1 | 0 |
| 1 | 1 | -2 | 0 | 2 | -1 | 0 |
| 2 | 1 | 0 | -2 | 0 | 1 | 0 |
| 3 | 1 | 2 | 0 | -2 | -1 | 0 |
| 4 | 1 | 4 | 6 | 4 | 1 | 16 |

The row `t=4` is precisely the genuine bit mask.

## 3. Optimal low-degree pointwise majorants

### Theorem 3.1 [PROVED]

Let `p:{-1,+1}^4 -> R` be a real multilinear polynomial of Walsh degree at
most `k`, and suppose

    p(u) >= 1_{u=(1,1,1,1)}                                   (3.1)

at every vertex.  If `a_empty=2^{-4}sum_u p(u)` is its constant Walsh
coefficient, then

    a_empty >= C_k,
    (C_0,C_1,C_2,C_3,C_4)=(1,1/2,1/6,1/8,1/16).               (3.2)

Each lower bound is attained.

#### Proof: dual certificates

It is enough to construct, for each k, a probability measure `mu_k` on the
four-bit cube which is k-wise unbiased and assigns mass `C_k` to the all-plus
vertex.  Indeed, k-wise unbiasedness gives

    E_{mu_k} p = a_empty,

while (3.1) and nonnegativity of `p` away from the all-plus vertex give

    a_empty=E_{mu_k}p >= mu_k(1,1,1,1)=C_k.

Take each measure exchangeable and distribute its indicated mass uniformly
within the layer having `t` plus signs.  Its total layer masses are

| k | nonzero layer masses mu_k(t) |
|---:|:---|
| 0 | mu(4)=1 |
| 1 | mu(0)=1/2, mu(4)=1/2 |
| 2 | mu(1)=1/3, mu(2)=1/2, mu(4)=1/6 |
| 3 | mu(0)=1/8, mu(2)=3/4, mu(4)=1/8 |
| 4 | mu(t)=binom(4,t)/16 for 0<=t<=4 |

For an exchangeable measure, the common expectation of a product of any `s`
distinct coordinates equals `E_mu[e_s]/binom(4,s)`.  Substitution in the
five-row table of Section 2 gives `E_mu[e_s]=0` for every `1<=s<=k` in each
listed row.  Thus these are the required k-wise-unbiased dual certificates,
and their all-plus masses are exactly (3.2).

Sharpness follows from the following feasible majorants (here `e_s` denotes
the elementary symmetric Walsh polynomial):

    p_0 = 1,
    p_1 = 1/2 + e_1/8,
    p_2 = 1/6 + e_1/12 + e_2/12,
    p_3 = 1/8 + 3e_1/32 + e_2/16 + e_3/32,
    p_4 = (e_0+e_1+e_2+e_3+e_4)/16.

On layers `t=0,1,2,3,4` their value vectors are, respectively,

    (1,1,1,1,1),
    (0,1/4,1/2,3/4,1),
    (1/3,0,0,1/3,1),
    (0,0,0,1/4,1),
    (0,0,0,0,1).

They satisfy (3.1), and their constant coefficients equal `C_k`.  ∎

### Corollary 3.2 [PROVED route wall, with banked CW-1]

Suppose an upper-bound route for the nonnegative masked `nu*nu` term first
replaces `M_Q` pointwise by a Walsh polynomial of degree at most k, and then
treats every nonconstant term as `o_W(m^4)` (or by a nonnegative absolute
error).  Its surviving untwisted coefficient is at least `C_k`, whereas the
exact mask coefficient is `1/16`.  The effective fixed loss is therefore at
least

    16 C_k = 16, 8, 8/3, 2, 1 for k=0,1,2,3,4.                (3.3)

For `k<=3` this is strictly greater than one, so the route is killed by CW-1:
after the outer `c_l^{-2}` normalization, no fixed excess can be absorbed.
The scope is important.  A proof obtaining a load-bearing negative arithmetic
contribution from a nonconstant sector is not ruled out; that contribution is
precisely new arithmetic control of the open Walsh remainder, not a soft
pointwise-majorant argument.

## 4. Exact compression of the six s=2 kernels

Put `z_j=e(2^j theta)` and define

    F=sum_j z_j,                F_2=sum_j z_j^2,
    R_x=sum_j epsilon_j(x)z_j, R_{2,x}=sum_j epsilon_j(x)z_j^2,
    G=sum_{i<j}z_i z_j=(F^2-F_2)/2.

Temporarily sum over **all** ordered pairs `(A,B)` of two-subsets, allowing
intersection, and retain four separate A/B roles in `E_{2,Q}`.  Define

    K_2^all(x,theta)=sum_{A,B} z_B conjugate(z_A) E_{2,Q}(x).  (4.1)

### Theorem 4.1 [PROVED]

For every x and theta,

    K_2^all = Re((R_x^2-F_2) conjugate(G))
              - |F R_x-R_{2,x}|^2.                           (4.2)

#### Proof

For real t define

    A_x(t)=sum_{B:|B|=2} z_B exp(t sum_{b in B}epsilon_b(x))
          =e_2((z_j exp(t epsilon_j(x)))_j),
    D_x(t)=A_x(t) conjugate(A_x(-t)).

The exponential attached to `(A,B)` in `D_x(t)` is
`exp(t(sum_B epsilon-sum_A epsilon))=exp(tL_Q)`.  Since
`E_{2,Q}=(L_Q^2-4)/2`, differentiation gives

    K_2^all = D_x''(0)/2 - 2D_x(0).                           (4.3)

Direct differentiation of `e_2=(F^2-F_2)/2` gives

    A_x(0)=G,
    A_x'(0)=F R_x-R_{2,x},
    A_x''(0)=2G+R_x^2-F_2.                                   (4.4)

Also

    D_x''(0)=A_x''(0)conjugate(G)+G conjugate(A_x''(0))
              -2|A_x'(0)|^2.

Substituting (4.4) into (4.3) cancels the `2|G|^2` term and yields
(4.2).  ∎

### Proposition 4.2 [PROVED using banked Lemma M]

For the endgame field `g=nu-beta_W` (or any field satisfying the same banked
`L^2` and per-shift Lemma-M hypotheses), replacing the disjoint label sum by
the all-pairs kernel (4.1) in its normalized correlation costs `O_W(m^3)` in
absolute value.

#### Proof

The intersection classes are `A=B` and `|A cap B|=1`.  Since
`|E_{2,Q}|<=6`, the first contributes at most

    6 binom(m,2) 2^{-m}sum_x |g(x)|^2 = O_W(m^3)

by the banked L2 bound.  In the second class, after fixing the two nonshared
positions `a != b`, there are at most m choices of the shared position and
the shift is `+/- (2^b-2^a)`.  Banked Lemma M gives

    2^{-m}sum_x |g(x)g(x+h)| <<_W 1+|h|/phi(|h|).

The banked Romanoff order average gives

    sum_{a!=b}(1+|2^b-2^a|/phi(|2^b-2^a|)) << m^2.

Multiplying by the at-most-m shared-position choices and by 6 proves the
claim.  Restricting x to central layers only decreases this absolute
majorant.  ∎

### Proposition 4.3 [PROVED warning: the square has no usable sign]

The last term in (4.2), despite being pointwise nonpositive as a theta-kernel,
cannot be discarded in the upper-side correlation.  For a single ordered
label its physical coefficient is

    -(sum_{a in A}epsilon_a(x))(sum_{b in B}epsilon_b(x)).     (4.5)

On the genuine mask, `epsilon_a=-1` for both `a in A` and `epsilon_b=+1`
for both `b in B`; hence (4.5) equals `-(-2)(+2)=+4`.

#### Proof

From (4.4),

    F R_x-R_{2,x}
      =sum_{i<j}(epsilon_i(x)+epsilon_j(x))z_i z_j.

Expanding its negative squared modulus gives coefficient (4.5) at
`z_B conjugate(z_A)`.  Substitution of the masked signs gives `+4`.
Fourier inversion pairs the kernel with an oscillatory centered correlation,
so pointwise order in theta is not preserved.  ∎

Thus (4.2) is a genuine compression of the six open `s=2` sectors, but not a
positivity shortcut.  Any successful use must estimate the two terms jointly
with the arithmetic of `g=nu-beta_W` before absolute values.  This is
consistent with walls W16-TM/W17-RIESZ and with the density-one cap in
`FABLE_U9_SECTOR_AUDIT`.

## 5. Fail-closed ledger

| Item | Grade | Consequence |
|---|---|---|
| Proposition 2.1, sector compression | PROVED | Six `s=2` sectors become one quadratic endpoint polynomial; all `s>=2` become one `(L,P)` expression. |
| Theorem 3.1, constants `C_k` | PROVED | Exact primal and dual certificates; no numerics used in proof. |
| Corollary 3.2 | PROVED relative to banked CW-1 | Soft pointwise majorants through degree three have an unabsorbable fixed loss. |
| Theorem 4.1, identity (K2) | PROVED | Exact algebraic on-ramp for the native `s=2` aggregate. |
| Proposition 4.2, intersection repair | PROVED using banked/CITED sieve Lemma M and Romanoff average | Difference from native disjoint labels is `O_W(m^3)=o_W(m^4)`. |
| Proposition 4.3, sign warning | PROVED | The apparent negative square supplies `+4` on every true mask and cannot be dropped. |
| Arithmetic estimate for (K2) | GAP | This is the same `s=2` prime-vs-model cancellation frontier. |
| Fraction of T1--T5 closed | 0% | No theorem-level or positive-density closure claimed. |

The useful output is therefore a smaller exact target plus two certified dead
ends.  It does not alter the statement `(3.2)+(QF)+(Lemma R) => Erdos #9
(density zero)` and does not claim any part of that implication's open lemma.
