# INTERNAL ROUTE-B SUBAUDIT — genuine Möbius coefficients and the signed Linnik residue

**STATUS: INTERNAL SUBAUDIT; NO BLACKBOARD ENTRY. [PROVED]** This manuscript tests
whether the signs in the actual Vaughan Type-I packets automatically cancel the
low-order modular aliases isolated in *ENDGAME_GPT3_FAMILY_DISPERSION.md*.

**Verdict. [PROVED/GAP, scope pinned]**

1. **[PROVED]** The simplest signed divisor packet has an exact conductor
   decomposition. All Möbius cancellation at conductor \(q\) is compressed into one
   explicit partial Möbius coefficient \(\gamma(q)\), and the Linnik square contains
   the nonnegative factor \(|\gamma(q)|^2\).
2. **[PROVED]** Nonsquarefree conductors are killed exactly. For squarefree
   \(U/2<q\le U\), no co-divisor exists and
   \(\gamma(q)=\mu(q)(L-\log q)/q\): the Möbius signs give no cancellation.
3. **[CITED\(\to\)PROVED]** Bang--Zsigmondy supplies an unconditional sequence of
   squarefree \(q\perp W\) with \(\operatorname{ord}_q(2)=T\), \(q\gg T^5\), and
   \(q\mid2^T-1\). Thus the earlier Mersenne modular-alias mechanism survives the
   squarefree support of the genuine \(\mu\)-coefficients.
4. **[PROVED]** With the legitimate Vaughan choices \(U=q\) and
   \(V<T/8\), the combined actual Type-I packet has a primitive conductor-\(q\)
   Fourier coefficient \(\mu(q)\log2+o(1)\) on the dyadic odd interval. The second
   Type-I term removes only \(O((\log T)^2/q)\). Therefore only the signed Type-II
   packet can cancel this mode in the full Vaughan identity.
5. **[PROVED]** Native masks do not suppress a pure primitive phase. On every
   fixed-positive-density label subfamily, a normalized dual phase produces
   \((\delta/1024+o(1))m^4\) masked synthesis energy.
6. **[GAP]** Transporting the nonzero interval coefficient into a separate native
   conductor component, and cancellation between that component and the genuine
   Type-II packet, are not proved. No positive-density part of T4 is closed. What is
   refuted is a completed packetwise/absolute Linnik route, not a fully signed
   Vaughan proof.

No L-function, zero-density estimate, Gram matrix, scalar carry surrogate, or
individual prime-pair asymptotic is used.

---

## 1. Native masked phase resonance

Let
\[
\mathcal Q_m=\{Q=(B,C):|B|=|C|=2,\ B\cap C=\varnothing\},\qquad
M_m=|\mathcal Q_m|=6\binom m4.
\]
Write
\[
h_Q=\sum_{b\in B}2^b-\sum_{c\in C}2^c,\qquad
M_Q(x)=1_{\{x_B=0,\ x_C=1\}},\qquad
T_Qx=x+\mathbf1_B-\mathbf1_C.
\]
Then \(\iota(T_Qx)=\iota(x)+h_Q\) whenever \(M_Q(x)=1\).

For a subfamily \(\mathcal S\subset\mathcal Q_m\), label coefficients
\(\lambda_Q\), and a cube field \(v\), define the native masked synthesis
\[
 \mathscr T_{\mathcal S,\lambda}v(x)
 :=\sum_{Q\in\mathcal S}\lambda_QM_Q(x)v(T_Qx).            \tag{1.1}
\]

**Lemma 1 (exact phase alignment). [PROVED]** Fix odd \(q\), \((a,q)=1\), and put
\[
 v_{a,q}(x)=e(a\iota(x)/q),\qquad
 \lambda_Q=|\mathcal S|^{-1/2}e(-ah_Q/q).
\]
Then
\[
 \mathscr T_{\mathcal S,\lambda}v_{a,q}(x)
 =|\mathcal S|^{-1/2}v_{a,q}(x)A_{\mathcal S}(x),\qquad
 A_{\mathcal S}(x):=\sum_{Q\in\mathcal S}M_Q(x).          \tag{1.2}
\]

