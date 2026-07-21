# FABLE_ASC_PROBE — independent skeptic audit of Agent 6's signed-cubic bypass (ASC_δ)
(2026-07-18, Fable. Read-only over AGENT6_BYPASS.md, FABLE_DIAL_ADJUDICATOR.md,
TWELFTH_P2_FULL.md §§5–9, LEMMA_62S.md. Only writes: this file + scratchpad script
`asc_probe.py`. Grades fail-closed. Two tasks: (1) adjudicate (ASC_δ) ⟹ c* ≤ 2/15 − δ/3
through the C1–C6 gate; (2) the decisive numerics: is (ASC_δ) itself plausibly TRUE —
does the signed cubic aggregate C₃ = Σ_{ω,d,w}(|K_{ω,d,w}|²−μ_{ω,d})³ show cancellation?)

## 1. Adjudication of the consumer chain (Task 1)

All algebra of AGENT6_BYPASS §§2–3 re-derived by hand and confirmed:
- (3.1): A³ = (A−μ)³ + 3μA² − 3μ²A + μ³ ≤ (A−μ)³ + 3μA² + μ³ (gap 3Aμ² ≥ 0). ✓
- (3.3): with (3.2) [hybrid 4th moment + cardinality, standard], error O(PH^{3+ε}); and
  17/5 − δ − 3 = 2/5 − δ > 0 (3.4), so (ASC_δ) ⟹ (SM6_δ). ✓
- (2.6)–(2.9): Markov PH^{17/5−δ−6β} vs cubed-detector mean value H^{6−6β} balance at
  P = H^{13/5+δ}, x = 5/(13+5δ) > 1/3; common exponent 30(1−β)/(13+5δ). ✓
- (2.10)–(2.12): flat cap 30/(13+5δ) meets the banked cusp envelope 30/(13+10|β−7/10|)
  exactly at |β−7/10| = δ/2; outside that neighborhood the old envelope is already below
  the cap, so uniformity on |β−7/10| ≤ δ/2 alone gives b* ≤ 30/(13+5δ), and via the
  proved dial map c* = 1 − 2/b* (adjudicator arrow ⑤, WGEN W-GEN″):
  c* ≤ 1 − (13+5δ)/15 = 2/15 − δ/3. ✓ (Matches Lean-audited claims.)

**Gate C1–C6** (the card is written for (J-iter) claims; applied analogically — items
C1–C5 as statement-form checks on the consumed hypothesis, C6 as the substance check):
- **C1 (named count, right shape): PASS.** (0.1)/(3.5) is an exact, quantified count with
  the actual detector weights and extracted branches — not an arbitrary-coefficient claim.
- **C2 (genuine fixed power): PASS as stated.** δ is a fixed constant in (0,1/5), uniform
  in P, H = P^{5/(13+5δ)+O(ε)}; the implication propagates fixed δ → fixed decrement δ/3.
  No o(1)/per-ε leak in the chain itself.
- **C3 (uniformity): PASS as stated** — uniform over every detector-returned well-spaced
  set, every divisor branch d ≤ P^ε, the natural window cover.
- **C4 (stratum range): PASS.** Unlike the J-iter M1 caveat, this route needs the cap only
  at the peak neighborhood |β−7/10| ≤ δ/2 (the rest of the envelope is already below the
  cap), which is exactly what (3.5) quantifies. No whole-window (DH-𝒲) hidden hypothesis.
- **C5 (bookkeeping): PASS.** (3.2) inputs are standard; all ε-losses absorb (σ bounded
  from 1, type-ii admissible).
- **C6 (transcends ℓ², the substance): FAILS AS ADVERTISED — see §2.** A sixth-moment
  object formally transcends ℓ² (it is not "one more exact ℓ²-identity"), but the claimed
  NEW coordinate — "signedness lets cancellation happen across characters, ordinates,
  extractions, windows" — is structurally vacuous on the very sets the consumer sums over.

**Verdict on the implication:** (ASC_δ) ⟹ c* ≤ 2/15 − δ/3 is **SOUND** as conditional
logic — every arrow checks. But the bypass premise is a mirage (§2), and the numerics on
the analytic input are negative (§3).

## 2. The structural finding (ROOT): signedness is vacuous on the consumed sets

The quantifiers of (3.5) restrict the w-sum to the well-spaced sets **returned by the GM
detector**, partitioned by an extracted divisor branch d achieving (2.3):
    A_{ω,d,w} = |K_{ω,d,w}|² ≥ H^{2β} P^{−O(ε)} ≥ H^{7/5−δ−O(ε)},
while μ_{ω,d} ≤ H/d ≤ H. Since 7/5 − δ > 1 (δ < 1/5, indeed δ < 2/5), for large P
**every consumed summand satisfies A − μ ≥ H^{7/5−δ−O(ε)} − H > 0**: on the actual
index sets, (A−μ)³ is pointwise POSITIVE, in fact A − μ = (1−o(1))A. Hence on those sets
    C₃(P,H) ≥ (1−o(1))·𝓜₆(P,H)   and (with (3.3)) C₃ = (1+o(1))𝓜₆ + O(PH^{3+ε}):
