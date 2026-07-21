# FABLE_B1_OCCUPANCY_AUDIT — full verification of A1+A2 (convergent occupancy + excess-depth theorems): **BOTH PROVED**; binding saving X^{3/26} EXACT (37/26 vs 40/26, exact fractions); the enlargement step LEGITIMATE (positivity, §94-clean); parity bookkeeping: BOTH window conventions RIGHT (one exact, one 2-lossy-harmless); all-shallow limitation PROVED; NOVELTY CONFIRMED (strictly stronger than F6 on the value-selected class — the F6-sharpness adversary is EXCLUDED by occupancy; F7's capacity upgraded consistency→theorem); **η-AXIS-ORTHOGONAL: feeds NO (6.6)_η fragment at any η > 0**. DIAL UNMOVED.

(2026-07-21, session b3ba2db7, fail-closed A1+A2 audit per FABLE_BATCH1_TRIAGE Part A.
Sources re-read from disk: FABLE_BATCH1_TRIAGE.md §A1/§A2/§A5; MATH_NOTES §86(5)-(6), §94,
§107, §111, §115, §116; FABLE_DENT_VERDICT.md §3 (DT-F1/DT-R1, 𝒟*′, forced-shallow);
FABLE_DD_AUDIT.md §2-§4 (reprice rule, DD-E1 M-dent normalization); FABLE_ASM_W1.md (the
banked F6 depth-energy lemma S_θ ≪ X^θR^{2−θ} + sharpness witness); FABLE_MOAT_STRATEGY.md
(wall registry W6/W7/W10). Mission normalizations as tasked: D_M(t,χ) = Σ_{M<n≤2M}b_nχ(n)n^{−it},
Σ|b_n|² ≪ X^εM, per-character 1-separated rows in a length-U interval, U ≤ max(1,V²/q),
|D| ≥ V ≥ M^{1/2+δ₀}, Q_I = q(1+U), q = 2^j ≥ X^{2/15}. Script:
`FABLE_B1_OCCUPANCY_check.py` (vault copy; scratchpad original `b1_occupancy_check.py`) —
**ALL 6936 CHECKS PASS** (exact Fractions / exact ℤ[√2] / exhaustive small-modulus character
computations where the claim is exact; certified-constant numerics where analytic).
THE DIAL DOES NOT MOVE IN THIS WORKFLOW. Grades PROVED/PROVED-numerics/CITED/CONDITIONAL/
GAP/REFUTED. NO PUBLISHING — vault only.)

## §0. VERDICT TABLE

| item | object | grade |
|---|---|---|
| 1 | Postnikov coordinates + LTE + primitivity ⟺ A odd | **PROVED** |
| 2 | quotient factorization through 2^{j−d} + parity/injectivity (both conventions) | **PROVED** |
| 3 | fixed-modulus hybrid mean square, constants + enlargement legitimacy | **PROVED** |
| 4 | occupancy R(d,a) ≪ X^ε(M²/V² + MQ_I/(2^dV²)) + capacity H ≪ X^εM²/V² | **PROVED** (riders §4) |
| 5 | telescoping + split-at-2^r≍Q/H: Σ2^{θρ} ≪ X^ε[R² + RQ^θH^{1−θ} + RQ/q₁] | **PROVED** (reading notes B1-N1/N2) |
| 6 | binding arithmetic X^{37/26} vs X^{40/26}, saving X^{3/26} | **PROVED** (exact fractions) |
| 7 | all-shallow construction / positive-kernel limitation | **PROVED** (in-model) |
| 8 | novelty vs bank + η-axis interaction | **NOVEL-CONFIRMED; strictly η-orthogonal** |

**DIAL: b\* = 30/13 at σ = 7/10, c\* = 2/15 — UNMOVED** (A1/A2 are bank, not dents; per the
§111 reprice rule they sit on the γ/depth side and reach no threshold; §7-§8 below prove they
CANNOT feed the η-axis at all).

## §1. Item 1 — Postnikov coordinates, LTE, primitivity (PROVED)

