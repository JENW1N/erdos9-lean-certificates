# ENDGAME GPT-5R — the omitted-prime kernel survives inside the 0.18167 HC band

Date: 2026-07-21. Route C continuation. The binding field and lift are

\[
 f=f_{m,W}:=(\nu-\beta_W)\mathbf 1_{K_m},\qquad N=2^m,
 \qquad Q=m^2+1.
\]

Every assertion below is marked **PROVED**, **CITED-INTERNAL**, or **SCOPE**.
This manuscript independently reconstructs and quantitatively strengthens the
qualitative current-tree note ENDGAME_GPT5B_BAND_MODE.md at the sharper audited
endpoint \(18167/100000\).

## 0. Verdict

Put

\[
 \alpha_0={18167\over100000},\qquad
 \mathcal B_m=\left\{{m^{3/2}\over\log m}<|H_Q|
                         \le \alpha_0m^2\right\}.             \tag{R0}
\]

Fix an odd squarefree \(W\), an odd prime \(r\nmid W\), and
\(h=\operatorname {ord}_r(2)\). Define the explicit rational constants

\[
 \Lambda_r={1\over8h^{\,2(r-1)}},\qquad
 d_r=\min\left\{{\Lambda_r\over4},{5667\over400000}\right\},
 \qquad \varepsilon_r={d_r\over4}.                         \tag{R1}
\]

**PROVED (kernel localization).** For every \(a\not\equiv0\pmod r\), let

\[
 \mathcal K_{a/r}(\theta,t)
 =\prod_{j=1}^m\{1+e(2^j(a/r-\theta)-Q^jt)\},
 \qquad d\kappa_{a,m}=N^{-1}|\mathcal K_{a/r}|^2d\theta dt.
\]

If \(k_m=\lfloor\varepsilon_r^2m/16\rfloor\), then, for all sufficiently
large \(m\), uniformly in \(a=1,\ldots,r-1\),

\[
 \kappa_{a,m}(\mathcal B_m^c)\le 4^{\,1-k_m}.              \tag{R2}
\]

Thus the squared omitted-prime reproducing kernel is exponentially
concentrated in the *remaining* HC band, not in the already removed upper
slice.

**PROVED (localized fixed-\(p\) obstruction).** For every fixed \(p>1\), put
\(q=2p\), \(s=q/(q-1)\), and

\[
 A_s=\int_{\mathbb T}|1+e(u)|^sdu.
\]

Then \(A_s^{1/s}<\sqrt2\), and

\[
 \iint_{\mathcal B_m}|\widetilde P_f|^{2p}
 \ge {N^{2p}\over(2\sqrt{r(r-1)})^{2p}}
       A_s^{-2pm/s}\exp(-o_p(m)).                         \tag{R3}
\]

In particular,

\[
 {\iint_{\mathcal B_m}|\widetilde P_f|^{2p}\over N^p}
 \ge {1\over(2\sqrt{r(r-1)})^{2p}}
 \left({\sqrt2\over A_s^{1/s}}\right)^{2pm}
 \exp(-o_p(m)),                                          \tag{R4}
\]

so every polynomial band-localized prime-only moment bound is false.

**PROVED (joint critical-mass obstruction).** For every sufficiently large
\(m\),

\[
 {1\over N}\iint_{\mathcal B_m}
       |\widetilde P_f|^2|H_Q|^2
 \ge {\Lambda_r^2\over16r(r-1)}m^4.                     \tag{R5}
\]

Hence the raw residual band is not \(o_W(m^4)\) for any fixed \(W\).

**SCOPE.** Equations (R2)--(R5) do not refute Lemma R. The omitted prime
\(r\), and hence the very small constant in (R5), may move with \(W_\ell\).
The audited route removes these fixed-denominator biases only after the outer
\(W_\ell\) / singular-series-tail bookkeeping. The result instead proves that
a viable Route-C estimate must subtract the omitted-modulus modes, retain their
main term, or be formulated directly in the outer iterated-limit currency.

## 1. Exact Gauss-period floor

For \(1\le a<r\), write

\[
 \zeta=e(1/r),\qquad
 \eta_{r,a}=\sum_{j=1}^{h}\zeta^{a2^j},\qquad
 \mu_{r,a}={\eta_{r,a}\over h}.                          \tag{R6}
\]

The exponents in (R6) are read modulo \(r\).

### Lemma 1.1 (**PROVED**)

For every \(a\ne0\pmod r\),

\[
 \eta_{r,a}\ne0,\qquad
 |\eta_{r,a}|\ge h^{-(r-2)},\qquad
 {|\mu_{r,a}|^2\over8}\ge\Lambda_r.                     \tag{R7}
\]

