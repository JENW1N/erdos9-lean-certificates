# ENDGAME GPT-4-C INTERNAL SUBAUDIT — T3 JOINT-MOMENT THRESHOLDS AND THE CARRY-FREE CLASS-SIEVE WALL

(2026-07-21. Route C. This is an internal subaudit for the coordinating agent, not a
claim that Lemma R or Erdos #9 is proved. No audited file was edited.)

## Verdict

1. **PROVED modulo the audited growing-base inputs:** if, for one fixed
   \(p>1\),
   \[
     \iint_{\mathbb T^2}|P_m|^{2p}\le C_{W,p}\,2^{pm}m^{c_p},                 \tag{PM(p)}
   \]
   with any finite exponent \(c_p\), then the whole T3 intermediate band is
   \(o_W(m^4)\). Thus the prompt's phrase "any polynomial prime-transform
   moment for one \(p>1\)" is literally correct; no hidden restriction on
   \(c_p\) is needed.
   **Later synchronization:** ENDGAME_GPT5_ROUTE_C.md §4 proves that this
   global hypothesis is false for the actual collared field for every fixed
   \(p>1\). The implication remains correct, but it is not an available
   strategy; only a band-localized or genuinely joint moment can survive.
2. **PROVED, exact fixed-\((p,s)\) exponent threshold:** if one uses only a \(2s\)-moment of
   \(H_{Q_m}\), with \(q=p/(p-1)\) and integer \(s\ge q\), then a bound
   (PM(p)) closes T3 whenever
   \[
                     \boxed{\ c_p<p+s(p-1)\ }.                              \tag{TH}
   \]
   At equality this chain gives no \(o(1)\); the inequality is strict.
3. **PROVED partial T3 class closure:** in the exact carry-free difference-class
   expansion of \(|P_m|^2\), the band contributions of all classes with
   \[
       |\operatorname{supp}\delta|\le (4-\varepsilon)
           \frac{\sqrt m}{(\log m)^2}
   \]
   and all classes with \(|\operatorname{supp}\delta|\ge\rho_0m\) are
   \(o_W(m^4)\), where \(\rho_0\) is the unique root
   \[
      h(\rho_0)=\rho_0\log2,\qquad
      \rho_0=0.772907804780652\ldots .                                      \tag{RHO}
   \]
   This is an algebraic support-sector closure, not a positive-measure subband.
4. **PROVED failure display:** even granting an optimistic main-scale upper-sieve
   estimate in every difference class, summing the classes gives the exact
   exponential defect \((3/2)^m\). The audited band tail is only
   \(\exp(-(2+o(1))\sqrt m/\log m)\), so the chain misses exponentially.
   Within this classwise/global-moment chain, a centered square-root fluctuation
   estimate averaged over the carry-free classes would suffice. One-sided
   per-class sieve estimates do not supply that cancellation.
5. **Scope:** no positive-density physical part of T3 is closed here; the middle
   difference-support range remains the full arithmetic obstruction. Lemma R
   remains **GAP**.

## 1. Setup and audited inputs

Fix one \(\ell\), hence one odd squarefree \(W=W_\ell\) and one positive
normalizing floor \(c_\ell\). The inner limit is always \(m\to\infty\) with
\(W,c_\ell\) fixed. Put \(N=2^m\), \(Q=Q_m=m^2+1\), and use the collared field
\[
 f_m=(\nu-\beta_W)1_{K_m}.
\]
This collar is harmless for every estimate below and keeps the field equal to the
frontier field. Define
\[
\begin{aligned}
 J_2(x)&=\sum_{a=1}^m x_a2^a,&
 J_Q(x)&=\sum_{a=1}^m x_aQ^a,\\
 P_m(\theta,t)&=\sum_{x\in\{0,1\}^m}f_m(x)
       e(J_2(x)\theta+J_Q(x)t),\\
 H_m(\theta,t)&=\sum_{1\le a<b\le m}
       e((2^a+2^b)\theta+(Q^a+Q^b)t).
\end{aligned}
\]
Haar measure on every torus is normalized to total mass one. For fixed admissible
\(\alpha>0\), set
\[
 L_m=\frac{m^{3/2}}{\log m},\qquad
 \mathcal B_m=\{L_m<|H_m|\le\alpha m^2\},\qquad
 I_m=N^{-1}\iint_{\mathcal B_m}|P_m|^2|H_m|^2.
\]

The following are **CITED-AUDITED inputs** from
`FABLE_U10_GROWBASE_AUDIT.md`, A2--A4 (and are not reproved here):

- uniformly in \(\theta\),
  \[
    \operatorname{meas}_t\{|H_m(\theta,t)|>L_m\}
      \le e^{-\kappa_m},\qquad
    \kappa_m=(2+o(1))\frac{\sqrt m}{\log m};                                \tag{H-tail}
  \]
- for every integer \(s\) with \(2s<Q\),
  \[
   \|H_m\|_{2s}\le A_s(m):=\frac12((2s)!)^{1/(2s)}m
                   +\frac12(s!)^{1/(2s)}\sqrt m.                            \tag{H-mom}
  \]

Integrating (H-tail) in \(\theta\) gives
\(\operatorname{meas}(\mathcal B_m)\le e^{-\kappa_m}\). Also
\(|f_m(x)|\le C_Wm\) pointwise: \(\nu(x)\le (\log 2^{m+2})/2\),
\(\beta_W(x)\le W/\phi(W)\), and the collar only deletes values. This last
bound is **PROVED** directly from the definitions.

Because \(c_\ell>0\) is fixed during the inner limit, every displayed
\(o_W(m^4)\) estimate below remains zero after division by \(c_\ell^2m^4\).

## 2. Exact fractional-\(p\) threshold ledger

### 2.1 Tail form — any fixed polynomial moment closes

For any \(p=p_m>1\), put \(q=p/(p-1)\) and define the exact normalized moment defect
\[
 \Delta_{p,m}:=\log\left(N^{-p}\iint|P_m|^{2p}\right).                       \tag{D}
\]

**Theorem C1 (PROVED modulo (H-tail)).**
\[
 \boxed{
   \frac{I_m}{m^4}
    \le \alpha^2
       \exp\left(\frac{\Delta_{p,m}-(p-1)\kappa_m}{p}\right).}
                                                                                \tag{C1}
\]
Consequently, the exact sufficient condition for this Hölder chain is
\[
              \Delta_{p,m}-(p-1)\kappa_m\longrightarrow-\infty.              \tag{C1-th}
\]

**Proof (PROVED).** Hölder with exponents \(p,q\), followed by the upper band
cutoff and (H-tail), gives
\[
\begin{aligned}
 I_m
 &\le N^{-1}\left(\iint|P_m|^{2p}\right)^{1/p}
       \left(\iint_{\mathcal B_m}|H_m|^{2q}\right)^{1/q}\\
 &\le e^{\Delta_{p,m}/p}(\alpha m^2)^2
       \operatorname{meas}(\mathcal B_m)^{1/q}\\
 &\le \alpha^2m^4
       \exp\left(\frac{\Delta_{p,m}}p-\frac{p-1}{p}\kappa_m\right).
\end{aligned}
\]
This is (C1). ∎

If (PM(p)) holds, then
\(\Delta_{p,m}\le c_p\log m+O_{W,p}(1)\). Hence (C1-th) becomes
\[
 (p-1)(2+o(1))\frac{\sqrt m}{\log m}-c_p\log m\longrightarrow+\infty.        \tag{P-var}
\]
For every fixed \(p>1\) and finite \(c_p\), (P-var) holds. More generally, if
\(p=p_m\) varies and the moment estimate controls \(\log C_{W,p_m}\) uniformly
inside \(\Delta_{p_m,m}\), then (C1-th) records the near-\(1\) threshold. For
bounded positive \(c_{p_m}\), one needs \(p_m-1\) larger than the scale
\((c_{p_m}/2)(\log m)^2/\sqrt m\), with a strict asymptotic margin.

### 2.2 Finite H-moment form

**Theorem C2 (PROVED modulo (H-mom)).** Let \(p>1\), \(q=p/(p-1)\), and let
\(s\ge q\) be an integer with \(2s<Q\). Then
\[
 \boxed{
 \frac{I_m}{m^4}\le
  e^{\Delta_{p,m}/p}\,A_s(m)^{2s/q}
  L_m^{-2(s-q)/q}m^{-4}.}                                                    \tag{C2}
\]
If \(p,s\) are fixed and (PM(p)) holds, this is
\[
 \frac{I_m}{m^4}
 \ll_{W,p,s}
 m^{c_p/p-1-s/q}(\log m)^{2(s-q)/q}.                                        \tag{C2-exp}
\]
It tends to zero precisely under the strict power condition
\[
 \frac{c_p}{p}-1-\frac{s}{q}<0
 \quad\Longleftrightarrow\quad
 \boxed{c_p<p+s(p-1)}.
\]

**Proof (PROVED).** On \(\mathcal B_m\), \(|H_m|>L_m\), so for \(s\ge q\),
\[
 \iint_{\mathcal B_m}|H_m|^{2q}
 \le L_m^{-2(s-q)}\iint|H_m|^{2s}.
\]
Insert this into Hölder and use (H-mom). Since fixed \(s\) gives
\(A_s(m)\ll_s m\), substituting \(L_m=m^{3/2}/\log m\) yields
\[
 2s/q-3(s-q)/q-4=-1-s/q,
\]
which proves (C2-exp) and (TH). At equality the remaining logarithmic factor is
nondecaying (and is growing if \(s>q\)); no little-oh follows. ∎

For the cheapest integer prime moment, \(p=2\) and \(q=2\):

| H moment used | sufficient exponent in \(\iint|P|^4\ll N^2m^{c_2}\) |
|---|---:|
| fourth (\(s=2\)) | \(c_2<4\) |
| sixth (\(s=3\)) | \(c_2<5\) |
| \(2s\)-th | \(c_2<s+2\) |

Thus even a very poor polynomial fourth-moment exponent closes after choosing one
fixed sufficiently high audited \(H\)-moment. The stronger tail form C1 closes for
every finite \(c_2\) without choosing \(s\).

## 3. Exact fourth-moment difference classes

For \(\delta\in\{-1,0,1\}^m\), set
\[
 k(\delta)=|\operatorname{supp}\delta|,
 \qquad
 C_\delta=\sum_{x-z=\delta}f_m(x)\overline{f_m(z)}.                          \tag{Corr}
\]
There are exactly \(2^{m-k(\delta)}\) ordered pairs in (Corr).

**Lemma C3 (PROVED, exact).**
\[
 |P_m(\theta,t)|^2
  =\sum_{\delta\in\{-1,0,1\}^m}C_\delta
       e(J_2(\delta)\theta+J_Q(\delta)t),                                   \tag{AC}
\]
and
\[
             \iint|P_m|^4=\sum_\delta|C_\delta|^2.                          \tag{E4}
\]

**Proof (PROVED).** Expansion gives (AC). If two difference vectors have the
same \(J_Q\)-frequency, their difference \(c\in[-2,2]^m\) satisfies
\(\sum c_aQ^a=0\). At the largest nonzero index \(j\),
\[
 |c_j|Q^j\ge Q^j>2\sum_{a<j}Q^a
\]
because \(Q\ge3\). Hence \(c=0\); all frequencies in (AC) are distinct. Parseval
gives (E4). ∎

For a sign-symmetric set \(E\) of difference vectors, define
\[
 A_E=\sum_{\delta\in E}C_\delta
       e(J_2(\delta)\theta+J_Q(\delta)t),
 \qquad
 I_E=N^{-1}\iint_{\mathcal B_m}A_E|H_m|^2.
\]
Then **PROVED**, by Cauchy--Schwarz, (H-tail), and the upper band cutoff,
\[
 \boxed{
 \frac{|I_E|}{m^4}
 \le \alpha^2N^{-1}
      \left(\sum_{\delta\in E}|C_\delta|^2\right)^{1/2}e^{-\kappa_m/2}.}     \tag{sector}
\]
This is the partial-moment version of C1 at \(p=2\).

The pointwise bound on \(f_m\) gives, **PROVED**,
\[
 |C_\delta|\le C_Wm^2\,2^{m-k(\delta)},                                   \tag{size}
\]
and hence for the complete support-\(k\) sector,
\[
 \sum_{k(\delta)=k}|C_\delta|^2
 \le C_WN^2m^4{m\choose k}2^{-k}.                                          \tag{Ek}
\]

### 3.1 Sparse difference support closes up to the sharp leading constant 4

Let
\[
 K_m=(A+o(1))\frac{\sqrt m}{(\log m)^2},\qquad 0<A<4.
\]
For \(K_m=o(m)\), the terms \({m\choose k}2^{-k}\) increase throughout
\(k\le K_m\), and Stirling's bound gives
\[
\begin{aligned}
 \log\sum_{k\le K_m}{m\choose k}2^{-k}
 &\le K_m\log\frac{em}{2K_m}+O(\log K_m)\\
 &=\left(\frac A2+o(1)\right)\frac{\sqrt m}{\log m}.                        \tag{low-defect}
\end{aligned}
\]
Combining (Ek), (sector), and
\(\kappa_m=(2+o(1))\sqrt m/\log m\) proves
\[
 I_{\{k\le K_m\}}=o_W(m^4)\qquad(A<4).                                    \tag{LOW}
\]
The constant \(4\) is the sharp leading endpoint of this particular size-plus-tail
chain: at \(A=4\) the leading exponents tie, and the chain proves no little-oh.

### 3.2 Very high difference support closes

Write \(h(\rho)=-\rho\log\rho-(1-\rho)\log(1-\rho)\), and let \(\rho_0\) be
the unique root in \((1/3,1)\) of \(h(\rho)=\rho\log2\). For \(\rho\ge\rho_0\),
the binomial terms are decreasing and
\[
 \sum_{k\ge\rho m}{m\choose k}2^{-k}
 \le \exp\{m(h(\rho)-\rho\log2)+O(\log m)\}.                              \tag{high-defect}
\]
At \(\rho=\rho_0\) the right side is polynomial, and above \(\rho_0\) it is
exponentially small. Therefore (Ek) and (sector) prove
\[
 I_{\{k\ge\rho_0m\}}=o_W(m^4).                                             \tag{HIGH}
\]

There is also a sharp first inward correction for this chain. Put
\(F(\rho)=h(\rho)-\rho\log2\). Since
\[
 F'(\rho_0)=\log\frac{1-\rho_0}{2\rho_0}
            =-1.9179508713\ldots,
\]
the same proof closes
\[
 k\ge m\left(\rho_0-\frac{a}{\sqrt m\log m}\right)
 \quad\text{for every fixed}\quad
 a<\frac2{|F'(\rho_0)|}=1.0427795778\ldots .                               \tag{HIGH+}
\]
The endpoint equality is not claimed.

Statements (LOW), (HIGH), and (HIGH+) are genuine components of the T3 integral,
because (AC) decomposes \(|P|^2\) exactly before integration. They do not imply that
a positive proportion of the nonnegative T3 mass is closed: the individual Fourier
sector contributions are signed. The remaining range
\[
 (4-o(1))\frac{\sqrt m}{(\log m)^2}<k<
 \left(\rho_0-o(1)\right)m                                                  \tag{MID}
\]
is untouched.

## 4. The exact per-class sieve obstruction

Normalize each class by its cardinality:
\[
 R_\delta=2^{-(m-k(\delta))}C_\delta.
\]
Let \(\pi\) be the product probability measure on \(\{-1,0,1\}^m\) with
\[
 \pi(0)=\frac23,\qquad \pi(1)=\pi(-1)=\frac16.
\]
Then (E4) rearranges to the **exact identity**
\[
 \boxed{
   \frac1{N^2}\iint|P_m|^4
     =\left(\frac32\right)^m\mathbb E_\pi|R_\delta|^2.}                    \tag{PI}
\]
Indeed, \(4^{-k(\delta)}=(3/2)^m\pi(\delta)\) after summing over the two
nonzero signs coordinatewise.

Consequences, all **PROVED**:

1. An optimistic main-scale class estimate
   \(|C_\delta|\le m^B2^{m-k(\delta)}\), even if granted uniformly, gives only
   \[
      \iint|P_m|^4\le N^2m^{2B}(3/2)^m.                                    \tag{6wall-bound}
   \]
   Its normalized defect is \(m\log(3/2)+O(\log m)\), whereas C1 at \(p=2\)
   can absorb only \(\kappa_m=(2+o(1))\sqrt m/\log m\). This chain fails by a
   linear exponential exponent.
2. The failure is attained by soft fields. For \(f\equiv1\),
   \(C_\delta=2^{m-k}\) and
   \[
                       \iint|P_1|^4=6^m                                   \tag{6exact}
   \]
   exactly. The mean-zero Thue--Morse field
   \(f(x)=(-1)^{|x|}\) has
   \(C_\delta=(-1)^{k(\delta)}2^{m-k(\delta)}\), so it attains the same
   fourth moment. Thus global centering, an \(L^2\) bound, class cardinalities,
   and one-sided positive majorants cannot by themselves remove the defect.
3. A classwise square-root fluctuation estimate
   \[
       |C_\delta|\ll m^B2^{(m-k(\delta))/2}                                \tag{sqrt-class}
   \]
   would give
   \[
       \sum_\delta|C_\delta|^2
       \ll m^{2B}\sum_\delta2^{m-k(\delta)}=N^2m^{2B},                     \tag{sqrt-sum}
   \]
   exactly the polynomial fourth moment required by C1. In the averaged form,
   a sufficient target for this C1/global-fourth-moment chain is
   \[
     \mathbb E_\pi|R_\delta|^2
       \le (2/3)^m\exp\{\kappa_m-\omega(1)\}                               \tag{avg-target}
   \]
   for T3 closure, or \((2/3)^m\operatorname{poly}(m)\) for a polynomial
   fourth moment.

For \(g=\nu-\beta_W\), expanding a class correlation gives
\(\nu\nu-\nu\beta-\beta\nu+\beta\beta\). A one-sided upper-bound sieve controls
the positive \(\nu\nu\) term only at its main scale. Even if all four individual
terms are bounded at the optimistic class-cardinality scale, taking absolute values
before their cancellation lands at (6wall-bound), not (sqrt-class). Therefore the
missing input is a **two-sided, centered prime-pair fluctuation estimate averaged
over the carry-free difference classes**. This is an exact description of what the
cheap per-class sieve route lacks; it is not a claim that every possible use of sieve
is impossible.

### 4.1 Why \(p=2\) is the cheapest integer moment

For fixed integer \(r\ge2\) with \(r<Q\), the same base-\(Q\) digit uniqueness gives,
for \(f\equiv1\),
\[
             \iint|P_1|^{2r}={2r\choose r}^{m}.                             \tag{Cr}
\]
There are \(\sum_{j=0}^r{r\choose j}^2={2r\choose r}\) allowed coordinate
profiles. Relative to the desired scale \(N^r=2^{rm}\), the defect base is
\({2r\choose r}/2^r\). It is strictly increasing for \(r\ge2\), because the ratio
of consecutive defect bases is
\[
 \frac12\frac{{2r+2\choose r+1}}{{2r\choose r}}
 =\frac{2r+1}{r+1}>1.
\]
Thus \(r=2\), with defect \(6/4=3/2\), is the cheapest integer additive-energy
moment. Higher integer moments worsen the soft obstruction.

Nor does fractional interpolation evade it. For \(1<p\le2\), log-convexity gives
the **PROVED** inequality
\[
 \iint|P|^{2p}
 \le\left(\iint|P|^2\right)^{2-p}
      \left(\iint|P|^4\right)^{p-1}.                                      \tag{interp}
\]
If the available fourth-moment bound has defect
\(D_m=m\log(3/2)+O(\log m)\), the normalized \(2p\)-moment defect contributed by
it is \((p-1)D_m\). C1 can absorb only \((p-1)\kappa_m\). The factor \(p-1\)
cancels, leaving \(D_m\gg\kappa_m\); taking \(p\downarrow1\) does not repair the
chain (and the polynomial \(L^2\) factor only makes the near-1 regime worse).

## 5. The formerly proposed global lemma, and its later obstruction

**Lemma JE4 (CONDITIONAL; exact sufficient statement).** For one fixed \(W\), suppose
the collared centered prime field satisfies
\[
 \sum_{\delta\in\{-1,0,1\}^m}
   \left|\sum_{x-z=\delta}f_m(x)\overline{f_m(z)}\right|^2
 \ll_W N^2m^C                                                         \tag{JE4}
\]
for some finite \(C\). Then T3 is \(o_W(m^4)\), hence its
\(c_\ell^{-2}\)-normalized inner limsup is zero.

**Conditional proof.** By C3, (JE4) is (PM(2)) with \(c_2=C\); Theorem C1 closes
the band. Equivalently, Theorem C2 closes it using any fixed integer
\(s>\max(2,C-2)\). ∎

The partial estimates (LOW) and (HIGH) verify JE4 at the band-tolerant scale on two
support tails. The middle range (MID), centered at support about \(m/3\) under the
natural energy measure \(\pi\), is exactly where (avg-target) demands arithmetic
prime-versus-model cancellation. No such estimate is proved here.

**Later obstruction (PROVED in ENDGAME_GPT5_ROUTE_C.md §4, independently
audited after this draft).** Fix a prime \(r\nmid W\). Residue Parseval and the
banked collared mean estimates give a nonprincipal mode
\(|P_f(a/r,0)|\gg_{r,W}N\). The exact Boolean reproducing kernel at that point
has \(L^s\)-norm at most \(A_s^{m/s}e^{o(m)}\), where
\(s=2p/(2p-1)<2\), \(A_s=\int|1+e(u)|^sdu\), and strict Lyapunov gives
\(A_s^{1/s}<\sqrt2\). Duality therefore yields
\[
 \iint|P_f|^{2p}\ge c_{p,W}N^p
 \exp\{(\delta_p-o(1))m\},\qquad \delta_p>0.
\]
Consequently (PM(p)) is false for every fixed \(p>1\), and JE4 is false for
the actual field. The exact inequalities C1 and C2 remain valid conditional
ledgers, while the live Route-C target must localize away from this modular
reproducing mode or estimate \(P_f\) jointly with \(H_m\).

## 6. Numerics and final grading

`ENDGAME_GPT4_check_joint_moments.py` verifies the pair-sum/pair-difference form of
(E4) for random fields at \(m=2,\ldots,6\), the exact \(6^m\) constant-field
moment there, the numerical root in (RHO), the derivative constant in (HIGH+),
and the leading sparse-support endpoint \(A=4\). Numerics are not used as proof.

| Item | Grade |
|---|---|
| C1 exact arbitrary-\(p\) tail criterion | **PROVED modulo CITED-AUDITED H-tail** |
| C2 exact \((p,s,c_p)\) threshold | **PROVED modulo CITED-AUDITED H-mom** |
| carry-free fourth-moment autocorrelation identity | **PROVED** |
| low-support and high-support T3 sector closures | **PROVED** |
| \((3/2)^m\) class-sum obstruction; \(6^m\) attaining fields | **PROVED** |
| global PM(p)/JE4 hypothesis for the actual field | **REFUTED by the omitted-prime mode** |
| band-localized or joint \(P_f,H_m\) replacement | **GAP** |
| positive-density physical portion of T3 closed | **0** |
| Lemma R / Erdos #9 | **GAP / unchanged** |
