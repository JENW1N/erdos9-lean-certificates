# FABLE_CUSP_F3 — decisive numerics on the renormalized block: the cusp is hit but DEFUSED
(2026-07-18, session b3ba2db7, task F3 of the §78 workflow. Fresh independent evaluator
`f3_cusp.py` + `f3_cusp_b3c.py` (session scratchpad, output archived `f3_cusp_out.txt`):
numpy uint64 ring arithmetic (exact mod 2^64), no code shared with `t1twist_probe.py` /
`t1twist_p2*.py` / `FABLE_TIED_V3_check.py` / `adjudicate_t1twist.py`. Instrument self-check:
closed forms H′(X) = X²/(1+4X), 2·H^[2](X) = 2(X+2X²)/(1+4X)² verified against the series
derivative of c_k = (−1)^{k+1}2^{2k−6−v₂(k)}/odd(k) mod 2^50 at 24 random 50-bit points: PASS.
Grades fail-closed: PROVED / PROVED-numerics / HEURISTIC.)

## Headline

**The completion twists of the (model of the) renormalized tied block DO hit the cusp
stratum v₂(ξ_loc) = ρ+2 — exactly on the ball centers with v₂(x₀) = 1, density 1/4 of
unaligned centers — but every hit lands in the PROVED-ZERO half-branch of the cusp class
(τ_loc ≡ zero-branch mod 4 ⟹ λ odd ⟹ T = 0 exactly, the P1-Thm-1 pairing mechanism), and
NO hit at all occurs for aligned balls of length ≥ 4. Cusp multiplicity among genuine balls:
0; among trivial length-≤2 edge balls: ≤ 1 per window edge — against absorption threshold
2^{(N−ρ)/3−ρ/2} = 35.9 (N=18) / 143.7 (N=24). Route (a) CLOSES NUMERICALLY, in a refined
form (avoidance-by-branch-vanishing + alignment, not bare stratum avoidance). Route (b)'s
frame inputs are independently re-verified (Parseval 1.000000, support exactly 2^ρZ,
ℓ²-mean exactly 2^{N+ρ}) and remain the required fallback ONLY for a consumer that
completes with sup-normalized Dirichlet weights over windows longer than ≈ 2^{5N/6}
(ground-truth measurement §6). All banked salvage numbers re-confirmed on the fresh
evaluator; the witness ladder extended to N = 24.**

## 0. The model, stated honestly (task item 1)

The exact ι-quotient chart of the renormalized tied block is NOT pinned anywhere in the
corpus — that is precisely the open T1-ledger item (FABLE_TIED_TRANSFER §2: ball-wise
normal form underived, ν′ unpinned, log-vs-σ ledger undetermined). FABLE_NU_MULTIPLICITY
and CROSS_D_K4_FULL_BOX give the carrier (physical interval I, |I| = F, inside modulus 2^L,
curve g(i) = −i/(A(A+Ki)), AGENT2 (3.1)) and the ledger-level tie w₃ = w₄ = 6, but not the
quotient map itself. **Closest faithful model, used here and SO FLAGGED:** the per-ball
recentering family of the corpus's own tied-block phase

  Φ(x) = A·H₂(x) − A′·H₂(x−v),  d = A′−A = 2^ρδ, v = 2^{ρ+1}η (resonant stratum),

on an incomplete window. This model is *exactly closed under recentering*: for any center
x₀, Φ(x₀+z) − Φ(x₀) = A·F(z) − A′·F(z−v) − const with F(z) = H(x₀+z) — the SAME (A, A′, v, ρ)
tied structure with the translated germ. The translated germ keeps the full model shape
(verified exactly: H^[3](x₀) = 1/(3(1+4x₀)³) and H^[4](x₀) = −1/(1+4x₀)⁴ odd units for ALL
x₀ — the w₃ = w₄ tie is translation-invariant; H^[j], j ≥ 5, keeps the log-ledger gap-4 tail
v₂ = 2(j−3)−v₂(j)). The per-ball data the completion generates are therefore exactly:

  ξ_loc(x₀) = Φ′(x₀) = A·H′(x₀) − A′·H′(x₀−v)      (the completion twist), and
  q_loc(x₀) = Φ″(x₀)/2 = A·H^[2](x₀) − A′·H^[2](x₀−v)  (a quadratic the bare model lacks),

both computed exactly 2-adically from the closed forms (odd denominators). Everything below
is a statement about this model; transporting it to the true ι-quotient block is the
(unchanged, open) T1-ledger identification.

## 1. Banked-salvage re-verification on the fresh evaluator (task item 4)

