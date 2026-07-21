# ENDGAME CODEX — coherent Walsh-row / shift-kernel ridges

**Route:** A, native \(s=2\) shell averaging.  
**Status:** every displayed assertion below is **PROVED**, except where explicitly
marked **GAP**.  No numerical search or computation is used.

## 0. Verdict

Let \(1\le j<t\le m\), \(q=2^{t+1}\), and let
\(\chi_{j,t}(n)=(-1)^{\operatorname{bit}_j(n)+\operatorname{bit}_t(n)}\).
Write its additive Fourier expansion modulo \(q\) as
\[
 \chi_{j,t}(n)=\sum_{a\bmod q\atop a\ {\operatorname{odd}}}
     \gamma_{j,t}(a)e(an/q).
\]
The following obstruction is exact.

1. The rows \(\gamma_{j,t}\), with \(j<t\) and \(t\) fixed, are orthonormal in
   the odd-numerator space.  Nevertheless they are very far from flat.  If
   \(d=t-j\) and
   \[
      a_{j,t}=2^d-1,
   \]
   then
   \[
      |\gamma_{j,t}(a_{j,t})|>\frac15.                 \tag{V1}
   \]
   The numerators \(a_{j,t}\) are distinct as \(j\) varies.  Thus a set of only
   \(t-1\) odd numerators carries at least \((t-1)/25\) of the total leverage of
   the \(t-1\) native rows.

2. Let \(\Gamma_{j,t}\) be the exact native label kernel, with all four label
   endpoints in the audited density-one box.  For every fixed
   \(0<\varepsilon<1/16\), uniformly for
   \[
      \varepsilon m\le t\le m/16,\qquad j\le t-2,
   \]
   and all sufficiently large \(m\), the *same* coherent numerator satisfies
   \[
      \left|\Gamma_{j,t}\!\left(\frac{a_{j,t}}{2^{t+1}}\right)\right|
          \ge \frac{m^2}{16}.                            \tag{V2}
   \]
   Moreover, with \(Y=2^{m+1}\), this persists on a natural-scale interval:
   \[
      \left|\Gamma_{j,t}\!\left(
          \frac{a_{j,t}}{2^{t+1}}+\beta\right)\right|
          \ge \frac{m^2}{32}
      \quad\left(|\beta|\le\frac1{768Y}\right).        \tag{V3}
   \]

3. Consequently the row-spectral odd-numerator mean square has no power of
   \(m\) to give:
   \[
   \sum_{a\bmod q\atop a\ {\operatorname{odd}}}
      |\gamma_{j,t}(a)|^2
      \left|\Gamma_{j,t}(a/q)\right|^2
      >\frac{m^4}{6400}.                                  \tag{V4}
   \]
   Even simultaneously smoothing in \(\beta\) at scale \(Y^{-1}\) leaves
   \[
   Y\sum_{a\bmod q\atop a\ {\operatorname{odd}}}|\gamma_{j,t}(a)|^2
      \int_{-1/(768Y)}^{1/(768Y)}
        \left|\Gamma_{j,t}(a/q+\beta)\right|^2d\beta
      \ge \frac{m^4}{25\cdot384\cdot1024}.              \tag{V5}
   \]

4. The supports in the displayed range form the asymptotic fraction
   \[
       \frac1{256}-\varepsilon^2+o(1)                    \tag{V6}
   \]
   of all native two-bit supports in the density-one box.  Hence (V4)--(V5)
   are a positive-density exponent-slice obstruction to obtaining the missing
   Route-A mean-square saving merely by averaging over \(j\), \(t\), odd
   numerators, \(\beta\), or the native shift family.

This does **not** prove that the prime-minus-model field places mass on these
ridges.  It proves that the five outer averages themselves are not transverse:
the native Walsh coefficient measure and the native label kernel have a common
coherent ridge.  A successful argument must use cancellation of the actual
arithmetic coefficients (or cancellation between signed sectors), not only
orthogonality or parameter averaging.  New fraction of T1--T5 closed: **0/5**.

## 1. Walsh-row coefficients

