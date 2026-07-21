# FABLE_R2_XILOC_LAW — the ξ_loc valuation law, proved (strikes R2 of FABLE_CUSP_VERDICT §5)
(2026-07-20, session b3ba2db7, task R2 of the §85 workflow. Converts FABLE_CUSP_F3.md §2
from verified-numerics to a complete proof: law stated, every min-valuation comparison
proved, tie cases handled, exact exceptional set enumerated. Fresh independent verifier
`r2_xiloc_check.py` (session scratchpad, output archived `r2_xiloc_out.txt`): exact
integer arithmetic (no modular truncation on the valuation checks), no code shared with
`f3_cusp*.py`; 7 germs ρ = 1..6 × 2^20 centers, ZERO failures. Grades fail-closed:
PROVED / PROVED-numerics / HEURISTIC. Model-level throughout: everything lives on the
closest-faithful model of FABLE_CUSP_F3 §0; the T1-ledger identification (R3) is untouched.)

## Headline

**The valuation law of the completion twists is now PROVED, in a form strictly sharper than
F3 §2's table.** Main theorem: for every resonant germ, the cusp fibre is EXACTLY the
stratum v₂(x₀) = 1 — every center with v₂(x₀) = 1 hits v₂(ξ_loc) = ρ+2, and no other
center does (v₂(x₀) = 0 gives exactly ρ; v₂(x₀) ≥ 2 gives ≥ ρ+3, unconditionally). The
class ρ+1 is never hit. For ρ = 1 and ρ = 2 the law is exact on every center with EMPTY
exceptional set; for ρ ≥ 3 the exceptional set (where the table gives a bound, not a value)
is exactly two explicitly-described substrata of the deep region v₂(ξ_loc) ≥ ρ+5, of
density 2^{−ρ} + 2^{−2ρ+1} ≤ 3/16, irrelevant to the cusp. Bonus (feeds R1): the residual
twist τ_loc = ξ_loc/2^{ρ+2} on cusp hits satisfies the PROVED closed form
τ_loc ≡ −δ (mod 4) for ρ = 1 and τ_loc ≡ 2−δ (mod 4) for ρ ≥ 2 — constant per germ,
upgrading F3 §4 item 1 (constancy) from PROVED-numerics to PROVED and reducing R1 to a
per-germ computation of k₁ mod 4.

## 0. Setting and hypotheses

Model of FABLE_CUSP_F3 §0 (flagged there as the closest faithful model; model-faithfulness
= R3, not touched here). Data:

- H = H₂ of FABLE_T1TWIST_P1 (I1): H(X) = Σ_{k≥3} (−1)^{k+1} 4^{k−3} X^k / k ∈ Z₂[[X]],
  convergent on Z₂ (term valuation ≥ 2(k−3) − v₂(k) → ∞).
- **Resonant germ** (A, A′, v): A, A′ ∈ Z₂^× (odd), d := A′ − A = 2^ρ δ with δ odd
  (ρ ≥ 1 is automatic: odd − odd is even), and v = 2^{ρ+1} η with η odd (the resonant
  stratum v₂(v) = ρ+1, FABLE_NU/CROSS_D_K4 normalization).
