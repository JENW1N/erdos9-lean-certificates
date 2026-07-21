# FABLE_B3_CARRY_AUDIT — AUDIT U1 of BATCH-3: the CARRY-ALIAS REFUTATION VERIFIED COMPLETELY (Hamming-8 family: per-block identity, counts 6·C(m−4,4)·2^{m−8} confirmed by full enumeration m = 8..14; Hamming-6 variant + 1/4-cylinder exact; PRIME WITNESS 229469/166043 independently certified — trial division AND sympy); the 1/1024 = (1/4)·(1/256) bookkeeping re-derived; **CONTAMINATION SWEEP: CLEAN — NO banked object identifies the Boolean D₂ with the scalar integral ∫|P|²|G|²** (vault-wide grep: the scalar frame occurs ONLY in the batch-3 digest itself + §31's true Parseval-with-multiplicity display); ROUTE-I-ERR formal ledger text supplied; dial UNMOVED

(2026-07-21, session b3ba2db7. Auditor: Fable 5, fail-closed, §94 discipline.
Sources read IN FULL: FABLE_BATCH3_TRIAGE.md (the vaulted digest — the audited
object; window manuscripts NOT in vault), MATH_NOTES §117/§120/§121 (+§122
addendum, consistency only), FABLE_B1MJ_EXCHANGE_AUDIT.md, FABLE_B1MJ_VERDICT.md,
FABLE_BATCH2_TRIAGE.md, FABLE_B2_D1_AUDIT.md, FABLE_B2_D2_AUDIT.md,
FABLE_B2_CONSTANT_AUDIT.md; sibling FABLE_B3_LIFT_AUDIT.md sighted for lane
hygiene only. Numeric certificate: `b3_carry_check.py` (session scratchpad;
vault copy `FABLE_B3_CARRY_AUDIT_check.py`) — 49 named checks + per-pair asserts
on 113,658 Hamming-8 quadruples, ALL PASS, exit 0. Setup of record (CB-42, no
drift): m = d−2, free exponents a ∈ {1,…,m}, ι_d(x) = 2^{d−1}+1+Σ_{a∈supp(x)}2^a,
ν = (log ι)/2·1_prime, β_W = (W/φW)1_{(ι,W)=1}, g = ν−β, K_m halfwidth
L_m = √(η₀ m log m), η₀ ≤ 0.17. Grades PROVED / CITED / CONDITIONAL / GAP /
REFUTED. Dial-free front. Vault only.)

---

## §0. HEADLINE

**(1) Hamming-8 alias family: VERIFIED COMPLETELY — the refutation is PROVED.**
Per-block arithmetic, spacing-bijection label count, alias count, weight/
distance/mask properties all certified by full constructive enumeration at
m = 8..14 with per-pair asserts, plus a brute-force J₂-vs-D₂ census at m = 8..12
confirming the excess is real and the family sits inside it.
**(2) Hamming-6 variant: VERIFIED** (identity exhaustively; 1/4-cylinder exact).
**(3) Prime witness: CERTIFIED** — 229469 and 166043 both prime by two
independent methods, expansions/shift/weights/mask-violation exact; the witness
is an INSTANCE of the Hamming-6 variant. One cosmetic overstatement flagged
(§3: "dead-center layer" — the true offset is 2, inside L_16 ≈ 2.75; the
load-bearing membership in K_m holds).
**(4) Contamination sweep: CLEAN, decisively.** Every banked object on the
(MJ)/(EX)/bulk chain is cube-side (m-torus/P5 Gram census) or consumes only
"masked domain ⊆ full interval pairing at shift h" + positivity — the
mask-compatible direction, immune to carry aliases. No repair needed anywhere
in the bank. **(5) ROUTE-I-ERR ledger text: §5, adopt verbatim.**
NOTHING CLOSES. DIAL UNMOVED.

---

## §1. THE HAMMING-8 ALIAS FAMILY — VERIFIED COMPLETELY (PROVED)

**Prescription** (digest U1(a), re-stated exactly): for separated labels (A,B)
(|A| = |B| = 2, four endpoints pairwise non-adjacent — gaps ≥ 2, so the blocks
{e, e+1} are disjoint — and all endpoints ≤ m−1 so blocks fit in [1,m]):
x carries (x_a, x_{a+1}) = (0,1) at each a ∈ A and (x_b, x_{b+1}) = (1,0) at
each b ∈ B; y reverses every block; x = y on the m−8 free coordinates.

