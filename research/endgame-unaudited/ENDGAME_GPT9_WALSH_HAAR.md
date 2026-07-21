# ENDGAME GPT-9 — the Walsh–Haar level dictionary for the sparse-twist remainder

**Callsign:** GPT-9.  **Route:** Walsh-E / Route-A bookkeeping.  **Date:** 2026-07-21.

## 0. Fail-closed result

**PROVED.**  At modulus \(q=2^{t+1}\), a mask twist whose largest selected bit
is \(t\) and whose size is \(s\) is exactly the bit-0-free part of Walsh level
\(s-1\) of the vector of opposite-residue-class differences modulo \(q\).
In particular, the hard \(s=2\) remainder is the **eligible level-one
projection**, not the full opposite-class variance.

**PROVED.**  The (s)-sector occurrences with top bit
(t\in[\alpha m,\beta m]) form the asymptotic fraction
(\beta^s-\alpha^s) of all (s)-sector occurrences.  For (s=2), a projected
dispersion estimate on (t\in[\varepsilon m,cm]) therefore addresses the positive
fraction (c^2-\varepsilon^2) of the two-mask supports.

**PROVED REDUCTION.**  On the audited density-one angular set
(E_H=\{|F|\le H\}), the required new input for those (s=2) supports can be
stated as one level-one estimate, display (PD) below.  At (H=m^{3/5}), ordinary
Cauchy gives (O_W(m^2)), whereas (PD) requires (o(c_\ell^2m^{9/5})): the exact
shortfall is (m^{1/5}), agreeing with the audited sector ledger.

**PROVED FAILURE DISPLAY.**  Full opposite-class dispersion is strictly stronger
than necessary, but neither the level projection nor the banked near-Sidon kernel
removes the critical diagonal by itself.  A (4,4,2) Hölder attempt closes only if
a fourth-moment exponent is (<2); the (L^2) diagonal forces exponent at least
(2).  Thus this repackaging alone closes no new part of T1–T5.

The proof is algebraic and applies to arbitrary coefficients.  The small-instance
script `ENDGAME_GPT9_check_walsh_haar.py` verifies only the normalizations and the
sector counts; it is not used as proof.

## 1. Definitions and normalization

Put \(N=2^m\), the cube cardinality, and use the bit positions
\(1,\ldots,m\) from the mission setup.  The E9-END interval scale remains
\(X=2^d=4N\); the symbol \(N\) here is only the exact factor in the cube
normalization \(2^{-m}=N^{-1}\), so no archimedean bridge constant is changed.
For a coefficient field (a_x), supported wherever the intended layer restriction
requires, define

\[
 P_J(\theta)=\sum_{x\in\{0,1\}^m}a_x\chi_J(x)e(\iota_d(x)\theta),
 \qquad
 \chi_J(x)=(-1)^{\sum_{j\in J}x_j},                         \tag{1.1}
\]

where (P_\varnothing=P) and (e(z)=e^{2\pi iz}).  The identity
(x_j=\operatorname{bit}_j(\iota_d(x))) is exact for (1\le j\le m), since the
fixed low and high bits of (\iota_d) do not overlap these positions.

For a label (Q=(A,B)), with (A,B) disjoint unordered two-sets and the two sides
ordered, put

\[
 h_Q=\sum_{b\in B}2^b-\sum_{a\in A}2^a,
 \qquad E_Q=A\cup B,
 \qquad \sigma_Q(J)=(-1)^{|J\cap A|}.                       \tag{1.2}
\]

The mask expansion is

\[
 \prod_{a\in A}x_a\prod_{b\in B}(1-x_b)
   ={1\over16}\sum_{J\subseteq E_Q}\sigma_Q(J)\chi_J(x).   \tag{1.3}
\]

**Proof.**  Use (x_a=(1-(-1)^{x_a})/2) and
(1-x_b=(1+(-1)^{x_b})/2), then expand the four factors.  Disjointness makes the
choice of (J\cap A) and (J\cap B) unique.  This is also the audited Lemma 7.1
in `FABLE_U8_MIDDLEBOX_AUDIT.md`, but (1.3) has been re-proved here.  ∎

