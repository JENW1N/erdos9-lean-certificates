# ENDGAME SQUAD-10 — the projected two-mask lemma: exact Fourier matrix and a soft-data wall

**Callsign:** SQUAD10-PD.  **Date:** 2026-07-21.  **Target:** GPT-9's
projected estimate (PD) on

\[
 I_m=[\lceil m/4\rceil,\lfloor m/2\rfloor].
\]

All assertions are graded **PROVED**, **CITED**, **REFUTED-AS-AN-IMPLICATION**,
or **GAP**.  This manuscript does not alter any audited file.

## 0. Fail-closed verdict

**GAP.**  I do not prove (PD) for the prime-minus-model field.  In particular, I
do not close a positive-density part of T1--T5.

**PROVED.**  The discrete Fourier coefficients of a two-bit Walsh twist are
explicit.  At top bit \(t\), their \((t-1)\)-by-\(2^t\) matrix has orthonormal
rows, hence operator norm exactly one.  It is very far from column-flat: the
eligible adjacent-bit row has first primitive coefficient at least \(2/\pi\).
Consequently, the heuristic gain
\(\sqrt{t/2^t}\) from retaining only Walsh level one is false without an
arithmetic equidistribution statement.

**PROVED.**  There is a central-collar-supported coefficient field with the
native mass \(\sum |a_x|^2=m|K_m|\), coefficient bound \(\max|a_x|=O(m)\), and
simultaneous pointwise bounds

\[
 \max_{J\in\{\varnothing\}\cup\mathcal J_m}\|P_J\|_\infty
 \ll m\sqrt N=o(N^{4/5}),
\]

but for which the exact left side of (PD), on the same density-one angular set,
is \(\gg m^2\).  Here \(\mathcal J_m\) is the two-bit family with top bit in
\(I_m\).  Thus exact Fourier algebra, the global family mean square, collar
support, \(L^2\)/\(L^\infty\) budgets, and even a hypothetical uniform
Vaughan-strength pointwise cap do not imply the required \(o(m^{9/5})\).

This is a method counterexample, not a counterexample to the arithmetic field
\(g=\nu-\beta_W\).  It leaves open precisely a prime-specific signed joint
estimate correlating \(P\) with the eligible level-one family.

## 1. Setup and the exact size of the projected family

Put \(N=2^m\) and retain the original bit positions \(1,\ldots,m\).  For a
coefficient field \(a=(a_x)\), supported on a set \(\Omega_m\subseteq\{0,1\}^m\),
write

\[
 P_J(\theta)=\sum_{x\in\Omega_m}a_x\chi_J(x)e(\iota_d(x)\theta),
 \qquad \chi_J(x)=(-1)^{\sum_{j\in J}x_j}.
 \tag{1.1}
\]

Let

\[
 \mathcal J_m=\bigl\{\{j,t\}:1\le j<t,\ t\in I_m\bigr\},
 \qquad L_m=|\mathcal J_m|.
 \tag{1.2}
\]

The hockey-stick calculation gives

\[
 L_m=\sum_{t=\lceil m/4\rceil}^{\lfloor m/2\rfloor}(t-1)
     =\left(\frac3{32}+o(1)\right)m^2.                    \tag{1.3}
\]

Thus this is the fraction \(3/16+o(1)\) of all two-bit supports, in agreement
with GPT-9's general top-bit fraction
\((1/2)^2-(1/4)^2=3/16\).

For a measurable \(S\subseteq\mathbb T\), define the projected positive
functional

\[
 \mathscr P_S(a)=\frac1N\int_S |P_\varnothing(\theta)|
       \left(\sum_{J\in\mathcal J_m}|P_J(\theta)|^2\right)^{1/2}d\theta.
 \tag{1.4}
\]

GPT-9's (PD) is \(\mathscr P_S(g1_{K_m})=o(c_\ell^2m^{9/5})\) for
\(S=\mathfrak m_m(W_\ell)\cap E_{m^{3/5}}\).

## 2. Exact additive Fourier coefficients of a two-bit twist

Fix \(1\le j<t\), put \(q=2^{t+1}\), and view
\(w_{j,t}(n)=(-1)^{\operatorname{bit}_j(n)+\operatorname{bit}_t(n)}\) as a
function modulo \(q\).  Let

\[
 c_{j,t}(k)=\frac1q\sum_{n\bmod q}w_{j,t}(n)e(-kn/q).
 \tag{2.1}
\]

