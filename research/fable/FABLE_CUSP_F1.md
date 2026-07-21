# FABLE_CUSP_F1 — Route (a): cusp avoidance + depth bookkeeping (T1-depth ∪ T1-cusp(a))
(2026-07-18, task F1 of §78. Sources read in full: FABLE_T1TWIST_VERDICT, FABLE_TIED_VERDICT,
FABLE_TIED_TRANSFER, FABLE_NU_MULTIPLICITY, CROSS_D_K4_FULL_BOX, AGENT2_CROSSD_POSTNIKOV,
FABLE_DETGRAM_ATTEMPT §1–§5. Numerics: scratchpad `cusp_f1_check.py` (4/4 exact checks PASS)
and `witness_recheck2.py` (independent re-verification of the P1 witness, exact match to the
adjudicator's table). Grades fail-closed: PROVED / CONDITIONAL / GAP / REFUTED.)

## Headline

**ROUTE (a) DOES NOT CLOSE.** The two sub-routes resolve oppositely to what the bookkeeping
hoped: (a1) *cusp avoidance is structurally impossible* on the dominant shells — the completion
twists are forced through the class v₂(ξ) = ρ+2 by an exact support computation, not by choice —
while, unexpectedly, avoidance is **PROVED verbatim on the deep shells ρ ≳ ε·log₂X** (new partial
bank: gate (ii) closes there with the excised C = 8 theorem and nothing else). (a2) The
multiplicity threshold 2^{(N−ρ)/3−ρ/2} is formally met (per-block cusp multiplicity is 1 + a
graded neighborhood, by P1 Thm 3's unique Airy point), but multiplicity is not the binding
quantity: a **single full-weight cusp mode** overshoots the per-block budget by the refutation
ratio 2^{(N−ρ)/6} whenever the block germ's 2-adic Airy twist ξ\* equals a small integer — and
the certified witness germ (A,A′,v) = (243,245,4) has ξ\* = **−248 exactly** (re-verified here
independently), so such germs exist and nothing in the corpus (T1-ledger GAP) excludes them from
the renormalized block family. Fail-closed: no uniform per-block absorption. The failure set is
measure-tiny — which is precisely an ℓ²-statement. **Decision: take route (b).**

## 1. T1-depth — what can be tracked EXACTLY through the renorm (and what cannot)

**(1a) Exact translation group law — the recentering twist is ZERO [PROVED; verified exactly].**
The physical kernel curve is g_W(z) = −z/(W(W+Kz)) (AGENT2 (3.1) with W = A₀+Kx₀). Two exact
identities (two-line algebra; 600 exact random checks in `cusp_f1_check.py` §1–2):

    g_W(z₀+w) = g_W(z₀) + g_{W+Kz₀}(w)                                (GL1)
    A·g_W(z) − A′·g_{W−Kv}(z) = const + [A·g_W(z) − A′·g_W(z−v)]      (GL2)

Consequence: restriction of the pair phase Ψ(x) = A·g(x) − A′·g(x−v) to ANY dyadic ball
x = x₀ + [0, 2^j) is, after recentering, the SAME pair-kernel family — base W ↦ W+Kx₀,
multipliers (A, A′) untouched, content d = A′−A and r = v₂(d) untouched, shift v preserved
EXACTLY — with **zero additive twist relative to the family**. Sparsification x = x₀+2^μw
renormalizes κ ↦ κ+μ, extracts content 2^μ, and maps v ↦ v_loc = v/2^μ (defined when 2^μ | v).

This RETIRES the recentering-twist mechanism of FABLE_TIED_TRANSFER §1 ("each ball carrying a
recentering twist (A·H′(x₀) − A′·H′(x₀−v))·z with all 2-adic classes of coefficient occurring"):
that Taylor linear term is the germ's own intrinsic linear part and is absorbed exactly by (GL1)–
(GL2). Moreover its valuation is not free anyway: in the full-log chart,
v₂(A·H_f′(x₀) − A′·H_f′(x₀−v)) = ρ−4 **uniformly in x₀** on the resonant stratum (numerator
−2^ρ[δ(1+4x₀) + 8Aη], bracket odd; 2000 exact checks, §3 of the script). Ball decomposition per
se generates no twists at all.

**(1b) The "+2 shift" is the chart constant v₂(4) [PROVED as a chart identity].** Identifying
translation depth between the physical chart (leg ratio (W−Kv)/W, difference Kv) and the model
chart (leg ratio (1+4(x−v))/(1+4x), difference 4v_mod) gives v₂(4·v_mod) = v₂(K·v_phys), i.e.

    v₂(v_mod) = κ + v₂(v_phys) − 2,

and this is **renormalization-invariant**: under x = x₀+2^μw, κ_loc + v₂(v_loc) − 2 =
(κ+μ) + (v₂(v)−μ) − 2 = κ + v₂(v) − 2. So the model-chart shift depth is pinned by the level-1
data. Against the computed level-1 tie v₂(v_phys) = δ−1 (FABLE_NU §2), the model resonance
v₂(v_mod) = ρ+1 becomes the single identity ρ = δ + κ − 4.

**(1c) ρ = r + O(1): still GAP, but localized.** The group law shows the renorm never touches the
multipliers, so IF the ledger identification (T1-ledger) holds with A_mod = unit·A, then ρ = r
exactly (O(1) = 0). What remains unpinned is exactly what was already flagged: the content
exponent ν′ and the log-vs-σ ledger identification. T1-depth cannot be closed past (1a)–(1b)
without T1-ledger; conversely nothing found here contradicts the model's depth demands.

**(1d) Consistency fingerprint [new, PROVED].** For the operative tied tail germ
H_t = Σ_{k≥3}c_k x^k, the pair derivative T′(x) = A·H_t′(x) − A′·H_t′(x−v) =
−d·x² + 2A′vx − A′v² + (deeper) has v₂(T′) = ρ on odd x and v₂(T′) = **ρ+2 exactly on
x ≡ 2 (mod 4)**: the cusp class is precisely the even-branch stationary range of the germ's own
derivative. The strata table of FABLE_T1TWIST_VERDICT §1 (nonvanishing classes {ρ, ρ+2, ≥ρ+4})
is the derivative-range fingerprint; the cusp is INTERNAL to the germ family, not an exotic
external twist. Any avoidance argument must therefore come from the completion geometry alone —
which is what §2 now settles negatively.

## 2. ξ_loc: where the twists actually come from, and their exact spectrum

Since recentering generates nothing (§1a), the ONLY source of twists is range-vs-modulus
incompleteness: the tied block's carrier is the intersection window (x, x−v ∈ I), an interval of
length ℓ = F − |v| with **v₂(ℓ) = v₂(v_phys)**, inside effective modulus 2^{N} (N = L − content),
operative regime F ≤ 2^L ≤ F².

**(2a) Sharp-cutoff completion support [PROVED; verified exactly].** For an interval of length ℓ
inside Z/2^N, the completion coefficients c_ξ (geometric sums) vanish EXACTLY on
{ξ ≠ 0 : v₂(ξ) ≥ N − v₂(ℓ)} and are nonzero on all of {0} ∪ {v₂(ξ) < N − v₂(ℓ)}
(script §4, exhaustive). Hence:

- Avoidance via window shape would need ρ+2 ≥ N − v₂(ℓ) = N − v₂(v), i.e. N ≤ 2ρ+3 — never in
  the operative regime.
- Avoidance via decomposition is impossible: any partition of the window into intervals has a
  piece with v₂(length) ≤ v₂(ℓ) = v₂(v) (valuations of a sum), and that piece's completion
  support contains the whole cusp class. **(a1) with sharp cutoffs: REFUTED.**

**(2b) DET-GRAM frame (smooth Poisson/Mellin modes) — the shell dichotomy [new].** In the actual
consumer (FABLE_DETGRAM_ATTEMPT §3, §5), the surviving completion modes are O(X^ε) integers h_ν
with |h_ν| ≲ Δ = |τ|Q/M ≤ V²/M ≤ X^ε, weights Σ_ν|ω_ν| ≪ X^ε. Then:

- **Deep shells 2^{ρ+2} > Δ: avoidance PROVED verbatim.** Every nonzero mode has
  v₂(h) ≤ log₂Δ < ρ+2, i.e. lands in the classes v₂ < ρ (exact 0), v₂ = ρ (≤ 2^{5/2}·2^{(N+ρ)/2},
  half exactly 0) or v₂ = ρ+1 (exact 0); the mode h = 0 is the deep class (≥ ρ+4), C = 8. So on
  every shell with ρ ≥ ε·log₂X + O(1), gate (ii) closes with the BANKED stratum-excised theorem
  and nothing new. **This is a genuine partial bank of route (a).**
- **Dominant shells 2^{ρ+2} ≤ Δ (all bounded ρ, which carry the pair-density mass Σ_r 2^{−r}):
  the cusp integers 2^{ρ+2}·odd ≤ Δ are genuine stationary modes with O(1) weights. Presence is
  unavoidable. (a1) on dominant shells: REFUTED.**

## 3. (a2) Multiplicity and absorption

**(3a) Multiplicity: threshold formally met.** Per (block, modulus) the diagonal blow-up lives at
the unique Airy twist ξ\*(germ) (P1 Thm 3: one bad point per modulus, Newton-computable), plus a
2-adically graded neighborhood. Raw per-block cusp multiplicity = 1 ≤ 2^{(N−ρ)/3−ρ/2} whenever
N ≥ 5ρ/2 — always operative. **If multiplicity were the binding quantity, (a2) would close.**

**(3b) But the binding quantity is the weighted contribution, and it breaks.** A single mode
h = ξ\* with O(1) weight contributes ≍ 2^{(2N+ρ)/3} against the per-block budget 8·2^{(N+ρ)/2}:
overshoot 2^{(N−ρ)/6}, the refutation ratio, undamped by the count. The coincidence h = ξ\* needs
ξ\* to BE a small integer (|ξ\*| ≲ Δ ≤ X^ε) to full graded depth. Certified: for the witness germ
(A,A′,v) = (243,245,4) the Airy twist is the fixed integer −248 = −2³·31 (v₂ = 3 = ρ+2), and the
diagonal law |S_N| = 2^{2N/3}, 2^{(2N+1)/3}, 0 (N mod 3) persists for ALL N with ξ fixed —
re-verified here by an independent implementation (k≥3 tail germ, exact modular Horner:
N = 12, 14, 15, 18 → 256, 0, 1024, 4096; controls ξ = −2, −16, 0, 8 all vanish; exact match to
FABLE_T1TWIST_VERDICT §2). So germs whose cusp mode sits inside the Poisson window EXIST; whether
the renormalized block family realizes them is exactly the T1-ledger GAP. Fail-closed: **no
uniform per-block absorption.**

**(3c) What absorption does survive (conditional).** With the graded bound
|S| ≤ C·2^{(N+ρ)/2+d(ξ)/2} (P1 §6.3 — still an OPEN formality; measured tail λ^{−3.5±0.5}), a
sharp-cutoff window of length 2^j in modulus 2^N pays cusp mass
≲ 2^{j−(N−ρ)/3} + O(N)·2^{(N+ρ)/2−ρ}, which fits inside the modulus-scale budget
N·2^{(N+ρ)/2} iff j ≤ (5N+ρ)/6. So route (a) also closes, conditionally on §6.3, in the
window-to-modulus regime 2^{N} ≥ ℓ^{6/5}. It FAILS exactly in the complete-effective-coordinate
frame the consumer needs (T1-ledger: O(1) balls per block, j = N−O(1)), by 2^{(N−ρ)/6}.

**(3d) The failure set is ℓ²-thin — which is the route-(b) statement.** Blocks with
|ξ\*|_balanced < 2^{(N−ρ)/6} have relative density ≲ 2^{(N−ρ)/6−N}; their total excess is
negligible after any mean-square average over blocks/modes, and the cusp class as a whole carries
only its Parseval-flat ℓ² share (banked: ℓ²-mean over ξ EXACTLY 2^{N+ρ}). The obstruction to (a)
is not mass but pointwise normalization — precisely what (b) removes.

## 4. Verdict and decision

- **(a1) cusp avoidance: REFUTED** on the dominant shells (exact support computation §2a, mode
  presence §2b); **PROVED on deep shells ρ ≥ ε·log₂X + O(1)** (new partial bank: gate (ii) closes
  there with C ≤ 8 and the banked excised theorem, no new cancellation needed).
- **(a2) absorption: fails uniformly** (single full-weight cusp mode, certified small-integer
  Airy germs, T1-ledger cannot exclude them); survives only shell-restricted (§2b), regime-
  restricted (§3c, conditional on open P1 §6.3), or on average over blocks (§3d = route (b)).
- **Route (a) as the transfer repair: DOES NOT CLOSE. Take route (b)** (ℓ²-averaged transfer):
  the consumer-side question is whether DET-GRAM's (CD4) mode budget survives with
  Σ_ν|ω_ν|² (RMS) in place of Σ_ν|ω_ν| — the cusp's RMS share is the flat 2^{N/2} with 2^{ρ/2}
  slack, and the bad-germ set is mean-square negligible. P1 §6.3 (T1-grade) becomes load-bearing
  for (b)'s tail control and should be struck next alongside it.
- **Third option flagged (positive-count surgery), not graded:** where the completion sits under
  a NONNEGATIVE count (Gram diagonal / E₄-type counts), a majorizing weight w ≥ 1_window with
  ŵ ≡ 0 on the single class v₂(ξ) = ρ+2 exists at relative mass cost O(2^{−ρ−2}) (kill the
  class-(ρ+2) spectral component of the indicator, which is O(2^{−ρ−2}) in sup norm, and repair
  nonnegativity by a flat +2^{−ρ−2}). This excises the cusp EXACTLY, but applies only to
  positive-count insertions, not to oscillating block sums; check against DET-GRAM §1 positivity
  before investing.
- Banked from this pass (permanent): (GL1)–(GL2) zero-recentering group law; uniform derivative
  valuation ρ−4 (full-log chart) and the even-branch cusp fingerprint (§1d); the chart identity
  v₂(v_mod) = κ + v₂(v_phys) − 2 with renorm invariance; the deep-shell avoidance lemma; the
  exact completion-support law {0} ∪ {v₂(ξ) < N − v₂(ℓ)}.
- **Dial: NO MOVE. b\* = 30/13 at σ = 7/10, c\* = 2/15 stand.**