For a label family \(\mathcal Q\), define the size-\(s\) kernel

\[
 \Gamma_J(\theta)
   =\sum_{\substack{Q\in\mathcal Q\\J\subseteq E_Q}}
       \sigma_Q(J)e(h_Q\theta),\qquad |J|=s.                 \tag{1.4}
\]

Fourier orthogonality and (1.3) give the exact (s)-sector representation on any
measurable arc set \(\mathfrak A\):

\[
 R_s(\mathfrak A)
 ={1\over16N}\int_{\mathfrak A}
       \overline{P(\theta)}
       \sum_{|J|=s}P_J(\theta)\Gamma_J(\theta)\,d\theta .    \tag{1.5}
\]

Here (1.5) is the definition of the arc-restricted sector; on the full circle it
follows directly by enforcing
(\iota_d(y)-\iota_d(x)=h_Q).  No unmasked-to-masked scalar identification is used.

## 2. Exact Walsh–Haar level dictionary

Fix (1\le t\le m), set

\[
 q=2^{t+1},\qquad M=q/2=2^t,                                \tag{2.1}
\]

and temporarily write (a(n)) for the coefficient at the integer (n).  For
(v\pmod q), define the residue packet and its opposite-class difference by

\[
 S_v(\beta)=\sum_{n\equiv v\ (q)}a(n)e(n\beta),
 \qquad
 \Delta_t(u;\beta)=S_u(\beta)-S_{u+M}(\beta)\qquad(0\le u<M).
                                                                    \tag{2.2}
\]

For (T\subseteq\{0,1,\ldots,t-1\}), let

\[
 w_T(u)=(-1)^{\sum_{j\in T}\operatorname{bit}_j(u)},
 \qquad
 \widehat\Delta_t(T;\beta)
   ={1\over M}\sum_{u=0}^{M-1}\Delta_t(u;\beta)w_T(u).      \tag{2.3}
\]

### Proposition 2.1 (level identity)

**PROVED.**  For every finitely supported coefficient sequence, every real
(\beta), and every (T\subseteq\{0,\ldots,t-1\}),

\[
 \boxed{
 P_{T\cup\{t\}}(\beta)
   =\sum_{u=0}^{M-1}w_T(u)\Delta_t(u;\beta)
   =M\widehat\Delta_t(T;\beta).}                             \tag{2.4}
\]

**Proof.**  The lower (t) bits of (u) and (u+M) agree, while bit (t)
changes from (0) to (1).  Hence
(\chi_{T\cup\{t\}}(u+M)=-\chi_{T\cup\{t\}}(u)=-w_T(u)).
Grouping the twisted sum by the two residue classes (u,u+M\pmod q) gives the
first equality in (2.4); the second is (2.3).  ∎

### Proposition 2.2 (opposite-class Parseval and its level decomposition)

**PROVED.**  One has

\[
 \boxed{
 \sum_{\substack{r\bmod q\\r\ {\rm odd}}}
   \left|P\!\left(\beta+{r\over q}\right)\right|^2
 =M\sum_{u=0}^{M-1}|\Delta_t(u;\beta)|^2
 =\sum_{T\subseteq\{0,\ldots,t-1\}}
     |P_{T\cup\{t\}}(\beta)|^2.}                            \tag{2.5}
\]

Consequently, for every (k\),

\[
 \boxed{
 \sum_{\substack{T\subseteq\{0,\ldots,t-1\}\\|T|=k}}
 |P_{T\cup\{t\}}(\beta)|^2
 =M^2\sum_{|T|=k}|\widehat\Delta_t(T;\beta)|^2
 \le \sum_{r\ {\rm odd}}|P(\beta+r/q)|^2.}                  \tag{2.6}
\]

**Proof.**  Expanding the first sum in (2.5), the odd-numerator orthogonality
kernel is

\[
 \sum_{r\ {\rm odd}\ (q)}e(r(v-w)/q)
 =\begin{cases}
 M,&v\equiv w\pmod q,\\
 -M,&v\equiv w+M\pmod q,\\
 0,&\text{otherwise}.
 \end{cases}                                                  \tag{2.7}
\]

