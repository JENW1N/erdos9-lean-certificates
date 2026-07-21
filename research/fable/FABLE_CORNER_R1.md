# FABLE CORNER — READER 1 (consumption side): the exact (j,T) regime where the family DH is invoked
(2026-07-18. Read-only audit of the CONSUMPTION step of the E1/W_c/Var*/P2-1 pipeline.
Files read: OPEN_PROBLEM_9.md, ERDOS9_NEW_CANON.md, LEMMA_W13_PROOF.md,
WGEN_PIECEWISE.md, PHASE2II_BLUEPRINT.md §5, AUDIT_W13_1.md, RECON_FAMILY_DH.md,
W13_CONSOLIDATION.md, REAUDIT_W13R_1/3.md. Fail-closed: every claim below is anchored
to a quoted display. Deliverable of Reader 1; no workspace file modified.)

## VERDICT: **NEEDS-ZETA-DH**

The audited reduction chain genuinely invokes the family density hypothesis at
BOUNDED conductor (j = O(1), down to j = 2) and height T = x^{1−o(1)}. The principal
character's zeros — i.e. the zeros of ζ — enter the same zero-density insertion as
every other character, are NOT bounded separately by unconditional exponents, and are
NOT absorbable in the shallow small-j cells that Theorem P2-1's c → 0 diagonal
demands. A Postnikov-only theorem (primitive conductor 2^i, i ≥ i₀) cannot close the
pipeline as constituted: its complement at small conductor is exactly the classical
ζ density hypothesis on the residual strip, in almost-all-short-intervals strength.

---

## 1. Where the zero-density input is CONSUMED (the exact display)

The single consumption point is **LEMMA_W13_PROOF.md §5.3–§5.4** (re-run verbatim
with piecewise b(σ) in WGEN_PIECEWISE.md §2.1). The hypothesis:

> (D_b)   N_q(T,σ) := Σ_{χ mod q} N(σ,T,χ) ≪ (qT)^{b(1−σ)} log^{A₀}(qT),  σ ≥ 1/2.
>                                                    [LEMMA_W13_PROOF.md §5.3]

is inserted into the Selberg mean-square (5.2.1) per dyadic zero-height block:

> "Split Σ_ρ in (5.2.1) dyadically: 1+|γ| ∈ [T₁, 2T₁), T₁ = 2^i ≤ x. …
>  Σ_χΣ_{ρ: T₁-block, β≥1/2} x^{2β−1}m(γ)² ≪ m(T₁)²·x·[ 𝓛∫_{1/2}^{1−η}x^{2(σ−1)}
>  N_{2^j}(2T₁,σ)dσ + x^{−1}N_{2^j}(2T₁,1/2) ], m(T₁) := min(y, x/T₁) …
>  Insert (D_b)."                                   [LEMMA_W13_PROOF.md §5.4]

WGEN_PIECEWISE.md §2.1 confirms the identical insertion for the final audited
piecewise/conditional forms (W-GEN″ / W-DH″): "per dyadic block 1+|γ| ∈ [T₁, 2T₁),
T₁ ≤ x. The insertion is under the dσ-integral, POINTWISE in σ."

**The T-regime.** The explicit formula is truncated at T = x (§5.1: "With T = x,
v ≍ x: W_χ(u) = … −Σ_{|γ_χ|≤x} I_ρ(u) + O(x^{1/4}𝓛²)"), so (D_b) is applied at
modulus q = 2^j for ALL dyadic heights T₁ ≤ x. The decisive display is the
j-uniformity identity:

> "**The j-uniformity identity:** for the dominant range T₁ ≤ x/y,
>      2^j·T₁ ≤ 2^j·x/y = x/2^s ≤ x^{1−c},    c = ϑ_s := (s log 2)/𝓛,
>  so the modulus–height product NEVER sees j: b·log(2^jT₁) − 2𝓛 ≤ −(2 − b(1−c))𝓛
>  =: −δ₀𝓛"                                        [LEMMA_W13_PROOF.md §5.4]

So: the modulus×height PRODUCT is capped at x^{1−c} per cell, but **T alone is
bounded by no power of 2^j**. The binding block is T₁ = x/y = x^{1−ϑ_s−ϑ_j}, and j
and s are INDEPENDENT cell parameters. (Blocks x/y < T₁ ≤ x also consume (D_b):
"m(T₁)² = (x/T₁)² decays faster than (2^jT₁)^{b(1−σ)} grows (b(1−σ) ≤ b/2 < 2)" —
DH-grade b is used there too.)

**The demand set includes j = O(1) with T = x^{1−o(1)}.** Theorem P2-1
(PHASE2II_BLUEPRINT.md §5.2) consumes W(c) for EVERY fixed c > 0 over cells
"2 ≤ j, s ≥ cA, j + s ≤ L", with the diagonal "Let c → 0". AUDIT_W13_1.md checks the
bottom explicitly: "j-range | 2 ≤ j (cells j ≤ 1 not in tower) | EXACT (j=2,3
boundary checked §C3)" and "**j at the bottom (j = 2, 3):** (W_c) demands j ≥ 2;
lemma delivers j ≥ 2. At j = 2 the only nonprincipal χ mod 4 is χ₋₄". At the cell
(j = 2, s = cA), the binding height is T₁ = x/2^{2+cA} = x^{1−c−o(1)}; under the
P2-1 diagonal c → 0 this is T = x^{1−o(1)} at conductor 4.

