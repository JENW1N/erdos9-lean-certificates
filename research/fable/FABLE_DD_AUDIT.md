# FABLE_DD_AUDIT — independent re-verification of Theorem DD (direct conversion of the pair-ℓ² axis (6.6)_η)

**VERDICT: DD-PROVED** — as a conversion theorem (exponent bookkeeping on the audited
chain), same grade and rider-set as Theorem DC. The threshold **η₀ = 53/65 is EXACT and
BANKS** (milestone). The two-step γ = η/2 ∘ DC overprices the program's own axis by
**2/39** exactly; DD is strictly cheaper. **DIAL UNMOVED** — DD prices a hypothetical
dent; no η > 0 is proved unconditionally (𝒟*′ blocks it). ONE mandatory ledger erratum
**DD-E1** (normalization: the dent lives on M, not Q_I — the task prompt's Λ-gloss
"R²/Q_Iη" is a Q_I-dent misplacement, correct only at η = 1). DD as stated in
FABLE_DENT_VERDICT §4 uses the correct object; DD-E1 is ledger hygiene, not a defect.

(2026-07-21, session b3ba2db7, fail-closed DD-audit task. Sources re-read from disk:
MATH_NOTES §86, §94, §97, §101, §105, §106, §107; FABLE_DENT_VERDICT §4; FABLE_DENT_TOTAL
§5.3; FABLE_DENT_CONVERSION §2; FABLE_MASTER_CHAIN §4 (L3/L4); FABLE_CRUX_SYNTHESIS §6.
Script: `dd_audit_check.py` (sympy + exact Fractions; 44 assertions + numeric strip-max
cross-check; ALL PASS). Vault only.)

---

## §1. Symbolic re-derivation of b_direct(σ, η) (task item 1) — CONFIRMED

The chain of record, run with the interpolated pair-ℓ² input, exponent-by-exponent:

- **Input (canonical (6.6)_η, DENT_TOTAL §5.3 = VERDICT §4):**
  Σ_{i≠j}|G_ij|² ≪ X^ε M^{1−η} Q_I R_I on value-selected W_I. Endpoints banked:
  η = 1 → Q_I R_I (target ⟹ b = 2); η = 0 → M Q_I R_I (ordinary large sieve = wall).
- **Rider-free Cauchy (over ≤ R_I² off-diagonal pairs):**
  G_off ≤ R_I·(Σ|G_ij|²)^{1/2} = **M^{(1−η)/2} Q_I^{1/2} R_I^{3/2}**. (η = 1 reproduces the
  banked G_off ≪ Q_I^{1/2}R_I^{3/2}; η = 0 reproduces the wall (MQ_I)^{1/2}R_I^{3/2}.)
- **Halász + banked diagonal (G_diag ≪ M R_I):**
  R_I²V² ≪ X^ε(M²R_I + M^{(3−η)/2}Q_I^{1/2}R_I^{3/2}).
  Branch 1: R_I ≪ M²/V². **Branch 2: R_I ≪ M^{3−η}Q_I/V⁴** (solve R_I^{1/2} ≪
  M^{(3−η)/2}Q_I^{1/2}V^{−2}).
- **Local-to-global** (L ≪ 1 + X/max(q,V²); Q_I exponent m = max(ρ, min(2μσ,1)) ≤ 1 on
  covered scope). Branch-2 X-exponent:
  e_off = max(0,1−m) + [μ(3−η) + m − 4μσ] = **1 + μ(3−η−4σ)** — the m-terms cancel
  because max(0,1−m) + m = max(1,m) = 1 for every m ≤ 1 (ROBUST across cases, incl. case-1
  V² > X where m = 1). This is an IDENTITY, not a glue. ρ-free confirmed.
- **Zero-detector conversion** (sup over the consumed configs, ÷(1−σ), capped by the
  γ-free branch-1 family ≤ 2):

      b_direct(σ,η) = max(2, (1 + sup_{μ∈[1/2,1]} μ(3−η−4σ)) / (1−σ)).

