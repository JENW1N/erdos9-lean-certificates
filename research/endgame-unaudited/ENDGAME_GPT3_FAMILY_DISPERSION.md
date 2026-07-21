# INTERNAL ADVERSARIAL SUBAUDIT — native T4 and the near-Sidon/Linnik wall

**STATUS: INTERNAL SUBAUDIT; DO NOT ATTRIBUTE AS A NEW TEAM CALLSIGN.**  **[PROVED]**
This manuscript answers only the Route-B normalization question assigned internally:
what follows from the exact shift multiplicities, fourth moments, and divisor incidence
once the object is kept on its native masks? It does not claim Lemma R.

**[CITED-AUDITED INPUTS]** The inputs consumed below are the banked statements in
FABLE_B2_VERDICT.md, FABLE_U8_CENSUS_AUDIT.md, FABLE_U6_TOOLKIT_AUDIT.md, and
MATH_NOTES.md §§128, 131--133: the fixed-shift sieve majorant, the exact
shift-multiplicity census, the full pair-sum fourth moment, the model-cylinder census,
and the requirement that Route B be conditioned by a fixed odd squarefree \(W\) with
\(3\mid W\). No L-function, zero-density, Gram-matrix, or numerical input is used.

---

## 1. Native upper-vertex normalization

Let \(I_m=\{1,\ldots,m\}\), let \(K_m\subset\{0,\ldots,m\}\) be the banked central
lower-layer window, and let \(w:\{0,1\}^m\to\mathbb C\). For an upper vertex \(u\), set

\[
 U_2w(u):=\sum_{B\in\binom{\operatorname{supp}u}{2}}w(u-\mathbf1_B),\qquad
 V_m(w):=2^{-m}\!\sum_{u:\,|u|-2\in K_m}|U_2w(u)|^2.                 \tag{1.1}
\]

**Proposition 1 (exact native expansion). [PROVED]** One has

\[
 V_m(w)=D_0(w)+D_1(w)+D_2(w),                                      \tag{1.2}
\]

where, writing \(k=|x|\),

\[
 D_0(w)=2^{-m}\sum_{\substack{x:\,k\in K_m}}
          \binom{m-k}{2}|w(x)|^2,                                  \tag{1.3}
\]

\[
 D_1(w)=2^{-m}\sum_{\substack{x:\,k\in K_m}}(m-k-1)
 \sum_{\substack{a:x_a=0\\c:x_c=1}}
 w(x)\overline{w(x+e_a-e_c)},                                      \tag{1.4}
\]

and

\[
 D_2(w)=2^{-m}\sum_{\substack{(B,C):\ |B|=|C|=2\\B\cap C=\varnothing}}
 \sum_{\substack{x:\,|x|\in K_m\\x_B=0,\ x_C=1}}
 w(x)\overline{w(x+\mathbf1_B-\mathbf1_C)}.                        \tag{1.5}
\]

**Proof. [PROVED]** Expand the square in (1.1) over an ordered pair \((B,C)\) of
two-subsets of \(\operatorname{supp}u\). If \(B=C\), put \(x=u-\mathbf1_B\); a fixed
lower vertex \(x\) has exactly \(\binom{m-k}{2}\) possible added pairs, giving (1.3).
If \(B\cap C=\{s\}\), write \(B=\{s,a\}\), \(C=\{s,c\}\), and again put
\(x=u-\mathbf1_B\). Then \(x_a=0,x_c=1\), the other lower endpoint is
\(x+e_a-e_c\), and the common added coordinate \(s\) can be any zero of \(x\) except
\(a\), giving exactly \(m-k-1\) choices and (1.4). If \(B\cap C=\varnothing\), the
upper vertex is uniquely \(u=x+\mathbf1_B\), so the masks \(x_B=0,x_C=1\) and
multiplicity one give (1.5). These three cases partition all ordered \((B,C)\).

**[CITED-AUDITED CONSEQUENCE]** For \(w=g=\nu-\beta_W\), the banked estimates give
\(D_0=O_W(m^3)\) and \(D_1=O_W(m^3\operatorname{polylog}m)\). Hence the upper side of
T4 is exactly the upper side of the native masked \(D_2\), with no missing factor of
two and with the load-bearing one-exchange multiplicity \(m-k-1\), not \(m-2\).

