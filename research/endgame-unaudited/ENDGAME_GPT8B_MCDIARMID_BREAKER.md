# ENDGAME_GPT8B_MCDIARMID_BREAKER

**Callsign:** GPT-8B. **Role:** adversarial breaker for the McDiarmid/T1
on-ramp. **Date:** 2026-07-21.

## 0. Verdict

**PROVED.** The audited U5-BR estimate is correct, including the factor
`1/16`, the layer collar, the exact bounded-difference degree, and its
uniformity in the frequency.

**PROVED.** For the unrestricted two-set kernel, the
`|A∩B|=1` sector has multiplicity exactly `m−2` on each ordered
one-coordinate exchange.  This is not the Johnson-census weight
`m−k−1`.  The two weights belong to different kernels.  The banked
absolute per-shift proof of T1 consumes either weight because both are at
most `m`.

**PROVED FAILURE DISPLAY.** Put `N=2^m` and `X=4N`.  If

`H=(1/16)DP+R`,  `|R|≪_W X m^{7/2}√log m`,

then on a measurable angle set `S` the bridge remainder, in the exact T1
currency, obeys only

\[
 {1\over c_W^2m^4N}\int_S |R(\theta)P(\theta)|\,d\theta
 \ll_W {\sqrt{\log m}\over c_W^2\sqrt m}
          \int_S|P(\theta)|\,d\theta
 \ll_W {1\over c_W^2}\sqrt{N|S|\log m}.
\tag{BR-N}
\]

The second inequality is Parseval.  On a positive-density subset of the
minor arcs this upper bound is exponentially above scale.  U5-BR therefore
does **not** hand over a globally factorized masked minor integral; it hands
over a scalar main term plus a remainder correlation that is itself hard at
macroscopic angular scale.

**FAIL-CLOSED TARGET STATUS.** The audited narrow U5-SP tubes are genuinely
closed, but have angular measure `N^{-1}m^{O(1)}` and exponentially vanishing
numerator density.  No positive-density angular slice and no native-T1
positive-width amplitude slice is presently certified closed.  The
density-one U5-LV statement is scalar/surrogate-side, the HBP peak statement
is likewise not transferable through U5-BR, and the Walsh `s≤1` closure
does not control the surviving sectors on the same angles.  This is a
statement about the proved ledger, not a lower-bound impossibility theorem.
The fraction of T1 closed in the mission's positive-density sense is **0%**.

No L-function, zero-density estimate, Gram matrix, unconditioned variance,
or two-prime layer swap is used below.  The coefficient field is collared
throughout.

## 1. Exact objects and the masked Fourier identity

Let `e(t)=exp(2πit)`, `[m]={1,…,m}`, and

\[
 J(x)=\sum_{a=1}^m x_a2^a,\qquad
 S_A=\sum_{a\in A}2^a,\qquad h_{A,B}=S_B-S_A.
\]

Let `Q_m` be the ordered pairs `(A,B)` of disjoint two-subsets of `[m]`.
Each of `A` and `B` is internally unordered, while the outer pair `(A,B)`
is ordered; reversing it reverses the shift.  Thus

\[
 |Q_m|={m\choose2}{m-2\choose2}
       ={m(m-1)(m-2)(m-3)\over4}.
\tag{1.1}
\]

For `(A,B)∈Q_m`, put

\[
 M_{A,B}(x)=\prod_{a\in A}x_a\prod_{b\in B}(1-x_b),
 \qquad x^{A,B}=x-1_A+1_B.
\]

The mask makes `x^{A,B}` a cube point, preserves `|x|`, and gives the exact
no-carry identity

\[
 J(x^{A,B})=J(x)+h_{A,B}.
\tag{1.2}
\]

Fix a layer collar `K=K_m` and a real or complex coefficient field `w`
supported on `K`; in applications `w=ν1_K`, `β1_K`, or
`g1_K`.  For `L⊆Q_m`, define

\[
 \begin{aligned}
 P_w(\theta)&=\sum_{x\in K}w(x)e(J(x)\theta),\\
 K_{x,L}(\theta)&=\sum_{(A,B)\in L}M_{A,B}(x)e(h_{A,B}\theta),\\
 H_{w,L}(\theta)&=\sum_{x\in K}w(x)e(J(x)\theta)K_{x,L}(\theta),\\
 D_L(\theta)&=\sum_{(A,B)\in L}e(h_{A,B}\theta).
 \end{aligned}
\tag{1.3}
\]