- Completion twist at center x₀ ∈ Z₂:  ξ_loc(x₀) := A·H′(x₀) − A′·H′(x₀ − v).
- Notation: e := v₂(x₀) ∈ {0, 1, 2, ...} ∪ {∞} (e = ∞ ⟺ x₀ = 0); when e < ∞ write
  x₀ = 2^e x_e with x_e odd; t := v₂(ξ_loc) − ρ (F3's table variable).

**Lemma 0 (closed form; PROVED).** H′(X) = X²/(1+4X) on Z₂.
*Proof.* Termwise differentiation (legal for convergent 2-adic power series on Z₂):
H′(X) = Σ_{k≥3} (−1)^{k+1} 4^{k−3} X^{k−1} = X² Σ_{j≥0} (−4X)^j = X²/(1+4X), the geometric
series converging since v₂(4X) ≥ 2 > 0. ∎
(This is the same closed form F3's instrument self-check verified at 24 random 50-bit
points; here it is proved. 1+4X ∈ Z₂^× for X ∈ Z₂, so H′ is Z₂-valued and denominators
below are units.)

## 1. The numerator identity

**Lemma 1 (PROVED).** For every x₀ ∈ Z₂,

  ξ_loc(x₀) = N(x₀) / D(x₀),  D(x₀) := (1+4x₀)(1+4(x₀−v)) ∈ Z₂^×,

  N(x₀) = −d·x₀² − 4d·x₀³ + 2A′v·x₀ + 4(2A′−A)v·x₀² − A′v² − 4A′v²·x₀
        =: T₁ + T₂ + T₃ + T₄ + T₅ + T₆   (in the displayed order).

In particular v₂(ξ_loc(x₀)) = v₂(N(x₀)), since D is a unit (indeed D ≡ 1 mod 4: each
factor is ≡ 1 mod 4).

*Proof.* By Lemma 0, ξ_loc = A·x₀²/(1+4x₀) − A′·(x₀−v)²/(1+4(x₀−v)). Over the common
denominator D the numerator is A x₀²(1+4x₀−4v) − A′(x₀−v)²(1+4x₀). Expand the second
product: A′(x₀² − 2vx₀ + v²)(1+4x₀) = A′[x₀² + 4x₀³ − 2vx₀ − 8vx₀² + v² + 4v²x₀].
Subtracting from A x₀² + 4A x₀³ − 4Av x₀² and collecting by monomial:
x₀²: (A−A′) = −d; x₀³: 4(A−A′) = −4d; x₀: +2A′v; x₀²v: −4A + 8A′ = 4(2A′−A);
const: −A′v²; x₀v²: −4A′v². This is N as displayed. ∎
(Independently re-verified: 300 random tuples in exact rational arithmetic, plus the
pre-expansion form A x₀²(1+4(x₀−v)) − A′(x₀−v)²(1+4x₀) agreeing integer-exactly, plus
N·D^{−1} ≡ A·H′(x₀) − A′·H′(x₀−v) mod 2^48 on 4096 centers × 7 germs — this last also
re-verifies Lemma 0 dynamically. This is F3 §2's formula, same signs, with 8A′−4A
factored as 4(2A′−A).)

## 2. Exact monomial valuations and the two cluster identities

Substituting d = 2^ρδ, v = 2^{ρ+1}η, x₀ = 2^e x_e (e < ∞), each term is an exact monomial
— a unit times an explicit power of 2 — with valuation:

| term | closed form | v₂ (exact) | unit |
|---|---|---|---|
| T₁ = −d x₀² | −2^{ρ+2e} δ x_e² | ρ + 2e | −δx_e² |
| T₂ = −4d x₀³ | −2^{ρ+3e+2} δ x_e³ | ρ + 3e + 2 | −δx_e³ |
| T₃ = 2A′v x₀ | 2^{ρ+e+2} A′η x_e | ρ + e + 2 | A′ηx_e |
| T₄ = 4(2A′−A)v x₀² | 2^{ρ+2e+3} (2A′−A) η x_e² | ρ + 2e + 3 | (2A′−A)ηx_e² |
| T₅ = −A′v² | −2^{2ρ+2} A′η² | 2ρ + 2 | −A′η² |
| T₆ = −4A′v² x₀ | −2^{2ρ+e+4} A′η² x_e | 2ρ + e + 4 | −A′η²x_e |

All six units are odd: A′, δ, η, x_e are odd and 2A′−A ≡ −A ≡ 1 (mod 2). (For x₀ = 0,
T₁ = T₂ = T₃ = T₄ = T₆ = 0 and N = T₅, so v₂(N) = 2ρ+2 exactly; the case e = ∞ is done
once and for all.) Basic ultrametric facts used throughout, without further comment:
v₂(a+b) ≥ min(v₂ a, v₂ b) with equality if the min is attained by exactly one term (more
generally: by an odd number of terms whose leading units then sum to an odd unit);
and if exactly two terms attain the min, their leading units (both odd) sum to an even
number, so v₂(sum) ≥ min + 1 ("tie-parity").

**Lemma 2 (cluster identities; PROVED — polynomial algebra, two lines).**
  (C₁):  T₁ + T₃ = x₀(2A′v − d x₀) = 2^ρ x₀ (4A′η − δx₀).
  (C₂):  T₃ + T₅ = A′v(2x₀ − v) = 2^{ρ+2} A′η (x₀ − 2^ρη).
*Proof.* Direct substitution: 2A′v − dx₀ = 2^{ρ+2}A′η − 2^ρδx₀ = 2^ρ(4A′η − δx₀), and
A′v(2x₀−v) = A′·2^{ρ+1}η·2(x₀ − 2^ρη) = 2^{ρ+2}A′η(x₀ − 2^ρη). ∎

**Lemma 3 (cluster valuations; PROVED).** With e = v₂(x₀) < ∞:
  (a) v₂(4A′η − δx₀) = e for e ≤ 1;  = 2 + s with s := v₂(A′η − δx₂), x₂ := x₀/4, for
      e = 2;  = 2 for e ≥ 3. Hence v₂(T₁+T₃) = ρ+2e (e ≤ 1... see below), precisely:
      ρ (e=0), ρ+2 (e=1), ρ+4+s (e=2), ρ+e+2 (e≥3). For e = 2, s ≥ 1 always
      (A′η and δx₂ are both odd).
  (b) v₂(x₀ − 2^ρη) = min(e, ρ) for e ≠ ρ; = ρ + w with w := v₂(x_e − η) ≥ 1 for e = ρ.
      Hence v₂(T₃+T₅) = ρ+e+2 (e < ρ), 2ρ+2 (e > ρ), 2ρ+2+w (e = ρ).
*Proof.* (a) 4A′η has v₂ = 2 exactly; δx₀ has v₂ = e exactly. e ≤ 1: unique min e.
e ≥ 3: unique min 2. e = 2: 4A′η − 4δx₂ = 4(A′η − δx₂), and A′η − δx₂ is a difference of
odd numbers, so s ≥ 1. Then v₂(T₁+T₃) = ρ + e + v₂(4A′η−δx₀) by (C₁), which evaluates to
the four displayed values. (b) v₂(2^ρη) = ρ exactly; unique min when e ≠ ρ; at e = ρ,
x₀ − 2^ρη = 2^ρ(x_e − η) with x_e, η odd, so w ≥ 1. Apply (C₂). ∎

## 3. The Valuation Law (Theorem 1)

**Theorem 1 (ξ_loc VALUATION LAW; PROVED).** Let (A, A′, v) be any resonant germ (§0) and
x₀ ∈ Z₂, e = v₂(x₀). Then v₂(ξ_loc(x₀)) = v₂(N(x₀)) is given exactly by:

| stratum | v₂(ξ_loc) | status | density in Z₂ |
|---|---|---|---|
| e = 0 | ρ, exactly | exact, no exceptions, all ρ | 1/2 |
| e = 1 | **ρ+2, exactly — THE CUSP** | exact, no exceptions, all ρ | 1/4 |
| e = 2, ρ = 1 | ρ+3 = 4, exactly | exact, no exceptions | 1/8 |
| e = 2, ρ = 2 | ρ+4 = 6, exactly | exact, no exceptions | 1/8 |
| e = 2, ρ ≥ 3 | min(ρ+4+s, ρ+7, 2ρ+2), s = v₂(A′η−δ·x₀/4) ≥ 1 | exact iff the min is attained an odd number of times (see E₂ below); else ≥ min+1 | 1/8 |
| 3 ≤ e < ρ | ρ+e+2, exactly | exact, no exceptions | 2^{−e−1} |
| e > ρ or x₀ = 0 (e ≥ 3) | 2ρ+2, exactly | exact, no exceptions | — |
| e = ρ ≥ 3 | min(2ρ+2+w, 3ρ), w = v₂(x_ρ−η) ≥ 1 | exact iff w ≠ ρ−2 (see E_ρ below); else ≥ 3ρ+1 | 2^{−ρ−1} |

In particular, **unconditionally and with no exceptional set**:

  (i) v₂(ξ_loc) = ρ ⟺ e = 0;
  (ii) v₂(ξ_loc) = ρ+2 ⟺ e = 1  (the cusp fibre is exactly {x₀ ≡ 2 mod 4});
  (iii) e ≥ 2 ⟹ v₂(ξ_loc) ≥ ρ+3, and for ρ ≥ 3 even ≥ ρ+5;
  (iv) the class ρ+1 is never hit; for ρ ≥ 2 the class ρ+3 is never hit either
       (image ⊆ {ρ, ρ+2} ∪ {≥ ρ+4}); for ρ = 1 the entire region e ≥ 2 lands exactly
       on ρ+3 (so the ρ = 1 image is exactly {ρ, ρ+2, ρ+3}), and for ρ = 2 the entire
       region e ≥ 2 lands exactly on ρ+4 (image exactly {ρ, ρ+2, ρ+4}).

*Proof.* By Lemma 1, work with N = T₁+...+T₆. Throughout, group the six terms either as
  (B):  N = (T₁+T₃) + T₂ + T₄ + T₅ + T₆   [used for e ≤ 2], or
  (C):  N = T₁ + (T₃+T₅) + T₂ + T₄ + T₆   [used for e ≥ 3],
five exact monomials in each case (Lemma 2/3 for the cluster, §2 table for the rest), and
compare valuations. Case x₀ = 0 was done in §2. Now case by case; every inequality is
written out.

**e = 0 (odd centers).** Grouping (B). Levels: T₁+T₃ ↦ ρ (Lemma 3a); T₂ ↦ ρ+2;
T₄ ↦ ρ+3; T₅ ↦ 2ρ+2 ≥ ρ+3 (ρ ≥ 1); T₆ ↦ 2ρ+4. The minimum ρ is attained only by the
cluster (all others ≥ ρ+2 > ρ). Unique min ⟹ v₂(N) = ρ exactly. ∎(e=0)

**e = 1 (the cusp stratum).** Grouping (B). Levels: T₁+T₃ ↦ ρ+2 (Lemma 3a);
T₂ ↦ ρ+5; T₄ ↦ ρ+5; T₅ ↦ 2ρ+2; T₆ ↦ 2ρ+5. Comparisons: ρ+5 > ρ+2; 2ρ+2 > ρ+2 ⟺ ρ > 0,
true by hypothesis (this is the single place resonance ρ ≥ 1 is load-bearing — exactly
F3's annotation "ρ+2 < min(ρ+3, 2ρ+2)", with our cluster replacing their two raw terms);
2ρ+5 > ρ+2. Unique min ⟹ v₂(N) = ρ+2 exactly, for EVERY x₀ ≡ 2 (mod 4), every germ.
∎(e=1)

**e = 2.** Grouping (B). Levels: T₁+T₃ ↦ ρ+4+s with s ≥ 1 (Lemma 3a); T₂ ↦ ρ+8;
T₄ ↦ ρ+7; T₅ ↦ 2ρ+2; T₆ ↦ 2ρ+6.
- ρ = 1: T₅ ↦ 4 = ρ+3; cluster ≥ ρ+5 = 6; T₄ = 8; T₂ = 9; T₆ = 8. Unique min 4 ⟹
  v₂ = ρ+3 exactly. (No tie at all in this grouping — F3's three-way raw-term tie at
  ρ = 2 below is likewise pre-resolved by the cluster.)
- ρ = 2: T₅ ↦ 6 = ρ+4; cluster ≥ ρ+5 = 7; T₄ = 9; T₂ = 10; T₆ = 10. Unique min ⟹
  v₂ = ρ+4 exactly. (This is F3's "one tie-parity check" stratum: on raw terms T₁, T₃, T₅
  all sit at level 6 and the three odd units −δx₂² + A′x₂η − A′η² sum to an odd number —
  odd multiplicity ⟹ exact. The cluster grouping proves the same thing with no parity
  argument; both routes are valid, we record both for auditability.)
- ρ ≥ 3: candidate minima are a := ρ+4+s (cluster), b := 2ρ+2 (T₅), c := ρ+7 (T₄); T₂ at
  ρ+8 > c and T₆ at 2ρ+6 > b can never attain the min (strictly dominated). Since s ≥ 1
  and ρ ≥ 3: min(a,b,c) ≥ min(ρ+5, 2ρ+2, ρ+7) = ρ+5. If the min of (a,b,c) is attained
  once — or three times, which happens exactly when ρ = 5, s = 3, giving a = b = c = 12
  with unit sum (odd+odd+odd) odd — then v₂ = min(a,b,c) exactly. If attained exactly
  twice, the two odd leading units sum evenly: v₂ ≥ min+1, exceptional set E₂ (§5).
∎(e=2)

**3 ≤ e < ρ.** Grouping (C). Levels: T₃+T₅ ↦ ρ+e+2 (Lemma 3b, e < ρ); T₁ ↦ ρ+2e;
T₂ ↦ ρ+3e+2; T₄ ↦ ρ+2e+3; T₆ ↦ 2ρ+e+4. Comparisons against ρ+e+2: T₁: 2e ≥ e+3 > e+2
(e ≥ 3); T₂: 3e+2 > e+2; T₄: 2e+3 > e+2; T₆: 2ρ+e+4 > ρ+e+2 (ρ > −2). Unique min ⟹
v₂ = ρ+e+2 exactly. ∎

**e > ρ, e ≥ 3.** Grouping (C). Levels: T₃+T₅ ↦ 2ρ+2 (Lemma 3b, e > ρ); T₁ ↦ ρ+2e ≥
ρ+2(ρ+1) = 3ρ+2 > 2ρ+2 (ρ ≥ 1); T₂ ↦ ρ+3e+2 > 2ρ+2 likewise; T₄ ↦ ρ+2e+3 > 2ρ+2;
T₆ ↦ 2ρ+e+4 > 2ρ+2. Unique min ⟹ v₂ = 2ρ+2 exactly. (Consistent with x₀ = 0.)
Note for ρ ∈ {1, 2} this branch plus the e = 2 branch cover ALL of e ≥ 2 — hence the
exact ρ = 1 / ρ = 2 images in (iv) and an EMPTY exceptional set for ρ ≤ 2. ∎

**e = ρ ≥ 3 (the deep tie stratum).** Grouping (C). Levels: T₃+T₅ ↦ 2ρ+2+w, w ≥ 1
(Lemma 3b); T₁ ↦ 3ρ; T₂ ↦ 4ρ+2; T₄ ↦ 3ρ+3; T₆ ↦ 3ρ+4. T₂, T₄, T₆ are all > 3ρ, so the
min is between 2ρ+2+w and 3ρ, which tie iff w = ρ−2. If w < ρ−2: unique min ⟹
v₂ = 2ρ+2+w exactly. If w > ρ−2: unique min ⟹ v₂ = 3ρ exactly. If w = ρ−2: two odd units
tie at 3ρ, sum even ⟹ v₂ ≥ 3ρ+1, exceptional set E_ρ (§5, with first-cascade refinement).
∎(Theorem 1)

Claims (i)–(iv) read off: (i)/(ii) since every other stratum's value or bound exceeds
ρ resp. ρ+2 and differs from it — for (ii) note e = 0 gives ρ < ρ+2 and e ≥ 2 gives
≥ ρ+3 > ρ+2 by inspection of every branch (for ρ ≥ 3, e = 2: min(a,b,c) ≥ ρ+5; e ≥ 3:
min(ρ+e+2, 2ρ+2, 2ρ+2+w with cap 3ρ) ≥ ρ+5). (iii) same inspection. (iv): ρ+1 appears in
no branch; for ρ ≥ 2, the values in region e ≥ 2 are ≥ ρ+4 in every branch (ρ = 2: exactly
ρ+4 = 2ρ+2 everywhere; ρ ≥ 3: ≥ ρ+5); for ρ = 1: e = 2 gives exactly 4 = ρ+3 and
e ≥ 3 gives exactly 2ρ+2 = 4 = ρ+3. ∎

**Cross-checks against the corpus (all consistent).**
- F3 §2's table is the coarsening of Theorem 1: rows e=0 (t=0, density 1/2), e=1 (t=2,
  density 1/4), e=2 (3 at ρ=1, 4 at ρ=2, ≥5 tail at ρ=3 ✓ = our ρ ≥ 3 bound ρ+5), e≥3
  (min(e+2, ρ+2) with tails on tie strata ✓). One typo flagged: F3's density cell for the
  e ≥ 3 row reads 1/4; the natural density of {e ≥ 3} is 1/8 (their own histogram
  t ≥ 3: 0.2500 is the union e ≥ 2 = 1/8 + 1/8 ✓, so nothing downstream is affected).
- F1 §1d's even-branch fingerprint (cusp exactly on x ≡ 2 mod 4) = our (ii), derived
  independently there for the H_t-germ chart; and F1's nonvanishing-class fingerprint
  {ρ, ρ+2, ≥ρ+4} = our (iv) for ρ ≥ 2.
- F3 §3's aligned-ball observation is now a theorem (Corollary 2 below).

## 4. Corollaries

**Corollary 1 (cusp fibre; PROVED).** {x₀ ∈ Z₂ : v₂(ξ_loc(x₀)) = ρ+2} = {x₀ : x₀ ≡ 2
(mod 4)}, exactly, for every resonant germ. Density exactly 1/4; and the hit rate is 1 on
that stratum (F3's "hits t = +2 with density exactly 1/4, confined to v₂(x₀) = 1" —
both directions now proved).

**Corollary 2 (aligned balls never source the cusp; PROVED).** Any dyadic ball
[m·2^κ, (m+1)·2^κ) with κ ≥ 2 has center x₀ = m·2^κ with e ≥ 2, hence
v₂(ξ_loc) ≥ ρ+3 ≠ ρ+2. So an aligned per-ball decomposition into balls of length ≥ 4
produces ZERO cusp twists — F3 §3's exhaustive 0-hit counts (0/262144 etc.) are the
generic instance of a theorem. Moreover for ρ = 1 every such center lands EXACTLY on the
class ρ+3 — the identically-vanishing class of the T1TWIST class map (T ≡ 0, PROVED
there) — proving F3 §3's parenthetical, and for ρ = 2 exactly on ρ+4. Consequently in
any binary decomposition of any window, cusp twists can arise only from balls of length
≤ 2 (edge balls), whose number is ≤ 2 per window edge; the multiplicity-vs-absorption
comparison of F3 §3 (≤ 2 vs threshold 2^{(N−ρ)/3−ρ/2} = 35.9–143.7) now rests only on
the count of edge balls, which is combinatorial, not arithmetic.

**Corollary 3 (τ_loc mod 4 on the cusp fibre — closed form; PROVED; feeds R1).** For
e = 1, write τ_loc := ξ_loc/2^{ρ+2} ∈ Z₂^× (a unit by Theorem 1). Then

  τ_loc ≡ −δ (mod 4)  if ρ = 1;   τ_loc ≡ 2 − δ (mod 4)  if ρ ≥ 2.

In particular τ_loc mod 4 is CONSTANT on the entire cusp fibre, per germ — F3 §4 item 1's
"τ_loc mod 4 is CONSTANT per germ" is upgraded from PROVED-numerics to PROVED.
*Proof.* D ≡ 1 (mod 4) (Lemma 1), and inverses of units ≡ 1 mod 4 are ≡ 1 mod 4, so
τ_loc ≡ N/2^{ρ+2} (mod 4). By the e = 1 case of Theorem 1's proof, with x₀ = 2x₁ (x₁ odd):
T₁+T₃ = 2^ρ·2x₁·(4A′η − 2δx₁) = 2^{ρ+2}·x₁(2A′η − δx₁), and the other four terms have
levels ρ+5, ρ+5, 2ρ+2, 2ρ+5, i.e. exceed ρ+2 by ≥ 3, ≥ 3, ρ, ≥ ρ+3 respectively. Mod 4
only excesses ≤ 1 survive: nothing for ρ ≥ 3; for ρ = 2 the T₅ excess is 2 (≡ 0 mod 4);
for ρ = 1 the T₅ excess is 1, contributing 2·(−A′η²) ≡ −2A′ (mod 4) (η² ≡ 1 mod 8).
And x₁(2A′η − δx₁) ≡ 2A′η − δ (mod 4) since x₁ odd ⟹ 2x₁ ≡ 2 (mod 4) and x₁² ≡ 1
(mod 8). So τ_loc ≡ 2A′η − δ − [ρ=1]·2A′ (mod 4). Finally 2A′η ≡ 2 (mod 4) (A′η odd)
gives 2 − δ for ρ ≥ 2, and for ρ = 1, 2A′η − 2A′ = 2A′(η−1) ≡ 0 (mod 4) (η odd) leaves
−δ. ∎
Sanity against F3's measured constants: witness (ρ=1, δ=1): −1 ≡ 3 ✓; P2 germ (ρ=1,
δ=29): −29 ≡ 3 ✓ ("generic-ρ1 ≡ 3"); ρ≥2 germs: 2−δ ∈ {1, 3} per δ mod 4, matching the
observed ρ2 ≡ 1 / ρ3 ≡ 3 pattern. **Hand-off to R1:** R1's target k₁ + τ_loc ≡ 2 (mod 4)
is now equivalent to the per-germ statement k₁ ≡ 2 + δ (mod 4) for ρ = 1 and k₁ ≡ δ
(mod 4) for ρ ≥ 2 — the τ side is closed; only the germ constant k₁ mod 4 (P1 §0 genre)
remains.

