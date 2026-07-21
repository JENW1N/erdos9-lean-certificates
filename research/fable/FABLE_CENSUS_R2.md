# FABLE_CENSUS_R2 — TASK R2: floor positivity + the covering-side input
(2026-07-18, night. §77 repair of the S2-1/§70 shared consumer defect, task R2 of the
joint-census repair ordered by FABLE_S21_A3 §4.3(iv)/hand-off 2 and FABLE_S21_VERDICT §6.2.
Inputs read at display level this session: FABLE_S21_A3.md (full), FABLE_S21_VERDICT.md
(full), ERDOS9_NEW_CANON.md §§1–2, §5–6, MATH_NOTES §34 (full) + §24, FUNNEL_ORBIT_THEOREM.md
§§3–5, AUDIT_FUNNEL.md B1–B2, PAIR_GLOBAL_MINIMUM_CONSEQUENCE.md (Thm 1–2),
VETERANS_288_STATUS.md §§1–2, §6, PAIR576_CLOSURE.md (full), AUDIT_PAIR576.md (full),
D576_ENGINE_PREP.md §1, CONSTANTS_KAPPA_CF.md §2 pool line, SOL2_JOINT_CENSUS_REPAIR_AUDIT.md
§§0–2. Machine verification (scratchpad, exact integer/rational arithmetic throughout):
r2_nc2sp_rederive.py (from-scratch re-derivation of the §34 certificate),
r2_fermat_floor_enum.py (exact 65535×256 joint-census enumeration), replay of the banked
d576_verify.py (exit 0, integers match AUDIT_PAIR576). Grades fail-closed. Workspace
READ-ONLY except this file + scratchpad. NO PUBLISHING — vault only.)

## 0. VERDICT UP FRONT

**All three R2 sub-tasks close. Floor positivity is SEALED for the census consumer,
unconditionally, with three independent margins — and the Summit-2 pendency that
A3/VERDICT carried is ALREADY DISCHARGED in the workspace (post-canon files of Jul 14,
adversarially audited) plus the display-by-display re-check executed here.**

1. **The certificate covers div 1536 as claimed — re-derived from scratch, exact match.**
   MATH_NOTES §34's dark-prime capacity ledger was rebuilt independently (pool assembly
   from Φ_d(2) factorizations verified by exact multiplication + primality + order checks;
   trial division of the two dark cofactors re-executed): Σ_known zMax = **176380**, dark
   capacity = **5760**, total 182140 < 184320 = W·L, margin **2180** — all four banked
   numbers reproduced exactly (§1). New sharpening for THIS consumer: if S is drawn from
   the known pool (it is — §2), the dark ledger is not even needed; margin **7940**, and
   for the recommended S the margin is **14472**. No extension of any kind is required:
   the div-576 (36-shape) scope is NOT needed by the census consumer, and it is in any
   case now closed too (§3).
2. **Summit-2 definitional re-check: EXECUTED — the veterans' object ≡ Def NC2ᵖ under the
   diagonal-INCLUSIVE reading, which is simultaneously (a) the definition as literally
   written in FUNNEL_ORBIT_THEOREM, (b) the form F4 consumes, and (c) exactly the form the
   census consumer needs** (§3; comparison table display-by-display). Moreover the canon
   is STALE here: PAIR576_CLOSURE.md (Jul 14, 00:53) + AUDIT_PAIR576.md (CONFIRMED,
   adversarial, independent reimplementation) close D = 576, and
   PAIR_GLOBAL_MINIMUM_CONSEQUENCE now proves D ≥ 672 (Jul 14, 14:39) — **NC2ᵖ(div 576)
   is COMPLETE and unconditional**; Summit 2 as scoped in canon §2 is FINISHED. I replayed
   d576_verify.py this session: exit 0, every printed integer matches the audit (§3.3).
   One residual disambiguation is owed in the FUNNEL taxonomy (AUDIT_FUNNEL B1(ii)),
   annotation block in §5.
