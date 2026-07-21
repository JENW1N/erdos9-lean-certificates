# ENDGAME_CODEX_ROOT_SYNTHESIS — cross-route adjudication

Date: 2026-07-21. Callsign: Codex-Root.

Every item below is graded **PROVED / CITED / CONDITIONAL / REFUTED / GAP**. This note
uses the problem of record `FABLE_U9_VERDICT.md` §6 (E9-END), the mandatory
collar ruling `FABLE_B3_VERDICT.md` V-1, and the iterated-limit conventions of
the audited record. Route C and every centered-field statement use

\[
        f_m=(\nu-\beta_W){\bf1}_{K_m},
\]

with fixed odd squarefree \(W\) before \(m\to\infty\). The GPT6 T1 pocket
theorem instead uses the native prime-only transform
\(P_K=P_{\nu{\bf1}_{K_m}}\) inside the masked prime-prime functional.

## 1. Verdict

**GAP.** Lemma R is not proved, and no one of the five complete forms T1--T5
is closed. The complete-form score is therefore **0/5**.

Two nontrivial partial regions are nevertheless banked:

1. **PROVED — a positive-width normalized-amplitude slice of T3.**
   `ENDGAME_GPTCB_C4_SHARPENING.md` proves
   \[
   2^{-m}\iint_{|H_Q|>(18166889563441/10^{14})m^2}|P_{f_m}|^2|H_Q|^2
       =o_W(1).
   \tag{1.1}
   \]
   Hence the unresolved growing-base band can be reduced to
   \[
      \frac{m^{3/2}}{\log m}<|H_Q|\le
      \frac{18166889563441}{10^{14}}m^2.
   \tag{1.2}
   \]
   This is positive width in the normalized amplitude \(|H_Q|/m^2\), but the
   removed set has exponentially small Haar measure. It is not a positive
   label-density theorem.

2. **CITED-to-PROVED — proportional dyadic depths on narrow T1 pockets.**
   `ENDGAME_GPT6_MCDIARMID.md`, using the citation-verified
   Martin--Mauduit--Rivat theorem, exact-rational Vaughan followed by Abel
   transport, and U5-BR, proves the following. Fix
   \(0<\varepsilon<1/2\), \(B\ge0\), \(\gamma>B\), and \(C_0>0\). For every
   \(r\in[\varepsilon m,(1-\varepsilon)m]\), choose at most \(C_0m^B\) odd
   numerators and arcs of radius \(X^{-1}m^{-\gamma}\), where
   \(X=2^d=4\cdot2^m\).
   Their total native masked prime-prime contribution is
   \[
        O_{\varepsilon,B,\gamma,C_0}\!\left(
        m^{4-(\gamma-B)/2}\right)=o(m^4).
   \tag{1.3}
   \]
   This covers a positive-density interval in the depth parameter \(r/m\),
   but zero density of the numerators and zero angular density. It is not the
   natural-radius paired-class saving required by E9-END(c).

## 2. Exact proof behind the T3 slice

**PROVED.** Carry-free base-\(Q\) uniqueness gives

\[
 \iint |P_f|^4
 =\sum_{\sigma\in\{0,1,2\}^m}
       \left|\sum_{x+y=\sigma}f(x)f(y)\right|^2
 \ll_W m^4 6^m.
 \tag{2.1}
\]

The audited Bessel tail and \(2H_Q=F_Q^2-F_{Q,2}\) give

\[
 \operatorname{meas}\{|H_Q|>\alpha m^2\}
 \le \exp\!\left(-(I(\sqrt{2\alpha})+o(1))m\right),
 \quad
 I(\rho)=\sup_{s>0}\{\rho s-\log I_0(s)\}.
 \tag{2.2}
\]

Hölder therefore closes the high region whenever
\(I(\sqrt{2\alpha})>\log(3/2)\). At
\(\alpha=18166889563441/10^{14}\), the exact rational certificate

\[
 \rho=60277507518876/10^{14},\quad
 s=152715676124304/10^{14},
\]
\[
 2\alpha-\rho^2
 =\frac{2955406481039}{625000000000000000000000000}>0,
\]
\[
 I_0(s)<\frac{1673750511250158}{10^{15}},\qquad
 e^{s\rho}>\frac{2510625766875247}{10^{15}}
 >\frac32\frac{1673750511250158}{10^{15}}
\]

proves the strict rate inequality and hence (1.1). The accompanying checker
`ENDGAME_GPTCB_check_c4_cutoff.py` performs the displayed comparisons
with exact rational arithmetic. The event inclusion is certified for every
\(m\ge211476832039793\), which is sufficient for the asymptotic theorem; the
large-deviation \(o(1)\) is not made effective.

**PROVED implication; REFUTED hypothesis.** The same manuscript isolates a
clean full-T3 gate: if for some fixed \(p>1\)

