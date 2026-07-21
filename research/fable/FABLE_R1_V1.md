# FABLE_R1_V1 — line-by-line proof verification of the R1 plain-phase theorem

**Task:** V1 (proof audit, fail-closed) for claimed theorem "R1" (MATH_NOTES §73):
F(X) = (log(1+4X) − 4X)/8 ∈ Z₂[[X]], Q = 2^m, A ≠ A′ odd, d = A′−A = 2^r·δ (δ odd),
C_{A,A′}(v) = Σ_{x odd mod Q} e_Q(A·F(x) − A′·F(x−v)); claims: |C| ≤ 2·2^{(m+r)/2}
for all v; off-resonance (v₂(v) ≠ r) exact vanishing when m − min(r, v₂(v)) ≥ 4;
resonance v₂(v) = r via terminal quadratic germ; sharpness at (v=0, A′=A+2^{m−2});
diagonal |C_{A,A}(v)| = Q/2 iff 2^{m−2}|v else 0 (m ≥ 4).

**Companion numerics:** `FABLE_R1_V1_check.py` (this directory) — exact integer
2-adic arithmetic for every intermediate identity below (rung identity, chart
reduction, P(x), Taylor valuations incl. the equality cases, pairing predicate,
resonant residual, terminal-lemma internals with exhaustive exact T_ℓ = 0, §71
cross-check, sharpness, diagonal). ALL CHECKS PASSED. (Theorem-level sweeps were
done independently in FABLE_R1_V2.md: 4.76M values, zero violations.)

## VERDICT: PROVED

Every labeled step (a)–(e) verifies. Two purely notational wrinkles were found
and closed (they do not change any formula's truth under the intended reading;
both repairs are proved below and machine-checked): (N1) the symbol Ψ is
overloaded by a factor 4 between (a) and (b); (N2) (a)'s display w = v/10 is
undefined for odd v, but is never used there. No mathematical gap remains.

---

## 0. Preliminaries (verified)

* F ∈ Z₂[[X]]: coefficient of X^k is (−1)^{k−1}2^{2k−3−v₂(k)}/odd(k); v₂ ≥ 0
  (k=2 term −X², k ≥ 3 terms in 8Z₂) ⟹ F = −X² + 8H₂, H₂ integral. ✓
* F′(X) = (4/(1+4X) − 4)/8 = −2X/(1+4X). ✓
* F^{(k)}(X) = (−1)^{k−1}2^{2k−3}(k−1)!(1+4X)^{−k} — true for k ≥ 2 (checked by
  induction: differentiating gives the k+1 form; k=2 matches F″ = −2(1+4X)^{−2}).
  The formula does NOT hold at k=1 (F′ has the extra numerator −2X); harmless,
  the skeleton uses it only for k ≥ 2. ✓
* Well-definedness: F(t) mod 2^m depends only on t mod 2^m for ALL t ∈ Z₂ (even
  arguments included), since v₂(F′) = 1+v₂(t) ≥ 1 and v₂(F^{(k)}/k!) ≥
  2k−3−v₂(k) ≥ 1 (k ≥ 2). So C is well-defined, including odd v where x−v is
  even. ✓ (machine-checked)
* r ≥ 1 always (A, A′ both odd ⟹ d even). Consequence used later: the resonant
  stratum v₂(v) = r always has v even.

## (a) Rung-climbing chart — VERIFIED

With F_s(X) = (log(1+2^sX) − 2^sX)/2^{2s−1} (so F = F₂), u_s = 1+2^s:

* Multiplicative identity: 1 + 2^s(1+2u_sZ) = u_s(1+2^{s+1}Z) — expand RHS:
  1+2^s+2^{s+1}Z(1+2^s). Exact. ✓
* Log addition law ⟹ log(1+2^s(1+2u_sZ)) = log u_s + log(1+2^{s+1}Z).
  Substituting log(1+2^{s+1}Z) = 2^{2s+1}F_{s+1}(Z) + 2^{s+1}Z and dividing by
  2^{2s−1}:
  F_s(1+2u_sZ) = c_s + 4F_{s+1}(Z) + 2^{s+1}(1−u_s)Z/2^{2s−1} = c_s − 4Z + 4F_{s+1}(Z),
  using 1−u_s = −2^s. c_s = F_s(1) consistent at Z=0 (F_{s+1}(0)=0). ✓
  (machine-checked s = 2..5 at 40-bit precision.)
