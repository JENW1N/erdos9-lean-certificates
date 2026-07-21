# ENDGAME GPT-5B — the omitted-prime reproducing mode lives in the HC band

Date: 2026-07-21.  Scope: Route C, collared field

\[
 f=(\nu-\beta_W)1_{K_m},\qquad N=2^m,\qquad Q=m^2+1.
\]

All statements are labelled **PROVED**, **CITED-INTERNAL**, or **SCOPE**.  This
manuscript does not append to the ENDGAME inbox.

## 0. Verdict

Fix an odd squarefree \(W\), choose any odd prime \(r\nmid W\), and let
\(h=\operatorname {ord}_r(2)\).  Fix also any \(\alpha_0>1/8\).  The rational
value of the pair generator has
the exact orbit formula

\[
 H_Q(a/r,0)
 =\frac12\{(k\eta_{r,a}+R_{b,a})^2-(k\eta_{r,a}+R_{b,a})
              +z_{1,a}-z_{m+1,a}\},                         \tag{0.1}
\]

where \(m=kh+b\), \(0\le b<h\),

\[
 z_{j,a}=e(a2^j/r),\qquad
 \eta_{r,a}=\sum_{j=1}^{h}z_{j,a},\qquad
 R_{b,a}=\sum_{j=1}^{b}z_{j,a}.                              \tag{0.2}
\]

Consequently

\[
 \frac{H_Q(a/r,0)}{m^2}\longrightarrow
       \frac{\eta_{r,a}^2}{2h^2},\qquad
 \frac{|H_Q(a/r,0)|}{m^2}\longrightarrow
       \frac{|\eta_{r,a}|^2}{2h^2}.                         \tag{0.3}
\]

The value in (0.3) need not itself lie below the HC upper cutoff.  That does
**not** prevent localization.  Under the normalized squared reproducing kernel,
the Boolean phases have mean \(z_{j,a}/2\).  Hence the kernel mass concentrates
instead at

\[
 \lambda_{r,a}:=\frac{|\eta_{r,a}|^2}{8h^2},qquad
 0<\lambda_{r,a}\le\frac18<\alpha_0.                        \tag{0.4}
\]

For example, \(r=127\), \(h=7\), and \(a=1\) give
\(|\eta_{127,1}|^2/(2h^2)=0.190957\ldots>18167/100000\), whereas the
kernel-center value is one quarter of this, \(0.047739\ldots\), inside the
live band.

This gives the following two rigorous obstructions for every fixed
\(\alpha_0>1/8\), in particular for the current audited endpoint
\(\alpha_0=18167/100000\), on the live band

\[
 \mathcal B_m(\alpha_0)=\left\{\frac{m^{3/2}}{\log m}<|H_Q|
                         \le\alpha_0m^2\right\}.             \tag{0.5}
\]

For every fixed \(p>1\), with \(q=2p\), there is \(\delta_p>0\) such that

\[
 \iint_{\mathcal B_m(\alpha_0)}|\widetilde P_f|^{2p}
 \ge c_{p,W}N^p\exp((\delta_p-o(1))m).                      \tag{0.6}
\]

Moreover the actual joint HC mass has a fixed-\(W\) lower bound

\[
 N^{-1}\iint_{\mathcal B_m(\alpha_0)}|\widetilde P_f|^2|H_Q|^2
 \ge c_Wm^4                                                     \tag{0.7}
\]

for all sufficiently large \(m\), with \(c_W>0\).  Thus the omitted-prime
obstruction is genuinely band-localized; it is not confined to the already
closed high-amplitude region.

