# FABLE_G2_GAMMA_STRIP — gate (G2-γ): executed σ-strip analysis of the A6-repaired conversion table

**VERDICT: CORNER-CAPPED.** The candidate table b_A6(γ) = 30/(8+18γ) is CONFIRMED as the
per-σ price at σ = 7/10 and generalizes cleanly to every σ ∈ (1/2, 25/32) — but as a FAMILY
(strip) record it is capped by the **sliding Ingham corner**: the strip-peak of the record
envelope sits at **σ_c(γ) = (4−6γ)/(5−6γ) < 7/10**, where the premise has NOT yet cut the
k = 2 classical peak, and the family record is only

**b\*(γ) = 30/13 (γ ≤ 5/18); (5−6γ)/(2(1−γ)) (5/18 < γ < 1/2); 2 (γ ≥ 1/2)**, c\*(γ) = (1−2γ)/(5−6γ).

(5−6γ)/(2(1−γ)) > 30/(8+18γ) STRICTLY on the whole open range (exact factorization:
(5−6γ)(8+18γ) − 60(1−γ) = −2(18γ−5)(3γ−2) > 0 on (5/18, 2/3)). **The threshold γ₀′ = 5/18
SURVIVES strip-uniformly** (b\*(γ) < 30/13 ⟺ γ > 5/18, and b\* < min(30/13, 1/γ) = DC's
record on the whole band — verified exactly); **the b = 2 endpoint moves 7/18 → 1/2**,
i.e. back to DC's endpoint: the all-powers repair improves the RATE of the dent but not the
full-strength point once the strip is enforced. No conductor, U-regime, or block-scale
corner caps anything (all non-binding for γ ≤ 1/2, §5). **THE DIAL DOES NOT MOVE: b\* =
30/13 at σ = 7/10, c\* = 2/15 — UNMOVED** (everything conditional on (G_off^γ); 𝒟\*′ stands).

(2026-07-21, session b3ba2db7, gate (G2) of FABLE_B1_DIAL_VERDICT §2.4. Sources re-read from
disk: FABLE_B1_CONVERSION_AUDIT.md IN FULL, FABLE_B1_DIAL_VERDICT.md IN FULL, MATH_NOTES
§107 (Theorem DC + DC-E1), §111. Script: `g2_gamma_strip.py` (scratchpad; vault copy
`FABLE_G2_GAMMA_STRIP_check.py`) — exact Fractions, breakpoint-exact piecewise-linear sups,
the FULL sup/inf over (ν, y, k) executed at every grid point: **28321/28321 PASS**. §94
discipline; grades PROVED/CITED/CONDITIONAL as marked; fail-closed. Vault only.)

---

## §1. Task (1): the three ingredients at general σ ∈ (1/2, 25/32)

Detector length N = X^ν, V = N^σ; powered system D^k has P = N^k, V_P = P^σ (σ preserved —
the CONVERSION_AUDIT §2(i) mission-normalization checks are verbatim σ-uniform: the divisor
bound, row inheritance, U a-fortiori, Q_I unchanged carry no σ-dependence). m := kν.

**(i) Classical powered branches.** Hybrid MVT with Q_I ≤ 2X (ρ-free):
**C_k(ν,σ) = max(2m(1−σ), 1 + m(1−2σ))**. Peaks (C_{k+1}-inc × C_k-dec):
ν_k = 1/(k+2(1−σ)), value p_k(σ) = 2(k+1)(1−σ)/(k+2(1−σ)), strictly decreasing in k
(σ > 1/2); k = 1 peak at ν = 1/(3−2σ) > 1/2 — always outside class-I range. Global in-range
peak k = 2: ν₂ = 1/(4−2σ), **p₂(σ) = 3(1−σ)/(2−σ)** — b-units 3/(2−σ), the Ingham piece.
Valleys at m = 1: 2(1−σ) = the b = 2 floor. At σ = 7/10 this is exactly §1 of the
conversion audit (peaks 3(k+1)/(5k+3) at 5/(5k+3)) ✓ script-checked.