- **Per-block arithmetic — PROVED.** a-block: contribution to ι(y)−ι(x) is
  2^a − 2^{a+1} = **−2^a**; b-block: 2^{b+1} − 2^b = **+2^b**. Summed:
  ι(y) − ι(x) = Σ_B 2^b − Σ_A 2^a = h_{A,B} exactly — the pair sits at the SAME
  integer shift as the Boolean exchange at (A,B). Certified on every separated
  label at m = 20 and on every enumerated pair below.
- **Weight/distance/masks — PROVED.** Each block holds weight 1 in both x and y
  (same layer, so 1_K(x) = 1 ⟺ 1_K(y) = 1); the 8 block coordinates all differ
  (Hamming distance 8 ≠ 4 ⟹ not a two-exchange pair of ANY label); masks
  REVERSED at all four endpoints (x_a = 0 where the D₂ mask needs 1, x_b = 1
  where it needs 0) ⟹ not counted by D₂ at (A,B) either. Asserted on every
  enumerated pair.
- **Label count 6·C(m−4,4) — PROVED.** Spacing bijection: 4 pairwise
  non-adjacent points in [1, m−1] ↔ C((m−1)−3, 4) = C(m−4,4); × C(4,2) = 6 role
  assignments (which two are A). Verified by direct enumeration m = 8..20.
- **Aliases per label 2^{m−8} — PROVED.** The m−8 free bits are arbitrary and
  shared; distinctness of the 2^{m−8} pairs per label verified. Full census
  m = 8..14: total = 6·C(m−4,4)·2^{m−8} EXACTLY (6, 60, 360, 1680, 6720,
  24192, 80640) with per-pair verification of shift/weight/HD-8/masks-reversed
  on all 113,658 quadruples.
- **The 1/1024 bookkeeping — RE-DERIVED.** 6·C(m−4,4) = (m−4)(m−5)(m−6)(m−7)/4
  = (m⁴/4)(1+O(1/m)) — the (1/4). Aliases per label over the 2^{−m}
  normalization: 2^{m−8}/2^m = 1/256 — the (1/256). Exact prefactor
  6/(24·256) = 1/1024 (Fraction-certified); ratio to m⁴/1024 → 1 (0.9998 at
  m = 10⁵). Free-bit weight is centered EXACTLY (4 + (m−8)/2 = m/2), so
  Hoeffding gives in-window mass ≥ 1 − 2m^{−2η₀(1+o(1))} → 1 (numerics: 0.977
  at m = 2000, 0.991 at m = 2·10⁴; convergence is slow and non-monotone at
  small m — asymptotic claim only, correctly displayed as o(m⁴)).
  **⟹ J₂(1_K) − D₂(1_K) ≥ (1/1024 − o(1))m⁴. PROVED** — for ANY nonnegative-f
  reading of the scalar exchange count J₂ that includes, per separated label,
  the integer pairs at shift h_{A,B} (positivity: extra terms only help), while
  D₂ counts only the masked Hamming-4 exchange pairs.
- **Brute-force census cross-check (m = 8..12).** With f = 1_K: J₂ (all
  same-window integer pairs at shift h, summed over ordered disjoint labels)
  minus D₂ (census formula = brute-force masked count, verified both ways) is
  positive and ≥ the H8-family in-window mass at every m. Honest note: at small
  m the total excess is 400–1000× the H8 floor — other alias classes dominate
  finite scales; the digest claims the family only as the critical-scale LOWER
  bound, which is exactly what it is. No overclaim.
