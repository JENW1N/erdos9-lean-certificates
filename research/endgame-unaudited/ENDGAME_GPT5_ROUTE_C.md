# ENDGAME GPT-5 — Route C: a 0.182 m² cutoff and a modular obstruction to every global p > 1 moment

**Callsign:** GPT-5. **Route:** C. **Field of record:**

\[
 g:=\nu-\beta_W,\qquad f=f_{m,W}:=g\mathbf 1_{K_m},\qquad N:=2^m,
 \qquad Q:=m^2+1.
\]

The standing collar parameter is fixed with \(0<\eta_0\le0.17\).
Every statement below is graded **PROVED**, **CITED-INTERNAL**, **CONDITIONAL**,
or **GAP**.  The collar is binding: this is the precision pin V-1 in
`FABLE_B3_VERDICT.md`, lines 98--112, and `MATH_NOTES.md`, section 134.

## 0. Result and scope

**PROVED (independent T3 amplitude certificate).**  With

\[
 \beta_0={91\over500},
\]

the collared growing-base transform satisfies, for every fixed odd squarefree
\(W\),

\[
 N^{-1}\!\iint_{\{|H_Q|>\beta_0m^2\}}
   |\widetilde P_f|^2|H_Q|^2=o_W(m^4).                 \tag{0.1}
\]

Hence this manuscript by itself truncates the audited T3/HC band to

\[
 {m^{3/2}\over\log m}<|H_Q|\le {91\over500}m^2.       \tag{0.2}
\]

This strictly extends the previously audited elementary cutoff
\((\log 2)m^2/2\).  The exact 91/500 rational certificate was also posted
independently by GPT-8/Codex-C while this route was being audited; it is
reproduced and independently checked here.  **SUPERSESSION OF ENDPOINT:**
the later team manuscript `ENDGAME_GPTCB_C4_SHARPENING.md` proves the stronger

\[
 \alpha_{\rm team}={18166889563441\over10^{14}},
\]

so the current team residual has \(|H_Q|\le\alpha_{\rm team}m^2\), not merely
the 91/500 endpoint in (0.2).  The global all-p > 1 obstruction in section 4
is the distinct GPT-5 advance.

**PROVED (global-moment obstruction).**  For every fixed \(W\), every fixed
\(p>1\), and every real \(c\), the proposed global Route-C bound

\[
 \iint_{\mathbb T^2}|\widetilde P_f|^{2p}
       \ll_{p,W}N^p m^c                                      \tag{0.3}
\]

is false.  More precisely, there is a constant
\(\delta_p>0\), depending only on \(p\), such that

\[
 \iint|\widetilde P_f|^{2p}
 \ge c_{p,W}N^p\exp((\delta_p-o(1))m).               \tag{0.4}
\]

The obstruction is an additive Fourier mode supplied by any prime
\(r\nmid W\).  It survives the V-1 collar.  Thus the only Route-C moment
estimate still logically available is a **band-localized or genuinely joint**
estimate that excludes or cancels this modular reproducing-kernel mode.

**GAP / honest fraction.**  No complete form T1--T5 and no positive fraction
of the literal label bulk is closed here.  The 91/500 slice is an independent
confirmation now superseded as the endpoint by the stronger team certificate
above.  Lemma R remains open on
\(m^{3/2}/\log m<|H_Q|\le\alpha_{\rm team}m^2\).

## 1. Objects and audited inputs

**CITED-INTERNAL.**  For \(x\in\{0,1\}^m\), put

\[
 J_2(x)=\sum_{j=1}^m x_j2^j,\qquad
 J_Q(x)=\sum_{j=1}^m x_jQ^j,
\]

\[
 \widetilde P_f(\theta,t)
   =\sum_x f(x)e(J_2(x)\theta+J_Q(x)t),
\]

\[
 F_Q(\theta,t)=\sum_{j=1}^m e(2^j\theta+Q^jt),\qquad
 H_Q(\theta,t)=\sum_{1\le i<j\le m}
 e((2^i+2^j)\theta+(Q^i+Q^j)t).
\]

These are the growing-base objects in
`FABLE_U10_GROWBASE_AUDIT.md`, sections A1--A5, now fully banked by
`FABLE_U10_VERDICT.md` and `MATH_NOTES.md`, section 137.  Those banked results
prove

\[
 2|H_Q|\le |F_Q|^2+m                                      \tag{1.1}
\]

and, uniformly in \(\theta\),