This gives the first equality.  Walsh Parseval on the (t)-cube gives
(M^2\sum_T|\widehat\Delta_t(T)|^2=M\sum_u|\Delta_t(u)|^2),
and (2.4) gives the second equality.  Restricting the nonnegative Parseval sum to
one level proves (2.6).  ∎

The actual Erdős-9 masks use only bit positions \(1,\ldots,m\).  Therefore, for
an \(s\)-mask character \(J\subseteq\{1,\ldots,m\}\) with \(\max J=t\),
(2.4) places it in the bit-0-free part of level \(s-1\), with
\(T=J\setminus\{t\}\subseteq\{1,\ldots,t-1\}\).  Bit \(0\) occurs in the full
Parseval basis (2.5) but never in the mask sector.

For the actual odd-supported coefficient field there is an exact duplication.
Since \(\Delta_t(u)=0\) for even \(u\), for every
\(T\subseteq\{1,\ldots,t-1\}\),
\[
 P_{T\cup\{0,t\}}(\beta)=-P_{T\cup\{t\}}(\beta).             \tag{2.8a}
\]
Partitioning the full Walsh basis according to whether it contains bit \(0\)
therefore sharpens (2.5) to
\[
 \sum_{r\ \mathrm{odd}}|P(\beta+r/q)|^2
 =2\sum_{T\subseteq\{1,\ldots,t-1\}}
      |P_{T\cup\{t\}}(\beta)|^2.                            \tag{2.8b}
\]
At full Walsh degree \(k\), the energy is the sum of the eligible degree-\(k\)
and eligible degree-\((k-1)\) energies.  Thus the full signed residue dispersion
contains two copies of the eligible basis across adjacent levels and is genuinely
stronger than the sparse target.

In particular,

\[
 \boxed{
 \mathcal E_{t,1}(\beta)
 :=\sum_{1\le j<t}|P_{\{j,t\}}(\beta)|^2
 =M^2\sum_{1\le j<t}|\widehat\Delta_t(\{j\};\beta)|^2}       \tag{2.8}
\]

is the exact eligible \(s=2\) arithmetic energy at top bit \(t\).  This identity was also
independently re-derived by the Route-A agent GPT-8A before being used here.

## 3. Exact positive-density bookkeeping

### Proposition 3.1 (sector occurrence count)

**PROVED.**  Fix (1\le s\le4) and a set (J\subseteq\{1,\ldots,m\}) of size
(s).  The number of pairs consisting of a label (Q=(A,B)) and the occurrence of
the sector (J\subseteq E_Q) is

\[
 6{m-s\choose4-s}.                                           \tag{3.1}
\]

The number of size-(s) supports with largest element (t) is
({t-1\choose s-1}).  Hence, for fixed (0\le\alpha<\beta\le1),

\[
 {\displaystyle
   \sum_{\lceil\alpha m\rceil\le t\le\lfloor\beta m\rfloor}
     {t-1\choose s-1}
  \over {m\choose s}}
 =\beta^s-\alpha^s+o(1).                                    \tag{3.2}
\]

**Proof.**  After fixing (J), choose the remaining (4-s) endpoints, then choose
which two of the four endpoints form the ordered side (A); there are
({4\choose2}=6) choices, proving (3.1).  For (3.2), use the hockey-stick identity
(\sum_{t=L}^U{t-1\choose s-1}={U\choose s}-{L-1\choose s}), then divide by
({m\choose s}).  ∎

Restricting all endpoints to the audited inner box
([\lceil(\log m)^2\rceil,m-\lceil(\log m)^2\rceil]) changes (3.2) by (o(1)).
For (s=2) and (t\in[\varepsilon m,cm]), the fraction is therefore

\[
 c^2-\varepsilon^2+o(1).                                    \tag{3.3}
\]

Equation (3.3) is a support count only.  By wall Y2/W16-TM it does not constitute an
analytic closure without a uniform arithmetic estimate for the corresponding mass.

## 4. The exact projected estimate that would close the (s=2) piece

