# ENDGAME GPT-8A — signed dyadic dispersion and the native \(s=2\) Walsh sector

Date: 2026-07-21.  Route A.  Grades are fail-closed: **PROVED**, **CITED**,
**CONDITIONAL**, **GAP**, or **REFUTED-AS-AN-IMPLICATION**.

## 0. Verdict

No new unconditional positive proportional \(r\)-range is obtained.  In particular,
none follows from the classical single-modulus large sieve, Vaughan's pointwise prime
bound, the Postnikov change of coordinates, or exact orthogonality, either separately
or by their automatic composition.  The exact failure is not an exponent-of-\(2\)
defect: the number \(q/2\) of primitive dyadic frequencies cancels Vaughan's
\(q^{-1/2}\) saving exactly, leaving the natural-radius mass at its critical scale.

Three exact statements are proved and useful.

1. The opposite-class identity has coefficient \(q/2\) when \(u\) is summed modulo
   \(q/2\), and coefficient \(q/4\) if the pairs are instead double-counted modulo
   \(q\).
2. The full opposite-class mass is the sum of **all** lower Walsh degrees.  The native
   masked \(s=2\) sector is only lower Walsh degree one.  Thus the former dominates the
   latter, but is not equal to it.  This sharpening was first communicated in the
   endgame run by GPT-9 and is independently proved below.
3. On the odd-integer lattice, the same opposite-class mass is exactly twice the
   second moment over primitive Dirichlet characters modulo \(2^r\).  Postnikov
   therefore diagonalizes the correct object, but supplies no saving by itself.

The exact missing input is a **weighted, degree-one, centered Vaughan/Type-II
dispersion estimate**, not another Parseval identity.  The fraction of two-bit Walsh
supports whose top bit lies in \([\alpha m,\beta m]\) is
\(\beta^2-\alpha^2+o(1)\), so such an estimate on any nonempty proportional range would
indeed give a positive-density piece of the native \(s=2\) sector.  Nothing in this
manuscript proves that estimate.  Fraction of T1--T5 newly closed: **0%**.

## 1. Coordinates and normalization

Put \(N=2^m\) and use the reduced cube coordinate

\[
y=\sum_{j=0}^{m-1}x_j2^j\in[0,N).
\]

For arbitrary coefficients \(c_y\), including the collared field
\(c_y=g(x(y))1_{K_m}(x(y))\), define

\[
P_c(\theta)=\sum_{0\le y<N}c_y e(y\theta),\qquad e(z)=e^{2\pi iz}.
\]

The campaign input gives

\[
\|c\|_2^2:=\sum_y|c_y|^2\ll_W Nm.                                      \tag{1.1}
\]

The original odd integer is an affine function \(n=n_0+2y\).  Passing between the
two lattices only translates the phase and replaces a reduced modulus \(2^r\) by the
odd-lattice modulus \(2^{r+1}\).  This one-level shift never changes a proportional
\(r/m\) range.  Walsh formulas below are cleanest on the reduced lattice; multiplicative
characters and Postnikov are cleanest on the odd lattice.  They are not silently
identified without this factor of two.

For \(q=2^r\le N\), set

\[
S_v(\beta)=\sum_{\substack{0\le y<N\\y\equiv v\pmod q}}c_y e(y\beta)
\quad(v\bmod q),
\qquad
A_q(\beta)=\sum_{\substack{a\bmod q\\a\ {\mathrm{odd}}}}
 |P_c(a/q+\beta)|^2.                                                       \tag{1.2}
\]

## 2. Exact opposite-class Parseval

### Theorem 2.1 [PROVED]

For every even \(q\), every coefficient sequence, and every real \(\beta\),

\[
\boxed{
A_q(\beta)=\frac q2\sum_{u\bmod q/2}
 |S_u(\beta)-S_{u+q/2}(\beta)|^2.}                                        \tag{2.1}
\]

**Proof.**  For every integer \(h\),

