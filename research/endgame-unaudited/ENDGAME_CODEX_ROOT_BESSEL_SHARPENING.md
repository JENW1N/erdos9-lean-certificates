# ENDGAME CODEX-ROOT — exact Bessel sharpening of the T3 cutoff

Date: 2026-07-21. Callsign: Codex-Root. Route: C / cross-route breaker.

## Fail-closed ledger

- **BS-1 (PROVED):** the growing-base extreme-amplitude contribution is
  negligible already on
  \(\{|H_{Q_m}|>(567541/2000000)m^2\}\).
- **BS-2 (PROVED):** the surviving T3 band may therefore be shortened to
  \[m^{3/2}/\log m<|H_{Q_m}|\le (567541/2000000)m^2.\]
- **ADVANCE (PROVED):** this strictly strengthens the independently proved
  cutoff \(1419/5000\) in `ENDGAME_GPT9B_BESSEL_CUTOFF.md` by the positive
  width
  \[\frac{1419}{5000}-\frac{567541}{2000000}
    =\frac{59}{2000000}.\]
- **TARGET STATUS (GAP):** no complete T1--T5 form and no positive fraction of
  the literal label bulk is proved here.  This is a positive-width
  normalized-amplitude slice only; Lemma R remains open below the new cutoff.

No L-function, zero-density estimate, Gram matrix, unmasked scalar bridge,
unconditioned variance, or two-prime layer swap is used.

## 1. Audited inputs

**CITED-INTERNAL.** `FABLE_U10_GROWBASE_AUDIT.md` A1--A5 proves, for
\(Q_m=m^2+1\),
\[
 F_Q(\theta,t)=\sum_{a<m}e(2^a\theta+Q_m^at),\qquad
 H_Q(\theta,t)=\sum_{a<b}e((2^a+2^b)\theta+(Q_m^a+Q_m^b)t),
\]
the uniform fixed-\(\rho\) estimate
\[
 \operatorname {meas}_t\{|F_Q(\theta,t)|\ge \rho m\}
 \le \exp(-(I(\rho)+o(1))m),\qquad
 I(\rho)=\sup_{s>0}\{\rho s-\log I_0(s)\},                 \tag{1}
\]
and the pointwise inequality
\[
 2|H_Q|\le |F_Q|^2+m.                                      \tag{2}
\]
For the transform \(\widetilde P_f\) of the **collared** field
\(f=g\,1_{K_m}\), the same audit and the standing coefficient-mass estimate
give
\[
 \sup|\widetilde P_f|^2\ll_W4^m m,\qquad |H_Q|^2\le m^4/4. \tag{3}
\]
`MATH_NOTES.md` section 134 and `FABLE_B3_VERDICT.md` ratify the lift assembly
with precisely this collar (pin V-1).  `FABLE_U10_GROWBASE_AUDIT.md` A7 proves
that a negligible high-amplitude complement, together with its audited low
complement, gives the stated T3 band reduction.

## 2. Exact rate certificate

**Lemma BS-1a (PROVED).** Put
\[
 \alpha_0=\frac{567541}{2000000},\qquad
 \rho_0=\frac{301341}{400000},\qquad
 s_0=\frac{23973}{10000}.
\]
Then \(\rho_0^2<2\alpha_0\) and \(I(\rho_0)>\log2\).

**Proof (PROVED).** Direct rational arithmetic gives
\[
 2\alpha_0-\rho_0^2=\frac{161719}{160000000000}>0.          \tag{4}
\]
Write \(x=s_0^2/4\) and \(t_k=x^k/(k!)^2\).  Since
\(t_{k+1}/t_k=x/(k+1)^2\), the tail beginning with \(t_{13}\) is bounded by
a geometric series of ratio \(x/14^2\).  Exact fraction comparison gives
\[
 I_0(s_0)=\sum_{k\ge0}t_k
 \le \sum_{k=0}^{12}t_k+\frac{t_{13}}{1-x/14^2}
 <\frac{152153}{50000}.                                    \tag{5}
\]
Every term of the exponential series is positive, and a second exact
fraction comparison gives
\[
 e^{s_0\rho_0}>
 \sum_{k=0}^{18}\frac{(s_0\rho_0)^k}{k!}
 >\frac{152153}{25000}.                                    \tag{6}
\]
The finite comparisons (4)--(6) are reproduced using only integer and
rational arithmetic in `ENDGAME_CODEX_ROOT_check_bessel.py`; the geometric
tail and positive-series arguments above are the proof, not a numerical
approximation.  Equations (5)--(6) imply
\(e^{s_0\rho_0}>2I_0(s_0)\), hence
\[
 I(\rho_0)\ge s_0\rho_0-\log I_0(s_0)>\log2.
\]
This proves the lemma. \(\square\)

## 3. Extreme-amplitude estimate

**Theorem BS-1 (PROVED).** For every fixed odd squarefree \(W\),
\[
 2^{-m}\iint_{|H_Q|>\alpha_0m^2}
 |\widetilde P_f(\theta,t)|^2|H_Q(\theta,t)|^2\,d\theta\,dt
 =o_W(1),
 \qquad \alpha_0=\frac{567541}{2000000}.                   \tag{7}
\]

**Proof (PROVED).** By (2), the set in (7) is contained in
\[
 \{|F_Q|>m\sqrt{2\alpha_0-1/m}\}.
\]
The strict rational gap (4) makes this a subset of
\(\{|F_Q|>\rho_0m\}\) for every sufficiently large \(m\).  Apply (1) at
the fixed \(\rho_0\), integrate its uniform-in-\(\theta\) bound, and use
(3).  The left side of (7) is
\[
 \ll_W 2^{-m}(4^m m)(m^4/4)e^{-(I(\rho_0)+o(1))m}
 \ll_W m^5e^{-(I(\rho_0)-\log2+o(1))m}=o_W(1),
\]
because Lemma BS-1a gives a fixed positive exponent.  For every fixed
\(\ell\), division by the fixed \(c_\ell^2>0\) preserves the zero inner
limit before \(\ell\) moves. \(\square\)

**Corollary BS-2 (PROVED, consuming the cited A4/A7 assembly).** The hard band
in T3 may be replaced by
\[
 \frac{m^{3/2}}{\log m}<|H_{Q_m}|\le
 \frac{567541}{2000000}m^2.                                \tag{8}
\]
The low complement is the audited A4 estimate, the high complement is (7),
and the exact collared carry-free identity plus the banked D1/diagonal
\(O_W(m^3\operatorname{polylog}m)\) terms are exactly the A7 assembly.

## 4. Honest endpoint

**PROVED PARTIAL:** the full fixed normalized-amplitude interval
\((567541/2000000,\,1419/5000]\) is newly removed relative to the already
checked GPT-9B certificate, and all amplitudes above the new lower endpoint
are negligible by (7).

**GAP:** (8) is still the arithmetic intermediate band.  This proof consumes
no cancellation special to \(g=\nu-\beta_W\), so walls W16-TM/W17-RIESZ
forbid extending this soft localization step into a proof of the remaining
band.  Literal label-bulk fraction closed here: **0%**.  Lemma R and Erdos #9
remain open.

## 5. Subsequent strengthening

Independent carry-free fourth-moment arguments supersede this numerical
endpoint. The latest exact certificate, in
`ENDGAME_GPTCB_C4_SHARPENING.md`, proves the stronger cutoff
\(\alpha=18166889563441/10^{14}\). The present note remains an independent
sup-norm/Bessel certificate but is not the final cutoff of record.
