# FABLE_B2_CONSTANT_AUDIT — AUDIT T4+T5: the E1-ERRATUM VERIFIED (m⁵ witnesses PROVED; one sub-erratum: w2's displayed eigenvalue REFUTED-as-displayed, corrected here, conclusion intact); CONTAMINATION SWEEP CLEAN on all banked objects (one ledger sentence in §117 needs a scope repair — text supplied); E1-ERR formal text + corrected E1 paragraph; **THE CONSTANT-MATCHING ROUTE: REFUTED-AS-NAIVE** (the fixed sieve constant κ ≥ 2 (parity) survives every W_ℓ; W-absorption fixes ONLY the model side — that half PROVED sound and bankable); STRIKE SPEC issued (EX-1 one-sided averaged excess; honest class Goldbach-hard, with two CITED-reachable sub-strikes and one PROVED-track lemma)

(2026-07-21, session b3ba2db7. Auditor: Fable 5, fail-closed, §94 discipline.
Sources read IN FULL: FABLE_BATCH2_TRIAGE.md (the vaulted digest — the audited
object), MATH_NOTES §117/§105/§108/§120, FABLE_B1MJ_VERDICT.md (CB-35..42),
FABLE_B1MJ_EXCHANGE_AUDIT.md. Sibling deliverables sighted for lane hygiene only
(FABLE_B2_D1_AUDIT.md, FABLE_B2_D2_AUDIT.md — T1/T2 lanes; no overlap claimed).
Numeric certificate: `b2_erratum_check.py` (session scratchpad; vault copy
`FABLE_B2_CONSTANT_AUDIT_check.py`) — 19/19 PASS, exit 0: exact-integer census
identities, brute-force D₂ evaluations, eigenfunction application on J(14,7) and
J(10,4), Fraction-exact model algebra. Grades PROVED / CITED / CONDITIONAL /
GAP / REFUTED. Dial-free front. Vault only.)

Setup of record (CB-42, no drift): m = d−2, free exponents a ∈ {1,…,m};
ι_d(x) = 2^{d−1}+1+Σ_{a∈supp(x)}2^a bijects onto the odd integers of
[2^{d−1}+1, 2^d−1]; X = 2^d, 2^{−m} = 4/X; ν = (log ι)/2·1_prime,
β_W = (W/φW)1_{(ι,W)=1}, g = ν−β; E|g|² := 2^{−m}Σ|g|² ≪_W m (F-NORM);
central window K_m: |k+2−m/2| ≤ L_m, L_m = √(η₀ m log m), η₀ ≤ 0.17.
D₂ = 2^{−m}Σ_{k∈K_m}Σ_{(x,x′) two-exchange ordered} g(x)g(x′), weight 1,
shifts h = 2^a+2^b−2^c−2^d; Q_m = ordered pairs of disjoint 2-subsets,
|Q_m| = C(m,2)C(m−2,2) ≍ m⁴/4; S₂(h) = 2C₂Π_{p|h,p>2}(p−1)/(p−2).

---

## PART A — T4: THE E1-ERRATUM

## §1. The m⁵ witnesses — VERIFIED (w1 PROVED; w2 conclusion PROVED, displayed eigenvalue corrected)

