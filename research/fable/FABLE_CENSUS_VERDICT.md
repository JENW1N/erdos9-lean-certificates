# FABLE_CENSUS_VERDICT — consolidation of the §77 joint-census repair (R1 + R2 + R3)

(2026-07-20, adjudicating session b3ba2db7. Inputs read IN FULL this session:
FABLE_CENSUS_R1.md, FABLE_CENSUS_R2.md (incl. the second- and third-generation
verification logs), FABLE_CENSUS_R3.md (incl. Appendix C), FABLE_S21_VERDICT.md,
FABLE_CENSUS_CAVEAT.md. Consolidation rule of record, fail-closed: verdict = REPAIRED
only if (a) the recount is exact and independently cross-checked, (b) floor positivity
holds with a stated margin, and (c) the blast radius is confirmed confined to the
consumer mean-floor layer. Independent machine verification this session:
scratchpad/verdict_check.py — exact rationals, all asserts pass (log in §3).
Workspace READ-ONLY except FABLE_CENSUS_* deliverables; no banked file edited.
NO PUBLISHING — vault only.)

## §0. VERDICT UP FRONT

**Aggregate verdict: REPAIRED.** All three consolidation conditions are met:

1. **Recount exact and cross-checked (condition a): YES.** The corrected constant is
   the exact rational 65535/524288 = 0.1249980926…; banked/true = 315/64 = 4.921875
   exact. The Fermat-block enumeration now exists in FOUR independent implementations
   (R1 r1_stage2 · R2 r2_fermat/r2v/fable_r2w across three sessions · R3
   FABLE_CENSUS_R3_exact + Appendix C replay · this session's verdict_check.py), all
   byte-agreeing: min 𝒥 = 65535/524288, UNIQUE argmin = the fingerprint class
   65535 | c, survivor histogram head (16,1), (31,16), (32,240), E_c[𝒥] = 1 exact.
   The rung inventory of S = {odd p ≤ 3000} is {3, 5, 17, 257, 641} (rungs 0,1,2,3,5;
   641 | F₅ found by R1 beyond the audit; rung 4 = out-prime 65537, vacant in S) —
   re-confirmed by a fresh full order scan this session. The 42,007,935-class exact
   joint enumeration (R1 §3.2), the pair-alignment closed form (15/32 vs 45/64 at
   {3,5}, ratio 3/2 on class mass 1/15 — re-verified exactly), and the Cor C residual
   shift (×315/64: [0.8344, 1.1716] → [4.1067, 5.7665]) all reproduce.

2. **Floor positivity with stated margin (condition b): YES, at two independent
   grades.**
   - *Coupling-free, certificate-free* (R1 §4.3): E[𝔰^joint] = 2 exact + certified
     sup ≤ 8.93294 ⟹ P(𝔰^joint ≥ 1) ≥ 0.1261; with the unchanged V_out ≤ 6.25·10⁻⁴,
     **≥ 11.0% of odd N ∈ 𝒲 carry M(N) ≥ 0.8·Ā²** — fat mass = 8.0 × the Chebyshev
     leak. Re-derived independently this session (§3).
   - *Uniform-in-class, via the covering side* (R2 §4): corrected census +
     NC2ˢᵖ(div 1536) (re-derived from scratch three times; margins 2180 / 7940 known
     pool / 14472 at S₁₅₃₆) ⟹ 𝒥_S(c) ≥ D_S⁻²·∏_{p∈S} p/(p−1) > 0 for EVERY odd c;
     at S₁₅₃₆ (D_S = 384) the bound is 1.76·10⁻⁵ (R2's printed "6.8·10⁻⁶" is the
     bare D_S⁻², a valid understatement — display note §2.3). The rung-pool
     no-pair-cover is additionally PROVED by enumeration alone (min 192/4096 cells,
     R1 §3.2). The Summit-2 veterans'-object ≡ NC2ᵖ definitional re-check is
     EXECUTED (R1 §7.2 and R2 §3.1, independently, same verdict: equivalent under
     the diagonal-inclusive reading, which is what FUNNEL literally writes, what F4
     consumes, and what the census consumer needs). No covering-side pendency
     survives.

3. **Blast radius confined (condition c): YES.** R3 §3's grep-closure table (every
   hit read at source) + R3 Appendix C's independent second grep (6 further files,
   all cleared) + R1/R2 concurrence: **no affected display outside the consumer
   mean-floor layer.** The variance chain's independence was VERIFIED, not assumed
   (B3 cites B1 §5.2 descriptively only; the W13/P2-1 layer consumes fixed-integer
   twin series = exact CRT). Theorem A, Theorem B, the Ω(Ā⁴x) centering, D1's
   26.95%, S2-1's v₂ mechanism: all untouched. NO ESCALATION.

