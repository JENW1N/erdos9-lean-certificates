# ENDGAME_GPT2_ROUTE_B — KERNEL-B audit of masked vertex dispersion

**Callsign:** KERNEL-B (the earlier GPT-2 callsign was duplicated).  
**Route:** B / T4, native masked upper-vertex square.  
**Verdict:** **EXACT FAIL-CLOSED OBSTRUCTION; 0% of T1–T5 closed.**

The exact T4 normalization and the `|A∩B|=1` kernel are sound.  The audited
near-Sidon identity gives the best possible `sqrt(number of labels)` loss, but no
little-oh factor.  Together with BD2-1 it proves the genuine grouped estimate
`sum_h |Delta_h(W)|^2 <<_W m^4`, which returns only the critical `O_W(m^4)`
family bound.  More decisively, the completely explicit, `W=3`-conditioned
Type-I divisor field

\[
 f(n):=\beta_{15}(n)-\beta_3(n)
      =\frac38-\frac38 1_{3\mid n}-\frac{15}{8}1_{5\mid n}
        +\frac{15}{8}1_{15\mid n}
\]

has native central-layer vertex dispersion

\[
 2^{-m}\sum_{u:\,|u|-2\in K_m}
 \left|\sum_{B\in\binom{\operatorname{supp}u}{2}}
 f\bigl(\iota_d(u)-\textstyle\sum_{b\in B}2^b\bigr)\right|^2
   =\left(\frac9{65536}+o(1)\right)m^4.                 \tag{K-B.1}
\]

Thus `r_m(h)≤3`, the exact `sum r_m(h)^2`, divisor incidence, bounded
`L^2`, preservation of the masks and layers, and even exact mean-zero conditioning
modulo `W=3` do **not** imply the desired `o(m^4)` vertex bound.  This does not
refute a genuinely signed Vaughan Type-II estimate for the prime field.  It proves
that local Type-I modes outside `W` must first be absorbed/charged to the outer
`W`-tail budget; treating them by incidence and coefficient size cannot close T4.

The proof is elementary and uses neither L-functions, zero-density estimates,
individual-shift asymptotics, Gram matrices, nor the scalar carry-broken surrogate.
The certificate is `ENDGAME_GPT2_check_route_b.py`.

---

## 1. Audited inputs and exact conventions

I read `ENDGAME_INBOX.md` in full before starting and again after the U5/U7
adjudications landed.  The inputs actually consumed are:

1. The mission's T4 is the central-layer upper-vertex square, and Route B is
   explicitly asked to use Vaughan plus the S6 data
   (`pasted-text-1.txt:43–50, 73–75, 82, 114–118`).
2. The masked object, its ordered-label convention, and the fact that only the
   **upper** side remains are the record in
   `FABLE_U5_VERDICT.md:53–74, 132–148`.
3. The exact `|A∩B|=1` normalization flag is recorded at
   `FABLE_U5_TOOLS_AUDIT.md:88–112` and
   `FABLE_U5_VERDICT.md:191–192`.
4. The carry table's genuine mass is `m^4/64`, not `m^4/256`
   (`FABLE_U5_VERDICT.md:114–130`; especially lines 117–120).
5. The near-Sidon theorem is
   `FABLE_U8_CENSUS_AUDIT.md:73–107`, independently summarized in
   `FABLE_BATCH3_TRIAGE.md:317–323, 423–428`.
6. The divisor incidence theorem is BD2-1
   (`FABLE_BATCH2_TRIAGE.md:30–39` and
   `FABLE_B2_VERDICT.md:155–168`).
7. Fixed-`W` arc work must include every `q|2W`
   (`FABLE_U5_VERDICT.md:76–82`), and unconditioned global variance is false;
   `3|W` is architectural (`FABLE_U7_LIT_AUDIT.md:81–99`,
   `FABLE_U7_VERDICT.md:66–78`).
8. The masked integer shift has no carry and preserves the layer
   (`FABLE_U8_MASKEDMAJOR_AUDIT.md:20–44`).  In particular, the scalar
   carry-alias surrogate is not used here.
