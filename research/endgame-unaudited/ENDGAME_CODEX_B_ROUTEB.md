# ENDGAME CODEX-B — Route B on the native T4 masks

**Callsign:** Codex-B. **Route:** B / native upper-vertex dispersion.  
**Scope:** upper side only; (3\mid W); no unconditioned variance, (L)-functions,
or zero-density input.  Sources consumed from the audited record are
`FABLE_U5_VERDICT.md`, `FABLE_U6_TOOLKIT_AUDIT.md`,
`FABLE_B2_D1_AUDIT.md`, `FABLE_B2_D2_AUDIT.md`, and
`FABLE_U8_CENSUS_AUDIT.md`.

## Bottom line

1. **PROVED:** the native vertex square expands as
   
   \[
   V_2(w)=D_2(w)+D_1^{\uparrow}(w)+D_0^{\uparrow}(w),
   \]
   
   with two-exchange multiplicity (1), overlap-one multiplicity
   (m-|x|-1), and diagonal multiplicity \(\binom{m-|x|}{2}\).
   Thus the native T4 coefficient is **not** the (m-2) coefficient of the
   unrestricted carry-free lift.  For (w=g), the banked D1 bound and the
   (L^2) bound make the last two terms (O_W(m^3\operatorname{polylog}m)).

2. **PROVED:** the banked divisor incidence estimate implies the genuinely
   family-level second-moment bound
   
   \[
   \sum_{Q\in\mathcal Q_m} S_2(h_Q)^2\ll m^4,
   \qquad
   \sum_h\left|\sum_{Q:h_Q=h}[gg](Q)\right|^2\ll_W m^4.
   \]
   
   The first display is a new consequence of BD2-1; its proof is below.  The
   exact near-Sidon bound (r_m(h)\le3) loses only an absolute factor when
   labels are grouped by physical shift.

3. **GAP / exact stopping point:** these inputs give only (O_W(m^4)) after
   Cauchy--Schwarz, not (o_W(m^4)).  A fixed-mod-3, locally centered,
   (W)-supported test field has native vertex mass
   
   \[
   V_2(w_3)\sim \frac{m^4}{1536}.
   \]
   
   Hence neither (3\mid W), near-Sidon shift uniqueness, divisor incidence,
   nor their resulting bounded RMS can by themselves close any genuine
   positive-density vertex slice.  This is an insufficiency witness, not a
   claim about the arithmetic field (g=\nu-\beta_W).

4. **CONDITIONAL (sharp Route-B formulation):** it suffices to prove a
   one-sided, (W)-conditioned RMS decay for the already masked correlations,
   grouped by their physical shifts.  The exact statement and its nested
   (c_\ell)-normalization are in Proposition 3 below.  This is not an
   unconditioned global variance.

The literal positive-density portion of T4 closed here is **0%**.  Lemma R
remains open.

---

## 1. Exact native vertex expansion and the overlap-one normalization

Let

\[
\mathcal Q_m=\{(A,B): |A|=|B|=2,\ A\cap B=\varnothing\}
\]

with ((A,B)) ordered but the elements inside each two-set unordered.  Put

\[
E_{A,B}(x)={\bf1}_{A\subset\operatorname{supp}x}
{\bf1}_{B\cap\operatorname{supp}x=\varnothing},\qquad
T_{A,B}x=x-\mathbf1_A+\mathbf1_B.
\]

For a field (w:\{0,1\}^m\to\mathbb C), restricted to the lower layers of
record, define

\[
V_2(w):=2^{-m}\sum_{u:\,|u|-2\in K_m}
\left|\sum_{B\in\binom{\operatorname{supp}u}{2}}
w(u-\mathbf1_B)\right|^2. \tag{1.1}
\]

### Proposition 1 (native square identity) — PROVED

Exactly,

\[
V_2(w)=D_2(w)+D_1^{\uparrow}(w)+D_0^{\uparrow}(w), \tag{1.2}
\]

where

