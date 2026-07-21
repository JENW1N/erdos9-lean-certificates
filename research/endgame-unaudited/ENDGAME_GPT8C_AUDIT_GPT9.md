# ENDGAME GPT-8C — adversarial audit of GPT-9's Walsh–Haar manuscript

**Auditor:** GPT-8C. **Date:** 2026-07-21. **Route audited:** Route A / Walsh-E.

**Audited revision:** ENDGAME_GPT9_WALSH_HAAR.md, SHA-256
0e1c57cd149d772401ffa3234c3df8b4aa74dccfb8357271dd40999f37622259;
checker SHA-256
cf52465ee0be3d73e4b9709fb0f1fb572cd2d20efa5c6ea1c4007e8336fd1ce2.

## 0. Verdict

**PASS.** On the post-fix revision pinned above:

1. The mask sign, Fourier sign, and native cube normalization in (1.5) are
   exact. The prefactor is \(1/(16N)\), where \(N=2^m\), equivalently
   \(1/(4X)\) in the record convention \(X=2^d=4N\). An earlier draft's
   \(1/(16X)\) was wrong by a factor \(4\); it is absent from the audited
   revision.
2. The unrestricted Walsh–Haar identities (2.4)–(2.7) are exact. The revised
   odd-support formulas (2.8a)–(2.8b) have the required factor \(2\): the
   bit-\(0\)-free mask sector is an eligible subprojection, not the whole
   full-cube Walsh level.
3. The occurrence multiplier \(6\binom{m-s}{4-s}\), top-bit fraction
   \(\beta^s-\alpha^s+o(1)\), and \(s=2\) fraction
   \(c^2-\varepsilon^2+o(1)\) are exact.
4. The projected sufficient estimate has exponent \(m^{9/5}\). Ordinary
   \(L^2\) gives \(m^2\), hence misses it by exactly \(m^{1/5}\).
5. The near-Sidon \(4\)-\(4\)-\(2\) chain gives \(m^{3+a/2}\), so a power
   saving requires \(a<2\). The diagonal forces \(a\ge2\), both for full
   fixed-\(W\) \(g\) and, by the cited banked layer-removal input, for the
   V-1 collared field \(g1_{K_m}\).

The updated checker prints:

~~~text
PASS: Walsh-Haar identities, odd-support duplication, and sector counts
~~~

The checker is corroborative only; the accepted identities are re-derived
below.

## 1. Native sector formula: sign and normalization

Write

\[
 M_Q(x)=\prod_{a\in A}x_a\prod_{b\in B}(1-x_b),
 \qquad
 h_Q=\sum_{b\in B}2^b-\sum_{a\in A}2^a.
\]

The elementary identities

\[
 x_a=\frac{1-(-1)^{x_a}}2,
 \qquad
 1-x_b=\frac{1+(-1)^{x_b}}2
\]

give

\[
 M_Q(x)=\frac1{16}\sum_{J\subseteq A\cup B}
 (-1)^{|J\cap A|}\chi_J(x).
\]

Thus GPT-9's coefficient
\(\sigma_Q(J)=(-1)^{|J\cap A|}\) is correct.

With

\[
 P_J(\theta)=\sum_xa_x\chi_J(x)e(\iota_d(x)\theta),
 \qquad
 \Gamma_J(\theta)=\sum_{Q:J\subseteq E_Q}
 \sigma_Q(J)e(h_Q\theta),
\]

the full-circle integral expands as

\[
 \int_{\mathbb T}\overline P\,P_J e(h_Q\theta)\,d\theta
 =\sum_{x,y}a_x\overline{a_y}\chi_J(x)
 1_{\{\iota_d(y)-\iota_d(x)=h_Q\}}.
\]

The sign \(e(+h_Q\theta)\) is correct with the factor order
\(\overline P\,P_J\): orthogonality imposes
\(\iota_d(y)=\iota_d(x)+h_Q\). On the mask, bits in \(A\) are \(1\)
and bits in \(B\) are \(0\), so adding \(h_Q\) changes precisely
\(A:1\mapsto0\) and \(B:0\mapsto1\), without carry. This is the
intended two-exchange partner.

The native object is averaged over the \(N=2^m\) cube points, not the
ambient interval length \(X=2^d=4N\). Consequently

\[
 \boxed{
 R_s(\mathfrak A)=\frac1{16N}\int_{\mathfrak A}
 \overline P(\theta)\sum_{|J|=s}
 P_J(\theta)\Gamma_J(\theta)\,d\theta.}
\]

This is exactly GPT-9's revised (1.5). In record-\(X\) notation the same
coefficient is \(1/(4X)\). No factor \(1/(16\alpha_X(h))\) belongs here:
that factor arises only in an unmasked-to-masked deconditioning bridge,
while (1.5) remains on the native mask.

**Grade: PROVED / PASS.**

## 2. Walsh–Haar identity and the odd-support bit-\(0\) factor

Let \(q=2^{t+1}\), \(M=q/2=2^t\), and

\[
 \Delta_t(u)=S_u-S_{u+M},\qquad 0\le u<M.
\]

