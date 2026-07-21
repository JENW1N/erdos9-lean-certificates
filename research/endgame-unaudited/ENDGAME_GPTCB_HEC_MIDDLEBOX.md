# ENDGAME GPTCB — fixed-middle-box finite-hash HEC reduction

Date: 2026-07-21. Callsign: Codex-Breaker. Route: finite-hash / middle-box
equivalent packaging.

## 0. Fail-closed result

**PROVED (fixed-box hash identity).** Fix `0<epsilon<1/2` and put

`I={ceil(epsilon m),...,floor((1-epsilon)m)}`, `L=|I|`.

For the mandatory collared field `f=g·1_{K_m}`, there is a deterministic
ternary hash supported only on `I`, of size `q_m in [m^2,3m^2)`, whose
full-circle hybrid energy equals the native disjoint exchange form restricted
to endpoints in `I`, up to `O_W(m^3(log m)^{O(1)})`.

**PROVED (positive-density census).** The restricted ordered labels occupy

`C(L,2)C(L-2,2)/(C(m,2)C(m-2,2))
 =(1-2epsilon)^4+O_epsilon(1/m)`

of all labels.

**PROVED (exceptional-concentration localization).** Outside a joint
large-value set for the hash-twisted prime polynomial and its one-coordinate
hash polynomial, the hybrid energy is `o_W(m^4)`.

**LEMMA-CONDITIONAL (HEC_epsilon).** Vanishing of the resulting nonzero-hash
exceptional mass is equivalent to normalized vanishing of the restricted
exchange form. This is an exact positive-density packaging of the missing
arithmetic statement, not a proof of it.

**GAP.** Full-circle orthogonality is load-bearing. No proper-arc analogue of
the hash identity follows formally, and the audited sparse-Walsh theorem does
not control all nonzero ternary hash characters. Literal E9-END label bulk
closed here is **0%**; Lemma R remains open.

The banked sources consumed are `FABLE_U7_HASH_TAIL_AUDIT.md` §§1.1–1.8,
`FABLE_U7_VERDICT.md` Ruling 2, `FABLE_U8_MIDDLEBOX_AUDIT.md` §§B0–B8, and
the V-1 collar ruling in `FABLE_B3_VERDICT.md`. The restriction argument below
is new relative to those global-hash statements. The finite exhaustive
certificate `ENDGAME_GPTCB_check_hec_middlebox.py` verifies the restricted
census, the fact that every nonzero alias touches the box, and exact ternary
suppression for all aliases at `m=6`, `I={2,3,4,5}`.

## 1. Restricted exchange form and label density

For ordered disjoint `A,B in C(I,2)`, define

`D_{2,I}(f)=2^{-m} sum_{A cap B=empty}
 sum_{x_a=1 (a in A), x_b=0 (b in B)}
 f(x) overline{f(x-1_A+1_B)}`.                              (1)

Also let `D_{1,I}^{form}(f)` be the same one-coordinate exchange sum over
ordered distinct endpoints in `I`, without the native Johnson-layer weight.

**PROVED.** Since `L=(1-2epsilon)m+O(1)`, direct expansion of the four falling
factors gives

`C(L,2)C(L-2,2)/(C(m,2)C(m-2,2))
 =(1-2epsilon)^4+O_epsilon(m^{-1})`.                         (2)

This agrees with the independently banked middle-box census, but (2) is a
pure count and does not assert that any of these labels have yet been closed.

## 2. A hash supported only on the middle box

Set

`r_m=ceil(2 log_3 m)`, `q_m=3^{r_m} in [m^2,3m^2)`,
`V_m=F_3^{r_m}`, and `omega=e(1/3)`.

Choose labels `rho_a in V_m` for `a in I` and set `rho_a=0` outside `I`.
For `t in V_m`, define

`P_{rho,f}(theta,t)=sum_x f(x)e(iota_d(x)theta)
 omega^{t dot sum_{a in I}x_a rho_a}`,                      (3)

`F_{rho,I}(theta,t)=sum_{a in I}e(-2^a theta)
 omega^{-t dot rho_a}`,                                     (4)

`G_{rho,I}(theta,t)=sum_{A in C(I,2)}e(-S_A theta)
 omega^{-t dot sum_{a in A}rho_a}`,                         (5)

and

`J_{rho,I}(f)=(2^{-m}/q_m)sum_t int_T
 |P_{rho,f}|^2|G_{rho,I}|^2 dtheta`.                         (6)

**THEOREM MBH (PROVED).** Some deterministic `rho*` satisfies

`|J_{rho*,I}(f)-D_{2,I}(f)-(L-2)D_{1,I}^{form}(f)
 -C(L,2)2^{-m}sum_x|f(x)|^2|
 <=q_m^{-1}C(L,2)^2 2^{-m}sum_x|f(x)|^2`.                   (7)

**Proof.** Expanding (6), circle orthogonality and hash-character
orthogonality impose

`sum_a c_a2^a=0`, `sum_a c_a rho_a=0 in V_m`,

where

`c=x-y-1_A+1_B in [-2,2]^m`.                                (8)

If a nonzero binary alias in (8) had `c_a=0` on every `a in I`, then outside
`I` one would have `c_a=x_a-y_a in {-1,0,1}`. At its largest nonzero index,
the leading power of two strictly exceeds the sum of all lower powers, a
contradiction. Thus every nonzero alias touches `I`.

