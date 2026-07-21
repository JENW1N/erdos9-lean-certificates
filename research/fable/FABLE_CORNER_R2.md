# FABLE CORNER — READER 2 (statement side): where DH is stated/invoked, and whether the stated uniformity is consumed
(2026-07-18. Task: determine the exact (j,T) regime in which the family density hypothesis
(DH) is actually invoked by the audited conditional chain DH ⟹ W(c) ∀c ⟹ (P2-1) Var* ⟹
(E1 pipeline) d̄(E9)=0, and whether the small-conductor part — including the principal
character/ζ — is DH-load-bearing or absorbable. Fail-closed; every claim quoted from the
audited files.)

## VERDICT: NEEDS-ZETA-DH

The audited chain consumes the zero-density input at every node (j,s) of the binding
tower, with the dominant block at height T₁ = x/y satisfying 2^j·T₁ = x^{1−c}. The
tower includes j = 2, 3, … (P2-1 sums "levels j ≤ L − cA"), so at the low-j nodes the
DH-strength bound is invoked at BOUNDED conductor and T a fixed power of x → all T.
The zero sum bounded there explicitly contains the ζ-zeros (χ₀'s zeros ARE ζ's zeros in
the proof's own display), and no step bounds the small-conductor levels separately at
unconditional strength in the c → 0 limit; with the current unconditional exponent the
small-conductor part fails exactly below c = 1 − 2/(30/13) = 2/15 — which is precisely
the banked unconditional dial. The stated uniformity "all j, T ≥ 2" in OPEN_PROBLEM_9
§2 is therefore NOT an overstatement: the program, as audited, can at best reduce #9 to
a hypothesis containing the restricted ζ density hypothesis on σ ∈ (1/2, 25/32).

---

## 1. Every place the DH is STATED (statement-side census)

1. **OPEN_PROBLEM_9.md §2 (lines 20–21):**
   "Σ_{χ mod 2^j} N(σ, T, χ) ≪_ε (2^j · T)^{2(1−σ) + ε}, UNIFORMLY for σ ∈ (1/2, 25/32)
   and all j, T ≥ 2."
   Hybrid (qT)-aspect, T unrestricted relative to j. The sum is over ALL χ mod 2^j
   (imprimitives and χ₀ included).

2. **W13_CONSOLIDATION.md, THEOREM W-GEN / W-DH (lines 7–27):** the hypothesis slot is
   "the 2-power-family hybrid zero-density bound N_q(T,σ) = Σ_{χ mod q} N(σ,T,χ) ≪
   (qT)^{b(1−σ)} log^A(qT) valid on σ ∈ [1/2, 1)"; THEOREM W-DH = "the density
   hypothesis b = 2 for the 2-power character family alone" ⟹ W(c) ∀c > 0 ⟹ (P2-1)
   Var* = o(Ā⁴x) ⟹ (E1 pipeline) density zero.

3. **ERDOS9_NEW_CANON.md §4, Pincer P1 (lines 239–242):**
   "(DH-𝒲) ∀ϵ>0: Σ_{χ mod 2^j} N(σ,T,χ) ≪_ϵ (2^jT)^{(2+ϵ)(1−σ)} on 𝒲 ⟹ W(c) ∀c > 0 ⟹
   (P2-1) Var* = o(Ā⁴x) ⟹ (E1 pipeline) d̄(E9) = 0." Also Summit 1 (line 83): "For the
   family {χ mod 2^j}, uniformly in T ≥ 2 …" — same hybrid convention.

4. **MATH_NOTES.md §35/§37/§38, §57:** W-DH (line 1179), W-DH″ window form (line 1247),
   the pincer P1 (line 1306), payout chain (line 2084: "DH-𝒲 ε-form ⟹ W(c) ∀c ⟹ Var*
   ⟹ d̄(E9) = 0: signed off end-to-end"), and WINDOW_STRIKE's named target (line 1299:
   "For the family {χ mod 2^j}, uniformly in T ≥ 2 …").

5. **Proved pieces (FB-2, TE-1):** DH proved for σ ≥ 25/32 (family, 2-power conductors),
   stated in the same hybrid all-T form; see §4 below for how their small-conductor part
   is discharged.

In all five statement sites the family sum includes the principal character and all
imprimitives, and T is a free parameter. Whether that is over-statement is decided by
the consumption step:

## 2. (a) The exact display where the zero-density input enters — and its (j,T) regime

**The unique consumption point is LEMMA_W13_PROOF.md §5.3–§5.4** (the (CORE) estimate
feeding (UP) → Φ_{j,s} → (W_c) → P2-1 → Var* → E1 pipeline). §5.3 defines the input:

> "(D_b)   N_q(T,σ) := Σ_{χ mod q} N(σ,T,χ) ≪ (qT)^{b(1−σ)} log^{A₀}(qT),  σ ≥ 1/2."

§5.4 inserts it into the zero-sum (5.2.1), dyadically in T₁ = 2^i ≤ x, and the decisive
display is the **j-uniformity identity** (LEMMA_W13_PROOF.md §5.4, lines 381–386):

> "**The j-uniformity identity:** for the dominant range T₁ ≤ x/y,
>     2^j·T₁ ≤ 2^j·x/y = x/2^s ≤ x^{1−c},    c = ϑ_s := (s log 2)/𝓛 ≥ 1/3,
> so the modulus–height product NEVER sees j: b·log(2^jT₁) − 2𝓛 ≤ −(2 − b(1−c))𝓛 =: −δ₀𝓛
> with δ₀ = 2 − b(1−ϑ_s)"

Regime read-off:
- (D_b) is invoked at every tower node "uniformly over the binding tower (2 ≤ j,
  j+s ≤ θA, 2^s ≥ x^c, θ = 5/12)" (W13_CONSOLIDATION lines 10–11), for all dyadic
  heights T₁ ≤ x (the explicit formula §5.1 is truncated at T = x), dominant block
  T₁ = x/y with 2^jT₁ = x/2^s = x^{1−c}.