**At σ = 7/10:** 3−η−4σ = 1/5−η ≤ 0 for η ≥ 1/5 ⟹ sup at μ = 1/2 ⟹
**b_direct = (11−5η)/3** (for η < 1/5 the sup flips to μ = 1, formula (4−η−4σ)/(1−σ);
irrelevant to the η∈(53/65,1] regime). Checks (script §A,§B):
- b_direct(7/10, 1) = 2 ✓ (banked endpoint; DD-η=1 e_off = DC-γ=½ e_off = 1+2μ(1−2σ) ✓).
- **Threshold: (11−5η)/3 = 30/13 ⟺ η = 53/65 EXACTLY** ✓ (dial moves iff η > 53/65).

**Strip-peak record** (script §D): the new record for η ∈ (53/65, 1] is
b*(η) = max_σ min(b₀(σ), b_direct(σ,η)), b₀ = min(3/(2−σ), 15/(5σ+3)). Setting the GM2
piece 15/(5σ+3) = the μ=½ branch ((5−η)/2−2σ)/(1−σ) yields, symbolically,

      **20σ² − (43−5η)σ + (15+3η) = 0**   (derived, not asserted — script §D).

Exact witnesses ALL reproduced:

| η | σ* | b* | c*=1−2/b* | note |
|---|---|---|---|---|
| 53/65 | 7/10 | 30/13 | 2/15 | disc = (142/13)² ✓; TIE (UNMOVED) |
| **13/15** | **11/15** | **9/4** | **1/9** | the γ-currency's "tie" is a real move ✓ |
| 6/7 | irrational | ≈2.2613 | ≈0.1156 | numeric strip-max ✓ |
| 9/10 | ≈0.759 | ≈2.2075 | ≈0.0940 | numeric strip-max ✓ |
| 1635/1768 | 25/32 | 480/221 | 19/240 | strip-edge onset ✓ |
| 19/20 | 25/32 | 74/35 | 2/37 | b* = (30−16η)/7 regime ✓ |
| 1 | 25/32 | 2 | 0 | full target ✓ |

Independent numeric maximization of min(b₀,b_direct) over an σ-grid matches the closed
form at every tested η. **Item 1: fully confirmed, 44/44 exact assertions.**

## §2. Is the "rider-free Cauchy" legitimate? (task item 2) — YES; no smuggling, no glue

**The Cauchy is rider-free and tight.** G_off ≤ R_I(Σ|G_ij|²)^{1/2} is pure Cauchy–Schwarz
over the ≤ R_I² off-diagonal pairs — unconditional, no fibre/kernel/scope input. It is
EQUALITY on the binding adversary 𝒟*′ (R² equal pairs at the (3.2) cap Q_I^{1/2}), so the
step loses nothing on the extremal configuration.

**No smuggling past 𝒟*′ / D11.** 𝒟*′ (= the value-selected D11 coherent column, §107 §3)
saturates Σ_{i≠j}|G_ij|² ≍ R²Q_I = M²Q_I at R ≍ M, which **violates (6.6)_η for every
η > 0** (the claim is M^{2−η}Q_I < M²Q_I). Thus 𝒟*′ is precisely the obstruction to
PROVING (6.6)_η with η > 0 — and DD does NOT prove (6.6)_η; it prices it conditionally,
exactly as DC prices the hypothetical (G_off^γ). DD therefore stays on the conditional
side of 𝒟*′; it does not beat it, does not smuggle past it. Consistent with §101: the
weak-to-strong Gram bootstrap (GB-1/GB-2) is an exact EQUIVALENCE (changes form, not
strength), so direct consumption of (6.6)_η gains nothing spurious over any bootstrapped
route — "every road runs through the same wall."

