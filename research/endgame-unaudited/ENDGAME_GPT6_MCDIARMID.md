# ENDGAME GPT-6 — the McDiarmid on-ramp and a widened middle-spine theorem

Date: 2026-07-21.  Route: T1 / masked dispersion, upper side only.

## 0. Ledger convention and result

Every assertion below is tagged **PROVED**, **CITED**, **CITED→PROVED**, **LEMMA-CONDITIONAL**, or **GAP**.  A tag on a heading governs every assertion in that subsection unless a sentence is separately tagged.  Numerical evidence is not used.

**CITED.** I consume the audited statements U5-BR, Q2W, W14, and W15 from `FABLE_U5_VERDICT.md` and `FABLE_U5_BRIDGE_AUDIT.md`; the exact masked-minor identity and R-minor equivalence from `FABLE_U8_MASKEDMAJOR_AUDIT.md`; and Martin–Mauduit–Rivat Théorème 1 in the exact form sighted and citation-verified in `FABLE_U10_MMR_G4_AUDIT.md` (J. Inst. Math. Jussieu 18 (2019), 189–224, DOI 10.1017/S1474748017000044).

**PROVED (new partial range).** Fix \(0<\varepsilon<1/2\), \(B\ge 0\), and \(\gamma>B\).  At every exponent
\[
  r\in[\varepsilon m,(1-\varepsilon)m],
\]
choose at most \(C_0m^B\) odd numerators \(a\pmod {2^r}\), and put an arc of radius \(X^{-1}m^{-\gamma}\) around every selected \(a/2^r\), where \(X=2^d=4\cdot2^m\).  The total contribution of the union of all these arcs to the native masked prime-prime functional is
\[
  O_{\varepsilon,B,\gamma,C_0}\!\left(m^{4-\frac12(\gamma-B)}\right)=o(m^4).
  \tag{GPT6-1}
\]
For every fixed \(W\), these arcs lie in the complement of the full fixed-\(W\) major arcs, including every denominator \(q\mid2W\), once \(m\) is large.  Thus (GPT6-1) closes a positive-density range of dyadic exponents on the true T1 object, with a polynomial numerator budget and every polynomial narrowing \(\gamma>B\).  In particular, with \(B=0\), all \(r\in[\varepsilon m,(1-\varepsilon)m]\), finitely many chosen odd numerators per \(r\), and any radius \(X^{-1}m^{-\gamma}\) with \(\gamma>0\), are closed.

**PROVED status.** No complete form T1–T5 is proved.  The full-object score is therefore \(0/5\).  The partial result is genuinely positive-density in the exponent parameter \(r/m\), but its angular measure tends to zero and it does not close a positive density of all numerators at a dyadic level.

## 1. Exact native normalization

### 1.1 Objects — PROVED

Set
\[
 N=2^m,\qquad X=2^d=4N,\qquad
 J(x)=\sum_{j=1}^m x_j2^j,
\]
and let \(\mathcal Q_m\) be the ordered pairs \(Q=(A,B)\) of disjoint two-subsets of \(\{1,\dots,m\}\).  Define
\[
 h_Q=\sum_{b\in B}2^b-\sum_{a\in A}2^a,
 \qquad
 M_Q(x)=\prod_{a\in A}x_a\prod_{b\in B}(1-x_b).
\]
Let \(\mathcal K_m\) be the audited central-layer set and write
\[
 \begin{aligned}
 P_K(\theta)&=\sum_{x\in\mathcal K_m}\nu(x)e(J(x)\theta),\\
 D(\theta)&=\sum_{Q\in\mathcal Q_m}e(h_Q\theta),\\
 H(\theta)&=\sum_{x\in\mathcal K_m}\nu(x)e(J(x)\theta)
                \sum_{Q\in\mathcal Q_m}M_Q(x)e(h_Q\theta).
 \end{aligned}
 \tag{1.1}
\]
For a measurable \(S\subset\mathbb T\), define the masked functional
\[
 \mathcal P_m(S)=N^{-1}\int_S H(\theta)\overline{P_K(\theta)}\,d\theta.
 \tag{1.2}
\]
For \(S=\mathbb T\), orthogonality in (1.2) imposes \(J(y)=J(x)+h_Q\).  When \(M_Q(x)=1\), the four prescribed bit operations are carry-free, so \(y=x-\mathbf1_A+\mathbf1_B\) exactly.  The exchange preserves Hamming weight.  Hence (1.2) is the native layered masked prime-prime term and is not the refuted scalar surrogate.

