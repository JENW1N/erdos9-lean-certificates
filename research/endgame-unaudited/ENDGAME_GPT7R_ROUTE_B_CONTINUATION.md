# ENDGAME_GPT7R_ROUTE_B_CONTINUATION — signed native dispersion after local/QF separation

Date: 2026-07-21. Callsign: GPT-7R. Route: B continuation.

Every assertion is graded **PROVED**, **CITED/BANKED**, **CONDITIONAL**, **GAP**, or
**REFUTED-AS-A-METHOD**. No unmasked scalar bridge, L-function, zero-density
estimate, or Gram-matrix argument is used.

## 0. Fail-closed verdict

1. **[PROVED reduction.]** There is an exact two-currency Route-B target. The
   fixed \(2W\)-local modes and the unabsorbed singular-series modes must be
   removed before taking a family square. The latter cost only
   \(O(\eta(W)m^4)\), hence use the available \(c_\ell^2\)-currency. The remaining
   signed native Vaughan residual must satisfy a one-sided label mean square in
   \(c_\ell^4\)-currency; condition (2.1) below is sufficient for Lemma R.
2. **[PROVED new obstruction.]** Fix \(W\). On every central lower vertex, the
   exact four-bit mask admits \((1/64+o(1))m^4\) labels. Along
   \(m=2^t,\ q=2^t-1\), with \(t\) prime, every fixed-positive-density subfamily of
   those masked labels has a signed complete-grid eigenmode of size
   \(\gg m^4/t^4\), even after orthogonal projection away from all fixed
   congruence modes modulo divisors of \(2W\). The vector may be chosen mean zero,
   so the principal numerator is absent.
3. **[PROVED new reconciliation.]** The preceding raw Mersenne alias is not a
   QF obstruction. All nontrivial squarefree divisors of \(2^t-1\), taken
   together, contribute only \(O(1/(t\log t))\) to each of the two QF series.
   Thus a coefficient-aware proof may charge those local modes before squaring;
   an unweighted or coefficient-agnostic completion may not.
4. **[GAP.]** No prime-specific estimate for the residual in (2.1) is proved.
   Consequently no fixed-positive-density masked label subbulk, and none of
   T1--T5, is closed here. Literal score: **0/5**.

The new content is the simultaneous fixed-local projection theorem (Theorem 3.1),
the exact Mersenne QF calculation (Theorem 4.1), and the resulting normalization
split. The earlier unprojected Mersenne collision lower bound in
ENDGAME_GPT3_FAMILY_DISPERSION.md is consumed but not reissued as new.

## 1. Native object and exact local subtraction

**[CITED/BANKED setup.]** Put \(N=2^m\), let

\[
 \iota(x)=2^{m+1}+1+\sum_{a=1}^m x_a2^a,
 \qquad g_W=\nu-\beta_W,
\]

and keep the mandatory collar \(f_W(x)=g_W(x)1_{K_m}(|x|)\). For an ordered
disjoint label \(Q=(A,B)\), with \(|A|=|B|=2\), put

\[
 h_Q=S_B-S_A,\qquad
 M_Q(x)=1_{x_A=1,\ x_B=0}.                                      \tag{1.1}
\]

The exact native label correlation is

\[
 C_{m,W}(Q):=N^{-1}\!\sum_{|x|\in K_m}M_Q(x)f_W(x)
       \overline{f_W(x-\mathbf1_A+\mathbf1_B)}.                   \tag{1.2}
\]

**[CITED/BANKED identities.]** The native upper-vertex expansion gives

\[
 V_m(f_W)=D_0(f_W)+D_1(f_W)+\sum_{Q\in\mathcal Q_m}C_{m,W}(Q),    \tag{1.3}
\]

with exact diagonal coefficient \(\binom{m-k}{2}\), exact one-exchange
coefficient \(m-k-1\), and disjoint multiplicity one. The banked estimates give
\(D_0+D_1=o_W(m^4)\). Replacing \(\nu\) by \(\Lambda/2\) changes (1.3) by
\(o_W(m^4)\), and the exact Vaughan identity then packetizes (1.2) without
removing either mask or collar; these are Lemmas RB-1--RB-3 of
ENDGAME_GPT7_ROUTE_B.md.

**[CITED/BANKED major/minor reduction.]** With the audited conventions for
\(\sigma_{R_m}\) and \(\sigma_W\), set

\[
 L_{m,W}(Q):={1\over16}
       \bigl(\sigma_{R_m}-\sigma_W\bigr)(h_Q),
 \qquad R_{m,W}(Q):=C_{m,W}(Q)-L_{m,W}(Q).             \tag{1.4}
\]

