# FABLE_U6_VERDICT — ADJUDICATION of the U6 audit triple (walls / sector / toolkit): W16-TM and W17-RIESZ **REGISTER as walls of record** (masked-PP is PROVEN-arithmetic in the exact fenced sense); the HBP peak-sector closure **BANKS** (citation-verified, margin recomputed a THIRD time independently: excess 1.4977·10⁻⁶); the base-4 hard-core reduction **ADOPTED as reduction of record for the amplitude-localization role**, superseding the sub-Gaussian threshold versions (role-scoped: the 2D lifts remain the arithmetic-phase coordinates); U6(f) (3.2)/(QF) glosses **CONFIRMED candidate-only** — not adopted; W18-1THRESH registered

(2026-07-21, session b3ba2db7, FAIL-CLOSED ADJUDICATOR of AUDITS W/S/T.
Inputs read IN FULL: FABLE_U6_WALLS_AUDIT.md (341 ln), FABLE_U6_SECTOR_AUDIT.md (199 ln),
FABLE_U6_TOOLKIT_AUDIT.md (253 ln), FABLE_BATCH3_TRIAGE.md U1–U11, MATH_NOTES §120–§124.
BANKED items honored, not re-audited: carry refutation (U1), ternary lift identity
(batch3-lift-audit), cross/model closure + bridge kit (u5-audit; FABLE_U5_CLOSURE_AUDIT
verdict BANK confirmed on disk). Personal re-verification script:
`u6_adjudicator_check.py` (scratchpad; vault copy `FABLE_U6_VERDICT_check.py`) —
**28/28 groups PASS**, independent of both audit scripts. Grades PROVED/CITED/
CONDITIONAL/GAP/REFUTED; §94 discipline. Dial-free workflow. Vault only.)

## §0. THE FOUR RULINGS

| # | Question | RULING |
|---|----------|--------|
| 1 | W16-TM + W17-RIESZ walls of record? | **YES — REGISTERED.** All eight sub-items PROVED (51/51 audit script + adjudicator re-verification). Masked-PP frontier is **PROVEN-arithmetic** in the exact fenced sense of §2 below. Numerals collision-free (W12/AB → W13/CARRY → W14/W15 (u5) → W16/W17). |
| 2 | HBP peak-sector closure banks? | **YES — BANKED** (CITED HBP Lemma 1 + §6 Vaughan; PROVED transplant). Margin now certified by THREE independent computations. One display-debt logged (U6-S-D1, routine wrapper). PR/Leung/Bourgain dispositions ratified; W18-1THRESH registered. |
| 3 | Base-4 hard-core reduction = reduction of record? | **YES — ADOPTED, role-scoped**: it supersedes the sub-Gaussian threshold versions for the amplitude-localization role (unconditional, parameter-free, polynomial exceptional measure 1.5m^{−2/3}). The arithmetic-phase (arc) coordinates are NOT displaced; high-|G₄| mass stays GAP. |
| 4 | U6(f) (3.2)/(QF) glosses | **CANDIDATE-ONLY CONFIRMED.** Not adopted. The audited chain's own formulas govern; adoption of any reconstruction requires a dedicated equivalence audit. |

DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED (adjudication only; literal-bulk closed by this workflow: 0%).

## §1. Personal re-verification (mandated items) — all CONFIRM

**1.1 G₄-moment polynomial arithmetic — CONFIRMED (exact).**
Re-derived the class decomposition from scratch: ordered pairs (A,B) of 2-subsets split
A=B (size C(m,2), decomposition count N=1), |A∩B|=1 (size m(m−1)(m−2), N=2 — shared
index forced into C∩D, {a,b} split), A∩B=∅ (size C(m,2)C(m−2,2), N=6 = ordered 2-2
splits of the 4-set). My script: class sizes sum to C(m,2)² ✓; disjoint multiplicity 6
verified on the convolution multiset ✓; M[1+4(m−2)+3(m−2)(m−3)] = C(m,2)(3m²−11m+11)
in exact integers m = 2..60 with the coefficient arithmetic 1+4m−8+3m²−15m+18 = 3m²−11m+11
✓; direct convolution equals the formula for m = 2..9 ✓ (m=3 hand-check: sums
{10,22,25,34,37,40} with multiplicities {1,2,2,1,2,1}, Σr² = 15 = 3·5 ✓). Markov constant:
C(m,2)(3m²−11m+11) ≤ 1.5m⁴ exactly (3m²−11m+11 ≤ 3m² ⟺ m ≥ 1) ⟹
meas{|G₄| > m^{7/6}} ≤ 1.5m^{−2/3} ✓; low-cut exponent 7/3 + 1 = 10/3 < 4 ✓.

