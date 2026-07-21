# FABLE_U10_VERDICT — wave-7 (U10) adjudication: growing-base lift + ternary spine + MMR route + exact G⁴
(2026-07-21, fail-closed adjudicator, session b3ba2db7. Inputs read IN FULL: FABLE_BATCH3_TRIAGE.md
U1–U11, MATH_NOTES §120–§129 (+§130–§135 for banked cross-refs), FABLE_U10_GROWBASE_AUDIT.md,
FABLE_U10_MMR_G4_AUDIT.md. Both audit certificates re-run end-to-end: u10_bessel_check.py ALL PASS,
u10_g4_check.py 206/206 ALL PASS. Fresh adjudicator code INDEPENDENT of both:
scratchpad/u10_adjudicator_check.py — ALL PASS (19 checks). Citation re-sighted personally at the
publisher AND in the author PDF. Vault only. §94 grading.)

## RULING: BOTH AUDITS ACCEPTED. All grades ratified as stated. NOTHING CLOSES. DIAL UNMOVED.

## Personal re-verifications (adjudicator's own, mandated three + extras)

**(i) I(ρ) ≥ ρ² and α > log2/2 — RE-PROVED + reproduced numerically.**
Termwise 1/(k!)² ≤ 1/k! ⟹ I₀(s) = Σ(s²/4)^k/(k!)² ≤ e^{s²/4} ⟹ log I₀ ≤ s²/4 ⟹
I(ρ) = sup_s(ρs − log I₀(s)) ≥ sup_s(ρs − s²/4) = ρ² (at s = 2ρ). Closure factor
2^{−m}·sup|P̃|²·sup|H|²·meas ≤ 2^{−m}·4^mO_W(m)·(m⁴/4)·e^{−(I(√2α)+o(1))m} = O_W(2^m m⁵ e^{−Im})
→ 0 ⟺ I > log 2; I(√2α) ≥ 2α > log 2 ⟺ α > log2/2. PROVED, unconditional, elementary — ratified.
(Audit's m⁵ vs digest's m⁶: m⁵ is right; immaterial.) Independent golden-section solve of
I(√(2α*)) = log 2: **α* = 0.283770, ρ* = 0.753352, s* = 2.3973** — exact agreement with A5; at the
elementary endpoint α = log2/2 the true rate is I = 0.916 > log 2 (comfortable, consistent with
α* < log2/2). Single-eval rigorization re-demonstrated (α = 0.29, s = 2.5: 0.71310 > log 2). The
§94 split (PROVED above log2/2; numeric band below, pointwise-rigorizable protocol) is exactly
right. Also hand-checked A1's exact moments by composition count: m=3: r=2 → 15 = 3·1+3·4,
r=3 → 93 = 3+54+36; m=4: 28, 256 ✓; and the base-2 alias 99 = 93 + 2·3 ({0,0,2}~{1,1,1}, i.e.
1+1+4 = 2+2+2) confirming r < Q load-bearing.

**(ii) G⁴ histogram entry BY HAND at m = 5 — CONFIRMED (and the full row).**
S-values of the ten 2-subsets of {0..4}: {3,5,6,9,10,12,17,18,20,24}. Hand tally of ρ(N) over all
ordered pairs: u=4 occurs for EXACTLY three N: **21 (3+18 = 9+12), 22 (5+17 = 10+12),
26 (6+20 = 9+17)** — audit's formula 3(m−3)(m−4)/2 = 3 ✓. Full hand histogram
{u=1: 4 (N = 6,10,40,48 — pure doubles), u=2: 18, u=3: 6 (12,18,20,24,34,36 — double+one pair),
u=4: 3, u=5: 0, u=6: 5 (15,23,27,29,30)}; rows: 36 distinct N; Σu·cnt = 100 = C(5,2)²;
Σu²·cnt = 358 = (3/2)625 − 375 − 425 + 212.5 + 8 ✓. Fresh enumeration code confirms the hand
table verbatim. Ternary at m=5: 10 + 120 + 180 = 310; carry mass 358 − 310 = 48 = 4m³−28m²+48m+8 ✓.
Collision-excess identity expanded by hand AND symbolically: M_m + 2(m−4)²(m+1) =
(m⁴+2m³−45m²+58m+128)/4 — polynomial identity; m=5 shift census Σr = 30, Σr² = 42 = 30 + 2·1·6 ✓.
**U8(c)/§126 consistency is EXACT — same fact, two forms.**

