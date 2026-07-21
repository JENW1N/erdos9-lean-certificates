# FABLE REENG S1 — CARTOGRAPHER: exact map of the shallow corner
(2026-07-18, night. Task S1 of the re-engineering squad, downstream of
FABLE_CORNER_VERDICT.md / MATH_NOTES §70. Every load-bearing display below was
re-read tonight in its source file; grades fail-closed: PROVED / PROVED-route /
CITED / HEURISTIC. This file is the only write; workspace otherwise read-only.)

## §0. Executive summary

1. **The corner** 𝒞 := {tower cells (j,s) : ϑ_j + ϑ_s < 2/15}, ϑ_j := j/A,
   ϑ_s := s/A (A = log₂x), is the triangle 2 ≤ j, 3 ≤ s, j+s < (2/15)A.
   It contains ≈ (8/25)² = **10.24 % of the tower's cells** and its
   sieve-capped share of the (REQ″) budget is
   **(c₁/12)(8/25)⁴·L⁴x ≈ 8.74·10⁻⁴·c₁·L⁴x** (≈ 0.022–0.028·L⁴x at P1's
   fail-closed c₁ ≈ 25–32) — a positive constant against a demand of o(L⁴x).
   After every closable cell is closed, the corner controls **100 % of the
   residual obstruction** to Var* = o(Ā⁴x). [PROVED arithmetic, §1]
2. **Envelope sensitivity (route C priced):** corner mass scales as (c*)⁴,
   c* = 1 − 2/b₀. The entire GM revolution (12/5 → 30/13, Δb ≈ 0.09) kept
   77–100 % of the corner alive in mass terms; even a hypothetical b₀ = 2.05
   — beyond any named target — leaves ≈ 10⁻⁶·c₁ of the normalized budget:
   Θ(1), never o(1). **Envelope progress shrinks quartically and closes at
   exactly b₀ = 2 and nowhere sooner.** [PROVED arithmetic, §2]
3. **i₀ = 4** (conductor 2⁴ = 16): the Postnikov machinery of our files
   structurally begins at conductor 8 (chart exists, j ≥ 3) but its first
   oscillatory characters and its first cell inside any cancellation claim
   are at conductor 16; conductors ≤ 8 (= 𝓧₈, all real) are excluded from
   every cancellation claim by the standing routing rule. [PROVED census, §3]
4. **The full residue statement (ζ-DH-𝒲) with the character list closed:**
   density hypothesis in ε-form, T-aspect only, on σ ∈ (1/2, 25/32), for
   exactly FOUR fixed L-functions: ζ and the three real primitive characters
   of conductor dividing 8 — χ₋₄, χ₈, χ₋₈. Equivalently: **the family DH at
   the single fixed modulus q = 8.** [§4]

---

## §1. The corner cells and their exact role in P2-1's budget

### 1.1 Definition and enumeration [PROVED]

Tower (of record, θ = 5/12): cells (j,s), 2 ≤ j, 3 ≤ s, j + s ≤ L,
L = ⌊θ(A−1)⌋ (P1/AUDIT_W13_1 §A convention; the lemma covers j+s ≤ θA ⊋).
Corner:

    𝒞 := {(j,s) in tower : ϑ_j + ϑ_s < 2/15},  i.e.  j + s < (2/15)·A.

- Nonempty for all large x; a discrete triangle with legs ≈ (2/15)A ≈ 0.133·A.
- Cell count: |𝒞| ≈ ((2/15)A)²/2, vs tower ≈ L²/2 = ((5/12)A)²/2, i.e. the
  corner is (8/25)² = 64/625 = **10.24 %** of all tower cells.
- Every corner cell has window y = 2^{j+s} < x^{2/15} and per-cell binding
  height T₁ = x/y > x^{13/15}: bounded-to-tiny conductor budget at height
  x^{1−o(1)}.

