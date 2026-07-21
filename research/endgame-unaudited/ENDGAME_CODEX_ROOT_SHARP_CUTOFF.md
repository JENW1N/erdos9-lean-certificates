# ENDGAME_CODEX_ROOT_SHARP_CUTOFF — exact T3 cutoff at 0.181669

Date: 2026-07-21. Callsign: Codex-Root. Route: C.

Every statement is graded **PROVED / CITED / GAP**. The field is the mandatory
V-1-collared field

\[
       f_{m,W}=(\nu-\beta_W){\bf1}_{K_m},
\]

and \(W\) is fixed before \(m\to\infty\).

## 1. Result

**PROVED.** Put

\[
                  \alpha_0=\frac{181669}{10^6}=0.181669.
\]

Then

\[
 2^{-m}\iint_{|H_{Q_m}|>\alpha_0m^2}
 |P_{f_{m,W}}(\theta,t)|^2|H_{Q_m}(\theta,t)|^2\,d\theta\,dt
 =o_W(1).                                                    \tag{1.1}
\]

Consequently the residual T3 band may be shortened to

\[
 \frac{m^{3/2}}{\log m}<|H_{Q_m}|\le\frac{181669}{10^6}m^2.
 \tag{1.2}
\]

This improves the exact rational cutoffs \(91/500\) and \(727/4000\) in
the concurrent Route-C manuscripts.

## 2. Audited inputs

**CITED.** `FABLE_U10_GROWBASE_AUDIT.md` A1--A5 and the V-1 ruling give

\[
 \operatorname{meas}\{|H_Q|>\alpha m^2\}
 \le \exp\!\left(-(I(\sqrt{2\alpha})+o(1))m\right),
 \quad
 I(\rho)=\sup_{s>0}\{s\rho-\log I_0(s)\},                  \tag{2.1}
\]

and the exact carry-free bound

\[
                  \iint|P_f|^4\ll_Wm^4 6^m.                \tag{2.2}
\]

Therefore Cauchy--Schwarz and \(|H_Q|<m^2/2\) imply

\[
 2^{-m}\iint_{|H_Q|>\alpha m^2}|P_f|^2|H_Q|^2
 \ll_Wm^6\exp\!\left(
 -\frac{I(\sqrt{2\alpha})-\log(3/2)+o(1)}2m\right).        \tag{2.3}
\]

It remains only to certify \(I(\sqrt{2\alpha_0})>\log(3/2)\).

## 3. Exact rational certificate

Take

\[
       \rho_0=\frac{6027752}{10^7},\qquad s_0=\frac{1527}{1000}.
\]

Exact arithmetic gives

\[
       2\alpha_0-\rho_0^2
       =\frac{91039}{1562500000000}>0.                      \tag{3.1}
\]

Set \(z=s_0^2/4=2331729/4000000\) and
\(u_k=z^k/(k!)^2\). Since

\[
       \frac{u_{k+1}}{u_k}=\frac{z}{(k+1)^2}\le\frac z{25}
       \qquad(k\ge4),
\]

the geometric tail gives

\[
 I_0(s_0)
 \le \sum_{k=0}^{3}u_k+\frac{u_4}{1-z/25}
 <\frac{669437}{400000}.                                   \tag{3.2}
\]

Also \(s_0\rho_0=1150547163/1250000000\). Positivity of the exponential
series and the degree-10 partial sum give

\[
 e^{s_0\rho_0}>
 \sum_{k=0}^{10}\frac{(s_0\rho_0)^k}{k!}
 >\frac{2510389}{1000000}.                                 \tag{3.3}
\]

Finally,

\[
 \frac{2510389}{1000000}
 -\frac32\frac{669437}{400000}
 =\frac1{4000000}>0.                                       \tag{3.4}
\]

All comparisons in (3.1)--(3.4) are exact fraction comparisons; the
companion `ENDGAME_CODEX_ROOT_check_sharp_cutoff.py` clears their positive
denominators and verifies them. Thus

\[
 e^{s_0\rho_0}>\frac32 I_0(s_0),
 \qquad I(\rho_0)>\log(3/2).
\]

Since \(\rho_0<\sqrt{2\alpha_0}\), monotonicity in the defining supremum
gives \(I(\sqrt{2\alpha_0})>\log(3/2)\). Equation (2.3) proves (1.1).
For fixed \(\ell\), division by fixed \(c_\ell^2>0\) preserves the zero
inner limit, and the audited low-region/A7 assembly gives (1.2).

## 4. Honest scope

The removed set is a positive-width interval in normalized amplitude, but it
has exponentially small Haar measure and is not a positive label-density
subfamily. Full T3, every complete T1--T5 form, Lemma R, and Erdős problem #9
remain **GAP** below (1.2).

## 5. Subsequent near-optimal sharpening

`ENDGAME_GPTCB_C4_SHARPENING.md` subsequently improves this simple rational
certificate to \(\alpha=18166889563441/10^{14}\). The present proof remains
an independently checked, lower-complexity fallback certificate.
