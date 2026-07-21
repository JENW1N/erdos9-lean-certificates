# ENDGAME internal subaudit — primitive projection for the dyadic spine

Date: 2026-07-21.  Scope: the narrow cached-corpus transfer audit requested for Route A.
This is not a numbered-agent claim.  It does not edit or supersede the audited ledger.
Labels below are **PROVED**, **CITED**, **CONDITIONAL**, or **GAP**.  The conclusion is
fail-closed: no proportional exponent range is closed by an already-proved admissible theorem.

## 1. Conventions

Put \(e(z)=e^{2\pi iz}\), \(X=2^d\), and let \(I=(X/2,X)\).  A coefficient field on the
odd dyadic block is written as \(c=(c_n)_{n\in I,\ n\text{ odd}}\), with

\[
 P_c(\theta)=\sum_n c_n e(n\theta),\qquad
 S_{q,v}(\beta)=\sum_{n\equiv v\pmod q}c_n e(n\beta).
\]

The harmless fixed phase between \(n=\iota_d(x)\) and the cube phase cancels in every
square.  Let \(q=2^r\), \(r\ge3\), and \(h_q=1+q/2\in(\mathbb Z/q\mathbb Z)^\times\).

## 2. Exact primitive-character projection

### Theorem 2.1 (**PROVED**)

For every complex field \(c\) and every real \(\beta\),

\[
 \boxed{
 \sum_{v\bmod q/2}|S_{q,v}(\beta)-S_{q,v+q/2}(\beta)|^2
 =\frac4q\sum_{\substack{\chi\ ({\rm mod}\ q)\\ \chi\ {\rm primitive}}}
 \left|\sum_n c_n\overline{\chi(n)}e(n\beta)\right|^2.}
 \tag{2.1}
\]

Consequently,

\[
 \boxed{
 \sum_{\substack{a\bmod q\\a\ {\rm odd}}}|P_c(a/q+\beta)|^2
 =2\sum_{\chi\ ({\rm mod}\ q)}^{\!*}
 \left|\sum_n c_n\overline{\chi(n)}e(n\beta)\right|^2.}
 \tag{2.2}
\]

Here \(\sum^*\) means primitive characters of exact conductor \(q\).

**Proof.** On the unit group \(U_q\), multiplication by \(h_q\) sends an odd residue
\(v\) to \(v+q/2\), because \(v(q/2)\equiv q/2\pmod q\).  A character modulo \(q\)
satisfies \(\chi(h_q)=-1\) exactly when it does not factor through reduction modulo
\(q/2\), hence exactly when its conductor is \(q\).  For
\(T_v=S_{q,v}(\beta)\), Fourier transform on \(U_q\) gives

\[
 \widehat{(T-T\circ h_q)}(\chi)=(1-\chi(h_q))\widehat T(\chi).
\]

Parseval, followed by dividing by two because the sum over all \(v\in U_q\) counts each
opposite pair twice, gives

\[
 \sum_{v\bmod q/2}|T_v-T_{v+q/2}|^2
 =\frac{2}{\varphi(q)}\sum_{\chi(h_q)=-1}|\widehat T(\chi)|^2
 =\frac4q\sum_\chi^*|\widehat T(\chi)|^2.
\]

For (2.2), expand the left side and use

\[
 \sum_{a\bmod q,\ a\ {\rm odd}}e(a t/q)
 =\begin{cases}q/2,&q\mid t,\\-q/2,&q/2\parallel t,\\0,&q/2\nmid t.
 \end{cases}
\]

This is \((q/2)\) times the opposite-pair square in (2.1).  ∎

### Corollary 2.2: exact Postnikov coordinates (**PROVED**)

Write \(N=2^{r-2}\).  Every odd residue has a unique representation
\(n=(-1)^\delta5^b\pmod q\), with \(\delta\in\{0,1\}\) and \(b\in\mathbb Z/N\mathbb Z\).
All primitive characters are

\[
 \chi_{\sigma,A}((-1)^\delta5^b)=(-1)^{\sigma\delta}e(Ab/N),
 \quad \sigma\in\{0,1\},\quad A\bmod N\text{ odd}.
 \tag{2.3}
\]