**(w1) Constant field f ≡ √m — PROVED exactly as displayed.**
- *Count of exchanges per point*: for x ∈ V_k the ordered two-exchange
  out-neighbors are x′ = x−e_c−e_d+e_a+e_b, {c,d} ⊂ supp(x), {a,b} ⊂ supp(x)ᶜ:
  exactly C(k,2)C(m−k,2) per point (certificate C1: enumerated 270 at (14,4),
  441 at (14,7); layer total C(m,k)C(k,2)C(m−k,2) enumerated at (14,7); the
  ordered-pair census identity C(m,k+2)C(k+2,2)² = C(m,k)[C(m−k,2) +
  k(m−k)(m−k−1) + C(k,2)C(m−k,2)] exact for all m ≤ 30, all k — consistent
  with CB-42's entry-exhaustive Gram census).
- *Value*: f(x)f(x′) = m on every pair, so D₂[f] = m·2^{−m}Σ_{k∈K_m}
  C(m,k)C(k,2)C(m−k,2) — the display is EXACT (certificate C2: brute-force
  pair enumeration = formula at m = 14, value 3269.14…; Fraction-exact).
- *Binomial-mass step*: 2^{−m}Σ_{k∈K_m}C(m,k) → 1 — PROVED via Hoeffding:
  the complement mass is ≤ 2exp(−2(L_m−2)²/m) = 2m^{−2η₀(1+o(1))} → 0 (the ±2
  window offset is absorbed). Certified numerically: mass = 0.598 (m = 14),
  0.953 (500), 0.976 (2000), 0.990 (20000); the Hoeffding bound holds at every
  probe (C3).
- *Central factor*: on K_m, k(m−k) = (m²/4)(1+O(η₀ log m/m)), so
  C(k,2)C(m−k,2) = (m⁴/64)(1+o(1)) uniformly on the window (C6: ratio range
  [0.9983, 0.9996] at m = 10⁴), and it is ≤ (m⁴/64)(1+O(1/m)) on ALL layers.
  Hence **D₂[f] = (1+o(1))·m⁵/64** (C7: ratio 0.389 at m = 14 — finite-size,
  dominated by window mass — climbing to 0.990 at m = 2·10⁴).
- *Constraint compliance*: E|f|² = m exactly — f saturates the displayed L²
  input (F-NORM budget) without any other property. So NO argument consuming
  only {2^{−m}Σ|g|² ≪_W m} + per-shift Cauchy–Schwarz can bound D₂ below
  ≍ m⁵: the m⁵ ceiling is ATTAINED. **Grade: PROVED.**

**The per-shift-CS chain it kills, stated exactly**: per ordered Q ∈ Q_m,
|2^{−m}Σ_x g(x)g(x+h_Q)| ≤ E|g|² ≪_W m by CS; |Q_m| ≍ m⁴/4 shifts give
D₂ ≪_W m⁵ — and w1 shows this is sharp. For D₁ the same chain gives
(m−k−1)-weight × ≍ m² shifts × per-shift m = O_W(m⁴): E1's sentence was TRUE
for D₁, FALSE for D₂ — exactly the triage's verdict. **CONFIRMED.**

**(w2) Layer eigenfunction — conclusion PROVED, displayed eigenvalue
REFUTED-as-displayed.** The two-exchange operator on layer V_k is the
distance-2 adjacency A₂ of the Johnson scheme J(m,k). Re-derivation
(Eberlein polynomial, degree j = 1, where C(j,2) = 0):

>  **E₂(1) = C(k−1,2)·C(m−k−1,2) − (k−1)(m−k−1)**,

certified by APPLYING A₂ to explicit degree-1 harmonics (φ ⊥ 1, g(x) =
Σ_{i∈supp(x)}φ_i): A₂g = E₂(1)g pointwise-exactly on all of J(14,7)
(E₂(1) = 189) and J(10,4) (E₂(1) = 15) (C4). Cross-check against the banked
Gram package: λ_{m,k,1} − C(m−k,2) − (m−k−1)E₁(1) = E₂(1) with
E₁(1) = (k−1)(m−k−1)−1, exact integers for all m ≤ 16, all k (C5) — the
corrected eigenvalue is CONSISTENT with CB-35/CB-42 (as it must be:
I_kᵀI_k = C(m−k,2)·Id + (m−k−1)A₁ + A₂).
- The DISPLAYED formula λ_k = C(k,2)C(m−k,2)(1−2(k−2)/(m−k)) gives −189 at
  (14,7) (sign flip at the symmetric point) and 30 at (10,4) (≠ ±15):
  **REFUTED-as-displayed** (window slip, reproduced faithfully by the digest).
- The WITNESS survives with the corrected value: centrally E₂(1) =
  (1+o(1))m⁴/64 > 0; a single-layer j = 1 field scaled to E|g|² = m has
  D₂ = m·E₂(1) — certified EXACTLY at (14,7): D₂ = 14·189 = 2646 (C4) — i.e.
  **Θ(m⁵), same conclusion, now with the correct constant and sign** (the
  corrected w2 is a positive-sign witness like w1; for refuting an upper-bound
  proof only |D₂| ≍ m⁵ under the L² constraint matters, which both give).

**T4 arithmetic verdict: the erratum is CORRECT — literal per-shift CS from
the displayed inputs yields O_W(m⁵), not O_W(m⁴), and m⁵ is attained. The
corrected room ladder [CS-trivial m⁵ → sieve-critical m⁴ (T2, sibling-audited)
→ target o(m⁴) nested → diagonal floor m³] is the ladder of record.**

## §2. CONTAMINATION SWEEP — banked objects CLEAN; one ledger sentence needs a scope repair

Swept IN FULL with targeted greps on top: §117 (incl. CB-35..42 restatements),
FABLE_B1MJ_VERDICT.md, FABLE_B1MJ_EXCHANGE_AUDIT.md, FABLE_BATCH1_TRIAGE
PART B references, §120. Question: does ANY banked object assert or consume
"D₂ = O(m⁴) trivially/by CS"?

**NO — the audited chain asserts the OPPOSITE, in four load-bearing places:**
| Location | Verbatim content | Verdict |
|---|---|---|
| EXCHANGE_AUDIT §0/§5.2 | "D₁ is trivially O(m⁴) …; D₂ is the m⁵ → o(m⁴) core"; "D₂ ≪ C(k,2)C(m−k,2)E|g|² = O_W(m⁵)" | CORRECT ladder, pre-dates the erratum |
| EXCHANGE_AUDIT §4(a) | "trivial CS cap on D₂ is C(k,2)C(m−k,2)E|g|² ≍ m⁵/64" | CORRECT — w1's exact constant |
| VERDICT §3(b) (= the CB-42 frontier block) | "D₂ is the O_W(m⁵) core (needs average correlation o(1/m) over the 4-power family)" | CORRECT |
| VERDICT §3(e) | "deep bulk retains capacity to the ≍ m⁵ trivial cap" | CORRECT |

- **CB-42**: contains census + shifts + D₀ = O_W(m³) + the nested equivalence
  ONLY — no D₂-ceiling attribution of any kind. NOT weakened; its D₁/D₂
  asymmetry rider is exactly the corrected ladder. **CLEAN.**
- **CB-40 (EXW wall)**: an IMPOSSIBILITY statement (L²/diagonal/multiplier
  inputs cannot cross the collar scale). It nowhere assumes an m⁴ ceiling,
  trivial or otherwise; its mock attains mass consistent with the m⁵ cap. The
  corrected ladder STRENGTHENS the wall's moral (counting inputs stop even
  further from target than the erroneous gloss suggested). **CLEAN, reinforced.**