**(iii) M̄_W normalization identification — RE-PROVED BY HAND at W = 7 + exact ℚ code.**
T = ord₇(2) = 3; ordered pair-sums 2^i+2^j mod 7 give class counts n = (1,1,2,1,2,2) on residues
1..6; zero-difference quadruples Σn² = 15 of 81; Σs₇ = 15·(7/6) + 66·(35/36) = 245/3 ⟹
M̄_7 = 245/243. Banked §131 value M_7 = 245/15552 and 64·(245/15552) = 245/243 (15552 = 64·243):
**M̄_W = 64·M_W EXACT** — and it is definitional under U5's normalization (regrouping
u = 2^i+2^{i'}, v = 2^j+2^{j'}; s_W depends on the class only). Averaging identity
(1/φ(W))Σ_c β_W(c+t) = M_W(t) re-derived by inclusion–exclusion (one forbidden class p | t, two
if p ∤ t) and machine-verified exact at W = 7/15/105, all t. Fresh label-average enumeration at
W = 7 reproduces the O(1/m) rate with the SAME constant (0.083–0.085) as the audit and the
independent U8-masked-major measurement. **The MMR cross-term value (m⁴/64)M̄_W ≡
(1/16)Σ_Q S_W(h_Q) ≡ M_W·m⁴ — triple-consistent with banked U5/U8. No normalization drift.**

