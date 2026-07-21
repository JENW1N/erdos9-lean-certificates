# FABLE_ASM_W1 — fail-closed verification of the §75 assembly mathematics
(2026-07-19, task W1; audit of the two external windows' assembly claims as summarized in
MATH_NOTES.md §75. Grading: PROVED (rederived) / EXACT (arithmetic recomputed) /
GAP-IN-AUDIT-TRAIL (premise not reconstructable from available material) / REFUTED.
The windows' full texts are NOT in the workspace; only the §75 spec. Everything below is
rederived or recomputed from the stated definitions; exact-fraction and numeric checks run
in scratchpad (all assertions pass).)

## Headline

**Every recomputable component VERIFIES, most of them exactly; the window-2 route to
b = 2 for all θ < 1 (given P′_tw + DET-GRAM) is fully reconstructed and PROVED-conditional;
the naive-depth-density REFUTATION is confirmed with an explicit adversarial W.
Two audit-trail gaps remain (they do NOT touch the consumed θ = 1/2 headline):
(G1) window 1's handling of class-II blocks of length M ∈ (X^{1/2}, X^θ) for θ ∈ (1/2, 1) —
its own θ-table premise; (G2) the standalone restricted-conductor formula
b_partial = max(2, b₀/(1+κ)) needs the complement to be dominated by the minimal-conductor
piece — intermediate conductors just below the floor are not controlled by the stated
ingredients (moot inside (DH-pow), which conductor-restricts the family from the start).
Overall: GAP (fail-closed on G1/G2), with the master chain at θ = 1/2 clean.**

Notation. Q = 2^j ≍ q the modulus; characters ↔ Postnikov parameters A (odd);
W = {(A_i, t_i)} a 1-separated large-value set, |W| = R; family capacity X ≍ qT;
v_{ij} = v₂(A_i − A_j); detector polynomial length M, values V (normalized V = M^σ);
θ = kernel depth-loss exponent from P′_tw: |C∘_{A,A′}(v;h)| ≪ Q^{1/2+ε} 2^{θ v₂(A−A′)}.

## (a) Depth-energy lemma — PROVED (both forms), sharp, constant verified

**Capacity bound (the deterministic replacement for naive density).** For fixed i,
the points j with A_j ≡ A_i (mod 2^r), A_j ≠ A_i, live on ≤ q·2^{−r} characters ×
≤ (T+1) 1-separated t-slots each, so
  E_{≥r} := #{(i,j): i≠j, v_{ij} ≥ r} ≤ R · min(R, C·X·2^{−r}).
No distributional assumption on W — this is a counting bound on the ambient family,
which is the whole point of the repair. (For r > j − O(1) the class contains no
distinct character, E_{≥r} = 0; the bound remains valid.)

**Global form.** Abel summation: S_θ(W) = Σ_{A_i≠A_j} 2^{θv_{ij}} =
E_{≥0} + (1 − 2^{−θ}) Σ_{r≥1} 2^{θr} E_{≥r}. Split at 2^{r₀} ≍ X/R:
  r ≤ r₀: Σ 2^{θr} R² ≪ R²(X/R)^θ = X^θ R^{2−θ};
  r > r₀: RX Σ_{r>r₀} 2^{−(1−θ)r} ≤ RX · 2^{−(1−θ)r₀}/(1 − 2^{θ−1}) ≍ C_θ X^θ R^{2−θ}.
So S_θ ≪_θ X^θ R^{2−θ} with C_θ = 1/(1 − 2^{θ−1}) — exactly window 2's constant. ✓
Valid for all θ ∈ (0,1); degrades only logarithmically at θ = 1 (absorbed in X^ε).

**Sharpness.** W concentrated in one class mod 2^{r₀}, 2^{r₀} = X/R (feasible: class
capacity = X·2^{−r₀} = R exactly): every pair has v ≥ r₀, S_θ ≥ R(R−1)·2^{θr₀} ≍
X^θ R^{2−θ}. Sharp up to constants. Numeric stress test (300 random adversarial W,
j ≤ 9, θ ∈ {1/3,1/2,2/3,4/5}): max S_θ/(X^θ R^{2−θ}) = 2.2 — O(1), bound holds, order attained.

