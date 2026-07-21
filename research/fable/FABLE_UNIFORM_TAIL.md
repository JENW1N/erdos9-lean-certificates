# FABLE_UNIFORM_TAIL — the shared census tail in UNIFORM form: LQ-A's two inputs attacked. **(i) general-ℓ variance bound CLOSED — PROVED unconditionally, elementarily (no Gauss sum): it is the trivial additive-energy bound E⁺(H)≤|H|³ plus ord≥2; the CB-33 FENCE is discharged and BANKED.** **(ii) joint-variance lemma REDUCED to a single named analytic input** via a new exact second-moment identity; the tensorized part is proved uniformly bounded (≤ eᴿ−1) and the shared-period excess is isolated as the sole open piece — a subgroup Gauss-sum bound (GS). Net: (QF) is PROVED for δ > V* ≈ 0.05 along Var-bounded exhausting sequences CONDITIONAL on (GS) alone; the fully-open content shrinks to {(GS)} + {the δ ≤ V* limiting lower tail}.

(2026-07-21, session b3ba2db7, fail-closed. Inputs read IN FULL this session:
MATH_NOTES §108–§110; FABLE_REFOLD_VERDICT.md; FABLE_THREE_FRONT_CORE.md;
FABLE_CENSUS_VERDICT.md; FABLE_LEGQF.md (the (QF) source, §§0–6); the probe
scripts `legqf_probe.py` + `legqf_addendum.py` (machinery re-used). §94
discipline at every identification. Numeric certificate:
`uniform_tail_check.py` (scratchpad; output `uniform_tail_check_output.txt`) —
all exact claims are integer/Fraction arithmetic. Grades PROVED /
PROVED-numerics / CONDITIONAL / GAP / REFUTED. DIAL DOES NOT MOVE. Vault only.)

---

## §0. HEADLINE

The §109 highest-leverage target is the **uniform** form of (QF) (§110's
convergent finding: fixed-η decay is unattainable — coset families pin
F_∞(η) > 0 — so attack Romanoff tail-exhaustion + a uniform-in-W quantile
floor). Per §108 LQ-A the uniform floor rests on the Chebyshev bound
c_W(δ) ≥ (1/8)(1 − √(Var(μ_W)/δ)) [Γ-units], which needs
**Var(μ_{W_i}) ≤ V\* uniformly** along the exhausting sequence, and that in
turn on two named inputs: **(i)** the unbanked general-ℓ variance bound
(CB-33 fence) and **(ii)** a joint-variance control under shared periods.

**Result of this session:**

1. **(i) is PROVED — unconditionally and elementarily (Theorem UT-1, §1).**
   `Var(μ_ℓ) ≤ 1/(ℓ·ord_ℓ(2))` for **every** odd prime ℓ, as an
   equality-free consequence of the **universal additive-energy bound**
   `E⁺(H) ≤ |H|³` for `H = ⟨2⟩ ⊆ 𝔽_ℓ*`, together with `ord_ℓ(2) ≥ 2`.
   **No Gauss-sum / character-sum computation is required** — the CB-33
   FENCE anticipated one and it is not needed. Input (i) is BANKED.

2. **(ii) is REDUCED, not closed.** A new **exact second-moment identity**
   (Theorem UT-2, §2) — verified exactly against the direct census at every
   probe W —
   `E_c[μ_W²] = e^{A(W)}·Σ_{r|W} S_r/ψ(r)`,
   `A(W)=Σ_{ℓ|W} log(ℓ(ℓ−2)/(ℓ−1)²)`, `ψ(r)=∏_{ℓ|r}(ℓ−2)`, `S_r` the JOINT
   collision probability mod r — makes the no-tensorization structure exact.
   From it: the **tensorized part is PROVED uniformly bounded**
   (`∏(1+V_ℓ)−1 ≤ e^{Σ V_ℓ}−1 ≤ e^R−1 = 0.3735`, via (i) + Romanoff, §3.1);
   the **equidistributed backbone is PROVED uniformly bounded**
   (`Σ_{r>1} r⁻¹/ψ(r) ≤ C₀−1 = 0.515`, §3.2); and the **shared-period
   excess is isolated** as the sole open piece: it is carried ENTIRELY by
   prime pairs with `gcd(ord_ℓ,ord_m) > 1` (Cov = 0 otherwise, §3.3, PROVED),
   and its uniform bound is equivalent to a **subgroup Gauss-sum input (GS)**
   `max_{k≠0}|Σ_{a<d_r} e_r(k·2^a)| ≪ d_r^{1−η}` (§3.4). This structured
   excess is NOT small — it supplies ~0.034 of the limiting Var ≈ 0.0498
   (§3.5), i.e. the majority; (GS) is load-bearing, not a garnish.