3. **The implication chain "corrected census + NC2ˢᵖ ⟹ fat-class floor > 0" is stated and
   proved in §4**, with the quantitative floors: uniform floor 𝒥_S(c) ≥ D_S⁻² ∏_{p∈S} p/(p−1)
   > 1/1536² for every admissible S and EVERY class c; for the four-Fermat block the exact
   minimum is **min_c 𝒥_{S_F}(c) = 65535/524288 = 0.1249980...**, attained UNIQUELY at the
   fingerprint class 65535 | c (exact 65535-class × 256-cell enumeration, §2.2 — this also
   re-confirms A3's 0.124998 vs banked 0.615225, ratio 4.9219, and the exact-marginal
   identity E_c[𝒥] = 1).

Net for the §77 mission: R2's structural input is now UNCONDITIONAL AND AUDIT-GRADE
SEALED; what remains of the shared gap is R1's mechanical recount ((τ,ε,δ), fat-class
floor value, Cor C residuals) on the corrected joint census — no covering-side pendency
survives.

---

## 1. The covering-side input, verified from scratch [NUMERICAL-exact + PROVED]

### 1.1 What was re-derived

**Claim (MATH_NOTES §34, = NC2ˢᵖ(div 1536), the (I6) input of FUNNEL §3):** no level-2
covering system (singles + all pair cells) exists over ANY finite set of odd primes whose
orders divide 1536 — dark primes included.

Re-derivation (r2_nc2sp_rederive.py, exact integers, no floats):
- **Pool assembly from first principles**: Φ_d(2) computed by the Möbius product for all
  20 divisors d | 1536; intrinsic factor stripped (only 3 at d = 6); honest trial division
  by all q ≡ 1 (mod d), q ≤ 2·10⁶ (this independently FOUND 193, 22253377, 769, 641,
  274177, 1238926361552897, …); the remaining large factors entered from factor tables and
  VERIFIED exactly (isprime + exact division + ord_q(2) = d). Result: the same 23-prime
  known pool, and residual composite cofactors ONLY at d = 768 (256 bits) and d = 1536
  (512 bits), every prime factor > 2·10⁶ — hence ≤ 12 resp. ≤ 24 dark primes (log bound,
  multiplicity-safe). All matches §34.
- **zMax re-computed per prime** (max over ONE target of coverable weighted mass; families
  f ∈ {1, 3, 5, 9, 17, 33, 65, 257}, weights (46, 32, 15, 5, 7, 3, 9, 3), 129 weight 0;
  q | f ⟹ target 0 covers the whole family, L cells; q ∤ f ⟹ L/d cells iff f, n share a
  ⟨2⟩-coset). Full table reproduced; Σ_known zMax = **176380** exactly.
- **Dark capacity**: 12·(W·L/768) + 24·(W·L/1536) = 2880 + 2880 = **5760** exactly.
- **Ledger**: 176380 + 5760 = 182140 < 184320 = 120·1536. **Margin 2180.** ∎ (exact match
  to §34 on every number).

Soundness of the union-bound step re-checked: in any cover every weighted cell is covered
by ≥ 1 row, so total demanded mass ≤ Σ_rows (mass that row can cover at its single best
target) — one residue per prime, matching the consumer's one-residue-per-prime systems.

### 1.2 Two sharpenings specific to the census consumer

- **Sub-pool monotonicity (used below):** dropping rows only lowers the left side, so the
  refutation applies verbatim to EVERY S ⊆ (div-1536 pool), known or dark.
- **Known-pool margin:** the census consumer CHOOSES S from explicitly known primes, so
  the dark ledger is not load-bearing for it: Σ_{q∈S} zMax(q) ≤ 176380 < 184320, margin
  **7940**. For the recommended S₁₅₃₆ of §2.1, Σ zMax = 169848, margin **14472**.

## 2. Fixing S in the div-1536 sealed scope [the consumer's choice]

### 2.1 The admissible pool and the recommended S