**Corollary 4 (class histogram; PROVED).** For Haar-random x₀ ∈ Z₂: t = 0 with
probability 1/2, t = 2 with probability 1/4, t ≥ 3 with probability 1/4; t = 1 with
probability 0 (never). Exactly F3's empirical histogram (0.5000 / 0.2500 / 0.2500).

## 5. The exact exceptional set

**Definition.** The exceptional set E = E₂ ∪ E_ρ is the set of centers where Theorem 1's
table gives only a lower bound (equivalently: where the minimal level among the five
exact monomials of the relevant grouping is attained exactly twice). For ρ ≤ 2, E = ∅
(proved above — the law is EXACT at every center of Z₂). For ρ ≥ 3, with s, w as in
Theorem 1:

  E₂ = {e = 2 and: (ρ ∈ {3,4}, s = ρ−2) or (ρ = 5, s ≥ 4) or (ρ ≥ 6, s = 3)},
  E_ρ = {e = ρ and w = ρ−2}.

*Proof that this is exact (enumeration of min-multiplicity-2 configurations).* e = 2,
ρ ≥ 3: min among a = ρ+4+s, b = 2ρ+2, c = ρ+7 (T₂, T₆ never minimal, shown above).
a = c ⟺ s = 3; a = b ⟺ s = ρ−2; b = c ⟺ ρ = 5. For ρ ∈ {3,4}: b < c, so the only
2-tie at the min is a = b, i.e. s = ρ−2 (s = 3 ≥ ρ−2 would put a ≥ b with b already
minimal-unique unless equal). For ρ = 5: b = c = 12; s ≤ 2 ⟹ a < 12 unique; s = 3 ⟹
triple tie (odd multiplicity ⟹ exact, NOT exceptional); s ≥ 4 ⟹ 2-tie (b, c). For
ρ ≥ 6: c < b, so the only 2-tie at the min is a = c, i.e. s = 3 (then min = ρ+7 < b).
e = ρ ≥ 3: min between 2ρ+2+w and 3ρ only; 2-tie ⟺ w = ρ−2. No other stratum of
Theorem 1 has any tie. ∎