**Proof. [PROVED]** On the mask \(M_Q(x)=1\),
\[
 e(-ah_Q/q)v_{a,q}(T_Qx)
 =e(-ah_Q/q)e(a(\iota(x)+h_Q)/q)=v_{a,q}(x).
\]
Summing gives (1.2).

**Lemma 2 (every positive-density subfamily has critical native phase energy).
[PROVED]** If \(|\mathcal S|\ge\delta M_m\), with fixed \(\delta>0\), then on the
banked central collar
\[
 2^{-m}\sum_{x:\,|x|\in K_m}
 |\mathscr T_{\mathcal S,\lambda}v_{a,q}(x)|^2
 \ge\left(\frac{\delta}{1024}+o_\delta(1)\right)m^4.      \tag{1.3}
\]

**Proof. [PROVED]** Every fixed label mask has full-cube density \(2^{-4}\).
After four bits are fixed, the remaining Hamming weight is binomial on \(m-4\)
coordinates, so the mission collar retains \(1-o(1)\) of every mask, uniformly in
the label. Hence
\[
 2^{-m}\sum_{|x|\in K_m}A_{\mathcal S}(x)
 =(1-o(1))\frac{|\mathcal S|}{16}.                       \tag{1.4}
\]
Cauchy--Schwarz on the collar gives
\[
 2^{-m}\sum_{|x|\in K_m}A_{\mathcal S}(x)^2
 \ge(1-o(1))\frac{|\mathcal S|^2}{256}.                  \tag{1.5}
\]
Divide by \(|\mathcal S|\) using (1.2), then use
\(|\mathcal S|\ge\delta M_m=(\delta/4+o(1))m^4\).

**Interpretation. [PROVED, method scoped]** Neither the four native masks nor
positive-density thinning removes a primitive arithmetic phase once the dual label
coefficients align with it. This is an operator statement used in a Linnik
duality/second-moment argument; it is not a claim that the unweighted T4 sum itself
chooses these phases.

---

## 2. The exact signed divisor/gcd sum

Only odd divisors matter on the embedded odd interval. For a cutoff \(U\), define
\[
 A_U(n):=\sum_{\substack{d\le U\\d\ {\rm odd}\\d\mid n}}\mu(d),\qquad
 C_U(n):=\sum_{\substack{d\le U\\d\ {\rm odd}\\d\mid n}}\mu(d)\log d,
\]
and, for a fixed real \(L\),
\[
 P_{U,L}(n):=LA_U(n)-C_U(n)
 =\sum_{\substack{d\le U\\d\ {\rm odd}\\d\mid n}}
   \mu(d)(L-\log d).                                      \tag{2.1}
\]
This is the exact periodic core obtained from the first Vaughan packet
\(\sum_{d\le U,d\mid n}\mu(d)\log(n/d)\) by freezing \(\log n=L\).

**Lemma 3 (gcd form). [PROVED]** For every integer shift \(h\),
\[
\left\langle A_U(n)\overline{A_U(n+h)}\right\rangle
=\sum_{\substack{d,e\le U\\d,e\ {\rm odd}\\(d,e)\mid h}}
\frac{\mu(d)\mu(e)}{[d,e]},                              \tag{2.2}
\]
where \(\langle\cdot\rangle\) is the average over any common period.

**Proof. [PROVED]** The two divisibility conditions \(d\mid n\) and
\(e\mid n+h\) are compatible exactly when \((d,e)\mid h\); when compatible, their
simultaneous residue class has density \(1/[d,e]\). Expand the two divisor sums.

Equation (2.2) is signed and its individual gcd levels need not be positive.
The conductor form below evaluates all of that Möbius cancellation exactly.

**Lemma 4 (exact conductor coefficient). [PROVED]** One has the finite Fourier
expansion
\[
 P_{U,L}(n)=
 \sum_{\substack{q\le U\\q\ {\rm odd}}}\gamma_{U,L}(q)
 \sum_{\substack{a\bmod q\\(a,q)=1}}e(an/q),             \tag{2.3}
\]
where
\[
 \gamma_{U,L}(q):=
 \sum_{\substack{d\le U\\q\mid d\\d\ {\rm odd}}}
 \frac{\mu(d)(L-\log d)}{d}.                             \tag{2.4}
\]
If \(q\) is not squarefree, then \(\gamma_{U,L}(q)=0\). If \(q\) is squarefree,
\[
 \gamma_{U,L}(q)=\frac{\mu(q)}q
 \sum_{\substack{k\le U/q\\(k,q)=1\\k\ {\rm odd}}}
 \frac{\mu(k)(L-\log q-\log k)}k.                        \tag{2.5}
\]

