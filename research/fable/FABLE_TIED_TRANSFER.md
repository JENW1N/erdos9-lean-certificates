# FABLE_TIED_TRANSFER — does the claimed H-model theorem bound OUR tied block?
(2026-07-18, late. Task T1: transfer audit of the external two-ChatGPT theorem
|Σ_{x mod 2^N} e(A·H(x) − A′·H(x−v))| ≤ C·2^{N/2+ρ/2}, H = H₂ the cubically-normalized
Postnikov log, on the resonant stratum v₂(v) = ρ+1 = v₂(A′−A)+1 — against the actual
ι-quotient K4 tied block (w₃=w₄=6) of MATH_NOTES §68. Sources read in full:
FABLE_NU_MULTIPLICITY, CROSS_D_K4_FULL_BOX, AGENT2_CROSSD_POSTNIKOV, LEMMA_62S §1–§4,
MATH_NOTES §62–§68, T12_CROSS_D_K4_IDENTITY (ledger), DYADIC_K4_CROSS_PARAMETER_OBSTRUCTION
§4–§6. Numerics: scratchpad tied_transfer_check.py (exact 2-adic H mod 2^N, N ≤ 15).
Grades fail-closed: PROVED / PLAUSIBLE-BUT-GAPPED / REFUTED. Theorem-M rule applied:
every claim checked on the FULL object, no slices.)

## 0. Status of the external claim itself (not the task, but load-bearing context)
All numerical probes PASS: (a) companion sharpness — |Σ e(A·H(x))| = 2^{2N/3} EXACTLY at
N = 6, 9, 12, 15, all A tested (this is the cubic FOLD exponent: the model itself confirms
FABLE_NU §3(c)'s "stationary phase delivers the fold exponent at a tied cubic scale" on the
diagonal); (b) main bound — worst ratio |S|/2^{N/2+ρ/2} = 3.96 ≤ 8 over N ≤ 14, ρ ≤ 5,
random resonant (A, A′, η); (c) ρ = 1 vanishes identically, 8/8 samples; (d) identities
(I1)–(I3) verified formally (exact algebra, one line each). The external theorem is graded
PLAUSIBLE-BUT-GAPPED (no independent proof audit here; the proof skeleton's steps (i)–(v)
were not re-derived). NEW NUMERICAL FACT found by this audit, used in check (1): with an
ODD linear twist ξx added to the phase, the complete sum VANISHES exactly in every probe
(N = 12, 14; ξ = 1, 3), and even twists stay within the bound (ξ = 2 vanishes, ξ = 8 gives
ratio ≤ 2.06). The claimed theorem does NOT state any twisted version.

## 1. Check (1) — COMPLETE COORDINATE: **MISMATCH (determinate, decisive)**
The model bounds a COMPLETE untwisted sum over x mod 2^N. Our tied block is provably NOT
that object:
- CROSS_D Thm 3 + (4.2): on complete boxes V_{r,t} = 0 EXACTLY; (6.14)/(6.19): complete
  d-layers/periods give Δ⁺ = 0, E⁰_M = 0. AGENT2 (7.7)–(7.15): finite-box completion
  isolates the entire residual in the boundary function B_M, mass F₀R_M — the incomplete-
  window remainder. DYADIC §5 Thm 7: the F⁷-saturating all-distinct-gaps family has
  centered energy EXACTLY 0 (5.6) — the raw F⁷ lives on complete value-cosets and dies
  under centering. CROSS_D (4.4) verbatim: the surviving term sits "in the nonzero Fourier
  bands created by the incomplete archimedean endpoint windows."
- So after ι-removal + flat quotient, the tied block's carrier is the physical interval I,
  |I| = F, inside modulus 2^L in the operative regime F ≤ 2^L ≤ F² (AGENT2 §6: the F⁷-vs-F⁶
  battle is exactly 2^L ≥ F): a punctured piece whose complement grows with F — NOT a
  bounded union of complete residue balls. Decomposing I into complete balls at any sub-
  modulus scale 2^κ ≤ F produces 2^{f−κ} balls (unbounded in F), each carrying a ball-
  dependent RECENTERING TWIST: on x = x₀ + z the phase acquires the linear term
  (A·H′(x₀) − A′·H′(x₀−v))·z with all 2-adic classes of coefficient occurring. Equivalently,
  completing I mod 2^L costs a sup over all additive twists ξ.