**Lemma 1 (PROVED: exact full-torus masked identity).**

\[
 {1\over N}\int_{\mathbb T}H_{w,L}(\theta)
                 \overline{P_w(\theta)}\,d\theta
 ={1\over N}\sum_{(A,B)\in L}\sum_{x\in K}
 M_{A,B}(x)w(x)\overline{w(x^{A,B})}.
\tag{1.4}
\]

**Proof.** By (1.2), the summand in `H` has frequency `J(x^{A,B})`.
Orthogonality against `P_w` selects the unique cube point with that binary
frequency, namely `x^{A,B}`.  The collar is endpoint-consistent because the
exchange preserves Hamming weight.  This proves (1.4). ∎

For a measurable `S⊆T`, the integral over `S` is the corresponding arc
component.  Orthogonality is not being asserted on `S`; additivity of the
integral is all that is used.

## 2. U5-BR reconstructed

**Lemma 2 (PROVED: exact cube mean).** For every disjoint label,

\[
 2^{-m}\sum_xM_{A,B}(x)=2^{-4}={1\over16},
\]

and hence

\[
 \mathbb E_x K_{x,L}(\theta)={1\over16}D_L(\theta).
\tag{2.1}
\]

**Proof.** Four distinct prescribed coordinates have exactly
`2^{m−4}` completions. ∎

**Mandatory rider (PROVED).** Disjointness is load-bearing.  If
`|A∩B|=1`, the displayed mask simultaneously prescribes a common coordinate
to be `1` and `0`, so it is identically zero.  Therefore U5-BR may not be
applied to all pairs of two-sets and may not output `(1/16)|G|^2` directly.

**Lemma 3 (PROVED: exact bounded-difference degree).** Flipping digit `j`
changes at most

\[
 c_j=(m-1)(m-2)(m-3)
\tag{2.2}
\]

summands of `K_{x,L}`, and

\[
 \sum_{j=1}^m c_j^2
 =m[(m-1)(m-2)(m-3)]^2\le m^7.
\tag{2.3}
\]

**Proof.** If `j∈A`, choose its partner in `m−1` ways and `B` in
`C(m−2,2)` ways.  The same number occurs for `j∈B`; their sum is
(2.2).  Restricting to `L` only decreases it. ∎

Apply real McDiarmid separately to the real and imaginary parts.  From
(2.3), for every fixed `θ`,

\[
 \Pr_x\left(\left|K_{x,L}(\theta)-{1\over16}D_L(\theta)\right|
       \ge\lambda\right)
 \le4\exp(-\lambda^2/m^7).
\tag{2.4}
\]

At `λ=√10 m^{7/2}√log m`, the exceptional set has at most
`4Nm^{-10}` points.  If

\[
 \sum_x|w(x)|\ll_W N,\qquad \|w\|_\infty\ll_W m,
\tag{2.5}
\]

then typical points contribute `O_W(Nλ)`.  Exceptional points contribute

\[
 O(Nm^{-10})\,O_W(m)\,O(m^4)=O_W(Nm^{-5}).
\]

Consequently, uniformly in `θ`,

\[
 H_{w,L}(\theta)={1\over16}D_L(\theta)P_w(\theta)+R_{w,L}(\theta),
 \qquad |R_{w,L}(\theta)|\ll_W Xm^{7/2}\sqrt{\log m}.
\tag{U5-BR}
\]

This proves U5-BR from the stated hypotheses.  The exceptional set may depend
on `θ`; that causes no uniformity defect because (2.4) and the resulting
deterministic bound have `θ`-independent constants.  No independence of
primes from cube digits is used.

## 3. The `|A∩B|=1` kernel and T1 normalization

Define

\[
 F(\theta)=\sum_{a=1}^m e(2^a\theta),\qquad
 G(\theta)=\sum_{|A|=2}e(S_A\theta).
\]

**Lemma 4 (PROVED: exact scalar kernel split).** For `L=Q_m`,

\[
 D_{Q_m}(\theta)
 =|G(\theta)|^2-{m\choose2}-(m-2)(|F(\theta)|^2-m).
\tag{3.1}
\]

**Proof.** Split the ordered pairs of two-sets in `|G|^2` into:

1. `A=B`, giving `C(m,2)`;
2. `|A∩B|=1`, uniquely `A={s,a}`, `B={s,b}` with `a≠b`;
3. `A∩B=∅`, giving `D_{Q_m}` after swapping the dummy labels.