**1.2 HBP margin fractions — CONFIRMED (third independent computation).**
Exact rationals: 2·(263/308) − 1 = 218/308 = **109/154** (lowest terms, 109 prime) ✓;
Vaughan bookkeeping 1 − (1/2)(45/154) = 263/308 exact ✓; 4/5 < 263/308 (N^{4/5} dominated) ✓.
Recomputed from HBP §7's formula with my own code (not the sector audit's):
F(1.181,16) = **4770.13773** (2¹⁶-term sum) ⟹ E(0.863665) = 0.7077937055 vs
109/154 = 0.7077922078: **true excess 1.4977·10⁻⁶ > 10⁻⁸** with two orders to spare ✓;
GRH branch E(0.722428) = 0.5000006588, excess 6.59·10⁻⁷ ✓. Naive Chernoff at the same
threshold: 0.863665²/(2log2) = 0.538 < 109/154 — the citation is load-bearing, exactly as
the sector audit found ✓. S5 arithmetic: 12log2/5 = 1.663553 > 1 ✓; idealized-constant
threshold √(6log2/5) = 0.9120 > 0.863665 (inside the HBP-closed sector — wall content
robust) ✓.

**1.3 Thue–Morse per-label inequality + UNIFORMITY — CONFIRMED.**
Recurrences re-verified boundary-exact for ALL h at m = 2..11 (my own array build) ✓;
|C_m(h)| ≤ 2^{m−1} at m ≤ 14 with C_m(1) = −(2^m−(−1)^m)/3, interval
[−2^{m−1}, −2^{m−2}], sharpness C_m(2^{m−1}) = −2^{m−1} ✓. Per-label at m = 10, all 1260
labels exhaustively: t·(t∘T_Q) ≡ +1 on every mask point, masked count exactly 2^{m−4},
no exchange shift hits 2^{m−1}, min_Q[2^{m−4} − (1/16)C_m(|k_Q|)] = **(21/512)2^m** exact,
max_Q C_m(|k_Q|) = (11/32)2^m, and 21/512 > 1/32 strict ✓. The UNIFORMITY claim rests on
two pillars, both independently verified: (i) the central-layer masked count is
LABEL-INDEPENDENT — pinning 4 bits leaves free weight 2 + Bin(m−4,1/2) regardless of
positions; verified exactly at m = 12 (identical count 238 across 15 assorted labels,
fraction 0.930 of 2^{m−4}, inside the Hoeffding envelope; Hoeffding exponent
2η₀ log m·(1+o(1)) gives the label-free o(1) = O(m^{−2η₀})) ✓; (ii) the scalar-side layer
defect obeys |C_K − C| ≤ 2·#{out-of-layer} UNIFORMLY in the shift (each dropped pair has
an out-of-layer endpoint; verified numerically) ✓. Hence the per-label floor
2^{m−4} − (1/16)2^{m−1} = 2^{m−5} = (1/32)2^m is uniform with label-independent o(1),
and the family aggregate ≥ (1/32−o(1))2^m|F_m| for EVERY F_m follows by summing positive
uniform lower bounds — the digest display is faithful, and per-label positivity is
exactly why cardinality/deletion/averaging arguments die. **The uniformity claim is
sound as stated.** Bonus check: Riesz moments E F₄ = Δ/2, E|F₄−Δ/2|² = 3m/4,
E G₄ = (Δ²−m)/8 and μ_S mass 1 re-verified exactly at m = 6 for four S (my own
quadrature; grid degree-safe) ✓; 256 = 4·64 (digest's ρ⁴/256 conservative by exactly
factor 4 vs the proved ρ⁴/64) ✓.