3. **Part (2) — exactly what remains (§4):** conditional on (GS) alone,
   Var(μ_{W_i}) ≤ V\* holds along exhausting sequences and **(QF) is PROVED
   for every δ > V\* (≈ 0.05 empirically)**. The fully-open content shrinks
   from `{(i), (ii), small-δ tail}` to `{(GS)} + {δ ≤ V\* limiting lower
   tail}`. The δ ≤ V\* tail is the irreducible census-(4.3)-genre core — the
   SAME object flagged by §108/§109/§110 (worst classes c ≡ 0 mod 15),
   second-moments provably vacuous there.

**DIAL: b\* = 30/13 at σ = 7/10, c\* = 2/15 — UNMOVED** (this front is
disjoint from the critical path). NO PUBLISHING — vault only.

---

## §1. INPUT (i): THE GENERAL-ℓ VARIANCE BOUND — PROVED (Theorem UT-1)

**Setup (LEGQF §1.2 conventions).** ℓ odd prime, `d = ord_ℓ(2)`,
`H = ⟨2⟩ = {2^a : a} ⊆ 𝔽_ℓ*`, `|H| = d`. Over `a` uniform mod the census
period, `2^a` is uniform on `H`; `(a,b)` iid ⟹ `2^a, 2^b` iid uniform on H.
Write `p_ℓ(c) = P(2^a+2^b ≡ c) = r(c)/d²`, `r(c)=#{(x,y)∈H²: x+y=c}`.
Then `μ_ℓ(c) = (ℓ/(ℓ−1))(1−p_ℓ(c))`, `E_c[μ_ℓ]=1`.

**(1) Closed form (CB-33, re-derived exactly).** With
`S_ℓ := Σ_c p_ℓ(c)² = d⁻⁴ Σ_c r(c)² = E⁺(H)/d⁴` the **collision
probability** = normalized **additive energy** of H,
```
    E_c[μ_ℓ²] = ℓ(ℓ−2+S_ℓ)/(ℓ−1)² ,    Var(μ_ℓ) = (ℓ S_ℓ − 1)/(ℓ−1)² .
```
(Anchor ℓ=3: `E⁺=6`, `S=3/8`, `Var=1/32` ✓, exact in `uniform_tail_check.py`.)

**(2) The universal additive-energy bound.**
`E⁺(H) = #{(x₁,y₁,x₂,y₂)∈H⁴ : x₁+y₁ = x₂+y₂} ≤ d³`: fixing `(x₁,y₁,x₂)∈H³`
determines `y₂ = x₁+y₁−x₂` UNIQUELY, which contributes iff `y₂ ∈ H`. Hence
`S_ℓ = E⁺(H)/d⁴ ≤ 1/d`. **This requires no arithmetic of H beyond `|H|=d`;
in particular no Gauss/character sum.**

**(3) Conclusion.** `Var(μ_ℓ) = (ℓS_ℓ−1)/(ℓ−1)² ≤ (ℓ/d − 1)/(ℓ−1)²
= (ℓ−d)/(d(ℓ−1)²)`, and
```
    (ℓ−d)/(d(ℓ−1)²) ≤ 1/(ℓ d)  ⟺  ℓ(ℓ−d) ≤ (ℓ−1)²  ⟺  ℓd ≥ 2ℓ−1  ⟺  d ≥ 2−1/ℓ,
```
true since `d = ord_ℓ(2) ≥ 2` for every odd prime. ∎

**Grade: PROVED (unconditional, elementary).** Verified for all 238 odd
primes ℓ < 1500: `E⁺(H) ≤ d³`, the full chain
`Var ≤ (ℓ−d)/(d(ℓ−1)²) ≤ 1/(ℓd)`, no exception. The bound is lossy
(tightest ratio Var/bound = 0.214 at ℓ=127, ord 7; typical Var(μ_ℓ) ≈
2/(ℓd²) ≪ 1/(ℓd)), which is fine — it is a fence-closer, not a sharp value.
**The CB-33 FENCE is discharged; input (i) moves from FENCE to BANKED.**

---

## §2. THE EXACT JOINT SECOND-MOMENT IDENTITY (Theorem UT-2)