**No §94 glue.** The only steps are (i) an inequality (Cauchy), (ii) algebraic branch
solve, (iii) the m-cancellation identity max(1,m)=1 for m≤1, (iv) citation of DC's ACCEPTED
corner/feasibility analysis (VERDICT §2). None is a mis-identification gluing two certified
objects (contrast DT-F1's (c·2^d)^{1/2} = Q_I^{1/2} glue, §107). The DD rider-set is
IDENTICAL to DC's (L3 CITED-W, POL-SAT covered scope, PF-0(β), quantifier-uniform
hypothesis); **no NEW rider is introduced.**

**The avoided loss is real (not a free lunch).** The two-step projects M^{(1−η)/2} onto the
R-power R^{(1−η)/2} at the crossover R ≍ M — valid only there. Off the crossover the honest
Cauchy keeps the M-factor; at the T-degenerate binding corner (q=X, T=1, M=X^{1/2}) the
direct route's small M^{(1−η)/2} = X^{(1−η)/4} makes G_off genuinely smaller than the
two-step's R^{2−η/2} projection, so the same chain returns a smaller (better) b. Both
routes are conditional on the SAME (6.6)_η; DD is simply tighter, honest bookkeeping.
**Item 2: LEGITIMATE.**

## §3. DD-E1 (mandatory ledger erratum) — the dent lives on M, not Q_I