9. Purely soft closure is barred, while a signed Vaughan I/II estimate remains
   an allowed arithmetic exit (`FABLE_U6_WALLS_AUDIT.md:191–243`).
10. The superseding E9-END statement retains vertex dispersion as success route
    S3 and records `eta(W_l)/c_l^2 -> 0` as a sufficient condition for `(QF)` only
    (`FABLE_U9_VERDICT.md:176–250`, especially lines 229–244).

Let

\[
 N:=2^m,\qquad
 \iota_d(x)=2^{m+1}+1+\sum_{a=1}^m x_a2^a,
\]

and let `K_m` be the audited central lower-layer window.  The only property of
its exact endpoints needed below is

\[
 2^{-m}\#\{u:|u|-2\in K_m\}=1-o(1),                  \tag{K-B.2}
\]

which follows directly from the binomial tail at the stated width
`sqrt(eta_0 m log m)`, `eta_0>0`.

Write

\[
 \mathcal P_m=\binom{[m]}2,qquad S_B=\sum_{b\in B}2^b,
\]

and let

\[
 \mathcal Q_m=\{(A,B)\in\mathcal P_m^2:A\cap B=\varnothing\},
 \quad h_{A,B}=S_B-S_A.
\]

The labels are ordered, so

\[
 M_m:=|\mathcal Q_m|=\binom m2\binom{m-2}2=6\binom m4
   =\frac{m(m-1)(m-2)(m-3)}4.                       \tag{K-B.3}
\]

For a field `w` on the lower cube define the native upper-vertex operator

\[
 U_2w(u):=\sum_{B\in\binom{\operatorname{supp}u}{2}}w(u-1_B),
 \qquad
 \mathcal V_m(w):=2^{-m}\sum_{u:\,|u|-2\in K_m}|U_2w(u)|^2. \tag{K-B.4}
\]

When `w` is periodic as an integer weight, `w(u-1_B)` means
`w(iota_d(u)-S_B)`.  Since `B⊂supp(u)`, this subtraction clears two `1` bits
and creates no borrow.

---

## 2. The exact vertex expansion and the kernel-multiplicity check

### Proposition K-B.1 (PROVED)

For every real field `w`, expanding (K-B.4) by the intersection size of the
two deletion pairs gives exactly

\[
 \mathcal V_m(w)=D_0(w)+D_1(w)+D_2(w),               \tag{K-B.5}
\]

where `D_2` is the ordered, multiplicity-one, genuinely masked two-exchange
form; the `|B∩C|=1` term is the one-exchange form with coefficient
`m-k-1` on lower layer `k`; and

\[
 D_0(w)=2^{-m}\sum_{x:\,|x|\in K_m}
          \binom{m-|x|}{2}|w(x)|^2.                  \tag{K-B.6}
\]

#### Proof

Expand `|U_2w(u)|^2` as the ordered sum over deletion pairs `(B,C)`.

* If `B=C`, put `x=u-1_B`.  Conversely, a lower vertex `x` has exactly
  `binom(m-|x|,2)` two-zero sets that can be added to form `u`.  This is
  (K-B.6).
* If `B∩C={j}`, write `B\C={b}` and `C\B={a}` and put `x=u-1_B`.
  Then `x_a=1`, `x_b=0`, `x_j=0`, and
  `u-1_C=x-1_a+1_b`.  For a fixed oriented one-exchange
  `x -> x-1_a+1_b` on lower layer `k`, the common deleted bit `j` may be
  any common zero except `b`, hence there are **exactly `m-k-1` choices**.
  There is no extra factor two: `(B,C)` and the oriented lower exchange
  determine one another.
* If `B∩C=empty`, put `x=u-1_B`.  Then `x` is `1` on `C`, `0` on `B`, and
  `u-1_C=x-1_C+1_B`.  Thus the label is `(A,B)=(C,B)`, its integer shift is
  `S_B-S_C`, and it occurs once.  Conversely every masked ordered disjoint
  label has this unique upper vertex.