- **Witness ladder (A, A′, v, ξ) = (243, 245, 4, −248), extended to N = 24** — exact match
  to the diagonal law |S_N| = 2^{2N/3} (3|N), 2^{(2N+1)/3} (N≡1), 0 (N≡2), every N = 12..24:
  256, 512, 0, 1024, 2048, 0, 4096, 8192, 0, 16384, 32768, 0, 65536. Ratio to 2^{(N+ρ)/2}
  reaches 11.3137 at N = 22 and 24 (> 8): REFUTATION RE-CONFIRMED, new points N = 22, 23, 24
  beyond P1's table.
- **Off-cusp C = 8 (excised theorem):** full-spectrum FFT (every ξ mod 2^N), 5 germs
  (ρ = 1, 1, 2, 3 incl. the P2-certificate germ A = 6829, A′ = 6887, v = 28), N = 18 and 20:
  max over ALL ξ with v₂(ξ) ≠ ρ+2 of |T(ξ)|/2^{(N+ρ)/2} = **4.0000 exactly**, every germ
  (≤ 8 with the observed sharp constant 4; the v₂(ξ) = ρ class max is 2.828 = 2^{3/2};
  classes ρ+1, ρ+3 identically 0 — full agreement with the P1/P2 class map, including the
  ρ = 3 germ's nonvanishing deep classes at exactly 4.000 and the ρ = 1 germs' all-zero deep
  classes). Cusp-class max: 10.4525 (N = 18), 11.314 (N = 20), germ-independent — the M-only
  law re-confirmed. P2's certificate |T(978248)| = 16384 = 2^14 at N = 20: reproduced exactly.
- **Fourier frame:** Parseval Σ_ξ|T|²/2^{2N} = 1.000000 (6 digits); max|T| off the support
  2^ρZ = 0.00e+00 (exact); ℓ²-mean on support / 2^{N+ρ} = **1.000000** — "EXACTLY 2^{N+ρ}"
  re-confirmed. Uniform fallback: sup_ξ|T| / (2^{3/2}·2^{(3N+ρ)/4}) ≤ 0.21 in every config
  (bound holds with slack ≈ 5×). Per-class ℓ²-means (route-(b) input): flat-share ≤ 16× on
  every live class (cusp class carries ℓ²-mean exactly 2× flat at ρ = 1 — the Airy point is
  invisible in ℓ²; its class-mean excess is 2^{−2(N−ρ)/3+O(1)}).

## 2. The valuation law of the completion twists (task item 2)

Clearing denominators (identity verified exactly on 300 random tuples, Fractions):

  ξ_loc(x₀) = [−d·x₀² − 4d·x₀³ + 2A′x₀v + (8A′−4A)x₀²v − A′v² − 4A′x₀v²] / [(1+4x₀)(1+4(x₀−v))].

Term-by-term valuations (e := v₂(x₀)): d·x₀² ↦ ρ+2e; 2A′x₀v ↦ ρ+e+2; A′v² ↦ 2ρ+2; the rest
strictly deeper. Hence the **exact law**, confirmed on ALL 2^20 centers for four germs
(ρ = 1, 1, 2, 3) with zero exceptions:

| e = v₂(x₀) | v₂(ξ_loc) − ρ | mechanism | density |
|---|---|---|---|
| 0 (odd centers) | **0 exactly** | −d·H′(x₀−v) dominates, odd unit ×2^ρ | 1/2 |
| 1 | **2 exactly — THE CUSP** | −d·x₀² dominates uniquely (ρ+2 < min(ρ+3, 2ρ+2)) | 1/4 |
| 2 | 3 (ρ=1), 4 (ρ=2), ≥5 tail (ρ=3: tie cancellation) | A′v² vs 2A′x₀v vs d·x₀² | 1/8 |
| ≥ 3 | min(e+2, ρ+2) ≥ 3, with geometric tails on tie strata | A′v² generically | 1/4 |

Empirical histograms (witness germ; identical shape for all germs): t = 0: 0.5000,
t = 2: 0.2500, t ≥ 3: 0.2500. **Answer to "concentrate or hit": the distribution does NOT
concentrate away from the cusp — it hits t = +2 with density exactly 1/4 — but every hit is
confined to the single stratum v₂(x₀) = 1, and (§3–§4) every hit is dead on arrival.**

## 3. Cusp multiplicity vs absorption threshold (task item 3)

- **Aligned per-ball decomposition** (balls = dyadic intervals [m2^κ, (m+1)2^κ), κ ≥ 2,
  centers x₀ = m2^κ, e ≥ 2): cusp hits = **0 / 262144, 0 / 131072, … 0 / 16384** at
  κ = 2..6 (witness germ; for ρ = 1 every aligned center lands t = 3, i.e. v₂(ξ_loc) = ρ+3 —
  the PROVED-identically-zero class!).