The banked CONSTANTS §2 pool S = {odd p ≤ 3000} (429 primes) is NOT inside the sealed
scope (it contains orders ∤ 1536, e.g. 11, 23, 683). Its admissible sub-pool is exactly
12 primes (enumerated, ord_p(2) computed directly):

    S₁₅₃₆ := {3, 5, 7, 13, 17, 97, 193, 241, 257, 641, 673, 769}
    orders  (2, 4, 3, 12, 8, 48, 96, 24, 16, 64, 48, 384),   D_S = lcm = 384.

Properties: (i) contains the whole correlated Fermat block {3, 5, 17, 257} (orders
2 | 4 | 8 | 16, the maximally nested chain that produced the defect) AND every other
nesting inside the pool; (ii) S₁₅₃₆ ⊆ known pool, so §1.2's margin-7940/14472 form
applies — floor positivity for S₁₅₃₆ is unconditional with no dark-prime caveat;
(iii) the remaining 417 banked primes go to the out-prime variance V_out exactly as
A3 §4.3(v) prescribes (mechanism unchanged; only the in-factor aggregate changes).
Any enlargement of S within {ord | 1536} (e.g. adding 65537, 6700417, 22253377,
274177, …) stays sealed by the same certificate; enlargement PAST the scope (orders
divisible by 9 or by an odd prime > 3) is not needed and not certified at lcm-mixed
scopes — do not mix the div-576 and div-1536 scopes in one S (lcm = 4608 has no
certificate).

### 2.2 The Fermat block, enumerated exactly [the finite rung structure, as ordered]

r2_fermat_floor_enum.py enumerates ALL 65535 classes c mod 3·5·17·257 against all 256
cells (u, w) mod 16, exact rationals:

- **min_c 𝒥_{S_F}(c) = (16/256)·∏p/(p−1) = 65535/524288 = 0.1249980926...** — attained
  at exactly ONE class: the fingerprint class 65535 | c. (A3 §4.1's "true factor
  0.124998" re-confirmed as the exact rational 65535/524288; banked ∏σ_p(0) = 0.615225,
  ratio 4.9219.)
- Next-lowest classes: 31/256-survivor classes (16 of them, 𝒥 = 0.2422), then 240
  classes at 32/256 (𝒥 = 0.2500) — the v₂-stratified fine structure R1's
  mixture-Chernoff should reproduce.
- **E_c[𝒥_{S_F}] = 1 exactly** (the exact-marginal identity — the mechanism by which the
  defect stayed invisible to all first-moment checks — verified again).
- **Floor positivity for S_F is PROVED BY ENUMERATION alone**: min survivors 16/256 > 0.
  (For the full S₁₅₃₆ the class space is ~3.5·10²¹ — enumeration is impossible, and the
  certificate of §1 is exactly what replaces it. The two mechanisms agree where both
  apply: at S_F the certificate demands < the trivially-satisfied bound, and enumeration
  gives the sharp constant.)

## 3. The Summit-2 definitional re-check [EXECUTED — and the summit itself is closed]

### 3.1 The two definitions, display-by-display

**FUNNEL_ORBIT_THEOREM Def NC2ᵖ(𝒟)** (line ~205): "No finite set Q of odd primes with
ord_q(2) ∈ 𝒟 for all q ∈ Q admits residues (n_q) covering all pair cells: ∃(ξ, χ) with
2^ξ + 2^χ ≢ n_q (mod q) for every q ∈ Q." — (ξ, χ) unrestricted, so as WRITTEN the
diagonal ξ = χ is included (AUDIT_FUNNEL B1(ii) observation).

