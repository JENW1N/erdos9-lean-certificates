# FABLE_CENSUS_R3 — TASK R3: propagation + blast-radius confirmation for the §77 joint-census repair

(2026-07-18, night. Task R3 of the §77 census-repair workflow, downstream of FABLE_S21_A3.md §4
/ FABLE_S21_VERDICT.md §3 (the B1 §5.2 product-resummation defect). Inputs read at display level
this session: FABLE_S21_A3.md (full), FABLE_S21_VERDICT.md (full), SQUAD_B1_DERIVATION.md §5,
CONSTANTS_KAPPA_CF.md §§2, 4, THEOREM_E9_CONC.md (full), AUDIT_E9CONC.md (full),
ERDOS9_NEW_CANON.md §§2–3, FABLE_MASTER_CHAIN.md (L7/scenario block), SQUAD_B2/B3/D1/D2,
LEMMA_W13_PROOF.md, AUDIT_W13_1.md, REAUDIT_W13R_3.md, PHASE1_REQUIREMENT_CURVE.md,
E1_PLATEAU_CONSTANT.md, INV_E1_CALIBRATION.md, RECON_P21_SLACK.md, PARTIAL_SOLUTION_9.md,
SQUAD_E1_REPORT.md, hunt_e9_second.log (re-parsed). Machine verification:
FABLE_CENSUS_R3_exact.py (exact rationals throughout — Fraction arithmetic, floats for display
only) and FABLE_CENSUS_R3_mc.py (Monte Carlo, seeded, N = 4000 accepted samples/member),
both in this directory. Grades fail-closed: PROVED / NUMERICAL-exact / NUMERICAL-MC / CITED-W /
GAP. Workspace read-only except FABLE_CENSUS_R3* (this file + the two scripts) and scratchpad.
NO PUBLISHING — standing directive.)

## 0. VERDICT UP FRONT