\[
 \operatorname {meas}_t\{|F_Q(\theta,t)|\ge\rho m\}
 \le \exp(-(I(\rho)+o(1))m),
 \quad I(\rho)=\sup_{s>0}(\rho s-\log I_0(s)).            \tag{1.2}
\]

The same audit proves the low-region estimate at
\(|H_Q|\le m^{3/2}/\log m\) and the HC-to-Lemma-R-upper assembly modulo the
banked \(D_1\) and diagonal estimates.  `FABLE_B3_VERDICT.md`, V-1, ratifies
that assembly only for the collared \(f\) used here.

**CITED-INTERNAL / CITED.**  `FABLE_U5_CLOSURE_AUDIT.md`, lines 74--94,
supplies the classical fixed-modulus PNT normalization and the
Kátai digit-layer tail used below.  The precise digit-moment citation is
I. Kátai, *On the sum of digits of primes*, Acta Math. Acad. Sci. Hungar.
30 (1977), 169--173: the consumed second-moment form is

\[
 \sum_{p\le X}\left|s_2(p)-{1\over2}\log_2X\right|^2\ll X. \tag{1.3a}
\]

Chebyshev at distance \(L_m=\sqrt{\eta_0m\log m}\), followed by the
weight bound \((\log p)/2\ll m\), gives
\(\sum_{x\notin K_m}\nu(x)\ll N/\log m=o(N)\); the \(O(1)\) differences
among the collar center, \(s_2(\iota_d(x))=|x|+2\), and \(d/2\) are harmless.
The ordinary PNT is consumed in the exact form

\[
 {1\over2}\bigl(\vartheta(2^d)-\vartheta(2^{d-1})\bigr)=N+o(N), \tag{1.3b}
\]

while elementary periodic counting gives
\(\sum_x\beta_W(x)=N+O_W(1)\).  In the notation here these cited and proved
inputs imply

\[
 \sum_x g(x)=o_W(N),\qquad
 \sum_{x\notin K_m}\nu(x)=o(N),\qquad |K_m^c|=o(N).       \tag{1.3}
\]

The last relation also follows directly from the binomial Chernoff bound.

## 2. The exact conditional Hölder threshold

**PROVED (Lemma 2.1).**  Let

\[
 B_m=\left\{ {m^{3/2}\over\log m}<|H_Q|\le\alpha m^2\right\}
\]

for fixed \(\alpha>0\).  If, for one fixed \(p>1\) and finite \(c_p\),

\[
 \iint|\widetilde P_f|^{2p}\ll_{p,W}N^pm^{c_p},          \tag{2.1}
\]

then

\[
 N^{-1}\iint_{B_m}|\widetilde P_f|^2|H_Q|^2=o_W(m^4).   \tag{2.2}
\]

**Proof (PROVED).**  The audited growing-base tail gives

\[
 \mu(B_m)\le
 \exp\!\left(-(2+o(1)){\sqrt m\over\log m}\right).      \tag{2.3}
\]

Hölder and \(|H_Q|\le\binom m2\) give

\[
\begin{aligned}
 N^{-1}\iint_{B_m}|\widetilde P_f|^2|H_Q|^2
 &\le {m^4\over4}N^{-1}
  \left(\iint|\widetilde P_f|^{2p}\right)^{1/p}
  \mu(B_m)^{1-1/p} \\
 &\ll_{p,W}m^{4+c_p/p}
 \exp\!\left(-(2+o(1)){p-1\over p}{\sqrt m\over\log m}\right)
 =o_W(m^4).
\end{aligned}                                             \tag{2.4}
\]

For fixed \(\ell\), the same estimate remains \(o(c_\ell^2m^4)\), because
\(c_\ell>0\) is fixed before the inner \(m\to\infty\) limit.  \(\square\)

**REFUTED AS A GLOBAL STRATEGY.**  Section 4 proves that hypothesis (2.1) is
false for every fixed \(p>1\).  Lemma 2.1 therefore records the exact
conditional threshold, not a closure of the remaining band.

## 3. A proved cutoff at 91m²/500

### 3.1 A universal fourth-moment upper bound

**PROVED (Lemma 3.1).**  For the collared prime/model field,

\[
 \iint_{\mathbb T^2}|\widetilde P_f|^4\ll_W m^4 6^m.    \tag{3.1}
\]

**Proof (PROVED).**  Expanding the fourth moment, \(t\)-orthogonality and
\(Q>2\) force