**SCOPE.**  The center \(a/r\) is a fixed-denominator major-arc mode.  Because
\(r\nmid W\), it is not cancelled by the \(W\)-model at fixed \(W\).  At the
one-dimensional masked-bookkeeping level, this underlying residue bias is among
the denominators in the \(\sigma_{R_m}-\sigma_W\) / \(\eta(W)\)
omitted-modulus tail.  We do not identify the two-dimensional kernel lower bound
with one individual singular-series summand.  The banked route
does not assert that this tail is zero for each fixed \(W\); it makes the
aggregate tail negligible only along \(W_\ell\) after the outer
\(\eta(W_\ell)/c_\ell^2\to0\) step.  Constants in (0.6)--(0.7) are not uniform
in \(W\).  Therefore (0.7) does not refute the audited outer-limit route or
Lemma R.  It does refute any attempt to prove the raw HC band is
\(o_W(m^4)\) separately for every fixed \(W\).

More precisely, A7/Lemma HC is an iterated outer assertion of the form

\[
 \lim_{\ell\to\infty}\frac1{c_\ell^2}
 \limsup_{m\to\infty}\frac{I_m(W_\ell)}{m^4}\le0,
\]

not the collection of fixed-\(W\) assertions \(I_m(W)=o_W(m^4)\).  Equation
(0.7) addresses only the latter, and its constant may decay with the omitted
prime chosen after \(W\).

## 1. Exact two-orbit Gauss-period value

Put

\[
 F_Q(\theta,t)=\sum_{j=1}^m e(2^j\theta+Q^jt),\qquad
 H_Q(\theta,t)=\sum_{1\le i<j\le m}
 e((2^i+2^j)\theta+(Q^i+Q^j)t).
\]

The algebraic identity

\[
 2H_Q=F_Q^2-D_Q,qquad
 D_Q(\theta,t)=\sum_{j=1}^m e(2^{j+1}\theta+2Q^jt)            \tag{1.1}
\]

is exact.  At \((\theta,t)=(a/r,0)\), the sequence
\(z_{j,a}=e(a2^j/r)\) is periodic with period \(h\).  If \(m=kh+b\), then

\[
 F_Q(a/r,0)=k\eta_{r,a}+R_{b,a}.                            \tag{1.2}
\]

Also

\[
 D_Q(a/r,0)=\sum_{j=1}^m z_{j+1,a}
            =F_Q(a/r,0)-z_{1,a}+z_{m+1,a}.                 \tag{1.3}
\]

Substitution into (1.1) proves (0.1), and division by \(m^2\) proves
(0.3).

### Lemma 1.1 (**PROVED**): no orbit period vanishes

For every \(1\le a<r\), \(\eta_{r,a}\ne0\).

**Proof.**  Let \(\zeta=e(1/r)\), let \(\mathcal O_a=a\langle2\rangle\) in
\((\mathbb Z/r\mathbb Z)^\times\), and put
\(P_a(X)=\sum_{u\in\mathcal O_a}X^u\).  If \(P_a(\zeta)=0\), then the prime
cyclotomic polynomial \(\Phi_r=1+X+\cdots+X^{r-1}\) divides \(P_a\) over
\(\mathbb Q\).  Since both degrees are at most \(r-1\), this would give
\(P_a=c\Phi_r\).  The constant coefficient of \(P_a\) is zero, so \(c=0\),
contradicting that \(\mathcal O_a\) is nonempty. \(\square\)

In particular, for fixed \(r\),

\[
 \lambda_*(r):=\min_{1\le a<r}\frac{|\eta_{r,a}|^2}{8h^2}>0. \tag{1.4}
\]

The upper bound in (0.4) is the triangle inequality \(|\eta_{r,a}|\le h\).

## 2. Exact low-degree law of the squared reproducing kernel

For \(\alpha\in\mathbb T\), define

\[
 \mathcal K_\alpha(\theta,t)=
 \prod_{j=1}^m\{1+e(2^j(\alpha-\theta)-Q^jt)\},             \tag{2.1}
\]

\[
 w_j(\theta,t)=e(2^j\theta+Q^jt),\qquad
 z_j=e(2^j\alpha),                                        \tag{2.2}
\]

and the probability measure