1. **Task (1) — Cor C residuals re-run: DONE, exact.** The corrected constant is confirmed in
   closed form: true four-Fermat forced factor **65535/524288 = 0.1249981** vs banked
   ∏σ_p(0) = 20643525/2²⁵ = 0.6152250; ratio **315/64 = 4.921875 EXACT** (the audit's "4.92").
   Re-running the banked residual display with the corrected constant alone gives
   𝔰_S(m)/(2·0.1249981) ∈ [**4.1067, 5.7665**], median **4.8854** (= old × 315/64, exact
   rationals) — **Cor C(iv)'s "residual ≈ 1, statistically neutral" FAILS as written and cannot
   be saved by swapping the constant**: the numerator must be replaced by the joint census too.
   With BOTH replaced (per-member exact forced-joint factors Φ(m) + MC joint census), the
   corrected residual is R^joint(m) ∈ [0.76, 1.18], median **0.95** (MC ±2.6%/member): the
   MECHANISM "thinness carried entirely by the forced factor" survives in joint semantics;
   every displayed number changes. New quantitative fact: the members' true conditional-mean
   census is ≈ **[0.19, 0.30]**, median 0.239 (MC) — ≈ **12% of the class mean 2**, not the
   banked 51–72%; the census members are ×5 deeper in the thin tail than THEOREM_E9_CONC
   displays. (§2.)

2. **Task (2) — blast radius CONFIRMED as scoped by A3: consumer mean-floor layer ONLY.
   NO affected display outside the consumer layer — NO ESCALATION.** Every workspace citation
   of B1 §5.2 / ∏λ_p / 𝔖₂^{(P)} / 𝔰_S-as-conditional-mean was enumerated by grep and read in
   context; the classification table is §3. The variance chain's independence was VERIFIED,
   not assumed: its only contact with §5.2 is one descriptive citation line in B3 (the proofs
   consume M(N) via its integral definition), and the W13/P1/P2-1 layer cites B1 §5.1/§5.3
   (twin census at fixed integers — exact CRT) exclusively. Two "other" pipelines investigated
   and cleared: D1 states in-file that "the rigorous route below never uses independence"
   (SQUAD_D1 line 236); E1_PLATEAU's one-power adaptation ALREADY computes correlated
   kill-classes jointly (exact period-5040 CRT phase bitmasks) — it is a workspace PRECEDENT
   for the joint census, validated against the Del Corso exact values. (§3.)

3. **Task (3) — ready-to-apply annotation blocks for B1 §5.2 / CONSTANTS §2 / E9-CONC: §4.**
   Corrected displays with exact constants; each carries the one-line caveat pointing to
   FABLE_CENSUS_R1 for the re-derived (τ, ε, δ), fat-class floor, and joint tails (R1/R2 scope,
   not R3; not yet on disk at the time of writing — the blocks are forward-referenced as the
   workflow specifies).

4. **One NEW flag for R1 (beyond A3's scoping): a genuine cross-block correlation residue.**
   Pooled over 111 members, the joint residual sits at mean 0.9617 of the unforced PRODUCT
   residual (pooled SE ≈ 0.0025 — ~15σ below 1): even outside the forced block, the joint
   census runs ≈ 4% thinner at fingerprint-class members than any product form (mechanism:
   unforced primes with −1 ∈ ⟨2⟩, e.g. 641 (d = 64, v₂-rung 5) and every d ≡ 2 mod 4 prime,
   correlate through the same v₂ strata). R1's class-level Chernoff must price this term;
   it is a few-percent effect at the floor, same order as ε-dial granularity. (§2.4.)

## 1. The corrected constant [PROVED, closed form + exact rationals]

Kill events at the four Fermat primes are the disjoint v₂-rungs v₂(a−b) = 0, 1, 2, 3
(p = 3, 5, 17, 257; d_p = 2, 4, 8, 16). At the fingerprint class 65535 | N:

    P(no Fermat prime divides N − 2^a − 2^b) = 1 − (1/2 + 1/4 + 1/8 + 1/16) = 1/16
    true forced factor   J_F = (1/16)·∏_{p∈{3,5,17,257}} p/(p−1) = 65535/524288 = 0.1249981  (exact)
    banked forced factor B_F = ∏ σ_p(0) = (315/1024)·(65535/32768) = 20643525/33554432 = 0.6152250  (exact)
    ratio                B_F/J_F = 315/64 = 4.921875  (EXACT — the audit's "4.92")

Machine-verified (FABLE_CENSUS_R3_exact.py, Fraction arithmetic; assertions on all three
rationals and on rung disjointness: inclusion–exclusion over the four rung congruences returns
union mass exactly 15/16). Independent of, and agreeing with, FABLE_S21_VERDICT §8's spot log.

## 2. Task (1): the Cor C residual re-run [NUMERICAL-exact + NUMERICAL-MC]

### 2.1 Recomputation of the banked objects (validation layer)

From hunt_e9_second.log re-parsed: **111 distinct members**, all odd, all ≡ 0 mod 65535, none
≡ 0 mod 65537 ✓. Exact recompute of the S-census (S = {odd p ≤ 3000}, 429 primes, σ_p from
exact ν_p at the member residues):

    𝔰_S over census: min 1.026647  median 1.221338  mean 1.207522  max 1.441614  (argmax 394921446525)
    old residuals 𝔰_S/(2·B_F):  min 0.8344  median 0.9926  max 1.1716

— all EIGHT worst-prime minima of CONSTANTS §2.2 and every App.-A number of THEOREM_E9_CONC
reproduced to all displayed digits. The banked COMPUTATIONS are correct; only their semantic
link to E[M|c] is broken (exactly as AUDIT_E9CONC's C2 confirmation was scoped by A3).

### 2.2 The residual re-run with the corrected constant [exact]

    corrected-constant residuals 𝔰_S(m)/(2·J_F):  min 4.1067  median 4.8854  max 5.7665
    (= old residuals × 315/64, exact rationals; endpoints at m = 110979787005 / 394921446525)

**Consequence, stated fail-closed:** Corollary C(iv) is REFUTED as displayed. The banked
residual ≈ 1 was an artifact of dividing the product observable by the product forced factor —
i.e. of making the SAME independence error in numerator and denominator, which cancels. Against
the true forced factor the displayed residuals are ≈ 4.9, i.e. the product observable 𝔰_S(m)
is NOT a valid numerator for any conditional-mean statement at these classes.

### 2.3 The semantically correct residual [exact forced factors + MC numerator]

Per member, the forced block B(m) := {p ∈ S : p | m} (not just the Fermat four — **52/111
members carry extra in-S prime divisors**). Exact per-member forced-joint factor:

    Φ(m) := ∏_{p∈B(m)} p/(p−1) · P_t( no p ∈ B(m) has t ≡ d_p/2 (mod d_p) ),

(rung events exist iff d_p even ⟺ −1 ∈ ⟨2⟩ mod p; odd-order divisors contribute pure boost;
the union probability is exact inclusion–exclusion with CRT-compatibility over lcm's).
Results: Φ(m) = J_F = 65535/524288 exactly for the 59 Fermat-only members;
range over all 111: **[0.108463, 0.137498]** (min at m = 481101675435, extra rung primes
193 (d=96), 409 (d=204) adding new v₂-strata kill mass; max at m = 272107414755, extra p = 11
(d = 10) whose rung t ≡ 5 mod 10 is CONTAINED in p = 3's rung — pure 11/10 boost, Φ/J_F = 1.1
exactly: the nested-rung mechanism visible member-by-member).

Full-S joint census, MC (seeded, 4000 accepted (t,w)-samples/member uniform mod
D_S = lcm_{p∈S} d_p, an 885-bit modulus; forced-rung rejection exact; per-member rel SE ≈ 2.6%):

    𝔰^joint(m) = 2·Φ(m)·R^joint(m):  min 0.1895  median 0.2390  mean 0.2378  max 0.2961
    R^joint(m) (residual over unforced primes): min 0.7584  median 0.9501  max 1.1845
    R^joint/R^prod (joint vs product unforced residual): min 0.8408  median 0.9543  mean 0.9617  max 1.1560

**Corrected Cor C picture:** (a) thinness IS carried by the forced joint factor — the residual
returns to ≈ 1 once BOTH sides are joint (median 0.95); (b) the members' true conditional-mean
census is ≈ 0.19–0.30 ≈ 12% of the class mean 2 — the "thinnest ≤ 4.1% of classes" percentile
of Cor C(iii) is therefore far too weak a statement in the corrected semantics (the corrected
percentile needs R1's joint class-tail machinery; direction: SHARPER concentration, zero
tension with Theorem B, which is 𝔰-definitional and untouched).

### 2.4 The cross-block correlation flag for R1 [NUMERICAL-MC, pooled]

Mean R^joint/R^prod = 0.9617, pooled SE ≈ 0.0025: a real ≈ −4% joint effect at fingerprint
classes from UNFORCED primes sharing v₂-strata (641 and all d ≡ 2 (mod 4) primes are the
leading mechanism). Not Θ(1), but the same order as the (ε, δ)-dial granularity in CONSTANTS
§2.3–2.4 — R1's mixture-Chernoff must carry it (it is automatic in a v₂-stratified recount;
this flag is a numerical target for its validation, not new structure).

## 3. Task (2): blast-radius enumeration and classification [each row read at source]

Method: grep the workspace for every citation of B1 §5.2 / 𝔖₂^{(P)} / ∏λ_p / 𝔰_S /
c_F = 0.8 / 0.0157 / 0.615225, then read each hit in context. Classification:
(a) consumer mean-floor layer — AFFECTED, takes the corrected constant/display;
(b) variance chain — UNAFFECTED, independence VERIFIED; (c) other — investigated.

| file / display | class | status |
|---|---|---|
| SQUAD_B1_DERIVATION §5.2 display + "CRT F-multiplicativity" parenthetical | (a) | THE defect; corrected display §4.1. §5.2's additive Σ_q(μ/φ)A_q expansion above it: correct as stated |
| SQUAD_B1 §5.3 (E[λ_p] = 1; ΣM; tail swap) | (b) | UNAFFECTED — distribution-free identities; marginals of the joint census are exactly λ_p (A3 §4.1, re-verified) |
| SQUAD_B1 §5.3 floor sentence "𝔖₂ ≥ c_fiber [CITED]" | (a) | already REFUTED as a workspace claim by CONSTANTS §2.5(iii); §4.1's annotation covers it |
| SQUAD_B1 §§1–4, 6–8; §1.3/§5.4 Ω(Ā⁴x) centering | (b) | UNAFFECTED — per-shift 𝔖(k) at fixed integers = exact CRT; the Ω-bound uses only the λ₃ marginal + Jensen (survives with the same constant) |
| CONSTANTS_KAPPA_CF §2.1 display E_N[M\|c] = Ā²𝔰_S(c) | (a) | corrected display §4.2 |
| CONSTANTS §2.2 (floor 0.411633, sup, minima, Chernoff tails of 𝔰_S) | (a)* | correct as statements about the product FUNCTION; re-label as such; conditional-mean role transfers to 𝔰_S^joint (R1) |
| CONSTANTS §2.3 ("in-factors aggregate to 𝔰_S(c)²"; V_out) | (a) | in-factor aggregate → (𝔰_S^joint(c))²; V_out's out-prime mechanism unchanged (A3 §4.3(v)) |
| CONSTANTS §2.4 (τ = 1, ε = 0.2, c_F = 0.8, δ_total ≤ 0.0157) | (a) | UNSUPPORTED as priced (A3 §4.2); re-derivation = R1 scope |
| CONSTANTS §2.5 (literal (F) unpriceable; rung mechanism (i)) | (b)-adjacent | UNAFFECTED and REINFORCED — its (i) is the defect's mechanism seen early |
| CONSTANTS §4 viability (0.373·K + 0.016; K ≤ 2.64 threshold) | (a) | numbers await R1's (τ, ε, δ); ALL its verdicts ("vacuous", "dead") are direction-stable: smaller/weaker floor only worsens the route |
| THEOREM_E9_CONC Thm A | (b) | UNAFFECTED (no census input — file's own scoping, re-checked) |
| THEOREM_E9_CONC Thm B | (b) | UNAFFECTED — 𝔰 := M/Ā² definitional, c_F-free (AUDIT_E9CONC B1) |
| THEOREM_E9_CONC Thm B′ | (a) | mechanism uses E[M\|c] = Ā²𝔰_S(c); corrected form runs on 𝔰_S^joint (R1); every current instance was already vacuous/decorative — impact nil, label must change |
| THEOREM_E9_CONC I6, §5 Comparison D | (a) | c_F-consumers; await R1; "loses to D1 ×103–×1611" direction-stable |
| THEOREM_E9_CONC Cor C (ii)–(iv) | (a) | corrected THIS FILE §2; annotation §4.3 |
| FABLE_REENG_S2_ROUTES §1.2(e) C2 display (M_ε) | (a) | inherits verbatim (adjudicated); corrected display = §4.1 with Ā_ε |
| RECON_P21_SLACK §2.1–2.2 consumer formulas | (a) | c_F explicitly unpriced there already; formulas re-run on R1's floor |
| PARTIAL_SOLUTION_9 Thm 9 / §3.9 (0.6152-factor, fingerprint-census prose) | (a) | prose consumers of Cor C; annotate at next maintenance pass (fingerprint ARITHMETIC 65535 \| m untouched) |
| MATH_NOTES §12/§13/§16/§26 (exclusion-boost/fingerprint census explanations) | (a) | census EXPLANATION layer; the §70-annotation + §77 entries already carry the caveat; cliff-list line queued (VERDICT §7.5) |
| AUDIT_E9CONC (C2/S1 confirmations) | (a)-meta | audited the computations, not the semantic link (as A3 already recorded); annotate, no re-audit needed |
| SQUAD_B2 Thm 1/(E_θ); §7 implication | (b) | UNAFFECTED — twin 𝔖₂(h) at fixed h = exact CRT product; §7 takes the floor as HYPOTHESIS (F) |
| SQUAD_E1_REPORT (Lean): `AdaptedVarSmall`, `density_zero_of_adaptedVarSmall` | (b)/(a)-instantiation | Lean chain is hypothesis-parameterized — no false formal theorem; the intended (F)-instantiation via CONSTANTS §2.4 awaits R1 |
| SQUAD_B3 line 152–153 (cites B1 §5.2) | (b) | descriptive citation only — B3's proofs consume M(N) = ∫S*G²e(−N·) (integral definition); no other 𝔖₂/λ_p occurrence in the file (grep-verified) |
| LEMMA_W13_PROOF, AUDIT_W13_1, REAUDIT_W13R_3, PHASE1_REQUIREMENT_CURVE | (b) | cite B1 §5.1 (S* definition) and twin-𝔖 census only; zero 𝔖₂^{(P)}/∏λ_p hits (grep-verified) |
| PHASE2II_BLUEPRINT §5, W13_CONSOLIDATION, P2-1/S3 layer | (b) | no census-product content (A1/A2-adjudicated; grep zero) |
| SQUAD_D1_EXPLICIT_DENSITY (26.95% record) | (c)→cleared | in-file: "the rigorous route below never uses independence" (line 236); quasi-independence appears only as a labeled heuristic aside — UNAFFECTED |
| E1_PLATEAU_CONSTANT (one-power plateau probe) | (c)→cleared | its block-prime evaluation computes kill-class overlaps EXACTLY via period-5040 CRT bitmasks — already joint; validated vs Del Corso exact δ₇/δ₁₁. PRECEDENT for the repair, note for canon |
| INV_E1_CALIBRATION | (c)→cleared | 𝔰_S mentioned only as a not-done follow-up |
| SQUAD_D2_E9_INFINITUDE | (c)→cleared | fingerprint arithmetic only; no census product |
| CROCKER_SHIFTED_POCKLINGTON | (c)→cleared | grep hit is a digit coincidence ("…090157…") inside a 400-digit integer — not a citation |
| FABLE_S21_A1/A2/A3, FABLE_REENG_VERDICT, FABLE_S21_VERDICT, FABLE_MASTER_CHAIN (L7) | audit layer | carry the finding already; MASTER_CHAIN L7 tracks the repair for both scenarios |

**ESCALATION CHECK: no affected display outside the consumer mean-floor layer.** The two
places that LOOK like variance-chain exposure (B3's citation line; the W13 family's "B1 §5"
citations) were both verified to consume only the integral definition / the §5.1–§5.3
fixed-integer objects. The final arrow "Var* = o(Ā⁴x) ⟹ d̄(E9) = 0" remains gated exactly and
only by the consumer repair (R1/R2), for the full grid (§70) and RED-ε (§74) alike.

## 4. Task (3): ready-to-apply annotation blocks

(Verbatim-insertable; each ends with the R1 pointer. Do not apply to banked files without the
canon-maintenance pass — R3 is read-only outside FABLE_CENSUS_R3*.)

### 4.1 For SQUAD_B1_DERIVATION.md, at the end of §5.2 (after line 247)

> **[ANNOTATION 2026-07-18, census repair — DISPLAY CORRECTED; do not consume the product form.]**
> The resummation-to-product step in the boxed display is FALSE as stated when the orders
> d_p = ord_p(2) are not pairwise coprime (FABLE_S21_A3 §4; FABLE_S21_VERDICT §3): the kill
> events {p | N−h_{ab}} correlate through the joint ⟨2⟩-orbit (period lcm d_p); at the Fermat
> primes {3,5,17,257} they are DISJOINT v₂(a−b)-rungs, and the product overprices the
> conditional mean at the class 65535 | N by the exact factor 315/64 = 4.921875
> (true 65535/524288 = 0.1249981 vs product 0.6152250). Corrected display — same
> equidistribution mechanism, position-free, valid on the full grid [2,L] and every restricted
> grid E_ε (FABLE_S21_A3 §§3–4):
>
>     M(N) = Ā²·𝔖₂^{joint,(P)}(N)·(1 + O(log^{−1}x)),
>     𝔖₂^{joint,(P)}(N) := λ₂ · E_{(u,w) uniform mod D_P}[ ∏_{2<p≤P} (p/(p−1))·1[p ∤ N − 2^u − 2^w] ],
>     D_P := lcm_{2<p≤P} ord_p(2).
>
> Exact marginal identities survive: E[𝔖₂^{joint,(P)} | N mod p] = λ_p(N) for every p, hence
> §5.3 (E[λ_p] = 1, ΣM, tail swap) is UNCHANGED. The parenthetical "CRT gives
> F-multiplicativity up to O(d_q/Ā) orbit-edge errors" holds only for pairwise-coprime orders;
> the additive expansion M(N) = Σ_q(μ(q)/φ(q))A_q above the display is correct as stated.
> §5.3's floor sentence is superseded by the joint-census floor (positivity ⟺ NC2-type
> no-pair-cover, via the sealed NC2ˢᵖ(div 1536) certificate for S inside its scope, pending the
> Summit-2 veterans'-object ≡ NC2ᵖ definitional re-check). Constants, tails and the fat-class
> floor on the joint census: **FABLE_CENSUS_R1** (residual propagation: FABLE_CENSUS_R3).

### 4.2 For CONSTANTS_KAPPA_CF.md, at the head of §2 (before §2.1's display, line 187)

> **[ANNOTATION 2026-07-18, census repair — §2's conditional-mean display corrected.]**
> §2.1's display must read
>
>     E_N[M(N) | c] = Ā²·𝔰_S^{joint}(c)·(1 + O_S(1/T) + O(𝓛^{−B})),
>     𝔰_S^{joint}(c) := 2·E_{(u,w) uniform mod D_S}[ ∏_{p∈S} (p/(p−1))·1[p ∤ c − 2^u − 2^w] ],
>     D_S := lcm_{p∈S} ord_p(2) = O_S(1).
>
> The banked 𝔰_S(c) = 2∏σ_p(c) equals 𝔰_S^{joint}(c) only when the orders are pairwise
> coprime; at Fermat-nested classes it overprices E[M|c] by ×315/64 = 4.921875 exact
> (FABLE_S21_A3 §4, FABLE_CENSUS_R3 §1). Effects inside this file: §2.2's floor/sup/tail
> numbers remain correct AS STATEMENTS ABOUT THE PRODUCT FUNCTION 𝔰_S but no longer price
> E[M|c]; §2.3's in-factor aggregate becomes (𝔰_S^{joint}(c))² (the out-prime V_out mechanism
> is unchanged); §2.4's deliverables (τ = 1, ε = 0.2, c_F = 0.8, δ_total ≤ 0.0157) are
> UNSUPPORTED as priced; §2.5 is unaffected (its item (i) is this defect's mechanism, found
> early). §4's viability numbers inherit §2.4's; every §4 VERDICT is direction-stable
> (a weaker floor only worsens the route). Re-derived (τ, ε, δ) and the fat-class floor on
> 𝔰_S^{joint}, incl. floor positivity via NC2ˢᵖ(div 1536) [pending Summit-2 definitional
> re-check]: **FABLE_CENSUS_R1** (residual propagation: FABLE_CENSUS_R3).

### 4.3 For THEOREM_E9_CONC.md, immediately after Corollary C's box (line 172)

> **[ANNOTATION 2026-07-18, census repair — Cor C (ii)–(iv) corrected; I6/§5 pending R1.]**
> (ii) 0.615225 is the PRODUCT-observable value, not the conditional-mean factor: the four
> Fermat kill-rungs v₂(a−b) = 0,1,2,3 are disjoint, so the true forced factor at 65535 | m is
> (1/16)·∏p/(p−1) = 65535/524288 = 0.1249981 exact (ratio 315/64 = 4.921875 exact); the
> per-member forced JOINT factor over ALL in-S divisors is Φ(m) ∈ [0.108463, 0.137498]
> (52/111 members carry extra in-S divisors; exact per-member table: FABLE_CENSUS_R3 App. B).
> (iii) The values 𝔰_S(m) ∈ [1.0266, 1.4416] are correct as product-observable values but
> overprice the members' conditional-mean census by ≈ ×5: the joint census over S gives
> ≈ [0.19, 0.30], median 0.239 (MC ±3%) — ≈ 12% of the class mean 2; the "thinnest ≤ 4.1%"
> percentile is superseded (sharper, pending R1's joint class tails). (iv) FAILS AS WRITTEN:
> against the true forced factor the displayed residuals become 𝔰_S/(2·0.1249981) ∈
> [4.1067, 5.7665] (old × 315/64, exact); the "residual ≈ 1, statistically neutral" reading
> survives ONLY with the joint numerator: R^joint(m) = 𝔰^joint(m)/(2Φ(m)) ∈ [0.76, 1.18],
> median 0.95 (MC) — the thinness-mechanism claim stands, every number is replaced.
> (i), (v), Theorem A and Theorem B are untouched (B is 𝔰-definitional, AUDIT_E9CONC B1);
> Theorem B′'s mechanism must run on 𝔰_S^joint (all current instances were already vacuous).
> I6 (c_F = 0.8, δ = 0.0157) and §5's consumer values await the re-derived constants;
> every §5 "loses to D1" verdict is direction-stable. Corrected constants and floors:
> **FABLE_CENSUS_R1** (residual propagation + blast radius: FABLE_CENSUS_R3).

## 5. Boundaries and hand-offs

- R3 does NOT: re-derive (τ, ε, δ)/c_F on the joint census, execute the v₂-stratified
  mixture-Chernoff class tails, fix S in the div-1536 scope, or run the Summit-2 definitional
  re-check — that is R1/R2 scope (FABLE_S21_VERDICT §6.1–6.2). The §2.4 −4% cross-block flag
  is a validation target handed to R1.
- The MC layer here is NUMERICAL-MC (seeded, error bars quoted), used ONLY for the
  interpretive claims of §2.3–2.4; every REPLACED display constant in §1–§2.2 and §4 is
  exact-rational. Fail-closed: nothing in §2.3's MC is load-bearing for the repair itself.
- Canon maintenance pass (VERDICT §7.6, §7.5): §70's entry annotation + cliff-list line are
  queued there; this file adds the E1_PLATEAU precedent note ("the one-power probe already
  computes joint kill-classes — reuse its CRT-phase machinery pattern for cf_census-joint").

## Appendix A. Machine outputs (FABLE_CENSUS_R3_exact.py, FABLE_CENSUS_R3_mc.py; 2026-07-18)

    census size: 111  min 1117175145  max 504662687565; all odd, 65535|m, never 65537 — OK
    all eight CONSTANTS §2.2 worst-prime minima reproduced (3: 0.7500 … 683: 0.9559)
    banked B_F = 20643525/33554432 = 0.6152250   [assert exact]
    joint  J_F = 65535/524288     = 0.1249981   [assert exact]
    ratio  B_F/J_F = 315/64       = 4.921875    [assert exact]
    Fermat rung union = 15/16                    [assert exact, inclusion–exclusion]
    s_S:    min 1.026647 median 1.221338 mean 1.207522 max 1.441614  (= banked App. A)
    r_old:  min 0.8344   median 0.9926   max 1.1716                  (= banked App. A)
    r_new:  min 4.1067   median 4.8854   max 5.7665                  (= r_old × 315/64)
    Phi(m): 59/111 = J_F exactly; range [0.108463, 0.137498]; 52/111 with extra in-S divisors
    MC (N = 4000 accepted/member, D_S is 885-bit, seed 20260718):
    s_joint: min 0.1895 median 0.2390 mean 0.2378 max 0.2961
    R_joint: min 0.7584 median 0.9501 max 1.1845
    R_joint/R_prod: min 0.8408 median 0.9543 mean 0.9617 max 1.1560; pooled SE(mean) ≈ 0.0025

## Appendix B. Per-member table (exact columns 2–5; MC columns 7–8, ±≈2.6% rel)

| m | s_S (exact) | r_old = s_S/(2·0.6152250) | r_new = s_S/(2·0.1249981) | Phi(m) (exact) | extra in-S divisors | s^joint (MC) | R^joint = s^joint/(2Phi) (MC) |
|---|---|---|---|---|---|---|---|
| 1117175145 | 1.341292 | 1.0901 | 5.3652 | 0.124998 | — | 0.2680 | 1.0720 |
| 2544265305 | 1.278275 | 1.0389 | 5.1132 | 0.124998 | — | 0.2584 | 1.0336 |
| 3147056235 | 1.276615 | 1.0375 | 5.1065 | 0.124998 | — | 0.2528 | 1.0112 |
| 3366991695 | 1.170771 | 0.9515 | 4.6832 | 0.126727 | 83,619 | 0.2521 | 0.9948 |
| 3472109835 | 1.058608 | 0.8603 | 4.2345 | 0.124998 | — | 0.2072 | 0.8290 |
| 3621922845 | 1.286576 | 1.0456 | 5.1464 | 0.124998 | — | 0.2434 | 0.9737 |
| 3861518805 | 1.325115 | 1.0769 | 5.3005 | 0.124998 | — | 0.2707 | 1.0827 |
| 4447794915 | 1.191780 | 0.9686 | 4.7672 | 0.124998 | — | 0.2450 | 0.9800 |
| 5693877405 | 1.174421 | 0.9545 | 4.6978 | 0.124998 | — | 0.2403 | 0.9612 |
| 7525056375 | 1.235999 | 1.0045 | 4.9441 | 0.125080 | 1531 | 0.2314 | 0.9249 |
| 7602256605 | 1.101914 | 0.8955 | 4.4077 | 0.125738 | 311,373 | 0.2595 | 1.0319 |
| 9055691835 | 1.293667 | 1.0514 | 5.1747 | 0.124998 | — | 0.2472 | 0.9889 |
| 9217432215 | 1.101316 | 0.8951 | 4.4053 | 0.126190 | 173,271 | 0.2347 | 0.9300 |
| 13431856995 | 1.248315 | 1.0145 | 4.9933 | 0.124998 | — | 0.2392 | 0.9567 |
| 16819230075 | 1.299555 | 1.0562 | 5.1983 | 0.124998 | — | 0.2553 | 1.0211 |
| 19373391165 | 1.284097 | 1.0436 | 5.1365 | 0.130680 | 23 | 0.2457 | 0.9399 |
| 21468020835 | 1.223094 | 0.9940 | 4.8925 | 0.124998 | — | 0.2325 | 0.9299 |
| 24358769685 | 1.071021 | 0.8704 | 4.2842 | 0.124998 | — | 0.2101 | 0.8406 |
| 27002844795 | 1.053299 | 0.8560 | 4.2133 | 0.124998 | — | 0.2307 | 0.9228 |
| 30252463305 | 1.279674 | 1.0400 | 5.1188 | 0.126300 | 97 | 0.2492 | 0.9867 |
| 33359739795 | 1.266974 | 1.0297 | 5.0680 | 0.129462 | 29 | 0.2412 | 0.9315 |
| 45204797835 | 1.279646 | 1.0400 | 5.1187 | 0.129165 | 31 | 0.2472 | 0.9570 |
| 48366992655 | 1.304785 | 1.0604 | 5.2192 | 0.124998 | — | 0.2468 | 0.9871 |
| 50130539505 | 1.187241 | 0.9649 | 4.7490 | 0.126230 | 107,2383 | 0.2497 | 0.9890 |
| 52925345115 | 1.141944 | 0.9281 | 4.5678 | 0.125350 | 443,1823 | 0.2271 | 0.9059 |
| 56018466045 | 1.034254 | 0.8405 | 4.1371 | 0.125469 | 499,571 | 0.2249 | 0.8962 |
| 56912625585 | 1.301477 | 1.0577 | 5.2060 | 0.124998 | — | 0.2398 | 0.9594 |
| 57923961705 | 1.302360 | 1.0584 | 5.2095 | 0.124998 | — | 0.2961 | 1.1845 |
| 64334202195 | 1.324262 | 1.0762 | 5.2971 | 0.129165 | 31 | 0.2559 | 0.9907 |
| 68009929275 | 1.181738 | 0.9604 | 4.7270 | 0.129771 | 29,421 | 0.2320 | 0.8940 |
| 77996807925 | 1.191644 | 0.9685 | 4.7666 | 0.124998 | — | 0.2329 | 0.9317 |
| 80513745135 | 1.113861 | 0.9052 | 4.4555 | 0.129165 | 31 | 0.2048 | 0.7927 |
| 89636086065 | 1.230472 | 1.0000 | 4.9220 | 0.125295 | 499,2741 | 0.2200 | 0.8778 |
| 96922398435 | 1.238257 | 1.0063 | 4.9531 | 0.131942 | 19 | 0.2678 | 1.0147 |
| 110026121685 | 1.240255 | 1.0080 | 4.9611 | 0.124998 | — | 0.2244 | 0.8978 |
| 110979787005 | 1.026647 | 0.8344 | 4.1067 | 0.125357 | 509,1109 | 0.2052 | 0.8186 |
| 111199460325 | 1.235759 | 1.0043 | 4.9431 | 0.134880 | 19,53,337 | 0.2597 | 0.9628 |
| 111896752725 | 1.180625 | 0.9595 | 4.7226 | 0.132009 | 19,1997 | 0.2316 | 0.8772 |
| 112522874115 | 1.312763 | 1.0669 | 5.2511 | 0.125325 | 383 | 0.2702 | 1.0781 |
| 123690562395 | 1.223392 | 0.9943 | 4.8936 | 0.125206 | 809,2333 | 0.2367 | 0.9453 |
| 132631109235 | 1.224071 | 0.9948 | 4.8964 | 0.124998 | — | 0.2184 | 0.8737 |
| 134716695075 | 1.276143 | 1.0371 | 5.1046 | 0.124998 | — | 0.2474 | 0.9898 |
| 141671531415 | 1.347843 | 1.0954 | 5.3915 | 0.124998 | — | 0.2716 | 1.0863 |
| 150426876345 | 1.218466 | 0.9903 | 4.8739 | 0.124998 | — | 0.2358 | 0.9433 |
| 152972124675 | 1.167581 | 0.9489 | 4.6704 | 0.126177 | 107 | 0.2300 | 0.9115 |
| 154122132855 | 1.165209 | 0.9470 | 4.6609 | 0.130567 | 31,107,709 | 0.2481 | 0.9501 |
| 154358845275 | 1.130137 | 0.9185 | 4.5206 | 0.124998 | — | 0.2390 | 0.9558 |
| 164988622275 | 1.217378 | 0.9894 | 4.8696 | 0.125595 | 233,2161 | 0.2412 | 0.9602 |
| 171318254715 | 1.107237 | 0.8999 | 4.4290 | 0.126784 | 71 | 0.2003 | 0.7900 |
| 176261035485 | 1.201571 | 0.9765 | 4.8064 | 0.124998 | — | 0.2323 | 0.9290 |
| 180004918965 | 1.220434 | 0.9919 | 4.8818 | 0.124998 | — | 0.2390 | 0.9558 |
| 182105053575 | 1.333214 | 1.0835 | 5.3329 | 0.132896 | 23,73,331 | 0.2651 | 0.9973 |
| 185190572445 | 1.307094 | 1.0623 | 5.2285 | 0.124998 | — | 0.2673 | 1.0693 |
| 186107538165 | 1.147344 | 0.9325 | 4.5894 | 0.124998 | — | 0.2110 | 0.8442 |
| 200774926515 | 1.269119 | 1.0314 | 5.0766 | 0.124998 | — | 0.2570 | 1.0282 |
| 208730613375 | 1.343532 | 1.0919 | 5.3742 | 0.124998 | — | 0.2559 | 1.0237 |
| 208925252325 | 1.063295 | 0.8642 | 4.2532 | 0.125609 | 283,751 | 0.2077 | 0.8267 |
| 211763442105 | 1.061450 | 0.8627 | 4.2459 | 0.124998 | — | 0.2043 | 0.8174 |
| 212876095335 | 1.246934 | 1.0134 | 4.9878 | 0.126734 | 73 | 0.2287 | 0.9022 |
| 213146754885 | 1.318829 | 1.0718 | 5.2754 | 0.128470 | 37 | 0.2776 | 1.0804 |
| 214704521835 | 1.148778 | 0.9336 | 4.5952 | 0.124998 | — | 0.2231 | 0.8924 |
| 218311961445 | 1.291903 | 1.0499 | 5.1677 | 0.125359 | 397,2797 | 0.2559 | 1.0208 |
| 223826076345 | 1.267389 | 1.0300 | 5.0696 | 0.126522 | 83 | 0.2372 | 0.9373 |
| 227100467085 | 1.303130 | 1.0591 | 5.2126 | 0.124998 | — | 0.2691 | 1.0764 |
| 227583197895 | 1.343985 | 1.0923 | 5.3760 | 0.126300 | 97 | 0.2738 | 1.0839 |
| 233681753925 | 1.309888 | 1.0646 | 5.2396 | 0.127376 | 61,433 | 0.2881 | 1.1309 |
| 234494125785 | 1.163447 | 0.9455 | 4.6539 | 0.124998 | — | 0.2135 | 0.8540 |
| 237782278875 | 1.314851 | 1.0686 | 5.2595 | 0.124998 | — | 0.2401 | 0.9603 |
| 239298627705 | 1.223567 | 0.9944 | 4.8943 | 0.124998 | — | 0.2349 | 0.9398 |
| 240803180235 | 1.311830 | 1.0661 | 5.2474 | 0.126114 | 113 | 0.2412 | 0.9562 |
| 243179217195 | 1.081097 | 0.8786 | 4.3245 | 0.127683 | 89,173,241 | 0.2211 | 0.8658 |
| 245198874825 | 1.188514 | 0.9659 | 4.7541 | 0.124998 | — | 0.2369 | 0.9478 |
| 248522416815 | 1.246140 | 1.0128 | 4.9846 | 0.124998 | — | 0.2452 | 0.9809 |
| 268278466845 | 1.252033 | 1.0175 | 5.0082 | 0.127402 | 53 | 0.2287 | 0.8975 |
| 268301666235 | 1.151056 | 0.9355 | 4.6043 | 0.124998 | — | 0.2385 | 0.9541 |
| 272107414755 | 1.333101 | 1.0834 | 5.3325 | 0.137498 | 11 | 0.2749 | 0.9997 |
| 276685689855 | 1.232896 | 1.0020 | 4.9317 | 0.124998 | — | 0.2555 | 1.0219 |
| 279940289025 | 1.118611 | 0.9091 | 4.4745 | 0.124998 | — | 0.2206 | 0.8826 |
| 283698852345 | 1.065338 | 0.8658 | 4.2614 | 0.124998 | — | 0.2081 | 0.8326 |
| 286097171205 | 1.145249 | 0.9308 | 4.5811 | 0.125165 | 751 | 0.2296 | 0.9171 |
| 310603066965 | 1.248645 | 1.0148 | 4.9947 | 0.129462 | 29 | 0.2577 | 0.9953 |
| 318555083865 | 1.237545 | 1.0058 | 4.9503 | 0.125115 | 1699,2861 | 0.2396 | 0.9576 |
| 324043115835 | 1.111502 | 0.9033 | 4.4461 | 0.124998 | — | 0.2300 | 0.9201 |
| 326828222265 | 1.091511 | 0.8871 | 4.3661 | 0.124998 | — | 0.2468 | 0.9871 |
| 329689873575 | 1.077368 | 0.8756 | 4.3095 | 0.124998 | — | 0.1896 | 0.7584 |
| 330177453975 | 1.091518 | 0.8871 | 4.3661 | 0.124998 | — | 0.2231 | 0.8924 |
| 348400640355 | 1.155507 | 0.9391 | 4.6221 | 0.124998 | — | 0.2280 | 0.9121 |
| 358248060525 | 1.086106 | 0.8827 | 4.3445 | 0.127081 | 61 | 0.2081 | 0.8189 |
| 388851594825 | 1.301575 | 1.0578 | 5.2064 | 0.124998 | — | 0.2490 | 0.9960 |
| 394921446525 | 1.441614 | 1.1716 | 5.7665 | 0.130680 | 23 | 0.2771 | 1.0604 |
| 395444022615 | 1.113752 | 0.9052 | 4.4551 | 0.124998 | — | 0.1903 | 0.7611 |
| 400335948225 | 1.154691 | 0.9384 | 4.6188 | 0.124998 | — | 0.2320 | 0.9281 |
| 400559553645 | 1.111669 | 0.9035 | 4.4467 | 0.124998 | — | 0.2052 | 0.8209 |
| 405877325685 | 1.042790 | 0.8475 | 4.1712 | 0.135415 | 13 | 0.2126 | 0.7850 |
| 407743631415 | 1.328800 | 1.0799 | 5.3153 | 0.124998 | — | 0.2608 | 1.0434 |
| 412664785635 | 1.194929 | 0.9711 | 4.7798 | 0.126892 | 67 | 0.2535 | 0.9988 |
| 413754763755 | 1.238549 | 1.0066 | 4.9543 | 0.124998 | — | 0.2448 | 0.9791 |
| 415070968695 | 1.129300 | 0.9178 | 4.5173 | 0.126892 | 67 | 0.2180 | 0.8589 |
| 417904177815 | 1.110945 | 0.9029 | 4.4438 | 0.124998 | — | 0.2090 | 0.8361 |
| 427310023155 | 1.210148 | 0.9835 | 4.8407 | 0.124998 | — | 0.2215 | 0.8862 |
| 440608647495 | 1.195887 | 0.9719 | 4.7836 | 0.124998 | — | 0.2457 | 0.9826 |
| 443974131885 | 1.282947 | 1.0427 | 5.1319 | 0.125061 | 1999 | 0.2474 | 0.9893 |
| 454233767205 | 1.312953 | 1.0671 | 5.2519 | 0.124998 | — | 0.2443 | 0.9773 |
| 464473217745 | 1.122133 | 0.9120 | 4.4886 | 0.127081 | 61 | 0.2148 | 0.8453 |
| 481101675435 | 1.177763 | 0.9572 | 4.7111 | 0.108463 | 31,193,409 | 0.1895 | 0.8734 |
| 489486485475 | 1.289732 | 1.0482 | 5.1590 | 0.135415 | 13 | 0.2680 | 0.9895 |
| 494429266245 | 1.086202 | 0.8828 | 4.3449 | 0.127153 | 59 | 0.2133 | 0.8386 |
| 496641334635 | 1.049209 | 0.8527 | 4.1969 | 0.126419 | 89 | 0.2097 | 0.8294 |
| 499957929915 | 1.046606 | 0.8506 | 4.1865 | 0.125523 | 281,1597 | 0.1909 | 0.7606 |
| 504022803825 | 1.221338 | 0.9926 | 4.8854 | 0.124998 | — | 0.2193 | 0.8772 |
| 504662687565 | 1.298216 | 1.0551 | 5.1929 | 0.124998 | — | 0.2575 | 1.0300 |

NO PUBLISHING — vault only. This file is PENDING-AUDIT (canon discipline).

## Appendix C. Independent re-verification pass (2026-07-20, second R3 session)

Fail-closed re-check of this file's load-bearing content by a fresh session, from scratch:

1. **Constants re-derived independently** (scratch script, exact Fractions, not reusing
   FABLE_CENSUS_R3_exact.py): B_F = 20643525/33554432, J_F = 65535/524288,
   ratio = 315/64 = 4.921875, rung-union = 15/16 (1 surviving t mod 16; 16/256 cells) —
   all assertions pass. Independent of, and agreeing with, §1 and VERDICT §8.
2. **Both on-disk scripts replayed** (FABLE_CENSUS_R3_exact.py ~seconds;
   FABLE_CENSUS_R3_mc.py ~2 min, seeded): every Appendix A number reproduced to all
   displayed digits (s_S min/median/mean/max; r_old; r_new; Phi(m) range and 52/111
   count; MC s_joint / R_joint / ratio summary incl. pooled SE 0.0025).
3. **Blast-radius grep closure**: an independent grep (𝔖₂ | ∏λ_p | λ_p | 𝔰_S | 0.615225 |
   0.0157 | c_F over *.md *.lean) returned five files not named in §3's table; each was
   read in context and cleared:
   - AGENT4_CONDITIONAL_RENORMALIZATION.md, AGENT4_CONDITIONAL_TRACE.md — (c)→cleared:
     their c_F = 1 + 1/√2 = 1.707… is an unrelated trace-pipeline constant (pure name
     collision with CONSTANTS §2.4's c_F = 0.8).
   - DECISIVE_SIGNED_LEMMA.md line 306 — (a)-prose: one table row repeating
     RECON_P21_SLACK's "c_F unpriced" status; no new exposure beyond §3's RECON row.
   - MISSION_BRIEF_FINAL_ASSAULT.md line 9 — (a)-prose (historical brief): "𝔖₂(N) ≥ c > 0
     … already established" is a consumer-floor claim; in corrected joint semantics it is
     now genuinely sealed by FABLE_CENSUS_R2 §4 (its parenthetical "single primes cannot
     cover all pairs" is exactly the no-cover ⟺ floor mechanism). Annotate at the next
     canon maintenance pass; not load-bearing.
   - SOL2_EXPONENT_FLOOR_PIPELINE_CONJUGACY.md — (b)/(a)-instantiation→cleared: post-defect
     file, already joint-aware; its (22)–(24) Chebyshev chain is hypothesis-parameterized
     and itself states "the banked product-census floors do not supply that premise".
   **ESCALATION CHECK re-confirmed: still no affected display outside the consumer
   mean-floor layer.**
4. Status of the R-siblings at this pass: FABLE_CENSUS_R2.md on disk (floor positivity
   SEALED, Summit-2 re-check EXECUTED — subsumes this file's §4 annotation caveat text
   "pending the Summit-2 … re-check", which should on application be read per R2 §3);
   FABLE_CENSUS_R1.md not yet on disk — the §4 blocks' forward references stand.