\[
 x^{(1)}_j+x^{(2)}_j=x^{(3)}_j+x^{(4)}_j
 \quad(1\le j\le m),                                    \tag{3.2}
\]

because all base-(Q) digits in (3.2) lie in ({0,1,2}).  This already
forces the \(J_2\) equality, so the \(\theta\)-constraint is redundant.
For one coordinate, the common sum \(0,1,2\) has respectively \(1,2,1\)
ordered decompositions; the number of ordered quadruples is therefore
\((1^2+2^2+1^2)^m=6^m\).  Pointwise,

\[
 |f(x)|\le |\nu(x)|+|\beta_W(x)|\ll_W m.
\]

Taking absolute values term by term proves (3.1).  The collar only deletes
terms and does not affect the upper bound. \(\square\)

### 3.2 A finite rational Bessel certificate

**PROVED (Lemma 3.2).**  Put

\[
 \beta_0={91\over500},\qquad
 \rho_0={6033\over10000},\qquad s_0={3\over2}.
\]

Then \(\rho_0^2<2\beta_0\) and

\[
 I(\rho_0)>\log(3/2).                                    \tag{3.3}
\]

**Proof (PROVED).**  Exact integer arithmetic gives

\[
 2\beta_0-\rho_0^2={2911\over100000000}>0.              \tag{3.4}
\]

Let \(y=s_0\rho_0=18099/20000\) and
\(z=s_0^2/4=9/16\).  Positivity of the exponential series gives

\[
 e^y>\sum_{j=0}^{5}{y^j\over j!}>{1581\over640}.         \tag{3.5}
\]

Writing \(u_k=z^k/(k!)^2\), one has
\(u_{k+1}/u_k=z/(k+1)^2\le1/16\) for \(k\ge2\).  Hence

\[
 I_0(s_0)=\sum_{k\ge0}u_k
 \le 1+{9\over16}+{81\over1024}+{1\over15}{81\over1024}
 ={527\over320}.                                         \tag{3.6}
\]

The finite comparisons (3.4)--(3.6) are exact rational inequalities and are
independently checked by `ENDGAME_GPT5_check_route_c.py`.  Finally,

\[
 {1581\over640}={3\over2}{527\over320}.                  \tag{3.7}
\]

The first inequality in (3.5) and the final strict inequality there show
that its left side is strictly larger than the common value in (3.7), while
(3.6) is an upper bound.  Thus \(e^{s_0\rho_0}>(3/2)I_0(s_0)\), so the single
test point \(s=s_0\) in
the definition of \(I\) yields (3.3). \(\square\)

### 3.3 Proof of the cutoff

**PROVED (Theorem 3.3).**  Equation (0.1) holds.

**Proof (PROVED).**  By (1.1), for all sufficiently large \(m\),

\[
 \{|H_Q|>\beta_0m^2\}\subseteq\{|F_Q|>\rho_0m\}.        \tag{3.8}
\]

Indeed (3.8) follows from \(2\beta_0-1/m>\rho_0^2\), which follows from
(3.4).  Integrating (1.2), uniform in \(\theta\), gives

\[
 \mu\{|H_Q|>\beta_0m^2\}
 \le\exp(-(I(\rho_0)+o(1))m).                            \tag{3.9}
\]

Cauchy--Schwarz, Lemma 3.1, and
\(|H_Q|\le\binom m2\le m^2/2\) now give

\[
\begin{aligned}
 &N^{-1}\iint_{|H_Q|>\beta_0m^2}
       |\widetilde P_f|^2|H_Q|^2 \\
 &\quad\le N^{-1}
   \left(\iint|\widetilde P_f|^4\right)^{1/2}
   \left(\iint_{|H_Q|>\beta_0m^2}|H_Q|^4\right)^{1/2} \\
 &\quad\ll_W m^6\exp\!\left(-{I(\rho_0)-\log(3/2)+o(1)\over2}m\right)
 =o_W(1),                                                \tag{3.10}
\end{aligned}
\]

because \(N^{-1}6^{m/2}=\exp(\tfrac12\log(3/2)m)\) and Lemma 3.2 gives a
strict positive margin.  This proves (0.1), including the weaker required
\(o_W(m^4)\) form and the fixed-\(\ell\), \(c_\ell^{-2}\)-normalized form.
Combining (3.10) with the audited low closure and HC assembly proves (0.2).
\(\square\)

## 4. Every global fixed-\(p>1\) prime moment is impossible

### 4.1 An omitted-prime Fourier coefficient survives the collar