These three cases partition the expansion.  ∎

For the prime field `g=nu-beta_W`, the audited mass bound gives

\[
 D_0(g)\ll_W m^3,
\]

and banked D1-C gives `D_1(g)=O_W(m^3 polylog(m))=o_W(m^4)`.  Therefore the
T4 upper bound and the upper side of `D_2` differ by `o_W(m^4)`, exactly as
the campaign states.

### Native `1/64` normalization (PROVED)

For the constant field `w=1`, every genuine label has exactly `2^{m-4}`
masked vertices on the full cube.  Hence its normalized two-exchange mass is

\[
 2^{-m}M_m2^{m-4}=\frac{M_m}{16}
   =\left(\frac1{64}+O(m^{-1})\right)m^4.             \tag{K-B.7}
\]

This is the audited complete genuine rung `1/64`.  No `1/256` convention
appears, and no scalar carry aliases are admitted.

No arc calculation occurs in Proposition K-B.1.  If it is later inserted
into fixed-`W` Fourier arcs, the arc family must be `q|2W`; nothing here
licenses an odd-`q`-only replacement.

---

## 3. What the near-Sidon theorem buys—and exactly what it does not

Let

\[
 r_m(h)=\#\{Q\in\mathcal Q_m:h_Q=h\}.
\]

The audited theorem gives

\[
 r_m(h)\le3,\qquad \sum_h r_m(h)=M_m,                \tag{K-B.8}
\]

and

\[
 R_m:=\sum_h r_m(h)^2
   =M_m+2(m-4)^2(m+1)
   =\frac{m^4+2m^3-45m^2+58m+128}{4}.               \tag{K-B.9}
\]

Thus

\[
 R_m^{1/2}=\frac{m^2}{2}\bigl(1+O(m^{-1})\bigr).     \tag{K-B.10}
\]

### Proposition K-B.2 (PROVED: exact Cauchy threshold)

For any complex sequence `c_h` on the attained shifts,

\[
 \left|\sum_{Q\in\mathcal Q_m}c_{h_Q}\right|
 \le R_m^{1/2}\left(\sum_h|c_h|^2\right)^{1/2}.      \tag{K-B.11}
\]

Consequently, to deduce an `o(c_l^2 m^4)` family sum from this inequality at
the `l`-th outer modulus, one needs the genuinely vanishing signed variance

\[
 \sum_h|c_h|^2=o(c_l^4m^4).                          \tag{K-B.12}
\]

An `O(c_l^4m^4)` bound only returns `O(c_l^2m^4)`, exactly the critical
scale.  The collision excess in (K-B.9) changes (K-B.10) only by a relative
`O(1/m)`; it supplies no vanishing factor.  If the masks make the errors
label-dependent rather than shift-dependent, the corresponding inequality
with `M_m` and `sum_Q |c_Q|^2` has the same threshold.  Bounded shift
multiplicity does not remove that mask dependence.

#### Proof

Group by `h` and apply Cauchy–Schwarz to `sum_h r_m(h)c_h`; insert (K-B.9).
The scale assertion follows by squaring the desired bound.  ∎

The BD2 incidence estimate says, for odd `q`,

\[
 N_q:=\sum_{q\mid h}r_m(h)
 \le 4m^3\left(\frac m{e(q)}+1\right),
 \qquad e(q)=\operatorname{ord}_q(2).                \tag{K-B.13}
\]

It controls sums of **nonnegative local divisor weights** by interchanging
`sum_Q sum_{q|h_Q}`.  It does not itself prove (K-B.12), which is a signed
prime-vs-model mean square.

The first unabsorbed prime already shows the scale.  Modulo `5`, the powers
of two are equidistributed over `H_5={1,2,3,4}`.  For two independent residues
from `H_5`, their sum is `0` with probability `1/4` and each nonzero value
with probability `3/16`.  Hence two such pair-sums agree with probability

\[
 \left(\frac14\right)^2+4\left(\frac3{16}\right)^2
 =\frac{13}{64}.                                     \tag{K-B.14}
\]