### Proposition 2.1 — PROVED

Let \(\zeta=e(-1/q)\).  Then

\[
 \boxed{
 c_{j,t}(k)=
 \begin{cases}
 \displaystyle {4\over q}\,
 {1-\zeta^{k2^j}\over(1-\zeta^k)(1+\zeta^{k2^j})},&k\ \mathrm{odd},\\[6pt]
 0,&k\ \mathrm{even}.
 \end{cases}}                                             \tag{2.2}
\]

In particular,

\[
 |c_{j,t}(k)|={2\over q|\sin(\pi k/q)|}
       \left|\tan\!\left({\pi k2^j\over q}\right)\right|
       \qquad(k\ \mathrm{odd}).                           \tag{2.3}
\]

**Proof.**  Put \(M=q/2\), \(L=2^{j+1}\), and \(z=\zeta^k\).  The top bit
changes sign after translation by \(M\), while the lower bit does not.  For odd
\(k\), \(z^M=-1\), so the second half duplicates the first and

\[
 \begin{aligned}
 \sum_{n\bmod q}w_{j,t}(n)z^n
 &=2\sum_{0\le n<M}(-1)^{\operatorname{bit}_j(n)}z^n\\
 &=2\,{1-z^M\over1-z^L}\,{(1-z^{2^j})^2\over1-z}\\
 &=4\,{1-z^{2^j}\over(1-z)(1+z^{2^j})}.
 \end{aligned}
\]

For even \(k\), pairing the two halves gives zero.  Division by \(q\) proves
(2.2), and elementary half-angle identities give (2.3).  \(\square\)

Fourier inversion now gives the exact shifted-prime identity

\[
 \boxed{
 P_{\{j,t\}}(\theta)=
   \sum_{\substack{k\bmod q\\k\ \mathrm{odd}}}
       c_{j,t}(k)P_\varnothing(\theta+k/q).}               \tag{2.4}
\]

No layer is removed in (2.4); it holds for every coefficient sequence.

### Proposition 2.2 — PROVED normalization wall

Let \(C_t=(c_{j,t}(k))\), with rows \(1\le j<t\) and odd columns
\(k\bmod q\).  Then

\[
 C_tC_t^*=I_{t-1},\qquad \|C_t\|_{2\to2}=1.               \tag{2.5}
\]

Moreover, for the adjacent-bit row \(j=t-1\),

\[
 |c_{t-1,t}(k)|={2\over q|\sin(\pi k/q)|},
 \qquad
 |c_{t-1,t}(1)|={2\over q\sin(\pi/q)}\ge {2\over\pi}.    \tag{2.6}
\]

Consequently the column leverage
\(\lambda_t(k)=\sum_{j=1}^{t-1}|c_{j,t}(k)|^2\) satisfies

\[
 \lambda_t(1)\ge {4\over\pi^2},                           \tag{2.7}
\]

although its average over the \(q/2\) odd columns is only
\(2(t-1)/q\).  Also

\[
 \sum_{k\ \mathrm{odd}}|c_{t-1,t}(k)|=\Theta(\log q)=\Theta(t). \tag{2.8}
\]

**Proof.**  The functions \(w_{j,t}\) are distinct Walsh characters and are
orthonormal in normalized counting measure modulo \(q\).  The discrete Fourier
transform is unitary, proving (2.5).  In (2.3), putting \(j=t-1\) makes
\(|\tan(\pi k/4)|=1\) for odd \(k\), which proves (2.6)--(2.7).  Finally pair
\(k\) with \(q-k\), use \(\sin(\pi k/q)\le\pi k/q\) for the lower bound and
\(\sin(\pi k/q)\ge2k/q\) for \(1\le k\le q/2\) for the upper bound.  The
odd harmonic sum is \(\Theta(\log q)\), proving (2.8).  \(\square\)

Thus restricting the full opposite-class shell to \(t-1\) level-one rows does
not grant an operator factor \(\sqrt{(t-1)/(q/2)}\).  The operator norm is exactly
one, and a single primitive column already has constant leverage.  Any gain from
the small row count must prove that the arithmetic vector
\((P(\theta+k/q))_{k\ \mathrm{odd}}\) avoids these high-leverage directions.

## 3. The exact global family diagonal

For every \(J\), Parseval gives

