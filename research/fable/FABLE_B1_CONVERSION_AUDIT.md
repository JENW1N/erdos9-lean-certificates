# FABLE_B1_CONVERSION_AUDIT — adjudication of the A6 conversion-table conflict (batch-1's decisive item)

**VERDICT: CONVERSION-IMPROVED-AS-REPAIRED (PENDING second confirmation, canon discipline).**
The window's table **b(γ) = 30/13 (γ ≤ 5/18); 30/(8+18γ) (5/18 < γ < 7/18); 2 (γ ≥ 7/18)**
is CORRECT conditional exponent bookkeeping on the audited machinery — but the window's
OWN route (as digested: squared-detector consumption ONLY) has a **GAP on γ ∈ (11/36, 7/18)**:
the k = 3 classical peak (length ν = 5/18, value 2/3) is NOT cut by the squared consumption
((5/18)/γ > 2/3 for every γ < 5/12, i.e. on the entire claimed range). **REPAIR (this audit,
same premise, same riders): consume the premise on ALL bounded powers D^k, 2 ≤ k ≤ O(1/δ₀).**
Every classical peak is then cut for γ > 5/18 and the full table holds. Adjudication of the
DC conflict: **lane (a) — a LEGITIMATE alternative consumption of the same premise. DC is
NON-OPTIMAL, not wrong**; the record calculus takes the min, and 30/(8+18γ) < min(30/13, 1/γ)
on the whole strict range. **γ₀ drops 13/30 → 5/18; b = 2 at γ = 7/18 (was 1/2).**
The analogous rebalancing applies to the DD axis: **η₀ drops 53/65 → 3/5 = 39/65, with
b = 2 already at η = 4/5** (computed §5, same PENDING grade).
**THE DIAL DOES NOT MOVE: b\* = 30/13 at σ = 7/10, c\* = 2/15 — UNMOVED.** Everything here
prices hypothetical dents; no γ > 0 or η > 0 is proved (𝒟\*′ blocks both, §107/§111).