**Proof. [PROVED]** Insert
\[
 1_{d\mid n}=\frac1d\sum_{b\bmod d}e(bn/d)
\]
into (2.1), reduce each fraction \(b/d\) to its unique primitive conductor \(q\),
and group equal reduced characters. A reduced character of conductor \(q\) occurs
once for every \(d\) divisible by \(q\), yielding (2.4). If \(q\) is nonsquarefree,
every such \(d\) is nonsquarefree and \(\mu(d)=0\). For squarefree \(q\), write
\(d=qk\); nonzero terms require \((k,q)=1\), and
\(\mu(qk)=\mu(q)\mu(k)\), giving (2.5).

**Lemma 5 (exact signed Linnik square). [PROVED]** For arbitrary complex \(z_Q\),
\[
\begin{aligned}
&\left\langle\left|\sum_{Q\in\mathcal Q_m}
 z_QP_{U,L}(n+h_Q)\right|^2\right\rangle\\
&\quad=
\sum_{\substack{q\le U\\q\ {\rm odd}}}|\gamma_{U,L}(q)|^2
\sum_{\substack{a\bmod q\\(a,q)=1}}
\left|\sum_Qz_Qe(ah_Q/q)\right|^2.                       \tag{2.6}
\end{aligned}
\]

**Proof. [PROVED]** Substitute (2.3). Distinct reduced rational characters are
orthogonal over a common period. The shift \(h_Q\) contributes \(e(ah_Q/q)\).

**Möbius-cancellation verdict. [PROVED]** The signs do not create cancellation
between conductors in (2.6); they only change the scalar \(\gamma_{U,L}(q)\), which
is then squared. In particular:

* nonsquarefree \(q\) are annihilated exactly;
* squarefree conductors may be attenuated by the partial sums in (2.5);
* if \(U/2<q\le U\) is squarefree, then only \(k=1\) occurs and
\[
 \gamma_{U,L}(q)=\frac{\mu(q)}q(L-\log q).               \tag{2.7}
\]
Thus there is no Möbius cancellation at a squarefree top conductor.

---

## 3. Squarefree low-order moduli that escape every fixed \(W\)

**CITED INPUT (Bang--Zsigmondy theorem, exact consumed form).** For every integer
\(d>1\), \(d\ne6\), the number \(2^d-1\) has a prime divisor \(p_d\) which divides
no \(2^j-1\) with \(1\le j<d\). Consequently
\(\operatorname{ord}_{p_d}(2)=d\). This is the classical Bang--Zsigmondy theorem;
it is algebraic and uses no L-function.

**Proposition 6 (squarefree Mersenne-order sequence). [PROVED from the cited
theorem]** Fix odd squarefree \(W\). There are arbitrarily large pairs \((T,q)\) such
that
\[
 q\ {\rm is\ odd\ and\ squarefree},\qquad (q,W)=1,\qquad
 \operatorname{ord}_q(2)=T,\qquad q\mid2^T-1,\qquad
 q\ge\frac{T^5}{210}.                                     \tag{3.1}
\]

**Proof. [PROVED from Bang--Zsigmondy]** Choose a sufficiently large multiple
\(T\) of \(210\), and let
\[
 d_1=T,\quad d_2=T/2,\quad d_3=T/3,\quad d_4=T/5,\quad d_5=T/7.
\]
Put
\[
 D_W:=\max\bigl(\{1\}\cup
 \{\operatorname{ord}_p(2):p\mid W\}\bigr).
\]
Choose \(T\) so that every \(d_i>D_W\) and none equals \(6\). For each \(d_i\),
take a primitive prime \(p_i=p_{d_i}\). The five primes are distinct because their
orders are distinct, and none divides \(W\). Set \(q=\prod_{i=1}^5p_i\). Then \(q\)
is squarefree and coprime to \(W\). Since \(d_i\mid T\), every \(p_i\mid2^T-1\),
so \(q\mid2^T-1\), while
\[
 \operatorname{ord}_q(2)=\operatorname{lcm}(d_1,\ldots,d_5)=T.
\]
Finally \(p_i\equiv1\pmod{d_i}\), so
\[
 q\ge\prod_i(d_i+1)>\prod_i d_i=T^5/210.
\]

