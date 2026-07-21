# ENDGAME GPT-3 / MOMENT-BREAKER — Route C (T3)

Date: 2026-07-21.  Scope: adversarial audit of the growing-base
intermediate-band moment route.  The callsign used here is
**MOMENT-BREAKER** because several blackboard entries already use GPT-3 or
claim the generic Route-C moment calculation.

This manuscript does **not** edit the audited ledger or the blackboard.  It
uses the audited growing-base results in `FABLE_U10_GROWBASE_AUDIT.md`, the
carry-free lift setup in `FABLE_B3_LIFT_AUDIT.md`, the arithmetic-only walls
in `FABLE_U6_WALLS_AUDIT.md`, and the restriction-wall normalization in
`FABLE_U5_TOOLS_AUDIT.md`.

## 0. Fail-closed verdict

| item | verdict |
|---|---|
| Exact normalized Hölder implication from one fixed \(p>1\) global carry-free prime moment to T3 | **PROVED AS A CONDITIONAL CALCULATION** (Theorem 1) |
| Complete finite \((p,2r)\)-moment sufficiency ledger | **PROVED** (Theorem 2) |
| Cheapest formal pair: \(p=2\) and the sixth moment of \(H_Q\) | **PROVED as a conditional implication**, but its global prime fourth-moment antecedent is **FALSE** for the actual collared field |
| Exact fourth-moment rectangle decomposition; no growing-base carry exceptions | **PROVED** (Theorem 3) |
| Termwise/per-class positive-sieve route to the required fourth moment | **REFUTED AS A METHOD** by the exact \(6^m\) model census (Theorem 4); that census by itself does not refute the signed moment |
| Global bound \(\iint|P_{g,Q}|^{2p}\ll_{p,W}2^{pm}m^c\) for fixed \(p>1\) | **REFUTED FOR THE ACTUAL COLLARED FIELD** by the omitted-prime Fourier mode and carry-free reproducing kernel (Theorem 5, cross-checking GPT-5) |
| Band-localized or genuinely joint \((P,H_Q)\) moment on the surviving band | **GAP**; the modular obstruction does not refute this remaining doorway |
| Small-active-coordinate rectangle stratum \(|D|\le \rho m\), \(\rho<0.2270921952\) | **PROVED** to contribute \(o_W(4^m)\), but has asymptotic density zero and closes no part of T3 |
| Actual bound \(\iint|P_{g,Q}|^4\ll_W4^m m^C\) for some fixed \(C\) | **REFUTED** as the case \(p=2\) of Theorem 5 |
| Strongest rigorously closed Route-C upper slice | **PROVED/CROSS-CHECKED HERE:** \(|H_Q|>(18166889563441/10^{14})m^2\); the remaining band is \(m^{3/2}/\log m<|H_Q|\le(18166889563441/10^{14})m^2\) |
| Exact progress fraction | New normalized-amplitude width beyond the prior \(91/500\) cutoff is exactly \(33110436559/10^{14}\); literal-label bulk remains **0%**, and complete T1--T5 forms remain **0/5** |

T2/LIFT-HARD is not used.  Everything below concerns T3 and its exact
carry-free transform.  Only the upper side is at issue.

## 1. Setup and the strongest Hölder implication

Put \(N=2^m\), \(Q=Q_m=m^2+1\), and, for \(x\in\{0,1\}^m\),

\[
 J_2(x)=\sum_{a=1}^m x_a2^a,\qquad
 J_Q(x)=\sum_{a=1}^m x_aQ^a.
\]

The adjudicated pin V-1 is binding.  Put

\[
 f=f_{m,W}:=(\nu-\beta_W)1_{K_m},
\tag{1.0}
\]

and use this **collared** field throughout.  To keep the notation aligned
with the mission prompt, write \(P_{g,Q}\) as shorthand for the transform of
this \(f\), never for the uncollared field.  Define

\[
 P_{g,Q}(\theta,t)=\sum_x f(x)e\bigl(J_2(x)\theta+J_Q(x)t\bigr),
\]

and

\[
 H_Q(\theta,t)=\sum_{1\le a<b\le m}
 e\bigl((2^a+2^b)\theta+(Q^a+Q^b)t\bigr).
\]

Let

\[
 L_m=\frac{m^{3/2}}{\log m},\qquad U_m=\alpha m^2,
 \qquad
 \mathcal B_m=\{(\theta,t):L_m<|H_Q(\theta,t)|\le U_m\},
\tag{1.1}
\]

where \(\alpha>0\) is fixed.  The original audited assembly starts with
\(\alpha>\log 2/2\); the proved upper-amplitude closures below permit the
smaller replacement endpoint recorded in (6.1).  The audited growing-base tail is

\[
 \mu_m:=\operatorname{meas}(\mathcal B_m)
 \le \exp\!\left(-(2+o(1))\frac{\sqrt m}{\log m}\right).
\tag{1.2}
\]

The T3 quantity at fixed \(W\) is

\[
 \mathcal E_m(W):=
 N^{-1}\iint_{\mathcal B_m}|P_{g,Q}|^2|H_Q|^2.
\tag{1.3}
\]

The iterated target is

\[
 \lim_{\ell\to\infty}\frac1{c_\ell^2}
 \limsup_{m\to\infty}\frac{\mathcal E_m(W_\ell)}{m^4}=0.
\tag{T3}
\]