\[
 \int_{\mathbb T}|P_J(\theta)|^2d\theta=\sum_{x\in\Omega_m}|a_x|^2,
 \tag{3.1}
\]

because a Walsh twist is unimodular.  Hence

\[
 \boxed{
 \int_{\mathbb T}\sum_{J\in\mathcal J_m}|P_J(\theta)|^2d\theta
 =L_m\sum_{x\in\Omega_m}|a_x|^2.}                         \tag{3.2}
\]

At the native mass \(\sum|a_x|^2\asymp Nm\), (3.2) is
\(\asymp Nm^3\), exactly the input producing GPT-9's \(m^2\) Cauchy bound.
There can be no saving in the unweighted family mean square itself.

The remaining logical possibility is anticorrelation between
\(|P_\varnothing|\) and the level-one square function on the particular domain
\(S\).  The next theorem shows that no such anticorrelation follows from the
soft budgets under discussion.

## 4. A layer-preserving counterexample at the exact PD normalization

### Theorem 4.1 (PD soft wall) — PROVED

Let \(\Omega_m\subseteq\{0,1\}^m\) have cardinality \(n_m\), and let
\(S_m\subseteq\mathbb T\) be measurable.  There is a **real** coefficient field
supported on \(\Omega_m\) such that

\[
 \sum_{x\in\Omega_m}|a_x|^2=mn_m                                      \tag{4.1}
\]

and

\[
 \boxed{
 \mathscr P_{S_m}(a)\ge c_0\,{n_m\over N}\,m\sqrt{L_m}\,
                  \operatorname{meas}(S_m),}                            \tag{4.2}
\]

for an absolute \(c_0>0\).  If \(n_m\asymp N\) and
\(\operatorname{meas}(S_m)\) is bounded below by a positive constant, the field
can simultaneously be chosen so that

\[
 \max_x|a_x|\ll m,
 \qquad
 \max_{J\in\{\varnothing\}\cup\mathcal J_m}\|P_J\|_\infty
 \ll \sqrt{mn_m\log(X(L_m+1))}\ll m\sqrt N.             \tag{4.3}
\]

**Proof of (4.2).**  Take independent standard real Gaussians
\((g_x)_{x\in\Omega_m}\).  At a fixed \(\theta\), identify complex numbers with
vectors in \(\mathbb R^2\), and put

\[
 X_0=P_\varnothing^g(\theta),\qquad
 Y=(P_J^g(\theta))_{J\in\mathcal J_m}.
\]

Thus \(X_0\in\mathbb R^2\), \(Y\in\mathbb R^{2L_m}\), and they are jointly
real Gaussian.  Without any orthogonality assumption on the restricted collar,

\[
 \mathbb E|X_0|^2=n_m,qquad
 \mathbb E\|Y\|_2^2=L_mn_m.                               \tag{4.4}
\]

Regress \(Y\) on \(X_0\): write \(Y=CX_0+Z\), where \(Z\) is Gaussian and
independent of \(X_0\) (use the covariance pseudoinverse if \(X_0\) is
degenerate).  Put
\(A=\mathbb E\|CX_0\|_2^2\) and
\(T=\mathbb E\|Z\|_2^2\).  Orthogonality gives

\[
 A+T=L_mn_m.                                               \tag{4.5}
\]

For every centered real Gaussian vector \(V\), writing
\(v=\mathbb E\|V\|_2^2\),

\[
 \mathbb E\|V\|_2^4=v^2+2\operatorname{tr}(\Sigma_V^2)\le3v^2.
\]

Interpolation between \(L^1,L^2,L^4\) therefore yields
\(\mathbb E\|V\|_2\ge\sqrt{v/3}\).

If \(T\ge L_mn_m/2\), the map
\(v\mapsto\mathbb E\|Z+v\|_2\) is convex and even, hence minimized at zero.
Independence then gives

\[
 \mathbb E(|X_0|\|Y\|_2)
 \ge \mathbb E|X_0|\,\mathbb E\|Z\|_2
 \ge {1\over\sqrt{18}}n_m\sqrt{L_m}.                     \tag{4.6}
\]

It remains to treat \(A\ge L_mn_m/2\).  Put
\(U=|X_0|\) and \(V=\|CX_0\|_2\).  Wick's formula for the two nonnegative
quadratic forms gives
\(\mathbb E(U^2V^2)\ge(\mathbb EU^2)(\mathbb EV^2)=n_mA\).
Moreover, Minkowski applied after diagonalizing a Gaussian quadratic form gives