**Per-interval form.** On an interval of length U the capacity is Q_I ≍ q(1+U); the same
argument gives S_θ ≪ C_θ Q_I^θ R_I^{2−θ}, and since R_I ≤ Q_I (capacity),
Q_I^θ R_I^{2−θ} = R_I Q_I (R_I/Q_I)^{1−θ} ≤ R_I Q_I. Hence S_θ ≪ C_θ R_I Q_I — the
stated product form, **linear in R_I**. This linearization (available only per-interval,
where R_I ≤ Q_I) is what powers window 2's all-θ result; verified. ✓

## (b) Local-to-global three-case subdivision — PROVED

Given R_I ≪ X^ε M²V^{−2} on intervals of length U₀ = max(1, V²/q), T ≍ X/q:
1. **X ≤ V²** (equivalently U₀ ≥ T): one interval, R ≪ X^ε M²V^{−2}. First term. ✓
2. **q ≤ V² ≤ X**: U₀ = V²/q, L ≍ T/U₀ = X/V², R ≪ X^ε (X/V²) M²V^{−2} = X^ε X M²V^{−4}. ✓
3. **V² ≤ q**: U₀ = 1, L ≍ T = X/q, R ≪ X^ε (X/q) M²V^{−2} ≤ X^ε X M²V^{−4} since V² ≤ q. ✓
All three land inside R ≪ X^ε(M²V^{−2} + X M²V^{−4}) — the DH-strength (Montgomery-
conjecture-type) large-value bound. The "L ≪ 1 + X/V²" phrasing is loose in case 3
(L = X/q can exceed X/V²) but the endpoint bound is correct as computed. ✓

**Bonus consistency check (DET-GRAM ⟹ the local hypothesis).** Duality/Gram:
R_I²V⁴ ≤ M·Σ_{i,j}|B_ij|. DET-GRAM diagonal G_diag ≪ X^ε M R_I; off-diagonal
|B_ij| ≪ X^ε (M/Q) 2^{θv_{ij}} (from (M/Q^{3/2})·Q^{1/2+ε}, Σ|ω_ν| ≪ X^ε), summed with
the per-interval depth-energy at U₀ = V²/q: Σ ≪ X^ε (M/Q) C_θ R_I q(1+V²/q) =
X^ε C_θ M R_I (1 + V²/q). Total: R_I V⁴ ≪ X^ε C_θ M²(1 + V²/q), i.e.
R_I ≪ X^ε C_θ (M²V^{−4} + M²V^{−2}/q) ≤ X^ε C_θ M²V^{−2} — the local hypothesis holds
for EVERY θ < 1, θ only in C_θ. This reconstructs window 2's route end-to-end:
**P′_tw + DET-GRAM ⟹ b_θ(σ) = 2 for all θ < 1** on the strip. PROVED-conditional. ✓

## (c) Zero-detector insertion — EXACT, one standing condition (k = O(1))

All arithmetic recomputed exactly (Fraction arithmetic, no floats):
- b(y,σ) = (1 + y(2−4σ))/(1−σ): b(5/13, 7/10) = 30/13 ✓ (old dial recovered exactly);
  b(1/2, σ) = 2 for ALL σ ✓; η = 1/2 − 5/13 = 3/26 ✓; Δb = η(4σ−2)/(1−σ) = (3/26)(8/3)
  = 4/13 ✓; 30/13 − 4/13 = 2 ✓.
- Class II at Y = X^{1/2}: X^{1+ε}Y^{2−4σ} = X^{2−2σ+ε} identically in σ ✓ — including
  σ → 1/2⁺ where 2−4σ → 0: the exponent tends to 1 = 2(1−σ)|_{σ=1/2}, continuous, no
  anomaly (R ≤ X trivially matches the endpoint). First term M^{2−2σ} ≤ X^{1−σ} ≤ X^{2−2σ}. ✓
- Class I powering, k = min{k : N^k ≥ X^{1/2}}: M = N^k < X^{1/2}·N, so M ∈
  [X^{1/2}, X^{1+o(1)}] iff N ≤ X^{1/2+o(1)} — satisfied since class-I lengths are ≤ Y.
  V-normalization powers correctly: (N^σ)^k = M^σ. Both terms across the whole strip:
  M^{2−2σ} ≤ X^{(1+o(1))(2−2σ)} ✓; X·M^{2−4σ} ≤ X·X^{(2−4σ)/2} = X^{2−2σ} (worst at
  M = X^{1/2} since 2−4σ < 0) ✓.
