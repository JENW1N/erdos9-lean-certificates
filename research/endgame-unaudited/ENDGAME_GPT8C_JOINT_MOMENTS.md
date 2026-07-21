# ENDGAME_GPT8C_JOINT_MOMENTS — exact T3 Hölder frontier, sharp carry-free energy wall, and a proved upper-band slice

Callsign: **GPT-8C**. Route: **C (joint moments on T3)**. Date: 2026-07-21.

## 0. Verdict

1. **PROVED (conditional closure theorem).** Let (p>1) be fixed. If the collared,
   centered prime transform on the growing-base lift satisfies
   
   \[
   \iint_{\mathbb T^2}|\widetilde P_{m,W}|^{2p}
      \le C_{p,W}\,2^{pm}A_p(m),
   \tag{CF\(_p\)}
   \]
   
   where (A_p(m)) is polynomial (indeed, where
   (\log A_p(m)<(2(p-1)-\varepsilon)\sqrt m/\log m)), then the **entire T3
   intermediate band closes** after the required (c_\ell^{-2}) normalization.
   No restriction on the polynomial exponent is needed.

2. **PROVED (cheapest moment pair).** There is no least real (p>1), but the first
   additive-energy moment is (p=2). The cheapest all-integer Hölder pair is:
   prime fourth moment + (H_Q) sixth moment, i.e. exponents (2,3,6). Explicitly,
   
   \[
   \mathcal I(B_m)
   \le A_2(m)^{1/2}\,\|H_Q\|_6^2\,|B_m|^{1/6}.
   \tag{0.1}
   \]
   
   Thus any bound (\iint|\widetilde P|^4\ll_W4^m m^C), with **any fixed
   (C)**, closes T3. With only the conjugate fourth moment of (H_Q), the exact
   threshold is the stronger (C<4).

3. **PROVED (sharp elementary additive-energy bound).** For every coefficient field
   (f:\{0,1\}^m\to\mathbb C),
   
   \[
   \iint_{\mathbb T^2}|\widetilde P_f|^4
      \le \left(\frac32\right)^m\left(\sum_x|f(x)|^2\right)^2.
   \tag{0.2}
   \]
   
   The constant is exact: equality holds for (f\equiv1). For
   (f=(\nu-\beta_W)1_{K_m}), the banked (L^2) normalization gives
   
   \[
   \iint|\widetilde P_f|^4\ll_W6^m m^2.
   \tag{0.3}
   \]
   
   This misses (CF\(_2\)) by the exponential factor ((3/2)^m). Interpolation
   with (L^2), including (p=p_m\downarrow1), does **not** repair the loss at the
   lower T3 edge: the available band tail is only
   (\exp(-(2+o(1))\sqrt m/\log m)).

4. **PROVED NEW POSITIVE-LENGTH T3 SLICE.** Although (0.3) cannot reach the lower
   edge, it closes the constant-amplitude upper slice
   
   \[
   |H_Q|>\frac{37}{200}m^2=0.185m^2.
   \tag{0.4}
   \]
   
   This improves the previously proved elementary endpoint
   (\alpha>(\log2)/2=0.346573\ldots). The exact Bessel-rate threshold for this
   fourth-moment chain is
   
   \[
   I(\sqrt{2\alpha})>\log(3/2),
   \tag{0.5}
   \]
   
   whose numerical root is (\alpha_{4}=0.1816688956\ldots). The number in (0.4),
   not the numerical root, is proved below by exact rational inequalities. Hence T3
   is reduced unconditionally to
   
   \[
   \frac{m^{3/2}}{\log m}<|H_Q|\le \frac{37}{200}m^2.
   \tag{0.6}
   \]
   
   This is a positive-length slice in the normalized amplitude
   (|H_Q|/m^2). It is **not** asserted to be a positive density of labels or angles.

5. **GAP.** Neither the elementary energy estimate nor the already cited
   upper-bound-sieve inputs prove (CF\(_p\)) for the actual centered field on the
   lower band. The missing fourth-moment statement is precisely a mean-square
   centered Goldbach estimate over complementary binary faces. The cited sieve gives
   upper majorants with a fixed parity loss; it does not give the exponentially small
   centered mean-square error required here.