For j ≥ 3, (ℤ/2^j)* = ⟨−1⟩ × ⟨5⟩ with ord(5) = 2^{j−2}: LTE at p = 2 gives
v₂(5^m − 1) = v₂(m) + 2 (m even; = 2 for m odd), hence **v₂(5^{2^k} − 1) = k+2** exactly
(script: exact big-int, k ≤ 12, and modular k ≤ 18) and ord(5 mod 2^j) = 2^{j−2} (verified
j ≤ 12). Every odd n has unique coordinates n ≡ (−1)^{e(n)}5^{x(n)}, e ∈ {0,1},
x ∈ ℤ/2^{j−2} (coverage verified exhaustively j ≤ 12); characters
χ_{η,A}((−1)^e5^x) = (−1)^{ηe}e(Ax/2^{j−2}). Primitivity: the kernel of reduction to
2^{j−1} is {1, 1+2^{j−1}} and 5^{2^{j−3}} ≡ 1+2^{j−1} (mod 2^j) (LTE: v₂ = j−1, odd
cofactor), so χ_{η,A}(1+2^{j−1}) = e(A·2^{j−3}/2^{j−2}) = (−1)^A: **primitive ⟺ A odd**.
Verified exhaustively at j = 9 for all 256 (η,A). Also e(n) ≡ (n mod 4 ↦ ±1): n ≡ (−1)^e
(mod 4) since 5^x ≡ 1 (mod 4) — verified; this is the fact that lets the parity component
factor through any modulus 2^{j−d} with j−d ≥ 2. Trivial and clean, as the digest says.

## §2. Item 2 — quotient factorization + parity/injectivity bookkeeping (PROVED; both windows right)

**Setup.** Depth-d cell (0 ≤ d ≤ j−2, a odd mod 2^d): C_a = {rows i : A_i ≡ a (mod 2^d)}.
Fix the reference χ_ref = χ_{0,a} (any lift; primitivity of the reference is irrelevant).
For i ∈ C_a write ψ_i := χ_iχ̄_ref = χ_{η_i, A_i−a} with v₂(A_i − a) ≥ d.

**Factorization lemma.** ψ_i((−1)^e5^x) = (−1)^{η_ie}e(β_ix/2^{j−2−d}), β_i = (A_i−a)/2^d.
Both components depend only on n mod 2^{j−d}: the e-part via n mod 4 (§1), the x-part via
x mod 2^{j−2−d}, i.e. **ψ_i IS a Dirichlet character mod c := 2^{j−d}**. Verified POINTWISE
on all odd n mod 2^j at j = 9 for d ∈ {1,3,6,7} — including the edge d = j−2 (c = 4, where
the 5-part is trivial and ψ is the mod-4 parity character).

**Injectivity + the exact bijection.** On the full cell of characters
{(η,A) : A odd, A ≡ a (2^d)} (size 2·2^{j−2−d}) the map (η,A) ↦ ψ = (η, β mod 2^{j−2−d})
is a **bijection onto the ENTIRE dual group mod c** (size φ(c) = 2^{j−d−1} = 2·2^{j−2−d} —
counts match exactly; verified by exhaustive value-vector comparison at j = 9, all cells,
all four d, including d = j−2). Hence distinct selected rows in the cell with distinct
characters map to distinct ψ; rows sharing a character share a ψ and contribute their
(1-separated) t's to a common T_ψ.

**The two window conventions, adjudicated — BOTH RIGHT:**
- *Absorbed-factor-2 convention (exact):* the parity bit is part of the dual group mod c —
  φ(c) = 2·2^{j−2−d} already counts both parity classes; ONE application of the §3 mean
  value covers the whole cell. No factor lost. (This is the bijection above.)
- *Parity-split convention (2-lossy, harmless):* bounding the η = 0 and η = 1 sub-cells
  separately (each of size φ(c)/2, each injective into the dual group mod c — verified) and
  adding costs a factor 2, absorbed by ≪. Both bookkeepings yield the same displayed bound.

No §94 glue anywhere in this step: the factorization is an identity of character values,
verified pointwise, not an identification of two separately-certified objects.

## §3. Item 3 — the fixed-modulus hybrid mean square (PROVED, constants explicit)