### Theorem 1 (formal fixed-prime-moment implication) — PROVED

Fix \(p>1\), and put \(q=p/(p-1)\).  Suppose that for every fixed \(W\)
there are finite constants \(C_{p,W}\) and \(c_{p,W}\) such that

\[
 \iint_{\mathbb T^2}|P_{g,Q}|^{2p}
 \le C_{p,W}N^p m^{c_{p,W}}.
\tag{PM}_{p,W}
\]

Then T3 holds.

**Proof.**  Hölder with exponents \(p,q\), followed only by the upper
endpoint in (1.1), gives

\[
\begin{aligned}
 \mathcal E_m(W)
 &\le N^{-1}
 \left(\iint|P_{g,Q}|^{2p}\right)^{1/p}
 \left(\iint_{\mathcal B_m}|H_Q|^{2q}\right)^{1/q}\\
 &\le N^{-1}
 \bigl(C_{p,W}N^pm^{c_{p,W}}\bigr)^{1/p}
 U_m^2\mu_m^{1/q}\\
 &\le C_{p,W}^{1/p}\alpha^2
 m^{4+c_{p,W}/p}
 \exp\!\left(-\left(\frac{2(p-1)}p+o(1)\right)
                   \frac{\sqrt m}{\log m}\right).
\tag{1.4}
\end{aligned}
\]

The factor \(N^{-1}\) cancels \((N^p)^{1/p}=N\) exactly.  The last
line is \(o_{p,W}(m^4)\), since its exponential beats every fixed power
of \(m\).  For each fixed \(\ell\), division by the fixed positive
number \(c_\ell^2\) preserves the zero inner limit.  The outer
\(\ell\)-limit is therefore zero.  \(\square\)

This is stronger than the informal statement that one must select a
particular finite \(H_Q\)-moment: the audited band measure plus
\(\|H_Q\|_\infty\le\binom m2<U_m/\alpha\) already suffices.  It does not
contradict W17-RIESZ: (PM) is precisely the non-soft arithmetic/spectral
input that the Riesz witness does not possess.  It is only a formal
implication: Theorem 5 below proves that (PM) is false for the actual
collared field for every fixed \(p>1\).  A band-localized or genuinely joint
replacement is not refuted by that theorem.

**Variable-\(p\) normalization.**  The same proof works for
\(p=p_m\downarrow1\), constants \(C_m,c_m\), exactly when the right side
below tends to \(+\infty\):

\[
 \frac{2(p_m-1)}{p_m}\frac{\sqrt m}{\log m}
 -\frac{c_m}{p_m}\log m-\frac1{p_m}\log C_m.
\tag{1.5}
\]

For bounded \(c_m,C_m\), it is enough that
\((p_m-1)\sqrt m/(\log m)^2\) stay above the corresponding constant
threshold; tending to infinity is a simple uniform sufficient condition.
No variable-\(p\) restriction estimate of this strength is claimed.

## 2. Exact \((p,H\hbox{-moment})\) ledger

The audited pair-generator estimate says that for every fixed integer
\(r\ge1\) (indeed whenever \(2r<Q\))

\[
 \|H_Q\|_{2r}
 \le \frac12((2r)!)^{1/(2r)}m
      +\frac12(r!)^{1/(2r)}\sqrt m
 \le C_rm.
\tag{2.1}
\]

Thus

\[
 \iint|H_Q|^{2r}\le C_r^{2r}m^{2r}.
\tag{2.2}
\]

### Theorem 2 (finite-pair classification) — PROVED

Assume (PM) with exponent \(c=c_{p,W}\), and let
\(q=p/(p-1)\).  With the audited exponent \(2r\) in (2.2), the following
are sufficient.

1. If \(r>q\), then **every finite \(c\)** suffices.  Indeed,

   \[
   \mathcal E_m(W)
   \le C_{p,W}^{1/p}C_r^2m^{2+c/p}
      \mu_m^{1/q-1/r}=o_W(m^4).
   \tag{2.3}
   \]

2. If \(r=q\), then \(c<2p\) suffices, because

   \[
   \mathcal E_m(W)\ll_{p,W}m^{2+c/p}=o(m^4).
   \tag{2.4}
   \]

3. If \(r<q\), use \(|H_Q|\le U_m\) to get

   \[
   \mathcal E_m(W)
   \ll_{p,r,W}m^{c/p+4-2r/q}.
   \tag{2.5}
   \]

   Hence \(c<2r(p-1)\) suffices.

At \(r=q\), the two polynomial conditions agree:
\(2r(p-1)=2p\).  Equality in (2.4) or (2.5) gives only
\(O(m^4)\), not the required little-oh, unless an additional vanishing
factor is supplied.

**Proof.**  The common first step is

\[
 \mathcal E_m(W)
 \le C_{p,W}^{1/p}m^{c/p}
 \|1_{\mathcal B_m}H_Q\|_{2q}^2.
\tag{2.6}
\]

For \(r\ge q\), Lyapunov/Hölder on a set of measure \(\mu_m\) gives

\[
 \|1_{\mathcal B_m}H_Q\|_{2q}^2
 \le \mu_m^{1/q-1/r}\|H_Q\|_{2r}^2,
\tag{2.7}
\]