- **The room-claim** "diagonal m³ vs target m⁴, P3-style" (EXCHANGE_AUDIT §2,
  trace currency): about the FLOOR, untouched by the ceiling correction. **CLEAN.**
- **CB-35..39, CB-41 (PS), riders F-NORM/F-DMR/F-JOINT**: no exchange-ceiling
  content. **CLEAN.** Sibling audits (T1/T2 lanes) independently report their
  consumed statements clean — consistent.

**THE ONE NICK (ledger, not bank): §117's validation sentence** — "The (EX)
window prompt (issued to John this morning) is VALIDATED against the audited
frontier — E1-E6/X1-X6 all confirmed as stated." E1 as issued contained the
CS-attribution; that clause was NOT in the audited frontier and is false for
D₂, so the blanket "all confirmed as stated" is over-broad by exactly one
clause. No downstream consumer used it (the windows themselves refused it —
fail-closed behaved as designed), so the damage is zero; but the vault sentence
must be scoped. **REPAIR TEXT (append to §117 as erratum E117-1):**
> E117-1 (2026-07-21): the validation clause "E1-E6/X1-X6 all confirmed as
> stated" is corrected to "…confirmed as stated, EXCEPT E1's pedigree clause
> (trivial-CS attribution of the D₂ = O_W(m⁴) ceiling), which was the
> orchestrator's gloss, not audited content, and is false for D₂ (CS yields
> only O_W(m⁵), attained — FABLE_B2_CONSTANT_AUDIT §1). The frontier CONTENT
> validated (targets, discharged sectors, walls, riders) is unaffected."