\[
D_2(w)=\sum_{(A,B)\in\mathcal Q_m}2^{-m}
\sum_{x:\,|x|\in K_m}E_{A,B}(x)
w(x)\overline{w(T_{A,B}x)}, \tag{1.3}
\]

\[
D_1^{\uparrow}(w)=2^{-m}\sum_{k\in K_m}(m-k-1)
\sum_{x:\,|x|=k}\ \sum_{\substack{a\in\operatorname{supp}x\\
b\notin\operatorname{supp}x}}
w(x)\overline{w(x-\mathbf1_a+\mathbf1_b)}, \tag{1.4}
\]

and

\[
D_0^{\uparrow}(w)=2^{-m}\sum_{k\in K_m}
\binom{m-k}{2}\sum_{x:\,|x|=k}|w(x)|^2. \tag{1.5}
\]

**Proof.** Expand the square in (1.1) as an ordered sum over deletion pairs
((P,Q)\in\binom{\operatorname{supp}u}{2}^2).  There are three cases.

* If (P=Q), put (x=u-\mathbf1_P).  For fixed (x) there are exactly
  \(\binom{m-|x|}{2}\) choices of the two zeros raised to form (u).  This is
  (1.5).
* If \(|P\cap Q|=1\), write (P=\{s,b\}), (Q=\{s,a\}), and put
  (x=u-\mathbf1_P).  Then (x_a=1,x_b=0,x_s=0), and the other endpoint is
  (x-\mathbf1_a+\mathbf1_b).  Once the oriented exchange ((a,b)) and (x)
  are fixed, the shared deletion index (s) can be any zero of (x) other
  than (b): exactly (m-|x|-1) choices.  This is (1.4).
* If (P\cap Q=\varnothing), put (B=P,A=Q), and again
  (x=u-\mathbf1_P).  Then (A\subset\operatorname{supp}x), (B) lies in
  its zero set, and the other endpoint is (T_{A,B}x).  Each ordered
  disjoint label occurs exactly once.  This is (1.3).

These cases partition the ordered square expansion.  QED.

The coefficient (m-k-1) is the required kernel-multiplicity reconciliation.
In the unrestricted carry-free lift, a common index in the two frequency
two-sets cancels algebraically and is occupancy-free, giving (m-2) choices.
In (1.1), the common index was actually deleted from (u), so it must be a
common raisable zero of (x); this gives (m-k-1).  The two statements refer
to different kernels and must not be interchanged.

For (w=g=\nu-\beta_W), the banked D1 theorem applies precisely to (1.4):

\[
|D_1^{\uparrow}(g)|\ll_W m^3(\log m)^{O(1)}. \tag{1.6}
\]

Also (2^{-m}\sum|g|^2\ll_Wm), so (1.5) is (O_W(m^3)).  Consequently

\[
V_2(g)=D_2(g)+O_W(m^3\operatorname{polylog}m). \tag{1.7}
\]

At every fixed (W_\ell,c_\ell>0), the error in (1.7), divided by
(c_\ell^2m^4), tends to zero in the inner (m\)-limit.  This is the exact
native T4 normalization.

---

## 2. What divisor incidence proves at second-moment level

Write

\[
S_2(H)=2C_2\sigma(H),\qquad
\sigma(H)=\prod_{\substack{p\mid H\\p>2}}\left(1+\frac1{p-2}\right).
\]

The banked incidence estimate is, for odd (q),

\[
N_q:=\#\{Q\in\mathcal Q_m:q\mid h_Q\}
\le 4m^3\left(\frac m{e(q)}+1\right),\qquad
e(q)=\operatorname{ord}_q(2). \tag{2.1}
\]

### Proposition 2 (quadratic singular-series incidence) — PROVED

\[
\sum_{Q\in\mathcal Q_m}\sigma(h_Q)^2\ll m^4,
\qquad
\sum_{Q\in\mathcal Q_m}S_2(h_Q)^2\ll m^4. \tag{2.2}
\]

**Proof.**  For an odd prime (p), set

\[
b_p=\frac{2}{p-2}+\frac1{(p-2)^2}
=\frac{2p-3}{(p-2)^2},
\]