* Specialization s=2 (u₂=5, x = 1+10z, z mod 2^{m−1} ↔ x odd mod 2^m, since 10 =
  2·unit): A·F(x) − A′·F(x−v) = K + 4Ψ(z), K = −d·c₂ − 4A′w,
  Ψ(z) = A·F₃(z) − A′·F₃(z−w) + d·z, w = v/10 — **valid for even v** (w =
  (v/2)·5^{−1} ∈ Z₂). ✓ (machine-checked)
* Halving: the phase mod 2^m is invariant under z ↦ z+2^{m−2} (v₂(dφ̃/dz) =
  min(r,s)+2 ≥ 2 plus Taylor control below), so
  C = 2ω·Σ_{z mod 2^{m−2}} e_{2^{m−2}}(Ψ(z)), |ω| = 1. ✓ (machine-checked)

**(N2)** For v odd, w = v/10 ∉ Z₂ and this display is undefined. Not a gap:
v odd ⟹ s = 0 < 1 ≤ r ⟹ off-resonance, and step (b) below runs at modulus 2^m
in the z-chart without ever dividing v by 10 (it needs only U = 1+4x,
W = U−4v). Resonance (the only consumer of Ψ/F₃/w) always has v even. Verified:
the pairing predicate and exact vanishing were machine-checked on odd-v tuples.

## (b) Off-resonance exact vanishing — VERIFIED

* Stationary numerator: φ′(x) = A F′(x) − A′F′(x−v) = 2P(x)/(UW) with U = 1+4x,
  W = 1+4(x−v) (both units, for every v incl. odd), and independently derived
  P(x) = 4dx² + d(1−4v)x − A′v — exact match with the claim, including the
  (1−4v) sign. Term valuations (r+2, r, s): exact (x odd, 1−4v odd, A′ odd). ✓
  (machine-checked via high-precision finite differences)
* Off-resonance r ≠ s: v₂(P) = min(r,s) =: t exactly, UNIFORMLY in odd x
  (s < r: the A′v term dominates alone; s > r: the d(1−4v)x term dominates
  alone; the r+2 term never interferes). In the z-chart (x = 1+10z, mod-2^m
  phase φ̃(z) := A F(1+10z) − A′F(1+10z−v)): v₂(φ̃′) = v₂(10·φ′) = t+2, exactly
  as claimed ("derivative has exact valuation min(r,s)+2 in the z-chart"). ✓
* All-orders Taylor bound: for k ≥ 2,
  φ̃^{(k)}/k! = 10^k·(−1)^{k−1}(2^{2k−3}/k)·[A U^{−k} − A′W^{−k}], so
  v₂(φ̃^{(k)}/k!) = 3k−3−v₂(k) + v₂(A W^k − A′U^k), and with U−W = 4v:
  A W^k − A′U^k = −dU^k + A[(U−4v)^k − U^k], giving
  v₂(A W^k − A′U^k) ≥ min(r, s+2+v₂(k)) ≥ t
  (binomial tail j ≥ 2 controlled by Kummer: v₂(C(k,j)) ≥ v₂(k)−v₂(j) and
  (j−1)(s+2) ≥ v₂(j)). Hence **v₂(φ̃^{(k)}/k!) ≥ t + 3k − 3 − v₂(k), exactly
  the claimed bound.** ✓ (machine-checked, 4000 random tuples, k = 2..9)
  - **k=2 boundary (task-flagged):** for s > r the bound is EXACT:
    v₂(AW² − A′U²) = v₂(−dU² + A(−8Uv+16v²)) = r = t (367 exact-equality
    instances observed), so v₂(φ̃″/2) = t+2 with equality. At m−t = 4 the
    pairing term h²φ̃″/2 then has valuation exactly 2(m−t−3) + t + 2 = m: still
    ≡ 0 (mod 2^m), with zero room to spare. The boundary case survives — but
    only because the needed inequality is ≥ m, not > m.