## §3. E1-ERR — formal erratum for the ledger + the corrected E1 paragraph

**E1-ERR (ledger text, adopt verbatim):**
> E1-ERR (2026-07-21, B2 audit). The (EX) mission prompt's E1 asserted
> "trivial Cauchy–Schwarz per shift gives D₁+D₂ = O_W(m⁴) exactly at target
> scale." TRUE for D₁ (≍ m² shifts × weight m−k−1 × per-shift CS ≪_W m);
> FALSE for D₂: per-shift CS from the displayed inputs gives only O_W(m⁵),
> and the ceiling is attained (f ≡ √m: D₂ = (1+o(1))m⁵/64, PROVED; layer
> j = 1 eigenfunction: D₂ = m·E₂(1), E₂(1) = C(k−1,2)C(m−k−1,2) −
> (k−1)(m−k−1) = (1+o(1))m⁴/64 — the batch's displayed eigenvalue formula is
> corrected herein, conclusion unchanged). The error was prompt-only: no
> banked object (CB-35..42, §117 audits) asserted the CS attribution; §117's
> prompt-validation sentence is scoped by E117-1. The CONCLUSION D₂ = O_W(m⁴)
> is nevertheless TRUE with arithmetic pedigree (sieve, batch-2 T2, sibling
> audit T2-lane): ladder of record CS-m⁵ → sieve-m⁴ (critical) → target
> o(m⁴) nested → diagonal m³.

**Corrected E1 paragraph (two-sentence drop-in for any reissued (EX) prompt):**
> E1. Trivial bounds from the displayed inputs alone: per-shift Cauchy–Schwarz
> gives D₁ = O_W(m⁴) but only D₂ = O_W(m⁵) (the m⁵ ceiling is attained by
> L²-compliant fields, so no argument below it can be scale-free); the sieve
> (fixed-shift dimension-two upper bound + the Romanoff order average +
> divisor-incidence counts) is what delivers D₂ = O_W(m⁴), EXACTLY at critical
> scale, with Σ_{Q∈Q_m}S₂(h_Q) ≍ m⁴ its provable stopping point. The target
> is therefore a CONSTANT-level victory, not a power saving: beat the sieve's
> leading constant on the D₂ bulk in the nested currency (D₁ is closed at
> O_W(m³·polylog) and out of the fight).

---

## PART B — T5: THE CONSTANT-MATCHING ROUTE (fail-closed feasibility)

## §4. The per-shift decomposition, EXACTLY, and the model's own prediction

Fix Q = ({c,d},{a,b}) ∈ Q_m, h = h_Q = 2^a+2^b−2^c−2^d (always even). The
pattern set P_Q = {x : x_c = x_d = 1, x_a = x_b = 0} has ι(P_Q) = the odd
integers of the range with 4 binary digits fixed, |P_Q| = 2^{m−4}; on P_Q the
exchange is the shift ι ↦ ι+h. Writing [uv](Q) := 2^{−m}Σ_{x∈P_Q∩central}
u(x)v(x+h-partner), the census gives D₂ = Σ_{Q∈Q_m}[gg](Q) and, per shift,

>  **[gg] = [νν] − [νβ] − [βν] + [ββ].**

Model computations (W ONE modulus throughout — X2-compliant; local algebra
Fraction-certified, C8a/C8b/C8c):
- **[ββ](Q) = 2^{−4}·S₂^{(W)}(h)·(1+o(1))**, where
  **S₂^{(W)}(h) := Π_{p|W, p∤h}(1−1/(p−1)²)·Π_{p|W, p|h}(1+1/(p−1))** —
  exactly the p | W part of the singular series: the identity
  (W/φW)²Π_{p|W}(1−ρ_h(p)/p) = S₂^{(W)}(h) (ρ_h(p) = 1 if p|h else 2) is
  C8a. Status: census object; asymptotic needs only ι-equidistribution mod W
  on the pattern sub-cube ∩ central layers (banked census genre). PROVED-track.
