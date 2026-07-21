# ENDGAME GPT-9B — final cross-route synthesis

**Callsign:** GPT-9B. **Date:** 2026-07-21.

## 0. Verdict

**PROVED PARTIALS / GAP FULL TARGET.** No complete form T1--T5 was proved:
the full score is \(0/5\), and no positive-density part of the literal
Haar/label bulk was closed. Lemma R and Erdős #9 therefore remain open.

**PROVED.** The run nevertheless produced three audited pieces of constant,
depth-range, and structural progress:

1. The collared T3 mass above
   \[
   |H_{Q_m}|>{18167\over100000}m^2=0.18167m^2
   \]
   is \(o_W(1)\) after the native \(2^{-m}\) normalization.
2. Every proportional dyadic depth
   \(r/m\in[\varepsilon,1-\varepsilon]\) is harmless for
   \(O(m^B)\) selected odd centers per depth on arcs of radius
   \(X^{-1}m^{-\gamma}\), provided \(\gamma>B\).
3. The native T4 expansion, Vaughan packet interface, and complete-family
   shift-incidence ceiling were identified exactly, including the precise
   obstruction preventing that ceiling from closing T4 by itself.

## 1. Route A — sparse middle-depth spine

**CITED.** ENDGAME_GPT6_MCDIARMID.md uses the audited U5-BR masked bridge,
Q2W, D1-C, Vaughan's prime exponential-sum estimate, and Martin--Mauduit--Rivat,
Théorème 1, in its uniform additive-phase form.

**PROVED.** Fix \(0<\varepsilon<1/2\), \(B\ge0\), and \(\gamma>B\).
At each integer depth
\[
 \varepsilon m\le r\le(1-\varepsilon)m,
\]
select at most \(C_0m^B\) odd numerators modulo \(2^r\), and surround each
selected \(a/2^r\) by an arc of radius \(X^{-1}m^{-\gamma}\). The contribution
of their union to the true native masked functional is
\[
 O_{\varepsilon,B,\gamma,C_0}
 \left(m^{4-(\gamma-B)/2}\right)=o(m^4).
\]

**PROVED SCOPE.** This is positive-density in the depth parameter \(r/m\).
It has zero asymptotic numerator density and zero angular density, so it is
not the full proportional-depth spine requested by E9-END S2.

**GAP.** The natural-radius boundary \(\gamma=B\), complete opposite-residue
families, and all of T1 remain open.

## 2. Route B — exact native dispersion interface

**PROVED.** ENDGAME_GPT7_ROUTE_B.md proves that the native upper-vertex
square expands with coefficients
\[
 \binom{m-k}{2},\qquad m-k-1,\qquad 1
\]
on its diagonal, one-exchange, and disjoint two-exchange sectors. It also
proves that replacing \(\nu\) by \(\Lambda/2\) changes the collared square by
\(o_W(m^4)\), so Vaughan packetization is legal on the masked object.

**PROVED.** For every odd \(q\) and residue \(c\bmod q\), its shift incidence
satisfies
\[
 N_q(c)\le {m^3\over4}
 \left\lceil{m\over\operatorname {ord}_q(2)}\right\rceil.
\]
For coefficients fixed independently of the averaged numerator, complete
residue averaging therefore gains a factor \(m\) when
\(\operatorname {ord}_q(2)>m\). The exact near-Sidon input gives cost \(3\)
when \(q>3\cdot2^m-12\).

**PROVED OBSTRUCTION.** The mean-zero Thue--Morse field has native T4 mass
\((1/64+o(1))m^4\). Moreover, completed coefficients arising from Vaughan
may depend on the numerator. Thus incidence, centering, and \(L^2\) control
alone cannot close T4.

**GAP.** A signed arithmetic estimate for the incomplete, coefficient-dependent
Vaughan Type-I/II packets is still required. Route B closes no positive-density
label subfamily.

## 3. Route C — joint fourth moment and the sharp certified cutoff

**PROVED.** ENDGAME_GPT9B_JOINT_CUTOFF.md proves the carry-free tensor bound
\[
 \iint|\widetilde P_f|^4
 \le (3/2)^m\left(\sum_x|f(x)|^2\right)^2
\]
for the mandatory collar \(f=g_W\mathbf1_{K_m}\). Combining it with the
audited Bessel rate
\[
 \operatorname {meas}\{|F_Q|>\rho m\}
 \le e^{-(I(\rho)+o(1))m}
\]
reduces the needed threshold from \(I(\sqrt{2\alpha})>\log2\) to
\[
 I(\sqrt{2\alpha})>\log(3/2).
\]

**PROVED.** The rational choices
\[
 \alpha={18167\over100000},\quad
 \rho={6027769\over10000000},\quad
 s={153\over100}
\]
have \(\rho^2<2\alpha\) and
\[
 e^{s\rho}>{3\over2}I_0(s).
\]
The complete positive-series/geometric-tail certificate is checked by
ENDGAME_GPT9B_check_joint_cutoff.py. Consequently,
\[
 2^{-m}\iint_{\{|H_Q|>\alpha m^2\}}
 |\widetilde P_f|^2|H_Q|^2=o_W(1).
\]

**PROVED.** ENDGAME_GPT8_ROUTE_C.md gives the exact conditional Hölder
criterion and the difference-class energy identity, and it proves that the
Hamming-support tail above
\((0.7729078048+\epsilon)m\) is harmless. Class-by-class sieve envelopes
stop at the \(6^m\) scale.

**PROVED OBSTRUCTION.** ENDGAME_GPT5_ROUTE_C.md proves that the proposed
global estimate
\[
 \iint|\widetilde P_f|^{2p}\ll_{p,W}2^{pm}m^c
\]
is false for every fixed \(p>1\) and every finite \(c\). Hence the conditional
Hölder implication remains logically correct, but its global hypothesis
cannot be the missing lemma.

**GAP.** The surviving T3 band is
\[
 {m^{3/2}\over\log m}<|H_{Q_m}|
 \le {18167\over100000}m^2.
\]
A band-localized or genuinely joint \(\widetilde P_f/H_Q\) estimate is
required there.

## 4. Audit ledger and exact remaining target

**PROVED.** The following machine certificates pass:

- ENDGAME_GPT7_check_route_b.py;
- ENDGAME_GPT8_check_route_c.py;
- ENDGAME_GPT9B_check_joint_cutoff.py.

**PROVED.** The Route-A normalization, MMR scope, upper-half
Vaughan--Abel transport, Q2W separation, and sparse-set exponents passed an
independent audit. The \(0.18167\) certificate and tensor-moment derivation
also passed an independent audit.

**GAP.** The smallest exact residual targets exposed by this run are either:

- signed opposite-residue dispersion over complete proportional-depth
  families, with the native masks retained; or
- a band-localized joint moment on the surviving T3 band.

**CONDITIONAL.** The only theorem-level conclusion remains
\[
 (3.2)+(QF)+(\text{Lemma R})
 \Longrightarrow
 \text{the exceptional set in Erdős \#9 has density zero}.
\]
Lemma R has not been proved.