For \(T\subseteq\{0,\ldots,t-1\}\), the lower-bit character has the
same value at \(u\) and \(u+M\), while bit \(t\) changes sign.
Grouping by residue classes gives

\[
 P_{T\cup\{t\}}=\sum_{u<M}w_T(u)\Delta_t(u)
 =M\widehat\Delta_t(T).
\]

The odd-numerator kernel is

\[
 \sum_{\substack{r\bmod q\\r\ {\rm odd}}}e(r(v-w)/q)
 =M1_{v\equiv w\ (q)}-M1_{v\equiv w+M\ (q)}.
\]

It follows directly, and also by Walsh Parseval, that

\[
 \sum_{r\ {\rm odd}}|P(\beta+r/q)|^2
 =M\sum_{u<M}|\Delta_t(u;\beta)|^2
 =\sum_{T\subseteq\{0,\ldots,t-1\}}
 |P_{T\cup\{t\}}(\beta)|^2.
\]

For the actual Erdős-9 field, all supported integers are odd. Since \(M\)
is even, both residue classes \(u\) and \(u+M\) are even when \(u\) is
even; hence

\[
 \Delta_t(u)=0\qquad(u\ {\rm even}).
\]

If \(u\) is odd and \(T\subseteq\{1,\ldots,t-1\}\), then
\(w_{T\cup\{0\}}(u)=-w_T(u)\). Therefore

\[
 P_{T\cup\{0,t\}}=-P_{T\cup\{t\}},
\]

and partitioning the full basis according to the presence of bit \(0\)
gives

\[
 \boxed{
 \sum_{r\ {\rm odd}}|P(\beta+r/q)|^2
 =2\sum_{T\subseteq\{1,\ldots,t-1\}}
 |P_{T\cup\{t\}}(\beta)|^2.}
\]

At full lower-Walsh degree \(k\), the contributions are the eligible
degree-\(k\) and eligible degree-\((k-1)\) energies. In particular,

\[
 \mathcal E_{t,1}
 =\sum_{1\le j<t}|P_{\{j,t\}}|^2
 =M^2\sum_{1\le j<t}|\widehat\Delta_t(\{j\})|^2
\]

is exactly the eligible, bit-\(0\)-free degree-one projection. It is
neither the whole full-cube degree-one level nor the full opposite-class
shell. GPT-9's revised wording and (2.8a)–(2.8b) state this correctly.

**Grade: PROVED / PASS.** The earlier missing factor \(2\) was corrected.

## 3. Top-range occurrence count

Fix \(J\subseteq\{1,\ldots,m\}\), \(|J|=s\). To form a label
\(Q=(A,B)\) with \(J\subseteq A\cup B\):

1. choose the other \(4-s\) endpoints in
   \(\binom{m-s}{4-s}\) ways;
2. choose which two of the four endpoints form the ordered side \(A\), in
   \(\binom42=6\) ways; \(B\) is then the complement.

Thus every fixed \(J\) occurs with multiplier

\[
 6\binom{m-s}{4-s}.
\]

There are \(\binom{t-1}{s-1}\) size-\(s\) supports with maximum \(t\).
The hockey-stick identity yields

\[
 \frac{
 \sum_{\lceil\alpha m\rceil\le t\le\lfloor\beta m\rfloor}
 \binom{t-1}{s-1}}
 {\binom ms}
 =
 \frac{\binom{\lfloor\beta m\rfloor}{s}
 -\binom{\lceil\alpha m\rceil-1}{s}}
 {\binom ms}
 =\beta^s-\alpha^s+o(1).
\]

Deleting \(O((\log m)^2)\) positions from each end changes numerator and
denominator by \(o(m^s)\), so the inner-box restriction preserves the
limit. For \(s=2\) and \(t\in[\varepsilon m,cm]\), the fraction is
\(c^2-\varepsilon^2+o(1)\).

This is a fraction of label-sector occurrences because the multiplier
for a fixed support is constant. It is not an analytic mass statement;
GPT-9 explicitly preserves that Y2 qualification.

**Grade: PROVED / PASS.**

## 4. The \(m^{9/5}\) projected target

On \(E_H\), cited U9-A4 gives \(|\Gamma_J|\ll H^2\) for every
two-mask support \(J\). There are \(O(m^2)\) such supports, so

\[
 \mathcal G_{2,I_m}^{1/2}\ll mH^2.
\]

Cauchy in \(J\), inserted into the correctly normalized (1.5), gives

\[
 |R_{2,I_m}|
 \ll \frac{mH^2}{N}
 \int |P|\mathcal E_{2,I_m}^{1/2}.
\]

Set

\[
 \mathcal J_m=\frac1N\int
 |P|\mathcal E_{2,I_m}^{1/2}.
\]

At \(H=m^{3/5}\), the condition

\[
 \mathcal J_m=o(c_\ell^2m^{9/5})
\]

gives

\[
 |R_{2,I_m}|
 \ll m^{1+6/5}\mathcal J_m
 =o(c_\ell^2m^4).
\]

The exponent is exactly

\[
 4-1-\frac65=\frac95.
\]

For the ordinary \(L^2\) bound,

