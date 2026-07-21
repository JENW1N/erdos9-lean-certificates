# ENDGAME Route A — DYAD-A conductor and normalization audit

**Callsign:** DYAD-A (the earlier generic GPT-4 claim is superseded by this
normalization/conductor-breaker role).  
**Date:** 2026-07-21.  
**Verdict:** the exact opposite-class identities below are PROVED, including the
shifted, masked-family, and primitive-character normalizations. They do **not**
close a positive proportional range. They expose an exact obstruction to the
proposed character-decomposition/Postnikov/Cauchy/Vaughan chain: the
complete-sum matrix is unitary, and a positive-density label block is exactly
resonant. Fraction of T1--T5 closed: **0**.

The only cited arithmetic estimate used below is Vaughan's classical bound in
the exact form already primary-verified in FABLE_U6_SECTOR_AUDIT.md and
FABLE_U8_MIDDLEBOX_AUDIT.md. No L-function or zero-density result is used.

---

## 1. Conventions, including the model and masks

Write \(e(t)=e^{2\pi i t}\), \(m=d-2\), and

\[
 \iota_d(x)=2^{d-1}+1+\sum_{j=1}^m x_j2^j,\qquad x\in\Omega_m.
\]

Thus every frequency \(n=\iota_d(x)\) is odd. Fix an odd squarefree \(W\)
(in a W-conditioned dispersion application one keeps \(3\mid W\)) and put

\[
 \nu_d(x)=\frac{\log \iota_d(x)}2\,1_{\iota_d(x)\ {\rm prime}},\qquad
 \beta_{d,W}(x)=\frac W{\phi(W)}1_{(\iota_d(x),W)=1},\qquad
 g_{d,W}=\nu_d-\beta_{d,W}.
\]

The letter “\(\beta\)” below denotes a real Fourier offset, not the model
\(\beta_{d,W}\). This distinction is retained in every formula.

For disjoint two-sets \(A,B\subseteq\{1,\ldots,m\}\), let

\[
 Q=(A,B),\quad h_Q=\sum_{b\in B}2^b-\sum_{a\in A}2^a,\quad
 M_Q(x)=\prod_{a\in A}x_a\prod_{b\in B}(1-x_b).
\]

The ordered family has exact size

\[
 |\mathcal Q_m|={m\choose2}{m-2\choose2}=6{m\choose4}\sim \frac{m^4}{4}.
\]

For \(C\subseteq\{1,\ldots,m\}\), put
\(\chi_C(x)=(-1)^{\sum_{j\in C}x_j}\). The exact mask expansion is

\[
 M_Q(x)=\frac1{16}\sum_{C\subseteq A\cup B}
              (-1)^{|C\cap A|}\chi_C(x).                                      \tag{1.1}
\]

Let \(L(x)\in\{0,1\}\) be any common layer cutoff preserved by a legal
two-exchange (the full cube and the audited central-layer cutoffs are examples).
For arbitrary coefficients \(c_C(n)\), the application of interest is

\[
 c_C(\iota_d(x))=L(x)g_{d,W}(x)\chi_C(x),\qquad
 P_C(\theta)=\sum_x L(x)g_{d,W}(x)\chi_C(x)e(\iota_d(x)\theta).                 \tag{1.2}
\]

Using \(\iota_d(x)\), rather than only \(\sum x_j2^j\), is essential in the
multiplicative-character formulas because all frequencies must be units modulo
\(2^r\). The fixed offset in \(\iota_d\) cancels between the two \(P\)-factors,
so this convention does not alter the exchange correlation.

The Q2W rider is automatic in the identities below: the Fourier offset
\(\beta\) is arbitrary, so it may be \(a_0/q_0+\eta\) for **every**
\(q_0\mid 2W\), including even \(q_0\). The dyadic modulus \(2^r\) is not
silently tensorized with \(W\).

---

## 2. Exact opposite-class Parseval, with a shift and two coefficient fields

Let \(q=2^r\), \(r\ge2\), and let \(c=(c_n)\), \(d=(d_n)\) be finitely
supported on odd integers. Define

\[
 P_c(\theta)=\sum_n c_ne(n\theta),\qquad
 S_{c,u}(\beta)=\sum_{n\equiv u\pmod q}c_ne(n\beta),
\]

