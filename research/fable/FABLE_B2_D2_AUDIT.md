# FABLE_B2_D2_AUDIT — AUDIT T2: the D₂ bookkeeping VERIFIED (all six items PASS; one display-level repair adopted, one harmless redundancy noted; numeric certificate clean 12 ≤ m ≤ 20)

Date 2026-07-21. Auditor: fresh session, fresh code. Sources: FABLE_BATCH2_TRIAGE.md (T2/T3),
MATH_NOTES §117 (CB-42 census: multiplicities C(m−k,2)/(m−k−1)/1, shifts 2^a−2^c and
2^a+2^b−2^c−2^d), §120, FABLE_B1MJ_EXCHANGE_AUDIT.md §2–§3. Certificate:
/private/tmp/claude-501/-Users-john-arc/b3ba2db7-c59e-4af1-861e-81f8e4888f7c/scratchpad/b2_d2_check.py
(all asserts PASS). Conventions: free exponents a ∈ {1,…,m} (bit 0 pinned by the +1 in ι_d,
bit d−1 pinned) — LOAD-BEARING for item (2); Q_m = ordered pairs (A,B) of disjoint 2-subsets,
|Q_m| = C(m,2)C(m−2,2) ≍ m⁴/4; h_Q = 2^a+2^b−2^c−2^d; S₂(H) = 2C₂·σ(H),
σ(H) := Π_{p|H, p>2}(p−1)/(p−2), C₂ = Π_{p>2}(1−(p−1)^{−2}) = 0.6601619… > 0.

---

## §1. ITEM (1): N_q ≪ m³(m/e(q)+1) — **PROVED**

Fix odd q and solve for one designated exponent (say a), the other three free (≤ m³
ordered tuples; the ≤ 4 pair-labelings are a constant absorbed by ≪). The congruence is
2^a ≡ R (mod q) with R = 2^c+2^d−2^b, a fixed ± combination. Case analysis exhaustive:
- **R ≡ 0 (mod q)**: zero solutions (2 invertible mod odd q — 2^a ≢ 0). ✓
- **R ∉ ⟨2⟩ mod q**: zero solutions. ✓
- **R ∈ ⟨2⟩, R ≢ 0**: the solution set is exactly ONE residue class mod e(q).
  *Injectivity within one period*: 2^{j₁} ≡ 2^{j₂} (mod q), 0 ≤ j₁ < j₂ < e(q) ⟹
  2^{j₂−j₁} ≡ 1 with 0 < j₂−j₁ < e(q), contradicting minimality of the order. So
  #{j ∈ [1,m]} ≤ ⌈m/e(q)⌉ ≤ m/e(q)+1. ✓

All four solve-for positions give the same form (R is always a ±combination of three
powers); the bound is uniform over the sign cases. Hence N_q ≤ 4·m³(m/e(q)+1).
Sanity anchors: q = 1 gives N₁ = |Q_m| ≍ m⁴/4 ≤ m³(m+1) ✓. Numerics (m = 10, twelve q
values incl. 3, 15, 35, 73, 151): every N_q ≤ bound, ratios 0.004–0.077; one-class
structure verified at (q,e) = (73,9), (151,15), (89,11), and the no-solution case R = 3
mod 73 returns empty. **PASS.**

## §2. ITEM (2): the odd-divisor expansion + partial sum — **PROVED** (evenness load-bearing)

**Identity.** n/φ(n) = Σ_{q|n} μ²(q)/φ(q) (multiplicative; at p^e both sides p/(p−1)).
For H EVEN: pair each odd squarefree q | H with 2q (also | H since (2,q)=1 and 2|H;
φ(2q) = φ(q)), exhausting all squarefree divisors ⟹
**H/φ(H) = 2Σ_{q|H odd squarefree} μ²(q)/φ(q)** — exact, and the factor 2 FAILS for odd H.
Every h_Q is even precisely because the free exponents are ≥ 1 (ι_d pins bit 0); this is
where the embedding convention is consumed. Verified exactly for 8 values of H incl.
2310, 3360. Nonvanishing: h_Q ≠ 0 by binary uniqueness (2^a+2^b = 2^c+2^d with a≠b, c≠d
forces {a,b} = {c,d}; disjointness excludes it) — asserted on every Q, all m ∈ {10,12..20}.