Claim to verify: for common coefficients a_n (M < n ≤ 2M, odd), any character c = 2^{j−d},
and per-character 1-separated point sets T_ψ inside a fixed length-U interval I,

    Σ_{ψ mod c} Σ_{t∈T_ψ} |Σ_n a_nψ(n)n^{−it}|² ≪ (c(1+U) + M log 2M)(log 2M)^{O(1)} Σ|a_n|².

**(a) Coefficient commonality (the step that makes the cell argument work).** For i ∈ C_a:
D_i = Σb_nχ_i(n)n^{−it_i} = F_{ψ_i}(t_i) with F_ψ(t) = Σ a_nψ(n)n^{−it}, a_n = b_nχ_ref(n)
— the SAME coefficient vector for every row of the cell, |a_n| = |b_n|. ✓

**(b) Sobolev sampling.** For t₀ ∈ T_ψ, J = [t₀−½, t₀+½]: averaging
|F(t₀)|² ≤ |F(t)|² + ∫_J|(|F|²)′| over t ∈ J and 2|FF′| ≤ |F|²+|F′|² give
**|F(t₀)|² ≤ 2∫_J|F|² + ∫_J|F′|²** (verified numerically, 60 random Dirichlet polynomials).
1-separation makes the windows J(t₀) a.e. disjoint, so summing over T_ψ costs no
multiplicity: Σ_{t∈T_ψ}|F_ψ(t)|² ≤ 2∫_{I*}|F_ψ|² + ∫_{I*}|F′_ψ|², |I*| = U+1 =: L.

**(c) THE ENLARGEMENT STEP — LEGITIMATE.** Two positivity moves, no identification:
(i) step (b) is applied per selected ψ using only 1-separation (mission grant);
(ii) Σ_{ψ selected} ∫(...) ≤ Σ_{ψ mod c} ∫(...) since each added term is a nonnegative
integral (T_ψ = ∅ characters enter with value ≥ 0 discarded on the left). Orthogonality is
then applied to the FULL group. The §2 bijection shows the selected cell can at most fill
the full dual group — nothing is identified, only nonnegative terms added. **§94-clean.**

**(d) Orthogonality + kernel + Schur row bound.** Σ_{ψ mod c}ψ(n)ψ̄(m) = φ(c)1_{n≡m (c)}
(verified exactly at c = 32, all odd pairs), so
Σ_ψ∫_{I*}|F_ψ|² = φ(c)Σ_{n≡m(c)}a_nā_m∫_{I*}(n/m)^{−it}dt. Diagonal: φ(c)L·Σ|a_n|².
Off-diagonal kernel: |∫_{I*}(n/m)^{−it}dt| = |2sin(Lλ/2)/λ| ≤ min(L, 2/|λ|), and for
M < m,n ≤ 2M: |λ| = |log(n/m)| ≥ |n−m|/n ≥ |n−m|/(2M) (log(1+x) ≥ x/(1+x)), hence
**≤ min(L, 4M/|n−m|)** exactly as displayed (400 random verifications). Schur test with
|n−m| = cr, r ≥ 1: row sum ≤ 2Σ_{r≥1}min(L, 4M/(cr)) ≤ **(8M/c)(1+log 2M)** (verified over
four (M,c,L) grids, worst case within the constant). Total off-diagonal
≤ φ(c)·(8M/c)(1+log 2M)Σ|a|² ≤ 4M(1+log 2M)Σ|a|².

**(e) Assembly with explicit constants.** F′_ψ has coefficients a_n(−ilog n), ℓ²-mass
≤ (log 2M)²Σ|a|², same modulus structure. Chaining (b)-(d):

    Σ_ψΣ_{t∈T_ψ}|F_ψ(t)|² ≤ (2+(log 2M)²)·(φ(c)(1+U) + 4M(1+log 2M))·Σ|a_n|²,

which is the claimed form with (log 2M)^{O(1)} realized at O(1) = 2 (constant ≤ 8(1+log2M)³
against c(1+U)+M). END-TO-END verified on 25 random systems at c = 32, M = 300, U = 6,
including coefficient vectors adversarially aligned to a single (ψ, t) (the near-extremal
configuration). **The (c(1+U) + M log 2M)(log 2M)^{O(1)} constant structure is CONFIRMED.**