Notation: odd squarefree W, `t=ord_W(2)`, two iid pairs `P=(a,b)`,
`P'=(a',b')` uniform mod t; `s=2^a+2^b`, `s'=2^{a'}+2^{b'}` mod W;
`ρ_ℓ = 𝟙[s≡s' mod ℓ]` (collision at ℓ); `q = gcd(s−s', W)` (the product of
colliding primes); `ψ(r)=∏_{ℓ|r}(ℓ−2)`;
`S_r = P(s≡s' mod r) = E⁺_r(H_r)/d_r⁴`, the **joint** collision probability
(`H_r=⟨2⟩` diagonal orbit mod r, `d_r=ord_r(2)=lcm_{ℓ|r} ord_ℓ(2)`).

**Theorem UT-2.**
```
    E_c[μ_W²] = e^{A(W)} · Σ_{r|W} S_r/ψ(r),    A(W) = Σ_{ℓ|W} log(ℓ(ℓ−2)/(ℓ−1)²).
```

*Proof.* By CRT the class c mod ℓ is uniform independent, so for fixed P,P'
`E_c[𝟙[c≠s_ℓ]𝟙[c≠s'_ℓ]] = w_ℓ` with `w_ℓ = (ℓ−1)/ℓ` if `ρ_ℓ=1`, else
`(ℓ−2)/ℓ`. Thus
`E_c[μ_W²] = ∏_ℓ (ℓ/(ℓ−1))² · E_{P,P'}[∏_ℓ w_ℓ]`. Now
`(ℓ²/(ℓ−1)²) w_ℓ = (ℓ(ℓ−2)/(ℓ−1)²)·((ℓ−1)/(ℓ−2))^{ρ_ℓ}`, so
`∏_ℓ (ℓ²/(ℓ−1)²)w_ℓ = e^{A(W)} ∏_{ℓ|q} (ℓ−1)/(ℓ−2)`. Expanding
`(ℓ−1)/(ℓ−2)=1+1/(ℓ−2)` gives `∏_{ℓ|q}(ℓ−1)/(ℓ−2)=Σ_{r|q} 1/ψ(r)`. Take
`E_{P,P'}` and swap order: `Σ_{r|W} (1/ψ(r)) P(r|q) = Σ_{r|W} S_r/ψ(r)`,
since `P(r|q)=P(s≡s' mod r)=S_r`. ∎

Single-prime case reproduces CB-33 exactly. **Verified EXACTLY** (Fraction
arithmetic) against the direct joint census at every enumerated W
(3, 15, 105, 7665, 99645, 1893255): identity ≡ E_c[μ_W²] to the last bit.

The identity IS the no-tensorization structure made exact: for composite r,
`S_r` is the **diagonal-orbit** joint collision, generally `> ∏_{ℓ|r} S_ℓ`
(the shared-period excess); `d_r = lcm` (not `∏ ord`) is exactly why
tensorization fails.

---

## §3. INPUT (ii): WHAT UT-2 PROVES, AND THE ONE PIECE IT LEAVES OPEN

Since each factor `ℓ(ℓ−2)/(ℓ−1)² = 1 − 1/(ℓ−1)² ∈ (0,1)`, `e^{A(W)} ≤ 1` and
`e^{A(W)} ≥ κ₀ := ∏_{all odd ℓ}(1−1/(ℓ−1)²) > 0`. Hence
```
    Var(μ_W) = e^{A(W)} Σ_{r|W} S_r/ψ(r) − 1 ≤ Σ_{r|W, r>1} S_r/ψ(r).   (★)
```

### 3.1 Tensorized part — PROVED uniformly bounded
By (i), `Σ_ℓ Var(μ_ℓ) ≤ Σ_ℓ 1/(ℓ·ord_ℓ(2)) = R = 0.31733…` (Romanoff,
CITED convergent). So `V_prod(W) := ∏_{ℓ|W}(1+Var(μ_ℓ)) − 1 ≤ e^{Σ V_ℓ}−1
≤ e^R − 1 = 0.3735` for **all** W — an unconditional uniform bound.
(Probe: `Σ_{ℓ<3000} V_ℓ = 0.04313`, so the true tensorized limit is
`V_prod ≤ 0.0441`; the `e^R−1` form is the rigorous-uniform version.)