Set from now on
\[
 m=q+1,\qquad U=q.                                        \tag{3.2}
\]
Then \(q=m-1\asymp\log X\), where \(X\) is the ambient dyadic scale, and
\(\operatorname{ord}_q(2)=T\ll m^{1/5}\).

**Corollary 7 (squarefree modular aliases). [PROVED]** The shifts \(h_Q\bmod q\)
occupy at most \(T^4\) residue classes. Hence
\[
 \#\{(Q,Q'):q\mid h_Q-h_{Q'}\}\ge\frac{M_m^2}{T^4}.       \tag{3.3}
\]
Every fixed-positive-density subfamily \(\mathcal S\) similarly has at least
\[
 \frac{|\mathcal S|^2}{T^4}-|\mathcal S|                 \tag{3.4}
\]
ordered modular collisions between distinct labels.

**Proof. [PROVED]** Since \(2^a\bmod q\) depends only on \(a\bmod T\), a signed
four-power shift has at most \(T^4\) possible residues. Apply Cauchy--Schwarz to
the residue occupancies and subtract the literal diagonal for (3.4).

**Quantitative consequence. [PROVED]** The ratio between (3.3) and the
uniform-residue benchmark \(M_m^2/q\) is at least
\[
 \frac q{T^4}\ge\frac T{210}\longrightarrow\infty.        \tag{3.5}
\]
Unlike the original modulus \(2^t-1\), this \(q\) is squarefree, so
\(\mu(q)=-1\) and the genuine Vaughan Möbius coefficients do not delete it.

---

## 4. The actual combined Vaughan Type-I coefficient

Let \(\mathcal I=[X,2X)\cap(2\mathbb Z+1)\), with
\(N=|\mathcal I|\asymp X\), and define the first Vaughan packet
\[
 T_U(n):=\sum_{\substack{d\le U\\d\mid n}}\mu(d)\log(n/d).             \tag{4.1}
\]
For the standard two-parameter Vaughan identity, the other Type-I packet is
\[
 R_{U,V}(n):=\sum_{\substack{d\le U,\ \ell\le V\\d\ell\mid n}}
 \mu(d)\Lambda(\ell).                                      \tag{4.2}
\]
On the mission interval, the combined Type-I part is \(T_U-R_{U,V}\); the
standalone \(\Lambda_{\le V}(n)\) term vanishes.

For \((a,q)=1\), put
\[
 \widehat F_{\mathcal I}(a/q)
 :=N^{-1}\sum_{n\in\mathcal I}F(n)e(-an/q).               \tag{4.3}
\]

**Lemma 8 (actual primitive coefficient). [PROVED]** Let \(q\) be the squarefree
modulus in Proposition 6, take \(U=q\), and suppose
\[
 2\le V<T/8.
\]
Then, uniformly in \((a,q)=1\),
\[
\widehat{(T_U-R_{U,V})}_{\mathcal I}(a/q)
=\frac{\mu(q)}q\left(
\log(X/q)+(2\log2-1)-\sum_{\substack{\ell\le V\\\ell\ {\rm odd}}}
\frac{\Lambda(\ell)}{\ell}\right)
+O\!\left(\frac{q^2V^2\log X}{N}\right).                 \tag{4.4}
\]

**Proof. [PROVED]** In (4.1), the \(d=q\) channel has \(n=qk\), so its phase is
identically one and elementary summation gives
\[
 N^{-1}\sum_{\substack{n\in\mathcal I\\q\mid n}}\log(n/q)
 =q^{-1}\bigl(\log(X/q)+(2\log2-1)\bigr)
  +O(q\log X/N).
\]
Here \(2\log2-1\) is the average of \(\log(t/X)\) on
\([X,2X)\); the displayed error includes the two endpoints of the odd
arithmetic progression.  (Retaining this constant is not needed for Corollary 9,
but makes the finite-interval normalization explicit.)
For every \(d<q\), the phase on successive odd multiples of \(d\) has ratio
\(e(-2ad/q)\ne1\), so its partial sums are \(O(q)\). Partial summation gives
\(O(q\log X)\) for each \(d\), and summing over \(d<q\) gives
\(O(q^2\log X/N)\) after normalization.