- **[νβ](Q), [βν](Q) = 2^{−4}·S₂^{(W)}(h)·(1+o(1))** — the identity
  (W/φW)·Π_{p|W,p∤h}(p−2)/(p−1) = S₂^{(W)}(h) is C8b. Status: needs primes
  restricted to (4 fixed digits) × (central digit-sum window) × (residue mod
  W): a JOINT digit/AP statement = the F-DMR HYBRID exactly as the rider
  predicted. CONDITIONAL (CITED-reachable, §7 S-a).
- **[νν](Q)**: the model's own prediction, via S₂(h) = 2·S₂^{(W)}(h)·
  S₂^{(>W)}(h) (C8c refactoring; the 2 is the p = 2 factor, h even):
  ν ≈ Λ/2 on odd ι, Σ_{n∈ι(P_Q)}Λ(n)Λ(n+h) ~ 2S₂(h)·2^{m−4} under HL-for-
  the-pattern-set, so **[νν]_model = 2^{−5}·S₂(h) = [ββ]·S₂^{(>W)}(h)** with
  **S₂^{(>W)}(h) := Π_{p∤2W, p∤h}(1−1/(p−1)²)·Π_{p|h, p∤2W}(1+1/(p−1))** —
  the correction to the β-model is EXACTLY the p ∤ W tail of the singular
  series. Status: CONJECTURAL per shift (this IS the open content).

Model-coherent per-shift prediction: **[gg]_model = [ββ]·(S₂^{(>W)}(h) − 1)**
— the model says each shift's g-correlation is the tail-defect of its
singular series, nothing else. Danger is one-sided: [νν] undershooting the
model makes [gg] MORE negative (helps); only twin-EXCESS above model hurts.

## §5. THE GAP — what the sieve can and cannot give. VERDICT: REFUTED-AS-NAIVE

**(i) What the sieve gives.** Only an UPPER bound, only on [νν], with a fixed
multiplicative loss: [νν](Q) ≤ κ_eff·2^{−5}S₂(h)(1+o(1)) where κ_eff has two
factors. (a) The SIEVE CONSTANT κ: unconditional record for twin-type upper
bounds κ = 3.3996 (Wu, Chen-double-sieve; Crelle 2004 / arXiv:0705.1652),
improved ≈ 3% by Lichtman's modified linear sieve (ANT 19 (2025);
arXiv:2109.02851) — call it ≈ 3.3; EH-level-1 inputs would give κ = 4 by the
classical chain, refinements toward 2; and **the parity barrier caps EVERY
pure-sieve route at κ ≥ 2** (Selberg's parity examples; one λ(n)-twisted
adversary defeats ALL shifts SIMULTANEOUSLY, so family-averaging over Q_m does
not evade parity). κ is a UNIVERSAL constant of the method: it does NOT
depend on W and does NOT shrink along any W_ℓ. (b) The DIGIT-RESTRICTION
loss: the audited T1(ii)-genre majorant discards the 4-fixed-digit condition
(majorizes P_Q by the full interval), costing a further ×16 (crude chain:
[νν] ≤ (κ/2)S₂ vs true 2^{−5}S₂). Partially recoverable: sieving the pattern
set as a union of 2^{a_max−3} APs mod 2^{a_max+1} has remainder level
2^{(m−a_max)(1−ε)}, i.e. effective constant ≈ 4κ(m/(m−a_max))² — fine for
low-top-digit sectors, unbounded on the typical sector (a_max = m−O(1)); the
16 can be squeezed on a density-o(1) exceptional budget but never uniformly.
Irrelevant to the verdict: even at κ_eff = κ exactly, the route dies by (iii).

