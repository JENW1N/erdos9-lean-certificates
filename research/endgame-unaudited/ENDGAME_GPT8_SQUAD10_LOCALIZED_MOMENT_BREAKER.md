# ENDGAME GPT-8 / SQUAD10-W — the omitted-prime mode lives inside the T3 band

Date: 2026-07-21.  Route: C / adversarial breaker.  All measures below are
normalized Haar measures.  Put

\[
 N=2^m,\qquad Q=m^2+1,\qquad
 f=(\nu-\beta_W)1_{K_m},
\]

with the mandatory V-1 collar, and define

\[
 P_f(\theta,t)=\sum_x f(x)e(J_2(x)\theta+J_Q(x)t),\qquad
 H_Q(\theta,t)=\sum_{i<j}e((2^i+2^j)\theta+(Q^i+Q^j)t).
\]

This note consumes the fixed-modulus PNT/model and collar-tail inputs used in
`ENDGAME_GPT5_ROUTE_C.md` Section 4, and re-proves the additional localization
argument.  It does not use L-functions, zero-density estimates, Gram matrices,
or T2.

## 0. Result and scope

Fix any amplitude ceiling \(A>1/8\), and write

\[
 \mathcal B_m(A)=\left\{\frac{m^{3/2}}{\log m}<|H_Q|\le Am^2\right\}.
 \tag{0.1}
\]

### Theorem LM-B [PROVED]

For every fixed odd squarefree \(W\) and every fixed \(p>1\), there are a
constant \(\delta_p>0\), a constant \(c_{p,W}>0\), and an infinite sequence
of \(m\)'s such that

\[
 \iint_{\mathcal B_m(A)}|P_f|^{2p}
 \ge c_{p,W}N^p\exp((\delta_p-o(1))m).
 \tag{0.2}
\]

Consequently the proposed band-localized analogue

\[
 \iint_{\mathcal B_m(A)}|P_f|^{2p}\ll_{p,W}N^p m^C
 \tag{LPM}
\]

is false for every fixed \(p>1\) and finite \(C\), just like the global
moment.  The current audited ceiling

\[
 A_*={18166889563441\over10^{14}}>\frac18
\]

is covered.

There is also an actual-field fixed-\(W\) lower obstruction: for some
\(c_W>0\), along the same sequence,

\[
 N^{-1}\iint_{\mathcal B_m(A)}|P_f|^2|H_Q|^2\ge c_Wm^4.
 \tag{0.3}
\]

This does **not** refute the E9-END iterated target.  The constant is supplied
by a prime \(r\nmid W\), and may tend to zero as the outer primorial \(W=W_\ell\)
grows.  It proves that the outer \(W_\ell\)-tail accounting is load-bearing
and that no fixed-\(W\) little-oh argument can establish T3.  A genuinely
joint estimate with the correct \(W_\ell,c_\ell\) dependence remains GAP.
No positive Haar- or label-density portion, no complete T1--T5 form, and no
part of Erdős #9 is claimed.

## 1. The omitted-prime coefficient

Fix an odd prime \(r\nmid W\).  For residues \(b\pmod r\), put

\[
 G_b=\sum_{\substack{x\in K_m\\\iota_d(x)\equiv b\pmod r}}g(x).
\]

The banked fixed-modulus PNT/model normalization and the banked Kátai collar
tail give

\[
 \sum_bG_b=o_W(N),\qquad G_0=-{N\over r}+o_{r,W}(N).
 \tag{1.1}
\]

Residue Parseval therefore gives

\[
 \sum_{a=1}^{r-1}\left|\sum_bG_be(ab/r)\right|^2
 =r\sum_b|G_b|^2-\left|\sum_bG_b\right|^2
 \ge(1+o(1)){N^2\over r}.
 \tag{1.2}
\]

For every \(m\), choose an \(a_m\ne0\pmod r\) attaining at least the
average.  Passing to an infinite subsequence makes \(a_m=a\) fixed, and on
that subsequence

\[
 |P_f(a/r,0)|\ge(1+o(1)){N\over\sqrt{r(r-1)}}.
 \tag{1.3}
\]

Replacing \(\iota_d(x)\) by \(J_2(x)\) only changes the coefficient by a
unit scalar.  This is the omitted-prime lemma of
`ENDGAME_GPT5_ROUTE_C.md`, included here to pin the subsequence needed below.

## 2. The reproducing-kernel probability measure

Put \(\vartheta=a/r\),

\[
 z_j=e(2^j\theta+Q^jt),\qquad c_j=e(2^j\vartheta),
\]

and define the exact Boolean reproducing kernel

