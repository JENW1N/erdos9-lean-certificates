# FABLE_B1_WALLS_AUDIT — AUDIT A5 (batch-1 new wall candidates): dyadic amplitude blindness BANKS as a NEW wall **W12/AB**; the bounded-amplitude-geometry terminal exclusion BANKS as its corollary clause; the fixed-pair-Frobenius terminal exclusion is a DUPLICATE (of banked W10/Lemma-HJ); the reciprocal-amplitude HS identity is PROVED and BANKS as a (W10-blocked) tool identity; all five zero-slack rational endpoint differences VERIFIED EXACT

(2026-07-21, session b3ba2db7, wf batch-1 walls audit (AUDIT A5). Fail-closed. Source
material: FABLE_BATCH1_TRIAGE.md PART A (the MV-9 vaulted digest — the windows' full
texts are NOT on disk; every claim below is graded against the digest's verbatim-faithful
displays, per the §94 discipline; NO glued identifications). Context re-read from disk:
MATH_NOTES §90, §96, §97, §99, §101, §107, §111, §115, §116; FABLE_DENT_VERDICT.md
(𝒟*′ repair, DT-F1/DT-R1); FABLE_DD_AUDIT.md (reprice rule, DD-E1); FABLE_DENT_TOTAL.md
§5–§6 (W10 LP-face, Hadamard adjudication, (6.6)_η); FABLE_MOAT_STRATEGY.md (wall-numeral
pins: W6 = large-sieve column-energy, W7 = coefficient/selection-spending = TKCOMP (7.2)
Montgomery guard + DENT_TOTAL §4.3, W10 = the R^{1/2} wall (four incarnations), W11 =
census quantile wall; W9 pinned-at-use = census/difference-multiplicity discipline).
Script: `b1_walls_check.py` (scratchpad original; vault copy
`FABLE_B1_WALLS_AUDIT_check.py`) — exact Fractions + numeric witnesses, **36/36 PASS**.
Grades PROVED / PROVED-numerics / CITED / CONDITIONAL / GAP / REFUTED.
**THE DIAL DOES NOT MOVE in this workflow regardless of findings.** Vault only.)

## §0. VERDICTS UP FRONT

| # | Item | Verdict |
|---|------|---------|
| 1 | Dyadic amplitude blindness (termwise squeeze) | **BANK — NEW wall W12/AB** (proof verified; scope verified; the phase/cross-pair flag CORRECT; not a corollary of W7 or W9) |
| 2a | Bounded-amplitude-geometry terminal exclusion | **BANK as corollary clause of W12/AB** (correctly scoped against the 𝒟*′ coherent-column witness + the shallow floor; no overclaim) |
| 2b | Fixed-pair-Frobenius terminal exclusion | **DUPLICATE-OF-W10** (the §96(3)/§99(3) Hadamard obstruction + Lemma HJ pair (H, J); correctly scoped; bank only as a cross-reference template under W10) |
| 3 | Reciprocal-amplitude HS identity | **BANK (tool identity)** — trace computation PROVED (verified two ways); the V⁻² spend is real; the W10 block is CONFIRMED as claimed; not a dent axis |
| 4 | Zero-slack literature re-check | **BANK (confirmation row)** — all five rational differences EXACT-verified; all endpoints strictly above 9/13; consistent with the banked zero-slack story; the internal "Chen four terms at X^{8/13}" display graded CITED-from-digest (flag, see §4) |

DIAL: b\* = 30/13 at σ = 7/10, c\* = 2/15 — UNMOVED (nothing here is a dent; walls only).

## §1. Item 1 — dyadic amplitude blindness: VERIFIED; BANK as NEW wall W12/AB

**1.1 The termwise comparison is PROVED (and is exactly as elementary as the digest
implies).** The depth kernel of the F6 form is entrywise nonnegative:
K_ij = 2^{θρ_ij} − 1 ≥ 0 for every pair (ρ_ij = v₂(A_i − A_j) ≥ 0), and likewise the
capped Riesz kernel R_{θ,K} = 2^{θ·min(ρ,K)} ≥ 0. For real weights c ≤ x_i ≤ C
(0 < c ≤ C fixed constants) every term obeys c²K_ij ≤ K_ij x_i x_j ≤ C²K_ij, and summing:

    c² E_θ(1) ≤ E_θ(x) ≤ C² E_θ(1).

Both inequalities need only (a) entrywise nonnegativity of the kernel and (b) positive
product-form weights bounded on the block. Script check: exact (Fractions) at θ = 1
and numeric at θ = 1/2 on a 27-row planted-depth system — PASS. Consequence, as the
digest states: any such reweighting of the F6/W4 depth form retains the sharp
X^θR^{2−θ} law EXACTLY (constants c², C² only) — the sharpness witness of the
unweighted form survives reweighting through the lower squeeze, so no gain in the
R-exponent is available from these weights. PROVED.

