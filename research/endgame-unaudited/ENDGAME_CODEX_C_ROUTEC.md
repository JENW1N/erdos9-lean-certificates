# ENDGAME_CODEX_C_ROUTEC — normalized Route-C moment frontier

Date: 2026-07-21. Callsign: Codex-C. Route: C (growing-base carry-free T3).

Grades used below are **PROVED / CITED / CONDITIONAL / GAP**.  The audited inputs are
`FABLE_U10_GROWBASE_AUDIT.md` A1--A5/A7 and `FABLE_B3_VERDICT.md` V-1.  In particular,
the field is always the collared field

\[
        f_m=g_{W,m}{\bf 1}_{K_m};
\]

using the uncollared field would violate V-1.  All limits below have fixed odd
squarefree \(W\) first; hence an \(o_W(m^4)\) term survives the later
\(c_\ell^{-2}\) division in the audited iterated-limit order.

## 1. Exact setup and the master Hölder inequality

Put \(X=2^m\), \(Q=m^2+1\),

\[
\begin{aligned}
 J_2(x)&=\sum_{a=1}^m x_a2^a,&J_Q(x)&=\sum_{a=1}^m x_aQ^a,\\
 P_f(\theta,t)&=\sum_{x\in\{0,1\}^m}f_m(x)
 e(J_2(x)\theta+J_Q(x)t),
\end{aligned}
\]

and let \(H_Q\) be the audited two-marker generator

\[
 H_Q(\theta,t)=\sum_{A\in {[m]\choose2}}
 e\!\left(\sum_{a\in A}2^a\theta+\sum_{a\in A}Q^at\right).
\]

The T3 band is

\[
 \mathcal B_m(\alpha)=\left\{\frac{m^{3/2}}{\log m}<|H_Q|\leq \alpha m^2\right\}.
\]

Its target mass is

\[
 \mathcal T_m(\mathcal B)=X^{-1}\iint_{\mathcal B}|P_f|^2|H_Q|^2.
 \tag{1.1}
\]

For \(p>1\), put \(q=p/(p-1)\), and define

\[
 M_p(P)=\iint_{\mathbb T^2}|P_f|^{2p},\qquad
 M_R(H)=\iint_{\mathbb T^2}|H_Q|^{2R}.
\]

For every real \(R\geq q\), two applications of Hölder give the exact master bound

\[
 \boxed{
 \mathcal T_m(\mathcal B)
 \leq X^{-1}M_p(P)^{1/p}M_R(H)^{1/R}
       |\mathcal B|^{\,1/q-1/R}.}
 \tag{1.2}
\]

Indeed, first split \(|P_f|^2\) and \(|H_Q|^2{\bf1}_{\mathcal B}\) with exponents
\(p,q\).  Then
\(\int_{\mathcal B}|H_Q|^{2q}\leq
 |\mathcal B|^{1-q/R}M_R(H)^{q/R}\).  No independence is asserted or needed.

The audited growing-base estimates imply, for each fixed integer \(R\),

\[
 M_R(H)^{1/R}\ll_R m^2,
 \qquad
 |\mathcal B_m(\alpha)|\leq
 \exp\!\left(-(2+o(1))\frac{\sqrt m}{\log m}\right).
 \tag{1.3}
\]

The first statement follows from A2,
\(\|H_Q\|_{2R}\ll_R m\); the second is A3 at
\(\lambda=\sqrt m/\log m\).

Suppose more generally that, for a fixed \(p>1\),

\[
 M_p(P)\leq 2^{a_pm}m^{c_p+o(1)}.                 \tag{1.4}
\]

Inserting (1.3)--(1.4) into (1.2), and dividing by \(m^4\), gives

\[
 \log\frac{\mathcal T_m(\mathcal B)}{m^4}
 \leq \left(\frac{a_p}{p}-1\right)m\log2
 -\left(\frac1q-\frac1R\right)(2+o(1))\frac{\sqrt m}{\log m}
 +\left(\frac{c_p}{p}-2+o(1)\right)\log m.
 \tag{1.5}
\]

This is the normalized frontier:

* if an available \(H\)-moment has \(R>q\), then \(a_p<p\) closes exponentially and
  \(a_p=p\) also closes, because the band tail beats every power of \(m\);
* if only the endpoint moment \(R=q\) is used, then at \(a_p=p\) the exact polynomial
  condition is \(c_p<2p\);
* a fixed defect \(a_p>p\) creates a positive linear-in-\(m\) term which the
  subexponential full-band tail cannot pay.

Thus it is the \(2^m\)-exponent, not the polynomial \(m\)-exponent, that is binding
once one uses any audited \(H\)-moment strictly above the conjugate order.

### Conditional Lemma C1 (full T3 moment gate)

**CONDITIONAL.** Fix an odd squarefree \(W\).  Suppose there are a fixed \(p>1\) and
a finite \(c_p\) such that the V-1-collared prime transform satisfies

\[
       \iint_{\mathbb T^2}|P_{g_W{\bf1}_{K_m}}|^{2p}
       \ll_{W,p}2^{pm}m^{c_p}.                    \tag{C1}
\]