Deleting labels with repeated endpoints costs only `O(m^3)`, so

\[
 N_5=\left(\frac{13}{64}+O(m^{-1})\right)M_m
     =\frac{13}{256}m^4+O(m^3).                      \tag{K-B.15}
\]

Thus divisor incidence at a fixed unabsorbed prime is itself critical-scale,
not a saving.  Equation (K-B.15) is fully compatible with (K-B.13), whose
right side at `q=5`, `e(5)=4`, is `m^4+O(m^3)`.

### Proposition K-B.2A (PROVED: the available RMS estimate is exactly critical)

After this calculation was complete, Codex-B posted the same native-kernel
normalization together with a quadratic singular-series consequence of BD2-1
(`ENDGAME_INBOX.md:486–519`; full proof
`ENDGAME_CODEX_B_ROUTEB.md:159–303`).  I checked that proof line by line.  For
completeness, here is the argument in this manuscript's notation.

Put

\[
 \sigma(h)=\prod_{\substack{p\mid h\\p>2}}\left(1+\frac1{p-2}\right),
 \qquad S_2(h)=2C_2\sigma(h).
\]

Then

\[
 \sum_{Q\in\mathcal Q_m}S_2(h_Q)^2\ll m^4.           \tag{K-B.15a}
\]

Indeed, set

\[
 b_p=\frac2{p-2}+\frac1{(p-2)^2},\qquad
 b(q)=\prod_{p\mid q}b_p
\]

for odd squarefree `q`.  The positive expansion is

\[
 \sigma(h)^2=\sum_{\substack{q\mid h\\q\ \mathrm{odd\ squarefree}}}b(q). \tag{K-B.15b}
\]

The order-weighted series `sum_q b(q)/e(q)` converges.  To see this, if
`e(q)<=K`, then `q` divides `M_K=prod_{j<=K}(2^j-1)`, and

\[
 \sum_{e(q)\le K}b(q)
 \le\prod_{p\mid M_K}(1+b_p)
 \ll\left(\frac{M_K}{\varphi(M_K)}\right)^2
 \ll(\log K)^2.                                      \tag{K-B.15c}
\]

Here `1+b_p=((p-1)/(p-2))^2`, and its ratio to
`(1-1/p)^{-2}` is `(1+1/(p(p-2)))^2`, whose product converges.  Also
`log M_K=O(K^2)`, so the elementary `n/phi(n)<<log log n` estimate gives
the last bound.  Partial summation of (K-B.15c) proves convergence.

Split (K-B.15b) at `P^+(q)<=m^2`.  For the smooth part, (K-B.13) gives

\[
 \sum_{P^+(q)\le m^2}b(q)N_q
 \le4m^3\left(m\sum_q\frac{b(q)}{e(q)}
       +\prod_{3\le p\le m^2}(1+b_p)\right)
 \ll m^4,                                             \tag{K-B.15d}
\]

because the Euler product is `O((log m)^2)`.  For a fixed nonzero binary
shift `|h|<2^{m+2}`, there are `O(m/log m)` prime divisors larger than `m^2`,
and their `b_p`-sum is `O(1/(m log m))`.  Multiplying by the smooth factor
`O((log m)^2)`, the rough part of `sigma(h)^2` is `O(log m/m)` per label,
or `O(m^3 log m)=o(m^4)` after summing over labels.  This proves
(K-B.15a).

For the actual masked prime field define

\[
 \delta_Q(W)=2^{-m}\sum_{x:\,|x|\in K_m}E_Q(x)
             g(x)g(T_Qx),\qquad
 \Delta_h(W)=\sum_{Q:h_Q=h}\delta_Q(W).              \tag{K-B.15e}
\]

The banked fixed-shift sieve majorant gives
`|delta_Q(W)|<<_W 1+S_2(h_Q)`.  Thus (K-B.15a), followed by
`r_m(h)<=3`, gives the genuine grouped family estimate

\[
 \sum_h|\Delta_h(W)|^2
 \le3\sum_Q|\delta_Q(W)|^2\ll_Wm^4.                  \tag{K-B.15f}
\]

