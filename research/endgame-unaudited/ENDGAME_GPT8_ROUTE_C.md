# ENDGAME GPT-8 — Route C: exact joint-moment thresholds and the carry-free energy wall

**Callsign:** GPT-8. **Route:** C (T3, collared growing-base band).  **Date:**
2026-07-21.  All limits below are in the campaign's order: first (m\to\infty)
at fixed (W=W_\ell,c_\ell>0), then (\ell\to\infty).

## 0. Verdict

**PROVED (new T3 partial).**  For the binding collared field
(f=g1_{K_m}), the growing-base mass on

\[
             |H_{Q_m}|>{91\over500}m^2=0.182m^2
\]

is (o_W(1)), hence (o_W(m^4)), and survives the standing
(c_\ell^{-2}) division.  This improves the independently certified GPT-9B
cutoff (28377/100000=0.28377).  The proof combines an exact carry-free
fourth-moment inequality with the audited Bessel large-deviation rate.  It is
not a soft proof of the core: the W17-RIESZ witnesses concentrate below this
cutoff, and the remaining band is untouched.

**PROVED (exact conditional threshold).**  If, for one fixed (p>1),

\[
 \mathcal E_p(f):=\iint_{\mathbb T^2}|\widetilde P_f|^{2p}
       \ll_{W,p} 2^{pm}m^{c_p}                                      \tag{JM}
\]

with any finite (c_p), then the entire T3 band closes.  More precisely, if an
integer (s\ge p/(p-1)) is available for the (H_Q)-moment, the exact
polynomial exponent condition is

\[
                    s(p-1)>c_p-p.                                  \tag{T}
\]

The growing base provides every fixed (s), so any (JM) with fixed (p>1)
and finite (c_p) is sufficient.

**PROVED (cheapest coefficient-blind moment and exact failure display).**  For
every integer (k<Q_m),

\[
 \iint|\widetilde P_f|^{2k}
 \le C_k^m\Big(\sum_x|f(x)|^2\Big)^k,
 \qquad C_k={\binom{2k}{k}\over2^k}.                                \tag{HYP}
\]

The cheapest nontrivial order is (k=2), (C_2=3/2); every (k>2) has a
strictly worse exponential rate per Hölder gain.  Fractional interpolation
between (L^2) and (L^4) cannot improve that rate.

**GAP (the arithmetic core).**  The desired (p=2) estimate

\[
                  \mathcal E_2(f)\ll_W 2^{2m}m^C                    \tag{CF-E2}
\]

is not proved.  Its exact difference-class expansion is

\[
 \mathcal E_2(f)=\sum_{\varepsilon\in\{-1,0,1\}^m}
       \left|\sum_{x:\,x,x+\varepsilon\in\Omega_m}
       f(x+\varepsilon)\overline{f(x)}\right|^2.                    \tag{E}
\]

Per-class upper-bound sieve estimates, even with polynomial losses only, give
the (6^m) scale rather than (4^m\operatorname{poly}(m)).  Thus a genuine
mean-square cancellation across the centered prime/model correlations is
needed.  This is an exact obstruction to the proposed class-by-class sieve
attack, not a refutation of (CF-E2).

**Fraction of T1--T5 closed:** no complete target, hence (0/5=0\%\).  A strict
normalized-amplitude slice of T3 is closed, and the (p=2) energy ledger is
closed on the Hamming-support tail (k>(0.7729078048+\epsilon)m); neither is a
positive-density portion of the literal label bulk.

---

## 1. Audited inputs and notation

**CITED-INTERNAL (banked).**  This section consumes
`FABLE_U10_GROWBASE_AUDIT.md` A1--A5/A7, `FABLE_B3_VERDICT.md` V-1,
`FABLE_B3_STRIKE_SPEC.md` B3-S5, and the standing normalization

\[
                 \sum_x|f(x)|^2\le \sum_x|g(x)|^2\ll_W2^m m.        \tag{1.1}
\]

V-1 is binding: throughout, (f=g1_{K_m}).  Put (N=2^m), (Q=Q_m=m^2+1),

\[
\begin{aligned}
J_2(x)&=\sum_{a<m}x_a2^a,& J_Q(x)&=\sum_{a<m}x_aQ^a,\\
\widetilde P_f(\theta,t)&=\sum_{x\in\Omega_m}f(x)
 e(J_2(x)\theta+J_Q(x)t),\\
F_Q(\theta,t)&=\sum_{a<m}e(2^a\theta+Q^at),\\
H_Q(\theta,t)&=\sum_{a<b}e((2^a+2^b)\theta+(Q^a+Q^b)t).
\end{aligned}
\]