- **Condition (not an error, must be carried):** k = O(1) requires class-I block lengths
  N ≥ X^{δ₀} for a fixed δ₀ > 0. Otherwise k ~ log X and the powered coefficients
  (τ_k-type, ≤ k^{Ω(n)} ≈ M^{log k/log 2}) are NOT X^{o(1)}. With the standard detector
  a_n = Σ_{d|n, d≤Y} μ(d) all blocks have N > Y = X^{1/2} (a_n = 0 for 1 < n ≤ Y) and
  k = 1 identically; any variant using genuinely short ζ-blocks must keep N ≥ X^{δ₀}.
  Flagged for the windows' detector construction; standard constructions satisfy it.

## (d) Window 1's gap analysis — (39),(42) EXACT + rederived; ONE premise gap (G1)

**The b_k formula rederived.** For a block N = X^u in gap k (N^k < X^{1/2} ≤ N^{k+1},
equivalently k+1 = min power reaching X^{1/2}·— in the min-convention of (c) this is
"gap k" with powers k and k+1 available), the two exceedances are
N^{2(k+1)(1−σ)} (power k+1, mean-value term) and X·N^{k(1−2σ)/θ} (power k, θ-term);
the worst u balances them: u* = 1/D, D = 2(k+1)(1−σ) + k(2σ−1)/θ, giving
  b_k(σ,θ) = 2(k+1)/D — exactly the stated formula. ✓
- **(39):** b_2(7/10, θ) = 30θ/(9θ+4) — recomputed exactly for 7 rational θ. ✓
  = 2 at θ = 2/3 ✓; = 30/13 at θ = 1 ✓ (old record recovered — strong consistency);
  strictly increasing in θ ✓ so ANY θ < 1 beats 30/13 ✓.
- **b_k ≤ 2 ⟺ θ ≤ k/(k+1)** — proved exactly (checked k = 1..7 at the boundary ±1/100);
  k = 2 gives precisely the 2/3 threshold. ✓
- **k = 2 is worst among k ≥ 2:** b_k = 10θ(k+1)/(3θ(k+1)+2k) = 10θ/(3θ + 2k/(k+1)) at
  σ = 7/10 is strictly decreasing in k (k/(k+1) increasing) — verified exactly k = 1..9. ✓
  **k = 1 exclusion is PROVED for class I:** class-I lengths N ≤ X^{1/2} < X^θ for
  θ > 1/2, so the minimal admissible power is ≥ 2. ✓
- **Independent rederivation of the 2/3 threshold (covering lemma):** N = X^u with
  u ≤ 1/2 has a power landing in [X^θ, X] for EVERY u iff θ ≤ 2/3 (for u ∈ (1−θ, 1/2],
  2u > 2−2θ ≥ θ ⟺ θ ≤ 2/3). Verified exhaustively on u-grids of step 1/240. This is
  exactly "θ ≤ 2/3 ⟹ class-I gap-free ⟹ b = 2". ✓
- **(42):** middle piece: sup_σ b_2 over (1/2, 25/32] — the denominator (6θ−2)+σ(4−6θ)
  is increasing in σ for θ < 2/3 (sup at σ→1/2⁺, value 2) and decreasing for θ > 2/3
  (sup at σ = 25/32, value 32θ/(7θ+6)) — recomputed exactly. ✓ Third piece
  30(2θ−1)/(24θ−11): = 2 at θ = 2/3 ✓, = 30/13 at θ = 1 ✓. Crossing: the two upper
  curves meet where 174θ² − 251θ + 90 = 0 = (3θ−2)(58θ−45): θ = 2/3 and θ = 45/58,
  common value 480/221 at 45/58 — exact. ✓ Ordering: middle ≤ third on (2/3, 45/58],
  middle ≥ third on [45/58, 1) (checked at 7/10, 3/4, 4/5, 9/10) — so the listed
  piecewise sup (2 / 32θ/(7θ+6) / 30(2θ−1)/(24θ−11)) is the pointwise MIN of two
  strategy-sups, switching at 45/58: internally consistent as a two-strategy bound
  (per θ, use whichever strategy gives the smaller strip-sup). ✓