**Answer (a): genuinely for all T (up to x), independent of j.** The only cap is
2^jT ≤ x^{1−c} per fixed c, which the c → 0 diagonal erases as a uniform cap. The
OPEN_PROBLEM_9.md §2 phrase "UNIFORMLY for … all j, T ≥ 2" is an honest description
of what the pipeline consumes, not an overstatement.

## 2. How imprimitive characters and the principal character are handled

**Answer (b): the small-conductor part consumes the SAME DH-strength bound; there is
no separate unconditional treatment of it anywhere in the audited chain.**

1. Imprimitivity is handled by conductor regrouping that re-applies (D_b) at every
   level:
   > "Imprimitivity: zeros at level 2^j are zeros of the underlying primitive
   > characters; summing (D_b) over conductor levels 2^{j''} ≤ 2^j costs
   > ≤ min(j, geometric) ≪ 𝓛, absorbed into log^{A₀+1}."  [LEMMA_W13_PROOF.md §5.3]
   WGEN_PIECEWISE.md §1 carries this forward unchanged: "imprimitivity descent as in
   §5.3 of the proof file, cost ≪ 𝓛 absorbed into one extra log." The levels
   2^{j''} include j'' = 0 (χ₀) and the bounded conductors 4, 8, ….

2. The principal character is inside the count. §5.1: "For χ = χ₀: L(s,χ₀) =
   ζ(s)(1−2^{−s}); … W̃_{χ₀}(u) = −Σ_{ζ: |γ|≤x}I_ρ(u) + O(y𝓛^{−7})" — the ζ zeros
   sit in the same Σ_χ Σ_ρ of (5.2.1) with the same m(γ)² weights, counted by
   N_{2^j}(2T₁,σ) ⊇ N_ζ(σ,2T₁). What IS handled separately for ζ is only the
   zero-FREE region (§5.5, Vinogradov–Korobov, "Used for the χ₀ block only") — a
   σ-near-1 statement that does not touch the density window (1/2, 25/32).

3. Absorbability arithmetic (from the §5.4 bracket, PROVED there): the level-2^{j''}
   block at binding height T₁ = x/y contributes exp[(1−σ)(b_{j''}·log(2^{j''}T₁) −
   2𝓛)] with 2^{j''}T₁ = x^{1−ϑ_s−ϑ_j+ϑ_{j''}}. With the current unconditional
   envelope (sup b_env = 30/13 at σ = 7/10, ERDOS9_NEW_CANON §5; same value for ζ
   itself via Ingham/Guth–Maynard at σ = 7/10), the small-i part is absorbable iff
   (30/13)(1−ϑ_s−ϑ_j+ϑ_{j''}) < 2, i.e. iff ϑ_j + ϑ_s − ϑ_{j''} > 1 − 13/15 = 2/15.
   So: in DEEP or HIGH-j cells (j+s ≥ (2/15+δ)A in bits) the ζ/small-conductor slice
   IS unconditionally absorbable — but in the shallow small-j cells
   (j + s ≤ (2/15 − δ)A), which P2-1's diagonal demands for every δ, it is NOT: the
   integrand is a positive power of x. WGEN_PIECEWISE.md §0.2 states the failure
   criterion exactly:
   > "If b(σ)(1−c) − 2 > 0 anywhere with 1−σ ≥ const, the integrand is a positive
   > power of x and (CORE) fails."
   At (j=2, s=εA, σ=7/10): (30/13)(1−ε−o(1)) − 2 ≈ 4/13 > 0 — fails by ≈ x^{6/65}.

