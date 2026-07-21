# FABLE_R1_VERDICT — fail-closed adjudication of the R1 plain-phase correlation theorem
(2026-07-18, adjudicator pass over FABLE_R1_V1.md + FABLE_R1_V2.md. Rule: PROVED requires
V1 clean AND V2 with zero violations; any inconsistency with the 5-fold-verified §71 window
= REFUTED. External claim, verified fail-closed — nothing trusted from the source.)

## Headline

**VERDICT: PROVED.** The R1 theorem is banked:

**Theorem (plain-phase uniform square-root, C = √2 on resonance, ≤ 2 globally).**
Let F(X) = (log(1+4X) − 4X)/8 ∈ Z₂[[X]] (= −X² + 8H₂, plain dyadic Postnikov phase),
Q = 2^m, A ≠ A′ odd, d = A′−A = 2^r·δ (δ odd, r ≥ 1), s = v₂(v),
C_{A,A′}(v) = Σ_{x odd mod Q} e_Q(A·F(x) − A′·F(x−v)). Then, uniformly in v:

  |C_{A,A′}(v)| ≤ 2·2^{(m+r)/2},

with the refined strata all established:
- **Off-resonance (s ≠ r, incl. v = 0 and v odd):** C = 0 exactly whenever
  m − min(r, s) ≥ 4; the shallow corner m − min ≤ 3 is absorbed by the trivial bound.
- **Resonance (s = r, the true resonant stratum):** |C| ≤ √2·2^{(m+r)/2} — the proof
  yields constant √2, strictly better than the claimed 2, and V2's measured resonant
  extreme is exactly √2 (proof constant attained; strong interlock).
- **Sharpness:** v = 0, A′ = A+2^{m−2} gives |C| = Q/2 = 2^{(m+r)/2} exactly ⟹ the
  exponent θ = 1/2 is optimal.
- **Diagonal (A′ = A):** |C_{A,A}(v)| = Q/2 iff 2^{m−2}|v, else 0 (m ≥ 4; the vanishing
  in fact holds already for m − s ≥ 3).

## 1. Why PROVED (both gates pass)

**V1 gate (proof audit) — CLEAN.** FABLE_R1_V1.md verifies every skeleton step
line-by-line, machine-guarded by FABLE_R1_V1_check.py (exact 2-adic integer arithmetic +
exact cyclotomic zero-checks, ALL PASSED):
- (a) rung identity F_s(1+2u_sZ) = c_s − 4Z + 4F_{s+1}(Z) derived from the multiplicative
  identity 1+2^s(1+2u_sZ) = u_s(1+2^{s+1}Z) and the log addition law; chart reduction
  C = 2ω·Σ e_{2^{m−2}}(Ψ) for even v.
- (b) P(x) = 4dx² + d(1−4v)x − A′v independently re-derived, exact match; term
  valuations (r+2, r, s) exact and uniform in odd x; all-orders Taylor bound
  v₂(φ̃^{(k)}/k!) ≥ t+3k−3−v₂(k) proved (Kummer + U−W = 4v); the k = 2 boundary at
  m−t = 4 holds with exact equality (zero slack — checked, survives); pairing
  h = 2^{m−t−3} gives C = 0 exactly for r ≠ s, m − min ≥ 4, including odd v.
- (c) resonance parity δ − A′η₅ even (all three odd); residual Ψ − const =
  2^r(δz² + 2b₀z + 8R̃), R̃ proved integral.
- (d) terminal lemma |Σ_{z mod 2^n} e_{2^n}(az²+2bz+4R)| ≤ 2^{(n+1)/2} (a odd,
  R integral): both valuation computations verified (2akℓ = 2^{n−1}·odd exactly;
  remainder valuation ≥ n), Δ_kΔ_ℓR ∈ kℓZ₂ proved for integral series, T_ℓ = 0
  confirmed exhaustively-exactly.
- (e) assembly: resonant constant √2, boundary cases (r ≥ m−2, shallow corner)
  absorbed; sharpness and diagonal proved.

Two defects found — both NOTATIONAL, both repaired with proof, neither a math gap:
- **(N1)** the printed Taylor bound t+3k−3−v₂(k) is stated for the mod-2^m z-chart
  phase; applied literally to (a)'s mod-2^{m−2} Ψ it is off by v₂(4) = 2 (and false at
  k = 2, s > r, where the valuation is exactly t). Flagged so no future consumer trips.