**Repaired constants of record** (replace CONSTANTS §2.4 / E9-CONC I6):
τ = 0.8, ε = 0.2, **c_F = 0.64, δ_total ≤ 0.0273** (v₂-stratified mixture-Chernoff,
NUMERICAL-hybrid grade), plus the PROVED-route certified mass form (11.0% at 0.8Ā²).
The banked (τ = 1, c_F = 0.8, δ_total ≤ 0.0157) is REFUTED as priced: its thin-mass
input was computed for the wrong (product) observable; true thin mass at τ = 1 is
≈ 5–7·10⁻², certified ≥ 1.526·10⁻⁵. Cor C: members' true conditional-mean census
[0.2088, 0.2933] ≈ ×64/315 of banked; "residual ≈ 1" SURVIVES only in joint
semantics (R^joint median 0.95); members' stratum mass sharpens to ≤ 1.5·10⁻⁵;
dream-wall margin ×10.

**Scope of "REPAIRED" (stated fail-closed, per FABLE_CENSUS_CAVEAT):** the repair
covers the fixed-pool consumer of record — the object gating both §70 and RED-ε as
written. The fixed-pool consumer yields an explicit positive DENSITY BOUND
(d̄(E9 | odd) ≤ (4/c_F²)·C_var + δ_total), not density zero: the final arrow
d̄(E9) = 0 additionally requires the growing-pool lower-tail census, criterion (4.3)
of SOL2_JOINT_CENSUS_REPAIR_AUDIT §4 — OPEN, confirmed as the right target from
three independent framings, with the stratum-floor ROUTE (CAVEAT §3.3) as the only
candidate architecture. This does not weaken the repair (the banked layer never
supplied more; the defect was in what it DID claim); it bounds what a refold may
install (§5.7).

---

## §1. Consolidation table: the §77 repair spec vs. what landed

| Spec item (audit hand-off) | Owner | Status | Where |
|---|---|---|---|
| (i) replace ∏λ_p by 𝔖₂^joint in B1 §5.2 / CONSTANTS §2 / E9-CONC | R1+R3 | DONE — final blocks §4 below | R1 §8, R3 §4 |
| (ii) v₂-stratified recount | R1 | DONE, exact: 42M-class enumeration + closed forms; mixture-Chernoff calibrated vs cf_census3 | R1 §§2–3 |
| (iii) re-derive (τ, ε, δ) + fat-class floor | R1 | DONE: τ=0.8, ε=0.2, c_F=0.64, δ≤0.0273; certified mass-form floor 11.0% | R1 §4 |
| (iv) re-run Cor C residuals | R3 (+R1 concur) | DONE, exact + MC: (iv) fails as written; joint residual ≈ 1 survives; every number replaced | R3 §2, R1 §5 |
| (v-a) fix S in div-1536 sealed scope | R2 | DONE: S₁₅₃₆ (12 primes, D_S = 384), margins 7940/14472, no dark-ledger dependence | R2 §2 |
| (v-b) cite NC2ˢᵖ certificate | R2 | DONE — re-DERIVED from scratch ×3 (two independent routes), not merely cited | R2 §§1, 6 |
| (v-c) Summit-2 veterans ≡ NC2ᵖ re-check | R1+R2 | EXECUTED twice, independently; PASSES (diagonal-inclusive); Summit 2 itself CLOSED (canon stale favorably) | R1 §7.2, R2 §3 |