\[
 \iint|P_{f_m}|^{2p}\ll_{W,p}2^{pm}m^c,
 \tag{C1}
\]

then the whole intermediate band is \(o_W(m^4)\). However,
`ENDGAME_GPT5_ROUTE_C.md` proves that this global hypothesis is false for every
fixed \(p>1\), even with an arbitrary polynomial loss. For any fixed odd prime
\(r\nmid W\), a nonprincipal residue Fourier coefficient survives the collar
with size \(\gg_{r,W}2^m\). Reproducing that value with the Boolean kernel and
using strict \(L^s\)-norm monotonicity, \(s=2p/(2p-1)<2\), gives

\[
 \iint|P_{f_m}|^{2p}
 \ge c_{p,W}2^{pm}\exp((\delta_p-o(1))m),\qquad \delta_p>0.
 \tag{2.3}
\]

Thus a viable Route-C input must be band-localized or genuinely joint with
\(H_Q\); the global fixed-\(p\) gate (C1) is unavailable. This obstruction
holds for fixed \(p>1\) and fixed \(W\); it asserts no uniformity as
\(p\to1\) or \(W\) grows. The elementary fourth moment (2.1) has exponential
base \(6^m\), and one-sided class sieves do not reduce that base; centered
class dispersion remains the arithmetic gap.

## 3. Route-A and Route-B interface results

**PROVED.** `ENDGAME_CODEX_A_ROUTEA.md` fixes the opposite-class
normalization. For \(q=2^r\),

\[
 \sum_{a\bmod q\atop a\ {\rm odd}}|P(a/q+\beta)|^2
 =\frac q2\sum_{u\bmod q/2}|S_u(\beta)-S_{u+q/2}(\beta)|^2
 =2\sum_{\chi\ {\rm primitive}\ (q)}|T_\chi(\beta)|^2,
 \tag{3.1}
\]

for every odd-supported coefficient sequence. This is the full top-bit Walsh
block of \(2^{r-2}\) modes, whereas native \(s=2\) has only \(r-2\) modes.
At the natural grid \(q=2^{t+1}\) for \(C=\{i,t\}\), retaining a native label
shift produces a unitary off-diagonal character matrix and
\(v_2(h_Q)<t\), so its native \(s=2\) diagonal is zero.
Pointwise Vaughan yields only
\(X^{o(1)}(X^2+X^{8/5+\alpha}+X^{1+2\alpha})\); thus it gives no
natural-radius proportional-depth power saving. Route A closes 0% of T1--T5.

**PROVED.** `ENDGAME_CODEX_B_ROUTEB.md` establishes the native vertex
decomposition with its correct multiplicities and the new incidence consequence

\[
       \sum_{Q\in\mathcal Q_m}S_2(h_Q)^2\ll m^4.
 \tag{3.2}
\]

Together with \(r_m(h)\le3\), this gives only bounded normalized grouped RMS,
not vanishing RMS. The exact bounded witness
\(w_3=\chi_3\circ\iota_d\) satisfies

\[
       V_2(w_3)/m^4\longrightarrow 1/1536,
       \qquad D_2(w_3)/m^4\longrightarrow 1/1536.
 \tag{3.3}
\]

Deleting all repeated-shift labels changes \(D_2(w_3)\) by only \(O(m^3)\),
so the density-one unique-shift subfamily retains the same limit. Therefore
fixed-\(W\) support/centering, near-Sidon multiplicity, and divisor incidence
alone cannot prove a positive-density T4 slice. Route B also closes 0% of
T1--T5.

## 4. Final fail-closed ledger

| Claim | Status |
|---|---|
| T3 high-amplitude slice \(|H_Q|>(18166889563441/10^{14})m^2\) | **PROVED** |
| T1 proportional-depth, polynomially many narrow pockets | **PROVED** from cited audited inputs |
| Global fixed-\(p>1\) moment gate for the collared prime field | **REFUTED** |
| Positive Haar-/label-density subfamily of the newly analyzed open pieces | **GAP; 0%** |
| Full T1, T2, T3, T4, or T5 | **GAP; 0/5** |
| Lemma R / Erdős problem #9 | **GAP** |

Exact checkers run on 2026-07-21:

* `ENDGAME_CODEX_C_check_routec.py`: ALL EXACT CHECKS PASS;
* `ENDGAME_CODEX_B_check_routeb.py`: vertex, Euler-factor, and mod-3 checks PASS;
* `ENDGAME_GPT4_check_route_a_identity.py`: 15,629 assertions PASS;
* `ENDGAME_CODEX_ROOT_check_bessel.py`: all rational Bessel checks PASS.
* `ENDGAME_GPT5_check_route_c.py`: all Bessel and carry-free profile checks PASS.
* `ENDGAME_CODEX_ROOT_check_sharp_cutoff.py`: all exact cutoff checks PASS.
* `ENDGAME_GPTCB_check_c4_cutoff.py`: near-optimal exact cutoff checks PASS.
