# ENDGAME CODEX — omitted-prime modes concentrate inside the intermediate band

**Route:** C, genuinely joint reproducing-kernel / \(H_Q\) analysis.  
**Status:** all displayed conclusions below are **PROVED**, apart from the
explicitly marked **CITED-INTERNAL** fixed-modulus prime facts, standing
\(L^2\) normalization, and transfer-operator \(L^s\) kernel estimate.  No
numerical search or computation is used.
All torus Haar measures are probability-normalized.

## 0. Result and fail-closed scope

Fix an odd squarefree \(W\).  Put

\[
 N=2^m,\qquad Q=m^2+1,\qquad
 f=(\nu-\beta_W)\mathbf 1_{K_m},
\]

with the campaign's one-based free-bit convention

\[
 J_2(x)=\sum_{j=1}^m x_j2^j,
 \qquad
 J_Q(x)=\sum_{j=1}^m x_jQ^j.
\]

\[
 P(\theta,t)=\sum_{x\in\{0,1\}^m}
 f(x)e(J_2(x)\theta+J_Q(x)t),
\]

and

\[
 H(\theta,t)=\sum_{1\le i<j\le m}
 e((2^i+2^j)\theta+(Q^i+Q^j)t).
\]

For any fixed \(A>1/8\), define

\[
 \mathcal B_m(A)=
 \left\{\frac{m^{3/2}}{\log m}<|H(\theta,t)|\le Am^2\right\}.
 \tag{0.1}
\]

### Theorem A — fixed-\(W\) critical band mass

There is a constant \(\kappa_W>0\) such that, for all sufficiently large
\(m\),

\[
 \boxed{
 N^{-1}\iint_{\mathcal B_m(A)}|P|^2|H|^2
 \ge \kappa_Wm^4.}
 \tag{0.2}
\]

In particular this applies to the currently sharpest audited endpoint
\(A=18166889563441/10^{14}\), since

\[
 \frac{18166889563441}{10^{14}}-\frac18
 =\frac{5666889563441}{10^{14}}>0.
 \tag{0.3}
\]

Thus a per-fixed-\(W\) assertion that the intermediate-band mass is
\(o_W(m^4)\) is false for the actual V-1-collared field.

### Theorem B — the localized fixed-\(p\) moment is also false

For every fixed \(p>1\), there is \(\delta_p>0\) such that

\[
 \boxed{
 \iint_{\mathcal B_m(A)}|P|^{2p}
 \ge c_{p,W}N^p\exp((\delta_p-o(1))m).}
 \tag{0.4}
\]

Consequently the proposed band-localized estimate

\[
 \iint_{\mathcal B_m(A)}|P|^{2p}
 \ll_{p,W}N^p m^C
 \tag{0.5}
\]

is false for every fixed \(p>1\) and every fixed \(C\).

**Scope guard.**  Theorem A does **not** refute the iterated
\(W_\ell\)-exhaustion form of T3.  Its constant \(\kappa_W\) comes from one
prime \(r\nmid W\) and is not uniform as \(W\) exhausts the odd primes.  It
proves that any successful T3 argument must quantitatively remove or charge
the omitted-prime modes in the outer \(W_\ell\)-limit; it cannot prove an
inner \(o_W(m^4)\) estimate for the unprojected field.  No complete T1--T5
form, Lemma R, or density-zero theorem is claimed here.

## 1. An omitted prime gives a large rational Fourier value

Choose one odd prime \(r\nmid W\).  For \(b\pmod r\), put

\[
 G_b=\sum_{\substack{x\in K_m\\ \iota_d(x)\equiv b\pmod r}}f(x).
 \tag{1.1}
\]

The following two fixed-modulus statements are **CITED-INTERNAL** from
`ENDGAME_GPT5_ROUTE_C.md`, Section 1, equations (1.3a)--(1.3b) and (1.3),
together with Section 4.1, Lemma 4.1, equations (4.2)--(4.4):

\[
 \sum_{b\bmod r}G_b=o_W(N),\qquad
 G_0=-\frac Nr+o_{r,W}(N).
 \tag{1.2}
\]

Residue Parseval gives

\[
 \sum_{a=1}^{r-1}\left|\sum_{b\bmod r}G_be(ab/r)\right|^2
 =r\sum_b|G_b|^2-\left|\sum_bG_b\right|^2
 \ge (1+o(1))\frac{N^2}{r}.
 \tag{1.3}
\]