- **(N2)** (a)'s w = v/10 is undefined for odd v; harmless — odd v is off-resonance
  (r ≥ 1 always) and (b)'s pairing runs w-free at modulus 2^m.

**V2 gate (numerics) — ZERO VIOLATIONS.** FABLE_R1_V2.md / FABLE_R1_V2_check.py
(exact integer 2-adic series mod 2^{m+6}, triply validated; FFT validated against direct
sums): 4,764,435 exactly-computed correlation values.
- Exhaustive m = 3..8 (all 21,588 ordered odd pairs, ALL v): max |C|/2^{(m+r)/2} = √2;
  off-resonance exact vanishing holds in all 3,954,683 claimed-zero instances (max float
  residual 5.2·10⁻¹¹); nonzero mass sits only at s = r and the shallow corner.
- Stratified m = 10..18 (every r, every depth class, full shallow corner, 14,643 direct
  sums): same, zero violations.
- Diagonal confirmed exhaustively m = 4..8, spot-checked to m = 18. Sharpness confirmed
  to m = 18 (ratio exactly 1).

**REFUTED trigger — DID NOT FIRE.** The mandatory cross-check stratum v₂(v) = r+1
(off-resonance for R1) reproduces the 5-fold-verified §71 window table machine-exactly,
2,832/2,832: C = 0 for m−r ≥ 4; −2^r, 2^{r+1}e₄(δ), −2^{r+2}e₈(δ−4A′η) at depths
1, 2, 3. Convention pinned by data: η = v/2^r (even on that stratum, so
4A′η ≡ 0 mod 8 and the depth-3 entry equals §71's −2^{r+2}e₈(δ)); the alternative
η = v/2^{r+1} fits 0/2,030 values. Both legs resolved this identically and
independently. The model theorem (8·2^{(N+ρ)/2} on v₂(v) = ρ+1, phase H) is a
different phase; no contradiction.

## 2. Ledger notes (bank these with the theorem)

- **True constants:** resonant stratum √2 (proved AND attained); global empirical
  extreme √2 across all 4.76M values; the claimed 2 has constant-level slack only.
  The exponent (m+r)/2 is exactly attained (sharpness configuration) — θ = 1/2 optimal.
- **Convention lock:** in all future transcriptions of the depth-3 shallow value,
  η = v/2^ρ (claim-(c) convention), NOT v/2^{ρ+1}.
- **(N1) hazard:** the Taylor bound is normalization-sensitive (mod-2^m phase vs
  mod-2^{m−2} Ψ differ by v₂(4) = 2); the k = 2, s > r case is exact-equality.
- Caveats: exhaustive numerics only m ≤ 8 (m = 10..18 sampled but stratum-complete);
  hand-proof machine-guarded but not Lean-formalized.

## 3. Scope discipline — what this does NOT buy (per FABLE_TIED_VERDICT.md)

This theorem concerns the **PLAIN-phase complete correlation** C_{A,A′}(v) — a complete,
untwisted sum over all odd x mod 2^m. The pipeline's hard object is different:

- **(T1-twist)** the incomplete-window/twisted block: decomposing the physical carrier
  interval I (|I| = F inside modulus 2^L, F ≤ 2^L ≤ F²) into complete balls generates
  an additive-twist family e(ξx); R1 has no twist parameter. The twist-uniform
  extension remains the open interface (numerically supported, not proved).
- **Kernel identification remains OPEN:** the post-ι-quotient reciprocal-type kernel has
  not been identified with R1's object; the T1-ledger question (log ledger, quintic
  gap 4, vs L-4 σ-ledger, gap 2) and T1-depth const-tracking (ρ = r + O(1),
  v₂(v_loc) = ρ+1 through the renorm) are undischarged.
- **Zero-density transference remains OPEN:** no transfer of this pointwise bound into
  the zero-density/consumer chain is claimed here; per the tied adjudication, transfer
  returned MISMATCH and the consumer MATCH is conditional. Nothing in this verdict
  moves any dial.

R1 strengthens the model layer (plain phase, uniform in v, better constant, full
stratum classification incl. corrected diagonal) and gives the T1-twist attack a
sharper template — but kernel identification and transference are the interfaces that
must land before this bound acts in the pipeline.

**FINAL: PROVED** (plain-phase theorem banked; transfer interfaces explicitly open).