\[
 d\mu_{\alpha,m}=N^{-1}|\mathcal K_\alpha(\theta,t)|^2
                   \,d\theta\,dt.                        \tag{2.3}
\]

It is a probability measure because the \(Q\)-frequencies of the Boolean
vectors are distinct, so \(\|\mathcal K_\alpha\|_2^2=N\).

### Lemma 2.1 (**PROVED**): truncated product independence

Let \(\mathbf n=(n_1,\ldots,n_m)\in\mathbb Z^m\), and suppose
\(\max_j|n_j|+1<Q-1\).  Then

\[
 \mathbb E_{\mu_{\alpha,m}}\prod_{j=1}^mw_j^{n_j}
 =\prod_{j=1}^m\gamma_{n_j}z_j^{n_j},                     \tag{2.4}
\]

where \(\gamma_0=1\), \(\gamma_1=\gamma_{-1}=1/2\), and
\(\gamma_n=0\) for \(|n|\ge2\).

**Proof.**  Pointwise,

\[
 N^{-1}|\mathcal K_\alpha|^2
 =\prod_{j=1}^m\left(1+\frac12z_j\overline{w_j}
                         +\frac12\overline{z_j}w_j\right). \tag{2.5}
\]

After expanding (2.5), torus integration requires
\(\sum_jd_jQ^j=0\), where
\(|d_j|\le\max|n_j|+1<Q-1\).  At the largest nonzero index,

\[
 |d_J|Q^J\ge Q^J>
 (Q-1)\sum_{j<J}Q^j>|\sum_{j<J}d_jQ^j|,
\]

a contradiction.  Hence every \(d_j=0\).  The surviving coefficient in
(2.5) is exactly the right side of (2.4); the \(2^j\)-frequency equation is
then automatic. \(\square\)

Equivalently, all Laurent-polynomial moments in which every coordinate
exponent is below the displayed threshold agree with independent random
variables

\[
 w_j=z_jU_j,qquad
 d\mathbb P(U_j=e(u))=(1+\cos 2\pi u)\,du,                 \tag{2.6}
\]

for which \(\mathbb EU_j=1/2\) and all Fourier moments of order at least
two vanish.

### Lemma 2.2 (**PROVED**): exponential concentration

Uniformly in \(\alpha\), for every fixed \(\varepsilon>0\),

\[
 \mu_{\alpha,m}\left\{
   \left|\sum_{j=1}^m(w_j-z_j/2)\right|>\varepsilon m
 \right\}\le e^{-c_\varepsilon m}                        \tag{2.7}
\]

for all sufficiently large \(m\), with \(c_\varepsilon>0\).

**Proof.**  Put \(Y=\sum(w_j-z_j/2)\) and choose
\(k=\lfloor\varepsilon^2m/16\rfloor\).  Since \(k+1<Q-1\), Lemma 2.1
shows that \(\mathbb E_\mu|Y|^{2k}\) equals the corresponding moment of
independent centered variables \(z_j(U_j-1/2)\).  The real and imaginary
parts of each summand have range length at most two.  Hoeffding and a union
bound give

\[
 \mathbb P\{|Y|>t\}\le4e^{-t^2/(4m)}.
\]

Tail integration therefore gives

\[
 \mathbb E_\mu|Y|^{2k}
 \le4(4m)^k k!\le4(4mk)^k.                               \tag{2.8}
\]

Markov's inequality at \(t=\varepsilon m\) is at most
\(4(4k/(\varepsilon^2m))^k\), which is exponentially small. \(\square\)

## 3. The squared kernel is concentrated inside the live band

Take \(\alpha=a/r\).  Write

\[
 F=\sum_{j=1}^mw_j,\qquad D=\sum_{j=1}^mw_j^2,
 \qquad H_Q=\frac12(F^2-D).                               \tag{3.1}
\]

On the event in which \(|F-\frac12F_Q(a/r,0)|\le\varepsilon m\),
using \(|D|\le m\),

