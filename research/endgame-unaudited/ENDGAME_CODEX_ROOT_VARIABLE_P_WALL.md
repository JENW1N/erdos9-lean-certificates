# ENDGAME CODEX-ROOT — no variable-exponent escape from the global Route-C moment wall

**Date:** 2026-07-21  
**Route:** C / intermediate growing-base band  
**Scope:** method-class obstruction; no computational input

Every assertion below is marked **PROVED**, **CITED-AUDITED**, or **GAP**.
The field is always the mandatory V-1 field

\[
 f=(\nu-\beta_W)1_{K_m},\qquad N=2^m,\qquad Q=m^2+1,
\]

and \(\widetilde P_f\) is the audited two-torus growing-base transform.

## 0. Result

For \(p>1\), put

\[
 \Delta_{p,m}:=
 \log\!\left(N^{-p}\iint_{\mathbb T^2}|\widetilde P_f|^{2p}\right),
 \qquad
 \kappa_m=(2+o(1)){\sqrt m\over\log m}.
\]

The exact global Hölder criterion banked in
`ENDGAME_GPT4_JOINT_MOMENTS.md`, Theorem C1, can close the intermediate band
only if

\[
 \Delta_{p_m,m}-(p_m-1)\kappa_m\longrightarrow-\infty.       \tag{0.1}
\]

**THEOREM VPE (PROVED).** For every sequence \(p_m>1\), with no boundedness
assumption on \(p_m\),

\[
 \boxed{\quad
 \Delta_{p_m,m}-(p_m-1)\kappa_m\longrightarrow+\infty.
 \quad}                                                     \tag{0.2}
\]

Thus the fixed-\(p\) obstruction in `ENDGAME_GPT5_ROUTE_C.md`, section 4,
cannot be evaded by taking \(p=p_m\downarrow1\), nor by allowing \(p_m\) to
grow. Any surviving Route-C proof must localize or couple the prime transform
to the \(H_Q\)-band **before** applying global Hölder. A global moment, at any
variable exponent, is unavailable.

**HONEST SCOPE.** Equation (0.2) does not refute a band-restricted moment and
does not prove any nonnegative part of T3. Literal T1--T5 closure here is
\(0/5\); Lemma R remains **GAP**.

## 1. Audited inputs

The following facts are **CITED-AUDITED**.

1. The growing-base band has measure at most \(e^{-\kappa_m}\), and global
   Hölder gives the exact sufficient condition (0.1). This is Theorem C1 of
   `ENDGAME_GPT4_JOINT_MOMENTS.md`.

2. Fix an odd prime \(r_0\nmid W\). For all sufficiently large \(m\), some
   \(a_m\not\equiv0\pmod {r_0}\) satisfies

   \[
   |\widetilde P_f(a_m/r_0,0)|\ge c_WN                 \tag{1.1}
   \]

   with a fixed \(c_W>0\). This is Lemma 4.1 of
   `ENDGAME_GPT5_ROUTE_C.md`; one may take any constant smaller than
   \(1/\sqrt{r_0(r_0-1)}\) for all sufficiently large \(m\).