Combining (K-B.15f) with (K-B.11) (or ordinary Cauchy over the attained
shifts) returns only `D_2(g)=O_W(m^4)`.  This is the rigorous
near-Sidon/divisor-incidence dispersion estimate available from the banked
inputs, and it stops exactly at the critical scale: (K-B.12) asks for
little-oh, while (K-B.15f) supplies big-Oh.

---

## 4. Vaughan audit: an exact W-conditioned Type-I obstruction

Opening one von Mangoldt factor by Vaughan creates Type-I divisor sums and
signed Type-II bilinear sums.  In the native vertex square, two Type-I
divisibility conditions are compatible precisely through divisors of
`S_B-S_C=h`; this is the point where (K-B.13) legitimately enters.  However,
bounding the Type-I coefficients absolutely and invoking (K-B.13) cannot
produce a little-oh: the next local model increment is itself a bounded
Type-I divisor polynomial and has critical vertex mass.

This section proves that assertion exactly.  It is an audit of the proposed
implication, not a claim that all signed Vaughan decompositions fail.

### The local field

Take the permitted conditioned modulus `W=3` and define

\[
 f(n):=\beta_{15}(n)-\beta_3(n).
\]

Equivalently,

\[
 f(n)=\frac32 1_{3\nmid n}
       \left(\frac54 1_{5\nmid n}-1\right),          \tag{K-B.16}
\]

which expands to the four-term divisor polynomial in the opening display.
It is therefore already in the finite divisor-sum class seen by a Type-I
congruence/incidence bound.

On residues modulo `15`,

\[
 f(z)=
 \begin{cases}
 0,&3\mid z,\\
 -3/2,&5\mid z,\ 3\nmid z,\\
 3/8,&(z,15)=1.
 \end{cases}                                         \tag{K-B.17}
\]

For each residue `a mod 3`, the sum of `f(z)` over the five lifts
`z=a mod 3` is zero: for `a=0` all terms vanish, while for `a=1,2` there
are four values `3/8` and one value `-3/2`.  Thus this is **exactly
mean-zero in every mod-3 class**, not an unconditioned W18 witness.  Also

\[
 \frac1{15}\sum_{z\bmod15}|f(z)|^2=\frac38.          \tag{K-B.18}
\]

Its `L^2` mass is bounded, much smaller than the allowed `O_W(m)` prime-field
budget.

### Theorem K-B.3 (PROVED: local-5 vertex obstruction)

For the central upper vertices in (K-B.4), the periodic field (K-B.16)
satisfies (K-B.1).  Moreover, in the exact expansion (K-B.5),

\[
 D_2(f)=\left(\frac9{65536}+o(1)\right)m^4.           \tag{K-B.19}
\]

#### Proof

The orbit of `2` modulo `15` is

\[
 H=\{1,2,4,8\}.
\]

For `r in H`, let

\[
 c_r(u)=\#\{a\le m:u_a=1,\ 2^a=r\pmod{15}\}.
\]

Each residue class contains `m/4+O(1)` positions.  By Hoeffding and a union
bound, outside a set of cube density `o(1)`, simultaneously

\[
 c_r(u)=\frac m8+o(m)\qquad(r\in H).                 \tag{K-B.20}
\]

For example, deviations at most `m^{3/4}` already leave an exponentially
small exceptional set.

Let `C_t(u)` be the number of unordered deletion pairs `B` in `supp(u)`
with `S_B=t mod 15`.  Exactly,

\[
 C_t(u)=\frac12\sum_{\substack{r,s\in H\\r+s=t}}
       \bigl(c_r(u)c_s(u)-1_{r=s}c_r(u)\bigr).        \tag{K-B.21}
\]

Combining (K-B.20) and (K-B.21), uniformly in `t`,

\[
 C_t(u)=\frac{m^2}{128}
      \#\{(r,s)\in H^2:r+s=t\}+o(m^2).              \tag{K-B.22}
\]