**Location and size (PROVED).** E ⊆ {v₂(ξ_loc) ≥ ρ+5} — entirely in the deep region,
disjoint from the cusp and from the classes ρ, ρ+1, ρ+2 — so NOTHING consumed by the
cusp-repair routes ever meets E. Densities (in Z₂; recall density(s = σ) = 2^{−σ} and
density(w = σ) = 2^{−σ} within the respective strata, since they pin the odd part to one
residue class mod 2^σ but not mod 2^{σ+1}): E₂ has density 2^{−3}·2^{−(ρ−2)} = 2^{−ρ−1}
(ρ ∈ {3,4}), 2^{−3}·2^{−3} = 2^{−6} (ρ = 5, summing s ≥ 4), 2^{−3}·2^{−3} = 2^{−6}
(ρ ≥ 6); E_ρ has density 2^{−ρ−1}·2^{−(ρ−2)} = 2^{−2ρ+1}. Total ≤ 2^{−ρ} + 2^{−2ρ+1}
≤ 3/16 at ρ = 3, decaying geometrically in ρ.

**Proposition 5.1 (first cascade on E_ρ; PROVED).** On e = ρ ≥ 3, w = ρ−2: put
z := (x_e − η)/2^{ρ−2} (odd) and t := v₂(A′ηz − δx_e²) ≥ 1. Then
  v₂(ξ_loc) = 3ρ + t if t ≤ 2;  = 3ρ + 3 if t ≥ 4;  ≥ 3ρ + 4 if t = 3.
