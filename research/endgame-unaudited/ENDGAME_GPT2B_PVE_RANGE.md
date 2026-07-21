# ENDGAME Route-A appendix — elementary PVE range ledger

Date: 2026-07-21.  Scope: E9-END(c), continuing from
ENDGAME_GPT2_POSTNIKOV.md.  This appendix keeps the signed \(q/2\)-subtraction
exact and tests only elementary Vaughan, character-completion, Cauchy, and
fixed-modulus large-sieve estimates.  It uses no \(L\)-functions, zero-free
regions, or zero-density input.

Every substantive assertion is labelled **PROVED**, **CITED**,
**CONDITIONAL**, or **GAP**.  The verdict is about this elementary proof
package; it is not a negative theorem about the actual prime energy.

## 1. Result

### Range verdict (**PROVED for the stated elementary package**)

Put \(X=2^d\), \(q=2^r=X^{\alpha+o(1)}\), and let
\(0<\alpha<1\) be fixed.  After Vaughan decomposition:

1. the displayed character-completion estimate for a Type-I block
   with outer length \(D=X^{\delta+o(1)}\) is power-saving precisely
   in the range \(\delta+\alpha<1\);
2. the exact signed fixed-modulus Cauchy bound for a divisor-bounded
   Type-II block is of power size \(X^1\), for every
   \(0<\alpha<1\);
3. that exponent \(1\) is sharp for the coefficient-envelope method:
   one primitive-character-aligned Type-II field contributes
   \(\gg X\), and the signed \(q/2\)-subtraction reinforces rather than
   cancels it.

Consequently no choice of Vaughan parameters proves
\[
 \mathcal E_q(\Lambda 1_I)=o(X)
 \tag{1.1}
\]
on even one nonempty proportional interval of \(r\) by these elementary
estimates.  The closed fraction/range is therefore
\[
 \boxed{0.}
 \tag{1.2}
\]

The actual assertion (1.1) remains **GAP**.  The proof below establishes
that direct completion and coefficient-envelope Cauchy cannot establish it.

## 2. Exact signed Cauchy inequality

Let \(I=(X/2,X)\), let \(c\) be supported on the odd integers in \(I\),
and put
\[
 C_a(\beta)=\sum_{\substack{n\in I\\n\equiv a\pmod q}}
 c_n e(n\beta),\qquad
 w_X(\beta)=(1-X|\beta|)_+ .
\]
For \(q=2^r\), \(r\ge3\), define
\[
 \mathcal E_q(c)=
 \sum_{\chi\ ({\rm mod}\ q)}^*
 \int w_X(\beta)
 \left|\sum_n c_n\overline{\chi(n)}e(n\beta)\right|^2\,d\beta .
 \tag{2.1}
\]

### Lemma 2.1 (**PROVED**)

At every real \(\beta\),
\[
 \boxed{
 \sum_\chi^*
 \left|\sum_n c_n\overline{\chi(n)}e(n\beta)\right|^2
 =\frac q4\sum_{a\bmod q/2}
 |C_a(\beta)-C_{a+q/2}(\beta)|^2 .}
 \tag{2.2}
\]
Moreover,
\[
 \boxed{
 \mathcal E_q(c)
 \le \frac14\left(1+\frac qX\right)\sum_n|c_n|^2 .}
 \tag{2.3}
\]

**Proof.**  Equation (2.2) is Theorem 2.1 of
ENDGAME_GPT2_POSTNIKOV.md, with its constants left unchanged.  For a
fixed \(a\bmod q/2\), the signed difference in (2.2) is one sum over the
single residue class \(a\bmod q/2\), with signs alternating between its
two lifts modulo \(q\).  Since \(I\) has length \(X/2\), that class
contains at most \(X/q+1\) integers.  Cauchy therefore gives
\[
 |C_a-C_{a+q/2}|^2
 \le \left(\frac Xq+1\right)
 \sum_{\substack{n\in I\\n\equiv a\pmod {q/2}}}|c_n|^2 .
 \tag{2.4}
\]
Sum over \(a\), multiply by \(q/4\), and use
\(\int w_X=1/X\).  This proves (2.3).  Notice that the minus sign was
retained through (2.4); it was not replaced by two unrelated progression
norms.  ∎

