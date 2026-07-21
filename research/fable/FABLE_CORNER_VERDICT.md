# FABLE CORNER — FINAL VERDICT (reconciliation of R1 + R2)
(2026-07-18. Reconciler pass. Inputs: FABLE_CORNER_R1.md (consumption side),
FABLE_CORNER_R2.md (statement side). Every load-bearing quote below was
re-verified against the source files by the reconciler, not inherited.)

## VERDICT: NEEDS-ZETA-DH

Both independent readers returned NEEDS-ZETA-DH, and every decisive display
each cited checks out verbatim. The current proof program CANNOT complete
Erdős #9 by the Postnikov mechanism alone. As audited, it reduces #9 to

    [family DH at large 2-power conductor (Postnikov-reachable)]
        AND
    [restricted ζ-DH + fixed-small-conductor DH on the residual window].

## 1. The regime where DH is actually consumed (verified)

Sole entry point of the zero-density input: LEMMA_W13_PROOF.md §5.3–§5.4
(re-run for the audited piecewise forms in WGEN_PIECEWISE.md). §5.3:

    (D_b)   N_q(T,σ) := Σ_{χ mod q} N(σ,T,χ) ≪ (qT)^{b(1−σ)} log^{A₀}(qT),  σ ≥ 1/2.

§5.4 inserts (D_b) into the Selberg mean square (5.2.1) over ALL dyadic
zero-height blocks T₁ = 2^i ≤ x (explicit-formula truncation T = x, §5.1),
with the binding block T₁ = x/y. The only cap is on the PRODUCT — verified
verbatim:

> "**The j-uniformity identity:** for the dominant range T₁ ≤ x/y,
>     2^j·T₁ ≤ 2^j·x/y = x/2^s ≤ x^{1−c},    c = ϑ_s := (s log 2)/𝓛 ≥ 1/3,
> so the modulus–height product NEVER sees j: b·log(2^jT₁) − 2𝓛 ≤ −(2 − b(1−c))𝓛 =: −δ₀𝓛"
> [LEMMA_W13_PROOF.md §5.4]

T is bounded by a power of x only, never by a power of 2^j. The tower runs
from j = 2 up ("2 ≤ j, j+s ≤ θA, 2^s ≥ x^c", W13_CONSOLIDATION.md; bottom
cells j = 2, 3 explicitly verified in AUDIT_W13_1.md). And the demand side
forces c → 0 — verified verbatim:

> "no fixed-c lemma closes the requirement; the family {W_c : c > 0} does."
> [PHASE2II_BLUEPRINT.md §5.3; the c → 0 diagonal is §5.2, Theorem P2-1]

Hence at fixed small j the hypothesis is consumed at T₁ = x^{1−c}/2^j with
c → 0, i.e. at conductor O(1) and height x^{1−o(1)}. The stated uniformity
"all j, T ≥ 2" (OPEN_PROBLEM_9.md §2) is genuinely used, not an
over-statement: the ζ-containing slice (small conductor, large T) is inside
what the pipeline consumes.

## 2. Imprimitive characters and the principal character (verified)

No separate small-conductor treatment exists anywhere in the audited chain:

- §5.3 regroups by primitive level but charges EVERY level with the same
  exponent b: "Imprimitivity: zeros at level 2^j are zeros of the underlying
  primitive characters; summing (D_b) over conductor levels 2^{j''} ≤ 2^j
  costs ≤ min(j, geometric) ≪ 𝓛, absorbed into log^{A₀+1}." [verified]
- §5.1 keeps ζ's zeros inside the counted family: "For χ = χ₀:
  L(s,χ₀) = ζ(s)(1−2^{−s}); … W̃_{χ₀}(u) = −Σ_{ζ: |γ|≤x} I_ρ(u) + O(y𝓛^{−7})."
  [verified] Only χ₀'s MAIN term (§4.3) and the zero-FREE region (§5.5,
  Vinogradov–Korobov, σ near 1) are handled separately — the density window
  σ ∈ (1/2, 25/32) is not.

