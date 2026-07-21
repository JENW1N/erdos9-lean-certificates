# ENDGAME GPT-1L — primitive-character transfer for sparse digit twists

Date: 2026-07-21. Callsign: GPT-1L. Route: A / corpus-transfer breaker.

All assertions below are graded `PROVED`, `CITED`, `CONDITIONAL`, or `GAP`.
The audited files are not modified. The only imported banked facts used for
scope are `FABLE_U9_CENSUS_AUDIT.md` B2 and `FABLE_U9_SECTOR_AUDIT.md` A4.

## 0. Verdict

`PROVED.` For every power (q=2^r), (r\ge 3), the opposite-class
dispersion has the exact primitive-character resolution

\[
 \sum_{\substack{a\bmod q\\a\ {\rm odd}}}
 |P(a/q+\beta)|^2
 =\frac q2\sum_{u\bmod q/2}|S_u(\beta)-S_{u+q/2}(\beta)|^2
 =2\sum_{\chi\bmod q}^{*}|T_\chi(\beta)|^2.                 \tag{0.1}
\]

Here the star means primitive Dirichlet characters of exact conductor (q).

`PROVED.` If a binary Walsh character has top digit (t=r-1), its twisted
prime transform is a unit-vector linear combination of only the odd additive
samples in (0.1). More strongly, all Walsh characters with top digit (t)
form a complete orthogonal basis of the same anti-invariant residue space as
the primitive characters. Thus completing **all** top-(t) Walsh characters
gives (0.1) exactly.

`PROVED (scope correction).` The native ENDGAME sectors use only sparse Walsh
characters: for the (s=2) sector there are (t-1=O(m)) top-(t) characters,
whereas the completed anti-invariant space has dimension (q/4=2^{t-1}).
Therefore the native (s=2) quadratic form is a polynomial-rank subprojection
of (0.1), not the full dispersion. Full opposite-class dispersion is a
sufficient positive completion, but there is no two-sided scalar equivalence.

`PROVED (exact failure display).` On one full odd-grid packet,

\[
 \sum_{\chi\bmod q}^{*}\int_0^{2/q}|T_\chi(\beta)|^2\,d\beta
 =\frac12\sum_n|c_n|^2.                                    \tag{0.2}
\]

Hence an unweighted primitive-family mean-square cannot itself supply a
vanishing relative factor: it conserves the coefficient (L^2) mass. A
successful Route-A estimate must retain the sparse Walsh projector and its
joint binary-shift/minor-arc weight. Replacing it by the full nonnegative
primitive family before that joint structure is used over-completes the target.

`GAP.` Opening a von Mangoldt factor by Vaughan or Heath--Brown leaves a
signed congruence--proximity Type-II energy, displayed exactly in Section 6.
No already-proved L-function-free Postnikov/Vaughan item located in the vault
gives the required asymptotic for that energy. No exponent interval
(r\in[\varepsilon m,cm]), no (s=2) sector, and no positive-density label
piece of T1--T5 is closed by this manuscript. Fraction closed: **0%**.

## 1. Odd-residue setup

Fix (q=2^r), (r\ge3). Let ((c_n)) be a finitely supported complex
sequence supported on odd integers and put

\[
 P(\theta)=\sum_n c_ne(n\theta),\qquad e(z)=e^{2\pi iz},       \tag{1.1}
\]

\[
 S_u(\beta)=\sum_{n\equiv u\ (q)}c_ne(n\beta)
 \quad (u\in U_q:=(\mathbb Z/q\mathbb Z)^\times),             \tag{1.2}
\]

and, for a Dirichlet character modulo (q),

\[
 T_\chi(\beta)=\sum_n c_n\chi(n)e(n\beta)
 =\sum_{u\in U_q}\chi(u)S_u(\beta).                          \tag{1.3}
\]

Complex conjugating every character in (1.3) changes none of the quadratic
identities below.

Put

\[
 \tau=1+q/2\in U_q.                                           \tag{1.4}
\]

For every odd (u),

\[
 \tau u\equiv u+q/2\pmod q,                                  \tag{1.5}
\]

