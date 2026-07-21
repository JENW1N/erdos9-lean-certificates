# ENDGAME_GPT8B_AUDIT_GPT8C

**Auditor:** GPT-8B. **Subject:** `ENDGAME_GPT8C_JOINT_MOMENTS.md` and
`ENDGAME_GPT8C_check_joint_moments.py`. **Date:** 2026-07-21.

## 0. Verdict

**PASS — NO MATERIAL FLAW FOUND.** The claimed unconditional upper-slice
improvement

\[
 |H_Q|>{37\over200}m^2
\]

is proved for the exact collared growing-base carry-free T3 object.  The
tensor fourth-moment recursion, every `N=2^m` normalization, the Cauchy
exponents, the Bessel tail threshold, and the strict rational certificate
all check.  The result survives the prescribed `c_ell^{-2}` division because
the high-slice mass is in fact `o_W(1)` at each fixed outer index.

The supplied script runs to completion and reports `ALL PASS`.  I also
recomputed the decisive rational and transcendental margins independently.

**Scope.** This closes a positive-length slice in the normalized T3 amplitude
`|H_Q|/m^2`; it does not close all of T3, does not prove Lemma R, and does not
claim positive angular or label density.

## 1. Exact object and collar

Fix `ell`, hence fixed `W=W_ell` and `c=c_ell>0`, and set

\[
 N=2^m,\quad Q=m^2+1,\quad
 f=(\nu-\beta_W)1_{K_m}.
\]

The audited transform is

\[
 \widetilde P(\theta,t)
 =\sum_{x\in\{0,1\}^m}f(x)
 e(J_2(x)\theta+J_Q(x)t),
\]

and the pair generator is

\[
 H_Q(\theta,t)=\sum_{0\le a<b<m}
 e((2^a+2^b)\theta+(Q^a+Q^b)t).
\]

This is exactly the growing-base object in `FABLE_U10_GROWBASE_AUDIT.md`
A1--A5/A7.  The field includes the binding V-1 collar.  The two-exchange
operation preserves Hamming weight, so the collar is endpoint-consistent;
no two-prime DMR layer swap is being imported.

The normalizations are

\[
 \iint|\widetilde P|^2=\sum_x|f(x)|^2\ll_WNm,
 \qquad
 \mathcal I(E)=N^{-1}\iint_E|\widetilde P|^2|H_Q|^2.
\tag{1.1}
\]

Both agree term-for-term with the audited A4/A7 conventions.

## 2. Carry-free fourth moment

For `u in {0,1,2}^m`, define

\[
 C_f(u)=\sum_{x+y=u}f(x)f(y).
\]

Expanding the fourth moment, `t`-orthogonality imposes

\[
 \sum_a(x_{1,a}+x_{2,a}-x_{3,a}-x_{4,a})Q^a=0.
\]

Each coefficient has absolute value at most `2`.  If `k` is the largest
nonzero coordinate, then for `Q>=3`,

\[
 \left|\sum_{a<k}c_aQ^a\right|
 \le2{Q^k-1\over Q-1}<Q^k\le |c_k|Q^k,
\]

a contradiction.  Thus the equality is coordinatewise, and the binary
phase cancels automatically.  Hence

\[
 M_2:=\iint|\widetilde P_f|^4
 =\sum_{u\in\{0,1,2\}^m}|C_f(u)|^2.
\tag{2.1}
\]

This proves that the manuscript is working on the exact carry-free object,
not the refuted scalar surrogate.

## 3. Sharp tensor recursion

Let

\[
 E_m(f)=\int_{\mathbb T^m}\left|\sum_xf(x)e(x\cdot z)\right|^4dz.
\]

Split the last bit and write the polynomial as `A+e(z_m)B`.  Exact integration
in `z_m` gives

\[
 E_m(f)=E_{m-1}(f_0)+E_{m-1}(f_1)
        +4\int|A|^2|B|^2.
\tag{3.1}
\]