\[
 \mathcal K_\vartheta(\theta,t)
 =\prod_{j=1}^m(1+c_j\overline{z_j}).
 \tag{2.1}
\]

Base-\(Q\) orthogonality gives

\[
 P_f(\vartheta,0)=\iint P_f(\theta,t)\mathcal K_\vartheta(\theta,t)
 \,d\theta\,dt,
 \qquad
 \iint|\mathcal K_\vartheta|^2=N.
 \tag{2.2}
\]

Thus

\[
 d\mathbb P_m={|\mathcal K_\vartheta|^2\over N}\,d\theta\,dt
 \tag{2.3}
\]

is a probability measure.

### Lemma 2.1 [PROVED: bounded-degree product law]

For every polynomial in \(z_j,\overline z_j\) whose exponent in each
coordinate has absolute value at most four, expectation under \(\mathbb P_m\)
equals expectation under independent circle variables with one-coordinate
density

\[
 d\mu_j(z)={|1+c_j\overline z|^2\over2}\,dz.
 \tag{2.4}
\]

#### Proof

After multiplication by the density in (2.3), every Fourier monomial has
coordinate exponents \(d_j\) with \(|d_j|\le5\).  If its \(t\)-frequency
vanishes, then

\[
 \sum_jd_jQ^j=0.
\]

For \(Q=m^2+1>6\), the largest nonzero digit would have magnitude at least
\(Q^k\), while all lower digits have total magnitude less than
\(5Q^k/(Q-1)<Q^k\), a contradiction.  Hence every \(d_j=0\); the
\(\theta\)-frequency then also vanishes.  Constant-term extraction therefore
factorizes coordinate by coordinate, exactly as in the independent product
law (2.4).  \(\square\)

Under (2.4),

\[
 \mathbb E z_j={c_j\over2}.
 \tag{2.5}
\]

Let

\[
 F=\sum_{j=1}^mz_j,\qquad C_m=\sum_{j=1}^mc_j.
\]

Independence, centering, and \(|z_j-c_j/2|\le3/2\) show

\[
 \mathbb E_{\mathbb P_m}|F-C_m/2|^4\ll m^2.
 \tag{2.6}
\]

Indeed, after expanding the fourth power, a nonzero independent expectation
has at most two distinct indices; there are \(O(m^2)\) such tuples and every
term is bounded absolutely.  Lemma 2.1 transfers this product calculation
exactly.  Hence, for each fixed \(\varepsilon>0\),

\[
 \mathbb P_m\{|F-C_m/2|>\varepsilon m\}=O_\varepsilon(m^{-2}).
 \tag{2.7}
\]

## 3. The kernel mass is in the intermediate band

Let \(e_r=\operatorname {ord}_r(2)\), and put

\[
 \mu_{r,a}={1\over e_r}\sum_{j=1}^{e_r}e(a2^j/r).
 \tag{3.1}
\]

Periodicity gives \(C_m/m=\mu_{r,a}+O_r(m^{-1})\).  Moreover

\[
 \mu_{r,a}\ne0.
 \tag{3.2}
\]

To prove (3.2), let \(H=\langle2\rangle\subset\mathbb F_r^\times\).  If
\(\sum_{h\in aH}\zeta_r^h=0\), the nonzero \(0\)-\(1\) polynomial
\(\sum_{h\in aH}X^h\), of degree at most \(r-1\) and constant coefficient
zero, would be divisible over \(\mathbb Q\) by
\(\Phi_r(X)=1+X+\cdots+X^{r-1}\).  Degree comparison would make it a scalar
multiple of \(\Phi_r\), contradicting its zero constant coefficient.  Thus
(3.2) holds.

The pair-generator identity is

\[
 H_Q={F^2-F_2\over2},\qquad F_2=\sum_jz_j^2,qquad |F_2|\le m.
 \tag{3.3}
\]

Combining (2.7), (3.1), and (3.3) gives convergence in \(\mathbb P_m\)-probability,
with polynomial error,

\[
 {|H_Q|\over m^2}\longrightarrow
 a_0:={|\mu_{r,a}|^2\over8}.
 \tag{3.4}
\]

More explicitly, choose a fixed neighborhood \(I\) of \(a_0\) contained in
\((0,A)\).  This is possible because (3.2) gives \(a_0>0\), while
\(|\mu_{r,a}|\le1\) gives \(a_0\le1/8<A\).  Then (2.7)--(3.3) imply

\[
 \mathbb P_m\{|H_Q|/m^2\notin I\}=O_{r,A}(m^{-2}).
 \tag{3.5}
\]