The prime represented by \(x\) is
\[
 p=2^{d-1}+1+J(x),
 \qquad s_2(p)=|x|+2.
 \tag{1.3}
\]
Consequently \(|P_K(\theta)|\) equals the modulus of
\[
 \frac12\sum_{\substack{2^{d-1}<p<2^d\\p\ \mathrm{prime},\ s_2(p)-2\in K_m}}
      (\log p)e(p\theta),
 \tag{1.4}
\]
because (1.3) changes the phase only by a fixed unimodular factor.

### 1.2 U5-BR propagated into the upper-side functional — CITED→PROVED

The unconditional audited McDiarmid bridge says, uniformly in \(\theta\),
\[
 H(\theta)=\frac1{16}D(\theta)P_K(\theta)+R(\theta),
 \qquad
 |R(\theta)|\le C X m^{7/2}\sqrt{\log m}.
 \tag{1.5}
\]
Here \(\mathcal Q_m\) contains disjoint labels only, which is the exact hypothesis under which \(\mathbb E M_Q=1/16\).  From (1.2)–(1.5),
\[
 |\mathcal P_m(S)|
 \le \frac1{16N}\int_S |D(\theta)|\,|P_K(\theta)|^2\,d\theta
 + C\frac XN m^{7/2}\sqrt{\log m}\int_S|P_K(\theta)|\,d\theta.
 \tag{1.6}
\]
Since \(X/N=4\) and \(|D|\le|\mathcal Q_m|\le m^4/4\), (1.6) has no hidden exponential normalization.

### 1.3 The \(|A\cap B|=1\) multiplicity check — PROVED

Let \(E_2(z)=\sum_{|A|=2}e(\sum_{a\in A}z_a)\) on \(\mathbb T^m\).  In \(|E_2|^2\), ordered pairs \((A,B)\) split into three classes: \(A\cap B=\varnothing\), \(A=B\), and \(|A\cap B|=1\).  If \(A=\{s,a\}\), \(B=\{s,b\}\), and \(a\ne b\), the phase is \(e(z_a-z_b)\), while the spectator \(s\) has exactly \(m-2\) choices.  Therefore the exact coordinatewise identity is
\[
 N^{-1}\int_{\mathbb T^m}|Q_g(z)|^2|E_2(z)|^2dz
 =D_2(g)+(m-2)S_1(g)+\binom m2 Q_g,
 \tag{1.7}
\]
where \(S_1\) is the unweighted ordered one-exchange sum and \(Q_g=N^{-1}\sum_x|g(x)|^2\).  This overlap kernel \((m-2)S_1\) is **not** literally the native Johnson \(D_1\): the latter has the layer-dependent common-zero multiplicity \(m-k-1\).  The audited D1-C argument majorizes every one-exchange shift before inserting either weight, so both \(O(m)\)-weighted kernels are \(O_W(m^3\operatorname{polylog}m)\).  Thus (1.7) subtracts the distinct overlap kernel once, with its exact coefficient \(m-2\), and then consumes the same D1-C majorant; it neither identifies the two kernels nor inserts an additional factor \(m\).  The one-torus McDiarmid bridge itself uses only the disjoint class, so (1.7) is a normalization check, not permission to decondition a scalar carry-contaminated integral.

## 2. A direct bound for the layer-restricted prime transform

### 2.1 MMR local theorem — CITED

For \(b=2\) and \(g=s_2\), Martin–Mauduit–Rivat Théorème 1 has \(\mu_g=1/2\), \(\sigma_g^2=1/4\), and \(d_g=1\).  For every fixed \(0<\delta_0<1/2\), uniformly in \(y\ge2\), \(\theta\in\mathbb R\), and \(k\in\mathbb Z\),
\[
 \sum_{\substack{p\le y\\s_2(p)=k}}e(p\theta)
 =G_k(y)\sum_{p\le y}e(p\theta)
 +O_{\delta_0}\!\left(\frac{\pi(y)}{(\log y)^{1-\delta_0}}\right),
 \tag{2.1}
\]
where
\[
 G_k(y)=\frac1{\sqrt{2\pi(1/4)\log_2y}}
 \exp\!\left(-\frac{(k-\tfrac12\log_2y)^2}{2(1/4)\log_2y}\right).
 \tag{2.2}
\]
The cited theorem is uniform in the additive phase \(\theta\); this uniformity is the arithmetic input that is absent from the earlier absolute layer-tail bound.