(2026-07-21, session b3ba2db7. Sources re-read from disk: FABLE_BATCH1_TRIAGE.md PART A
(the vaulted digest — the full window texts are NOT available; this audit works from the
digest's verbatim-faithful displays); MATH_NOTES §38, §39 (GM2/J2/EDGE), §75, §76, §79
(insertion arithmetic + L3), §80, §107 (Theorem DC), §111 (Theorem DD + reprice + DD-E1),
§115, §116; FABLE_DENT_VERDICT.md IN FULL; FABLE_DD_AUDIT.md IN FULL; FABLE_MASTER_CHAIN.md
L3 row. Script: `b1_conversion_check.py` (scratchpad; vault copy
`FABLE_B1_CONVERSION_check.py`) — exact Fractions, piecewise-linear sup solved exactly at
line-intersection breakpoints: **80/80 PASS**. §94 discipline applied throughout; no glued
identifications. Vault only.)

---

## §1. The standing record reconstructed from the bank (baseline for the audit)

All at σ = 7/10, X = qT, exponents base X. The banked b₀ = 30/13 (§39 GM2 envelope
15/(5σ+3); §79 "insertion arithmetic EXACT: b(5/13, 7/10) = 30/13"; L3: "class-I powering,
class-II Y = X^{1/2}... y: 5/13 → 1/2") is EXACTLY the classical two-class insertion:

- **Class-I** (detector lengths N = X^ν, δ₀ ≤ ν < y): raise D_N to the k-th power
  (k = O(1/δ₀) bounded — the banked standing condition, §79). D_N^k is a mission-normalized
  detector of length N^k, value V^k = (N^k)^{7/10} (σ preserved). The discrete hybrid
  family mean value (the SAME display the batch's A1 skeleton derives:
  Σ_{ψ mod c} Σ_{t∈T_ψ} |Σ a_n ψ(n) n^{−it}|² ≪ (c(1+U) + P log 2P)(log 2P)^{O(1)} Σ|a_n|²,
  fixed modulus, orthogonality + MV + 1-separated Sobolev sampling — unconditional at EVERY
  2^j) gives, per power k, with Q_I = q(1+U) ≤ 2X:
      R ≪ X^ε · X^{C_k(ν)},   **C_k(ν) = max(3kν/5, 1 − 2kν/5)**
  (branch 1 = P²/V_P², branch 2 = Q_I·P/V_P², P = N^k). The classical class-I estimate is
  f(ν) = min_k C_k(ν): peaks **3(k+1)/(5k+3) at ν = 5/(5k+3)** (crossing of C_{k+1}-inc
  with C_k-dec), valleys 3/5 at kν = 1. Global peak: **k = 2: 9/13 at ν = 5/13** (next:
  k = 3: 2/3 at ν = 5/18; k = 4: 15/23; ↓ → 3/5). On [1/3, 1/2] this is exactly the
  window's (14)/(15): **f(ν) = min(9ν/5, 1 − 4ν/5)** — script-confirmed. (So "the classical
  two-power estimate" = the k ∈ {2,3} powered hybrid MVT for the two-power-modulus family;
  its general-σ crossing value 3(1−σ)/(2−σ) ÷ (1−σ) = 3/(2−σ) is the Ingham piece — the
  insertion IS the classical zero-density proof in family form.)
- **Class-II** (lengths ≥ Y = X^y): the fourth moment = the SAME hybrid MVT applied to the
  squared class-II polynomial: R_II·V⁴ ≪ X^ε(Q_I + Y²)·Y² ⟹ **R_II ≪ X^{1+ε}Y^{−4/5}**
  (V = Y^{7/10}, Y ≤ X^{1/2}). Exponent 1 − 4y/5.
- **Balance**: sup_{ν≤y} f(ν) = 9/13 at y = 5/13 = 1 − 4y/5 ⟹ e₀ = 9/13,
  **b₀ = e₀/(1−σ) = 30/13** ✓ (script §2; reproduces §79's exact insertion row).

## §2. Task (1): the window's chain re-derived from scratch — every step

**(i) Squared-detector legitimacy against the mission normalizations (audit item (2)+(4)).**
D_N² has support (N², 4N²] — split into TWO dyadic blocks (O(1) sub-systems, X^ε-harmless);
each is a mission detector with M = N², V_new = V²/2. Checks, all PROVED-level:
- Coefficients c_m = Σ_{n₁n₂=m} b_{n₁}b_{n₂}: |c_m|² ≤ d(m)Σ_{n₁n₂=m}|b_{n₁}|²|b_{n₂}|²
  (CS over the ≤ d(m) divisor splittings), d(m) ≪ m^ε for m ≤ 4N² ≤ X², hence
  **Σ|c_m|² ≪ X^ε(Σ|b_n|²)² ≪ X^ε N² = X^ε M — the mission coefficient hypothesis is KEPT.**
  (Worst case b ≡ 1: Σ_{n≤N²}d(n)² ≍ N² log³N ≪ X^ε N² ✓ — the task's named check.)
- Rows: SAME selected rows, per-character 1-separated in the same length-U interval ✓;
  U ≤ max(1, V_old²/q) ⟹ U ≤ max(1, V_new²/q) a fortiori (V_new ≥ V_old²/2 ≥ V_old for
  V_old ≥ 2) ✓; Q_I = q(1+U) UNCHANGED, and Q_I ≤ 2max(q, V_old²) ≤ 2X ✓ (the window's
  Q_I ≤ X^{1+ε} uses the ORIGINAL U — correct).
- V-bookkeeping: |D_N| ≥ V = N^{7/10} ⟹ |D_N²| ≥ V² = N^{7/5} = (N²)^{7/10}: σ = 7/10
  preserved; mission floor V ≥ M^{1/2+δ₀} holds at the same δ₀ for δ₀ ≤ 1/5 ✓.
- Value-selection: the rows satisfy |D_{N²}(row)| ≥ V_new by construction — the squared
  system IS a mission value-selected system. Consuming the premise on it invokes EXACTLY
  DC's existing **quantifier-uniform-hypothesis rider** (the premise ranges over all
  mission-normalized value-selected systems); the ONE scope note: the hypothesis class must
  include power-convolution coefficient systems (it does — the mission spec constrains only
  Σ|b|², which is verified above). **No new rider.**

**(ii) (17)/(18) re-derived.** Premise on the squared system + Halász with the banked
diagonal (audited form, DD_AUDIT §1: R²V² ≪ X^ε M(MR + G_off)):
R²N^{14/5} ≪ X^ε(N⁴R + N²·Q_I^{1/2}R^{2−γ}) ⟹
**R ≪ X^ε(N^{6/5} + (X^{1/2}N^{−4/5})^{1/γ})** ✓ exactly the window's display
(branch-2 exponent 2 − 14/5 = −4/5, script §8). In general-k form (used in §3): the premise
on D^k gives **G_k(ν) = max(3kν/5, (1/2 − 2kν/5)/γ)** — which is precisely DC's OWN branch
pair evaluated at effective length μ_eff = kν (DC branch-2 e_off = (μ(1−2σ) + m/2)/γ at
m = 1, μ = kν). The powered systems EXTEND the reachable μ per detected zero — nothing else.

**(iii) Branch meeting (20).** 9ν/5 = (1/2 − 4ν/5)/γ ⟺ ν(9γ+4)/5 = 1/2 ⟺
**ν_L = 5/(8+18γ)**, common value **9/(8+18γ)** ✓ exact (script §1). The cut of the 9/13
peak requires G_2(5/13) < 9/13 ⟺ (5/26)/γ < 9/13 ⟺ **γ > 5/18 EXACTLY** — the threshold,
re-derived; equality at γ = 5/18 (tie). ν_L ∈ (1/3, 5/13) on the claimed γ-range, inside
the validity range of (14)/(15) ✓.

**(iv) Class-II input (audit item (1)): FAMILY-LEGITIMATE, and upgradeable from CITED.**
R_II ≪ X^{1+ε}Y^{−4/5} is NOT an L-function fourth moment needing conductor-scope care —
it is the hybrid fourth moment = the discrete hybrid MVT applied to the squared length-Y
polynomial (derivation in §1; three lines from the A1-window's display, which is itself
convergent ≥8× in the batch and standard Montgomery–Vaughan/Gallagher technology).
Single-modulus orthogonality, valid at EVERY j (primitive-restriction is a subset of
nonnegative terms; conductor scope 2^j ≥ X^{2/15} irrelevant for an upper bound);
divisor-squared coefficient sum absorbed by X^ε. **Grade: PROVED-derivable from banked/
convergent displays** (recommend banking the 3-line derivation with A1).

**(v) Rebalancing (22)–(23).** 1 − 4y/5 = 9/(8+18γ) ⟹ **y = (5/4)(1 − 9/(8+18γ))**;
range check ✓ exact: y(5/18) = 5/13 (the standing cutoff — consistency), y(7/18) = 1/2,
strictly monotone ⟹ y ∈ (5/13, 1/2) on the open range ✓. Endpoints of the table:
γ = 5/18 → 30/13 (tie), γ = 7/18 → 2, strict monotonicity ✓ (script §1).

## §3. THE GAP (Finding B1-F1) and the repair (this audit's theorem)

**Finding B1-F1: the squared-only route does NOT deliver its table on γ ∈ (11/36, 7/18).**
The class-I sup ranges over ALL lengths ν ∈ [δ₀, y], including the k = 3 classical peak at
ν = 5/18 (value 2/3) — and 5/18 < 5/13 < y always. The squared consumption there:
G_2(5/18) = max(1/3, (5/18)/γ), and (5/18)/γ < 2/3 ⟺ γ > 5/12 — FALSE on the entire
claimed range (γ < 7/18 < 5/12). **The ν = 5/18 peak is uncut; the class-I sup is ≥ 2/3,
which exceeds the claimed 9/(8+18γ) exactly when γ > 11/36** (9/(8+18γ) = 2/3 ⟺ γ = 11/36,
exact). Script §3: at γ = 1/3 the true squared-only exponent is 2/3 > 9/14; the table row
b(1/3) = 15/7 is NOT delivered; a fortiori b = 2 at γ = 7/18 is not delivered (sup 2/3 >
3/5). On γ ∈ (5/18, 11/36] the squared-only route IS complete (script: exact equality at
γ = 2/7, 3/10, 11/36). [Fail-closed caveat: the digest reproduces load-bearing displays,
not full texts; if the window's (7.x) blocks handled higher powers, B1-F1 is a digest gap,
not a window gap. As digested: GAP.]

**Repair B1-R1 (PROVED as bookkeeping, same premise class, same riders): consume the
premise on D^k for ALL 2 ≤ k ≤ K(δ₀) = O(1/δ₀).** Each D^k is mission-normalized by the
§2(i) checks verbatim (d_k(m) ≪_k X^ε keeps the coefficient bound; σ preserved; same rows;
same Q_I). Exact structure (all script-verified, §4):
- G_k cuts the classical peak k (value 3(k+1)/(5k+3)) iff γ > (k+3)/(6(k+1)) — thresholds
  5/18 (k=2) > 1/4 (k=3) > 7/30 (k=4) > … so **γ > 5/18 cuts EVERY peak simultaneously**.
- Cut-peak values (crossing C_{k+1}-inc with G_k-dec): ν̂_k = 5/(6(k+1)γ+4k), value
  **3(k+1)/(6(k+1)γ+4k) = 3/(6γ + 4k/(k+1))** — strictly decreasing in k ⟹ global sup at
  k = 2: **9/(8+18γ)**, i.e. exactly the claimed exponent; deeper peaks fall strictly below;
  the kν = 1 valleys (3/5, premise-free diagonal floor) obey 3/5 ≤ 9/(8+18γ) ⟺ γ ≤ 7/18 —
  the floor meets the target EXACTLY at the b = 2 endpoint (the method's absolute floor is
  b = 2, as it must be).
- With the §2(v) cutoff, class-I sup = class-II = 9/(8+18γ): **e(γ) = 9/(8+18γ),
  b(γ) = 30/(8+18γ)** — verified EXACT at γ = 2/7, 3/10, 11/36, 1/3, 7/20, 13/36, 7/18
  (full piecewise-linear sup over [δ₀, y], δ₀ = 1/10, K = 30, breakpoint-exact).

Scope notes carried by the repaired statement: (i) lengths ≥ X^{δ₀} with k ≤ O(1/δ₀) —
the SAME standing condition the banked b₀ = 30/13 already carries (§79); (ii) the table is
a σ = 7/10 point statement; the strip-peak/record consequence needs the open σ-neighborhood
version (continuity of both sides in σ; same degeneracy structure as DC's window
(2−3γ, 3γ−3/5) collapsing to {7/10} at threshold — the three convergent one-block windows
((7.5)/(7.6), (8.4)) state exactly this γ > 5/18 binding-point criterion); (iii) riders =
DC's set verbatim (L3 CITED-W, POL-SAT covered scope, PF-0(β), quantifier-uniform
hypothesis — now explicitly covering powered systems).

## §4. Task (2): reconciliation with Theorem DC — lane (a), and why no DC corner caps it

**DC is CORRECT and UNTOUCHED as the price of ITS chain**; the window's chain is a
DIFFERENT consumption of the SAME premise, and the record calculus takes the min. The
mechanism, precisely: DC's four-corner analysis is the sup over configurations OF ITS OWN
chain — the premise consumed once, at the delivered length μ ∈ [1/2, 1], against the full
(μ, m, ρ) corner structure; its cap 1/γ beats the canon envelope only on σ ∈ (2−3γ, 3γ−3/5)
⟹ γ₀ = 13/30. The A6 route is a POINTWISE-IN-LENGTH min: at each class-I length ν it uses
whichever of {classical C_k, premise-priced G_k} is smaller, then takes sup over ν. Neither
tool alone beats 30/13 there (classical sup = 9/13; DC's uniform value 1/γ > 30/13 for
γ < 13/30) — **the min of the two chains beats both because they bind at different lengths**
(classical binds at ν = 5/13; the premise branch is used only near the classical peaks).
This pointwise combination is a configuration of neither DC's corner sweep nor the canon
envelope; no non-binding block of DC caps it — the only caps in the new chain are the k = 3
peak (B1-F1, repaired) and the 3/5 diagonal floor (= b = 2, respected). Checked exactly:
30/(8+18γ) < 1/γ ⟺ γ < 2/3 — TRUE on the whole range; strict improvement over
min(30/13, 1/γ) at every tested γ including DC's paying window (script §5: e.g. γ = 9/20:
2 < 20/9). **Conclusion: lane (a). DC becomes NON-OPTIMAL on γ > 5/18; γ₀ = 5/18 is the
new γ-axis dent threshold (as-repaired, PENDING second confirmation).**