which proves (2.3)--(2.4).  For \(r<q\),

\[
 \iint_{\mathcal B_m}|H_Q|^{2q}
 \le U_m^{2(q-r)}\iint|H_Q|^{2r};
\tag{2.8}
\]

raising to \(1/q\) gives the exponent
\(4(1-r/q)+2r/q=4-2r/q\), proving (2.5).  \(\square\)

There is also a measure-free lower-endpoint estimate for \(r\ge q\):

\[
 \mathcal E_m(W)
 \ll_{p,r,W}
 m^{c/p+3-r/q}(\log m)^{2(r/q-1)}.
\tag{2.9}
\]

It follows from \(|H_Q|>L_m\) and
\(|H_Q|^{2q}\le L_m^{-2(r-q)}|H_Q|^{2r}\).  Thus the
measure-free condition is

\[
 c<p+r(p-1).
\tag{2.10}
\]

The exponential-measure estimate (2.3) is stronger when \(r>q\).

### Cheapest concrete pairs

- \(p=2\), \(q=2\), and the **sixth** \(H_Q\)-moment (\(r=3\))
  closes T3 for any finite fourth-moment exponent \(c_2\):

  \[
  \mathcal E_m(W)
  \ll_W m^{2+c_2/2}
  \exp\!\left(-(1/3+o(1))\frac{\sqrt m}{\log m}\right).
  \tag{2.11}
  \]

- \(p=2\) and the **fourth** \(H_Q\)-moment (\(r=2\)) close T3
  whenever \(c_2<4\).  Here the carry-free identity is

  \[
  \iint|H_Q|^4
   =\binom m2+4m\binom{m-1}{2}+36\binom m4
   =(3/2)m^4+O(m^3).
  \tag{2.12}
  \]

- More generally, the smallest fixed integer \(r\) that makes (2.3)
  automatic is

  \[
  r_{\min}(p)=\lfloor p/(p-1)\rfloor+1.
  \tag{2.13}
  \]

All claims in this subsection are implications.  No prime moment (PM) is
silently assumed proved.

## 3. The cheapest formal arithmetic target: exact fourth-moment classes

For an arbitrary real or complex field \(f\) on the cube, define
\(P_{f,Q}\) as above.

### Theorem 3 (rectangle identity; no exceptional carry classes) — PROVED

For \(Q=m^2+1>2\),

\[
 \iint_{\mathbb T^2}|P_{f,Q}|^4
 =\sum_{s\in\{0,1,2\}^m}|C_s(f)|^2,
\tag{3.1}
\]

where

\[
 C_s(f)=\sum_{x+y=s}f(x)f(y).
\tag{3.2}
\]

If

\[
 D(s)=\{a:s_a=1\},\qquad
 u(s)=1_{\{a:s_a=2\}},
\tag{3.3}
\]

then

\[
 C_s(f)=\sum_{A\subseteq D(s)}
 f(u(s)+1_A)f(u(s)+1_{D(s)\setminus A}).
\tag{3.4}
\]

There are exactly

\[
 \binom mr2^{m-r}
\tag{3.5}
\]

classes with \(|D(s)|=r\).

**Proof.**  Expanding the fourth moment and integrating in \(t\)
imposes

\[
 J_Q(x_1)+J_Q(x_2)=J_Q(x_3)+J_Q(x_4).
\tag{3.6}
\]

Every base-\(Q\) digit on either side lies in \(\{0,1,2\}\), strictly
below \(Q\).  Uniqueness of legal base-\(Q\) expansions therefore makes
(3.6) equivalent to

\[
 x_1+x_2=x_3+x_4\quad\hbox{coordinatewise}.
\tag{3.7}
\]

This already forces equality of the binary sums, so the \(\theta\)
integral adds no condition.  Grouping by their common vector \(s\)
gives (3.1).  Formula (3.4) is the unique parameterization of pairs
with sum \(s\): both points contain \(u(s)\), and the coordinates of
\(D(s)\) are split between them.  Choosing \(D\), then choosing 0 or 2
on each of its \(m-r\) complementary coordinates, gives (3.5).
\(\square\)

Thus there are **no growing-base carry exceptions at \(p=2\)**.  The
only degeneracies of (3.7) are the two global pairings
\((x_1,x_2)=(x_3,x_4)\) and
\((x_1,x_2)=(x_4,x_3)\), whose union has size

\[
 2\cdot4^m-2^m.
\tag{3.8}
\]

All remaining

\[
 6^m-2\cdot4^m+2^m
\tag{3.9}
\]

solutions are genuine four-distinct-point rectangles.  Indeed, at one
coordinate exactly six \(0/1\)-quadruples satisfy
\(a+b=c+d\), hence there are \(6^m\) total.

Fixing \(x_2,x_4\) rewrites the arithmetic equation as

\[
 \iota(x_1)+\iota(x_2)=\iota(x_3)+\iota(x_4),
\qquad
 \iota(x_1)-\iota(x_3)=\iota(x_4)-\iota(x_2).
\tag{3.10}
\]

This is the advertised prime-pair solution-class form.  If
\(h=d_H(x_2,x_4)\), exactly \(m-h\) coordinates of \(x_1\) remain
free and the other \(h\) are forced.  A pair sieve may upper-bound the
positive prime-pair count in such a class, but (3.1) shows that T3
needs the **signed centered square** after all classes are assembled.

