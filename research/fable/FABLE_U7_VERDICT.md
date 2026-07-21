# FABLE_U7_VERDICT — WAVE-4 ADJUDICATION (U7): both audits ACCEPTED; **Theorem RT BANKS PROVED — the (M) gap CLOSES**; finite-hash repair BANKS alongside the lift (corollary correct under the recorded precise reading); **W18-GLOBALVAR REGISTERS**; **d̄(A) ≤ 0.392352 ADOPTED as the program's PROVED-partial upper-density bound of record**; dial UNMOVED

(2026-07-21, session b3ba2db7. Adjudicator: Fable 5, fail-closed, §94. Read IN FULL:
FABLE_BATCH3_TRIAGE.md (U1–U9), MATH_NOTES §120–§125, FABLE_U7_HASH_TAIL_AUDIT.md,
FABLE_U7_LIT_AUDIT.md; banked-input verification: FABLE_B2_D1_AUDIT.md (T1, Romanoff §3a),
FABLE_B2_D2_AUDIT.md (BD2-1, §3(i)(ii)), FABLE_B3_LIFT_AUDIT.md (B3-L1..L4, B3-L-REC, §4
g-mass) — all carry BANK verdicts; both U7 certificates re-run (exit 0). Personal
re-verification: fresh code `u7_adjudicator_check.py` (scratchpad; 38 named checks, ALL
PASS — independent conventions, not re-runs) + independent citation fetches (DSZ abstract
verbatim; ESP PDF Theorem 1 extracted verbatim by direct stream decompression; Bloom #9
live page read in full). Lanes u5/u6/u8/u9 NOT adjudicated here. Vault only.)

---

## RULING 1 — AVERAGED ROMANOFF TAIL: **BANK AS PROVED. The (M)/RT gap CLOSES.**

Theorem RT (lim_z limsup_m (1/H_m)Σ_{Q_m}(S₂−S_{2,z})₊(h_Q) = 0) — chain personally
re-derived end-to-end; every step sound:
1. **Majorant**: C₂ ≤ C_{2,z} (omitted factors < 1) ⟹ (S₂−S_{2,z})₊ ≤ 2C₂Σ_{q|h̄,P⁺>z}c(q);
   σ-expansion σ = Σ_{q|h̄}c(q) exact (re-verified in rationals, my code).
2. **Swap** (finite sums) to Σ c(q)·N_q/H_m; split at P⁺(q) ≶ m².
3. **Smooth part**: banked BD2-1 N_q ≤ 4m³(m/e(q)+1) (incidence argument re-derived: one
   residue class mod e(q), injectivity within a period) + H_m ≥ m⁴/8 (verified m = 12..60)
   ⟹ 32(1/e(q)+1/m). The 1/e piece → 0 by z-tail of banked Σc(q)/e(q) < ∞ = BD2 §3(ii)
   (= window Lemma 8.1; (8.6) identity c(q) = (μ²/φ)Σ_{d|q}c(d) re-verified exact; the
   q = de split lands on T1(iii) Romanoff, banked ×3). The 1/m piece: full smooth Euler
   product ≍ log m (Mertens 2nd, CITED-elementary) ⟹ (log m)/m → 0. **Load-bearing and
   confirmed**: a size-only cutoff gives ≍ m — the m²-smooth cut is what makes the "+1"
   affordable; the audit put the honest content exactly where it is.