**Citation — personally re-sighted, two provenances.** Publisher page (Cambridge Core,
S1474748017000044): Martin–Mauduit–Rivat, *Propriétés locales des chiffres des nombres premiers*,
JIMJ 18 (2019) no. 1, 189–224; abstract states the asymptotic formula for Σ_{p≤x,g(p)=k}e(βp),
β ∈ ℝ, k ∈ ℤ, g strongly b-additive with pgcd(g(1),…,g(b−1)) = 1. Author PDF (mmrp3-v7, dated
2018-03-23) Théorème 1 read verbatim by this adjudicator: error **O(π(x)/(log x)^{1−ε})**,
ε ∈ ]0,1/2[, "la constante implicite ne dépend que de ε, b et g"; déf (3)
d_g = pgcd(g(2)−2g(1),…,g(b−1)−(b−1)g(1), b−1) EXACTLY as the audit quoted; (4) g(n) ≡ g(1)n
mod d_g; Théorème A engine (log x)³x^{1−c_g‖d_gα‖²} present; Exemple 2's d table matches.
Companion *Nombres premiers avec contraintes digitales multiples*, Bull. SMF 147 (2019) no. 2,
259–287 confirmed (HAL + SMF; joint digit-count distribution/balanced primes) — CITED, not
load-bearing, as graded. d_{g_r} = 1 re-derived personally both cases (r > 0: generator a = 2^r
gives 1 outright since g_r(1) = 0; r = 0: gcd(−2, 2^T−1 odd) = 1). Y6/F-DMR ruling ACCEPTED on
both grounds; the §4(ii) Fourier synthesis is correct (d_g = 1 makes the main-term congruence sum
the full prime sum; W = O_W(1) classes each carrying the theorem's own error). Registered as TOOL,
unconsumed — appropriate.

## GRADES RATIFIED
A1–A5 PROVED (A5: PROVED for α > log2/2; α* = 0.283770 numeric-of-record with rigorization
protocol); A6 PROVED (C2: displayed constants need m ≳ 9.5·10⁴ — asymptotic claim unaffected);
A7 PROVED modulo banked inputs (D1-C §128 + normalization; both directions; no circularity —
consumes only D1-C, normalization, A4/A5/A6). MMR citation CITED-VERIFIED (sighted ×2);
application PROVED; assembly PROVED-AS-RECONSTRUCTED (window displays unsighted and NOT
load-bearing — the audit's own chain is the certificate of record; correct fail-closed practice);
normalization PROVED (exact); Y6-COMPLIANT. G⁴ package PROVED (enum m = 4..16 + bounded-template
pinning, same discipline as the accepted U8 census; m = 3 boundary real).

## BANKED (adjudicator-approved)
- **U10-A1**: exact growing-base moment identity ∫|F_Q|^{2r} = Σ(r!/Πν!)² = (r!)²[z^r]I₀(2√z)^m,
  θ-uniform, r < Q; + r!·m^r bound (reusable: any lacunary weight, any Q > max multiplicity).
- **U10-A2/A3**: pair generator 2H_Q = F_Q² − F_{Q,2} + TRUE-exponential fiberwise tails
  meas{|H_Q| > mλ} ≤ e^{−(2+o(1))λ} (λ → ∞, λ = o(m), 2r < Q).
- **U10-A4**: low closure O_W(m⁴/log²m) at |H_Q| ≤ m^{3/2}/log m (C6 iterated-limit discipline).
- **U10-A5**: Bessel-rate LD meas{|F_Q| ≥ ρm} ≤ e^{−(I(ρ)+o(1))m} + extreme closure for
  α > log2/2 (PROVED); α* = 0.283770 numeric-of-record + single-eval rigorization protocol;
  positivity/Cauchy coefficient trick.
- **U10-A6**: ternary near-peak spine meas{|H₃| ≥ (1−10⁻⁵)C(m,2)} ≤ 3(m+1)2^{−m}e^{−0.32m},
  contribution O_W(m⁶e^{−0.32m}), deterministic (C2 threshold recorded).
- **U10-A7**: dual-band localization; **Lemma HC ⟺ R-upper and Lemma IM ⟺ R-upper** (modulo
  D1-C + normalization) — seventh/eighth equivalent packagings, aligned with §131's
  upper-side-only frontier.
- **B-u10-1**: MMR Théorème 1 = hybrid digit×residue CITATION OF RECORD (fixed-W constants;
  tool, unconsumed; prime-PAIR analogue does not exist in the sighted corpus).
- **B-u10-2**: d_{g_r} = 1 lemma. **B-u10-3**: averaging identity + M̄_W = 64·M_W + label-average
  identification (exact ℚ); cross-term route B_νβ = B_βν = (m⁴/64)M̄_W + o_W(m⁴) as SECOND
  independent road to the U5-banked closure (grade travels with the audit's reconstruction).
- **B-u10-4**: exact G⁴ package (closed form m ≥ 4 + full histogram + Σr² + carry mass
  4m³−28m²+48m+8 + ternary/base-5 cross-checks) — Route II near-Sidon data of record,
  refines U8(c), fully consistent.

## INCONSISTENCY SWEEP (u5/u8/u9 cross-refs) — NONE BLOCKING; NO FLAGS RAISED TO OTHER ADJUDICATORS
1. A7's IM/HC equivalences join the R-equivalence class (R-minor §135, LIFT-HARD §134,
   multitorus-L2, Walsh-E, HEC) — consistent by construction; no circularity (checked consumption
   list). 2. Normalization triple-checked against banked M_7 = 245/15552 — exact. 3. G⁴ vs U8(c):
   algebraic identity — independent CONFIRMATION, not tension. 4. Carry mass cubic (kernel-level)
   vs U1's m⁴ (x-weighted) — different objects, reconciliation correct; base-5 (U11a) matches
   ternary at m = 5 by hand (310). 5. A5/A6 closures live on carry-free tori — no interaction
   with the U6-banked HBP ceiling 0.863665 (audit debt D2 untouched; U10(e)'s λ₀ = 0.853845
   remains misc/unbanked). 6. Digest m⁶ → audit m⁵ in A5 (A6 genuinely m⁶) — immaterial,
   recorded. 7. C2/C5/C6 caveats adopted into the bank entries verbatim.

## FRONTIER — UNCHANGED
Lemma R / masked-PP (upper side) remains **GAP**. U10 compresses the exact carry-free objects at
both amplitude ends (residual: the intermediate band m^{3/2}/log m < |H_Q| ≤ αm², ≅
m^{5/4−ε} < |H₃| < (1−10⁻⁵)C(m,2) — same GAP as R-minor), adds two equivalent packagings, one
bank-grade hybrid citation tool, and Route II data in final closed form. Literal-bulk closed by
wave 7: 0%. **NOTHING CLOSES. DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED.**

Certificates: scratchpad u10_bessel_check.py (re-run, ALL PASS), u10_g4_check.py (re-run,
206/206), u10_adjudicator_check.py (fresh, 19/19; α*-solve, m=5 hand-histogram confirmation,
M̄_7 = 245/243 = 64·M_7 exact, averaging identity W = 7/15/105, symbolic excess identity).
Citation provenances: Cambridge Core product page S1474748017000044; author PDF
www-lmpa.univ-littoral.fr/~martin/mmrp3-v7.pdf (Théorème 1 + déf (3) sighted verbatim);
HAL hal-03526404 + SMF page for the companion. Vault only.