For each ordered `(a,b)`, there are exactly `m−2` choices of
`s∉{a,b}`.  Their phase is `e((2^a−2^b)θ)`, and the sum over
`a≠b` is `|F|^2−m`.  Rearrangement gives (3.1). ∎

The identical count appears in the multitorus identity.  If

\[
 Q_w(z)=\sum_{x\in K}w(x)e(x\cdot z),\qquad
 E_2(z)=\sum_{|A|=2}e\!\left(\sum_{a\in A}z_a\right),
\]

then the overlap sector is exactly

\[
 \sum_{|A\cap B|=1}\int_{\mathbb T^m}|Q_w(z)|^2e(z_A-z_B)\,dz
 =(m-2)\sum_{a\ne b}\sum_{\substack{x\in K\\x_a=0,x_b=1}}
 w(x)\overline{w(x+1_a-1_b)}.
\tag{3.2}
\]

Coordinatewise Haar orthogonality proves (3.2); the common index cancels and
is an unrestricted spectator.  Reversing the dummy ordered pair `(a,b)`
gives the equivalent `x_a=1,x_b=0`, `x-1_a+1_b` convention used elsewhere.

**Normalization distinction (PROVED).** The Johnson/P5 raising Gram kernel
has one-exchange coefficient `m−k−1` on layer `|x|=k`, because its
spectator must be a common *zero* available for raising.  Formulae (3.1) and
(3.2) have coefficient `m−2`, because their spectator is unrestricted.
Identifying these coefficients term by term is false.

**T1 consumption (PROVED from the banked absolute-majorant form of T1).** The
banked proof first bounds every ordered-shift correlation in absolute value,
sums

\[
 \sum_{a\ne b}\left(1+{|2^a-2^b|\over\varphi(|2^a-2^b|)}\right)
 \ll_W m^2\operatorname{polylog}m,
\]

and only then applies the kernel weight.  Hence any coefficient bounded by
`m`, in particular `m−2` or `m−k−1`, contributes
`O_W(m^3 polylog m)`.  After division by `c_W^2m^4` this tends to zero for
each fixed `W` before the outer `W`-limit.  The diagonal in (3.1)/(3.2) is

\[
 {m\choose2}N^{-1}\sum_x|w(x)|^2=O_W(m^3)
\]

and is likewise negligible.

**Arc-local warning (PROVED logical scope).** T1 bounds the full physical
one-exchange sum.  It does not, by itself, bound an arbitrarily restricted
Fourier integral of the one-exchange kernel.  Thus on a minor-arc subset one
should retain `D_{Q_m}` in U5-BR unless the corresponding major/minor
one-exchange split is separately controlled.  The global multitorus/L2
assembly is safe; an automatic arc-local substitution `D_Q→|G|^2` is not a
consequence of T1 alone.

## 4. Exact `q|2W` dictionary

Let

\[
 \iota(x)=2^{m+1}+1+J(x),\qquad
 \kappa(x)={\iota(x)-1\over2}=2^m+{J(x)\over2},\qquad
 t_{A,B}={h_{A,B}\over2}.
\]

All quantities are integral because every exponent starts at `1`.  Let
`A_κ(φ)` and `B_κ(φ)` denote the prime and masked sums in the
`κ,t` lattice.  Direct substitution gives

\[
 P_J(\theta)=e(-2^{m+1}\theta)A_\kappa(2\theta),\qquad
 H_J(\theta)=e(-2^{m+1}\theta)B_\kappa(2\theta).
\tag{4.1}
\]

Therefore

\[
 H_J(\theta)\overline{P_J(\theta)}
 =B_\kappa(2\theta)\overline{A_\kappa(2\theta)}.
\tag{4.2}
\]

The doubling map preserves Haar measure.  A `κ`-side arc centred at
`a/q`, `q|W`, has two `J`-side preimages, centred at

\[
 {a\over2q},\qquad {a+q\over2q}.
\]

Because `q` is odd, one reduced denominator is odd and the other is even;
together they are exactly the `q'|2W` system.  Keeping only odd denominators
keeps one preimage and loses half of the paired main term.  Thus:

* `κ`-side fixed-`W` arcs: `q|W`;
* `J/ι`-side U5-BR arcs: **all** `q|2W`;
* comparison requires both preimages and the halved radius.

This is the exact Q2W rider, not an optional convention.

## 5. Propagating U5-BR in T1 currency

