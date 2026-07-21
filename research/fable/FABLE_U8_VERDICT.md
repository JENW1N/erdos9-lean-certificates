# FABLE_U8_VERDICT — Wave-5 adjudication (masked-major reduction, middle-box theorem, census block)
(2026-07-21. Fail-closed adjudicator over FABLE_U8_MASKEDMAJOR_AUDIT.md, FABLE_U8_MIDDLEBOX_AUDIT.md,
FABLE_U8_CENSUS_AUDIT.md + FABLE_BATCH3_TRIAGE.md U1–U8 + MATH_NOTES §120–§126 (context §127–§128).
All three audit certificate scripts re-run: PASS (exit 0, no FAIL lines). Adjudicator's own
re-verification: FABLE_U8_VERDICT_check.py (independent code, not copied from the audit scripts) —
8/8 PASS. Grades per §94: PROVED / CITED / CONDITIONAL / GAP / REFUTED. Vault only.)

---

## §1. PERSONAL RE-VERIFICATIONS (the three mandated items + spot-audits)

**(1a) Lemma 7.4 — the middle-denominator parity argument: RE-PROVED, CONFIRMED.**
Hand proof re-derived: γ = u/(2^s v) reduced, v odd, s = v₂(K′) ≤ v₂(K) ≤ t; over denominator
2^{t+1}v the numerator is u·2^{t+1−s} + kv = even + odd = ODD, so no power of 2 cancels;
q* = 2^{t+1}·(v/gcd) with v/gcd an odd divisor of the odd part of K′ ⟹ 2^{t+1} | q* and
2^{t+1} ≤ q* ≤ 2^{t+1}K. My own exhaustive loop (independently written): all K ≤ 12, all reduced
γ with denominator dividing K, t ∈ [v₂(K), 8], all odd k < 2^{t+1} — **39,736 cases, zero
failures** (case count matches the audit's exactly = same case space, independent code).
Counterexample at t < v₂(K′) confirmed (1/8 + 1/8 = 1/4). Refinement recorded: the failure mode
is EXACTLY s = t+1 (for s ≥ t+2 the conclusion 2^{t+1} | q* still holds, via denominator 2^s);
the stated hypothesis t ≥ v₂(K) is the clean sufficient form and is all the application needs
(K = O_W(1), t ≥ εm). The coprimality handoff to Vaughan is automatic (reduced fraction).
**Grade: PROVED.**

**(1b) The 53/432 cross-check: CONFIRMED EXACT (adjudicator's own rational arithmetic).**
5/27 − 1/16 = (80−27)/432 = 53/432 ✓. The census series Σ_{s≥0}(s+1)²2^{−2s−4}: GF
(1+x)/(1−x)³ at x = 1/4 = 80/27 exactly ⟹ census (1/16)(80/27) = 5/27 ✓; s = 0 stratum = 1/16
= the intended swap ✓; s ≥ 1 tail = U5's balanced-carry series Σ_{r≥1}(r+1)²2^{−2r−4} = 53/432
✓ (same series, coordinate change r = s — the two windows' constants interlock with no free
parameter). Ratios: alias/intended = 53/27 ✓ (U5's majority-alias); alias fraction of
equal-layer mass 53/80 ✓; labelled contamination (53/432)(m⁴/4) = 53m⁴/1728 ✓. Gloss
refutation confirmed: Σ_s C(2s+2,s+1)16^{−s−1} = 1/√(1−1/4) − 1 = 2/√3 − 1 ≈ 0.1547 ≠ 5/27 —
the central-binomial phrasing is STRICKEN from the record; the banked form is the (s+1)²
series. **Grade: PROVED; cross-check is a genuine independent two-window consistency proof.**

**(1c) Prop 6.7 (R-minor ⟺ Lemma R) — the limit-order argument: VERIFIED BY HAND.**
At each FIXED ℓ: |D₂(d,W_ℓ) − P_m(T∖M_m(W_ℓ))| = o_{W_ℓ}(m⁴) and c_ℓ > 0 is a fixed constant,
so with a_m = |D₂|/(c_ℓ²m⁴), b_m = |P_minor|/(c_ℓ²m⁴): |a_m − b_m| ≤ o_{W_ℓ}(1)/c_ℓ² → 0 as
m → ∞, and by limsup subadditivity |limsup_m a_m − limsup_m b_m| ≤ limsup_m|a_m − b_m| = 0 —
the inner limsups are EQUAL at every ℓ, with the W_ℓ-dependent error rate dying under the inner
m-limit BEFORE ℓ moves. The outer ℓ → ∞ limit therefore transfers verbatim in both directions
for the SAME (W_ℓ, c_ℓ) sequences. No uniformity in ℓ is used or needed; this is exactly the
e_W/c_W² ratio discipline the U7 blind audits demanded. **Grade: PROVED (mod banked U5 inputs
feeding the o_{W_ℓ}(m⁴), as Audit A states).**

**(1d) Spot-audits (adjudicator's own code, all PASS):**
- The no-carry heart of Audit A §1: exhaustive m = 6, all labels × all masked x — integer
  shift = Boolean exchange EXACTLY, layer preserved, block preserved.
- C2 multiplicity: my own enumeration m = 8..13 reproduces n₁/n₂/n₃ exactly; both identities
  Σr = 6C(m,4), Σr² = M_m + 2(m−4)²(m+1) at 30 sample points; **n₃ = (m−4)(m−5) independently
  re-derived** from template distinctness (all three templates valid ⟺ t ≥ s+3, t ≤ m−3:
  2·Σ = (m−4)(m−5)) — the audit's template mechanism is right.
- C1 census: my own m = 16 enumeration — intended stratum = 1/16 EXACTLY, equal-layer inside
  the exceptional budget.
- Audit A N4 replication: label-average vs class-average of S₇ — (1−ratio)·m =
  0.0834/0.0847/0.0850/0.0852/0.0855 at m = 30/60/90/120/240: constant ⟹ pure O(1/m), the
  1/64 = (1/16)(1/4) bookkeeping is consistent.
- Ramanujan→Euler Σ_{q|W}μ²c_q(t)/φ(q)² = S_W(2t): exact, W = 7, 15, 105, t ∈ [−40,40]
  (my own μ/c_q implementation).
- Lemma 7.2 odd support (sign flip under +2^t) AND its persistence under the parity
  restriction (the B_C case) — direct DFT check.

---

## §2. RULING 1 — THE REDUCTION OF RECORD: **YES**

**D₂(d,W) = P_m(T ∖ M_m(W)) + o_W(m⁴), with R-MINOR ⟺ LEMMA R (Prop 6.7), is RATIFIED as
the REDUCTION OF RECORD for the bulk front** — grade **PROVED modulo the banked ledger**
[B1 U5 cross/model closure ×2 routes; B2 four-endpoint averaging — both in the u5 audit queue;
B3 DMR/Kátai κ-layer removal; B4 Selberg fixed-modulus PNT-APs]. The window adds NO new
unproved analytic input; the certification auto-upgrades to unconditional PROVED the moment u5
clears, and fails closed onto whatever u5 finds otherwise. Conditions of ratification, all
binding on the statement of record:
- **A1 incorporated** (per-arc L¹(D_N) ≪ log T assembly is the assembly of record; global
  Cauchy–Schwarz is PROVABLY insufficient at m^{17/4}√(WT) — since the digest cannot certify
  which route the window used, A1 is now normative, not optional).
- **A2 incorporated** (deleted-label/Σ_Q bounds by double counting; per-cylinder prime mass is
  not an available primitive).
- **A3 incorporated** (L_{m,W} pinned: any ω(log m) ≤ L ≤ o(m/log m); canonical L = ⌈log²m⌉).
- **A4 adopted** (T := min(m^{1/8}, ε_{m,W}^{−1/3}, τ_m^{−1/2}): all three slow-scale
  conditions simultaneously, NO lower bound on η₀ — robustness upgrade, any η₀ ∈ (0, 0.17]).
- **A5 registered as a STANDING CONSTRAINT** for every future bridge lemma: the two-prime DMR
  layer swap loses m^{1−2η₀} ↛ 0 at η₀ ≤ 0.17; bridges must preserve K_m throughout or route
  around via one-sided/averaged mechanisms (this window's construction complies).
- The ā2̄ unimodular phase cancellation in |A_main|² is load-bearing and structurally correct
  (re-derived here: amplitude μ(q)/φ(q), phase e(−a2̄/q) identical in both slots of B·Ā).
Replication note: U9-R1 (88m window, queued u9) independently re-derives the closure with slow
R_m → ∞ and the even/dyadic coefficient analysis — the reduction will hold with two
independent proofs once u9 banks.

## §3. RULING 2 — MIDDLE-BOX THEOREM: **BANKED (as scoped); MECHANISM REGISTERED**

**The middle-box four-mask major-arc theorem is BANKED** with the audit's scope wording
verbatim: unlayered masked object, captured slow-scale fixed-modulus arcs, label box J_ε
(density (1−2ε)⁴ + O_ε(m^{−1}) → 1); untwisted main term (1/16)Σ_box S_{2W}(h)·J; masked
centered major-arc term o_{W,ε}(Xm⁴). Two audit corrections are PART OF the banked statement:
1. **Citation of record: R. C. Vaughan, The Hardy–Littlewood Method, 2nd ed., Theorem 3.1**
   (log⁴). "Montgomery–Vaughan Thm 17.1" is REFUTED as a locator (published MNT I has 15
   chapters; probable mutation of HBP's "Vaughan [17, Thm 3.1]"). The unlocatable 5/2
   log-power is immaterial — half a power of X^{min(ε/2,1/5)} headroom, η < min(ε/4, 1/10).
2. **The Abel/partial-summation wrapper at the exact rational is MANDATORY on the upper
   half-box** (2^{t+1} > (X/T)^{1/2}: arc radius exceeds q*^{−2}, naive Vaughan hypothesis
   fails there); cost (1 + 4πT) = X^{o(1)}. Audit-supplied step B4(ii) is normative. The B_C
   quadrants need no wrapper (geometric sums, full-ε saving, B4(iii)).
Lemmas 8.3/8.4 remain **GAP** (correctly quarantined); the B8 hygiene register is adopted as
standing: (i) ε sent to 0 outside the m-limit, safe display ε_ℓ ≤ c_ℓ²δ_ℓ/C_{W_ℓ}; (ii) the
"j→ℓ→d" nesting must be pinned with d INNERMOST; (iii) 8.4 may not consume a prime-pair DMR
layer swap (= A5); (iv) Σ_j w_j ≪ 1 uniformly in d, support inside J_{ε/2}.

**MECHANISM OF RECORD — REGISTERED: "TWISTS ARE MINOR-ARC OBJECTS."** Every nonempty box
character moves every captured frequency to a reduced denominator divisible by
2^{t+1} ∈ [X^ε, X^{1−ε}] (Lemma 7.4, personally re-proved §1a) — Vaughan's power-saving range;
Walsh corrections cannot contaminate fixed-modulus arcs. First defeat of the Walsh-twist
obstruction; W16-TM compatible by three independent mechanisms (label scope; input class —
the theorem SPENDS arithmetic, which W16 exempts; and the quantitative one: TM major-arc
correlation mass ≤ X^{0.585} = o(X) per shift, per-digit base √3 — verified). U9-R2 (89m
window, queued u9) re-derives the mechanism on a DENSITY-ONE box J_m = [(log m)², m−(log m)²]:
once u9 banks, the mechanism has two derivations and an almost-full box.

**Minor-arc extension assessment (B10) — ADOPTED as the honest map.** No free extension
exists: on the measure-≈1 minor region the U5(d) q-cancellation wall reappears exactly
(sup×L¹ loses X^{1/2}); twisting is neutral there. What IS new and registered: (i) P_C has NO
major arcs (lower bound q* ≥ 2^{t+1} is K-free); its mass lives on the level-2^{t+1} middle
spine, measure ≤ X^{−ε+o(1)}; (ii) narrow pockets q′ ≤ X^{ε/2} closed verbatim; (iii) **the
TRANSFORMATION LEVER: twist-sector minor mass REDUCES (m^{O(1)} ℓ¹ cost + wide-β transfer) to
UNTWISTED masked-|P| mass on the middle dyadic spine** — the endgame lever. Remaining, in
spine coordinates: (a) spine levels r ∈ ((1/2−ε)m, (1−ε)m] at natural radius X^{−1};
(b) the wide-β regime — bilinear dispersion in the label aspect against Γ_C, |Γ_C| ≤ m^{4−|C|};
(c) the genuine minor core — provably arithmetic (W16/W17).

## §4. RULING 3 — CENSUS BLOCK: **ALL FOUR BANKED**

- **C1 BANKED** (80/27 equal-layer census; census 5/27, intended 1/16, alias fraction 53/80;
  exceptional bound 4·2^{−L} exact). ★ The **53-cross-check is BANKED as the census/
  carry-expansion consistency lemma**: 5/27 − 1/16 = 53/432 = U5's balanced-carry series —
  same series, different coordinates, two independent windows (personally re-verified §1b;
  a third derivation [100m window, U10] is queued — will make it ×3). The central-binomial
  gloss is STRICKEN (evaluates to 2/√3 − 1); the banked formula is Σ_{s≥0}(s+1)²2^{−2s−4}.
- **C2 BANKED** (exact shift-multiplicity classification: r_m(h) ≤ 3; n₃ = (m−4)(m−5),
  n₂ = (m−4)(m²−6m+11), n₁ = (m−1)(m³−13m²+66m−112)/4; Σr = 6C(m,4), Σr² = M_m +
  2(m−4)²(m+1)) — Route II near-Sidon input of record; template mechanism independently
  re-derived here (§1d); U10(d)'s exact ∫|G|⁴ histogram matches the collision excess — an
  additional independent confirmation queued in u10.
- **C3 BANKED AS RECONSTRUCTED** (complete-grid lift spine: all dyadic q ∈ [m²R_m, H_m] on
  the exact lift, radius R/(qH), all numerators, NO prime input; key algebra
  (2R/(qH))(H+q) = 2R/q + 2R/H). Caveat CARRIED: the window's internal "(8.5)" condition
  list is unvaulted — if it surfaces it must name {R ≤ H/4; Q ≥ m²R_m; q ≤ H_m;
  sup|G̃| ≤ C(m,2); 2^{−m}Σ|f|² ≪ m}, else re-open. U6-preimage-grid reconciliation adopted
  (U8 stronger for q ≥ m²polylog; U6 alone below).
- **C4 BANKED** (phase-alignment localization: {K₂ > m³/L} ⊆ {|S| > (m³/L)^{1/4}}, measure
  ≤ 8e^{−√(m/L)/4}) with the side condition **L ≤ m/4 (T ≥ 4m²) carried into the notes**;
  constants deliberately conservative (true cos²(π/8) ≈ 0.85 vs claimed 1/4); consistent
  with U5's 4e^{−t²/2m}.

## §5. INCONSISTENCY / HYGIENE REGISTER (10 items; none fatal, all dispositioned)

1. "Montgomery–Vaughan Thm 17.1" locator — REFUTED; citation of record = Vaughan HL Method
   2nd ed. Thm 3.1 (§3). Window file must be annotated.
2. Naive Vaughan on the upper half-box — INVALID as digested; repaired by the mandatory
   B4(ii) Abel wrapper (§3). Normative.
3. Audit A assembly: global Cauchy–Schwarz insufficient (m^{17/4}√(WT)); per-arc L¹ route
   A1 is normative — the digest is too compressed to certify the window's own route.
4. Per-cylinder prime mass is not an available primitive — A2 double counting normative.
5. L_{m,W} unpinned in the window — A3 pins it (L = ⌈log²m⌉ canonical).
6. Cross-term bound: window claims m⁴Tτ_m; audit proves sharper m⁴τ_m log m — both o(m⁴);
   bank the sharper, no conflict.
7. Central-binomial census gloss — STRICKEN; (s+1)² form banked (§4).
8. C3 "(8.5)" list unvaulted — conditional-on-surfacing check registered (§4).
9. "j→ℓ→d" iterated-limit phrase order-ambiguous — pinned: d INNERMOST, then ℓ, then j
   (or j before ℓ only if w_j is ℓ-free); ε_ℓ ≤ c_ℓ²δ_ℓ/C_{W_ℓ} is the safe display.
10. Normalization dictionary (recorded to prevent future constant slips): κ-side arcs at odd
    q | W ⟷ ι-side arcs at q | 2W (h always even, c₂(h) = 1, absorbed by t = h/2); U9-R1's
    "even/dyadic denominators carry zero main coefficient" refers to dyadic q = 2^j, j ≥ 2
    (μ = 0) — NOT to q ≡ 2 (mod 4), which are required on the ι-side (S_{2W} notation).
    All three statements are mutually consistent under the dictionary.

## §6. ENDGAME STRIKE SKELETON (draft for the next mission prompt)

TARGET (single object, the sixth packaging — cleanest): **R-MINOR** — for the quantile
sequences (W_ℓ, c_ℓ): lim_ℓ limsup_m P_m(T∖M_m(W_ℓ))/(c_ℓ²m⁴) = 0, on the κ-lattice,
layered K_m, slow scale A4, assembly A1–A3, constraint A5. Decompose by the banked Walsh
expansion; apply the banked middle-box theorem + B10 lever. What remains is THREE ZONES;
the prompt should order them by structure gradient:

**STRIKE 1 (primary) — THE SPINE COMPLETION.** Object: untwisted masked-|P|² mass on dyadic
middle spines, levels r ∈ [εm, (1−ε)m], NATURAL radius X^{−1}, all odd numerators, with the
shift-family weight. Banked floor: levels r ≤ (1/2−ε)m at narrow radius (U5c); ALL levels
q ≥ m²polylog on the exact lift at radius R/(qH) (C3); preimage grids below (U6). The gap is
a clean rectangle in (level, radius) space: upper-half levels + the narrow→natural radius
upgrade. Formulation of record: the signed residue-difference dispersion
Σ_{a odd}|P(a/2^r+β)|² = (2^{r−1})Σ_u|S_u − S_{u+2^{r−1}}|² (§127 naming, u9 queue) — a
prime-vs-model PAIRED-CLASS variance mod 2^r; the 2-adic collision census (u9) says the
kernel carries critical energy at every proportional depth, so no cardinality shortcut:
genuine dispersion needed. Tools: Vaughan Type-II bilinear at 2-power moduli THROUGH the
B4(ii) wrapper discipline; hash/lift characters to suppress carry structure (U7: the Boolean
main term lives ONLY in nonzero digit characters); grid-spine L² as baseline; PR 0.789401
contraction + HBP peak for exceptional amplitude; D₁-bootstrap for the low-amplitude
weighted moment. COHERENCE NOTE: §128's adopted SS-3 (2-adic Postnikov pre-completion)
names this same object from the batch-2 road — build ONE prompt serving both specs.

**STRIKE 2 — WIDE-β LABEL-ASPECT BILINEAR.** Object: the B10(3) transfer cost — masked
minor mass against Γ_C(θ) = Σ_{labels⊇C}e(−h_{A,B}θ), |Γ_C| ≤ m^{4−|C|}, |β| > m^{O(1)}/X.
Formulation: Gallagher/L² mean values over the spine + bilinear dispersion in the LABEL
aspect, with the banked near-Sidon data (C2: r ≤ 3, Σr² = M_m + O(m³)) as the large-sieve
input. Kill criterion: transfer cost o(c_ℓ²m⁴) ⟹ Strike 1 + Strike 2 close ALL fifteen
twist sectors of R-minor, leaving only the scalar core.

**STRIKE 3 — THE ARITHMETIC CORE (formulation refinement; no closure promised).** The
genuine minor-arc scalar band m^{1/2+α} < |F| < 0.863665m (HBP ceiling, u6; affine
refinements queued) — PROVABLY requires prime-vs-model input (W16-TM/W17-RIESZ walls);
single-threshold chains barred (ρ² > 12log2/5 wall). Formulation of record: finite-hash
coordinates make the object a position-weighted DIGITAL-PRIME correlation (Mauduit–Rivat
genre — both repairs' hard cores converge there, U2/U4b; the MMR citation route is queued
in u10 and folds in when banked). Acceptable partial yields: shave the amplitude band;
close a positive-density label subfamily beyond the box; or an unconditional closure at
one fixed proportional spine depth.

**RULES for the prompt** (all standing): fail-closed §94 grading; banked-item
cross-reference only (no re-derivation consumption); A1–A5; B8 hygiene (ε_ℓ display,
d-innermost nesting, no prime-pair layer swaps); the §5.10 arc dictionary; iterated-limit
ratio discipline e_W/c_W². BANNED ROUTES (proved walls): naive constant-matching (§128);
Green–Tao restriction (fixed p > 2); odd-only arc systems (half main term); unconditioned
global variance (mod-3 witness); Bourgain prescribed-digits (L-functions inadmissible);
two-prime DMR layer swaps at η₀ ≤ 0.17; single-threshold Vaughan+sub-Gaussian chains.
Mandatory honesty line: literal-bulk fraction closed. Incremental writes; vault only.

## §7. LEDGER

BANKED BY THIS ADJUDICATION:
  [U8-1] Reduction of record: D₂(d,W) = P_m(T∖M_m(W)) + o_W(m⁴); Prop 6.7 R-minor ⟺
         Lemma R. PROVED mod [B1,B2 ∈ u5 queue; B3; B4]; repairs A1–A3 normative; A4
         adopted; A5 standing.
  [U8-2] Middle-box four-mask major-arc theorem (scope: unlayered, captured arcs, box J_ε)
         + citation of record Vaughan Thm 3.1 + mandatory B4(ii) wrapper. PROVED mod banked
         inputs. 8.3/8.4 GAP.
  [U8-3] Mechanism of record REGISTERED: "twists are minor-arc objects" (Lemma 7.4 PROVED)
         + B10 transformation lever (twist sectors → untwisted middle-spine mass).
  [U8-4] C1: 80/27 census + the 53/432 census/carry consistency lemma ((s+1)² form; gloss
         stricken). PROVED.
  [U8-5] C2: shift-multiplicity classification r ≤ 3 + exact n₁/n₂/n₃ + Σr² identity
         (Route II near-Sidon input). PROVED.
  [U8-6] C3: complete-grid lift spine, all dyadic q ≥ m²R_m, no prime input. PROVED AS
         RECONSTRUCTED ("(8.5)" surfacing check registered).
  [U8-7] C4: phase-alignment localization with side condition L ≤ m/4. PROVED.

STILL OPEN ON THIS FRONT: R-minor (⟺ Lemma R) — zones Z1d/Z1e/Z2c of §6. Erdős #9 remains
OPEN. Literal-bulk fraction closed by wave 5: **0%** (all windows and all three audits
exact and honest about this; the wave's yield is the reduction + the mechanism + the map).
No banked-item contamination found. No DH content: dial b* = 30/13 at σ = 7/10, c* = 2/15
UNMOVED.

NUMERICS OF RECORD: FABLE_U8_VERDICT_check.py (adjudicator, independent code, 8/8 PASS:
Lemma 7.4 exhaustive 39,736; 53/432 exact interlocks + gloss refutation; no-carry m = 6
exhaustive; multiplicity m = 8..13 + 30-point identities + n₃ template re-derivation;
census m = 16; S₇ ratio constancy ×5 values of m; Ramanujan→Euler W = 7/15/105; Walsh odd
support + B_C persistence) + the three audit certificates re-run PASS.

(End of verdict. Vault only.)