* Pairing: h = 2^{m−t−3} (a legal nonzero shift of z mod 2^{m−1} since
  0 ≤ m−t−3 ≤ m−2 when m−t ≥ 4). Then
  φ̃(z+h) − φ̃(z) = hφ̃′(z) + Σ_{k≥2} h^kφ̃^{(k)}/k!, with
  v₂(hφ̃′) = (m−t−3)+(t+2) = m−1 exactly (odd cofactor, uniformly in z) and
  v₂(h^kφ̃^{(k)}/k!) ≥ m + (k−1)(m−t) − 3 − v₂(k) ≥ m for all k ≥ 2 when
  m−t ≥ 4 (k=2 is the equality case above; k ≥ 3 has slack 4k−7−v₂(k) > 0).
  So e_Q(φ̃(z+h)) = −e_Q(φ̃(z)) for every z, and 2C = Σ_z e(φ̃(z))(1 + e(Δ)) = 0:
  **C = 0 exactly for r ≠ s, m − min(r,s) ≥ 4.** ✓ (machine-checked: predicate
  ≡ 2^{m−1} for all z on 60 tuples incl. odd v, plus exact-cyclotomic C = 0)
* Trivial-bound absorption for m − min(r,s) ≤ 3: if min = s < r then r ≥ m−2 and
  2·2^{(m+r)/2} ≥ 2^m > 2^{m−1}; if min = r then r ≥ m−3 and 2·2^{(m+r)/2} ≥
  2^{m−1/2} > 2^{m−1} = |C|_max. ✓

**(N1) Normalization note (the one literal-reading defect, repaired):** (b)'s
Taylor bound and h are stated for the mod-2^m z-chart phase φ̃ (consistent with
its own "derivative valuation min(r,s)+2" and with the hint U−W = 4v), while
(a)'s Ψ is φ̃/4 at modulus 2^{m−2}. For (a)'s Ψ the same bound reads
t+3k−5−v₂(k) (shift by v₂(4) = 2), the derivative valuation is t, and the SAME
h = 2^{m−t−3} = 2^{(m−2)−t−1} closes the SAME argument at modulus 2^{m−2}. Both
normalizations were verified; the factor-4 bookkeeping is consistent either
way. If one (mis)applies the printed bound t+3k−3−v₂(k) to (a)'s mod-2^{m−2} Ψ
it is false (k=2, s>r has exact valuation t, not t+2) — flagged so no future
consumer trips on it.

## (c) Resonance parity and residual — VERIFIED

s = r, v = 2^rη (η odd), always v even since r ≥ 1, so w = v/10 = 2^{r−1}η₅,
η₅ = η·5^{−1} odd. With F₃ = −Z² + 16G (G integral; F₃ coefficients
(−1)^{k−1}2^{3k−5−v₂(k)}/odd(k), k ≥ 3 terms in 16Z₂ — checked):

Ψ(z) = dz² + (d − 2A′w)z + A′w² + 16[A·G(z) − A′·G(z−w)].

* Parity: d − 2A′w = 2^r(δ − A′η₅), and δ − A′η₅ is even because δ, A′, η₅ are
  all odd (the skeleton's "δ − A′η even" — same parity statement, since η and
  η₅ = η/5 have equal parity). Sign conventions checked: d = A′−A, the −2A′wz
  cross-term comes from +A′(z−w)². ✓ (machine-checked: η₅ odd, δ−A′η₅ even, and
  the full residual congruence on 194 tuples)
* 16-term: A·G(z) − A′·G(z−w) = A[G(z) − G(z−w)] − d·G(z−w) has valuation
  ≥ min(v₂(w), r) = r−1, so 16[·] = 2^{r+3}·R̃(z) with R̃ an INTEGRAL series
  (both pieces divisible: G(z)−G(z−w) ∈ w·Z₂[[z]], d·G ∈ 2^rZ₂[[z]]). Hence
  Ψ(z) − const = 2^r[δz² + 2b₀z + 8R̃(z)], δ odd, b₀ = (δ−A′η₅)/2 ∈ Z₂,
  R̃ integral — exactly the claimed residual (8R form). ✓