*Proof.* T₁ + (T₃+T₅) = −2^{3ρ}δx_e² + 2^{3ρ}A′ηz = 2^{3ρ}(A′ηz − δx_e²), an exact
object of valuation 3ρ + t; remaining monomials sit at 3ρ+3 (T₄, unit (2A′−A)x_e²η),
3ρ+4 (T₆), 4ρ+2 (T₂). Unique min for t ≤ 2 (3ρ+t < 3ρ+3) and for t ≥ 4 (min = 3ρ+3
from T₄ alone); at t = 3 a fresh 2-tie at 3ρ+3 ⟹ ≥ 3ρ+4. ∎

**Proposition 5.2 (first cascade on E₂, ρ ∈ {3,4}; PROVED).** On e = 2, s = ρ−2
(ρ ∈ {3,4}): put g := (A′η − δx₂)/2^s (odd) and t₂ := v₂(x₂g − A′η²) ≥ 1. Then
(T₁+T₃) + T₅ = 2^{2ρ+2}(x₂g − A′η²) exactly, remaining monomials at ρ+7, ρ+8, 2ρ+6;
hence for ρ = 3 (cap ρ+7 = 10): v₂ = 8 + t₂ if t₂ ≤ 1... i.e. = 9 iff t₂ = 1, = 10
exactly if t₂ ≥ 3, ≥ 11 if t₂ = 2; for ρ = 4 (cap ρ+7 = 11): v₂ = 11 exactly if t₂ ≥ 2,
≥ 12 if t₂ = 1. (Same one-line proof pattern as 5.1.)

