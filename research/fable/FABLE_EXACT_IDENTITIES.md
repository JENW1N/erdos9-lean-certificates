# FABLE_EXACT_IDENTITIES — the §89 window identities, audited and banked
(2026-07-20/21, session b3ba2db7, audit task of MATH_NOTES §89 item 3. Windows saw only the
compressed B/D/H spec; this audit checks their closed-form identities against the ACTUAL
corpus: MATH_NOTES §76/§86/§87/§89, FABLE_R1_V1/V2/VERDICT, FABLE_R2_XILOC_LAW,
FABLE_R3_LEDGER, FABLE_T1TWIST_P1 §0, FABLE_CUSP_F1 §1a. Verifier: fresh exact-Fraction
script `identity_check.py` (session scratchpad), 4,041 checks, 0 failures — Taylor
coefficients to order 80 where the task asked 12, residual 2-adic valuations ≥ 159 where
64 was demanded, and the two polynomial identities proved by GRID INTERPOLATION (grids
strictly exceeding every partial degree — a proof, not sampling). Grades fail-closed:
PROVED / PROVED-numerics / CONDITIONAL / GAP / REFUTED. Everything below is stated on the
full object (formal series over Q AND 2-adic analytic on Z₂); the expected answers were
never used as inputs. Dial untouched. Vault only.)

## Headline

**All four window identities are PROVED — and all four are the F-normalized avatars of
already-banked corpus facts, with exactly one genuinely new packaging (the translation
chart E2) and one consumption-critical precision (E4: the (6.6) quadratic coefficient does
NOT wear the q_loc strata; it equals d + 8q_loc exactly, v₂ = ρ uniformly).** No dial
motion, no hole closed, no contradiction anywhere: every reconciliation against §76, §87
(R1/R2/R3.1–R3.4), R1_V1 and T1TWIST_P1 §0 lands exactly.

## 0. The germ dictionary (the reconciliation the task demanded, stated once)