All statements use the binding adjudicated pin **V-1**: the coefficient field is
(f=(\nu-\beta_W)1_{K_m}), never the uncollared field.

---

## 1. Exact setup and normalizations

Fix one outer index (\ell). Thus (W=W_\ell) and (c=c_\ell>0) are fixed while
(m\to\infty). Put

\[
\Omega_m=\{0,1\}^m,\qquad N:=|\Omega_m|=2^m,\qquad Q:=m^2+1,
\]

\[
f(x):=(\nu(x)-\beta_W(x))1_{K_m}(x),
\]

\[
J_2(x):=\sum_{a<m}x_a2^a,\qquad
J_Q(x):=\sum_{a<m}x_aQ^a,
\]

\[
\widetilde P(\theta,t):=
  \sum_{x\in\Omega_m}f(x)e(J_2(x)\theta+J_Q(x)t),
\tag{1.1}
\]

and

\[
H_Q(\theta,t):=
 \sum_{0\le a<b<m}
 e((2^a+2^b)\theta+(Q^a+Q^b)t).
\tag{1.2}
\]

Changing the free-bit indexing from (0,\ldots,m-1) to (1,\ldots,m) only multiplies
frequencies by fixed factors and changes none of the identities.

The audited two-torus Parseval normalization is

\[
\iint|\widetilde P|^2=\sum_x|f(x)|^2\le C_WNm.
\tag{1.3}
\]

The T3 mass of a measurable set (B\subset\mathbb T^2) is

\[
\mathcal I(B):=
 N^{-1}\iint_B|\widetilde P|^2|H_Q|^2.
\tag{1.4}
\]

The target is (\mathcal I(B_m)=o(c^2m^4)), where, for any fixed admissible
(\alpha>(\log2)/2),

\[
B_m:=\left\{\frac{m^{3/2}}{\log m}<|H_Q|\le\alpha m^2\right\}.
\tag{1.5}
\]

Since (W,c) are fixed in the inner limit, every (o_W(m^4)) estimate below remains
zero after division by (c^2m^4). The later (\ell\to\infty) limit then sees a
sequence of inner zeros.

### Audited (H_Q) inputs used below

The following are PROVED in `FABLE_U10_GROWBASE_AUDIT.md`, A2--A5.

For every integer (q\ge1) with (2q<Q),

\[
\|H_Q\|_{2q}\le h_q(m):=
\frac12((2q)!)^{1/(2q)}m+
\frac12(q!)^{1/(2q)}\sqrt m.
\tag{1.6}
\]

Uniformly in the other torus coordinate, if (\lambda\to\infty) and
(\lambda=o(m)),

\[
\big|\{|H_Q|>m\lambda\}\big|
 \le \exp(-(2+o(1))\lambda).
\tag{1.7}
\]

For fixed (\alpha>0),

\[
\big|\{|H_Q|>\alpha m^2\}\big|
 \le\exp(-(I(\sqrt{2\alpha})+o(1))m),
\tag{1.8}
\]

where

\[
I(\rho):=\sup_{s>0}\{\rho s-\log I_0(s)\}.
\tag{1.9}
\]

The implication behind (1.8) is
(2H_Q=F_Q^2-F_{Q,2}), (|F_{Q,2}|\le m), followed by the exact Bessel moments of
(F_Q). Also

\[
\|H_Q\|_\infty\le {m\choose2}<\frac12m^2.
\tag{1.10}
\]

---

## 2. The exact Hölder ledger

Define, for (p>1),

\[
M_p:=\iint|\widetilde P|^{2p},\qquad
A_p:=N^{-p}M_p.
\tag{2.1}
\]

Thus the mission's proposed prime moment is exactly (A_p\ll_{p,W}m^{c_p}).

### Lemma 2.1 (three-factor Hölder — PROVED)

Let (p>1), (q>1), and

\[
\gamma:=1-\frac1p-\frac1q\ge0.
\]