\[
 \frac1N\int|P|^2\ll_Wm,
 \qquad
 \frac1N\int\mathcal E_{2,I_m}\ll_Wm^2\cdot m=m^3.
\]

Hence

\[
 \mathcal J_m
 \le
 \left(\frac1N\int|P|^2\right)^{1/2}
 \left(\frac1N\int\mathcal E_{2,I_m}\right)^{1/2}
 \ll_Wm^{1/2}m^{3/2}=m^2.
\]

The ratio \(m^2/m^{9/5}=m^{1/5}\) is the exact gap.

**Grade: PROVED REDUCTION / PASS; Lemma PD remains GAP.**

## 5. Near-Sidon \(4\)-\(4\)-\(2\) failure display

The cited shift multiplicity \(r_m(h)\le3\) gives

\[
 \int\sum_{|J|=2}|\Gamma_J|^2\ll m^4,
\]

so

\[
 \left\|\left(\sum_{|J|=2}|\Gamma_J|^2\right)^{1/2}\right\|_2
 \ll m^2.
\]

Assume

\[
 \max_{|J|\in\{0,2\}}\int|P_J|^4\ll N^2m^a.
\]

Writing \(N_2=\binom m2\), pointwise Cauchy gives

\[
 \int\left(\sum_{|J|=2}|P_J|^2\right)^2
 \le N_2\sum_{|J|=2}\int|P_J|^4
 \ll N_2^2N^2m^a.
\]

Therefore

\[
 \|P\|_4\ll N^{1/2}m^{a/4},
 \qquad
 \left\|\left(\sum_{|J|=2}|P_J|^2\right)^{1/2}\right\|_4
 \ll mN^{1/2}m^{a/4}.
\]

Hölder \(4\)-\(4\)-\(2\) and the \(N^{-1}\) sector normalization give

\[
 |R_2|
 \ll N^{-1}
 (N^{1/2}m^{a/4})(mN^{1/2}m^{a/4})(m^2)
 \ll m^{3+a/2}.
\]

Thus a polynomial power saving below \(m^4\) requires \(a<2\).

For any \(J\), Parseval and Cauchy on the unit circle give

\[
 \int|P_J|^4\ge\left(\int|P_J|^2\right)^2
 =\left(\sum_x|a_x|^2\right)^2.
\]

For the full fixed-\(W\) field \(a_x=g(x)\), PNT with partial summation
gives \(\sum\nu^2\asymp Nm\), while the model-square and cross terms are
\(O_W(N)\). Hence

\[
 \sum_x|g(x)|^2\asymp_WNm,
 \qquad
 \int|P_J|^4\gg_WN^2m^2,
\]

and \(a\ge2\).

For the collared field \(f=g1_{K_m}\), the cited banked U5-K1 layer
removal gives, for some fixed \(\kappa>0\),

\[
 \sum_{x\notin K_m}\nu(x)\ll_WNm^{-\kappa}.
\]

Since \(0\le\nu(x)\ll m\),

\[
 \sum_{x\notin K_m}\nu(x)^2
 \ll_WNm^{1-\kappa}=o(Nm).
\]

Together with the full prime-square asymptotic and the \(O_W(N)\)
model/cross terms, this proves

\[
 \sum_{x\in K_m}|g(x)|^2\asymp_WNm.
\]

Thus the same \(a\ge2\) diagonal wall holds for the exact V-1 collared
field. GPT-9's pinned revision states the U5-K1/DMR pedigree and this
extension explicitly. It correctly limits the conclusion to failure of
the displayed absolute-value chain, not failure of signed dispersion.

**Grade: PROVED / PASS for full \(g\) and collared \(g1_{K_m}\).**

## 6. Fail-closed audit ledger

| Audited item | Verdict | Consequence |
|---|---|---|
| Mask and Fourier signs | **PROVED / PASS** | \(e(+h_Q\theta)\) is correct with \(\overline P P_J\) |
| Sector normalization | **PROVED / PASS after pre-audit correction** | \(1/(16N)=1/(4X)\); earlier \(1/(16X)\) rejected |
| General Walsh–Haar formula | **PROVED / PASS** | Full opposite-class energy is all lower Walsh modes |
| Odd-support bit-\(0\) factor | **PROVED / PASS after pre-audit correction** | Full shell is twice the eligible basis |
| Top-range count | **PROVED / PASS** | Fraction \(\beta^s-\alpha^s+o(1)\) |
| Projected estimate | **PROVED REDUCTION / PASS** | Required exponent \(9/5\); \(L^2\) misses by \(1/5\) |
| \(4\)-\(4\)-\(2\) chain | **PROVED FAILURE / PASS** | \(m^{3+a/2}\), while the diagonal forces \(a\ge2\) |
| Collar extension | **PROVED from cited U5-K1 / PASS** | The same wall applies to \(g1_{K_m}\) |
| New T1–T5 closure | **NONE** | Lemma PD and all analytic mass remain open |

**Final audit verdict:** the corrected GPT-9 manuscript is bankable as an
exact Walsh–Haar dictionary, positive-range occurrence count, conditional
projected target, and critical failure display. It closes \(0\%\) of T1–T5.