### Central layers do not remove the rectangle census — PROVED

For \(f=1_{K_m}\), the left side of (3.1) is

\[
 (1-O(m^{-2\eta_0+o(1)}))6^m.
\tag{3.11}
\]

To see this, choose independently at every coordinate one of the six
legal quadruples.  Each of the four marginal bits is Bernoulli\((1/2)\),
so each Hamming weight is \(\operatorname{Bin}(m,1/2)\).  Hoeffding at
the audited half-width \(\sqrt{\eta_0m\log m}\) (the fixed shift by 2
is absorbed in the \(o(1)\)) and a union bound over four vertices show
that only \(O(m^{-2\eta_0+o(1)})\) of the rectangles leave the layers.

## 4. Why the positive class sieve fails, and why global (PM) is impossible

### Theorem 4 (exact \(6^m\) obstruction) — PROVED METHOD REFUTATION

For the constant field \(f\equiv1\), (3.4) gives
\(C_s(1)=2^{|D(s)|}\).  Hence

\[
 \iint|P_{1,Q}|^4
 =\sum_{r=0}^m\binom mr2^{m-r}4^r
 =2^m(1+2)^m
 =6^m.
\tag{4.1}
\]

At \(W=1\), \(\beta_1\equiv1\).  On the mandatory collar the pure-model
field is \(1_{K_m}\), whose moment is
\((1-o(1))6^m\) by (3.11); without the collar it is exactly (4.1).
Thus the same exponential pure-model sector occurs in the expansion of the
fourth moment of \(f=(\nu-\beta_1)1_{K_m}\).  Consequently, any proof that expands the four
factors, takes absolute values (or merely replaces every signed sector
by a nonnegative sieve majorant), and then sums solution classes has a
term at least \(6^m\).  It cannot imply

\[
 \iint|P_{g,Q}|^4\ll 4^m m^C
\tag{4.2}
\]

for any fixed \(C\), because

\[
 \frac{6^m}{4^mm^C}=\frac{(3/2)^m}{m^C}\longrightarrow\infty.
\tag{4.3}
\]

The same obstruction survives the central layers by (3.11).

### The cheapest soft moment really is the fourth moment — PROVED

For every fixed integer \(k\ge2\), once \(Q>k\), the same digit argument
gives

\[
 \iint|P_{f,Q}|^{2k}
 \le \binom{2k}{k}^{m}\|f\|_\infty^{2k}.
\tag{4.4}
\]

Indeed, at one coordinate the common number \(j\) of ones on the two
\(k\)-tuples can be chosen in
\(\sum_{j=0}^k\binom kj^2=\binom{2k}{k}\) ways.  Equality holds for
\(f\equiv1\).  Combining (4.4) with a constant-amplitude Bessel tail
\(\mu\le e^{-(I+o(1))m}\), Hölder with \(p=k\), and the T3 normalization
closes that amplitude slice only when

\[
 I>R_k:=\frac{\log\binom{2k}{k}-k\log2}{k-1}.
\tag{4.5}
\]

The fourth moment minimizes this cost among all integer moments:

\[
 R_k\ge\log(3/2)=R_2.
\tag{4.6}
\]

To prove (4.6), note that
\(\binom{2(k+1)}{k+1}/\binom{2k}{k}=4-2/(k+1)\ge3\) for
\(k\ge1\).  Starting from \(\binom42=6\), induction gives
\(\binom{2k}{k}\ge2\cdot3^{k-1}=2^k(3/2)^{k-1}\), which is (4.6).

Nor does interpolation to a fractional \(1<p<2\) improve the soft
threshold.  Log-convexity of \(L^s\)-norms, (4.1), and
\(\iint|P_f|^2\le2^m\|f\|_\infty^2\) give

\[
 \iint|P_f|^{2p}
 \le \bigl(2^m\|f\|_\infty^2\bigr)^{2-p}
      \bigl(6^m\|f\|_\infty^4\bigr)^{p-1}.
\tag{4.7}
\]

After the \(2^{-m}\) normalization and the \(1/p\) root, its
exponential excess is
\((p-1)\log(3/2)/p\), while the Bessel tail contributes
\(-(p-1)I/p\).  The condition is again exactly
\(I>\log(3/2)\).  Thus the soft fourth-moment **rate threshold** is optimal
within the entire integer-moment family and its \(L^2\)-to-\(L^4\)
fractional interpolants.  This does not make GPT-2's first rational endpoint
\(0.19\) optimal; the exact certificates below move it close to the same
numerical rate boundary.  This coefficient-blind optimality also does not by
itself address an arithmetic moment of the stronger form (PM); Theorem 5
does.

### The sharpest audited rational fourth-moment cutoff — PROVED

The following certificate was found during the all-Route-C cross-check in
the strengthened `ENDGAME_GPTCB_C4_SHARPENING.md`; it is reproduced and
independently checked here.

Put

\[
 \alpha_0=\frac{18166889563441}{10^{14}},\qquad
 \rho_0=\frac{60277507518876}{10^{14}},\qquad
 s_0=\frac{152715676124304}{10^{14}}.
\tag{RC-cut-1}
\]

Then

