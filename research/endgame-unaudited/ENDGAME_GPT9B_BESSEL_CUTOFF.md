# ENDGAME GPT-9B — a rational Bessel certificate lowering the T3 extreme cutoff

**Callsign:** GPT-9B.  **Route:** C, exact growing-base amplitude localization.

**Scope statement (PROVED).**  This manuscript proves a strict quantitative
extension of the already audited extreme-amplitude closure.  It does **not**
prove Lemma R, does **not** close a positive-density portion of the literal
label bulk, and does **not** use the quarantined T2 formulation.  Its exact
advance is that the growing-base T3 hard band may be truncated at

\[
        |H_{Q_m}|\le {28377\over100000}m^2=0.28377m^2
\]

instead of only at \(\alpha m^2\) with
\(\alpha>(\log 2)/2=0.3465\ldots\).  Thus the entire fixed normalized-amplitude
slice

\[
 {28377\over100000}m^2<|H_{Q_m}|\le {\log2\over2}m^2
\]

is newly closed (with the upper endpoint interpreted harmlessly by a fixed
epsilon if desired).  The surviving T3 band is
\(m^{3/2}/\log m<|H_{Q_m}|\le(28377/100000)m^2\).

## 1. Audited inputs

**CITED-INTERNAL (FABLE_U10_GROWBASE_AUDIT.md, A1--A5 and A7).**  Put
\(Q_m=m^2+1\),

\[
F_Q(\theta,t)=\sum_{a<m}e(2^a\theta+Q_m^at),\qquad
H_Q(\theta,t)=\sum_{a<b}e((2^a+2^b)\theta+(Q_m^a+Q_m^b)t).
\]

For fixed \(0<\rho<1\), uniformly in \(\theta\),

\[
 \operatorname{meas}_t\{|F_Q(\theta,t)|\ge \rho m\}
 \le \exp(-(I(\rho)+o(1))m),
 \qquad
 I(\rho)=\sup_{s>0}\{\rho s-\log I_0(s)\}.
\tag{1}
\]

Also

\[
       2|H_Q|\le |F_Q|^2+m.
\tag{2}
\]

For the carry-free prime/model transform \(\widetilde P_f\) built from the
**collared field** \(f=g\,1_{K_m}\), Parseval and the standing \(L^2\) estimate
give

\[
 \sup_{\theta,t}|\widetilde P_f(\theta,t)|^2
 \le 2^m\sum_x|g(x)|^2\ll_W4^m m,
 \qquad |H_Q|^2\le {m^4\over4}.
\tag{3}
\]

**CITED-INTERNAL (MATH_NOTES.md §134; FABLE_B3_VERDICT.md, binding pin V-1).**
The lift assembly is valid for this collared field.  The collar is binding:
using uncollared \(g\) would import an unbanked two-prime layer-removal claim.
Together with the low-region closure and the exact carry-free identity, an
extreme-region estimate obtained from (1)--(3) is therefore a valid
T3/Lemma-HC reduction.  No scalar unmasked identity is used here.

## 2. The exact finite certificate

**PROVED (Lemma 1: strict rate at a rational point).**  Define

\[
 \alpha_0={28377\over100000},\qquad
 \rho_0={753352507\over1000000000},\qquad s_0={12\over5}.
\]

Then \(\rho_0^2<2\alpha_0\) and

\[
       I(\rho_0)>\log2.
\tag{4}
\]

**Proof (PROVED).**  Direct integer arithmetic gives

\[
 2\alpha_0-\rho_0^2
 ={196814951\over1000000000000000000}>0.
\tag{5}
\]

Write \(x=s_0^2/4=36/25\) and
\(t_k=x^k/(k!)^2\).  Since
\(t_{k+1}/t_k=x/(k+1)^2\), for \(k\ge15\),

\[
 I_0(s_0)=\sum_{k=0}^{\infty}t_k
 \le \sum_{k=0}^{14}t_k+
 {t_{15}\over1-x/16^2}
 <{3049256658\over1000000000}.
\tag{6}
\]