Put `z=iota_d(u) mod 15` and define the fixed convolution

\[
 A(z):=\sum_{r,s\in H}f(z-r-s).                      \tag{K-B.23}
\]

Then (K-B.22) gives, off an `o(1)`-density set,

\[
 U_2f(u)=\frac{m^2}{128}A(z)+o(m^2).                 \tag{K-B.24}
\]

The residue `z` is asymptotically uniform modulo `15`.  Indeed, for every
nonzero Fourier character `t mod 15`,

\[
 2^{-m}\sum_u e\!\left(\frac{t\iota_d(u)}{15}\right)
 =e\!\left(\frac{t(2^{m+1}+1)}{15}\right)
  \prod_{a=1}^m\frac{1+e(t2^a/15)}2,                 \tag{K-B.25}
\]

and each complete four-factor block has modulus strictly below one.  There
are finitely many nonzero `t`, so (K-B.25) decays exponentially uniformly.

Direct exact evaluation of (K-B.23), in the order `z=0,...,14`, gives

\[
\begin{split}
 A(z)=(&-9/2,\ 3/4,\ 3/4,\ 9/8,\ 3/4,\ 3/4,\ 9/8,\ -9/8,\\
       &3/4,\ 9/8,\ 3/4,\ -9/8,\ 9/8,\ -9/8,\ -9/8),
\end{split}                                          \tag{K-B.26}
\]

so

\[
 \sum_{z\bmod15}A(z)^2=\frac{135}{4}.               \tag{K-B.27}
\]

Since `|f|≤3/2`, one always has `|U_2f(u)|=O(m^2)`.  Removing the exceptional
set from (K-B.20) and the complement of the central set (K-B.2) therefore
changes the normalized square by `o(m^4)`.  Averaging (K-B.24) with
(K-B.25)–(K-B.27) yields

\[
 \mathcal V_m(f)
 =\frac{m^4}{128^2}\cdot\frac1{15}\cdot\frac{135}{4}+o(m^4)
 =\left(\frac9{65536}+o(1)\right)m^4.
\]

Finally, (K-B.6) and boundedness give `D_0(f)=O(m^2)`.  The number of ordered
`|B∩C|=1` pairs at a vertex is at most `m(m-1)(m-2)`, so
`D_1(f)=O(m^3)` without any prime input.  Equation (K-B.5) then gives
(K-B.19).  ∎

---

## 5. Exact obstruction and the remaining arithmetic lemma

Theorem K-B.3 refutes the following tempting Route-B inference:

> For a `3|W`-conditioned field with the allowed `L^2` mass, a Vaughan
> Type-I coefficient bound plus `r_m(h)≤3`, exact `sum r_m(h)^2`, and BD2
> divisor incidence forces native vertex dispersion `o(m^4)`.

The counterfield satisfies stronger hypotheses than that inference uses:

* it is exactly centered in every residue class modulo `W=3`;
* it is a four-term divisor polynomial (not a soft arbitrary witness);
* its normalized `L^2` mass tends to `3/8`;
* it uses the native bit masks and keeps the central layers intact;
* the same S6 and BD2 facts apply to its shift family;
* nevertheless its two-exchange/vertex mass is a positive constant times
  `m^4`.

The mechanism is not mysterious: `q=5` is outside `W=3`, and (K-B.15)
shows that the corresponding congruence compatibility occurs on a
critical-density set of labels.  In fixed-`W=3` arc language, the required
`q|2W` family contains `q|6`, not the local `5`-mode.  Passing to `W=15`
absorbs this particular mode.  More generally, the correct outer
`W_l`/Romanoff-tail architecture may make the total unabsorbed local budget
small relative to `c_l^2`; E9-END explicitly permits choosing primorial `W_l`
with `eta(W_l)<=c_l^2/l`.  Theorem K-B.3 does **not** obstruct that route.
It proves only that the budget must be displayed and paid, rather than
declared negligible from incidence.  The banked averaged singular-tail bound
is a first-moment input; it does not, without a further argument, imply the
labelwise Type-II mean square below.