Why this is the corner (the absorbability arithmetic, per level): the §5.3
imprimitivity regrouping charges conductor level 2^{j''} ≤ 2^j at the binding
block T₁ = x/y with product 2^{j''}T₁ = x^{1−ϑ_s−ϑ_j+ϑ_{j''}}; with envelope
peak b₀ the level is absorbable iff b₀(1−ϑ_s−ϑ_j+ϑ_{j''}) < 2, i.e.

    ϑ_j + ϑ_s − ϑ_{j''} > 1 − 2/b₀ = 2/15   (b₀ = 30/13).

[FABLE_CORNER_R1.md §2.3, PROVED there from the §5.4 bracket.] For the fixed
small levels (j'' = O(1), ϑ_{j''} = o(1)) — which include ζ — this is exactly
ϑ_j + ϑ_s > 2/15. Below the line the integrand is a positive power of x:

> "If b(σ)(1−c) − 2 > 0 anywhere with 1−σ ≥ const, the integrand is a
> positive power of x and (CORE) fails."   [WGEN_PIECEWISE.md §0.2]

Worst-case pricing at the corner floor (j = 2, s = εA, σ = 7/10):
(30/13)(1−ε) − 2 ≈ 4/13, loss ≈ x^{(3/10)(4/13)} = **x^{6/65}**
[FABLE_CORNER_R1.md §2.3, verified arithmetic].

### 1.2 The budget display and the corner's share [PROVED arithmetic]

The consumer is Theorem P2-1's split — quoted verbatim:

> "*Proof.* Fix c > 0. Split (REQ″) = Σ_{j,s} s²2^{−s}|Φ_{j,s}| at s = cA. …
> Cells with s < cA: the unconditional Fejér+sieve bound |Φ_{j,s}| ≤ c₁2^sx
> [CITED P1 §5.1] gives Σ_j Σ_{s<min(cA,L−j)} c₁s²x ≤ c₁x·[ Σ_{j≤L−cA}(cA)³
> + Σ_{j>L−cA}(L−j)³ ]/3 ≤ c₁x·[L(cA)³ + (cA)⁴/4]/3 = (c/θ)³·(1 + c/(4θ))·
> (c₁/3)·L⁴x·(1+o(1)) … Hence for every fixed c:
>     limsup_x (REQ″-sum)/(L⁴x) ≤ (c₁/3)(c/θ)³(1+c/(4θ)).
> Let c → 0 (double limit, standard diagonal): the limsup is 0, i.e. the
> (REQ″) sum is o(L⁴x) = o(Ā⁴x)·(κ_θ-const)"
>                                       [PHASE2II_BLUEPRINT.md §5.2]

The corner's capped mass under the same sieve bound (the only bound available
there — no audited mechanism gives Φ = o(2^sx) in 𝒞):

    Σ_{(j,s)∈𝒞} s²·c₁x = c₁x·Σ_{j≥2} Σ_{s: j+s<(2/15)A} s²
                       = (c₁/12)·((2/15)A)⁴·x·(1+o(1))
                       = (c₁/12)(8/25)⁴·L⁴x·(1+o(1))
                       ≈ 8.738·10⁻⁴·c₁·L⁴x.

Three calibrations of that number:
- vs the REQUIREMENT o(L⁴x): a positive constant — the Θ(1) share of
  FABLE_CORNER_VERDICT §4. At c₁ ∈ [25, 32]: contribution 0.0218–0.0280 to a
  limsup that must be 0.
- vs the total naive sieve cap of ALL cells (≈ c₁L⁴x/12): the corner is
  (8/25)⁴ ≈ **1.05 %** of the total capped mass — small-looking, but it is the
  part no closure touches.