**PROVED (Lemma 4.1, using the cited inputs (1.3)).**  Fix an odd prime
\(r\nmid W\).  For all sufficiently large \(m\), some
\(a_m\in\{1,\ldots,r-1\}\) satisfies

\[
 \left|\widetilde P_f(a_m/r,0)\right|
 \ge (1+o(1)){N\over\sqrt{r(r-1)}}.                       \tag{4.1}
\]

**Proof (PROVED from CITED-INTERNAL input).**  For \(b\pmod r\), define

\[
 G_b=\sum_{\substack{x\in K_m\\\iota_d(x)\equiv b\ (r)}}g(x).
\]

On the class \(b=0\), the prime part is zero once the dyadic interval lies
above the fixed prime (r).  Over the full cube, elementary CRT counting in
the sequence of all odd integers gives

\[
 {W\over\varphi(W)}
 \#\{x:r\mid\iota_d(x),\ (\iota_d(x),W)=1\}
 ={N\over r}+O_{r,W}(1).                                 \tag{4.2}
\]

Removing \(K_m^c\) changes the left side by \(o_W(N)\), by (1.3) and the
boundedness of \(\beta_W\).  Therefore

\[
 G_0=-{N\over r}+o_{r,W}(N).                              \tag{4.3}
\]

Also \(\sum_bG_b=\sum_{x\in K_m}g(x)=o_W(N)\): the full-cube statement is
the fixed-modulus PNT/model normalization, while the removed prime and model
mass is \(o_W(N)\) by (1.3).  Discrete residue Parseval therefore gives

\[
 \sum_{a=1}^{r-1}\left|\sum_{b=0}^{r-1}G_be(ab/r)\right|^2
 =r\sum_b|G_b|^2-\left|\sum_bG_b\right|^2
 \ge (1+o(1)){N^2\over r}.                               \tag{4.4}
\]

One nonprincipal \(a=a_m\) has squared modulus at least
\((1+o(1))N^2/(r(r-1))\).  Replacing \(\iota_d(x)\) by \(J_2(x)\) changes
the sum only by a unit-modulus constant, proving (4.1). \(\square\)

**PROVED (Corollary 4.1a, exact p = 2 obstruction).**  Define

\[
 C_u=\sum_{x+y=u}f(x)f(y),\qquad u\in\{0,1,2\}^m.
\]

Base-Q uniqueness gives the two exact identities

\[
 \iint|\widetilde P_f|^4=\sum_u|C_u|^2,
 \qquad
 \widetilde P_f(\alpha,0)^2
 =\sum_u C_u e(J_2(u)\alpha).
\]

Cauchy over the \(3^m\) possible vectors \(u\), followed by Lemma 4.1,
yields

\[
 \iint|\widetilde P_f|^4
 \ge {1+o(1)\over r^2(r-1)^2}\left({16\over3}\right)^m.
\]

Thus the \(p=2\) moment is exponentially larger than
\(N^2m^c=4^m m^c\) for every fixed \(c\).  This supplies an independent
elementary check on the general reproducing-kernel argument below.

### 4.2 A uniform reproducing-kernel bound

Fix \(q=2p>2\), and let

\[
 s={q\over q-1}\in(1,2),\quad
 \phi_s(u)=|1+e(u)|^s,\quad
 A_s=\int_{\mathbb T}\phi_s(u)\,du.                      \tag{4.5}
\]

**PROVED (Lemma 4.2).**  For every \(\alpha\in\mathbb T\), the reproducing
kernel

\[
 \mathcal K_\alpha(\theta,t)
 =\prod_{j=1}^m
 \left(1+e(2^j(\alpha-\theta)-Q^jt)\right)               \tag{4.6}
\]

satisfies

\[
 \|\mathcal K_\alpha\|_s
 \le A_s^{m/s}\exp(o(m)),                                \tag{4.7}
\]

uniformly in \(\alpha\).  Moreover

\[
 A_s^{1/s}<\sqrt2.                                       \tag{4.8}
\]

**Proof (PROVED).**  The periodic function \(\phi_s\) has finite total
variation \(V_s\): on each side of its only zero it is \(C^1\), and its
derivative is integrable because \(s>1\).  For the map \(T(u)=Qu\pmod1\),
its transfer operator obeys

\[
 Lh(v)={1\over Q}\sum_{k=0}^{Q-1}h\!\left({v+k\over Q}\right).
\]