\[
 \mathbb EU^8\le105n_m^4,
 \qquad
 \mathbb EV^8\le105A^4.
\]

Thus Cauchy gives
\(\mathbb E(UV)^4\le105n_m^2A^2\), and interpolation applied to \(UV\)
gives

\[
 \mathbb E(UV)\ge {\sqrt{n_mA}\over\sqrt{105}}
 \ge {1\over\sqrt{210}}n_m\sqrt{L_m}.                    \tag{4.7}
\]

Conditional Jensen gives
\(\mathbb E_Z\|CX_0+Z\|_2\ge\|CX_0\|_2\), so (4.7) is also a lower bound
for \(\mathbb E(|X_0|\|Y\|_2)\).  Thus (4.7), with
\(c_*=1/\sqrt{210}\), holds in both cases.
Integrating it over \(S_m\) and dividing by \(N\) gives

\[
 \mathbb E\mathscr P_{S_m}(g)
 \ge c_*{n_m\over N}\sqrt{L_m}\,
       \operatorname{meas}(S_m).                          \tag{4.8}
\]

Use the polar decomposition \(g=Ru\), where \(u\) is uniform on the unit
sphere of \(\mathbb R^{n_m}\), \(R\) is independent, and
\(\mathbb ER^2=n_m\).  Since \(\mathscr P\) is homogeneous of degree two,
the vector \(a=\sqrt{mn_m}\,u\) has (4.1) and its spherical expectation is
\(m\) times (4.8).  Some realization satisfies (4.2).  \(\square\)

**Proof of the simultaneous bounds (4.3).**  For fixed \((J,\theta)\), spherical
concentration gives

\[
 \mathbb P\left\{|P_J(\theta)|>
 A\sqrt{mn_m\log R_m}\right\}\le R_m^{-A^2/2}            \tag{4.9}
\]

for large \(m\), where \(R_m\asymp X(L_m+1)\).  A grid of \(O(X)\) points,
Bernstein's inequality for trigonometric polynomials of degree at most \(X\),
and a union bound over \(L_m+1\) polynomials turn (4.9) into the second bound
in (4.3) with probability \(1-o(1)\).  The same spherical tail, now unioned
over the \(n_m\) coordinate vectors, gives \(\max_x|a_x|\ll m\) with
probability \(1-o(1)\).

Finally, for every realization satisfying (4.1), Cauchy and (3.2) give the
deterministic ceiling

\[
 \mathscr P_{S_m}(a)\le {mn_m\over N}\sqrt{L_m}.          \tag{4.10}
\]

The bad event in (4.3) has probability \(o(1)\), so its contribution to the
spherical expectation is \(o(1)\) times (4.10).  Restricting the expectation
in (4.2) to the good event therefore preserves a positive absolute constant.
This proves simultaneous attainability.  \(\square\)

### Corollary 4.2 — PROVED specialization to GPT-9's domain

Take \(\Omega_m=K_m\), the audited central collar.  Then
\(|K_m|/N=1-o(1)\).  For fixed \(W_\ell\), the fixed-denominator major arcs
have measure \(o(1)\), while the audited lacunary tail bound gives

\[
 \operatorname{meas}\{|F|>m^{3/5}\}
 \le4\exp(-c m^{1/5})=o(1).
\]

Hence
\(S_m=\mathfrak m_m(W_\ell)\cap E_{m^{3/5}}\) has measure \(1-o(1)\).
Equations (1.3) and (4.2) yield a collared field with

\[
 \boxed{\mathscr P_{S_m}(a)\gg m^2.}                     \tag{4.11}
\]

For every fixed \(\ell\), this exceeds the target
\(o(c_\ell^2m^{9/5})\) by a factor \(\gg c_\ell^{-2}m^{1/5}\).
Again, (4.11) is a soft-input counterexample, not an assertion about primes.

## 5. What the named arithmetic inputs do and do not supply

### 5.1 Exact Fourier coefficients plus family averaging

**REFUTED-AS-AN-IMPLICATION.**  Row orthogonality alone gives a contraction,
not the dimension-ratio gain: (2.5) is sharp, and (2.7) exhibits a resonant
primitive column.  Global averaging is fixed at the critical value (3.2).
Theorem 4.1 shows that the mixed positive functional can also attain that scale
on the exact density-one domain.