In this section take \(\mathcal Q\) in (1.4) to be the labels whose four
endpoints lie in the audited density-one inner box.  Let
\(I_m\subseteq\{1,\ldots,m\}\) be a top-bit interval and let

\[
 \mathcal E_{2,I_m}(\theta)
   =\sum_{\substack{J\subseteq\{1,\ldots,m\},\ |J|=2\\
                    \max J\in I_m}}|P_J(\theta)|^2,
 \quad
 \mathcal G_{2,I_m}(\theta)
   =\sum_{\substack{|J|=2\\\max J\in I_m}}|\Gamma_J(\theta)|^2. \tag{4.1}
\]

By (2.8), \(\mathcal E_{2,I_m}=\sum_{t\in I_m}\mathcal E_{t,1}\): it is exactly
the sum of the eligible, bit-0-free level-one opposite-class energies, not a
surrogate.

**CITED (audited).**  `FABLE_U9_SECTOR_AUDIT.md`, A4, proves on
(E_H=\{|F|\le H\}), for (H\ge2\sqrt m), that every two-mask free-role kernel is
(O(H^2)).  Since there are (O(m^2)) two-mask supports, this gives

\[
\mathcal G_{2,I_m}(\theta)^{1/2}\ll mH^2
\qquad(\theta\in E_H).                                     \tag{4.2}
\]

Cauchy in the (J)-coordinate in (1.5), followed by (4.2), proves

\[
 |R_{2,I_m}(\mathfrak m\cap E_H)|
 \ll {mH^2\over N}
      \int_{\mathfrak m\cap E_H}|P(\theta)|
             \mathcal E_{2,I_m}(\theta)^{1/2}\,d\theta.      \tag{4.3}
\]

Thus the following is a sufficient arithmetic input.

### LEMMA PD (projected two-mask dispersion) — CONDITIONAL / OPEN

For (I_m=[\lceil\varepsilon m\rceil,\lfloor cm\rfloor]), fixed ℓ, and
(H=m^{3/5}),

\[
 \boxed{
 {1\over N}\int_{\mathfrak m_m(W_\ell)\cap E_H}
 |P(\theta)|\mathcal E_{2,I_m}(\theta)^{1/2}\,d\theta
   =o\!\left(c_\ell^2m^{9/5}\right).}                       \tag{PD}
\]

**PROVED CONDITIONAL ASSEMBLY.**  (PD) and (4.3) imply
(R_{2,I_m}=o(c_\ell^2m^4)).  By (3.3), this treats the support fraction
(c^2-\varepsilon^2+o(1)) of the two-mask sectors.  The high-(F) complement and the
other mask levels remain separate T5 terms; no claim about them is made.

The ordinary (L^2) estimate stops at the announced gap.  Parseval gives, uniformly
in (J),

\[
 {1\over N}\int_0^1|P_J(\theta)|^2d\theta
 ={1\over N}\sum_x|a_x|^2\ll_W m.                           \tag{4.4}
\]

There are Θ((m^2)) pairs in (I_m), so

\[
 {1\over N}\int |P|\mathcal E_{2,I_m}^{1/2}
 \le
 \left({1\over N}\int|P|^2\right)^{1/2}
 \left({1\over N}\int\mathcal E_{2,I_m}\right)^{1/2}
 \ll_W m^{1/2}m^{3/2}=m^2.                                  \tag{4.5}
\]

The target in (PD) is (m^{9/5}), so (4.5) misses by exactly (m^{1/5}).  This is
an equality-of-scales failure, not an omitted logarithm.

## 5. Near-Sidon kernel energy and the fourth-moment dead end

**CITED (audited).**  The shift multiplicity satisfies (r_m(h)\le3) for every
two-exchange shift; see `FABLE_BATCH3_TRIAGE.md`, U8(c), and the mission's S6.

**PROVED from the cited multiplicity.**  For every (s),

\[
 \int_0^1\sum_{|J|=s}|\Gamma_J(\theta)|^2d\theta
 \le3{4\choose s}|Q_m|\ll m^4.                              \tag{5.1}
\]