Thus (2.1) is literally the mean square over the pairs \((\sigma,A)\), with
\(\sigma\in\{0,1\}\) and \(A\) odd; no characters are missing and no imprimitive
characters are present.  On \(1+4\mathbb Z_2\),
after absorbing the fixed odd unit \(\log_2(5)/4\) into \(A\),

\[
 \chi_{\sigma,A}(1+4z)
 =e\!\left(\frac{A}{N}\left(z-2z^2+\frac{16}{3}z^3-\cdots\right)\right).
 \tag{2.4}
\]

Modulo \(N\), the series truncates to a genuine polynomial (degree \(\le r\) is a safe
uniform choice), since the coefficient of \(z^k\) has 2-adic valuation
\(2(k-1)-v_2(k)\).  Formula (2.4) is the precise Postnikov interface; it is an identity,
not yet cancellation against primes.

## 3. The exact natural-radius comb

Let

\[
 w_X(\beta)=(1-X|\beta|)_+,
 \qquad
 \widehat w_X(t)=\frac1X\left(\frac{\sin(\pi t/X)}{\pi t/X}\right)^2,
\]

and define the primitive energy

\[
 \mathcal E_q(c)=\sum_\chi^*\int_{-1/X}^{1/X}w_X(\beta)
 \left|\sum_n c_n\overline{\chi(n)}e(n\beta)\right|^2d\beta.
 \tag{3.1}
\]

### Theorem 3.1 (**PROVED**)

With \(C_c(t)=\sum_{n-m=t}c_n\overline{c_m}\),

\[
 \boxed{
 \mathcal E_q(c)=\frac q4\sum_{k\in\mathbb Z}(-1)^k
 \widehat w_X(qk/2)C_c(qk/2).}
 \tag{3.2}
\]

Moreover the natural-radius signed dispersion and additive-spine mass are exactly

\[
 \int w_X(\beta)\sum_{v\bmod q/2}|S_{q,v}-S_{q,v+q/2}|^2d\beta
 =\frac4q\mathcal E_q(c),
 \tag{3.3}
\]

\[
 \sum_{a\ {\rm odd}}\int w_X(\beta)|P_c(a/q+\beta)|^2d\beta
 =2\mathcal E_q(c).
 \tag{3.4}
\]

**Proof.** Primitive orthogonality from (2.3) is

\[
 \sum_\chi^*\overline{\chi(n)}\chi(m)
 =\frac q4\bigl(1_{n\equiv m\ (q)}-1_{n\equiv m+q/2\ (q)}\bigr).
\]

Expand (3.1), integrate the additive phase, and put \(n-m=(q/2)k\).  The two congruence
classes give the sign \((-1)^k\), proving (3.2).  Equations (3.3)–(3.4) are the integrated
forms of Theorem 2.1.  ∎

### Corollary 3.2: the diagonal is harmless on every fixed sub-full range (**PROVED**)

The \(k=0\) term is

\[
 \mathcal E_q^{\rm diag}(c)=\frac{q}{4X}\sum_n|c_n|^2.
 \tag{3.5}
\]

For the ENDGAME field, \(\sum|g|^2\ll_W Xm\), hence
\(\mathcal E_q^{\rm diag}(g)\ll_W qm\).  Uniformly for any fixed \(c_0<1\), any
\(A>0\), and all \(q\le X^{c_0}\), this is \(o_{W,A}(Xm^{-A})\).  Therefore the
proportional-depth problem is entirely the off-diagonal alternating comb in (3.2), not
the diagonal.

## 4. Model and prime powers can be removed throughout \(r\le c_0m\), \(c_0<1\)

Regard \(\Lambda/2\) as a coefficient field on \(I\), extended by zero outside the odd
support, and use the Hilbert norm \(\|c\|_{q,X}^2=\mathcal E_q(c)\).

### Theorem 4.1 (**PROVED**)

For every fixed odd squarefree \(W\),

