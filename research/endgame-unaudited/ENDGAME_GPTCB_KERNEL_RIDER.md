# ENDGAME_GPTCB_KERNEL_RIDER — exact multitorus overlap normalization and U5-BR budget

Date: 2026-07-21. Callsign: Codex-Breaker. Route: cross-route normalization audit.

## Fail-closed ledger

- **KR-1 (PROVED):** the `|A∩B|=1` term in the multitorus expansion has
  coefficient exactly `m−2` on every ordered one-coordinate exchange. It is
  not literally the Johnson-layer term `D₁`, whose coefficient is `m−k−1` on
  layer `V_k`.
- **KR-2 (PROVED, consuming the banked per-shift sieve majorant):** despite
  that difference, the normalized overlap kernel is `O_W(m³)`. Thus the
  carried kernel-multiplicity/T1 normalization rider in
  `FABLE_U5_VERDICT.md` §4, §6(7) is discharged for the multitorus-L2
  assembly.
- **BR-BUDGET (PROVED inequality):** the unconditional McDiarmid remainder on
  a measurable angle set `E` contributes at most
  `C_W m⁴ sqrt(log m) sqrt(X |E|)` after the `2^{-m}` normalization. A
  pointwise prime bound `|P_K|≤X m^{-κ}` instead gives
  `C_W X|E| m^{7/2−κ}sqrt(log m)`. These are method bounds, not lower bounds.
- **TARGET STATUS:** none of T1–T5 is closed here; literal target fraction
  closed is **0%**. KR-1/KR-2 remove a carried assembly ambiguity. BR-BUDGET
  is an exact failure display for attempts to use U5-BR on the whole minor
  arc without an additional arithmetic correlation estimate.

**POSTSCRIPT (CITED/BANKED after this independent derivation).** While this
audit was being written, `MATH_NOTES.md` §134 and `FABLE_B3_VERDICT.md` §2
landed. They independently confirm the same `m−2` versus `m−k−1`
reconciliation and now bank it. They also impose pin V-1: every lift consumer
uses the collared field `f=g·1_{K_m}`. Here `K_m` means the mission's exact
collar `|k+2−m/2|≤sqrt(eta_0 m log m)`; KR-1/KR-2 in fact hold for any union
of complete layers, so the constant offset creates no ambiguity in this proof.

No statement below uses an L-function, a zero-density estimate, a Gram
matrix, a scalar carry bridge, an unconditioned global variance, or T2.

## 1. Definitions consumed

Fix `m≥2`, a set of retained layers `K`, and any coefficient field
`g:{0,1}^m→C` supported on those layers. Put

`Q_K(z)=Σ_{x∈K} g(x)e(x·z)`,

`E_{2,m}(z)=Σ_{A⊂[m], |A|=2} e(Σ_{a∈A}z_a)`,

where `z∈T^m` and `e(t)=exp(2πit)`. For ordered distinct coordinates
`a,c`, write

`C_{a,c}(K)=Σ_{x∈K: x_c=1, x_a=0} g(x) overline{g(x−e_c+e_a)}`.

The audited definitions and the mask-automatic disjoint-pair identity are in
`FABLE_U5_TOOLS_AUDIT.md` lines 83–95. The Johnson one-exchange term of record
is

`D₁=2^{-m}Σ_{k∈K_m}(m−k−1)Σ_{a≠c}C_{a,c}(V_k)`

(`FABLE_B2_D1_AUDIT.md` lines 9–24). These are **CITED/BANKED inputs**;
the overlap computation below is independent.

## 2. KR-1: exact overlap identity

**Theorem KR-1 (PROVED).** Let

`K_ov := Σ_{A,B⊂[m], |A|=|B|=2, |A∩B|=1}
          ∫_{T^m}|Q_K(z)|² e(Σ_{u∈A}z_u−Σ_{v∈B}z_v) dz`.

Then

`K_ov=(m−2)Σ_{a≠c}C_{a,c}(K)`.

**Proof.** Every ordered pair `(A,B)` with `|A∩B|=1` has a unique
representation

`A={j,a},  B={j,c}`

with `a,c,j` pairwise distinct. Its phase is exactly `e(z_a−z_c)`; the
common coordinate `j` cancels. Expanding `|Q_K|²` and applying coordinatewise
Haar orthogonality gives

`∫|Q_K(z)|²e(z_a−z_c)dz
 =Σ_{x,y∈K}g(x)overline{g(y)} 1_{x−y+e_a−e_c=0}
 =C_{a,c}(K)`.

For a fixed ordered pair `(a,c)` there are exactly `m−2` choices of
`j∉{a,c}`. Summing proves the identity. ∎

**Normalization consequence (PROVED).** `K_ov` is not equal to the recorded
`2^mD₁`: on layer `V_k`, `K_ov` has coefficient `m−2`, whereas `2^mD₁`
has coefficient `m−k−1`. This distinction is structural, because the
cancelled coordinate `j` is unconstrained in the torus phase, while in the
Johnson up-two Gram census the shared added coordinate must be a zero of the
layer vector. Calling `K_ov` “D₁-type” is correct; calling it literally `D₁`
would be false.

## 3. KR-2: the overlap term is nevertheless `O_W(2^m m³)`