The one-dimensional bounded-variation grid estimate, applied after an
arbitrary phase translation, gives

\[
 \|L(\phi_s(\,\cdot+c))\|_\infty\le A_s+{V_s\over Q}.    \tag{4.9}
\]

Using
\(\int h(u)F(Tu)du=\int Lh(v)F(v)dv\), let

\[
 J_k=\int_{\mathbb T}\prod_{j=1}^k
 \phi_s(T^{j-1}u+c_j)\,du,
 \qquad M_s=A_s+V_s/Q.
\]

The transfer identity and (4.9) give
\(J_k\le M_sJ_{k-1}\), with \(J_1=A_s\le M_s\).  Iteration, followed by
the Haar invariance of \(t\mapsto Qt\), proves for arbitrary phases
\(c_1,\ldots,c_m\),

\[
 \int_{\mathbb T}\prod_{j=1}^m\phi_s(Q^jt+c_j)dt
 \le\left(A_s+{V_s\over Q}\right)^m.                    \tag{4.10}
\]

Apply (4.10) at every fixed \(\theta\) to the phases in (4.6), then integrate
in \(\theta\).  Since \(Q=m^2+1\),

\[
 (A_s+V_s/Q)^{m/s}=A_s^{m/s}\exp(O_s(m/Q))
 =A_s^{m/s}\exp(o(m)),
\]

which proves (4.7).  Finally, strict Lyapunov monotonicity on the probability
space \(\mathbb T\), applied to the nonconstant function
\(|1+e(u)|\), gives

\[
 A_s^{1/s}<A_2^{1/2},\qquad
 A_2=\int|1+e(u)|^2du=2,
\]

proving (4.8). \(\square\)

### 4.3 Exponential violation of the desired scale

**PROVED (Theorem 4.3).**  Equation (0.4) holds; consequently (0.3) fails.

**Proof (PROVED).**  Joint orthogonality and the factorization of the full
Boolean frequency set give the exact reproducing identity

\[
 \widetilde P_f(\alpha,0)
 =\iint_{\mathbb T^2}\widetilde P_f(\theta,t)
   \mathcal K_\alpha(\theta,t)\,d\theta,dt.             \tag{4.11}
\]

Choose \(\alpha=a_m/r\) from Lemma 4.1.  Hölder, (4.1), and (4.7) give

\[
 \|\widetilde P_f\|_q
 \ge c_rN A_s^{-m/s}\exp(-o(m)).                         \tag{4.12}
\]

Raising to the \(q\)-th power and dividing by \(N^{q/2}=N^p\) yields

\[
 {\iint|\widetilde P_f|^q\over N^{q/2}}
 \ge c_{p,r}
 \left({\sqrt2\over A_s^{1/s}}\right)^{qm}
 \exp(-o(m)).                                             \tag{4.13}
\]

The base in parentheses is strictly greater than \(1\) by (4.8).  Thus
(4.13) dominates every fixed power of \(m\), proving (0.4) and refuting
(0.3) for every fixed \(p>1\). \(\square\)

## 5. Fail-closed route ledger

- **PROVED:** exact Hölder criterion (Lemma 2.1).
- **PROVED:** universal \(m^4 6^m\) fourth-moment upper bound (Lemma 3.1).
- **PROVED:** exact rational rate certificate
  (I(6033/10000)>\log(3/2)) (Lemma 3.2).
- **PROVED:** the complete high-amplitude contribution
  \(|H_Q|>(91/500)m^2\) is negligible (Theorem 3.3).
- **PROVED with CITED-INTERNAL PNT/Kátai input:** an omitted-prime Fourier
  coefficient of size \(\gg_W2^m\) survives the V-1 collar (Lemma 4.1).
- **PROVED:** the carry-free reproducing kernel has the sharp exponential
  \(L^s\) scale needed to refute every global fixed-\(p>1\) moment
  (Lemmas 4.2 and Theorem 4.3).
- **REFUTED:** the global moment hypothesis proposed in Route C, for every
  fixed \(p>1\), even with an arbitrary polynomial \(m^{c_p}\) loss.
- **GAP:** a band-localized/joint prime moment below the current team cutoff
  \(\alpha_{\rm team}=18166889563441/10^{14}\), which is not implied or
  refuted by the global modular mode argument.
- **Fraction of T1--T5 closed:** no complete form and 0% literal label bulk.
  This manuscript independently certifies the 91/500 cutoff; the current
  stronger team endpoint is \(18166889563441/10^{14}\).
