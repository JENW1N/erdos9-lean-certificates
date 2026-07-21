# ENDGAME_CODEX_A_ROUTEA — opposite-class Parseval versus the native masked \(s=2\) sector

**Callsign:** Codex-A.  **Route:** A, adversarial normalization audit.  
**Policy:** no Dirichlet \(L\)-functions, no zero-density estimates, no Gram-matrix
input.  All statements below are graded PROVED / CITED / GAP.  The finite checks in
`ENDGAME_GPT4_check_route_a_identity.py` (15,629 assertions, independently run PASS)
corroborate several identities, but no numerical check is used as proof.
Codex-B independently audited §§2--4 after drafting and confirmed every factor and the
natural-grid scope; its only note was the harmless orientation convention recorded at
(4.8).

## 0. Verdict

1. **PROVED — exact normalization.**  For \(q=2^r\), \(r\ge2\), and every
odd-supported coefficient sequence,
\[
 \sum_{a\bmod q\atop a\ {\rm odd}}|P(a/q+\beta)|^2
 =\frac q2\sum_{u\bmod q/2}|S_u(\beta)-S_{u+q/2}(\beta)|^2. \tag{A1}
\]
The \(u\)-sum is modulo \(q/2\).  If it is instead written modulo \(q\), the
coefficient is \(q/4\).

2. **PROVED — two exact diagonalizations, both with factor 2.**  The same quantity is
\[
 2\sum_{\chi\ ({\rm mod}\ q)\atop \operatorname{cond}\chi=q}
       |T_\chi(\beta)|^2
 =2\sum_{C\subseteq\{1,\ldots,r-1\}\atop \max C=r-1}|P_C(\beta)|^2. \tag{A2}
\]
Thus the opposite-class shell is the whole primitive-character space, equivalently
the whole top-bit Walsh block.  It is **not** the native \(s=2\) block.  At depth
\(r\), the latter uses only \(r-2\) Walsh modes \(C=\{i,r-1\}\), whereas (A2)
contains \(2^{r-2}=q/4\) modes of all cardinalities.

3. **PROVED — the native label shift makes the mismatch sharper on its natural
primitive grid.**  Once the native phase \(e(h_Q\theta)\) is retained and that
sector is sampled at the odd numerators modulo \(q\), primitive characters are
coupled by a unitary Jacobi matrix \(U_{h_Q}\), rather than appearing through the
positive diagonal in (A2).  For every native \(s=2\) character \(C=\{i,t\}\), at
its natural modulus \(q=2^{t+1}\), every label containing \(C\) has
\(v_2(h_Q)<t\).  The Jacobi matrix then has **zero diagonal**.  Hence the pure
opposite-class energy and the native \(s=2\) sector are not equal in either Walsh
or character coordinates.  A one-way Cauchy--Schwarz domination is available, but
it retains the label/kernel burden.

4. **GAP — no positive natural-radius exponent range.**  For
\(q=X^{\alpha+o(1)}\), pointwise Vaughan gives only
\[
 \sum_{a\ {\rm odd}}|P_g(a/q+\beta)|^2
 \ll_{W,C}X^{o(1)}\bigl(X^2+X^{8/5+\alpha}+X^{1+2\alpha}\bigr), \qquad
 |\beta|\le C/X. \tag{A3}
\]
This is \(X^{2+o(1)}\), with zero power margin, for \(0<\alpha\le2/5\), and is
worse for \(\alpha>2/5\).  Complete-grid/large-sieve orthogonality gives only
\(O_W(X^2m)\).  The cached Postnikov formula is an exact change of basis, not a
mean-square estimate; after Vaughan, the needed Type-II/off-diagonal covariance is
still explicitly GAP in the cached record.  Therefore no interval
\(r\in[\varepsilon m,cm]\) of the natural-radius signed dispersion, and no native
\(s=2\) positive-density sector, follows from the cached elementary/Vaughan/Postnikov
inputs.

5. **Scope.**  Fraction of T1--T5 closed here: **0%**.  What is banked is the exact
interface and a quantified failure frontier.  This prevents a diagonal Parseval or
per-character Postnikov estimate from being misidentified as the native \(s=2\)
answer.

## 1. Conventions