Cross-checks BETWEEN deliverables (all agree): 65535/524288 and 315/64 (R1 §2.3 ≡
R2 §2.2 ≡ R3 §1 ≡ adjudicator §8 ≡ this session); Fermat histogram head (R1 §3.2 ≡
R2 §2.2/§6); members' joint census (R1 §5 exact-ρ_R route [0.2088, 0.2933] vs R3 MC
route [0.1895, 0.2961] ± 2.6% — consistent); V_out ≤ 6.25·10⁻⁴ unchanged (R1 §4.1 ≡
R3 §3 row CONSTANTS §2.3); "push S∖S₁₅₃₆ into V_out" fallback dead (R1 §7.3 —
quantified, V_out → 2.67·10⁻²).

## §2. Reconciliation of residual inter-file tensions (none blocking)

1. **NC2ˢᵖ vs NC2ᵖ (R1 §7.3 vs R2 §3.1) — RECONCILED, no conflict.** Both files
   agree on the mathematics: the strict pure-pair statement (ξ ≠ χ, excluding
   family-1 values) is OPEN at div 1536 and consumed by NOTHING; the census
   consumer's demand includes the (u,w) diagonal cells, so a census-zero class
   would cover the FULL weighted demand (singles family included) — exactly what
   NC2ˢᵖ(div 1536) forbids (R2 §4 Step 2). R1's precision correction targets the
   audit's loose wording; R2's disambiguation fixes FUNNEL's taxonomy. The final
   annotation block (§4.F) carries both.
2. **R3's annotation caveat "pending the Summit-2 re-check" — SUPERSEDED.** R2 §3
   (plus R1 §7.2) executed the re-check; the final blocks in §4 below carry the
   discharged wording. R3 Appendix C item 4 already records this supersession.
3. **R2 §4 Step 3 display note (found this session):** the printed value
   "384⁻²·∏ = 6.8·10⁻⁶" equals the bare 384⁻²; the displayed formula's value is
   1.756·10⁻⁵. The inequality chain 𝒥 ≥ D_S⁻²·∏ > D_S⁻² is correct as written and
   the printed number is a true (weaker) floor — fail-closed direction, no grade
   change. Recorded here so the sharper constant is citable.
4. **R1's "fat-class floor" vs CAVEAT's "pointwise-only" finding — RECONCILED by
   scope.** R1 §4.3's mass-form floor (11.0% at 0.8Ā²) is a genuine quantitative
   statement at the FIXED pool S — it is not the certificate margin and is not
   census-vacuous. What is vacuous along GROWING pools is the certificate's
   D_S⁻²-type uniform margin (CAVEAT §1.2). Fixed-pool constants = explicit density
   bound; growing-pool closure = (4.3), OPEN. Both files say this; §0's scope
   paragraph is the consolidated statement.
5. **R1 headline vs R3 flag:** R3 §2.4's −4% cross-block correlation flag was
   priced by R1's v₂-stratified machinery (automatic in stratification; R1 §6.5's
   pair-coupling scan bounds residual couplings at ±11% on slivers and grades the
   sharp tails NUMERICAL-hybrid accordingly). Flag DISCHARGED at hybrid grade;
   a certified sub-percent tail at τ ≥ 0.5 would need the G-coupling cluster
   expansion (R1 §9, optional, no current consumer).

## §3. This session's independent verification log (verdict_check.py, exact)

- Rung inventory: fresh order scan of all 429 primes — pure 2-power orders exactly
  {3, 5, 17, 257, 641}; ord₆₄₁(2) = 64; 641 | 2³²+1. ✓
