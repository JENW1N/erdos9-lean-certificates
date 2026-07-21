# FABLE_B2_VERDICT — BATCH-2 ADJUDICATION: all three audits **ACCEPTED** (76/76 fresh-certificate checks, exact fractions + fresh cube code byte-matching both sibling tables); **Theorem D1-C BANKED**; **BD2-1..6 BANKED**; E1-ERR + E117-1 **ADOPTED**; **CONSTANT-MATCHING VERDICT: REFUTED-AS-NAIVE, RATIFIED AND STRENGTHENED** (any fixed κ > 1 kills the route — parity's κ ≥ 2 is not even needed; κ = 1+o(1) IS the twin asymptotic); one adjudicator repair **AD-1** to the absorption-lemma display (linearization → exact positive expansion; lemma TRUE, proof now complete); **CW-1 BANKED (as repaired)**; strike spec EX-1 + SS-2 + SS-3 **ADOPTED — naive constant-matching windows BANNED**; dial UNMOVED

(2026-07-21, session b3ba2db7. Fail-closed adjudicator: Fable 5, §94 discipline.
Sources read IN FULL: FABLE_BATCH2_TRIAGE.md; MATH_NOTES §105/§108/§117/§120;
FABLE_B2_D1_AUDIT.md; FABLE_B2_D2_AUDIT.md; FABLE_B2_CONSTANT_AUDIT.md + the three
audit summaries. Independent certificates (fresh code, no reuse of sibling scripts):
`b2_verdict_check.py` (66/66 PASS) + `b2_verdict_appendix.py` (10/10 PASS), session
scratchpad. Grades PROVED / CITED / CONDITIONAL / GAP / REFUTED. Dial-free front.
Vault only.)

---

## §1. WHAT WAS INDEPENDENTLY RE-VERIFIED (adjudicator's own instruments)

**(1) The Romanoff order-sum argument (T1(iii) — the load-bearing display) — re-derived
and certified.** The chain Σ_{q odd sqfree} μ²(q)/(φ(q)e(q)) < ∞ was re-executed from
scratch: (i) the exact identity n/φ(n) = Σ_{q|n sqfree} μ²(q)/φ(q) (Fraction-exact, 5
values incl. 65535, 255255); (ii) e(q) ≤ K ⟹ q | M_K = Π_{j≤K}(2^j−1) (order-divisibility
spot checks + the logic: q | 2^{e(q)}−1 | M_K); (iii) T(K) ≤ M_K/φ(M_K) ≪ loglog M_K ≪
log K (Rosser–Schoenfeld numeric envelope verified at K = 4..20: M_K/φ(M_K) = 2.19–3.46
vs RS 4.5–9.4, ratio to ln K stable ≈ 1.2); (iv) Abel/partial summation Σ log K/K² < ∞.
Numeric: C_R partial sum 1.5257 (q ≤ 2·10⁵), stabilizing, Chen–Sun tail-shape consistent.
The downstream §3c shift identity H/φ(H) = 2(2^t−1)/φ(2^t−1) and
Σ_{a≠b}|2^b−2^a|/φ(·) = 4Σ_t(m−t)(2^t−1)/φ(2^t−1) ≪ m² certified exactly (constant
2.58·m² at m = 14). **The argument is SOUND — no gap found under maximum skepticism.**

**(2) Σ_{Q∈Q_m} S₂(h_Q) ≍ m⁴ in EXACT FRACTIONS — both directions.** Fresh enumeration
of Q_m (ordered disjoint 2-subset pairs, |Q_m| = C(m,2)C(m−2,2) verified), exact-Fraction
σ-sums at m = 8..12, float continuation to m = 20 (float-vs-exact agreement 10⁻⁸):
Σσ/m⁴ = 0.159→0.284, ΣS₂/m⁴ = 0.210→0.375, per-pair average σ ≈ 1.55 essentially
constant — **byte-matches the D2-audit table at every m** (independent confirmation of
their certificate, not a re-run of it). Lower direction: every h_Q even + nonzero
(binary-uniqueness argument re-verified), σ ≥ 1 termwise, floor 2C₂|Q_m|/m⁴ → C₂/2 ≈ 0.33;
C₂ = 0.6601619 reproduced. Upper direction: the interchange Σ_Q σ(h_Q) = Σ_q μ²(q)/φ₂(q)·N_q
verified EXACTLY at m = 8 (58 realized q-values), the φ₂-expansion σ(H) = Σ_{q|H}μ²(q)/φ₂(q)
exact on 14 values, N_q ≤ 4m³(m/e(q)+1) at every realized q (m = 8) + named q at m = 10
(one-class-mod-e(q) structure confirmed at q = 73: N = 0 there, and at q = 151). The
**φ→φ₂ display repair** in D2-audit §3 is RATIFIED — the φ₂-order sum Σμ²/(φ₂e) is finite
by the r·s route (partial 1.936, bounded), inheriting Romanoff exactly as claimed.
**≍ m⁴ both directions: CONFIRMED. The termwise chain provably stops at critical scale.**