**(ii) Premise consumption at general σ.** Halász with the banked diagonal on D^k
(premise-legal iff m ∈ [1/2, 1] — the mission M-window; this is the block-scale sweep):
R²V_P² ≪ X^ε(P²R + P·Q_I^{1/2}R^{2−γ}) ⟹ **G_k(ν,σ,γ) = max(2m(1−σ), (1/2 + m(1−2σ))/γ)**
— DC's own branch pair at μ_eff = m, exactly as at σ = 7/10. Conductor legality (the
DC-E1-genre issue, §5(v)): the unsplit branch needs U = T ≤ V_P²/q ⟺ 2σm ≥ 1 (ρ-free);
for 2σm < 1 the U-cap forces splitting and the honest branch price is the ρ-sup over the
two truncated displays — computed in §5(v); for γ ≤ 1/2 the ρ-sup EQUALS the naive value
(attained legally at the ρ = 1 corner), so G_k as displayed is the correct conductor-uniform
price on the entire table range. PROVED (identities in §5(v), script-certified).

**(iii) Class-II at general σ (B1-BANK-11).** R_II·V⁴ ≪ X^ε(Q_I + Y²)Y², Q_I ≍ X, Y² ≤ X:
**e_II(y,σ) = 1 + 2y(1−2σ)**, every 2^j, ρ-free. Structural identity (script-exact):
e_II(ν₂,σ) = p₂(σ) for EVERY σ — the classical balance always sits at y = ν₂ with value
p₂; the σ = 7/10 coincidence (y = 5/13, 9/13) is the general rule. So the classical route
reproduces Ingham 3/(2−σ) at every σ: the insertion IS the classical proof in family form.

## §2. Task (2): the executed sup/inf and the per-σ closed form

Cut structure (all script-verified on the full grid): G_k-dec cuts classical peak k iff
γ > γ_k(σ) = [k(3−4σ) + 2(1−σ)]/[4(k+1)(1−σ)], **strictly decreasing in k** (derivative
∝ (1−2σ) < 0) — so γ > γ₂(σ) cuts EVERY peak simultaneously: the B1-R1 all-powers repair
is σ-uniform. **γ₂(σ) = (4−5σ)/(6(1−σ))** (= 5/18 at σ = 7/10 ✓; = 1/14 at 25/32; → 1/2 as
σ → 1/2⁺). Cut-peak values ê_k = (k+1)(1−σ)/D_k, D_k = 2(k+1)(1−σ)γ + k(2σ−1), strictly
decreasing in k ⟹ global sup at k = 2:

**e_A6(σ,γ) = 3(1−σ)/D, D(σ,γ) = 2(2σ−1) + 6γ(1−σ); b_A6(σ,γ) = 3/D** (= 30/(8+18γ)
at σ = 7/10 ✓). Rebalance y\*(σ,γ) = (1 − e_route)/(2(2σ−1)); y\* = ν₂ at γ = γ₂ (tie),
y\* = 1/2 exactly at γ_floor(σ) = (7−8σ)/(12(1−σ)) (where b_A6 = 2; = 7/18 at 7/10 ✓);
y\* ∈ (ν₂, 1/2] and the k = 2 cut-peak position m̂ = 1/D ∈ [1/2, 1] on the whole improving
range γ ∈ (γ₂, 2/3) — all legality windows verified. **Executed optimization:** exact
piecewise-linear sup over ν ∈ [δ₀, y] (δ₀ = 1/10, k ≤ 10, ALL pairwise line intersections
+ legality boundaries as breakpoints), inf over y checked by balance + two-sided
perturbation, at every (σ, γ) on a 26-point σ-grid × 16 γ-values (γ ≤ 1/2), Fractions only:

**e_route(σ,γ) = max(2(1−σ), min(3(1−σ)/(2−σ), 3(1−σ)/D)) EXACTLY at every grid point**
— sup = closed form, balance exact, y\*-optimality confirmed both directions, σ = 7/10
column reproduces the audited table verbatim (9/13 / 9/(8+18γ) / floor 3/5). PROVED
(conditional bookkeeping, same premise class, same riders as B1-R1).

## §3. The per-σ price table (point statements — these SURVIVE)

**b(σ,γ) = max(2, min( 3/(2−σ), 15/(5σ+3), 3/(2(2σ−1)+6γ(1−σ)) ))** on σ ∈ (1/2, 25/32);
b = 2 for σ ≥ 25/32 (mission-given, no constraint needed). DC's σ-uniform 1/γ is SUBSUMED:
3/D < 1/γ ⟺ γ < 2/3 at EVERY σ (exact, script) — the A6 route strictly beats DC pointwise
on the entire strip for γ < 2/3. Improvement thresholds: over Ingham at γ > γ₂(σ) (binding
canon for σ ≤ 7/10); over the two-power piece at γ > γ_H(σ) = (13−15σ)/(30(1−σ)) (binding
for σ ≥ 7/10); γ_H ⋛ γ₂ ⟺ σ ⋛ 7/10, equality 5/18 at 7/10 (the audited point is exactly
the crossing of the two regimes). Right shoulder: nontrivial per-σ gains on
γ ∈ (γ_H(σ), γ_floor(σ)) up to 25/32 (e.g. γ_H(25/32) = 41/210, γ_floor(25/32) = 2/7) —
all strictly below the strip peak, hence never record-binding.