Put `S_i=sum |f_i|^2`.  Assuming the `(m-1)`-dimensional inequality and using
Cauchy--Schwarz on the mixed integral gives

\[
 E_m(f)\le\left({3\over2}\right)^{m-1}
 (S_0^2+4S_0S_1+S_1^2).
\]

The final scalar inequality is exact:

\[
 {3\over2}(S_0+S_1)^2-(S_0^2+4S_0S_1+S_1^2)
 ={1\over2}(S_0-S_1)^2\ge0.
\]

Therefore

\[
 M_2\le\left({3\over2}\right)^m
       \left(\sum_x|f(x)|^2\right)^2.
\tag{3.2}
\]

For `f identically 1`, both induction inequalities are equalities and
`E_m(1)=6^m`; since `sum|f|^2=2^m`, the right side of (3.2) is also `6^m`.
Thus the constant `(3/2)^m` is genuinely sharp.

Combining (3.2) with (1.1) gives the correctly normalized estimate

\[
 M_2\ll_W\left({3\over2}\right)^m(Nm)^2
       =6^m m^2.
\tag{3.3}
\]

The manuscript's finite checker verifies (3.2), after clearing
denominators, for random integer fields through `m=7`, and verifies
`E_m(1)=6^m` exactly.

## 4. Cauchy normalization and the exact rate threshold

Let

\[
 E_\alpha=\{|H_Q|>\alpha m^2\},\qquad
 \mu_\alpha=|E_\alpha|.
\]

Using `||H_Q||_infinity<C(m,2)<m^2/2`, Cauchy--Schwarz gives

\[
 \begin{aligned}
 \mathcal I(E_\alpha)
 &\le N^{-1}M_2^{1/2}
      \left(\iint_{E_\alpha}|H_Q|^4\right)^{1/2}\\
 &\le {1\over4}N^{-1}M_2^{1/2}m^4\mu_\alpha^{1/2}.
 \end{aligned}
\tag{4.1}
\]

Now (3.3) yields

\[
 N^{-1}M_2^{1/2}
 \ll_W 2^{-m}6^{m/2}m
 =\left({3\over2}\right)^{m/2}m.
\tag{4.2}
\]

The audited Bessel tail is

\[
 \mu_\alpha\le
 \exp(-(I(\sqrt{2\alpha})+o(1))m).
\tag{4.3}
\]

Substitution into (4.1) gives exactly

\[
 \mathcal I(E_\alpha)
 \ll_Wm^5\exp\left(
 {\log(3/2)-I(\sqrt{2\alpha})+o(1)\over2}m\right).
\tag{4.4}
\]

Hence the threshold is neither `log 2` nor half of `log(3/2)` inside the
rate function; it is precisely

\[
 I(\sqrt{2\alpha})>\log(3/2).
\tag{4.5}
\]

All exponential and `N` factors in the manuscript are therefore correct.

## 5. Independent check of the `37/200` certificate

Take

\[
 \alpha={37\over200},\qquad
 \rho=\sqrt{2\alpha}=\sqrt{37/100},\qquad s={3\over2}.
\]

### 5.1 Bessel upper bound

With `t_k=(9/16)^k/(k!)^2`, the sum through `k=3` is
`26977/16384`, the `k=4` term is `729/4194304`, and all later ratios
are at most `9/400`.  Thus

\[
 I_0(3/2)
 <{26977\over16384}+{729\over4194304}{400\over391}
 ={168786337\over102498304}
 <{33\over20}.
\tag{5.1}
\]

### 5.2 Exponential lower bound

Exact squares give

\[
 {37\over100}-\left({76\over125}\right)^2
 ={21\over62500}>0,
\]

so `(3/2)rho>114/125`.  Positivity of the exponential series gives

\[
 e^{(3/2)\rho}>e^{114/125}
 >\sum_{j=0}^4{(114/125)^j\over j!}
 ={606230959\over244140625}>{99\over40}.
\tag{5.2}
\]

Since