For (4.2), a channel has primitive conductor \(q\) only if \(q\mid d\ell\).
Every prime factor of \(q\) is at least
\(\min_i(d_i+1)>T/7\), while \(V<T/8\); hence \(\ell\le V\) contains no prime
factor of \(q\). Thus \(q\mid d\), and since \(d\le U=q\), necessarily \(d=q\).
Its exact main coefficient is
\(\mu(q)q^{-1}\sum_{\ell\le V,\ \ell\ {\rm odd}}\Lambda(\ell)/\ell\).
For every remaining pair \((d,\ell)\), the ratio
\(e(-2ad\ell/q)\) is nontrivial and its partial sums are \(O(q)\). Hence their
normalized total is at most
\[
 \frac qN\sum_{d\le q}\sum_{\ell\le V}\Lambda(\ell)
 \ll \frac{q^2V\log V}{N}
 \ll \frac{q^2V^2\log X}{N}.
\]
The endpoint errors in the main \(d=q\) channels are smaller than the same
displayed bound. This proves (4.4).

**Corollary 9 (no Type-I Möbius cancellation on the constructed sequence).
[PROVED]** Use the mission scale \(X=2^{m+O(1)}\), \(m=q+1\), and take
\(V=\lfloor T/9\rfloor\). Then
\[
 \widehat{(T_U-R_{U,V})}_{\mathcal I}(a/q)
 =\mu(q)\log2+o(1).                                      \tag{4.5}
\]

**Proof. [PROVED]** Trivially
\[
 \sum_{\ell\le V}\frac{\Lambda(\ell)}{\ell}
 \le\sum_{\ell\le V}\frac{\log\ell}{\ell}
 =O((\log V)^2).
\]
Since \(q=m-1\ge T^5/210\), both \(\log q\) and \((\log V)^2\) are \(o(m)\);
the polynomial error in (4.4) is exponentially small. Therefore
\[
 q^{-1}\log(X/q)=\frac{m\log2+O(\log m)}{m-1}=\log2+o(1).
\]

**Lemma 10 (the fixed-\(W\) model has no matching unmasked conductor).
[PROVED]** For the same \(q\perp W\) and every \((a,q)=1\),
\[
 \widehat{\beta_W}_{\mathcal I}(a/q)=O_W(q/N)=o(1).       \tag{4.6}
\]

**Proof. [PROVED]** Split the odd interval into its finitely many residue classes
modulo \(W\). On each progression, successive phases have ratio
\(e(-2aW/q)\ne1\), because \(q\) is odd and \((q,W)=1\); their partial sums are
\(O(q)\).
The fixed \(W\)-weight is bounded, so division by \(N\) gives the result.

**Exact Vaughan implication. [PROVED]** In the full identity
\[
\Lambda=\mu_{\le U}*\log+\Lambda_{\le V}
-\mu_{\le U}*1*\Lambda_{\le V}
+\mu_{>U}*1*\Lambda_{>V},                                \tag{4.7}
\]
the first and third displayed terms on the right are precisely the combined
Type-I packet above, and \(\Lambda_{\le V}\) vanishes on \(\mathcal I\). Consequently
the nonzero conductor-\(q\) coefficient (4.5) can disappear from the full
\(\Lambda/2-\beta_W\) sum only through cancellation with the signed Type-II packet
\(\mu_{>U}*1*\Lambda_{>V}\); Lemma 10 rules out the fixed-\(W\) model at the
unmasked interval-coefficient level.

---

## 5. Exact obstruction and remaining lemma

**Proposition 11 (completed packetwise implication). [PROVED implication;
completion hypothesis CONDITIONAL]** Consider
any Route-B proof that:

1. opens \(\Lambda\) with (4.7);
2. separates the Type-I and Type-II packets by triangle inequality or Cauchy;
3. completes the interval coefficient (4.5) into a separate pure
   conductor-\(q\) component before applying the native synthesis; and
4. bounds each conductor through a complete-family Linnik norm while preserving
   the native masks.

