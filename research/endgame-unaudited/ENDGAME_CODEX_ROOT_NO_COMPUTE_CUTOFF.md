# ENDGAME CODEX-ROOT — a no-computation rational T3 cutoff

**Callsign:** Codex-Root. **Route:** C. **Date:** 2026-07-21.

## Verdict

**PROVED.** Let (Q_m=m^2+1) and use the mandatory V-1 collared field

\[
             f_{m,W}=g_{m,W}{\bf1}_{K_m}.
\]

For every fixed odd squarefree (W),

\[
 2^{-m}\iint_{\{|H_{Q_m}|>(727/4000)m^2\}}
 |\widetilde P_f(\theta,t)|^2|H_{Q_m}(\theta,t)|^2\,d\theta\,dt
 =o_W(1).                                                       \tag{1}
\]

Thus the surviving T3 band may be shortened to

\[
 {m^{3/2}\over\log m}<|H_{Q_m}|\le {727\over4000}m^2,
 \qquad {727\over4000}=0.18175.                                \tag{2}
\]

This strictly improves the exact (91/500=0.182) cutoff in
`ENDGAME_CODEX_C_ROUTEC.md`.  No search, floating-point evaluation, or
computer certificate is used below; the rate certificate consists only of
displayed rational inequalities.

**HONEST SCOPE.** This is a fixed positive-width normalized-amplitude slice,
not a positive-density label theorem. No complete T1--T5 form is proved, the
literal label-bulk fraction closed is (0\%), and Lemma R remains open on
(2).

## 1. Audited analytic inputs

**CITED-INTERNAL.** `FABLE_U10_GROWBASE_AUDIT.md`, A1--A5, proves uniformly
in \(\theta\)

\[
 \operatorname{meas}_t\{|F_Q(\theta,t)|>\rho m\}
 \le \exp(-(I(\rho)+o(1))m),
 \quad I(\rho)=\sup_{s>0}\{\rho s-\log I_0(s)\},                \tag{3}
\]

and

\[
                         2|H_Q|\le |F_Q|^2+m.                   \tag{4}
\]

The same audit proves the carry-free fourth-moment count

\[
 \iint_{\mathbb T^2}|\widetilde P_f|^4
 \le6^m\|f\|_\infty^4\ll_W6^m m^4.                             \tag{5}
\]

For completeness, (5) follows because base-(Q_m) uniqueness forces
(x_1+x_2=x_3+x_4) coordinatewise, and one coordinate has exactly
(1+4+1=6) legal ordered quadruples. `FABLE_B3_VERDICT.md`, V-1, and the
audited A7 assembly require precisely the collar used above.

## 2. Exact rational rate certificate

Put

\[
 \alpha_0={727\over4000},\qquad
 \rho_0={6029\over10000},\qquad s_0={3\over2}.                  \tag{6}
\]

First,

\[
 2\alpha_0-\rho_0^2
 ={727\over2000}-{36348841\over10^8}
 ={1159\over10^8}>0.                                           \tag{7}
\]

**Lemma (PROVED).**

\[
                            I(\rho_0)>\log(3/2).                \tag{8}
\]

**Proof.** Write (z=s_0^2/4=9/16) and
(u_k=z^k/(k!)^2). The sum through (k=3) is

\[
 u_0+u_1+u_2+u_3={26977\over16384}.                            \tag{9}
\]

Moreover (u_4=729/4194304), and for (k\ge4),

\[
 {u_{k+1}\over u_k}={9/16\over(k+1)^2}\le {9\over400}.
\]

Therefore

\[
 I_0(3/2)
 \le {26977\over16384}
   +{729\over4194304}{1\over1-9/400}
 <{82337\over50000}.                                           \tag{10}
\]

The final inequality in (10) follows directly on multiplying by the positive
common denominator.

Next (s_0\rho_0=18087/20000). Positivity of the exponential series gives

\[
\begin{aligned}
 e^{18087/20000}
 &>\sum_{k=0}^{7}{(18087/20000)^k\over k!}\\
 &>{1000000+904350+408920+123270+27860+5040+759+98
       \over1000000}\\
 &={2470297\over1000000}
  >{2470110\over1000000}
  ={3\over2}{82337\over50000}.                                \tag{11}
\end{aligned}
\]

Every termwise lower comparison in the second line is an exact rational
comparison obtained by clearing a positive denominator. Equations
(10)--(11) yield

\[
 e^{s_0\rho_0}>{3\over2}I_0(s_0),
\]

so (s_0\rho_0-\log I_0(s_0)>\log(3/2)). Taking the single test point
(s=s_0) in (3) proves (8). \(\square\)

## 3. High-amplitude estimate

By (4), (|H_Q|>\alpha_0m^2) implies

\[
                         |F_Q|^2>2\alpha_0m^2-m.
\]

The strict fixed gap (7) makes this event a subset of
(\{|F_Q|>\rho_0m\}) for all sufficiently large (m). Its two-dimensional
Haar measure is therefore at most

\[
                         e^{-(I(\rho_0)+o(1))m}.                \tag{12}
\]

Since (|H_Q|\le\binom m2<m^2/2), Cauchy--Schwarz, (5), and (12) give

\[
\begin{aligned}
 &2^{-m}\iint_{\{|H_Q|>\alpha_0m^2\}}
 |\widetilde P_f|^2|H_Q|^2\\
 &\quad\ll_W m^6
 \exp\!\left[-{m\over2}
   \{I(\rho_0)-\log(3/2)+o(1)\}\right]=o_W(1),                \tag{13}
\end{aligned}
\]

by (8). For every fixed \(\ell\), division by the fixed positive
(c_\ell^2) preserves the zero inner limit before \(\ell\to\infty\). This
proves (1), and the audited low-region/A7 assembly gives (2).

## Final ledger

| Statement | Grade |
|---|---|
| Rational rate (I(6029/10000)>\log(3/2)) | **PROVED** |
| T3 region (|H_Q|>(727/4000)m^2) | **PROVED** |
| Surviving band (2) | **PROVED reduction** |
| Full T3 / any complete T1--T5 form | **GAP** |
| Lemma R / Erdős #9 density zero | **GAP** |