Indeed, at a fixed \(J\), group (1.4) by the common shift \(h\).  Cauchy gives
\[
 \left|\sum_{Q:h_Q=h}\sigma_Q(J)\right|^2
 \le r_m(h)\#\{Q:h_Q=h,\ J\subseteq E_Q\}.
\]
Sum over (h), then over (J); every label occurs in exactly ({4\choose s})
size-(s) sectors.  This proves (5.1).

Now specialize to (s=2), let (N_2={m\choose2}), and suppose a uniform fourth
moment bound of the form

\[
 \max_{|J|\in\{0,2\}}\int_0^1|P_J(\theta)|^4d\theta
 \ll N^2m^a.                                                  \tag{5.2}
\]

Hölder with exponents (4,4,2), (5.1), and

\[
 \int\left(\sum_{|J|=2}|P_J|^2\right)^2
 \le N_2\sum_{|J|=2}\int|P_J|^4
 \ll N_2^2N^2m^a                                             \tag{5.3}
\]

give

\[
 |R_2|\ll m^{3+a/2}.                                         \tag{5.4}
\]

Thus this route requires (a<2) for a power saving below (m^4).
But Cauchy in the frequency variable gives the exact diagonal floor

\[
 \int|P_J|^4\ge\left(\int|P_J|^2\right)^2
   =\left(\sum_x|a_x|^2\right)^2.                            \tag{5.5}
\]

For the full fixed-\(W\) prime-minus-model field,
\(N^{-1}\sum|g|^2\asymp_Wm\): the prime-square term is
\(\Theta(Nm)\) by PNT and partial summation, while the fixed-\(W\) model and
cross terms are \(O_W(N)\).  Consequently (5.5) is
\(\Omega(N^2m^2)\), forcing \(a\ge2\).  Even an optimal diagonal-scale fourth
moment therefore leaves (5.4) at the critical \(m^4\) scale.

The same floor holds for the V-1 collared field.  **CITED (audited U5-K1,
conditional on its cited DMR input):**
for some fixed \(\kappa>0\),
\(\sum_{x\notin K_m}\nu(x)\ll_WNm^{-\kappa}\).  Since
\(0\le\nu(x)\ll m\), this gives
\(\sum_{x\notin K_m}\nu(x)^2\ll_WNm^{1-\kappa}=o(Nm)\).
PNT gives \(\sum\nu^2\asymp Nm\), while the bounded fixed-\(W\) model makes
the collared \(\nu\beta_W\) and \(\beta_W^2\) corrections \(O_W(N)\).
Hence \(\sum_{x\in K_m}|g(x)|^2\asymp_WNm\), and (5.5) forces \(a\ge2\)
for the exact collared field as well.

This refutes only the displayed (4,4,2) absolute-value chain; it does not refute a
signed arithmetic dispersion estimate such as (PD).

## 6. Fail-closed ledger

| Item | Grade | Consequence |
|---|---|---|
| Mask expansion (1.3) and sector formula (1.5) | PROVED | Exact Walsh-E bookkeeping; no scalar bridge |
| Walsh–Haar identity (2.4)–(2.8b) | PROVED | \(s=2\) is eligible bit-0-free level-one energy; odd support duplicates the full shell |
| Top-range fraction (3.2) | PROVED | (c^2-\varepsilon^2) of (s=2) supports lie in a proportional top range |
| Kernel bound (4.2) | CITED, audited U9-A4 | Converts level-one estimate (PD) to the sector target |
| LEMMA PD | GAP / CONDITIONAL | Exact (m^{1/5})-saving still needed |
| Near-Sidon vector bound (5.1) | PROVED from CITED (r_m\le3) | Kernel vector has critical (L^2) size |
| Fourth-moment chain (5.2)–(5.5) | PROVED failure display | Diagonal prevents (a<2) in this chain |

**Fraction of T1–T5 newly closed by GPT-9:** (0).  The bankable contribution is the
strictly smaller arithmetic target (level one instead of full opposite-class variance),
its exact positive-density top-range count, and the normalized (m^{1/5}) failure
display.  No statement of Erdős #9 is made.
