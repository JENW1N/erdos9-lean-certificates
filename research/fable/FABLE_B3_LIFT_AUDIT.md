# FABLE_B3_LIFT_AUDIT — U2 audit: the ternary carry-free lift + fiberwise localization (2026-07-21)

Audit of FABLE_BATCH3_TRIAGE.md §U2 against MATH_NOTES §117 (exchange census CB-42), §120
(D₁ closure T1, D₂ ceiling T2), §121. Fail-closed; grades PROVED/CITED/CONDITIONAL/GAP/
REFUTED. Numeric certificate: scratchpad `b3_lift_check.py` (35/35 PASS; details §5).
Conventions: bits a = 1..m (P5 setup ι_d(x) = 2^{d−1}+1+Σ_{a=1}^m x_a 2^a, m = d−2);
J₂(x) = Σ x_a 2^a, J₃(x) = Σ x_a 3^a; for 2-sets A ⊆ [m], S_A = Σ_{a∈A}2^a, T_A = Σ_{a∈A}3^a;
P̃_f(θ,φ) = Σ_x f(x) e(J₂(x)θ + J₃(x)φ); G̃(θ,φ) = Σ_{|A|=2} e(S_Aθ + T_Aφ);
F̃(θ,φ) = Σ_a e(2^aθ + 3^aφ).

## VERDICT (top line): BANK — with one display-parsing erratum fixed in the banked statement

- **L2 (the lift identity): PROVED** (elementary; re-derived independently; verified
  exactly by direct joint-frequency summation at m = 6, 8 on 10 test fields incl. random
  complex, constant, delta — errors ≤ 2e−12, and the f ≡ 1 counting case closes in exact
  rationals).
- **L1 (ternary kernel-freeness + base-minimality): PROVED** (with the general principle:
  base h+1 is MINIMAL at coefficient height h).
- **L3 (uniform-in-φ sub-Gaussian MGF): PROVED.**
- **L4 (fiberwise localization): PROVED** — but the triage display "H̃_φ = {|F̃| > √m·r}"
  must be read as **|F̃| > √(mr)** (i.e. |F̃|² > mr). Both of U2's own companion displays
  (tail 4e^{−r/4}, fiber bound m³(1+r)²) cohere ONLY under this parsing; under the literal
  √m·r parsing the tail is 4e^{−r²/4} and the fiber bound becomes m³(1+r²)², forcing
  r = o(m^{1/4}) instead of the stated o(√m). The conclusion (1−o(1) of every fiber closed)
  is ROBUST to either parsing; the banked statement below uses |F̃|² > mr. Registered as
  **B3-L-E1** (display erratum, not a math error).
- **Reconciliation (m−2 vs m−k−1): RESOLVED** — different kernels, both consumed by the
  weight-agnostic D₁ closure; see §3. The lift's D₂ sector coincides EXACTLY (weight 1,
  same masked pairs) with the audited census's two-exchange object — Lemma R's object is
  hit on the nose.
- **Assembly (LIFT-HARD + banked D₁ + diagonal ⟹ Lemma R): PROVED as a reduction**;
  LIFT-HARD itself remains GAP (the new frontier, as triaged).

## 1. The identity (Theorem-11.1-style) — PROVED

### 1(a) φ-orthogonality and the kernel argument
Expanding 2^{−m}∫∫_{T²}|P̃_f|²|G̃|², the surviving quadruples (x,A;y,B) are exactly those
with J₂(x)+S_A = J₂(y)+S_B AND J₃(x)+T_A = J₃(y)+T_B, i.e. Σc_a2^a = 0 = Σc_a3^a with
c = x−y−1_A+1_B ∈ [−2,2]^m (height 2; sign convention immaterial — swap conjugates).

**Ternary constraint alone kills everything nonzero.** Let k = max{a : c_k ≠ 0}. Then
|Σ_{a<k}c_a3^a| ≤ 2Σ_{a=1}^{k−1}3^a = 2·(3^k−3)/2 = 3^k−3 < 3^k ≤ |c_k|3^k. Contradiction
⟹ c ≡ 0. Geometric sum confirmed: Σ_{a=1}^{k−1}3^a = (3^k−3)/2; doubled = 3^k−3; the
height-2 threshold 3^k−3 < 3^k is strict. (Index-base robust: from a = 0 the bound is
3^k−1 < 3^k — still closes.)