On the squarefree sequence of Proposition 6, its Type-I conductor-\(q\) projection
has coefficient \(\log2+o(1)\) by (4.5). For every positive-density label
subfamily, Lemma 2 gives native masked dual energy
\[
 \left(\frac{\delta(\log2)^2}{1024}+o_\delta(1)\right)m^4.             \tag{5.1}
\]
Therefore that completed packetwise proof cannot yield \(o(m^4)\).

**Proof. [PROVED under the stated completion hypothesis]** The completed
conductor-\(q\) component has scalar coefficient (4.5) multiplying the primitive
character \(v_{a,q}\). Apply Lemma 2. A triangle/Cauchy separation must pay the norm
of this component and cannot use the Type-II cancellation identified after (4.7).

**Scope boundary. [PROVED]** Proposition 11 does not prove that rational completion
commutes with the native digital masks; that is a substantive missing interface.
Nor does it lower-bound the complete prime field \(g=\nu-\beta_W\), because the
Type-II packet and the \(W\)-model may
cancel the Type-I projection before norms are taken. It also does not assert that
the all-one label vector realizes the dual phase. It refutes only packetwise or
absolute signed-dispersion arguments that discard precisely those cancellations.

**Remaining signed lemma (CONDITIONAL target).** A successful Route-B argument on
this channel must prove, natively on the four masks and uniformly for every fixed
\(W\), an \(o(1)\)-relative cancellation
\[
\Pi_{q,a}\!\left[
\frac12(\mu_{\le U}*\log-\mu_{\le U}*1*\Lambda_{\le V})
+\frac12(\mu_{>U}*1*\Lambda_{>V})-\beta_W
\right]
=o_W(1)                                                       \tag{SL}
\]
in the family \(L^2\) norm after the central collar, for the squarefree
\(q\asymp m\), \(\operatorname{ord}_q(2)=T\ll m^{1/5}\) above. Here
\(\Pi_{q,a}\) denotes the primitive additive conductor-\(q\) projection, and the
norm is the native masked synthesis norm of (1.1), not an unmasked interval norm.

**[GAP]** Neither Vaughan's identity, the exact near-Sidon census, divisor incidence,
nor the available pointwise prime exponential-sum bound proves the native
completion/mask interface or (SL). Equation (SL) is a genuine Type-I/Type-II
cross-packet cancellation statement; proving it would be new arithmetic input.

---

## 6. Fail-closed ledger

| Item | Outcome | Grade |
|---|---|---|
| Native positive-density phase resonance | \((\delta/1024+o(1))m^4\) for the normalized aligned dual phase | **PROVED** |
| Exact signed gcd sum | Equation (2.2) | **PROVED** |
| Exact Möbius conductor coefficient | Equations (2.3)--(2.5) | **PROVED** |
| Signed Linnik square | Nonnegative conductor sum (2.6) | **PROVED** |
| Nonsquarefree Mersenne modulus | Killed because \(\gamma(q)=0\) | **PROVED** |
| Squarefree low-order replacement | \(q\perp W\), \(\operatorname{ord}_q(2)=T\), \(q\ge T^5/210\) | **CITED Bang--Zsigmondy \(\to\) PROVED** |
| Actual combined Type-I coefficient | \(\mu(q)\log2+o(1)\) at \(U=q,V<T/8\) | **PROVED** |
| Cancellation within Type I | Insufficient; top conductor has no co-divisor cancellation | **PROVED** |
| Completed Type-I mode \(\to\) native masks | Lemmas 1--2 give the pure-mode norm, but completion need not commute with masks | **GAP / CONDITIONAL** |
| Cancellation with Type II | Exact necessary exit after the interface, equation (SL) | **GAP / CONDITIONAL** |
| Positive-density T4 subfamily closed | None | **0%; GAP remains** |

**Final result. [PROVED, scoped]** Genuine Möbius signs do remove nonsquarefree
conductors and can attenuate lower conductors, but they do not erase the Mersenne
alias mechanism. An unconditional squarefree low-order sequence survives, and its
actual Type-I interval coefficient is asymptotically \(\log2\). A pure primitive
phase has critical native masked norm on every positive-density subfamily. What
remains unproved is the completion-to-native interface and the signed Type-I/Type-II
cancellation across it.