### Corollary 2.2: fixed-modulus Type-II ceiling (**PROVED**)

Suppose
\[
 c_k=1_I(k)\sum_{mn=k}a_m b_n
 \tag{2.5}
\]
is one dyadic bilinear block and the coefficients have any fixed
divisor/logarithmic envelope.  Then, for some fixed \(K\),
\[
 \sum_k|c_k|^2\ll X(\log X)^K
 \quad\hbox{and}\quad
 \mathcal E_q(c)\ll X(\log X)^K
 \tag{2.6}
\]
uniformly for \(q\le X\).

**Proof.**  If, for example,
\(|a_m|\ll(\log X)^A\tau_{J_1}(m)\) and
\(|b_n|\ll(\log X)^B\tau_{J_2}(n)\), then convolution gives
\[
 |c_k|\ll(\log X)^{A+B}\tau_{J_1+J_2}(k).
\]
Thus a fixed divisor envelope in (2.5) gives
\(|c_k|\ll(\log X)^A\tau_J(k)\) for fixed \(A,J\).  The elementary
fixed-divisor moment estimate
\[
 \sum_{k\le X}\tau_J(k)^2\ll_J X(\log X)^{K_J}
 \tag{2.7}
\]
can be seen without analytic continuation: at each prime power, a pair
of \(J\)-part compositions injects, via its row and column sums, into a
\(J^2\)-part composition, so
\(\tau_J(k)^2\le\tau_{J^2}(k)\).  Finally,
\[
 \sum_{k\le X}\tau_L(k)
 \le X\left(\sum_{a\le X}\frac1a\right)^{L-1}
 \ll_L X(\log X)^{L-1}.
\]
Thus the first bound in (2.6) holds after enlarging \(K\).
Lemma 2.1 gives the second.  No distribution theorem for primes is
used.  ∎

In power notation, (2.6) has exponent
\[
 B_{\rm II}^{\rm Cauchy}(\alpha)=1
 \qquad(0<\alpha<1).
 \tag{2.8}
\]
Polylogarithmic factors cannot turn this into the required \(o(X)\).

## 3. Elementary completion for Type I

Consider a dyadic Type-I block with \(d\asymp D\):
\[
 T_{\chi,D}(\beta)=
 \sum_{\substack{d\asymp D\\d\ {\rm odd}}}
 \lambda_d\overline{\chi(d)}
 \sum_{dn\in I}p_d(n)\overline{\chi(n)}e(dn\beta),
 \tag{3.1}
\]
where \(|\lambda_d|\ll(\log X)^A\), and \(p_d\) is \(1\), a fixed
power of a logarithm, or a partial-summation equivalent of these
standard Vaughan Type-I weights.

Set
\[
 \mathcal E_{q,D}:=
 \sum_\chi^*\int w_X(\beta)|T_{\chi,D}(\beta)|^2\,d\beta .
\]

### Lemma 3.1 (**PROVED**)

Uniformly for primitive \(\chi\pmod q\) and \(|\beta|\le1/X\),
\[
 |T_{\chi,D}(\beta)|
 \ll D\sqrt q\,(\log X)^K,
 \tag{3.2}
\]
and hence
\[
 \boxed{
 \mathcal E_{q,D}
 \ll \frac{D^2q^2}{X}(\log X)^K .}
 \tag{3.3}
\]

**Proof.**  Finite Fourier completion of a primitive character gives
\[
 \sup_y\left|\sum_{n\le y}\chi(n)\right|
 \ll \sqrt q\log q .
 \tag{3.4}
\]
Indeed, expand a truncated interval modulo \(q\), use that every
primitive Gauss sum has modulus \(\sqrt q\), and bound the nonzero
Fourier coefficients of an interval by
\(\min(y,\|h/q\|^{-1})\); their total is \(O(q\log q)\), while the
Fourier normalization is \(q^{-1}\).  This is the elementary
Pólya--Vinogradov completion argument.

For a fixed \(d\), the inner interval in (3.1) has length \(O(X/d)\).
Partial summation against \(e(dn\beta)\) costs
\[
 1+|d\beta|(X/d)\le2,
 \]