- Fermat block re-enumerated from scratch (65535 × 256, exact Fractions — 4th
  independent implementation): min 𝒥 = 65535/524288, unique argmin = fingerprint
  class, E_c[𝒥] = 1 exact, histogram head (16,1),(31,16),(32,240); banked
  20643525/33554432; ratio 315/64. ✓
- Pair closed form {3,5}: joint 15/32, banked 45/64, ratio 3/2, mass 1/15. ✓
- S₁₅₃₆ = the 12 listed primes (fresh scan); D_S = 384; Σ 1/d_p = 563/384 > 1
  (CAVEAT §3.4's no-reweighting result re-confirmed); floors 6.78·10⁻⁶ (bare) /
  1.756·10⁻⁵ (boosted). ✓
- Ledger arithmetic: 176380 + 5760 = 182140 < 184320 = 120·1536; margins
  2180/7940/14472. ✓
- Mean-sup floor: ∏_G p/(p−1) = 3.56766, sup ≤ 8.93294, P(𝔰 ≥ 1) ≥ 0.1261,
  0.1261 − 0.0157 = 0.1104 ⟹ 11.0%; ratio to leak 8.0. ✓
- CAVEAT L4 stratum floor: unkillable stratum mass = 13/384 exact. ✓
- Cor C shift: r_old × 315/64 endpoints 4.1067 / 5.7665. ✓

ALL ASSERTS PASS. Zero discrepancies beyond §2.3's display note.

## §4. FINAL annotation blocks (of record — supersede R1 §8 and R3 §4)

(Verbatim-insertable at the next canon-maintenance pass; workspace read-only for
repair agents. Each block is final: Summit-2 caveat discharged, R1 constants
installed, CAVEAT hygiene line included.)

### 4.A For SQUAD_B1_DERIVATION.md, end of §5.2 (after line 247)

> **[ANNOTATION 2026-07-20, census repair CONSOLIDATED — DISPLAY CORRECTED; do not
> consume the product form.]** The resummation-to-product step in the boxed display
> is FALSE as stated when the orders d_p = ord_p(2) are not pairwise coprime
> (FABLE_S21_A3 §4; FABLE_S21_VERDICT §3): the kill events {p | N − 2^a − 2^b}
> correlate through the joint ⟨2⟩-orbit. At the Fermat primes {3,5,17,257} the kill
> events are DISJOINT v₂(a−b)-rungs; the product overprices the conditional mean at
> 65535 | N by exactly 315/64 = 4.921875 (true 65535/524288 = 0.1249981 vs product
> 0.6152250), and already by 3/2 at 15 | N (class mass 1/15). Corrected display —
> same equidistribution mechanism, position-free, valid on the full grid [2,L] and
> every restricted grid E_ε:
>
>     M(N) = Ā²·𝔖₂^{joint,(P)}(N)·(1 + O(log^{−1}x)),
>     𝔖₂^{joint,(P)}(N) := λ₂ · E_{(u,w) uniform mod D_P}[ ∏_{2<p≤P} (p/(p−1))·1[p ∤ N − 2^u − 2^w] ],
>     D_P := lcm_{2<p≤P} ord_p(2),   λ₂ = 2·1[N odd].
>
> Exact marginal identities survive: E[𝔖₂^{joint,(P)} | N mod p] = λ_p(N) for every
> p, hence §5.3's E[λ_p] = 1, ΣM, and tail swap are UNCHANGED; the additive
> expansion M(N) = Σ_q(μ(q)/φ(q))A_q above the display is correct as stated. The
> parenthetical "CRT gives F-multiplicativity" holds ACROSS PRIMES OF COPRIME ORDER
> ONLY. Rung inventory of {p ≤ 3000}: {3,5,17,257,641}, rungs {0,1,2,3,5}; rung 4
> vacant (65537, out-prime). Consumers read this display through 𝔰_S^{joint} +
> out-prime variance (CONSTANTS §2.3). Constants, tails, fat-class floor:
> FABLE_CENSUS_R1. Floor positivity: FABLE_CENSUS_R2 §4 (sealed; Summit-2
> definitional re-check EXECUTED, R1 §7.2 / R2 §3). Propagation: FABLE_CENSUS_R3.
> Consolidation: FABLE_CENSUS_VERDICT. Hygiene (FABLE_CENSUS_CAVEAT): floor
> positivity is the qualitative half; the growing-pool closing criterion is the
> lower-tail census (4.3) — OPEN.

### 4.B For SQUAD_B1_DERIVATION.md §5.3, floor sentence

> Replace "𝔖₂(N) ≥ c_fiber [CITED mission brief]" (already refuted by CONSTANTS
> §2.5(iii)) with: "Fat-class floor: FABLE_CENSUS_R1 §4.3–4.4 (certified mass form:
> ≥ 11.0% of odd N at M ≥ 0.8Ā², coupling-free; sharp table τ = 0.8, c_F = 0.64,
> δ_total ≤ 0.0273). Uniform-in-class positivity: FABLE_CENSUS_R2 §4. The uniform
> Θ(1) floor over ALL classes is RETIRED (unrestricted variant c_F = 0.329
> withdrawn)."