4. Sanity cross-check from the calibration section: the (j=0-like) small-j shallow
   cell is exactly the classical Selberg variance, and §2.2 records its unconditional
   frontier: "∫_{x/4}^{x}(ψ(u+y)−ψ(u)−y)²du = o(xy²), known unconditionally for
   y ≥ x^{1/6+ε} (Selberg's method + Huxley's zero density)". A window y = x^{o(1)}
   (the c → 0 cells) is precisely the almost-all-short-intervals regime whose known
   sufficient condition is ζ-DH — consistent with the arithmetic above.

## 3. Consequence (the verdict, with the forcing displays)

The conditional theorem as audited (W-DH, LEMMA_W13_PROOF.md §8.3; W-DH″,
WGEN_PIECEWISE.md §0.5 + ERDOS9_NEW_CANON §5 Pincer P1):

> "(DH-𝒲) ∀ϵ>0: Σ_{χ mod 2^j} N(σ,T,χ) ≪_ϵ (2^jT)^{(2+ϵ)(1−σ)} on 𝒲
>  ⟹ W(c) ∀c > 0 ⟹ (P2-1) Var* = o(Ā⁴x) ⟹ (E1 pipeline) d̄(E9) = 0."
>                                                  [ERDOS9_NEW_CANON.md §5]

consumes (DH-𝒲) at, in particular, q = 4 and T = x^{1−o(1)} — where
Σ_{χ mod 4} N(σ,T,χ) ≥ N_ζ(σ,T) — on the window where ζ-DH is itself open
(RECON_FAMILY_DH.md Q1.c: ζ-DH known only for σ ≥ 7/9; the window binds at
σ = 7/10). Therefore:

- **The Postnikov mechanism cannot discharge the hypothesis as consumed.** Any
  theorem of the form "DH for primitive conductor 2^i, i ≥ i₀" (Postnikov needs
  growing depth) leaves the levels j'' with 2^{j''} ≤ 2^{i₀} to be paid separately,
  and by §2.3 above those levels need b → 2 in the shallow small-j cells — i.e.
  restricted ζ-DH (plus DH for the three bounded conductors 4, 8) on σ ∈ (1/2,
  25/32), at unbounded T.
- **What a Postnikov-only proof WOULD buy:** combined with current unconditional
  exponents it closes all cells with j + s ≥ (2/15 + δ)A, i.e. it would prove W(c)
  for all c > 0 restricted to j ≥ (2/15)A-type cells and hence shrink — but not
  eliminate — the shallow small-j residue. P2-1's split (blueprint §5.2) prices the
  unclosed cells at a POSITIVE constant (c/θ-cube arithmetic), so density zero does
  not follow.
- **Exact reduced form of the program's endpoint:** #9 density zero ⟸
  [family DH at conductors 2^i, i ≥ i₀ (Postnikov-plausible)] ∧
  [ζ-DH (and cond-4/8 DH) on σ ∈ (1/2, 25/32) for all T (classical, open)].
  The second conjunct is load-bearing and is NOT a defect of bookkeeping: it is the
  classical primes-in-almost-all-short-intervals barrier at window length x^{o(1)},
  which no conductor-aspect mechanism touches.

**VERDICT: NEEDS-ZETA-DH.** The current proof program can at best reduce Erdős #9
to restricted ζ-DH (window (1/2, 25/32), all T) plus a large-conductor family DH;
it cannot COMPLETE #9 by a Postnikov-only (growing-conductor) theorem, because the
consumption step (LEMMA_W13_PROOF.md §5.4 insertion of (D_b) into (5.2.1), demanded
by P2-1 at cells 2 ≤ j = O(1), s = o(A)) applies the hypothesis at bounded conductor
and height x^{1−o(1)}, with the principal character's (= ζ's) zeros inside the count
and no separate unconditional discharge available (positive-power failure at
σ = 7/10 per WGEN_PIECEWISE §0.2).

## 4. What would change the verdict (for the record; not claimed)

If the pipeline were re-engineered so that the shallow SMALL-j cells were fed by
something other than the character-family variance — e.g. (i) a P2-1 variant whose
(REQ″) weights vanish on j ≤ (2/15)A cells (nothing in blueprint §5.2 suggests the
weights s²2^{−s} allow this: the j-sum is essentially flat), or (ii) an
unconditional treatment of Φ_{j,s} at small j by non-zero-density methods
(Mikawa/MRT absolute-value currency — §8.1 records it as untouched/open on the
comb) — then a Postnikov-only DH could suffice. No audited file contains either;
both would be new mathematics. Until then the small-conductor slice is exactly
ζ-DH, and OPEN_PROBLEM_9.md §2's "all j, T ≥ 2" must be read literally.

— READER 1, consumption-side audit complete. Files quoted, no inference from
plausibility; every display above is verbatim from the named file/section.