**1.2 Scope confirmed — and the dyadic-block restriction is load-bearing.** The listed
weight class (|D_i|/V, V/|D_i|, (|D_i|/V)^α **on a dyadic value-block**) is exactly the
class with bounded ratio C/c (≤ 2, resp. ≤ 2^{|α|}, per block). Globally (across blocks)
|D_i|/V has power-sized dynamic range and is NOT squeezed — the statement holds per
block, which is the right scope since value-selection dyadically pigeonholes into
O(log X) blocks at X^ε cost. The digest's scoping is correct as written.

**1.3 The exclusion flag is CORRECT (verified, with witnesses).** The squeeze does NOT
exclude:
- **phase-sensitive uses**: for signed/complex weights the LOWER bound fails (script:
  alternating ±1 weights drop E_θ(x) strictly below E_θ(1) — cancellation is real);
  only the upper bound survives (triangle inequality). A phase-exploiting route is
  untouched by W12/AB — consistent with the §99 phase divide (Side B/LPP is exactly
  the designated exit).
- **cross-pair uses**: non-product pair weights x_{ij} (joint-condition pair selection)
  are not of the form x_i x_j; the termwise lower bound fails on them. A2's own
  X^{3/26} binding saving (excess-depth stratification = pair-depth-conditioned
  bookkeeping, not a bounded row-reweighting) is living proof that cross-pair/depth
  structure DOES gain on intermediate objects — the flag is not just correct but
  already exercised inside the same batch.

**1.4 New wall vs banked W7/W9 — adjudication: genuinely NEW (bank it), though its
proof is a one-line corollary.** Precisely:
- **Not W7.** W7 (TKCOMP (7.2) Montgomery guard + DENT_TOTAL §4.3) says the selection
  V MUST be spent through coefficients/selection — a hardness guard on coefficient-free
  routes. W12/AB says something W7 does not imply: one specific, natural spend-currency
  — per-row amplitude information at dyadic-block granularity, fed through any
  positive-kernel/phase-blind depth form — is COUNTERFEIT (buys exactly a constant).
  W7 demands payment; W12/AB proves this particular coin is void. Neither implies the
  other (W7 is about ‖b‖²-only skeletons; W12/AB is about weighted depth forms with
  selection data present but amplitude-only).
- **Not W9.** W9 (pinned at use: census/difference-multiplicity discipline) lives on
  the census axis; amplitude blindness is a detector-side statement. Disjoint content.
- **Nearest banked relatives (cited, not duplicated):** §101 GB-1/GB-2
  ("value-conditioning alone does not evade W6" — a quantifier-structure equivalence,
  not a quantitative squeeze on depth forms) and the W4 Lorentz master inequality
  (§99 — the UPPER-bound tool for arbitrary weights; W12/AB adds the matching lower
  squeeze on bounded blocks, i.e. the sharpness transfer). W12/AB is the two-sided,
  currency-specific wall statement none of these records.

**1.5 Proposed bank entry (house style).**

> **W12/AB (dyadic amplitude blindness).** Let θ ∈ (0,1], let W_I be any selected
> system, and restrict to rows in one dyadic value-block |D_i|/V ∈ [2^k, 2^{k+1}). Let
> x_i = f(|D_i|/V) for any fixed f with 0 < c ≤ f ≤ C on the block. Then termwise on
> the nonnegative depth kernel, c²E_θ(1) ≤ E_θ(x) ≤ C²E_θ(1); every bounded positive
> dyadic-block amplitude reweighting of the F6/W4 depth form retains the sharp
> X^θR^{2−θ} law exactly. Hence dyadic-block amplitude information alone cannot supply
> the selection input W7 demands through ANY positive-kernel (phase-blind) route.
> **Fence:** the squeeze requires entrywise-nonnegative kernels and positive
> product-form block-bounded weights; signed/complex (phase-sensitive) weights and
> non-product cross-pair weights are NOT constrained — those exits (Side B/LPP;
> pair-depth stratification à la A2) remain open. [Proof: termwise positivity +
> banked F6 sharpness. Batch-1, ≥1 window + this audit; script 36/36.]

## §2. Item 2 — the two terminal-template exclusions