- **GAP G1 (fail-closed):** window 1's own conclusion "θ ≤ 2/3 ⟹ b = 2 on the whole
  strip" requires class-II blocks of length M ∈ (X^{1/2}, X^θ) to be handled: under the
  plain insertion V = M^σ, window 1's second term X(M/V²)^{1/θ} = X·M^{(1−2σ)/θ} is
  ≤ X^{2−2σ} only for M ≥ X^θ, and such blocks cannot be powered (N² > X). At θ = 1/2
  the window is empty (X^θ = X^{1/2}) — no gap; for θ ∈ (1/2, 1) the summary gives no
  mechanism (mollifier-length choice, extra structure on class-II coefficients, or a
  separate estimate). NOT a refutation — a premise I cannot reconstruct from §75.
  Window 2's route ((b) bonus check: full DH-strength for all θ < 1) has NO such gap
  and subsumes the claim, so the assembly headline is unaffected; but window 1's
  θ-table (39)/(42) as an independent second proof carries G1 for θ > 1/2.

## (e) Restricted-conductor complement — arithmetic EXACT; standalone-formula gap (G2)

- **Arithmetic (all exact):** b₀(7/10) = 30/13; b₀/(1+κ) ≤ 2 ⟺ κ ≥ b₀/2 − 1 = 2/13 ✓;
  X = qT = T^{1+κ} ⟹ q = T^{2/13} = X^{(2/13)/(15/13)} = X^{2/15} ✓; and
  2/15 = 1 − 2/b₀ = κ/(1+κ) ✓ — the SAME floor as S2-1/(DH-pow) (FABLE_REENG_VERDICT,
  FABLE_S21_A2: "(30/13)(13/15) = 2 is exact"). The convergence claim's arithmetic is
  genuine, not numerology: both derivations reduce to the identity b₀·(1 − 2/15) = 2.
- **Structural derivation reconstructed:** complement = characters below the conductor
  floor, bounded by OLD technology; the ζ-type piece gives T^{b₀(1−σ)} =
  X^{b₀(1−σ)/(1+κ)}, the new machinery gives X^{2(1−σ)} above the floor ⟹
  b_partial = max(2, b₀/(1+κ)). ✓ as far as it goes.
- **GAP G2 (fail-closed):** a conductor-T^{κ′} sub-family with 0 < κ′ < κ contributes
  (T^{1+κ′})^{b₀(1−σ)} = X^{b₀(1−σ)(1+κ′)/(1+κ)} under old technology; as κ′ → κ⁻ this
  tends to X^{b₀(1−σ)} — i.e. b → b₀, NOT b₀/(1+κ). The formula as a standalone
  statement therefore needs one of: (i) the lemmas actually cover all primitive
  conductors ≥ T^{o(1)} (complement = near-principal only); (ii) the counted family is
  conductor-restricted from the start. §75(4) itself points to (ii): (DH-pow) needs
  only q ≥ x^{ρ₀}, where every conductor is above the floor and the new machinery
  covers everything — so **in the consuming chain G2 is moot**; but window 2 §9's
  b_partial formula should be quoted only for the conductor-restricted family.
- Notational flag: κ is overloaded — conductor exponent in (e), completion loss in (f).

## (f) Completion budget (53)–(55) — PROVED (rederived exactly)

Mechanism reconstructed: a completion loss X^κ in the off-diagonal mode weights
(Σ|ω_ν| ≪ X^κ instead of X^ε) propagates through the Halász dualization as
R^θ V⁴ ≪ X^{θ+κ} M²/Q ⟹ R ≪ X^{1+κ/θ}(·)^{1/θ} — effective loss X^{κ/θ}, hence at
σ = 7/10: b = (1 + κ/θ)·30θ/(9θ+4) = 30(θ+κ)/(9θ+4). Then, exactly:
- **progress** (b < 30/13): 13(θ+κ) < 9θ+4 ⟺ **κ < 4(1−θ)/13** ✓ (recomputed as an
  identity: 30(θ + 4(1−θ)/13)/(9θ+4) = 30/13 for all θ tested exactly);