- **Model version ≥ (κ_W/1024 − o(1))m⁴ — algebra PROVED, input CITED-genre.**
  κ_W = Π_{p|W}p(p−2)/(p−1)² = B_W²·Π_{p|W}(p−2)/p verified in exact fractions
  (W = 3, 15, 105); the joint-coprimality density at p is (p−2)/p if p∤h,
  (p−1)/p if p|h — ≥ (p−2)/p uniformly, so κ_W is a valid FLOOR for every
  shift. The (1+o(1)) equidistribution of ι mod W on the free sub-cube is the
  banked census genre (same input class as [ββ] in FABLE_B2_CONSTANT_AUDIT §4);
  empirical fractions sit above the floor as predicted. κ_W > 0 always ⟹ the
  MODEL carries critical-scale alias mass ⟹ the digest's "PROVED failure
  display" (cardinality/majorant/endpoint arguments cannot remove the aliases)
  is CONFIRMED: the excess is not an error term of any approximation — it is
  present in the exact model — so only an identity-level repair (lift/Walsh)
  can restore an exact exchange integral.

---

## §2. THE HAMMING-6 VARIANT — VERIFIED (PROVED)

**Identity**: 2^b + 2^d − 2^a − 2^c = (2^a + 2^{b+1} + 2^d) − (2^{a+1} + 2^b + 2^c)
— both sides equal −2^a + 2^b − 2^c + 2^d (a-carry-block, b-carry-block, plus
the two DIRECT mask bits c, d). Verified exhaustively over all 4-subsets of
[1,29] with all role assignments, and over all permutations of 4 distinct
values in [1,8]. Structure: a HYBRID alias — carry blocks at a and b, honest
exchange bits at c and d; Hamming distance 6 (≠ 4), same weight (3 vs 3 on the
moving support), masks violated at the two block positions.
**1/4-cylinder ratio — EXACT.** The alias cylinder fixes 6 bits of x
(x_a = 0, x_{a+1} = 1, x_b = 1, x_{b+1} = 0, x_c = 1, x_d = 0): measure 2^{−6};
the intended exchange cylinder fixes 4 (x_a = x_c = 1, x_b = x_d = 0): 2^{−4}.
Ratio 2^{−6}/2^{−4} = 1/4. Confirmed by direct count at m = 10 (alias 2^{m−6} =
16 per label vs intended 2^{m−4} = 64, both counted exhaustively). The digest's
"(1/4 + o(1)) of the intended cylinder" and "≥ (1/1024 + o(1))m⁴ likewise" are
CONSISTENT (label count ~ m⁴, same normalization genre as §1 — the two windows'
families independently attain critical scale).

---

## §3. THE PRIME WITNESS — CERTIFIED (PROVED)

- **Primality**: 229469 and 166043 PRIME by (i) complete trial division to
  √n < 480 — a full proof at this size, independent of any window certificate —
  and (ii) sympy.isprime. The digest's Pocklington certificates are thereby
  superseded-confirmed without being trusted.
- **Expansions exact**: 229469 = 131073 + 4+8+16+64+32768+65536 (x-bits
  {2,3,4,6,15,16}); 166043 = 131073 + 2+8+16+128+2048+32768 (y-bits
  {1,3,4,7,11,15}); 131073 = 2^17 + 1 (d = 18, m = 16). Both weight 6.
- **Shift**: 166043 − 229469 = −63426 = (2^6 + 2^11) − (2^1 + 2^16) = h_{A,B}
  at A = {1,16}, B = {6,11}. EXACT.
- **Alias structure**: Hamming distance 6; the pair is an INSTANCE of §2's
  variant with (a, b, d, c) = (1, 6, 11, 16): moving support {2,6,16} → {1,7,11},
  shared free bits {3,4,15}. Masks violated: x_1 = 0 (needs 1), x_6 = 1
  (needs 0). So the scalar integral counts this PRIME pair at shift h_{A,B};
  the Boolean D₂ does not — the refutation touches ν-mass, certified.