Hence, for every sufficiently large \(m\), some
\(a=a_m\in\{1,\ldots,r-1\}\) obeys

\[
 |P(a/r,0)|\ge \frac{N}{2\sqrt{r(r-1)}}.
 \tag{1.4}
\]

The harmless constant term in the campaign's map \(\iota_d\) changes this
Fourier value only by a unit complex factor.

## 2. Every nonzero rational numerator has a nonzero digit mean

Let \(d=\operatorname {ord}_r(2)\), let
\(\mathcal H=\langle2\rangle\subset\mathbb F_r^*\), and define the Gauss
period mean

\[
 \mu_a=\frac1d\sum_{h\in\mathcal H}e(ah/r),
 \qquad 1\le a<r.
 \tag{2.1}
\]

### Lemma 2.1 — no Gauss-period mean vanishes

For every \(a\ne0\pmod r\), \(\mu_a\ne0\).

**Proof.**  Put \(\eta_a=d\mu_a\) and \(\zeta=e(1/r)\).  If
\(\eta_a=0\), then each cyclotomic automorphism
\(\sigma_c(\zeta)=\zeta^c\), \(c\in\mathbb F_r^*\), gives
\(\eta_{ac}=0\).  Thus \(\eta_b=0\) for every \(b\ne0\).  But

\[
 \sum_{b=1}^{r-1}\eta_b
 =\sum_{h\in\mathcal H}\sum_{b=1}^{r-1}e(bh/r)
 =-d,
\]

a contradiction.  \(\square\)

Since \(2^j\pmod r\) is periodic with period \(d\), uniformly over the
finite set \(1\le a<r\),

\[
 S_{a,m}:=\sum_{j=1}^{m}e(2^ja/r)
 =m\mu_a+O_r(1).
 \tag{2.2}
\]

Writing

\[
 H_a:=H(a/r,0)
 =\frac12\left(S_{a,m}^2-
 \sum_{j=1}^{m}e(2^{j+1}a/r)\right),
\]

we obtain

\[
 H_a=\frac12\mu_a^2m^2+O_r(m).
 \tag{2.3}
\]

Define

\[
 h_a:=\frac{|\mu_a|^2}{8},\qquad
 h_*:=\min_{1\le a<r}h_a.
 \tag{2.4}
\]

Lemma 2.1 and finiteness give \(h_*>0\), while trivially
\(h_a\le1/8\).

There is also a completely explicit, though deliberately crude, lower
bound.  Let \(k=(r-1)/d\).  The Gauss period \(\eta_a=d\mu_a\) is a
nonzero algebraic integer of degree at most \(k\); all of its conjugates
are Gauss periods and have modulus at most \(d\).  Its nonzero integral
norm therefore has modulus at least one, whence

\[
 |\eta_a|\ge d^{-(k-1)},\qquad
 |\mu_a|\ge d^{-k},\qquad
 h_*\ge\frac1{8d^{2k}}.
 \tag{2.5}
\]

Indeed, every embedding of \(\mathbb Q(\eta_a)\) extends to the cyclotomic
field and sends \(\eta_a\) to some \(\eta_{ac}\); multiplying these
conjugates proves (2.5).

## 3. Exact productization under the reproducing-kernel square

For \(\alpha\in\mathbb T\), set

\[
 K_\alpha(\theta,t)=
 \prod_{j=1}^{m}
 \left(1+e(2^j(\alpha-\theta)-Q^jt)\right).
 \tag{3.1}
\]

Expansion and joint orthogonality give the exact reproducing identity

\[
 P(\alpha,0)=\iint P(\theta,t)K_\alpha(\theta,t)\,d\theta\,dt.
 \tag{3.2}
\]

Put

\[
 u_j=2^j(\alpha-\theta)-Q^jt,qquad
 Z_j=e(-u_j),\qquad a_j=e(2^j\alpha).
 \tag{3.3}
\]

Then the phase occurring in \(H\) is

\[
 e(2^j\theta+Q^jt)=a_jZ_j.
 \tag{3.4}
\]

Let \(\mathbb E_\nu\) denote expectation for one variable \(Z=e(-u)\)
under the probability measure

\[
 d\nu(u)=\frac{|1+e(u)|^2}{2}\,du.
 \tag{3.5}
\]

Direct integration gives