### 2.2 Layer-transform lemma — CITED→PROVED

**Lemma GPT6-LT.** For every \(\delta>0\), uniformly in \(\theta\),
\[
 |P_K(\theta)|
 \ll_\delta m\sup_{2\le y\le X}\left|\sum_{p\le y}e(p\theta)\right|
      +X m^{-1/2+\delta}.
 \tag{2.3}
\]

**Proof (PROVED from (2.1)).** Put
\[
 \mathscr K_m=\{k+2:k\in K_m\}.
\]
The audited central window has
\[
 |\mathscr K_m|\ll\sqrt{m\log m}.
 \tag{2.4}
\]
Choose \(0<\delta_0<\min(\delta,1/2)\) in (2.1).  Summing (2.1) over \(k\in\mathscr K_m\) gives
\[
 A_K(y;\theta):=\sum_{\substack{p\le y\\s_2(p)\in\mathscr K_m}}e(p\theta)
 =\Gamma_K(y)\sum_{p\le y}e(p\theta)+O_\delta(ym^{-3/2+\delta}),
 \tag{2.5}
\]
uniformly for \(X/2\le y\le X\).  Indeed, Chebyshev's bound \(\pi(y)\ll y/\log y\), (2.4), and (2.1) give the displayed error after absorbing \(\sqrt{\log m}\) into \(m^\delta\).  Moreover
\[
 \Gamma_K(y)=\sum_{k\in\mathscr K_m}G_k(y)\ll1,
 \tag{2.6}
\]
because the Gaussian lattice sum in (2.2) is \(O(\sqrt m)\) and its prefactor is \(O(m^{-1/2})\).

Apply Abel summation to the dyadic block \((X/2,X)\).  The logarithmic weight costs at most \(O(m)\) times the supremum of the corresponding unweighted partial sums.  Equations (2.5)–(2.6) therefore give
\[
 \left|\sum_{\substack{X/2<p<X\\s_2(p)\in\mathscr K_m}}(\log p)e(p\theta)\right|
 \ll_\delta m\sup_{2\le y\le X}\left|\sum_{p\le y}e(p\theta)\right|
 +Xm^{-1/2+\delta}.
\]
Equation (1.4) proves (2.3). \(\square\)

**PROVED comparison with the old on-ramp.** The prior replacement \(P_K=P_{\rm all}+O(Xm^{-\kappa})\) had \(\kappa<2\eta_0\le0.34\), because it paid the entire outer-layer prime mass absolutely.  Lemma GPT6-LT instead factors the Gaussian layer profile against the additive prime phase and leaves an error at the \(m^{-1/2+o(1)}\) scale.  It therefore consumes the arithmetic of primes and does not contradict W16-TM or W17-RIESZ.

### 2.3 Middle dyadic pockets — CITED→PROVED

Fix \(0<\varepsilon<1/2\).  Let
\[
 \theta=\frac a{2^r}+\beta,\qquad a\ \mathrm{odd},\qquad
 \varepsilon m\le r\le(1-\varepsilon)m,
 \qquad |\beta|\le X^{-1}m^{-\gamma}.
 \tag{2.7}
\]
Vaughan's classical estimate at the exact reduced rational \(a/q\), \(q=2^r\), is
\[
 \sum_{n\le y}\Lambda(n)e(an/q)
 \ll(\log X)^4\left(yq^{-1/2}+y^{4/5}+y^{1/2}q^{1/2}\right).
 \tag{2.8}
\]
For all large \(m\), the range in (2.7) lies inside
\[
 X^{\varepsilon/2}\le q\le X^{1-\varepsilon/2}.
\]
If a formulation of (2.8) is restricted to \(q\le y\), then for \(y<q\) the trivial bound is at most \(q\log y\ll X^{1-\varepsilon/2}m\), so the same power-saving conclusion holds uniformly in \(2\le y\le X\).  Consequently (2.8), this trivial complementary range, removal of prime powers, and partial summation imply
\[
 \sup_{2\le y\le X}\left|\sum_{p\le y}e(pa/q)\right|
 \ll_\varepsilon X^{1-\eta}m^4,
 \qquad \eta=\min(\varepsilon/4,1/5)>0.
 \tag{2.9}
\]
Abel summation from the exact rational to \(a/q+\beta\) costs at most
\[
 1+2\pi X|\beta|\le1+2\pi m^{-\gamma}=O(1).
 \tag{2.10}
\]
Thus the upper-half condition \(|\beta|\le q^{-2}\) is unnecessary: (2.8) is applied at the exact rational and (2.10) transports the result to the arc.  Combining (2.3), (2.9), and (2.10), for every \(\delta>0\),
\[
 \sup_{\theta\ \mathrm{satisfying}\ (2.7)}|P_K(\theta)|
 \ll_{\varepsilon,\delta}Xm^{-1/2+\delta}.
 \tag{2.11}
\]
This is the sole arithmetic estimate used in the proof of (GPT6-1).