### 3.2 Equidistributed backbone — PROVED uniformly bounded
Fourier/Parseval on the convolution `H_r*H_r`:
`S_r = r⁻¹(1 + d_r⁻⁴ Σ_{k≠0}|Ĥ_r(k)|⁴)`, `Ĥ_r(k)=Σ_{a<d_r} e_r(k·2^a)`,
`Ĥ_r(0)=d_r`. Write `S_r = 1/r + T_r`, `T_r ≥ 0`. Then in (★),
```
    Var(μ_W) ≤ Σ_{r|W,r>1} 1/(r·ψ(r))  +  Σ_{r|W,r>1} T_r/ψ(r).
```
The first (equidistributed) sum is `≤ C₀ − 1`,
`C₀ := ∏_{ℓ}(1+1/(ℓ(ℓ−2)))` — CONVERGENT (`Σ 1/(ℓ(ℓ−2)) < ∞`) — so
`≤ 0.515` uniformly (probe: `C₀−1 = 0.5148`; capped partial of the sum
`= 0.506`, tracking under it).

### 3.3 The excess lives only on shared-period pairs — PROVED
`Cov(ρ_ℓ,ρ_m) = S_{ℓm} − S_ℓ S_m = 0` whenever `gcd(ord_ℓ,ord_m)=1`: CRT
then makes `2^a mod ℓ` and `2^a mod m` independent uniform, so the two
collision events are independent. Confirmed exactly: Cov = 0 at every
coprime-order pair tested {(3,7),(5,7),(3,73),(5,31),(7,31)}; Cov > 0
exactly at the coupled pairs {(3,5) gcd 2: +0.0332; (7,73) gcd 3: +0.0190;
(17,5) gcd 4: +0.0162}. **The structured excess is carried entirely by the
shared-orbit pairs — the SAME coset structure that §110/§108 found pins the
fixed-η tail.**

### 3.4 The remaining OPEN piece: the subgroup Gauss-sum input (GS)
The structured term `Σ_{r|W} T_r/ψ(r)`, `T_r = d_r⁻⁴ Σ_{k≠0}|Ĥ_r(k)|⁴ · r⁻¹`,
does NOT close by elementary energy counting: the trivial bound
`E⁺_r(H_r) ≤ d_r³` gives only `S_r ≤ 1/d_r`, and `Σ_{r|W} 1/(d_r ψ(r))` is
NOT provably convergent because `d_r = lcm` grows too slowly (a bag of k ≥ 3
primes of a common order d has `d_r = d` fixed while independence would need
`d^k`). A uniform bound needs a nontrivial **subgroup Gauss-sum input**
```
    (GS)   max_{k≠0} |Ĥ_r(k)| ≪ d_r^{1−η}  uniformly (some η>0),
```
equivalently the summability `Σ_r T_r/ψ(r) < ∞` (via
`T_r ≤ max_{k≠0}|Ĥ_r(k)|²/d_r³`, Parseval). This is the Mauduit–Rivat /
Bourgain–Glibichuk–Konyagin-hard core; **it is NOT delivered by Romanoff**
(which only bounds the tensorized part, §3.1) nor by the probe. Candidate
tool: BGK-type subgroup exponential-sum bounds — designated citation target,
UNVERIFIED here (fail-closed: named, not consumed).

### 3.5 The excess is DOMINANT (honesty flag)
Decomposing Var along the probe W-sequence via UT-2 (backbone
`(2d_r²−d_r)/d_r⁴` vs nontrivial `N_r/d_r⁴`): at the 8-prime frontier
(W = 7.6·10⁹) `e^A·nontrivial = 0.0341` against a net backbone contribution
`(e^A−1)+e^A·backbone = −0.324+0.340 = 0.016`, summing to Var = 0.0498.
**The Fourier-structured / (GS)-governed part is the MAJORITY of the
variance** — so (GS) is load-bearing. Var stabilizes monotonically to
≈ 0.0498 across the sequence (probe; `e^A` → 0.676, backbone → 0.340,
nontrivial → 0.034); a capped all-r partial reconstruction gives
Var-partial ≈ 0.054, corroborating `V\* ≈ 0.05`.

---

## §4. PART (2): EXACTLY WHAT REMAINS

**Conditional theorem UT-3.** Let (GS) hold, yielding a uniform bound
`Var(μ_{W_i}) ≤ V\*` along a prime-exhausting W-sequence. Then LQ-A's
hypothesis is verified, the Chebyshev floor `c_{W_i}(δ) ≥ (1/8)(1−√(V\*/δ))`
is uniformly positive for δ > V\*, tail(W_i) → 0 (Romanoff, CITED), so
**(H-QF) holds for every δ > V\*** — i.e. **(QF) is PROVED for δ > V\***
(≈ 0.05 empirically) along Var-bounded exhausting sequences. Inputs
consumed: (i) [now BANKED, §1], (GS) [OPEN, §3.4], Romanoff [CITED].