For a measurable `S⊆T`, define the bridge arc contribution

\[
 \mathcal C_L(S)={1\over N}\int_S H_{w,L}(\theta)
                         \overline{P_w(\theta)}\,d\theta.
\]

U5-BR gives the exact decomposition

\[
 \mathcal C_L(S)
 ={1\over16N}\int_S D_L(\theta)|P_w(\theta)|^2\,d\theta
  +\mathcal R_L(S).
\tag{5.1}
\]

Equation (5.1) is an equality by definition of `R`.  Equations (5.2)--(5.4)
below are one-sided absolute upper bounds only; no equality, asymptotic, or
lower bound for the remainder is claimed.

**Lemma 5 (PROVED: normalized bridge budget).** If
`N^{-1}Σ|w|^2≪_Wm`, then

\[
 { |\mathcal R_L(S)|\over c_W^2m^4}
 \ll_W {\sqrt{\log m}\over c_W^2\sqrt m}\int_S|P_w|
 \ll_W {1\over c_W^2}\sqrt{N|S|\log m}.
\tag{5.2}
\]

If additionally `sup_S|P_w|≤A`, then

\[
 { |\mathcal R_L(S)|\over c_W^2m^4}
 \ll_W { |S|A\sqrt{\log m}\over c_W^2\sqrt m}.
\tag{5.3}
\]

**Proof.** Insert `|R|≪_WXm^{7/2}√log m` into (5.1), use
`X/N=4`, and divide by `c_W^2m^4`.  This gives the first inequality
in (5.2).  Parseval and Cauchy–Schwarz give

\[
 \int_S|P_w|\le |S|^{1/2}\left(\sum_x|w(x)|^2\right)^{1/2}
 \ll_W |S|^{1/2}(Nm)^{1/2},
\]

which gives the second.  The supremum bound gives (5.3). ∎

**Thin-set threshold (PROVED statement about this upper bound).** Tracking the
floor rather than absorbing it into the fixed-`W` constant, the Parseval route
in (5.2) proves negligibility whenever

\[
 |S|=o_W\!\left({c_W^4\over N\log m}\right).
\tag{5.2a}
\]

At the prescribed iterated limit, `W` and `c_W>0` are fixed before
`m→∞`, so the simpler sufficient condition is
`N|S|log m→0`.  If `sup_S|P|≪ Xm^{-κ}`, (5.3) instead requires

\[
 X|S|=o_W\!\left({c_W^2m^{\kappa+1/2}\over\sqrt{\log m}}\right).
\tag{5.3a}
\]

These are sufficient thresholds for the displayed absolute upper bounds.
They are not necessary conditions for the unknown signed remainder, and they
are not lower-bound impossibility statements.

The scalar main term has the separate absolute budget

\[
 {1\over c_W^2m^4}\left|{1\over16N}\int_SD_L|P_w|^2\right|
 \ll {1\over c_W^2N}\int_S|P_w|^2
 \le { |S|A^2\over c_W^2N},
\tag{5.4}
\]

using `|D_L|≤|L|≤|Q_m|≤m^4/4`.

**Corollary 5.1 (PROVED: the genuinely tiny prime-amplitude slice).** For
any fixed `δ>0`, the contribution from

\[
 S_\delta=\{\theta:|P_w(\theta)|\le m^{1/2-\delta}\}
\]

is `o_W(c_W^2m^4)` by (5.3)–(5.4), regardless of its measure.  No positive
lower bound for `|S_δ|` is in the audited record, so this is not a
positive-density advance.

## 6. Adversarial audit of the claimed slices

### 6.1 U5-SP narrow dyadic tubes

**PROVED/BANKED.** On the U5-SP set,

\[
 |S|\asymp {m^{B+1-\gamma}\over X},\qquad
 \sup_S|P_w|\ll Xm^{-\kappa}.
\]

Equations (5.3)–(5.4) give, after `c_W^{-2}m^{-4}` normalization,

\[
 O\!\left(c_W^{-2}m^{B+1-\gamma-2\kappa}\right)
 +O\!\left(c_W^{-2}m^{B+1/2-\gamma-\kappa}\sqrt{\log m}\right),
\]

exactly the audited conditions

\[
 \gamma>B+1-2\kappa,qquad \gamma>B+1/2-\kappa.
\]

This is a valid masked closure.  However `|S|=N^{-1}m^{O(1)}→0`, and
only polynomially many odd numerators are retained at a depth containing
exponentially many.  A positive proportion of depth indices is not a
positive-density angular or T1-mass statement.  The record itself grades the
literal bulk fraction as zero.