## §2. RULING 1 — W16-TM and W17-RIESZ: walls of record. REGISTERED

The walls audit's eight sub-verdicts stand (nothing failed my spot re-derivations; the
load-bearing subtleties — boundary-exactness of both recurrences, the auxiliary
C_m(1) ≤ 0 at h = 1 only, kernel-freeness vs (false) height-2 distinctness (F3), bare
factorization vs dissociativity placement (F2) — are all correctly located). The wall
entries BANK with the walls audit's §4 text verbatim, constants ρ⁴/64 (W17) and
2^{m−5}-strict (W16).

**Scope statement of record (the exact fence):** SOFT inputs = L² budget, sup, support/
layer data, label-family cardinality, Lebesgue/Haar measure of |F|-threshold sets, sup
bounds over such sets, algebraic identity rearrangement. The witnesses t = χ_{[m]} and
{f_S} sit inside every SOFT budget the chain grants g and carry critical-scale mass that
a soft closure would have to deny: therefore **no closure of masked-PP — in ANY of the
four proved-equivalent packagings (Walsh 15-sector/Lemma E; LIFT-HARD on T²; multitorus
L2; masked minor-arc dispersion), nor of the band lemmas J/HC/H — whose every input is
SOFT can be correct**. The difficulty class of masked-PP is PROVEN-arithmetic in exactly
this sense. NOT fenced (open exits, verbatim adopted): (i) arithmetic of g = ν−β
(major-arc cancellation, Vaughan I/II dispersion on prime support, Mauduit–Rivat
digital-prime estimates — the witnesses ARE Walsh characters, so beating the Walsh
spectrum with prime input is the named direction; companion positivity/QF-floor);
(ii) frequency-moment routes ∫|Q|^{2r} (W17 witnesses have exponentially huge fourth
moment — unfenced here; separately walled by W14-RESTRICTION); (iii) hybrid chains (soft
steps around an arithmetic consumption point are legal — the HBP sector closure is the
precedent); (iv) growing-W structure exploitation. NOT claimed: Goldbach-hardness;
any bulk closure. Any future core prompt must name its arithmetic consumption point;
an all-SOFT tool list is pre-refuted.

**Numeral hygiene (F4 resolved):** disk state confirms W12/AB (FABLE_B1_WALLS_AUDIT),
W13/CARRY (U1 candidate name), W14-RESTRICTION + W15-SPINE-POINTWISE (proposed in
FABLE_U5_TOOLS_AUDIT with numbering explicitly after W12/W13). W16/W17 are collision-free.
Namespace caution logged: the vault's AUDIT_W13_*.md / LEMMA_W13_PROOF.md are the DH
campaign's Lemma W13 (2026-07-13) — a LEMMA namespace, not this wall ledger; no collision.

## §3. RULING 2 — HBP peak-sector closure: BANKED (citation-verified)