## §4. Task (3), THE DECISIVE QUESTION: the strip record is CORNER-CAPPED

b_A6(σ,γ) is strictly DECREASING in σ (γ < 2/3) while Ingham 3/(2−σ) is increasing; they
cross exactly at γ = γ₂(σ), i.e. at **σ_c(γ) = (4−6γ)/(5−6γ)** (σ_c(5/18) = 7/10,
σ_c(1/3) = 2/3, σ_c(1/2) = 1/2 — the peak slides down the Ingham branch as γ grows). For
σ < σ_c the k = 2 classical peak is UNCUT (γ < γ₂(σ)) and no tool combination escapes it:
at ν₂ every alternative (k = 1 not premise-legal below m = 1/2 and classically worse;
C₃-inc = p₂ at the peak by definition; higher k worse; smaller cutoff y < ν₂ forces
e_II(y) > p₂ by the §1(iii) identity) — the record there is Ingham, PROVED within the
route's tool set. Hence the strip-peak of the family record is at σ_c(γ), value
3/(2−σ_c) = **(5−6γ)/(2(1−γ))**, attained at an interior peak (strict on both sides,
script-verified with σ_c and σ_c ± 1/64 in the grid):

| γ | candidate 30/(8+18γ) | **strip record b\*(γ)** | DC min(30/13, 1/γ) | c\*(γ) strip |
|---|---|---|---|---|
| 5/18 | 30/13 | 30/13 (tie) | 30/13 | 2/15 |
| 3/10 | 150/67 | **16/7** | 30/13 | 1/8 |
| 1/3 | 15/7 | **9/4** | 30/13 | 1/9 |
| 13/36 | 60/29 | **51/23** | 30/13 | 5/51 |
| 7/18 | 2 | **24/11** | 30/13 | 1/12 |
| 13/30 | 2 | **36/17** | 30/13 (tie pt) | 1/18 |
| 9/20 | 2 | **23/11** | 20/9 | 1/23 |
| 1/2 | 2 | **2** | 2 | 0 |

The candidate table is the σ = 7/10 COLUMN of the per-σ price, not the strip record; the
family statement must use b\*(γ) = (5−6γ)/(2(1−γ)). Both directions verified exact:
b\* > 30/(8+18γ) on (5/18, 1/2) (factorization −2(18γ−5)(3γ−2)); b\* < min(30/13, 1/γ) on
the same range (so the γ-axis dent threshold **γ₀′ = 5/18 stands**, and DC stays
non-optimal there — lane (a) unchanged). c\*(γ) = (1−2γ)/(5−6γ): ties 2/15 at 5/18,
reaches 0 only at γ = 1/2.

## §5. Task (3)+(4): the corner sweep (DC four-corner discipline)