* Reduction: e_{2^{m−2}}(Ψ) = ω″·e_{2^n}(δz² + 2b₀z + 8R̃(z)), n = m−2−r, and
  the reduced phase depends only on z mod 2^n (checked), so
  |C| = 2·2^r·|Σ_{z mod 2^n} e_{2^n}(g)|.

## (d) Terminal lemma — VERIFIED (both valuation computations + pairing)

Claim: f = az² + 2bz + 4R(z), a odd, R integral ⟹ |Σ_{z mod 2^n} e_{2^n}(f)| ≤
2^{(n+1)/2}.

* Well-defined mod 2^n ✓. |S|² = Σ_ℓ T_ℓ, T_ℓ = Σ_y e(f(y+ℓ)−f(y)).
* Double-difference divisibility: Δ_kΔ_ℓR ∈ kℓZ₂ for any integral
  polynomial/convergent series — proof: Δ_ℓ(z^j) ∈ ℓ·Z₂[z] (binomial), so
  Δ_ℓR = ℓ·R₁ with R₁ integral, then Δ_kΔ_ℓR = ℓ·Δ_kR₁ ∈ kℓZ₂[z]; pass to the
  limit for series. ✓ (This is the step that makes the lemma robust to
  arbitrary R — verified exhaustively below.)
* For q = v₂(ℓ) ≤ n−2, k = 2^{n−q−2} (legal: n−q−2 ≥ 0):
  Δ_kΔ_ℓf = 2akℓ + 4Δ_kΔ_ℓR.
  - Quadratic part: 2akℓ = 2^{n−1}·aλ (λ = ℓ/2^q odd): valuation EXACTLY n−1,
    odd quotient, constant in y. ✓
  - Remainder: 4Δ_kΔ_ℓR ∈ 4kℓZ₂, v₂(4kℓ) = n ⟹ ≡ 0 (mod 2^n). ✓
    [The skeleton's "8Δ_kΔ_ℓR divisible by 8kℓ of valuation n+1" is the same
    computation in the 8R normalization delivered by (c); v₂(8kℓ) = n+1 ✓.
    With the lemma's own 4R the remainder has valuation n, which is all that
    is needed. Both statements true; constants consistent.]
  - Hence T_ℓ(shifted by k) = −T_ℓ ⟹ T_ℓ = 0 for ALL ℓ with q ≤ n−2.
    (Machine-checked EXHAUSTIVELY: all ℓ, all y, exact cyclotomic arithmetic,
    n = 4..7, 160 random f — zero nonzero T_ℓ.)
* Assembly: |S|² = T_0 + T_{2^{n−1}} ≤ 2^n + 2^n ⟹ |S| ≤ 2^{(n+1)/2}. ✓
  (n ≤ 1 degenerate cases trivially fine.)

## (e) Assembly constants — VERIFIED (with boundary bookkeeping)