**2.1 Bounded-amplitude-geometry terminal — correctly scoped; BANK as the corollary
clause of W12/AB.** Template (as quantified in the digest): terminal bounds on G_off
(or the terminal pair mass) assembled ONLY from (i) depth/geometry data (ρ_ij,
occupancy R(d,a), capacities H) and (ii) bounded per-row amplitude weights on dyadic
blocks, through positive-kernel/termwise steps. Exclusion check against the wired
witness:
- **W7's coherent column = 𝒟*′ (§107 DT-R1).** All R rows sit in ONE value block
  (|D_i| ≍ V), pairwise-shallow, coherent phases, ≍ R² pairs at the (3.2) cap. By
  W12/AB every admissible amplitude weight is ≍ 1 on 𝒟*′; by the shallow floor
  (script-verified: Σ_{i≠j}2^{θρ} ≥ R(R−1) always, since 2^{θρ} ≥ 1 — the A2
  limitation's positive-kernel form) every admissible terminal functional evaluates
  ≥ c²·R(R−1)·(kernel floor) on 𝒟*′. The template cannot certify R^{2−γ}, γ > 0,
  while 𝒟*′ is in its hypothesis class. Exclusion CORRECT.
- **No overclaim (checked).** The exclusion is terminal-object-scoped: it does NOT
  contradict A2's PROVED X^{3/26} saving on the intermediate excess-depth energy
  (Σ2^{ρ/2} ≪ X^{37/26} vs generic X^{40/26} — re-verified exact in the script),
  because that saving lives on the depth-energy currency and A2's own limitation
  paragraph concedes the shallow layer blocks transfer to G_off. Nor does it claim
  anything about templates consuming phases, cross-pair selection, or arithmetic
  (primality) input. Scope clean.

**2.2 Fixed-pair-Frobenius terminal — correctly scoped but NOT new:
DUPLICATE-OF-W10.** Template: terminal bounds consuming only fixed-pair
Frobenius/HS data (per-pair mode-ℓ², e.g. F5 flatness Σ_ω|B^ω_{rs}|² ≤ 1, or
entrywise magnitude caps), assembled by steps that are functions of entrywise moduli.
The exclusion follows from the banked witness PAIR with identical template data:
- Sylvester H: entrywise flat (script: |H_rs| = 1, HHᵀ = R·I exactly, all singular
  values R^{1/2}, nuclear norm R^{3/2}, ‖B‖_rP = R^{1/2} EXACTLY per §99(3));
- all-ones J: entrywise flat, coherent form z*Jz = R² exactly (script-verified).
Since the template's inputs cannot distinguish J from H, no template bound below R²
is derivable (J is in the class) — and the rP-route version is the Hadamard
obstruction verbatim. This IS W10's third incarnation (rP-vs-flatness, §96(3)/§99(3))
plus Lemma HJ's (H, J) pair (§99); the L⁴ sandwich gap R^{1/2} (CB-17) is the same
number in a fourth currency. Exclusion correct, scope correct (says nothing about
phase-consuming templates — exactly Lemma HJ's point). **Verdict: DUPLICATE-OF-W10;
bank only as a cross-reference line under W10** ("terminal-template quantified form:
fixed-pair-Frobenius terminals cannot go below R²; witnesses H, J"). No new wall
number is warranted — a second numeral for the same separation would violate ledger
hygiene (one wall, many currencies, per DENT_TOTAL §5.2's "one number, four
currencies").

## §3. Item 3 — the reciprocal-amplitude HS identity: PROVED; V⁻² spent; W10-blocked

**3.1 Trace computation VERIFIED.** Setup (mission normalization): T the R×N row
matrix T_{in} = χ_i(n)n^{−it_i} on (M, 2M], b the coefficient vector, D = Tb (so
D_i = D_M(t_i, χ_i)), A = diag(|D_i|), B = TT* the row Gram, w = A^{−1}D (unimodular
reciprocal-amplitude weights), S = T*A^{−1}T (N×N, PSD). Then:
- **w*Bw = ‖Sb‖²:** Sb = T*A^{−1}Tb = T*w, hence ‖Sb‖² = w*TT*w = w*Bw. EXACT.
- **tr S² = Σ_{i,j}|B_ij|²/(|D_i||D_j|):** tr S² = tr(A^{−1}BA^{−1}B) =
  Σ_{i,j}(A^{−1})_{ii}B_ij(A^{−1})_{jj}B_ji and B_ji = B̄_ij (B Hermitian). EXACT —
  a one-line cyclic-trace computation; no completion, no glue. Script: both identities
  verified numerically to 1e−8 on two random (R, N) instances; PASS.
**3.2 The V⁻² spend is real.** Selection gives |D_i| ≥ V, so termwise
tr S² ≤ V^{−2}Σ_{i,j}|B_ij|² (script-verified), and the diagonal contributes
≍ RM²/V² — the currency genuinely consumes the selection (W7-compliant in the spend
sense), which is what makes the identity worth recording.
**3.3 The W10 block is CONFIRMED as claimed.** Consuming tr S² requires a bound on the
pair-ℓ² Σ|B_ij|² — precisely the (6.6)_η object — and the coherent adversary 𝒟*′
saturates Σ|G_ij|² ≍ M²Q_I (§111/§115), so the route lands on tr S² ≍ M²Q_I/V²
unconditionally-best, reproducing the standing bound: no b < 30/13 through this
identity without an η > 0 input it cannot itself supply. It is additionally
C6-fenced (§115: a trace-square is a 4th-moment/ℓ² object — evaluates ON the η = 0
boundary). **Verdict: BANK as a tool identity** (cross-reference: §90(vi)/§96(4)
O(1)-tensor normalization — this is its exact pairwise companion), with the block
recorded in the entry: "spends V⁻², converts only through (6.6)_η — reprice per §111;
not an independent dent axis."

## §4. Item 4 — zero-slack literature re-check: all five differences EXACT

Script (exact Fractions), all PASS:

| endpoint | − 9/13 = | claimed | verdict |
|---|---|---|---|
| Chen 12/17 | (156−153)/221 | 3/221 | ✓ EXACT |
| Chen 7/10 | (91−90)/130 | 1/130 | ✓ EXACT |
| Chen 28/39 | (28−27)/39 | 1/39 | ✓ EXACT |
| Dickinson 251/320 | (3263−2880)/4160 | 383/4160 | ✓ EXACT |
| DKMS 7/8 | (91−72)/104 | 19/104 | ✓ EXACT |

All five differences are strictly positive: every audited published endpoint sits
strictly ABOVE the mission binding exponent 9/13 — zero slack toward the named
frontier R(X^{10/13}, X^{7/13}) ⪅ X^{9/13−δ} (§39), i.e. no published large-value
theorem already delivers it. Consistency with the banked confirmations (verified in
exact rationals in the script): the binding point satisfies V = M^{7/10} (σ = 7/10
exactly); F7's compulsory capacity H = M²/V² = X^{6/13} matches A1's occupancy theorem
at q₁ = V²/M = X^{4/13}; A2's binding computation max(X^{36/26}, X^{37/26}, X^{36/26})
= X^{37/26} vs generic X^{40/26} (saving X^{3/26}) is internally consistent. **Two
flags (grade hygiene, no defect found):** (i) the digest's "Chen's four large-value
terms all saturate at X^{8/13} at the binding square" is an internal window computation
whose normalization is not reproduced in the digest — not re-derivable here; graded
**CITED-from-digest** (the checkable part — all endpoints ≥ 9/13, exact differences —
is PROVED). (ii) "fifth independent zero-slack confirmation" is the digest/§116 ledger
count; the enumeration of the prior four is not reproduced in the digest — count graded
CITED. Neither flag affects any verdict. **BANK the confirmation row.**

## §5. Fail-closed inventory

- **PROVED this audit** (script-certified, 36/36): the termwise squeeze (both bounds,
  exact at θ = 1 and numeric at θ = 1/2); the signed-weight lower-bound failure (the
  phase-exit witness); the shallow floor Σ2^{θρ} ≥ R(R−1); Hadamard witnesses
  (entrywise flatness, HHᵀ = R·I, coherent-J R²); both HS identities (w*Bw = ‖Sb‖²,
  tr S² = Σ|B_ij|²/(|D_i||D_j|)) + the V⁻² spend inequality; all five zero-slack
  rational differences + positivity; the binding-consistency arithmetic (σ = 7/10,
  H = X^{6/13}, q₁ = X^{4/13}, A2's X^{37/26} vs X^{40/26}).
- **BANKED on acceptance:** (a) wall **W12/AB** with the §1.5 entry text (incl. its
  §2.1 terminal corollary clause); (b) the W10 cross-reference line (§2.2 template
  form — no new numeral); (c) the reciprocal-amplitude HS tool identity with its
  W10/C6 block (§3.3); (d) the zero-slack confirmation row (§4).
- **DUPLICATE:** the fixed-pair-Frobenius terminal exclusion (of W10/Lemma HJ).
- **CITED (not re-derivable from the digest):** the "Chen four terms at X^{8/13}"
  display; the "fifth confirmation" count; F6 sharpness (banked, §97 CB-1..4);
  𝒟*′ (§107 DT-R1); ‖H‖_rP = R^{1/2} equality (§99(3)); 𝒟*′'s Σ|G_ij|² ≍ M²Q_I
  saturation (§111/§115).
- **REFUTED:** nothing.
- **NOT claimed:** any dent (all four items are walls/tools/confirmations); any
  constraint on phase-sensitive, cross-pair, or arithmetic-input routes (explicitly
  fenced OPEN in W12/AB); any change to W7/W9/W10/W11 content; any (6.6)_η progress.

Script: `FABLE_B1_WALLS_AUDIT_check.py` (vault copy of scratchpad
`b1_walls_check.py`), 36/36 PASS.

**DIAL: b\* = 30/13 at σ = 7/10, c\* = 2/15 — UNMOVED. NO PUBLISHING — vault only.**