---

## 2. What the exact near-Sidon census actually buys

For

\[
 \mathcal Q_m:=\{(B,C): |B|=|C|=2,\ B\cap C=\varnothing\},\quad
 M_m:=|\mathcal Q_m|=6\binom m4,
\]

put \(h_{B,C}=\sum_{b\in B}2^b-\sum_{c\in C}2^c\) and
\(r_m(h)=\#\{Q\in\mathcal Q_m:h_Q=h\}\).

**[CITED-AUDITED EXACT CENSUS]** For \(m\ge8\), \(r_m(h)\le3\), and if
\(n_j=\#\{h:r_m(h)=j\}\), then

\[
\begin{aligned}
n_3&=(m-4)(m-5),\\
n_2&=(m-4)(m^2-6m+11),\\
n_1&=\frac{(m-1)(m^3-13m^2+66m-112)}4.                    \tag{2.1}
\end{aligned}
\]

Moreover

\[
 E_m:=\sum_h r_m(h)^2
 =M_m+2(m-4)^2(m+1)
 =\frac{m^4+2m^3-45m^2+58m+128}{4}.                     \tag{2.2}
\]

**Corollary 2 (density-one injective reduction). [PROVED]** The labels whose shifts
are unique have cardinality \(n_1=M_m-(2m^3-17m^2+43m-28)\), hence

\[
 \frac{n_1}{M_m}=1-\frac8m+O(m^{-2}).                    \tag{2.3}
\]

The collision-label family has exactly

\[
 2n_2+3n_3=2m^3-17m^2+43m-28=O(m^3)                     \tag{2.4}
\]

members.

**Proof. [PROVED]** A shift of multiplicity \(j\) contributes \(j\) labels. Thus the
collision-label count is \(2n_2+3n_3\). Substitution of (2.1), followed by subtraction
from \(M_m=6\binom m4\), gives (2.3)--(2.4).

For the actual masked correlation in (1.5), write

\[
 C_Q(w):=2^{-m}\sum_{\substack{x:\,|x|\in K_m\\x_B=0,\ x_C=1}}
 w(x)\overline{w(x+\mathbf1_B-\mathbf1_C)}.              \tag{2.5}
\]

**Corollary 3 (collision labels close, but have zero density). [PROVED from a
CITED sieve input]** For \(w=g\), the banked per-shift sieve majorant and the
Rosser--Schoenfeld/Mertens bound \(n/\varphi(n)\ll\log\log(n+2)\) give

\[
 \sum_{Q:\,r_m(h_Q)>1}|C_Q(g)|
 \ll_W m^3\log m=o_W(m^4).                               \tag{2.6}
\]

**Proof. [PROVED from the cited input]** The banked majorant is
\(|C_Q(g)|\ll_W1+|h_Q|/\varphi(|h_Q|)\). Since
\(0<|h_Q|<2^{m+2}\), it is \(O_W(\log m)\). Multiply by (2.4).

**Proposition 4 (the strongest native family-Cauchy consequence). [PROVED]** After
removing (2.6),

\[
 |D_2(g)|
 \le \sqrt{n_1}\left(\sum_{Q:\,r_m(h_Q)=1}|C_Q(g)|^2\right)^{1/2}
       +o_W(m^4).                                         \tag{2.7}
\]

Consequently a sufficient family-variance estimate is

\[
 \sum_{Q:\,r_m(h_Q)=1}|C_Q(g)|^2=o_W(m^4),               \tag{FV}
\]

and, in the outer \(c_\ell\)-currency, a limsup bound
\(\sum|C_Q|^2\le\varepsilon_\ell m^4\) is useful only if
\(\sqrt{\varepsilon_\ell}=o(c_\ell^2)\), equivalently
\(\varepsilon_\ell=o(c_\ell^4)\).

**Proof. [PROVED]** Equation (2.7) is Cauchy--Schwarz on the \(n_1\) remaining
labels. Since \(\sqrt{n_1}=(\tfrac12+o(1))m^2\), (FV) gives \(o_W(m^4)\).
The displayed \(c_\ell\)-condition follows by dividing
\(\sqrt{n_1\varepsilon_\ell m^4}= (\tfrac12+o(1))\sqrt{\varepsilon_\ell}m^4\)
by \(c_\ell^2m^4\).

**Failure conclusion 1. [PROVED, input-class scoped]** The exact near-Sidon census
changes the native Cauchy constant from \(\sqrt{M_m}\) to
\(\sqrt{n_1}=\sqrt{M_m}(1-4/m+O(m^{-2}))\) after a sieve-assisted removal. This is
only a \(1+O(1/m)\) constant refinement; it supplies neither an \(m^{-\delta}\) gain
nor the vanishing \(\varepsilon_\ell=o(c_\ell^4)\) required by (FV).

**Mask warning. [PROVED]** Before the collision labels are removed, two labels with
the same integer shift can have different four-bit cylinders, so their native
correlations \(C_Q(g)\) need not be a common scalar \(C(h_Q)\). Thus the operator
norm \((\sum r_m(h)^2)^{1/2}\) is not itself a native T4 estimate; direct native
Cauchy has coefficient \(\sqrt{M_m}\).

---

## 3. Exact fourth moments: a constant gain only

Let

\[
 G_m(\theta)=\sum_{A\in\binom{I_m}{2}}e\!\left(\theta\sum_{a\in A}2^a\right),\qquad
 K_m^{\rm sep}(\theta)=\sum_{Q\in\mathcal Q_m}e(\theta h_Q).
\]

**[CITED-AUDITED MOMENTS]** The exact formulas are

\[
 \int_0^1|K_m^{\rm sep}(\theta)|^2\,d\theta=E_m,          \tag{3.1}
\]

and

\[
 \int_0^1|G_m(\theta)|^4\,d\theta
 =\frac32m^4-3m^3-17m^2+\frac{85}{2}m+8.                \tag{3.2}
\]

**Proposition 5 (sharp scalar-kernel norm). [PROVED]** For arbitrary scalars \(z_h\),

\[
 \left|\sum_h r_m(h)z_h\right|^2\le E_m\sum_h|z_h|^2,    \tag{3.3}
\]

and the constant \(E_m\) is optimal. Moreover the ratio of the full pair-sum
fourth moment (3.2) to the separated energy (3.1) tends to \(6\).

**Proof. [PROVED]** Equation (3.3) is Cauchy--Schwarz, with equality for
\(z_h=\lambda r_m(h)\). Dividing the leading terms \((3/2)m^4\) and
\((1/4)m^4\) proves the ratio assertion.

**Failure conclusion 2. [PROVED, input-class scoped]** Keeping only the disjoint
kernel improves a full-\(G_m\) Hölder step by the fixed asymptotic factor \(\sqrt6\),
but both kernel norms are \(\Theta(m^2)\). Hence the exact fourth moments improve a
constant and not an exponent. In addition, the scalar binary integral is not the
native masked identity; (3.1)--(3.3) may be consumed only inside a mask-preserving
or audited carry-free reduction.

---

## 4. A W-conditioned native witness: the soft inputs cannot close T4

Fix an odd squarefree \(W\) with \(3\mid W\), and define

\[
 t(x)=(-1)^{|x|},\qquad w_W(x)=t(x)\beta_W(x).             \tag{4.1}
\]

**Proposition 6 (critical native witness). [PROVED from the audited model census]**
The field \(w_W\) is \(W\)-conditioned, satisfies

\[
 2^{-m}\sum_x|w_W(x)|^2=O_W(1),                           \tag{4.2}
\]

and nevertheless

\[
 V_m(w_W)=V_m(\beta_W)\ge \mathfrak M_Wm^4+o_W(m^4)      \tag{4.3}
\]

for the positive fixed-\(W\) model-cylinder constant \(\mathfrak M_W>0\).

**Proof. [PROVED from the cited census]** For every admissible deletion pair \(B\),
\(t(u-\mathbf1_B)=(-1)^{|u|-2}=(-1)^{|u|}\), independently of \(B\). Therefore
\(U_2w_W(u)=(-1)^{|u|}U_2\beta_W(u)\), proving the equality in (4.3). Bound (4.2)
follows from \(0\le\beta_W\le W/\varphi(W)\). All products in the expansion of
\(V_m(\beta_W)\) are nonnegative, and the audited masked model census gives its
disjoint part \(D_2(\beta_W)=\mathfrak M_Wm^4+o_W(m^4)\); hence (4.3).

**Failure conclusion 3. [PROVED, precisely scoped]** No \(o(m^4)\) native-vertex
estimate can follow uniformly from W-support, the \(L^2\) bound, near-Sidon
multiplicity, exact kernel fourth moments, and positive divisor incidence alone.
The counterexample (4.1) obeys all of those soft/combinatorial constraints. This is
not a counterexample to T4 for \(g=\nu-\beta_W\); it proves that a successful Route-B
argument must use signed prime-versus-model arithmetic.

---

## 5. What happens after the Vaughan/Linnik square

For odd \(q\ge3\), let \(e(q)=\operatorname{ord}_q(2)\), and define the pair-incidence

\[
 \mathcal E_m(q):=\#\{(Q,Q')\in\mathcal Q_m^2:
                         h_Q\equiv h_{Q'}\pmod q\}.        \tag{5.1}
\]

For \(c\bmod q\), also put
\[
 N_{m,q}(c):=\#\{Q\in\mathcal Q_m:h_Q\equiv c\pmod q\}.
\]

**Proposition 7 (uniform residue occupancy and pair incidence). [PROVED]** Uniformly
in odd \(q\ge3\) and \(c\bmod q\),

\[
 N_{m,q}(c)\le \frac{m^3}{4}\left\lceil\frac{m}{e(q)}\right\rceil,       \tag{5.2}
\]

and consequently
\[
 \mathcal E_m(q)\le
 M_m\,\frac{m^3}{4}\left\lceil\frac{m}{e(q)}\right\rceil
 \le M_m\,\frac{m^3}{4}\left(\frac{m}{e(q)}+1\right).       \tag{5.3}
\]

**Proof. [PROVED]** Internally order the two exponents in each of \(B,C\). Fix three
ordered exponents. The congruence for the fourth is \(\pm2^a\equiv R\pmod q\).
If \(R=0\), or the unit \(\mp R\) is outside \(\langle2\rangle\), there is no solution.
Otherwise all solutions \(a\) occupy one residue class modulo \(e(q)\), hence at most
\(\lceil m/e(q)\rceil\) values in \(I_m\). There are at most \(m^3\) ordered triples,
while every valid unordered label has exactly \(2!\,2!=4\) internal orderings; this
proves (5.2). Finally
\[
 \mathcal E_m(q)=\sum_{c\bmod q}N_{m,q}(c)^2
 \le \big(\max_cN_{m,q}(c)\big)\sum_cN_{m,q}(c)
 =M_m\max_cN_{m,q}(c),
\]
which proves (5.3). This independently agrees with the same complete-family estimate
recorded in ENDGAME_GPT7_ROUTE_B.md, Lemma RB-4a.

**Corollary 8 (complete-family operator gain). [PROVED]** For arbitrary complex
label coefficients \(z_Q\),
\[
 \frac1q\sum_{a\bmod q}\left|\sum_{Q\in\mathcal Q_m}
 z_Qe(ah_Q/q)\right|^2
 \le \frac{m^3}{4}\left\lceil\frac{m}{e(q)}\right\rceil
       \sum_Q|z_Q|^2.                                      \tag{5.4}
\]
In particular, \(e(q)>m\) gives cost \(m^3/4\), a full factor asymptotic to \(m\)
below the trivial family cost \(M_m\).

**Proof. [PROVED]** Additive orthogonality turns the left side into
\(\sum_c|\sum_{Q:h_Q=c}z_Q|^2\). Apply Cauchy--Schwarz within each residue fiber,
then (5.2).

Let \(\varphi_2(q)=\prod_{p\mid q}(p-2)\) for odd squarefree \(q\).

**Corollary 9 (the positive incidence chain is exactly critical after squaring).
[PROVED from CITED-AUDITED order sums]** For every \(Y\le2^{Cm}\),

\[
 \sum_{\substack{q\le Y\\q\ {\rm odd\ squarefree}}}
 \frac{\mu^2(q)}{\varphi_2(q)}\mathcal E_m(q)\ll_C m^8.   \tag{5.5}
\]

**Proof. [PROVED from the cited sums]** Separate \(q=1\), whose contribution is
\(M_m^2=O(m^8)\). For \(q\ge3\), insert (5.3), then use the banked estimates

\[
 \sum_q\frac{\mu^2(q)}{\varphi_2(q)e(q)}<\infty,
 \qquad
 \sum_{q\le Y}\frac{\mu^2(q)}{\varphi_2(q)}\ll1+\log Y\ll_Cm.
\]

Both terms are \(O_C(m^8)\).

**Scope warning. [PROVED]** The \(q=1\) term alone is \(M_m^2\asymp m^8\); a legitimate
centered Linnik dispersion cancels that main term. Thus (5.5) is an exact failure
display for the positive absolute-incidence chain, not a proof that signed Linnik
dispersion is impossible.

### 5.1 A growing Mersenne modulus defeats modular equidistribution

**Proposition 10 (Mersenne-order modular concentration). [PROVED]** Fix \(W\) as above.
There are infinitely many pairs

\[
 t\ {\rm prime},\qquad m=2^t,\qquad q_t=2^t-1=m-1,         \tag{5.6}
\]

such that \((q_t,W)=1\), \(e(q_t)=t\), and

\[
 \mathcal E_m(q_t)\ge\frac{M_m^2}{t^4}.                  \tag{5.7}
\]

Moreover the genuinely off-diagonal modular collisions satisfy

\[
 \#\{(Q,Q'):q_t\mid h_Q-h_{Q'},\ h_Q\ne h_{Q'}\}
 \ge \frac{M_m^2}{t^4}-E_m.                              \tag{5.8}
\]

**Proof. [PROVED]** Choose a prime \(t\) larger than every
\(\operatorname{ord}_p(2)\) for \(p\mid W\). If \(p\mid W\) also divided
\(2^t-1\), then \(\operatorname{ord}_p(2)\mid t\); since \(1<\operatorname{ord}_p(2)<t\)
and \(t\) is prime, this is impossible. Hence \((q_t,W)=1\). Also
\(2^t\equiv1\pmod{q_t}\), while \(0<s<t\) gives
\(0<2^s-1<q_t\), so \(e(q_t)=t\). Modulo \(q_t\), each \(2^a\) depends only on
\(a\bmod t\); consequently the four-power expression \(h_Q\) occupies at most
\(t^4\) residue classes. If \(c_r=\#\{Q:h_Q\equiv r\pmod{q_t}\}\), then Cauchy gives
\(\mathcal E_m(q_t)=\sum_rc_r^2\ge(\sum_rc_r)^2/t^4=M_m^2/t^4\). The exact-equality
pairs number \(\sum_hr_m(h)^2=E_m\), so subtracting them proves (5.8).

**Quantitative consequence. [PROVED]** The uniform-residue benchmark is
\(M_m^2/q_t\asymp m^7\), whereas (5.7) is
\(\gg m^8/(\log m)^4\). Their ratio is

\[
 \frac{q_t}{t^4}\asymp\frac{m}{(\log m)^4}\longrightarrow\infty.    \tag{5.9}
\]

The same argument restricted to the \(n_1\) unique-shift labels gives modular energy
at least \(n_1^2/t^4\); after subtracting the \(n_1\) literal diagonal pairs, it leaves
at least \(n_1^2/t^4-n_1\) modular aliases between distinct integer shifts. Thus even
the density-one exact-Sidon part has an overwhelming number of modular aliases at
moduli \(q\asymp m=\log_2X\) that escape every fixed \(W\).

**Positive-density rider. [PROVED]** More generally, every subfamily
\(\mathcal S_m\subset\mathcal Q_m\) with
\(|\mathcal S_m|\ge\delta M_m\), for fixed \(\delta>0\), has at least
\[
 \frac{\delta^2M_m^2}{t^4}-\delta M_m
\]
ordered pairs of distinct labels that collide modulo \(q_t\). Indeed, its shifts
still occupy at most \(t^4\) residues, so the same Cauchy argument applies. Therefore
no fixed-positive-density choice of labels can evade the Mersenne modular aliases by
combinatorial thinning alone.

**Vaughan/Linnik failure display. [PROVED, method-class scoped]** In a divisor-opened
dual block, two congruence channels
\(n+h_Q\equiv0\pmod d\) and \(n+h_{Q'}\equiv0\pmod e\) are compatible exactly when
\(\gcd(d,e)\mid h_Q-h_{Q'}\), by the Chinese remainder theorem. After absolute values,
the label-pair cost at \(q=\gcd(d,e)\) is therefore \(\mathcal E_m(q)\). Proposition 10
refutes, even with \((q,W)=1\), every vanilla replacement

\[
 \mathcal E_m(q)\ll m^{o(1)}\left(\frac{M_m^2}{q}+E_m\right)         \tag{5.10}
\]

uniformly over all coprime logarithmic moduli. Hence exact equality control
\(r_m(h)\le3\) and \(\sum r_m(h)^2=E_m\) does not control the CRT off-diagonal generated
by a vanilla Linnik dispersion. This does not assert that the particular modulus
\(q_t\) has nonzero coefficient in every Vaughan identity. It proves that any
uniform positive-incidence treatment of the possible gcd moduli is false; a successful
Vaughan route must either avoid these channels structurally or preserve and exploit
signed coefficient cancellation across them. Positive incidence, even with the exact
divisor/order data, stops at critical scale.

---

## 6. Fail-closed ledger

| Item | Exact outcome | Grade |
|---|---|---|
| Native T4 expansion | (1.2)--(1.5), with diagonal \(\binom{m-k}{2}\), one-exchange \(m-k-1\), disjoint multiplicity one | **PROVED** |
| Shift collisions | only \(2m^3-17m^2+43m-28\) labels; sieve closes them at \(O_W(m^3\log m)\) | **PROVED from CITED sieve** |
| Density-one family | unique-shift density \(1-8/m+O(m^{-2})\), but its variance (FV) is open | structural part **PROVED**; (FV) **GAP** |
| Exact fourth moments | separated/full kernel ratio tends \(1/6\); norm gain is only \(\sqrt6\) | **PROVED from CITED-AUDITED formulas** |
| W-conditioned soft-input test | \(t\beta_W\) has bounded \(L^2\) and native vertex mass \(\gg_Wm^4\) | **PROVED from CITED model census** |
| Complete-family incidence | \(N_{m,q}(c)\le(m^3/4)\lceil m/e(q)\rceil\), hence \(\mathcal E_m(q)\le M_m(m^3/4)\lceil m/e(q)\rceil\); positive weighted sum \(O(m^8)\) | **PROVED** |
| Mersenne modular aliases | for \(q=m-1\perp W\), \(\mathcal E_m(q)\ge M_m^2/(\log_2m)^4\) | **PROVED** |
| Positive-density T4 sub-bulk closed here | none; only a zero-density \(O(m^3)\) collision family closes | **0%; GAP remains** |
| Universal impossibility of signed Vaughan/Linnik | not claimed; signed prime arithmetic is the remaining possible exit | **NOT CLAIMED** |

**Final outcome. [PROVED, scoped]** The audited near-Sidon and fourth-moment data give
an exact density-one reduction and sharp constants, but no strict saving on native
T4. The first classical Vaughan/Linnik absolute-incidence step stalls because exact
integer-shift uniqueness does not survive reduction modulo growing low-order Mersenne
moduli. The missing input is a signed, W-conditioned prime-bilinear cancellation
estimate on those modular aliases; proving such an estimate would be genuinely new.
