# FABLE_B1MJ_TERMINAL_AUDIT — audit of triage items B1+B2 (terminal enlargement, layer-mass phase diagram, sharpness barrier): identity PROVED both cases; transfer inequality PROVED-modulo-the-layer-norm-input (CONDITIONAL: CITED-DMR + F-NORM, P1 rider RESPECTED); all five phase-diagram corollaries verified (one NOTATION COLLISION pinned and one wrong reading REFUTED with witness); barrier PROVED with exact constants; CB-31 consistency RECONCILED (global-mass vs per-layer-mass inputs); EXW wall candidate ENDORSED with precise scope

(2026-07-21, session b3ba2db7, fail-closed. Auditor: Fable 5. Source of the
audited displays: FABLE_BATCH1_TRIAGE.md PART B (the vaulted digest of the 4
(MJ) windows — manuscripts NOT in the vault; per the digest header the
load-bearing displays are reproduced verbatim-faithful and auditors work from
these). Corpus read in full: triage PART A+B, MATH_NOTES §105/§108/§109,
FABLE_JOHNSON2_VERDICT.md, FABLE_JOHNSON_ROUTE.md, §94 (meta-lesson), §100.
Every graded item below is re-derived in the auditor's own formalization and
certified by `b1mj_terminal_check.py` (scratchpad original; vault copy
`FABLE_B1MJ_TERMINAL_AUDIT_check.py`, 27/27 checks PASS, exit 0). Grades
PROVED / CITED / CONDITIONAL / GAP / REFUTED. Dial-free front. Vault only.)

Conventions (CB-26 of record): λ_{m,k,j} = ¼(k+1−j)(k+2−j)(m−k−j)(m−k−1−j),
j*(k) = min(k, m−k−2); m = d−2; window |k+2−m/2| ≤ L_m = √(η₀ m ln m),
η₀ < 1/4 (CB-30, natural log); p_{m,k} = 2^{−m}C(m,k); counting norms unless
stated; g = g_{d,W} the W-tricked β_W-centered prime field with E|g|² ≪_W m
(F-NORM conditional, §105 item 3.1).

---

## §1. ITEM (1): the exact terminal-coordinate identity — PROVED (both cases)

**Claim (B1).** With r = j*(k)−j and q_k = |m−2k−2|:
λ_{m,k,j} = ¼(r+1)(r+2)(r+q_k+1)(r+q_k+2).

**Case j*(k) = k** (2k+2 ≤ m, so q_k = m−2k−2 ≥ 0; substitute j = k−r):
(k+1−j, k+2−j, m−k−j, m−k−1−j) = (r+1, r+2, r+q_k+2, r+q_k+1). Exact.
**Case j*(k) = m−k−2** (2k+2 ≥ m, q_k = 2k+2−m; substitute j = m−k−2−r):
the four factors land as (r+q_k+1, r+q_k+2, r+2, r+1) — same product. Exact.
Both verified as polynomial identities in (m,k,r) (sympy, checks A1/A2:
difference expands to 0). At the tie m = 2k+2 the cases agree (q_k = 0).
Independent spectral cross-check: the λ-formula + multiplicities
C(m,j)−C(m,j−1) + terminal degree j*(k) reproduce tr(I_kᵀI_k) and
tr((I_kᵀI_k)²) EXACTLY (integer arithmetic, all k, m = 10 and m = 11 — both
parities; checks B1/B2). The identity is unconditionally PROVED.

**Window bound.** |k+2−m/2| ≤ L_m ⟹ q_k = |m−2k−2| = |−2(k+2−m/2)+2| ≤
2L_m+2 (triangle inequality; check A3). Envelope: each factor ≤ r+q_k+2 ≤
r+2L_m+4, so λ ≤ ¼(r+2L_m+4)⁴ ≤ ¼(r+2L_m+8)⁴ — the digest's +8 is correct
with slack (+4 already suffices; check A4).

**Grade: PROVED.**

---

