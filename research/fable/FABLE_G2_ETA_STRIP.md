# FABLE_G2_ETA_STRIP — GATE (G2-η): executed full strip analysis of the candidate η-table

**VERDICT: STRIP-UNIFORM — WITH A MANDATORY CORRECTED MILESTONE TABLE.** The registered
σ = 7/10 point table b(η) = 30/(10η+7) is the exact slice of a closed-form strip theorem:
**b_A6(σ, η) = max(2, 3/(σ+η))**, valid (and beating the classical route) exactly on the
cut range **η ≥ 2(1−σ)** — no σ-corner caps it. The threshold **η₀′ = 3/5 SURVIVES the
strip execution** (the record moves iff η > 3/5, tie 30/13 at σ = 7/10 exactly at
threshold). But the RECORD milestones change: the strip-peak is
**b\*(η) = 6/(2+η), attained at σ\*(η) = 1 − η/2** (the cut boundary, which migrates
DOWN-strip), **c\*(η) = (1−η)/3**. Consequences: the point-table's "b = 2 at η = 4/5"
is a σ = 7/10 point artifact — at record level η = 4/5 gives b\* = 15/7 (c\* = 1/15);
**full target b\* = 2 requires η = 1**; the 9/4-milestone moves from DD's η = 13/15 to
**η = 2/3**; at η = 13/15 the corrected record is **90/43** (c\* = 2/45), not 2 and not
9/4. DD's b_direct is **strictly dominated** by b_A6 on the entire cut range (exact
quadratic certificate). **DIAL: b\* = 30/13 at σ = 7/10, c\* = 2/15 — UNMOVED** (all of
this prices the hypothetical (6.6)_η; 𝒟\*′ blocks η > 0; grade of every new line:
CONDITIONAL on (6.6)_η exactly as DD/DC, PENDING (G1)).

(2026-07-21, session b3ba2db7, gate (G2-η) per FABLE_B1_DIAL_VERDICT §2.4. Sources read
in full: FABLE_B1_DIAL_VERDICT.md, FABLE_DD_AUDIT.md, FABLE_B1_CONVERSION_AUDIT.md,
FABLE_STRIP_RECON.md (strip = (1/2, 25/32), sup over the FULL window — load-bearing
here). Instrument: `FABLE_G2_ETA_STRIP_check.py` (vault; scratchpad original
`g2_eta_strip.py`) — fresh script, no code shared with any prior audit script, exact
Fractions, breakpoint-exact piecewise-linear sups (all pairwise line intersections +
availability edges), δ₀ = 1/10, K = 30: **ALL 2325 CHECKS PASS**. §94 discipline; the
composition below is re-derived from the banked displays, not from the audits'
conclusions. THE DIAL DOES NOT MOVE IN THIS WORKFLOW. Vault only.)

## §1. Task (1): the composition at general σ — reconstruction and joint optimization

All exponents base X; detector length N = X^ν, |D_N| ≥ V = N^σ; premise = (6.6)_η in the
M-dent normalization (DD-E1): Σ_{i≠j}|G_ij|² ≪ X^ε M^{1−η}Q_I R on mission value-selected
systems, consumed on the powered system D_N^k (M_eff = N^k, V_eff = N^{kσ}, σ preserved,
same rows, same Q_I — CONVERSION_AUDIT §2(i) checks are σ-free and carry verbatim).