The task prompt renders (6.6)_η as "Σ(Λ^off_ij)² ≪ X^ε R_I²/Q_I^η", i.e. the dent on a
**Q_I-power**. The canonical object is the **M-dent** form, confirmed THREE independent
ways:
1. DENT_TOTAL §5.3 (the file that defined the axis): Σ|G_ij|² ≪ M^{1−η}Q_I R.
2. VERDICT §4 (DD's actual derivation): same.
3. CRUX §6.1 ("W6's loss IS column-energy loss"): wall (η=0) = M·(Q_I R), target (η=1) =
   Q_I R, **ratio EXACTLY M** — the interpolation gap is the single factor M in pair-ℓ²
   currency (= M^{1/2} on G_off = R^{1/2} at R ≍ M).

The Λ-form CONSISTENT with these is **M^{1−η}·R²/Q_I**, NOT R²/Q_I^η. The two glosses
agree only at η = 1 (both R²/Q_I); at the binding corner (M=X^{1/2}, Q_I=X) they diverge
for η < 1 (script §F: e.g. η=13/15 the M-dent adds X^{1/15}, the Q_I-gloss adds X^{2/15}).
A literal re-derivation from the Q_I-gloss would produce a WRONG threshold. **DD as vaulted
uses the correct M-dent object; the derivation stands. Record DD-E1 so partials are stated
in the M-dent normalization and the Q_I-gloss is not propagated.**

## §4. The reprice rule (task item 3) — which axis a partial belongs to

Grade a partial by WHAT object it bounds:

- **η-axis → grade by DD, threshold 53/65** (M-dent normalization, DD-E1): any bound on the
  off-diagonal **pair-ℓ² Σ_{i≠j}|G_ij|²** of the form ≪ M^{1−η}Q_I R — equivalently a
  column-energy/(CE)-fragment measured against the factor-M W6 loss. These feed G_off
  through the ONE rider-free Cauchy. Members: **(CE)-partials, PF-fragments** (row-L⁴ /
  flatness that bound the pair-ℓ²), **LPP sub-results insofar as they deliver a pair-ℓ²
  bound**. This is the unique rider-free axis (DENT_TOTAL §5.3; (6.6)_η ≡ (CE)-fragment,
  CRUX §6.1/6.2). **Do NOT quote γ₀ = 13/30 against these — that overprices by 2/39.**
- **γ-axis → grade by DC, threshold 13/30**: a bound ARRIVING already in the ℓ¹/sup
  normalization **G_off ≪ Q_I^{1/2}R^{2−γ}** (e.g. FACT per-pair factorization, cusp
  sup-laws). DC is the correct converter for hypotheses in the R^{2−γ} form.
- **NEITHER axis (no dial exponent via this chain)**: census/consumer-side and
  same-b-sector results. **(MJ)** (Johnson — off the dial's chain, §105: feeds the
  (3.2)+(QF)+(MJ) density-zero consumer, not b); **NTM / moat same-b kill** (§102/§106:
  feeds no zero-density exponent by itself; cross-pollination into the main route
  REFUTED-as-conceived, MV-8 — "a sieve peels a sub-sum, not a quantifier"); **(QF)**
  (quantile/Romanoff-tail hypothesis, census-(4.3) genre). Grade these on their own axes.

Rule of thumb: **pair-ℓ² fragment ⇒ η-axis (DD); ℓ¹/sup G_off fragment ⇒ γ-axis (DC);
census/quantile/same-b fragment ⇒ off-chain.** The Johnson (MJ) and moat NTM outputs feed
(6.6)_η-genre bounds ONLY if/when they produce a pair-ℓ² bound; as currently banked they do
not, so they are off-chain, not η-axis.

## §5. Errata check (task item 4) — both harmless

- **DC-E1** (row-2 θ-truncated case-B corner, μ = θ/(2σ−1), affecting γ < 3/14): harmless.
  3/14 < 13/34 = the smallest per-κ DC threshold (all thresholds ≥ 13/34), so the affected
  γ-range sits entirely below every threshold; no dial-table row, no threshold, no strategic
  conclusion changes. Display-only. Confirmed (script §G).
- **(QF) δ-quantifier drop** (§108: the verdict copy dropped "for each δ > 0" vs the
  endorsed spectral original; 64× Γ-vs-μ normalization ambiguity): this is internal to the
  LEG (QF) statement. (QF) is a **census-axis** hypothesis (feeds the (MJ) consumer, not the
  G_off/(6.6)_η chain), so it does NOT enter DD's derivation. The quantifier repair is
  harmless to DD. Confirmed.

## §6. Fail-closed inventory

- **PROVED this audit** (script-certified, 44/44 + numeric strip-max): the symbolic chain
  (Cauchy → branch-2 R_I ≪ M^{3−η}Q_I/V⁴ → ρ-free collapse e_off = 1+μ(3−η−4σ) → b_direct);
  b_direct(7/10,1) = 2; η₀ = 53/65 exact; the crossing quadratic 20σ²−(43−5η)σ+(15+3η)=0
  (derived); all exact witnesses (η=13/15 → 9/4 at 11/15, c*=1/9; disc=(142/13)² at η₀;
  strip-edge η=1635/1768 → 25/32, 480/221, 19/240; (30−16η)/7 regime; b*(1)=2); two-step
  threshold 13/15 and overpricing 13/15−53/65 = 2/39; DC-γ=½ ≡ DD-η=1 endpoint identity.
- **CONFIRMED-LEGITIMATE**: the rider-free Cauchy (tight on 𝒟*′); no smuggling past
  𝒟*′/D11 (DD is conditional on (6.6)_η, which 𝒟*′ blocks); no §94 glue; rider-set =
  DC's, nothing new; consistent with §101 bootstrap equivalence.
- **ERRATUM DD-E1** (mandatory): canonical (6.6)_η is the M-dent form M^{1−η}Q_I R (Λ-form
  M^{1−η}R²/Q_I); the task's "R²/Q_I^η" Q_I-gloss is correct only at η=1. DD's vaulted
  derivation uses the correct object — ledger hygiene, not a defect.
- **CITED (not re-proved here)**: L3 window internals (CITED-W, unchanged); DC's four-corner
  feasibility (ACCEPTED, VERDICT §2); the canon envelope pieces 3/(2−σ), 15/(5σ+3); the
  banked (6.6) endpoints and the diagonal MVT.
- **NOT claimed**: any proved dent (no η > 0 unconditional — 𝒟*′ stands); any POL-SAT
  progress; any dial motion.

**GRADE: DD-PROVED** (conversion theorem; conditional on (6.6)_η exactly as DC is
conditional on (G_off^γ)). **BANK: the η₀ = 53/65 milestone and the reprice rule (§4).**
**DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED. Vault only. Script:
`dd_audit_check.py` (copied into the vault).**
