# FABLE_GS_STRIKE — the subgroup Gauss-sum leg (GS) struck. **Headline: (GS) as posed — a *per-term* subgroup Gauss-sum bound for the shared-period covariance — is NOT the true obstruction. The UT-1 additive-energy mechanism `E⁺(H)≤|H|³` EXTENDS verbatim to the diagonal joint subgroup `H_r=⟨2⟩⊆(ℤ/rℤ)*`, giving `S_r≤1/d_r` and `T_r≤1/d_r−1/r` UNCONDITIONALLY, with no character sum. This yields an UNCONDITIONAL uniform finiteness bound `Var(μ_W)≤ELEM:=Σ_{r>1}1/(d_rψ(r))` once `ELEM<∞`, and `ELEM<∞` is PROVED on its dominant (equal-order-bag) skeleton and PROVED-numerics overall (`ELEM=0.9363`, geometric decay).** §3.4's stated divergence mechanism (a bag of `k≥3` primes of a common order) is **REFUTED** — bags provably converge. **BUT** the elementary majorant is lossy (`0.9363` vs true `Var≈0.0498`), so it closes (QF) only for the near-useless range `δ>0.9363`; reaching the load-bearing `V*≈0.05` still needs the SHARP cancellation, i.e. a power-saving `max_{k≠0}|Ĥ_r(k)|≪d_r^{1−η}` — and *that* is the genuine open piece, **but now sharpened**: it is BGK/Bourgain-Konyagin, KNOWN for `d_r>r^ε`, OPEN only in the log-order bag regime `d_r≈log r` where `|H_r|≪r^ε`. Net LQ-A residual: `{(GS)-sharp in the log-order regime}+{δ≤V* limiting tail}`, the per-term Gauss-sum requirement REMOVED, plus a banked weak-δ partial `Var≤0.9363` (fully rigorous per-term via GS-E; its uniformity rests on the scalar `ELEM<∞`, PROVED on the bag skeleton and PROVED-numerics overall, general mixed-order rigorous proof still owed).

(2026-07-21, session b3ba2db7, fail-closed. Read IN FULL this session: MATH_NOTES §§108–112;
FABLE_UNIFORM_TAIL.md (the UT-2 source, §§0–5); FABLE_UNLOCK_VERDICT.md; FABLE_LEGQF.md
(the (QF)/V* source, §§0–5). §94 discipline at every identification. Numeric certificate:
`scratchpad/gs_strike_check.py` (+ `gs_strike_check_output.txt`), `scratchpad/gs_convergence_deep.py`
(+ `_output.txt`) — all exact claims integer/Fraction; magnitudes float. Grades PROVED /
PROVED-numerics / CITED / CONDITIONAL / GAP / REFUTED. DIAL DOES NOT MOVE. Vault only.
This file is PENDING-AUDIT.)

---

## §1. TASK 1 — THE EXACT (GS) TARGET AS A NUMBERED LEMMA FROM UT-2

**Conventions (UT-2, FABLE_UNIFORM_TAIL §2).** `r` odd squarefree; `d_r=ord_r(2)=lcm_{ℓ|r}ord_ℓ(2)`;
`H_r={2^a mod r : a<d_r}⊆(ℤ/rℤ)*` the **diagonal orbit** of ⟨2⟩ (a cyclic subgroup of order `d_r`);
`Ĥ_r(k)=Σ_{a<d_r}e_r(k·2^a)`, `Ĥ_r(0)=d_r`; `ψ(r)=∏_{ℓ|r}(ℓ−2)`;
`S_r=P(s≡s' mod r)=E⁺(H_r)/d_r⁴` the **joint** collision probability; `T_r:=S_r−1/r≥0`.

Two exact identities (both re-derived and verified, `gs_strike_check.py`):
```
    Σ_{k mod r}|Ĥ_r(k)|² = r·d_r                       (Parseval)
    Σ_{k mod r}|Ĥ_r(k)|⁴ = r·E⁺(H_r)   ⟹  T_r = E⁺(H_r)/d_r⁴ − 1/r
```