### 4.C For CONSTANTS_KAPPA_CF.md, head of §2 (before §2.1's display, line 187)

> **[ANNOTATION 2026-07-20, census repair CONSOLIDATED — §2's conditional-mean
> display corrected.]** §2.1 must read
>
>     E_N[M(N) | c] = Ā²·𝔰_S^{joint}(c)·(1 + O_S(1/T) + O(𝓛^{−B})),
>     𝔰_S^{joint}(c) := 2·E_{(u,w) uniform mod D_S}[ ∏_{p∈S} (p/(p−1))·1[p ∤ c − 2^u − 2^w] ],
>     D_S := lcm_{p∈S} ord_p(2) = O_S(1).
>
> The banked 𝔰_S(c) = 2∏σ_p(c) equals 𝔰_S^{joint}(c) only for pairwise-coprime
> orders; at Fermat-nested classes it overprices E[M|c] by ×315/64 exact (×3/2
> already at 15 | c, mass 1/15). Inside this file: §2.2's floor/sup/tail numbers
> remain correct AS STATEMENTS ABOUT THE PRODUCT FUNCTION 𝔰_S (re-labeled; the
> conditional-mean role transfers to 𝔰_S^{joint}); §2.3's in-factor aggregate
> becomes (𝔰_S^{joint}(c))², V_out ≤ 6.25·10⁻⁴ verbatim (out-prime mechanism
> unchanged); §2.4's (τ = 1, ε = 0.2, c_F = 0.8, δ_total ≤ 0.0157) is REFUTED AS
> PRICED (thin-mass input was for the wrong observable; true thin mass at τ = 1 is
> ≈ 5–7·10⁻², certified ≥ 1.526·10⁻⁵) and is REPLACED by FABLE_CENSUS_R1 §4.4:
> **τ = 0.8, ε = 0.2, c_F = 0.64, δ_total ≤ 0.0273** (NUMERICAL-hybrid) + certified
> mass form ≥ 11.0% of odd N at M ≥ 0.8Ā² (PROVED-route, coupling-free); §2.5
> unaffected (its (i) is this defect's mechanism, found early). §4's viability
> numbers inherit §2.4's; every §4 VERDICT is direction-stable (break-even now
> K ≤ 1.205). Floor positivity on S ⊆ {p : ord_p(2) | 1536}: FABLE_CENSUS_R2 §4
> (NC2ˢᵖ(div 1536) re-derived ×3, margins 2180/7940/14472; uniform floor
> D_S⁻²·∏p/(p−1) = 1.76·10⁻⁵ at S₁₅₃₆; exact Fermat-block minimum 65535/524288,
> unique at the fingerprint class; Summit-2 re-check EXECUTED). Hygiene: fixed-pool
> constants are an explicit positive density BOUND; density-zero closure requires
> the open lower-tail census (4.3) (FABLE_CENSUS_CAVEAT).