**Veterans' object** (PAIR_GLOBAL_MINIMUM_CONSEQUENCE Thm 1 + PAIR576_CLOSURE Step 0):
odd M, radical, rows = distinct primes q | 2^D − 1 with EXACT order dividing D = lcm d_q,
one target a_q per row; demand = the unordered exponent square C = {(x, y) : 0 ≤ x ≤ y < D}
**diagonal included** ("Cells: … diagonal included — Def NC2ᵖ", PAIR576_CLOSURE; "The
diagonal needs nonzero rows", KEYSTONE Thm 1 proof); cover relation: q covers (x, y) iff
2^x + 2^y ≡ a_q (mod q), values depending on exponents mod d_q only.

| display item | veterans | Def NC2ᵖ as written | census-consumer floor object | equivalence |
|---|---|---|---|---|
| cell set | unordered, 0 ≤ x ≤ y < D, WITH diagonal | (ξ,χ) ∈ ℤ² unrestricted (WITH diagonal) | ordered (u,w) ∈ (ℤ/D_S)², WITH diagonal | ≡ : 2^ξ+2^χ symmetric + periodic mod d_q, so the three demands coincide |
| pool | complete exact-order pool at period D | arbitrary finite Q, ord ∈ 𝒟 | chosen S, ord \| 1536 | complete-pool impossibility ⟹ arbitrary-Q impossibility (a Q-cover extends to the complete pool; added rows only add coverage; cells depend on exponents mod lcm only) |
| residues | one target a_q per row | one n_q per prime | n_p = c mod p (CRT-consistent sub-family) | consumer systems ⊂ NC2 systems; impossibility inherits |
| cover relation | q \| a_q − 2^x − 2^y | identical | p \| c − 2^u − 2^w | identical |
| scope | every divisor period D of 576 (D ≤ 287 by the ≤ 671 scan/KEYSTONE, 288, 576) | 𝒟 = div 576 | 𝒟 = div 1536 (different scope, §1's certificate) | both scopes sealed in the diagonal-inclusive form |

**Verdict: the veterans' pair-cover object ≡ Def NC2ᵖ under the diagonal-inclusive
reading — the reading that is (a) literally written in FUNNEL, (b) consumed by F4 (F3
supplies the diagonal-inclusive cover, AUDIT_FUNNEL B1), and (c) needed by the census
consumer (§4: the (u,w) grid includes u ≡ w cells, which carry Θ(Ā²/D) genuine pairs
a ≠ b, a ≡ b mod D — the orbit diagonal is NOT the a = b diagonal and is legitimate
positive mass).** The transfer VETERANS_288_STATUS §1 records is confirmed independently
here; AUDIT_PAIR576's Lane on definitional match ("diagonal included, one residue per
prime, anchors untouched, all separations, complete pool") concurs.

**Residual flag (owed to the taxonomy, not to the mathematics):** the STRICT pure-pair
statement (ξ ≠ χ AND excluding family-1 values) is a different, stronger statement; at
div 1536 it is genuinely OPEN (the §34 certificate puts weight 46 on the singles family:
74·1536 = 113664 < 182140 without it). Neither F4 nor the census consumer consumes the
strict form. FUNNEL's "NC2ᵖ(div 1536) is OPEN" line is true ONLY under the strict
reading and contradicts its own written definition — AUDIT_FUNNEL B1(ii)'s
disambiguation is still owed. Annotation block in §5.

### 3.2 Summit 2 is CLOSED (canon is stale)

Post-canon files, both adversarially audited:
- **PAIR576_CLOSURE.md** (Jul 14 00:53): no pure-pair (diagonal-inclusive) covering
  system at D = 576, complete 31-row pool, unconditional (c₃ forced zero, miss ≥ 4512;
  five Fermat-normalized branches all killed by the zero-fiber reduction, margins
  7052/5078/3375/2354/1230).
- **AUDIT_PAIR576.md** (Jul 14 01:03): **CONFIRMED** — verifier replayed twice, every
  integer independently reimplemented, definitional match to Def NC2ᵖ exact, all six
  attack lanes closed.
- **PAIR_GLOBAL_MINIMUM_CONSEQUENCE.md** (updated Jul 14 14:39): minimal period now
  **D ≥ 672** (every 2 ≤ D ≤ 671 excluded by named certificates — subsumes the canon's
  D ≥ 288 line).

Hence **NC2ᵖ(div 576) [diagonal-inclusive] is COMPLETE and unconditional**: every
D | 576 is an excluded period (D ≤ 671 scan covers all of them except 576 itself, which
PAIR576_CLOSURE kills; the 288 entry inside the scan is the veterans' branch-defect
closure, complete pool per D576_ENGINE_PREP §4). Canon §2 (Summit 2 "in flight"), §5
("div 576 NAMED GAP"), §6.1, and A3/VERDICT's "pending the Summit-2 re-check" are all
STALE in the favorable direction.

### 3.3 This session's replay [fail-closed diligence]

`d576_verify.py` replayed (fresh process, ~12 s): exit 0; Step 0 pool complete (31
rows); Step 1 c₃ = 0 forced (miss 4512); Step 2 domains {0} ∪ ⟨2⟩_q; Step 3 all five
branch margins 7052/5078/3375/2354/1230 — byte-level agreement with AUDIT_PAIR576's
Lane 2 log. (Script verified write-free before running; workspace untouched.)

## 4. The floor-positivity implication chain [PROVED; the R2 deliverable]

**Setting.** Fix S with ord_p(2) | 1536 for every p ∈ S (recommended: S₁₅₃₆, §2.1);
D_S := lcm_{p∈S} ord_p(2) (| 1536). For odd c define the S-truncated joint census

    𝒥_S(c) := D_S⁻² · Σ_{(u,w) ∈ (ℤ/D_S)²} ∏_{p∈S} (p/(p−1)) · 1[p ∤ c − 2^u − 2^w],

the object that replaces ∏_{p∈S} σ_p in CONSTANTS §2.1's E_N[M | c] (SOL2 (0.1); A3
§4.3's 𝔖₂^{joint} restricted to S).

**Step 1 (certificate).** Σ_{p∈S} zMax(p) ≤ 176380 < 184320 = W·L for S ⊆ known pool
(≤ 182140 for arbitrary div-1536 S, dark primes included) — §1, re-derived exactly.

**Step 2 (no cover ⟹ no zero class).** Suppose 𝒥_S(c) = 0 for some c: every cell
(u, w) ∈ (ℤ/D_S)² has some p ∈ S with p | c − 2^u − 2^w. Since d_p | D_S | 1536, the
system {p, c mod p}_{p∈S} then covers every cell of the L = 1536 grid, in particular
every weighted-family cell of §1's demand (families f = 1 (the diagonal u = w, value
2^{u+1}·1), 3, 5, 9, 17, 33, 65, 257 = separations 0–8 minus the weight-0 sep-7): total
weighted mass W·L = 184320, each unit covered by some row at its single target c mod p.
Union bound: 184320 ≤ Σ_{p∈S} zMax(p) ≤ 176380. Contradiction. ∎
(This is exactly NC2ˢᵖ(div 1536) specialized to CRT-consistent residue systems; the
specialization only shrinks the system class, preserving impossibility.)