**Proof (PROVED).** Let
\(\mathcal O_a=a\langle2\rangle\subset(\mathbb Z/r\mathbb Z)^\times\) and
\(P_a(X)=\sum_{u\in\mathcal O_a}X^u\in\mathbb Z[X]\). If
\(P_a(\zeta)=0\), the prime cyclotomic polynomial
\(\Phi_r(X)=1+X+\cdots+X^{r-1}\) divides \(P_a\). Since
\(\deg P_a\le r-1\), this forces \(P_a=c\Phi_r\). Its constant coefficient
is zero, whereas \(\mathcal O_a\ne\varnothing\), a contradiction. Thus
\(P_a(\zeta)=\eta_{r,a}\ne0\).

The algebraic integer \(\eta_{r,a}\) has nonzero integral norm from
\(\mathbb Q(\zeta)\) to \(\mathbb Q\), so its norm has absolute value at
least one. Each of its other \(r-2\) conjugates is a sum of \(h\) unit
complex numbers and has modulus at most \(h\). Therefore

\[
 1\le |N_{\mathbb Q(\zeta)/\mathbb Q}(\eta_{r,a})|
 \le |\eta_{r,a}|h^{r-2},
\]

which proves the second inequality. Division by \(h\), squaring, and division
by eight prove the last one. \(\square\)

**PROVED.** The triangle inequality also gives

\[
 0<\Lambda_r\le {|\mu_{r,a}|^2\over8}\le{1\over8}
 <\alpha_0,\qquad
 \alpha_0-{1\over8}={5667\over100000}.                  \tag{R8}
\]

The final equality is exact rational arithmetic.

## 2. The exact low-degree law of the squared kernel

Put

\[
 w_j=e(2^j\theta+Q^jt),\qquad v_j=e(a2^j/r),
 \qquad S=\sum_{j=1}^mw_j,\qquad V=\sum_{j=1}^mv_j.       \tag{R9}
\]

Pointwise,

\[
 N^{-1}|\mathcal K_{a/r}|^2
 =\prod_{j=1}^m\left(1+{v_j\overline w_j\over2}
                         +{\overline v_jw_j\over2}\right). \tag{R10}
\]

**PROVED.** Taking the constant Laurent polynomial in the argument below
shows \(\iint N^{-1}|\mathcal K_{a/r}|^2=1\), so \(d\kappa_{a,m}\) is
indeed a probability measure.

### Lemma 2.1 (**PROVED: exact truncated independence**)

If a Laurent polynomial in \(w_1,\ldots,w_m\) has coordinate exponents of
modulus at most \(k\le Q-3\), then its expectation under
\(d\kappa_{a,m}\) equals its expectation for independent circle variables
\(Z_j\) with laws

\[
 d\mathbb P_j(z)={1\over2}|1+v_j\overline z|^2\,dz.       \tag{R11}
\]

In particular, \(\mathbb EZ_j=v_j/2\).

**Proof (PROVED).** Expand (R10). After multiplication by a Laurent
monomial, \(t\)-orthogonality requires

\[
 \sum_{j=1}^md_jQ^j=0,\qquad |d_j|\le k+1\le Q-2.        \tag{R12}
\]

If \(J\) is the largest index with \(d_J\ne0\), then

\[
 |d_J|Q^J\ge Q^J>
 (Q-2)\sum_{j<J}Q^j\ge\left|\sum_{j<J}d_jQ^j\right|,
\]

a contradiction. Hence every \(d_j=0\); the \(2^j\theta\)-frequency then
also vanishes. The surviving coefficient factors coordinatewise and is
exactly (R11). Direct one-circle integration gives \(\mathbb EZ_j=v_j/2\).
\(\square\)

### Lemma 2.2 (**PROVED: explicit exponential concentration**)

For \(0<\varepsilon\le1\), let
\(k=\lfloor\varepsilon^2m/16\rfloor\). If \(1\le k\le Q-3\), then

\[
 \kappa_{a,m}\left\{|S-V/2|>\varepsilon m\right\}
 \le4\left({4k\over\varepsilon^2m}\right)^k
 \le4^{\,1-k}.                                           \tag{R13}
\]

**Proof (PROVED).** Lemma 2.1 makes the \(2k\)-th moment of
\(S-V/2\) equal to that of a sum of independent centered variables
\(Z_j-v_j/2\). Each real and imaginary part has range length at most two.
Hoeffding's lemma and a union bound give

\[
 \mathbb P\{|S-V/2|>u\}\le4e^{-u^2/(4m)}.
\]

Tail integration gives the explicit moment estimate