**Remark (the general recipe; the tails are structural, not accidental).** Each cascade
step merges the unique tied pair into a new EXACT monomial 2^m·(u₁+u₂) whose unit
difference is an explicit odd-coefficient expression in the germ constants and the odd
part of x₀; its valuation against the (finitely many) surviving monomial levels repeats
the trichotomy unique-min / odd-tie / even-tie. Every additional unit of depth imposes one
more binary congruence on the odd part of x₀, so density halves per level — the
"geometric tails on tie strata" of F3 §2, now with proved mechanism. The cascade can in
principle reach v₂ arbitrarily deep (and the verifier sees classes up to t = 24 for
ρ = 5 at 2^20 centers, as expected: ≈ geometric), including possible exact zeros of N on
measure-zero sets — all of it confined to v₂ ≥ ρ+5, harmless to every consumer in the
cusp workflow.

## 6. Verification on full objects (fresh instrument)

`r2_xiloc_check.py` (scratchpad; exact big-integer arithmetic on N, valuations never
truncated; independent of `f3_cusp*.py`):

1. Lemma 1 as an identity of rationals: 300 random tuples (random odd A; random ρ ≤ 6,
   odd δ, η; random x₀ ∈ [−2^22, 2^22]) in exact Fractions, plus integer-exact agreement
   of the expanded and pre-expansion numerator forms: PASS.