\[
 2\alpha_0-\rho_0^2
 =\frac{2955406481039}{625000000000000000000000000}>0.
\tag{RC-cut-2}
\]

We next prove \(I(\rho_0)>\log(3/2)\) with exact rational
inequalities.  Put \(x=s_0^2/4\), \(y=s_0\rho_0\), and
\(t_k=x^k/(k!)^2\).  All ratios after \(t_9\) are at most \(x/100\).
Direct finite rational summation and cross multiplication give

\[
 I_0(s_0)
 \le \sum_{k=0}^{8}t_k+\frac{t_9}{1-x/100}
 <\frac{1673750511250158}{10^{15}}.
\tag{RC-cut-3}
\]

The positive exponential series similarly gives

\[
 e^{s_0\rho_0}>
 \sum_{k=0}^{15}\frac{y^k}{k!}
 >\frac{2510625766875247}{10^{15}}.
\tag{RC-cut-4}
\]

Finally,

\[
 \frac{2510625766875247}{10^{15}}
 -\frac32\frac{1673750511250158}{10^{15}}
 =\frac{1}{10^{14}}>0.
\tag{RC-cut-5}
\]

Equations (RC-cut-3)--(RC-cut-5) imply
\(e^{s_0\rho_0}>(3/2)I_0(s_0)\), hence

\[
 I(\rho_0)\ge s_0\rho_0-\log I_0(s_0)>\log(3/2).
\tag{RC-cut-6}
\]

By (RC-cut-2), for all sufficiently large \(m\) (the exact certificate gives
\(m\ge211476832039793\), which is harmless in an asymptotic limit),
\[
 \{|H_Q|>\alpha_0m^2\}\subset
 \{|F_Q|>\rho_0m\}.
\]
The audited Bessel estimate therefore bounds this set by
\(\exp(-(I(\rho_0)+o(1))m)\).  Cauchy--Schwarz, (4.4) with \(k=2\), and
\(\|f\|_\infty\ll_Wm\) now give

\[
\begin{aligned}
 2^{-m}\iint_{|H_Q|>\alpha_0m^2}|P_{f,Q}|^2|H_Q|^2
 &\ll_W m^6
 \exp\!\left(-\frac12
   (I(\rho_0)-\log(3/2)+o(1))m\right)\\
 &=o_W(1).
\end{aligned}
\tag{RC-cut-7}
\]

Thus the entire region

\[
 |H_Q|>\frac{18166889563441}{10^{14}}m^2
\tag{RC-cut-8}
\]

is closed.  This improves the independently proved rational cutoff
\(91/500=0.182\) by the exact positive normalized-amplitude width
\[
 \frac{91}{500}-\frac{18166889563441}{10^{14}}
 =\frac{33110436559}{10^{14}}.
\]
It improves the independent \(181669/1000000\) certificate by exactly
\(10436559/10^{14}\).
The numerical Bessel root \(0.1816688956\ldots\) is not used.

### The global fixed-\(p\) moment target is impossible — PROVED

The preceding \(6^m\) census only refutes the proposed positive proof
method.  A separate modular obstruction, first recorded in
`ENDGAME_GPT5_ROUTE_C.md` and reproduced here, proves the stronger statement
for the actual collared arithmetic field.

### Theorem 5 (omitted-prime reproducing-kernel obstruction) — PROVED

For every fixed \(W\), every fixed \(p>1\), and every real \(c\),

\[
 \iint_{\mathbb T^2}|P_{g,Q}|^{2p}\not\ll_{p,W}N^pm^c.
\tag{GM-1}
\]

More precisely, there is a \(\delta_p>0\) such that

\[
 \iint|P_{g,Q}|^{2p}
 \ge c_{p,W}N^p\exp((\delta_p-o(1))m).
\tag{GM-2}
\]

**Proof.**  Fix an odd prime \(r\nmid W\), and split the collared field by
the residue class \(b\pmod r\):

\[
 G_b=\sum_{\substack{x\in K_m\\ \iota_d(x)\equiv b\pmod r}}g(x).
\tag{GM-3}
\]

The banked fixed-modulus PNT/model normalization and the banked collar-tail
bounds give

\[
 \sum_{b\bmod r}G_b=o_W(N),\qquad
 G_0=-\frac Nr+o_{r,W}(N).
\tag{GM-4}
\]

The first relation is centered mass.  For the second, the prime part on the
zero class vanishes once the dyadic interval lies above the fixed prime
\(r\), while CRT counting gives model mass \(N/r+O_{r,W}(1)\); removing the
collar costs \(o_W(N)\).  Residue-class Parseval now gives

\[
 \sum_{a=1}^{r-1}\left|\sum_{b=0}^{r-1}G_be(ab/r)\right|^2
 =r\sum_b|G_b|^2-\left|\sum_bG_b\right|^2
 \ge(1+o(1))\frac{N^2}{r}.
\tag{GM-5}
\]

Thus some \(a=a_m\in\{1,\ldots,r-1\}\) satisfies

\[
 |P_{g,Q}(a/r,0)|\ge(1+o(1))\frac{N}{\sqrt{r(r-1)}}.
\tag{GM-6}
\]

Here replacing the campaign's dyadic integer map \(\iota_d\) by \(J_2\)
only multiplies the Fourier coefficient by a unit complex number.

