# FABLE_CENSUS_CAVEAT — the pointwise-vs-lower-tail compositional caveat, checked against the census-repair framing

(2026-07-21, session b3ba2db7; audit-fleet task on MATH_NOTES §90(E)'s COMPOSITIONAL
FINDING, ordered as INPUT to the running census-repair workflow. Inputs read at display
level this session: MATH_NOTES §77, §86–§90 (full), FABLE_CENSUS_R2.md (full),
FABLE_CENSUS_R3.md (full), FABLE_CODEX3_VERDICT.md (full, esp. item 3),
SOL2_JOINT_CENSUS_REPAIR_AUDIT.md (full). Machine verification: inline exact-rational
session checks (mod-3 table; Σ 1/d_p = 563/384; stratum fractions; forced-kill union
371/384; banked 65535/524288 and 315/64 reproduced). Grades fail-closed:
PROVED / PROVED-here (elementary, verified this session) / ROUTE (candidate
architecture, unproved) / REFUTED. Workspace read-only except this file.
NO PUBLISHING — vault only. Dial does not move on anything below.)

## 0. VERDICT UP FRONT

1. **The compositional finding is PROVED (elementary) and applies to our objects
   verbatim.** The abstract claim — pointwise positivity at every finite level plus
   exact mean 1 does NOT constrain the lower tail — is verified by construction (§1.3:
   the two-value profile f_n = 2^{-n} on half the classes, 2 − 2^{-n} on the other
   half). Our joint census 𝒥_{S}(c) IS a sequence of everywhere-positive mean-1 local
   profiles: E_c[𝒥_S] = 1 EXACTLY for every pool S (one-line CRT proof, §1.3), and
   positivity is the sealed NC2ˢᵖ content (FABLE_CENSUS_R2 §4). The windows' hypothesis
   class fits our object on the nose.

2. **Q1 — our fat-class floor is a POINTWISE-positivity statement, with a per-scope
   quantitative margin that is census-vacuous along growing pools.** Anatomy in §1:
   Step 2 of R2 §4 (no cover ⟹ no zero class) is pointwise; Step 3's uniform margin
   D_S⁻²·∏p/(p−1) is quantitative at FIXED scope but decays superexponentially in the
   pool (D_S = lcm of orders; 885 bits already at p ≤ 3000), while V_out decays only
   like a convergent prime sum — so along the growing pools that density-zero requires,
   only the pointwise half survives. The windows' gap applies EXACTLY — and it is the
   same gap already recorded in-house as the PROVED FAILURE COORDINATE
   (SOL2_JOINT_CENSUS_REPAIR_AUDIT §§3–4, eq. (3.2)–(3.4); FABLE_CODEX3_VERDICT item 3).
   NO banked grade changes: R2 §4 "What Step 4 does NOT claim" already disclaims any
   Θ(1) bound; blast radius of this caveat is zero (§1.4).

3. **Q2 — YES, criterion (4.3) is exactly the quantitative lower-tail content the
   windows say is missing. Say it explicitly: CONVERGENT CONFIRMATION that (4.3) is
   the right target, now from THREE independent framings** (SOL2's Chebyshev-consumer
   derivation; the lacunary-BDH window; the opposite-scale-Fourier window — the two
   windows had no access to the census-repair files). Precise relation (§2): the
   windows state the UNIFORM form (sup_n F_n(η) → 0 as η → 0, with F_n(η) = proportion
   of classes with 𝒥_{S_n} < η); (4.3) is the DIAGONAL form (bad-set proportion
   η_n → 0 with floor c_n off the bad set satisfying V_n/c_n² → 0). Uniform + V_n → 0
   ⟹ (4.3) (proved, §2.2); (4.3) is strictly weaker (§2.3) — which is favorable: the
   repair should target the diagonal form. One strategic corollary (§2.4): (4.3)
   tolerates zero classes of vanishing proportion, so the lower-tail census SUBSUMES
   the covering question for the consumer; covering certificates remain the
   qualitative anchor only.