and logarithmic weights cost only another fixed power of \(\log X\).
Thus every inner sum is
\(O(\sqrt q(\log X)^K)\).  Triangle inequality over \(d\asymp D\)
proves (3.2).  There are \(q/4\) primitive characters modulo \(q\),
and \(\int w_X=1/X\); squaring (3.2) proves (3.3).  ∎

Write \(D=X^{\delta+o(1)}\) and \(q=X^{\alpha+o(1)}\).  Combining
(3.3) with the signed Cauchy ceiling (2.3), the elementary power ledger
for a Type-I block is
\[
 B_{\rm I}^{\rm elem}(\delta,\alpha)
 =\min\{1,\ 2\delta+2\alpha-1\}.
 \tag{3.5}
\]
In particular,
\[
 \mathcal E_{q,D}=o(X)
 \quad\hbox{whenever}\quad
 \boxed{\delta+\alpha<1}.
 \tag{3.6}
\]
At \(\delta+\alpha=1\), (3.3) is only \(X\) times logarithms and gives
no little-oh saving.  For \(\delta+\alpha>1\), signed Cauchy caps the
power exponent at the same critical value \(1\), again without a
little-oh.

## 4. Vaughan parameter trichotomy

For \(n>V\), the following form of Vaughan's identity is exact:
\[
 \begin{aligned}
 \Lambda(n)
 ={}&\sum_{\substack{d\mid n\\d\le U}}\mu(d)\log(n/d)\\
 &-\sum_{\substack{dm\mid n\\d\le U,\ m\le V}}
       \mu(d)\Lambda(m)
 +\sum_{\substack{dm\mid n\\d>U,\ m>V}}
       \mu(d)\Lambda(m).
 \end{aligned}
 \tag{4.1}
\]

This is **PROVED** directly by writing
\(\log(n/d)=\sum_{m\mid n/d}\Lambda(m)\).  The first two lines of the
right side leave the terms with \(d\le U,m>V\); the last line adds
those with \(d>U,m>V\).  The unrestricted sum over \(d\), for each
\(m\le V<n\), vanishes by
\(\sum_{d\mid n/m}\mu(d)=0\).  What remains is \(\Lambda(n)\).

Let
\[
 U=X^{u+o(1)},\qquad V=X^{v+o(1)},\qquad u,v>0.
 \tag{4.2}
\]
We restrict to the standard nontrivial parameter range
\(0<u,v<1\), so \(n>V\) throughout \(I\) for all sufficiently large
\(X\).  Choices with \(u\ge1\) or \(v\ge1\) already contain a
full-length Type-I range and do not improve the ledger.
After grouping divisors dyadically, (4.1) produces:

- Type I-A with outer exponent \(\delta\le u\);
- Type I-B, after combining \(d m\), with
  \(\delta\le\min(u+v,1)\);
- Type II with two factors larger than \(U\) and \(V\).

For the last item, write \(n=d\ell\) with \(\ell=mk\).  Its second
coefficient is
\[
 b_\ell=\sum_{\substack{m\mid\ell\\m>V}}\Lambda(m),
\]
so \(d>U\), \(\ell>V\), and \(|b_\ell|\le\log\ell\).  Thus it is
exactly a divisor/logarithmic-envelope bilinear block of the kind
covered by Corollary 2.2.

Thus the displayed completion estimate closes every Type-I piece at a fixed
\(\alpha\) only under the strongest condition
\[
 u+v+\alpha<1.
 \tag{4.3}
\]

### Proposition 4.1 (**PROVED**)

For every fixed \(0<\alpha<1\), the direct
Vaughan/completion/Cauchy package has the following exhaustive
parameter trichotomy.

1. If \(u+v<1-\alpha\), all Type-I pieces are power-saving, but a
   Type-II aspect remains and (2.8) is critical.
2. If \(1-\alpha\le u+v<1\), the Type-I-B completion is already
   critical or worse, and a Type-II aspect also remains.
3. If \(u+v\ge1\), choosing \(UV\ge X\) can make the Type-II term
   empty, since \(dm>UV\ge X\).  But Type I-B then reaches outer
   exponent \(1\), and (3.3) has raw exponent
   \[
   2(1)+2\alpha-1=1+2\alpha>1.
   \tag{4.4}
   \]
   The signed Cauchy fallback is only critical.