Then the reduction of record is

\[
 \sum_QR_{m,W}(Q)=\mathcal P_m(\mathbb T\setminus\mathfrak M_m(W))+o_W(m^4),
                                                                    \tag{1.5}
\]

and

\[
 \left|\sum_QL_{m,W}(Q)\right|
 \ll \eta(W)m^4+o_W(m^4).                              \tag{1.6}
\]

The factor \(1/16\) occurs only in the already-audited labelwise major-arc term;
no fixed scalar is used to transfer a masked correlation to an unrestricted one.

## 2. The signed Vaughan mean-square target in the right currencies

**Lemma 2.1 (PROVED: labelwise one-sided dispersion reduction).** Let
\(M_m=|\mathcal Q_m|=6\binom m4\). If

\[
 \boxed{
 \lim_{\ell\to\infty}c_\ell^{-4}
 \limsup_{m\to\infty}{1\over m^4}
 \sum_{Q\in\mathcal Q_m}\bigl(R_{m,W_\ell}(Q)\bigr)_+^2=0,}
                                                                    \tag{2.1}
\]

then T1 (R-MINOR), and hence Lemma R after (QF), holds.

**Proof [PROVED].** Equation (1.5) and Cauchy--Schwarz give

\[
 \sum_QR_{m,W}(Q)
 \le \sum_Q(R_{m,W}(Q))_+
 \le M_m^{1/2}\left(\sum_Q(R_{m,W}(Q))_+^2\right)^{1/2}.              \tag{2.2}
\]

Since \(M_m^{1/2}/m^2\to1/2\), division by \(c_\ell^2m^4\), followed by the
inner \(m\)-limsup and then the outer \(\ell\)-limit, turns (2.2) into the
square root of (2.1). Equation (1.5) transfers the result to the masked minor
integral. The \(o_{W_\ell}(m^4)\) term has inner normalized limsup zero before
division by the fixed \(c_\ell^2>0\). \(\square\)

**Corollary 2.2 (PROVED: two-currency separation).** A proof of (2.1) may and
should first remove (1.4). Combining (2.2) and (1.6) gives the schematic exact
upper bound

\[
 {D_2(d,W_\ell)\over c_\ell^2m^4}
 \le O\!\left({\eta(W_\ell)\over c_\ell^2}\right)
 +\left({M_m\over m^4}\right)^{1/2}
  \left\{ {1\over c_\ell^4m^4}
       \sum_Q(R_{m,W_\ell}(Q))_+^2\right\}^{1/2}+o_{W_\ell}(1).       \tag{2.3}
\]

Thus QF-local terms need only \(\eta(W_\ell)=o(c_\ell^2)\); putting them inside
the family square would unnecessarily demand a \(c_\ell^4\)-scale estimate.

**[PROVED packet interpretation.]** By the exact \(\Lambda/2\) replacement and
Vaughan packetization cited after (1.3), \(R_{m,W}(Q)\) is exactly the aggregate
of the native masked Type-I/Type-II packet correlations after subtraction of
the fixed \(2W\)-local major-arc comparator and the QF-chargeable term (1.4), up
to a family-summed \(o_W(m^4)\) error. Therefore (2.1), rather than an
uncentered complete-grid estimate, is the signed Route-B arithmetic target.

**[CONDITIONAL positive-density payoff.]** For any label families
\(\mathcal S_m\subseteq\mathcal Q_m\), the restricted hypothesis

\[
 c_\ell^{-4}m^{-4}\sum_{Q\in\mathcal S_m}(R_{m,W_\ell}(Q))_+^2\longrightarrow0
                                                                    \tag{2.4}
\]

closes the signed contribution of \(\mathcal S_m\). If
\(|\mathcal S_m|\sim\delta m^4\), this is a literal positive-density label
piece; no such arithmetic estimate is proved below.

## 3. Mersenne aliasing survives every fixed local projection on the native masks

For a lower cube point \(x\), define its exact admitted label fiber

\[
 \mathcal S_x:=\{Q=(A,B)\in\mathcal Q_m:M_Q(x)=1\}.                    \tag{3.1}
\]

**Lemma 3.0 (PROVED: mask size).** If \(|x|=k\), then

\[
 |\mathcal S_x|=\binom k2\binom{m-k}2.                                \tag{3.2}
\]

In particular, uniformly for \(k\in K_m\),

\[
 |\mathcal S_x|=(1/64+o(1))m^4.                                      \tag{3.3}
\]

**Proof [PROVED].** The mask chooses the two elements of \(A\) among the one
bits and the two elements of \(B\) among the zero bits, proving (3.2). The
collar has \(k=m/2+o(m)\), which gives (3.3). \(\square\)