\[
 \mathbb E|S-V/2|^{2k}
 \le 8k\int_0^\infty u^{2k-1}e^{-u^2/(4m)}du
 =4(4m)^kk!\le4(4mk)^k.                                 \tag{R14}
\]

Markov at \(u=\varepsilon m\) proves the first inequality in (R13). The
choice of \(k\) gives \(4k/(\varepsilon^2m)\le1/4\), proving the second.
\(\square\)

## 3. The concentration center lies strictly inside the residual band

The exact pair identity is

\[
 H_Q={1\over2}\left(S^2-\sum_{j=1}^mw_j^2\right).        \tag{R15}
\]

The sequence \(v_j\) has period \(h\). Uniformly in \(a\),

\[
 \left|{V\over m}-\mu_{r,a}\right|\le{2h\over m},\qquad
 \left|{|V|^2\over8m^2}-{|\mu_{r,a}|^2\over8}\right|
 \le {h\over2m}.                                        \tag{R16}
\]

**PROVED.** If \(m=kh+b\), then
\(V=k\eta_{r,a}+\sum_{j=1}^bv_j\), while
\(m\mu_{r,a}=k\eta_{r,a}+b\mu_{r,a}\). Both terms in the difference have
modulus at most \(h\), proving the first bound. The second follows from
\(\big||z|^2-|z'|^2\big|\le|z-z'|(|z|+|z'|)\) and
\(|V/m|,|\mu_{r,a}|\le1\).

On \(|S-V/2|\le\varepsilon m\), (R15) gives

\[
 \left|H_Q-{V^2\over8}\right|
 \le\left({\varepsilon\over2}+{\varepsilon^2\over2}\right)m^2
       +{m\over2}.                                      \tag{R17}
\]

**PROVED.** Write \(S=V/2+X\), expand \(S^2\), use
\(|V|\le m\), \(|X|\le\varepsilon m\), and
\(\left|\sum w_j^2\right|\le m\).

Take \(\varepsilon=\varepsilon_r\) from (R1). Equations (R16)--(R17) imply,
uniformly in \(a\), that for all sufficiently large \(m\),

\[
 |S-V/2|\le\varepsilon_rm
 \quad\Longrightarrow\quad
 {\Lambda_r\over2}m^2<|H_Q|<\alpha_0m^2.                \tag{R18}
\]

**PROVED.** The limiting center belongs to
\([\Lambda_r,1/8]\) by (R8). The total error in (R16)--(R17), divided by
\(m^2\), is eventually less than \(d_r\). By (R1), subtracting \(d_r\)
leaves at least \(3\Lambda_r/4>\Lambda_r/2\), while adding \(d_r\) gives
at most \(1/8+(\alpha_0-1/8)/4<\alpha_0\). Finally
\(m^{3/2}/\log m<(\Lambda_r/2)m^2\) eventually. Thus the event in (R18) is
contained in \(\mathcal B_m\). Lemma 2.2 now proves (R2).

## 4. The prime mode must be reproduced from this band

**CITED-INTERNAL.** ENDGAME_GPT5_ROUTE_C.md, Lemma 4.1, proves from the
fixed-modulus PNT, the model count, and the audited collar tail that for some
\(a_m\in\{1,\ldots,r-1\}\),

\[
 |\widetilde P_f(a_m/r,0)|
 \ge(1+o(1)){N\over\sqrt{r(r-1)}}.                       \tag{R19}
\]

The same audited normalization gives

\[
 \|\widetilde P_f\|_2^2=\sum_x|f(x)|^2\ll_WNm.          \tag{R20}
\]

**PROVED.** The Boolean reproducing identity is exact:

\[
 \widetilde P_f(a_m/r,0)
 =\iint\widetilde P_f(\theta,t)
           \mathcal K_{a_m/r}(\theta,t)d\theta dt.       \tag{R21}
\]

Indeed, expanding the kernel and using the injectivity of the base-\(Q\)
Boolean frequencies leaves exactly the coefficient evaluation at
\((a_m/r,0)\).

Let

\[
 \mathcal G_m=\{|S-V/2|\le\varepsilon_rm\},
\]

with \(a=a_m\). By (R13), (R20), and Cauchy--Schwarz,

\[
 \left|\iint_{\mathcal G_m^c}\widetilde P_f
                  \mathcal K_{a_m/r}\right|
 \le N\,O_W\!\left(\sqrt{m\,4^{1-k_m}}\right)=o_W(N).  \tag{R22}
\]

Combining (R19)--(R22), for every sufficiently large \(m\),

\[
 \left|\iint_{\mathcal G_m}\widetilde P_f
                  \mathcal K_{a_m/r}\right|
 \ge {N\over2\sqrt{r(r-1)}}.                            \tag{R23}
\]

Since \(\mathcal G_m\subset\mathcal B_m\), the omitted-prime point value is
therefore reproduced almost entirely from the residual band.

## 5. Consequences

### 5.1 Localized moments

**CITED-INTERNAL / PROVED-AS-RECONSTRUCTED.** The shifted-grid transfer
argument of ENDGAME_GPT5_ROUTE_C.md, Lemma 4.2, gives, uniformly in
\(\alpha\),

\[
 \|\mathcal K_\alpha\|_s
 \le A_s^{m/s}\exp(o_s(m)),\qquad A_s^{1/s}<\sqrt2.      \tag{R24}
\]

The first statement follows by applying the base-\(Q\) transfer operator to
the bounded-variation function \(|1+e(u)|^s\); its per-step error is
\(O_s(Q^{-1})\), hence \(\exp(O_s(m/Q))=\exp(o_s(m))\).
The strict inequality is strict Lyapunov monotonicity for the nonconstant
function \(|1+e(u)|\) on the probability circle.

**PROVED.** Hölder in (R23), followed by (R24), gives (R3), and division by
\(N^p=2^{pm}\) gives (R4).

### 5.2 Joint HC mass

**PROVED.** On \(\mathcal G_m\), equation (R18) gives
\(|H_Q|\ge(\Lambda_r/2)m^2\). Weighted Cauchy--Schwarz in (R23) gives

\[
\begin{aligned}
 {N^2\over4r(r-1)}
 &\le
 \left(\iint_{\mathcal G_m}|\widetilde P_f|^2|H_Q|^2\right)
 \left(\iint_{\mathcal G_m}{|\mathcal K_{a_m/r}|^2\over|H_Q|^2}\right)\\
 &\le
 \left(\iint_{\mathcal B_m}|\widetilde P_f|^2|H_Q|^2\right)
 {4N\over\Lambda_r^2m^4}.
\end{aligned}                                             \tag{R25}
\]

Rearranging proves (R5).

### 5.3 Fixed-\(\ell\) / outer-limit ledger

**PROVED.** For every fixed \(\ell\), one may choose a fixed
\(r_\ell\nmid W_\ell\) before taking \(m\to\infty\). Equation (R5) then
forces the necessary condition

\[
 {1\over c_\ell^2}\liminf_{m\to\infty}
 {1\over Nm^4}\iint_{\mathcal B_m}|\widetilde P_f|^2|H_Q|^2
 \ge {\Lambda_{r_\ell}^2
          \over16r_\ell(r_\ell-1)c_\ell^2}.             \tag{R26}
\]

**SCOPE.** The right side may tend to zero as \(\ell\to\infty\); no
uniform-in-\(W\) lower bound is claimed. Thus (R26) is a quantitative
necessity for the outer completion, not a refutation of the audited A7
equivalence or of Lemma R.

**PROVED (explicit outer necessity).** Define

\[
 \Omega(W)=
 \sup_{\substack{r\ {\rm odd\ prime}\\r\nmid W}}
 {1\over
  1024\,r(r-1)\operatorname {ord}_r(2)^{\,4(r-1)}}.       \tag{R27}
\]

Since (R5) holds for every fixed omitted prime,

\[
 \liminf_{m\to\infty}{1\over Nm^4}
 \iint_{\mathcal B_m}|\widetilde P_f|^2|H_Q|^2
 \ge\Omega(W).                                           \tag{R27a}
\]

Therefore any outer sequence that makes the normalized HC mass tend to zero
must satisfy

\[
 {\Omega(W_\ell)\over c_\ell^2}\longrightarrow0.         \tag{R28}
\]

This is necessary, not claimed sufficient. It is compatible with the
singular-series-tail condition because \(\Omega(W)\) is allowed to collapse
as \(W\) absorbs more fixed primes.

## 6. Fail-closed grade

- **PROVED:** the explicit Gauss-period floor (R7).
- **PROVED:** exact \(O(m)\)-degree product-law transfer and exponential
  kernel concentration (R13).
- **PROVED:** concentration inside the current
  \(m^{3/2}/\log m<|H_Q|\le0.18167m^2\) band (R2).
- **PROVED:** the omitted-prime exponential \(L^{2p}\) defect survives after
  restriction to that band (R3)--(R4).
- **PROVED:** the raw fixed-\(W\) joint T3 mass has the critical lower bound
  (R5), so a fixed-\(W\) \(o(m^4)\) target is false; (R28) is an explicit
  necessary outer-completion condition.
- **SCOPE:** the constants decay with the omitted prime; the outer
  \(W_\ell,c_\ell\) route and Lemma R remain open.
- **T1--T5 closed:** \(0/5\). **Literal label/Haar density closed:** \(0\%\).