and, for \(u\pmod {q/2}\),

\[
 \Delta_{c,u}(\beta)=S_{c,u}(\beta)-S_{c,u+q/2}(\beta).                        \tag{2.1}
\]

Even residue classes contribute zero, but retaining all \(u\pmod {q/2}\)
makes the normalization transparent.

### Theorem 2.1 (shifted bilinear opposite-class identity) — PROVED

For every even integer \(h\) and every real \(\beta\),

\[
\boxed{
 \sum_{\substack{a\ ({\rm mod}\ q)\\a\ {\rm odd}}}
 e\!\left(h\left(\frac aq+\beta\right)\right)
 P_c\!\left(\frac aq+\beta\right)
 \overline{P_d\!\left(\frac aq+\beta\right)}
 =\frac q2 e(h\beta)\sum_{u\ ({\rm mod}\ q/2)}
 \Delta_{c,u}(\beta)\overline{\Delta_{d,u+h}(\beta)} .}                       \tag{2.2}
\]

In particular,

\[
\boxed{
 \sum_{a\ ({\rm mod}\ q),\ a\ {\rm odd}}
 \left|P_c\!\left(\frac aq+\beta\right)\right|^2
 =\frac q2\sum_{u\ ({\rm mod}\ q/2)}|\Delta_{c,u}(\beta)|^2 .}                 \tag{2.3}
\]

#### Proof

For every integer \(t\),

\[
 \sum_{a\ ({\rm mod}\ q),\ a\ {\rm odd}}e(at/q)
 =q1_{q\mid t}-\frac q2 1_{q/2\mid t}
 =\begin{cases}
 q/2,&t\equiv0\pmod q,\\
 -q/2,&t\equiv q/2\pmod q,\\
 0,&\text{otherwise}.
 \end{cases}                                                                  \tag{2.4}
\]