\[
 \left|H_Q-\frac18F_Q(a/r,0)^2\right|
 \le\frac34\varepsilon m^2+\frac m2.                    \tag{3.2}
\]

By (0.3), the modulus of the center in (3.2), divided by \(m^2\), tends
to \(\lambda_{r,a}\).  Since there are only finitely many nonzero
\(a\pmod r\), (1.4), (0.4), and Lemma 2.2 imply the uniform estimate

\[
 \mu_{a/r,m}(\mathcal B_m(\alpha_0)^c)\le e^{-c_rm}       \tag{3.3}
\]

for every \(a=1,\ldots,r-1\) and all sufficiently large \(m\).  Indeed,
choose \(\varepsilon>0\) using the fixed margins
\(\lambda_*(r)>0\) and \(\alpha_0-1/8>0\); then the event complementary
to (2.7) lies between a fixed positive multiple of \(m^2\) and
\(\alpha_0m^2\), hence eventually above \(m^{3/2}/\log m\).

This proves the key distinction: the raw rational value has limiting
amplitude \(|\eta|^2/(2h^2)\), but the squared reproducing kernel is centered
at the quarter-sized quadratic amplitude \(|\eta|^2/(8h^2)\).

## 4. Localized moment and joint-mass obstructions

**CITED-INTERNAL.**  `ENDGAME_GPT5_ROUTE_C.md`, Lemma 4.1, using the banked
fixed-modulus PNT and Kátai collar estimate, proves that for some
\(a_m\in\{1,\ldots,r-1\}\),

\[
 |\widetilde P_f(a_m/r,0)|\ge c_rN                         \tag{4.1}
\]

for all sufficiently large \(m\), where one may take any fixed
\(c_r<1/\sqrt{r(r-1)}\).  Also

\[
 \|\widetilde P_f\|_2^2=\sum_x|f(x)|^2\ll_WNm.             \tag{4.2}
\]

The exact reproducing identity is

\[
 \widetilde P_f(\alpha,0)=
 \iint\widetilde P_f(\theta,t)\mathcal K_\alpha(\theta,t)
 \,d\theta\,dt.                                           \tag{4.3}
\]

By (3.3), Cauchy--Schwarz, and (4.2),

\[
 \left|\iint_{\mathcal B_m(\alpha_0)^c}
                 \widetilde P_f\mathcal K_{a_m/r}\right|
 \le \|\widetilde P_f\|_2
       \|1_{\mathcal B_m(\alpha_0)^c}\mathcal K_{a_m/r}\|_2
 \ll_W N\sqrt m\,e^{-c_rm/2}=o(N).                        \tag{4.4}
\]

Thus

\[
 \left|\iint_{\mathcal B_m(\alpha_0)}\widetilde P_f
                  \mathcal K_{a_m/r}\right|\ge\frac12c_rN. \tag{4.5}
\]

### Theorem 4.1 (**PROVED**): every fixed global moment obstruction localizes

Let \(p>1\), \(q=2p\), \(s=q/(q-1)\), and

\[
 A_s=\int_{\mathbb T}|1+e(u)|^sdu.
\]

The shifted-grid transfer-operator proof gives, uniformly in \(\alpha\),

\[
 \|\mathcal K_\alpha\|_s
 \le A_s^{m/s}\exp(o(m)),\qquad A_s^{1/s}<\sqrt2.          \tag{4.6}
\]

For completeness: the periodic function \(|1+e(u)|^s\) has finite total
variation \(V_s\); the transfer operator of \(u\mapsto Qu\) has
\(\|L(\phi_s(\cdot+c))\|_\infty\le A_s+V_s/Q\); iteration gives
\((A_s+V_s/Q)^{m/s}=A_s^{m/s}\exp(O_s(m/Q))\), and strict
\(L^s\)-to-\(L^2\) monotonicity gives the last inequality.

Apply Hölder to (4.5).  It yields

