# ENDGAME GPT-6R — natural-radius top-endpoint Route-A continuation

**Date:** 2026-07-21. **Route:** A, native two-mask / degree-one Walsh
remainder. **Grades:** every assertion is marked **PROVED**, **CITED**,
**CITED→PROVED**, or **GAP**.

## 0. Result and honest scope

Let (N=2^m), (X=2^d=4N), and retain the audited central-layer collar
(K_m).  Put

\[
 f(x)=\nu(x){\bf1}_{K_m}(x),\qquad
 P_J(\theta)=\sum_{x\in\{0,1\}^m}f(x)\chi_J(x)e(\iota_d(x)\theta).
 \tag{0.1}
\]

For a two-exchange label (Q=(A,B)), write (E_Q=A\cup B),
(h_Q=\sum_{b\in B}2^b-\sum_{a\in A}2^a), and
(\sigma_Q(J)=(-1)^{|J\cap A|}).

### Theorem NR-2 (natural-radius polynomial packets) — **PROVED**

Fix

\[
 0<\alpha<\beta<1,\qquad 0\le B<2,
 \tag{0.2}
\]

and let

\[
 I_m=[\lceil\alpha m\rceil,\lfloor\beta m\rfloor].
\]

For every sufficiently large (m) and every (t\in I_m), there is a set
(\mathcal G_t) containing at least half of the odd residues modulo
(q_t=2^{t+1}) such that the following holds.  Choose arbitrary

\[
 \mathcal A_t\subseteq\mathcal G_t,
 \qquad |\mathcal A_t|\le C_0m^B,
 \tag{0.3}
\]

and put

\[
 \mathfrak S_{t}=\bigcup_{a\in\mathcal A_t}
 \left\{\theta:\left\|\theta-{a\over2^{t+1}}\right\|\le X^{-1}\right\}.
 \tag{0.4}
\]

For (J=\{j,t\}), restrict the native mask kernel to labels whose largest
endpoint is exactly the Walsh top bit:

\[
 \Gamma^{\max}_{j,t}(\theta)
 =\sum_{\substack{Q:\ \max E_Q=t\\ \{j,t\}\subseteq E_Q}}
   \sigma_Q(\{j,t\})e(h_Q\theta).
 \tag{0.5}
\]

Then the exact doubly localized native sector

\[
 \mathcal R^{\max}_{2,I_m}(\mathfrak S)
 ={1\over16N}\sum_{t\in I_m}\int_{\mathfrak S_t}
 \overline{P_\varnothing(\theta)}
 \sum_{1\le j<t}P_{\{j,t\}}(\theta)
       \Gamma^{\max}_{j,t}(\theta)\,d\theta
 \tag{0.6}
\]

satisfies, for every fixed (\delta>0),

\[
 |\mathcal R^{\max}_{2,I_m}(\mathfrak S)|
 \ll_{\alpha,\beta,\delta,C_0}m^{3+B/2+\delta}.
 \tag{0.7}
\]

In particular, choosing (\delta=(2-B)/8),

\[
 \boxed{
 |\mathcal R^{\max}_{2,I_m}(\mathfrak S)|
 \ll m^{,4-3(2-B)/8}=o(m^4).}
 \tag{NR-2}
\]

The arcs in (0.4) have the **natural radius** (X^{-1}); no polynomial
narrowing is used.

### Density statement — **PROVED**

Among all native size-two mask occurrences ((Q,J)), the occurrences in
(0.5) with (t\in I_m) have asymptotic density

\[
 \boxed{{\beta^4-\alpha^4\over2}>0.}                       \tag{0.8}
\]

For each eligible depth, the pool (\mathcal G_t) has density at least
(1/2) among primitive dyadic numerators.  However, (NR-2) selects only
(O(m^B)) numerators from this pool.  Thus (NR-2) is positive-density in
the label-sector and depth parameters but has zero numerator density and
zero Haar density.  It does not close a whole E9-END sector, S1--S3, or any
complete form T1--T5.  **Full score: (0/5); Lemma R remains GAP.**

## 1. Exact native sector and collar

### 1.1 Mask expansion — **PROVED**

The exact four-bit identity is

\[
 \prod_{a\in A}x_a\prod_{b\in B}(1-x_b)
 ={1\over16}\sum_{J\subseteq E_Q}\sigma_Q(J)\chi_J(x).
 \tag{1.1}
\]

Indeed, (x_a=(1-(-1)^{x_a})/2) and
(1-x_b=(1+(-1)^{x_b})/2).  Expanding all four factors proves
(1.1), including the sign (\sigma_Q(J)).