**Proof.**  The Type-I statements are (3.5)--(3.6).  If \(u+v<1\),
there is an exponent
\[
 u<\mu<1-v.
 \tag{4.5}
\]
A dyadic Type-II block with factors of sizes
\(X^\mu\) and \(X^{1-\mu}\) is therefore allowed by the support
conditions \(d>U,m>V\).  Its coefficient-envelope estimate is (2.8).
If \(u+v\ge1\), the Type-II support can be removed only at the cost
described in (4.4).  These cases cover all \(u,v\).  ∎

For the standard choice \(u=v=1/3\), the raw exponent table is:

| Vaughan piece | outer exponent | completion/Cauchy exponent | power-saving range |
|---|---:|---:|---:|
| Type I-A | \(1/3\) | \(\min(1,\,2\alpha-1/3)\) | \(\alpha<2/3\) |
| Type I-B | \(2/3\) | \(\min(1,\,2\alpha+1/3)\) | \(\alpha<1/3\) |
| Type II | all aspects | \(1\) | none |

The table also shows why the familiar apparent boundary
\(\alpha=1/3\) is not a closed range: below it both Type-I rows save a
power, but the Type-II row remains exactly at \(X\).

There is no hidden loss from fixing the same Vaughan parameters on a
whole interval.  Given any \(c<1\), choose
\[
 u=v=\frac{1-c}{4}.
 \tag{4.6}
\]
For every \(\alpha\le c\), the worst Type-I-B raw exponent is
\[
 2(u+v)+2c-1=c<1.
 \tag{4.7}
\]
Hence Type I is uniformly harmless on every fixed sub-full range.
The obstruction is solely the still-present Type-II sector.

## 5. Sharp primitive-aligned Type-II witness

The next construction proves that the exponent \(1\) in (2.8) is not
an artifact of discarding the signed \(q/2\)-subtraction.

### Proposition 5.1 (**PROVED**)

Fix \(q=2^r\), \(r\ge3\), a primitive character
\(\chi_0\pmod q\), and a fixed aspect \(0<\mu<1\).  There are
odd intervals \(\mathcal M,\mathcal N\), with
\[
 |\mathcal M|\asymp X^\mu,\qquad
 |\mathcal N|\asymp X^{1-\mu},\qquad
 mn\in[3X/5,\,2X/3]\subset I,
 \tag{5.1}
\]
and coefficients \(|a_m|,|b_n|\le1\), for which
\[
 \sum_{\chi\ ({\rm mod}\ q)}^*
 \int w_X(\beta)
 \left|\sum_{m\in\mathcal M}\sum_{n\in\mathcal N}
 a_m b_n\overline{\chi(mn)}e(mn\beta)\right|^2d\beta
 \gg X .
 \tag{5.2}
\]
The implied constant is absolute once the relative interval lengths
are fixed, and is independent of \(q\).

**Proof.**  Choose a small fixed \(\eta>0\), let
\(\mathcal M\) be the odd integers in
\([X^\mu,(1+\eta)X^\mu]\), and let \(\mathcal N\) be the odd integers
in
\([(3/5)X^{1-\mu},(3/5)(1+\eta)X^{1-\mu}]\).
Taking, for example, \(\eta=1/100\) makes (5.1) valid for all
sufficiently large \(X\).  Put
\[
 a_m=\chi_0(m),\qquad b_n=\chi_0(n).
 \tag{5.3}
\]
For the single character \(\chi=\chi_0\), the multiplicative phase
cancels exactly:
\[
 a_m b_n\overline{\chi_0(mn)}=1.
 \tag{5.4}
\]
On \(|\beta|\le1/(100X)\), all phases \(e(mn\beta)\) lie in one fixed
short arc about \(1\).  Therefore the inner double sum has modulus
\(\gg|\mathcal M||\mathcal N|\gg X\).  Also \(w_X(\beta)\ge99/100\)
there.  The contribution of this one primitive character is
\[
 \gg \frac1X
 |\mathcal M|^2|\mathcal N|^2\gg X,
 \]
which proves (5.2).  ∎

If \(u+v<1\), choose the aspect in (4.5).  Then the same witness lies
inside the surviving Type-II size ranges \(m>U,n>V\).