## §5. Task (3): the corrected price lists, both axes

**γ-axis (G_off ≪ X^ε Q_I^{1/2}R^{2−γ}), REPAIRED-A6, supersedes DC's list on γ > 5/18:**

| γ | b(γ) | c* = 1−2/b = (7−18γ)/15 | note |
|---|---|---|---|
| ≤ 5/18 | 30/13 | 2/15 | UNMOVED (tie at 5/18) |
| 3/10 | 150/67 | 8/75 | first strict move |
| 1/3 | 15/7 | 1/15 | |
| 7/20 | 300/143 | 7/150 | |
| 13/36 | 60/29 | 1/30 | midpoint sample |
| 7/18 | 2 | 0 | FULL TARGET (was γ = 1/2) |

(c*-formula exact on the middle range; c*(5/18) = 2/15 ties the standing dial constant.)
Milestones: any γ > 5/18 moves the dial; γ = 7/18 gives b = 2 — the R^{1/2}-gap fraction
needed for full strength drops from 100% (DC would need γ = 1/2) to 7/9 of it.

**η-axis ((6.6)_η: Σ_{i≠j}|G_ij|² ≪ X^ε M^{1−η}Q_I R, M-dent normalization per DD-E1) —
the SAME powered rebalancing applied to DD's chain (this audit's computation):** premise on
D^k gives branch-2 R ≪ (N^k)^{3−η}Q_I/V^{4k}, i.e. H_k(ν) = max(3kν/5, 1 + kν(1/5−η)) —
DD's ρ-free collapse e_off = 1 + μ(3−η−4σ) at μ_eff = kν. H_k-dec cuts the classical peak
k iff 2k < k(5η−1) ⟺ **η > 3/5, uniformly in k** (script §6). Cut-peak values
3(k+1)/(k(5η+2)+3), max at k = 2: e(η) = **9/(10η+7)**; rebalanced cutoff
y = (5/2)(5η−1)/(10η+7) (ties 5/13 at η = 3/5, hits 1/2 at η = 4/5):