**Base minimality (general principle, PROVED + enumerated).** At coefficient height h
(c ∈ [−h,h]^m), the kernel of c ↦ Σc_a b^a is trivial iff b ≥ h+1: the top-index argument
needs h·Σ_{a<k}b^a ≤ h(b^k−1)/(b−1) < b^k, which holds iff b−1 ≥ h; conversely for b ≤ h
the vector c = (−b at index 1, +1 at index 2) is a nonzero kernel element. So **base 3 is
the MINIMAL carry-free base at height 2**, and base 2 fails exactly there — enumerated:
m = 6: 98 nonzero binary height-2 solutions (e.g. (−2,−1,−1,−1,−1,1) — U1's carry
mechanism verbatim); m = 8: 576. Same principle at height 1: base 2 IS carry-free
(0 nonzero solutions among 3^m, m = 8, 12) — this is precisely the dissociativity that
powers L3. One principle, both phenomena: **U1's aliasing and L3's dissociativity are the
b ≥ h+1 criterion at (b,h) = (2,2) [fails] and (2,1) [holds].**

### 1(b) c ≡ 0 ⟹ the three-sector decomposition, exact multiplicities
c ≡ 0 gives y = x−1_A+1_B coordinatewise in {0,1}^m, forcing the masks: x = 1 on A∖B,
x = 0 on B∖A, y = x elsewhere. Sectors by |A∩B| (|A| = |B| = 2):
- **A = B** (C(m,2) choices): y = x unconstrained → C(m,2)·2^{−m}Σ|f|². Diagonal ✓.
- **|A∩B| = 1**: A = {s,a}, B = {s,b}, a ≠ b. At the spectator s, c_s = x_s−y_s ⟹
  y_s = x_s with NO mask condition (the ±1's cancel inside c_s) — this is why the
  multiplicity is layer-independent: s ranges freely over the m−2 indices ∉ {a,b}.
  → (m−2)·D₁form(f), D₁form = 2^{−m}Σ_{a≠b ordered}Σ_{x_a=1,x_b=0} f(x)f̄(x−e_a+e_b) ✓.
- **A∩B = ∅**: y = x−1_A+1_B with x ≡ 1 on A, ≡ 0 on B, multiplicity 1 per ordered
  disjoint pair → D₂(f) ✓.

**2^{−m}∫∫_{T²}|P̃_f|²|G̃|² = D₂(f) + (m−2)·D₁form(f) + C(m,2)·2^{−m}Σ|f|² — EXACT. PROVED.**

## 2. Numeric verification (b3_lift_check.py, 35/35 PASS)
- Kernel enumerations m = 6, 8: ALL 5^m vectors c ∈ [−2,2]^m checked; Σc_a3^a = 0 has
  ONLY c = 0 (0 nonzero of 15,625 resp. 390,625). Binary contrast + height-1
  dissociativity + the b = h/b = h+1 boundary at (h,b) ∈ {2,3}×{2,3,4}: all as predicted.
- Identity m = 6, 8: LHS computed by honest joint-frequency dictionary matching over all
  (x,A;y,B) — no use of the c ≡ 0 theorem — vs Boolean-sum RHS; 3 random complex fields +
  constant + delta per m; max relative error 2.06e−13 (m=6), 1.51e−12 (m=8, the 51M-pair
  sum). Counting case exact: m = 8, f ≡ 1: LHS = 138.25 = 420/16 + 6·14 + 28 ✓ (m = 6:
  50.625 = 90/16 + 4·7.5 + 15 ✓).
- Doubling identity G̃ = (F̃²−H̃₂)/2, H̃₂ = Σ_a e(2^{a+1}θ+2·3^aφ): 20 random (θ,φ) per m,
  worst error 1.6e−11. Prerequisites: J₂ injective on {0,1}^m; S_A distinct across 2-sets ✓.
- MGF spot-check (Riemann sum, sanity only — lemma is proved analytically): 9 cases,
  λ ∈ {0.3, 1, 2.5}, random unimodular twists: all ≤ e^{mλ²/2} with large margin.

## 3. Reconciliation: lift multiplicity (m−2) vs audited P5 census (m−k−1) — RESOLVED
These are one-exchange weights of DIFFERENT kernels, both correct for their own object:
- **P5/census kernel (§117, CB-42):** the bit-masked raising operator E₂ with A confined
  to the zero-set of x (|A| = 2, A∩supp(x) = ∅). Gram diagonal = C(m−k,2) (2-subsets of
  the m−k zeros at layer k); one-exchange entry (y = x−e_a+e_b) = m−k−1 (spectator s must
  be a COMMON zero, excluding b... exactly the m−k−1 shared raisable slots); two-exchange = 1.
  Layer-DEPENDENT because the mask on A depends on x.
- **Lift kernel |G̃|²:** A ranges over ALL C(m,2) 2-sets, unrestricted by x; the spectator
  index carries no mask (c_s = 0 automatically, §1(b)) ⟹ diagonal C(m,2), one-exchange
  m−2, two-exchange 1 — layer-INDEPENDENT.
Both kernels induce the SAME masked-pair families: identical one-exchange pairs
(x, x−e_a+e_b), identical two-exchange pairs, identical D₂ weight 1. Only the O(m)
one-exchange weight differs (m−k−1 ≤ m vs m−2 ≤ m).

**Consumption is safe — the D₁ closure is weight-agnostic.** Batch-2 T1 (§120) closes the
one-exchange family via [per-shift sieve majorant ≪_W 1+H/φ(H)] × [Romanoff order average
Σ_{a≠b} ≪ m²] × [weight ≤ m] = O_W(m³·polylog) = o(m⁴). The skeleton bounds each (a,b)
shift correlation in absolute value BEFORE any weight is applied, so ANY coefficient
system w_{a,b,·} = O(m) — the census's m−k−1, the lift's m−2, or any mixture — inherits
o(m⁴). No term-by-term normalization match is needed, and none is claimed. The two
normalizations never needed reconciling INTO each other; they needed a common majorant,
which T1 is. **Statement banked as B3-L-REC.**

## 4. Fiberwise localization — PROVED (house-style statements)

**Lemma L3 (uniform sub-Gaussian MGF).** For any c₁,...,c_m ∈ ℂ:
∫₀¹ exp(ℜΣ_a c_a e(2^aθ)) dθ ≤ Π_a cosh|c_a| ≤ exp(½Σ|c_a|²).
Proof re-derived: (i) chord bound e^{ut} ≤ cosh u + t sinh u for t ∈ [−1,1] (convexity of
t ↦ e^{ut}; equality at t = ±1); apply with t_a = cos 2π(2^aθ+ψ_a), u = |c_a|; (ii) expand
the product over subsets S; (iii) each nonempty-S term integrates to 0 by height-1
dissociativity of {2^a}: Π_{a∈S}cos(·) is a combination of e((Σ_{a∈S}ε_a2^a)θ), ε ∈ {±1}^S,
and Σε_a2^a = 0 ⟹ ε ≡ 0 (top index: 2^k > Σ_{a<k}2^a = 2^k−2; verified exhaustively
m ≤ 12) — phases ψ_a arbitrary, killed as unimodular constants; (iv) cosh u ≤ e^{u²/2}.
**UNIFORMITY IN φ:** applying at fixed φ, the θ-coefficients acquire factors e(3^aφ) —
unimodular ⟹ |c_a| unchanged ⟹ the bound is φ-independent. PROVED.

**Tail.** meas{θ : |F̃(θ,φ)| > u} ≤ 4e^{−u²/4m} for every φ: |F̃| > u forces one of
±ℜ(F̃), ±ℑ(F̃) > u/√2; each event has measure ≤ inf_λ e^{−λu/√2 + mλ²/2} = e^{−u²/4m}
(L3 with |c_a| = λ). At the localization threshold u² = mr: **meas ≤ 4e^{−r/4}** ✓
(matches the triage display exactly under the §B3-L-E1 parsing).

**Markov cut on P̃.** ∫₀¹|P̃(θ,φ)|²dθ = Σ_x|f(x)|² for EVERY φ: at fixed φ, P̃(·,φ) has
coefficients f(x)e(J₃(x)φ) on the frequencies J₂(x), which are DISTINCT (injectivity of
binary expansion on {0,1}^m — verified); Parseval, and |e(J₃(x)φ)| = 1. Hence
meas{θ : |P̃| > 2^{m/2}m/s} ≤ s²Σ|f|²/(2^m m²) ≤ C_W s²/m, the last step CONDITIONAL only
on Σ|g|² ≪_W 2^m m — which holds UNCONDITIONALLY for g = ν−β: Σν² ≤ Σ_{p odd, p<2^d}
(½log p)² ≪ d²·π(2^d) ≪ 2^d d ≍ 2^m m (Chebyshev), Σβ² ≪_W 2^m. PROVED.

**G̃-identity.** F̃² = H̃₂ + 2G̃ with H̃₂ = Σ_a e(2^{a+1}θ + 2·3^aφ) (diagonal terms of the
square are e(2(2^aθ+3^aφ)) — note 2·3^a, NOT 3^{a+1}: the doubled phase, no ternary shift;
verified to 1.6e−11). |H̃₂| ≤ m ⟹ **|G̃| ≤ (|F̃|²+m)/2**. PROVED.

**Lemma L4 (fiberwise localization; banked form).** Set H̃_φ = {θ : |F̃(θ,φ)|² > mr} ∩
{θ : |P̃(θ,φ)| > 2^{m/2}m/s}. Then for every φ:
2^{−m}∫_{[0,1]∖H̃_φ}|P̃|²|G̃|²dθ ≤ 2^{−m}·¼m²(1+r)²·Σ|f|²·2^{−m}·2^m + (m²/s²)·C(m,2)
  ≪_W m³(1+r)² + m⁴/s²,
splitting the complement as {|F̃|² ≤ mr} (where |G̃|² ≤ ¼m²(1+r)² by the G̃-identity, and
∫|P̃|² = Σ|f|² ≪_W 2^m m) ∪ {|P̃| ≤ 2^{m/2}m/s} (where ∫₀¹|G̃(·,φ)|²dθ = C(m,2) for every
φ, by Parseval on the distinct frequencies S_A). And meas(H̃_φ) ≤ min(4e^{−r/4}, C_W s²/m)
(intersection ≤ min of the two tails). For r,s → ∞ with r = o(√m) (hence m³(1+r)² = o(m⁴))
and s → ∞: every θ-fiber contributes o_W(m⁴) outside H̃_φ, UNIFORMLY in φ, and
meas(H̃_φ) = o(1). **1−o(1) of EVERY fiber closed. PROVED** (modulo the B3-L-E1 parsing
fix, which this statement incorporates).

## 5. Assembly and scope
**Corollary (reduction, PROVED):** |D₂(g)| ≤ 2^{−m}∫∫|P̃_g|²|G̃|² + (m−2)|D₁form(g)| +
C(m,2)2^{−m}Σ|g|². The last two terms are o(m⁴) + O(m³) by T1 (§120, via B3-L-REC) and
the diagonal bound. The double integral splits by L4 into o_W(m⁴) (all fibers, off H̃_φ)
plus the joint-large-value mass — exactly **LIFT-HARD** (c_ℓ²-normalized φ-average of the
|P̃|²|G̃|² mass on H̃_φ → 0). Hence LIFT-HARD + banked D₁ + diagonal ⟹ Lemma R. LIFT-HARD:
**GAP** (the frontier candidate stands as triaged; no closure claimed here).
Scope notes: (i) the false Route-I scalar object is the φ = 0 fiber of the lift — the U1
refutation and this identity are CONSISTENT (the aliases live exactly in the base-2 kernel
vectors enumerated in §2); (ii) nothing here touches the dial; (iii) label-density of true
D₂ closed by this audit: 0.

## BANK LIST (adopted)
- **B3-L1** ternary kernel-freeness + base-minimality principle (b ≥ h+1) — PROVED.
- **B3-L2** the lift identity (exact, three sectors, multiplicities C(m,2)/(m−2)/1) — PROVED.
- **B3-L3** uniform-in-φ sub-Gaussian MGF + tail 4e^{−u²/4m} — PROVED.
- **B3-L4** fiberwise localization (threshold |F̃|² > mr; per-fiber o_W(m⁴) off H̃_φ;
  meas(H̃_φ) ≤ min(4e^{−r/4}, C_W s²/m)) — PROVED.
- **B3-L-REC** weight-agnostic consumption of both one-exchange normalizations by T1 — PROVED.
- **B3-L-E1** display erratum: √m·r → √(mr) in the H̃_φ threshold — registered.
- LIFT-HARD — GAP (frontier).

Certificate: `/private/tmp/claude-501/-Users-john-arc/b3ba2db7-c59e-4af1-861e-81f8e4888f7c/scratchpad/b3_lift_check.py` (35/35). Vault only.
