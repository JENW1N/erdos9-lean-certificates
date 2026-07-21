# ENDGAME GPT-10C — adversarial audit of the strongest banked partials

Date: 2026-07-21. Callsign: GPT-10C. Route: BREAKER / E9-END frontier.

## 0. Verdict

I audited the current source files rather than the older inbox summaries. The
source snapshots were:

- `ENDGAME_GPTCB_C4_SHARPENING.md`, SHA-256
  `666ba9ea81dbfe87fdf95f7295b24ab051127dd6ebba967bfd8fc25e898b0b32`;
- `ENDGAME_GPT6_MCDIARMID.md`, SHA-256
  `c38abe410cdde44f2f09433925ff6ab4fecbb633826562e7f35955612c350862`;
- `ENDGAME_CODEX_B_ROUTEB.md`, SHA-256
  `321c729d225f01ef0dc26d20722e9e9b9ba4dc7827c80666bd50f63ba6417bde`;
- `ENDGAME_GPTCB_KERNEL_RIDER.md`, SHA-256
  `63999e8841d48f94f04fd69f6ac20c5af0ed2eee8ff44ebfceb10968fc4ea3e1`.

The decisive grades are:

| Item | Verdict | Exact scope |
|---|---|---|
| `727/4000` cutoff | **PASS, superseded** | Correct rational C4 slice; weaker than the current endpoint |
| `18167/100000` cutoff | **PASS, superseded in strength** | Independently audited exact slice |
| `18166889563441/10^14` cutoff | **PASS independently here** | Current near-optimal exact C4 slice |
| GPT-6 middle-pocket theorem | **PASS** | All proportional depths, polynomially many selected centers, polynomially sub-natural radii only |
| Native vertex-square identity | **PASS** | Multiplicities `C(m-k,2)`, `m-k-1`, `1` |
| Multitorus/lift overlap identity | **PASS** | Multiplicity `m-2`, distinct from native `m-k-1` |

No normalization, collar, quantifier, citation-scope, or asymptotic defect was
found in these theorem statements. None closes a positive Haar/label bulk or
E9-END S1/S2/S3. Literal E9-END bulk closed by the audited items is **0%**.
Lemma R remains **GAP**.

The independent checker `ENDGAME_GPT10C_check_breaker_audit.py` uses no source
checker imports and reports `ALL EXACT CHECKS PASS`.

## 1. Current C4 endpoint — PASS

### 1.1 Analytic normalization

Put `N=2^m`, `Q_m=m^2+1`, and retain the binding V-1 field

`f=(nu-beta_W)1_{K_m}`.

Base-`Q_m` uniqueness at digit height two gives, for every field `f`,

`int int |P_f|^4 <= 6^m ||f||_infty^4`.                         (1.1)

This is coefficient-blind and therefore survives collaring. For fixed `W`,
`||f||_infty <<_W m`, so the right side is `<<_W 6^m m^4`.
The audited Bessel estimate is uniform in the first phase and gives

`meas{|H_Q|>alpha m^2} <= exp(-(I(sqrt(2alpha))+o(1))m)`,        (1.2)

where `I(rho)=sup_s(rho s-log I_0(s))`. Since
`|H_Q|<m^2/2`, Cauchy--Schwarz yields exactly

`N^{-1} int int_E |P_f|^2 |H_Q|^2`
` <<_W m^6 exp[-m{I(sqrt(2alpha))-log(3/2)+o(1)}/2]`.           (1.3)

The exponential base is correct:

`N^{-1}(6^m)^{1/2}=exp((log(3/2))m/2)`.

Thus `I(sqrt(2alpha))>log(3/2)` gives `o_W(1)`, which is stronger
than the required `o_W(m^4)`. For every fixed `ell`, later division by
`c_ell^2m^4` is harmless because the `m`-limit is inner. No scalar
masked/unmasked bridge or `alpha_X(h)` transfer occurs in this carry-free
packaging, so the archimedean bridge pin is inapplicable rather than omitted.

### 1.2 Exact ultrasharp certificate

For

`alpha=18166889563441/10^14`,
`rho=60277507518876/10^14`,
`s=152715676124304/10^14`,

direct rational arithmetic gives

`2alpha-rho^2`
`=2955406481039/625000000000000000000000000>0`.                 (1.4)

The fixed-rate event inclusion is valid precisely from
`m=211476832039793` onward; this enormous finite threshold is harmless in the
asymptotic claim and is explicitly disclosed in the source. The Bessel series
through `k=8`, with the tail beginning at `t_9`, is dominated by the geometric
ratio `s^2/(4*10^2)`. The exponential series through degree fifteen is a
positive lower bound. Independently recomputing both gives

`I_0(s)<1673750511250158/10^15`,

`exp(s rho)>2510625766875247/10^15`,

and the latter exceeds `(3/2)` times the former upper bound by exactly
`10^{-14}`. Hence `I(rho)>log(3/2)` with a fully rational strict margin.

**Verdict C4-ULTRA: PASS.** The older `727/4000` and `18167/100000`
certificates also pass, but are historical fallbacks. The surviving band is

`m^(3/2)/log m < |H_Q| <= (18166889563441/10^14)m^2`.           (1.5)

This is a positive-width normalized-amplitude slice and **0% literal
Haar/label bulk**. It is not full Lemma HC and not E9-END S3.

## 2. GPT-6 middle pockets — PASS with scope pinned

### 2.1 The cited arithmetic input is used within its verified scope