The audited pair-generator and moment bound say, for (2r<Q),

\[
 2H_Q=F_Q^2-F_{Q,2},\qquad
 \|H_Q(\theta,\cdot)\|_{2r}
 \le M_{m,r}:={1\over2}((2r)!)^{1/(2r)}m
             +{1\over2}(r!)^{1/(2r)}\sqrt m,                       \tag{1.2}
\]

uniformly in (\theta).  In particular (M_{m,r}=(e^{-1}+o(1))rm)
when (r\to\infty) in the ranges used below.  The audited Bessel estimate is

\[
 \operatorname{meas}_t\{|F_Q(\theta,t)|\ge\rho m\}
 \le \exp(-(I(\rho)+o(1))m),\qquad
 I(\rho)=\sup_{u>0}\{\rho u-\log I_0(u)\},                         \tag{1.3}
\]

uniformly in (\theta).  Also

\[
              2|H_Q|\le |F_Q|^2+m,qquad |H_Q|\le\binom m2.         \tag{1.4}
\]

The lower endpoint of T3 is

\[
                  L_m={m^{3/2}\over\log m},\qquad
                  \lambda_m={L_m\over m}={\sqrt m\over\log m}.     \tag{1.5}
\]

---

## 2. Exact Hölder/(H)-moment criteria

### 2.1 Master inequality — PROVED

Let (p>1), (q=p/(p-1)), and let (r\ge q) be an integer with (2r<Q).
For every measurable (B\subseteq\{|H_Q|\ge L\}), Hölder followed by the
lower cutoff gives

\[
\begin{aligned}
 N^{-1}\iint_B|\widetilde P_f|^2|H_Q|^2
 &\le N^{-1}\mathcal E_p(f)^{1/p}
       \left(\iint_B|H_Q|^{2q}\right)^{1/q}\\
 &\le N^{-1}\mathcal E_p(f)^{1/p}L^2
       \left({M_{m,r}\over L}\right)^{2r/q}.                       \tag{2.1}
\end{aligned}
\]

**Proof (PROVED).**  On (|H_Q|\ge L) and (r\ge q),

\[
 |H_Q|^{2q}\le L^{-2(r-q)}|H_Q|^{2r}.
\]

Integrate, apply (1.2), take the (q)-th root, and combine with Hölder.  No
upper band endpoint, pointwise prime estimate, or scalar/unmasked identity is
used.  \(\square\)

An equivalent exponent-only statement is useful.  If

\[
 \mathcal E_p(f)\le N^p m^{c_p+o(1)},\qquad
 \iint_B|H_Q|^{2q}\le m^{h_q+o(1)},                                \tag{2.2}
\]

then (2.1)'s first line is (o(m^4)) whenever

\[
                         {c_p\over p}+{h_q\over q}<4.               \tag{2.3}
\]

This is the exact ((p,H\hbox{-moment})) exponent inequality.

### 2.2 Fixed (H)-moment condition — PROVED

Assume (JM), and choose a fixed integer (s\ge q).  From (1.2),
(M_{m,s}\ll_s m).  Taking (L=L_m) in (2.1) gives

\[
 N^{-1}\iint_{|H_Q|\ge L_m}|\widetilde P_f|^2|H_Q|^2
 \ll_{W,p,s}m^{c_p/p+3-s/q}(\log m)^{2s/q-2}.                      \tag{2.4}
\]

Hence the right side is (o(m^4)) if

\[
 {c_p\over p}+3-{s\over q}<4
 \quad\Longleftrightarrow\quad
                         s(p-1)>c_p-p.                              \tag{2.5}
\]

The inequality must be strict: at equality the displayed logarithmic power is
nonnegative because (s\ge q).  Since the growing base permits every fixed
(s), every fixed-(p) bound (JM) with finite (c_p) closes T3.  This proves
the mission prompt's claimed interpolation implication with all exponents and
normalizations explicit.

For comparison, using only the global (2q)-moment gives

\[
 N^{-1}\iint|\widetilde P_f|^2|H_Q|^2\ll m^{c_p/p+2};              \tag{2.6}
\]

thus no band cutoff is needed if (c_p<2p).

### 2.3 Moving (p=p_m\downarrow1) — PROVED sufficient condition

Suppose more generally

\[
 \mathcal E_{p_m}(f)\le N^{p_m}m^{c_m}\exp(\delta_m m+o(\lambda_m)),\qquad
 q_m={p_m\over p_m-1}\le r_m:=\lfloor\lambda_m\rfloor.             \tag{2.7}
\]