**Step 3 (quantitative floor, uniform in c).** At least one of the D_S² cells survives
all of S, and every surviving cell carries weight ∏_{p∈S} p/(p−1) > 1:

    𝒥_S(c) ≥ D_S⁻² · ∏_{p∈S} p/(p−1) > D_S⁻² ≥ 1536⁻² > 4.23·10⁻⁷    for EVERY odd c.

For S = S₁₅₃₆: D_S = 384, so 𝒥 ≥ 384⁻²·∏ = 6.8·10⁻⁶ crude; the sharp per-class values
are a finite v₂-stratified computation (R1). For the Fermat block the sharp value is
exact: min_c 𝒥_{S_F}(c) = 65535/524288 = 0.124998, unique argmin = fingerprint class
(§2.2).

**Step 4 (consumer).** With the corrected display M(N) = Ā²·𝔖₂^{joint,(P)}(N)·(1+o(1))
(R1 tasks (i)–(ii); Ā_ε on the restricted grid — both grids identically, A3 §2/§4.1)
whose S-truncated conditional mean is E_N[M | c] = Ā²·λ₂(c)·𝒥_S(c)·(1+o(1)) and whose
out-prime fluctuation V_out keeps the banked mechanism (A3 §4.3(v)),

    corrected census  +  NC2ˢᵖ(div 1536)   ⟹   min_{c odd} E_N[M | c]/Ā² ≥ 2·D_S⁻² > 0,