- The claimed theorem has NO twist parameter, and its own proof step (ii) does not survive
  one: the parity pairing needs G′ ≡ x² (mod 2); with odd ξ, G′+ξ ≡ x²+1 — the odd branch
  no longer cancels, the surviving branch is the ODD one, and the even-branch blow-up
  recursion (iii)–(iv) does not apply to it verbatim. (Numerically the odd-twist sums in
  fact vanish — the nonstationary branch dies for a DIFFERENT reason, unit derivative —
  so a twist-uniform extension is plausible; but it is a different theorem, not the one
  claimed.) CONCLUSION: the model, as stated, bounds exactly the component of our program
  on which the centered residual is ALREADY PROVED TO BE ZERO, and does not cover the
  component (incomplete boundary = twisted per-ball family) that carries the wall.

## 2. Check (2) — NORMAL FORM: **GAP**
No file derives, for the actual renormalized block, the ball-wise normal form
a₀+a₁z+a₂z²+a₃z³+a₄z⁴+2z⁵R(z) with a₃ odd, a₂ even. What the files establish is only the
LEDGER-level tie (FABLE_NU §3(c), MATH_NOTES §68(A)): the surviving phase sits on legs with
w₃ = w₄. Two specific non-determinabilities:
(a) The renorm exponent ν′ ("/2^{ν′}", FABLE_NU §3(c)) is never pinned, so whether dividing
    out the d-content consumes the w₅−w₃ tail gap cannot be checked. The model needs the
    ≥ 4-deep tail (its R has coefficient valuations 2k−6−v₂(k) ≥ 4, and its terminal step
    (iv) needs a·Z²+2bZ+2cZ³+4R̃).
(b) The corpus carries TWO distinct tied ledgers, invoked as "the same tie" in FABLE_NU §3:
    the Postnikov-log ledger w_k = 2k−v₂(k) → (…,6,6,10,11): gap above the tie = 4 at k=5
    (matches the model); and the L-4 σ-curve ledger k(b−2)+s₂(k) at b = 3 → (2,3,5,5,7,8):
    gap above the tie = 2 at k=5 (does NOT match — if the operative block obeys this ledger,
    the model's tail-domination hypothesis fails, and its quintic remainder interferes at
    the second blow-up). σ is a square-root object (LEMMA_62S L-3, Catalan–Kummer ledger
    s₂(k)−2k), not the log; none of the model's exact identities (I1)–(I3) hold for it.
    Which ledger the actual renormalized K4 block obeys is not determinable from the files.

## 3. Check (3) — DEPTH IDENTIFICATION: **GAP (with a flagged 2-shift discrepancy)**
Model demands: content ρ = r+O(1) (r = v₂(A−A′)) and local translation v₂(v_loc) = ρ+1
(translation one DEEPER than the character gap). Our files give:
(a) The only computed tie stratum (FABLE_NU §2, level 1): Δ_stat = d²λ²+4AA′v² ties at
    2+2v₂(v) = 2δ, i.e. v₂(v) = δ−1 — translation one SHALLOWER than the content δ. In the
    task's normal form v₂(d)+const = 1+v₂(v) this fixes const = v₂(λ)−?, i.e. the const is
    OFF BY 2 from the model's (opposite direction) unless the level-2 renormalization
    shifts it by exactly 2. No file computes v₂(v_loc) after the ι-quotient + /2^{ν′}
    renorm; the shift-by-2 is not determinable.
(b) On our computed tie stratum, v₂(Δ) = 2δ+1 is ODD ⟹ critical locus EMPTY (FABLE_NU §2,
    "nothing survives to be hard") — i.e. the stratum our chart marks as degenerate-empty
    is the one the model treats as its live resonant case. Structural echo, not contradiction
    (the model's own ρ = 1 case vanishes identically — both mechanisms say "nothing there"
    at the shallowest depth), but an identification is nowhere derived.