Then, for every fixed \(\alpha<1/2\),

\[
 2^{-m}\iint_{\mathcal B_m(\alpha)}|P_f|^2|H_Q|^2=o_W(m^4).
 \tag{C2}
\]

Consequently the full T3 intermediate band closes (and hence its audited A7
assembly gives the upper side of Lemma R).  **Proof conditional on (C1):** choose
one fixed integer \(R>p/(p-1)\) in (1.2) and use (1.3).  The resulting bound is
\(m^{c_p/p+2}\exp(-c_{p,R}\sqrt m/\log m)=o(m^4)\).  This proves (C2).  The only
unproved sentence in the lemma is hypothesis (C1).

## 2. The cheapest carry-free fourth moment and its exact obstruction

Because \(Q>2\), base-\(Q\) uniqueness in the fourth-moment expansion gives the
following exact identity for every complex field \(f\):

\[
 M_2(P)=\sum_{\sigma\in\{0,1,2\}^m}|C_\sigma(f)|^2,
 \qquad
 C_\sigma(f)=\sum_{x+y=\sigma}f(x)f(y).           \tag{2.1}
\]

The auxiliary equality forces \(x_1+x_2=x_3+x_4=\sigma\) coordinatewise; then the
binary phase cancels automatically.  This is **PROVED** and is the precise
carry-free prime additive energy.

Let \(k(\sigma)=|\{a:\sigma_a=1\}|\).  There are exactly \(2^{k(\sigma)}\) ordered
pairs \((x,y)\) in the class.  Since \(|f_m|\ll_Wm\),

\[
 |C_\sigma(f)|\ll_Wm^2 2^{k(\sigma)},
\]

and hence

\[
 \boxed{M_2(P)\ll_Wm^4\sum_\sigma4^{k(\sigma)}
       =m^4 6^m.}                                 \tag{2.2}
\]

The last equality is coordinatewise: the symbols \(0,2\) contribute \(1+1\), and
the symbol \(1\) contributes \(4\).  Thus the cheapest estimate has

\[
 a_2=\log_2 6=2+\log_2(3/2),                      \tag{2.3}
\]

whereas the full-band gate is \(a_2\leq2\).  Its sharp exponential deficit is
therefore the factor \((3/2)^m\) before taking the square root in Hölder.

### Why the cited Selberg upper sieve does not change (2.3)

There are \({m\choose k}2^{m-k}\) classes with \(k(\sigma)=k\).  Their contribution
to the elementary bound is

\[
 {m\choose k}2^{m-k}4^k,
\]

whose binomial mass is concentrated at \(k=2m/3+O(\sqrt m)\).

Ford's general two-linear-form Selberg upper bound, cited and sighted in
`FABLE_B2_D1_AUDIT.md` section 1, may be applied after dropping the digit-class
restriction to count the ambient pairs \(n,N_\sigma-n\).  After restoring the two
logarithmic prime weights it gives at best
\(X\exp(o(m))\) per class.  The elementary class-size bound is
\(m^2 2^k\).  At the dominant value \(k=2m/3+O(\sqrt m)\),
\(m^22^k\ll X\), so the interval sieve is strictly worse.  It can improve only
\(k\geq m-O(\log m)\); all such classes together contribute at most
\(4^m\exp(o(m))\), exponentially below \(6^m\).

Even an ideal upper-bound sieve internal to each Boolean class would only replace
\(m^22^k\) by \(2^k m^{O(1)}\), leaving the same base \(6\) after squaring and
summing.  For the centered field \(g=\nu-\beta_W\), beating base \(6\) therefore
requires cancellation in \(C_\sigma(g)\) over most classes.  A one-sided prime-pair
upper bound supplies no such cancellation; this is precisely a family dispersion
input, not a cheaper sieve estimate.  This paragraph is a **method obstruction**,
not a lower bound for the actual prime transform.

For comparison, at integer order \(r\geq2\) the corresponding pointwise coefficient
bound gives the carry-free base

\[
       {2r\choose r}^{m},                          \tag{2.4}
\]

because one coordinate has \(\sum_j{r\choose j}^2={2r\choose r}\) solutions.
The high-tail rate it must pay is

\[
 \Delta_r=\frac{\log{2r\choose r}-r\log2}{r-1}.   \tag{2.5}
\]

Since \({2r\choose r}\geq2\,3^{r-1}\) (equality at \(r=2\), followed by successive
ratios \(4-2/(r+1)>3\)), \(\Delta_r\geq\log(3/2)\), strictly for \(r>2\).  Thus the
fourth moment is the cheapest integer rung.  Interpolating the exact \(L^2\) bound
with (2.2) shows that every fractional \(1<p\leq2\) has the same high-tail threshold
\(\log(3/2)\); fractionalization does not improve it.

## 3. A proved positive-width T3 amplitude slice

Although (2.2) misses the full-band gate, it closes a strictly larger high-amplitude
region than the previously banked sup-norm argument.