Put \(q=2p>2\), \(s=q/(q-1)\in(1,2)\), and

\[
 A_s=\int_{\mathbb T}|1+e(u)|^s\,du.
\tag{GM-7}
\]

The exact Boolean reproducing kernel at \(\alpha\in\mathbb T\) is

\[
 \mathcal K_\alpha(\theta,t)=
 \prod_{j=1}^m
 \left(1+e(2^j(\alpha-\theta)-Q^jt)\right),
\tag{GM-8}
\]

and direct joint orthogonality gives

\[
 P_{g,Q}(\alpha,0)=
 \iint P_{g,Q}(\theta,t)\mathcal K_\alpha(\theta,t)\,d\theta\,dt.
\tag{GM-9}
\]

Let \(\phi_s(u)=|1+e(u)|^s\), whose total variation \(V_s\) is finite
because \(s>1\).  Iterating the base-\(Q\) transfer-operator estimate

\[
 \left\|\frac1Q\sum_{k=0}^{Q-1}
 \phi_s\!\left(\frac{\,\cdot+k\,}{Q}+c\right)\right\|_\infty
 \le A_s+\frac{V_s}{Q}
\tag{GM-10}
\]

at each fixed \(\theta\), then integrating in \(\theta\), yields uniformly
in \(\alpha\)

\[
 \|\mathcal K_\alpha\|_s
 \le(A_s+V_s/Q)^{m/s}
 =A_s^{m/s}\exp(o(m)),
\tag{GM-11}
\]

since \(Q=m^2+1\).  Strict Lyapunov monotonicity for the nonconstant
function \(|1+e(u)|\) gives

\[
 A_s^{1/s}<A_2^{1/2}=\sqrt2.
\tag{GM-12}
\]

Apply Hölder to (GM-9) at the point furnished by (GM-6), raise to the
\(q\)-th power, and divide by \(N^{q/2}=N^p\).  One obtains

\[
 \frac{\iint|P_{g,Q}|^q}{N^{q/2}}
 \ge c_{p,r}
 \left(\frac{\sqrt2}{A_s^{1/s}}\right)^{qm}\exp(-o(m)).
\tag{GM-13}
\]

The base is strictly larger than one by (GM-12), proving (GM-1)--(GM-2)
with
\(\delta_p=q\log(\sqrt2/A_s^{1/s})>0\).  \(\square\)

Theorem 5 changes the status of the global fourth-moment target (4.2) from
GAP to **REFUTED**.  Theorem 4 remains useful because it independently
shows why a positive per-class sieve cannot even approach that scale.  In
particular, the formally sufficient square-root class estimate

\[
 |C_s(g)|\ll_W m^A2^{|D(s)|/2}
\tag{SRC}
\]

would imply

\[
 \iint|P_{g,Q}|^4
 \ll_Wm^{2A}\sum_{r=0}^m\binom mr2^{m-r}2^r
 =4^mm^{2A},
\tag{4.8}
\]

so Theorem 5 proves that (SRC), and even its global averaged-square version
at this scale, is itself false for the actual field.  A one-sided
Selberg/Brun upper bound cannot provide the requisite signed cancellation
in any event; treating its constant as if it matched the model would be the
prohibited constant-matching/Y1 step.

The live doorway is instead a **band-localized** version of (PM),

\[
 \iint_{\mathcal B_m}|P_{g,Q}|^{2p}
 \ll_{p,W}N^pm^{c_{p,W}},
\tag{LPM}
\]

or a genuinely joint \((P_{g,Q},H_Q)\) estimate.  The proof of Theorem 1
uses only the moment over \(\mathcal B_m\), so (LPM) would still close T3.
The point-evaluation/reproducing-kernel argument is global and supplies no
lower bound on (LPM).  **Status of (LPM)/joint replacement: GAP.**

### A rigorously closed but density-zero class stratum

The elementary bound \(\|g\|_\infty\ll_Wm\) gives

\[
 \sum_{\substack{s:\ |D(s)|\le\rho m}}|C_s(g)|^2
 \ll_W m^4\,2^m\sum_{r\le\rho m}\binom mr2^r.
\tag{4.9}
\]

For \(0<\rho<2/3\), the entropy bound makes its base-2 exponential
rate at most

\[
 1+H_2(\rho)+\rho,
\tag{4.10}
\]

where \(H_2\) is binary entropy.  Let \(\rho_0\) be the unique root
in \((0,2/3)\) of

\[
 H_2(\rho_0)+\rho_0=1.
\tag{4.11}
\]

Then

\[
 \rho_0=0.2270921952\ldots,
\tag{4.12}
\]

and (4.9) is \(o_W(4^m)\) for every fixed \(\rho<\rho_0\).
This is genuine, unconditional progress on a rectangle stratum, but it
has exponentially vanishing density both among the \(6^m\) rectangle
solutions and among the \(3^m\) sum classes.  It therefore closes no
positive-density portion of T3 and is not counted as progress on the
target.

## 5. Relation to the existing Route-C and wall files

1. `FABLE_U10_GROWBASE_AUDIT.md` proves (1.2), (2.1), the low and
   extreme amplitude closures, and the equivalence of the remaining
   band with the upper side of Lemma R.  It does **not** prove (PM).