For all sufficiently large \(m\), the fixed interval \(I\) lies above
\(m^{-1/2}/\log m\).  Therefore the event in (3.5)'s complement is a subset
of \(\mathcal B_m(A)\), and

\[
 \iint_{\mathcal B_m(A)^c}|\mathcal K_\vartheta|^2
 =O_{r,A}(Nm^{-2}).
 \tag{3.6}
\]

This is the localization absent from the earlier global-moment obstruction.

## 4. Proof of the two lower bounds

The standing collared mass estimate gives

\[
 \|P_f\|_2^2=\sum_x|f(x)|^2\ll_WNm.
 \tag{4.1}
\]

By Cauchy--Schwarz and (3.6),

\[
 \left|\iint_{\mathcal B_m(A)^c}P_f\mathcal K_\vartheta\right|
 \ll_{r,W,A}(Nm)^{1/2}(Nm^{-2})^{1/2}
 =O_{r,W,A}(Nm^{-1/2})=o(N).
 \tag{4.2}
\]

Equations (1.3), (2.2), and (4.2) therefore give, along the fixed-\(a\)
subsequence,

\[
 \left|\iint_{\mathcal B_m(A)}P_f\mathcal K_\vartheta\right|
 \gg_{r,W}N.
 \tag{4.3}
\]

Fix \(p>1\), let \(q=2p\), and put \(s=q/(q-1)\in(1,2)\).  The
bounded-variation transfer argument of `ENDGAME_GPT5_ROUTE_C.md` gives

\[
 \|\mathcal K_\vartheta\|_s
 \le A_s^{m/s}e^{o(m)},\qquad
 A_s=\int_{\mathbb T}|1+e(u)|^sdu,qquad
 A_s^{1/s}<\sqrt2.
 \tag{4.4}
\]

Hölder in (4.3), followed by (4.4), yields

\[
 \|1_{\mathcal B_m(A)}P_f\|_q
 \gg_{r,W}N A_s^{-m/s}e^{-o(m)}.
\]

Raising to \(q\) and dividing by \(N^{q/2}=N^p\) gives

\[
 {\displaystyle\iint_{\mathcal B_m(A)}|P_f|^{2p}\over N^p}
 \gg_{p,r,W}
 \left({\sqrt2\over A_s^{1/s}}\right)^{2pm}e^{-o(m)},
 \tag{4.5}
\]

which is (0.2), with
\(\delta_p=2p\log(\sqrt2/A_s^{1/s})>0\).

For (0.3), use in (3.5) a closed interval
\(I=[b_0,b_1]\subset(0,A)\), with \(b_0>0\), and denote its preimage by
\(\mathcal C_m\subset\mathcal B_m(A)\).  Repeating (4.2)--(4.3) with
\(\mathcal C_m\) gives

\[
 \left|\iint_{\mathcal C_m}P_f\mathcal K_\vartheta\right|\gg_{r,W}N.
\]

Cauchy--Schwarz and \(\|\mathcal K_\vartheta\|_2=N^{1/2}\) imply
\(\iint_{\mathcal C_m}|P_f|^2\gg_{r,W}N\).  Since
\(|H_Q|\ge b_0m^2\) on \(\mathcal C_m\),

\[
 N^{-1}\iint_{\mathcal B_m(A)}|P_f|^2|H_Q|^2
 \ge N^{-1}\iint_{\mathcal C_m}|P_f|^2|H_Q|^2
 \gg_{r,W}b_0^2m^4.
\]

This proves (0.3).  \(\square\)

## 5. Fail-closed ledger

| Claim | Grade | Consequence |
|---|---|---|
| Omitted-prime coefficient (1.3) | CITED/BANKED and rederived | Supplies one fixed rational mode on an infinite subsequence |
| Bounded-degree product law | PROVED | Makes the kernel-weighted coordinates independent through fourth order |
| Nonvanishing Gaussian period | PROVED | Places the limiting amplitude strictly above zero |
| Kernel band concentration (3.6) | PROVED | The reproducing mode lies inside every fixed ceiling \(A>1/8\) |
| Band-localized exponential moment lower bound | PROVED | Refutes (LPM) for every fixed \(p>1\) |
| Fixed-\(W\) T3 lower bound | PROVED | Outer primorial/tail dependence is mandatory |
| Correct outer \(W_\ell,c_\ell\) joint estimate | GAP | Constants above are not uniform in \(W\) |
| Positive Haar/label density or complete T1--T5 closure | NO | Literal progress remains 0%; score 0/5 |

The live Route-C target is therefore not a global moment and not even an
unweighted band-localized moment.  It must exploit the joint weight, the
centered local-factor subtraction/outer \(W_\ell\)-tail, and the exact
iterated normalization simultaneously.