and for odd squarefree (q), (b(q)=\prod_{p\mid q}b_p).  Then

\[
\sigma(H)^2=\prod_{p\mid H,p>2}(1+b_p)
=\sum_{\substack{q\mid H\\q\text{ odd squarefree}}}b(q). \tag{2.3}
\]

First, the order-weighted series converges:

\[
B_{\rm ord}:=\sum_{q\text{ odd squarefree}}\frac{b(q)}{e(q)}<\infty. \tag{2.4}
\]

Indeed, if (e(q)\le K), then
(q\mid M_K:=\prod_{j\le K}(2^j-1)).  Hence

\[
\sum_{e(q)\le K}b(q)
\le\prod_{p\mid M_K}(1+b_p)
\ll\left(\frac{M_K}{\varphi(M_K)}\right)^2
\ll(\log K)^2. \tag{2.5}
\]

The first comparison follows from

\[
1+b_p=\left(\frac{p-1}{p-2}\right)^2,
\quad
\frac{1+b_p}{(1-1/p)^{-2}}
=\left(1+\frac1{p(p-2)}\right)^2,
\]

whose ratio-product converges.  Also \(\log M_K\ll K^2\), and the elementary
(n/\varphi(n)\ll\log\log n) bound gives the last estimate in (2.5).
Partial summation of (2.5) proves (2.4).

Now choose (z=m^2).  For the (z)-smooth part of (2.3), swap sums and use
(2.1):

\[
\begin{aligned}
\sum_Q\sum_{\substack{q\mid h_Q\\P^+(q)\le z}}b(q)
&=\sum_{P^+(q)\le z}b(q)N_q\\
&\le4m^3\left(mB_{\rm ord}+
\sum_{P^+(q)\le z}b(q)\right).
\end{aligned} \tag{2.6}
\]

The last sum is the Euler product

\[
\prod_{3\le p\le z}(1+b_p)\ll(\log z)^2\ll(\log m)^2, \tag{2.7}
\]

so (2.6) is (O(m^4)+O(m^3\log^2m)=O(m^4)).

It remains to bound divisors in (2.3) having a prime factor (>z).  For any
nonzero binary shift (|h_Q|<2^{m+2}),

\[
\#\{p\mid h_Q:p>m^2\}\ll \frac m{\log m},
\qquad
\sum_{\substack{p\mid h_Q\\p>m^2}}b_p\ll\frac1{m\log m}. \tag{2.8}
\]

The smooth factor in (2.3) is at most (O(\log^2m)) by (2.7), while the
rough Euler product minus one is (O(1/(m\log m))) by (2.8).  Thus the
entire rough contribution is (O(\log m/m)) per label, hence
(O(m^3\log m)=o(m^4)) over \(|\mathcal Q_m|\asymp m^4\).  This proves the
first assertion of (2.2); the second differs by the fixed factor
((2C_2)^2).  QED.

For a label (Q=(A,B)), put

\[
\delta_Q(W):=2^{-m}\sum_{x:\,|x|\in K_m}E_{A,B}(x)
g(x)g(T_{A,B}x),\qquad
\Delta_h(W):=\sum_{Q:h_Q=h}\delta_Q(W). \tag{2.9}
\]

The banked fixed-shift sieve majorant, with the mask/layer restriction only
shrinking its nonnegative absolute-value sum, gives

\[
|\delta_Q(W)|\ll_W1+S_2(h_Q). \tag{2.10}
\]

Therefore Proposition 2 gives

\[
\sum_Q|\delta_Q(W)|^2\ll_Wm^4. \tag{2.11}
\]

The exact near-Sidon result (r_m(h)\le3) now yields

\[
\sum_h|\Delta_h(W)|^2
\le\sum_h r_m(h)\sum_{Q:h_Q=h}|\delta_Q(W)|^2
\le3\sum_Q|\delta_Q(W)|^2\ll_Wm^4. \tag{2.12}
\]

Finally,

\[
|D_2(g)|=\left|\sum_h\Delta_h(W)\right|
\le \#\{h:r_m(h)>0\}^{1/2}
\left(\sum_h|\Delta_h(W)|^2\right)^{1/2}
\ll_Wm^4. \tag{2.13}
\]