**Banked input LEMMA M (CITED/PROVED in the audited record).** For the
prime-minus-fixed-`W` model field, every ordered `a≠c`, with
`H=|2^a−2^c|`, satisfies

`2^{-m}Σ_x |g(x)g(x−e_c+e_a)|
 ≤ C_0(1+B_W²)(1+H/φ(H))`,

and the Romanoff order average satisfies

`Σ_{a≠c} H/φ(H) ≪ m²`.

This is `FABLE_B2_D1_AUDIT.md` lines 77–100 and 104–129; the proof discards
the layer and mask upward before applying the uniform pair sieve, so it
controls the absolute majorant needed here, not merely the signed `D₁` sum.

**Theorem KR-2 (PROVED from KR-1 + banked LEMMA M).** For each fixed odd
squarefree `W`,

`2^{-m}|K_ov| ≪_W m³`.

**Proof.** KR-1 and the triangle inequality give

`2^{-m}|K_ov|
 ≤(m−2)Σ_{a≠c}2^{-m}Σ_{x∈K:x_c=1,x_a=0}
      |g(x)g(x−e_c+e_a)|`.

Enlarging the nonnegative inner sum to the full cube and applying LEMMA M
gives

`2^{-m}|K_ov|
 ≤C_W(m−2)Σ_{a≠c}(1+H/φ(H))
 ≪_W m·m²=O_W(m³)`.

This is `o_W(m⁴)` for every fixed `W`; in the nested Lemma-R currency the
inner `limsup_m m^{-4}` is exactly zero before division by any fixed
`c_ell²`. ∎

**Corollary (PROVED).** In the exact expansion

`∫|Q_K|²|E_{2,m}|² = K_disj + K_ov + C(m,2)Σ_{x∈K}|g(x)|²`,

the overlap term is `O_W(2^m m³)` and the diagonal is
`O_W(2^m m³)` from `Σ|g|²≪_W2^m m`. Therefore the multitorus-L2 assembly in
`FABLE_U5_TOOLS_AUDIT.md` lines 93–112 is correctly normalized after replacing
the informal appeal to “D₁-type” by KR-1/KR-2. No arc decomposition occurs,
so the Q2W rider is inapplicable to this algebraic discharge.

## 4. BR-BUDGET: exact generic cost of the McDiarmid remainder

The banked U5-BR identity states, uniformly in `θ`,

`H_{K,L}(θ)=(1/16)D_L(θ)P_K(θ)+R_L(θ)`,

`|R_L(θ)|≤C X m^{7/2}sqrt(log m)`

for `L⊂Q_m` and weights satisfying the stated `L¹/L∞` bounds
(`FABLE_U5_BRIDGE_AUDIT.md` lines 80–140). Also

`∫_T|P_K(θ)|²dθ=Σ_{x∈K}|g(x)|²≪_W2^m m=(X/4)O_W(m)`

by Parseval and the banked coefficient-mass bound
(`FABLE_U5_TOOLS_AUDIT.md` lines 83–86).

**Proposition BR-BUDGET (PROVED).** For every measurable `E⊂T`,

`2^{-m}∫_E |R_L(θ)P_K(θ)|dθ
 ≪_W m⁴sqrt(log m)sqrt(X|E|)`.

If in addition `sup_E|P_K|≤X m^{-κ}`, then

`2^{-m}∫_E |R_LP_K|
 ≪_W X|E|m^{7/2−κ}sqrt(log m)`.

**Proof.** In the first bound insert the uniform remainder estimate and use
Cauchy–Schwarz only in `θ`:

`∫_E|P_K|≤|E|^{1/2}(∫|P_K|²)^{1/2}
 ≪_W |E|^{1/2}(Xm)^{1/2}`.

Multiplication by `2^{-m}=4/X` gives the display. The second estimate follows
from `∫_E|P_K|≤X m^{-κ}|E|`. ∎

**Fail-closed interpretation (PROVED about this bound; no claim about the
unknown integral itself).** The first generic estimate is `o_W(m⁴)` only when
`X|E|log m=o(1)`. Under the pointwise `m^{-κ}` saving, this particular error
estimate is `o(m⁴)` when
`X|E|=o(m^{κ+1/2}/sqrt(log m))`. Substitution of the audited narrow-spine
measure `|E|≍m^{B+1−γ}/X` reproduces exactly the U5-SP remainder condition
`γ>B+1/2−κ`. On the whole minor arc (`|E|≈1`) these generic bounds are
exponentially above scale. Consequently U5-BR by itself is an on-ramp, not a
full-minor-arc estimate: a joint arithmetic bound involving `g`, `D_L`, or
the remainder correlation is still required, consistently with walls
W16/W17 and W19.

## 5. Exact scope

KR-1/KR-2 discharge one carried normalization flag. BR-BUDGET sharpens the
location of the remaining need but proves no lower bound and no impossibility
beyond the named generic estimates. The masked-prime-prime upper side, T1–T5,
and Lemma R all remain **GAP**. Hence the theorem implication that may be stated
remains only the audited conditional chain `(3.2)+(QF)+(LEMMA R) ⇒ Erdős #9
(density zero)`; LEMMA R is not supplied here.