For every measurable (B\subset\mathbb T^2),

\[
\boxed{
\mathcal I(B)
 \le A_p^{1/p}
 \left(\iint|H_Q|^{2q}\right)^{1/q}
 |B|^\gamma.}
\tag{2.2}
\]

If (q) is an integer with (2q<Q), then

\[
\boxed{
\mathcal I(B)\le A_p^{1/p}h_q(m)^2|B|^\gamma.}
\tag{2.3}
\]

**Proof.** Apply Hölder to
((|\widetilde P|^2)(|H_Q|^2)1_B) with exponents
(p,q,1/\gamma), then multiply by (N^{-1}). Since
(N^{-1}M_p^{1/p}=A_p^{1/p}), (2.2) follows. Equation (1.6) gives (2.3). ∎

The strict band gain occurs exactly when

\[
q>p':=\frac p{p-1}.
\tag{2.4}
\]

At the conjugate endpoint (q=p'), (\gamma=0), and the exact polynomial condition
for (A_p\ll m^{c_p}) is

\[
c_p<2p,
\tag{2.5}
\]

because (h_{p'}(m)^2\asymp_p m^2) and the target is (o(m^4)). Equality
(c_p=2p) gives only the critical (O(m^4)) scale.

### Lemma 2.2 (band-sup Hölder — PROVED)

Let (p'=p/(p-1)). If (B\subset\{|H_Q|\le U_m\}), then

\[
\boxed{
\frac{\mathcal I(B)}{m^4}
 \le \left(\frac{U_m}{m^2}\right)^2
 A_p^{1/p}|B|^{(p-1)/p}.}
\tag{2.6}
\]

**Proof.** Hölder with exponents (p,p') gives

\[
\mathcal I(B)\le A_p^{1/p}
 \left(\iint_B|H_Q|^{2p'}\right)^{1/p'}
 \le A_p^{1/p}U_m^2|B|^{1/p'}.
\]

Divide by (m^4). ∎

### Corollary 2.3 (sharp lower-band moment threshold — PROVED)

Let

\[
\lambda_m:=\frac{\sqrt m}{\log m}.
\tag{2.7}
\]

For the T3 band (1.5), (1.7) and (2.6) give

\[
\boxed{
\frac{\mathcal I(B_m)}{m^4}
 \le \alpha^2 A_p^{1/p}
 \exp\left(-\left(\frac{2(p-1)}p+o(1)\right)
              \frac{\sqrt m}{\log m}\right).}
\tag{2.8}
\]

Consequently the exact sufficient growth condition is

\[
\limsup_{m\to\infty}
 \frac{\log A_p(m)}{\sqrt m/\log m}<2(p-1).
\tag{2.9}
\]

In particular, every (A_p(m)\ll m^{c_p}) closes T3, with no restriction on
(c_p<\infty).

With (2.3), any fixed integer (q>p') instead gives

\[
\frac{\mathcal I(B_m)}{m^4}
 \ll_{p,q} A_p^{1/p}m^{-2}
 \exp\left(-(2\gamma+o(1))\frac{\sqrt m}{\log m}\right),
\tag{2.10}
\]

whose exact exponential allowance is

\[
\limsup\frac{\log A_p}{\sqrt m/\log m}
 <2p\gamma=2\left(p-1-\frac pq\right).
\tag{2.11}
\]

Letting (q\) grow slowly recovers the limiting threshold (2(p-1)) in (2.9).

### The cheapest integer pair

Take (p=2,q=3). Then (\gamma=1/6) and

\[
\mathcal I(B_m)
 \le A_2^{1/2}
 \left(\frac12(6!)^{1/6}m+\frac12(3!)^{1/6}\sqrt m\right)^2
 |B_m|^{1/6}.
\tag{2.12}
\]

Thus (A_2\ll_Wm^C) gives

\[
\mathcal I(B_m)
 \ll_Wm^{C/2+2}
 \exp\left(-\left(\frac13+o(1)\right)
                   \frac{\sqrt m}{\log m}\right)=o_W(1).
\tag{2.13}
\]

This proves the claim in §0(2). If (q=2), there is no measure factor and

\[
\mathcal I(B_m)\ll A_2^{1/2}m^2=o(m^4)
\quad\Longleftrightarrow\quad A_2=o(m^4).
\tag{2.14}
\]

Hence the (q=3) step is exactly what permits **arbitrary polynomial** fourth-moment
loss.

There is no least real (p>1): the infimum is (1), where Hölder has no spare
exponent. Among moments with a direct additive-energy interpretation, (p=2) is the
first and cheapest.

---

## 3. Exact carry-free fourth moment and its sharp elementary bound

For (u\in\{0,1,2\}^m), define the coordinatewise convolution

\[
C_f(u):=\sum_{x+y=u}f(x)f(y),
\tag{3.1}
\]

where (x,y\in\{0,1\}^m).

### Lemma 3.1 (carry-free energy identity — PROVED)

\[
\boxed{
\iint_{\mathbb T^2}|\widetilde P_f|^4
 =\sum_{u\in\{0,1,2\}^m}|C_f(u)|^2.}
\tag{3.2}
\]

**Proof.** On expanding the fourth moment, (t)-orthogonality imposes

\[
\sum_a(x_{1,a}+x_{2,a}-x_{3,a}-x_{4,a})Q^a=0.
\]

Every coefficient lies in ([-2,2]), and (Q=m^2+1\ge3). The top-index inequality
for a base at least (3) forces every coefficient to vanish. Hence
(x_1+x_2=x_3+x_4) coordinatewise. This already makes the binary (\theta)-phase
zero, so (\theta)-orthogonality is automatic. Grouping by the common profile (u)
gives (3.2). ∎

### Lemma 3.2 (sharp tensor-energy inequality — PROVED)

For every (f:\{0,1\}^m\to\mathbb C),

\[
\boxed{
\sum_u|C_f(u)|^2
 \le \left(\frac32\right)^m
      \left(\sum_x|f(x)|^2\right)^2.}
\tag{3.3}
\]

The constant is exact.

**Proof.** By (3.2), the left side also equals the ordinary (m)-torus moment

\[
E_m(f):=\int_{\mathbb T^m}
 \left|\sum_xf(x)e(x\cdot z)\right|^4dz.
\]

Split on the last bit and write the polynomial as
(A(z')+e(z_m)B(z')), with coefficient fields (f_0,f_1). Integration in (z_m)
is exact:

\[
E_m(f)=E_{m-1}(f_0)+E_{m-1}(f_1)
       +4\int|A|^2|B|^2.
\tag{3.4}
\]

Put (S_i=\sum|f_i|^2). Induction and Cauchy--Schwarz give

\[
E_m(f)\le\left(\frac32\right)^{m-1}
 (S_0^2+4S_0S_1+S_1^2).
\]

But

\[
S_0^2+4S_0S_1+S_1^2
 \le\frac32(S_0+S_1)^2,
\]

since the right side minus the left side is
(\tfrac12(S_0-S_1)^2\ge0). This proves (3.3). Equality propagates when
(S_0=S_1) and both lower-dimensional inequalities are equalities; (f\equiv1)
does so and gives (E_m(1)=6^m). ∎

Using (1.3), Lemma 3.2 gives the fully proved estimate

\[
M_2\ll_W\left(\frac32\right)^m(Nm)^2=6^m m^2,
\qquad
A_2\ll_W\left(\frac32\right)^m m^2.
\tag{3.5}
\]

The desired prime moment (A_2\ll m^C) therefore requires a genuine arithmetic
save of essentially ((3/2)^m) over the sharp coefficient-only theorem.

### Fractional interpolation does not evade the wall

For (1<p<2), log-convexity between (1.3) and (3.5) gives

\[
M_p\le M_1^{2-p}M_2^{p-1},
\]

and hence

\[
\boxed{
A_p\ll_Wm^p\left(\frac32\right)^{(p-1)m}.}
\tag{3.6}
\]

Inserting this into (2.8) leaves the exponential factor

\[
\exp\left(\frac{p-1}{p}
 \left(m\log(3/2)-(2+o(1))\frac{\sqrt m}{\log m}\right)\right),
\tag{3.7}
\]

whose bracket is positive for all large (m). Choosing (p=p_m\downarrow1) only
multiplies both the energy loss and the band gain by the same (p_m-1); it never
changes the sign. Thus the elementary (L^2\)-(L^4) interpolation chain proves no
lower-band decay.

For an uncentered coefficient-only (2k)-th moment, the constant field already
forces the relative factor

\[
R_k^m,\qquad R_k:=\frac{\binom{2k}{k}}{2^k}.
\tag{3.8}
\]

Moreover

\[
\frac{R_{k+1}}{R_k}=\frac{2k+1}{k+1}\ge\frac32,
\]

so (R_k\ge(3/2)^{k-1}). Therefore the fourth moment (k=2) is also the best
constant-field threshold among integer moment escalations; higher elementary moments
do not improve the exponential rate needed below.

---

## 4. A proved upper slice from the sharp (6^m) energy

Set

\[
E_\alpha:=\{(\theta,t):|H_Q(\theta,t)|>\alpha m^2\}.
\]

By Cauchy--Schwarz, (1.10), (3.5), and (1.8),

\[
\begin{aligned}
\mathcal I(E_\alpha)
&\le N^{-1}M_2^{1/2}
       \left(\iint_{E_\alpha}|H_Q|^4\right)^{1/2}\\
&\le \frac14N^{-1}M_2^{1/2}m^4|E_\alpha|^{1/2}\\
&\ll_W m^5
 \exp\left(\frac12\left(\log(3/2)-I(\sqrt{2\alpha})+o(1)\right)m\right).
\end{aligned}
\tag{4.1}
\]

Therefore

\[
I(\sqrt{2\alpha})>\log(3/2)
\quad\Longrightarrow\quad
\mathcal I(E_\alpha)=o_W(1).
\tag{4.2}
\]

This remains zero after division by (c^2m^4) at every fixed (\ell).

The crude bound (I(\rho)\ge\rho^2), obtained from (I_0(s)\le e^{s^2/4}), already
proves (4.2) for

\[
\alpha>\frac12\log(3/2)=0.2027325540\ldots.
\tag{4.3}
\]

The following exact arithmetic lowers the clean proved endpoint to (37/200).

### Lemma 4.1 (the rational (0.185) certificate — PROVED)

\[
I(\sqrt{37/100})>\log(3/2).
\tag{4.4}
\]

**Proof.** In (1.9) choose (s=3/2). First,

\[
I_0(3/2)=\sum_{k\ge0}\frac{(9/16)^k}{(k!)^2}<\frac{33}{20}.
\tag{4.5}
\]

For completeness, the sum through (k=3) is (26977/16384); the (k=4) term is
(729/4194304), and all subsequent term ratios are at most (9/400). Thus

\[
I_0(3/2)
<\frac{26977}{16384}+\frac{729}{4194304}\frac{400}{391}
=\frac{168786337}{102498304}<\frac{33}{20}.
\]

Next,

\[
\sqrt{37/100}>\frac{76}{125}
\]

because the difference of the squares is (21/62500>0). Hence

\[
\exp\left(\frac32\sqrt{37/100}\right)>e^{114/125}.
\]

The positive Taylor series gives

\[
e^{114/125}>
\sum_{j=0}^{4}\frac{(114/125)^j}{j!}
=\frac{606230959}{244140625}
>\frac{99}{40}=\frac32\cdot\frac{33}{20}.
\tag{4.6}
\]

Combining (4.5)--(4.6),

\[
\frac32\sqrt{37/100}-\log I_0(3/2)>\log(3/2).
\]

This is one admissible value in the supremum defining (I), proving (4.4). ∎

Since (2\cdot(37/200)=37/100), (4.2) and Lemma 4.1 prove (0.4). The exact numerical
root of (0.5), obtained by solving

\[
\rho=I_1(s)/I_0(s),\qquad
\rho s-\log I_0(s)=\log(3/2),\qquad
\alpha=\rho^2/2,
\]

is

\[
s=1.5271567612\ldots,\quad
\rho=0.6027750752\ldots,\quad
\alpha_4=0.1816688956\ldots.
\tag{4.7}
\]

Equation (4.7) is **VERIFIED-NUMERIC**, not consumed in the proved endpoint.

---

## 5. What the fourth moment asks arithmetically

For (u\in\{0,1,2\}^m), let

\[
s(u):=|\{a:u_a=1\}|,
\qquad r(u):=2^{s(u)}.
\]

The (r(u)) pairs (x+y=u) form a complementary binary face: coordinates with
(u_a=0) are fixed at (0), those with (u_a=2) are fixed at (1), and the
(s(u)) remaining bits are complementary. In integer coordinates,

\[
\iota_d(x)+\iota_d(y)
=2(2^{d-1}+1)+\sum_a u_a2^a,
\tag{5.1}
\]

so (C_f(u)) is a **centered, digit-restricted Goldbach sum at a fixed total**.

The desired fourth moment is exactly

\[
\sum_u|C_f(u)|^2\ll_W4^m m^C.
\tag{5.2}
\]

Because

\[
\sum_u r(u)^2
=\sum_{s=0}^m{m\choose s}2^{m-s}4^s=6^m,
\tag{5.3}
\]

(5.2) can be rewritten as the weighted mean-square requirement

\[
\mathbb E_{w}
\left|\frac{C_f(u)}{2^{s(u)}}\right|^2
\ll_W\left(\frac23\right)^m m^C,
\qquad
w(u):=\frac{4^{s(u)}}{6^m}.
\tag{5.4}
\]

Under (w), the free dimension is distributed as
(s\sim\mathrm{Binomial}(m,2/3)). Thus (5.2) asks for exponential root-mean-square
cancellation in the centered prime/model correlation on the typical
(s\asymp2m/3) faces. This is the exact arithmetic content hidden by the compact
phrase “prime additive energy.”

### Audit of the cited sieve inputs

The usable banked sieve facts are the fixed-shift dimension-two upper bound and its
absolute majorant (`FABLE_BATCH2_TRIAGE.md`, T1), plus the divisor-incidence/Romanoff
average. They prove (D_2=O_W(m^4)) after summing **first powers** of fixed-shift
correlations. They do not prove (5.2), for three independent reasons.

1. The literal cited lemma is a fixed-difference bound. Each (C_f(u)) in (5.1) is a
   fixed-**sum**, digit-restricted complementary-face correlation. Passing from the
   cited lemma to this class requires new restriction bookkeeping; dropping the digit
   constraints only gives an upper majorant and loses the centering.

2. Even granting the analogous dimension-two sieve separately on every face, it gives
   only
   
   \[
   |C_f(u)|\ll_W2^{s(u)}m^{O(1)}
   \tag{5.5}
   \]
   
   after triangle inequality among the (\nu\nu,\nu\beta,\beta\nu,\beta\beta)
   pieces. Squaring and summing (5.5) gives (6^m m^{O(1)}), the same exponential
   base as (3.5), not (4^m m^{O(1)}).

3. The banked wall **CW-1** (`FABLE_B2_VERDICT.md`) states that a fixed sieve constant
   (\kappa>1) is fatal and that (\kappa=1+o(1)) is the prime-pair asymptotic itself;
   pure sieve is parity-limited. A constant-factor upper bound for the positive
   (\nu\nu) term cannot produce the exponentially small centered mean-square in
   (5.4). Separate-term triangle inequalities retain the model's exact (6^m) energy
   (already attained by (W=1,\beta\equiv1)).

Therefore no fully proved (CF\(_p\)) follows from the cited upper-bound sieve. What is
needed is a family dispersion theorem for the **centered** face sums, not another
per-face upper bound.

### Sharp conditional lemma of record

> **CF4-FACE (CONDITIONAL).** For every fixed odd squarefree (W), with
> (f=(\nu-\beta_W)1_{K_m}),
> \[
> \sum_{u\in\{0,1,2\}^m}|C_f(u)|^2
> \le C_W4^m\exp\!\left(o\!\left(\frac{\sqrt m}{\log m}\right)\right).
> \tag{5.6}
> \]
> More sharply, it is enough that the exponential factor in (5.6) be
> \(
> \exp((2-\varepsilon)\sqrt m/\log m)
> \)
> for some fixed (\varepsilon>0).

By Corollary 2.3 with (p=2), CF4-FACE closes all of T3 and hence, through the
audited equivalence, the upper side of Lemma R. The mission's cleaner
(4^m m^{c_2}) fourth moment is a stronger sufficient form.

---

## 6. Relation to the Walsh (s=2) diagonal wall

The parallel Walsh-sector calculation has the following exact shape: a (4)-(4)-(2)
Hölder bound together with

\[
\int|P_J|^4\ll X^2m^a
\]

produces (O(m^{3+a/2})), so closure requires (a<2), while the diagonal forces
(a\ge2). Thus that naive Walsh fourth-moment hybrid is exactly critical.

The carry-free T3 geometry **does avoid this polynomial diagonal wall**: the band has
the stretched-exponential measure (1.7), and (2.12) spends an (H_Q) sixth moment to
leave a positive (1/6) power of that measure. Consequently even the diagonal-size
prime bound (A_2\asymp m^2), and indeed any polynomial (A_2), would close T3.

But the elementary carry-free fourth moment has the stronger off-diagonal tensor loss
((3/2)^m). Thus the comparison is:

- Walsh naive fourth moment: blocked at the **polynomial diagonal** (a=2).
- T3 joint moment: polynomial diagonal harmless, but blocked by the **exponential
  complementary-face energy** unless arithmetic centering saves ((3/2)^m).

This is why the carry-free intermediate band is the better home for a true centered
prime moment, while elementary or positive-sieve energy remains insufficient at its
lower edge.

---

## 7. Fail-closed ledger

| Item | Status | Exact scope |
|---|---|---|
| Three-factor Hölder (2.2)--(2.3) | **PROVED** | Every measurable band subset; all (N=2^m) factors shown |
| Sup-band Hölder (2.6) and threshold (2.9) | **PROVED** | Uses only the audited band measure and upper amplitude |
| (p=2,q=3) cheapest integer closure pair | **PROVED** | Any (4^m m^C) centered prime fourth moment closes T3 |
| Carry-free energy identity (3.2) | **PROVED** | Growing base (Q\ge3), height (2), collared or uncollared coefficients |
| Sharp tensor inequality (3.3) | **PROVED** | Equality (f\equiv1); no arithmetic input |
| Elementary actual-field bound (M_2\ll_W6^m m^2) | **PROVED** | Uses banked (\sum|f|^2\ll_W2^mm) |
| Fractional interpolation failure display (3.7) | **PROVED as a method wall** | Does not assert the actual T3 mass is large |
| Upper slice (|H_Q|>(37/200)m^2) | **PROVED** | Exact rational Bessel certificate; survives (c_\ell^{-2}) |
| Exact Bessel root (0.1816688956\ldots) | **VERIFIED-NUMERIC** | Not used in a proved conclusion |
| Cited fixed-shift sieve implies CF4-FACE | **REFUTED as an inference** | Object mismatch + fixed parity constant + (6^m) triangle scale |
| CF4-FACE (5.6) | **CONDITIONAL / GAP** | Sharp centered complementary-face dispersion target |
| Entire T3 band | **GAP unconditionally** | Residual is (0.6) |
| Positive label density closed | **NOT CLAIMED** | The proved gain is a positive-length normalized-amplitude slice |

### Net frontier

The elementary/additive-energy lane makes a genuine endpoint advance but does not
prove Lemma R. The exact remaining Route-C question is whether the centered prime
field has nearly diagonal carry-free fourth energy (5.6). No cited upper-bound sieve
in the workspace supplies that cancellation.