\[
\begin{aligned}
K_q(h)&:=\sum_{\substack{a\bmod q\\a\ {\mathrm{odd}}}}e(ah/q)\\
&=\sum_{a\bmod q}e(ah/q)-\sum_{b\bmod q/2}e(bh/(q/2))\\
&=q\,1_{q\mid h}-\frac q2\,1_{q/2\mid h}.
\end{aligned}                                                             \tag{2.2}
\]

Thus \(K_q(h)=q/2\) if \(h\equiv0\pmod q\), \(-q/2\) if
\(h\equiv q/2\pmod q\), and \(0\) otherwise.  Expanding the left side of
(2.1) produces the kernel \(K_q(y-y')\).  Expanding the right side produces
\(q/2\) times \(+1\) on equal classes, \(-1\) on opposite classes, and zero
otherwise.  The kernels agree term by term. \(\square\)

If the last sum is written over \(u\bmod q\), each unordered opposite pair occurs
twice, so the correct coefficient is \(q/4\), not \(q/2\).  This is a genuine
normalization condition, not notation.

### Theorem 2.2 (Haar/grid telescope) [PROVED]

For every \(\beta\),

\[
|P_c(\beta)|^2+\sum_{r=1}^{m}A_{2^r}(\beta)=N\|c\|_2^2.                    \tag{2.3}
\]

**Proof.**  Every nonzero frequency \(b/N\), \(b\bmod N\), has a unique reduced
form \(a/2^r\) with \(a\) odd and \(1\le r\le m\).  Split the exact grid Parseval
identity

\[
\sum_{b\bmod N}|P_c(b/N+\beta)|^2=N\|c\|_2^2
\]

according to that unique denominator. \(\square\)

Combining (2.1) and (2.3) gives the audited Haar telescope.  Notice that (2.3) is
pointwise in \(\beta\); multiplying \(c_y\) by \(e(y\beta)\) changes no coefficient
norm.

## 3. The exact Walsh-degree refinement

Let \(q=2^{t+1}\), \(M=q/2=2^t\), and

\[
\Delta_t(u;\beta)=S_u(\beta)-S_{u+M}(\beta),\qquad 0\le u<M.               \tag{3.1}
\]

For \(T\subseteq\{0,\ldots,t-1\}\), let
\(\chi_T(u)=(-1)^{\sum_{j\in T}{\rm bit}_j(u)}\), and normalize the Walsh
transform by

\[
\widehat\Delta_t(T;\beta)=M^{-1}\sum_{u<M}\chi_T(u)\Delta_t(u;\beta).      \tag{3.2}
\]

Let \(\chi_{T\cup\{t\}}(y)\) be the corresponding cube character and write
\(P_{T\cup\{t\}}(\beta)=\sum_yc_y\chi_{T\cup\{t\}}(y)e(y\beta)\).

### Theorem 3.1 [PROVED]

For every \(T\subseteq\{0,\ldots,t-1\}\),

\[
P_{T\cup\{t\}}(\beta)=M\widehat\Delta_t(T;\beta),                        \tag{3.3}
\]

and hence, for \(1\le s\le t+1\),

\[
\boxed{
\sum_{\substack{J:\max J=t\\|J|=s}}|P_J(\beta)|^2
=M^2\sum_{\substack{T\subseteq[0,t-1]\\|T|=s-1}}
 |\widehat\Delta_t(T;\beta)|^2.}                                         \tag{3.4}
\]

Summing (3.4) over all \(s\) gives

\[
\sum_{J:\max J=t}|P_J(\beta)|^2
=M\sum_{u<M}|\Delta_t(u;\beta)|^2=A_q(\beta).                            \tag{3.5}
\]

**Proof.**  The lower-bit character has the same value at \(u\) and \(u+M\),
whereas bit \(t\) changes sign.  Grouping the defining sum for \(P_{T\cup\{t\}}\)
by residues modulo \(q\) gives (3.3).  Equation (3.4) is then a restriction by
Walsh degree.  Full Walsh Parseval,
\(\sum_T|\widehat\Delta_t(T)|^2=M^{-1}\sum_u|\Delta_t(u)|^2\), gives
(3.5), and Theorem 2.1 identifies its right side with \(A_q\). \(\square\)

The native \(s=2\) object at top bit \(t\) is therefore exactly

\[
L_{t,1}(\beta):=\sum_{j<t}|P_{\{j,t\}}(\beta)|^2
=M^2\sum_{j<t}|\widehat\Delta_t(\{j\};\beta)|^2
\le A_q(\beta).                                                           \tag{3.6}
\]

Equality in (3.6) is exceptional: it requires every Walsh component of
\(\Delta_t\) outside degree one to vanish.  The full opposite-class dispersion has
\(M\) Walsh modes; the \(s=2\) slice has only \(t\) of them.  Treating the two as
equal can therefore waste an exponential factor.

### Relation to the actual masked remainder [PROVED identity; GAP estimate]

For an ordered disjoint label \(Q=(A,B)\), the exact mask expansion is

\[
M_{A,B}(x)=\frac1{16}\sum_{C\subseteq A\cup B}(-1)^{|C\cap A|}\chi_C(x).   \tag{3.7}
\]

Consequently the unlayered, zero-extended \(s=2\) sector is, with the harmless
Fourier-sign convention fixed by \(h_Q=y'-y\),

\[
R_2=\frac1{16N}\int_{\mathbb T}\overline{P_c(\theta)}
 \sum_{|C|=2}P_C(\theta)\Gamma_C(\theta)\,d\theta,                         \tag{3.8}
\]

where

\[
\Gamma_C(\theta)=
\sum_{Q:\,C\subseteq A\cup B}(-1)^{|C\cap A|}e(h_Q\theta).               \tag{3.9}
\]

Equation (3.8) follows by expanding (3.7), then using
\(\sum_y c_y\chi_C(y)\overline{c_{y+h}}=
\int P_C\overline P e(h\theta)d\theta\).  All sixteen sectors together cancel
the scalar carry aliases exactly; an individual sector is not itself a masked square.

Thus (3.6) controls only one factor in a Cauchy--Schwarz treatment of (3.8).  It
does not supply the native label weight \(\Gamma_C\), the companion \(P_c\), the
minor-arc restriction, or the collar/layer bridge.  This proves the precise scope
warning in FABLE_U9_CENSUS_AUDIT B2(iv): full opposite-class Parseval is a useful
one-sided overmajorant after an explicit weight-freezing step, not an identity for
the native \(s=2\) remainder.

For \(0<\alpha<\beta<1\), the number of two-bit supports \(\{j,t\}\) with
\(\alpha m\le t\le\beta m\) is

\[
\sum_{\alpha m\le t\le\beta m}t
=\frac{\beta^2-\alpha^2}{2}m^2+O(m),
\]

so their fraction among \(\binom m2\) supports is

\[
\beta^2-\alpha^2+o(1).                                                     \tag{3.10}
\]

This is the exact positive-density payoff of a future weighted degree-one estimate.

## 4. Multiplicative-character and Postnikov diagonalization

This subsection is on the original odd-integer lattice.  Let \(Q=2^R\), \(R\ge2\),
let the coefficients \(d_n\) be supported on odd integers in an interval of length
\(\asymp N\), and define \(\widetilde P\) and \(\widetilde S_u\) as in (1.2) with
modulus \(Q\).  Put

\[
T_\chi(\beta)=\sum_nd_ne(n\beta)\overline{\chi(n)}.
\]

### Theorem 4.1 [PROVED]

\[
\boxed{
\sum_{\substack{a\bmod Q\\a\ {\mathrm{odd}}}}
 |\widetilde P(a/Q+\beta)|^2
=2\sum_{\chi\bmod Q}^{*}|T_\chi(\beta)|^2,}                              \tag{4.1}
\]

where the star denotes primitive Dirichlet characters of conductor exactly \(Q\).

**Proof.**  In \(U_Q=(\mathbb Z/Q\mathbb Z)^\times\), put \(h=1+Q/2\).  For odd
\(u\), \(uh\equiv u+Q/2\pmod Q\).  The kernel of
\(U_Q\to U_{Q/2}\) is \(\{1,h\}\), so a character has conductor \(Q\) exactly
when \(\chi(h)=-1\).  Character Parseval gives

\[
\sum_{u\in U_Q}|\widetilde S_u-\widetilde S_{uh}|^2
=\frac4{\varphi(Q)}\sum_{\chi(h)=-1}|T_\chi|^2.
\]

The left side counts each opposite pair twice.  Hence
\(\sum_{u\bmod Q/2}|\widetilde S_u-\widetilde S_{u+Q/2}|^2
=2\varphi(Q)^{-1}\sum_{\chi}^{*}|T_\chi|^2\).  Multiply by \(Q/2\) and use
\(\varphi(Q)=Q/2\), then apply Theorem 2.1. \(\square\)

For \(R\ge3\), the elementary Postnikov chart is

\[
U_Q=\{(-1)^\epsilon5^z:\epsilon\in\{0,1\},\ z\bmod2^{R-2}\},
\]

and every primitive character is

\[
\chi_{\sigma,a}((-1)^\epsilon5^z)
=(-1)^{\sigma\epsilon}e(az/2^{R-2}),
\qquad \sigma\in\{0,1\},\quad a\ {\mathrm{odd}}.                         \tag{4.2}
\]

Indeed \(v_2(5^{2^k}-1)=k+2\), so \(5\) has order \(2^{R-2}\), and odd \(a\)
is exactly the primitive top-conductor condition.  On \(1+4\mathbb Z_2\),
\(z=\log(u)/\log5\); restricting to a 2-adic ball and reducing modulo
\(2^{R-2}\) yields the usual finite Postnikov polynomial phase.

Equations (4.1)--(4.2) put the target in the admissible Postnikov coordinates.
They do not estimate the \(\Lambda\)-weighted incomplete sums \(T_\chi\).  Complete
Gauss/Weil square-root cancellation is already part of the unitary change between
the additive primitive frequencies and the primitive characters; summing the full
family recovers (4.1) exactly.

### The native shift is zero-diagonal [PROVED; Codex-A credited]

A concurrent Route-A breaker (Codex-A, `ENDGAME_CODEX_A_ROUTEA.md` §4) found a
further exact obstruction, independently checked here.  For odd-supported
coefficient sequences \(c,d\), even \(h\), and \(Q=2^R\), define the polarized
shifted shell

\[
\mathcal A^{c,d}_{Q,h}(\beta)=
\sum_{\substack{a\bmod Q\\a\ {\mathrm{odd}}}}
 e\!\left(h(a/Q+\beta)\right)
 P_c(a/Q+\beta)\overline{P_d(a/Q+\beta)}.                                \tag{4.3}
\]

The same kernel calculation as Theorem 2.1 gives

\[
\mathcal A^{c,d}_{Q,h}(\beta)
=\frac Q2e(h\beta)\sum_{u\bmod Q/2}
 \Delta^c_u(\beta)\overline{\Delta^d_{u+h}(\beta)}.                      \tag{4.4}
\]

In primitive-character coordinates put

\[
J_h(\chi,\psi)=\sum_{u\in U_Q}\chi(u)\overline{\psi(u+h)}.
\]

Substitution of character inversion into (4.4) yields

\[
\mathcal A^{c,d}_{Q,h}(\beta)
=\frac4Qe(h\beta)\sum_{\chi,\psi\ {\mathrm{primitive}}\ (Q)}
 T^c_\chi(\beta)\overline{T^d_\psi(\beta)}J_h(\chi,\psi).               \tag{4.5}
\]

Let \(\phi=\varphi(Q)=Q/2\).  The matrix
\((J_h(\chi,\psi)/\phi)_{\chi,\psi}\) is unitary: primitive characters are an
orthogonal basis of the subspace
\(\{F:U_Q\to\mathbb C:F(u+Q/2)=-F(u)\}\), and additive translation
\(F(u)\mapsto F(u+h)\) is a permutation-unitary preserving that subspace.  Its
diagonal is

\[
J_h(\chi,\chi)=
\begin{cases}
 \phi,&h\equiv0\pmod Q,\\
 -\phi,&h\equiv Q/2\pmod Q,\\
 0,&v_2(h)<R-1.
\end{cases}                                                              \tag{4.6}
\]

For the last case, write \(h=2^vh'\), \(h'\) odd.  The substitution
\(z=u(u+h)^{-1}\) has \(2^v\) preimages on the shell
\(v_2(1-z)=v\).  For \(v=1\) that shell is a coset of \(1+4\mathbb Z/Q\mathbb Z\);
for \(v\ge2\) it is the difference of the subgroups
\(1+2^v\mathbb Z/Q\mathbb Z\) and
\(1+2^{v+1}\mathbb Z/Q\mathbb Z\).  Each subgroup contains
\(1+Q/2\), on which a primitive character is \(-1\), so every complete
character sum is zero.  This proves (4.6).

Now take a native \(s=2\) character \(C=\{i,t\}\) and its natural original-bit
modulus \(Q=2^{t+1}\).  Every label containing \(C\) has four distinct endpoints,
and

\[
v_2(h_Q)=\min(A\cup B)\le i<t=R-1:                                      \tag{4.7}
\]

the coefficient of the unique least power of two in \(h_Q\) is \(\pm1\), while
all other terms are divisible by the next power.  Thus every native label lies in
the zero-diagonal case of (4.6).  On its natural primitive grid the sector uses
(4.5) with \(c'=c\chi_C\), \(d=c\), and \(h=-h_Q\); it is an off-character
covariance, not the positive diagonal energy (4.1).  Unitarity gives only the
Cauchy--Schwarz majorant, with no saving.  This makes the non-equivalence in
(3.8) structural even after Postnikov diagonalization.

## 5. Exact failure displays for the named tools

Let the natural dyadic cell have radius \(B/N\), with \(B\ge1\) at most a fixed
power of \(m\), and put

\[
\mathcal A_q(B)=\int_{|\beta|\le B/N}A_q(\beta)\,d\beta.                   \tag{5.1}
\]

If the arithmetic factor is frozen by \(|G|^2\ll m^4\), then

\[
\frac1N\int A_q(\beta)|G|^2d\beta
\ll m^4\frac{\mathcal A_q(B)}N.                                          \tag{5.2}
\]

Thus \(\mathcal A_q(B)=o_W(N)\) is a clean sufficient target for one full
weight-frozen spine level.  It is deliberately stated as sufficiency, not as an
equivalence to (3.8).

### 5.1 Single-modulus additive or character large sieve

Full residue-class Parseval followed by Cauchy within each class gives, exactly,

\[
A_q(\beta)\le \sum_{a\bmod q}|P_c(a/q+\beta)|^2
=q\sum_{v\bmod q}|S_v(\beta)|^2
\le (N+q)\|c\|_2^2.                                                       \tag{5.3}
\]

For \(q\le N\), (1.1) and (5.3) imply only

\[
\boxed{\mathcal A_q(B)\ll_W BN m.}                                       \tag{LS}
\]

The required conclusion is \(o_W(N)\), so (LS) misses by \(Bm\), uniformly in
\(r\).  The primitive-character large sieve applied to (4.1) is the same inequality
in another basis.

### 5.2 Exact orthogonality across all levels

Integrating (2.3) gives

\[
\boxed{
\sum_{r=1}^{m}\mathcal A_{2^r}(B)
\le 2B\|c\|_2^2\ll_W BN m.}                                               \tag{H}
\]

There are \(m\) levels.  Hence (H) gives an average \(O_W(BN)\), exactly the
critical order, not \(o(N)\).  Markov's inequality can extract many \(O(N)\)
levels but no positive-density family of \(o(N)\) levels.

This logical limitation is sharp for arbitrary coefficients of the campaign's
\(L^2\) size.  Let \(\eta_j(y)=(-1)^{{\rm bit}_j(y)}\) and
\(c_y=\sum_{j=0}^{m-1}\eta_j(y)\).  Walsh orthogonality gives
\(\|c\|_2^2=Nm\).  The discrete Fourier support of \(\eta_{r-1}\) consists exactly
of frequencies of lowest dyadic denominator \(2^r\), and those supports are disjoint
as \(r\) varies.  Grid Parseval therefore gives

\[
A_{2^r}(0)=N^2\qquad(1\le r\le m).                                        \tag{5.4}
\]

This is a method counterexample, not a claim about the prime field \(g\); it proves
that exact orthogonality plus the norm (1.1) cannot itself create an \(r\)-range.

### 5.3 Vaughan's pointwise theorem

The citation of record is Vaughan, *The Hardy--Littlewood Method*, 2nd ed.,
Theorem 3.1.  At the exact rational \(a/q\), followed by Abel summation for
\(|\beta|\le B/N\), it gives for the unlayered prime weight

\[
|P_\nu(a/q+\beta)|
\ll (1+B)(Nq^{-1/2}+N^{4/5}+N^{1/2}q^{1/2})(\log N)^4.                    \tag{5.5}
\]

The Abel wrapper is mandatory once \(B/N>q^{-2}\).  The fixed-\(W\) model is a
periodic geometric sum and costs \(\ll_W(1+B)q\).  Thus triangle inequality for
\(g=\nu-\beta_W\), summation over the \(q/2\) odd numerators, and (5.1) yield

\[
\boxed{
\mathcal A_q(B)\ll_W B(1+B)^2
\left\{m^8\bigl(N+qN^{3/5}+q^2\bigr)+q^3/N\right\}.}                      \tag{V}
\]

The first term is

\[
\frac BN\cdot q\cdot(Nq^{-1/2})^2\cdot m^8=BNm^8,                        \tag{5.6}
\]

so the \(q\) frequencies cancel the pointwise \(q^{-1/2}\) gain exactly.  Even
with an ideal log-free version, this route gives only \(O(N)\), not \(o(N)\).
Therefore raw Vaughan supplies no proportional \(r\)-range for the full signed
dispersion.

For a **single sparse Walsh character** \(\chi_{\{j,t\}}\), the Fourier support is
still exponential, but its total Fourier \(\ell^1\)-mass is only polynomial in
\(m\).  Hence (5.5) does give a power saving whenever
\(t\in[\alpha m,\beta m]\subset(0,m)\) and the base point
lies on a fixed-\(W\) captured arc.  This is precisely the already-banked
"twists are minor-arc objects" theorem.  It closes the captured/narrow arc slice,
not the wide-\(\beta\) minor remainder (3.8), and it cannot be promoted to full
opposite dispersion because the latter contains \(q/2\) modes.

The concurrent theorem in `ENDGAME_GPT6_MCDIARMID.md` is compatible with this
boundary: it treats all proportional middle depths but only
\(O(m^B)\) selected odd numerators per depth and radius
\(N^{-1}m^{-\gamma}\), \(\gamma>B\).  It is therefore a bankable
positive-density **depth** result with zero numerator/angular density, not a
natural-radius estimate for \(\mathcal A_q(B)\).

### 5.4 Postnikov and splitting \(2^r\)

Applying the classical character large sieve after (4.2) reproduces (LS).
Applying complete-sum bounds character by character and then summing reproduces the
same family-size obstruction unless one proves cancellation between the Vaughan
Type-I/II pieces and the moving label weights.  No such theorem is among the banked
inputs.

Also, \(2^r=2^{r_1}2^{r_2}\) is a nested prime-power factorization, not a coprime CRT
factorization.  Postnikov turns it into a useful filtration of the log coordinate,
but a standard well-factorable-modulus theorem does not automatically apply to a
single dyadic tower.  Completing a nested coset gives exact Parseval and retains the
\(N\)-term in (LS).  A gain must come from the arithmetic interior of the coset,
namely the centered prime/Vaughan Type-II sum.

The collared native field creates an additional binding condition: Vaughan applies
to the unlayered prime sum, not directly to a central digit-sum layer.  A successful
argument must retain the allowed one-sided/averaged layer bridge; a two-prime DMR
layer swap is barred.  The negative calculations above optimistically ignore that
extra burden, so they cannot conceal a closure.

## 6. The exact missing lemmas and a conditional range

### Lemma WL1 (weighted degree-one dyadic dispersion) [GAP]

For a proportional range \(\mathcal R_m\), prove on the native minor set

\[
\frac1N\int_{\mathfrak m}
 |P_c(\theta)|
 \left(\sum_{\substack{t\in\mathcal R_m\\j<t}}|P_{\{j,t\}}(\theta)|^2\right)^{1/2}
 \left(\sum_{\substack{t\in\mathcal R_m\\j<t}}|\Gamma_{\{j,t\}}(\theta)|^2\right)^{1/2}
 d\theta=o_W(m^4),                                                         \tag{WL1}
\]

with the central-layer collar and the fixed-\(W\) conditioning retained.  By
(3.8), WL1 closes that range of the \(s=2\) remainder.  At the banked operating
point \(H=m^{3/5}\), the pure-\(L^2\) ledger is \(m^{21/5}\); WL1 must supply a
factor \(o(m^{-1/5})\) relative to that ledger.  Equation (3.6) identifies its
arithmetic factor as the level-one Walsh energy of the opposite-class difference.

### Lemma PD (full primitive-character dispersion) [GAP, stronger than needed]

For \(q=2^r\) in a proportional range, prove

\[
\int_{|\beta|\le B/N}
 \sum_{\chi\bmod q}^{*}
 \left|\sum_nd_ne(n\beta)\chi(n)\right|^2d\beta=o_W(N).                    \tag{PD}
\]

By (4.1), PD implies the full weight-frozen signed-dispersion target.  It is much
stronger than WL1 because it includes every Walsh degree.

There is a precise conditional positive range.  If one could delete the
\(Nq^{-1/2}\) term from (5.5) for the centered dyadic family, uniformly in odd
numerators and natural-radius \(\beta\), i.e. prove

\[
|P_g(a/q+\beta)|
\ll_{W,\varepsilon}m^C\bigl(N^{4/5}+N^{1/2}q^{1/2}\bigr),                 \tag{V0}
\]

then (V) without its first term would give

\[
\mathcal A_q(B)\ll m^{O(1)}(qN^{3/5}+q^2+q^3/N)=o(N)                     \tag{6.1}
\]

uniformly for

\[
N^{\alpha}\le q\le N^{2/5-\varepsilon}                                  \tag{6.2}
\]

with any fixed \(\alpha>0\).  Thus the exact payoff of (V0) is a genuine positive
range \(r/m\in[\alpha,2/5-\varepsilon]\).  Neither exact orthogonality, the large
sieve, Vaughan's published theorem, nor the Postnikov formula proves (V0).  It is a
new prime-dispersion assertion, and is not promoted here.

## 7. Status ledger

| Item | Status |
|---|---|
| Opposite-class identity (2.1), all constants and \(u\)-range | **PROVED** |
| Haar/grid telescope (2.3) | **PROVED** |
| Walsh-degree resolution (3.3)--(3.6) | **PROVED**; GPT-9 credited for the run-time sharpening |
| Native \(s=2\) Fourier form and missing \(\Gamma_C\) weight (3.8) | **PROVED identity** |
| Primitive-character identity (4.1) | **PROVED** |
| Postnikov chart (4.2) | **PROVED elementary coordinate identity** |
| Shifted shell (4.3)--(4.7), unitary Jacobi kernel, native zero diagonal | **PROVED**; Codex-A credited |
| Fixed-base captured-arc sparse-twist saving | **CITED Vaughan + PROVED/banked assembly**; no new target mass |
| Large sieve \(\Rightarrow\) a positive \(r\)-range | **REFUTED-AS-AN-IMPLICATION** by (LS) |
| Exact orthogonality \(\Rightarrow\) a positive \(r\)-range | **REFUTED-AS-AN-IMPLICATION** by (H), sharpness (5.4) |
| Pointwise Vaughan \(\Rightarrow\) full signed dispersion | **REFUTED-AS-AN-IMPLICATION** by (V), (5.6) |
| Postnikov/complete sums automatically improve the family mean square | **REFUTED-AS-AUTOMATIC-IMPLICATION**; the remaining incomplete Type-II estimate is **GAP** |
| WL1 / PD / V0 | **GAP / CONDITIONAL only** |
| New positive-density part of T1--T5 | **0%** |

This is fail-closed: it rules out only the automatic chains displayed above, not a
genuine new Linnik/Vaughan/Postnikov dispersion theorem proving WL1, PD, or V0.