**Lemma 3.0A (PROVED: a fixed dense label family remains dense on many native
mask fibers).** Let \(\mathcal T_m\subseteq\mathcal Q_m\) satisfy
\(|\mathcal T_m|\ge\delta|\mathcal Q_m|\), with fixed \(0<\delta\le1\).
For uniform \(x\) on any central layer \(|x|=k\in K_m\),

\[
 \mathbb E_x|\mathcal T_m\cap\mathcal S_x|
 ={(k)_2(m-k)_2\over(m)_4}|\mathcal T_m|
 \ge\left({\delta\over64}+o(1)\right)m^4.              \tag{3.3a}
\]

For all sufficiently large \(m\), a proportion at least \(\delta/3\) of that
layer satisfies

\[
 |\mathcal T_m\cap\mathcal S_x|\ge{\delta m^4\over128}. \tag{3.3b}
\]

**Proof [PROVED].** For every fixed label \(Q=(A,B)\), exactly
\(\binom{m-4}{k-2}\) of the \(\binom mk\) layer points have \(x_A=1,x_B=0\).
This probability is \((k)_2(m-k)_2/(m)_4=1/16+o(1)\), uniformly in the
collar, which proves (3.3a) after summing over \(Q\in\mathcal T_m\).
By (3.3), the random variable in (3.3a) is at most
\((1/64+o(1))m^4\). If the proportion in (3.3b) is \(\rho_m\), bounding the
variable by \(\delta m^4/128\) off that event and by its maximum on the event
gives \(\rho_m\ge\delta/2+o(1)\), hence \(\rho_m\ge\delta/3\) eventually.
\(\square\)

For fixed odd squarefree \(W\), let the fixed-local label space on a subfamily
\(\mathcal S\) be

\[
 \mathcal L_W(\mathcal S):=
 \operatorname{span}\{Q\mapsto1_{h_Q\equiv c\ (d)}:
                   d\mid2W,\ c\bmod d\}\big|_{\mathcal S}.           \tag{3.4}
\]

Its dimension is at most

\[
 D_W:=\sum_{d\mid2W}d,                                                 \tag{3.5}
\]

and it contains the constant vector.

**Theorem 3.1 (PROVED: signed native projected-Mersenne obstruction).** Fix
\(W\) and \(\delta>0\). For every sufficiently large prime \(t\), put

\[
 m=2^t,\qquad q=2^t-1=m-1.                                             \tag{3.6}
\]

Choose \(t\) larger than every \(\operatorname{ord}_p(2)\), \(p\mid W\); then
\((q,W)=1\) and \(\operatorname{ord}_q(2)=t\). Let \(x\) be any collared lower
vertex and let \(\mathcal S\subseteq\mathcal S_x\) satisfy
\(|\mathcal S|\ge\delta m^4\). There is a nonzero signed coefficient vector
\(z=(z_Q)_{Q\in\mathcal S}\), orthogonal to every fixed-local mode in (3.4),
such that

\[
 {1\over q}\sum_{a=1}^{q-1}
 \left|\sum_{Q\in\mathcal S}z_Qe(ah_Q/q)\right|^2
 \ge {\delta m^4\over2t^4}\sum_{Q\in\mathcal S}|z_Q|^2.              \tag{3.7}
\]

For the full native mask fiber \(\mathcal S_x\), (3.3) permits, for all large
\(m\), the explicit choice \(\delta=1/128\), hence the right side of (3.7) is
at least \(m^4/(256t^4)\sum|z_Q|^2\).

**Proof [PROVED].** On \(\ell^2(\mathcal S)\), define the positive operator

\[
 \langle B_qz,z\rangle
 :={1\over q}\sum_{a\bmod q}
   \left|\sum_{Q\in\mathcal S}z_Qe(ah_Q/q)\right|^2
 =\sum_{c\bmod q}\left|\sum_{\substack{Q\in\mathcal S\\h_Q\equiv c(q)}}z_Q\right|^2.
                                                                    \tag{3.8}
\]

Thus \(B_q\) is block-all-ones on the residue fibers. Its trace is
\(|\mathcal S|\), its rank is the number of occupied residue fibers, and its
operator norm is the largest fiber size.

Because \(2^t\equiv1\pmod q\), every \(h_Q\pmod q\) depends on only the four
exponent classes modulo \(t\). Hence

\[
 \operatorname{rank}B_q\le t^4.                                      \tag{3.9}
\]

The uniform occupancy lemma RB-4a, applied with
\(\operatorname{ord}_q(2)=t\), gives