Using (r=r_m) in (2.1) and Stirling in (1.2),

\[
 \log\!\left(N^{-1}\iint_{|H_Q|\ge L_m}|\widetilde P_f|^2|H_Q|^2\right)
 \le {\delta_m m\over p_m}+\left({c_m\over p_m}+3\right)\log m
 -2\log\log m-{2\lambda_m\over q_m}+o(\lambda_m).                 \tag{2.8}
\]

Therefore the sharp condition supplied by this bound for an (o(m^4)) result is

\[
 2(p_m-1){\sqrt m\over\log m}-\delta_m m
 -(c_m-p_m)\log m+2p_m\log\log m\longrightarrow+\infty.           \tag{2.9}
\]

For (delta_m=0) and bounded (c_m), this permits
(p_m-1\gg(\log m)^2/\sqrt m).  A fixed positive exponential defect
(delta_m) cannot close the lower edge; the target's exact (N^{p_m}) scale
is load-bearing.

---

## 3. Coefficient-blind carry-free moments

### 3.1 Exact tensor inequality — PROVED

**Theorem 3.1.**  For every integer (k<Q), (HYP) holds with
(C_k=\binom{2k}{k}/2^k).

**Proof (PROVED).**  First consider one variable.  After rotating phases and
normalizing (|a|^2+|b|^2=1),

\[
 \int_{\mathbb T}|a+bz|^{2k}dz
 =\int_{\mathbb T}(1+u\cos t)^kdt,qquad 0\le u\le1.
\]

Pairing (\cos t=v) with (-v) shows that the derivative in (u) is
nonnegative for (k>1).  The maximum is (u=1), where

\[
 \int(1+\cos t)^kdt=2^k\int|\cos(t/2)|^{2k}dt
 ={\binom{2k}{k}\over2^k}=C_k.                                    \tag{3.1}
\]

Thus

\[
 \int|a+bz|^{2k}dz\le C_k(|a|^2+|b|^2)^k.                         \tag{3.2}
\]

Tensorize.  Write a multilinear polynomial in (m) independent torus
variables as (A+z_mB), apply (3.2) pointwise in the first (m-1) variables,
then use Minkowski in (L^k):

\[
 \||A|^2+|B|^2\|_k\le\|A\|_{2k}^2+\|B\|_{2k}^2.
\]

Induction yields (C_k^m(\sum|f|^2)^k).

It remains to identify this independent-torus moment with the two-dimensional
growing-base moment.  Expanding the latter, (t)-orthogonality imposes

\[
 \sum_{j=1}^kJ_Q(x_j)=\sum_{j=k+1}^{2k}J_Q(x_j).
\]

Every base-(Q) digit sum lies in ([0,k]), and (k<Q), so base-(Q)
uniqueness forces equality of the coordinatewise digit sums.  This in turn
forces the binary (J_2)-sums to agree, so the (\theta)-constraint is
automatic.  The surviving census is exactly the independent (m)-torus
multilinear moment just bounded.  \(\square\)

For (k=2),

\[
            \mathcal E_2(f)\le(3/2)^m\Big(\sum|f|^2\Big)^2
            \ll_W N^2m^2(3/2)^m.                                  \tag{3.3}
\]

The constant is sharp for coefficient-blind arguments: (f\equiv1) attains
(6^m=(3/2)^mN^2).

### 3.2 Why (k=2) is cheapest — PROVED

The constants satisfy

\[
 {C_{k+1}\over C_k}={2k+1\over k+1}>{3\over2}\qquad(k\ge2).        \tag{3.4}
\]

Hence (C_k>(3/2)^{k-1}) for every (k>2).  Combining (HYP), Hölder,
(|H_Q|^2\le m^4/4), and a large-deviation rate
(\mu\{|H_Q|>\alpha m^2\}\le e^{-(J(\alpha)+o(1))m}) closes that
extreme set if

\[
                         J(\alpha)>{\log C_k\over k-1}.             \tag{3.5}
\]

The smallest right side among integers (k\ge2) is therefore
(log(3/2)), at (k=2).

For (1<p<2), log-convex interpolation of (L^2) and (3.3) gives

\[
 \mathcal E_p(f)\le(3/2)^{(p-1)m}\Big(\sum|f|^2\Big)^p.            \tag{3.6}
\]