4. **Q3 — the two named examples are already-banked content; but the windows' framing
   yields three NET-NEW computable items extracted here.** (a) μ₃ ∈ {3/4, 9/8} is our
   λ₃ marginal exactly (re-verified: ν₃ = 2,1,1; mean 1 exact; = CONSTANTS §2.2's
   "3: 0.7500" row) — pedagogical anchor, no new computation. (b) Fermat-rung
   disjointness forcing sum-not-product is the banked defect itself (2.2)–(2.6), now
   independently derived a FOURTH time (banked + codex recount + Lean native_decide +
   windows) — confidence, not content. (c) NEW: (i) a concrete lower-tail HISTOGRAM
   TARGET F_n(η) for the repair (§3.5); (ii) a stratum-floor decomposition giving an
   exact, elementary, pool-uniform lower bound on the forced factor — sample value:
   min over fully-S₁₅₃₆-forced classes Φ ≥ (13/384)·∏p/(p−1) ≈ 0.0877, four orders of
   magnitude sharper than R2's crude D_S⁻² floor, same order as the true Fermat-block
   minimum 0.125 (§3.3, PROVED-here); (iii) a NEGATIVE result killing the tempting
   shortcut: the NC2ˢᵖ certificate CANNOT be reweighted into a census lower-tail bound
   — Σ_{p∈S₁₅₃₆} 1/d_p = 563/384 > 1 exactly, so a uniform-cell-weight union-bound
   ledger certifies nothing; the §34 family weights are load-bearing and their margin
   (2180/184320) lives in certificate units, not census measure (§3.4, PROVED-here).

5. **Recommendation summary for the census-repair workflow (§4):** adopt (4.3) as the
   confirmed closing target; split the tail into forced (stratum decomposition +
   Fermat-divisor pricing + covering-system pricing of partial covers) and unforced
   (R1's mixture-Chernoff, which must also carry R3's −4% cross-block term — itself a
   stratum-sharing effect); build the F_n(η) histogram as validation/falsification;
   do NOT spend effort on certificate reweighting; keep fixed-pool R1 output labeled
   as a stepping stone (explicit density BOUND), never as the closure.

---

## 1. Q1: anatomy of the floor argument [answer: pointwise, with a census-vacuous margin]

### 1.1 The two layers of R2 §4

- **Step 2 (no cover ⟹ no zero class): POINTWISE.** 𝒥_S(c) = 0 would produce a
  covering system inside the certified scope; NC2ˢᵖ(div 1536) forbids it. This is the
  "floor positivity ⟺ no-pair-cover" equivalence of the §77 repair plan — a
  qualitative (zero vs nonzero) statement by construction.
- **Step 3 (uniform margin): QUANTITATIVE AT FIXED SCOPE ONLY.** The certified margin
  is one surviving cell: 𝒥_S(c) ≥ D_S⁻²·∏_{p∈S} p/(p−1). At S₁₅₃₆ this is ≈ 6.8·10⁻⁶;
  at the full banked pool (p ≤ 3000) D_S is an 885-bit integer (FABLE_CENSUS_R3 App. A),
  so the margin is ≈ 2^{-1770} — superexponentially small in the level.

### 1.2 Why the margin is vacuous for the density-zero consumer

The corrected consumer (SOL2 (4.2)) is d̄(E9) ≤ η_n + C·V_n/c_n² along growing pools
S_n. V_n = V_out(S_n) decays like the tail of a convergent prime sum (the banked A3
§4.3(v) mechanism) — polynomially at best — while the certified c_n decays like
D_{S_n}⁻². Hence V_n/c_n² → ∞ if the certificate is the only floor input: the
quantitative content of the certificate contributes NOTHING to (4.3). Functionally,
along the ladder, our floor argument is exactly the windows' "pointwise no-covering"
— and their finding says (and §1.3 verifies) that no such input can ever imply the
lower-tail census. This is the same fact as SOL2 §3's PROVED FAILURE COORDINATE
("a single fixed-period certificate cannot supply the outer diagonal"), reached by
the windows from two disjoint elementary routes.

Note also the fixed-pool version for honesty: with S = S₁₅₃₆ fixed, V_out is bounded
BELOW by any single omitted prime (SOL2 (3.4); e.g. p = 11, d = 10 gives
V_out ≥ 1/(9·100) ≈ 1.1·10⁻³), so the R1 fixed-pool recount can only ever produce an
explicit positive density BOUND, never zero. This was implicit in the banked chain;
it should be explicit in the repair workflow's task list.

### 1.3 Verification of the abstract finding + the mean-1 identity [PROVED-here]

- Counterexample shape: at level n let f_n(c) := 2^{-n} on half the classes and
  2 − 2^{-n} on the other half. Every f_n is everywhere positive with mean exactly 1,
  and f_n is exponentially small on proportion 1/2. So {pointwise positivity + mean 1,
  at every finite level} ⊬ lower-tail census. The windows' claim is correct and
  elementary. ∎