All five conventions in circulation are affine/scaling images of ONE germ family:

  F_s(X) := (log(1+2^sX) − 2^sX)/2^{2s−1}    (rung family, FABLE_R1_V1 (a); F := F₂)
  H_s(X) := Σ_{k≥3} (−1)^{k+1} 2^{s(k−3)} X^k/k   (tail family, FABLE_T1TWIST_P1 I1; H := H₂)

  ℓ(X)  = log(1+4X)/4                (Postnikov log, FABLE_R3_LEDGER §0 full chart:
                                      ℓ^{[j]}(x) = (−1)^{j+1}4^{j−1}/(j(1+4x)^j))
  F(X)  = (log(1+4X) − 4X)/8 = (ℓ(X) − X)/2          (§76 banked germ = windows' germ)
  H₂(X) = Σ_{k≥3}(−1)^{k+1}4^{k−3}X^k/k = ∫₀^X u²/(1+4u) du
                                     (corpus tail germ = windows' integral definition —
                                      the two definitions are IDENTICAL, checked
                                      coefficient-wise to order 80: (−4)^{k−3}/k both)

Dictionary of the leg identities (all four displays are the SAME banked fact):

  F = −X² + 8H₂  ⟺  2F = ℓ − X  ⟺  ℓ = X − 2X² + 16H₂  ⟺  ℓ − 16H₂ = X − 2X².

The F-normalization halves the ℓ-chart and absorbs the linear leg; tail slots relate by
F^{[j]} = ℓ^{[j]}/2 = 8H₂^{[j]} (j ≥ 3), quadratic slots by F^{[2]} = ℓ^{[2]}/2 =
(−X² leg) + 8H₂^{[2]}. Closed derivative forms (all verified exactly): F′(X) = −2X/(1+4X);
H₂′(X) = X²/(1+4X) (R2 Lemma 0); ℓ′(X) = 1/(1+4X); F′ = −2X + 8H₂′ ✓.

## 1. Lemma E1 (windows' (a)) [PROVED]

  **F(X) = −X² + 8H₂(X), exactly, all orders** (formal identity over Q and 2-adic analytic
  identity on Z₂).

*Proof.* F′ = −2X/(1+4X) = −2X + 8·X²/(1+4X) = (−X² + 8H₂)′ and both sides vanish at 0. ∎

Verification: Taylor coefficients to order 80 exact (task asked 12); independent-path
2-adic evaluation at 10 integer points, residual valuation ≥ 64 (both the log-series side
and the integral-series side computed by separate code). Reconciliation: this IS the
banked leg identity ℓ − 16H₂ = x − 2x² (FABLE_R3_LEDGER §0 / FABLE_T1TWIST_P1 §0) in
F-normalization — multiply by 2 and move the legs across (§0 dictionary). SAME FACT,
different chart. Nothing new; bank the F-form for citation convenience.

Corollary E1.1 (windows' two-leg affine display) [PROVED, verified at 40 (germ, x, ξ)
tuples]: AF(X) − A′F(X−v) + ξX = 8(AH₂(X) − A′H₂(X−v)) + dX² + (ξ−2A′v)X + A′v², with
d = A′−A. (Trivial from E1; the quadratic/linear/constant legs are exactly the
d-and-shift bookkeeping the tail chart drops.)

## 2. Lemma E2 (windows' translation chart) [PROVED — new IN FORM, banked IN CONTENT]

  **F_s(c+u) = F_s(c) + u·F_s′(c) + F_s(ι_c(u)),   ι_c(u) = u/(1+2^s c),**
  for every s ≥ 1, every c, u ∈ Z₂ (1+2^s c a unit — ALL centers, even ones included);
  in particular s = 2: F(c+u) = F(c) + uF′(c) + F(u/(1+4c)).

*Proof (one line, all orders).* 1+2^s(c+u) = (1+2^s c)(1+2^s ι_c(u)); take log, subtract
the linear normalizations: the cross term 2^s(ι−u)/2^{2s−1} = −2cu/(1+2^s c) = uF_s′(c). ∎

Equivalent coefficient form: **F_s^{[j]}(c) = (F_s)_j · (1+2^s c)^{−j} for every j ≥ 2**
(the germ's Taylor coefficients at ANY center are its coefficients at 0 contracted by the
unit (1+2^s c)^{−j}), plus the affine jet at j ≤ 1. Verified: s = 2 at 12 centers × j ≤ 12
and s = 3, 4 at 5 centers × j ≤ 12, residual valuations ≥ 159.

RECONCILIATION (the task's "equivalent, complementary, or new?"):

- vs the banked rung-climbing chart F_s(1+2u_sZ) = c_s − 4Z + 4F_{s+1}(Z) (§76,
  FABLE_R1_V1 (a)): **complementary in function, equivalent in content modulo one trivial
  scaling law.** Exact factorization (machine-verified, s = 2, 3, coefficient-wise):
      rung chart = [translation chart at level s, center c = 1, increment w = 2u_sZ]
                   ∘ [scaling law F_s(2Z) = 4F_{s+1}(Z)],
  since w·F_s′(1) = 2u_sZ·(−2/u_s) = −4Z and ι₁(2u_sZ) = 2Z. The converse fails: the rung
  chart lives at c = 1 only and cannot produce recentering at arbitrary c. So the
  translation chart is the master HORIZONTAL move (same rung, any center), the scaling law
  F_s(2Z) = 4F_{s+1}(Z) is the entire VERTICAL content, and the banked rung chart is their
  composite. Both are instances of the log addition law under the two multiplicative
  factorizations 1+2^s(c+u) = (1+2^s c)(1+2^s ι) and 1+2^s(1+2u_sZ) = u_s(1+2^{s+1}Z).
- vs banked coefficient facts: the j ≥ 2 coefficient content is EXACTLY FABLE_R1_V1's
  closed form F^{(k)}(X) = (−1)^{k−1}2^{2k−3}(k−1)!(1+4X)^{−k} and T1TWIST_P1 §0's
  translated Hasse coefficients H_s^{[j]}(c) — already banked, already used piecewise.
- vs (GL1)–(GL2) (FABLE_CUSP_F1 §1a): STRICTLY FINER for this germ family. GL1/GL2 assert
  the recentered restriction is SOME member of the same pair-kernel family with zero
  additive twist; E2 identifies WHICH member in closed form: the SAME germ precomposed
  with the Möbius contraction u ↦ u/(1+2^s c). Germ-invariance under recentering (used
  throughout R1/R2/R3) becomes a one-line corollary instead of a per-coefficient check.

Grade: PROVED. Bank as the preferred citation for every future recentering step.

## 3. Lemma E3 (windows' twisted stationary numerator) [PROVED]

  **AF′(x) − A′F′(x−v) + ξ = [2P(x) + ξ(1+4x)(1+4x−4v)] / [(1+4x)(1+4x−4v)],**
  **P(x) = 4dx² + d(1−4v)x − A′v**  (d = A′−A).

*Proof/verification.* The untwisted half is literally banked: FABLE_R1_V1 (b) has
φ′(x) = 2P(x)/(UW), U = 1+4x, W = 1+4(x−v) = 1+4x−4v, with the SAME P including the
(1−4v) sign. The polynomial identity −2Ax(1+4x−4v) + 2A′(x−v)(1+4x) = 2P(x) was re-proved
here by grid interpolation (degrees (2,1,1,1) in (x,v,A,A′); grid (5,5,3,3)). The twist
extension is the tautology ξ = ξUW/UW — but the useful content is that UW ≡ 1 (mod 4), so
**the ξ-term enters the numerator at valuation exactly v₂(ξ), undisturbed** (verified on
64 (ξ,x) pairs per germ). ∎

Term valuations on the resonant stratum v₂(v) = ρ+1 (both audit germs (243,245,4), ρ = 1
— the P1 witness germ — and (1,5,8), ρ = 2): v₂(4d) = ρ+2 ✓, v₂(d(1−4v)) = ρ ✓,
v₂(A′v) = ρ+1 ✓ — exactly §76's banked (r+2, r, s) at s = ρ+1, plus the ξ-slot at v₂(ξ).

RECONCILIATION WITH THE R2 ξ_loc LAW (§87, FABLE_R2_XILOC_LAW). The F-chart and H-chart
stationary objects differ by the leg derivative only; the exact dictionary is

  **2P(x) = (2dx − 2A′v)·UW + 8·ξ_loc(x)·UW,**   ξ_loc(x) = A·H₂′(x) − A′·H₂′(x−v),

verified exactly at every one of the 292 centers per germ. Through this dictionary the
R2 valuation law was re-confirmed on the full center scan of both germs (e = v₂(x₀) up to
10, exceptional set empty since ρ ≤ 2): e = 0 ⟹ v₂(ξ_loc) = ρ exactly; e = 1 ⟹ ρ+2
exactly (the cusp fibre, both inclusions); e ≥ 2 ⟹ ≥ ρ+3. Zero discrepancies. CONSUMPTION
NOTE: the F-chart critical twist −2P/UW sits at v₂ = ρ+1 on odd centers (leg-dominated);
anyone reading cusp strata off the F-chart numerator without subtracting the leg term
(2dx − 2A′v) will misplace the cusp — same warning class as E4 below.

## 4. Lemma E4 (windows' (6.6), the exact two-leg ballwise form) [PROVED]

  With α = (1+4c)^{−1}, β = (1+4(c−v))^{−1}, C(c,v) := AF(c) − A′F(c−v):

  **AF(c+u) − A′F(c−v+u) = C(c,v) + u·(AF′(c) − A′F′(c−v)) + (A′β² − Aα²)u²
                            + 8(AH₂(αu) − A′H₂(βu)),**   all orders, every center.

*Proof.* Apply E2 to both legs; then E1 on the remainder germs: F(αu) = −α²u² + 8H₂(αu)
and likewise for β. ∎ (Machine check: coefficient-wise in u to order 12 at 10 centers ×
both germs; the j ≥ 3 slots are exactly 8·(A·H₂^{[j]}(c) − A′·H₂^{[j]}(c−v)), i.e. 8× the
R3.1 ledger rows, since F^{[j]} = 8H₂^{[j]} and H₂^{[j]}(c) = (−4)^{j−3}/(j(1+4c)^j).)

**Theorem E4.1 (the quadratic slot — the consumption-critical precision).** The u²
coefficient satisfies the EXACT identity

  **A′β² − Aα² = d + 8·q_loc(c),    q_loc(c) = A·H₂^{[2]}(c) − A′·H₂^{[2]}(c−v),**

proved by grid interpolation (clearing unit denominators leaves degrees ≤ (4,2,1,1) in
(c,v,A,A′); grid (6,5,3,3)); equivalently 2(A′β² − Aα²) = 2d + 16q_loc = a₂^{full} — this
is EXACTLY FABLE_R3_LEDGER Thm R3.4's banked leg identity, F-normalized (÷2).
Consequently:

- **v₂(A′β² − Aα²) = ρ UNIFORMLY at every center** — verified at all 158 centers × both
  germs, INCLUDING the degenerate center c = 2 of germ (243,245,4) where q_loc = 0
  exactly (unbounded tail-chart depth): there A′β² − Aα² = d, still v₂ = ρ. The leg term
  carries the uniformity; the two mechanisms never collide (≥ 3 digits apart), exactly as
  R3.4 recorded.
- **Answer to the task's question: NO — (A′β² − Aα²) does NOT directly reproduce the
  a₂ = q_loc strata (e=0: ρ; e=1: ≥ρ+2; e≥2: ρ+1).** It is a FULL-chart (leg-inclusive)
  object obeying R3.4's uniform law v₂ = ρ (after the ÷2 normalization, ρ+1 before it).
  The R3.2 strata are recovered EXACTLY — and only — after leg subtraction:
  q_loc = (A′β² − Aα² − d)/8, whose strata were re-verified on the full scan (e=0: ρ
  exact; e=1: ≥ ρ+2; e≥2: ρ+1 exact; zero failures). **Consistency with R3.1–R3.4:
  PERFECT, via the leg identity.** But any consumer feeding (A′β² − Aα²) to a mechanism
  expecting the K₃-shield strata (e ≥ 2: ρ+1) without first stripping d commits a
  ρ-vs-ρ+1 depth error — the same full-vs-tail chart distinction R3 §4 flags as
  "quadratic-DOMINATED"; (6.6) is an exact repackaging of that fact, not an escape
  from it.

Grade: PROVED (identity + both valuation laws). New IN FORM (one display carrying the
whole R3.1–R3.4 ball-wise normal form); banked IN CONTENT (R3.4 leg identity + R3.1 rows
+ R3.2 strata after leg subtraction).

## 5. Summary table and disposition

| Item | Grade | Corpus status |
|---|---|---|
| E1: F = −X² + 8H₂ (+ integral def. of H₂) | PROVED | = banked ℓ−16H₂ = x−2x², F-normalized; bank the F-form |
| E1.1: affine two-leg display | PROVED | trivial corollary; convenient |
| E2: translation chart (all s, all centers) | PROVED | NEW packaging; content = R1_V1 F^{(k)} + P1 §0; refines GL1–GL2; rung chart = E2(c=1) ∘ scaling law |
| E3: twisted stationary numerator | PROVED | P(x) identical to banked §76/R1_V1(b); twist slot enters at v₂(ξ) exactly; R2 law reproduced on both germs |
| E4: two-leg ballwise form (6.6) | PROVED | = R3.1–R3.4 in one display via A′β²−Aα² = d+8q_loc (= R3.4 ÷2) |
| E4.1 consumption warning | BANKED | (6.6)'s quadratic is leg-dominated (v₂ = ρ uniform); strata live at q_loc = (A′β²−Aα²−d)/8 only |

Nothing here closes R3ε, POL-FRAME, or the census repair; nothing moves the dial
(b* = 30/13 at σ = 7/10, c* = 2/15 UNMOVED). Verifier: `identity_check.py`, 4,041 exact
checks, 0 failures (coefficients to order 80; grid-interpolation proofs for the two
polynomial identities; two resonant germs (243,245,4) ρ=1 and (1,5,8) ρ=2; center scans
to 2-adic depth e = 10). NO PUBLISHING — vault only.
