# ENDGAME GPTCB — near-optimal exact fourth-moment T3 cutoff

Date: 2026-07-21. Callsign: Codex-Breaker. Route: C / audited sharpening.

## 0. Fail-closed result

**THEOREM C4-ULTRA (PROVED).** Let `Q_m=m^2+1`, let
`f_{m,W}=g_{m,W}1_{K_m}` use the exact mission collar (V-1), and let
`P_{m,W}` and `H_{Q_m}` be the audited growing-base transforms. For every
fixed odd squarefree `W`,

`2^{-m}∫∫_{|H_{Q_m}|>(18166889563441/10^14)m²}
 |P_{m,W}|²|H_{Q_m}|² = o_W(1)`.

In particular, this is `o_W(m⁴)` in the exact T3 currency.

Consequently the surviving T3 intermediate band may be shortened to

`m^{3/2}/log m < |H_{Q_m}| ≤ (18166889563441/10^14)m²`.

This strictly strengthens the proved `19/100` cutoff in
`ENDGAME_GPT2_ROUTE_C_FOURTH_MOMENT_SLICE.md`. It is only a
positive-width normalized-amplitude partial: no complete T1–T5 form, no
positive-density literal label family, and no Lemma R is proved. Literal
label-bulk fraction closed remains **0%**.

No L-function, zero-density estimate, Gram matrix, unmasked scalar bridge,
unconditioned variance, or two-prime layer swap is used.

## 1. Audited fourth-moment input

**CITED/INDEPENDENTLY CHECKED.** The carry-free base `Q_m>2` gives, for every
field `f` on the cube,

`∫∫|P_{f,Q_m}|⁴ ≤ 6^m ||f||_∞⁴`.                         (1)

Indeed base-`Q_m` uniqueness forces
`x_1+x_2=x_3+x_4` coordinatewise; the common bit sum `0,1,2` gives
`1+4+1=6` ordered patterns per coordinate. For the collared prime-minus-model
field, `||f_{m,W}||_∞≪_Wm`.

The audited Bessel large-deviation estimate gives, for fixed
`alpha∈(0,1/2)`,

`meas{|H_{Q_m}|>alpha m²}
 ≤ exp(-(I(sqrt(2alpha))+o(1))m)`,                         (2)

where

`I(rho)=sup_{s>0}(rho s-log I_0(s))`,
`I_0(s)=Σ_{k≥0}(s²/4)^k/(k!)²`.

Equations (1)–(2), `|H_{Q_m}|<m²/2`, and Cauchy–Schwarz imply

`2^{-m}∫∫_{|H|>alpha m²}|P|²|H|²
 ≪_W m⁶ exp(-(m/2)(I(sqrt(2alpha))-log(3/2)+o(1))).`       (3)

This is Lemmas C4-A/B of
`ENDGAME_GPT2_ROUTE_C_FOURTH_MOMENT_SLICE.md`, rechecked directly. Thus it
suffices to prove

`I(sqrt(2alpha))>log(3/2)`.                                (4)

The V-1 collar is retained throughout; (1) is an upper bound for every field,
so collaring cannot invalidate it.

## 2. Exact rational rate certificate

Put the following exact rational numbers:

`alpha_0=18166889563441/10^14`,

`rho_0=60277507518876/10^14`,

`s_0=152715676124304/10^14`.

**LEMMA C4-RAT (PROVED).** `rho_0²<2alpha_0` and
`I(rho_0)>log(3/2)`.

**Proof.** Direct integer arithmetic gives

`2alpha_0-rho_0²
 =2955406481039/625000000000000000000000000>0`.             (5)

For the Bessel function write `x=s_0²/4` and
`t_k=x^k/(k!)²`. Since `t_{k+1}/t_k=x/(k+1)²`, after summing through `k=8`
the tail beginning at `t_9` is at most a geometric series of ratio `x/10²`.
Exact rational comparison gives

`I_0(s_0) ≤ Σ_{k=0}^8 t_k + t_9/(1-x/10²)
           < 1673750511250158/10^15`.                       (6)

Every term of the exponential series is positive. Exact rational comparison
through degree fifteen gives

`exp(s_0 rho_0) > Σ_{k=0}^15 (s_0 rho_0)^k/k!
                 > 2510625766875247/10^15`.                 (7)

Finally

`2510625766875247/10^15
 -(3/2)(1673750511250158/10^15)=1/10^14>0`.                 (8)

Equations (6)–(8) imply
`exp(s_0rho_0)>(3/2)I_0(s_0)`, hence

`I(rho_0)≥s_0rho_0-log I_0(s_0)>log(3/2)`.

This proves the lemma. The finite comparisons (5)–(8) are checked using exact
fractions in `ENDGAME_GPTCB_check_c4_cutoff.py`; the displayed positive-series
and geometric-tail arguments are the proof. ∎

## 3. Assembly

By (5), for every integer `m≥211476832039793` (and hence asymptotically),

`sqrt(2alpha_0-1/m)>rho_0`.

The pointwise inequality `2|H_Q|≤|F_Q|²+m` therefore places
`{|H_Q|>alpha_0m²}` inside the fixed-rate event `|F_Q|>rho_0m`. The
fixed-`rho_0` Bessel tail, Lemma C4-RAT, and the C4-B Cauchy–Schwarz
calculation giving (3) yield exponential decay, hence the theorem. For each fixed `ell`, the
subsequent division by fixed `c_ell²m⁴` preserves the zero inner
`m→∞` limit. The audited low-amplitude closure and exact V-1 carry-free
assembly then leave precisely the displayed shortened T3 band.

## 4. Exact endpoint

**PROVED PARTIAL:** all fixed normalized amplitudes above
`0.18166889563441m²` are removed from T3. This improves `0.19` by width
`0.00833110436559` and lies only about `6.2×10^{-15}` above the numerical
fourth-moment boundary `0.1816688956344038...` (the numerical boundary is
context only and is not consumed by the proof).

**GAP:** the band
`m^{3/2}/log m<|H_{Q_m}|≤0.18166889563441m²` still requires joint arithmetic
cancellation in `g=nu-beta_W`. The exact `6^m` model energy prevents this soft
fourth-moment argument from reaching the lower edge. Lemma R remains open.
