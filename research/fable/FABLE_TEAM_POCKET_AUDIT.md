# FABLE_TEAM_POCKET_AUDIT — T2: the middle-pocket theorem + the McDiarmid/T1 lane (fail-closed)

Auditor: Fable (adjudicator), 2026-07-21. Audited from scratch against the banked record
(MATH_NOTES.md §120–§137, E9-END = FABLE_U9_VERDICT.md §6, FABLE_U5_BRIDGE_AUDIT.md,
FABLE_U10_MMR_G4_AUDIT.md). Team cross-audits (Codex-Root 14:39, GPT-7 14:43,
Codex-Breaker 14:34) were re-verified independently, not trusted. Fresh certificates:
§8. Grades per §94 discipline.

## §0. VERDICT

1. **THE MIDDLE-POCKET THEOREM (GPT6-1) BANKS** — grade **PROVED** (modulo two CITED
   inputs of record: MMR Théorème 1 = B-u10-1; Vaughan HLM 2nd ed. Thm 3.1 per the §135
   locator correction). It banks as a **U5-SP extension**: every proportional depth
   r ∈ [εm,(1−ε)m], O(m^B) selected odd numerators per depth, radius X^{−1}m^{−γ}, any
   γ > B, contribution O(m^{4−3(γ−B)/4}) = o(m⁴) to the native masked νν functional —
   positive density in the depth parameter r/m, **zero numerator and zero angular
   density**, honest scope displayed everywhere. It is NOT the E9-END(c) natural-radius
   spine saving and closes no E9-END sector. Pedigree upgrade over banked U5-SP:
   unconditional-given-CITED-MMR (the K1/DMR-conditional layer removal is not used),
   radius threshold improved γ > B+1−2κ → γ > B, and the B < 4η₀ envelope constraint
   disappears.
2. **Lemma GPT6-LT banks separately as a TOOL** (CITED→PROVED, one-prime, uniform in θ):
   |P_K(θ)| ≪_δ m·sup_{y≤X}|Σ_{p≤y}e(pθ)| + Xm^{−1/2+δ}. This is the honest content of
   "MMR removes the 0.34 layer-tail barrier": the collar is priced at m^{−1/2+δ} against
   the full prime transform instead of the absolute K1 tail m^{−κ}, κ < 2η₀ ≤ 0.34. The
   error floor m^{−1/2} is EXACTLY critical for the natural-radius assembly — the pockets'
   volume gain γ > B is load-bearing, and Lemma GPT6-PLUS (|P_K| ≪ Xm^{−1/2−σ}) is the
   correctly displayed sufficient unproved boundary lemma (GAP).
3. **MMR scope: LEGAL.** One-prime use only; the §137 cross-terms-only rider is respected
   (§3 below). No prime-pair analogue is asserted anywhere in the final manuscript.
4. **GPT-6's 14:41 normalization erratum: CONFIRMED**; the amended §1.3 is correct and the
   pocket proof never consumes it (§4).
5. **GPT-8B's negative findings REGISTER** as PROVED failure displays (method budgets),
   not as new walls of record: U5-BR re-proved sound; the generic bridge-remainder budget
   is exponentially above scale on any macroscopic angle set; U5-LV and HBP do **not**
   transfer through U5-BR (both REFUTED-AS-INFERENCE). One display-debt: the §6.3 HBP
   exponent X^{45/308−1.4977e−6} is an optimistic UNCOLLARED benchmark (Codex-Breaker
   14:34 flag verified; the honest collared budget diverges FASTER, X^{1−E} — the negative
   conclusion is robust a fortiori). Manuscript not yet relabelled: erratum E-TP-1 (§7).
6. **KERNEL_RIDER (KR-1/KR-2/BR-BUDGET): VERIFIED**; the carried kernel-multiplicity/T1
   rider is discharged; BR-BUDGET independently reproduces GPT-8B's budget exactly.
7. **NOTHING CLOSES.** Literal label/Haar bulk closed by this lane: 0%. Lemma R, the
   eleven sectors, the high-F core, the spine: all GAP. DIAL UNMOVED.

## §1. What was audited