- Our census is in this hypothesis class: for any pool S and any fixed cell (u,w),
  as c runs mod ∏_{p∈S} p the events p | c − 2^u − 2^w are exactly CRT-independent
  with probability 1/p, so E_c ∏_{p∈S} (p/(p−1))·1[p ∤ c − 2^u − 2^w] = ∏ (p/(p−1))(1−1/p) = 1;
  averaging over cells, **E_c[𝒥_S] = 1 EXACTLY for every S**. ∎ (Generalizes R2 §2.2's
  verified E_c[𝒥_{S_F}] = 1 — the same exact-marginal identity that kept the original
  defect invisible to first-moment checks.)

### 1.4 Blast radius: NONE

R2's SEALED claims stand unmodified: positivity is what was claimed, and R2 §4
explicitly states "no Θ(1) lower bound on 𝒥 over ALL classes is asserted." R3's
propagation table is unaffected. §88 item 3 already carries "repair itself OPEN" with
(4.3) as the criterion. This file changes labels and targets, not grades.

## 2. Q2: criterion (4.3) ≡ the missing lower-tail census [CONVERGENT CONFIRMATION]

### 2.1 The two statements side by side

- **Windows (uniform form):** F_n(η) := (proportion of classes c with 𝒥_{S_n}(c) < η)
  must satisfy sup_n F_n(η) → 0 as η → 0. ("The proportion of residues with local
  expected count < η must vanish as η → 0 uniformly in the level.")
- **(4.3) (diagonal form; SOL2 §4, codex-sharpened):** there exist bad sets B_n of
  proportion η_n → 0 such that c_n := inf_{c∉B_n} 𝒥_{S_n}(c) satisfies V_n/c_n² → 0.

Both are lower-tail census statements about the SAME object: (4.3) says the census
mass below the moving threshold c_n is ≤ η_n → 0, with the threshold's decay rate
coupled to the out-prime variance.

### 2.2 Uniform ⟹ (4.3), given the V_n → 0 mechanism [PROVED-here]

Fix ε > 0; pick η(ε) with sup_n F_n(η) ≤ ε; set B_n := {c : 𝒥_{S_n}(c) < η}. Then
η_n ≤ ε and c_n ≥ η for all n, so η_n + C·V_n/c_n² ≤ ε + C·V_n/η² → ε as n → ∞
(V_n → 0 requires the pools to exhaust the primes and the banked A3 §4.3(v) variance
mechanism with uniform B1/B3 constants — a separate, analytic input, per SOL2 §6).
Diagonalizing over ε gives (4.3) and d̄(E9) = 0. ∎

### 2.3 Strictness: (4.3) is weaker

(4.3) permits c_n → 0 slowly (e.g. c_n ~ 1/log n against polynomially-decaying V_n),
i.e. lower-tail mass at any FIXED threshold need not vanish uniformly. So the windows'
uniform statement is a clean sufficient condition, and (4.3) is the exact, weaker
target. The repair should aim at (4.3); proving the uniform form is acceptable
overkill. Answer to the tasked question: YES — (4.3) is exactly the quantitative
lower-tail content the windows identify as missing; the only difference is
diagonal-vs-uniform quantifier order, and it points in the favorable direction.

### 2.4 Strategic corollary + the three-way convergence

(4.3)'s bad sets may absorb even zero classes, provided their proportion vanishes:
the consumer does not need pointwise positivity along the ladder at all (which is
fortunate — covering certificates exist only at the div-576/div-1536 scopes, and
mixed scopes have no certificate, per R2 §2.1). Covering input = qualitative anchor +
finite-scope constants; the load-bearing open statement is the tail census.

Convergence table: (i) SOL2 §§3–4 (Chebyshev consumer, failure coordinate + (4.3));
(ii) window E(i), lacunary Barban-Davenport-Halberstam, gap = "LOWER-TAIL census for
μ_z"; (iii) window E(ii), opposite-scale Fourier, gap = "quantitative growing-modulus
census". Three independent derivations, one target. Treat as a confidence upgrade on
the repair's problem statement — not progress on the repair itself.

## 3. Q3: the small examples, and what is actually new

### 3.1 μ₃ ∈ {3/4, 9/8} [known content — the λ₃ marginal]

Re-verified exactly this session: ν₃(N) = #{(u,w) mod 2 : 2^u+2^w ≡ N mod 3} = 2, 1, 1
for N ≡ 0, 1, 2, so λ₃ = (3/2)(1 − ν₃/4) = 3/4, 9/8, 9/8 and
E[λ₃] = (1/3)(3/4) + (2/3)(9/8) = 1 exact. Identical to our marginal machinery
(CONSTANTS §2.2's worst-prime minimum "3: 0.7500", reproduced in R3 App. A). Value:
it is the minimal mean-1 fluctuating profile — level-1 base case of the histogram of
§3.5 (support {3/4, 9/8}: no lower tail at all). No new computation.

### 3.2 Fermat rung disjointness [known content — 4th independent derivation]

"Sum-not-product" = our (2.2)–(2.6): rungs v₂(a−b) = 0,1,2,3 disjoint at {3,5,17,257},
survivor 1/16 vs product proxy 315/1024; 𝒥 = 65535/524288; ratio 315/64 (all
reproduced exactly this session). Already triply certified (§88); the windows make it
quadruply. Confidence, not content.

### 3.3 NEW: the stratum-floor decomposition of the forced factor [PROVED-here lemmas; ROUTE assembly]

Elementary lemmas, verified exactly this session (p | c, so the kill event is
p | 2^u + 2^w ⟺ u − w ≡ d_p/2 (mod d_p), which exists iff d_p is even):

- **(L1) Rung location.** The kill set of p sits entirely in stratum
  k(p) := v₂(d_p) − 1 of t = u − w (i.e. v₂(t) = k(p)); stratum k has cell density
  2^{-(k+1)} (k < v₂(D_S)); odd-order primes kill nothing (pure p/(p−1) boost, as in
  R3 §2.3).
- **(L2) Stratum fraction.** One prime kills exactly 1/odd(d_p) of its stratum.
  Full-stratum kill ⟺ d_p = 2^{k+1} ⟺ p | F_k = 2^{2^k}+1. Prime divisors of F_k
  satisfy p ≡ 1 (mod 2^{k+2}), hence p > 2^{k+2}, and ω(F_k) ≤ 2^k/(k+2).
- **(L3) Same-rung nesting.** Primes sharing a stratum with equal odd part share the
  IDENTICAL rung (e.g. d = 48 twice in S₁₅₃₆: both t ≡ 24 (mod 48)); R3's p = 11
  example (rung ⊂ p = 3's stratum-0) is L1+L3 in action, as is R3's −4% cross-block
  correlation (d ≡ 2 mod 4 primes all live in stratum 0).
- **(L4) Sample floor.** For S₁₅₃₆, strata 0,1,2,3,5 are fully killable (d = 2,4,8,16,64),
  strata 4 and 6 at most 1/3 each (d = 96, 384), strata ≥ 7 untouched: forced kill
  ≤ 371/384, so EVERY class satisfies Φ(c) ≥ (13/384)·∏_{p|c, p∈S₁₅₃₆} p/(p−1), and the
  fully-forced worst case is ≥ 13/384 ≈ 0.0339 bare, ≈ 0.0877 with the boost — four
  orders of magnitude above R2's D_S⁻²-type floor and within ×1.5 of the true
  Fermat-block minimum 0.125. Exact, pool-uniform, one afternoon to formalize.

ROUTE (unproved assembly, for R1): census < 2^{-K} at a class requires near-complete
kill of strata 0..K−1, which requires per stratum either (a) a Fermat-number prime
divisor — class-proportion cost ≤ ∏_{k<K} Σ_{p|F_k} 1/p with Σ_{p|F_k} 1/p ≤
(2^k/(k+2))·2^{-(k+2)} = 1/(4(k+2)), i.e. factorial decay 2^{-Θ(K log K)} versus census
drop only 2^{-K}; or (b) a joint cover of the stratum's odd parts by several non-Fermat
primes — a genuine odd-modulus covering-system question, priceable by covering-system
theory (minimum-modulus/distinct-moduli bounds), with its own ∏1/p class cost. If both
prices hold up, F_forced(η) ≤ η^{Θ(log log(1/η))} — uniform tail tightness for the
forced factor, superpolynomial in η. The unforced residual (R3: [0.76, 1.18] at the
111 members) is then R1's mixture-Chernoff, which must price the L3 stratum-sharing
correlation. This forced/unforced split is exactly R3's Φ(m)·R^joint(m) factorization,
so the numerical machinery already exists.

### 3.4 NEW negative result: certificate reweighting is DEAD [PROVED-here]

Tempting shortcut: re-run the §34 zMax ledger with uniform census weights on the
(u,w) grid to convert "no cover" into "quantitative survivor mass". Impossible: the
per-prime max one-target kill density is 1/d_p (rung density at target 0 for even
order; ν_p/d_p² ≤ 1/d_p generally), and Σ_{p∈S₁₅₃₆} 1/d_p = 563/384 > 1 EXACTLY
(monotone in the pool, so worse for every S ⊇ S₁₅₃₆). A uniform-weight union-bound
ledger therefore certifies nothing even at the smallest interesting pool. The §34
family weights (46,32,15,5,7,3,9,3) are load-bearing, and the certified margin
2180/184320 is in certificate units, NOT census measure. Conclusion: the covering
certificate technology cannot be mechanically upgraded to a lower-tail bound; the
truth is carried by rung OVERLAP structure (L1–L3 inclusion-exclusion), i.e. new
machinery of exactly the stratified kind R1 was tasked with. Do not spend budget on
reweighting attempts.

### 3.5 NEW deliverable spec: the lower-tail histogram target F_n(η)

Define a canonical pool ladder S_1 ⊂ S_2 ⊂ … (recommendation: all odd p ≤ P_n, no
scope restriction — enumeration/MC does not need certificates) and tabulate
F_n(η) = proportion of classes mod ∏_{p∈S_n} p with 𝒥_{S_n} < η at η = 2^{-k},
k = 1..12. Base data already banked: level-{3}: support {3/4, 9/8} (§3.1); Fermat
block: histogram head (16 survivors, 1 class), (31, 16), (32, 240) with min
65535/524288 at the unique fingerprint class (R2 §2.2); member-level joint census
[0.19, 0.30] at the 111 hunt members (R3 §2.3, MC machinery reusable verbatim).
Deliverable: an F_n(η) table + the empirical exponent in F_n(η) ≈ η^{e(η)} — a direct
numerical test of §2.1's uniform form, an early-falsification probe for (4.3), and
the validation target for §3.3's ROUTE. Cheap (exact where the class space is small;
seeded MC elsewhere), and it converts the windows' abstract warning into a measured
curve.

## 4. RECOMMENDATIONS for the census-repair workflow (concrete, ordered)

1. **Adopt (4.3) as the confirmed closing criterion** and record the three-way
   convergence (§2.4) in the repair's problem statement. Target the diagonal form;
   treat the windows' uniform form as the sufficient clean version (§2.2–2.3).
2. **Restate the floor task as a TAIL task.** Replace "fat-class floor value" with
   "lower-tail census F_n(η)": the fixed-pool R1 recount ((τ,ε,δ), c_F, Cor C
   residuals on S₁₅₃₆) is a stepping stone producing an explicit positive density
   BOUND (V_out(S₁₅₃₆) ≥ ~10⁻³ forbids more, §1.2) — label it so; closure lives only
   along growing pools via (4.3).
3. **Prove the stratum-floor lemma (L1–L4) and attempt the ROUTE of §3.3** (Fermat-
   divisor pricing for full-stratum kills; covering-system pricing for joint partial
   covers; mixture-Chernoff for the unforced residual carrying the −4%/L3 term).
   This is the only architecture on the table that PLAUSIBLY yields uniform tail
   tightness, and its pieces are elementary.
4. **Build the F_n(η) histogram (§3.5)** before investing in proofs — if sup_n F_n(η)
   visibly fails to vanish numerically, (4.3) via this census is dead and the route
   forks early. Reuse FABLE_CENSUS_R3_mc.py's seeded machinery.
5. **Do NOT attempt certificate reweighting** (§3.4, 563/384 > 1) and do not mix
   scopes (R2 §2.1: lcm-mixed scopes have no certificate). Covering certificates stay
   as the qualitative anchor and the finite-scope constants supplier.
6. **Canonicalize the census object.** The windows' μ_z (lacunary-BDH renormalized
   local model) and growing-modulus census are the same shape as 𝒥_{S_n} but not
   literally identical; the repair should fix ONE canonical object (𝒥_{S_n} of SOL2
   (0.1), with (1.1) shift-covariance) and state the windows' variants as instances,
   to prevent framing drift.
7. **Annotation hygiene** (next canon-maintenance pass, do not edit banked files now):
   add one line to the R2 §5(c) citation block and to the B1 §5.2/CONSTANTS §2
   annotation blocks: "Floor positivity is the QUALITATIVE half only (pointwise);
   the consumer's closing criterion is the quantitative lower-tail census (4.3) —
   see SOL2_JOINT_CENSUS_REPAIR_AUDIT §4, FABLE_CENSUS_CAVEAT."

## 5. Scope of this file

Nothing is closed here; no banked grade changes; the compositional finding does not
refute any banked statement (R2's own disclaimers already scope it correctly) — it
confirms the already-recorded failure coordinate from two fresh directions and
sharpens the repair's target. New PROVED-here content is confined to elementary
verifications (§1.3, §2.2, §3.1, §3.3 L1–L4, §3.4); §3.3's assembly is ROUTE only.
DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED. NO PUBLISHING — vault only.
This file is PENDING-AUDIT (canon discipline).