Martin--Mauduit--Rivat, JIMJ 18 (2019), Theorem 1 is consumed only in its
sighted one-prime form, uniform in the prescribed digit value and additive
phase. Summing its error over the
`O(sqrt(m log m))` retained digit-sum values gives, before restoring the
logarithmic prime weight,

`O(X m^{-3/2+delta})`.

Abel summation costs `O(m)`, so the direct collared one-prime transform obeys

`|P_K(theta)| << m sup_{y<=X}|sum_{p<=y}e(p theta)|`
`                    + X m^{-1/2+delta}`.                       (2.1)

This uses MMR for one prime only. The later square `|P_K|^2` comes from the
independent unconditional McDiarmid bridge; no MMR prime-pair theorem is
asserted.

At `theta=a/2^r+beta`, with `a` odd,
`epsilon m<=r<=(1-epsilon)m`, and
`|beta|<=X^{-1}m^{-gamma}`, Vaughan's estimate is applied at the exact
rational `a/2^r` with the citation of record, *The Hardy--Littlewood Method*,
2nd ed., Theorem 3.1. Abel transport costs
`1+O(X|beta|)=O(1)`. This correctly avoids the false upper-half use of a
`q^{-2}` arc hypothesis. It gives

`|P_K(theta)| << X m^{-1/2+delta}`.                              (2.2)

The collar is never removed, and no two-prime DMR/MMR swap occurs.

### 2.2 Arc count and both bridge terms

There are `O(m)` depths and at most `C_0m^B` chosen odd numerators at each
depth, hence

`|S_m| << X^{-1}m^{B+1-gamma}`.                                 (2.3)

Writing `Delta=gamma-B>0` and choosing `delta=Delta/8`, the McDiarmid main
factor has the exact normalized cost

`N^{-1} m^4 (X^2m^{-1+2delta})`
`        (X^{-1}m^{B+1-gamma})`
` << m^{4-3Delta/4}`,                                           (2.4)

because `X/N=4`. Its residual has cost, before the logarithm,

`m^{4-7Delta/8}sqrt(log m)`;

using `sqrt(log m)<=m^{Delta/8}` for large `m` gives the same
`m^{4-3Delta/4}` bound. Therefore the manuscript's weaker stable headline
`O(m^{4-Delta/2})` is valid.

Reduced dyadic centers at proportional depth are separated from every fixed
denominator `q|2W` by `>>_W2^{-r}`, exponentially larger than the fixed-`W`
major radii and (2.3)'s arc radius. Q2W is therefore handled correctly.

**Verdict GPT6-1: PASS.** The quantifier is uniform over arbitrary choices of
at most `C_0m^B` centers per depth, but requires the strict inequality
`gamma>B`. It has positive density only in the depth index `r/m`; numerator
density and angular density are both zero. It does not prove the E9-END
natural-radius relative spine saving.

## 3. Vertex-square identities — PASS

### 3.1 Native upper-vertex square

For

`V_2(w)=N^{-1} sum_{u:|u|-2 in K}`
`       |sum_{B subset supp(u), |B|=2} w(u-1_B)|^2`,             (3.1)

expand over the ordered deletion pairs `(P,Q)`. The overlap classes give:

- `P=Q`: after putting `x=u-1_P`, the added pair is any two zeros of `x`,
  giving `C(m-|x|,2)`;
- `|P intersect Q|=1`: the common deleted coordinate must be a zero of `x`
  distinct from the new zero, giving `m-|x|-1`;
- `P intersect Q=empty`: the masked ordered two-exchange label is determined
  uniquely, giving multiplicity `1`.

Thus, exactly and layer by layer,

`V_2(w)=D_0^up(w)+D_1^up(w)+D_2(w)`.                            (3.2)

The exchanged endpoints have the same Hamming weight, so the V-1 collar is
preserved automatically. For `w=g`, the banked D1-C estimate and coefficient
mass bound give

`V_2(g)=D_2(g)+O_W(m^3 polylog m)`.                              (3.3)

The independent checker verifies (3.2) on an exact complex-valued field and
a nontrivial union of layers; in particular it tests the conjugation and
orientation conventions, not just label counts.

### 3.2 Why `m-2` is not a contradiction

In the multitorus/lift expansion, two frequency two-sets with one common
coordinate have the unique form `{j,a},{j,c}`. The `j` phase cancels and is
occupancy-free, so it has exactly `m-2` choices. Hence that overlap is

`(m-2) sum_{a != c} C_{a,c}`,                                   (3.4)

not the native layer-dependent D1 term. The independent checker verifies
(3.4) by exact Haar-orthogonality enumeration on a complex field. The banked
absolute one-shift majorant is applied before either `O(m)` weight, so both
overlap kernels are `O_W(m^3)` after `N^{-1}` normalization. There is no
extra factor of `m`.

**Verdict VERTEX: PASS.** These are exact equivalent-packaging identities,
not a vertex-dispersion estimate. They isolate the arithmetic `D_2` gap but
close no positive-density vertex subfamily.

## 4. Final fail-closed ledger

- **PROVED/PASS:** the V-1-collared C4 mass above
  `(18166889563441/10^14)m^2` is `o_W(1)`.
- **PROVED/PASS:** GPT-6 closes polynomially narrowed pockets around
  polynomially many selected dyadic centers at every proportional depth.
- **PROVED/PASS:** the native and multitorus vertex multiplicities are
  respectively `C(m-k,2),m-k-1,1` and `m-2`.
- **GAP:** the residual C4 band, natural-radius full numerator spine, eleven
  twist sectors, high-F core, and signed arithmetic vertex dispersion.
- **Literal E9-END Haar/label bulk closed by these audits:** `0%`.
- **Lemma R / Erdős #9:** `GAP`.
