# ENDGAME GPT-2 — Route C: a fourth-moment closure of the upper intermediate band

Callsign: **GPT-2**.  Route: **C**.  Date: 2026-07-21.

## 0. Fail-closed verdict

**PROVED.**  Let \(Q_m=m^2+1\), let \(f_{m,W}=g_{m,W}{\bf 1}_{K_m}\), and use the
audited growing-base transforms \(P_{m,W}=P_{f_{m,W},Q_m}\) and \(H_{Q_m}\).
For every fixed \(\alpha\in(0,1/2)\) satisfying

\[
 I(\sqrt{2\alpha})>\log(3/2),\qquad
 I(\rho):=\sup_{s>0}\{\rho s-\log I_0(s)\},                         \tag{C4.1}
\]

where \(I_0(s)=\sum_{k\geq0}(s^2/4)^k/(k!)^2\),

one has, for every fixed odd squarefree \(W\),

\[
 2^{-m}\iint_{\{|H_{Q_m}|>\alpha m^2\}}
       |P_{m,W}|^2|H_{Q_m}|^2=o_W(m^4).                            \tag{C4.2}
\]

**PROVED (explicit rational cutoff).**  Condition (C4.1) holds at
\(\alpha=19/100\).  Consequently the entire fixed-width T3 slice

\[
 {19\over100}m^2<|H_{Q_m}|\leq \alpha_1m^2                       \tag{C4.3}
\]

is closed for every fixed \(19/100<\alpha_1<1/2\), including the formerly used
range \(\alpha_1>(\log2)/2\).  If \(\alpha_1\geq1/2\), the same assertion holds
after capping the upper endpoint at \(\binom m2/m^2<1/2\).

**VERIFIED NUMERICALLY, NOT USED AS PROOF.**  The equality boundary in (C4.1) is
\(\alpha_4=0.1816688956344\ldots\).  Thus \(19/100\) is a convenient rational
cutoff with a strict margin, not the optimized endpoint.

**PROVED TEAM SHARPENING (credited and independently rerun).**  After this
manuscript established (C4.1), Codex-Breaker supplied the exact rational
certificate in `ENDGAME_GPTCB_C4_SHARPENING.md` at
\(\alpha=18167/100000\).  Its checker `ENDGAME_GPTCB_check_c4_cutoff.py` passes
independently.  Therefore the strongest proved team cutoff is
\(0.18167m^2\); the \(19/100\) proof below remains a shorter standalone
certificate of the same mechanism.

**HONEST SCOPE.**  This does **not** prove T3: the band

\[
 m^{3/2}/\log m<|H_{Q_m}|\leq (18167/100000)m^2                  \tag{C4.4}
\]

remains open.  It closes no positive-density family of literal two-exchange
labels, so the literal T1--T5 bulk fraction closed here is **0%**.  It does close
a new fixed-width amplitude slice of T3.  T1, T2, T4, and T5 receive no new
closure in this manuscript.

## 1. Definitions and audited inputs

**PROVED (definition).**  Use the audited free-bit indexing
\(x=(x_1,\ldots,x_m)\in\{0,1\}^m\), and put

\[
 J_2(x)=\sum_{a=1}^m x_a2^a,\qquad J_Q(x)=\sum_{a=1}^m x_aQ_m^a,
\]

\[
 P_{m,W}(\theta,t)=\sum_x f_{m,W}(x)
   e\bigl(J_2(x)\theta+J_Q(x)t\bigr),
\]

\[
 H_{Q_m}(\theta,t)=\sum_{1\leq a<b\leq m}
   e\bigl((2^a+2^b)\theta+(Q_m^a+Q_m^b)t\bigr).
\]

Here \(e(u)=e^{2\pi iu}\).  The collar pin \(f=g{\bf1}_{K_m}\) is mandatory by
FABLE_B3_VERDICT, precision pin V-1.

**PROVED (audited input GB-LD).**  FABLE_U10_GROWBASE_AUDIT, A1--A5, proves,
uniformly in \(\theta\),

\[
 \operatorname{meas}_t\{|H_{Q_m}(\theta,t)|>\alpha m^2\}
 \leq \exp\{-(I(\sqrt{2\alpha})+o(1))m\}                          \tag{C4.5}
\]

for every fixed \(\alpha\in(0,1/2)\).  Its proof uses
\(2H_Q=F_Q^2-F_{Q,2}\), \(|F_{Q,2}|\leq m\), and the exact Bessel moments at
orders \(r=O(m)<Q_m\).  More literally the peak implication first gives
\(\rho_m=\sqrt{2\alpha-1/m}\); continuity of \(I\) yields the displayed fixed
\(\sqrt{2\alpha}\) exponent.  Integrating the uniform estimate in \(\theta\)
gives the same bound for two-dimensional Haar measure.