| η | b(η) = 30/(10η+7) | c* = (8−10η)/15 | note |
|---|---|---|---|
| ≤ 3/5 | 30/13 | 2/15 | UNMOVED (tie at 3/5 = 39/65) |
| 2/3 | 90/41 | 4/45 | |
| 7/10 | 15/7 | 1/15 | |
| 3/4 | 60/29 | 1/30 | |
| ≥ 4/5 | 2 | 0 | FULL TARGET (was η = 1) |

**η₀ = 53/65 → 3/5 = 39/65 (drop 14/65); b = 2 at η = 4/5, not 1.** DD's exact witness
reprices: η = 13/15 > 4/5 now yields b = 2 at σ = 7/10 itself (was b* = 9/4 at σ* = 11/15).
Verified exact at η = 5/8, 2/3, 7/10, 3/4, 31/40 + floor rows η = 4/5, 13/15, 1 (script §6).
Same grade and riders as the γ-side table; both PENDING second confirmation. (Consistency:
the lossy two-step γ = η/2 map would suggest 5/9 — invalid, the implication fails off
R ≍ M (DENT_VERDICT §4); 3/5 is the honest direct threshold.) The §111 reprice rule keeps
its FORM (pair-ℓ² → η-axis, ℓ¹/sup → γ-axis, census → off-chain) with thresholds
**5/18 (γ) and 3/5 (η)** once a second confirmation lands.