**Partial sum (r·s decomposition, verified).** 1/φ(q) = (1/q)Σ_{s|q}μ²(s)/φ(s) (same
identity), so for squarefree q = rs:
Σ_{q≤Q}μ²(q)/φ(q) ≤ Σ_s μ²(s)/(sφ(s)) · Σ_{r≤Q/s} μ²(r)/r ≪ 1+log Q,
since Σ_s μ²(s)/(sφ(s)) = Π_p(1+1/(p(p−1))) < ∞ and Σ_{r≤X}1/r ≤ 1+log X. At Q = 2^{m+2}:
≪ m. **PASS.**

## §3. ITEM (3): Σ_{Q∈Q_m} S₂(h_Q) ≍ m⁴ BOTH DIRECTIONS ⟹ |D₂| ≪_W m⁴ — **PROVED**, with one display-level repair

**Repair (adopted; content unchanged).** The S₂ expansion runs over φ₂(q) := Π_{p|q}(p−2),
NOT φ(q): σ(H) = Π_{p|H,p>2}(1+1/(p−2)) = Σ_{q|H odd squarefree} μ²(q)/φ₂(q). The triage's
display (b) quotes the H/φ(H)-expansion of §2 in this slot. The honest chain needs the two
φ₂-analogues, both PROVED by the same r·s method via 1/φ₂(q) = Σ_{s|q} μ²(s)g(s)/φ(q/s),
g(s) = Π_{p|s} 1/((p−1)(p−2)), Σ_s μ²(s)g(s) = Π(1+1/((p−1)(p−2))) < ∞, and e(q/s) | e(q):
(i) Σ_{q≤X} μ²(q)/φ₂(q) ≪ 1+log X; (ii) Σ_q μ²(q)/(φ₂(q)e(q)) < ∞ — (ii) inherits the
Romanoff order sum (T1(iii)) verbatim. Two lines; display repairable-verbatim; no grade
change downstream.

**Upper.** Σ_Q σ(h_Q) = Σ_{q odd sqfree} μ²(q)/φ₂(q) · N_q ≤ 4m³[m·Σ μ²/(φ₂e) +
Σ_{q<2^{m+2}} μ²/φ₂] ≪ m³[m·O(1) + O(m)] = O(m⁴), by §1 + (i)+(ii). ✓

**Lower.** Every h_Q even and ≠ 0 (§2), and every local factor (p−1)/(p−2) > 1 ⟹
S₂(h_Q) ≥ 2C₂ with **C₂ > 0** (partial product to 10⁶ = 0.6601619, decreasing, tail
convergent). Hence Σ ≥ 2C₂|Q_m| = 2C₂·C(m,2)C(m−2,2) ≥ (C₂/2)m⁴(1−6/m). ✓

**Consequence.** With T1(ii)'s per-shift majorant (grade inherited: PROVED modulo the
CITED dim-2 sieve + F-NORM on the model constant B_W), termwise:
|D₂| ≤ Σ_Q O_W(1+S₂(h_Q)) ≪_W m⁴ — **the m⁴ bound is ARITHMETIC (sieve), confirming the
T4-corrected pedigree**. **Exact stopping point, both directions:** the same chain's RHS
is ≥ 2C₂|Q_m| ≍ m⁴ — no termwise (absolute-value/majorant) route reaches o(m⁴); the
sieve+triangle chain stops EXACTLY at critical scale, and further progress must exploit
the sign structure/model subtraction (= Lemma R). Proved failure display CONFIRMED. **PASS.**

## §4. ITEM (4): sector closures — **PROVED** (parametrization pinned; one redundancy noted)

**Equal-gap factorization, re-derived from scratch.** Let diam A = diam B = r, A = {u′,u′+r},
B = A+t with t = min B − min A ≠ 0. Then
h = ±2^{min(min A, min B)}·(2^{|t|}−1)·(2^r+1).
**Role assignment of record: r = the COMMON GAP sits in the PLUS factor (2^r+1); t = the
OFFSET sits in the Mersenne factor (2^{|t|}−1)** (windows' letters differ; this fixes the
convention). Verified exhaustively at m = 10: 200/200 sector members factor exactly. ✓