4. **Rough part**: exact smooth/rough divisor factorization (re-verified in rationals) ⟹
   ≤ [≪ log m]·[#{p|h : p>m²} ≤ O(m/log m) terms each ≤ 1/(m²−2)] ≪ 1/m UNIFORMLY in h —
   the only uniform-in-h step, and there it genuinely holds.
Assembly limsup ≤ 64C₂·tail_z → 0. **∎** Inputs: BD2-1, BD2 §3(i)(ii)←T1(iii) (all banked
PROVED), Mertens (CITED). One-sided (positive part — the direction the upper-asymptotic
assembly consumes), BEFORE c_ℓ² division: **(QF) and Lemma R untouched**. W(M) =
rad Π(2^r−1) covered a fortiori ({p ≤ z odd} ⊆ {p|W} shrinks the residual tail; 2M_W = S_{2,z}
identification re-checked algebraically). The U6-era "termwise insufficient" objection is
correctly reconciled: it kills uniform-in-h chains (witness h* = Π_{z<p≤0.69m}p — divergence
re-confirmed numerically); 8.2 averages FIRST and never consults the h-sup. **Adopt B3-RT.**

## RULING 2 — FINITE-HASH REPAIR: **BANKS alongside the lift (B3-H1..H8 adopted).**

Personally re-verified with fresh code, own conventions: (i) **suppression = 1/Q_r EXACT**
— nonzero c ∈ [−2,2]^m has an invertible-scalar coordinate mod 3; solution set = index-3^r
coset; my exhaustive counts: 98/576 kernel vectors (m = 6/8), every one giving exactly
3^{r(m−1)} labels at (r,m) = (1,6) and (2,4); (ii) **averaged identity** E_ρJ = lift census
+ 3^{−r}·alias mass verified over ALL label vectors at (4,1) and (5,1) to 1e−14, per-alias
keep-count exactly 3^{m−1}; census sector-split (C(m,2)/(m−2)/1) independently reconfirmed
= B3-L2; (iii) alias-mass ≤ C(m,2)²Σ|f|² (nonneg-Fourier domination — sound); pigeonhole
sound; leakage at r_m = ⌈2log₃m⌉ ≪_W m³ via banked 2^{−m}Σ|g|² ≪_W m (B3-L §4,
unconditional); (iv) hybrid fourth moment: my check gives 2m²−m PER-SLICE for every t at
random ρ (stronger than the displayed t-average — binary 4-matches force {a,b} = {c,d},
hash automatic). **Corollary B3-H5 is STATED CORRECTLY under the audit's precise reading,
which I adopt as a mandatory rider**: the t = 0 slice = 1/Q_r × the FULL classical scalar
exchange integral ≪_W m⁵/m² = m³ — a WEIGHT statement (the scalar object itself remains
critical-scale, majority-alias per U5); any Boolean m⁴ main term lives only in the t ≠ 0
position-dependent ternary characters. Digest §125's phrasing is correct as written.
U7-E1 (polylog omitted in O_W(Nm³) display) — cosmetic, adopt. §1.7 slogan correction
ADOPTED as banked doctrine: the hash is NOT a truncation/quotient of the lift (literal
3-adic truncation is DEGENERATE — σ_a = 0 for a ≥ r); full-rank basis hash = the lift
exactly; generic rank-r hash = the new O(log m)-dimensional compression. B3-H7: per-slice
localization skeleton PROVED (verbatim B3-L3/L4 transfer — unimodular twists); the window's
regular-phase exponent display stays CONDITIONAL-on-transcript. **HEC ≅ masked-PP: GAP —
frontier unchanged in identity (fifth equivalent packaging).**

## RULING 3 — **W18-GLOBALVAR REGISTERS** (wall, PROVED + PROVED-numerics).

Mod-3 table re-derived by hand and machine (2^a ≡ (−1)^a mod 3; s mod 6 ∈ {0,2,4} ↔
2EO/E²/O² — exact); class means μ = 3·(admissible pairs) via fixed-modulus PNT-APs
(admissible per U3a discipline): (9/4, 3/2, 9/4)L², grand exactly 2L² (finite-L identity
6(E+O)²); between-class variance (X/6)(3/8)L⁴ = XL⁴/16 exact; law-of-total-variance floor
for ANY constant comparator. **My independent sieve at X = 2·10⁶, L = 18 (different X, L,
window from AUDIT L's 10⁷): ratios μ₁/μ₃, μ₅/μ₃ = 1.4996/1.5005 vs model 1.5000; V_b/μ̄² =
0.03125 vs 1/32 = 0.03125 — dead on.** Statement registered as drafted (AUDIT L §1.5):
kills every unconditioned global-variance (QF) variant; PROVES the chain's W-conditioning
(3 | W) is architecture, not convenience; does NOT touch the W-conditioned (QF)/Lemma
R/masked-PP; complements W13/CARRY (frequency-side) with physical-side class inhomogeneity.
Provenance: blind audits (≥ 1 of six) → verified from scratch twice.

## RULING 4 — **d̄(A) ≤ 0.392352 ADOPTED as the program's PROVED-partial upper-density
## bound of record** (grade: PROVED from CITED input; folklore caveat retained).

Bookkeeping personally re-derived: (i) parity — even members of B = {p+2^k} need p = 2 or
k = 0, o(N); (ii) shift by 2, discard k ∈ {0,1} (⊆ shifted primes, o(N)); every survivor
m = p+2^k+2¹, k ≥ 2, p odd — representable under EVERY convention of #9 (both exponents
≥ 1, distinct); my finite check: (B_odd,k≥2)+2 ⊆ directly-enumerated representables,
exact set inclusion at N = 4·10⁵; (iii) complement inside the odds:
d̄(A) ≤ 1/2 − liminf|R∩[1,N]|/N — **the limsup/liminf bookkeeping is the whole content and
it is CLEAN: an upper bound on the UPPER density of A consumes exactly a lower bound on
the LOWER density of representables, which is verbatim what ESP Theorem 1 supplies**
(liminf, all integers — re-confirmed by my own decompression of the Rostock PDF: "for the
lower density d̲ of integers representable as a sum of a prime and a power of two ...
d̲ ≥ 0.107648"; Habsieger–Roblot d̄ ≤ 0.49095 context sighted on the same page).
1/2 − 0.107648 = 0.392352 exact. **Citation pedigree of record**: Elsholtz–Schlage-Puchta,
Math. Z. 288 (2018) 713–724, Theorem 1 [CITED-CONFIRMED verbatim ×2] + the shift chain
[PROVED, re-derived ×2, convention-robust for Bloom's k,l ≥ 0]. Bloom #9 asks exactly the
upper density of A (live page re-read this session: OPEN, "cannot be resolved with a
finite computation", last edited 07 April 2026, references Cr71 + Pa11 only) — so this is
a direct partial on the DB-stated quantity; program target = 0.392352 → 0. Folklore
caveat RETAINED: stated nowhere we can find, but NOT claimed novel without a dedicated
search. NO priority collision with DSZ (they: lower bound on the exceptional set).

**Literature cards + errata (adopt into next MATH_NOTES touch):**
- **E-U7-1**: Pan 2011 (Acta Arith. 148, 55–61) Thm 1.1 has NO square root:
  |𝒩*∩[1,x]| ≫ x·exp(−C·log x·log₄x/log₃x); prime POWERS; ⊆ A; x^{1−ε}. Cross-confirmed
  via DSZ's abstract quoting Pan identically (my fetch, this session).
- **E-U7-2**: DSZ arXiv:2607.05357 (2026-07-06) verbatim (my fetch): N(x) ≫_η
  x·exp(−(4+η)·(log₃x/log₂x)·log x) — lower bound ONLY, no density claim; genuinely
  improves Pan. Digest §125's shapes for both are transcription errors inherited from the
  blind audits' quotes; no banked item consumed either shape.
- Blind-audit correspondence table (AUDIT L §3) ACCEPTED as role-correspondence (not glued
  identifications); **ledger edits R1 (explicit c_W-min-floor display) and R2 (e_W/c_W²
  ratio-budget display (RB)) ADOPTED** for the next side-hypothesis ledger revision.

---

## BANK LIST (adjudicated this wave)
- **B3-RT** — averaged Romanoff tail, Theorem RT — **PROVED from banked inputs**; the
  (M)/RT rider on the fixed-W-to-∞ passage is DISCHARGED (one-sided, before c_ℓ²).
- **B3-H1..H6, B3-H8** — PROVED (H5 with the mandatory precise-reading rider; H4 with
  U7-E1 polylog display note; H8 = corrected hash↔lift doctrine).
- **B3-H7** — localization skeleton PROVED; window regular-phase display
  CONDITIONAL-on-transcript (do not consume the exponent).
- **W18-GLOBALVAR** — wall registered (statement = AUDIT L §1.5).
- **UD-RECORD**: d̄(A) ≤ 0.392352 — PROVED-partial of record (from CITED ESP Thm 1;
  folklore caveat).
- Citation cards ×4 (Pan / DSZ / ESP / Bloom-DB, access 2026-07-21) + errata
  E-U7-1/E-U7-2 + ledger edits R1/R2.

## NOT TOUCHED / UNCHANGED
Frontier: **masked-PP ≅ HEC ≅ LIFT-HARD ≅ multitorus-L2 ≅ Walsh-E — GAP, unchanged in
identity**, now with the (M) rider discharged and the hash as the cheapest coordinate.
(QF): hypothesis, exactly as before (RT is proved before the c_ℓ² division; W18 validates
its W-conditioning). Lemma R: OPEN. Literal-bulk closed by wave 4: 0%. u5/u6/u8/u9 lanes:
not adjudicated here. **DIAL: b\* = 30/13 at σ = 7/10, c\* = 2/15 — UNMOVED.**

Certificates: audits' scripts re-run clean (29 + all-pass); adjudicator's independent
`u7_adjudicator_check.py` (38 checks, ALL PASS) at
/private/tmp/claude-501/-Users-john-arc/b3ba2db7-c59e-4af1-861e-81f8e4888f7c/scratchpad/.
Vault only.