\[
 \|B_q\|\le {m^3\over4}\left\lceil{m\over t}\right\rceil
 \le {m^4\over2t}.                                                     \tag{3.10}
\]

Let \(P\) be orthogonal projection onto
\(\mathcal L_W(\mathcal S)^\perp\). Positivity, (3.5), and (3.10) give

\[
 \operatorname{tr}(PB_qP)
 \ge |\mathcal S|-D_W\|B_q\|
 \ge\delta m^4-{D_Wm^4\over2t}
 \ge {\delta m^4\over2}                                               \tag{3.11}
\]

once \(t\ge D_W/\delta\). The rank in (3.11) is at most \(t^4\), so its
largest eigenvalue is at least \(\delta m^4/(2t^4)\). Choose a corresponding
eigenvector \(z\in\mathcal L_W(\mathcal S)^\perp\). Since the constant vector
belongs to (3.4), \(\sum_Qz_Q=0\); the \(a=0\) term in (3.8) vanishes. This
proves (3.7).

Finally, if a prime \(p\mid W\) also divided \(q\), then
\(\operatorname{ord}_p(2)\mid t\). For prime \(t\) larger than that fixed
order, this is impossible. Also \(q\mid2^t-1\), while
\(0<2^s-1<q\) for \(0<s<t\), so \(\operatorname{ord}_q(2)=t\). \(\square\)

**Corollary 3.1A (PROVED: arbitrary fixed local enlargement).** The same
conclusion holds if \(\mathcal L_W(\mathcal S)\) is replaced by any subspace
\(\mathcal L\subseteq\ell^2(\mathcal S)\) which contains the constant vector
and has dimension \(D=O_W(1)\). One replaces \(D_W\) by \(D\) in (3.11).
Thus finitely many extra fixed-\(W\) packet modes, endpoint-residue modes, or
boundary classes do not evade the obstruction.

**[PROVED nested-limit rider.]** For every fixed outer index \(\ell\),
\(D_{W_\ell}\) is constant during the inner \(m\to\infty\) limit, so primes
\(t>D_{W_\ell}/\delta\) are available. No estimate uniform in \(\ell\) is
asserted or needed for this method-class wall.

**Corollary 3.1B (PROVED: fixed positive-density thinning does not evade the
native obstruction).** Let \(\mathcal T_m\subseteq\mathcal Q_m\) have density
at least \(\delta>0\). On a proportion at least \(\delta/3\) of every central
layer, Theorem 3.1 applies to
\(\mathcal S=\mathcal T_m\cap\mathcal S_x\), with its theorem-parameter
\(\delta/128\). Thus the signed locally orthogonal energy lower bound on
those vertices is

\[
 {1\over q}\sum_{a=1}^{q-1}
 \left|\sum_{Q\in\mathcal T_m\cap\mathcal S_x}z_Qe(ah_Q/q)\right|^2
 \ge {\delta m^4\over256t^4}\sum_Q|z_Q|^2.             \tag{3.11a}
\]

The vector \(z\) may depend on \(x\); therefore (3.11a) is a wall for
pointwise coefficient-uniform completion, not a counterexample to the
specific globally coupled prime coefficients.

**Corollary 3.2 (PROVED method-class wall).** The lower bound in (3.7) is
larger by a factor \(\gg m/t^4\) than the uniform-residue scale
\(|\mathcal S|/q\asymp m^3\). Hence no coefficient-agnostic complete-grid
estimate can obtain uniform-residue dispersion on a positive-density native
mask subbulk merely by (i) deleting a fixed fraction of labels and (ii)
projecting away every fixed \(2W\)-congruence mode. This does not refute the
specific Vaughan coefficients in (2.1).

## 4. The same Mersenne divisor lattice has vanishing QF charge

Let \(t\) be an odd prime, \(M_t=2^t-1\), and
\(R_t=\operatorname{rad}(M_t)\). Put

\[
 A_t={\log2\over2\log(2t+1)},\qquad
 B_t={\log2\over4t\log(2t+1)}.                                       \tag{4.1}
\]

**Theorem 4.1 (PROVED: exact Mersenne QF budget).** Every prime
\(p\mid M_t\) satisfies

\[
 \operatorname{ord}_p(2)=t,\qquad p\equiv1\pmod{2t}.                  \tag{4.2}
\]

Consequently

\[
 \sum_{\substack{r\mid R_t\\r>1}}
 {\mu^2(r)\over\varphi(r)\operatorname{ord}_r(2)}
 ={1\over t}\left\{\prod_{p\mid M_t}
       \left(1+{1\over p-1}\right)-1\right\}
 \le {1\over t}\bigl(e^{A_t}-1\bigr)
 =O\!\left({1\over t\log t}\right),                                \tag{4.3}
\]