\[
 \iint_{\mathcal B_m(\alpha_0)}|\widetilde P_f|^{2p}
 \ge c_{p,r}N^{2p}A_s^{-2pm/s}\exp(-o(m)).                 \tag{4.7}
\]

Since \(N=2^m\), division by \(N^p\) turns the right side into

\[
 c_{p,r}\left(\frac{\sqrt2}{A_s^{1/s}}\right)^{2pm}
 \exp(-o(m)),                                              \tag{4.8}
\]

which proves (0.6).

### Theorem 4.2 (**PROVED**): fixed-\(W\) joint HC mass is critical

Let \(\mathcal G_m\) be the high-probability event in Lemma 2.2, with
\(\varepsilon\) chosen as in Section 3.  Then
\(\mathcal G_m\subset\mathcal B_m(\alpha_0)\)
and \(|H_Q|\ge c'_rm^2\) on \(\mathcal G_m\).  Therefore

\[
\begin{aligned}
 \iint_{\mathcal B_m(\alpha_0)}
          \frac{|\mathcal K_{a_m/r}|^2}{|H_Q|^2}
 &\le \frac{N}{(c'_r)^2m^4}
   +\frac{N\mu_{a_m/r,m}(\mathcal G_m^c)}
          {(m^{3/2}/\log m)^2}\\
 &\ll_r\frac{N}{m^4}.                                      \tag{4.9}
\end{aligned}
\]

All constants here are uniform in the possibly \(m\)-dependent choice
\(a_m\), because Section 3 used the minimum over the finite set
\(1\le a<r\).

Weighted Cauchy--Schwarz in (4.5) gives

\[
 \left|\iint_{\mathcal B_m(\alpha_0)}
              \widetilde P_f\mathcal K_{a_m/r}\right|^2
 \le
 \left(\iint_{\mathcal B_m(\alpha_0)}|\widetilde P_f|^2|H_Q|^2\right)
 \left(\iint_{\mathcal B_m(\alpha_0)}
              \frac{|\mathcal K_{a_m/r}|^2}{|H_Q|^2}\right).
\]

There is no division by the complex number \(H_Q\) in this step: on the band
we factor the scalar integrand as
\(\widetilde P_f\mathcal K=(\widetilde P_f|H_Q|)
\cdot(\mathcal K/|H_Q|)\).  Thus the second positive factor is exactly
\(|\mathcal K|^2/|H_Q|^2\), as displayed.

Combining this with (4.5) and (4.9) proves (0.7).

## 5. Relation to the banked major-arc removal

The obstruction is simultaneously:

1. a genuine contribution inside the raw carry-free HC band, by (0.6)--(0.7);
2. a fixed rational mode \(a/r\), hence a major-arc mode once the slow major
   cutoff exceeds \(r\); and
3. an omitted-model mode because \(r\nmid W\).

These facts are compatible.  The fixed-\(W\) field \(\nu-\beta_W\) is not
centered modulo \(r\), so major-arc cancellation at that denominator is not
expected.  In the banked one-dimensional masked decomposition, precisely such
denominators form the singular-series tail controlled in aggregate by
\(\eta(W)\); this is a bookkeeping correspondence, not a claim that (0.7)
equals one tail summand.  Passing to a primorial-like \(W_\ell\) pushes every fixed omitted
prime out of the obstruction, but replaces it with larger omitted primes; the
associated constants in this manuscript may tend to zero and no uniform lower
bound is claimed.

Accordingly, a viable Route-C statement must do one of the following:

- subtract/project the already-accounted fixed-denominator major modes before
  taking a prime-transform moment;
- formulate the estimate only after the outer \(W_\ell\), \(\eta(W_\ell)\)
  bookkeeping; or
- prove a genuinely joint estimate whose allowed main term includes this
  omitted-modulus contribution.

A raw assertion that the HC band is \(o_W(m^4)\) for every fixed \(W\) is false.