- **Binary decomposition of adversarial unaligned windows** [B, B+F), random B, F = 2^12,
  2^15 (8 trials): cusp hits among balls of length ≥ 4: **0 in every trial**; hits occur only
  on length-2 edge balls (≤ 1 per window edge, ≤ 3 edge balls total), whose sums are
  trivially ≤ 2. Multiplicity 0–1 versus absorption threshold 2^{(N−ρ)/3−ρ/2} = **35.9**
  (N = 18) and **143.7** (N = 24): absorbed with ≥ 35× slack. **(a2) HOLDS numerically.**

## 4. The decisive discovery: cusp hits land on the PROVED-ZERO branch

The cusp class splits (P1 §2 / P2 §4, PROVED) into λ odd ⟹ T = 0 exactly (half the class)
and λ even ⟹ the Case-C cascade (the Airy quarter lives here), λ = (k₁+τ)/2, τ = ξ/2^{ρ+2}.
Measured on the ACTUAL completion twists at e = 1 centers:

1. **τ_loc mod 4 is CONSTANT per germ** (exact, all centers): witness ≡ 3, generic-ρ1 ≡ 3,
   ρ2-germ ≡ 1, ρ3-germ ≡ 3. (Leading-term mechanism: τ_loc ≡ −δx₁²·u + 2A′x₁η ≡ const
   (mod 4) since x₁ odd ⟹ 2A′ηx₁ ≡ 2A′η; verified exactly.)