**Redundancy (not an error).** For 2-element sets, diam A = diam B ⟺ B is a translate of
A: the triage's EQUAL-GAP sector and TRANSLATION sector are THE SAME SET (verified: set
equality at m = 10, both count 200). Count exact: Σ_r[(m−r)(m−r−1) − 2max(m−2r,0)] =
m³/3 − O(m²) ≍ m³/3, consistent with both listed counts (≍ m³/3 and Θ(m³)). Double-listing
harmless; the closure is single.

**σ submultiplicativity**: σ(ab) ≤ σ(a)σ(b) — primes of ab ⊆ primes(a) ∪ primes(b), every
factor > 1, shared primes counted once left vs twice right. ✓ 2^u contributes σ = 1.

**NEW plus-sign average Σ_{r≤M} σ(2^r+1) ≪ M — PROVED.** q | 2^r+1 ⟹ 2^r ≡ −1 ⟹
e(q) | 2r, e(q) ∤ r; solutions exist only for e(q) even and then form ONE class r ≡ e/2
(mod e) ⟹ #{r ≤ M} ≤ M/e(q)+1. Expand σ over φ₂ and apply §3(i)(ii):
Σ_{r≤M}σ(2^r+1) ≪ M·Σμ²/(φ₂e) + Σ_{q≤2^M+1}μ²/φ₂ ≪ M. Structure e(q)|2r verified for
q = 3, 11, 43, 683; numerically Σσ(2^r+1)/M = 1.64 at M = 40 (Mersenne analogue 1.89). ✓
Sector S₂-mass ≤ (Σ_u 1)(Σ_t σ(2^t−1))(Σ_r σ(2^r+1)) ≪ m·m·m = m³ = o(m⁴). ✓

**Pair-generated ≪ S_m·m²**: fixed generator pair, two free exponents; the §1 chain one
dimension down (N_q-variant ≪ m(m/e(q)+1)) gives per-generator S₂-mass ≪ m². ✓
**Gap-set ≪ |G|·m³**: choose gap in G, position, remaining pair — |G|m³ count; S₂-mass via
the 3-free-exponent chain. ✓ Closures activate at S_m = o(m²), |G| = o(m) as stated. **PASS.**

## §5. ITEM (5): numeric spot-check — **PASS** (bounded, constant sized)

b2_d2_check.py, exact factorizations (SPF sieve to 2^21; Fraction-exact sums m ≤ 15
agree with float to 10⁻⁹):

| m | Σσ(h_Q)/m⁴ | Σ S₂(h_Q)/m⁴ | per-pair avg σ |
|---|---|---|---|
| 12 | 0.2221 | 0.2932 | 1.551 |
| 14 | 0.2429 | 0.3207 | 1.554 |
| 16 | 0.2594 | 0.3424 | 1.557 |
| 18 | 0.2729 | 0.3603 | 1.560 |
| 20 | 0.2839 | 0.3748 | 1.563 |

**Bounded confirmed**: the per-pair average σ is essentially CONSTANT (1.551 → 1.563;
the residual drift in the ratio is |Q_m|/m⁴ = (1/4)(1−O(1/m)) → 1/4 plus the O(m³log m)
secondary term). Rough constant of record: Σ S₂(h_Q)/m⁴ → ≈ 2C₂·(1.56/4) ≈ **0.51**
(lower-bound floor 2C₂/4 ≈ 0.33 — the σ-excess above the floor is ≈ 56%, the "constant"
T5 must beat). Per-sector counts at m = 10: |Q_m| = 1260; equal-gap = translation = 200
(σ-mass fraction 0.207); index-sum slab (≤2) 380; separated unequal-gap bulk 368 (finite-m
value; violating families ≪ T·m³ = o(m⁴), density-1 asymptotically). Every h_Q even,
nonzero; C₂ > 0. **PASS.**