With the factor order (\overline P_\varnothing P_J), Fourier
orthogonality uses the phase (e(+h_Q\theta)).  Therefore (0.6) is an
exact sub-sum of the native masked prime-prime Walsh expansion, with the
mask factor (1/16), cube normalization (N^{-1}), collared prime field,
companion (P_\varnothing), twist (P_J), and label kernel all retained.
No unmasked-to-masked scalar bridge is used.

### 1.2 Layer preservation — **PROVED**

If the mask for (Q=(A,B)) is one, subtracting the two powers indexed by
(A) and adding the two powers indexed by (B) is carry-free.  It changes
two (1)-bits to (0) and two (0)-bits to (1), so Hamming weight is
preserved.  Hence the common collar (K_m) in both factors of (0.6) is the
native collar, not a layer swap.

## 2. Bounded modular multiplicity of the top-endpoint kernel

Fix (t\ge4), (1\le j<t), and (q=2^{t+1}).  Let

\[
 \mathcal Q^{\max}_{j,t}
 =\{Q:\max E_Q=t,\ \{j,t\}\subseteq E_Q\}.
 \tag{2.1}
\]

### Lemma 2.1 (count and residue multiplicity) — **PROVED from a CITED
banked input**

One has

\[
 M_{j,t}:=|\mathcal Q^{\max}_{j,t}|
 =6{t-2\choose2}.                                          \tag{2.2}
\]

Moreover, for every residue (r\pmod q),

\[
 \#\{Q\in\mathcal Q^{\max}_{j,t}:h_Q\equiv r\pmod q\}\le6.
 \tag{2.3}
\]

**Proof.**  After fixing (j,t), choose the other two endpoints from the
(t-2) positions in ([1,t-1]\setminus\{j\}), and choose which two of the
four endpoints form the ordered side (A).  This gives (2.2).

**CITED.**  The audited near-Sidon theorem gives exact-shift multiplicity
(r_m(h)\le3) for the complete two-exchange family.

For every (Q\in\mathcal Q^{\max}_{j,t}), write

\[
 h_Q=\varepsilon_Q2^t+L_Q,qquad \varepsilon_Q\in\{-1,1\},
 \qquad |L_Q|<2^t.                                         \tag{2.4}
\]