**Ledger of the reduction:**
- **CLOSED this session:** input (i) — general-ℓ variance bound (PROVED,
  BANKED, §1); Theorem UT-2 identity (PROVED, §2); tensorized uniform bound
  (PROVED, §3.1); equidistributed-backbone uniform bound (PROVED, §3.2);
  coprime-order decoupling (PROVED, §3.3).
- **REDUCED to a single named input:** input (ii) ⟺ (GS) subgroup Gauss-sum
  bound (§3.4). Was "a new joint-variance lemma"; now one analytic estimate,
  with the equidistributed/tensorized backbone already peeled off and the
  excess localized to shared-period pairs.
- **UNCONDITIONAL partial only:** if a sequence's shared-period excess
  vanishes it obeys the tensorized bound and (QF) holds for δ > e^R−1
  = 0.3735 — but genuine exhaustion FORCES shared-order primes in (§3.3), so
  this branch does not by itself cover an exhausting sequence; (GS) is
  needed for any real exhaustion.
- **FULLY OPEN (unchanged in kind, sharpened in shape):**
  (a) **(GS)** — the shared-period excess bound, for the general exhausting
      sequence;
  (b) **the δ ≤ V\* limiting lower tail** — census-(4.3) genre. Second
      moments are provably vacuous below the variance scale (LEGQF §5.3);
      the lower tail is the structured small-modulus-coset object (worst
      classes c ≡ 0 mod 15), the SAME shared leg gating all three fronts
      (§109). Needs lower-tail control `sup_i P_c(μ_{W_i} < x(δ)) ≤ δ` — no
      banked or probe-provable tool reaches its W→∞ limit.

So the fully-open content shrinks from `{(i) + (ii) + small-δ tail}` to
`{(GS) subgroup-sum bound} + {δ ≤ V\* limiting tail}`, with (i) removed
outright and (ii) compressed to one citation-reachable estimate. The
δ ≤ V\* tail is the irreducible three-front core.

---

## §5. FAIL-CLOSED INVENTORY

- **PROVED (unconditional):** Theorem UT-1 (general-ℓ variance bound
  `Var(μ_ℓ) ≤ 1/(ℓ·ord_ℓ(2))` via `E⁺(H)≤|H|³`, ord ≥ 2, no Gauss sum);
  Theorem UT-2 (exact second-moment identity, verified exactly at 6 W);
  tensorized uniform bound `≤ e^R−1`; equidistributed backbone `≤ C₀−1`;
  coprime-order Cov = 0. All exact in `uniform_tail_check.py` (238-prime
  (i) sweep; identity byte-exact; decomposition table).
- **CONDITIONAL:** UT-3 — (QF) for δ > V\* along exhausting sequences,
  conditional on (GS) + Romanoff (CITED). V\* ≈ 0.05 PROVED-numerics only.
- **OPEN:** (GS) subgroup Gauss-sum bound (§3.4, BGK-candidate, UNVERIFIED);
  the δ ≤ V\* limiting lower tail (census-(4.3) genre, §4b).
- **NOT claimed:** any proof of (QF) at fixed W (fixed-W insufficiency stands,
  LEGQF §2.2); any bound on the structured excess by elementary means (the
  lcm obstruction, §3.4, blocks it); any dial motion; any value of V\* beyond
  the numeric ≈ 0.05.
- **§94 discipline:** the one imported structural fact — that a nontrivial
  subgroup exponential-sum bound is required and is not elementary — is
  presented as the OPEN input (GS), never glued shut. (i)'s proof uses only
  `E⁺(H) ≤ |H|³` (universal) and `ord ≥ 2`; no property of the specific
  subgroup ⟨2⟩ is smuggled in.

**Serves ALL THREE fronts** (shared downstream leg, §109): (i) is now BANKED
for every front's density-zero arrow; the residual (GS) + δ ≤ V\* tail is the
one common object. **DIAL: b\* = 30/13 at σ = 7/10, c\* = 2/15 — UNMOVED.**
Scripts of record: `uniform_tail_check.py` (+ output), building on
`legqf_probe.py`/`legqf_addendum.py`. NO PUBLISHING — vault only.
This file is PENDING-AUDIT (canon discipline).