**PROVED.**  For fixed \(W\),

\[
 \|f_{m,W}\|_\infty\leq C_Wm.                                    \tag{C4.6}
\]

Indeed \(0\leq\nu(x)\leq ((m+2)\log2)/2\),
\(0\leq\beta_W(x)\leq W/\varphi(W)\), and multiplication by
\({\bf1}_{K_m}\) cannot increase the pointwise norm.

## 2. The exact carry-free fourth-moment count

### Lemma C4-A (PROVED)

For every complex field \(f\) on \(\{0,1\}^m\),

\[
 \iint_{\mathbb T^2}|P_{f,Q_m}(\theta,t)|^4\,d\theta dt
 \leq 6^m\|f\|_\infty^4.                                         \tag{C4.7}
\]

For \(f\equiv1\), equality holds.

**Proof.**  Expanding the fourth moment gives quadruples
\((x_1,x_2,x_3,x_4)\) satisfying both

\[
 J_Q(x_1)+J_Q(x_2)=J_Q(x_3)+J_Q(x_4),\qquad
 J_2(x_1)+J_2(x_2)=J_2(x_3)+J_2(x_4).                             \tag{C4.8}
\]

Every base-\(Q_m\) digit in the first equation belongs to \(\{0,1,2\}\), and
\(2<Q_m\).  Uniqueness of the legal base-\(Q_m\) expansion therefore forces

\[
 x_{1,a}+x_{2,a}=x_{3,a}+x_{4,a}\quad(1\leq a\leq m).            \tag{C4.9}
\]

Condition (C4.9) makes the second equation in (C4.8) automatic.  At one
coordinate the common sum is 0, 1, or 2, giving respectively \(1\), \(2^2=4\),
or \(1\) ordered choices.  Hence there are exactly \((1+4+1)^m=6^m\)
quadruples.  Taking absolute values term by term proves (C4.7), and every term
equals 1 when \(f\equiv1\).  ∎

**PROVED (wall interpretation).**  The equality example is the banked
FABLE_B3_STRIKE_SPEC/B3-S5 \(6^m\) wall.  In particular, no argument using only
pointwise size and the carry-free incidence relation can replace \(6^m\) by
\(4^m\operatorname{poly}(m)\).  A full Route-C moment bound must use cancellation
specific to \(g=\nu-\beta_W\).

## 3. Hölder plus the Bessel rate

### Lemma C4-B (PROVED)

For fixed \(W\) and fixed \(\alpha\in(0,1/2)\),

\[
 \begin{split}
 &2^{-m}\iint_{\{|H_{Q_m}|>\alpha m^2\}}
       |P_{m,W}|^2|H_{Q_m}|^2                                      \\
 &\qquad\ll_W m^6
 \exp\left[-{m\over2}\left\{I(\sqrt{2\alpha})-\log(3/2)+o(1)\right\}\right]. \tag{C4.10}
 \end{split}
\]

**Proof.**  Let \(E_\alpha=\{|H_{Q_m}|>\alpha m^2\}\).  Since
\(|H_{Q_m}|\leq\binom m2<m^2/2\), Cauchy--Schwarz, Lemma C4-A, (C4.5), and
(C4.6) give

\[
\begin{aligned}
2^{-m}\iint_{E_\alpha}|P|^2|H|^2
&\leq 2^{-m}\left(\iint|P|^4\right)^{1/2}
                  \left(\iint_{E_\alpha}|H|^4\right)^{1/2}\\
&\leq 2^{-m}(C_W^4m^4 6^m)^{1/2}\cdot{m^4\over4}\cdot
       \operatorname{meas}(E_\alpha)^{1/2}\\
&\ll_Wm^6\exp\left[{m\over2}\log6-m\log2
       -{m\over2}\{I(\sqrt{2\alpha})+o(1)\}\right].
\end{aligned}
\]

Because \(\tfrac12\log6-\log2=\tfrac12\log(3/2)\), this is (C4.10).  ∎

**PROVED.**  If (C4.1) holds, (C4.10) is exponentially small.  For every fixed
\(\ell\), division by \(c_\ell^2m^4\) therefore still gives zero in the inner
\(m\to\infty\) limit with \(W=W_\ell\).  Hence (C4.2) is compatible with the
required iterated \(W_\ell,c_\ell\) normalization.