This is a real family-RMS statement, but it stops exactly at the critical
scale.  Near-Sidon supplies a constant collision loss, not a small factor.
The incidence estimate supplies bounded RMS, not RMS decay.

---

## 3. The exact conditional Route-B dispersion lemma

Only the upper side is open, so an absolute or two-sided variance is stronger
than needed.  Define the one-sided grouped energy

\[
\mathcal E^+_{m,W}:=\frac1{M_m}
\sum_h(\Delta_h(W))_+^2,
\qquad M_m=|\mathcal Q_m|=6\binom m4. \tag{3.1}
\]

This object is already (W)-conditioned through (g=\nu-\beta_W), already
layered, and already carries all four native masks.  It is not the false
unconditioned global variance of wall W18.

### Proposition 3 (RB-DISP) — CONDITIONAL

For sequences (3\mid W_\ell), (c_\ell>0), if

\[
\lim_{\ell\to\infty}c_\ell^{-4}
\limsup_{m\to\infty}\mathcal E^+_{m,W_\ell}=0, \tag{3.2}
\]

then the upper side of T4, hence the upper side of Lemma R, follows.  In
particular, the stronger per-fixed-(\ell) statement

\[
\mathcal E^+_{m,W_\ell}=o_{W_\ell}(1) \quad(m\to\infty) \tag{3.3}
\]

closes T4 with no uniform rate in (ell), because the (m)-limit is inner.

**Proof.** Since (D_2=\sum_h\Delta_h\),

\[
D_2\le\sum_h(\Delta_h)_+
\le M_m^{1/2}\left(\sum_h(\Delta_h)_+^2\right)^{1/2}
=M_m\sqrt{\mathcal E^+_{m,W}}. \tag{3.4}
\]

As (M_m/m^4\to1/4), (3.2) gives the nested
(c_\ell^{-2}m^{-4}\) upper bound.  Equation (1.7) transfers it to the
nonnegative vertex square.  If (3.3) holds, the inner limsup in (3.2) is
exactly zero for every fixed (ell), so division by any fixed
(c_\ell^4>0) remains zero.  QED.

Proposition 2 proves only \(\mathcal E^+_{m,W}=O_W(1)\).  The missing input is
precisely the replacement of bounded RMS by vanishing one-sided RMS after
the prime/model subtraction.  A Vaughan/Linnik calculation that ends with
only (2.1), (2.2), and triangle inequalities cannot supply that replacement.

---

## 4. A W-conditioned native obstruction at positive vertex density

The following exact test shows the preceding stopping point is not an artifact
of a loose exponent.

Take (W=3) and define

\[
w_3(x)=\chi_3(\iota_d(x)),
\]

where (chi_3(0)=0,chi_3(1)=1,chi_3(2)=-1).  This field is supported on
the (W)-reduced classes, has

\[
2^{-m}\sum_x w_3(x)=O(2^{-m}),\qquad
2^{-m}\sum_x|w_3(x)|^2=\frac23+O(2^{-m}), \tag{4.1}
\]

because (iota_d) bijects the cube with one dyadic interval of odd integers.
Thus it is locally centered at modulus (3) and lies well inside the banked
(L^2) budget.

For an upper vertex (u), let (e=e(u)) and (o=o(u)) be the numbers of
selected even and odd exponent positions.  Put (N=\iota_d(u)\pmod3).  Since
(2^a\equiv(-1)^a\pmod3), direct classification of the deleted pair gives

\[
U_2w_3(u):=\sum_{B\in\binom{\operatorname{supp}u}{2}}
w_3(u-\mathbf1_B)
=
\begin{cases}
\binom e2-\binom o2,&N=0,\\[2mm]
eo-\binom e2,&N=1,\\[2mm]
\binom o2-eo,&N=2.
\end{cases} \tag{4.2}
\]

Under uniform (u), (e/m,o/m\to1/4) in probability.  Also each residue
(N=r\) has probability (1/3+O(2^{-m})): for a nontrivial cube root
(\omega),