2. Lemma 0 + Lemma 1 dynamically: N·D^{−1} ≡ A·H′(x₀) − A′·H′(x₀−v) mod 2^48 (H′ via the
   closed form and modular inverse), 4096 random centers × 7 germs: PASS.
3. Theorem 1 + Prop 5.1 + Prop 5.2 + Corollary 3, EXHAUSTIVELY: 7 germs — witness
   (243, 245, 4), P2 (6829, 6887, 28), and fresh germs (101,113,24) ρ=2, (15,55,16) ρ=3,
   (7,55,160) ρ=4, (9,41,448) ρ=5, (3,195,384) ρ=6 — × ALL 2^20 centers each
   (7,340,032 centers): **0 failures** of any exact claim, **0 violations** of any
   lower-bound claim, **0 mismatches** of the τ_loc mod-4 closed form on all e = 1
   centers. Observed image classes: ρ=1 germs {0,2,3}; ρ=2 germ {0,2,4}; ρ≥3 germs
   {0,2}∪{≥5} with geometric tails — exactly Theorem 1 (iv).
   Residual bound-only centers (E after the §5 refinements): 0 for ρ ≤ 2; ~2.0%, 1.7%,
   1.6%, 1.6% of centers for ρ = 3, 4, 5, 6 — consistent with the §5 density formulas.
   Output archived `r2_xiloc_out.txt`.