\[
 \left\|g-\frac12\Lambda1_I\right\|_{q,X}^2
 \ll_W qm^4+\frac{q^2m^2}{X}.
 \tag{4.1}
\]

Consequently, for fixed \(0<\varepsilon<c_0<1\), uniformly in
\(\varepsilon m\le r\le c_0m\),

\[
 \mathcal E_{2^r}(g)=o(X)\quad\Longleftrightarrow\quad
 \mathcal E_{2^r}(\Lambda1_I)=o(X).
 \tag{4.2}
\]

The same equivalence holds with any fixed power of \(m\) inserted in the little-oh.

**Proof.** The difference between \(\nu\) and \(\Lambda/2\) is supported on prime powers
\(p^k\in I\), \(k\ge2\), and its \(\ell^1\)-norm is \(O(\sqrt X\,m^2)\) by the elementary
bound \(\sum_{k\ge2}\sum_{p\le X^{1/k}}\log p\ll\sqrt X\,m^2\).  Since there are \(q/4\)
primitive characters and \(\int w_X=1/X\), its primitive energy is \(O(qm^4)\).

For the model, expand the fixed \(W\)-periodic field \(\beta_W\) into its finite Fourier
series modulo \(W\).  For primitive \(\chi\pmod q\), each periodic sequence
\(\chi(n)e(kn/W)\) has period \(qW\), mean zero, and every nonzero discrete Fourier
coefficient has modulus at most \(W\sqrt q\): under CRT it is a primitive Gauss sum
modulo \(q\), of modulus \(\sqrt q\), times a sum modulo \(W\).  Fourier completion gives
partial sums \(O_W(\sqrt q\log q)\).  Partial summation preserves this bound up to a fixed
factor for \(|\beta|\le1/X\).  Hence

\[
 \sup_{|\beta|\le1/X}\left|\sum_{n\in I}\beta_W(n)\overline{\chi(n)}e(n\beta)\right|
 \ll_W\sqrt q\,m,
\]

and its primitive energy is \(O_W(q^2m^2/X)\).  The Hilbert-space triangle inequality
proves (4.1).  When \(q\le X^{c_0}\), the right side is
\(o_A(Xm^{-A})\) for every fixed \(A\), which gives (4.2).  ∎

### Exact remaining lemma (**GAP**)

For any fixed \(0<\varepsilon<c_0<1\), the admissible prime-side statement is

\[
 \boxed{
 \sup_{\varepsilon m\le r\le c_0m}
 \sum_{\chi\ ({\rm mod}\ 2^r)}^*\int_{-1/X}^{1/X}w_X(\beta)
 \left|\sum_{n\in I}\Lambda(n)\overline{\chi(n)}e(n\beta)\right|^2d\beta=o(X).}
 \tag{PVE}_{\varepsilon,c_0}
\]

By (2.1)–(4.2), this is precisely an \(o(1)\)-relative saving for the smoothed signed
opposite-class dispersion after the harmless model/prime-power/diagonal terms are removed.
It also suffices for the unmasked spine factor at that level, since
\(|G(\theta)|^2\le\binom m2^2<m^4/4\) and (3.4) then gives \(o(Xm^4)\).
This is a condition for the full primitive/opposite-class completion.  It is
sufficient for that unmasked levelwise bound, but it is not an equivalent
formulation of the native sparse, census-weighted masked ENDGAME sector.

## 5. Two exact obstructions to a formal Postnikov/Vaughan transfer

### 5.1 Soft and additive-prime estimates miss the normalization (**PROVED/CITED**)

For \(q\le X^{c_0}\), the natural arcs are disjoint.  Equations (3.4) and full-circle
Parseval give the unconditional soft bound

\[
 \mathcal E_q(g)\le\frac12\sum_n|g_n|^2\ll_W Xm,
 \tag{5.1}
\]