All terms in the exponential series are positive, and exact fraction
arithmetic gives

\[
 \exp(s_0\rho_0)>
 \sum_{k=0}^{20}{(s_0\rho_0)^k\over k!}
 >{6098519\over1000000}.
\tag{7}
\]

The two strict rational comparisons in (6)--(7), together with
\(6098519/1000000>2(3049256658/1000000000)\), are independently executable
in `ENDGAME_GPT9B_check_bessel_cutoff.py`; the displayed geometric-tail and
positive-series arguments are the complete proof, while the script only checks
the finite arithmetic.  From (6)--(7),

\[
 \exp(s_0\rho_0)>2I_0(s_0),
\]

so \(s_0\rho_0-\log I_0(s_0)>\log2\).  Taking the single test point
\(s=s_0\) in the supremum defining \(I\) proves (4).  \(\square\)

## 3. Extreme-amplitude closure at \(28377/100000\)

**PROVED (Theorem 2).**  For every fixed odd squarefree \(W\),

\[
 2^{-m}\iint_{\{|H_Q|>\alpha_0m^2\}}
       |\widetilde P_f(\theta,t)|^2|H_Q(\theta,t)|^2\,d\theta\,dt
       =o_W(1),
 \qquad \alpha_0={28377\over100000}.
\tag{8}
\]

Consequently (8) is \(o_W(m^4)\), and it remains negligible after the standing
iterated \(c_\ell^{-2}\) normalization.

**Proof (PROVED).**  By (2), the event in (8) implies

\[
 |F_Q|>m\sqrt{2\alpha_0-1/m}.
\]

The strict gap (5) shows that, for all sufficiently large \(m\), this event is
contained in \(\{|F_Q|>\rho_0m\}\).  Apply (1) at the fixed rational
\(\rho_0\), then (3): the left side of (8) is

\[
 \ll_W 2^{-m}(4^m m){m^4\over4}
       \exp(-(I(\rho_0)+o(1))m)
 \ll_W m^5\exp(-\delta m),
\]

where \(\delta=I(\rho_0)-\log2>0\) by Lemma 1.  This tends to zero.
For fixed \(\ell\), division by the fixed positive \(c_\ell^2\) does not alter
the limit; the prescribed \(m\to\infty\) limit occurs before \(\ell\to\infty\).
\(\square\)

**PROVED (Corollary 3).**  The audited Lemma-HC equivalence remains valid when
its hard band is replaced by

\[
 {m^{3/2}\over\log m}<|H_{Q_m}|\le {28377\over100000}m^2.
\]

**Proof (PROVED).**  The low-amplitude complement is the audited A4 closure.
The high-amplitude complement is Theorem 2.  The exact carry-free identity,
the banked \(D_1=O_W(m^3\operatorname{polylog}m)\), and the diagonal
\(O_W(m^3)\) are precisely the inputs in the audited A7 two-way assembly.
Replacing its former high cutoff by another cutoff whose complement satisfies
the same negligible estimate leaves that assembly unchanged. \(\square\)

## 4. Fail-closed grade

**PROVED:** a new positive-width normalized-amplitude slice of T3 is closed,
and the rigorous extreme cutoff is lowered from \((\log2)/2\) to
\(28377/100000=0.28377\).

**GAP:** the remaining intermediate band below \((28377/100000)m^2\) still requires
joint arithmetic information about \(g=\nu-\beta_W\).  The Bessel estimate is
a localization input only; W16-TM/W17-RIESZ forbid promoting it to a proof of
the core by soft measure/\(L^2\)/sup arguments.

**Fraction of T1--T5 closed:** 0% of the literal label bulk and no complete
T1--T5 form.  The exact banked partial is the newly removed amplitude interval
\([28377/100000,(\log2)/2]\) in the normalized variable \(|H_Q|/m^2\).
