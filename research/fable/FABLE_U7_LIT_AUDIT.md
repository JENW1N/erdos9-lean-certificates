# FABLE_U7_LIT_AUDIT — AUDIT L (U7: mod-3 global-variance wall + literature verification): the blind audits' mod-3 computation VERIFIED from scratch (exact case table, class means (9/4, 3/2, 9/4)L², between-class variance XL⁴/16) and CONFIRMED numerically at X = 10⁷ with actual primes (0.1% agreement) — **W18-GLOBALVAR drafted**; Pan 2011 CONFIRMED-verbatim (prime powers, N* ⊆ A, X^{1−o(1)}) but the digest's exponent shape has a TRANSCRIPTION ERROR (no √); DSZ 2026 CONFIRMED (lower bound, no density claim) with a SECOND transcription erratum; ESP 2018 d ≥ 0.107648 CONFIRMED-verbatim and the **d̄(A) ≤ 0.392352 chain RE-DERIVED CLEAN (PROVED from CITED input)**; Bloom #9 OPEN, last edited 2026-04-07 ✓; NO priority collision with DSZ

(2026-07-21, session b3ba2db7, wf u7 lit audit (AUDIT L). Fail-closed. Source material:
FABLE_BATCH3_TRIAGE.md U7 (the MV-9 vaulted digest — the six blind windows' full texts
are NOT on disk; correspondences graded against the digest + the mission prompt's
identifiers, per §94: NO glued identifications). Context: MATH_NOTES §120–§125. Running
audits u5 (cross/model closure), u6 (adversary walls/HBP), batch3-lift (ternary lift) —
NOT duplicated here. Script: `u7_mod3_check.py` (scratchpad original; vault copy
`FABLE_U7_LIT_AUDIT_check.py`) — case table asserted exact, X = 10⁷ sieve, ALL CHECKS
PASS. Web sources: ar5iv 0905.3809 (Pan), arXiv abs 2607.05357 (DSZ), uni-rostock
Rom6k.pdf (ESP, full PDF extracted), erdosproblems.com/9 (fetched 2026-07-21). Grades
PROVED / PROVED-numerics / CITED / CONDITIONAL / GAP / REFUTED.
**THE DIAL DOES NOT MOVE in this workflow regardless of findings.** Vault only.)

## §0. VERDICTS UP FRONT