Put \(e(x)=e^{2\pi ix}\), \(M=2^t=q/2\), and \(L=2^j\).  Define
\[
 \gamma_{j,t}(a)=\frac1q\sum_{n=0}^{q-1}
     \chi_{j,t}(n)e(-an/q).                              \tag{1.1}
\]
Fourier inversion makes this the coefficient row in the native transform in the
literal sense: for every finitely supported sequence \((c_n)\), including an
odd-supported collared field,
\[
 P_{c,\{j,t\}}(\theta)
 :=\sum_nc_n\chi_{j,t}(n)e(n\theta)
 =\sum_{a\bmod q\atop a\ {\operatorname{odd}}}
      \gamma_{j,t}(a)P_c(\theta+a/q).                    \tag{1.1a}
\]
Since \(\chi_{j,t}(n+M)=-\chi_{j,t}(n)\), (1.1) vanishes for even
\(a\).  For odd \(a\), put \(z=e(-a/q)\).  Splitting the first half into
periods of the \(j\)-th Rademacher function gives
\[
\begin{aligned}
 \gamma_{j,t}(a)
 &=\frac1M\sum_{u=0}^{M-1}(-1)^{\operatorname{bit}_j(u)}z^u\\
 &=\frac2M\frac{1-z^L}{(1-z)(1+z^L)}.                    \tag{1.2}
\end{aligned}
\]
Indeed, on one period the sum is
\((1-z^L)^2/(1-z)\), while the block sum is
\((1-z^M)/(1-z^{2L})=2/(1-z^{2L})\).
Taking absolute values in (1.2) yields
\[
 |\gamma_{j,t}(a)|
 =2^{-t}\frac{\left|\tan(\pi a2^j/q)\right|}
                  {\sin(\pi a/q)}                       \tag{1.3}
\]
whenever \(1\le a<q/2\); the general statement follows by periodicity and
absolute values.

For \(d=t-j\) and \(a=2^d-1\), (1.3) becomes
\[
 |\gamma_{j,t}(2^d-1)|
 =2^{-t}\frac{\cot(\pi/2^{d+1})}
 {\sin\!\left(\pi(2^d-1)/2^{t+1}\right)}.               \tag{1.4}
\]
For \(0<x\le\pi/4\), \(\cos x\ge1/2\) and \(\sin x\le x\), so
\(\cot x\ge1/(2x)\).  Also \(\sin y\le y\).  Applying these two
inequalities to (1.4) gives
\[
 |\gamma_{j,t}(2^d-1)|
 >2^{-t}\frac{2^d}{\pi}\frac{2^{t+1}}{\pi2^d}
 =\frac2{\pi^2}>\frac15,                                \tag{1.5}
\]
where the last strict inequality uses the elementary \(\pi^2<10\).  This proves
(V1).

For completeness, the classical one-line certificate is
\[
 0<\int_0^1\frac{x^4(1-x)^4}{1+x^2}\,dx=\frac{22}{7}-\pi.
\]
The equality follows by polynomial division and
\(\int_0^1(1+x^2)^{-1}dx=\pi/4\).  Hence
\(\pi<22/7\), and \((22/7)^2=484/49<10\).  It also gives the
weaker inequality \(\pi<4\) used below.

For fixed \(t\), Fourier Parseval gives
\[
 \sum_{a\bmod q\atop a\ {\operatorname{odd}}}
   \gamma_{j,t}(a)\overline{\gamma_{k,t}(a)}
 =\frac1q\sum_{n\bmod q}\chi_{j,t}(n)\chi_{k,t}(n)
 =1_{j=k}.                                                \tag{1.6}
\]
Thus the rows are orthonormal.  The values \(2^{t-j}-1\) are distinct as
\(j\) varies, and (1.5) implies
\[
 \sum_{j<t}\ \sum_{a\in\{2^r-1:1\le r<t\}}
     |\gamma_{j,t}(a)|^2\ge\frac{t-1}{25}.               \tag{1.7}
\]
This is the promised sparse-leverage statement.  Fractions belonging to different
\(t\)'s have different reduced dyadic denominators, so averaging in \(t\) is an
orthogonal direct sum, not a source of cross-level cancellation.

## 2. The exact native shift kernel

Let \(\mathcal J_m\) be either the full endpoint set \(\{1,\ldots,m\}\) or
the audited density-one interval
\[
 \mathcal J_m=[r_m,m-r_m]\cap\mathbb Z,\qquad r_m=o(m).
\]
Fix \(C=\{j,t\}\subset\mathcal J_m\).  For an ordered label
\(Q=(A,B)\), where \(A,B\) are disjoint two-sets, put
\[
 h_Q=\sum_{b\in B}2^b-\sum_{a\in A}2^a,
 \qquad \sigma_Q(C)=(-1)^{|C\cap A|}.
\]
The native two-mask kernel is
\[
 \Gamma_{j,t}(\theta)=
 \sum_{Q:\,A\cup B\subset\mathcal J_m,\ C\subset A\cup B}
      \sigma_Q(C)e(h_Q\theta).                            \tag{2.1}
\]