i.e. **the fat-class floor is positive: no residue class is census-annihilated**. The
τ-threshold consumer (Theorem B, definitional 𝔰 — unaffected by the defect) can therefore
be re-run with any τ below the R1-recomputed fat-class value; floor POSITIVITY (this
task) is unconditional and sealed, floor MAGNITUDE ((τ, ε, δ), c_F, δ_total, Cor C
residuals) is R1/C5 bookkeeping on 𝒥_{S₁₅₃₆}. Both §70's full-grid consumer and the
RED-ε restricted consumer take this chain verbatim (the restriction is census-neutral,
A3 §§1–3; SOL2 (1.1) makes it a rotation).

**What Step 4 does NOT claim:** no Θ(1) lower bound on 𝒥 over ALL classes is asserted
(the certificate gives D_S⁻²; the Θ(1) fat-class values come from R1's stratified
recount, with the Fermat factor exactly 65535/524288 at the thinnest class); and no
statement about the strict pure-pair form is used anywhere.

## 5. Hand-offs + ready-to-apply annotation blocks [do NOT edit banked files; blocks
## staged here for the next canon maintenance pass]

**(a) ERDOS9_NEW_CANON §2 Summit 2 + §5 + §6.1** — replace "in flight"/"NAMED GAP" with:
> SUMMIT 2: CLOSED (2026-07-14). PAIR576_CLOSURE.md + AUDIT_PAIR576 (CONFIRMED):
> no pure-pair cover at D = 576, complete pool, unconditional; with the D ≤ 671
> exclusion scan (PAIR_GLOBAL_MINIMUM_CONSEQUENCE Thm 2, now D ≥ 672) and the D = 288
> branch-defect closure, NC2ᵖ(div 576) [diagonal-inclusive] is COMPLETE. The
> definitional transfer veterans ≡ NC2ᵖ is checked (VETERANS_288_STATUS §1;
> AUDIT_PAIR576; FABLE_CENSUS_R2 §3.1, display-by-display). Structural pincer at full
> historic scope: (INV-E₁)[div 576 ∪ div 1536 arms] per F4.

**(b) FUNNEL_ORBIT_THEOREM taxonomy (AUDIT_FUNNEL B1(ii) discharge)** — after Def NC2ᵖ:
> Disambiguation: as written, (ξ, χ) is unrestricted and the diagonal is included; in
> this diagonal-inclusive sense §34's certificate PROVES NC2ᵖ(div 1536) and
> PAIR576_CLOSURE proves NC2ᵖ(div 576). The STRICT pure-pair variant (ξ ≠ χ, excluding
> family-1 values) remains OPEN at div 1536 and is consumed by nothing in the workspace
> (F4 consumes the diagonal-inclusive form via F3; the census consumer's floor,
> FABLE_CENSUS_R2 §4, likewise).