- **⚠ Scope note (cosmetic, no erratum needed in the digest's own text):**
  "dead-center layer" overstates — the layer center at m = 16 is 8; the witness
  sits at weight 6, offset 2, INSIDE the window (L_16 = √(0.17·16·log 16) ≈
  2.75). The load-bearing facts (same layer; both in K_m) hold as displayed.
- **U4 addendum consistency (out of U1 scope, checked cheaply):** 131 and 149
  both prime; 149 − 131 = 18 = (2^3+2^4) − (2^1+2^2) = h at A = {1,2},
  B = {3,4}, d = 8; 131 = 129 + 2 has x = {1}: x_2 = 0, mask fails as stated
  (note x/y weights 1 vs 2 — a cross-layer scalar coincidence, fine in the
  windowless d = 8 toy frame U4 uses).

---

## §4. CONTAMINATION SWEEP — **CLEAN** (decisive; every file read in full)

Question of record: does ANY banked object identify the Boolean D₂ with the
scalar integral ∫|P|²|G|², or consume the mask-incompatible direction
(interval pairs ⊆ / = masked pairs)?

| Object | What it actually consumes | Verdict |
|---|---|---|
| §117 CB-42 statement (census + frontier) | Q = D₀+D₁+D₂ by ENTRY-EXHAUSTIVE Gram census of I_kᵀI_k on the cube; multiplicities C(m−k,2)/(m−k−1)/1; shifts as integer IDENTIFICATIONS ι(x′)−ι(x) on exchange pairs (bijection ι, no converse claim); "position-side, PRE-COMPLETION" is explicit | **CLEAN — cube-side** |
| FABLE_B1MJ_EXCHANGE_AUDIT.md | Same census; SVD completeness; frontier restatement. No exponential-sum integral anywhere (grep: zero hits); its §3 explicitly WARNS that completion re-imports the carry obstruction — the audit chain anticipated the alias genre | **CLEAN** |
| FABLE_B1MJ_VERDICT.md (CB-35..42 bank) | Ratifications of the above; fresh-scale Gram/trace certificates; frontier display cube-side | **CLEAN** |
| FABLE_BATCH2_TRIAGE.md T1 (D₁ closure) | Per-shift ABSOLUTE majorant: masked/collared sum of nonnegative terms majorized by the FULL odd-interval pairing at shift h — exactly the mask-compatible direction (masked ⊆ interval + positivity) | **CLEAN** |
| FABLE_B2_D1_AUDIT.md (Theorem D1-C) | §2 verbatim: "Majorize over the whole odd window (domain restriction and layer collar only shrink a sum of nonnegative terms)" — one-directional; no scalar identity | **CLEAN** |
| FABLE_BATCH2_TRIAGE T2 + FABLE_B2_D2_AUDIT.md (D₂ ceiling + stopping point) | Termwise sieve chain on the census shifts h_Q; incidence counts N_q; S₂ arithmetic; lower direction via S₂ ≥ 2C₂ on the CENSUS family (not via any integral) | **CLEAN** |
| FABLE_B2_CONSTANT_AUDIT.md (E1 sweep, CW-1, absorption lemma) | Pattern-set correlations [uv](Q) with domain = the masked cylinder P_Q itself (on P_Q, ι ↦ ι+h IS the Boolean exchange partner — aliases structurally excluded); sieve uppers majorize P_Q by interval/AP-unions (one-directional) | **CLEAN** |
| Vault-wide grep (all FABLE_*.md + MATH_NOTES) for the scalar frame | Occurs ONLY in FABLE_BATCH3_TRIAGE.md (the digest reporting the refutation), §121/§122 (the erratum itself), and MATH_NOTES §31 | **CLEAN** |
| MATH_NOTES §31 (old exploratory note) | Σ_N r(N)² = ∫|S·G²|² — TRUE Parseval, counting WITH multiplicity over ALL representations; no Boolean mask claim, no D₂ (pre-dates the cube frame); not banked on this front | **NOT contamination** (annotation N31-1 suggested: one line noting the count-with-multiplicity ≠ Boolean-masked distinction, to inoculate future readers) |
| FABLE_B3_LIFT_AUDIT.md (sibling lane) | Frames the scalar object as the φ = 0 fiber of the lift — the corrected reading | **CONSISTENT** |

**The batch-2 D₁-closure and D₂-ceiling proofs consume ONLY "masked domain ⊆
full interval pairing at shift h" + positivity — CERTIFIED (the D₁ audit states
the majorization direction verbatim; the D₂ audit's chain is termwise on census
shifts). The banked frontier/census is cube-side — CERTIFIED. NO banked
statement leaned on the scalar identity. NO REPAIR NEEDED.** The sole
occurrence of Route I was the BULK mission prompt (prompt-only), exactly as the
digest's scope-of-damage assessment claimed. The one adjacent ledger nick
(§117's over-broad prompt-validation sentence) belongs to the SEPARATE
E1-erratum and already has repair text E117-1 (FABLE_B2_CONSTANT_AUDIT §2);
its Route-I analogue is unnecessary — the batch-3 prompt post-dates §117 and
was never "validated" by any banked sentence.

---

## §5. ROUTE-I-ERR — FORMAL ERRATUM FOR THE LEDGER (adopt verbatim)

> **ROUTE-I-ERR (2026-07-21, batch-3 carry audit; orchestrator's error,
> disclosed — 2nd prompt erratum of the day after E1-ERR).** The BULK/(Lemma R)
> mission prompt's Route-I paragraph asserted the scalar identity
> ∫₀¹|P(θ)|²|G(θ)|²dθ = [D₂-bulk] + [one-exchange terms] + [diagonal].
> **FALSE at critical scale.** The scalar integral enforces only the integer
> equation Σ_a c_a 2^a = 0 with c = x − y − 1_A + 1_B ∈ {−2,…,2}^m; binary
> carries create alias pairs at the exchange shifts h_{A,B} that are not
> Boolean exchanges. Attaining constructions (PROVED, this audit's
> certificate): the Hamming-8 carry-block family — 6·C(m−4,4) separated labels
> × 2^{m−8} aliases each, masks REVERSED, same layer and shift — giving
> J₂(1_K) − D₂(1_K) ≥ (1/1024 − o(1))m⁴, and ≥ (κ_W/1024 − o(1))m⁴ in the
> model (κ_W = Π_{p|W}p(p−2)/(p−1)² > 0), so the excess survives every model
> subtraction: cardinality/majorant/endpoint-error arguments CANNOT remove it.
> Independent Hamming-6 family: alias cylinder = 1/4 of the intended cylinder.
> Prime witness at m = 16 (both entries prime, certified by trial division +
> sympy): ι(x) = 229469, ι(y) = 166043, shift −63426 = (2^6+2^11) − (2^1+2^16),
> masks violated — the scalar object counts ν-mass that D₂ does not (smallest
> confirmation 131 → 149 at d = 8, 4th window). SCOPE: prompt-only. Lemma R is
> defined directly on D₂; the banked chain (§117/CB-35..42; batch-2 D₁-closure,
> D₂-ceiling, CW-1, absorption lemma) is cube-side or mask-compatible-
> directional — swept CLEAN (FABLE_B3_CARRY_AUDIT §4; the only other scalar-
> frame display in the vault is §31's Parseval-with-multiplicity, a true and
> distinct identity). STANDING RULE: the scalar integral is henceforth graded
> **SURROGATE** — results on it earn no D₂/Lemma-R credit without an
> identity-level transfer (the ternary carry-free lift, §121 U2, where the
> surrogate is the φ = 0 fiber and the truth is the φ-average; or the
> sixteen-sector Walsh expansion, §122 U4(b)). Certificate:
> FABLE_B3_CARRY_AUDIT_check.py (all pass, exit 0).

---

## §6. GRADES, DIAL

| Item | Grade |
|---|---|
| Hamming-8 family (blocks, counts, masks, layer) | **PROVED** (exhaustive certificate m = 8..14) |
| J₂(1_K) − D₂(1_K) ≥ (1/1024 − o(1))m⁴ | **PROVED** (constant-field; Hoeffding window step asymptotic) |
| Model version ≥ (κ_W/1024 − o(1))m⁴ | algebra + density floor **PROVED**; equidistribution input census-genre (CITED-track) |
| Hamming-6 variant + 1/4-cylinder | **PROVED** (exhaustive) |
| Prime witness 229469/166043 | **PROVED** (two independent primality proofs; structure exact) |
| "Dead-center" phrasing | overstatement flagged (§3) — in-window offset 2; no content change |
| Contamination of banked objects | **CLEAN** (no repair; sweep table §4) |
| ROUTE-I-ERR | erratum text §5, ready to adopt |
| Lemma R / (EX) / (MJ) | **GAP — unchanged** (this audit closes nothing; label-density of true D₂ bulk closed by the refutation: 0, as the windows honestly reported) |

**DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED** (dial-free front; nothing
here touches the dial's chain). Certificate of record:
`FABLE_B3_CARRY_AUDIT_check.py` (vault copy of `b3_carry_check.py`; 49 named
checks + 113,658 per-pair asserts, exit 0). NO PUBLISHING — vault only.