## §6. ITEM (6): (EX) ⟺ Lemma R — **PROVED modulo inherited riders** (F-NORM, F-DMR, F-JOINT)

**Limsup arithmetic (the engine).** If b_d → 0 then limsup(a_d+b_d) = limsup a_d — both
inequalities via subadditivity (limsup(a+b) ≤ limsup a + limsup b, applied twice with ±b).
Requires b_d → 0 two-sidedly: satisfied — all removals are bounded in ABSOLUTE value.
**Nested-form exactness (load-bearing):** per FIXED ℓ, |D₁|/m⁴ ≪_{W_ℓ} (log m)^{O(1)}/m → 0,
so the inner limsup is EXACTLY 0, and c_ℓ^{−2}·0 = 0 for every ℓ — the removal survives
ANY c_ℓ → 0. A merely-uniform o(1) would NOT suffice against c_ℓ^{−2}; the per-fixed-ℓ
exact-zero is what the closures deliver. Same for each closed D₂ sector (≪_{W_ℓ} m³ or
m³polylog). Lower side free: D₁+D₂ ≥ −D₀ = −O_W(m³) (Q ≥ 0, §117/B4), so (EX) is genuinely
its upper half. With g = ν−β: D₂(B_m) = P₂ − M₂ (M₂ collecting νβ+βν−ββ). Chain:
(EX) ⟺ nested (D₁+D₂)/m⁴ → 0 [CB-42, mod riders] ⟺ nested limsup D₂(B_m)/m⁴ ≤ 0
[T1 + §4 removals + limsup arithmetic] = **Lemma R**. Window-dependent choices of B_m
differ only inside closed families ⟹ all Lemma-R variants equivalent. The batch-internal
reduction is rider-free except the CITED sieve inside T1(ii)/§4; the (MJ)-⟺ side carries
§117's riders. **PASS.**

---

## VERDICT + BANK

| item | claim | grade |
|---|---|---|
| (1) | N_q ≪ m³(m/e(q)+1), sign cases + one-class + injectivity | **PROVED** |
| (2) | even-H expansion (factor 2 via q↔2q) + Σμ²/φ ≪ 1+log Q (r·s) | **PROVED** (evenness ⇐ exponents ≥ 1, load-bearing) |
| (3) | Σ S₂(h_Q) ≍ m⁴ both directions; \|D₂\| ≪_W m⁴; exact stopping point | **PROVED** (φ→φ₂ display repair adopted; sieve CITED inside majorant) |
| (4) | equal-gap factorization (r=gap→plus, t=offset→Mersenne); σ submult.; plus-sign average; translation/pair-generated/gap-set counts | **PROVED** (equal-gap ≡ translation: redundancy noted) |
| (5) | numeric certificate m=12..20 + m=10 census | **PASS** (constant ≈ 0.51·m⁴, floor 0.33·m⁴) |
| (6) | (EX) ⟺ Lemma R; inner limits exactly 0; limsup arithmetic | **PROVED mod F-NORM/F-DMR/F-JOINT** |

**BANK (recommend): BD2-1** incidence counts N_q (1/2/3-free-exponent variants);
**BD2-2** even-H odd-divisor expansion + r·s partial sums in BOTH currencies φ and φ₂
(with the φ₂ order-sum convergence rider discharged); **BD2-3** two-sided
Σ_{Q_m}S₂(h_Q) ≍ m⁴ with numeric constant ≈ 0.51 (floor 2C₂/4) — the T5 target object;
**BD2-4** equal-gap factorization with pinned roles + plus-sign Romanoff average
Σσ(2^r+1) ≪ M; **BD2-5** exact binary-shift S₂ = 2C₂Σ_{q|H odd sqfree}μ²(q)/φ₂(q);
**BD2-6** the (EX) ⟺ Lemma-R reduction with the exact-inner-zero mechanism. Errata for
the record: T2(b)'s φ-for-φ₂ display slip (repaired, content true); equal-gap/translation
double-listing (same set). Nothing in this audit touches the E1-erratum chain (§120 T4)
— consistent with it. Vault only.