### 4.D For THEOREM_E9_CONC.md, immediately after Corollary C's box (line 172)

> **[ANNOTATION 2026-07-20, census repair CONSOLIDATED — Cor C (ii)–(iv) corrected;
> I6/§5 replaced.]** (ii) 0.615225 is the PRODUCT-observable value, not the
> conditional-mean factor: the four Fermat kill-rungs v₂(a−b) = 0,1,2,3 are
> disjoint, so the true forced factor at 65535 | m is 65535/524288 = 0.1249981
> exact (ratio 315/64 exact); per-member forced JOINT factor over all in-S divisors
> Φ(m) ∈ [0.108463, 0.137498] (52/111 members carry extra in-S divisors;
> FABLE_CENSUS_R3 App. B; 641-coupling ≤ ±0.2%, 0/111 members divisible by 641).
> (iii) 𝔰_S(m) ∈ [1.0266, 1.4416] is correct as a product-observable value but
> overprices the members' conditional-mean census by ≈ ×5: the joint census gives
> 𝔰(m) ∈ [0.2088, 0.2933], median 0.248 (exact-ρ_R route, FABLE_CENSUS_R1 §5;
> MC-concordant, R3 §2.3) — ≈ 12% of the class mean 2. The "thinnest ≤ 4.1%"
> percentile is superseded by the sharp stratum statement: the members' stratum
> {𝔰 < 0.30} has certified mass ≤ 1.526·10⁻⁵ (≈ the 65535-aligned family — the
> fingerprint law and census-thinness are now the same statement). (iv) FAILS AS
> WRITTEN: against the true forced factor the displayed residuals become
> [4.1067, 5.7665] (old × 315/64 exact); the "residual ≈ 1, statistically neutral"
> reading survives ONLY with the joint numerator (R^joint ∈ [0.76, 1.18], median
> 0.95; non-rung residual ∏_G σ_p median 0.9932). (v) strengthened: max member
> 0.2933 vs dream wall 2.93 — margin ×10. (i), Theorem A, Theorem B untouched
> (B is 𝔰-definitional); Theorem B′'s mechanism must run on 𝔰_S^{joint} (all
> current instances already vacuous). **I6 → c_F = 0.64 at δ_total ≤ 0.0273**
> (+ certified mass form ≥ 11.0% at 0.8Ā²); §5's table rescales by 4/c_F² = 9.766
> (break-even vs D1 now K ≤ 1.205); every §5 "loses to D1" verdict is
> direction-stable. Corrected constants and floors: FABLE_CENSUS_R1; positivity:
> FABLE_CENSUS_R2 §4; propagation: FABLE_CENSUS_R3; consolidation:
> FABLE_CENSUS_VERDICT.

### 4.E For FABLE_REENG_S2_ROUTES §1.2(e) / the RED-ε target display

> **[ANNOTATION 2026-07-20]** The C2 target display reads M_ε(N) =
> Ā_ε²·𝔖₂^{joint,(P)}(N)·(1 + o(1)) — joint census, per SQUAD_B1 §5.2's corrected
> display; verified grid-shape-free (FABLE_CENSUS_R1 §6.5b: both-grid interval
> checks, errs 4.8·10⁻⁴ / 2.5·10⁻⁴ at the fingerprint class; restriction is a unit
> rotation, census-neutral). Checkpoint C2's second half is EXECUTED
> (FABLE_S21_VERDICT §6.1 ⟶ FABLE_CENSUS_R1/R2/R3, consolidated in
> FABLE_CENSUS_VERDICT). C5 must consume FABLE_CENSUS_R1 §4.4's constants and must
> label its output an explicit positive density BOUND (fixed pool); the d̄ = 0
> arrow additionally requires the open lower-tail census (4.3)
> (FABLE_CENSUS_CAVEAT §4.2).

### 4.F For FUNNEL_ORBIT_THEOREM.md, after Def NC2ᵖ (AUDIT_FUNNEL B1(ii) discharge)