which misses \((\mathrm{PVE})\) by exactly one power of \(m\).  The banked Vaughan bound
for each additive prime sum at \(a/q+\beta\) is **CITED** from Vaughan, *The
Hardy–Littlewood Method*, 2nd ed., Theorem 3.1, in the audited form recorded in
`FABLE_U8_VERDICT.md` §3.  In the \(Xq^{-1/2}\) branch, summing \(q/2\) centers and
integrating radius \(X^{-1}\) cancels the factor \(q\) exactly, leaving \(X\) times
logarithmic losses before the kernel.  This is the audited wall W15-SPINE-POINTWISE
(`FABLE_U5_TOOLS_AUDIT.md`, W15).  Thus additive Vaughan does not imply
\((\mathrm{PVE})\).

Expanding a primitive multiplicative character by its Gauss sum does not change this:
triangle inequality loses \(\sqrt q\), while Cauchy–Schwarz returns the additive second
moment in (2.2), hence is circular.

### 5.2 Type-II coefficient-envelope methods cannot give little-oh (**PROVED**)

Fix one primitive \(\chi_0\pmod q\).  Choose fixed positive-length intervals
\(\mathcal M,\mathcal N\asymp\sqrt X\) of odd integers such that every
\(mn\in[X/2,3X/4]\), and put

\[
 a_m=\overline{\chi_0(m)}1_{m\in\mathcal M},\qquad
 b_n=\overline{\chi_0(n)}1_{n\in\mathcal N}.
\]

These coefficients obey \(|a_m|,|b_n|\le1\).  For \(\chi=\chi_0\), the multiplicative
twist cancels identically, so on \(|\beta|\le1/(200X)\) the phases \(e(mn\beta)\) lie in
a fixed arc and

\[
 \left|\sum_{m,n}a_mb_n\chi_0(mn)e(mn\beta)\right|\gg|\mathcal M||\mathcal N|\gg X.
\]

The contribution of this one primitive character to the natural-radius energy is
\(\gg X\).  Therefore no Vaughan Type-II estimate using only interval support and
divisor/size envelopes for the coefficients can prove \(o(X)\).  A successful proof must
use the arithmetic of the actual Heath-Brown/Vaughan coefficients; the Postnikov identity
alone does not distinguish them from this saturating field.

Opening \(\Lambda\) makes this obstruction concrete: character orthogonality turns the
Type-II second moment into the congruence-proximity energy

\[
 m_1n_1\equiv m_2n_2\pmod{2^r},\qquad
 |m_1n_1-m_2n_2|\ll X,
\]

or, after grouping the difference, correlations at
\(m_1n_1-m_2n_2=2^{r-1}k\) with the alternating sign in (3.2).  Cancellation in this
actual-coefficient energy is the missing arithmetic lemma, not a complete polynomial sum.

## 6. Exact binary-shift audit

Let \(G(\theta)=\sum_{|A|=2}e(S_A\theta)\), \(S_A=\sum_{a\in A}2^a\), with
\(A\subset\{1,\dots,m\}\).  Put

\[
 E_r(m)=\#\{(A,B):|A|=|B|=2,\ S_A\equiv S_B\pmod{2^r}\}.
\]

### Theorem 6.1 (**PROVED**)

For \(H=m-r+1\ge2\),

\[
 E_r(m)=\binom H2^2+(r-1)H^2+\binom{r-1}{2},
 \tag{6.1}
\]

and

\[
 \frac1{2^{r-1}}\sum_{a\bmod2^r,\ a\ {\rm odd}}|G(a/2^r)|^2
 =2E_r(m)-E_{r-1}(m).
 \tag{6.2}
\]

**Proof.** A two-set has residue type: both exponents at least \(r\) (residue zero,
multiplicity \(\binom H2\)); exactly one exponent below \(r\) (one residue for each of
the \(r-1\) low exponents, multiplicity \(H\)); or both below \(r\) (distinct binary
weight-two residues, multiplicity one).  Summing squared multiplicities gives (6.1).
Full orthogonality at level \(r\), minus the even numerators (the level \(r-1\) grid),
gives (6.2).  ∎

Uniformly for \(r=\alpha m+O(1)\), \(0<\alpha<1\),

\[
 2E_r-E_{r-1}=\left(\frac{(1-\alpha)^4}{4}+o(1)\right)m^4.
 \tag{6.3}
\]