Define the Bessel rate

\[
 I(\rho)=\sup_{s>0}\{\rho s-\log I_0(s)\}.
\]

Audited A5 and \(2H_Q=F_Q^2-F_{Q,2}\), \(|F_{Q,2}|\leq m\), give

\[
 \left|\{|H_Q|>\alpha m^2\}\right|
 \leq \exp\left(-(I(\sqrt{2\alpha})+o(1))m\right). \tag{3.1}
\]

Combining (2.2), \(|H_Q|\leq {m\choose2}<m^2/2\), and Hölder with \(p=q=2\)
gives

\[
\begin{aligned}
 2^{-m}\iint_{|H_Q|>\alpha m^2}|P_f|^2|H_Q|^2
 &\ll_W m^6
 \exp\left(\frac{\log(3/2)-I(\sqrt{2\alpha})+o(1)}2m\right).
                                                        \tag{3.2}
\end{aligned}
\]

Therefore the high region is \(o_W(m^4)\) whenever

\[
             I(\sqrt{2\alpha})>\log(3/2).          \tag{3.3}
\]

This criterion is **PROVED**.  Its numerical root is
\(\alpha_\dagger\approx0.1816688956\); that decimal is only a numerical location,
not used as proof.

### Exact rational certificate at \(\alpha=91/500=0.182\)

Put \(\rho_0=6033/10000\) and \(s_0=3/2\).  Exact arithmetic gives

\[
 \frac{91}{250}-\rho_0^2=\frac{2911}{10^8}>0,
\]

so \(\rho_0<\sqrt{2\alpha}\).  From
\(I_0(3/2)=\sum_{j\geq0}(9/16)^j/(j!)^2\), the ratio of successive terms after
\(j=2\) is at most \(1/16\); hence

\[
 I_0(3/2)<1+\frac9{16}+\frac{81}{1024}+\frac1{15}\frac{81}{1024}
 =\frac{527}{320}.                                  \tag{3.4}
\]

Also \(\rho_0s_0=18099/20000\), and the positive exponential series gives

\[
 e^{18099/20000}>
 \sum_{j=0}^{5}\frac{(18099/20000)^j}{j!}
 =\frac{316279618550431464696833}{128000000000000000000000}
 >\frac{1581}{640}.                                 \tag{3.5}
\]

The final strict comparison has exact positive difference

\[
 \frac{79618550431464696833}{128000000000000000000000}.
\]

Equations (3.4)--(3.5) say
\(e^{\rho_0s_0}>(3/2)I_0(3/2)\), hence
\(I(\sqrt{2\alpha})\geq\rho_0s_0-\log I_0(3/2)>\log(3/2)\).
Thus (3.2) proves

\[
 \boxed{2^{-m}\iint_{|H_Q|>(91/500)m^2}|P_f|^2|H_Q|^2=o_W(m^4).} \tag{3.6}
\]

This is a genuine positive-width normalized-amplitude improvement: T3 may now be
localized to

\[
 \frac{m^{3/2}}{\log m}<|H_Q|\leq\frac{91}{500}m^2. \tag{3.7}
\]

It is not a positive-Haar-measure or positive-label-density theorem (the high slice
itself has exponentially small Haar measure), and it does not prove Lemma R.

## 4. Fail-closed ledger

1. **PROVED:** master inequality (1.2), exponent ledger (1.5), and the endpoint
   polynomial criterion \(c_p<2p\) when only \(R=q\) is used.
2. **CONDITIONAL:** Lemma C1.  A normalized prime moment with base exactly \(2^{pm}\)
   closes the entire intermediate band; no such \(p>1\) moment is currently proved.
3. **PROVED:** exact class identity (2.1) and elementary/carry-free bound
   \(M_2(P)\ll_Wm^46^m\).
4. **CITED + PROVED bookkeeping:** the admissible Selberg two-form upper bound affects
   only \(k=m-O(\log m)\) classes and cannot change the base-6 frontier.  A centered
   class-dispersion estimate remains a **GAP**.
5. **PROVED:** high-amplitude criterion (3.3) and exact rational cutoff (3.6).
6. **Scope:** a positive-width T3 amplitude slice is closed; literal positive label
   density closed here is 0%, the full T3 band and Lemma R remain **GAP**.

## 5. Subsequent global-moment obstruction

`ENDGAME_GPT5_ROUTE_C.md` subsequently proves that hypothesis (C1) is false
for the collared prime field for every fixed \(p>1\), even with an arbitrary
polynomial loss in \(m\). Thus Conditional Lemma C1 remains a correct logical
implication, but it cannot be discharged by a global moment of this form. Any
surviving Route-C estimate must instead be localized to the intermediate
\(H_Q\)-band or be genuinely joint in \(P_f\) and \(H_Q\).

The later exact certificate `ENDGAME_GPTCB_C4_SHARPENING.md` also improves
the endpoint in (3.6)--(3.7) from \(91/500\) to
\(18166889563441/10^{14}\). The proof
above remains an independent certificate for its stated, slightly smaller
removed region.