**(ASC_δ) ⟺ (SM6_δ)** on its own quantifiers. There is no sign to cancel; "only the total
signed sum is bounded" buys exactly nothing over the positive sixth moment. The route
therefore funnels straight back to the quarantined positive core that AGENT6 §4 itself
audits, where the proved bounds miss by H^{1/5+δ} (4.5) and H^{4/7+2δ} (4.7). The "only
strict relaxation found in this audit" is not a relaxation where it is consumed. (Signed
cancellation could only act on sets containing sub-mean points A < μ — sets the detector
never returns.)

## 3. Decisive numerics (Task 2)

Setup (scratchpad `asc_probe.py`; corpus-matched dyadic scales): q = 2^n, the full
primitive family mod 2^n ((ℤ/2^n)* = ⟨−1⟩×⟨5⟩, χ_{a,ε} with a odd; kernels for all a at
once via FFT over the 5-dlog), H = q^{5/12} (so Q = H^{12/5} = q, T₀ ≍ 1 per window),
K = Σ_{m≍H/d, odd} W(dm/H)χ(m)m^{it}, W = sin²-bump, μ = Σ|W(dm/H)|² exactly as (2.4).
Family size 2^{n−2} ≤ QP^ε matches the (3.2) cardinality — this is the MOST
cancellation-friendly well-spaced set available (detector sets are its subsets).
Control: iid Steinhaus phases, same weights/lengths (Gaussian limit: E(A−μ)³ = 2μ³,
E|A−μ|³ ≈ 2.414μ³, ratio ≈ +0.829).

Normalized per-point third moments, d = 1, t = 0 (c3 := E[((A−μ)/μ)³], triv := E[|…|³]):

| n  | H      | N (chars) | c3 arith | c3 random | C₃/TRIV arith | C₃/TRIV random |
|----|--------|-----------|----------|-----------|---------------|----------------|
| 12 | 32     | 1 024     | 0.814    | 0.793     | +0.677        | +0.678         |
| 14 | 57     | 4 096     | 1.194    | 1.205     | +0.747        | +0.755         |
| 16 | 102    | 16 384    | 1.486    | 1.636     | +0.783        | +0.803         |
| 18 | 181    | 65 536    | 1.835    | 1.758     | +0.817        | +0.812         |
| 20 | 322    | 262 144   | 2.011    | 1.851     | +0.828        | +0.818         |
| 22 | 575    | 1 048 576 | 2.252    | 1.934     | +0.842        | +0.826         |
| 24 | 1024   | 4 194 304 | 2.519    | 1.999     | +0.855        | +0.829         |

Findings, fail-closed:
1. **No cancellation at any scale.** C₃ = Θ(TRIV) throughout: the signed aggregate is
   0.68–0.85 of its absolute-value trivial size, POSITIVE, and the ratio is **increasing**
   in scale. Empirically δ ≤ 0.
2. **Anti-cancellation beyond the random model.** The random control saturates at the
   Gaussian value c3 → 2.00; the arithmetic kernels blow through it (2.01 → 2.25 → 2.52
   at n = 20, 22, 24). The excess (arith − random) grows like ≈ H^{1.0} over the last
   three scales — consistent with (and at least as large as) the off-diagonal solution
   count m₁m₂m₃ ≡ m₄m₅m₆ (mod q), H³ = q^{5/4} > q, which contributes +Θ(H^{18/5}) per
   character to the CENTERED cubic (centering removes diagonal/ℓ²-terms only, never the
   positive off-diagonal count). The arithmetic structure pushes C₃ UP, not down: the
   truth at scale is trending toward C₃ ≍ Q·H^{18/5} per window, i.e. exceeding the
   (ASC_δ) target Q·H^{17/5−δ} by H^{1/5+δ} — exactly the (4.5) loss, now with numerical
   support that it is not an artifact of the method but the size of the object.
3. **Single-signedness confirmed concretely.** On every threshold set A > λμ (λ = 2, 4,
   8, 16 — the shape of detector-returned sets), C₃/TRIV = +1.0000 identically at every
   scale: on consumed sets the "signed" sum IS the positive sum (§2). Points at the
   actual detector height A ≥ H^{1.4}: ZERO at every accessible scale (max A/μ ≈ 10–17
   ≪ H^{0.4}μ) — the β = 7/10 regime is governed by extreme large deviations, where the
   growing positive skew observed in (2) is evidence AGAINST, not for, a saving.
4. **Robust.** d = 3 branch (n = 20: arith 1.615 vs random 1.526; n = 22: 1.860 vs
   1.681) and t = 0.5 ordinate (n = 20: 2.011, unchanged) reproduce the picture.

## 4. Bottom line

The conditional implication is real and Lean-grade: IF (ASC_δ) held with fixed δ > 0,
the dial would move to 2/15 − δ/3. But (a) structurally, (ASC_δ) is EQUIVALENT to the
positive sixth-moment bound (SM6_δ) on its own quantifiers — the signed relaxation is
vacuous where it is consumed, so C6's "new cancellation coordinate" does not exist and
the route returns to the FKM-core hierarchy with the known 1/5 + δ deficit; (b)
numerically, the signed cubic aggregate shows NO cancellation at any tested scale
(C₃ = Θ(trivial), positive, ratio rising), and the arithmetic kernels are MORE
positively skewed than the random model, with an excess growing like a power of H
matching the off-diagonal congruence count. Nothing here is worth a proof wave; the
honest coordinate of the problem remains the positive large-value/sixth-moment core
(equivalently the Burgess-class short-sum wall of LEMMA_62S §6.2).

CONSUMER: SOUND; ASC_δ NUMERICS: DEAD
