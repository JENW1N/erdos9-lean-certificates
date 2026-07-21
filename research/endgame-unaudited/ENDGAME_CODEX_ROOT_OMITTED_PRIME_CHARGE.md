# ENDGAME CODEX-ROOT — charging one omitted-prime band mode to the QF order tail

**Date:** 2026-07-21  
**Route:** C / outer-\(W\) interface  
**Method:** exact finite Fourier expansion and carry-free kernel orthogonality; no computation

Every statement below is marked **PROVED**, **CITED-AUDITED**, or **GAP**.

## 0. Result

Fix an odd squarefree \(W\), and let \(r\nmid W\) be an odd prime. Write

\[
 \beta_W(n)={W\over\varphi(W)}1_{(n,W)=1},\qquad
 d_r=\operatorname {ord}_r(2),
\]

and define the one-prime model increment

\[
 \delta_{W,r}(x)
 :=\beta_{Wr}(\iota_d(x))-\beta_W(\iota_d(x)).             \tag{0.1}
\]

Let \(N=2^m\), \(Q=m^2+1\), and use the audited growing-base transforms

\[
 P_u(\theta,t)=\sum_{x\in\{0,1\}^m}
 u(x)e(J_2(x)\theta+J_Q(x)t),
\]

\[
 H(\theta,t)=\sum_{1\le i<j\le m}
 e((2^i+2^j)\theta+(Q^i+Q^j)t).
\]

### Theorem OPC — one-prime charge (**PROVED**)

For the mandatory central collar,

\[
 \boxed{
 \limsup_{m\to\infty}{1\over m^4N}
 \iint |P_{\delta_{W,r}1_{K_m}}|^2|H|^2
 \le {1\over64}{W\over\varphi(W)}
 {r\over (r-1)^2d_r}.}                                  \tag{0.2}
\]

The same bound holds with the integral restricted to any measurable band.
In particular,

\[
 {1\over64}{W\over\varphi(W)}{r\over(r-1)^2d_r}
 \ll_W{1\over r\operatorname {ord}_r(2)},                \tag{0.3}
\]

which is exactly the single-prime order-tail scale occurring in the audited
QF sufficient condition.

Since

\[
 (\nu-\beta_W)1_{K_m}
 =(\nu-\beta_{Wr})1_{K_m}+\delta_{W,r}1_{K_m},             \tag{0.4}
\]

Theorem OPC proves that absorbing one omitted prime into \(W\) removes its
entire periodic joint mode at the correct QF price.

**HONEST SCOPE.** Theorem OPC is a one-prime charging lemma. Applying the
triangle inequality prime by prime would sum square roots of (0.3), which is
not the audited QF tail and need not converge. A simultaneous multi-prime
orthogonality theorem, or a direct comparison with the masked major-arc
decomposition, is still **GAP**. No full T1--T5 form is closed here.

## 1. A general finite-mode energy formula

For a rational \(\alpha\) of odd denominator, put

\[
 \mu(\alpha)=\lim_{M\to\infty}{1\over M}
 \sum_{j=1}^M e(2^j\alpha).                               \tag{1.1}
\]

The limit exists because the summand is periodic.

### Proposition 1.1 — asymptotic modal orthogonality (**PROVED**)

Let \(\mathcal A\) be a fixed finite set of distinct, nonintegral rationals
of odd denominator, and let

\[
 u(x)=\sum_{\alpha\in\mathcal A}c_\alpha e(\alpha J_2(x)).                 \tag{1.2}
\]

Then

\[
 \boxed{
 {1\over m^4N}\iint|P_u|^2|H|^2
 \longrightarrow {1\over64}
 \sum_{\alpha\in\mathcal A}|c_\alpha|^2|\mu(\alpha)|^4.}                \tag{1.3}
\]

#### Diagonal proof

For \(\alpha\in\mathbb T\), define

\[
 K_\alpha(\theta,t)=
 \prod_{j=1}^m
 \left(1+e(2^j(\alpha-\theta)-Q^jt)\right).               \tag{1.4}
\]

Up to conjugation and a harmless sign change of \(\alpha\), this is the
transform of \(e(\alpha J_2(x))\). Put

\[
 Z_j=e(-2^j(\alpha-\theta)+Q^jt).
\]

Under the probability law

\[
 d\nu(z)={|1+e(z)|^2\over2}\,dz,                          \tag{1.5}
\]

one has \(\mathbb E_\nu e(-z)=1/2\). Carry-free base-\(Q\) orthogonality
gives, for every Laurent polynomial having coordinate degree at most one,

\[
 {1\over N}\iint|K_\alpha|^2R(Z_1,\ldots,Z_m)
 =\mathbb E_{\nu^{\otimes m}}R.                           \tag{1.6}
\]

Indeed, after multiplication by \(|K_\alpha|^2\), every base-\(Q\)
coefficient has absolute value at most two. If the largest nonzero
coefficient is at position \(k\), then

\[
 Q^k\le2\sum_{j<k}Q^j< Q^k
\]