### 6.2 U5-LV density-one low digital amplitude

**REFUTED AS A TRANSFER INFERENCE.** U5-LV controls the scalar/surrogate
main term on a set of measure `1−o(1)` using low values of the digital
kernel.  It supplies no bound for `∫_S|P_w|` or for the signed correlation
`R\overline P`.  On such a set (5.2) gives only

\[
 { |\mathcal R_L(S)|\over c_W^2m^4}
 \ll_W c_W^{-2}\sqrt{N\log m},
\]

which diverges exponentially.  Therefore the density-one scalar closure is
not a density-one closure of masked T1 through U5-BR.

### 6.3 HBP peak sector

**PROVED FAILURE DISPLAY.** The banked HBP sector uses

\[
 \vartheta={263\over308},\qquad
 2\vartheta-1={109\over154},\qquad
 E(0.863665)=0.7077937055>{109\over154}
\]

and `|S_H|≪X^{-E(0.863665)}`.  The scalar main term closes because

\[
 X^{-1}\,X^{2\vartheta}\,|S_H|
 =X^{2\vartheta-1-E(0.863665)}=o(1).
\]

The U5-BR remainder instead has only one prime factor, so (5.3) gives

\[
 { |\mathcal R_L(S_H)|\over c_W^2m^4}
 \ll_W c_W^{-2}m^{-1/2}\operatorname{polylog}(m)
 X^{\vartheta-E(0.863665)}.
\tag{6.1}
\]

Here

\[
 \vartheta-E(0.863665)
 ={45\over308}-1.4977\ldots\times10^{-6}
 \approx0.1461024>0.
\]

Thus (6.1) grows exponentially.  The banked HBP estimate is correct, but
U5-BR does not promote it to a masked-minor peak closure.  The HBP set also
has vanishing angular measure in any case.

### 6.4 Major arcs, Walsh sectors, and lift amplitude ends

**STATUS CHECK.** Fixed-`W` major arcs are closed but are removed from T1 by
definition.  The Walsh `s≤1` terms close on density-one angles, but the
`s≥2` and high-core terms remain on those same angles; sectorwise signed
closure is not closure of the full masked upper side.  The carry-free lift
amplitude ends are valid closures in another exact coordinate, but a partial
amplitude set does not map to a native one-torus T1 angle slice
measure-preservingly.  None supplies the missing `R\overline P` estimate in
(5.1).

## 7. Status ledger

| Item | Grade | Exact status |
|---|---|---|
| Full-torus masked identity (1.4) | **PROVED** | exact, collared |
| U5-BR | **PROVED** | unconditional under (2.5) |
| Extend U5-BR to overlapping labels | **REFUTED** | mask mean is zero, not `1/16` |
| `|A∩B|=1` multiplicity | **PROVED** | `m−2` per ordered one-exchange |
| Identify it with Johnson `m−k−1` | **REFUTED** | different kernels |
| T1 absorption of either full-torus weight | **PROVED/BANKED** | absolute majorant, `O_W(m^3 polylog)` |
| Automatic arc-local T1 absorption | **NOT PROVED** | needs a separate arc split |
| Q2W dictionary | **PROVED** | `κ:q|W` corresponds to both `J:q|2W` preimages |
| Normalized bridge budget (5.2) | **PROVED** | exact method obstruction |
| U5-SP tubes | **PROVED/BANKED** | zero angular density |
| U5-LV ⇒ masked density-one slice | **REFUTED AS INFERENCE** | bridge remainder uncontrolled |
| HBP ⇒ masked peak slice through U5-BR | **REFUTED AS INFERENCE** | misses by `X^{0.146102…}` |
| Positive-density native T1 slice | **GAP** | none certified |
| Lemma R / Erdős #9 density zero | **GAP** | no theorem claim |

## 8. Bottom line

U5-BR is mathematically sound and is exactly strong enough for the audited
narrow-spine closure.  Its global interpretation has been overstated in the
dispatch language: the masked object is not reduced to the scalar product
`D_L|P|^2` at critical scale until the remainder correlation is controlled.
On any positive-density minor-arc set, the currently banked soft estimate for
that correlation is exponentially too large.  Walls W16/W17 explain why a
measure/L2/sup repair cannot fix this; a genuinely joint arithmetic estimate
for the collared prime/model field is still required.