Expand the left side of (2.2). Its kernel is (2.4) with
\(t=n-n'+h\). Hence it is

\[
 \frac q2e(h\beta)\sum_{v\ ({\rm mod}\ q)}S_{c,v}(\beta)
 \left(\overline{S_{d,v+h}(\beta)}
       -\overline{S_{d,v+h+q/2}(\beta)}\right).
\]

Pair \(v=u\) and \(v=u+q/2\). The paired expression is exactly
\(\Delta_{c,u}\overline{\Delta_{d,u+h}}\), proving (2.2). Taking
\(d=c\), \(h=0\), proves (2.3). \(\square\)

For \(c=g_{d,W}\), (2.1) is genuinely centered:

\[
 \Delta_{g,u}=\Delta_{\nu,u}-\Delta_{\beta_{d,W},u}.                           \tag{2.5}
\]

The model difference in (2.5) may not be deleted, especially at nonzero
Fourier offset. This is the exact W-conditioned prime-versus-model object.

---

## 3. The exact multiplicative-character decomposition

Let \(G_q=(\mathbb Z/q\mathbb Z)^\times\), \(\phi=|G_q|=q/2\), and
\(z=1+q/2\pmod q\). For odd \(u\),

\[
 u+q/2\equiv zu\pmod q,                                                        \tag{3.1}
\]

because \(u\) is odd. For a Dirichlet character \(\chi\pmod q\), define

\[
 T_c(\chi,\beta)=\sum_n c_n\overline{\chi(n)}e(n\beta).                       \tag{3.2}
\]

### Lemma 3.1 (opposite selection equals primitive selection) — PROVED

For \(q=2^r\), \(r\ge2\),

\[
 \{\chi\pmod q:\chi(z)=-1\}
 =\{\chi\pmod q:\operatorname{cond}(\chi)=q\}.                                \tag{3.3}
\]

#### Proof

For \(r\ge3\), the kernel of \(G_q\to G_{q/2}\) is \(\{1,z\}\). A character
is induced from \(q/2\) if and only if it is trivial on that kernel. Every
imprimitive character modulo \(2^r\) is induced from a divisor of \(q/2\).
Thus it is primitive exactly when \(\chi(z)\ne1\), which, as \(z^2=1\), is
equivalent to \(\chi(z)=-1\). For \(q=4\), the one selected character is the
unique primitive character modulo \(4\). \(\square\)

There are \(q/4\) such characters. Fourier inversion on \(G_q\), (3.1), and
Lemma 3.1 give

\[
 \Delta_{c,u}(\beta)=\frac2\phi
       \sum_{\chi\ ({\rm mod}\ q)}^{*}T_c(\chi,\beta)\chi(u),                  \tag{3.4}
\]

where \(*\) means primitive conductor exactly \(q\).

### Theorem 3.2 (primitive-character forms) — PROVED

The unshifted identity is

\[
\boxed{
 \sum_{a\ ({\rm mod}\ q),\ a\ {\rm odd}}
 \left|P_c\!\left(\frac aq+\beta\right)\right|^2
 =2\sum_{\chi\ ({\rm mod}\ q)}^{*}|T_c(\chi,\beta)|^2 .}                      \tag{3.5}
\]

For the shifted bilinear form, put

\[
 J_h(\chi,\psi)=\sum_{u\in G_q}\chi(u)\overline{\psi(u+h)}.                   \tag{3.6}
\]

Then

\[
\boxed{
 \sum_{a\ ({\rm mod}\ q),\ a\ {\rm odd}}
 e\!\left(h\left(\frac aq+\beta\right)\right)
 P_c\!\left(\frac aq+\beta\right)
 \overline{P_d\!\left(\frac aq+\beta\right)}
 =\frac{4e(h\beta)}q
 \sum_{\chi,\psi\ ({\rm mod}\ q)}^{*}
 T_c(\chi,\beta)\overline{T_d(\psi,\beta)}J_h(\chi,\psi).}                    \tag{3.7}
\]

#### Proof

Insert (3.4) in (2.3). Orthogonality on \(G_q\) gives (3.5). For
(3.7), insert (3.4) twice in (2.2). The sum over representatives
\(u\pmod {q/2}\) is half the complete sum (3.6), since both primitive
characters change sign under \(u\mapsto zu=u+q/2\). The coefficient is

\[
 \frac q2\cdot\frac4{\phi^2}\cdot\frac12=\frac4q,
\]

as \(\phi=q/2\). \(\square\)

Equivalently, primitive orthogonality is the exact signed kernel

\[
 \sum_{\chi\ ({\rm mod}\ q)}^{*}\chi(x)\overline{\chi(y)}
 =\frac q4\left(1_{x\equiv y\ (q)}-1_{x\equiv y+q/2\ (q)}\right)              \tag{3.8}
\]

for odd \(x,y\). Formula (3.8) is important below: averaging the characters
after a Vaughan opening restores the original signed congruence exactly.

---

## 4. Exact insertion into the mask family

Let \(\mathcal F\subseteq\mathcal Q_m\). The \(s\)-mask grid sector at level
\(q\) and offset \(\beta\) is, with no hidden normalization,

\[
 \mathcal E_{\mathcal F,s}(q,\beta)
 :=\frac1{16\,2^m}\sum_{Q=(A,B)\in\mathcal F}
 \sum_{\substack{C\subseteq A\cup B\\|C|=s}}
 (-1)^{|C\cap A|}
 \sum_{a\ ({\rm mod}\ q),\ a\ {\rm odd}}
 e\!\left(h_Q\left(\frac aq+\beta\right)\right)
 P_C\!\left(\frac aq+\beta\right)
 \overline{P_\varnothing\!\left(\frac aq+\beta\right)}.                       \tag{4.1}
\]

The factors in (4.1) have distinct origins: \(1/16\) is the four-bit mask,
\(2^{-m}\) is cube normalization, and the odd-numerator sum is not averaged.
Summing (4.1) over \(s=0,\ldots,4\) reconstructs the native masked grid
correlation; an individual \(s\)-sector is not itself mask-positive.

Theorems 2.1 and 3.2 give the two exact forms

\[
\boxed{
 \mathcal E_{\mathcal F,s}(q,\beta)
 =\frac{q}{32\,2^m}\sum_{Q\in\mathcal F}
 \sum_{\substack{C\subseteq A\cup B\\|C|=s}}
 (-1)^{|C\cap A|}e(h_Q\beta)
 \sum_{u\ ({\rm mod}\ q/2)}
 \Delta_{C,u}(\beta)\overline{\Delta_{\varnothing,u+h_Q}(\beta)}}             \tag{4.2}
\]

and

\[
\boxed{
 \mathcal E_{\mathcal F,s}(q,\beta)
 =\frac1{4q\,2^m}\sum_{Q\in\mathcal F}
 \sum_{\substack{C\subseteq A\cup B\\|C|=s}}
 (-1)^{|C\cap A|}e(h_Q\beta)
 \sum_{\chi,\psi\ ({\rm mod}\ q)}^{*}
 T_C(\chi,\beta)\overline{T_\varnothing(\psi,\beta)}J_{h_Q}(\chi,\psi).}       \tag{4.3}
\]

This is the exact map from opposite-class dispersion to the native Walsh
sectors. The frequently quoted square identity (3.5) is only the special
case \(C=\varnothing\), \(h=0\). Native \(s=2\) contains shifted **cross**
terms (4.3), not a sum of nonnegative copies of (3.5).

---

## 5. The complete-sum matrix is exactly unitary

Let

\[
 \mathcal H_-:=\{f:G_q\to\mathbb C:f(zu)=-f(u)\}.
\]

By Lemma 3.1, the normalized primitive characters
\(\phi^{-1/2}\chi\) form an orthonormal basis of \(\mathcal H_-\). For even
\(h\), define \(U_hf(u)=f(u+h)\). Addition by \(h\) permutes \(G_q\), and

\[
 z(u+h)-(zu+h)=(z-1)h=(q/2)h\equiv0\pmod q,                                  \tag{5.1}
\]

so \(U_h\) preserves \(\mathcal H_-\). It is a unitary permutation.

### Theorem 5.1 (unitarity obstruction) — PROVED

The matrix

\[
 \mathsf M_h(\chi,\psi):=\frac{J_h(\chi,\psi)}{\phi(q)},\qquad \chi,\psi
 \text{ primitive modulo }q,                                                   \tag{5.2}
\]

is unitary for every even \(h\). Consequently,

\[
 \sum_{\psi\ ({\rm mod}\ q)}^{*}|J_h(\chi,\psi)|^2=\phi(q)^2,                 \tag{5.3}
\]

and the root-mean-square entry size is exactly
\(\sqrt{2\phi(q)}=\sqrt q\).

#### Proof

The matrix coefficient of \(U_h\) in the normalized primitive-character
basis is

\[
 \left\langle\phi^{-1/2}\chi,
 U_h(\phi^{-1/2}\psi)\right\rangle
 =\frac1\phi\sum_{u\in G_q}\chi(u)\overline{\psi(u+h)}
 =\mathsf M_h(\chi,\psi).
\]

Thus \(\mathsf M_h\) is a matrix of a unitary operator. Equation (5.3) is
the squared norm of one row. \(\square\)

This theorem is the central obstruction. A Postnikov/Weil estimate of
square-root size for individual \(J_h(\chi,\psi)\) is consistent with (5.3),
but entrywise cancellation is merely the spreading of a unitary matrix. In
(4.3), Cauchy with the operator norm gives

\[
 \left|\frac4q\,T_C^*J_hT_\varnothing\right|
 \le 2\|T_C\|_2\|T_\varnothing\|_2,                                           \tag{5.4}
\]

which is exactly the residue-space Cauchy bound and contains no saving.

The diagonal is even more explicit.

### Lemma 5.2 (diagonal complete sum) — PROVED

For primitive \(\chi\pmod {2^r}\) and even \(h\),

\[
 J_h(\chi,\chi)=
 \begin{cases}
 \phi(q),&h\equiv0\pmod q,\\
 -\phi(q),&h\equiv q/2\pmod q,\\
 0,&\text{otherwise}.
 \end{cases}                                                                  \tag{5.5}
\]

#### Proof

The first case is character orthogonality, and the second uses
\(u+q/2=zu\) and \(\chi(z)=-1\). In the remaining case write
\(h=2^sv\), \(v\) odd, \(1\le s\le r-2\). Inverting \(u\) gives

\[
 J_h(\chi,\chi)=\sum_{u\in G_q}\overline{\chi(1+hu)}.                         \tag{5.6}
\]

For \(s\ge2\), the arguments in (5.6), after removing their constant
multiplicity, are the shell
\((1+2^s\mathbb Z)/(1+2^{s+1}\mathbb Z)\); its character sum is the
difference of the sums over the two nested subgroups. A primitive character
is nontrivial on both when \(s\le r-2\), so both sums vanish. For \(s=1\),
the arguments form the coset \(-1\cdot(1+4\mathbb Z)\), and the sum again
vanishes because a primitive character is nontrivial on \(1+4\mathbb Z\).
This proves (5.5). \(\square\)

---

## 6. The exact Postnikov phase and its conductor hazard

For \(r\ge3\), every primitive character modulo \(2^r\) has unique parameters
\(\eta\in\{0,1\}\) and odd \(k\pmod {2^{r-2}}\) such that

\[
 \chi(-1)=(-1)^\eta,\qquad \chi(5)=e(k/2^{r-2}).                              \tag{6.1}
\]

Every odd \(n\) has a unique chart \(n=(-1)^\epsilon(1+4x)\), and

\[
 \chi(n)=(-1)^{\eta\epsilon}
 e\!\left(\frac{kL_r(x)}{2^{r-2}}\right),\qquad
 L_r(x)\equiv\frac{\log(1+4x)}{\log5}\pmod {2^{r-2}}.                          \tag{6.2}
\]

This is the exact 2-adic Postnikov formula: \(5\) topologically generates
\(1+4\mathbb Z_2\), and the quotient of the two 2-adic logarithms is its
discrete logarithm.

Put \(u=\log5/4\in\mathbb Z_2^\times\). Expanding (6.2) gives the exact
polynomial truncation

\[
 L_r(X)\equiv u^{-1}\!\sum_{\substack{j\ge1\\2j-v_2(j)<r}}
 (-1)^{j+1}\frac{4^{j-1}}jX^j\pmod {2^{r-2}}.                                \tag{6.3}
\]

Indeed the \(j\)-th coefficient has valuation
\(2j-2-v_2(j)\), and all omitted terms vanish modulo \(2^{r-2}\). The degree
in (6.3) is \(\Theta(r)\), not fixed. On a 2-adic cell
\(X=X_0+2^sY\), the \(j\)-th Taylor coefficient has valuation at least

\[
 j(s+2)-v_2(j)-2.                                                             \tag{6.4}
\]

Thus a fixed-degree polynomial requires a conductor-dependent cell split.
A blanket invocation of a fixed-degree Weil constant on the unsplit phase is
not justified.

There is a second conductor trap in (3.6). If \(\chi,\psi\) are primitive,
then

\[
 \lambda:=\chi\overline\psi\quad\text{satisfies}\quad\lambda(z)=1,             \tag{6.5}
\]

so \(\lambda\) is induced from modulus \(q/2\), and may be principal. Writing

\[
 J_h(\chi,\psi)=\sum_{u\in G_q}
 \lambda(u)\,\overline{\psi(1+h/u)}                                           \tag{6.6}
\]

does expose Postnikov phases, but it does **not** leave two primitive
full-conductor phases. Any proof applying a primitive-character complete-sum
bound to \(\lambda\) fails its conductor hypothesis. Equations (5.2)--(5.5)
give the exact replacement for such a bound.

---

## 7. Positive-density exact resonance in the exchange family

Let

\[
 \mathcal F_{\ge r}:=\{(A,B)\in\mathcal Q_m:A\cup B\subseteq\{r,r+1,\ldots,m\}\},
 \qquad H=m-r+1.
\]

Every \(Q\in\mathcal F_{\ge r}\) has \(2^r\mid h_Q\), and

\[
 |\mathcal F_{\ge r}|={H\choose2}{H-2\choose2}.                               \tag{7.1}
\]

If \(r/m\to c\in(0,1)\), then

\[
 \frac{|\mathcal F_{\ge r}|}{|\mathcal Q_m|}\longrightarrow(1-c)^4>0.         \tag{7.2}
\]

On this whole subfamily, \(J_{h_Q}(\chi,\psi)=\phi(q)1_{\chi=\psi}\) and
\(\mathsf M_{h_Q}=I\). Thus no estimate of the form
\(J_{h_Q}\ll q^{1/2+o(1)}\), uniform over a proportional label family, can
be true. This is exactly the type-zero term behind the audited collision
census \(2E_r-E_{r-1}\sim(1-r/m)^4m^4/4\); (7.1) alone already proves the
positive-density obstruction without consuming that census.

This does not say the prime coefficients have no cancellation on
\(\mathcal F_{\ge r}\). It says complete-sum cancellation in the character
kernel supplies none; any saving must come from the arithmetic vectors
\(T_C(\chi,\beta)\) before absolute values.

---

## 8. Vaughan bilinear audit and the exact exponent failure

Pin \(X=2^d\) as in E9-END, so the cube contains \(Y=2^m=X/4\) odd
integers and \(2^{-m}=4/X\) exactly. Let \(q=X^{c+o(1)}\). The
primary-verified Vaughan estimate is

\[
 \sum_{n\le X}\Lambda(n)e(n\alpha)
 \ll (Xq^{-1/2}+X^{4/5}+X^{1/2}q^{1/2})(\log X)^4                            \tag{8.1}
\]

at a reduced denominator \(q\); at natural offsets \(|\beta|\le X^{-1}\),
Abel summation costs only \(O(1)\).

Consider the naturally normalized unweighted spine level

\[
 \mathfrak L_r(c):=2^{-m}\int_{|\beta|\le X^{-1}}
 \sum_{a\ ({\rm mod}\ q),\ a\ {\rm odd}}
 |P_c(a/q+\beta)|^2\,d\beta.                                                   \tag{8.2}
\]

If (8.1) is inserted pointwise, its \(X\)-exponent is

\[
 \alpha(c)=\max(1-c/2,\,4/5,\,1/2+c/2),
\]

and (8.2) is bounded only by

\[
 X^{c+2\alpha(c)-2}(\log X)^{O(1)}.                                           \tag{8.3}
\]

The exponent in (8.3) is

\[
 \begin{cases}
 0,&0<c\le2/5,\\
 c-2/5,&2/5\le c\le3/5,\\
 2c-1,&3/5\le c<1.
 \end{cases}                                                                  \tag{8.4}
\]

It is never negative. The first line is the exact dyadic \(q\)-cancellation:
there are \(q\) numerators, while the square of the Vaughan term is \(X^2/q\).
Thus ordinary pointwise Vaughan closes no natural-width proportional level.
The previously banked narrow-radius result is not a natural-width range and
is not re-claimed here.

Opening \(\Lambda\) with Vaughan does not repair this automatically. At
\(\beta=0\), a Type-II rectangle has the schematic form

\[
 \sum_{m\sim M}\sum_{n\sim N}a_mb_n\chi(mn)
 =\left(\sum_{m\sim M}a_m\chi(m)\right)
  \left(\sum_{n\sim N}b_n\chi(n)\right).                                     \tag{8.5}
\]

Any Cauchy/bilinear estimate using only coefficient norms is invariant under
\(a_m\mapsto a_m\chi(m)\), \(b_n\mapsto b_n\chi(n)\). It therefore sees no
character cancellation; the choice \(a_m=\overline{\chi(m)}\),
\(b_n=\overline{\chi(n)}\) attains the trivial size on a rectangle. Vaughan's
actual coefficients are not arbitrary, so this is a method obstruction, not
an impossibility theorem about primes. A successful proof must exploit their
specific Möbius/\(\Lambda\) arithmetic before Cauchy.

If instead one averages over primitive \(\chi\) first, (3.8) converts the
opened products back into

\[
 mn\equiv m'n'\pmod q\quad\text{minus}\quad
 mn\equiv m'n'+q/2\pmod q,                                                     \tag{8.6}
\]

which is the original opposite-class dispersion. This is an exact circularity
certificate: Postnikov phases disappear under the average unless further
arithmetic correlation is retained.

---

## 9. The remaining lemma, stated with exact scale

By (3.5), a sufficient unshifted natural-width mean-square statement for a
fixed coefficient field \(c\) is

\[
 \boxed{
 \frac1{2^m}\int_{|\beta|\le X^{-1}}
 \sum_{\chi\ ({\rm mod}\ 2^r)}^{*}|T_c(\chi,\beta)|^2\,d\beta=o(1),}           \tag{MS}
\]

uniformly for \(r\in[\varepsilon m,cm]\). Pointwise, the stronger condition
\(\sum_{\chi}^{*}|T_c(\chi,\beta)|^2=o(X^2)\) suffices. For the native
masked \(s=2\) sector one needs the signed family bilinear form (4.3), not
merely (MS).

**LEMMA DYAD-A (CONDITIONAL; exact missing arithmetic input).** For every
fixed odd squarefree \(W\) with \(3\mid W\), and every fixed
\(0<\varepsilon<c<1\),

\[
 \sup_{\lceil\varepsilon m\rceil\le r\le\lfloor cm\rfloor}
 \left|\int_{-X^{-1}}^{X^{-1}}
 \mathcal E_{\mathcal Q_m,2}(2^r,\beta)\,d\beta\right|=o_W(m^4)
 \qquad(m\to\infty).                                                          \tag{9.1}
\]

The identical display with a specified family
\(\mathcal F_m\subseteq\mathcal Q_m\) would close that \(s=2\) family slice; calling
it positive-density additionally requires
\(\liminf_m|\mathcal F_m|/|\mathcal Q_m|>0\).

This lemma is not proved here. Theorem 5.1 shows that it cannot follow from
entrywise complete-sum bounds plus Cauchy; (7.1) shows the obstruction is
present on positive label density at every fixed \(c<1\); and (8.5)--(8.6)
show where a norm-only Vaughan opening becomes either twist-blind or circular.
It requires a genuinely joint estimate for the prime-derived vectors
\(T_C(\chi,\beta)\), the family shifts, and the mask signs.

---

## 10. Fail-closed ledger

| Item | Grade | Basis |
|---|---|---|
| (2.2), shifted opposite-class identity | **PROVED** | finite Fourier kernel (2.4) |
| (2.3), stated square identity and all \(q/2\) factors | **PROVED** | Theorem 2.1 |
| primitive iff \(\chi(1+q/2)=-1\) | **PROVED** | conductor kernel, Lemma 3.1 |
| (3.5), factor \(2\) in primitive-character Parseval | **PROVED** | group Fourier inversion |
| (3.7), shifted character factor \(4/q\) | **PROVED** | explicit half-pair count |
| mask/family factors \(1/(16\,2^m)\), \(q/(32\,2^m)\), \(1/(4q2^m)\) | **PROVED** | (1.1), (2.2), (3.7) |
| \(J_h/\phi(q)\) unitary; row RMS \(\sqrt q\) | **PROVED** | Theorem 5.1 |
| diagonal \(J_h=0,\pm\phi(q)\) classification | **PROVED** | Lemma 5.2 |
| exact Postnikov log and truncation (6.2)--(6.4) | **PROVED** | 2-adic logarithm valuations |
| a quotient of two selected primitive characters is imprimitive | **PROVED** | (6.5) |
| resonant family count and density \((1-c)^4\) | **PROVED** | (7.1)--(7.2) |
| Vaughan estimate (8.1) | **CITED** | Vaughan, The Hardy--Littlewood Method, 2nd ed., Thm. 3.1; campaign primary-verification in U6/U8 audits |
| exponent obstruction (8.3)--(8.4) | **PROVED conditional on cited (8.1)** | exact exponent arithmetic |
| a positive proportional range of the native target | **GAP / NOT CLAIMED** | Lemma DYAD-A remains open |
| fraction of T1--T5 closed | **0** | identities and method obstruction only |

Finite verification is in ENDGAME_GPT4_check_route_a_identity.py: 15,629
assertions pass, covering the shifted residue identity, the \(4/q\) character
formula, primitive orthogonality, unitary matrices, diagonal \(J_h\), exact
Postnikov discrete logarithms through \(r=10\), and family collision counts.
The script verifies; the proofs above are the mathematical basis.

### Exact conclusion

No positive exponent range is banked. What is bankable is the exact warning:
**opposite-class Parseval selects primitive characters, but the native shifted
mask family inserts a unitary primitive-character matrix. Postnikov/Weil
entrywise cancellation alone is therefore normalization-neutral, and a
positive-density resonant family makes that failure literal.**