## §6. Fail-closed inventory

**PROVED this audit (script-certified, 80/80 exact):** the standing-record reconstruction
(§1: classical peaks/valleys, y = 5/13 balance, b₀ = 30/13); squared-system mission-
normalization checks incl. coefficient preservation (§2(i)); (17)/(18); ν_L and threshold
arithmetic; the class-II input's identification as the hybrid fourth moment + family
legitimacy (§2(iv)); **Finding B1-F1** (exact failing configuration ν = 5/18, breakpoint
γ = 11/36); **Repair B1-R1** (all-powers consumption ⟹ e(γ) = 9/(8+18γ) exact on both
sides of 11/36); DC-reconciliation lane (a) with strict-min verification; the η-axis
analogue e(η) = 9/(10η+7), η₀ = 3/5, b = 2 at 4/5; both c*-lists. **CITED (unchanged
grade):** the discrete hybrid MVT display (A1-convergent ≥8×, standard); DC (ACCEPTED,
§107); DD (PROVED, §111); banked diagonal G_diag ≪ MR; canon envelope pieces. **NOT
claimed:** any unconditional dent (𝒟\*′ stands on both axes); any change to DC/DD as
prices of their own chains; any POL-SAT progress; the strip-peak σ-window beyond the
continuity remark (§3(ii)); any (MJ)/census statement. **Ledger owed on acceptance:**
(a) record A6 as CONVERSION-IMPROVED-AS-REPAIRED with B1-F1/B1-R1; (b) the two new
threshold constants 5/18 (γ) / 3/5 (η) + tables, PENDING-SECOND-CONFIRMATION; (c) bank
the class-II fourth-moment derivation with A1; (d) update the §111 reprice-rule thresholds
on confirmation; (e) second independent confirmation workflow (fresh session, no shared
script) before any banking.

**VERDICT: CONVERSION-IMPROVED (as repaired; PENDING second confirmation). DIAL: b\* =
30/13 at σ = 7/10, c\* = 2/15 — UNMOVED. NO PUBLISHING — vault only.**