\[
 \mathbb E_\nu Z=\frac12.
 \tag{3.6}
\]

### Lemma 3.1 — exact low-degree product law

Let \(R(Z_1,\ldots,Z_m)\) be a Laurent polynomial whose exponent in
each coordinate lies in \([-2,2]\).  For all sufficiently large \(m\),

\[
 \frac1N\iint |K_\alpha|^2R(Z_1,\ldots,Z_m)
 =\mathbb E_{\nu^{\otimes m}}R(Z_1,\ldots,Z_m).
 \tag{3.7}
\]

In particular \(\iint|K_\alpha|^2=N\).

**Proof.**  We have

\[
 |1+e(u_j)|^2=2+Z_j+Z_j^{-1}.
\]

After multiplying a monomial of \(R\) by the kernel square, its
\(j\)-th Laurent exponent lies in \([-3,3]\).  The \(t\)-integral can
survive only if

\[
 \sum_{j=1}^{m}c_jQ^j=0,
 \qquad |c_j|\le3.
 \tag{3.8}
\]

If \(k\) is the largest index with \(c_k\ne0\), then

\[
 Q^k\le3\sum_{j<k}Q^j
 =3\frac{Q^k-Q}{Q-1}
 <3\frac{Q^k}{Q-1},
\]

which is impossible once \(Q-1>3\).  Hence every \(c_j=0\).  The
\(\theta\)-frequency then also vanishes coordinatewise.  Thus the integral
selects exactly the product of the one-coordinate constant terms, proving
(3.7).  The assertion for \(R=1\) follows.  \(\square\)

## 4. The kernel square concentrates \(H\) in the intermediate band

Under the product law in Lemma 3.1, write

\[
 W_j=a_jZ_j,
 \qquad
 \mathcal H(W)=\sum_{1\le i<j\le m}W_iW_j.
\]

Equations (3.6) and independence give

\[
 M_{\alpha,m}:=\mathbb E\mathcal H(W)
 =\frac14\sum_{1\le i<j\le m}a_ia_j
 =\frac14H(\alpha,0).
 \tag{4.1}
\]

For \(\alpha=a/r\), (2.3) yields

\[
 M_{a/r,m}=\frac18\mu_a^2m^2+O_r(m),
 \qquad
 \frac{|M_{a/r,m}|}{m^2}\longrightarrow h_a.
 \tag{4.2}
\]

### Lemma 4.1 — fourth centered moment

Uniformly in the unimodular coefficients \(a_j\),

\[
 \mathbb E_{\nu^{\otimes m}}
 |\mathcal H(W)-\mathbb E\mathcal H(W)|^4
 \ll m^6.
 \tag{4.3}
\]

**Proof.**  Set

\[
 b_j=\frac{a_j}{2},\qquad X_j=a_j(Z_j-1/2).
\]

Then the \(X_j\) are independent, centered, and \(|X_j|\le3/2\).  An exact
expansion gives

\[
 \mathcal H(W)-\mathbb E\mathcal H(W)
 =L+R,
\]

\[
 L=\sum_jc_jX_j,qquad
 c_j=\sum_{i\ne j}b_i,qquad
 R=\sum_{1\le i<j\le m}X_iX_j.
 \tag{4.4}
\]

Here \(|c_j|\le m/2\), so
\(\sum_j|c_j|^2\le m^3/4\).  Expanding
\(\mathbb E|L|^4\), independence and centering kill every term containing
an index only once.  The remaining one-index and paired-index patterns give

\[
 \mathbb E|L|^4\ll
 \left(\sum_j|c_j|^2\right)^2\ll m^6.
 \tag{4.5}
\]

Also

\[
 R=\frac12\left(\left(\sum_jX_j\right)^2-
 \sum_jX_j^2\right).
\]

In the expansion of
\(\mathbb E|\sum_jX_j|^8\), a surviving term has no singleton index and
therefore involves at most four distinct indices.  Boundedness gives
\(\mathbb E|\sum_jX_j|^8\ll m^4\).  The deterministic bound
\(|\sum_jX_j^2|\ll m\) then gives \(\mathbb E|R|^4\ll m^4\).
Finally \(|L+R|^4\le8(|L|^4+|R|^4)\), proving (4.3).  \(\square\)

The Laurent degree of
\(|H-M_{\alpha,m}|^4\) is at most two in each coordinate.  Lemma 3.1 and
Lemma 4.1 therefore give the exact two-torus bound