**(ii) What W-absorption DOES fix — PROVED sound, bankable.** The model-side
discrepancy vanishes along W_ℓ, in the DIFFERENCE (not just ratio) sense the
mechanism needs. Family-summed:
  Σ_{Q}[ββ](Q)|S₂^{(>W_ℓ)}(h_Q) − 1| ≪_W 2^{−4}Σ_Q Σ_{p|h_Q, p∤2W_ℓ} 1/(p−2)
  + O(m⁴·Σ_{p>y_ℓ}1/(p−1)²)  [tail expansion of S₂^{(>W)} − 1]
and with W_ℓ ⊇ Π_{2<p≤y_ℓ}p, the divisor-incidence count N_p ≪ m³(m/e(p)+1)
(T2, sibling-audited) gives Σ_Q Σ_{p|h_Q, p>y_ℓ}1/(p−2) ≪ m⁴Σ_{p>y_ℓ}
1/(p·e(p)) + m³·loglog(2^m). The key elementary observation: p > y ⟹
p ≤ 2^{e(p)}−1 ⟹ **e(p) > log₂ y**, so the Chen–Sun tail bound (banked,
T1(iii)) applies with D = log₂ y_ℓ:
>  Σ_{p>y_ℓ} 1/(p·e(p)) ≤ Σ_{e(q)>log₂y_ℓ} μ²(q)/(φ(q)e(q))
>  ≤ 2.7961·log(log₂ y_ℓ)/log₂ y_ℓ → 0.
Hence model-discrepancy/m⁴ ≤ C·loglog y_ℓ/log y_ℓ + O(log m/m): the inner
limsup_d is ≤ ε(y_ℓ) → 0, and since y_ℓ may be chosen AFTER c_ℓ (the
W_ℓ-sequence is ours to consume, one modulus at a time), ε(y_ℓ) = o(c_ℓ²) is
achievable: **the absorption beats c_ℓ^{−2} on the model side. Grade: PROVED
(modulo the sibling-audited T2 incidence bound; no new riders).**

**(iii) What no W can fix — the verdict.** The naive route's output is
  upper([νν]) − [νβ] − [βν] + [ββ] ≥ (κ_eff − 1 − o_W(1))·2^{−5}S₂(h)