2. `FABLE_U6_WALLS_AUDIT.md` explicitly leaves frequency moments as an
   arithmetic exit from W16/W17.  Theorem 1 consumes exactly such an
   input, so it does not cross the soft-method wall.

3. W14-RESTRICTION in `FABLE_U5_TOOLS_AUDIT.md` concerns the
   one-dimensional estimate
   \(\|P\|_p\ll X^{1-1/p}\), whose normalized Hölder loss is
   \((X/m^2)^{1-2/p}\).  The hypothetical carry-free estimate (PM) has
   scale \(N^p\), and (1.4) cancels \(N\) exactly.  Theorem 1 therefore
   does not repeat W14.  Theorem 5 now shows that this distinct global
   estimate is false; the surviving arithmetic burden is its localized or
   joint replacement (LPM).

4. `ENDGAME_GPT2_ROUTE_C_FOURTH_MOMENT_SLICE.md` appeared during this
   audit and was read in full.  Its argument is sound: (3.1) plus
   \(\|f\|_\infty\ll_Wm\) gives the soft bound
   \(\iint|P_{f,Q}|^4\ll_W6^mm^4\); at a **constant** amplitude
   \(|H_Q|>\alpha m^2\), the Bessel large-deviation rate pays the
   \((3/2)^{m/2}\) loss exactly when
   \(I(\sqrt{2\alpha})>\log(3/2)\).  Its rational test at
   \(\alpha=19/100\), \(s=3/2\), is correct, and its verification script
   passes.  It is a valid predecessor, now superseded by the sharper
   rational cutoffs below.  There is no conflict with Theorem 4: the lower
   edge has only the subexponential tail (1.2), which cannot pay the
   exponential \((3/2)^{m/2}\) loss.

5. The exact cutoff lineage was checked in full.

   - `ENDGAME_GPT9B_BESSEL_CUTOFF.md` and
     `ENDGAME_CODEX_ROOT_BESSEL_SHARPENING.md` give sound Bessel-only
     cutoffs near \(0.28377m^2\), superseded by every fourth-moment cutoff.
   - `ENDGAME_GPT8C_JOINT_MOMENTS.md`, independently audited in
     `ENDGAME_GPT8B_AUDIT_GPT8C.md`, proves \(37/200=0.185\).
   - `ENDGAME_CODEX_C_ROUTEC.md`, `ENDGAME_GPT5_ROUTE_C.md`, and
     `ENDGAME_GPT8_ROUTE_C.md` give sound certificates at
     \(91/500=0.182\).
   - `ENDGAME_CODEX_ROOT_NO_COMPUTE_CUTOFF.md` improves this to
     \(727/4000=0.18175\).
   - `ENDGAME_GPT9B_JOINT_CUTOFF.md` improves this to
     \(18167/100000=0.18167\).
   - `ENDGAME_CODEX_ROOT_SHARP_CUTOFF.md` improves it to
     \(181669/1000000=0.181669\).
   - The strengthened `ENDGAME_GPTCB_C4_SHARPENING.md` gives the strongest
     audited exact rational value
     \(18166889563441/10^{14}=0.18166889563441\), reproduced in
     (RC-cut-1)--(RC-cut-8).  The first pass of the present manuscript
     independently gave the valid but now superseded value
     \(1817/10000=0.1817\).

6. The moment and class decompositions agree after translation between sum
   classes and difference classes.  `ENDGAME_GPT8_ROUTE_C.md` proves the
   sharp tensor inequality
   \(\iint|P_f|^4\le(3/2)^m(\sum|f|^2)^2\), with equality for \(f=1\),
   as well as the exact difference-class form of (3.1).
   `ENDGAME_GPT4_JOINT_MOMENTS.md` correctly closes, as signed T3 sector
   contributions, difference supports
   \(k\le(4-\varepsilon)\sqrt m/(\log m)^2\) and
   \(k\ge0.7729078048\,m\).  These are algebraic support-sector closures,
   not nonnegative mass fractions or positive-density physical slices; the
   entropy-dominant middle remains.  `ENDGAME_GPT8C_JOINT_MOMENTS.md`
   identifies the equivalent centered complementary-face mean-square target.

7. `ENDGAME_GPT5_ROUTE_C.md` proves the omitted-prime modular obstruction to
   every fixed global \(p>1\) moment.  Its Fourier coefficient, kernel norm,
   and exponent normalization were rederived in Theorem 5 and are sound.
   Accordingly, the conditional global-moment statements in the older
   GPT-8/GPT-4-C manuscripts remain correct implications but have false
   antecedents for the actual collared field.  Their localized/joint variants
   remain open.

8. `AGENT4_CONDITIONAL_FOURTH_MOMENT.md` concerns a different 2-adic
   conditional-moment problem and supplies no bound for \(P_{g,Q}\).
   `ENDGAME_CODEX_ROOT_SYNTHESIS.md` is a cross-route ledger rather than an
   additional proof; its final ledger agrees with (RC-cut-8) and Theorem 5.
   Every Route-C certificate script named above, plus
   `ENDGAME_MOMENT_BREAKER_check_rectangles.py`, passed in the final audit.

## 6. Final ledger and exact fraction closed