\[
 \frac1N\iint |K_\alpha|^2
 |H-M_{\alpha,m}|^4\ll m^6.
 \tag{4.6}
\]

Fix \(A>1/8\), and put

\[
 \Delta=\min\left(\frac{h_*}{8},\frac{A-1/8}{4}\right)>0.
 \tag{4.7}
\]

For the numerator \(a=a_m\) furnished by (1.4), define

\[
 \mathcal C_m=
 \{|H-M_{a/r,m}|\le\Delta m^2\}.
 \tag{4.8}
\]

By (4.2), uniformly over the finite set of possible numerators, for all
sufficiently large \(m\),

\[
 \frac{3h_*}{4}m^2\le |H|<Am^2
 \quad\hbox{on }\mathcal C_m.
 \tag{4.9}
\]

The lower bound in (4.9) exceeds \(m^{3/2}/\log m\), so

\[
 \mathcal C_m\subset\mathcal B_m(A).
 \tag{4.10}
\]

Markov's inequality and (4.6) show that the squared-kernel leakage is

\[
 \frac1N\iint_{\mathcal C_m^c}|K_{a/r}|^2
 \ll_{r,A}m^{-2}.
 \tag{4.11}
\]

This is the required genuinely joint localization.  It uses the fourth
centered \(H\)-moment, rather than an unconditioned Haar tail.

## 5. Reproduction inside the band and proof of Theorem A

The standing collared \(L^2\) estimate

\[
 \iint|P|^2=\sum_x|f(x)|^2\ll_WNm
 \tag{5.1}
\]

is **CITED-INTERNAL** from the audited setup.  By Cauchy--Schwarz, (4.11),
and (5.1),

\[
 \left|\iint_{\mathcal C_m^c}PK_{a/r}\right|
 \ll_{r,W,A}N m^{-1/2}=o_{r,W,A}(N).
 \tag{5.2}
\]

Combining the reproducing identity (3.2), the large value (1.4), and
(5.2), for all sufficiently large \(m\),

\[
 \left|\iint_{\mathcal C_m}PK_{a/r}\right|
 \ge\frac{N}{4\sqrt{r(r-1)}}.
 \tag{5.3}
\]

Since \(\iint_{\mathcal C_m}|K_{a/r}|^2\le N\), another application of
Cauchy--Schwarz gives

\[
 \iint_{\mathcal C_m}|P|^2
 \ge\frac{N}{16r(r-1)}.
 \tag{5.4}
\]

Using (4.9), (4.10), and (5.4),

\[
\begin{aligned}
 N^{-1}\iint_{\mathcal B_m(A)}|P|^2|H|^2
 &\ge N^{-1}\iint_{\mathcal C_m}|P|^2|H|^2\\
 &\ge \frac{9h_*^2}{256r(r-1)}m^4.
\end{aligned}
 \tag{5.5}
\]

This proves Theorem A, with the explicit admissible choice

\[
 \kappa_W=\frac{9h_*^2}{256r(r-1)},
 \qquad r\nmid W.
 \tag{5.6}
\]

Using (2.5), one may take the fully explicit lower bound

\[
 \kappa_W\ge
 \frac{9}{16384\,r(r-1)d^{4k}},
 \qquad d=\operatorname {ord}_r(2),\quad k=\frac{r-1}{d}.
 \tag{5.7}
\]

## 6. Proof of Theorem B

Let \(q=2p>2\) and \(s=q/(q-1)\in(1,2)\).  Equation (5.3), Holder's
inequality on \(\mathcal C_m\), and \(\mathcal C_m\subset\mathcal B_m(A)\)
give

\[
 \frac{N}{4\sqrt{r(r-1)}}
 \le
 \left(\iint_{\mathcal B_m(A)}|P|^q\right)^{1/q}
 \|K_{a/r}\|_s.
 \tag{6.1}
\]

The transfer-operator kernel estimate is **CITED-INTERNAL** from
`ENDGAME_GPT5_ROUTE_C.md`, Section 4.2, Lemma 4.2, equations
(4.5)--(4.10):

\[
 \|K_\alpha\|_s
 \le A_s^{m/s}\exp(o(m)),
 \qquad
 A_s=\int_{\mathbb T}|1+e(u)|^sdu.
 \tag{6.2}
\]