Absorbability with current unconditional exponents: (D_b) with the current
envelope peak b₀ = 30/13 (at σ = 7/10) needs δ₀ = 2 − b₀(1−c) > 0, i.e.
c > 1 − 2/b₀ = 2/15 — exactly the banked unconditional dial, verified
verbatim: "**The dial (unconditional): W(c) for every fixed c > 2/15 —
AUDITED.**" [ERDOS9_NEW_CANON.md line 226]. So the small-conductor slice IS
absorbable in all cells with c ≥ 2/15 + δ, but P2-1's mandatory c → 0
diagonal demands precisely the shallow cells below that line, where the
integrand becomes a positive power of x — verified: "If b(σ)(1−c) − 2 > 0
anywhere with 1−σ ≥ const, the integrand is a positive power of x and (CORE)
fails." [WGEN_PIECEWISE.md §0.2]. The small-conductor part is therefore the
BINDING obstruction, not an absorbable error.

Independent corroboration (R2, verified): where the family DH IS proved
(σ ≥ 25/32, Theorem FB-2), the small-conductor/principal part is discharged
by cited ζ theorems, and THEOREM_FB2.md §7 names the window edge "Bourgain's
25/32 barrier" with the family's extra dials "none available at ζ" — at low
j the family problem degenerates to the open ζ problem. Internal calibration
witness (R2): MATH_NOTES.md — at j = 0 the same threshold machinery
"reproduces the classical Selberg–Huxley x^{1/6+ε} exactly"; its c → 0 limit
is the classical almost-all-short-intervals problem, i.e. ζ-DH-strength.

## 3. The minimal restricted ζ-DH the program reduces #9 to

Fix the constant i₀ from the Postnikov mechanism (smallest conductor depth
the large-conductor proof covers). The residue the pipeline still needs is:

    (ζ-DH-𝒲)  For every ε > 0:  N(σ, T, ζ) ≪_ε T^{(2+ε)(1−σ)}
               uniformly for σ ∈ (1/2, 25/32) and all T ≥ 2,
    together with the identical bound for each of the FINITELY many fixed
    primitive characters of conductor 2^i, 2 ≤ i < i₀ (χ mod 4, 8, …).

(Window per OPEN_PROBLEM_9.md §2; ERDOS9_NEW_CANON.md Pincer P1 states the
slightly larger (1/2, 21/26) — the discrepancy is a bookkeeping refinement
via FB-2 and does not affect the verdict; binding point σ = 7/10 in either.)
This is open below Bourgain's 25/32; known for σ ≥ 25/32. Any b < 30/13 at
σ = 7/10 for ζ alone moves the dial c* = 1 − 2/b below 2/15 and shrinks the
unclosed corner, but P2-1 prices every fixed c at a positive constant, not
o(1): completion requires b → 2 at bounded conductor.

## 4. What this means for the completion chain

- The conditional theorem (DH-𝒲 ⟹ d̄(E9) = 0) is honestly stated and audited;
  no misstatement found by either reader or by this reconciliation.
- A Postnikov-only theorem (primitive conductor 2^i, i ≥ i₀) would be real
  partial progress: it closes every cell with ϑ_j + ϑ_s ≥ 2/15 + δ, leaving
  only the shallow small-j corner — but that corner carries a Θ(1) share of
  the P2-1 budget, so #9 does not follow.
- Escape routes would be new mathematics, not audit corrections: either
  (i) re-engineer the variance pipeline so the shallow small-j cells are
  never needed (no audited file contains such a variant), or (ii) lower the
  unconditional envelope below 30/13 at σ = 7/10 (Summit 1) — which attacks
  the ζ-slice and the family slice simultaneously, since the consumption is
  envelope-form and conductor-indifferent.

## 5. Reconciliation notes

R1 and R2 agree on verdict, regime, entry display, and imprimitive handling;
their differences are presentational only (R1 prices the shallow-cell
failure, e.g. loss ≈ x^{6/65} at (j=2, s=εA, σ=7/10); R2 supplies the
statement-site census and the FB-2/ζ-barrier corroboration). One minor
window discrepancy (25/32 vs 21/26) noted in §3; fail-closed, the verdict is
identical under either window. No quote failed verification.