The uniform-tail input (ii) needs `Var(μ_W)≤V*` uniformly along an exhausting `W`-sequence. From
UT-2, `Var(μ_W)=e^{A(W)}Σ_{r|W}S_r/ψ(r)−1` with `e^{A(W)}≤1`, so (★) `Var(μ_W)≤Σ_{r|W,r>1}S_r/ψ(r)`.
Splitting `S_r=1/r+T_r`, the backbone `Σ1/(rψ)` is PROVED `≤C₀−1=0.515` (§3.2). The residue is the
excess `Σ_{r|W}T_r/ψ(r)`. FABLE_UNIFORM_TAIL §3.4 isolates this as the sole open piece and names:

> **Lemma (GS) [target, as posed in UT-2].** There is `η>0` such that, uniformly over odd squarefree `r`,
> ```
>       max_{k≠0} |Ĥ_r(k)|  ≪  d_r^{1−η}.
> ```
> **Consequence claimed.** Via `T_r ≤ (max_{k≠0}|Ĥ_r(k)|²)/d_r³` (Parseval), (GS) ⟹ `T_r ≪ d_r^{−1−2η}`
> ⟹ `Σ_r T_r/ψ(r) < ∞`, uniformly, hence a uniform `Var`-bound and (QF) for `δ>V*` (Theorem UT-3).

We split the actual requirement into two logically distinct pieces, because they turn out to have
very different difficulty:

- **(GS-fin)** [FINITENESS] `Σ_{r odd sqfree,r>1} T_r/ψ(r) < ∞` — uniform boundedness of `Var(μ_W)`.
- **(GS-sharp)** [SHARP CONSTANT] the uniform bound is small enough, `Var(μ_W) ≤ V* ≈ 0.0498`, to make
  the Chebyshev floor `c_W(δ)≥(1/8)(1−√(Var/δ))` positive on the *load-bearing* range `δ>V*≈0.05`.

The next sections show (GS-fin) does **not** need (GS) at all, and (GS-sharp) is where the real
BGK-hard content sits — and even there the open window is only `d_r≈log r`.

---

## §2. TASK 2 — THE ATTEMPT

### 2.1 The UT-1 energy mechanism EXTENDS to the diagonal subgroup — PROVED (Lemma GS-E)

**Lemma GS-E.** For every odd squarefree `r`, `E⁺(H_r) ≤ d_r³`, hence `S_r ≤ 1/d_r` and
`T_r ≤ 1/d_r − 1/r`. **No character/Gauss sum is used.**

*Proof.* `E⁺(H_r)=#{(x₁,x₂,x₃,x₄)∈H_r⁴ : x₁+x₂≡x₃+x₄ (mod r)}`. Fix `(x₁,x₂,x₃)∈H_r³`
(`d_r³` choices); then `x₄=x₁+x₂−x₃ (mod r)` is uniquely determined and contributes iff `x₄∈H_r`.
So `E⁺(H_r) ≤ d_r³`. Then `S_r=E⁺/d_r⁴ ≤ 1/d_r`. ∎

This is **the identical unique-completion argument that closed input (i)** (Theorem UT-1), transported
to the JOINT/diagonal orbit. It needs only `|H_r|=d_r`; the arithmetic of ⟨2⟩ is never touched.
**Answer to the task's central question** ("does UT-1's mechanism extend to the shared-period
covariance, or is there a genuine obstruction at the lcm of orders?"): **it extends, per-term,
UNCONDITIONALLY.** The shared-period covariance `Cov(ρ_ℓ,ρ_m)=S_{ℓm}−S_ℓS_m` is controlled term-by-term
by energy, with NO Gauss sum. **VERIFIED** (`gs_strike_check.py`, Part B): `E⁺(H_r)≤d_r³` and
`S_r≤1/d_r` hold with no exception across `r∈{15,21,35,105,511,1365,155,33,2047,255}`, including the
genuine bag pair `r=23·89=2047` (both order 11, `d_r=11`, `E⁺=231≤1331`, `S_r=0.01578≤1/11`). Coprime-
order `Cov=0` and coupled-order `Cov>0` reproduce §3.3 exactly (3·5:+0.0332, 7·73:+0.0190, 17·5:+0.0162).