(c) ρ = r+O(1): our extracted content in the pair systems is MIXED — LEMMA_62S §3 DIFF:
    ν = δ+b−2 with δ = v₂(a₀−a₀′) AND b = v₂(shift) both entering unboundedly. Whether the
    tied-block content collapses to r+O(1) after renormalization is not determinable.

## 4. Check (4) — AMPLITUDE: **PASS**
Unit Jacobian on the FULL box: CROSS_D Thm 1 (1.3) v₂(det ∂(m,q)/∂(a,d)) = 0 everywhere,
with explicit global inverse (1.6); AGENT2 (1.7) det ∂(m,p)/∂(a,d) = 1/(a²B²) ∈ Z₂^×, and
(1.9). Flat quotient legal and exact (AGENT2 §2: four p-directions exactly flat; quotient
= exact bijection). ι(x) = −d−x is a single involution; its removal is a 2-fold quotient
and diagonal/equal-gap deletion costs O(1) pieces (FABLE_NU §2; DYADIC (4.13): equal-gap
faces ≤ 96B³ out of B⁴). No amplitude obstruction to transfer.

## 5. VERDICT: **MISMATCH** (checks: 1 MISMATCH · 2 GAP · 3 GAP · 4 PASS)
The single decisive blocker is check (1): the claimed theorem bounds the complete untwisted
two-character sum — precisely the component on which our program has PROVED the centered
residual is identically zero (CROSS_D Thm 3/(6.19), AGENT2 (7.15), DYADIC (5.6)) — while
our tied block is the incomplete-window boundary object, whose per-ball completion generates
an odd-linear-twist family {A·H(x) − A′·H(x−v) + ξx} that the claimed statement does not
cover and whose odd-ξ members break the claimed proof's parity-pairing step as written.
Checks (2)–(3) are additionally GAPPED (ledger identification log-vs-σ with tail gap 4 vs 2;
renorm exponent ν′ unpinned; resonance const off by 2 with no computed renorm tracking).
The theorem, even if fully proved, does not — as stated — bound our tied block. Dial
consequence: NONE. b* = 30/13, c* = 2/15 UNMOVED; adjudication gate not entered.

## 6. THE TRANSFER OBJECT (what to send back to the external derivations)
The minimal statement that WOULD transfer, closing check (1) and forcing (2)/(3) to be
confronted (all three parts required; fail-closed):
(T1-twist) TWIST-UNIFORM MODEL BOUND. For all N ≥ 1, odd A, A′ with d = A′−A = 2^ρδ
    (δ odd, ρ ≥ 1), v = 2^{ρ+1}η (η odd), and EVERY ξ ∈ Z:
       |Σ_{x mod 2^N} e_{2^N}(A·H(x) − A′·H(x−v) + ξx)| ≤ C·2^{N/2}·2^{ρ/2},
    C absolute. (Numerics here: plausible — odd ξ vanishes, even ξ within bound.)
(T1-ledger) IDENTIFICATION LEMMA. The ι-quotient + /2^{ν′}-renormalized tied-block phase
    equals unit·(A·H(x) − A′·H(x−v)) + ξ·x in a complete effective coordinate on each of
    O(1) balls per block — including a proof that the operative ledger is the log ledger
    w_k = 2k−v₂(k) (quintic gap 4) and NOT the L-4 σ-ledger k+s₂(k) at b = 3 (quintic gap
    2), and that ν′ ≤ 3 so the d-content division leaves the tail ≥ 2z⁵-deep.
(T1-depth) CONST TRACKING. Through the same renormalization: extracted content ρ = r+O(1)
    (r = v₂(A−A′)), and v₂(v_loc) = ρ+1 — i.e. the renorm shifts our computed level-1 tie
    v₂(v) = δ−1 by exactly +2. If instead the block lands on v₂(v_loc) = ρ−1, the model
    theorem is silent and a separate statement is needed on that stratum.
Payment if all three land: gate (ii) of the ν-criterion (FABLE_NU §1) is repaired at the
tied scale with θ = 1/2 < 1, the ν = 2 branch runs, E₄ ≪ polylog·(F⁶+F⁸2^{−L}) = (CD4),
J-iter is paid — then and only then does the FABLE_DIAL_ADJUDICATOR 6-gate open.