S1's four sub-claims are ratified; the margin is now triple-computed (HBP's published
10⁻⁸; sector audit's 1.4977·10⁻⁶; my independent 1.4977·10⁻⁶). **Statement of record:**
∫_{minor ∩ {|F| ≥ 0.863665m}}|Q|²|G|² = o_W(Xm⁴), strict exponent margin
≥ 10⁻⁸ − 6ω > 0 (6ω = 2×HBP's 3ϖ); Lemma 1's proof is L-function-free (Ball
martingale/Chernoff + dyadic self-similarity + h = 16 finite computation) and the
paper's L-function half (§§2–5) is NOT consumed — admissible under the campaign bar;
transplant intrinsic in L = m, X ≍ 2^m. Unresolved surrogate band after banking:
**m^{1/2+α} < |F| < 0.863665m** (the U11(a) affine refinement to λ* = 0.799018841 is
NOT banked here — see §6 debt D2). Gloss fix adopted: HBP's parameter is P, not "Y".

**Display-debt U6-S-D1 (logged, non-blocking):** the Vaughan Thm 3.1 wrapper for the
campaign's ν/β-weighted odd-dyadic Q (dyadic subtraction + partial summation) and the
elementary β-side minor-arc bound must be displayed in the sector file before the
closure is consumed as fully self-contained. Routine, no new arithmetic input (S1(iv));
banking proceeds under the house bank-with-caveat pattern.

**Citation dispositions ratified:** Pintz–Ruzsa Lemma 6 VERIFIED (0.789401L outside
µ(E*) ≪ N^{−3/5}L^{−100}; locator = PR II (2020) Lemma 6, origin = PR I Cor. 2 — record
both; affordability pairs with Vaughan-4/5 (2·4/5−1 = 3/5 exactly), NOT with 263/308;
fixed contraction insufficient — c₁^{2k−2} needs spare powers, Lemma R has none and
needs a vanishing constant). Leung arXiv:2402.07941 VERIFIED (individual V(N;q) open;
all moment theorems conditional on the uniform q-variant HL k-tuple Conjecture 1.1) —
this UPGRADES the toolkit audit's "CITED (unverified here)" hedge; ledger should carry
Leung as VERIFIED. Bourgain II BARRED classification VERIFIED verbatim from §1
(L-functions/zero-free regions/Gallagher–Iwaniec 2-power moduli/Siegel bookkeeping all
load-bearing; one-prime only; the r = 4 density-1/16 consistency bonus adopted: his
theorem is the one-prime analogue of masked-νν, proved WITH L-functions — sharpens the
two-prime + L-free difficulty class).

**W18-1THRESH REGISTERED** (new wall, from S5 with the constant-provenance caveat
inline): one-threshold sub-Gaussian × sup-Vaughan chains cannot close any fixed
ρ < 0.912 even at the Chernoff-ideal constant (at the provable 1/4-constant: never —
ρ² > 12log2/5 = 1.6636 > 1), while the open band requires ρ ↓ 0; multiscale
(HBP-type self-similarity) or arithmetic input REQUIRED. Consistent with and
complementary to W16/W17 (this fences a chain SHAPE; they fence input CURRENCIES).

## §4. RULING 3 — base-4 hard-core reduction: REDUCTION OF RECORD (role-scoped)

**ADOPTED:** D₂(g) = 2^{−m}∫_{{|G₄|>m^{7/6}}}|Q₄|²|G₄|² + O_W(m^{10/3} + m³polylog),
exceptional measure ≤ 1.5m^{−2/3} — the default amplitude localization of the campaign,
superseding the sub-Gaussian threshold versions (U2's fiberwise (r,s)-parameter joint
sets; the ρ_{ℓ,m} c_ℓ-adapted high-set version) for that role. Grounds: (i) consumes
only banked inputs (§120-T1 via B3-L-REC; Σ|g|² ≪_W m2^m; the three-coding identity
U6-T1); (ii) parameter-free threshold, exact fourth-moment Markov, POLYNOMIAL
exceptional measure — effective at all m, vs the sub-Gaussian route's late onset
(U6-T-N2: crossing only near m ~ 10⁹–10¹²); (iii) single-torus, no φ-average, no
(r,s,ℓ) bookkeeping; (iv) the remaining GAP object is the same masked-PP coordinate by
the proved interchangeability.

**Role limits (binding on future prompts):** (a) the 1D base-4 marker DISCARDS the
arithmetic phase 2^aθ (toolkit §1 note (ii)) — every consumer needing major/minor-arc
structure (the HBP sector closure, spine estimates, masked minor-arc dispersion) must
run in the true-phase or 2D-lift coordinates; the supersession covers the
amplitude-localization ROLE only and does NOT deprecate the ternary/base-5 lifts.
(b) U6-T6's c_ℓ-adapted mechanics remain the record for quantile-normalized (c_ℓ²)
bookkeeping, with its 4th-moment Markov variant preferred over the late-onset
sub-Gaussian variant (U6-T-N2). (c) The high-|G₄| mass is GAP — no closure implied;
the frontier's identity is unchanged. (d) Coexistence: later-wave reductions on the
true phase (U8(a)'s D₂ = P_m(minor) + o_W(m⁴), separate audit scope) are
arithmetic-phase statements — the base-4 reduction is the record within the
marker/moment lane, not a rival of those.

Toolkit bank list U6-T1…T6 RATIFIED as graded, including: the N1 wording fix (base-5
"used (with margin)", not "needed" — base-4 already closes h = 3 at the b = h+1
boundary); the new exact identities (2^{−m}∬|P̃|²|H̃₅|² = mQ — the D-term is
diagonal-only on the base-5 lift; E₁ = S₁ + mQ; D₁ = (m−2)S₁ layer-free); preimage-grid
sampling with all depths r ≤ m−(1+ε)log₂m closed; the Haar-variance identity exact for
any even modulus with Lemma DV honestly GAP; caveat U6-T-C1 (window (24)–(25) not
vaulted — the audit certifies the reconstruction, and the reconstruction is what banks).

## §5. RULING 4 — U6(f): candidate-only CONFIRMED

The one window's explicit forms for (3.2) (a J_W(r) > 0 display) and (QF)
(physical-space quadratic fluctuation of T_X − M_{X,w}) are that window's own glosses.
**They are NOT adopted.** The audited chain's own formulas govern the side-hypotheses of
record; a window's reconstruction of a side-hypothesis must never be silently promoted —
adoption would require a dedicated audit proving equivalence to the governing forms.
(Same discipline applies forward: U9(e)'s explicit η(W)/c² (QF) shape is a display under
its own future audit, not adopted here.) None of the three U6 audits consumed the
glosses — correctly out of scope. CONFIRMED as flagged in the digest and §124.

## §6. Inconsistencies and debts (all logged, none blocking the rulings)

- **D1 (status upgrade):** toolkit lists Leung "CITED (unverified here)"; sector S3
  verified it same-day. Ledger status: VERIFIED. No math conflict.
- **D2 (audit debt):** U11(a) assigns the HBP-affine refinement (λ* = 0.799018841,
  E(0.722428) reused at (ξ,h) = (0.905,16)) to "u6 scope", but none of the three U6
  audits covers it — **audit still owed**; until then 0.863665 is the banked ceiling
  and 0.799… must not be consumed.
- **D3 (unbanked residue):** digest U6(d)(iii) "explicit sub-Gaussian constant
  κ = cos(π/8) via chord-bound convexity" is in NO audit's scope — remains unaudited,
  not banked (harmless: banked B3-L3 serves every consumer).
- **D4 (display debt):** U6-S-D1 (§3) — Vaughan wrapper + β-side minor bound display.
- **D5 (cosmetic, adopted):** "Y" → P (S1); "needed" → "used (with margin)" (U6-T-N1);
  "height-2 uniqueness" read as kernel-freeness (walls F3); digest ρ⁴/256 conservative,
  banked entry carries ρ⁴/64 (walls F1).
- **D6 (namespace):** DH-campaign LEMMA W13 files ≠ wall W13/CARRY — distinct
  namespaces, no ledger collision (recorded so nobody "renumbers" spuriously).
- **Reverse-martingale/filtration sub-Gaussian proofs (U6(e))**: digest-CITED only,
  unbanked — consistent across audits; no action.

## §7. Ledger deltas (adopted by this verdict)

BANK: W16-TM; W17-RIESZ; W18-1THRESH; HBP peak-sector closure (statement of record §3,
debt D4); PR-Lemma-6 import (locator + 4/5-pairing pin); Leung frame (VERIFIED);
Bourgain-II BARRED classification (+ r = 4 sharpener); U6-T1…T6 as graded (T3 = the
reduction of record, role-scoped per §4). GAP (unchanged, honest): high-|G₄| mass =
masked-PP; Lemma DV. REFUTED: nothing. Literal-bulk closed by the entire U6 audit
cycle: **0%**. Frontier identity: UNCHANGED (masked-PP, four packagings) — now
hardness-classified (PROVEN-arithmetic), sector-narrowed (HBP peak banked), and
localization-normalized (base-4 hard-core reduction of record).

**DIAL: b\* = 30/13 at σ = 7/10, c\* = 2/15 — UNMOVED. NO PUBLISHING — vault only.**
Script: `FABLE_U6_VERDICT_check.py` (28/28 PASS, independent of audit scripts).