## 3. Proof of the widened middle-spine theorem

### 3.1 Arc family and Q2W — PROVED

For every integer \(r\in[\varepsilon m,(1-\varepsilon)m]\), choose a set \(\mathcal A_r\) of odd residues modulo \(2^r\) satisfying
\[
 |\mathcal A_r|\le C_0m^B.
\]
Define
\[
 \mathfrak S_m=\bigcup_r\ \bigcup_{a\in\mathcal A_r}
 \left\{\theta\in\mathbb T:\left\|\theta-\frac a{2^r}\right\|\le X^{-1}m^{-\gamma}\right\}.
 \tag{3.1}
\]
There are \(O(m^{B+1})\) centers, so
\[
 \operatorname{meas}(\mathfrak S_m)\ll X^{-1}m^{B+1-\gamma}.
 \tag{3.2}
\]

Let \(W\) be fixed, odd, and squarefree.  The Q2W major arcs include every reduced denominator dividing \(2W\), not merely the odd divisors.  A reduced dyadic center in (3.1) has denominator \(2^r\), with \(r\to\infty\).  Its distance from a distinct reduced rational of denominator dividing \(2W\) is at least \(c_W2^{-r}\gg_W X^{-1+\varepsilon/2}\), whereas both the fixed-\(W\) major radius and the radius in (3.1) are \(X^{-1}m^{O(1)}\).  Hence
\[
 \mathfrak S_m\subset\mathbb T\setminus\mathfrak M_m(W)
 \tag{3.3}
\]
for all sufficiently large \(m\).  This explicitly retains every even arc required by Q2W.

### 3.2 Main factor and bridge residual — PROVED

Put \(\Delta=\gamma-B>0\), and choose \(\delta=\Delta/8\) in (2.11).  Equations (1.6), (2.11), (3.2), and \(|D|\le m^4/4\) give
\[
 \begin{aligned}
 \frac1{16N}\int_{\mathfrak S_m}|D|\,|P_K|^2
 &\ll \frac1N\,m^4\,(X^2m^{-1+2\delta})
       (X^{-1}m^{B+1-\gamma})\\
 &\ll m^{B+4-\gamma+2\delta}
 =m^{4-3\Delta/4},
 \end{aligned}
 \tag{3.4}
\]
because \(X/N=4\).  The residual term in (1.6) satisfies
\[
 \begin{aligned}
 \frac1N\int_{\mathfrak S_m}|R|\,|P_K|
 &\ll \frac1N(Xm^{7/2}\sqrt{\log m})(Xm^{-1/2+\delta})
       (X^{-1}m^{B+1-\gamma})\\
 &\ll m^{B+4-\gamma+\delta}\sqrt{\log m}
 \ll m^{4-3\Delta/4}.
 \end{aligned}
 \tag{3.5}
\]
The last inequality uses \(\sqrt{\log m}\le m^{\Delta/8}\) for large \(m\).  Equations (3.4)–(3.5) prove (GPT6-1), in fact with the stronger displayed exponent \(4-3(\gamma-B)/4\); the headline uses the looser \(4-(\gamma-B)/2\) for stability under harmless logarithms.

### 3.3 Quantile normalization — PROVED

At every fixed \(\ell\), \(c_\ell>0\) is fixed before \(m\to\infty\).  Dividing (GPT6-1) by \(c_\ell^2m^4\) gives \(O(c_\ell^{-2}m^{-(\gamma-B)/2})\to0\).  Thus the partial closure survives the exact inner-limit-first quantile normalization used by R-minor.  No assertion is made that the union (3.1) exhausts a positive fraction of the full masked minor integral.

## 4. Walls, boundary, and the remaining lemma

### 4.1 Compliance — PROVED/CITED