for \(Q>3\), a contradiction. Thus the \(t\)-integral forces every
coordinate coefficient to vanish, and the \(\theta\)-frequency then vanishes
automatically.

Write \(a_j=e(2^j\alpha)\), \(W_j=a_jZ_j\), and

\[
 \mathcal H(W)=\sum_{i<j}W_iW_j.
\]

Under (1.6), the two-torus function \(H\) has the same first and second
moments as \(\mathcal H(W)\). Its mean is

\[
 M_{\alpha,m}={1\over4}\sum_{i<j}a_ia_j
 ={1\over8}\mu(\alpha)^2m^2+O_\alpha(m).                 \tag{1.7}
\]

To bound the variance, write

\[
 W_j={a_j\over2}+X_j,qquad \mathbb EX_j=0,qquad |X_j|\le{3\over2}.
\]

Then

\[
 \mathcal H-M_{\alpha,m}
 =\sum_j\left(\sum_{i\ne j}{a_i\over2}\right)X_j
  +\sum_{i<j}X_iX_j.                                      \tag{1.8}
\]

Independence and centering give

\[
 \mathbb E|\mathcal H-M_{\alpha,m}|^2=O(m^3):             \tag{1.9}
\]

the linear part contributes at most a constant times
\(\sum_j|\sum_{i\ne j}a_i/2|^2=O(m^3)\), the degenerate quadratic part is
\(O(m^2)\), and their cross term is \(O(m^{5/2})\).
Consequently

\[
 {1\over N}\iint|K_\alpha|^2|H|^2
 ={m^4\over64}|\mu(\alpha)|^4+O_\alpha(m^3).             \tag{1.10}
\]

#### Off-diagonal proof

Take distinct \(\alpha,\beta\in\mathcal A\). Expand \(|H|^2\) into its
\(O(m^4)\) monomials. A monomial touches at most four digit positions.
The same base-\(Q\) argument forces coordinatewise cancellation. At every
untouched position \(j\), the resulting local factor is

\[
 1+e(2^j(\alpha-\beta)).                                  \tag{1.11}
\]

The nonzero rational \(\alpha-\beta\) has odd denominator. Hence its finite
doubling orbit never contains zero, and

\[
 \rho_{\alpha,\beta}:=
 \max_j|1+e(2^j(\alpha-\beta))|<2.                        \tag{1.12}
\]

The local factors at the at most four touched positions are absolutely
bounded. Therefore

\[
 {1\over N}\left|\iint K_\alpha\overline{K_\beta}|H|^2\right|
 \ll_{\alpha,\beta}m^4
 \left({\rho_{\alpha,\beta}\over2}\right)^{m-4}
 =o_{\alpha,\beta}(m^4).                                 \tag{1.13}
\]

Expanding (1.2), inserting (1.10) and (1.13), and using that
\(\mathcal A\) is fixed proves (1.3). \(\square\)

## 2. Exact Fourier expansion of the model increment

Define the \(r\)-local mean-zero factor

\[
 h_r(n)=
 \begin{cases}
 -1,&r\mid n,\\
 1/(r-1),&r\nmid n.
 \end{cases}                                               \tag{2.1}
\]

The finite Fourier identity

\[
 h_r(n)=-{1\over r-1}\sum_{a=1}^{r-1}e(an/r)              \tag{2.2}
\]

is **PROVED** by summing the geometric progression. Directly from the
definitions of the two local models,

\[
 \delta_{W,r}(n)=\beta_W(n)h_r(n).                         \tag{2.3}
\]

Use normalized Fourier coefficients

\[
 \widehat\beta_W(b)={1\over W}\sum_{n\bmod W}
 \beta_W(n)e(-bn/W),qquad 0\le b<W.                       \tag{2.4}
\]

Then

\[
 \beta_W(n)=\sum_{b\bmod W}\widehat\beta_W(b)e(bn/W),
\qquad
 \sum_{b\bmod W}|\widehat\beta_W(b)|^2={W\over\varphi(W)}.               \tag{2.5}
\]

The second identity is finite Parseval, since \(\beta_W\) takes the value
\(W/\varphi(W)\) on exactly \(\varphi(W)\) residue classes.

Combining (2.2)--(2.5), and absorbing the fixed constant term in
\(\iota_d(x)=n_0+J_2(x)\) into unit phases, writes \(\delta_{W,r}(x)\) in
the form (1.2), with the distinct nonintegral frequencies

\[
 \alpha_{b,a}={b\over W}+{a\over r}\pmod1,qquad
 b\bmod W,quad1\le a<r,                                  \tag{2.6}
\]

and coefficient magnitudes

\[
 |c_{b,a}|={|\widehat\beta_W(b)|\over r-1}.                \tag{2.7}
\]

The frequencies in (2.6) are distinct because \((W,r)=1\), and none is
integral because \(a\ne0\pmod r\).

## 3. The fourth Gauss-period budget

Fix \(b\pmod W\). Put

\[
 d_W=\operatorname {ord}_W(2),\qquad
 D=\operatorname {lcm}(d_W,d_r).
\]