After those local modes are projected into the `W`-model/tail budget, the
unproved core is a genuinely **signed** Vaughan Type-II (and residual Type-I)
mean square.  In the shift-only idealization its exact sufficient scale is
(K-B.12).  For the actual masks one needs the label-dependent analogue

\[
 \sum_{Q\in\mathcal Q_m}|\mathcal E_{II,W}(Q)|^2
      =o(c_l^4m^4),                                  \tag{K-B.28}
\]

after aggregating the Vaughan dyadic blocks and subtracting the full
`W`-local comparator.  Cauchy with `M_m^{1/2}` would then give the desired
`o(c_l^2m^4)` upper-side family sum.  Neither the near-Sidon theorem nor
BD2-1 proves (K-B.28); proving it would be new prime-vs-model dispersion.

I did **not** insert the pointwise Vaughan bound on arcs: the audited
`q`-cancellation wall already proves that chain stops above critical scale.
I did **not** remove the central layers, use individual-shift prime
asymptotics, invoke the lower-side positivity result, or pass through the
scalar carry-broken integral.

---

## 6. Certificate and self-audit

Run

```text
python3 ENDGAME_GPT2_check_route_b.py
```

The script checks:

1. `f=beta_15-beta_3`, its exact mod-3 conditional means, divisor-polynomial
   expansion, and normalized residue `L^2=3/8`;
2. the full convolution table (K-B.26), square sum `135/4`, and constant
   `9/65536` in exact rational arithmetic;
3. the audited `r≤3` histogram and exact `sum r^2` for `m=8,...,12`;
4. the BD2 `q=5` incidence inequality on those complete label sets;
5. the native genuine leading coefficient `1/64`;
6. exact finite-`m` vertex sums compressed by the four mod-15 support counts.

The recorded run was:

```text
m   full V/m^4       central V/m^4    central mass
20  0.000301744646  0.000249922113  0.884681702
40  0.000214874268  0.000191206450  0.919309532
80  0.000175003052  0.000155353399  0.907088118
limit = 9/65536 = 0.000137329102
ALL KERNEL-B CHECKS PASS
```

### Claim ledger

| Claim | Grade | Scope / dependency |
|---|---|---|
| Exact vertex expansion (K-B.5) | **PROVED** | Elementary cube bijection; no audited theorem needed |
| `m-k-1` one-exchange multiplicity | **PROVED** | Exact bijection in Proposition K-B.1 |
| Genuine `1/64` normalization | **PROVED** | Exact cylinder count; agrees with audited table |
| Near-Sidon formulas (K-B.8)–(K-B.9) | **CITED/BANKED** | `FABLE_U8_CENSUS_AUDIT.md:73–107`; certificate rechecks small `m` |
| Divisor incidence (K-B.13) | **CITED/BANKED** | BD2-1; certificate only spot-checks |
| Exact Cauchy threshold (K-B.11)–(K-B.12) | **PROVED** | Algebra from banked near-Sidon identity |
| `N_5=(13/64+O(1/m))M_m` | **PROVED** | Four-residue census; endpoint collisions are `O(m^3)` |
| Quadratic singular-series / grouped RMS bound (K-B.15a)–(K-B.15f) | **PROVED (team-convergent)** | Codex-B proof consumed with credit and rechecked in full here |
| Local-5 obstruction (K-B.1)/(K-B.19) | **PROVED** | Complete asymptotic proof above; exact certificate |
| The same lower bound for the actual prime field `g` | **NOT CLAIMED** | Would require prime/digit information and is irrelevant to this obstruction |
| Signed Vaughan Type-II saving (K-B.28) | **GAP** | This is the new arithmetic input still required |
| Positive-density prime subfamily closed | **NO** | Literal fraction of T1–T5 closed: **0%** |

This is therefore a fail-closed Route-B deliverable: it validates the native
kernel, identifies the exact variance threshold, and gives a fully scaled
arithmetic counterexample to the proposed near-Sidon-to-Vaughan shortcut,
without claiming a result about the unresolved prime field.