## §4. Item 4 — occupancy conclusion + polarization capacity (PROVED, with scope riders)

Each row of the cell has |F_{ψ_i}(t_i)| = |D_i| ≥ V, so V²R(d,a) ≤ LHS of §3(e), and with
φ(c)(1+U) ≤ c(1+U)/2 = Q_I/2^{d+1} (exact identity, verified on random Fractions) and
Σ|a_n|² = Σ|b_n|² ≪ X^εM, logs ≤ X^ε:

    **R(d,a) ≪ X^ε( M²/V² + MQ_I/(2^dV²) )**,   0 ≤ d ≤ j−2, a odd —  ✓ EXACT match.

Trivial cap: R(d,a) = Σ_ψ|T_ψ| ≤ φ(c)(1+U) = Q_I/2^{d+1} ✓. (d = 0 is the whole system:
the bound reproduces the hybrid-LS row count R ≪ X^ε(M²/V² + MQ_I/V²) — see §6 for the
exact binding consistency.)

**Polarization-scale capacity.** At 2^d ≍ q₁ = V²/M: MQ_I/(2^dV²) = M²Q_I/V⁴ (exact
algebra, verified), and under **U ≤ V²/q and V² ≥ q**: Q_I = q(1+U) ≤ q + V² ≤ 2V², so
M²Q_I/V⁴ ≤ 2M²/V² (300 random-Fraction verifications of the full constraint region), hence

    **H := max_a R(d_pol, a) ≪ X^ε M²/V²**  — the deep-ball capacity.  ✓

SCOPE RIDERS (B1-N3, all ample at the binding square): (i) V² ≥ q (binding: X^{14/13} ≥ X ✓);
(ii) U ≤ V²/q (mission grant, since V² ≥ q makes max(1,V²/q) = V²/q); (iii) existence of the
polarization depth needs q₁ ≤ 2^{j−2}, i.e. **V² ≤ qM/4** (binding: X^{14/13} ≪ X^{23/13} ✓).
If V² < q the clean capacity form fails (the second term becomes M²q/V⁴ > M²/V²) — the
digest's statement correctly carries the V² ≥ q hypothesis. W7-compliance: V is spent once,
into the mean value, through the selection |D_i| ≥ V — exactly the licensed consumption.

## §5. Item 5 — excess-depth telescoping + the split summation (PROVED; two reading notes)

**Telescoping.** ρ_ij := v₂(A_i−A_j) (rows with equal A: capped at j−2). The identity
Σ_{d=1}^{min(v,K)}(2^{θd}−2^{θ(d−1)}) = 2^{θmin(v,K)}−1 verified EXACTLY in ℤ[√2] (θ = ½,
all v ≤ 40, K ≤ 20). With P_d := #{(i,j), i≠j : A_i ≡ A_j (2^d)} = Σ_aR(d,a)(R(d,a)−1)
≤ R·max_aR(d,a) (verified on random partitions; note R(d,a) counts ROWS, so equal-A pairs
— same character different t, or opposite parity — are automatically included):

    E_θ(K) = Σ_{d=1}^{K}Δ_dP_d ≪_θ X^ε R[ (M²/V²)2^{θK} + MQ_I/V² ]   ✓

(geometric sums: the M²/V²-part ≍ 2^{θK} at the top, the MQ_I/(2^dV²)-part ≍ its d = 1 term;
θ ∈ (0,1) fixed, θ = 1 costs only a log). ✓ as displayed.

**Split summation (case-free derivation).** Using min(x+y,z) ≤ min(x,z)+y on
max_aR(d,a) ≪ X^ε min(H + (Q_I/2^d)/q₁, Q_I/2^d) [occupancy ∧ trivial cap; here H = M²/V²,
(Q_I/2^d)/q₁ = MQ_I/(2^dV²)]:
- Σ_d 2^{θd}·(Q_I/2^d)/q₁ ≤ (Q_I/q₁)/(1−2^{θ−1}) — no split needed;
- Σ_d 2^{θd}min(H, Q_I/2^d): split at the crossover **2^r ≍ Q_I/H**; the shallow branch sums
  to ≤ H(Q_I/H)^θ/(1−2^{−θ}), the deep branch to ≤ Q_I(H/Q_I)^{1−θ}/(1−2^{θ−1}) — BOTH equal
  Q_I^θH^{1−θ} up to C_θ, robustly whether or not the crossover lies inside [1, j−2] (empty
  ranges sum to 0). Constants derived and verified (300 random parameter draws, C_θ =
  1/(1−2^{−θ}) + 1/(1−2^{θ−1}) for the middle, 1/(1−2^{θ−1}) for the third term). Hence

    **Σ_{i≠j}2^{θρ_ij} ≪_θ X^ε[ R² + RQ_I^θH^{1−θ} + RQ_I/q₁ ]**   ✓ as displayed.