3. The collared prime field has diagonal mass

   \[
   \iint|\widetilde P_f|^2=\sum_x|f(x)|^2\ge c'_WNm       \tag{1.2}
   \]

   for some fixed \(c'_W>0\) and all sufficiently large \(m\). This is the
   V-1 diagonal statement consumed in `ENDGAME_GPT9_WALSH_HAAR.md`, section
   5, from the audited U5-K1 collar removal and PNT partial summation.

Only these three arithmetic inputs are used.

## 2. A uniform reproducing-kernel estimate

For \(R=2p>2\), let

\[
 s={R\over R-1}\in(1,2),\qquad
 X(u)=|1+e(u)|=2|\cos\pi u|,
\]

\[
 A_s=\int_{\mathbb T}X(u)^s\,du,qquad
 D(s)={1\over2}\log2-{1\over s}\log A_s.                \tag{2.1}
\]

### Lemma 2.1 — uniform kernel bound (**PROVED**)

For the Boolean reproducing kernel

\[
 \mathcal K_\alpha(\theta,t)
 =\prod_{j=1}^m
 \left(1+e(2^j(\alpha-\theta)-Q^jt)\right),
\]

uniformly for \(1<s<2\) and \(\alpha\in\mathbb T\),

\[
 \|\mathcal K_\alpha\|_s
 \le A_s^{m/s}\exp\!\left({8m\over sQ}\right).          \tag{2.2}
\]

**Proof.** Put \(\phi_s=X^s\). On one period, \(\phi_s\) decreases from
\(2^s\) to zero and increases back to \(2^s\). Hence

\[
 \operatorname {Var}(\phi_s)=2^{s+1}\le8.               \tag{2.3}
\]

The equal-grid estimate for a function of bounded variation therefore gives,
for every translate \(c\),

\[
 \left\|{1\over Q}\sum_{k=0}^{Q-1}
 \phi_s\!\left({\,\cdot+k\over Q}+c\right)\right\|_\infty
 \le A_s+{8\over Q}.                                    \tag{2.4}
\]

Iterating the transfer operator of \(t\mapsto Qt\) exactly as in Lemma 4.2
of `ENDGAME_GPT5_ROUTE_C.md` gives

\[
 \int_{\mathbb T}\prod_{j=1}^m\phi_s(Q^jt+c_j)\,dt
 \le(A_s+8/Q)^m.                                         \tag{2.5}
\]

Since \(A_s\ge1\) for \(1\le s\le2\),
\((A_s+8/Q)^m\le A_s^m e^{8m/Q}\). Apply (2.5) at fixed \(\theta\),
then integrate in \(\theta\) and take the \(s\)-th root. This is (2.2).
\(\square\)

### Lemma 2.2 — linear entropy gap (**PROVED**)

There is an absolute constant \(c_0>0\) such that

\[
 D(s)\ge c_0(2-s)\qquad(1\le s<2).                       \tag{2.6}
\]

**Proof.** Strict Lyapunov monotonicity applied to the nonconstant function
\(X\) gives

\[
 A_s^{1/s}<A_2^{1/2}=\sqrt2\qquad(s<2),                  \tag{2.7}
\]

so \(D(s)>0\) on \([1,2)\). It remains only to check that the zero at \(2\)
is simple. The beta-integral identity

\[
 A_s={2^s\over\sqrt\pi}
 {\Gamma((s+1)/2)\over\Gamma((s+2)/2)}                  \tag{2.8}
\]

follows by symmetry and the substitution \(v=\sin^2 x\). Differentiating
(2.8), and using

\[
 \psi(3/2)=\psi(1/2)+2,qquad
 \psi(2)=\psi(1)+1,qquad
 \psi(1/2)=\psi(1)-2\log2,
\]

gives

\[
 {A'_2\over A_2}={1\over2}.                              \tag{2.9}
\]

Consequently

\[
 \left.{d\over ds}\log A_s^{1/s}\right|_{s=2}
 ={1-\log2\over4}>0.                                    \tag{2.10}
\]

Thus

\[
 \lim_{s\uparrow2}{D(s)\over2-s}={1-\log2\over4}>0.    \tag{2.11}
\]

The quotient in (2.11) extends continuously and positively to the compact
interval \([1,2]\); its minimum is a positive constant \(c_0\). This proves
(2.6). \(\square\)

## 3. The uniform omitted-prime lower bound

### Proposition 3.1 (**PROVED from the audited input (1.1)**)

There is a constant \(C_W>0\) such that, uniformly for every \(p>1\) and all
sufficiently large \(m\),

\[
 \boxed{
 \Delta_{p,m}\ge 2c_0(p-1)m-C_Wp-O(p/m).
 }                                                         \tag{3.1}
\]

**Proof.** Joint orthogonality gives the exact reproducing identity

\[
 \widetilde P_f(\alpha,0)
 =\iint\widetilde P_f(\theta,t)\mathcal K_\alpha(\theta,t)
 \,d\theta\,dt.                                          \tag{3.2}
\]

Take \(\alpha=a_m/r_0\) from (1.1). Hölder with exponents \(R=2p\) and
\(s=R/(R-1)\), followed by Lemma 2.1, yields

\[
 \|\widetilde P_f\|_R
 \ge c_WN A_s^{-m/s}\exp\!\left(-{8m\over sQ}\right).
                                                               \tag{3.3}
\]

Raise (3.3) to the \(R\)-th power and divide by
\(N^{R/2}=N^p\). By (2.1),

\[
 \Delta_{p,m}
 \ge RmD(s)+R\log c_W-{8Rm\over sQ}.                    \tag{3.4}
\]

Now

\[
 R(2-s)={R(R-2)\over R-1}
 ={4p(p-1)\over2p-1}\ge2(p-1).                          \tag{3.5}
\]

Insert Lemma 2.2 into (3.4), use \(Q=m^2+1\), and absorb the fixed
\(2p\log c_W\) into \(-C_Wp\). This is (3.1). \(\square\)

### Proposition 3.2 — diagonal lower bound (**PROVED from (1.2)**)

Uniformly for every \(p>1\) and all sufficiently large \(m\),

\[
 \boxed{\Delta_{p,m}\ge {p\over2}\log m.}                \tag{3.6}
\]

**Proof.** Monotonicity of \(L^q\)-norms on the probability torus and (1.2)
give

\[
 \iint|\widetilde P_f|^{2p}
 \ge\left(\iint|\widetilde P_f|^2\right)^p
 \ge(c'_WNm)^p.                                          \tag{3.7}
\]

After division by \(N^p\), the logarithm is
\(p\log m+p\log c'_W\), which is at least
\((p/2)\log m\) for all sufficiently large \(m\). \(\square\)

## 4. Proof of Theorem VPE

Let \(p=p_m>1\). There are two exhaustive cases.

**Case 1.** Suppose

\[
 (p-1)\kappa_m\le {p\over4}\log m.                       \tag{4.1}
\]

Then Proposition 3.2 gives

\[
 \Delta_{p,m}-(p-1)\kappa_m
 \ge {p\over4}\log m\longrightarrow+\infty.             \tag{4.2}
\]

**Case 2.** Suppose the reverse strict inequality holds. Then

\[
 {p-1\over p}m>{m\log m\over4\kappa_m}\longrightarrow+\infty,             \tag{4.3}
\]

because \(\kappa_m=(2+o(1))\sqrt m/\log m\). Also
\(\kappa_m=o(m)\). Proposition 3.1 therefore gives, for all sufficiently
large \(m\),

\[
\begin{aligned}
 \Delta_{p,m}-(p-1)\kappa_m
 &\ge (2c_0m-\kappa_m)(p-1)-C_Wp-O(p/m)\\
 &\ge c_0m(p-1)-C_Wp-O(p/m)\longrightarrow+\infty,
\end{aligned}                                             \tag{4.4}
\]

where the last implication is exactly (4.3). Equations (4.2) and (4.4)
prove (0.2). \(\square\)

## 5. Fail-closed ledger

| Statement | Grade | Consequence |
|---|---|---|
| Exact variable-\(p\) Hölder criterion (0.1) | **CITED-AUDITED** | Any global-moment proof must make its exponent tend to \(-\infty\) |
| Uniform kernel bound (2.2) | **PROVED** | Fixed-\(s\) transfer error is made uniform for \(1<s<2\) |
| Linear entropy gap (2.6) | **PROVED** | The omitted-prime defect is \(\gg(p-1)m\) near \(p=1\) |
| Uniform modular lower bound (3.1) | **PROVED from CITED-AUDITED (1.1)** | Blocks all exponents outside the diagonal regime |
| Diagonal lower bound (3.6) | **PROVED from CITED-AUDITED (1.2)** | Blocks exponents too close to \(1\) for the band tail to help |
| Theorem VPE | **PROVED** | No sequence \(p_m>1\) makes global Hölder close T3 |
| Band-localized or genuinely joint estimate | **GAP / not refuted** | Only surviving Route-C interface |
| Positive physical fraction of T1--T5 | **0%** | Lemma R remains open |