**(i) σ → 25/32:** non-binding. b = 2 already given for σ ≥ 25/32; the strip peak lives at
σ_c(γ) ≤ 7/10 < 25/32; the candidate's per-σ values on the shoulder are below the peak.
**(ii) σ → 1/2 (Ingham branch): THE BINDING CORNER** — see §4. As γ → 1/2⁻ the peak
migrates to the strip boundary and b\* → 2; at γ = 1/2 exactly, γ₂(σ) < 1/2 for all
σ > 1/2 ⟹ every peak cut, b_A6 = 3/(σ+1) < 2 ⟹ record 2 on the whole open strip ✓
continuous with the classical σ = 1/2 endpoint. (Mission floor V ≥ M^{1/2+δ₀} near
σ = 1/2⁺: absorbed by the standing δ₀/K = O(1/δ₀) condition — same rider as banked b₀.)
**(iii) V² < q and both U-regimes:** the premise branch's honest price is the conductor-sup
over ρ = log_X q ∈ [2/15, 1]. Exact identities (script, every grid point):
naive − split = (1−2σm)(1/(2γ) − 1) and naive − (U=1 piece at ρ) = (1−ρ)(1/(2γ) − 1).
For γ ≤ 1/2 BOTH truncated displays are ≤ the naive branch, whose value is attained
LEGALLY at ρ = 1 (T ≍ 1, U ≤ 1 = max(1, V²/q)) — so the ρ-sup equals the naive branch:
**no conductor or U-regime corner caps the table anywhere on γ ≤ 1/2**; the sign flips
exactly at γ = 1/2, where the record is at the floor b = 2 regardless. Q_I ≤ 2X is
ρ-uniform in both regimes (B1-N1 budget).
**(iv) ρ₀-restricted consumer (F2 variant):** the only ρ-corners the route consumes are
ρ = 1 and any ρ ≤ 2σm, and 2σm > 1/2 at every premise-legal configuration (m ≥ 1/2,
σ > 1/2; script-checked) — so for ANY ρ₀ ≤ 1/2 the corner structure is untouched and the
full table (per-σ and strip) holds verbatim on the restricted family 2^j ≥ x^{ρ₀}. As with
DC's F2 variant, the FULL-scope family statement (down to 2^j = X^{2/15}) moves only if
ρ₀ ≤ 2/15; conductors below X^{ρ₀} revert to canon. No NEW obstruction from the A6 route.
**(v) DC-E1-genre display corner: YES, it exists.** The analogue of DC's missed θ-truncated
corner is the U-truncation pair in (iii): at the binding configuration m̂ = 1/D, the
unsplit display is mission-legal at every ρ iff 2σm̂ ≥ 1 ⟺ **γ ≤ 1/3 (σ-free, exact)**.
For γ ∈ (1/3, 1/2) the binding configuration DOES sit in the truncated regime — the
window's display, read literally at every conductor, is illegal there (a DC-E1-genre
display gap) — but the ρ = 1 corner attains the same value legally and the truncated
displays are strictly cheaper (identities above), so the corner is priced and NON-BINDING:
no repair, no threshold or table row changes. Erratum note only (G2-E1).
**(vi) Block scale M ∈ [X^{1/2}, X^{1+ε}]:** the m = kν ∈ [1/2, 1] sweep is internal to
the optimization (executed); m > 1 never helps (branch-1 2m(1−σ) ≥ 2(1−σ) = floor).

## §6. Fail-closed inventory + ledger

**PROVED this file (script-certified 28321/28321, exact):** the three general-σ ingredients
(§1); cut-threshold monotonicity + γ₂(σ) (§2); e_route closed form == executed sup/inf on
the full grid incl. σ = 7/10 regression; the per-σ record table (§3) with DC-subsumption
γ < 2/3; σ_c(γ), the strip-peak value (5−6γ)/(2(1−γ)), interior-peak strictness, both
strict comparisons (vs candidate, vs DC), c\*-list; all §5 corner identities and
non-bindingness on γ ≤ 1/2; the m̂-activation locus γ ≤ 1/3. **CONDITIONAL:** everything
priced here consumes (G_off^γ) — no unconditional content; riders = DC's set verbatim +
quantifier-uniform powered systems (B1-R1) + ρ₀-scope note (iv). **CITED:** hybrid MVT
(A1-convergent), B1-BANK-11, Theorem DC (§107), the two-power piece 15/(5σ+3), b = 2 at
σ ≥ 25/32. **GAP (of the candidate as a family statement):** the sliding-Ingham corner —
this file's cap; the candidate table remains CORRECT as the σ = 7/10 point price. **NOT
claimed:** any dent (𝒟\*′ stands); any change to DC/DD as prices of their own chains; the
η-axis strip (G2-η analogue of this file — OWED, expect the same genre of cap); POL-SAT.

**Ledger owed on acceptance:** (a) gate (G2) of DIAL_VERDICT §2.4 is EXECUTED — with
outcome CORNER-CAPPED: the REGISTERED-PENDING γ-object must be REPLACED by the corrected
pair {per-σ table §3; strip table b\*(γ) = 30/13 / (5−6γ)/(2(1−γ)) / 2 with knees 5/18 and
1/2}; (b) gate (G1) (fresh-session confirmation) now targets the CORRECTED tables, not
30/(8+18γ); (c) HOT-band rule: the γ-band stays (5/18, 13/30] with the WEAKER interim
promise b\*(γ) = (5−6γ)/(2(1−γ)) (still < 30/13 — both bands remain nonempty and
meaningful); (d) register erratum note G2-E1 (§5(v)) alongside DC-E1; (e) launch G2-η
(strip version of the η-table 30/(10η+7) — un-executed, expect an analogous Ingham-slide
cap and endpoint motion 4/5 → 1). **DIAL: b\* = 30/13 at σ = 7/10, c\* = 2/15 — UNMOVED.
NO PUBLISHING — vault only.**
