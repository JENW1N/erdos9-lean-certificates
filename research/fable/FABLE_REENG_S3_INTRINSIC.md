# FABLE_REENG_S3 — INTRINSICNESS AUDIT: is the shallow-corner ζ-DH consumption intrinsic to the variance method?
(2026-07-18, night; wf reengineering-check, adversarial prover S3. Task: PROVE, if
possible, that any variance/mean-square approach of the pipeline's shape necessarily
consumes ζ-zero-density at the shallow cells — i.e. that the §70 reduction of #9 to
(ζ-DH-𝒲) is intrinsic to the METHOD, not an artifact of this proof. Inputs:
LEMMA_W13_PROOF.md, PHASE1_REQUIREMENT_CURVE.md, PHASE2II_BLUEPRINT.md,
WGEN_PIECEWISE.md, W13_CONSOLIDATION.md, ERDOS9_NEW_CANON.md, FABLE_CORNER_VERDICT.md,
THEOREM_FB2.md, AUDIT_W13_1.md, MATH_NOTES.md §70. Every quoted display re-read from
source this session. Grades fail-closed: PROVED / PROVED-route / CITED-W / HEURISTIC /
REFUTED. This file is the only write.)

---

## 0. VERDICT UP FRONT: **PARTIAL-INTRINSIC**