**PROVED here:** Theorem 1 with the exact \(N^{-1}\) cancellation and
the \(c_\ell^{-2}\) iterated-limit check; Theorem 2 and all pair
thresholds; the rectangle identity and every class count; absence of
base-\(Q\) carry exceptions at fourth order; the diagonal/nontrivial
counts; survival on central layers; the \(6^m\) model obstruction; the
small-active-coordinate threshold \(\rho_0\); the exact rational upper
cutoff \(18166889563441/10^{14}\); and the omitted-prime proof that every fixed global
\(p>1\) prime moment at scale \(N^p\operatorname{poly}(m)\) is false.

**CITED/BANKED inputs:** the band tail (1.2), the pair-generator moments
(2.1)--(2.2), the exact fourth moment (2.12), and the already-audited
equivalence of T3 with the upper side of Lemma R; fixed-modulus PNT/model
centering and collar-tail estimates used in (GM-4); and the audited Bessel
large-deviation inequality used in (RC-cut-7).

**CONDITIONAL:** (PM) for any fixed \(p>1\) implies T3, with the exact pair
ledger in Theorem 2.  This implication is true but unusable because Theorem 5
refutes its antecedent for the actual collared field.  The same proof with
the band-localized hypothesis (LPM) would close T3 and is not refuted.

**GAP:** a band-localized prime moment (LPM), or a genuinely joint estimate
of \(P_{g,Q}\) with \(H_Q\), on the entropy-dominant middle support range.
Positive per-class sieve bounds do not supply it.

**REFUTED:** (i) the proposed method “expand into nonnegative prime/model
sectors, apply a per-class upper sieve, then sum,” by the \(6^m\) census;
and (ii) the actual global centered estimate (PM) for every fixed \(p>1\),
by the modular reproducing-kernel obstruction.  The localized/joint target is
not refuted.

**Exact target fraction:** the strongest cross-checked team result closes
all amplitudes above \(18166889563441/10^{14}\), and the exact surviving
Route-C band is

\[
 \frac{m^{3/2}}{\log m}<|H_Q|
 \le\frac{18166889563441}{10^{14}}m^2.
\tag{6.1}
\]

Relative to the previously common \(91/500\) endpoint, the newly banked
normalized-amplitude width is exactly

\[
 \frac{91}{500}-\frac{18166889563441}{10^{14}}
 =\frac{33110436559}{10^{14}}.
\tag{6.2}
\]

This amplitude width is not a known fraction of the T3 mass, Haar space, or
literal label bulk; the literal-label fraction remains **0%**.  The number of
complete T1--T5 forms closed remains exactly **0/5**.  The support strata in
this manuscript and GPT-4-C also have zero relevant density and are not
advertised as positive-density wins.

## 7. Proposed superseding blackboard entry (not appended)

> ### [MOMENT-BREAKER | Route C] 0.18166889563441 CUT; GLOBAL FIXED-p MOMENT REFUTED
> STATUS: PROVED slice + exact exponent ledger + obstruction / GAP localized joint moment
> SUPERSEDES: Route-C entries with upper endpoint \(0.19\), \(0.185\),
> \(0.182\), \(0.18175\), \(0.1817\), \(0.18167\), or \(0.181669\), and any entry grading the global
> fixed-\(p\) moment merely GAP.
> BODY: With \(N=2^m\), a global **or band-localized** fixed-\(p>1\) bound
> \(\int_B|P_{g,Q}|^{2p}\ll_{p,W}N^pm^{c_p}\) formally closes T3:
> \(N^{-1}\int_B|P|^2|H|^2\ll
> m^{4+c_p/p}\exp(-(2(p-1)/p+o(1))\sqrt m/\log m)=o_W(m^4)\).
> For \(q=p/(p-1)\), an \(H^{2r}\) input with \(r>q\) handles every finite
> \(c_p\); \(r=q\) needs \(c_p<2p\); \(r<q\) with the upper cutoff needs
> \(c_p<2r(p-1)\).  Cheapest formal integer pair is \(p=2\)+\(H^6\).
> However, the **global antecedent is false for the actual V-1 collared
> field for every fixed \(p>1\)**: an omitted prime \(r\nmid W\) produces
> \(|P(a/r,0)|\gg_rN\), while the Boolean reproducing kernel has
> \(L^{2p/(2p-1)}\)-norm base strictly below \(\sqrt2\), forcing
> \(\int|P|^{2p}\ge N^p\exp((\delta_p-o(1))m)\).
> Independently, the exact fourth energy has the \(6^m\) rectangle wall, so
> termwise/nonnegative per-class sieve cannot reach \(4^m\operatorname{poly}(m)\).
> The remaining live door is band-localized/joint cancellation.
> Exact Bessel/fourth-moment certificate
> \((\alpha,\rho,s)=(18166889563441,60277507518876,152715676124304)/10^{14}\)
> closes \(|H_Q|>(18166889563441/10^{14})m^2\).  Surviving band:
> \(m^{3/2}/\log m<|H_Q|\le(18166889563441/10^{14})m^2\).  Gain beyond
> \(91/500\): exactly \(33110436559/10^{14}\) in normalized amplitude.
> Literal-label bulk:
> \(0\%\); complete forms: \(0/5\).  Proof/check:
> `ENDGAME_GPT3_ROUTE_C.md`, `ENDGAME_MOMENT_BREAKER_check_rectangles.py`.