The strict inequality follows because (L_Q) is a signed sum of three
distinct powers below (2^t).  Among labels with fixed sign
(\varepsilon_Q), two congruent shifts modulo (q) are equal, since their
difference is (L_Q-L_{Q'}) and has modulus less than (q).  For either
sign, the cited exact-shift theorem therefore permits at most three labels.
There are two signs, proving (2.3).  \(\square\)

### Lemma 2.2 (half-density good numerators) — **PROVED**

Define

\[
 G_t(\theta)=\sum_{1\le j<t}|\Gamma^{\max}_{j,t}(\theta)|^2.
 \tag{2.5}
\]

There is a set of odd residues (\mathcal G_t\pmod q) with

\[
 |\mathcal G_t|\ge q/4                                    \tag{2.6}
\]

such that

\[
 G_t(a/q)\le72t^3\qquad(a\in\mathcal G_t).                \tag{2.7}
\]

**Proof.**  For fixed (j,t), group (0.5) by (h_Q\pmod q):

\[
 \Gamma^{\max}_{j,t}(\theta)=\sum_{r\bmod q}c_{j,t}(r)e(r\theta).
\]

If (n_{j,t}(r)) is the unsigned residue multiplicity, then (2.3) gives

\[
 \sum_r|c_{j,t}(r)|^2
 \le\sum_r n_{j,t}(r)^2
 \le6\sum_rn_{j,t}(r)=6M_{j,t}.                           \tag{2.8}
\]

Complete-grid Parseval and restriction to odd numerators give

\[
 \sum_{a\ {m odd}\ (q)}G_t(a/q)
 \le6q\sum_{j<t}M_{j,t}.                                  \tag{2.9}
\]

Using (2.2),

\[
 {2\over q}\sum_{a\ {m odd}\ (q)}G_t(a/q)
 \le72(t-1){t-2\choose2}<36t^3.                           \tag{2.10}
\]

Markov's inequality at twice the last upper bound leaves at least half of
the (q/2) odd residues and proves (2.6)--(2.7).  \(\square\)

### Lemma 2.3 (natural-cell stability) — **PROVED**

Uniformly for (t\in I_m), (a\in\mathcal G_t), and
(|\theta-a/q|\le X^{-1}),

\[
 G_t(\theta)^{1/2}\le10t^{3/2}                            \tag{2.11}
\]

for all sufficiently large (m).

**Proof.**  Since (|h_Q|<q),

\[
 \left|{d\over d\theta}\Gamma^{\max}_{j,t}(\theta)\right|
 \le2\pi qM_{j,t}.
\]

Because (M_{j,t}\le3t^2), the Euclidean norm of the vector of derivatives
over (j<t) is at most (6\pi qt^{5/2}).  On a cell of radius (X^{-1}),
its variation is at most (6\pi(q/X)t^{5/2}).  For
(t\le\beta m), (q/X=2^{t-m-1}) is exponentially small, so this variation
is at most (t^{3/2}) for large (m).  Combine this with (2.7) and
(\sqrt{72}+1<10).  \(\square\)

## 3. The retained arithmetic input

### Lemma 3.1 (collared companion at middle dyadic rationals) —
**CITED→PROVED**

For every fixed (0<\alpha<\beta<1) and every (\delta>0), uniformly for

\[
 t\in I_m,\quad a\ {m odd}\pmod {2^{t+1}},\quad
 \left|\theta-{a\over2^{t+1}}\right|\le X^{-1},
\]

one has

\[
 |P_\varnothing(\theta)|\ll_{\alpha,\beta,\delta}
 X m^{-1/2+\delta}.                                        \tag{3.1}
\]

**CITED.**  Martin--Mauduit--Rivat, J. Inst. Math. Jussieu 18
(2019), Theorem 1, in the form independently citation-verified in
`FABLE_U10_MMR_G4_AUDIT.md`, is uniform in the additive phase and in the
prescribed binary digit sum.  Vaughan, *The Hardy--Littlewood Method*, 2nd
ed., Theorem 3.1, gives the classical three-term prime exponential-sum
bound at an exact reduced rational.

**Proof from the cited inputs.**  Summing the MMR local formula over the
(O(\sqrt{m\log m})) layers in (K_m), followed by Abel summation for the
logarithmic prime weight, gives the audited layer-transform estimate

\[
 |P_\varnothing(\vartheta)|
 \ll_\delta m\sup_{y\le X}\left|\sum_{p\le y}e(p\vartheta)\right|
       +Xm^{-1/2+\delta}.                                  \tag{3.2}
\]

At (a/2^{t+1}) with (t\in I_m), Vaughan's three terms all have a fixed
power saving in (X); every power of (m) is absorbed by that saving.
Transport from the exact rational through (|\theta-a/q|\le X^{-1}) costs
at most (1+O(X|\theta-a/q|)=O(1)) by Abel summation.  Thus the second term
of (3.2) dominates and proves (3.1).  The collar remains inside
(P_\varnothing) throughout; no two-prime layer swap occurs.  \(\square\)

### Lemma 3.2 (twisted (L^2)) — **CITED→PROVED**

Uniformly in (J),

\[
 \int_{\mathbb T}|P_J(\theta)|^2d\theta
 =\sum_x|f(x)|^2\ll Nm.                                   \tag{3.3}
\]

**Proof.**  Parseval gives the equality because (\chi_J) is unimodular.
The standard PNT/Chebyshev partial-summation estimate
(\sum_{X/2<p<X}(\log p)^2\ll X\log X), with
(X=4N) and (\nu=(\log p)/2), gives the upper bound.  Restricting to
(K_m) can only decrease this nonnegative sum.  \(\square\)

## 4. Assembly of Theorem NR-2

For (t\in I_m), put

\[
 E_t(\theta)=\sum_{1\le j<t}|P_{\{j,t\}}(\theta)|^2.
 \tag{4.1}
\]

### Proposition 4.1 — **PROVED**

For every (t\in I_m),

\[
 {1\over16N}\left|\int_{\mathfrak S_t}
 \overline{P_\varnothing}
 \sum_{j<t}P_{\{j,t\}}\Gamma^{\max}_{j,t}\right|
 \ll m^{2+\delta}|\mathcal A_t|^{1/2}.                    \tag{4.2}
\]

**Proof.**  Cauchy in the (j)-coordinate gives pointwise

\[
 \left|\sum_{j<t}P_{\{j,t\}}\Gamma^{\max}_{j,t}\right|
 \le E_t^{1/2}G_t^{1/2}.                                  \tag{4.3}
\]

The natural cells at a fixed depth are disjoint for large (m), so

\[
 |\mathfrak S_t|\le {2|\mathcal A_t|\over X}.              \tag{4.4}
\]

By Cauchy in (\theta), (3.3), and (t\le m),

\[
 \int_{\mathfrak S_t}E_t(\theta)^{1/2}d\theta
 \le |\mathfrak S_t|^{1/2}
      \left(\int_{\mathbb T}E_t\right)^{1/2}
 \ll m|\mathcal A_t|^{1/2},                              \tag{4.5}
\]

because (X=4N).  Insert (2.11), (3.1), and (4.5) into (4.3), then divide
by (16N).  Since (X/N=4), the result is (4.2).  \(\square\)

Summing (4.2) over (O(m)) depths and using (0.3) proves (0.7).  The choice
(\delta=(2-B)/8) gives

\[
 3+{B\over2}+{2-B\over8}
 =4-{3(2-B)\over8},                                       \tag{4.6}
\]

which proves (NR-2).

### Q2W and quantile normalization — **PROVED**

Fix an odd squarefree (W).  Every center in (0.4) has reduced denominator
(2^{t+1}\) with (t\ge\alpha m).  Its distance from a distinct rational
whose denominator divides (2W) is (\gg_W2^{-t}), whereas both the
fixed-(W) major-arc radius and (0.4)'s radius are (X^{-1}m^{O(1)}).
Since (t\le\beta m< m), every arc in (0.4) lies in the full Q2W minor set
for large (m).

At fixed (\ell), (c_\ell>0) and (W_\ell) are fixed before
(m\to\infty).  Dividing (NR-2) by (c_\ell^2m^4) therefore gives

\[
 O\!\left(c_\ell^{-2}m^{-3(2-B)/8}\right)\longrightarrow0. \tag{4.7}
\]

Thus the exact inner-limit-first (c_\ell^{-2}) discipline is retained.

## 5. Exact occurrence density

### Proposition 5.1 — **PROVED**

The number of native size-two occurrence pairs ((Q,J)) is

\[
 6|\mathcal Q_m|=36{m\choose4}.                            \tag{5.1}
\]

For a fixed largest endpoint (t), there are
(6\binom{t-1}{3}) ordered labels with (\max E_Q=t).  Exactly three of
the six size-two subsets of (E_Q) contain (t).  Consequently the number
of occurrences used in (0.5), summed over (t\in I_m), is

\[
 18\sum_{t\in I_m}{t-1\choose3}
 =18\left{{\lfloor\beta m\rfloor\choose4}
       -{\lceil\alpha m\rceil-1\choose4}\right\}.         \tag{5.2}
\]

Divide (5.2) by (5.1) and let (m\to\infty).  This proves (0.8).

## 6. Fail-closed boundary and remaining lemma

### What is new — **PROVED**

The previously banked McDiarmid packet theorem required radius
(X^{-1}m^{-\gamma}) with a strict volume inequality (\gamma>B) for the
whole masked functional.  Theorem NR-2 reaches the boundary (\gamma=0)
at the natural radius for every (B<2), because the top-endpoint native
two-mask kernel has polynomial rank and bounded modular multiplicity.

### What is not proved — **GAP**

The theorem does not permit (|\mathcal A_t|\asymp2^t).  In (4.5), replacing
the polynomial packet by a positive fraction of all numerators costs
(2^{t/2}), and no banked arithmetic estimate removes it.  Thus the exact
remaining statement is:

**LEMMA NR-DENS (OPEN).**  For some fixed (0<\alpha<\beta<1), prove
(0.6) is (o(c_\ell^2m^4)) when each (\mathcal A_t) contains a fixed
positive fraction of the odd residues modulo (2^{t+1}), with the collar,
companion, mask signs, and (W_\ell)-minor restriction unchanged.

The good-pool construction proves that the label kernel itself does not
obstruct NR-DENS: half of the numerators already satisfy the optimal
polynomial kernel bound (2.11).  The missing input is a joint mean-square
gain for the collared prime companion and the degree-one twisted vector on
that positive-density numerator family.  Complete primitive-family
Parseval, pointwise Vaughan followed by absolute summation, and the unitary
Postnikov change of basis all return the already-audited critical scale.

## 7. Fail-closed ledger

| Item | Grade | Consequence |
|---|---|---|
| Exact masked sector (0.6) | **PROVED** | Masks, companion, collar, and (1/(16N)) retained |
| Max-endpoint occurrence density | **PROVED** | ((\beta^4-\alpha^4)/2) of native (s=2) occurrences |
| Modular multiplicity (le6) | **PROVED from CITED (r_m(h)\le3)** | Polynomial-rank grid energy |
| Half-density good numerator pool | **PROVED** | (G_t\ll t^3) on at least half of primitive numerators |
| Natural-cell stability | **PROVED** | Same kernel bound on radius (X^{-1}) |
| Collared companion bound | **CITED→PROVED** | MMR + Vaughan, (Xm^{-1/2+\delta}) |
| Theorem NR-2 | **PROVED** | Natural radius for (O(m^B)) good centers/depth, (B<2) |
| Positive numerator/Haar density | **GAP** | Lemma NR-DENS remains open |
| Complete T1--T5 form | **0/5** | Lemma R remains open |

The companion checker `ENDGAME_GPT6R_check_route_a_continuation.py` verifies
the finite collision, Parseval, good-pool, and occurrence-count identities.
It corroborates the proof and is not used as a substitute for it.