- **T is bounded by a power of x, NOT by any power of 2^j.** At a fixed low level
  (j = 2 is in the tower), T₁ = x^{1−c}/2^j — a genuine power of x at bounded conductor.
- P2-1 (PHASE2II_BLUEPRINT.md §5.2, lines 393–394) sums exactly these nodes: "Cells with
  s ≥ cA (present only at levels j ≤ L − cA): by (W_c), …" and requires (W_c) for EVERY
  fixed c > 0 (line 413: "no fixed-c lemma closes the requirement; the family
  {W_c : c > 0} does"). Positivity of δ₀ = 2 − b(1−c) forces b < 2/(1−c); the c → 0
  limit demanded by P2-1 forces b → 2 — DH-strength — with the binding block at
  2^jT₁ = x^{1−c} for ALL j down to j = 2, i.e. T₁ → x^{1−o(1)} at conductor O(1).
  MATH_NOTES line 1177–1178 confirms the binding nodes are the low-j ones ("fails below
  c = 1/4 at dominant low-j levels").

So: the answer to (a) is **genuinely all T independent of j** (up to the harmless
per-x truncation T ≤ x): the DH is consumed at small conductor and large height.

## 3. (b) Imprimitive characters and the principal character

- **Imprimitivity (LEMMA_W13_PROOF.md §5.3, lines 367–369):** "Imprimitivity: zeros at
  level 2^j are zeros of the underlying primitive characters; summing (D_b) over
  conductor levels 2^{j''} ≤ 2^j costs ≤ min(j, geometric) ≪ 𝓛, absorbed into
  log^{A₀+1}." The decomposition is by primitive level, but **every level — including
  j'' = O(1) — is charged with the SAME exponent b.** There is no split of the form
  "small level via 30/13, deep level via Postnikov-DH."
- **The principal character:** χ₀ is separated ONLY for (i) its main term (§4.3 lines
  298–308: M_{χ₀} = y' + O(y𝓛^{−7})) and (ii) its zero-free region (§5.5 line 415:
  Vinogradov–Korobov). Its ZEROS remain inside the (5.2.1) zero-sum via §5.1 line 335:
  "For χ = χ₀: L(s,χ₀) = ζ(s)(1−2^{−s}); … W̃_{χ₀}(u) = −Σ_{ζ: |γ|≤x} I_ρ(u) + O(y𝓛^{−7})"
  — the ζ-zeros are counted by the same N_{2^j}(2T₁,σ) = Σ_{χ mod 2^j} N(σ,T,χ), which
  by definition includes χ₀. The xy²𝓛^{−14} χ₀-term in (5.2.1) is only the model error,
  not the ζ-zero sum.
- **Absorbability of the small-i part — quantified, and it FAILS in the c → 0 limit:**
  with any unconditional b₀ at the small levels, the low-j node requirement is
  δ₀ = 2 − b₀(1−c) > 0, i.e. c > 1 − 2/b₀. With today's record b₀ = 30/13 (the σ = 7/10
  peak; OPEN_PROBLEM_9 lines 34–36) this is c > 2/15 — EXACTLY the banked unconditional
  dial (ERDOS9_NEW_CANON §4 line 226: "W(c) for every fixed c > 2/15 — AUDITED";
  MATH_NOTES line 2086). In other words: the small-conductor part is not an absorbable
  error — it IS the binding obstruction. A Postnikov-only DH (primitive conductor 2^i,
  i ≥ i₀) leaves the levels i < i₀ needing b → 2 at T ~ x^{1−c}, which is the (window-
  restricted) ζ/fixed-L density hypothesis. The Postnikov mechanism never engages there:
  at a low-j tower node the family contains ONLY small-conductor characters.
- **Calibration witnesses inside the corpus (statement-side):**
  - MATH_NOTES lines 1170–1171: "At j = 0 the threshold formula reproduces the classical
    Selberg–Huxley x^{1/6+ε} exactly (external calibration)" — the j = 0 specialization
    of the same formula is the primes-in-short-intervals variance, whose c → 0 limit is
    the ζ-DH (Huxley 1/6 ↔ b = 12/5; ε-window ↔ b = 2).
  - THEOREM_FB2.md §7 (lines 378–398): the proved edge of the window is titled
    "Bourgain's 25/32 barrier": "What blocks going below 25/32 at ζ (and verbatim in
    our port)"; the family's three extra dials are "none available at ζ" and "the ζ-case
    has no conductor to subdivide." I.e. the DH-window edge 25/32 is set by the best ζ
    technology, because the low-conductor part of the family statement IS the ζ problem.
  - Where DH IS proved (σ ≥ 25/32), the principal/small-conductor part is discharged by
    CITED ζ theorems, not by Postnikov: THEOREM_FB2.md lines 58–59 ("Kerr Thm 16 [CITED,
    principal pairs only — the χ_r = χ_s diagonal, where the statement IS the ζ-case]")
    and AUDIT_TE1.md lines 52–53 ("The principal pair character (χ_r = χ_s) is NOT
    covered by this — but it is covered by Lemma 1's own χ₀ branch"). On (1/2, 25/32)
    no such unconditional ζ input exists — that is the open ζ-DH window.

## 4. (c) Consequence for the program

The stated uniformity "all j, T ≥ 2" is what the proof consumes; it is not an
over-statement. Setting j = O(1) in the hypothesized display (OPEN_PROBLEM_9 §2) yields
N(σ,T,ζ) ≪_ε T^{2(1−σ)+ε} on σ ∈ (1/2, 25/32) — the ζ density hypothesis below
Bourgain's 25/32 edge, open since 2000 (GM 2024 gives only 30/13 at the binding point
σ = 7/10). Therefore:

- A Postnikov-only theorem (primitive conductor 2^i, i ≥ i₀) would NOT close the
  pipeline: the binding low-j nodes remain, needing fixed-conductor DH at T ~ x^{1−c}.
- The current program can COMPLETE #9 only by ALSO proving ζ-DH (and DH for the finitely
  many fixed small-conductor characters, same technology) on (1/2, 25/32) — i.e. the
  honest form of Pincer P1 is: #9 ⟸ [restricted ζ-DH on (1/2, 25/32)] + [family DH at
  deep conductor, Postnikov-accessible]. The first bracket is a famous open problem in
  its own right; unconditionally, the program's road is exactly what ERDOS9_NEW_CANON
  Summit 1 says: lower the ENVELOPE (any b < 30/13 at σ = 7/10 helps both brackets
  simultaneously, since the consumption is envelope-form (D_b), indifferent to conductor).
- Nothing in this reading detracts from the audited conditional theorem as STATED — the
  hypothesis is clearly displayed with "all j, T ≥ 2" everywhere it is stated. What it
  settles is the classification question: the conditional theorem is a reduction to a
  hypothesis STRICTLY CONTAINING restricted ζ-DH, so "Postnikov-only closes #9" is
  false for the audited chain. VERDICT: NEEDS-ZETA-DH.

## 5. File/line ledger (for the referee)

- OPEN_PROBLEM_9.md lines 20–21 (hypothesis, "all j, T ≥ 2"), 30–36 (25/32 edge, 30/13
  binding at σ = 7/10).
- LEMMA_W13_PROOF.md: line 91 (tower "2 ≤ j"), §5.1 line 335 (χ₀'s zeros = ζ's zeros),
  §5.3 lines 361 ((D_b), sum over ALL χ), 367–369 (imprimitivity, same b every level),
  §5.4 lines 373–393 (the insertion; j-uniformity identity 2^jT₁ ≤ x^{1−c}; δ₀ =
  2 − b(1−ϑ_s)), §5.5 (χ₀ zero-free region only).
- W13_CONSOLIDATION.md lines 7–27 (W-GEN/W-DH statements), 10 (tower), 53–58 (c → 0 ⟺
  b → 2 uniformly).
- PHASE2II_BLUEPRINT.md §5.1–5.2 lines 386–413 (W_c over all levels j ≤ L − cA; every
  c > 0 needed; diagonal).
- ERDOS9_NEW_CANON.md lines 83–101 (Summit 1, uniformly in T), 226 (dial c > 2/15),
  239–242 (Pincer P1 display).
- THEOREM_FB2.md lines 58–59, 378–398 (ζ-case citations at the proved edge; "no
  conductor to subdivide" at ζ).
- AUDIT_TE1.md lines 22, 49–53, 103–104 (χ₀-branch handling in the PROVED regime).
- MATH_NOTES.md lines 1170–1171 (j = 0 Selberg–Huxley calibration), 1177–1178 (dominant
  low-j levels), 2084–2086 (payout chain + dial).

— READER 2 (statement-side), fail-closed. No workspace file other than this one written.