Strict Lyapunov monotonicity for the nonconstant function
\(|1+e(u)|\) gives

\[
 A_s^{1/s}<A_2^{1/2}=\sqrt2.
 \tag{6.3}
\]

Raising (6.1) to the \(q\)-th power, applying (6.2), and using \(N=2^m\)
gives

\[
 \frac{\iint_{\mathcal B_m(A)}|P|^q}{N^{q/2}}
 \ge c_{p,r}
 \left(\frac{\sqrt2}{A_s^{1/s}}\right)^{qm}
 \exp(-o(m)).
 \tag{6.4}
\]

Thus (0.4) holds with

\[
 \delta_p=q\log\left(\frac{\sqrt2}{A_s^{1/s}}\right)>0.
 \tag{6.5}
\]

## 7. Consequence for the live Route-C doorway

The global omitted-prime obstruction does not disappear after conditioning
on the intermediate \(H_Q\)-band.  It becomes more rigid:

1. Under its exact squared reproducing kernel, \(H_Q/m^2\) concentrates at
   \(|\mu_a|^2/8\in(0,1/8]\), strictly inside every band with upper endpoint
   \(A>1/8\).
2. The localized fixed-\(p\) moment has the same exponential excess as the
   global moment.
3. Even the actual joint \(N^{-1}\int|P|^2|H|^2\) mass is
   \(\Omega_W(m^4)\) on a narrow constant-amplitude slice.

Therefore neither exponential tilting nor band localization alone can close
T3 at fixed \(W\).  A viable proof must first remove these rational modes
(for example by absorbing their primes into the outer modulus) and must
quantify the remaining tail relative to \(c_\ell^2\).  The present argument
does not supply that outer-uniform quantitative estimate.

There is nevertheless an exact necessary outer-budget consequence.  For a
sequence \((W_\ell,c_\ell)\), choose any prime \(r_\ell\nmid W_\ell\), and
write

\[
 d_\ell=\operatorname {ord}_{r_\ell}(2),\qquad
 k_\ell=\frac{r_\ell-1}{d_\ell}.
\]

Equations (0.2) and (5.7) imply

\[
 \liminf_{m\to\infty}
 \frac{N^{-1}\iint_{\mathcal B_m(A)}|P|^2|H|^2}
      {c_\ell^2m^4}
 \ge
 \frac{9}{16384\,c_\ell^2r_\ell(r_\ell-1)
 d_\ell^{4k_\ell}}.
 \tag{7.1}
\]

Hence a necessary condition for the actual iterated-limit T3 statement is

\[
 \frac{1}{c_\ell^2r_\ell(r_\ell-1)d_\ell^{4k_\ell}}
 \longrightarrow0
 \tag{7.2}
\]

for every chosen omitted-prime sequence.  Taking \(r_\ell\) to be the
least prime not dividing \(W_\ell\) gives a canonical omitted-mode budget.
This lower bound is crude and is not claimed to match the audited
\(\eta(W_\ell)\) upper-tail currency.

The product-law and leakage proof is uniform for any **fixed finite** set of
omitted primes and their nonzero numerators (take the minima of the finitely
many \(h_*\)'s and margins).  Thus all those reproducing modes localize in
the band simultaneously at the level of individual witnesses.  Their
critical lower bounds cannot simply be added, because the corresponding
physical slices may overlap; no additive finite-prime charging theorem is
claimed.

## 8. Ledger

- **PROVED:** Theorem A, Theorem B, nonvanishing of every relevant Gauss
  period, exact low-degree productization, the \(O(m^6)\) centered fourth
  moment, \(O(m^{-2})\) kernel leakage, and critical band-mass lower bound.
- **CITED-INTERNAL:** fixed-modulus PNT/model centering with the V-1 collar,
  \(\sum|f|^2\ll_WNm\), and the \(L^s\) transfer-operator bound for the
  Boolean reproducing kernel.
- **REFUTED:** every per-fixed-\(W\) polynomial band-localized
  \(2p\)-moment bound, and every per-fixed-\(W\) claim that the unprojected
  intermediate-band mass is \(o_W(m^4)\).
- **GAP:** a \(W_\ell\)-uniform removal/charging estimate strong relative to
  \(c_\ell^2\) beyond the necessary budget (7.2); T3 in its actual
  iterated-limit form; Lemma R; Erdős #9.