> Disambiguation: as written, (ξ, χ) is unrestricted and the diagonal is included;
> in this diagonal-inclusive sense §34's certificate PROVES NC2ᵖ(div 1536) and
> PAIR576_CLOSURE proves NC2ᵖ(div 576). The STRICT pure-pair variant (ξ ≠ χ,
> excluding family-1 values) remains OPEN at div 1536 and is consumed by nothing in
> the workspace (F4 consumes the diagonal-inclusive form via F3; the census
> consumer's floor, FABLE_CENSUS_R2 §4, likewise). The line "NC2ᵖ(div 1536) is
> OPEN" is true only under the strict reading.

### 4.G For ERDOS9_NEW_CANON §2 Summit 2 + §5 + §6.1

> SUMMIT 2: CLOSED (2026-07-14). PAIR576_CLOSURE.md + AUDIT_PAIR576 (CONFIRMED):
> no pure-pair cover at D = 576, complete pool, unconditional; with the D ≤ 671
> exclusion scan (PAIR_GLOBAL_MINIMUM_CONSEQUENCE Thm 2, now D ≥ 672) and the
> D = 288 branch-defect closure, NC2ᵖ(div 576) [diagonal-inclusive] is COMPLETE.
> Definitional transfer veterans ≡ NC2ᵖ checked three ways (VETERANS_288_STATUS §1;
> AUDIT_PAIR576; FABLE_CENSUS_R2 §3.1 display-by-display, re-executed
> FABLE_CENSUS_R1 §7.2). Structural pincer at full historic scope: (INV-E₁)
> [div 576 ∪ div 1536 arms] per F4.

### 4.H For the canon §3 cliff list (new line)

> "Product-form local censuses over ⟨2⟩-orbits are invalid across primes with
> non-coprime orders — the joint orbit is the object; Fermat rungs are disjoint,
> not independent (ratio 315/64 = 4.921875 exact at the fingerprint class; 3/2
> already at 15 | c on 6.7% of classes; the defect is invisible to ALL first
> moments and single-prime marginals). Rung inventory of {p ≤ 3000} is
> {3,5,17,257,641}, rung 4 vacant (65537). FABLE_CENSUS_R1/VERDICT."

### 4.I For the canon §70 entry (mandatory NOW per FABLE_S21_VERDICT §7.6)

> "Consumer mean-floor layer REPAIRED (FABLE_CENSUS_VERDICT, consolidating
> R1/R2/R3): joint census replaces the product form; c_F = 0.64 at
> δ_total ≤ 0.0273 + certified fat-mass 11.0% at 0.8Ā²; floor positivity sealed
> (NC2ˢᵖ(div 1536), Summit-2 re-check executed). Variance chain untouched;
> D1-comparison verdicts unchanged (slightly worsened: break-even K ≤ 1.205). The
> final arrow to d̄(E9) = 0 requires, beyond Var* = o(Ā⁴x), the growing-pool
> lower-tail census (4.3) — OPEN (FABLE_CENSUS_CAVEAT)."

## §5. What remains before the RED-ε fold re-attempt (precise, per FABLE_S21_VERDICT §7)

Item §7(i) — the shared census gap (VERDICT §6.1–6.2) — is DISCHARGED by this
consolidation. Remaining, in dependency order:

1. **C1** — B1 §§1–6 constant re-runs on E_ε, adopting the corrected §5.2 display
   (block 4.A). Mechanical; no census blocker.
2. **C3** — 𝒦*_ε cell-census write-out (the v₂ argument itself is done and
   machine-checked; write-out only).
3. **C4** — W-GEN-STRAT write-out under exponent 1 + ϑ_i − ϑ_j − ϑ_s, WITH the
   mandatory partition repair (ρ₀-split of A1 §3.2, NOT the 2/15-split; VERDICT
   §7.1) and naming the P5b/E7 edge bound for the ∀c payout (VERDICT §7.2).