This more than reproduces F3 §2's "4 germs × 2^20, zero exceptions" (7 germs, deeper ρ,
sharper claims) — and now the numerics are a check on a proof rather than the evidence.

## 7. Fail-closed ledger

- **PROVED (this file):** Lemma 0 (H′ closed form); Lemma 1 (numerator identity);
  Lemmas 2–3 (clusters); **Theorem 1 (the valuation law, all strata, all ρ ≥ 1, all
  x₀ ∈ Z₂)** including the exact cusp fibre {v₂(x₀) = 1}, the ≥ ρ+3 avoidance on e ≥ 2,
  and the never-hit classes; Corollaries 1–4 (cusp fibre; aligned-ball zero-hit; τ_loc
  mod 4 closed form; histogram); §5 exact exceptional set E₂ ∪ E_ρ with location
  E ⊆ {v₂ ≥ ρ+5}, densities, and first-cascade refinements 5.1–5.2. All statements are
  model-level (§0) and unconditional on the germ within the resonant stratum.
- **Upgraded by this file:** F3 §2 valuation law: PROVED-numerics → PROVED (and
  sharpened: exact exceptional set, exact ρ ≤ 2 images, never-hit classes). F3 §4 item 1
  (τ_loc mod-4 constancy): PROVED-numerics → PROVED with closed form. F3 §3 aligned-ball
  zero-hit: numerics → theorem (Corollary 2). **R2 of FABLE_CUSP_VERDICT §5: STRUCK.**
- **NOT proved here (unchanged):** R1 — k₁ + τ_loc ≡ 2 (mod 4) — REDUCED by Corollary 3
  to the per-germ residue k₁ ≡ 2+δ (ρ=1) / k₁ ≡ δ (ρ≥2) (mod 4), but the k₁ side is not
  computed here; R3 (T1-ledger / model faithfulness) — every statement above is about the
  model of F3 §0; R4 (which completion h_ν is), R5, R6. The q_loc claims of F3 §4(4)
  (v₂(q_loc) = ρ+1 on e ≥ 2) are NOT part of R2 and remain PROVED-numerics.
- **Flagged:** F3 §2 table density cell for e ≥ 3 should read 1/8, not 1/4 (typo;
  histogram and all consumers unaffected).
- Dial consequence: NONE (a lemma inside the gapped transfer; no theorem lands on the
  critical path until R1, R3, R4 do). b* = 30/13, c* = 2/15 stand. NO PUBLISHING — vault
  only.

Scripts: `r2_xiloc_check.py`, output `r2_xiloc_out.txt` (session scratchpad
/private/tmp/claude-501/-Users-john-arc/b3ba2db7-c59e-4af1-861e-81f8e4888f7c/scratchpad/).