For \(\alpha_{b,a}\),

\[
 \mu_{b,a}:=\mu(\alpha_{b,a})
 ={1\over D}\sum_{j=1}^D
 e(2^jb/W)e(2^ja/r).                                      \tag{3.1}
\]

Let \(\mathcal H_r=\langle2\rangle\subset\mathbb F_r^*\). For
\(h\in\mathcal H_r\), set

\[
 w_h=\sum_{\substack{1\le j\le D\\2^j\equiv h\ (r)}}e(2^jb/W).
\]

Every \(h\) occurs \(D/d_r\) times, so

\[
 |w_h|\le D/d_r,qquad
 D\mu_{b,a}=\sum_{h\in\mathcal H_r}w_he(ah/r).            \tag{3.2}
\]

Finite Fourier Parseval at order four gives

\[
 \sum_{a=0}^{r-1}\left|\sum_{h\in\mathcal H_r}w_he(ah/r)\right|^4
 =r\!\sum_{h_1+h_2=h_3+h_4}
 w_{h_1}w_{h_2}\overline{w_{h_3}w_{h_4}}.                 \tag{3.3}
\]

There are at most \(d_r^3\) additive quadruples, because three entries
determine the fourth. Taking absolute values in (3.3), using (3.2), and
dividing by \(D^4\) proves

\[
 \boxed{
 \sum_{a=1}^{r-1}|\mu_{b,a}|^4\le {r\over d_r}.}          \tag{3.4}
\]

## 4. Proof of Theorem OPC

Apply Proposition 1.1 to (2.6). Equations (2.7), (3.4), and finite Parseval
(2.5) give

\[
\begin{aligned}
 \lim_{m\to\infty}{1\over m^4N}
 \iint|P_{\delta_{W,r}}|^2|H|^2
 &= {1\over64(r-1)^2}
 \sum_{b\bmod W}|\widehat\beta_W(b)|^2
 \sum_{a=1}^{r-1}|\mu_{b,a}|^4\\
 &\le {1\over64}{W\over\varphi(W)}
 {r\over(r-1)^2d_r}.                                     \tag{4.1}
\end{aligned}
\]

It remains to impose the mandatory collar. The field \(\delta_{W,r}\) is
bounded by a constant depending only on \(W,r\), while the binomial central
collar satisfies \(|K_m^c|=o(N)\). Hence

\[
 \sum_x|\delta_{W,r}(x)1_{K_m^c}(x)|^2=o_{W,r}(N).         \tag{4.2}
\]

By Parseval and \(|H|\le\binom m2\), the joint energy of the removed field is
\(o_{W,r}(Nm^4)\). The triangle inequality in the weighted two-torus
\(L^2\) norm therefore shows that (4.1) is unchanged as an upper bound after
multiplication by \(1_{K_m}\). Restricting to a band only decreases the
nonnegative integral. This proves (0.2).

Finally, for \(r\ge3\),

\[
 {r\over(r-1)^2}\le {9\over4r},                           \tag{4.3}
\]

which proves (0.3). \(\square\)

## 5. Exact outer-interface corollary

For any measurable band \(\mathcal B\subset\mathbb T^2\), define

\[
 \mathcal J_{\mathcal B}(u)
 ={1\over N}\iint_{\mathcal B}|P_u|^2|H|^2.
\]

The reverse triangle inequality in \(L^2(\mathcal B,|H|^2d\theta dt/N)\),
(0.4), and Theorem OPC give the **PROVED** comparison

\[
 \limsup_{m\to\infty}{1\over m^2}
 \left|\mathcal J_{\mathcal B}(g_W1_{K_m})^{1/2}
      -\mathcal J_{\mathcal B}(g_{Wr}1_{K_m})^{1/2}\right|
 \le {1\over8}
 \left({W\over\varphi(W)}{r\over(r-1)^2d_r}\right)^{1/2}.                \tag{5.1}
\]

This is the precise one-prime continuity estimate supplied by the present
argument. Obtaining a simultaneous estimate with the **sum** of
\(1/(r d_r)\), rather than the sum of its square roots, is the remaining
multi-prime orthogonality problem.

## 6. Fail-closed ledger

| Statement | Grade | Consequence |
|---|---|---|
| Finite-mode energy formula (1.3) | **PROVED** | Rational modes diagonalize asymptotically in the carry-free joint energy |
| Model-increment expansion (2.2)--(2.7) | **PROVED** | Adding \(r\) to \(W\) removes exactly its nonprincipal residue modes |
| Fourth Gauss-period budget (3.4) | **PROVED** | Total modal cost gains \(1/\operatorname {ord}_r(2)\) |
| One-prime charge (0.2) | **PROVED** | Cost is \(O_W(m^4/(r\operatorname {ord}_r(2)))\) |
| Collar stability | **PROVED** | Result applies to the mandatory V-1 field |
| Simultaneous multi-prime charge | **GAP** | Needed to consume the full QF tail without a square-root loss |
| Full T1--T5 closure | **0/5** | Lemma R remains open |