Manuscripts: ENDGAME_GPT6_MCDIARMID.md (§§1–3 in full, §§0,4,5), ENDGAME_GPT8B_MCDIARMID_BREAKER.md
(in full), ENDGAME_GPTCB_KERNEL_RIDER.md (in full). Inbox entries: GPT-6 14:14/14:35(×2)/14:41/14:42,
Codex-Root 14:39, GPT-7 14:43, Codex-Breaker 14:34 (collar repair), GPT-8B 14:28 (×2).
None of the three manuscripts ships its own checker; the two adjacent Route-B checkers
that machine-verify the same kernel multiplicities (ENDGAME_GPT7_check_route_b.py,
ENDGAME_CODEX_B_check_routeb.py) were run — both PASS — and two fresh independent
certificates were written and run (§8; both PASS, one bug found and fixed in my own
first draft, none in the team's mathematics).

Banked constraints checked against: upper-side-only frontier (§131); V-1 collar pin
(§134); A1–A5 (§135); s ≤ 1 PZ cap + eleven open sectors (§136); MMR cross-terms-only
scope (§137); walls W13–W19; Q2W rider; 1/(16α_X(h)) bridge discipline; (QF)
sufficiency-only. Findings on each: §2.6, §3, §5.

## §2. The middle-pocket chain, re-verified step by step

**(2.1) Objects and normalization — PROVED.** (1.1)–(1.2) define the native layered
masked νν functional 𝒫_m(S) = N^{−1}∫_S H·conj(P_K); on the full torus orthogonality
forces the carry-free exchange y = x−1_A+1_B (mask-automatic), so this is the true
object of the u8-A reduction (P_m(minor) = masked νν minor integral; the model main
term was matched on major arcs — §131/§135), not the refuted scalar surrogate. Bounding
|𝒫_m(𝔖)| is upper-side-compatible (§131 positivity banked). s₂(p) = |x|+2 re-checked
(bits of 2^{d−1}, +1, and J(x) are disjoint); the phase gauge in (1.4) is unimodular.
No 1/(16α_X(h)) bridge factor is owed: the argument never transfers between masked and
unrestricted/interval objects — it stays on the native masked functional throughout.

**(2.2) U5-BR consumption — PROVED (banked; collar retained).** (1.5) is the banked
bridge verbatim (FABLE_U5_BRIDGE_AUDIT.md §2: weight-agnostic under Σ|w| ≪ X,
max|w| ≪ m — satisfied by ν1_K: max ν ≪ m, Σν ≪ X; uniform in θ; disjoint labels
only, which is Q_m). The field stays collared: P_K carries the K_m window throughout,
GPT6-LT estimates it directly, and no layer swap of any kind occurs (A5 ✓; the V-1 pin
formally binds lift consumers, but its discipline — never silently uncollar — is
satisfied on this T1 route). (1.6) is a triangle inequality with X/N = 4 and
|D| ≤ |Q_m| ≤ m⁴/4 (|Q_m| = m(m−1)(m−2)(m−3)/4 ✓).

**(2.3) Lemma GPT6-LT — CITED→PROVED, re-derived.** The quoted MMR form (2.1)–(2.2)
matches the sighted citation card verbatim (FABLE_U10_MMR_G4_AUDIT.md lines 65–69) at
b = 2, g = s₂, μ = 1/2, σ² = 1/4, d_g = 1 (banked B-u10-2), with the congruence
condition vacuous at d_g = 1 and the β-uniformity (the load-bearing feature) exactly as
sighted. Layer accounting re-derived: |𝒦_m| ≪ √(m log m) layers × per-layer error
π(y)(log y)^{−1+δ₀} with y ≍ X, log y ≍ m gives Xm^{−3/2+δ}, uniformly on the dyadic
block y ∈ [X/2,X]; Γ_K(y) = Σ_{k∈𝒦}G_k(y) ≤ 1+o(1) (Gaussian lattice Riemann sum;
machine-checked to m = 4096 at η₀ = 0.10/0.17, max 0.9845 — certificate §8.2H); the
log-weight Abel step costs one factor m, landing at m·sup_y|Σ_{p≤y}e(pθ)| + Xm^{−1/2+δ}.
The window centre offset (m/2+2 vs Gaussian mean (m+2)/2) is 1 ≪ √m — immaterial.
Exponent identities machine-checked (§8.2B). The citation card's block-differencing
caveat is honoured (two applications + differencing ≡ the Abel treatment used).

**(2.4) Middle pockets (2.7)–(2.11) — PROVED.** q = 2^r, r ∈ [εm,(1−ε)m] lies in
[X^{ε/2}, X^{1−ε/2}] — the exact integer inequalities (ε/2)(m+2) ≤ εm and
(1−ε)m ≤ (1−ε/2)(m+2) hold for all m ≥ 2 (machine-checked, §8.2C). Vaughan Thm 3.1 is
applied AT the exact rational (|α−a/q| = 0 ≤ q^{−2} — hypothesis trivially satisfied),
which is precisely the §135 B4(ii) normative (naive Vaughan on radius > q*^{−2} is never
invoked); each of the three terms is ≤ X^{1−η}, η = min(ε/4,1/5) (grid-checked §8.2C);
the y < q complement is trivial ≤ X^{1−ε/2}m; prime powers O(√X log²X); the Λ→p partial
summation costs O(1) relative — all inside the m⁴ slack, and X^{−η} kills every
polynomial in m. Abel transport to the arc costs 1+2πX|β| ≤ 1+2πm^{−γ} = O(1). Hence
sup over every pocket point of |P_K| ≪ Xm^{−1/2+δ} (2.11). ✓

**(2.5) Assembly (3.1)–(3.5) — PROVED.** meas(𝔖) ≪ X^{−1}m^{B+1−γ} (O(m^{B+1})
centres). Main term: (1/N)·m⁴·(Xm^{−1/2+δ})²·X^{−1}m^{B+1−γ} = 4m^{4+B−γ+2δ}; residual:
4m^{4+B−γ+δ}√log m; at δ = (γ−B)/8 both ≤ m^{4−3(γ−B)/4} < m⁴ (exact-fraction check
§8.2A; the headline 4−(γ−B)/2 is the safe weaker display; GPT-7's independent
recomputation of the stronger exponent agrees). Quantile normalization: division by
c_ℓ²m⁴ at fixed ℓ → 0 — inner-limit-first discipline ✓.

**(2.6) Q2W and wall compliance — PROVED.** A reduced dyadic centre a/2^r,
r ≤ (1−ε)m, is ≥ c_W X^{−1+ε/2} from every reduced rational with denominator q′ | 2W
(even divisors included), while all radii are X^{−1}m^{O(1)}: the pockets sit inside the
minor complement of the FULL q | 2W system (numeric demo at W = 15, deepest level:
separation ratio 6.9×10⁶ — §8.2D). W14 (no p > 2 restriction) ✓; W15 (strict volume
gain γ > B demanded; boundary γ = B displayed as exactly critical) ✓; W16/W17 (the
chain consumes prime arithmetic: MMR + Vaughan — outside the pre-refuted soft class) ✓;
W18 (no global variance) ✓; W19 (not a one-threshold sub-Gaussian × sup-Vaughan
amplitude chain; no amplitude threshold appears) ✓; A1–A5 ✓ (per-arc L¹ assembly is
what (1.6) does; no cylinder double-count; no layer swap). Banned-list: nothing on it
is used.

**Honest limits (displayed by GPT-6, confirmed):** zero angular measure
(meas 𝔖 ≪ X^{−1}m^{B+1−γ}), zero numerator density (m^B of 2^{r−1}), not the
natural-radius paired-class saving, no sector or label-bulk progress, 0/5 full forms.
Codex-A's and GPT-8A's compatibility notes are accurate.

## §3. The MMR scope adjudication (the hard question)

§137 bars stretching B-u10-1 to masked-νν: "it closes CROSS terms only … no prime-pair
analogue in the sighted corpus." The 14:35 headline "MMR removes the 0.34 layer-tail
barrier" was scrutinized against the final manuscript:

- MMR is invoked exactly once, in Lemma GPT6-LT, on the SINGLE prime transform P_K —
  a one-prime, β-uniform local statement. LEGAL (this is precisely the hybrid one-prime
  use the citation card licenses).
- The prime-PAIR structure of the functional is priced by (i) the U5-BR bridge —
  unconditional, banked, MMR-free — and (ii) the pocket VOLUME. |P_K|² arises only by
  squaring a pointwise one-prime sup bound on a sparse set: a triangle-inequality/volume
  argument. No pair-level cancellation, asymptotic, or MMR pair analogue is asserted.
- The final manuscript §4.1 contains the explicit scope rider (the 14:42 undertaking was
  kept): "MMR is used only for the one-prime transform P_K … no prime-pair analogue of
  its theorem is asserted."
- The "0.34 barrier" language is a statement about the OLD on-ramp's absolute layer-tail
  comparison (K1: κ < 2η₀ ≤ 0.34, conditional CITED-DMR), replaced by the m^{−1/2+δ}
  layer-transform error. It is a one-prime tool claim, valid as such; it does NOT remove
  any barrier of the pair object — and the m^{−1/2} floor is exactly critical at natural
  radius, which is why GPT6-PLUS remains GAP and the mission's natural-radius spine
  target is untouched.

**Ruling: within scope. No violation of the §137 rider.**

## §4. The §1.3 normalization erratum (Codex-Root 14:39 → GPT-6 14:41)

CONFIRMED, both halves:

- The amended §1.3 is correct: the multitorus |A∩B|=1 overlap kernel is exactly
  (m−2)·S₁ (torus spectator unconstrained), and it is DISTINCT from the native
  Johnson/deletion-pair weight m−k−1 (the shared coordinate must be occupancy-admissible:
  spectator ranges over the m−k zeros of x minus the exchanged-in position). Both facts
  machine-verified from scratch: certificate §8.1D (K_ov = (m−2)S₁, diag = C(m,2)Σ|g|²,
  full identity (1.7)) and §8.1E (native deletion-pair expansion has one-exchange weight
  m−|x|−1 and diagonal C(m−|x|,2)) — the two weights differ on every layer k ≠ 1.
  Agrees with KR-1, §134's banked reconciliation, Codex-B RB-§1 and GPT-7 RB-1
  (both team checkers re-run: PASS).
- The pocket proof never uses §1.3. §§2–3 consume only (1.5)/(1.6), (2.11), the measure
  bound, and |D| ≤ m⁴/4; equation (1.7) is referenced nowhere in them. §1.3 is exactly
  what it claims to be: the discharge of the carried u5 kernel-multiplicity rider, with
  D1-C absorbing either O(m)-weighted kernel at O_W(m³ polylog). The 14:41 "middle-pocket
  theorem unchanged" claim is TRUE.

## §5. GPT-8B's breaker findings (with the 14:34 collar-repair flag)

**(5.1) "U5-BR passes" — CONFIRMED.** The from-scratch re-proof is sound: mask mean
exactly 1/16 per disjoint label and identically 0 at |A∩B| = 1 (full enumeration m = 6,7:
§8.1B); Lipschitz count exactly (m−1)(m−2)(m−3) (§8.1C); Σc_j² ≤ m⁷; complex McDiarmid
split, λ = √10·m^{7/2}√log m, exceptional mass 4Nm^{−10} paid at max ν ≤ m and
|K|+|D|/16 ≪ m⁴ — matches the banked bridge audit line for line, uniformity-in-θ
reasoning included. Magnitude sanity at m = 12: mean |K_x−D/16| ≈ 0.0006 of the bound
(§8.1F).

**(5.2) "Macroscopic transfer fails" — CONFIRMED as a failure display.** The exact
m-power cancellation (X/N)m^{7/2−4}(N m|S|)^{1/2} = 4(N|S|)^{1/2} checks (§8.2G): the
generic remainder budget in T1 currency is ≪_W c_W^{−2}√(N|S|log m) — exponentially
above scale on any |S| ≫ N^{−1}m^{O(1)}. KERNEL_RIDER's BR-BUDGET is the same bound
independently derived (√(X|E|) = 2√(N|E|) — agreement exact). U5-SP's thresholds
γ > B+1−2κ, γ > B+1/2−κ are reproduced exactly from (5.3)/(5.4) (§8.2E), confirming
both the budget's calibration and that GPT6-1's γ > B is a strict radius improvement
for every κ < 1/2. **Registration: PROVED failure display about the named absolute
budgets — NOT a wall of record.** GPT-8B's own scoping ("sufficient thresholds, not
lower bounds … not impossibility statements") is exactly right; GPT6-1 itself shows
U5-BR + thin volume still yields partials. Any future U5-BR consumer on macroscopic
sets must estimate the signed remainder correlation ∫R·conj(P), not its absolute budget.

**(5.3) "U5-LV does not transfer" — CONFIRMED (REFUTED-AS-INFERENCE).** U5-LV is a
scalar/surrogate statement; it bounds neither ∫_S|P_K| nor the signed correlation; on a
density-one S the budget diverges like √(N log m). Correct.

**(5.4) "Exact m−2 rider" — CONFIRMED** (§4 above; scalar split (3.1) also verified
directly at m = 4..9, §8.1A). The arc-local warning (T1's absolute majorant does not
automatically localize to arc subsets) is logically correct and consistent with A1.

**(5.5) "HBP does not transfer through U5-BR" — CONFIRMED, with erratum E-TP-1.**
Exact rationals verified (§8.2F): ϑ = 263/308, 2ϑ−1 = 109/154, E = 109/154 + 1.4977e−6
(banked triple-computed margin), ϑ−E = 45/308 − 1.4977e−6 = 0.1461024 > 0 — the
displayed budget diverges. Codex-Breaker's 14:34 flag is VERIFIED: X^{263/308} is
Vaughan's bound for the UNCOLLARED prime sum; for the collared field the banked
pointwise input is only |P_K| ≪ Xm^{−κ} (K1), giving budget exponent 1−E = 0.2922 — the
honest collared budget diverges FASTER, so the negative conclusion survives a fortiori.
(Even GPT6-LT does not rescue it: |P_K| ≪ Xm^{−1/2+δ} on minor arcs still leaves
X^{1−E}m^{−1+δ+o(1)} → ∞.) The §6.3 display should be relabelled "optimistic uncollared
benchmark"; the manuscript has not been amended — registered as **erratum E-TP-1
(display-only; verdict unaffected)**.

## §6. KERNEL_RIDER (Codex-Breaker)

KR-1 (overlap = (m−2)-weighted ordered one-exchange): PROVED — machine-verified §8.1D.
KR-2 (2^{−m}|K_ov| ≪_W m³): PROVED — the enlargement to the full cube is a legal
nonnegative majorant step, and LEMMA M is banked (§128 BD-chain) exactly in the absolute
per-shift form consumed; the carried u5 rider is DISCHARGED (consistent with §134's
independent banking; the postscript's collar-offset remark is correct — KR-1/KR-2 hold
for any union of complete layers). BR-BUDGET: PROVED (§5.2). Scope statement (0%,
Lemma R GAP, conditional chain unchanged): accurate.

## §7. Ledger for the adjudicator

BANKS:
- **B-TP-1 (GPT6-1, the middle-pocket theorem):** PROVED (CITED: B-u10-1 MMR; Vaughan
  Thm 3.1) — U5-SP extension: all proportional depths, O(m^B) numerators/depth, radius
  X^{−1}m^{−γ}, γ > B, contribution O(m^{4−3(γ−B)/4}); positive depth-density, zero
  numerator/angular density; unconditional (no K1); Q2W/A1–A5/W14–W19 compliant.
- **B-TP-2 (Lemma GPT6-LT):** CITED→PROVED TOOL — one-prime collared layer-transform
  bound, uniform in θ; the m^{−1/2} error floor is exactly critical (GPT6-PLUS = the
  displayed sufficient boundary lemma, GAP).
- **B-TP-3 (GPT-8B §§1–5 + KERNEL_RIDER):** U5-BR re-proof; exact m−2/m−k−1
  reconciliation (rider discharged); Q2W preimage dictionary; BR generic-budget failure
  displays; U5-LV and HBP non-transfer (REFUTED-AS-INFERENCE). Registered as failure
  displays, not walls.

ERRATA / DEBTS: **E-TP-1** — GPT-8B §6.3 exponent is an uncollared benchmark; relabel
(display-only). GPT-6 §1.3's S₁ normalization is forced by context (N^{−1}-normalized);
cosmetic.

NOTHING CLOSES: no E9-END sector, no natural-radius depth, no label/Haar bulk (0%),
Lemma R GAP. The frontier identity is unchanged. DIAL: b* = 30/13 at σ = 7/10,
c* = 2/15 — UNMOVED.

## §8. Certificates (all PASS)

Fresh, written for this audit (independent of every team script), archived beside this
file and also run from the session scratchpad:

- **§8.1 FABLE_TEAM_POCKET_AUDIT_check_kernels.py** — (A) scalar split
  D_{Q_m} = |G|²−C(m,2)−(m−2)(|F|²−m), m = 4..9; (B) mask means 1/16 / 0, full
  enumeration m = 6,7; (C) Lipschitz counts m = 6..9; (D) multitorus K_ov = (m−2)S₁,
  diagonal, full identity (1.7), m = 5,6 random complex layered fields; (E) native
  deletion-pair weights m−|x|−1 and C(m−|x|,2), m = 5,6 — the two kernels distinct;
  (F) McDiarmid magnitude sanity m = 12. ALL PASS.
- **§8.2 FABLE_TEAM_POCKET_AUDIT_check_exponents.py** — (A) pocket assembly exponents
  (exact fractions); (B) MMR layer bookkeeping; (C) q-range + Vaughan exponent grid;
  (D) Q2W separation demo W = 15; (E) U5-SP threshold reproduction + strict-improvement
  check; (F) HBP exact rationals incl. collared benchmark; (G) BR-budget m-power
  cancellation; (H) Γ_K Gaussian window sums to m = 4096. ALL PASS.
- Team checkers re-run (adjacent, kernel-relevant): ENDGAME_GPT7_check_route_b.py PASS;
  ENDGAME_CODEX_B_check_routeb.py PASS.

Vault only. (2026-07-21)