Choose the two free endpoints \(u<v\) first.  The six choices of the side
\(A\) give the local kernel
\[
 K_{j,t;u,v}(\theta)
 =\sum_{A\subset\{j,t,u,v\}\atop |A|=2}
 (-1)^{|A\cap\{j,t\}|}
 e\!\left(\Big(\sum_{b\notin A}2^b-\sum_{a\in A}2^a\Big)\theta\right).
                                                               \tag{2.2}
\]
Then \(\Gamma_{j,t}=\sum_{u<v}K_{j,t;u,v}\).

Take \(q=2^{t+1}\), \(a=2^{t-j}-1\), and \(\theta_0=a/q\).  If
\(u,v>t\), then \(e(a2^u/q)=e(a2^v/q)=1\), while
\(e(a2^t/q)=-1\).  Writing \(w=e(a2^j/q)\), direct summation of the six
terms in (2.2) gives
\[
 K_{j,t;u,v}(\theta_0)=w+w^{-1}
 =-2\cos\!\left(\frac{\pi}{2^{t-j}}\right).              \tag{2.3}
\]
For \(j\le t-2\), (2.3) is real and at most \(-1\).

Let
\[
 U_{m,t}=\binom{\#\{u\in\mathcal J_m:u>t\}}2,
 \qquad
 T_m=\binom{|\mathcal J_m|-2}2.                            \tag{2.4}
\]
There are \(U_{m,t}\) high--high free pairs.  Every remaining local kernel is
a sum of six unit complex numbers and hence has modulus at most \(6\).  Taking
the real part in the direction of the negative real axis in (2.3) proves the
exact inequality
\[
 |\Gamma_{j,t}(\theta_0)|
 \ge U_{m,t}-6(T_m-U_{m,t})
 =7U_{m,t}-6T_m,                                           \tag{2.5}
\]
whenever the final expression is positive.

More generally, for every fixed
\[
 0<c<1-\sqrt{6/7},
\]
the density-one box and (2.5) give, uniformly for \(t\le cm\),
\[
 |\Gamma_{j,t}(\theta_0)|
 \ge\left(\frac{7(1-c)^2-6}{2}+o(1)\right)m^2.            \tag{2.5a}
\]
Thus the coherent-kernel obstruction extends up to the exact positive boundary
of this high--high-block domination argument.  We use \(c=1/16\) below only to
retain simple rational constants.

Uniformly for \(t\le m/16\), the density-one box has
\[
 U_{m,t}\ge\frac12\left(\left(\frac{15}{16}\right)^2+o(1)\right)m^2,
 \qquad T_m=\frac12(1+o(1))m^2.
\]
Therefore (2.5) gives
\[
 7U_{m,t}-6T_m
 \ge\left(\frac{39}{512}+o(1)\right)m^2
 \ge\frac{m^2}{16}                                      \tag{2.6}
\]
for all sufficiently large \(m\).  The strict margin is
\(39/512-1/16=7/512\).  This proves (V2), including the audited
density-one endpoint restriction.  For the full endpoint set the same conclusion
also follows directly from
\[
 7\binom{m-t}{2}-6\binom{m-2}{2}\ge\frac{m^2}{16}
 \quad(t\le m/16)
\]
for all sufficiently large \(m\).

## 3. Natural-scale \(\beta\) persistence

Put \(Y=2^{m+1}=X/2\), in the mission's \(X=2^{m+2}\) convention.  Every
native shift satisfies \(|h_Q|<Y\), and the number
of terms in (2.1) is
\(6T_m\le3m^2\).  Since \(|e(x)-1|\le2\pi|x|\),
\[
 |\Gamma_{j,t}(\theta_0+\beta)-\Gamma_{j,t}(\theta_0)|
 \le6\pi m^2Y|\beta|.                                    \tag{3.1}
\]
If \(|\beta|\le1/(768Y)\), then \(\pi<4\) makes the right side at most
\(m^2/32\).  Combining (3.1) with (2.6) proves (V3).

Now (V1) and (V2) immediately imply
\[
\begin{aligned}
 \sum_{a\bmod q\atop a\ {\operatorname{odd}}}|\gamma_{j,t}(a)|^2
       |\Gamma_{j,t}(a/q)|^2
 &\ge |\gamma_{j,t}(a_{j,t})|^2
       |\Gamma_{j,t}(a_{j,t}/q)|^2\\
 &>\frac1{25}\frac{m^4}{256}=\frac{m^4}{6400},
\end{aligned}                                             \tag{3.2}
\]
which is (V4).  Likewise (V1) and (V3), on an interval of length
\(1/(384Y)\), give
\[
\begin{aligned}
 &Y\sum_{a\bmod q\atop a\ {\operatorname{odd}}}|\gamma_{j,t}(a)|^2
 \int_{-1/(768Y)}^{1/(768Y)}|\Gamma_{j,t}(a/q+\beta)|^2d\beta\\
 &\hspace{25mm}\ge
 \frac1{25}\cdot\frac1{384}\cdot\frac{m^4}{1024},
\end{aligned}                                             \tag{3.3}
\]
which is (V5).

Thus even the probability measure \(|\gamma_{j,t}(a)|^2\) naturally attached
to a Walsh row sees shift-kernel square size \(\gg m^4\).  Uniform averaging over
all \(q/2\) odd numerators can look much smaller, but converting that uniform
average to the native row measure necessarily encounters the leverage spikes (V1).

## 4. Positive-density depth count

Fix \(0<\varepsilon<1/16\), and take
\[
 \varepsilon m\le t\le m/16,qquad
 j\in\mathcal J_m,\quad j\le t-2.                         \tag{4.1}
\]
Because \(r_m=o(m)\), the number of pairs in (4.1) is
\[
 \frac12\left(\frac1{256}-\varepsilon^2+o(1)\right)m^2.
                                                               \tag{4.2}
\]
The total number of two-bit supports in \(\mathcal J_m\) is
\((1/2+o(1))m^2\).  Dividing proves (V6).  The omission of \(j=t-1\)
costs only \(O(m)\) supports.

Using (2.5a) instead gives the fraction \(c^2-\varepsilon^2+o(1)\) for
every fixed \(\varepsilon<c<1-\sqrt{6/7}\), with constants in (V2)--(V5)
depending only on \(c\).  The displayed \(1/256-\varepsilon^2\) is the
fully rationalized specialization \(c=1/16\).

The centers \(a_{j,t}/2^{t+1}\) are all distinct: their numerators are odd, so
the displayed denominator is reduced, and within one denominator the values
\(2^{t-j}-1\) are distinct.  Their \(Y^{-1}/768\)-neighborhoods are disjoint for
all sufficiently large \(m\) in (4.1).  Hence averaging the local estimates over
the positive-density family cannot obtain cancellation by overlapping the
\(\beta\)-cells.

## 5. Fail-closed interpretation

The exact full-period \(\beta\)-average of \(|\Gamma_{j,t}|^2\) does save by
itself.  **CITED:** the audited near-Sidon theorem in
`FABLE_BATCH3_TRIAGE.md`, U8(c), gives at most three native labels per shift.
Grouping (2.1) by its shift and applying Cauchy within each group therefore proves
\[
 \int_{\mathbb T}|\Gamma_{j,t}(\theta)|^2d\theta
 =\sum_h\left|\sum_{Q:h_Q=h}\sigma_Q(C)\right|^2
 \le3\#\{Q:C\subset A\cup B\}
 =18T_m\le9m^2.                                           \tag{5.1}
\]
Thus the unweighted full-period kernel square has an \(m^2\) gain over the
pointwise \(m^4\) scale.  This fact is compatible with (V3): a coherent interval
has length only \(\asymp Y^{-1}\).  It becomes an obstruction precisely when an
arithmetic transform can concentrate on, or correlate with, the same interval.
The present note proves the deterministic common ridge but makes no claim that the
collared prime-minus-model transform does so.

Accordingly:

* averaging the Walsh rows in \(j\) gives an orthogonal projection of operator
  norm one;
* averaging in \(t\) gives a direct sum of disjoint dyadic shells;
* averaging odd numerators with the native row measure retains (V4);
* averaging \(\beta\) on a natural cell retains (V5);
* averaging the native shift family retains the coherent high--high block (2.3).

Any positive Route-A result must therefore insert genuinely arithmetic cancellation
of the collared field into this joint row/kernel mean square.  Pure Parseval,
Bessel, uniform-numerator averaging, or shift orthogonality does not provide the
required \(o(1)\)-relative saving on the positive-density slice (4.1).