per shift (using §4's model values for the computable three), and summed
against Σ_Q S₂(h_Q) ≍ m⁴ (T2, both directions) the residual is
**≥ (κ − 1 − o(1))·c_S·m⁴ with κ ≥ 2 fixed: a Θ(m⁴) DEFICIT, constant in W.**
The c_ℓ^{−2} outer normalization then DIVERGES on it. The absorption
mechanism as conceived (T5's "if the discrepancy constant → 0 along W_ℓ,
(EX) closes") conflated two constants: the MODEL-tail constant (→ 0, (ii))
and the SIEVE constant (fixed ≥ 2 by parity, forever, for any nonnegative-
majorant route — including swapping β for a Selberg-majorant model: the
majorant's own pair-correlation constant κ(F) obeys the same parity floor).
**VERDICT: the naive constant-matching route is REFUTED-AS-NAIVE. (EX)
cannot close through per-shift upper bounds minus model, at any W, with any
sieve.** The route needs sign cancellation / asymptotics, i.e. §6.

## §6. What WOULD work — the three variants, honestly classed

**(a) Averaged asymptotics over the shift family.** State of the art for
averaged twin-type asymptotics: Matomäki–Radziwiłł–Tao I (PLMS 118 (2019);
arXiv:1707.01315) — Λ-correlation asymptotics for ALMOST ALL shifts h ∈
[−H,H] require H ≥ X^{8/33+ε} (paper II's short-range gains are for divisor
correlations, not ΛΛ). Our family: |Q_m| ≍ m⁴/4 = (log₂X)⁴ prescribed,
lacunary-combination shifts — smaller than every known range by an
exponential margin, and STRUCTURED (the adversary cannot be averaged out by
density). The family-averaged asymptotic Σ_Q ψ₂-type ~ Σ_Q S₂ is the
asymptotic-Romanoff genre: even Σ_a Σ_n Λ(n)Λ(n+2^a) ~ (Σ_a S₂(2^a))X is
open — this genre IS the underlying Erdős-problem difficulty. **Class:
Goldbach-hard (by current technology; no equivalence asserted, §94).**

**(b) Sign of g / spectral positivity.** The lower side is FREE and already
banked: D₁+D₂ = Q − D₀ ≥ −O_W(m³·polylog) (spectral positivity + T1's D₁
closure) — the target is genuinely one-sided-upper. But any COMPLEMENTARY
majorant/smoothing identity consuming only L²/diagonal/multiplier data is
**excluded by CB-40 (EXW wall)** — verbatim the four fenced input classes;
and majorant identities with arithmetic content collapse to (a) or to the
sieve (§5(iii) parity floor). Standalone (b): **REFUTED as a closure route**
(it contributes exactly its already-banked one-sidedness).

**(c) Dispersion / second moment over the family.** Σ_Q|[νν](Q) −
model(Q)|² expands into 4-point Λ-correlations at 8-power-combination shifts
plus collision terms (the banked near-collision sectors control the
COMBINATORIAL collisions, T2(c), but the main off-diagonal needs cancellation
in lacunary Weyl sums — no minor-arc technology exists for Σ_a e(2^aθ)).
Montgomery–Hooley-genre variance asymptotics exist only for dense ranges
(all h ≤ H, H ≥ X^θ — Mikawa; MRT I 8/33): the shift-count REQUIREMENT of
every known dispersion argument exceeds our (log X)⁴ by X^{θ−o(1)}. **Class:
Goldbach-hard; strictly harder-shaped than (a) (needs 4-point where (a)
needs 2-point).**

## §7. STRIKE SPEC (the deliverable of record for the next window/workflow)

**SS-0 (bank the wall — PROVED-track, this audit).** Register **CW-1, the
sieve-constant wall**: no proof of (EX) can consist of per-shift nonnegative-
majorant upper bounds on [νν] (any sieve, any level, any W_ℓ-sequence)
combined with census/model subtractions and positivity rearrangements — the
residual is ≥ (κ−1−o_W(1))·c_S·m⁴ with κ ≥ 2 (parity floor; one parity
adversary defeats all shifts jointly). Accounting: PROVED (§5(iii) displays);
parity floor: CITED (Selberg parity examples / Friedlander–Iwaniec genre).
Companion positive entry: the **model-tail absorption lemma** (§5(ii)
display, incl. p > y ⟹ e(p) > log₂y and the Chen–Sun tail) — PROVED, riderless
beyond T2's incidence bound; reusable by every future (EX) variant.

**SS-1 (the target of record — EX-1, one-sided averaged excess).** With
Q_m^sep the density-1 separated bulk (Lemma-R family) and census weights as
in CB-42:
>  For every ℓ: limsup_d (1/m⁴)·Σ_{Q∈Q_m^sep} ([νν](Q) − 2^{−5}S₂(h_Q))₊
>  ≤ ε_ℓ, with ε_ℓ = o(c_ℓ²) along the consumed W_ℓ-sequence.
Given EX-1: §4's decomposition + SS-2 cross-terms + SS-0's absorption lemma +
T1 (D₁ closed) deliver nested (D₁+D₂)/m⁴ → 0, i.e. full (MJ) via CB-42.
Quantifier discipline: the ( )₊ is load-bearing (undershoot helps); ε_ℓ
beats c_ℓ² because y_ℓ is chosen after c_ℓ. **Honest class: new-theorem at
minimum; Goldbach-hard by current technology** (it demands parity-breaking
on family-average over a (log X)⁴-sparse lacunary-combination family;
nearest known technology operates at X^{8/33} density).

**SS-2 (CITED-reachable sub-strike — the cross-term lemma).** [νβ], [βν] =
2^{−4}S₂^{(W)}(h)(1+o(1)) family-uniformly: joint equidistribution of
(binary digits at 4 fixed positions, digit-sum central window, residue mod W)
along primes — the F-DMR HYBRID. Mission: sighting/extension of the
Mauduit–Rivat/DMR technology with a joint residue modulus (their exponential-
sum framework carries e(ϑs₂(n) + βn) jointly — plausibly literature-reachable).
Every §4-based variant needs this; bank it once.

**SS-3 (the creative window worth buying).** The only §109-sanctioned
arithmetic input class not yet spent on (EX): 2-adic bilinear / Postnikov–
Vinogradov deep-drop structure on the exchange sums PRE-completion (the
pattern sets are unions of APs mod 2^{a+1} with sub-cube-factorized Fourier
transforms — exactly Postnikov territory; completion re-imports carry, flag
per CB-42 rule 5). Exploratory, dial-free, fail-closed; success mode =
partial EX-1 on the high-top-digit sector where §5(i)'s AP-union sieve is
worthless. Class: new-theorem (front-specific; no wall known against it —
one-sided per §109(3)).

**Recommendation:** issue SS-0 for banking now (this audit's §5 suffices);
route the next (EX) window to SS-2 (cheap, needed forever) + SS-3
(optionality); do NOT issue naive constant-matching windows again — they are
wall-refuted. EX-1 stands displayed as the exact residual target.

## §8. GRADES, RIDERS, DIAL

| Item | Grade |
|---|---|
| (A) w1 constant-field witness (display + mass step + value) | **PROVED** (certificate C1-C3, C6-C7) |
| (A) w2 witness conclusion Θ(m⁵) | **PROVED** (corrected eigenvalue; C4-C5) |
| (A) w2 displayed eigenvalue formula | **REFUTED-as-displayed** (−189/30 vs true 189/15); corrected: E₂(1) = C(k−1,2)C(m−k−1,2) − (k−1)(m−k−1) |
| (A) E1-erratum (CS gives m⁵ not m⁴ for D₂; D₁ unaffected) | **PROVED** |
| (A) Contamination of banked objects (CB-35..42, §117 audits, EXW, room-claim) | **CLEAN** (opposite ladder banked in four places) |
| (A) §117 validation sentence | over-broad by one clause — repair E117-1 supplied |
| (B) Per-shift decomposition + model constants ([ββ], model [νν] = [ββ]S₂^{(>W)}) | **PROVED** (algebra; C8) / census-track |
| (B) Cross-term asymptotics [νβ],[βν] | **CONDITIONAL** (F-DMR hybrid; SS-2) |
| (B) Model-tail absorption along W_ℓ (beats c_ℓ^{−2}) | **PROVED** (§5(ii); uses T2 incidence + banked Chen–Sun) |
| (B) Naive constant-matching route | **REFUTED-AS-NAIVE** (fixed κ ≥ 2 parity floor, W-independent; CW-1) |
| (B) Variants: (a) averaged asymptotic / (c) dispersion | **GAP — Goldbach-hard** (MRT-I range X^{8/33} vs (log X)⁴ family) |
| (B) Variant (b) standalone | **REFUTED** (CB-40) |
| (B) EX-1 target + SS-2/SS-3 | displayed; new-theorem/Goldbach-hard, CITED-reachable, new-theorem resp. |

External anchors sighted this audit: Wu (Crelle 2004; arXiv:0705.1652) twin
upper constant 3.3996; Lichtman (ANT 19 (2025); arXiv:2109.02851) ≈ 3%
improvement, level 10/17 factorization; Matomäki–Radziwiłł–Tao I (PLMS 118
(2019); arXiv:1707.01315) almost-all-shifts ΛΛ asymptotics at H ≥ X^{8/33+ε}.
Riders carried unchanged: F-NORM, F-DMR (hybrid now NAMED as SS-2's object),
F-JOINT, J2, η₀ < 1/4, §112 front hygiene. NOTHING CLOSES: (MJ)/(EX) remains
GAP; this audit REMOVES one route (naive constant-matching), BANKS one lemma
(model-tail absorption) and one wall candidate (CW-1), and pins the residual
target (EX-1). Certificate: `FABLE_B2_CONSTANT_AUDIT_check.py` (19/19 PASS,
exit 0). **DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED.** NO PUBLISHING
— vault only.