To see the sign explicitly, aggregate (5.3) by products:
\[
 c_k=\sum_{mn=k}a_mb_n=\chi_0(k)R(k),\qquad R(k)\ge0.
 \tag{5.5}
\]
For every odd \(a\), primitivity gives
\(\chi_0(a+q/2)=-\chi_0(a)\).  Consequently the signed class
difference in (2.2) is
\[
 C_a-C_{a+q/2}
 =\chi_0(a)\left(
 \sum_{k\equiv a\ (q)}R(k)e(k\beta)
 +\sum_{k\equiv a+q/2\ (q)}R(k)e(k\beta)
 \right).
 \tag{5.6}
\]
Thus the exact subtraction becomes a plus sign for the aligned field.
It cannot supply a generic power saving.

Proposition 5.1 does **not** say that the actual Vaughan Type-II
coefficients equal (5.3), nor that (1.1) is false.  It proves the
narrower and needed methodological statement: any estimate whose
hypotheses use only dyadic support, coefficient size, and fixed
divisor/logarithmic envelopes cannot improve (2.8) to \(o(X)\).
An admissible closure must exploit arithmetic special to the actual
\(\mu\)- and \(\Lambda\)-derived coefficients, or cancellation
between blocks that direct triangle/Cauchy discards.

## 6. Where the elementary currencies are spent

The loss can be located without suppressing any sign.

1. **Type I — PROVED:** complete the unweighted character in the long
   inner variable.  This spends \(\sqrt q\) per character sum,
   triangle over \(D\) outer coefficients spends \(D\), the \(q/4\)
   primitive characters spend another factor \(q\) after squaring,
   and the natural arc returns \(X^{-1}\).  The result is
   \(D^2q^2/X\).
2. **Type II — PROVED:** aggregate products first and apply the exact
   signed class identity.  Cauchy counts \(X/q+O(1)\) integers per
   class modulo \(q/2\); multiplication by the projector factor
   \(q/4\) cancels this density, while the natural arc cancels the
   remaining \(X\).  What remains is the coefficient
   \(\ell^2\)-mass, of order \(X\) up to logarithms.
3. **Signed comb — PROVED:** the alternating correlation comb is
   positive as a primitive-character norm.  It can cancel for special
   fields, but (5.6) shows that its sign is fully saturated by an
   admissible coefficient-envelope field.  Cauchy is therefore
   exponent-sharp in this class.
4. **Actual prime arithmetic — GAP:** proving that the specific
   Vaughan Type-II field has cancellation in (5.6), uniformly for
   proportional \(r\), is exactly the missing signed
   multiplicative-energy/correlation lemma.  Character completion by
   itself does not address its weighted inner sums.

Opening the Type-II coefficient one more time does not change this
ledger under direct triangle or Cauchy: it only rewrites the same
product congruences
\[
 m_1n_1\equiv m_2n_2\pmod{2^r}
 \tag{6.1}
\]
and the same odd/even \(q/2\)-shift sign.  A saving would have to come
from cancellation in the actual coefficients across these solutions,
which is not supplied by elementary completion.

## 7. Bankable conclusion

- **PROVED:** retaining the signed \(q/2\)-subtraction gives the exact
  inequality (2.3), not an unsigned surrogate.
- **PROVED:** a Type-I block of outer exponent \(\delta\) closes by
  elementary completion when \(\delta+\alpha<1\).
- **PROVED:** Vaughan parameters can make every Type-I block
  power-saving uniformly on any fixed range \(\alpha\le c<1\).
- **PROVED:** every such choice leaves Type II, while eliminating
  Type II makes Type I-B nonclosing.
- **PROVED:** the primitive-aligned witness contributes \(\gg X\) and
  turns the signed subtraction into reinforcement.
- **GAP:** the actual prime PVE.
- **Verdict:** no nonempty proportional \(r\)-interval is closed by
  elementary Vaughan plus direct completion/Cauchy.  Closed range:
  \(\boxed{0}\).

Verification only: ENDGAME_GPT2B_check_pve_range.py checks (2.2)--(2.3)
at \(q=8,16,32\), the standard and adaptive exponent ledgers, and the
primitive-aligned reinforcement identity (5.6).  Numerics do not
replace the proofs above.