because ((q/2)(u-1)) is divisible by (q).

## 2. Primitive characters are exactly the anti-invariant modes

### Theorem 2.1 (`PROVED`)

A character (chi\bmod q) is primitive of exact conductor (q) if and
only if

\[
 \chi(\tau)=-1.                                               \tag{2.1}
\]

#### Proof

Reduction (U_q\to U_{q/2}) is onto and has kernel

\[
 \ker(U_q\to U_{q/2})=\{1,\tau\}.                             \tag{2.2}
\]

A character is induced from modulus (q/2) exactly when it is trivial on
this kernel, namely when (chi(\tau)=1). Otherwise it has conductor (q),
and a character takes only the values (\pm1) on the order-two element
(\tau). This proves (2.1). \(\square\)

There are (\varphi(q)/2=q/4) primitive characters.

### Theorem 2.2: primitive orthogonality (`PROVED`)

For odd residues (u,v\bmod q),

\[
 \sum_{\chi\bmod q}^{*}\chi(u)\overline{\chi(v)}
 =\frac q4\bigl(1_{u\equiv v\ (q)}
                 -1_{u\equiv v+q/2\ (q)}\bigr).              \tag{2.3}
\]

#### Proof

The indicator of the primitive half of the full character group is
((1-\chi(\tau))/2). Full character orthogonality and (1.5) give

\[
\begin{aligned}
 \sum_{\chi}^{*}\chi(u)\overline{\chi(v)}
 &=\frac12\sum_{\chi\bmod q}
      (1-\chi(\tau))\chi(u)\overline{\chi(v)}\\
 &=\frac12\frac q2
   \bigl(1_{u\equiv v\ (q)}-1_{\tau u\equiv v\ (q)}\bigr),
\end{aligned}
\]

which is (2.3). \(\square\)

### Corollary 2.3: the exact primitive resolution (`PROVED`)

Define

\[
 D_q(\beta)=\sum_{u\bmod q/2}
 |S_u(\beta)-S_{u+q/2}(\beta)|^2,                              \tag{2.4}
\]

where the sum runs over the odd classes modulo (q/2). Then

\[
 \sum_{\chi\bmod q}^{*}|T_\chi(\beta)|^2=\frac q4D_q(\beta). \tag{2.5}
\]

This follows by expanding (1.3), inserting (2.3), and grouping the two
lifts of each odd class modulo (q/2).

## 3. Additive odd grids and the factors of two

### Theorem 3.1 (`PROVED`)

For every real (\beta),

\[
 \sum_{\substack{a\bmod q\\a\ {\rm odd}}}
 |P(a/q+\beta)|^2=\frac q2D_q(\beta).                          \tag{3.1}
\]

Consequently,

\[
 \boxed{
 \sum_{a\ {\rm odd}\ (q)}|P(a/q+\beta)|^2
 =2\sum_{\chi\bmod q}^{*}|T_\chi(\beta)|^2.}                \tag{3.2}
\]

#### Proof

Expansion of the left side of (3.1) uses

\[
 \sum_{a\ {\rm odd}\ (q)}e(ha/q)
 =\frac q2\bigl(1_{h\equiv0\ (q)}
                 -1_{h\equiv q/2\ (q)}\bigr).                \tag{3.3}
\]

Equation (3.3) is obtained by subtracting the even numerators from all
numerators. The resulting two-class kernel is exactly the expansion of
((q/2)D_q(\beta)). Equation (3.2) follows from (2.5). \(\square\)

This independently reproduces the signed-dispersion identity audited in
`FABLE_U9_CENSUS_AUDIT.md` B2 and adds its exact multiplicative-character
diagonalization.

## 4. Sparse Walsh twists: exact projection and rank

For (j\ge1), write

\[
 \varepsilon_j(n)=(-1)^{\lfloor n/2^j\rfloor}.                \tag{4.1}
\]

For a nonempty (J\subseteq\{1,\ldots,t\}) with (t\in J), put

\[
 \omega_J(n)=\prod_{j\in J}\varepsilon_j(n),\qquad q=2^{t+1}.\tag{4.2}
\]

