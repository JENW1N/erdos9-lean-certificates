# ENDGAME GPT-9B — exact fourth-moment cutoff at 0.18167

**Callsign:** GPT-9B. **Route:** C, collared carry-free fourth moment.

## 0. Fail-closed result

**PROVED.** Let \(Q_m=m^2+1\), let \(f=g_W\mathbf 1_{K_m}\) be the
mandatory V-1-collared field, and let
\((\widetilde P_f,H_{Q_m})\) be the audited growing-base transforms. For every
fixed odd squarefree \(W\),

\[
 2^{-m}\iint_{\{|H_{Q_m}|>(18167/100000)m^2\}}
 |\widetilde P_f|^2|H_{Q_m}|^2=o_W(1).
 \tag{J0}
\]

**PROVED.** Consequently, the surviving T3 band may be shortened to

\[
 {m^{3/2}\over\log m}<|H_{Q_m}|
 \le {18167\over100000}m^2.
 \tag{J1}
\]

**PROVED SCOPE.** This sharpens the independently proved
\(91/500=0.182\) cutoff in ENDGAME_GPT8_ROUTE_C.md. It is a positive-width
amplitude localization only: no complete T1--T5 form and no
positive-density portion of the literal label bulk is closed.

**GAP.** The arithmetic band in (J1), Lemma R, and the full Erdős problem
remain open.

## 1. Exact fourth-moment input

**CITED-INTERNAL.** FABLE_U10_GROWBASE_AUDIT.md A5 proves, uniformly in
\(\theta\),

\[
 \operatorname {meas}_t\{|F_Q(\theta,t)|>\rho m\}
 \le e^{-(I(\rho)+o(1))m},\qquad
 I(\rho)=\sup_{s>0}\{\rho s-\log I_0(s)\},
 \tag{J2}
\]

and it proves \(2|H_Q|\le |F_Q|^2+m\). MATH_NOTES.md §134 and
FABLE_B3_VERDICT.md pin the valid lift assembly to
\(f=g_W\mathbf 1_{K_m}\).

**PROVED (tensor fourth moment).** For every complex field \(f\) on the
Boolean cube,

\[
 \iint_{\mathbb T^2}|\widetilde P_f|^4
 \le \left({3\over2}\right)^m
       \left(\sum_x|f(x)|^2\right)^2.
 \tag{J3}
\]

**PROVED.** Base-\(Q_m\) orthogonality at order four forces the bit sums on
the two sides to agree coordinatewise. The two-dimensional moment therefore
equals the moment of the multilinear polynomial
\(R_f(z)=\sum_x f(x)z^x\) on \(\mathbb T^m\). For one coordinate,

\[
 \int_{\mathbb T}|a+bz|^4\,dz
 =|a|^4+4|a|^2|b|^2+|b|^4
 \le {3\over2}(|a|^2+|b|^2)^2.
\]

Writing \(R_f=A+z_mB\), applying this inequality, and then using the triangle
inequality in \(L^2\) gives

\[
 \bigl\||A|^2+|B|^2\bigr\|_2
 \le \|A\|_4^2+\|B\|_4^2.
\]

Induction over the coordinates proves (J3).

**CITED-INTERNAL.** The standing coefficient-mass bound is

\[
 \sum_x|f(x)|^2\ll_W2^m m.
 \tag{J4}
\]

## 2. Exact rate certificate

**PROVED (Lemma J5).** Put

\[
 \alpha_0={18167\over100000},\qquad
 \rho_0={6027769\over10000000},\qquad
 s_0={153\over100}.
\]

Then \(\rho_0^2<2\alpha_0\) and
\(I(\rho_0)>\log(3/2)\).

**PROVED.** Exact integer arithmetic gives

\[
 2\alpha_0-\rho_0^2
 ={882639\over100000000000000}>0.
 \tag{J5}
\]

Write \(x=s_0^2/4=23409/40000\) and
\(t_k=x^k/(k!)^2\). Since
\(t_{k+1}/t_k=x/(k+1)^2\),

\[
 I_0(s_0)\le\sum_{k=0}^{10}t_k+
 {t_{11}\over1-x/12^2}
 <{167662314\over100000000}.
 \tag{J6}
\]

All terms of the exponential series are positive, and

\[
 e^{s_0\rho_0}>
 \sum_{k=0}^{13}{(s_0\rho_0)^k\over k!}
 >{25149392\over10000000}.
 \tag{J7}
\]

Finally,

\[
 {25149392\over10000000}
 -{3\over2}{167662314\over100000000}
 ={449\over100000000}>0.
 \tag{J8}
\]

**PROVED.** The finite rational comparisons are independently executable in
ENDGAME_GPT9B_check_joint_cutoff.py. The geometric tail in (J6) and the
positive truncation in (J7) are the complete analytic bounds. Equations
(J6)--(J8) give
\(e^{s_0\rho_0}>(3/2)I_0(s_0)\), hence
\(I(\rho_0)>\log(3/2)\).

## 3. Proof of the cutoff

**PROVED.** On
\(E_m=\{|H_Q|>\alpha_0m^2\}\), the pair identity gives

\[
 |F_Q|>m\sqrt{2\alpha_0-1/m}>\rho_0m
\]

for all sufficiently large \(m\), by the strict gap (J5). Thus (J2) and
Lemma J5 imply

\[
 \operatorname {meas}(E_m)
 \le e^{-(I(\rho_0)+o(1))m}.
 \tag{J9}
\]

Since \(|H_Q|^2\le m^4/4\), Cauchy--Schwarz, (J3), (J4), and (J9) give

\[
\begin{aligned}
2^{-m}\iint_{E_m}|\widetilde P_f|^2|H_Q|^2
&\le {m^4\over4\,2^m}
 \left(\iint|\widetilde P_f|^4\right)^{1/2}
 \operatorname {meas}(E_m)^{1/2}\\
&\ll_W m^5
 \exp\!\left(
 -{I(\rho_0)-\log(3/2)+o(1)\over2}m
 \right)
 =o_W(1).
\end{aligned}
\]

This proves (J0).

**CITED-INTERNAL.** For fixed \(\ell\), division by the fixed
\(c_\ell^2>0\) preserves the zero inner limit. The audited A4 low closure,
the exact collared lift identity, D1-C, and the diagonal bound then give
the band replacement (J1) exactly through the ratified A7 assembly.

## 4. Grade

- **PROVED:** the strict cutoff \(18167/100000=0.18167\) and its complete
  rational certificate.
- **CITED-INTERNAL:** the growing-base rate and pair identity, V-1 collar,
  coefficient-mass bound, and A7 assembly.
- **GAP:** the remaining T3 band, Lemma R, and every complete T1--T5 form.
- **Literal-bulk fraction closed:** \(0\%\); this is a positive-width
  normalized-amplitude slice only.