## §2. ITEM (2): the transfer inequality — inequality chain PROVED; layer-norm input CONDITIONAL (CITED-DMR + F-NORM); P1 rider RESPECTED

**Claim (B2).** M_{d,W}(K_m;B)/m⁴ ≤ (C_W/m³) Σ_{k∈K_m} p_{m,k}(B_{m,k}+2L_m+8)⁴,
where M is the band mass 2^{−m}Σ_{k∈K}Σ_{j: r≤B_k} λ_{m,k,j}‖P_{k,j}g‖²
(counting norms, P_{k,j} the Johnson projections inside layer k).

**(a) The orthogonality step — PROVED.** Johnson components within a layer
are orthogonal (CB-26 complete decomposition), so
Σ_{r≤B_k} λ‖P_{k,j}g‖² ≤ (max_{r≤B_k} λ)·‖g|V_k‖² ≤ ¼(B_k+2L_m+4)⁴‖g|V_k‖²
by §1's envelope. Summing with ‖g|V_k‖² ≤ C_W·m·C(m,k) and dividing by 2^m m⁴
gives exactly the display (constant ¼ absorbed into C_W). No gap.

**(b) The layerwise norm ‖g|V_k‖² ≤ C_W m C(m,k) — the load-bearing input,
CONDITIONAL.** The GLOBAL bound E|g|² ≪_W m does NOT imply the per-layer
bound (global mass could concentrate on one layer); the per-layer form
genuinely needs the CENTRAL-SLICE prime mean, exactly as the digest says. The
auditor's re-derivation: with g = m(f−β_W) (F-NORM normalization of record)
and the crude split (f−β_W)² ≤ 2f² + 2β_W² = 2f + 2β_W² (idempotency f² = f),
  Σ_{x∈V_k}|g|² ≤ 2m²·#{primes on slice k} + 2m²·C(m,k)·(max β_W)².
CB-30 (CITED-DMR package) gives #{primes on slice k} ≤ C·C(m,k)·δ_slice with
slice mean 1+o(1) relative to the fibre density δ ≍ 1/m (Brun–Titchmarsh
upper bound, FABLE_JOHNSON_ROUTE §3), and β_W ≤ C_W/m; hence
Σ ≤ C_W′·m·C(m,k) on every CENTRAL slice — the window is central, so this is
all that is consumed. Only an UPPER bound on the slice mean is needed.

On the digest's "ν² = (log ι/2)ν" route: this is the idempotent-weight
identity — for any prime-supported field ν = w·1_P with pointwise weight w
(e.g. w(ι) = log(ι)/2 or log(ι/2), both ≍ (d ln 2)/2 ≍ m uniformly on I_d),
ν² = w·ν EXACTLY, so the slice second moment collapses to (weight)×(slice
prime mass) — the same reduction as f² = f above with the m² carried by the
weight instead of the normalization. Either route lands on
‖g|V_k‖² ≤ C_W m C(m,k). The precise weight convention is a manuscript
detail: the digest transmission is garbled at this display (ι undefined);
carried as a sighting flag under F-NORM, no mathematical ambiguity survives
(all readings give weight ≍ m and the identity is exact in each).