and

\[
 \sum_{\substack{s\mid R_t\\s>1}}{\mu^2(s)\over\varphi(s)^2}
 =\prod_{p\mid M_t}\left(1+{1\over(p-1)^2}\right)-1
 \le e^{B_t}-1
 =O\!\left({1\over t\log t}\right).                                \tag{4.4}
\]

If \(t\) is chosen as in Theorem 3.1, every divisor displayed in (4.3)--(4.4)
is coprime to \(W\), so these are literally QF-chargeable, not fixed-local,
modes.

**Proof [PROVED].** Since \(t\) is prime, the order of \(2\pmod p\) is a
nontrivial divisor of \(t\), hence is \(t\). Both \(2\) and \(t\) divide
\(p-1\), proving (4.2). If \(\omega=\omega(M_t)\), then

\[
 (2t+1)^\omega\le R_t\le M_t<2^t,\qquad
 \omega<{t\log2\over\log(2t+1)}.                                    \tag{4.5}
\]

For every nontrivial squarefree \(r\mid R_t\), the order modulo \(r\) is
the least common multiple of copies of \(t\), hence is \(t\). Multiplicativity
of \(\varphi\) gives the equalities in (4.3)--(4.4). Moreover,

\[
 \sum_{p\mid M_t}{1\over p-1}\le{\omega\over2t}\le A_t,
 \qquad
 \sum_{p\mid M_t}{1\over(p-1)^2}\le{\omega\over4t^2}\le B_t.        \tag{4.6}
\]

The inequality \(\prod_i(1+x_i)\le\exp(\sum_ix_i)\), for \(x_i\ge0\),
proves the upper bounds. Finally \(A_t=O(1/\log t)\) and
\(B_t=O(1/(t\log t))\), and \(e^y-1=O(y)\) for \(0\le y\le1\), giving the
last estimates. Coprimality with \(W\) was proved in Theorem 3.1. \(\square\)

**Corollary 4.2 (PROVED scope reconciliation).** The raw collision operator
in Theorem 3.1 and the QF local weight measure different objects. Mersenne
aliasing remains a decisive obstruction to any unweighted, uniform-in-the-label-
coefficients completion, even after fixed-local centering. It contributes a
vanishing amount when its divisor modes occur with exactly the coefficients in
the two QF series. Therefore a valid Vaughan proof must exhibit those
coefficients before charging the modes; merely naming a gcd modulus does not
license QF absorption.

## 5. Exact remaining arithmetic lemma and grading

**LEMMA RB-SIGNED-II (GAP).** There exist odd squarefree \(W_\ell\), floors
\(c_\ell>0\), and Vaughan cutoffs (allowed to depend on fixed \(\ell\), but not
on the label) such that:

1. **[GAP clause.]** after exact native packetization, every fixed congruence
   mode \(d\mid2W_\ell\) is canceled by the \(\beta_{W_\ell}\) comparator;
2. **[GAP clause.]** every remaining divisor-local main term is put into
   \(L_{m,W_\ell}(Q)\) with the exact QF coefficients of (1.4), with total
   family cost \(O(\eta(W_\ell)m^4)+o_{W_\ell}(m^4)\);
3. **[GAP clause.]** the signed incomplete Type-I terms, Type-II terms, dyadic
   boundaries, and completion errors aggregate to \(R_{m,W_\ell}(Q)\) and obey
   (2.1).

**[PROVED conditional consequence.]** LEMMA RB-SIGNED-II plus
\(\eta(W_\ell)/c_\ell^2\to0\) proves Lemma R by Corollary 2.2. The masks
\(M_Q\), collar \(K_m\), factor \(1/16\) in the local term, and nested
\(m\to\infty\) then \(\ell\to\infty\) normalization are explicit throughout.

**[GAP final grade.]** Theorem 3.1 rules out a coefficient-uniform proof of
clause 3 on every positive-density masked subbulk. Theorem 4.1 simultaneously
shows that this does not rule out a coefficient-aware, QF-separated proof.
No available audited input supplies the required signed prime-bilinear
cancellation. Positive-density masked label fraction closed: **0%**;
T1--T5: **0/5**; Lemma R: **GAP**.

## 6. Checker

ENDGAME_GPT7R_check_route_b_continuation.py verifies the exact native mask
count, the Mersenne residue occupancy/rank facts on finite examples, the order and
coprimality assertions, and the two QF Euler-product identities using exact rational
arithmetic.