| # | Item | Verdict |
|---|------|---------|
| 1 | Blind audits' mod-3 case table + class means (9/4, 3/2, 9/4)L² | **PROVED** (re-derived from scratch; factor 3 = 6/φ(6) ✓; exact-E,O finite-L forms supplied) + **PROVED-numerics** (X = 10⁷, actual primes: means to 0.05%, variance to 0.09% of exact model) |
| 2 | Between-class variance (X/6)(3/8)L⁴ = XL⁴/16 | **PROVED** (arithmetic exact; law-of-total-variance lower bound) — **BANK as wall W18-GLOBALVAR** (draft §1.4) |
| 3 | Pan 2011 (Acta Arith. 148, 55–61) | **CITED-CONFIRMED** (verbatim Thm 1.1: N* with prime powers p^α; X^{1−ε} corollary; N* ⊆ A immediate) — ⚠ digest §125/U7 exponent shape ERRATUM: **no square root** (§2.1) |
| 4 | Ding–Sun–Zhao arXiv:2607.05357 (2026-07-06) | **CITED-CONFIRMED** (lower bound only, no density claim; genuine improvement over Pan) — ⚠ digest + both blind-audit quoted shapes WRONG; actual: N(x) ≫_η x·exp(−(4+η)·(log₃x/log₂x)·log x) (§2.2) |
| 5 | ESP Math. Z. 288 (2018) 713–724, d ≥ 0.107648 | **CITED-CONFIRMED** (verbatim Theorem 1; lower density = liminf, among ALL integers) (§2.3) |
| 6 | The chain d̄(A) ≤ 1/2 − 0.107648 = 0.392352 | **PROVED** (independent re-derivation §2.4; convention-robust; the lower-vs-upper-density bookkeeping is exactly the blind audit's (10) and is clean) — bank as the program's PROVED-partial upper-density record |
| 7 | Bloom DB #9 | **CONFIRMED**: OPEN, "cannot be resolved with a finite computation", last edited **07 April 2026** ✓ digest; statement asks for **upper density** of A, k, l ≥ 0; DSZ 2026 not yet on the page (§2.5) |
| 8 | DSZ-vs-our-program overlap | **NO COLLISION** (they: lower bound via probabilistic covering; we: upper-density/dispersion; technique adjacency only — §2.6) |
| 9 | Six blind audits' reconstruction ↔ our chain | correspondence TABULATED (§3); two structural adoptions RECOMMENDED: explicit c_W-min-floor display + e_W/c_W² ratio-budget display |

DIAL: b\* = 30/13 at σ = 7/10, c\* = 2/15 — UNMOVED (walls, citations, and one PROVED-partial bound; no dent).

## §1. The mod-3 global-variance wall [U7(c)(iii)] — verified from scratch

**1.1 Setup and case table (re-derived, then machine-asserted).** Exponents a ∈ [1, L];
E = ⌊L/2⌋ even exponents, O = ⌈L/2⌉ odd. Since 2 ≡ −1 (mod 3): 2^a ≡ 1 (a even),
2 (a odd) — asserted a = 1..199. For ordered pairs (a, b) ∈ [1, L]², s = 2^a + 2^b is
even (a, b ≥ 1), so s mod 6 ∈ {0, 2, 4}:

| s mod 6 | s mod 3 | parity pattern | ordered count |
|---|---|---|---|
| 0 | 0 | one even, one odd | 2EO |
| 2 | 2 | both even (1+1) | E² |
| 4 | 1 | both odd (2+2) | O² |

Machine-asserted exhaustively for a, b ≤ 29. **The blind audits' table is CORRECT.**

**1.2 Class means.** Weighted count R^ν(n) = Σ_{(a,b)} ν(n − s), ν = log-prime. For n
odd, n − s is odd always (s even); the 2,3-local model weight per admissible pair is
(2/φ(2))·(3/φ(3)) = 6/φ(6) = **3** (the ⟨3/φ(3)⟩ factor the prompt asks after: it enters
multiplied by 2/φ(2), total 3). Higher-prime local factors average to exactly 1 over full
residue systems (E[Π_{p≥5} local] = Π E = 1 by CRT). Exclusion: 3 | n − s ⟺ s ≡ n mod 3:
- n ≡ 1 (6): excludes s ≡ 1 (3) = s ≡ 4 (6) = O² pairs ⟹ μ₁ = 3(2EO + E²) — uses classes s ≡ 0, 2 (6) ✓ (as the blind audit says)
- n ≡ 3 (6): excludes s ≡ 0 (6) = 2EO ⟹ μ₃ = 3(E² + O²)
- n ≡ 5 (6): excludes s ≡ 2 (6) = E² ⟹ μ₅ = 3(2EO + O²)

Asymptotically (E = O = L/2): **(9/4, 3/2, 9/4)L² ✓**. Grand mean over odd n: EXACTLY
2L² even at finite L (identity 2(E² + O²) + 4EO = 2(E + O)²). The same class means hold
for the TRUE count via PNT-APs mod 6 (fixed modulus, Selberg-elementary — admissible per
the program's U3a discipline), since Σ_{n≡r(6)} R^ν(n) = Σ_{admissible pairs}
Σ_{p ≡ r−s (6)} log p.

**1.3 Between-class variance.** Deviations from 2L² (asymptotic): +L²/4, −L²/2, +L²/4.
Σ over n ≤ X odd, per class X/6: V_between = (X/6)[(1/4)² + (1/2)² + (1/4)²]L⁴ =
(X/6)(3/8)L⁴ = **XL⁴/16 ✓ EXACT arithmetic** (1/16 + 1/4 + 1/16 = 3/8 ✓). By Jensen per
class + law of total variance, for ANY constant c: Σ_{n ≤ X odd} (R^ν(n) − c)² ≥
V_between − o(XL⁴) = (1/16 − o(1))XL⁴.

**1.4 Numerics (X = 10⁷, actual primes; window (X/2, X], L = 21, E = 10, O = 11).**

| class | emp/L² | exact-E,O model/L² | asympt | emp/model |
|---|---|---|---|---|
| n ≡ 1 (6) | 2.1758 | 2.1769 | 2.25 | 0.9995 |
| n ≡ 3 (6) | 1.5028 | 1.5034 | 1.50 | 0.9996 |
| n ≡ 5 (6) | 2.3188 | 2.3197 | 2.25 | 0.9996 |
| grand | 1.9991 | 2.0000 exact | 2 | — |

Between-class variance per odd n: emp 24620 vs exact-E,O model 24642 (**ratio 0.9991**);
window-extrapolated Σ(X/2)·V_b vs XL⁴/16: ratio 1.0128 — the 1.3% excess over the
asymptotic form is exactly the finite-L parity imbalance (exact model predicts 1.0137).
ALL CHECKS PASS.

**1.5 WALL DRAFT — W18-GLOBALVAR (unconditioned global variance is FALSE at critical
scale).** *Statement (PROVED, elementary + fixed-modulus PNT-APs):* with R^ν_X(n) the
log-weighted two-power representation count (any exponent range [1, L], L → ∞), and ANY
comparator c(n) = c·L² constant across residue classes (in particular any
"global-model" main term with no n mod 3 dependence),
  Σ_{n ≤ X odd} (R^ν(n) − c(n))² ≥ (1/16 − o(1))·X·L⁴.
The same holds for the Bernoulli/model surrogate (class means computed identically). The
attaining structure is the mod-3 class system (means (9/4, 3/2, 9/4)L² for n ≡ 1, 3, 5
mod 6); mod-p analogues for p | 2^d − 1 add further between-class mass.
*Kills:* every unconditioned global-variance formulation of (QF)/dispersion at o(XL⁴) —
including any future "simplification" that drops W-conditioning from the comparator;
any global-constant second-moment route to Lemma R.
*Does NOT touch:* the W-conditioned (QF) and Lemma R (3 | W from the first W_ℓ on: the
comparator β_{d,W} carries the n mod W class means, so subtracting it removes the
between-class term EXACTLY — this wall is a PROOF that the chain's mandatory
W-conditioning is architecture, not convenience); also does not touch the masked-PP
frontier (which is W-conditioned by construction).
*Scope note:* validates, does not compete with, W13/CARRY (different mechanism: carries
are frequency-side aliasing; this is physical-side class inhomogeneity).
*Provenance:* independently found by ≥ 1 of the six blind audits (U7(c)(iii)); verified
from scratch here; numerics PROVED-numerics.

## §2. Literature verification (citation-critical)

**2.1 Pan 2011 — CONFIRMED with one transcription erratum.** Source: ar5iv 0905.3809
(arXiv version of Acta Arith. 148 (2011), 55–61, DOI 10.4064/aa148-1-4). Verbatim:
𝒩 = {n ≥ 1 odd, not of the form p + 2^a + 2^b}, 𝒩* = {n ≥ 1 odd, not of the form
p^α + 2^a + 2^b}. **Theorem 1.1 bounds 𝒩\* (prime POWERS):**
  |𝒩* ∩ [1, x]| ≫ x·exp(−C·log x·(log₄x)/(log₃x)),  C > 0 absolute,
and "Clearly Theorem 1.1 implies |𝒩* ∩ [1,x]| ≫_ε x^{1−ε} for any ε > 0" (verbatim).
𝒩* ⊆ 𝒩 = A is immediate (a p + 2^a + 2^b representation IS a p^α representation with
α = 1, so avoiding all prime-power forms ⟹ avoiding the prime form). All three digest
claims (prime powers, inclusion, X^{1−o(1)}) ✓. **ERRATUM (digest §125 + U7(c)(iv) + the
mission prompt's gloss): the quoted shape X·exp(−C√(log X·log₄X/log₃X)) is WRONG — there
is NO square root; log x multiplies log₄x/log₃x.** (The √ version would be STRONGER than
DSZ 2026's improvement, an impossibility that flags itself.) Cross-confirmed by DSZ's
abstract quoting Pan identically (no √). Residual caveat: I verified the arXiv text, not
the paginated journal PDF; DSZ's July-2026 citation of the published version matches ⟹
CITED with two independent confirmations.

**2.2 Ding–Sun–Zhao arXiv:2607.05357 — CONFIRMED with a second erratum.** Verbatim
abstract (fetched): title "An improved lower bound for odd integers not of the form
p+2^a+2^b", Yuchen Ding, Yu-Chen Sun, Lilu Zhao, submitted 2026-07-06. N(x) = |{n ≤ x:
n odd, n ≠ p + 2^a + 2^b, a, b ∈ ℕ}|. **Theorem: for any η > 0, for all large x,
  N(x) ≫_η x·exp(−(4 + η)·(log₃x/log₂x)·log x).**
It is a LOWER bound on the exceptional set ✓; it does NOT claim positive density ✓ (the
bound is x^{1−o(1)}, o(1) = (4+η)log₃x/log₂x). It genuinely improves Pan: subtracted
exponent (log₃/log₂)·log x ≪ (log₄/log₃)·log x (with t = log₂x: log t/t ≪ log log t/
log t). **ERRATUM: both blind-audit quoted shapes and digest §125's rendering
"≫ X·exp(−(4+η)(log log X)(logloglog X)/log X)" are WRONG** — that expression → X·(1−o(1))
(a positive-density claim, which they explicitly do not make); the actual denominator is
log₂x under log₃x, all multiplied by log x. Method (from the HTML full text): probabilistic
covering construction — Fermat-number divisibilities kill b − a ≢ 0 mod 2^m pairs;
cyclotomic prime divisors q_d | Φ_d(2) with ord_{q_d}(2) = d and Σ_d 1/q_d < ∞ (Stewart);
random residue-class selection covering exponents; Brun–Titchmarsh for uncovered pairs.
They construct a residue class β mod W(x), W growing, in which most elements are
non-representable.

**2.3 Elsholtz–Schlage-Puchta, Math. Z. 288 (2018) 713–724 — CONFIRMED verbatim** (full
PDF extracted, uni-rostock copy "ON ROMANOV'S CONSTANT"): with d(N) := |{n ≤ N: n =
p + 2^k, p prime}|/N and d̲ = liminf d(N): **"Theorem 1. For the lower density d̲ of
integers representable as a sum of a prime and a power of two the following estimate
holds: d̲ ≥ 0.107648."** So: exactly 0.107648 ✓; LOWER density (liminf) ✓; density among
ALL integers (denominator N, both parities) — noted for §2.4. Context on the page:
Habsieger–Roblot upper bound d̄ ≤ 0.49095; Romani/Bombieri heuristic d ≈ 0.434; their
Theorem 2 (unique-representation class, A₁ positive density) not needed by us.

**2.4 The derived chain d̄(A) ≤ 0.392352 — INDEPENDENT RE-DERIVATION (PROVED from CITED
ESP).** Let B = {n: n = p + 2^k}. (i) *Parity:* even members of B require p = 2
(n = 2 + 2^k, O(log N) many) or k = 0 (n = p + 1, ≤ π(N) = o(N)); so |B ∩ odd ∩ [1,N]|
≥ |B ∩ [1,N]| − o(N), hence liminf density of B_odd ≥ 0.107648 — the "even members
= p+1-type, o(X)" parity argument in the digest is CORRECT (and robust to whether ESP
allow k = 0). (ii) *Shift:* C = B_odd + 2; counting shifts by O(1), so liminf density of
C ≥ 0.107648. Discard members from k = 0 (m = p + 3) and k = 1 (m = p + 4): both ⊆
shifted primes, o(N). Every remaining m = p + 2^k + 2^1, k ≥ 2 — odd, with a
DISTINCT-exponent, both-exponents-≥ 1 representation, hence representable under EVERY
convention for #9's form (Bloom's k, l ≥ 0; equality allowed or not). So the odd
representable set R has **liminf** density ≥ 0.107648. (iii) *Complement:* A ∩ R = ∅ and
A ∪ R ⊆ odds ⟹ |A ∩ [1,N]| ≤ N/2 + O(1) − |R ∩ [1,N]|; taking limsup:
  **d̄(A) ≤ 1/2 − liminf_N |R ∩ [1,N]|/N ≤ 1/2 − 0.107648 = 0.392352.**
The load-bearing bookkeeping is exactly the blind audit's (10): an UPPER bound on the
upper density of A needs a LOWER bound on the LOWER density of the representables —
which is precisely what ESP's liminf statement supplies. No step uses upper density of
B. CLEAN. Grade: **PROVED** (given CITED ESP Thm 1). *Status caveat:* I find this chain
stated nowhere (DSZ do not discuss upper density; Bloom's page does not list it) — treat
as folklore-immediate, our PROVED-partial record of the program, NOT claimed novel
without a dedicated search. It is the direct partial on #9's actual question (§2.5).

**2.5 Bloom DB #9 — CONFIRMED** (page fetched 2026-07-21 with full text): status OPEN
("This is open, and cannot be resolved with a finite computation"); statement: "Let A be
the set of all odd integers ≥ 1 not of the form p + 2^k + 2^l (where k, l ≥ 0 and p is
prime). **Is the upper density of A positive?**"; **"This page was last edited 07 April
2026"** ✓ digest's 2026-04-07. References on page: Crocker [Cr71] (≫ log log N), Pan
[Pa11] (≫_ε N^{1−ε}) — DSZ 2026 NOT yet incorporated (page predates it). Also on page:
Erdős's belief that covering systems cannot prove positive density (representables in
every infinite AP); OEIS A006286; Guy A19; recommended citation "T. F. Bloom, Erdős
Problem #9, https://www.erdosproblems.com/9, accessed 2026-07-21". Note the DB question
is exactly UPPER density — so §2.4's bound is a direct partial on the DB-stated
quantity, and the program's target ("0.392352 → 0") = answering #9 in the negative.

**2.6 Priority hygiene (DSZ overlap sweep) — NO COLLISION.** DSZ improve the LOWER
bound on the exceptional set (Crocker→Pan lineage); our program targets the upper
density of A (dispersion/Lemma R side). No DSZ statement overlaps any banked or open
item of ours. Technique adjacency worth logging: their cyclotomic-divisor sum
Σ_d 1/q_d < ∞ (Stewart) is the same ord_q(2) infrastructure genre as our banked
Romanoff order sum Σ μ²(q)/(φ(q)·ord_q(2)) < ∞ and W(M) = rad Π(2^r − 1); their
growing-W exceptional class β mod W(x) is the structural reason Pan/DSZ mass is
INVISIBLE at fixed W — consistent with (and motivating) our fixed-W-then-limit
architecture: any d̄(A) = 0 proof must cohabit with x^{1−o(1)} exceptional mass living
in growing-modulus classes, which o_W(1)-per-fixed-W statements do.

## §3. The six blind audits' reconstructions ↔ our chain (correspondence of record)

(Graded against the U7 digest + mission-prompt identifiers only — the six windows' full
texts are not on disk; per §94 these are ROLE correspondences, NOT glued identifications
of formulas. All six returned "NOT RESOLVED" ✓ our grading; none found an overclaim ✓.)

| Blind audits' node | Our chain's node | Correspondence status |
|---|---|---|
| Truncation of the exponent/summation ranges | banked truncation | they grade PROVED; matches bank |
| Prime-power removal (p^α → p) | banked prime-power removal | they grade PROVED; matches bank (Pan §2.1 uses the same move in reverse — N* vs N) |
| W-local model / local-factor comparator | β_{d,W}, S₂/S_W singular series | they grade PROVED; matches bank |
| (R) / (LM) / δ_W → 0 (lower-tail side hypothesis) | (3.2)-role: the quantile floor c_ℓ > 0 discipline | SAME ROLE — the unproved lower-tail node; three namings across audits |
| (QF) / (MS) / (AT) / (V) (W-conditioned quadratic-form/variance/dispersion estimate) | (QF) + Lemma R (masked-PP after U5's cross/model closure) | SAME ROLE — the unproved dispersion node; four namings across audits ≅ our four packagings (Walsh-E / LIFT-HARD / multitorus-L2 / masked minor-arc) |
| e_W/c_W² ratio caution (one audit) | our c_ℓ² division discipline | SAME CONTENT, better display on their side (see R2) |
| c_W-min-floor formulation (the 39m audit) | our quantile-based c_ℓ floor | equivalent-role, structurally sharper display (see R1) |
| mod-3 between-class variance refutation | NEW to us — now W18-GLOBALVAR (§1.5) | the batch's one structural element we LACKED; adopted |
| transfer criterion + dyadic descent | banked | they grade PROVED; matches bank |

Independent convergence of six blind reconstructions on the same two open nodes
((3.2)-role + (QF)/Lemma-R-role) is the strongest external evidence to date that the
decomposition is CANONICAL — the frontier is not an artifact of our route.

**RECOMMENDATIONS (display tightening only; no mathematical change; for the next
side-hypothesis ledger revision):**
- **R1 (c_W-min-floor):** state (3.2) additionally in explicit min-floor form:
  c_W := min over admissible classes of the normalized class mass; hypothesis
  "liminf c_W > 0 along the W_ℓ chain" — with a one-line proof of equivalence to the
  quantile form. Rationale: the min-floor form is what the blind 39m audit found
  independently; it composes directly with §1.5's wall (the wall is exactly the
  statement that UNCONDITIONED means are not class-constant, so a min over classes is
  the honest floor object).
- **R2 (ratio budget):** add an explicit display "(RB): e_W/c_W² → 0 along W_ℓ" to the
  ledger, where e_W is the aggregated o_W(m⁴) error at fixed W — making the
  error-vs-squared-floor budget a SINGLE tracked quantity instead of an implicit
  consequence of the c_ℓ² division. Rationale: one blind audit flagged precisely this
  ratio as the place where fixed-W-then-limit arguments silently die; our discipline
  already enforces it, but no single display asserts it.

## §4. DIGEST ERRATA (transcription-level; for the next MATH_NOTES touch — content
## unaffected, both errata are in the LITERATURE lines of §125/U7(c)(iv), not in any
## proof node)

- **E-U7-1 (Pan shape):** §125 + U7(c)(iv) render Pan's bound with a square root:
  X·exp(−C√(log X·log₄X/log₃X)). WRONG — actual (verbatim, two independent sources):
  X·exp(−C·log X·(log₄X/log₃X)). The X^{1−o(1)} consequence is unaffected.
- **E-U7-2 (DSZ shape):** §125 + U7(c)(iv) render DSZ as
  ≫ X·exp(−(4+η)(log log X)(logloglog X)/log X). WRONG (that would assert positive
  density) — actual: ≫_η X·exp(−(4+η)·(log₃X/log₂X)·log X). Lower-bound-only status and
  "active this month" reading unaffected.
- Both errata trace to the blind audits' quotes ("the blind audits quote slightly
  different shapes" — the mission prompt's suspicion CONFIRMED); the digest inherited
  them. No banked item consumes either shape.

## §5. BANK CANDIDATES OUT OF THIS AUDIT / NOT BANKED

BANK: **W18-GLOBALVAR** (§1.5; proved wall + numerics + provenance); the **d̄(A) ≤
0.392352 chain** (§2.4; PROVED-partial of record, folklore-caveat attached); the four
citation cards (Pan / DSZ / ESP / Bloom-DB with verbatim statements and access date);
the DSZ technique-adjacency note (§2.6); recommendations R1/R2 (§3) as ledger edits.
NOT banked: any identification of the blind audits' (QF)/(MS)/(AT)/(V) formulas with our
(QF) beyond role-correspondence (texts not on disk); anything touching u5/u6/batch3-lift
scope (cross/model closure, adversary walls, HBP, lift verification — running audits,
untouched here).

DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED. Vault only.