\[
 {99\over40}={3\over2}{33\over20},
\]

(5.1)--(5.2) prove strictly that

\[
 e^{(3/2)\rho}>{3\over2}I_0(3/2),
\]

or

\[
 {3\over2}\rho-\log I_0(3/2)>\log(3/2).
\]

This single admissible `s` proves (4.5).  For an independent rational-margin
check, the lower exponential bound minus `(3/2)` times the Bessel upper bound
is

\[
 {652484839665197\over50048000000000000}>0.
\]

Numerically, but not needed for the proof, the actual rate margin at this
test point is approximately `0.00816190372095`.

The manuscript's script reproduces every fraction above and independently
finds the unused numerical root

\[
 \alpha_4=0.1816688956344038\ldots<0.185.
\]

Running the checker locally produced:

```text
Bessel root: s=1.527156761243, rho=0.60277507518875, alpha=0.1816688956344
ENDGAME_GPT8C checks: ALL PASS
```

## 6. T3 and floor assembly

The strict margin in section 5 turns (4.4) into

\[
 \mathcal I\left(\left\{|H_Q|>{37\over200}m^2\right\}\right)
 \ll_W m^5e^{-\delta m}=o_W(1)
\]

for some fixed `delta>0`.  This is stronger than the required `o_W(m^4)`.
At fixed `ell`, `c_ell>0` is a constant, so

\[
 {1\over c_\ell^2m^4}\mathcal I(E_{37/200})\longrightarrow0.
\]

The inner `m`-limit is zero before `ell` tends to infinity; a shrinking floor
cannot revive the term.  Combining this high closure with the already audited
low closure and exact A7 carry-free identity reduces T3 to

\[
 {m^{3/2}\over\log m}<|H_Q|\le{37\over200}m^2.
\]

No Q2W rider arises because this is a two-torus carry-free amplitude
decomposition, not a fixed-arc calculation.

## 7. Hölder ledger spot-check

For completeness, the manuscript's general Hölder calculation is also
correct.  With

\[
 A_p=N^{-p}\iint|\widetilde P|^{2p},\qquad
 \gamma=1-{1\over p}-{1\over q},
\]

three-factor Hölder gives

\[
 \mathcal I(B)\le A_p^{1/p}\|H_Q\|_{2q}^2|B|^\gamma.
\]

At `p=2,q=3`, `gamma=1/6`; the tail
`|B|<=exp(-(2+o(1))sqrt(m)/log m)` contributes
`exp(-(1/3+o(1))sqrt(m)/log m)`.  Thus any polynomial
`A_2<<_Wm^C` would close the full intermediate band.  The actual elementary
bound `A_2<<_W(3/2)^m m^2` does not, which is consistent with the separate
constant-amplitude calculation above.

## 8. Minor presentation flags

No mathematical repair is needed.  Two typographical defects should be fixed
in a later presentation pass:

1. the `(CF_p)` display contains an ambiguous comma in
   `C_{p,W},2^{pm}A_p(m)`;
2. equation (2.12) contains a form-feed-corrupted `\frac12`.

Neither defect affects any derivation or conclusion.  The checker is a
verification aid, not a substitute for the complete arguments above.

## 9. Final grade

| Claim | Grade |
|---|---|
| Carry-free fourth-moment identity | **PROVED** |
| Sharp `(3/2)^m` tensor inequality | **PROVED** |
| `M_2<<_W6^m m^2` normalization | **PROVED** |
| Cauchy threshold `I(sqrt(2alpha))>log(3/2)` | **PROVED** |
| Rational `alpha=37/200` certificate | **PROVED, exact** |
| Application to collared growing-base T3 | **PROVED** |
| Survival of `c_ell^{-2}` | **PROVED** |
| Numerical root `0.1816688956...` | **VERIFIED-NUMERIC, unused** |
| Complete T3 / Lemma R | **GAP** |

**Breaker verdict: ACCEPT the `37/200` positive-length T3 amplitude-slice
improvement.**