- **DH** (b ≤ 2): 30(θ+κ) ≤ 18θ+8 ⟺ **κ ≤ (4−6θ)/15** ✓ (identity verified);
- θ = 1/2 ⟹ κ ≤ 1/15 ✓; ordering 1/15 < 2/13 sensible (DH stricter than progress). ✓
The fact that BOTH stated budgets drop out of the single natural mechanism with no
free parameter is strong evidence the reconstruction matches the windows' derivation.

## Refutation of naive depth-density — CONFIRMED, explicit W

Naive insertion: selected pairs have depth density 2^{−r} ⟹ S_θ ≈ C·R². Adversarial
W: A_i ∈ {A₀ + m·2^{r₁} : 0 ≤ m < R/T′} (A₀ odd ⟹ all odd, i.e. genuine characters),
each with T′ 1-separated t's, at 2^{r₁} = X/R (exactly saturating class capacity —
feasibility: needs R ≤ q·2^{−r₁}·T, holds with equality). Every cross pair has
v ≥ r₁: selected-pair depth density at every r ≤ r₁ is 1, not 2^{−r} — the naive
claim is FALSE; S_θ ≥ R² 2^{θr₁} = X^θ R^{2−θ} ≫ R² whenever R = o(X).
Numerical instance (j = 12, T′ = 2, R = 64, X = 8192, θ = 1/2): S_θ = 6.5·10⁴ vs
naive R² = 4.1·10³ — a 15.9× breach, growing like (X/R)^θ. Simultaneously this W is
the depth-energy sharpness example (S_θ ≍ X^θR^{2−θ} = 4.6·10⁴ ✓), and the per-interval
product form still holds on it — "the engine survives deterministically" confirmed:
the deterministic lemma absorbs exactly the configuration that kills the naive density. ✓

## Verdict block

| Item | Status |
|---|---|
| (a) depth-energy, global + per-interval + sharpness + C_θ | PROVED (rederived) |
| (b) local-to-global three cases | PROVED (rederived) |
| (b′) DET-GRAM + per-interval ⟹ local Gram bound, all θ<1 (window-2 route) | PROVED-conditional (reconstructed) |
| (c) insertion arithmetic; both terms ≤ X^{2(1−σ)}; σ→1/2 | EXACT / PROVED |
| (c) k = O(1) | CONDITIONAL: needs class-I N ≥ X^{δ₀} (standard detectors: k ≡ 1) |
| (d) (39); b_k ≤ 2 ⟺ θ ≤ k/(k+1); k=2 worst; 2/3 covering; (42) consistency | EXACT / PROVED |
| (d) window-1 class-II blocks M ∈ (X^{1/2}, X^θ), θ ∈ (1/2,1) | **GAP G1** (window 2 subsumes; θ=1/2 unaffected) |
| (e) κ = 2/13 ⟺ q ≥ X^{2/15}; 2/15 = 1 − 2/b₀ meshing with S2-1 | EXACT |
| (e) b_partial = max(2, b₀/(1+κ)) standalone | **GAP G2** (intermediate conductors; moot inside (DH-pow)) |
| (f) budgets (53)–(55) | PROVED (rederived exactly) |
| Naive depth-density refutation | CONFIRMED (explicit W + numerics) |

**Fail-closed overall: GAP** — on G1 and G2 only. Neither is a counterexample; both are
premises absent from the available summary. The master chain as consumed
(P′_tw + DET-GRAM ⟹ [window-2 route] b = 2 on (1/2, 25/32) at θ = 1/2, and the 2/15
convergence arithmetic) verifies completely. Dial: no basis to move b* = 30/13 from this
audit (assembly remains conditional on P′_tw + DET-GRAM regardless).

Cross-references: MATH_NOTES.md §75 (the audited spec), §72 (T1-TWIST ≡ P′_tw, consistent),
FABLE_TIED_VERDICT.md (b* = 30/13, c* = 2/15 stand), FABLE_REENG_VERDICT.md + FABLE_S21_A2.md
(ε = 2/15 + ρ₀ + δ floor; (30/13)(13/15) = 2 exact — matches (e) identically).
Checks: scratchpad asm_check runs (exact Fraction identities + adversarial numerics), all pass.