### 5.2 Pointwise Vaughan

**REFUTED-AS-A-CAP-ONLY IMPLICATION.**  On captured arcs, inserting (2.4) into
Vaughan at the shifted middle denominator is valid and is precisely the banked
"twists are minor-arc objects" mechanism.  It does not cover a generic
\(\theta\) in (PD): transporting an exact-rational estimate to
\(k/q+\theta\) by Abel summation costs \(1+X\|\theta\|\), which is polynomial
only on narrow arcs.

More fundamentally, the witness in Theorem 4.1 obeys
\(\|P_J\|_\infty\ll m\sqrt N=o(N^{4/5})\) simultaneously for every relevant
\(J\), yet (4.11) holds.  Thus even granting a uniform bound stronger than the
middle term in Vaughan's estimate does not yield the missing \(m^{1/5}\) when
it is used only as an \(L^\infty\) cap.  A Vaughan opening must retain signed
Type-I/II correlation across \(P\), the two-bit rows, and the minor set.

### 5.3 MMR layer control

**REFUTED-AS-A-CAP-ONLY IMPLICATION.**  The audited MMR consequence for one
layered prime transform has residual size
\(Xm^{-1/2+o(1)}\).  Applying it after the exact Fourier expansion (2.4) by
triangle inequality additionally pays the Fourier \(\ell^1\) norm; already the
adjacent row pays \(\Theta(m)\) by (2.8).  No cancellation between the MMR
errors at distinct shifted phases is part of the theorem.

Theorem 4.1 is stronger as a normalization test: its simultaneous cap
\(m\sqrt N\) is exponentially below \(Nm^{-1/2+o(1)}\), but its PD functional
is still critical.  Therefore the numerical MMR endpoint, collar support, and
ordinary moments do not imply (PD).  This does not refute using the full
arithmetic content of MMR inside a new joint estimate; it refutes only treating
the theorem as an independent pointwise error bar for each Walsh row.

### 5.4 Postnikov / complete sums

**CITED/PROVED FROM ROUTE A.**  The exact shifted primitive-character matrix is
unitary, and native labels have zero character diagonal at their natural
modulus.  Entrywise square-root complete-sum bounds followed by Cauchy therefore
return the original norm.  Proposition 2.2 is the additive two-bit version of
the same obstruction.  A gain requires a signed incomplete Type-II covariance,
not another complete change of basis.

## 6. Exact remaining lemma

The open arithmetic statement is still GPT-9's (PD), now with the method fence
made explicit:

\[
 {1\over N}\int_{\mathfrak m_m(W_\ell)\cap E_{m^{3/5}}}
 |P_{g,K}(\theta)|
 \left(\sum_{\substack{t\in I_m\\1\le j<t}}
 |P_{g,K;\{j,t\}}(\theta)|^2\right)^{1/2}d\theta
 =o(c_\ell^2m^{9/5}).                                      \tag{6.1}
\]

Nothing proved here estimates (6.1) for \(g\).  A successful proof must consume
prime arithmetic in a way that forces anticorrelation or cancellation inside the
joint family; separate pointwise bounds, separate mean squares, and the exact
Fourier/character changes of basis are now rigorously fenced.

## 7. Ledger

| Item | Grade | Consequence |
|---|---|---|
| Two-bit DFT (2.2)--(2.4) | **PROVED** | Exact primitive additive coefficients |
| Row Gram matrix (2.5) | **PROVED** | Operator norm is exactly one |
| Resonant coefficient/leverage (2.6)--(2.8) | **PROVED** | No \(\sqrt{t/2^t}\) gain |
| Global family diagonal (3.2) | **PROVED** | Mean square is exactly critical |
| PD soft wall, central collar (4.2), (4.11) | **PROVED** | \(\gg m^2\) is compatible with all soft budgets |
| Simultaneous \(O(m\sqrt N)\) Fourier caps | **PROVED** | Pointwise Vaughan/MMR caps alone cannot close PD |
| (PD) for the prime field | **GAP** | Requires a new signed prime-family estimate |
| T1--T5 newly closed | **0/5** | No positive-density arithmetic closure claimed |

The accompanying script `ENDGAME_SQUAD10_PD_check.py` checks the finite Fourier
formula, inversion, row Gram matrix, resonant coefficient, exact family Parseval,
and the support count.  It is corroborative only; the probabilistic construction
above is the proof of the soft wall.