1. **METHOD-CLASS INTRINSICNESS: PROVED** (two no-go lemmas, §3–§4, proofs below).
   (a) **Theorem S3-A (positive-kernel forcing):** any route that prices the corner's
   correlation mass through nonnegative kernels on shifts ≤ x^{θ'}, θ' < 2/15, either
   (i) is diagonal-dominated and cannot beat the sieve constant (fails by Θ(1), the
   P2-1 arithmetic), or (ii) has, embedded in its own target statement, the classical
   almost-all-short-intervals prime-variance statement at window x^{θ'} — a statement
   STRICTLY beyond the current world record (Guth–Maynard's 2/15 = 1 − 2/(30/13); the
   corner threshold and the world record are the SAME number, and not by coincidence:
   both are 1 − 2/b₀).
   (b) **Theorem S3-B (configuration-blind no-go):** any treatment of that embedded
   statement through the zero expansion whose only ζ-inputs are count/region theorems
   (Riemann–von Mangoldt, zero-free regions, any zero-density estimates — i.e. every
   input the audited pipeline actually uses) MUST include N(σ,T,ζ) ≪ T^{(2+o(1))(1−σ)}
   on part of the window (1/2, 25/32) among its inputs. Witness: an explicit synthetic
   zero configuration, admissible for every currently known constraint on ζ's zeros,
   that blows the corner budget by a positive power of x (§4.2, arithmetic verified).
2. **STATEMENT-LEVEL INTRINSICNESS: NOT PROVABLE (and the obstruction is located).**
   The implication "(corner cell bounds) ⟹ restricted ζ-DH" cannot be established
   unconditionally: the corner's x-leverage per zero-height T is only x ∈ (T, T^{15/13})
   — multiplicative range Θ(log T) — which resolves zero-phase conspiracies only down
   to the mean zero spacing, not below (§5, computation). An Ingham/Alternative-
   Hypothesis-type phase conspiracy among ≪ log T zeros per unit height can keep every
   corner aggregate inside budget while the density hypothesis fails. So the corner
   bounds are, as STATEMENTS, strictly between "known" and "ζ-DH", and proving them by
   any means would NOT automatically prove ζ-DH.
3. **The omega-question (task 2) answered:** the χ₀/ζ contribution at the corner is a
   genuine main-term CANDIDATE — it enters the pipeline's currency at exactly budget
   scale with positive Gram diagonal, and the Selberg step is lossless up to 𝓛^{O(1)}
   (§2 ledger) — but a true omega-result (actual density violation ⟹ actual corner
   blow-up) is blocked by the same conspiracy obstruction; and even granted, it would
   break the ROUTE, not the PROBLEM: Var* = o(Ā⁴x) is sufficient-not-necessary for #9,
   and the lacunary subsum 𝒥* samples the completed aggregates sparsely (§6). No
   omega-result can make ζ-DH necessary for Erdős #9 itself. Intrinsicness is a
   method-class property, and that is the strongest true form of it.
4. **The exact leaks S2 should exploit (§7):** the ONLY exits from the no-go class are
   (L1) signed aggregation of the sub-x^{2/15} lacunary shifts inside the two-sided
   currency (E_θ^±) — formally open, but it re-enters the §36 S3-block/parity cliff at
   polynomial-in-log shift counts; and (L2) configuration-SENSITIVE input about ζ's
   actual zeros (anything not expressible as counts+regions) — no known technology.
   (L3) "avoid the small shifts upstream" is REFUTED as a standalone: B2 Thm 1 is an
   equality and the sub-x^{2/15} lacunary shifts carry a Θ(1) share (≈ (8/25)⁴ ≈ 1%)
   of the ν̃-mass; dropping them re-prices them at the sieve constant. Every honest
   re-engineering therefore factors through L1 or L2.

---

## 1. What the shallow corner actually encodes (task 1)

### 1.1 Cell content, exactly [CITED-W: P1 §2, B3 §2.1, B2 Thm 1]

From PHASE1_REQUIREMENT_CURVE.md §2 (re-read):

    Var* ≤ o(Ā⁴x) + 4|𝒥*|,  𝒥*_j = Σ_s Σ_{k∈𝒦*_{j,s}} ν̃(k)·Ĉ*(k),
    𝒦*_{j,s} = {k : v₂(k) = j, |k/2^j| ∈ (2^{s−1}, 2^s]} ∩ 𝒦*,  ν̃ ≤ 48,
    per-cell ν̃-mass ≈ 3s².

The shifts k ∈ 𝒦* are differences of two-power pairs, k = 2^a+2^b−2^{a'}−2^{b'}: the
NEAR-DIAGONAL of the representation-count variance. The corner {ϑ_j + ϑ_s < 2/15} is
the set of cells whose shifts are SMALL: |k| ≤ 2^{j+s} < x^{2/15} — near-collisions of
two sums of two powers of 2. Its ν̃-mass share is Σ_{j+s≤(2/15)A} 3s² ≈ ((2/15)A)⁴/4
against the total L⁴/4, i.e. ((2/15)/(5/12))⁴ = (8/25)⁴ ≈ 1.05% — a fixed positive
share [PROVED arithmetic from P1 §2's mass profile].

### 1.2 In A-language

Ĉ*(k) at small lacunary k measures whether the model-centered prime field correlates
anomalously at small gaps of dyadic type. Through B2 Thm 1 (the equality — P1 §2
ladder row 1, the program's only two-sided statement) this is exactly the part of
Var(r_A) contributed by pairs of representations n = p+2^a+2^b = p'+2^{a'}+2^{b'}
whose two-power sums nearly collide. What the corner controls about A = E9: whether
exceptional mass can be ORGANIZED at scales below x^{2/15} — clustering of the
deficits of r_A in blocks of length < x^{2/15} along residue classes mod small 2^j.
The B3 adversary's residual freedom, after the proved deep cells (W(c), c > 2/15) are
closed, lives exactly there: a positive-density E9 whose class statistics match must
correlate the prime-shift field at these small dyadic shifts. Coarse moduli (small
2^j) control correlations between representations whose power-pairs agree except in
low bits; short occupancy (small s) means FEW shifts — per cell only ≈ 3s² lacunary
shifts, i.e. polynomial-in-log many. [PROVED-route from the cited displays; the
"clustering" reading is the contrapositive of the window-variance form P1 §4.3.]

### 1.3 The χ₀-slice in classical coordinates [PROVED]

At a corner cell, the pipeline's per-cell demand B_{j,s} ≤ Ĉ*(0) + o(2^sx), through
§3.2–3.3 of LEMMA_W13_PROOF.md (normalization 2^{1−s−2j}·xy² = 2^{s+1}x), asks of the
χ₀-component exactly

    ∫_{I_x} |ψ_odd(u+y') − ψ_odd(u) − (model)|² du = o(x·y²),   y = 2^{j+s} = x^{ϑ_j+ϑ_s},

with NO 2^{−j} discount (the orthogonality normalization already spent it). This is
verbatim the classical Selberg integral (odd-support variant) at window length
x^{ϑ_j+ϑ_s}. The corner ϑ_j+ϑ_s < 2/15 therefore asks it BELOW the current
unconditional record: o(xy²) for y = x^{2/15+ε} is exactly Guth–Maynard (b₀ = 30/13
through the classical mechanism 1 − 2/b₀); every historical improvement of this
threshold (Selberg → Ingham/Huxley 1/6 → GM 2/15) came from a zero-density
improvement. The corner statement at θ' < 2/15 is strictly beyond the record on a
famous classical problem — before any family/Postnikov content is even mentioned.

---

## 2. The loss ledger: which steps between Var* and the ζ-zero sum are lossless

(Each inequality in the audited chain, graded: LOSSLESS = two-sided up to the stated
factor; LOSSY = discards signed structure. This localizes where "artifact" could hide.)

| step | source | grade |
|---|---|---|
| Var* ↔ (E_θ^±) signed total | B2 Thm 1 | LOSSLESS (equality up to o(Ā⁴x)) — the only two-sided step |
| (E_θ^±) → Σ_j \|𝒥*_j\| → cell split with \|·\| | P1 §2 ladder rows 2–3 | LOSSY (cross-level and cross-cell signs discarded; documented "NOT necessary") |
| lacunary cells → Fejér completion (REQ″) | P1 §2 row 4, B3 §8.2 | LOSSY (t-completion over-demand, density gap s² vs 2^s; completion pays √(2^s/s²)) |
| Φ_{j,s} = B_{j,s} − Ĉ*(0), B ≥ 0 | P1 §4.1 identity | LOSSLESS (exact Parseval identity) |
| B → discretized AP-window integral | W13 §3.2 | LOSSLESS up to (1+𝓛^{−1}) |
| window integral → Σ_χ∫\|W̃_χ\|² | W13 §3.3 | LOSSLESS (exact orthogonality) |
| W̃_χ → zero sum | W13 §5.1 explicit formula | LOSSLESS (identity + O(x^{1/4}𝓛²)) |
| ∫\|Σ_ρ I_ρ\|² → Σ_ρ x^{2β−1}m(γ)² | W13 §5.2 Selberg pair bound | LOSSLESS as an upper bound up to 𝓛²; NOT two-sided (this is where conspiracies could hide, §5) |
| zero sum → (D_b) insertion | W13 §5.3–5.4 | INPUT (the sole consumption point; FABLE_CORNER_VERDICT §1 verified) |

**Reading [PROVED-route]:** below the two LOSSY rows, everything is identity-grade:
once the corner is priced through per-cell positive completions, the ζ-zero diagonal
enters at exactly budget scale and the ONLY lever is the zero-count input. Any
"artifact" claim must therefore attack one of the two lossy rows — which is exactly
what §3 (completion row) closes for positive kernels and what §7 (absolute-value
rows) leaves open as L1.

---

## 3. THEOREM S3-A: positive-kernel forcing, and the diagonal dichotomy [PROVED]

### 3.1 Statement

**Theorem S3-A.** Fix θ' < 2/15 and let K(α) = Σ_h w_h e(hα) be ANY kernel with
w_h ≥ 0, supported on |h| ≤ H = x^{θ'}, diagonal weight w₀, off-diagonal mass
W := Σ_{h≠0} w_h. Suppose a route proves the aggregate bound

    (AGG_K)   w₀·Ĉ*(0) + Σ_{h≠0} w_h Ĉ*(h)  ≤  w₀·1.51x𝓛 + o(W·x).

Then:
(i) if W ≥ 𝓛²·w₀ (super-logarithmic off-diagonal mass), (AGG_K) implies

    (NODE_{θ'})   ∫_{|α| ≤ 1/(4πH)} |S̃(α)|² dα  =  o(x)  +  O(x𝓛³/W)  =  o(x),

    i.e. the classical major-arc energy bound at width x^{−1+θ'} — equivalently (by
    the two-sided Fejér sandwich at scale H) the a.a.-short-intervals variance
    statement of §1.3 at window ≍ x^{θ'}, beyond the current record;
(ii) if W < 𝓛²·w₀ for every kernel of a family used to cover the corner's ν̃-mass
    (total mass Θ(((2/15)A)⁴)), then the family's aggregate budget is
    Σ_i w₀^{(i)}·O(x𝓛) ≫ (mass/𝓛²)·O(x𝓛) = Θ(L⁴x/𝓛) — and with the per-shift sieve
    range O(𝔖(h)x) re-instated on the uncovered signed content, the total price is
    Θ(1)·c₁-stream: the sieve constant is not beaten. (This is P2-1's shallow-cell
    arithmetic re-derived kernel-free.)

### 3.2 Proof

(i) Positivity is the whole proof. Since w_h ≥ 0 and e(h·0) = 1, K(0) = w₀ + W, and
|K(α) − K(0)| ≤ Σ_h w_h|e(hα) − 1| ≤ 2π|α|H·K(0). Hence K(α) ≥ K(0)/2 ≥ W/2 on
|α| ≤ 1/(4πH). Since K ≥ 0 everywhere and ∫|S̃|²K = w₀Ĉ*(0) + Σ_{h≠0}w_hĈ*(h)
(Parseval, exact),

    (W/2)·∫_{|α|≤1/(4πH)}|S̃|²dα ≤ ∫₀¹|S̃|²K dα ≤ w₀·1.51x𝓛 + o(Wx),

giving (NODE) after dividing by W/2 and using W ≥ 𝓛²w₀. The Fejér sandwich (the
comb-free j = 0 case of P1 §4.1's identity, run at scale H) converts (NODE) into the
window-variance form with two-sided constants. ∎
(ii) Elementary bookkeeping: a kernel with W < 𝓛²w₀ prices at most 𝓛²w₀ units of
off-diagonal ν̃-mass while its (AGG)-budget already concedes w₀·1.51x𝓛 of diagonal;
summing over enough kernels to cover Θ(L⁴) mass costs ≥ Θ(L⁴x/𝓛)·𝓛-scale — and the
mass NOT covered by any kernel reverts to the per-shift two-sided sieve range
[−𝔖(h)(3x/4), (c₁−1)𝔖(h)x] (B3 (ARC), CITED-W), whose corner total is the P2-1
constant (c/θ)³-term at c = 2/15: Θ(1), not o(1). ∎

### 3.3 Scope and the mixing caveat [fail-closed]

S3-A covers kernels supported on small shifts. A route may instead bury the corner
shifts inside kernels whose support reaches ≥ x^{2/15} (deep combs — what the current
pipeline does at deep cells). But then the corner content must be EXTRACTED from the
completed aggregate as a signed subsum, and B3 §8.2's completion price √(W/mass)
re-applies — quantitatively the same s²-vs-2^s gap that created the Θ(1) corner share
in the first place. Extraction-through-mixing is therefore not an escape from the
dichotomy but a return ticket to row-4 of the §2 ledger. [PROVED-route: the CS
arithmetic is B3 §8.2's, cited not re-derived; flagged as the one seam of S3-A that
is inherited rather than self-contained.]

**Consequence [PROVED given S3-A]:** every positivity-completed variance route of the
pipeline's shape — regardless of which completion kernels it chooses — either fails
by Θ(1) or must prove (NODE_{θ'}) for every θ' < 2/15. The dyadic-comb choice is NOT
the source of the ζ-corner; POSITIVITY + SMALL SHIFTS is. The corner is intrinsic to
the completion mechanism, one full level above the specific W13 proof.

---

## 4. THEOREM S3-B: the configuration-blind no-go [PROVED]

### 4.1 The proof class

Call a bound on (NODE_{θ'}) (equivalently on the corner cells' χ₀/small-conductor
slice) **configuration-blind** if its validity persists when the multiset of zeros of
ζ (and of the finitely many fixed primitives mod 2^i, i < i₀) is replaced by an
arbitrary multiset Z ⊂ {1/2 ≤ β < 1, |γ| ≤ x} satisfying every KNOWN theorem about
zero counts and regions: Riemann–von Mangoldt per-unit counts ≪ log, the
Vinogradov–Korobov / Iwaniec zero-free regions, and the full current unconditional
zero-density envelope (WGEN_PIECEWISE §1 + GM2: peak b₀ = 30/13 at σ = 7/10, per
ERDOS9_NEW_CANON §5). The audited pipeline is configuration-blind VERBATIM: W13
§5.2–5.5 uses only N(t+1,χ)−N(t,χ) ≪ 𝓛, (D_b), and the zero-free inputs — no other
property of the zeros. So is every Selberg-method variance bound in the literature.

**Theorem S3-B.** No configuration-blind bound establishes (NODE_{θ'}) for any fixed
θ' < 2/15 unless its inputs include a zero-density estimate with b(σ*) ≤ 2/(1−θ') at
some σ* where the current envelope exceeds 2/(1−θ') — in the limit θ' → 0: the
restricted DH-grade input N(σ,T) ≪ T^{(2+o(1))(1−σ)} on (part of) the residual window
σ ∈ (1/2, 25/32) where the unconditional envelope sits above 2. In particular no
future improvement of ANY other ingredient (family theorems, large sieves, moment
bounds, kernel choices) removes the requirement, as long as the treatment of the
O(1)-conductor slice remains configuration-blind.

### 4.2 Proof: the admissible violating configuration

Fix θ' < 2/15, ε > 0 small with (1−θ')(30/13 − ε) > 2 (possible since
(1−2/15)(30/13) = 2 exactly; any θ' strictly inside the corner leaves room). Set

    T := x^{1−θ'}/4,   σ := 7/10,   N := ⌊T^{(30/13−ε)(3/10)}⌋,   Δ := T/(2N),
    Z := {σ ± iγ_r, 1−σ ± iγ_r : γ_r = T/2 + rΔ, 1 ≤ r ≤ N}.

**Admissibility [PROVED, itemized]:** (a) RvM: per-unit density N/(T/2) =
T^{−1+0.3(30/13−ε)} ≤ T^{−0.3} < 1 ≪ log. (b) Zero-free regions: β = 7/10 is far
below 1 − η(T) for every VK/Iwaniec-shape region. (c) Envelope: for σ' ≤ 7/10 the
count is N ≤ T^{(30/13−ε)(3/10)} < T^{b_env(σ')(1−σ')} since b_env(σ')(1−σ') is
decreasing and equals (30/13)(3/10) at σ' = 7/10, with the ε-margin; for σ' > 7/10
the count is 0. Functional-equation symmetry: enforced by construction. (d) Any OTHER
known count-type theorem is a consequence of (a)–(c) at these parameters. So a
configuration-blind proof must be valid at Z.

**Budget violation at Z [PROVED]:** take the corner cell with y = 2^{j+s} = x^{θ'}
(any split of θ' into ϑ_j + ϑ_s with j ≥ 2, s ≥ 3). For u ≍ x and |γ| ≤ T = x/(4y):
the phase γ·log v varies by ≤ γy'/x ≤ 1/4 radian across the window, so
|I_ρ(u)| = |∫_u^{u+y'} v^{ρ−1}dv| ≥ 0.9·y'·x^{σ−1} uniformly on I_x, whence
‖I_ρ‖²_{L²(I_x)} ≥ 0.5·x·(y')²x^{2σ−2}. Off-diagonal, by the Selberg pair bound (W13
§5.2, used as an UPPER bound, its proved direction): |⟨I_ρ, I_{ρ'}⟩| ≪
x^{2σ−1}y²/(1+|γ_r−γ_{r'}|), and Σ_{r'≠r} 1/(1+|r−r'|Δ) ≤ (2/Δ)log N = (4N/T)log N
= o(1)·N⁰ — per-row off-diagonal is o(diagonal) since N ≤ T^{0.7} ≪ T/log. Hence

    ∫_{I_x}|Σ_{ρ∈Z, γ>0}I_ρ(u)|²du ≥ (1/4)·N·x·y²·x^{2σ−2}·(1−o(1)),

and through the exact normalization 2^{1−s−2j}y² = 2^{s+1} the χ₀-slice contribution
to B_{j,s} at Z is ≥ (1/2)·2^s·x·N·x^{2σ−2} = 2^s x · x^{(3/10)[(1−θ')(30/13−ε)−2]−o(1)},
a POSITIVE power of x times the entire cell budget. ∎

A configuration-blind proof of the corner bound valid at Z is therefore impossible;
excluding Z requires an input count constraint that Z violates — and by construction
Z satisfies everything known, so the input must be NEW zero-density strength at
σ = 7/10 (or wherever the analogous configuration is planted: any σ with envelope
> 2/(1−θ') admits one, which as θ' → 0 is the full window (1/2, 25/32) minus the
unconditional b = 2 segments). The same construction runs verbatim for each fixed
primitive character mod 2^i, i < i₀ (bounded-conductor DH, matching §70's residue
statement). ∎

### 4.3 What S3-A + S3-B jointly say [the release-grade no-go]

**THEOREM S3 (no-go, method class).** Any proof of Var* = o(Ā⁴x) that
(i) prices the sub-x^{2/15} lacunary correlation mass through nonnegative-kernel
aggregates (any kernels, any decomposition — including the audited Fejér combs), and
(ii) treats the O(1)-conductor slice of those aggregates by configuration-blind
zero-count inputs,
must include restricted bounded-conductor DH — N(σ,T) ≪ T^{(2+o(1))(1−σ)} on part of
(1/2, 25/32), for ζ and the fixed primitives mod 2^i < 2^{i₀} — among its inputs.
Dropping (i) leads to the diagonal dichotomy (S3-A(ii): sieve-constant failure) or to
signed-lacunary currency (§7 L1); dropping (ii) requires configuration-sensitive
knowledge of ζ's actual zeros (§7 L2). [Grade: PROVED, modulo the §3.3 mixing caveat
inheriting B3 §8.2's completion price at PROVED-route grade.]

This upgrades §70's finding from "the audited proof consumes ζ-DH at one point" to
"every proof in the method class consumes it at the same point". The reduction
#9 ⟸ (ζ-DH-𝒲) is intrinsic to the positivity-completed variance frame.

---

## 5. Why STATEMENT-level intrinsicness is not provable [PROVED obstruction]

Could one hope for more: that the corner statements THEMSELVES imply restricted
ζ-DH (making them DH-hard for every method, known or unknown)? No — and the
obstruction is quantitative. The converse extraction must lower-bound
∫|Σ_ρ I_ρ|²du by its diagonal using only admissible-count information about the TRUE
zeros. The cross-Gram entries carry phases x^{i(γ−γ')}; averaging over the x-range
available to the corner at zero-height T — namely x ∈ (T^{1+κ}, T^{15/13}), since for
x ≥ T^{15/13} the cell containing height T at binding is DEEP (ϑ > 2/15) and its
bound is already an unconditional THEOREM (W-GEN″), hence carries no information
about zeros — gives cross-term decay only 1/(1+|γ−γ'|·c·log T), c ≤ 2/13. Zeros at
mean spacing 2π/log T sit exactly at the resolution limit: the averaged off-diagonal
sum per zero is Σ_k (log T per unit)/(k·c·log T) ≍ (1/c)·log T ≫ 1 — up to a
logarithm ABOVE the diagonal. A phase conspiracy among ≪ log T zeros per unit height
(precisely the linear-relations scenario Ingham showed cannot be excluded, and which
the Alternative Hypothesis realizes for pair correlation) can therefore cancel the
diagonal within every corner aggregate simultaneously, for all admissible x at once.
Conclusion [PROVED]: no argument that sees the zeros only through the corner
aggregates can rule this out; "(corner bounds) ⟹ ζ-DH" is unprovable by the
resonance method, and the corner statements sit STRICTLY between the current record
and ζ-DH as statements. (Fail-closed remark: this is an obstruction to OUR proving
the converse, not a proof that the converse is false.)

---

## 6. The omega-question, honestly (task 2)

- **Is the ζ-contribution a genuine main-term obstruction?** At the currency level,
  YES [PROVED]: by the §2 ledger everything between the completed aggregate and the
  zero sum is identity-grade or 𝓛-tight, the zero diagonal enters at exactly x^{(1−σ)
  (b(1−c)−2)}·budget (the WGEN_PIECEWISE §0.2 display), and by S3-B no blind input
  below DH strength can cap it. It is NOT an artifact of wasteful bounding.
- **Would real zeros at σ = 7/10 in density-violating quantity actually create the
  corner blow-up (and exceptional-mass-shaped irregularity)?** Only under the
  additional non-conspiracy hypothesis that their Gram off-diagonal stays o(diagonal)
  — automatic for the synthetic separated configuration, UNPROVABLE for hypothetical
  true zeros (§5). Grade: HEURISTIC beyond the synthetic case.
- **Even granted non-conspiracy, what would blow up is the pipeline's completed
  aggregates and hence THIS route — not #9.** Var* = o(Ā⁴x) is sufficient, not
  necessary, for density zero (P1 §2 ladder; the structural pincer F4/(INV-E₁) needs
  no variance at all); and even Var* itself consumes only the lacunary SUBSUM 𝒥*,
  which samples the completed aggregates on a ν̃-sparse set — a node-energy blow-up
  does not force 𝒥* large [PROVED: the two lossy rows of §2 are one-directional].
  So no omega-result, however strong, can make ζ-DH necessary for Erdős #9. The
  correct and maximal claim is Theorem S3 (§4.3): necessity relative to the method
  class.

---

## 7. The leaks, ranked, with coordinates (deliverable for S2)

**L1 — signed small-shift aggregation inside (E_θ^±) [OPEN; the one formal exit].**
The only two-sided statement in the program is (E_θ^±) = B2 Thm 1's signed TOTAL.
Nothing forces per-cell absolute values: the corner part of the signed total could in
principle be bounded jointly with the deep part, or the sub-x^{2/15} lacunary sum
Σ ν̃(k)Ĉ*(k) (≈ 1% of the ν̃-mass, ≈ 3s² shifts per cell — POLYNOMIAL-IN-LOG many
per cell) could be attacked signed and uncompleted. S3-A does not apply (no positive
kernel); S3-B does not apply (no completed node). BUT this is exactly the
signed-lacunary currency whose zone-I instance died on the §36 S3-block (the balanced
double-μ block with no cross-stage partner), and per-few-shift twin asymptotics are
parity-protected (Filter 3). The corner's signed instance lives in zone II (occupancy
x^ε to x^{2/15}), where the S3-block argument has NOT been run — that is the precise
unattacked seam. S2's first task should be: run the §36 S3-block analysis on the
corner cells' signed HB expansion; if a balanced single-signed block again survives
with no partner, the corner is parity-blocked in the signed lane too and the
intrinsicness verdict upgrades from PARTIAL to (method-complete) TOTAL; if a partner
exists at zone-II occupancy, that is the route-B opening.
**L2 — configuration-sensitive ζ-input [OPEN, no known technology].** Anything using
that the zeros are zeros of one fixed function beyond counts/regions: Weil-positivity
arsenals, mollified moments with lower-bound extraction, unconditional linear-
independence surrogates. Nothing in the audited corpus or the cited literature does
this at the required strength; flagged for completeness, not recommended for spend.
**L3 — avoid the shifts upstream: REFUTED as standalone** (§0.4): the small lacunary
shifts are inside the B2 equality with Θ(1) mass share; they must be priced by
SOMETHING, and by S3-A that something is either sieve-constant-lossy, positive-kernel
(→ S3-B), or signed (→ L1).
**Priority note for S2:** attack L1's S3-block question first — it is finite,
kernel-checkable in the §36 style, and decides whether route (B) of §70 exists at
all within known mathematics.

---

## 8. Fail-closed inventory

PROVED here: §1.1 mass-share arithmetic; §1.3 normalization of the χ₀-slice to the
classical Selberg integral; §3 Theorem S3-A(i) (three-line kernel-positivity forcing)
and (ii) (dichotomy bookkeeping); §4.2 admissible configuration + Gram domination +
budget-violation arithmetic; §5 resolution-limit computation; the §6 one-way-ness
remarks. PROVED-route: §3.3 mixing caveat (inherits B3 §8.2, CITED-W); §1.2
A-language reading. CITED-W (all re-read this session): P1 §2 (ladder, 𝒥*, ν̃-mass),
§4.1–4.3 (identity, (WIN)⇒(REQ″), ψ-translation); B2 Thm 1 (via P1 ladder row 1);
B3 §8.2 completion price, (ARC) sieve range; W13 §§3, 5.1–5.5; WGEN_PIECEWISE §0.2,
§1; ERDOS9_NEW_CANON §5 (envelope, 30/13 at σ = 7/10), §3 (S3-block, Filter 3);
FABLE_CORNER_VERDICT (corner geometry, (ζ-DH-𝒲) window); THEOREM_FB2 §7 (25/32
edge). HEURISTIC (flagged, not load-bearing): the true-ζ non-conspiracy reading in
§6. REFUTED: statement-level intrinsicness as a provable claim (§5); L3 as a
standalone escape (§7). NOT claimed: any necessity of ζ-DH for Erdős #9 itself; any
new bound on any corner cell; any extension of S3-B to bilinear/dispersion
treatments of (NODE) — those are constrained by the parity assessment (PHASE2II
§4.4, Filter 3), which retains its PROVED-route/assessment grade, not theorem grade.

NO PUBLISHING (standing directive) — vault only.

---

**VERDICT: PARTIAL-INTRINSIC.** The ζ-DH consumption at the shallow corner is
PROVABLY intrinsic to the positivity-completed variance method (Theorems S3-A/S3-B:
every kernel choice, every configuration-blind zero treatment), not an artifact of
the W13 proof; it is NOT provably intrinsic to the corner STATEMENTS (phase-conspiracy
obstruction, §5), and the sole formal exits are the signed-lacunary lane (L1 — decide
via the zone-II S3-block check, handed to S2) and configuration-sensitive zero input
(L2 — no known technology).