In particular, throughout \(\varepsilon m\le r\le c_0m\) with \(c_0<1\), the center
kernel has average at least \(((1-c_0)^4/4+o(1))m^4\).  Hence exact binary-shift data do
not make any proportional-depth interval subcritical by a separate-norm estimate; a joint
prime/kernel dispersion estimate is necessary.  This is consistent with, and independently
re-proves the relevant formulas of `FABLE_U9_CENSUS_AUDIT.md` B1.

## 7. Cached-corpus transfer verdict

### Audit finding (**CITED to the named workspace records; fail-closed**)

No already-**PROVED**, L-function-free theorem in the cached workspace proves
\((\mathrm{PVE})_{\varepsilon,c_0}\) for any nonempty fixed proportional range.

1. `FABLE_U8_VERDICT.md` §6, Strike 1 names the natural-radius signed paired-class
   dispersion as the remaining gap, including the upper-half levels and the
   narrow-to-natural-radius upgrade.
2. `FABLE_U6_TOOLKIT_AUDIT.md` §4 proves the Haar/paired-class identity but grades uniform
   proportional-depth Lemma DV **GAP**.  `FABLE_U6_SECTOR_AUDIT.md` §3 verifies Leung's
   literature frame: individual large-modulus prime variance is open, with the cited
   moment theorems conditional on a uniform prime-tuple conjecture.
3. `PHASE2II_BLUEPRINT.md` §3.2 grades only the Type-I Postnikov/Korobov lane
   **PROVED-route**, explicitly not line-by-line at the required normalization.  Its §3.3
   turns Type II into the progression-constrained additive-divisor correlation
   \(ADC_{j,s}\), and §3.4 grades the needed 2-adic multiplicative-energy/VMVT lemma open.
   This is the same obstruction displayed in §5.2 above.
4. `SQUAD_B3_DIGITAL_CLOSURE.md` Theorem B3-1 gives a tower range below
   \(X^{5/12-\eta}\), but its proof explicitly consumes Iwaniec's zero-free region and
   Huxley–Jutila zero density.  It is inadmissible under the ENDGAME no-L-functions rule.
5. The banked Vaughan theorem in `FABLE_U8_MIDDLEBOX_AUDIT.md` kills Walsh twists after
   they move fixed major arcs to middle *additive* denominators.  It does not estimate the
   primitive multiplicative-character energy (PVE) on the natural dyadic spine.
6. The remaining Postnikov files prove complete sums, short unweighted character sums,
   conductor-drop kernels, or central \(L\)-moments.  None has a \(\Lambda\)-weighted
   Type-II hypothesis matching (PVE); transferring them would cross precisely the gap in
   §5.2 (and several central-moment results also consume L-functions).

## 8. Bankable conclusion

- **PROVED:** opposite residue classes modulo \(2^r\) are exactly the primitive-character
  projector, with constants \(4/q\) and \(2\) in (2.1)–(2.2).
- **PROVED:** at natural radius the projector is exactly the alternating correlation comb
  (3.2); for every fixed \(r\le c_0m< m\), its diagonal, the model, and prime powers are
  super-polynomially negligible relative to the required \(X\) scale.
- **PROVED:** for this full primitive-completion reduction, the sole remaining
  admissible statement is the prime primitive energy (PVE),
  and coefficient-envelope Type-II arguments have an exact \(\gg X\) saturating witness.
- **PROVED:** the binary kernel retains critical \(\asymp m^4\) energy at every
  proportional depth bounded away from \(m\).
- **GAP:** (PVE) itself.  **Closed fraction/range: 0.**  No cached admissible theorem closes
  even one fixed positive-length interval of exponents; the reduction is uniform for every
  \([\varepsilon m,c_0m]\) with \(0<\varepsilon<c_0<1\).

Verification only: `ENDGAME_GPT2_check_primitive_projection.py` checks (2.1), (2.2),
(3.2), (6.1), and (6.2) at \(q=8,16,32,64\) and several \((m,r)\); numerics do not replace
the proofs above.