\[
\left|\mathbb E\,\omega^{N}\right|
=\prod_{a=1}^m\left|\frac{1+\omega^{(-1)^a}}2\right|=2^{-m}. \tag{4.3}
\]

The central upper-layer event in (1.1) has probability (1-o(1)).  Dividing
(4.2) by (m^2), its three limits are (0,1/32,-1/32).  Dominated
convergence therefore gives the exact critical limit

\[
\boxed{\displaystyle
\lim_{m\to\infty}\frac{V_2(w_3)}{m^4}
=\frac13\left(0^2+\frac1{32^2}+\frac1{32^2}\right)
=\frac1{1536}.} \tag{4.4}
\]

Since (w_3) is bounded, its overlap-one and diagonal terms in Proposition 1
are (O(m^3)) and (O(m^2)), respectively.  Hence
(D_2(w_3)/m^4\to1/1536) as well.

This witness has three useful consequences.

* The residue slices (N=1) and (N=2), each of density (1/3+o(1)),
  separately carry critical vertex mass.  The fact that one parity-class of
  deletion pairs is killed by (3\mid W) does not close the remaining square.
* The labels whose shifts have multiplicity (>1) number only (O(m^3)).
  Removing all of them changes (D_2(w_3)) by only (O(m^3)), since
  (|w_3|\le1).  Thus the density-one unique-shift subfamily still carries
  the same (m^4/1536+o(m^4)) obstruction.  Shift injectivity is not
  dispersion.
* By Cauchy--Schwarz in reverse, (4.4) forces the normalized grouped
  one-sided energy (3.1) to stay bounded below for this field.  Consequently
  the (O_W(1)) output of Proposition 2 is sharp for the stated structural
  inputs.

Again, (w_3) is not the arithmetic (g).  It proves that a successful Route
B argument must spend arithmetic information about primes beyond fixed-(W)
support/centering, near-Sidon multiplicity, and divisor incidence.

---

## 5. Positive-density slice audit and fail-closed ledger

### Slices tested

1. **Density-one unique shifts.**  The exact formulas for (n_1,n_2,n_3)
   give only (O(m^3)) repeated labels, so this is a density-one label slice.
   It is not closed: the witness in §4 remains critical after the repeated
   labels are removed.
2. **Mod-3 vertex/residue slices.**  At each upper residue one parity type of
   deletion pair vanishes identically, but the two active types retain
   \(\Theta(m^2)\) coherent capacity.  The (N=1,2) slices in §4 each attain
   critical mass at positive density.
3. **Macroscopic exponent boxes.**  Any box containing
   \(\delta m^4+o(m^4)\) labels retains the positive sieve floor
   (S_2(h_Q)\ge2C_2) on every label.  Therefore the termwise/incidence
   majorant on that box is still (\Theta(m^4)); box restriction alone gives
   no little-(o).  The previously banked factorizable/equal-gap sectors have
   only (O(m^3)) labels and hence zero density.

No genuine positive-density T4 subfamily is proved small.

### Grade ledger

| Item | Grade |
|---|---|
| Native vertex identity (1.2), including multiplicities | **PROVED** |
| (V_2(g)=D_2(g)+O_W(m^3\operatorname{polylog}m)) | **PROVED**, consuming banked D1 and (L^2) |
| Quadratic singular-series incidence (2.2) | **PROVED** |
| Grouped masked RMS (\sum_h|\Delta_h|^2\ll_Wm^4) | **PROVED**, consuming banked fixed-shift sieve |
| One-sided RB-DISP implication, Proposition 3 | **PROVED as an implication; hypothesis GAP** |
| Mod-3 native obstruction (V_2(w_3)\sim m^4/1536) | **PROVED** |
| Any positive-density arithmetic slice of T4 | **GAP; 0% closed** |
| Lemma R | **GAP** |

Executable checks: `ENDGAME_CODEX_B_check_routeb.py` verifies the exact vertex
expansion on a finite cube, the squared Euler local factor, and the
(1/1536) obstruction normalization by exact binomial census.