- **Classical class-I tool** (hybrid MVT on D^k, unconditional):
  C_k(ν) = max( 2kν(1−σ), 1 − kν(2σ−1) ). Peaks 2(k+1)(1−σ)/(k+2−2σ) at
  ν_k = 1/(k+2−2σ); valleys 2(1−σ) at kν = 1. (σ = 7/10 reproduces max(3kν/5, 1−2kν/5),
  peaks 3(k+1)/(5k+3) — audit's display.)
- **Premise tool** (DD's vaulted chain at effective length μ_eff = kν: Cauchy →
  branch-2 R ≪ M_eff^{3−η}Q_I/V_eff⁴ → ρ-free collapse, m-cancellation identity
  max(1,m) = 1 inherited verbatim, so Q_I ≤ 2X is legitimate for every m ≤ 1):
  H_k(ν) = max( 2kν(1−σ), 1 + kν(3−η−4σ) ), scope kν ∈ [1/2, 1] (mission M-range).
- **Class-II leg** (B1-BANK-11 at general σ — the same 3-line derivation with V = Y^σ,
  σ enters only through V; single modulus, every 2^j): e_II(y) = 1 − 2y(2σ−1), y ≤ 1/2.

**Joint optimization, executed.** Four exact structural identities (all script-certified):

1. **Cut condition, k-uniform:** H_k-dec cuts the classical peaks iff
   3−η−4σ < −(2σ−1) ⟺ **η > 2(1−σ)** — uniform in k (both slopes scale with k; the
   σ = 7/10 value is the audit's η > 3/5). Below the cut the premise tool is pointwise
   ≥ the classical tool: the candidate degenerates EXACTLY to the classical route
   (script: joint sup = classical sup = Ingham numerator 3(1−σ)/(2−σ)).
2. **New peaks:** C_{k+1}-inc × H_k-dec cross at ν̂_k = 1/(2(1−σ) + k(η+2σ−1)), value
   p̂_k = 2(k+1)(1−σ)/(2(1−σ) + k(η+2σ−1)), strictly decreasing in k on the cut range
   ⟹ sup at k = 2: **p̂₂ = 3(1−σ)/(σ+η)** (σ = 7/10: 9/(10η+7) ✓ exact).
3. **Rebalance:** 1 − 2y(2σ−1) = p̂₂ ⟹ y = (4σ+η−3)/(2(2σ−1)(σ+η)); y ≥ ν̂₂ ⟺ cut
   condition (equality at cut); y ≤ 1/2 ⟺ σ+η ≤ 3/2; on σ+η ≥ 3/2 cap y = 1/2, the
   diagonal floor 2(1−σ) binds and b = 2.
4. **Table:** b_A6(σ,η) = e/(1−σ) = **max(2, 3/(σ+η))**. Degeneracy structure exactly
   as DC's: at η = 2(1−σ) the table ties the Ingham value 3/(2−σ) and y collapses to
   the classical balance ν₂ = 1/(2(2−σ)) — the window closes at threshold.

## §2. Task (2): exact-fraction strip sweep — comparisons and attribution

Script parts A–D (breakpoint-exact sup over ν ∈ [δ₀, y] of min over 90 branch lines with
availability windows; grid of exact rational (σ,η); record maxima over 1/480-grids plus
all special points):

- **vs DD:** b_A6 < b_direct ⟺ D(σ,η) = 4σ² + η² + 5ση − 11σ − 5η + 6 < 0. Exact
  certificate: D(σ, 2−2σ) = σ(1−2σ) < 0, D(σ, 1) = 2(2σ−1)(σ−1) < 0, ∂²D/∂η² = 2 > 0
  (convex ⟹ negative on the whole η-interval). **DD is strictly dominated on the entire
  cut range** (ties only on the common b = 2 plateau). Moreover DD's pointwise threshold
  η₀^DD(σ) = (4σ²−7σ+4)/(2−σ) (= 53/65 at σ = 7/10 ✓) satisfies η₀^DD(σ) > 2(1−σ) for
  all σ > 1/2: on the band η ∈ (2(1−σ), η₀^DD(σ)) DD gives nothing while A6 improves.
  DD attains the record min NOWHERE strictly.
- **vs canon envelope:** 3/(σ+η) < 3/(2−σ) ⟺ η > 2(1−σ); 3/(σ+η) < 15/(5σ+3) ⟺
  **η > 3/5, independent of σ** (exact equivalences).
- **Attribution of the record min at each (σ,η):** σ ≤ 7/10: Ingham for η ≤ 2(1−σ),
  A6 for η > 2(1−σ). σ ∈ (7/10, 25/32): GM2 for η ≤ 3/5, A6 for η > 3/5 (on
  (2(1−σ), 3/5] A6 beats Ingham but not GM2). σ ≥ 25/32: edge tier 2 (A6 ties 2 for
  η ≥ 3/2−σ). DD: nowhere.
- **STRIP-PEAK RECORD:** b\*(η) = max_σ min(b₀(σ), b_A6(σ,η), b_direct(σ,η)) =
  **6/(2+η), attained at σ\* = 1 − η/2** — the cut boundary, where the record value is
  delivered by the UNCONDITIONAL Ingham envelope (the premise's role is to cap the
  envelope for all σ > σ\*; the witness itself is premise-free — record robust).
  Verified by grid max at η ∈ {3/5, 53/65, 2/3, 7/10, 3/4, 4/5, 13/15, 1635/1768,
  9/10, 19/20, 1}. Record moves iff η > 3/5 (tie 30/13 at σ = 7/10 at threshold ✓);
  strictly below DD's record curve at every DD witness (130/61 < 30/13 at 53/65;
  90/43 < 9/4 at 13/15; 10608/5171 < 480/221 at 1635/1768; 120/59 < 74/35 at 19/20);
  DD's own record 9/4 at η = 13/15 independently reproduced on the grid first.

**Structural note (new, strip-only phenomenon):** DD's record witness migrated UP-strip
(σ\* = 11/15, 25/32 …); the A6 record witness migrates DOWN-strip (σ\* = 1−η/2 ∈
(1/2, 7/10)). FABLE_STRIP_RECON is load-bearing here: the sup runs over the FULL window
(1/2, 25/32) — σ\* is inside the DH-needed strip for every η < 1. Under the stale
"[3/4, 25/32)" reading the peak would have sat outside the strip; that reading is
refuted (plateau artifact), so no escape.

## §3. Task (3): corner checklist (the γ-side list, executed on the η-axis)

All script part G, exact:

- **σ-corners.** σ = 7/10 (envelope crossing): tie at threshold, slice = registered
  table ✓. σ = 25/32 (b = 2 edge tier): A6 ≤ 2 there iff η ≥ 23/32; record unaffected
  (peak at σ\* < 7/10) ✓. σ → (1/2)⁺: reached only by η → 1; b\*(1) = 2 at σ\* = 1/2
  consistent with the mean-value edge ✓. NEW corner: the record witness sits ON the cut
  boundary (degenerate window) — same genre as DC's γ₀ degeneracy; benign because the
  witness value is unconditional (§2).
- **V²-vs-q.** U and Q_I are set by the ORIGINAL detector and unchanged under powering
  (same rows, per-character 1-separated in the same length-U interval); V_orig² =
  N^{2σ} ≤ X^{2σy} ≤ X since y ≤ 1/2 ≤ 1/(2σ) — checked at every grid point; U ≤
  max(1, V_new²/q) a fortiori. ✓
- **Block scales.** D^k support splits into O_k(1) dyadic blocks, k ≤ K(δ₀) = O(1/δ₀)
  (standing condition, same as banked b₀); X^ε-harmless; d_k(m) ≪ X^ε keeps
  Σ|c|² ≪ X^εM at every σ (the §2(i) checks are σ-free). ✓
- **Effective-length scope (μ_eff = kν ∈ [1/2, 1]).** Every binding peak k ≥ 2 has
  kν̂_k ∈ [1/2, 1], verified for all k ≤ 30 across the grid; the upper bound kν̂_k ≤ 1
  for ALL k is EQUIVALENT to the cut condition η ≥ 2(1−σ) (limit effective length
  1/(η+2σ−1) = 1 exactly at cut) — the scope constraint and the cut threshold are the
  same wall, so no hidden corner between them. The k = 1 new peak sits at
  ν̂₁ = 1/(1+η) ≥ 1/2, outside class-I (equality only at η = 1). ✓
- **ρ₀-restricted consumer.** The chain inherits DD's ρ-free collapse verbatim at
  μ = kν: e_off = max(0, 1−m) + [kν(3−η) + m − 4kνσ] = 1 + kν(3−η−4σ) for every m ≤ 1
  (max(1,m) = 1 identity — robust incl. case-1 V² > X); m ≤ 1 on covered scope = the
  POL-SAT rider, unchanged. No new rider; rider set = DC's = DD's verbatim.
- **DD-E1 (M-vs-Q_I gloss) — the sharpest corner.** The correct M-form premise dents by
  M_eff^{1−η} = N^{k(1−η)}: the dent is k-AMPLIFIED — this is the entire mechanism of
  the rebalancing. The wrong Q_I-gloss branch (1−η) + kν(3−4σ) agrees with the M-dent
  branch only at kν = 1 (gap ≡ −η(1−kν), script-verified) and sits BELOW it for
  kν < 1: a literal re-derivation from the gloss OVER-credits — fail-OPEN, worse than
  harmless. Witness: at (σ,η) = (7/10, 4/5) the gloss sup is 6/11 < 3/5 = the correct
  sup — the gloss would fabricate a cheaper table. All G2-η statements above are in the
  M-dent normalization per §111; the Q_I-gloss must not be propagated.
- **δ₀-interior.** σ\*(η) − 1/2 = (1−η)/2 ≥ δ₀ ⟺ η ≤ 1 − 2δ₀: the record statement is
  uniform on η ≤ 1 − 2δ₀ with the usual δ₀-edge bookkeeping as η → 1 (the endpoint
  degenerates onto the strip edge — same standing condition genre as banked, flagged,
  not a cap).

**No corner caps the table: STRIP-UNIFORM.**

## §4. Task (4): STAKES CHECK and the corrected milestone table

Gate arithmetic, completed exactly: e(7/10, 13/15) = 9/(10·13/15 + 7) = **27/47**;
b-point = (27/47)/(3/10) = **90/47 < 2**, so the σ = 7/10 point statement floors to
b = 2 — B1_DIAL_VERDICT §2.4's parenthetical ("η = 13/15 then yields b = 2 at σ = 7/10
itself") is CORRECT as a point statement. **But the record does not follow it:** the
strip-peak at η = 13/15 is b\* = 6/(2 + 13/15) = **90/43 > 2** at σ\* = 17/30, c\* =
2/45. The corrected milestone list (record terms — the ONLY terms that price the dial),
b\*(η) = 6/(2+η), σ\* = 1 − η/2, c\* = (1−η)/3, all exact:

| η | b\*(η) | σ\* | c\* | vs the superseded lists |
|---|---|---|---|---|
| ≤ 3/5 | 30/13 | 7/10 | 2/15 | UNMOVED — threshold tie (η₀′ = 3/5 CONFIRMED) |
| 53/65 | 130/61 | 77/130 | 4/65 | DD's threshold point: already a strict move |
| **2/3** | **9/4** | 2/3 | **1/9** | the 9/4-milestone moves here (DD: η = 13/15) |
| 7/10 | 20/9 | 13/20 | 1/10 | |
| 3/4 | 24/11 | 5/8 | 1/12 | |
| **4/5** | **15/7** | 3/5 | **1/15** | point-table said "FULL TARGET" — CORRECTED |
| **13/15** | **90/43** | 17/30 | **2/45** | DD said 9/4 at 11/15; point-slice says 2 |
| 19/20 | 120/59 | 21/40 | 1/60 | |
| **1** | **2** | 1/2 | **0** | FULL TARGET — only at η = 1 |

Mandatory corrections on adoption (supersede, do not merely append):
(i) CONVERSION_AUDIT §5 η-table row "≥ 4/5 → 2 → FULL TARGET (was η = 1)" is a POINT
statement only; at record level full target returns to η = 1 (the strip giveth 3/5 and
taketh back 4/5). (ii) B1_DIAL_VERDICT §2.4's reprice parenthetical for η = 13/15:
point-correct, record-value 90/43 (c\* = 2/45). (iii) DD's milestone table (§111 /
DD_AUDIT §1): every row η > 3/5 is superseded by b\* = 6/(2+η) (strictly cheaper at all
five DD witnesses; DD's crossing quadratic 20σ² − (43−5η)σ + (15+3η) = 0 remains
correct FOR DD'S CHAIN but no longer prices the record — the record curve is linear-
denominator, 6/(2+η)). (iv) The HOT band on the η-axis stays (3/5, 53/65] with
unchanged meaning; incoming windows in it remain HOT-PENDING-CONVERSION.