For a touched coordinate `j`, `c_j` is nonzero and lies in
`{+/-1,+/-2}`, hence is invertible modulo `3`. Conditional on all other hash
labels, exactly one of the `q_m` choices of `rho_j` preserves that alias.
Therefore each fixed alias survives a uniformly random middle-box hash with
probability exactly `q_m^{-1}`. This is an expectation statement per alias;
it is not a leakage claim for every realized hash.

The sector `c=0` gives respectively the disjoint, one-overlap, and diagonal
multiplicities `1`, `L-2`, and `C(L,2)`. The absolute total alias mass is at
most

`int_T |P_{|f|}|^2|G_I|^2
 <=C(L,2)^2 sum_x|f(x)|^2`,                                  (9)

by nonnegative Fourier expansion, `sup|G_I|<=C(L,2)`, and Parseval.
Averaging the absolute surviving-alias mass and applying pigeonhole gives a
single `rho*` for which (7) holds. ∎

**COROLLARY (PROVED).** The banked coefficient bound
`2^{-m}sum|f|^2<<_W m`, the choice `q_m>=m^2`, and the banked absolute
one-exchange estimate give

`J_{rho*,I}(f)=D_{2,I}(f)+O_W(m^3(log m)^{O(1)})`.           (10)

The `m-2` coefficient in the unrestricted hash identity is thereby replaced
by `L-2`; neither is the native layer weight `m-k-1`. Only the absolute
one-exchange majorant is consumed, consistently with
`ENDGAME_GPTCB_KERNEL_RIDER.md`.

## 3. Exact exceptional localization

Let `R_m,S_m -> infinity` with `R_m,S_m=o(sqrt(m))`, and define

`H_{rho,t}={|F_{rho,I}|^2>LR_m}
 cap {|P_{rho,f}|>2^{m/2}m/S_m}`.                            (11)

Writing

`G_{rho,I}=(F_{rho,I}^2-H_{rho,I})/2`, `|H_{rho,I}|<=L`,     (12)

the banked per-slice localization proof, with `m` replaced by `L` in the
coordinate polynomial, gives

`(2^{-m}/q_m)sum_t int_{T setminus H_{rho,t}}
 |P_{rho,f}|^2|G_{rho,I}|^2
 <<_W mL^2(1+R_m)^2+(m^2/S_m^2)C(L,2)=o_W(m^4)`.            (13)

**PROVED.** The first term in (13) uses the pointwise bound from (12) on the
`F`-low set and Parseval for `P`. The second uses the `P` threshold and
`int|G|^2=C(L,2)`. The two Chebyshev bounds also give, for every slice,

`meas(H_{rho,t})<=min(4exp(-R_m/4), C_WS_m^2/m)`.            (14)

**PROVED (zero-character rider).** For every measurable `E`, the `t=0`
term has total hybrid weight

`(2^{-m}/q_m)int_E|P_{rho,f}(theta,0)|^2
 |G_{rho,I}(theta,0)|^2dtheta <<_W m^3`.                    (15)

This is a weight statement: the unweighted scalar integral need not be
subcritical.

## 4. Exact residual target

**LEMMA-CONDITIONAL (HEC_epsilon).** For each fixed `epsilon`, normalized
vanishing of `D_{2,I}(f)` is equivalent, via (10), (13), and (15), to

`lim_{ell->infinity}c_ell^{-2} limsup_{d->infinity}
 (2^{-m}/(q_mm^4)) sum_{t!=0} int_{H_{rho*,t}}
 |P_{rho*,f_{d,W_ell}}|^2|G_{rho*,I}|^2dtheta=0`.           (16)

The hash `rho*` may depend on `m`, `W_ell`, `epsilon`, and the collared field;
the equivalence asserts no uniform hash independent of those data.

**PROVED reduction on a specified arc set.** On `|F_{rho,I}|^2>LR_m`,

`((1-R_m^{-1})^2/4)|F_{rho,I}|^4
 <=|G_{rho,I}|^2
 <=((1+R_m^{-1})^2/4)|F_{rho,I}|^4`.                        (17)

After discarding the `P`-low portion at the cost in (13), (17) shows that the
hard mass on any already specified measurable arc set is equivalent, with no
power loss, to the same average with integrand `|P|^2|F|^4`. Thus the missing
arithmetic input is a joint digital-prime `P^2F^4` estimate over nonzero hash
characters.

## 5. Why this does not close a minor-arc slice

**PROVED obstruction to a formal transfer.** On a proper arc `E`, the factor

`int_E e((sum_a c_a2^a)theta)dtheta`

does not force the binary relation in (8). Tuples with no middle-box hash
coefficient can therefore survive without the `q_m^{-1}` suppression. Hence
(7) has no automatic arcwise analogue.

**PROVED scope mismatch.** A ternary character need not be a sparse Walsh
character. If `s` coordinates have nonzero phases, its squared Walsh mass in
degrees at most four is

`4^{-s}sum_{k=0}^4 C(s,k)3^k`,                              (18)

which is exponentially small when `s` is proportional to `m`. The U8 theorem
has polynomial Fourier cost only for degree at most four and is unlayered;
it therefore supplies no aggregate bound for (16). This does not exclude a
separate argument for unusually sparse hash slices.

**GAP.** A genuine minor-arc conclusion requires both an arc interface and a
layer-preserving joint digital-prime correlation estimate. Pointwise Vaughan
combined only with the exceptional-set measure remains exponentially above
the `m^4` scale. HEC_epsilon, the intermediate C4 band, E9-END, and Lemma R
all remain open.