* Resonance: |C| = 2·2^r·|terminal sum| ≤ 2·2^r·2^{(m−1−r)/2} = √2·2^{(m+r)/2}
  ≤ 2·2^{(m+r)/2}. (The proof actually yields constant √2 on the resonant
  stratum; V2's measured resonant maximum is exactly √2·2^{(m+r)/2} — the
  proof's constant is attained, a strong internal consistency signal.)
* Boundary cases r ≥ m−2 (n ≤ 0) and shallow off-resonance m−min(r,s) ≤ 3: the
  trivial bound 2^{m−1} is ≤ 2·2^{(m+r)/2} in every such case (checked case by
  case in (b) above and for r ∈ {m−2, m−1} directly). ✓
* Overall: |C| ≤ 2·2^{(m+r)/2} for ALL v. ✓

## Sharpness (v = 0, A′ = A+2^{m−2}) — VERIFIED

d = 2^{m−2}, r = m−2 (so 2^{(m+r)/2} = 2^{m−1} = Q/2). C = Σ_{x odd}
e_Q(−2^{m−2}F(x)) = Σ e₄(−F(x)); −F(x) = x² − 8H₂ ≡ 1 (mod 8) for x odd, so
every term equals e₄(1) = i and |C| = Q/2 EXACTLY. In Ψ-language (task-flagged):
Ψ = d(z − F₃(z)) ≡ 0 (mod 2^{m−2}) since v₂(d) = m−2 — the variable part
vanishes identically at the working modulus, all 2^{m−2} terms align. ✓
(machine-checked m = 4..10: all Q/2 phases coincide.) Since the vanishing
threshold m−r ≥ 4 is missed (m−r = 2), no contradiction with (b); the exponent
(m+r)/2 is attained ⟹ θ = 1/2 optimal. ✓

## Diagonal spectrum — VERIFIED

A′ = A (d = 0): phase derivative = 2A(−v)/(UW)·(unit analysis): P = −Av,
v₂ = s exact.
* 2^{m−2} | v: v = 0 trivially C = Q/2; v₂(v) = m−2: phase ≡ A·vF′(x) ≡
  2^{m−1}·odd (mod 2^m) for every odd x ⟹ C = −Q/2; v₂(v) = m−1: phase ≡ 0 ⟹
  C = Q/2. |C| = Q/2. ✓
* s ≤ m−3: pairing with h = 2^{m−s−3} closes with MORE room than the cross case
  (the d-term is absent, so v₂(AW^k − AU^k) ≥ s+2+v₂(k); requirement
  (k−1)(m−s) ≥ 1) — C = 0 for all m−s ≥ 3, covering the claim. ✓
  (machine-checked exactly, m = 4..9, every stratum.)

## Cross-checks against 5-fold-verified prior facts — CONSISTENT

* §71 window (stratum v₂(v) = r+1, off-resonance for R1): C = 0 for m−r ≥ 4 —
  identical to (b) with min(r, r+1) = r. Shallow exact values reproduced
  machine-exactly here (depths 1, 2, 3: −2^r, 2^{r+1}e₄(δ), −2^{r+2}e₈(δ), the
  last equal to −2^{r+2}e₈(δ−4A′η) since η = v/2^r is even on this stratum —
  same convention resolution as V2's footnote). NO inconsistency ⟹ no REFUTED
  trigger. ✓
* Model theorem (|·| ≤ 8·2^{(N+ρ)/2} on v₂(v) = ρ+1): different phase H,
  no contradiction; R1's stronger constant on the plain phase is expected
  (the −X² leg dominates — cf. §71(2)).

## Summary of findings

| Step | Status | Notes |
|------|--------|-------|
| (a) rung identity | PROVED | derived from log addition law; machine-checked s=2..5 |
| (a) chart/halving display | PROVED for even v | (N2): w=v/10 undefined for odd v; never needed (odd v ⟹ off-resonance; (b) runs w-free) |
| (b) P(x), valuations | PROVED | independent re-derivation matches exactly |
| (b) Taylor bound | PROVED for the mod-2^m phase | (N1): false if misread at modulus 2^{m−2} (off by v₂(4)); k=2, s>r is an exact-equality case |
| (b) pairing, m−t ≥ 4 | PROVED | k=2 boundary at m−t=4 holds with zero slack |
| (c) parity + residual | PROVED | δ−A′η₅ even; residual 2^r(δz²+2b₀z+8R̃), R̃ integral |
| (d) terminal lemma | PROVED | both valuations exact as claimed; Δ_kΔ_ℓR ∈ kℓZ₂ proved; exhaustive T_ℓ=0 |
| (e) assembly | PROVED | resonant constant is √2 (< 2 claimed); boundaries absorbed |
| sharpness | PROVED | all terms align; exponent attained |
| diagonal | PROVED | Q/2 iff 2^{m−2}|v, else 0 (holds already for m−s ≥ 3) |

**FINAL: PROVED.** The theorem |C_{A,A′}(v)| ≤ 2·2^{(m+r)/2} (uniform in v,
sharp at θ = 1/2, with the stated strata and corrected diagonal) is fully
established by the skeleton once (N1)/(N2) are read as intended; on the
resonant stratum the proof in fact yields the better constant √2, matched
exactly by V2's measured extremes.