- vs P2-1's own shallow-band price at c = 2/15 (the display above:
  ≈ 0.0118·c₁·L⁴x): the corner proper is ≈ 7.4 % of the band; the remaining
  ≈ 92.6 % of the band ({s < cA, ϑ_j+ϑ_s ≥ 2/15+δ}) IS closable by a
  Postnikov-only family theorem (conductors ≥ 2^{i₀}) + b₀ = 30/13 at the
  fixed levels, by the §1.1 per-level arithmetic. [PROVED-route; this is the
  verdict's "real partial progress" quantified.]

### 1.3 Role in the exceptional-set chain

Currency conversion (all CITED-W): (REQ″) = o(L⁴x) ⟹ Var* = o(Ā⁴x)
[PHASE2II §5.2] ⟹ d̄(E9) = 0 [E1 pipeline]; quantitatively the Chebyshev
consumer is E9-CONC Theorem B (d̄(E9 ∩ {𝔰 ≥ τ}) ≤ 4C_var/τ², banked with
Var* ≤ 188·Ā⁴x numeric). The corner therefore controls the entire gap between
the banked O(1)-variance and the needed o(1): **once every non-corner cell is
closed, the certified bound on Var*/(Ā⁴x) is exactly the corner constant, and
density zero does not follow.** No fraction of E9's mass can be attributed to
specific cells beyond this (the pipeline is one-directional: cells → Var* →
d̄; fail-closed we do not claim the corner "contains" exceptional mass, only
that it blocks the only audited route to killing it).

---

## §2. Envelope sensitivity: how far route C (b₀ ↓) gets, exactly

Mechanism [PROVED, W-GEN″]: any admissible envelope with global sup b₀ yields
W(c) for every fixed c > c* = 1 − 2/b₀, closing all cells with ϑ_s > c*; the
per-level arithmetic of §1.1 extends closure (given the Postnikov half) to
ϑ_j + ϑ_s ≥ c* + δ. The surviving corner is the c*-triangle; its budget mass
scales as (c*)⁴ (quartic — leg length to the 2nd power for count, ×s² weight).

| b₀ | provenance | c* = 1−2/b₀ | corner mass vs today | budget coef (×c₁·L⁴x) | absolute (c₁=25–32) | cells vs tower |
|---|---|---|---|---|---|---|
| 30/13 ≈ 2.3077 | TODAY: GM2 peak at σ = 7/10 (ERDOS9_NEW_CANON §5) | 2/15 ≈ 0.1333 | 100 % | 8.74·10⁻⁴ | 0.0218–0.0280 | 10.24 % |
| 16/7 ≈ 2.2857 | the σ = 3/4 local max; = target "flatten the hump on (11/16,3/4)" (WGEN_PIECEWISE §5 dial note) | 1/8 = 0.125 | 77.2 % | 6.75·10⁻⁴ | 0.0169–0.0216 | 9.00 % |
| 9/4 = 2.25 | Chen/Huxley seam value at σ = 7/9 (WGEN_PIECEWISE §1) | 1/9 ≈ 0.1111 | 48.2 % | 4.21·10⁻⁴ | 0.0105–0.0135 | 7.11 % |
| 20/9 ≈ 2.2222 | hypothetical (Huxley form at σ = 47/60) | 1/10 = 0.1 | 31.6 % | 2.76·10⁻⁴ | 0.0069–0.0089 | 5.76 % |
| 11/5 = 2.2 | hypothetical | 1/11 ≈ 0.0909 | 21.6 % | 1.89·10⁻⁴ | 0.0047–0.0060 | 4.76 % |
| 2.15 | hypothetical | 3/43 ≈ 0.0698 | 7.50 % | 6.55·10⁻⁵ | 0.0016–0.0021 | 2.80 % |
| 2.1 | hypothetical | 1/21 ≈ 0.0476 | 1.63 % | 1.42·10⁻⁵ | 0.00036–0.00045 | 1.31 % |
| 2.05 | hypothetical | 1/41 ≈ 0.0244 | 0.112 % | 9.78·10⁻⁷ | 2.4–3.1·10⁻⁵ | 0.34 % |

Readings [PROVED arithmetic]:
- **The map b₀ ↦ surviving share is steep but never zero.** Halving the
  excess (b₀−2): 0.31 → 0.15 kills ≈ 89 % of today's corner mass; but the
  closure condition is c* = 0 ⟺ b₀ = 2 exactly. P2-1 prices every fixed
  c* at a positive constant ("no fixed-c lemma closes the requirement; the
  family {W_c : c > 0} does" — PHASE2II §5.3): **route C shrinks, never
  closes.** This confirms and quantifies FABLE_CORNER_VERDICT §3's clause.
- Historical calibration: the record arc "nothing → 1/4 → 1/6 → 1/7 → 2/15"
  (ERDOS9_NEW_CANON §5) spans the entire post-Huxley-to-post-GM era of
  zero-density technology and moved the corner mass by a factor (2/15 : 1/4)⁴
  ≈ 0.08 — i.e. ~92 % of the 2019-era corner is already gone, and what
  remains still carries Θ(1) of the budget. The remaining b₀-road to 2 is
  family-Lindelöf-strength (OPEN_PROBLEM_9 §6).
- Secondary shrink, for completeness: as c* ↓ the σ-window needing b → 2
  also narrows (W-DH″ §6 refinement: 𝒲_c = [1/2+3c/2, σ₊(c)] ↑ 𝒲 as c ↓ 0),
  binding always at the envelope peak (today σ = 7/10). This does not change
  the (j,s)-side conclusion.

---

## §3. i₀ determined: where the Postnikov machinery actually operates

Three independent, file-anchored floors; the binding one is the routing rule.

1. **Chart floor: i ≥ 3 (conductor 8).** The classical Postnikov hypothesis
   (χ mod p^s, s ≥ 2) fails verbatim at p = 2: "Fails at p = 2: log₂ on
   1+2ℤ₂ has kernel {±1} … The chart must shrink to 1+4ℤ₂"
   [TWELFTH_P2_FULL.md §1, MW Lemma 2 discussion]. The p = 2 replacement,
   Lemma 2₂ (= PHASE2II Theorem 1), holds "for every primitive χ mod 2^n,
   n ≥ 3, there is an ODD a₀ (unique mod 2^{n−2})" — and PHASE2II §1.1
   requires j ≥ 3 for the group structure {±1}×⟨5⟩. LEMMA_J2.md line 23:
   "Throughout q := 2^j, j ≥ 3." So NOTHING Postnikov exists below
   conductor 8. [PROVED]
2. **Oscillation floor: i ≥ 4 (conductor 16).** At n = 3 the log-datum a₀
   lives mod 2^{n−2} = 2: the only primitive characters mod 8 are χ₈, χ₋₈ —
   REAL; the phase e(a₀λ/2) carries no oscillation for any Weyl/vdC/
   stationary-phase mechanism. "For j ≥ 4 there are NO real primitive
   characters mod 2^j" and the j = 4 sanity check "primitives: a₀ ∈ {1,3}
   × ε: four, none real" [PHASE2II §1.3, §1.5]. First genuinely oscillatory
   Postnikov level: conductor 16. [PROVED]
3. **Routing floor (the operative one): i₀ = 4.** The standing rule:
   > "**Routing rule (used throughout):** 𝓧₈ is excluded from every
   > cancellation claim over the family and routed to main terms"
   [PHASE2II §1.3], 𝓧₈ = {χ₀, χ₋₄, χ₈, χ₋₈} = all characters of conductor
   ≤ 8. Every cancellation theorem in the corpus (E-I §3.2, J₂, FC-1/FB-2-LV
   coset systems, the kernel evaluations) operates on the complement — i.e.
   on conductors ≥ 16. [PROVED census]

**Conclusion: i₀ = 4.** The Postnikov half of any completion covers primitive
conductors 2^i, i ≥ 4; the excluded levels are exactly conductor 1 (ζ), 4, 8.
(Conductor 2 has no primitive character.)

Fail-closed caveats:
- The completed-kernel machinery carries a quantitative convenience threshold
  ñ ≥ 20 ("Small ñ is always covered by the trivial bound |K_χ| ≤ q̃^{1/2}
  and absorbed into constants", TWELFTH_P2_FULL §7 standing hypotheses).
  This affects constants only, not the residue list: levels 4 ≤ i < 20 stay
  inside the cancellation claims. [PROVED]
- i₀ = 4 is the FLOOR the files support, not a promise that a future family
  theorem reaches it: in the PROVED regime (FB-2, σ ≥ 25/32) the
  small-conductor/principal part is discharged by CITED ζ theorems, not by
  Postnikov ("Kerr Thm 16 [CITED, principal pairs only — … the statement IS
  the ζ-case]", THEOREM_FB2 §1; AUDIT_TE1 χ₀-branch). If a future Postnikov
  theorem only operates from some larger absolute depth i₀′ > 4, the residue
  list of §4 enlarges to the (still finitely many) primitives of conductor
  < 2^{i₀′} — count 4 + Σ_{4≤i<i₀′} 2^{i−2}. The STATEMENT below is the
  minimal (floor) version.

---

## §4. The full residue statement, characters enumerated

**(ζ-DH-𝒲) [the exact residue; OPEN].** For every ε > 0, uniformly for
σ ∈ (1/2, 25/32) and all T ≥ 2:

    N(σ, T, ζ)      ≪_ε  T^{(2+ε)(1−σ)},
    N(σ, T, χ₋₄)    ≪_ε  T^{(2+ε)(1−σ)},
    N(σ, T, χ₈)     ≪_ε  T^{(2+ε)(1−σ)},
    N(σ, T, χ₋₈)    ≪_ε  T^{(2+ε)(1−σ)},

where the finitely many characters are EXACTLY the three real primitives of
2-power conductor (the only ones that exist):
- **χ₋₄**: conductor 4, χ₋₄(n) = (−1)^{(n−1)/2} = (−4|n), odd;
- **χ₈** : conductor 8, χ₈(n) = (−1)^{(n²−1)/8} = (2|n) = (8|n), even;
- **χ₋₈**: conductor 8, χ₋₈ = χ₋₄χ₈ = (−8|n), odd.

**Equivalent compact form [PROVED equivalence]:** Σ_{χ mod 8} N(σ,T,χ)
≪_ε T^{(2+ε)(1−σ)} on the same window — i.e. **the family density hypothesis
at the single fixed modulus q = 8**. (Legitimate because zeros with σ > 0 of
an imprimitive L(s,χ) are exactly the zeros of the primitive L-function: the
Euler factor 1 − χ_prim(2)2^{−s} is ≡ 1 when 2 | cond and vanishes only on
σ = 0 — LEMMA_W13_PROOF §5.1. The family mod 8 = 𝓧₈ exactly.)

Bookkeeping notes, all fail-closed:
- **Window:** (1/2, 25/32) per the corrected canonical statement
  [OPEN_PROBLEM_9 §2, 2026-07-18 correction]. ERDOS9_NEW_CANON Pincer P1
  carries the pre-FB-2 window (1/2, 21/26); FB-2 tier (ii) shrinks the needed
  strip edge to 25/32 modulo its listed debts + G5. Binding point σ = 7/10
  under EITHER window; the verdict is window-independent
  [FABLE_CORNER_VERDICT §3].
- **Known part:** σ ≥ 25/32 — at ζ by Bourgain (2000), and for the whole
  fixed-modulus family by THEOREM FB-2 tier (ii) (PROVED pending listed
  debts + G5; tier (i) unconditional-modulo-debts from 29/37). Below 25/32
  nothing: "the family's extra dials 'none available at ζ'" [THEOREM_FB2 §7].
- **ε-form is the legitimate hypothesis shape:** the window is bounded away
  from σ = 1 (1−σ > 7/32), so (T)^ε absorbs into the exponent with bump
  ≤ (32/7)ε — same mechanism as WGEN_PIECEWISE §6; per fixed c one takes
  ε < 2c/(1−c) (LEMMA_W13_PROOF §8.3).
- **What consumes it:** the corner cells only. In-cell demand at level
  2^{j''} ∈ {1, 4, 8}: δ = 2 − (2+ε)(1−ϑ_j−ϑ_s+ϑ_{j''}) ≥ 2(ϑ_j+ϑ_s) − O(ε)
  > 0 — positive for every fixed c with ε small, which is exactly what the
  P2-1 diagonal needs. T-aspect only, no conductor aspect: this is the
  restricted ζ-class DH, and no conductor-subdivision mechanism applies
  ("the ζ-case has no conductor to subdivide", THEOREM_FB2 §7).
- **The conjunction that completes #9** (restating the verdict with i₀ now
  concrete): d̄(E9) = 0 ⟸ [family DH, ε-form, conductors 2^i, i ≥ 4,
  σ ∈ 𝒲 — Postnikov-reachable half] ∧ [(ζ-DH-𝒲) as above]. The second
  conjunct is famous-hard (contains ζ-DH on (1/2, 25/32), open since
  Bourgain 2000 at the edge; GM 2024 = 30/13 at the binding σ = 7/10).

---

## §5. Consequences for the routes (spend guidance)

- **Route A (prove ζ-DH-𝒲):** now a maximally clean target — four fixed
  L-functions, one modulus (q = 8), one strip, ε-form. But it is exactly the
  classical almost-all-short-intervals barrier at window x^{o(1)}
  (calibration: the j = 0 threshold reproduces Selberg–Huxley x^{1/6+ε},
  MATH_NOTES §70 / LEMMA_W13 §2.2). Famous-hard; not a program-sized target.
- **Route B (re-engineer to avoid 𝒞):** the map says precisely what must be
  avoided: a variance/consumer identity whose (REQ″)-weights vanish (or decay
  summably) on the triangle j+s < c*A, for some path with c* > 0 fixed —
  then W-GEN″ at TODAY'S envelope closes everything else unconditionally
  modulo the Postnikov half. Equivalently: kill or re-route the s²2^{−s}
  weight mass of ≈ 8.7·10⁻⁴·c₁·L⁴x sitting on 10.24 % of the cells.
  R1 §4 already noted the j-sum in (REQ″) is "essentially flat" — the
  re-engineering must come from the CONSUMER side (E1 pipeline / Var*
  derivation), not from re-weighting inside P2-1. Unattacked; no audited
  file contains a variant. **This is the open front this map feeds.**
- **Route C (envelope):** priced in §2 — real, quartically effective,
  intrinsically non-closing. Correct spend posture: Summit 1 remains valuable
  (every δ > 0 at σ = 7/10 shrinks the corner AND helps both halves of the
  conjunction, envelope-form being conductor-indifferent), but it can never
  be the closer.

## §6. Fail-closed inventory

PROVED here: §1 corner enumeration + budget arithmetic (from P2-1's quoted
display + the sieve cap; sums re-derived); §2 table (exact rationals,
quartic law); §3 census (three floors, i₀ = 4); §4 equivalence of the
four-character and mod-8 forms. PROVED-route: §1.2's claim that the
non-corner shallow band closes under [Postnikov half + b₀] (per-level
arithmetic of R1 §2.3; not re-run against the full §5.4 repair ledger
tonight). CITED-W: every quoted display (sources named inline; all re-read
tonight). HEURISTIC: none. NOT claimed: any progress on routes A/B/C; any
statement that a Postnikov proof reaching i₀ = 4 exists (floor only, §3
caveat); any attribution of exceptional-set mass to specific cells (§1.3).

NO PUBLISHING (standing directive) — vault only.