**PROVED.** W14-RESTRICTION is not used: no fixed-\(p>2\) restriction/Hölder estimate appears.

**PROVED.** W15-SPINE-POINTWISE is not contradicted: the theorem spends MMR's digit-layer arithmetic, restricts to only \(O(m^{B+1})\) centers, and requires the strict volume gain \(\gamma>B\).  At the boundary \(\gamma=B\), (3.4)–(3.5) return \(m^{4+o(1)}\), exactly the critical stopping scale.

**PROVED.** No two-prime layer swap is used.  The layer restriction is retained inside \(P_K\) and is estimated directly by MMR; this routes around the audited \(m^{1-2\eta_0}\) loss.

**PROVED.** The prime arithmetic enters through the β-uniform MMR theorem and Vaughan's prime exponential sum.  Hence the proof is outside the soft-input class pre-refuted by W16-TM/W17-RIESZ.

**PROVED (MMR scope rider).** MMR is used only for the one-prime transform \(P_K\) in Lemma GPT6-LT; no prime-pair analogue of its theorem is asserted.  The factor \(|P_K|^2\) appears only after the independent U5-BR algebraic bridge (1.5), and the proof then applies the one-prime pointwise bound to each displayed factor on the sparse set \(\mathfrak S_m\).  Thus this argument gives only the volume-assisted partial (GPT6-1), not an MMR asymptotic or cancellation theorem for the full masked prime-prime object.

**PROVED.** The full fixed-\(W\) arc family is \(q\mid2W\); equation (3.3) checks the Q2W rider explicitly.

### 4.2 Exact boundary lemma — LEMMA-CONDITIONAL

The following displayed statement would remove the strict polynomial narrowing for finitely many numerators on every middle dyadic level.

**LEMMA GPT6-PLUS (unproved).** There exists \(\sigma>0\) such that, uniformly for
\[
 \theta=\frac a{2^r}+\beta,\quad a\ \mathrm{odd},\quad
 \varepsilon m\le r\le(1-\varepsilon)m,\qquad |\beta|\le X^{-1},
\]
one has
\[
 |P_K(\theta)|\ll_{\varepsilon}Xm^{-1/2-\sigma}.
 \tag{4.1}
\]

**LEMMA-CONDITIONAL.** Lemma GPT6-PLUS and U5-BR imply (GPT6-1) with \(B=\gamma=0\), uniformly over \(O(m)\) centers (finitely many selected numerators at each of a positive-density set of exponents).  Indeed, (3.4) gains \(m^{-2\sigma}\) and (3.5) gains \(m^{-\sigma}\).

**GAP.** MMR Théorème 1 as presently stated gives a per-layer error \(\pi(X)/(\log X)^{1-o(1)}\).  Summing the \(O(\sqrt{m\log m})\) layers and restoring the logarithmic prime weight lands at \(Xm^{-1/2+o(1)}\), not (4.1).  A proof of (4.1) therefore requires cancellation across the layer errors or a genuinely joint estimate; it does not follow by changing constants in the cited local theorem.

**GAP.** Closing all \(2^{r-1}\) odd numerators at a proportional dyadic level is much stronger than Lemma GPT6-PLUS and returns the signed opposite-class dispersion problem.  Nothing in this manuscript claims that estimate.

## 5. Fail-closed scorecard

- **PROVED:** the exact McDiarmid upper-side inequality (1.6), with all \(N,X,1/16\) factors displayed.
- **PROVED:** the \(|A\cap B|=1\) overlap multiplicity is \(m-2\); it is distinct from the native Johnson multiplicity \(m-k-1\), and both are controlled once by the shiftwise D1-C majorant.
- **CITED→PROVED:** the β-uniform MMR theorem yields the direct layer-transform bound (2.3), and with Vaughan gives (2.11) throughout both halves of the middle dyadic range.
- **PROVED:** the partial middle-spine closure (GPT6-1), including Q2W and \(c_\ell^{-2}\) normalization.
- **GAP:** natural-radius boundary \(\gamma=B\); Lemma GPT6-PLUS is sufficient and unproved.
- **GAP:** the full numerator families, the full T1 integral, and T2–T5.
- **FULL T1–T5 CLOSED:** \(0/5\).  **Partial closed:** every exponent in a fixed positive-length interval \([\varepsilon,1-\varepsilon]\) for \(O(m^B)\) chosen odd numerators per exponent at width \(X^{-1}m^{-\gamma}\), \(\gamma>B\).