**Cross-check prediction for the γ-side G2 (this file's computation, NOT adopted for
that axis):** the same peak-migration mechanism gives, from G_k-dec = (1/2 −
kν(2σ−1))/γ: cut γ > (4−5σ)/(6(1−σ)) (5/18 at 7/10, k = 2 binding), table b = max(2,
3/(6γ(1−σ) + 4σ − 2)) (slice 30/(8+18γ) ✓), record **b\*(γ) = (5−6γ)/(2−2γ) at σ\* =
(4−6γ)/(5−6γ)** — tie 30/13 at γ = 5/18, and full target at **γ = 1/2, not 7/18**
(γ = 7/18 gives record 24/11 at σ\* = 5/8). If the γ-side G2 lands elsewhere, reconcile
before adoption.

## §5. Fail-closed inventory

**PROVED this file (script-certified, 2325/2325, fresh instrument):** the general-σ
composition identities (cut η > 2(1−σ) k-uniform; p̂₂ = 3(1−σ)/(σ+η) as the exact
breakpoint sup incl. all availability windows; balance y; floor at σ+η ≥ 3/2; cut-
boundary degeneracy onto the classical balance); b_A6(σ,η) = max(2, 3/(σ+η)) and its
σ = 7/10 slice = the registered table; the DD-dominance certificate (D < 0 via endpoint
values σ(1−2σ), 2(2σ−1)(σ−1) + convexity); the envelope equivalences (Ingham ⟺ cut;
GM2 ⟺ η > 3/5 σ-free); the record b\*(η) = 6/(2+η) at σ\* = 1−η/2 with grid-max
verification and threshold tie; DD's 9/4 record reproduced before being superseded; the
corrected milestone table; the stakes arithmetic (27/47, 90/47, floor, 90/43, 2/45);
all §3 corner arithmetic incl. the DD-E1 over-credit witness (6/11 < 3/5, gap identity
−η(1−kν)). **CONDITIONAL (unchanged):** everything above prices (6.6)_η; no η > 0 is
proved (𝒟\*′ blocks it; B1-BANK-3 floor). **CITED:** DD's chain internals (DD_AUDIT),
the §2(i) mission-normalization checks (CONVERSION_AUDIT, σ-free), B1-BANK-11, canon
envelope pieces, FABLE_STRIP_RECON's strip = (1/2, 25/32). **NOT claimed:** any dial
motion; any change to DC/DD as prices of their own chains; adoption — **(G2)-η is
hereby DISCHARGED, but (G1) (fresh-session confirmation, no shared scripts) remains
OPEN and is still required before 3/5 becomes operative**; this file is session-family
b3ba2db7 and does not count as (G1), per B1_DIAL_VERDICT §2.3 ground 1. **Ledger owed
on acceptance:** (a) attach this file to the REGISTERED-PENDING η-entry as its (G2)
certificate, with the corrected milestone table REPLACING the point-table milestones;
(b) the γ-side reconciliation line (§4 prediction) into the G2-γ workflow; (c) on
(G1)+(G2-γ): adopt thresholds 5/18 (γ) / 3/5 (η) with the RECORD tables (6/(2+η)-form),
not the point tables, and update §111 accordingly.

**DIAL: b\* = 30/13 at σ = 7/10, c\* = 2/15 — UNMOVED. NO PUBLISHING — vault only.
Script: `FABLE_G2_ETA_STRIP_check.py` (vault copy of scratchpad `g2_eta_strip.py`),
ALL 2325 CHECKS PASS.**