### 2.2 Consequence: an UNCONDITIONAL uniform finiteness bound (Theorem GS-FIN)

**Theorem GS-FIN.** `Var(μ_W) ≤ Σ_{r|W,r>1} S_r/ψ(r) ≤ Σ_{r|W,r>1} 1/(d_rψ(r)) ≤ ELEM`, where
`ELEM := Σ_{r odd sqfree,r>1} 1/(d_rψ(r))`. If `ELEM<∞`, then `Var(μ_W)` is **uniformly bounded by
`ELEM`, unconditionally, along every `W`-sequence** — no Gauss sum, no (GS).

So (GS-fin) is reduced to a single scalar convergence question: **is `ELEM<∞`?** This is a
Romanoff-genre statement about `Σ 1/(d_rψ(r))`, NOT a subgroup exponential-sum bound.

### 2.3 `ELEM<∞`: the equal-order bag skeleton — PROVED (Lemma GS-BAG); §3.4's obstruction REFUTED

Write the coincidence factor `C(r)=∏_{ℓ|r}d_ℓ / d_r ≥ 1`, so
`1/(d_rψ(r)) = C(r)∏_{ℓ|r}1/(d_ℓ(ℓ−2))`. The worst collapse is a **pure bag**: primes all of a common
order `d` (so `d_r=d`, `C(r)=d^{k−1}` for a `k`-bag). §3.4 names exactly this as the reason `ELEM` is
"NOT provably convergent." It is wrong. Let `σ(d):=Σ_{ℓ:ord_ℓ(2)=d}1/(ℓ−2)`.

**Lemma GS-BAG.** `Σ_d B(d) < ∞`, where `B(d):=(1/d)[∏_{ℓ:ord_ℓ=d}(1+1/(ℓ−2))−1]` is the total
contribution of order-`d` bags to `ELEM`.

*Proof.* (a) **`σ(d)<2` unconditionally.** Primes of order exactly `d` divide `2^d−1` and satisfy
`d|ℓ−1`, so `ℓ≥d+1`, `ℓ−2≥d−1`; their count is `≤ω(2^d−1)≤log₂(2^d−1)<d`. Hence `σ(d)<d·1/(d−1)≤2`
(`d≥2`). (b) `∏(1+1/(ℓ−2))−1 ≤ σ(d)e^{σ(d)} ≤ e²σ(d)`. So `B(d) ≤ e²σ(d)/d`. (c)
`Σ_d σ(d)/d = Σ_ℓ 1/((ℓ−2)ord_ℓ(2)) ≤ 3Σ_ℓ 1/(ℓ·ord_ℓ(2)) = 3R < ∞` by **Romanoff (CITED, 1934)**.
Therefore `Σ_d B(d) ≤ e²·3R < ∞`. ∎

The `k≥3` "bag" §3.4 feared is precisely handled: bags are few and their primes large. **VERIFIED**
(`gs_convergence_deep.py`): the bag sum `Σ_d B(d)→0.708973`, flat, with **maximum bag size only 4**
even over primes `<200000`. §3.4's stated divergence mechanism is **REFUTED.**

### 2.4 `ELEM<∞` overall — PROVED-numerics (general mixed-order case)