**B1-N1 (reading note, load-bearing for §6):** the digest's "Q" is the completed per-interval
budget **Q_I = q(1+U)**; for any Q ≥ Q_I the display is a fortiori valid. At the binding
square the budget **Q_I ≤ Q ≤ 2X is an imposed constraint** — it is NOT implied by
U ≤ V²/q there (V² = X^{14/13} > X, so q+qU could reach X^{14/13}). See §6 for both readings.

**B1-N2 (the 56m window's (11)):** E_{1/2}(K) ≪ X^ε MRmax(1, q/V²) is PROVED for K capped
at the polarization scale 2^K ≤ q₁ (then (M²/V²)2^{K/2} ≤ M^{3/2}/V ≤ M since V ≥ M^{1/2};
and MQ_I/V² ≤ 2Mmax(1,q/V²) under U ≤ max(1,V²/q) — both regimes verified). For
UNRESTRICTED K it is FALSE whenever M > q^{1/2} (at 2^K ≍ q the first term is (M²/V²)q^{1/2}
> Mmax(1,q/V²)). The digest display is ambiguous on K; grade PROVED under the capped
reading, which is the reading its own application uses.

## §6. Item 6 — THE BINDING ARITHMETIC (PROVED, exact fractions; script Part 6)

At M = X^{10/13}, V = X^{7/13} (= M^{7/10}, σ = 7/10 ✓), R = X^{9/13}, Q_I ≤ Q ≤ 2X, θ = ½
— all X-exponents as exact Fractions:

| quantity | exponent | value |
|---|---|---|
| H = M²/V² | 20/13 − 14/13 | **6/13** |
| q₁ = V²/M | 14/13 − 10/13 | **4/13** |
| R² | | 36/26 |
| **RQ^{1/2}H^{1/2}** | 9/13 + 13/26 + 3/13 | **37/26** ← binding |
| RQ/q₁ | 9/13 + 1 − 4/13 | 36/26 |
| **total** | | **X^{37/26+ε}** ✓ |
| F6-generic X^{1/2}R^{3/2} | 13/26 + 27/26 | **40/26** ✓ |
| **saving** | | **X^{3/26} EXACT** ✓ |

All asserted in exact fractions; the two independent windows' identical exponents CONFIRMED.
Structural identities (all exact): saving = (1−θ)(R−H)-exponent = ½·3/13 = 3/26, i.e. the
gain is **(R/H)^{1−θ}** — one factor R^{1−θ} of F6's R^{2−θ} replaced by H^{1−θ}; and
R − H = Q_I − M as exponents (R/H = Q_I/M = X^{3/13}). Consistency: at d = 0 the occupancy
reproduces MQ_I/V² = X^{9/13} = R exactly — the selected row count saturates the d = 0
occupancy, so R = X^{9/13} is the correct benchmark input.

**Budget sensitivity (B1-N1, carried honestly):** if the 2X budget is NOT imposed and
Q_I ≍ q + V² ≍ X^{14/13}, the total becomes X^{38/26}: still a saving of exactly 3/26 vs the
per-interval F6 benchmark Q_I^{1/2}R^{3/2} = X^{41/26} (the (R/H)^{1−θ} identity is
Q_I-independent — verified exact), but only 2/26 vs the ambient X^{1/2}R^{3/2}. The digest's
X^{37/26}-vs-X^{40/26} display is the Q ≤ 2X form, as specified. Both variants asserted.

## §7. Item 7 — the all-shallow construction / positive-kernel limitation (PROVED, in-model)

**Construction (precise form).** Take any R distinct odd residues {A_i} mod 2^k with
2^{k−1} ≥ R (feasible in-mission for k ≤ j−2, i.e. 2R ≤ q/4: binding R = X^{9/13} ≪ X ✓);
one t per character (1-separated trivially). Then EVERY off-diagonal pair has
1 ≤ ρ_ij = v₂(A_i−A_j) < k (distinct classes; odd−odd gives ρ ≥ 1): **all R(R−1) ordered
pairs are shallow** (depth < log₂2R, and for the equally-spread choice the profile is the
generic one, P_r ≤ 2R²2^{−r}, with Σ(2^{ρ/2}−1) ≤ 3R² — the FLOOR order of the functional).
Verified exhaustively at R = 32, k = 6, j = 12, plus 20 random spreads.

**Limitation (what it proves).** On this configuration every depth functional Σ_{i≠j}w(ρ_ij)
with w ≥ 0 supported on ρ ≥ 1 sits at its generic O(R²·w(O(1)))-value — the depth machinery
carries ZERO information beyond the pair count — while the in-model Gram mass of the SAME
configuration can sit at the (3.2) cap on all R² shallow pairs with coherent phases:
G_off ≍ R²Q_I^{1/2}, Σ|G_ij|² ≍ R²Q_I (this is exactly the repaired certificate 𝒟*′ of
§107 §3/DT-R1 — shallow, spread, cap-attaining; the forced-shallow lemma says cap-attaining
pairs are NECESSARILY shallow). Hence **no upper bound on occupancy/depth-energy functionals
can bound G_off below R²Q_I^{1/2} or yield any (6.6)_η with η > 0** — positive-kernel bounds
are structurally blind to the shallow layer where the entire binding mass lives. Consistent
with (and a re-derivation of) §107's analyst counter-sweep: the depth-stratified composition
re-sums to TF-LS⁰. In-model grade (like 𝒟*′: no claim of detector-realizability; the fence
protects the LIMITATION direction, which is all that is claimed).

## §8. Item 8 — novelty vs the bank + η-axis interaction (NOVEL-CONFIRMED; strictly η-orthogonal)

**(a) vs F6 (FABLE_ASM_W1, the banked depth-energy lemma).** F6: E_{≥r} ≤ R·min(R, CX2^{−r}),
S_θ ≪ X^θR^{2−θ} (per-interval C_θQ_I^θR^{2−θ}), **sharp on the AMBIENT family** — sharpness
witness: all R rows in ONE class mod 2^{r₀}, 2^{r₀} = X/R (class capacity exactly R). The
occupancy theorem EXCLUDES that witness for value-selected systems: at the binding square the
occupancy cap of a single depth-(X/R) cell is X^ε·max(X^{6/13}, X^{5/13}) = X^{6/13+ε} < R =
X^{9/13} (exact-fraction assert). So A1 is a STRICT refinement of F6 on the selected class,
F6 remains sharp on the ambient class, and the gap between them is EXACTLY the selection —
the improvement provably requires spending V (W7-compliant, single spend §4). Not a
repackaging.

**(b) vs F7/§86(6) (the MW capacity match).** The bank's Q_IM²/V⁴ (= #h·#j, q₁ ≍ V²/M)
was a CONSISTENCY computation inside the conditional POL-FRAME architecture — a plausibility
constraint, never a theorem. A1 at 2^d ≍ q₁ delivers the same number **unconditionally**
(M²Q_I/V⁴ = MQ_I/(q₁V²), exact algebra), and at d = 0 reproduces the hybrid-LS row count.
"The polarization scale is forced and consistent" (§86(6)) is now theorem-grade for the
occupancy side. Upgrade consistency → theorem: genuinely new bank content. W6 untouched: the
mean value of §3 retains the full M-factor (M log2M term) — nothing here evades the
column-energy wall, consistent with §101 ("value-conditioning alone does not evade W6").

**(c) η-axis interaction: NONE — the X^{3/26} saving feeds NO (6.6)_η fragment.** Composing
occupancy/depth-energy with the banked entry law TKCOMP (3.2) (|G_ij| ≪ X^ε[(M/√c_ij)
(1+|τ|)^{−1/2} + √(c_ij(1+|τ|))], c_ij = q/2^{ρ}) gives at best Σ_{i≠j}|G_ij|² ≪
X^ε[(M²/Q_I)Σ2^{ρ} + Q_IΣ2^{−ρ}]. The SHALLOW term Q_IΣ2^{−ρ} ≍ Q_IR² on any spread system;
against the M-dent normalization (DD-E1) M^{1−η}Q_IR it forces R ≤ M^{1−η}: even at the F6
square that caps η at 1 − (9/13)/(10/13) = 1/10 ≪ 53/65, and (6.6)_η is quantified over ALL
consumed frames — at the Lemma-O/𝒟*′ corner (R ≍ M) it forces η ≤ 0. Structurally (item 7):
the η-deficit (the factor M of CRUX §6.1) lives ENTIRELY on the shallow layer, which the
depth machinery cannot see; the X^{3/26} saving lives entirely on the deep tail (the
2^d ≳ Q_I/H band). Disjoint pair-mass supports. **Verdict: strictly η-axis-orthogonal; grade
A1/A2 on the γ/depth side per the §111 reprice rule; never quote them against (6.6)_η
targets, and never book the X^{3/26} as partial η-credit.** By §7 it is not a γ-dent either
(no G_off improvement below TF-LS⁰) — the digest's own "NOT a dent; genuinely new bank" is
CONFIRMED verbatim. What it DOES feed: A4-style resonant-slice assemblies, depth-stratified
ℓ¹ compositions, and adversary-depth capacity arguments (e.g. any future certificate claiming
deep coherent mass now faces an unconditional occupancy cap — the same genre as DT-F1's kill).

## §9. Fail-closed inventory

**PROVED this audit** (script-certified where exact): items 1-7 as graded above, including:
the Postnikov/LTE/primitivity package; the cell↦dual-group bijection with BOTH parity
bookkeepings adjudicated correct (absorbed = exact, split = 2-lossy-harmless), edge d = j−2
included; the hybrid mean value with explicit constants (2+(log2M)²)(φ(c)(1+U)+4M(1+log2M))
and the positivity-only enlargement (§94-clean); the occupancy display and the polarization
capacity under the V² ≥ q, U ≤ V²/q, V² ≤ qM/4 riders; the ℤ[√2]-exact telescoping and the
case-free min-split assembly with derived C_θ; the binding table 37/26 / 40/26 / 3/26 in
exact fractions with the saving identity (R/H)^{1−θ}, the d = 0 consistency R = MQ_I/V², and
the F6-sharpness-adversary exclusion; the all-shallow limitation. **READING NOTES (not
errata):** B1-N1 (Q = Q_I ≤ 2X is an imposed budget at binding, not a consequence of
U ≤ V²/q; without it the bound is X^{38/26}, saving 3/26 per-interval / 2/26 ambient);
B1-N2 ((11)-variant needs K capped at the polarization scale); B1-N3 (capacity riders).
**CITED (grades unchanged):** TKCOMP (3.2)/Lemma N/Lemma O; ASM_W1 (F6 + sharpness);
§86(5)-(6); §107 DT-F1/DT-R1/𝒟*′/forced-shallow; §111 reprice rule + DD-E1; §115 η(CD4) = 0.
**NOT claimed:** any dent on any axis; any (6.6)_η fragment (proved NOT to exist via this
machinery, §8c); any detector-realizability of the §7 configuration; any change to POL-SAT,
L1, or the A6 conversion-table adjudication (separate workflow). Ledger owed on acceptance:
bank A1 (occupancy + capacity, with riders) and A2 (excess-depth + split form, with B1-N1/N2)
as PROVED; record the F6-scope split (ambient sharp vs selected refined); point A4's consumer
at this file for its Σ2^{θρ} input.

Script: `FABLE_B1_OCCUPANCY_check.py` (vault; = scratchpad `b1_occupancy_check.py`),
ALL 6936 CHECKS PASS.

**DIAL: b\* = 30/13 at σ = 7/10, c\* = 2/15 — UNMOVED. NO PUBLISHING — vault only.**