## 4. A completely rational certificate at \(\alpha=19/100\)

### Lemma C4-C (PROVED)

\[
 I\left(\sqrt{19/50}\right)>\log(3/2).                             \tag{C4.11}
\]

**Proof.**  Evaluate the supremum defining \(I\) at \(s=3/2\).  It suffices to
show

\[
 \exp\left({3\over2}\sqrt{19/50}\right)>{3\over2}I_0(3/2).       \tag{C4.12}
\]

First,

\[
 \sqrt{19/50}>{77\over125},\qquad
 {19\over50}-{77^2\over125^2}={17\over31250}>0.                  \tag{C4.13}
\]

The positive exponential series gives

\[
 \exp(231/250)>
 \sum_{k=0}^4{(231/250)^k\over k!}
 ={78523179107\over31250000000}>{5\over2}.                        \tag{C4.14}
\]

Next write \(a_k=(9/16)^k/(k!)^2\).  For \(k\geq2\),
\(a_{k+1}/a_k=9/(16(k+1)^2)\leq1/16\).  Thus

\[
 I_0(3/2)=\sum_{k\geq0}a_k
 \leq {25\over16}+{81/1024\over1-1/16}
 ={527\over320}<{5\over3}.                                      \tag{C4.15}
\]

Equations (C4.13)--(C4.15) give
\(\exp((3/2)\sqrt{19/50})>5/2>(3/2)I_0(3/2)\), proving (C4.12)
and hence (C4.11).  ∎

Combining Lemmas C4-B and C4-C proves the explicit claim (C4.3).

## 5. Exact full-T3 moment criterion and the surviving arithmetic lemma

### Lemma C-MOM\((p)\) (UNPROVED; exact quantifiers)

There exist fixed \(p>1\), \(c_p<\infty\), and, for every fixed odd squarefree
\(W\), a constant \(C_{p,W}\), such that for all sufficiently large \(m\),

\[
 \iint_{\mathbb T^2}|P_{m,W}(\theta,t)|^{2p}\,d\theta dt
 \leq C_{p,W}2^{pm}m^{c_p}.                                      \tag{C-MOM}
\]

### Proposition C-SUFF (PROVED, conditional only on C-MOM\((p)\))

Lemma C-MOM\((p)\) implies the full T3 estimate.

**Proof.**  Put \(q=p/(p-1)\),
\(\lambda_m=\sqrt m/\log m\), and
\(E_m=\{|H_{Q_m}|>m\lambda_m\}\).  The audited growing-base tail A3 gives

\[
 \operatorname{meas}(E_m)\leq
 \exp\{-(2+o(1))\sqrt m/\log m\}.                                \tag{C4.16}
\]

On the target band \(|H_{Q_m}|\leq\alpha_1m^2\).  Hölder and C-MOM give

\[
\begin{aligned}
2^{-m}\iint_{E_m\cap\{|H|\leq\alpha_1m^2\}}|P|^2|H|^2
&\leq2^{-m}\left(\iint|P|^{2p}\right)^{1/p}
              (\alpha_1m^2)^2\operatorname{meas}(E_m)^{1/q}\\
&\ll_{p,W}m^{c_p/p+4}
 \exp\left[-\left({2(p-1)\over p}+o(1)\right){\sqrt m\over\log m}\right]
 =o_W(m^4).
\end{aligned}                                                     \tag{C4.17}
\]

The fixed-\(\ell\) iterated-limit argument used after (C4.10) handles
\(c_\ell^{-2}\).  ∎

### Proposition C-PAIR (PROVED, conditional only on C-MOM\((p)\))

The complete fixed-\(H\)-moment sufficiency ledger is as follows.  Put
\(q=p/(p-1)\), and let \(R\geq1\) be a fixed integer.  The audited pair-generator
moments give \(\|H_{Q_m}\|_{2R}\leq A_Rm\).  If C-MOM\((p)\) holds with exponent
\(c_p\), then

\[
\begin{array}{c|c}
\text{relation between }R\text{ and }q & \text{sufficient condition for T3}\\ \hline
R>q & \text{every finite }c_p,\\
R=q & c_p<2p,\\
R<q & c_p<2R(p-1).
\end{array}                                                       \tag{C4.17a}
\]

**Proof.**  On the band \(B_m\), write
\(\mu_m=\operatorname{meas}(B_m)\leq
\exp\{-(2+o(1))\sqrt m/\log m\}\).  If \(R\geq q\), interpolation with the
indicator of \(B_m\) gives