The general mixed-order sum (partial-gcd overlaps, not just equal orders) is not closed by GS-E's
per-term bound; a max-order-prime charge over-counts (`∏_{p:ord_p≤D}(1+1/(p−2))∼D`, cancelling the
`1/D`). Rigorously it is a Romanoff-**extension** to `Σ_{r sqfree}1/(ord_r(2)ψ(r))`, plausibly known /
expert-provable, but I did **not** complete a clean general proof this session (fail-closed).
Numerically it is **overwhelming** (`gs_convergence_deep.py`, primes `<6000`, `r≤10⁸`, 8.19M terms):

```
   decade of r      #r        d_ELEM        cumELEM
   1e0–1e1           3       0.650000      0.650000
   1e1–1e2          37       0.221944      0.871944
   1e2–1e3         363       0.048635      0.920579
   1e3–1e4        3206       0.012072      0.932650
   1e4–1e5       22337       0.002828      0.935478
   1e5–1e6      162410       0.000665      0.936143
   1e6–1e7     1114321       0.000159      0.936302
   1e7–1e8     6883117       0.000038      0.936340
```
Per-decade increments decay **geometrically, ratio ≈0.24/decade** (0.34,0.22,0.25,0.23,0.24,0.24,0.24);
a log-log divergence would keep them constant. Tail beyond `10⁸` `≲1.2·10⁻⁵`. **`ELEM=0.93634…`,
CONVERGENT (PROVED-numerics).**

### 2.5 The catch: the elementary bound is LOSSY — (GS-sharp) still needs the cancellation

`ELEM=0.9363` is finite but far above the truth: with `e^A→0.676`, `Var→0.0498` gives
`Σ_{r>1}S_r/ψ=0.553`, so the `S_r≤1/d_r` slack loses ×1.7 on the sum and ×19 on `Var`. Consequences
for the Chebyshev floor (`floor(δ)>0 ⟺ δ>Var-bound`):
```
    uniform Var ≤ 0.9363 (elementary, unconditional) ⟹ (QF) only for δ > 0.9363
    uniform Var ≤ 0.0498 (sharp, target V*)          ⟹ (QF) for δ > 0.05   ← load-bearing
```
Reaching `V*≈0.05` requires the **actual size of `T_r`**, i.e. genuine cancellation in `Ĥ_r(k)`.
This is where — and ONLY where — the power-saving (GS) is needed: not for finiteness, but for the
sharp constant.

### 2.6 (GS) itself — holds numerically; the obstruction is BGK in the log-order regime

**Single primes** (`gs_strike_check.py`, Part A). `max_{k≠0}|Ĥ_ℓ(k)|` realises `η:=1−logM/log d`:
`ℓ=7`(d3)η=.69, `ℓ=127`(d7)η=.25, `ℓ=257`(d16)η=.20, worst in the hard regime `d≤√ℓ` (`ℓ<4000`)
is `ℓ=2113`(d44,M=23.9) **`η=0.16`**. Note the classical Weil/Gauss-sum bound `|Ĥ_ℓ(k)|≪√ℓ` is
**useless here**: when `d≤√ℓ` the trivial `d` already beats `√ℓ`, so Weil gives no saving — the saving
in the small-subgroup regime is exactly the sum-product / BGK phenomenon.

**Composite bags** (Part F). For `r` a product of primes of common order `d_r=d` (`d` fixed while `r`
grows — the extreme regime): `r=23·89`(d11)η=.13, `r=29·113`(d28)η=.19, `r=37·109`(d36)η=.13. Worst
over `r≤8000` is **`η=0.13`**. So (GS) **holds empirically**, single and composite, with `η` shrinking
slowly.

**The obstruction (GS-open), stated exactly.** Every prime of order `d` divides `2^d−1<2^d`, so any bag
`r=∏ℓ_i` of common order `d` has `d=d_r>log₂r`: `|H_r|=d_r≈log r`. The known uniform power-saving for
`max_{k≠0}|Ĥ_r(k)|` — Bourgain–Glibichuk–Konyagin / Bourgain-Konyagin for multiplicative subgroups mod
`r` — requires `|H_r|>r^ε`. In the bag regime `|H_r|≈log r ≪ r^ε`, **no uniform `η>0` is known**:

> **Lemma (GS-open).** A uniform power-saving `max_{k≠0}|Ĥ_r(k)|≪d_r^{1−η}` (`η>0` absolute), valid
> for the cyclic diagonal subgroup `⟨2⟩⊆(ℤ/rℤ)*` **down to logarithmically small order**
> `d_r≈log r` (equivalently `|H_r|≪r^ε`), is NOT delivered by BGK/Bourgain-Konyagin (whose hypothesis
> `|H|>r^ε` fails) and is UNVERIFIED here. This is the residual hard core of (GS-sharp).

This is the **precise** localisation of the difficulty: not "a subgroup Gauss sum" in general (Weil
handles `d>√r`; BGK handles `r^ε<d`), but the **log-order corner** `d_r≍log r` created by many small
primes sharing a small multiplicative order.

---

## §3. TASK 3 — DISPOSITION AND THE EXACT RESIDUAL

(GS) as posed does **not** close for the load-bearing range, so per the task we display the obstruction
(GS-open, §2.6) — but the strike substantially reshapes the ledger:

**CLOSED / BANKED this session:**
- **Lemma GS-E (PROVED, unconditional):** `E⁺(H_r)≤d_r³` extends UT-1 to the diagonal subgroup;
  `S_r≤1/d_r`, `T_r≤1/d_r−1/r`, **no Gauss sum**. The per-term subgroup-Gauss-sum requirement of §3.4
  is REMOVED.
- **Lemma GS-BAG (PROVED, unconditional):** the equal-order-bag excess `Σ_d B(d)≤e²·3R<∞`
  (`σ(d)<2` + Romanoff). **§3.4's stated divergence mechanism (`k≥3` common-order bags) is REFUTED.**
- **Theorem GS-FIN (PROVED, modulo the scalar `ELEM<∞`):** `Var(μ_W)≤ELEM` uniformly.
- **`ELEM=0.9363` (PROVED-numerics):** convergent, geometric decay ratio ≈0.24/decade, 8.19M terms.
- **NEW WEAK-δ PARTIAL:** `Var(μ_W)≤0.9363` uniformly ⟹ **(QF) for `δ>0.9363`** with the per-term step
  fully rigorous (GS-E) and the uniformity resting only on the scalar `ELEM<∞` (PROVED on bags,
  PROVED-numerics overall) — cf. the previous state where *all* of input (ii) was (GS)-conditional.
  Weak range, but the side-hypothesis has collapsed from a subgroup Gauss sum to one scalar convergence.

**STILL OPEN (sharpened):**
- **(GS-sharp) = (GS-open):** the uniform power-saving needed to descend from the lossy `0.9363` to the
  load-bearing `V*≈0.05`, hard ONLY in the log-order regime `d_r≈log r` (BGK hypothesis fails).
  Candidate tool: Bourgain-type subgroup exponential sums beyond the `r^ε` floor — DESIGNATED CITATION
  TARGET, UNVERIFIED (fail-closed: named, not consumed).
- **General mixed-order `ELEM<∞` (PROVED-numerics; rigorous general proof = residual):** a
  Romanoff-extension; not required if one instead proves (GS-sharp), which dominates it.
- **The `δ≤V*` limiting lower tail:** unchanged — census-(4.3) genre, structured cosets `c≡0 mod 15`,
  the irreducible three-front shared core (§109). Second moments provably vacuous there (LEGQF §5.3).