The Hölder conjugate contributes the factor (p-1) to the tail rate, so the
same condition (J(\alpha)>\log(3/2)) results.  Thus fractional interpolation
does not improve the coefficient-blind cutoff.  An arithmetic moment at the
exact (N^p\operatorname{poly}(m)) scale would remove this exponential wall;
that is precisely why (JM) is valuable.

---

## 4. New rational cutoff (91/500)

### 4.1 Exact rate certificate — PROVED

Set

\[
 \alpha_0={91\over500},\qquad \rho_0={6033\over10000},\qquad
 u_0={153\over100}.
\]

Exact arithmetic gives

\[
                  2\alpha_0-\rho_0^2={2911\over100000000}>0.       \tag{4.1}
\]

Put (x=u_0^2/4=23409/40000) and (t_j=x^j/(j!)^2).  Since
(t_{j+1}/t_j=x/(j+1)^2\le x/25) for (j\ge4),

\[
 I_0(u_0)\le\sum_{j=0}^3t_j+{t_4\over1-x/25}
             <{1677\over1000}.                                    \tag{4.2}
\]

All exponential-series terms are positive, and exact fractions give

\[
 e^{u_0\rho_0}>\sum_{j=0}^6{(u_0\rho_0)^j\over j!}
 >{629\over250}>{3\over2}{1677\over1000}.                          \tag{4.3}
\]

Consequently

\[
 I(\rho_0)\ge u_0\rho_0-\log I_0(u_0)>\log(3/2).                  \tag{4.4}
\]

The finite comparisons (4.1)--(4.3) are checked independently by
`ENDGAME_GPT8_check_route_c.py`; the series bounds above are the proof.

### 4.2 Extreme-region theorem — PROVED

Let (E_m=\{|H_Q|>\alpha_0m^2\}).  By (1.4), for all sufficiently large
(m),

\[
 E_m\subseteq\{|F_Q|>m\sqrt{2\alpha_0-1/m}\}
       \subseteq\{|F_Q|>\rho_0m\}.
\]

Thus (1.3) and (4.4) give

\[
                         \operatorname{meas}(E_m)
 \le e^{-(I(\rho_0)+o(1))m}.                                      \tag{4.5}
\]

Use Cauchy--Schwarz, (3.3), (1.1), and (|H_Q|^2\le m^4/4):

\[
\begin{aligned}
 N^{-1}\iint_{E_m}|\widetilde P_f|^2|H_Q|^2
 &\le {m^4\over4N}\,\mathcal E_2(f)^{1/2}
          \operatorname{meas}(E_m)^{1/2}\\
 &\ll_W m^5\exp\!\left(-{I(\rho_0)-\log(3/2)+o(1)\over2}m\right)
   =o_W(1).                                                        \tag{4.6}
\end{aligned}
\]

For fixed (\ell), division by (c_\ell^2>0) preserves the limit.  Together
with the audited low closure and A7 carry-free assembly (with V-1 collar), this
proves that the surviving T3 band may be replaced by

\[
             {m^{3/2}\over\log m}<|H_{Q_m}|\le {91\over500}m^2.    \tag{4.7}
\]

This is a localization advance only; no complete T1--T5 statement follows.

---

## 5. The (p=2) prime additive-energy target

### 5.1 Exact difference-class identity — PROVED

For (\varepsilon\in\{-1,0,1\}^m), define

\[
 C_\varepsilon(f)=\sum_{x:\,x,x+\varepsilon\in\Omega_m}
       f(x+\varepsilon)\overline{f(x)}.                            \tag{5.1}
\]

Then (E) holds.

**Proof (PROVED).**  Expanding (\mathcal E_2), carry-freeness imposes
(x_1+x_2=x_3+x_4) coordinatewise.  Set
(\varepsilon=x_1-x_3=x_4-x_2\).  The sum over ((x_1,x_3)) is
(C_\varepsilon(f)), while the sum over ((x_2,x_4)) is its complex
conjugate.  Summing over (\varepsilon) gives (E).  \(\square\)

If (k=|\operatorname{supp}\varepsilon|), the class has exactly (2^{m-k})
free points and there are (\binom mk2^k) oriented classes of support (k).
For (f\equiv1), (E) gives the exact wall

\[
 \sum_{k=0}^m\binom mk2^k4^{m-k}=6^m.                              \tag{5.2}
\]

For the collared (g), (CF-E2) is exactly a mean-square theorem for the
centered prime/model correlations (5.1).  It is not an ordinary four-prime
count after absolute values: the subtraction by (\beta_W) is load-bearing.

### 5.2 Class-by-class sieve obstruction — PROVED as a method barrier