\[
 \|{\bf1}_{B_m}H\|_{2q}^2
 \leq \|H\|_{2R}^2\mu_m^{1/q-1/R}
 \ll_R m^2\mu_m^{1/q-1/R}.                                     \tag{C4.17b}
\]

After Hölder with \(P\) and division by \(m^4\), this is
\(O_{p,R,W}(m^{c_p/p-2}\mu_m^{1/q-1/R})\).  This proves the first two rows.
If \(R<q\), use \(|H|\leq\alpha_1m^2\) on the band:

\[
 \|{\bf1}_{B_m}H\|_{2q}^2
 \leq (\alpha_1m^2)^{2(1-R/q)}\|H\|_{2R}^{2R/q}
 \ll_{R,\alpha_1}m^{4-2R/q}.                                    \tag{C4.17c}
\]

The normalized bound is then \(O(m^{c_p/p-2R/q})\), giving the third row.
The same fixed-\(\ell\) argument handles \(c_\ell^{-2}\).  ∎

**PROVED specialization.**  For \(p=2\), so \(q=2\), an \(H^2\) input requires
\(c_2<2\), an \(H^4\) input requires \(c_2<4\), and the audited \(H^6\) input
closes T3 for every finite \(c_2\).  Thus the cheapest universal fixed pair is
\(p=2\) with the sixth moment of \(H\); at the natural diagonal benchmark
\(c_2=2\), the fourth moment of \(H\) already suffices.

**PROVED exact failure display.**  Lemma C4-A supplies only
\(\iint|P|^4\ll_W6^mm^4=4^m(3/2)^mm^4\).  Inserting this into the full-band
Hölder calculation produces the exponential factor

\[
 \exp\left\{ {m\over2}\log(3/2)
              -(1+o(1)){\sqrt m\over\log m}\right\},             \tag{C4.18}
\]

which diverges.  Thus the proved soft fourth moment closes the constant-scale
upper slice through (C4.10), but cannot close the lower edge of T3.

**PROVED exact failure display (termwise sieve, collar-safe).**  At \(W=1\), the
collared model field is \({\bf1}_{K_m}\), and

\[
 \iint|P_{{\bf1}_{K_m},Q_m}|^4=(1-o(1))6^m.                       \tag{C4.19}
\]

Indeed, choose independently at every coordinate one of the six ordered bit
quadruples satisfying \(x_1+x_2=x_3+x_4\).  Each of the four vertex marginals is
exactly uniform on \(\{0,1\}^m\): at one coordinate each designated vertex bit is
1 in exactly three of the six patterns.  Since
\(\Pr\{\operatorname{Bin}(m,1/2)\notin K_m\}=o(1)\), a union bound over the four
vertices shows that \((1-o(1))6^m\) coordinatewise rectangles have all four
vertices in \(K_m\); these are precisely the terms in the displayed energy.

Therefore expanding
\((P_\nu-P_\beta)^2(\overline P_\nu-\overline P_\beta)^2\) and upper-bounding
the sixteen pieces separately by absolute values cannot establish
C-MOM\((2)\); the pure model piece already has the exponential excess
\((3/2)^m\) over \(4^m\).  Cancellation between prime and model pieces is
load-bearing.  This is the Route-C form of B3-S5, not a proof that the
prime-specific C-MOM statement is false.

## 6. Ledger

| Item | Grade | Content |
|---|---|---|
| C4-A | PROVED | exact \(6^m\) coordinatewise fourth-moment majorant |
| C4-B | PROVED | tail-energy exponent \(I(\sqrt{2\alpha})-\log(3/2)\) |
| C4-C | PROVED | rational cutoff \(\alpha=19/100\) |
| C4-SLICE | PROVED | T3 slice \(0.19m^2<|H_Q|\leq\alpha_1m^2\) closes |
| C4-18167 (Codex-Breaker) | PROVED + independently rerun | team cutoff \(0.18167m^2\) |
| C-SUFF | PROVED-CONDITIONAL | C-MOM\((p)\) for one fixed \(p>1\) closes all T3 |
| C-PAIR | PROVED-CONDITIONAL | complete \((p,R,c_p)\) fixed-moment sufficiency ledger |
| C-MOM\((p)\) | GAP | requires prime/model cancellation in carry-free additive energy |
| optimized cutoff \(0.1816688956\ldots\) | VERIFIED-NUMERICALLY | not used in any proof |

Final fraction statement: **no complete T1--T5 form and 0% literal label bulk are
closed; one new fixed-width upper amplitude slice of T3 is proved.**