4. **C5** — consumer constants at Ā_ε on the repaired census: consume R1 §4.4
   verbatim (τ = 0.8, ε = 0.2, c_F = 0.64, δ_total ≤ 0.0273 + mass form); label
   the output an explicit positive density BOUND (fixed pool) per CAVEAT §4.2.
5. **S2-2's separate full audit** (A2 checked scoping and displays only; its role
   in S2-1 §1.2 is motivational, but the fold bar demands the audit). On fold, add
   the "on the full tower" headline qualifier (VERDICT §7.4).
6. **A1 re-adjudication at HIGH confidence** — re-examine A1's weakest points (the
   C2 rotation-reduction, now strengthened by R1 §6.5b's both-grid verification,
   and the inherited-debt inventory: FB-2 + G5, P5b/E7, Chen Prop 3.1 CITED, SW
   ineffectivity) — or supersession by the C1/C3/C4/C5 write-outs themselves.
7. **Scope decision on the RED-ε statement**: as drafted (VERDICT §4) it concludes
   d̄(E9) = 0, which the FIXED-POOL repaired consumer does not supply (it supplies
   d̄ ≤ 9.766·C_var + 0.0273). Either (a) close the growing-pool lower-tail census
   (4.3) — the stratum-floor ROUTE of CAVEAT §3.3 (L1–L4 proved; Fermat-divisor +
   covering-system pricing assembly OPEN) is the only candidate architecture, with
   the F_n(η) histogram (CAVEAT §3.5) as the cheap falsification probe to run
   FIRST — or (b) refold RED-ε with its conclusion restated as the explicit
   density bound. Fail-closed default: (b).
8. **Prose amendments on fold** (mandatory, VERDICT §7.1–7.5): C4 partition of
   record; P5b/E7 flag; S3 §0.4/§7 full-grid-functional scoping amendment; S2-2
   qualifier; cliff-list line (final text: block 4.H).
9. **Canon maintenance pass** to APPLY blocks 4.A–4.I (repair agents are
   read-only). Blocks 4.F/4.G/4.I do not wait for the refold — 4.I is mandatory
   NOW per VERDICT §7.6; 4.F/4.G record already-closed facts.

Not blocking the refold (recorded for completeness): full-S uniform Θ(1) floor
(RETIRED, OPEN); strict pure-pair NC2ᵖ(div 1536) (OPEN, consumed by nothing);
NC2ᵖ certificates' Lean debts (FarkasN queue, unchanged); certified sub-percent
tails at τ ≥ 0.5 (G-coupling cluster expansion, optional, no consumer).

## §6. Grades and residual flags

- Displays + recount: PROVED / NUMERICAL-exact (exact rationals; four independent
  implementations of the finite rung structure, as the mission's fail-closed
  clause ordered).
- Floor positivity: PROVED-route, two independent mechanisms (mean-sup
  coupling-free; certificate + no-cover), margins stated (§0.2).
- Sharp (τ, ε, δ) table: NUMERICAL-hybrid (G-couplings measured at ±11% on
  slivers, not cluster-expanded) — the certified anchor is the mass form. Flag
  carried verbatim from R1 §4.2.
- R3's MC layer: interpretive only, not load-bearing (seeded, replayed twice).
- Blast radius: CONFIRMED confined; two independent grep closures; variance chain
  verified untouched.

**BOTTOM LINE: REPAIRED. The banked ∏λ_p mean-floor layer is replaced by the joint
census with exact constants, refuted constants replaced (c_F = 0.64,
δ_total ≤ 0.0273 + certified 11.0% mass form), floor positivity sealed with stated
margins, blast radius confined, and both consumers (§70 full-grid and RED-ε) take
the repair verbatim. The RED-ε refold is gated by §5 items 1–9 — chiefly the C1/C3/
C4/C5 write-outs, the S2-2 audit, the A1 high-confidence re-adjudication, and the
scope decision (4.3-closure vs density-bound restatement) — none of which is a
census blocker.**

NO PUBLISHING — vault only. This file is PENDING-AUDIT (canon discipline).