Write \(e(x)=e^{2\pi i x}\).  Let \((c_n)\) be finitely supported on odd integers
(this includes \(g\), \(g1_{K_m}\), \(\nu\), and \(\beta_W\) on the binary cube), and
put
\[
 P_c(\theta)=\sum_n c_ne(n\theta),\qquad
 S^c_u(\beta)=\sum_{n\equiv u\pmod q}c_ne(n\beta).
\]
For \(u\bmod q/2\), put
\[
 \Delta^c_u(\beta)=S^c_u(\beta)-S^c_{u+q/2}(\beta),
\]
and extend it anti-periodically by \(\Delta^c_{u+q/2}=-\Delta^c_u\).
Only odd \(u\) contribute.  The identities are coefficientwise and therefore remain
valid after the mandatory collar \(1_{K_m}\).
If the workspace transform is written with the even offset \(J_2(x)\) rather than
the odd integer \(\iota_d(x)\), then \(J_2=\iota_d-(2^{d-1}+1)\): this changes each
transform by one global unimodular phase.  It cancels in every square and polarized
product below, so the odd-integer convention loses nothing.

## 2. Opposite-class Parseval, exactly normalized

### Proposition 2.1 (PROVED)

For every \(q=2^r\), \(r\ge2\), and every real \(\beta\), (A1) holds.

### Proof