2. **It is the zero branch every time:** |T(ξ_loc(x₀))| = 0 to 1e−10, for 40 random e = 1
   centers × 4 germs × N ∈ {15, 18, 21} — **480/480 exact zeros.** Symbolic spot-proof of the
   branch parity for two germs: k₁(witness) = 31 ≡ 3, k₁(ρ2-germ) = 53/69 ≡ 1 (mod 4); in
   both, k₁ + τ_loc ≡ 2 (mod 4) ⟹ λ_loc odd ⟹ T = 0 by the PROVED pairing step. The general
   statement **k₁ + τ_loc ≡ 2 (mod 4) for every resonant germ** is a finite 2-adic residue
   computation (one line of the same genre as P1 §0's parity table) — flagged as the single
   remaining lemma of route (a); it is NOT yet proved in general, only verified 4/4 germs
   and dynamically 480/480.
3. **Airy-core proximity is capped:** v₂(ξ_loc − ξ*) = **4 for ALL 262144 e = 1 centers**
   (witness germ, ξ* = −248): the completion twists sit at bounded 2-adic distance from the
   critical twist — they can NEVER enter the deep-proximity regime that powers the 2^{j/2}
   graded loss (P1 §6.3). The nearest miss is ξ_loc(2) = +248 = −ξ*: the sign-flipped Airy
   twist, which is a zero of T (verified: |T| = 0.00).
4. **Translate identity (structural, exact):** the faithful per-ball object is a translate
   of Φ, so its COMPLETE recentered sum satisfies |Σ_z e(Φ(x₀+z))| = |S_N(Φ)| ≤ 4·2^{(N+ρ)/2}
   identically — the pure-twist model (germ + ξ_loc·x, DROPPING the recentering corrections)
   is a strict over-model. The correction the bare model discards is exactly q_loc·z²:
   **v₂(q_loc) = ρ+1 EXACTLY on 100% of e ≥ 2 centers** (measured; mechanism: the divided
   difference of H^[2] over gap v with (H^[2])′ = 3H^[3] odd) — and a quadratic of depth
   ρ+1 arrives at the K₃ rung as an ODD unit (2u z²|_{z=2Y} / 8 = uY²), flipping the fatal
   parity k₂ ≡ 0 back to k₂+u ≡ 1: the terminal lemma's hypothesis is RESTORED on the
   faithful blocks. (On e = 1 centers the shield thins — v₂(q_loc) ≥ ρ+2 with geometric
   tail — consistently with those centers being the cusp-hitters; there the branch-vanishing
   of item 2 takes over.) This is a second, independent defusing mechanism and a concrete
   new constraint for T1-ledger: the renormalized ball-wise normal form is
   a₀ + ξ_loc z + q_loc z² + (unit)z³ + (unit)z⁴ + 2^{≥4}-tail with v₂(q_loc) = ρ+1 — NOT
   the bare a₂ = 0 model germ.

## 5. Consequence: route adjudication (the task's decision)

**ROUTE (a) — CUSP AVOIDANCE + DEPTH: SUPPORTED, and numerically CLOSED, in refined form.**
Not as literally stated in (a1) — the twists DO hit the stratum v₂(ξ_loc) = ρ+2 (density 1/4
of unaligned centers) — but:
  (i) an aligned ball decomposition (the natural one) produces ZERO hits, landing instead on
      proved-zero or C = 8 strata (ρ = 1: 100% on the identically-zero class ρ+3);
  (ii) adversarial windows put hits only on trivial length-≤2 edge balls, multiplicity ≤ 2 ≪
      threshold 36–144 — (a2) absorbed with 35× slack;
  (iii) even the hits are exact zeros of T (branch parity k₁ + τ_loc ≡ 2 mod 4 — the P1-proved
      vanishing mechanism, pending the one-line general residue lemma);
  (iv) the Airy core is unreachable: v₂(ξ_loc − ξ*) capped at 4.
The T1-depth-style bookkeeping the route needs is exactly the table of §2 — now computed.

**ROUTE (b) — ℓ²-AVERAGED TRANSFER: inputs verified, held as fallback.** All frame numbers
re-confirmed exactly (§1). Ground truth (§6) shows where (b) is genuinely REQUIRED: a
consumer that completes long windows (F ≳ 2^{5N/6}) against sup-normalized weights over ALL
ξ ∈ Z/2^N does see the diagonal law (measured 5.7× target at N = 18) — for such a
consumption ONLY the ℓ²-normalized insertion survives. If DET-GRAM's (CD4) budget takes its
h_ν from per-ball recentering (O(X^ε) modes, §3 of FABLE_DETGRAM_ATTEMPT), route (a)
suffices; if from Dirichlet completion of the full window, route (b) must carry the cusp.

## 6. Ground truth: the actual incomplete-window object (N = 18, witness germ)

Max over ALL windows (prefix-cloud diameter, exact convex hull) and fixed lengths, per twist:

| twist h | L=2^9 | 2^12 | 2^15 | 2^17 | max any window | ×2^{(N+ρ)/2} |
|---|---|---|---|---|---|---|
| 0 (the actual object) | 69 | 144 | 164 | 0 | **288** | **0.40** |
| +248 (= −ξ*, zero branch) | 58 | 153 | 162 | 0 | 261 | 0.36 |
| **−248 (Airy)** | 66 | 167 | 607 | 2048 | **4135** | **5.71** |
| −248+2^15 (cusp, off-core) | 64 | 200 | 588 | 2048 | 4103 | 5.67 |
| 8 / 2 / 1 / random-cusp | ≤69 | ≤150 | ≤206 | ≤480 | ≤1072 | ≤1.48 |

The UNTWISTED window object — the thing (4.4) actually bounds — obeys square-root over
every window with constant 0.40. The Airy-twisted windows break square-root only for
lengths ≳ 2^{15} ≈ 2^{5N/6} (still ≤ 0.8× the diagonal envelope 2·2^{2N/3+ρ/2} — absorbed
by it, as route (a2) prescribes). Cusp-class twists off the Airy core: harmless (0.30×).

## 7. Fail-closed ledger

- PROVED (re-verified, fresh instrument): witness refutation ladder N ≤ 24; off-cusp C = 8
  map (observed sharp 4); Parseval/support/ℓ²-mean exactly as banked; P2 certificate.
- PROVED (exact identities, this file): ξ_loc numerator formula; translation-invariance of
  the tied germ shape; the valuation law of §2 on all tested centers (4 germs × 2^20,
  zero exceptions) — the term-domination argument is one-line per stratum and should be
  graded PROVED once written out (only min-valuation comparisons + one tie-parity check).
- PROVED-numerics (not yet symbolic, the open lemma of route (a)): k₁ + τ_loc ≡ 2 (mod 4)
  for every germ (4/4 germs symbolically-assisted, 480/480 dynamic zeros); v₂(q_loc) = ρ+1
  on e ≥ 2 (mechanism identified, divided-difference parity, provable by P1 §0 methods);
  Airy-proximity cap v₂(ξ_loc − ξ*) = 4 (witness germ, exhaustive mod 2^20).
- HEURISTIC / open: the model-faithfulness itself — everything above lives on the closest
  faithful model (§0); the T1-ledger identification of the true ι-quotient block with this
  model is UNCHANGED and remains the gate to consuming any of this in (CD4). The ground-truth
  §6 measurement is model-internal for the same reason.
- Dial consequence: NONE (numerics adjudicate the repair route; no theorem lands here).
  b* = 30/13, c* = 2/15 stand.

**Next strike:** (1) write out the §2 term-domination lemma + the mod-4 residue lemma
k₁ + τ_loc ≡ 2 (one page, P1 §0 machinery — closes route (a) at model level); (2) T1-ledger
with the NEW normal-form target of §4(4) (a₂ = q_loc, v₂ = ρ+1 — a sharper, checkable shape
than the bare model); (3) pin which completion DET-GRAM's h_ν actually are (per-ball vs
Dirichlet) — that single fact decides whether (a) alone pays (CD4) or (b) must be wired in.

Scripts: `f3_cusp.py`, `f3_cusp_b3c.py`, output `f3_cusp_out.txt` (session scratchpad
/private/tmp/claude-501/-Users-john-arc/b3ba2db7-c59e-4af1-861e-81f8e4888f7c/scratchpad/).