The function (omega_J) is periodic modulo (q), and on odd residues

\[
 \omega_J(u+q/2)=-\omega_J(u).                                \tag{4.3}
\]

Indeed, translation by (2^t=q/2) toggles digit (t) and leaves all lower
digits unchanged.

Let

\[
 \mathcal A_q=\{a:1\le a<q/2,\ a\ {\rm odd}\}.               \tag{4.4}
\]

It has (q/4) elements.

### Lemma 4.1: an additive basis of the anti-space (`PROVED`)

The functions (u\mapsto e(au/q)), (a\in\mathcal A_q), form an
orthogonal basis of

\[
 V_q^-:=\{f:U_q\to\mathbb C:f(u+q/2)=-f(u)\}.                 \tag{4.5}
\]

Every basis vector has squared norm (q/2).

#### Proof

Anti-invariance follows because (a) is odd. If (a,a'\in\mathcal A_q),
then

\[
 \sum_{u\in U_q}e((a-a')u/q)
\]

is (q/2) for (a=a') and zero otherwise: (a-a') is even, while for
distinct representatives it is not divisible by (q/2). The space in
(4.5) has one degree of freedom for each pair
({u,u+q/2}), hence dimension (q/4). \(\square\)

Define the normalized coefficients

\[
 b_J(a)=\frac2q\sum_{u\in U_q}\omega_J(u)e(-au/q)
 \quad(a\in\mathcal A_q).                                    \tag{4.6}
\]

Lemma 4.1 gives

\[
 \omega_J(u)=\sum_{a\in\mathcal A_q}b_J(a)e(au/q),\qquad
 \sum_{a\in\mathcal A_q}|b_J(a)|^2=1.                       \tag{4.7}
\]

Thus, with

\[
 P_J(\beta)=\sum_nc_n\omega_J(n)e(n\beta),                   \tag{4.8}
\]

one has the exact transfer

\[
 P_J(\beta)=\sum_{a\in\mathcal A_q}b_J(a)P(\beta+a/q).       \tag{4.9}
\]

### Corollary 4.2: one sparse twist (`PROVED`)

By (4.7), Cauchy--Schwarz, (3.2), and the duplication
(P(\theta+1/2)=-P(\theta)),

\[
 \boxed{
 |P_J(\beta)|^2
 \le \sum_{a\in\mathcal A_q}|P(\beta+a/q)|^2
 =\sum_{\chi\bmod q}^{*}|T_\chi(\beta)|^2.}                  \tag{4.10}
\]

The last equality has no missing factor of two: (3.2) sums all (q/2)
odd numerators, while (mathcal A_q) contains one of each pair
(a,a+q/2), and the two corresponding absolute squares are equal.

### Theorem 4.3: full Walsh completion (`PROVED`)

The (2^{t-1}=q/4) functions

\[
 \{\omega_J:t\in J\subseteq\{1,\ldots,t\}\}                 \tag{4.11}
\]

form an orthogonal basis of (V_q^-). Therefore

\[
 \boxed{
 \sum_{t\in J\subseteq\{1,\ldots,t\}}|P_J(\beta)|^2
 =\sum_{\chi\bmod q}^{*}|T_\chi(\beta)|^2
 =\sum_{a\in\mathcal A_q}|P(\beta+a/q)|^2.}                  \tag{4.12}
\]

#### Proof

Odd residues modulo (q) are in bijection with the (t) free binary
digits (1,\ldots,t). The Walsh characters in (4.11) are mutually
orthogonal on those (2^t=q/2) strings, all are anti-invariant in the top
digit, and their number is (dim V_q^-=q/4). Parseval in this basis,
Lemma 4.1, and Theorem 2.2 give the three equal expressions. \(\square\)

### Corollary 4.4: the native sparse family is low-rank (`PROVED`)

Let

\[
 \mathcal W_{t,k}=\{J:t\in J\subseteq\{1,\ldots,t\},\ |J|\le k\}.
\]

Then

\[
 |\mathcal W_{t,k}|=\sum_{j=0}^{k-1}\binom{t-1}{j}=O_k(t^{k-1}),             \tag{4.13}
\]

and Bessel gives

\[
 \sum_{J\in\mathcal W_{t,k}}|P_J(\beta)|^2
 \le\sum_{\chi\bmod q}^{*}|T_\chi(\beta)|^2.                \tag{4.14}
\]

For the exact ENDGAME (s=2) subfamily, meaning \(|J|=2\) rather than all
of \(\mathcal W_{t,2}\), there are only (t-1) characters at top digit
(t), versus (q/4=2^{t-1}) primitive modes.

### Proposition 4.5: no scalar equivalence (`PROVED`)

For fixed (k) and sufficiently large (t), there is no positive scalar
(C_{t,k}) for which the sparse energy in (4.14) equals
(C_{t,k}) times the full primitive energy for every coefficient vector.
Indeed, the sparse projector has rank (4.13), while the primitive projector
has rank (q/4). A nonzero vector in the orthogonal complement of the sparse
span has sparse energy zero and positive full energy. Conversely, a vector
parallel to one sparse Walsh character attains equality in (4.14).

These vectors are realizable by a finite odd-supported coefficient sequence:
take one integer representative of each odd residue class modulo (q) and
prescribe its coefficient. Thus the obstruction is an exact finite algebraic
one, not an asymptotic heuristic.

This proposition does not contradict the audited U9 reduction. Audit B2(iv)
explicitly grades the full signed dispersion as a sufficient, weight-frozen
route; it does not assert a two-sided identification with a sparse native
sector.

## 5. Conservation on a complete odd-grid packet

### Theorem 5.1 (`PROVED`)

For every odd-supported finite sequence,

\[
 \int_0^{2/q}\sum_{a\ {\rm odd}\ (q)}
 |P(a/q+\beta)|^2\,d\beta=\int_{\mathbb T}|P(\theta)|^2\,d\theta
 =\sum_n|c_n|^2.                                              \tag{5.1}
\]

Consequently (0.2) holds.

#### Proof

As (a) runs through the odd residues modulo (q), the half-open arcs

\[
 [a/q,(a+2)/q)
\]

partition the circle: consecutive odd numerators differ by (2). This
proves the first equality in (5.1); ordinary Parseval proves the second.
Integrating (3.2) then gives (0.2). \(\square\)

For the ENDGAME coefficient (c_n=g(n)=\nu(n)-\beta_W(n)), the banked
coefficient estimate is

\[
 \sum_n|c_n|^2\ll_W 2^m m.                                   \tag{5.2}
\]

Equation (5.1) shows why modulus size alone cannot yield the missing
(m^{-1/5}) in the (s=2) ledger: after a full odd-grid packet is
integrated, the unweighted primitive completion has exactly the original
coefficient energy. Any saving must be joint with the native sparse
projector, the binary-shift kernel, the W-conditioned arithmetic, or the
already-localized minor/amplitude region. This is consistent with walls
W16-TM and W17-RIESZ; it does not use them as proof inputs.

## 6. What Vaughan/Postnikov leaves: an exact Type-II energy

This section contains only an algebraic expansion; it claims no estimate.
Let

\[
 B_\chi(\beta)=\sum_{m\sim M}\sum_{n\sim N}
 a_mb_n\chi(mn)e(mn\beta),                                   \tag{6.1}
\]

with odd-supported coefficients. Primitive orthogonality (2.3) gives

\[
\begin{aligned}
 \sum_{\chi\bmod q}^{*}|B_\chi(\beta)|^2
 =\frac q4\sum_{m_1,n_1,m_2,n_2}
 &a_{m_1}b_{n_1}\overline{a_{m_2}b_{n_2}}
 e((m_1n_1-m_2n_2)\beta)\\
 &\times\bigl(1_{m_1n_1\equiv m_2n_2\ (q)}
 -1_{m_1n_1\equiv m_2n_2+q/2\ (q)}\bigr).                  \tag{6.2}
\end{aligned}
\]

For a nonnegative smooth (\beta)-weight (w), integration replaces the
phase in (6.2) by

\[
 \widehat w(m_1n_1-m_2n_2).                                  \tag{6.3}
\]

Thus the Type-II block is a **signed congruence--proximity bilinear
energy**. The same expansion, without the opposite-class subtraction, is
the `ADC` object in `PHASE2II_BLUEPRINT.md` Section 3.3; that file grades
the needed main-term-plus-(o(1)) asymptotic as open. The subtraction in
(6.2) removes every character induced from (q/2), but it does not by
itself estimate the surviving primitive block.

The 2-adic Postnikov formula can rewrite each individual primitive
(chi(mn)) as a polynomial phase on suitable unit charts. After summing
the **complete primitive family**, however, exact orthogonality returns
(6.2). Therefore a complete-sum bound is useful only if it is retained
inside a bilinear/dispersion argument that proves cancellation in (6.2);
applying absolute values before the off-diagonal is summed returns a
critical-order upper bound.

`RECORD CHECK, not a new theorem.` The following cached files were inspected:

- `PHASE2II_BLUEPRINT.md` Sections 3.2--3.4: Type I is recorded as a
  Postnikov--Korobov `PROVED-route`, while Type II is exactly the open
  congruence--proximity energy;
- `SIEVE_2ADIC.md`: its target restricted 2-adic large sieve remains open
  at the spread-set step;
- `FB2_G1.md`: its literal (5/4) convolution form requires the open
  joint archimedean--Postnikov engine G1b;
- `SOL2_FINDINGS.md` Sections 10, 37, and 42: the primitive half-shift
  projector is exact, but unsigned completion/Young/large-sieve routes
  retain the critical norm.

None of these files states a proved L-function-free estimate that supplies
the kernel-weighted (o(c_\ell^2m^4)) Type-II asymptotic required here.
This is an absence-of-input report, not a proof that no such theorem exists.

## 7. Fail-closed ledger

### PROVED in this manuscript

1. Primitive characters modulo (2^r) are exactly the (-1) eigenspace of
   translation by (q/2), with exact orthogonality constant (q/4).
2. The additive odd-grid, opposite-class, and primitive-character
   identities (0.1), including every factor of two.
3. The exact Fourier transfer (4.9) for a sparse digit twist.
4. Full top-digit Walsh completion equals the primitive dispersion; the
   (s=2) family is only rank (t-1) inside rank (2^{t-1}).
5. No scalar two-sided sparse/full equivalence, with finite attaining and
   annihilating coefficient vectors.
6. Complete-packet conservation (0.2)/(5.1).
7. The signed primitive Type-II expansion (6.2).

### CITED / consumed only for scope

- `FABLE_U9_CENSUS_AUDIT.md` B2: audited signed-dispersion identity and
  the one-way weight-freezing scope.
- `FABLE_U9_SECTOR_AUDIT.md` A4: audited (s=2) ledger deficit
  (m^{1/5}) at (H=m^{3/5}).
- Banked ENDGAME setup: (sum|g|^2\ll_W2^m m).

### GAP / not claimed

1. Any saving for the native sparse projector after the binary-shift
   kernel is retained.
2. Any Type-II asymptotic in (6.2).
3. Any positive interval of dyadic exponents (r).
4. Any (s=2) sector or positive-density family closure.
5. Any implication beyond the audited conditional statement
   ((3.2)+(QF)+(\mathrm{Lemma\ R})\Rightarrow) density zero for Erdős #9.

Fraction of T1--T5 closed: **0%**. Lemma R remains `GAP`.

### E9-END synchronization

The later adjudicated problem statement `FABLE_U9_VERDICT.md` §6 supersedes
the T1--T5 wording above. In its terminology, (3.2) is an exact
diagonalization of the paired-class dyadic spine in E9-END(c), and (6.2) is
the signed primitive Type-II energy that still needs an \(o(1)\)-relative
saving after census-weight freezing. The packet conservation theorem rules
out only the unweighted complete-family shortcut; it does not rule out the
required weighted sparse/bilinear cancellation. This manuscript proves none
of S1--S3, closes none of the eleven open sectors or the high-\(F\) core,
and closes no proportional dyadic depth. Its literal E9-END bulk closure is
therefore **0%**.