**(c) P1 rider (F-DMR: no mod-W conditioning in DMR) — RESPECTED.** The
derivation in (b) is cross-term-free: (f−β_W)² ≤ 2f+2β_W² avoids evaluating
the mixed slice sum Σ f·β_W, which WOULD be a residue-conditioned prime count
requiring a hybrid citation. The prime count consumed is the unconditioned
slice count on the fibre (fixed top/bottom digits = two-endpoint differencing
of unrestricted DMR, the mechanism already audited in CB-30 "block
differencing supported"), and β_W enters only through its sup. Consistent
with the triage read-through ("endpoint differencing everywhere"). If a
manuscript instead evaluates E[fβ_W] asymptotically, F-DMR fires and a hybrid
Mauduit–Rivat-genre citation becomes mandatory — flag carried, not triggered
by the digest's displays.

**Grade: transfer inequality PROVED as an inequality chain; the package is
CONDITIONAL exactly on (i) the CITED DMR slice-mean input (CB-30 chain, with
its η₀ < 1/4 constraint — the same constraint that makes the window
central), and (ii) F-NORM (the g = m(f−β_W) normalization, manuscript
sighting owed). No new conditionality beyond what §105 already carries.**

---

## §3. ITEM (3): the criterion Σp_kB_k⁴ = o(m³) and its corollaries

**The criterion — PROVED (same conditionality as §2).** (B_k+2L_m+8)⁴ ≤
8(B_k⁴+(2L_m+8)⁴) (power mean, check F1) and Σp_k(2L_m+8)⁴ ≤ (2L_m+8)⁴ =
O(m²log²m) = o(m³) (check F2, L_m⁴ = η₀²m²ln²m). So Σp_kB_k⁴ = o(m³) ⟹
RHS of §2 = o_W(1) ⟹ M(K;B) = o_W(m⁴). Fixed-W limit; constants C_W enter
only multiplicatively — correct for the nested (MJ) consumption.

**(3a) All-layers strip R_m = o(m^{3/4}) — PROVED.** B_k ≡ R_m: Σp_kR_m⁴ =
R_m⁴ = o(m³) ⟺ R_m = o(m^{3/4}). Extends the CB-31 collar m^{3/4}/log m to
any o(m^{3/4}) sequence (e.g. m^{3/4}/loglog m), exactly as B1 claims. At
R_m = H_m the band total m⁴/log⁴m of CB-31 is reproduced — consistent.

**(3b) Thin layer sets, θ < 7/8 − ρ/4 — PROVED.** Needs max_k p_{m,k} ≤
2/√m. Elementary central-coefficient induction VERIFIED and re-proved: with
q_n = 4^{−n}C(2n,n), the induction step (3n+4)(2n+1)² − (3n+1)(2n+2)² = −n ≤ 0
(sympy, check C1a) gives (3n+1)q_n² ≤ 1, i.e. even-m maximum ≤ 1/√(1.5m+1);
odd m reduces to even via C(m,(m−1)/2)2^{−m} = C(m+1,(m+1)/2)2^{−(m+1)}.
Hence max_k p_{m,k} ≤ 2/√m for ALL m (exact n ≤ 1200, numeric m ≤ 3000;
checks C1b/C2 — the true constant is √(2/π) ≈ 0.798, so 2 has 2.5× room).
Bookkeeping: Σ_{k∈K}p_kB⁴ ≤ m^{ρ+o(1)}·(2/√m)·m^{4θ} = o(m³) ⟺
θ < 7/8 − ρ/4 (symbolic, check D1). Within the (MJ) window ρ ≤ 1/2+o(1), so
θ ≥ 3/4 always dominates 2L_m — absorption legitimate.

**(3c) Moderate deviation, θ < 7/8 + A²/2 − ρ/4 — PROVED, with one NOTATION
COLLISION pinned and the wrong reading REFUTED.** The local binomial bound is
TRUE in the reading **q = |k − m/2| (k-unit deviation)**:
  p_{m,k} ≤ (2/√m)·exp(−((q−1)₊)²/(m/2+q+1)),
verified EXHAUSTIVELY for all k, all m ≤ 1500 (worst log-margin +0.9191) and
spot-checked at m = 10⁴, 10⁵, 10⁶ (checks C3/C4). Two-parity induction
re-proved: for k below the mode, steps ratio p_{m,k−1}/p_{m,k} =
(m/2−u)/(m/2+u+1) ≤ exp(−(2u+1)/(m/2+u+1)); telescoping D steps gives
exponent ≥ D²/(m/2+D+3/2) with D = steps-from-mode ≥ q−1/2; the residual
denominator slack (3/2 vs 1) and the parity offset cost at most a factor
e^{1/2} = 1.65, absorbed by the 2.5× prefactor room — so the display holds
for ALL m, both parities. **In the OTHER reading q = |m−2k−2| (B1's q_k) the
bound is FALSE**: witness m = 100, k = 40 — claimed bound 3.03e−3 < p =
1.08e−2 (check C5). That reading would assert Gaussian decay e^{−8D²/m}
against the true e^{−2D²/m}. The digest uses the letter q in both roles
(q_k in B1/§2's envelope; deviation-q in B2(ii)/(iii)); the phase diagram is
CORRECT under the deviation reading and only under it. NOTATION ERRATUM
carried — no mathematical defect once pinned.
Corollary bookkeeping: at q ≥ A√(m ln m), exponent → 2A²ln m exactly
(symbolic limit, check D2), so max p ≤ (2/√m)m^{−2A²(1+o(1))} and
Σp_kB⁴ ≤ m^{ρ−1/2−2A²+4θ+o(1)} = o(m³) ⟺ θ < 7/8 + A²/2 − ρ/4 (check D3).
Anchors reproduced exactly: whole outer strip θ < 3/4 + A²/2 (tail mass
Hoeffding 2m^{−2A²}); at η₀ = 0.17 (A = √0.17): outer strip 0.835,
single layer (ρ = 0) 0.960 (check D4) — both digest numbers confirmed.

**(3d) Simultaneous curved band — PROVED (construction verified).** With
E_m(k) := ((q−1)₊)²/(m/2+q+1) (so p_k ≤ (2/√m)e^{−E_m(k)}, deviation-q) and
  B^curv_{m,k} = m^{7/8}·e^{E_m(k)/4} / ((q+1)^{1/4}·√(log(q+2))·ω_m),
one gets p_kB_k⁴ ≤ 2m³/((q+1)log²(q+2)·ω_m⁴) and Σ_q 1/((q+1)log²(q+2))
converges: Σ_k p_kB_k⁴ ≤ C·m³/ω_m⁴ = o(m³) for ANY ω_m → ∞. Numerically at
ω = 1: C = 3.40 (m = 4096), 3.46 (m = 16384) — bounded, as required (check
D5). The dyadic-shell packaging is the same construction: shells 2^s ≤ q+1 <
2^{s+1} with budget α_s = (6/π²)/(s+1)², Σα_s ≤ 1 (check D5b); α_s^{1/4} =
c/√s reproduces the √log(q+2) factor exactly. The band's point verified: at
window-edge deviation, B^curv ≈ 1.1e4 vs m^{3/4} ≈ 1.4e3 at m = 16384 —
genuinely BEYOND the flat collar off-center, while 2L_m+8 stays absorbed
(B^curv ≥ m^{5/8−o(1)} ≫ L_m; check D5c).

**(3e) The ε_ℓ critical-strip trick — PROVED (nested-limit logic exact).**
ε_ℓ = min{1,(4c_ℓ²/(A_ℓℓ))^{1/4}} with A_ℓ = the layer-norm constant C_{W_ℓ}.
For FIXED ℓ, as d → ∞: (ε_ℓm^{3/4}+2L_m+8)⁴ = ε_ℓ⁴m³(1+o(1)) since
L_m/m^{3/4} → 0 — the order of limits (d first, then ℓ) is exactly what makes
a c_ℓ-dependent strip legitimate. Hence inner limsup_d M/m⁴ ≤ (A_ℓ/4)ε_ℓ⁴,
and in BOTH branches (A_ℓ/4)ε_ℓ⁴ ≤ c_ℓ²/ℓ: unsaturated branch is an exact
identity (A/4)(4c²/(Aℓ)) = c²/ℓ; saturated branch ε = 1 ⟺ A/4 ≤ c²/ℓ
(checks D6/D6b, 20000 random triples). So c_ℓ^{−2}·limsup_d ≤ 1/ℓ → 0: the
strip r ≤ ε_ℓm^{3/4} closes in the nested c_ℓ^{−2}-normalized form — a strip
AT the critical scale even with c_ℓ → 0, exactly as the 76m11 refinement
claims. (Note ε_ℓ may → 0; the claim is per-ℓ scale, not a uniform strip —
the digest states this honestly.)

**Grade: criterion + all five corollaries PROVED given §2's package (3b's
p-bound and 3c's local bound are unconditional elementary facts, now
PROVED outright).**

---

## §4. ITEM (4): THE SHARPNESS BARRIER — PROVED with exact constants; scope statement CONFIRMED (with one precision added)

**The mock field.** Fix central K, t = t_m with L_m = o(t), t ≤ j*(k)−1. In
each layer k ∈ K take g_k = the (unique-up-to-rotation) unit vector in the
j = j*(k)−t Johnson component, scaled to counting energy ‖g_k‖² = m·C(m,k);
g = Σ_{k∈K} g_k.

**(a) It satisfies every input of the method.**
- Per-layer: ‖g|V_k‖² = m·C(m,k) — SATURATES §2(b) with C_W = 1.
- Global: E|g|² = 2^{−m}Σ_k mC(m,k) = m·p(K) ≤ m. ✓
- Diagonal: for a layer-k-supported field the diagonal of ‖T_mg‖² is EXACTLY
  D₀ = C(m−k,2)·Σ_y g(y)² (each y ∈ V_k is covered by C(m−k,2) points of
  V_{k+2}; brute-force certified on the full cube, check E2). So
  2^{−m}D₀ = Σ_{k∈K}C(m−k,2)·m·p_{m,k} ≤ (m³/2)p(K) = O(m³). ✓ — the
  diagonal bound is automatic from E|g|² ≪ m for ANY field; the mock cannot
  be excluded by it.

**(b) It attains the transfer bound.** By §1's identity at r = t:
λ_{m,k,j*(k)−t} = ¼(t+1)(t+2)(t+q_k+1)(t+q_k+2) = (¼+o(1))t⁴ UNIFORMLY over
the window, since q_k ≤ 2L_m+2 = o(t) — ratio-to-¼t⁴ deviation O(L_m/t)
(check E1). Band mass: M = 2^{−m}Σ_kλ(t)‖g_k‖² = (¼+o(1))·p(K)·t⁴·m, i.e.
  M/m⁴ = (¼+o(1))·p(K)·t⁴/m³,
matching the digest display exactly. At t = ε·m^{3/4}p(K)^{−1/4}:
M/m⁴ → ε⁴/4 ≠ 0 (exact arithmetic, check E3).

**(c) The barrier and its scope — CONFIRMED.** The transfer inequality (§2)
consumes ONLY: per-layer/global L² norms, the diagonal bound, and the
spectral multiplier data λ. The mock satisfies all of them (saturating the
first) yet holds Θ(m⁴) mass in the strip r ≤ t once t ≍ m^{3/4}p(K)^{−1/4}.
Hence NO argument consuming only {L² (global or per-layer), diagonal,
multiplier} inputs can close the band past t ≍ m^{3/4}p(K)^{−1/4} — on all
layers (p(K) ≍ 1) this is exactly t ≍ m^{3/4}, so §3(a)'s o(m^{3/4}) is
SHARP for these inputs, and the phase-diagram exponents of §3(b)-(d) are
sharp layerwise (the p(K)^{−1/4} scaling reproduces 7/8 − ρ/4 on thin sets).
The digest's conclusion is right: crossing m^{3/4} requires ARITHMETIC input
on g_{d,W} — the exchange correlations D₁/D₂ of B4 — the mock is not a prime
field and only prime-specific correlations distinguish it.
**Precision added (fail-closed):** the wall is stated for exactly the three
named input classes. An L^∞ input (|g| ≤ m pointwise, which the true prime
field satisfies) is OUTSIDE the wall's scope as stated: the single-mode mock
need not satisfy it after scaling. Nothing suggests L^∞ alone helps (it
cannot see phases), but the wall statement must carry the scope list
verbatim — recorded in the EXW entry below, W7-style.

**Grade: PROVED (barrier construction, attained constant ¼, diagonal
bookkeeping all exact); scope statement CONFIRMED as displayed, with the
L^∞ exclusion recorded.**

---

## §5. ITEM (5): CONSISTENCY with §105/CB-31's "θ = 3/4 sharp" — RECONCILED, no contradiction

CB-31 says: band total ≪ H⁴·E|g|², and θ = 3/4 is the sharp exponent FOR
THIS INPUT. That is a GLOBAL-MASS statement: it charges the full energy
E|g|² ≪ m to the collar, giving H⁴m = o(m⁴) ⟺ H = o(m^{3/4}), log⁴
precisely at H_m. The B1/B2 enlargement changes the INPUT, not the theorem:
the per-layer norm ‖g|V_k‖² ≤ C_W mC(m,k) (strictly finer, bought with the
CITED DMR slice mean — CB-31 never consumed it) lets the collar charge only
p(K)·m on a layer set K. The two claims meet exactly at p(K) ≍ 1:
- All layers: per-layer input reproduces R_m = o(m^{3/4}) — the SAME 3/4
  threshold; B1 is a log-refinement INSIDE θ = 3/4 (collar m^{3/4}/log m →
  any o(m^{3/4})), not a crossing of it.
- Beyond 3/4 happens ONLY on thin (ρ < 1/2) or displaced (A > 0) layer sets,
  where p(K) ≪ 1 makes the per-layer input strictly stronger; the exponent
  gain is exactly ¼log_m(1/p(K)) — i.e. 7/8 − ρ/4 = 3/4 + (1/2−ρ)/4 and
  the A²/2 term is ¼·(2A²) from the Gaussian layer mass. Nothing exceeds
  3/4 at full mass.
- §4's barrier certifies BOTH sharpnesses simultaneously: at p(K) = 1 it is
  the (finer-input) version of CB-31's 3/4-sharpness; at p(K) < 1 it shows
  the new exponents are also sharp for the enlarged input class.
**Resolution: CB-31's "3/4 sharp" was always input-relative (its own wording
says "the sharp exponent THIS INPUT allows"). B2 is the same theorem family
at the finer input; the phase diagram REFINES CB-31 and reduces to it at
p(K) ≍ 1. NO ERRATUM required; an annotation pointer on CB-31 ("sharp for
the global-mass input; see phase diagram for the per-layer refinement") is
proposed below.**

---

## §6. VERDICTS AND PROPOSED BANK ENTRIES

| Item | Verdict |
|---|---|
| (1) terminal identity, both cases + window bound | **PROVED** (unconditional; polynomial identity + independent trace certificate) |
| (2) transfer inequality | **PROVED-as-chain / CONDITIONAL-as-package** on CB-30 (CITED DMR) + F-NORM; P1 rider RESPECTED (cross-term-free route); no new conditionality |
| (3) criterion + (3a) all-layers | **PROVED** (given §2 package) |
| (3b) thin sets, incl. p ≤ 2/√m induction | **PROVED** (p-bound unconditional) |
| (3c) moderate deviation, incl. local binomial bound | **PROVED** in the reading q = \|k−m/2\|; the q = \|m−2k−2\| reading **REFUTED** (witness m=100, k=40) — notation erratum, math intact |
| (3d) curved band + shell budget | **PROVED** (Σα_r ≤ 1 construction verified, C ≈ 3.4 numeric) |
| (3e) ε_ℓ critical strip | **PROVED** (nested-limit logic exact in both branches) |
| (4) sharpness barrier | **PROVED** (exact mock, attained ¼, diagonal O(m³) automatic); scope confirmed + L^∞ exclusion recorded |
| (5) CB-31 consistency | **RECONCILED** — global-mass vs per-layer-mass inputs; no contradiction, no erratum; annotation proposed |

**Proposed bank entries (numbering for the adjudicator; suggested CB-35..40):**

- **CB-35 (terminal-coordinate identity).** λ_{m,k,j} = ¼(r+1)(r+2)(r+q_k+1)(r+q_k+2),
  r = j*(k)−j, q_k = |m−2k−2|, valid in both terminal cases (polynomial
  identity); in the window q_k ≤ 2L_m+2 and λ ≤ ¼(r+2L_m+4)⁴. PROVED.
- **CB-36 (layer-mass transfer inequality).** M(K;B)/m⁴ ≤ (C_W/m³)Σ_{k∈K}
  p_{m,k}(B_k+2L_m+8)⁴, CONDITIONAL on the per-layer norm ‖g|V_k‖² ≤
  C_W mC(m,k) (CITED-DMR central-slice mean, cross-term-free derivation —
  F-DMR respected; F-NORM carried). Criterion: Σp_kB_k⁴ = o(m³) closes the
  band; all-layers corollary R_m = o(m^{3/4}) (supersedes the CB-31 collar
  as the strip statement of record).
- **CB-37 (binomial layer-mass toolkit — unconditional).** (i) max_k p_{m,k}
  ≤ 2/√m via (3n+1)q_n² ≤ 1 induction; (ii) local bound p_{m,k} ≤
  (2/√m)exp(−((q−1)₊)²/(m/2+q+1)) with **q = |k−m/2|** (two-parity
  induction + exhaustive m ≤ 1500; FALSE for q = |m−2k−2| — witness
  banked). PROVED.
- **CB-38 (phase diagram).** Thin θ < 7/8−ρ/4; moderate-deviation θ <
  7/8+A²/2−ρ/4 (outer strip 3/4+A²/2; η₀ = 0.17 anchors 0.835/0.960);
  simultaneous curved band B^curv ≍ m^{7/8}e^{E/4}/((q+1)^{1/4}√log(q+2)ω_m)
  with shell budget Σα_s ≤ 1. Conditional as CB-36.
- **CB-39 (ε_ℓ critical-strip lemma).** ε_ℓ = min{1,(4c_ℓ²/(A_ℓℓ))^{1/4}}
  closes r ≤ ε_ℓm^{3/4} in the nested c_ℓ^{−2}-normalized form:
  (A_ℓ/4)ε_ℓ⁴ ≤ c_ℓ²/ℓ in both branches. PROVED.
- **CB-40 = ★ THE EXW WALL (exchange wall — candidate ADOPTED, scope-pinned).**
  A deterministic single-mode field with per-layer energy mC(m,k), global
  E|g|² = mp(K) ≤ m, and diagonal 2^{−m}D₀ ≤ m³/2 attains band mass
  (¼+o(1))p(K)t⁴/m³·m⁴ at r = t. Consequently NO argument consuming only
  {global L², per-layer L², diagonal, spectral multipliers} can close the
  (MJ) strip past t ≍ m^{3/4}p(K)^{−1/4}; arithmetic input on g_{d,W} (the
  D₁/D₂ exchange correlations, B4) is REQUIRED. The (MJ)-analogue of W7
  ("the primality must be spent"). SCOPE FENCE: the wall statement is
  exactly the four named input classes; L^∞/pointwise inputs are outside
  its scope as proved (no claim either way). Combined with B4's exact
  equivalence, the open content of (MJ) is now provably exactly the
  exchange dispersion beyond the m^{3/4}-scale strips.

**Errata/pointers proposed:** (i) CB-31 annotation ("input-relative
sharpness; per-layer refinement in CB-36/38"); (ii) triage B2 notation
erratum: q in the local bound and curved band is the k-deviation |k−m/2|,
NOT B1's q_k = |m−2k−2|; (iii) F-NORM extended to cover the garbled
"ν² = (log ι/2)ν" display (weight convention owed on manuscript sighting —
mathematically inert, §2(b)).

## §7. DIAL AND DISCIPLINE

**DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED** (dial-free front;
nothing here touches the critical path; (MJ)/(3.2)/(QF) all remain open;
no closure claimed). Certificate: `FABLE_B1MJ_TERMINAL_AUDIT_check.py`
(vault copy; scratchpad original `b1mj_terminal_check.py`; 27/27 PASS,
exit 0). §94 discipline applied at every identification (UP/DOWN spectra
re-certified by trace test; q-notation collision pinned by refutation
witness rather than glued). NO PUBLISHING — vault only.