**LQ-A residual, restated exactly.** Was `{(i),(ii),small-δ}`; UNIFORM_TAIL shrank it to
`{(GS)}+{δ≤V* tail}`; **this session shrinks it to `{(GS-sharp) in the log-order regime `d_r≍log r`}
+ {δ≤V* limiting tail}`**, with `Var≤0.9363` and (QF)-for-`δ>0.9363` banked (per-term rigorous via
GS-E, uniformity on the scalar `ELEM<∞`), the per-term Gauss-sum removed, and the bag-divergence
refuted. If (GS-sharp) is supplied (cited), then
`Var(μ_{W_i})≤V*≈0.05` along exhausting sequences, Theorem UT-3 fires, and **(QF) is PROVED for every
`δ>V*≈0.05`; the LQ-A open content is then the `δ≤V*` limiting-law tail ALONE.**

**Serves all three fronts** (shared downstream density-zero leg, §109): the removal of the per-term
Gauss sum and the unconditional `Var≤0.9363` are common gains; the residual `(GS-sharp)+{δ≤V*}` is the
one shared object.

---

## §4. FAIL-CLOSED INVENTORY

- **PROVED (unconditional):** Lemma GS-E (`E⁺(H_r)≤d_r³`, diagonal, no Gauss sum); Lemma GS-BAG
  (`Σ_d B(d)≤e²·3R<∞`); Theorem GS-FIN (uniform `Var≤ELEM`); coprime-order `Cov=0` (re-verified).
- **PROVED-numerics:** `ELEM=0.9363` convergent (geometric decay, 8.19M terms, tail `≲10⁻⁵`); (GS)
  holds with `η≥0.13` across all single primes `<4000` (hard regime) and composite bags `≤8000`;
  `Σ_dB(d)=0.7090`, max bag size 4.
- **NEW weak-δ consequence:** (QF) for `δ>0.9363`, per-term rigorous (GS-E), uniformity on `ELEM<∞`
  (PROVED on bags, PROVED-numerics overall) — the (GS) side-hypothesis collapsed to one scalar.
- **CONDITIONAL / OPEN:** (GS-sharp)=(GS-open) — uniform power-saving in the log-order regime
  `d_r≍log r` (BGK-hypothesis-failing corner), needed for the sharp `V*≈0.05`; CITATION-target,
  UNVERIFIED. General mixed-order `ELEM<∞` rigorous proof (Romanoff-extension) — residual, dominated by
  (GS-sharp). The `δ≤V*` limiting lower tail — unchanged census-(4.3) core.
- **NOT claimed:** any proof of (QF) for `δ≤0.9363` unconditionally; any value of `V*` beyond the
  numeric `≈0.05`; that the elementary majorant reaches `V*` (it does not — ×19 lossy); that (GS-sharp)
  is proved (it is a citation target); any dial motion.
- **§94 discipline:** the one imported structural fact — that the log-order corner needs a
  subgroup-sum power-saving beyond the `r^ε` BGK floor and is not elementary — is displayed as the OPEN
  input (GS-open), never glued. GS-E/GS-BAG use only `E⁺(H)≤|H|³` (universal), `ord≥2`, `σ(d)<2`
  (counting), and Romanoff (CITED); no property of the specific subgroup ⟨2⟩ is smuggled in.
- **CORRECTIONS owed to FABLE_UNIFORM_TAIL on fold:** §3.4's "the excess does not close by elementary
  energy counting … `E⁺_r(H_r)≤d_r³` gives only `S_r≤1/d_r` and `Σ1/(d_rψ(r))` is NOT provably
  convergent" → **the per-term energy bound DOES extend and IS the right per-term tool; `Σ1/(d_rψ)`
  converges (PROVED on bags, PROVED-numerics overall, `=0.9363`); the `k≥3`-bag divergence is REFUTED.**
  (GS)'s true role is the SHARP constant `V*`, not finiteness, and it is BGK-hard only in the log-order
  corner. UNIFORM_TAIL §3.4/§4/§5 to be amended accordingly.

**DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED.** This front is DIAL-FREE and disjoint from the
critical path. Scripts of record: `gs_strike_check.py`, `gs_convergence_deep.py` (+ outputs). NO
PUBLISHING — vault only. PENDING-AUDIT (canon discipline).