**(3) D₁ m³-scale — fresh-code numeric confirmation.** A from-scratch implementation
(exact primes, exact cube, exact collar; no code shared with the D1 audit) reproduces the
D1-audit table to display precision at d = 16 (W = 3 and 15), 17, 18: D₁ = 8.857/3.882/
10.608/12.332; D₁/m³ = 0.0014–0.0032; absolute majorant M₁/m³ = 0.44–0.59 with mild
log-drift; per-shift ratio ≤ 0.21; |D₁| ≤ M₁ everywhere. **The m³ mechanism is real; the
banked constant is sane; Theorem D1-C's numerics independently reproduced.**

**(4) The E1-erratum objects.** Corrected eigenvalue E₂(1) = C(k−1,2)C(m−k−1,2) −
(k−1)(m−k−1) certified by direct A₂-application on J(10,4) (pointwise A₂g = 15g) and by
values 189/15 at (14,7)/(10,4); the DISPLAYED window formula evaluates to −189/30 —
**REFUTED-as-displayed, exactly as the constant audit found**. w1 out-degree
C(k,2)C(m−k,2) and the ordered-pair census identity verified for all m ≤ 30. Model
algebra C8a/C8b/C8c Fraction-exact (20 cases each); a direct [ββ] cube probe at
(m,W,h) = (12,15,18) hits the 2^{−4}S₂^{(W)} prediction to 4·10⁻⁴.

---

## §2. AUDIT VERDICTS

| Audit | Verdict | Notes |
|---|---|---|
| FABLE_B2_D1_AUDIT (T1, D₁ closure) | **ACCEPTED — BANK** | Theorem D1-C: \|D₁(d,W)\| ≤ C₀(1+B_W²)(1+4C_R)m³, rider-free, inner limsup exactly 0 per fixed ℓ. One cosmetic nit E-B2V-1 (§4). |
| FABLE_B2_D2_AUDIT (T2, D₂ bookkeeping) | **ACCEPTED — BANK BD2-1..6** | φ→φ₂ repair ratified; equal-gap ≡ translation redundancy noted; (EX) ⟺ Lemma R stands mod F-NORM/F-DMR/F-JOINT. |
| FABLE_B2_CONSTANT_AUDIT (T4+T5) | **ACCEPTED with one repair (AD-1, §3)** | E1-erratum verified incl. the w2 sub-erratum; contamination sweep confirmed clean (adjudicator re-grepped FABLE_B1MJ_*, CB-35..42, §117 — the correct m⁵ ladder appears in four load-bearing places, the false attribution in none); E117-1 and E1-ERR ledger texts ADOPTED verbatim. |

---

## §3. THE CONSTANT-MATCHING VERDICT (maximum skepticism applied)

**VERDICT OF RECORD: REFUTED-AS-NAIVE — ratified, and STRENGTHENED.**

The naive route (per-shift nonnegative-majorant sieve upper bound on [νν], minus the
census/model values of [νβ]+[βν]−[ββ], summed over Q_m, absorbed along W_ℓ) cannot prove
(EX). The accounting, re-derived independently: with S₂ = 2S₂^{(W)}S₂^{(>W)} (exact,
certified), the route's per-shift output is ≤ 2^{−4}S₂^{(W)}(κ_eff·S₂^{(>W)} − 1 + o(1)),
and family-summed against ΣS₂^{(W)} ≥ C₂|Q_m| ≍ C₂m⁴/4 the residual is
**≥ (κ_eff − 1 − o(1))·c·m⁴ for the constant κ_eff its sieve certifies**. The outer
c_ℓ^{−2} diverges on any fixed positive multiple of m⁴. My strengthening of the wall,
which makes it ROBUST to any dispute about the exact parity constant:

> **The route dies for ANY κ_eff > 1 bounded away from 1 — the parity floor κ ≥ 2 is
> sufficient but not necessary for the refutation.** Achieving κ_eff = 1 + o(1) is
> definitionally the twin-type asymptotic on the shift family — the Goldbach-hard
> content itself. So the naive route either (a) uses a real sieve (κ_eff ≥ 2 by parity;
> currently 3.3996 Wu / ≈3.3 Lichtman) and leaves a Θ(m⁴) deficit at every W, or
> (b) presupposes the asymptotic it was meant to avoid. There is no third branch.

The two-constant conflation diagnosed by the constant audit (model-tail constant → 0 vs
sieve constant fixed) is CONFIRMED as the precise failure point of T5's mechanism as
originally conceived. **W-absorption is real but fixes only the model side.**

**AD-1 (adjudicator repair — the absorption lemma's display, lemma TRUE, proof now
complete).** The constant audit's §5(ii) bounds Σ_Q[ββ]|S₂^{(>W_ℓ)}(h_Q) − 1| by a
"tail expansion" linearization. As displayed this is incomplete: on rare shifts with many
prime factors > y the linearization constant is not absolute (the exponent sum can grow
with m, and Markov + the pointwise S₂ ≪ loglog cap leak an ε(y)·log m term — for fixed y
the inner limsup would NOT close). **The repair (certified, appendix checks A–E):** split
S₂^{(>W)} = Π₁Π₂ with Π₁ = Π_{p|h,p>y}(1+1/(p−2)) ≥ 1 ≥ Π₂; then
|Π₁Π₂ − 1| ≤ (Π₁−1) + (1−Π₂), 1−Π₂ ≤ Σ_{p>y}1/(p−1)² (absolute), and — the point —
**Π₁ − 1 = Σ_{q | h_{>y}, q≠1} μ²(q)/φ₂(q) EXACTLY** (positive expansion; no
linearization, no exceptional set). Family-summing via the T2 incidence count N_q gives
Σ_Q(Π₁−1) ≤ 4m⁴·tail_y + O(m⁴/log y), where tail_y := Σ_{q≠1, p_min(q)>y} μ²(q)/(φ₂(q)e(q))
is **m-INDEPENDENT and → 0** (certified: 0.0114/0.00115/0.00013/0.0000146 at
y = 50/500/5000/50000; convergence by the r·s route: the s-side tail Σ_{p_min>y}μ²g → 0
and the r-side is the Chen–Sun tail past D = log₂y since p > y ⟹ e(p) > log₂y). The
repaired majorant numerically dominates the true family average at every probe (appendix
E). **Grade of the absorption lemma: PROVED (with AD-1's display), riderless beyond T2's
incidence bound. The strike-spec quantifier "ε_ℓ = o(c_ℓ²) achievable since y_ℓ is chosen
after c_ℓ" survives unchanged.**

**Surviving variant (the honest target).** The strike spec is ADOPTED as issued, with
AD-1 folded into SS-0:
- **SS-0 / CW-1 (bank now):** the sieve-constant wall, accounting PROVED, parity floor
  CITED (Selberg examples / Opera de Cribro genre), PLUS the strengthened kill-statement
  (any fixed κ > 1 suffices) — this makes CW-1 immune to parity-constant litigation.
  Companion: the model-tail absorption lemma AS REPAIRED (AD-1).
- **SS-1 / EX-1 (target of record):** one-sided family-averaged excess
  limsup_d m^{−4}Σ_{Q∈Q_m^sep}([νν](Q) − 2^{−5}S₂(h_Q))₊ ≤ ε_ℓ = o(c_ℓ²). Honest class:
  new-theorem, Goldbach-hard by current technology (MRT-I operates at H ≥ X^{8/33} vs
  our (log X)⁴ structured family — margin exponential; verified against the cited
  sources' stated ranges).
- **SS-2 (CITED-reachable):** the F-DMR-hybrid cross-term lemma ([νβ] = 2^{−4}S₂^{(W)}
  (1+o(1)) family-uniform) — needed by every §4-based variant; bank once.
- **SS-3 (creative, dial-free):** 2-adic Postnikov–Vinogradov pre-completion window on
  the high-top-digit sector. No wall known against it (§109(3) one-sided).
- **BAN: naive constant-matching windows are not to be reissued.** Variants (a)
  averaged-asymptotics and (c) dispersion remain GAP/Goldbach-hard as classed; (b)
  standalone spectral remains REFUTED by CB-40.

**(EX) remains GAP. Nothing closes.**

---

## §4. ERRATA LEDGER (adopted this adjudication)

- **E1-ERR** (constant audit §3): ADOPTED verbatim into the ledger; corrected E1
  paragraph is the drop-in of record for any reissued (EX) prompt.
- **E117-1** (§117 scope repair): ADOPTED verbatim — appended to §117's validation
  sentence.
- **w2 eigenvalue erratum**: displayed λ_k formula REFUTED-as-displayed; corrected
  E₂(1) = C(k−1,2)C(m−k−1,2) − (k−1)(m−k−1) is the formula of record (certified twice).
- **D2-audit T2(b) φ-for-φ₂ slip**: repair RATIFIED (content unchanged).
- **Equal-gap ≡ translation double-listing**: noted, harmless, closure single.
- **AD-1** (this adjudication): the absorption-lemma display repair (§3) — the
  constant audit's §5(ii) linearization step replaced by the exact positive expansion +
  two-factor split. Lemma true; only the displayed proof was incomplete.
- **E-B2V-1 (cosmetic, D1 audit §2):** the cross-term chain quotes ϑ(x) ≤ (4log2)x but
  concludes B_W(16log2+o(1)); as written the constants compose to 32log2·B_W — OR use
  the sharp classical ϑ(x) ≤ (2log2)x (Erdős), which yields exactly 16log2. Either way
  O_W(1); absorbed in C₀; no grade change. Display should cite ϑ ≤ (2log2)x.

---

## §5. BANK OF RECORD (this adjudication)

| Entry | Content | Grade |
|---|---|---|
| **D1-C** | \|D₁(d,W)\| ≤ C₀(1+B_W²)(1+4C_R)·m³, every fixed odd squarefree W; inner limsup/m⁴ = 0 exactly per fixed ℓ; frontier display now purely D₂ | **PROVED** (rider-free; classical inputs only) |
| **BD2-1** | incidence counts N_q ≪ m³(m/e(q)+1) + 1/2/3-free-exponent variants | **PROVED** |
| **BD2-2** | even-H odd-divisor expansion + r·s partial sums in φ AND φ₂ currencies; φ₂-order sum < ∞ | **PROVED** |
| **BD2-3** | Σ_{Q_m}S₂(h_Q) ≍ m⁴ both directions; constant ≈ 0.51 (floor 2C₂/4 ≈ 0.33); exact stopping point | **PROVED** |
| **BD2-4** | equal-gap factorization h = ±2^u(2^{\|t\|}−1)(2^r+1), pinned roles + plus-sign Romanoff Σσ(2^r+1) ≪ M | **PROVED** |
| **BD2-5** | exact binary-shift S₂(H) = 2C₂Σ_{q\|H odd sqfree}μ²(q)/φ₂(q) | **PROVED** |
| **BD2-6** | (EX) ⟺ Lemma R, exact-inner-zero mechanism | **PROVED mod F-NORM/F-DMR/F-JOINT** |
| **CW-1** | sieve-constant wall, STRENGTHENED (any fixed κ > 1 kills; κ = 1+o(1) is the asymptotic itself) | accounting **PROVED**; parity floor **CITED** |
| **ABS-1** | model-tail absorption lemma, AD-1-repaired display (exact expansion + tail_y → 0 m-independently) | **PROVED** |
| **LEMMA M** | per-shift majorant 2^{−m}Σ\|g·g∘T\| ≤ C₀(1+B_W²)(1+H/φ(H)), any lacunary shift family | **PROVED** (sieve CITED) |

Riders carried unchanged: F-NORM, F-DMR (hybrid = SS-2's object), F-JOINT, J2, η₀ < 1/4,
§112 front hygiene. Certificates: `b2_verdict_check.py` 66/66, `b2_verdict_appendix.py`
10/10 (fresh code both; scratchpad; recommend vault copies alongside the sibling
certificates). **NOTHING CLOSES on the frontier: (MJ)/(EX) remains GAP, now cleanly
reduced to Lemma R / EX-1 with D₁ gone and the naive route walled off. DIAL: b* = 30/13
at σ = 7/10, c* = 2/15 — UNMOVED.** Vault only.