For every integer \(k\),
\[
 \sum_{a\bmod q\atop a\ {\rm odd}}e(ak/q)
 =q\,1_{q\mid k}-\frac q2\,1_{q/2\mid k}
 =\begin{cases}
 q/2,&k\equiv0\pmod q,\\
 -q/2,&k\equiv q/2\pmod q,\\
 0,&\text{otherwise}.
 \end{cases} \tag{2.1}
\]
Expanding the left side of (A1), grouping \(n,n'\) by their residues, and using
(2.1) gives a positive contribution for equal classes and a negative contribution
for opposite classes.  Pairing \(u\) with \(u+q/2\) gives
\[
 \frac q2\sum_{u\bmod q/2}
 \left(|S_u|^2+|S_{u+q/2}|^2
       -S_u\overline{S_{u+q/2}}-S_{u+q/2}\overline{S_u}\right),
\]
which is the right side of (A1).  Summing \(u\) modulo \(q\) counts each pair twice,
so its coefficient would be \(q/4\).  This proves all normalization claims. \(\square\)

This independently reproduces the identity audited in
`FABLE_U6_TOOLKIT_AUDIT.md` §4 and `FABLE_U9_CENSUS_AUDIT.md` B2(i)--(ii).

## 3. What space does (A1) actually measure?

### 3.1 Primitive multiplicative characters

Let \(U_q=(\mathbb Z/q\mathbb Z)^\times\), \(\phi=|U_q|=q/2\), and
\(z=1+q/2\).  Multiplication by \(z\) sends an odd residue \(u\) to
\(u+q/2\), because \(u(q/2)\equiv q/2\pmod q\).  A character modulo \(q\)
has conductor exactly \(q\) if and only if \(\chi(z)=-1\): this is precisely
nontriviality on the kernel \(\{1,z\}\) of reduction from \(U_q\) to
\(U_{q/2}\).  There are \(q/4\) such characters (also for \(q=4\), where
there is one).

Define
\[
 T^c_\chi(\beta)=\sum_n c_n\overline{\chi(n)}e(n\beta)
 =\sum_{u\in U_q}S^c_u(\beta)\overline{\chi(u)}.
\]
Character inversion, followed by projection to the \(z\)-anti-invariant subspace,
gives
\[
 \Delta^c_u(\beta)=\frac2\phi
 \sum_{\chi\ ({\rm mod}\ q)\atop\operatorname{cond}\chi=q}
 T^c_\chi(\beta)\chi(u). \tag{3.1}
\]
Parseval on the \(q/4\) opposite pairs now gives
\[
 \frac q2\sum_{u\bmod q/2}|\Delta^c_u|^2
 =2\sum_{\chi\ ({\rm mod}\ q)\atop\operatorname{cond}\chi=q}|T^c_\chi|^2. \tag{3.2}
\]
This proves the first equality in (A2).  It also pins down exactly what Postnikov
parametrizes here: **all primitive characters**, not a two-character or two-bit
subsector.

### 3.2 Top-bit Walsh characters

For \(C\subseteq\{1,\ldots,r-1\}\), set
\[
 \xi_C(n)=(-1)^{\sum_{j\in C}\operatorname{bit}_j(n)},\qquad
 P^c_C(\beta)=\sum_nc_n\xi_C(n)e(n\beta).
\]
Take \(C=D\cup\{r-1\}\), where \(D\subseteq\{1,\ldots,r-2\}\).  On an
odd representative \(u\in[0,q/2)\), the top bit is zero, while adding \(q/2\)
flips exactly that bit.  Hence
\[
 P^c_{D\cup\{r-1\}}(\beta)
 =\sum_{u\in[0,q/2)\atop u\ {\rm odd}}\xi_D(u)\Delta^c_u(\beta). \tag{3.3}
\]
The \(2^{r-2}=q/4\) functions \(\xi_D\) are the Walsh basis on those odd
representatives.  Unnormalized Walsh Parseval yields
\[
 \sum_{D\subseteq\{1,\ldots,r-2\}}
 |P^c_{D\cup\{r-1\}}(\beta)|^2
 =\frac q4\sum_{u<q/2\atop u\ {\rm odd}}|\Delta^c_u(\beta)|^2. \tag{3.4}
\]
Comparing (3.4) with (A1) proves the second equality in (A2).

In particular,
\[
 \sum_{i=1}^{r-2}|P^c_{\{i,r-1\}}(\beta)|^2
 \le \frac12\sum_{a\bmod q\atop a\ {\rm odd}}|P_c(a/q+\beta)|^2. \tag{3.5}
\]
This is a useful **one-way** bound for cardinality-two Walsh characters.  Its converse
is false as a matter of dimension: \(r-2\) modes do not control the other
\(2^{r-2}-(r-2)\) top-bit modes.

## 4. The native label shift: an off-diagonal unitary matrix

The pure energy (A1) corresponds to shift \(h=0\).  The native masked correlation
does not have \(h=0\): every label \(Q=(A,B)\) carries
\(h_Q=\sum_{b\in B}2^b-\sum_{a\in A}2^a\).

### Proposition 4.1 (shifted opposite-class identity, PROVED)

Let \((c_n),(d_n)\) be odd-supported and let \(h\) be even.  Then
\[
\begin{aligned}
 \mathcal A^{c,d}_{q,h}(\beta)
 &:={\sum_{a\bmod q\atop a\ {\rm odd}}}
 e\!\left(h(a/q+\beta)\right)P_c(a/q+\beta)
 \overline{P_d(a/q+\beta)}\\
 &=\frac q2e(h\beta)\sum_{u\bmod q/2}
 \Delta^c_u(\beta)\overline{\Delta^d_{u+h}(\beta)}. \tag{4.1}
\end{aligned}
\]

The proof is the same expansion as Proposition 2.1, now applying (2.1) to
\(n-n'+h\).  This is an exact polarized identity, not an inequality.

In primitive-character coordinates define
\[
 J_h(\chi,\psi)=\sum_{u\in U_q}\chi(u)\overline{\psi(u+h)}. \tag{4.2}
\]
Substituting (3.1) into (4.1) gives
\[
 \mathcal A^{c,d}_{q,h}(\beta)
 =\frac4q e(h\beta)\sum_{\chi,\psi\ {\rm primitive}\ (q)}
 T^c_\chi(\beta)\overline{T^d_\psi(\beta)}J_h(\chi,\psi). \tag{4.3}
\]

### Proposition 4.2 (unitarity and zero diagonal, PROVED)

The matrix \(U_h=(J_h(\chi,\psi)/\phi)_{\chi,\psi}\) is unitary.  Moreover, for a
primitive \(\chi\),
\[
 J_h(\chi,\chi)=
 \begin{cases}
 \phi,&h\equiv0\pmod q,\\
 -\phi,&h\equiv q/2\pmod q,\\
 0,&v_2(h)<r-1.
 \end{cases} \tag{4.4}
\]

**Proof of unitarity.**  Primitive characters form an orthogonal basis of
\[
 \mathcal H^-:=\{f:U_q\to\mathbb C:f(u+q/2)=-f(u)\}.
\]
For even \(h\), translation \(R_hf(u)=f(u+h)\) is a permutation-unitary of
\(\ell^2(U_q)\), commutes with translation by \(q/2\), and therefore preserves
\(\mathcal H^-\).  Up to conjugate transpose (according to the inner-product
convention), the matrix of \(R_h\) in the normalized primitive-character basis is
\(J_h/\phi\).  Hence \(J_h/\phi\) is unitary.

**Proof of (4.4).**  The first two cases follow immediately from
\(u+q/2\equiv uz\) and \(\chi(z)=-1\).  In the remaining case write
\(h=2^vh'\), \(h'\) odd, \(1\le v\le r-2\), and set
\(y=u(u+h)^{-1}\).  Then \(v_2(1-y)=v\).  Conversely each such \(y\) has exactly
\(2^v\) preimages \(u\), because after cancelling \(2^v\),
\(u(1-y)/2^v\equiv yh'\pmod {2^{r-v}}\) has one odd solution and \(2^v\) lifts.
Thus
\[
 J_h(\chi,\chi)=2^v\sum_{y:\,v_2(1-y)=v}\chi(y). \tag{4.5}
\]
For \(v=1\), this shell is the coset \(-1\cdot(1+4\mathbb Z/q\mathbb Z)\); for
\(v\ge2\), it is
\((1+2^v\mathbb Z/q\mathbb Z)\setminus
 (1+2^{v+1}\mathbb Z/q\mathbb Z)\).  A primitive character is nontrivial on each
subgroup involved (each contains \(\{1,z\}\), where it is nontrivial), so every
complete subgroup/coset sum in (4.5) vanishes. \(\square\)

An immediate, sharp Cauchy--Schwarz consequence is
\[
 |\mathcal A^{c,d}_{q,h}(\beta)|
 \le \left(\mathcal A^{c,c}_{q,0}(\beta)
             \mathcal A^{d,d}_{q,0}(\beta)\right)^{1/2}. \tag{4.6}
\]
There is no gain in (4.6): it is exactly unitarity.  Entrywise complete-sum bounds
for \(J_h\), followed by Cauchy--Schwarz, cannot by themselves improve it.

### 4.3 Exact comparison with the native \(s=2\) mask sector

For a label \(Q=(A,B)\) of disjoint two-sets, the mask expansion is
\[
 M_Q(x)=\frac1{16}\sum_{C\subseteq A\cup B}
 (-1)^{|C\cap A|}\xi_C(x). \tag{4.7}
\]
Consequently the unlayered raw cardinality-two sector has the exact form
\[
 \mathcal R_2^{\rm raw}
 =\frac1{16}\sum_{|C|=2}\int
 P_C(\theta)\overline{P(\theta)}\,\Gamma_C(\theta)\,d\theta, \qquad
 \Gamma_C(\theta)=\sum_{Q:\,C\subseteq A\cup B}
 (-1)^{|C\cap A|}e(h_Q\theta). \tag{4.8}
\]
Here \(h_Q=S_B-S_A\) and \(P=e(+J_2\theta)\), so the direct oriented Fourier phase
is \(+h_Q\).  Using \(-h_Q\) gives the same aggregate after \(Q=(A,B)\leftrightarrow
(B,A)\); for \(|C|=2\), the endpoint Walsh sign is invariant under this swap.
If the convention for \(D_2\) includes the global \(2^{-m}\), the right side is
multiplied by that same global factor.  The Walsh coefficient \(1/16\), the six
cardinality-two choices per label, and the label phase/sign in (4.8) are exact.
For fixed \(C\),
\[
 \#\{Q:C\subseteq A\cup B\}=6\binom{m-2}{2}, \qquad
 |\Gamma_C(\theta)|\le6\binom{m-2}{2}. \tag{4.9}
\]

Now take \(C=\{i,t\}\), \(i<t\), and its natural modulus \(q=2^{t+1}\).  For every
label in (4.8), all four positions in \(A\cup B\) are distinct.  If
\(j=\min(A\cup B)\), the coefficient of \(2^j\) in \(h_Q\) is \(+1\) or \(-1\),
while every other term is divisible by \(2^{j+1}\).  Therefore
\[
 v_2(h_Q)=\min(A\cup B)\le i<t=r-1. \tag{4.10}
\]
By (4.4), the corresponding primitive-character matrix has zero diagonal for
**every** native \(s=2\) label at that depth.  Precisely, on the odd-numerator
\(q\)-grid one applies Proposition 4.1 with \(c'_n=c_n\xi_C(n)\), \(d_n=c_n\), and
\(h=h_Q\); (4.3) then contains \(J_{h_Q}\), whose diagonal vanishes by (4.4).
This is a statement about the natural dyadic-shell restriction of (4.8), not an
identification of the entire continuous integral with one grid.  Thus:

* (A1)/(A2) is a positive diagonal energy with \(h=0\);
* (4.8) is a signed label-weighted cross-correlation;
* at the natural modulus of each \(s=2\) character, its label shifts live in the
  zero-diagonal, off-character part of (4.3).

This proves the claimed non-equivalence.  It sharpens the scope warning already
recorded in `FABLE_U9_CENSUS_AUDIT.md` B2(iv): the dispersion identity has no native
label/\(|G|^2\) weight.  Opposite dispersion can be used as a one-way majorant via
(3.5), (4.6), or a separate weight-freezing step; it is not "literally" the native
\(s=2\) sector.

## 5. What the cached admissible estimates actually prove

Let \(X\asymp2^m\), \(q=2^r=X^{\alpha+o(1)}\), and \(|\beta|\le C/X\).

### 5.1 Complete-grid orthogonality / large sieve (PROVED, insufficient)

Full additive Parseval and Cauchy--Schwarz inside each residue class give
\[
\begin{aligned}
 \sum_{a\ {\rm odd}}|P_g(a/q+\beta)|^2
 &\le \sum_{a\bmod q}|P_g(a/q+\beta)|^2\\
 &=q\sum_{u\bmod q}|S^g_u(\beta)|^2\\
 &\le (X+q)\sum_n|g_n|^2
 \ll_W X^2m \qquad(q\le X). \tag{5.1}
\end{aligned}
\]
The phase \(e(n\beta)\) is unimodular and changes nothing.  This is a logarithmic
loss above the \(X^2\) natural threshold, not a saving.

### 5.2 Pointwise Vaughan (CITED + PROVED bookkeeping, insufficient)

The citation of record is Vaughan, *The Hardy--Littlewood Method*, 2nd ed.,
Theorem 3.1, in the exact form audited in `FABLE_U8_MIDDLEBOX_AUDIT.md` B4:
\[
 |P_\nu(a/q+\beta)|\ll_C
 (Xq^{-1/2}+X^{4/5}+X^{1/2}q^{1/2})(\log X)^4. \tag{5.2}
\]
At natural radius \(C/X\), use the mandatory Abel wrapper at the exact rational;
its cost is \(1+O(C)\).  The model sum is smaller than the displayed prime bound for
every fixed \(0<\alpha<1\), so the same shape bounds \(P_g\).  Summing the square of
(5.2) over \(q/2\) odd numerators gives (A3):
\[
 q\left[(Xq^{-1/2})^2+X^{8/5}+(X^{1/2}q^{1/2})^2\right]X^{o(1)}
 =X^{o(1)}(X^2+X^{8/5+\alpha}+X^{1+2\alpha}). \tag{5.3}
\]
For \(0<\alpha\le2/5\), the first term is exactly \(X^2\); the conductor saving
\(q^{-1/2}\) is cancelled by the \(q\) grid points.  For \(\alpha>2/5\), at least
one other term exceeds \(X^2\).  This is the exact Route-A form of
W15-SPINE-POINTWISE (`FABLE_U5_TOOLS_AUDIT.md` C5).

Equivalently, if a per-character/Postnikov estimate has the shape
\(|T_\chi|\ll X^{1-\eta(\alpha)+o(1)}\), then (A2) gives
\[
 \sum_{a\ {\rm odd}}|P(a/q+\beta)|^2
 \ll X^{2+\alpha-2\eta(\alpha)+o(1)}. \tag{5.4}
\]
A power saving requires the strict inequality
\[
 \eta(\alpha)>\alpha/2. \tag{5.5}
\]
Square-root conductor cancellation gives equality in (5.5), hence zero margin.

### 5.3 Postnikov and complete sums (PROVED structure; GAP estimate)

The cached exact Postnikov parametrization (`PHASE2II_BLUEPRINT.md` §1) rewrites every
primitive \(\chi\bmod2^r\) as a polynomial phase in the 2-adic logarithm.  This is
compatible with (3.2), but it supplies no inequality: summing the full primitive family
returns the same anti-invariant Parseval projection.

After Vaughan/Heath--Brown decomposition, the cached record itself leaves the relevant
Type-II family moment/correlation open: see `PHASE2II_BLUEPRINT.md` §3.3--§3.4, and the
adjudicated `FABLE_B2_VERDICT.md` §3, where SS-3 is adopted as a creative target rather
than banked as a closure.  Even granting the admissible completed-sum estimates for
every Type-I piece, the Type-II mean square and, for the native sector, the
off-diagonal matrices \(U_{h_Q}\), remain.  Unitarity (4.6) shows why a complete-sum
bound plus phase-blind Cauchy--Schwarz cannot create the missing saving.

### 5.4 Existing partial closures do not constitute the requested range

* Fixed \(r\) is recorded only as fixed-modulus PNT-in-progressions closure in
  `FABLE_U6_TOOLKIT_AUDIT.md` §4; it is not an interval \([\varepsilon m,cm]\).
* U5-SP (`FABLE_U5_BRIDGE_AUDIT.md` §3) treats only a sparse set of numerators and radius
  \(X^{-1}m^{-\gamma}\), and is conditional on the separate DMR layer input.  Its own
  audit proves that the natural radius \(\gamma=0\) gives exponents \(4.32\) and
  \(4.16\), both above the \(m^4\) target.
* The exact-lift/base-4 grid closures live in different coordinates or radii and do not
  imply (A1) uniformly on the natural true-phase shell; the role restriction is recorded
  in `MATH_NOTES.md` §133.

Thus none is a rigorously proved positive exponent range for the object audited here.

## 6. The sharply stated missing lemmas

A strong, clean diagonal input would be:

**LEMMA A-DV (GAP).**  There exist \(0<\varepsilon<c<1\) and \(\delta>0\) such that,
uniformly for \(\varepsilon m\le r\le cm\) and \(|\beta|\le C/X\),
\[
 \sum_{\chi\ ({\rm mod}\ 2^r)\atop\operatorname{cond}\chi=2^r}
 |T^g_\chi(\beta)|^2\ll_{W,C}X^{2-\delta}. \tag{6.1}
\]
By (A2), this gives a power saving on the whole natural opposite-class shell.  The
weaker integrated form sufficient for a frozen one-level kernel is
\[
 \int_{-C/X}^{C/X}\sum_{\chi\ {\rm primitive}(2^r)}|T^g_\chi(\beta)|^2d\beta=o_W(X),
 \tag{6.2}
\]
with a power margin if \(O(m)\) levels are to be summed without further weights.

For the native \(s=2\) sector, the honest direct input is stronger/different:

**LEMMA A-NATIVE2 (GAP).**  In the exact expansion (4.8), the label-averaged
off-diagonal primitive-character covariance obtained from (4.3), with the matrices
\(U_{h_Q}\), is \(o_W(2^m m^4)\) before the global \(2^{-m}\) normalization,
equivalently \(o_W(m^4)\) after normalization, on the natural-radius integral.

Neither lemma follows from (5.1)--(5.3), the Postnikov phase identity, or cached
complete-sum estimates.  A-DV is positive diagonal dispersion; A-NATIVE2 must also
consume the binary label shifts and their signs.  Conflating these two is the exact
normalization/interface error this audit rules out.

## 7. Record citations

* Exact opposite-class identity and scope warning: `FABLE_U9_CENSUS_AUDIT.md` B2.
* Walsh sector ledger and \(s=2\) \(m^{1/5}\) failure: `FABLE_U9_SECTOR_AUDIT.md` A4.
* Walsh mask expansion/support and the correct Vaughan citation/wrapper:
  `FABLE_U8_MIDDLEBOX_AUDIT.md` B1--B4.
* Pointwise spine wall: `FABLE_U5_TOOLS_AUDIT.md` C5.
* Narrow-radius-only partial: `FABLE_U5_BRIDGE_AUDIT.md` §3.
* Fixed-depth Haar variance versus proportional-depth GAP:
  `FABLE_U6_TOOLKIT_AUDIT.md` §4.
* Postnikov structure and unresolved Type II:
  `PHASE2II_BLUEPRINT.md` §§1, 3.3--3.4; adjudicated target status in
  `FABLE_B2_VERDICT.md` §3 (SS-3).