**(c) The census-repair citation line (for B1 §5.2 / CONSTANTS §2 / E9-CONC corrected
displays, R1's write-out)**:
> Floor positivity of 𝔖₂^{joint} on S ⊆ {p : ord_p(2) | 1536}: FABLE_CENSUS_R2 §4
> (NC2ˢᵖ(div 1536) re-derived, margins 2180/7940/14472; uniform floor 2·D_S⁻²; exact
> Fermat-block minimum 65535/524288 at the fingerprint class, unique).

**Open items left for others:** R1 (v₂-stratified mixture-Chernoff recount on S₁₅₃₆;
(τ, ε, δ), c_F, δ_total; Cor C ×4.92 residual rerun) — no covering-side blocker remains.
Lean debts: §34 ledger + d576_verify certificates queued on the FarkasN engine (canon
§5), unchanged by this session. Scoping note honored: no new SAT/enumeration jobs were
run beyond the ~12 s banked-verifier replay and the 16.8M-cell exact Fermat enumeration
(~1 min); the D = 576 closure needed NO new work — it already existed, audited.

NO PUBLISHING — vault only. This file is PENDING-AUDIT (canon discipline).

## 6. Independent re-verification log (2026-07-20 session, fresh scripts)

The §1–§4 claims were re-verified by a second session with NEW scratchpad scripts
(r2v_ledger.py, r2v_fermat.py — the 07-18 scripts no longer exist), exact
integer/rational arithmetic throughout, fail-closed asserts. Results:

- **Ledger, from scratch** (pool assembly via Möbius-product Φ_d(2), intrinsic strip at
  d = 6 only, trial division q ≡ 1 (mod d) ≤ 2·10⁶, KNOWN_LARGE = the F₇/F₈ factor-table
  entries admitted only after isprime + exact division + ord_q(2) = d): the same 23-prime
  known pool; residual composites ONLY at d = 768 (256 bits, ≤ 12 dark) and d = 1536
  (512 bits, ≤ 24 dark); Σ_known zMax = **176380**; dark capacity **5760**;
  182140 < 184320; margins **2180 / 7940 (known pool) / 14472 (S₁₅₃₆)** — all exact.
- **S₁₅₃₆**: the odd p ≤ 3000 with ord_p(2) | 1536 are exactly the 12 listed in §2.1 with
  the listed orders; D_S = 384. Σ zMax(S₁₅₃₆) = 169848.
- **Fermat block, exact re-enumeration** (65535 classes × 256 cells, Fraction arithmetic):
  min survivors 16/256, **unique** argmin = fingerprint class 65535 | c;
  min 𝒥 = **65535/524288 = 0.1249980926…**; histogram head (16,1), (31,16), (32,240) as
  §2.2; E_c[𝒥] = 1 **exact**; banked ∏σ_p(0) = 0.615225; ratio exactly 315/64 = 4.921875.
- **d576_verify.py replayed** (verified write-free, run from scratchpad cwd): exit 0;
  pool 31 rows complete; c₃ = 0 forced (miss 4512); five branch margins
  7052/5078/3375/2354/1230 — byte-level agreement with §3.3 and AUDIT_PAIR576 Lane 2.
- **Displays re-read**: FUNNEL Def NC2ᵖ (line 205, (ξ,χ) unrestricted — diagonal-inclusive
  as written; line 226's "OPEN" is the strict pure-pair reading, per §3.1's flag);
  AUDIT_PAIR576 Lane 6 (definitional match CONFIRMED); PAIR576_CLOSURE line 43 (diagonal
  included); VETERANS_288_STATUS §1 (transfer clean, diagonal included);
  PAIR_GLOBAL_MINIMUM_CONSEQUENCE Thm 2 (D ≥ 672, every 2 ≤ D ≤ 671 excluded).

No discrepancy of any size was found. R2's verdict stands: floor positivity for the census
consumer is unconditional and sealed; the Summit-2 definitional re-check is executed and
clean under the diagonal-inclusive reading; the implication chain of §4 is intact.

**Third-generation check (2026-07-20, 22:15, fresh scripts fable_r2w_ledger.py /
fable_r2w_fermat.py, written from the §34 statement alone):** pool assembled by direct
ord-scan of all odd q ≤ 2·10⁶ (not by per-divisor trial division — an independent route);
KNOWN_LARGE admitted only after isprime + exact division + ord check; residual composites
again ONLY at d = 768 (256 bits, ≤ 12) and d = 1536 (512 bits, ≤ 24). Same 23-prime pool;
per-prime zMax table computed from the family/coset semantics and printed in full;
Σ_known = 176380, dark 5760, 182140 < 184320, margins 2180/7940/14472; S₁₅₃₆ = the 12
listed primes, D_S = 384, Σ zMax = 169848. Fermat block re-enumerated by per-prime kill
bitmasks (third distinct implementation): histogram head (16,1),(31,16),(32,240); unique
argmin = fingerprint class; min 𝒥 = 65535/524288; E_c[𝒥] = 1 exact; ratio exactly 315/64.
d576_verify.py replayed: exit 0, margins 7052/5078/3375/2354/1230. FUNNEL line 205/217-226,
PAIR576_CLOSURE line 43, AUDIT_PAIR576 Lane 6, VETERANS_288_STATUS §1,
PAIR_GLOBAL_MINIMUM_CONSEQUENCE (D ≥ 672) re-read at source: all as quoted in §3. Zero
discrepancies across all three generations of verification.