Suppose one inserts only per-class absolute envelopes of the form

\[
                         |C_\varepsilon(f)|
 \ll_W m^A2^{m-k}.                                                  \tag{5.3}
\]

This is the natural scale produced by an upper-bound sieve after triangle
inequality and fixed-(W) model bookkeeping.  Substitution in (E) yields only

\[
 \mathcal E_2(f)\ll_Wm^{2A}
 \sum_k\binom mk2^k4^{m-k}=m^{2A}6^m,                              \tag{5.4}
\]

which exceeds the required (N^2\operatorname{poly}(m)=4^m\operatorname{poly}(m))
by ((3/2)^m).  This loss is not an artifact of the summation: (f\equiv1)
attains every class size and (5.2).  Therefore no argument whose only
information is the family of absolute per-class envelopes (5.3) can prove
(CF-E2).  One needs cancellation in the centered (C_\varepsilon(g)) on
average over (\varepsilon), exactly the arithmetic information demanded by
W16/W17/Y4.  This does **not** claim (CF-E2) is false.

### 5.3 Two coefficient-blind support ranges — PROVED

Since (|f(x)|\ll_Wm), a support-(k) class obeys

\[
                         |C_\varepsilon(f)|\ll_Wm^2 2^{m-k}.        \tag{5.5}
\]

Let

\[
 h(\rho)=-\rho\log\rho-(1-\rho)\log(1-\rho),
\]

and let (\rho_*\) be the unique root in ((1/2,1)) of

\[
                         h(\rho_*)=\rho_*\log2,
 \qquad \rho_*=0.7729078047806518\ldots.                           \tag{5.6}
\]

For every fixed (\epsilon>0), Stirling and (5.5) give

\[
 \sum_{k\ge(\rho_*+\epsilon)m}\ \sum_{|\operatorname{supp}\varepsilon|=k}
 |C_\varepsilon(f)|^2
 \ll_W N^2m^4
 \sum_{k\ge(\rho_*+\epsilon)m}\binom mk2^{-k}
 =o_W(N^2).                                                        \tag{5.7}
\]

Thus the top (1-\rho_*=22.7092\ldots\%\) of the Hamming-support exponent
range is already harmless (not a claim about label density).

At the other end, Cauchy--Schwarz gives (|C_\varepsilon(f)|\le\sum|f|^2
\ll_WNm).  Hence for (K=o(\sqrt m/(\log m)^2)),

\[
 \sum_{k\le K}\sum_{|\operatorname{supp}\varepsilon|=k}|C_\varepsilon(f)|^2
 \le N^2m^2\exp(O(K\log(em/K)))
 =N^2m^2\exp(o(\lambda_m)).                                       \tag{5.8}
\]

The defect in (5.8) is affordable against the T3 lower-edge tail, but (5.8)
is only a nonnegative component of the fourth moment.  The unresolved energy
range is

\[
             o\!\left({\sqrt m\over(\log m)^2}\right)
             <k\le(\rho_*+o(1))m,                                  \tag{5.9}
\]

and contains the entropy-dominant classes.  Upper-bound sieve information
alone does not cross it.

---

## 6. Fail-closed ledger

- **PROVED:** master inequality (2.1); exponent criteria (2.3), (2.5), and
  moving-(p) condition (2.9); tensor moment theorem (HYP); (k=2) optimality
  among coefficient-blind integer moments; fractional-interpolation wall;
  exact rational rate (I(6033/10000)>\log(3/2)); T3 extreme closure above
  (91m^2/500); difference-class identity (E); (6^m) class-sieve failure
  display; support tail (5.7) and low-support ledger (5.8).
- **CITED-INTERNAL:** growing-base identities/rates A1--A5/A7; V-1 collar;
  standing (L^2) normalization.  No external prime theorem is invoked.
- **LEMMA-CONDITIONAL:** (JM) for any fixed (p>1) implies full T3 by (2.5).
  In particular (CF-E2) implies full T3.
- **GAP:** (JM)/(CF-E2) for the collared prime/model field; the middle support
  range (5.9); hence T3, Lemma R, and every complete T1--T5 formulation.
- **NOT CLAIMED:** any lower-side result (already banked); any scalar unmasked
  transfer; any uncollared layer removal; any fixed-shift prime-pair asymptotic;
  any label-density closure; any Q2W arc statement (no arcs occur here).
- **Numerics:** `ENDGAME_GPT8_check_route_c.py` verifies only the exact finite
  comparisons, small-(m) identities, and the decimal root.  All proofs are
  displayed above.
