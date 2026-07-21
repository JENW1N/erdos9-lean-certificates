# FABLE_WEIGHTED_ENERGY — the WEIGHTED DEPTH-ENERGY THEOREM, audited and BANKED
(2026-07-21, audit of MATH_NOTES §90(C), session b3ba2db7. Fail-closed. Sources re-read
from disk this session: MATH_NOTES §§86–90, FABLE_MASTER_CHAIN (L3 + §3.3),
FABLE_ASM_W1 §(a) (the banked B9/F6 depth-energy re-proof), FABLE_DETGRAM_ATTEMPT §6.
Numerics: scratchpad `weighted_energy_check.py` (exact-Fraction identity + exact
Sylvester-inertia PSD on 30-point sets; float eigenvalue corroboration; layer-cake chain
check; adversarial stress to n = 1600 incl. 2-adic towers, B9-saturating clusters, nested
dyadic blocks, gradient-optimized weights; θ = 1 log-survival test). All pass, zero
failures. This file is the only workspace write. NO PUBLISHING — vault only.)

## §0. VERDICT UP FRONT

**PROVED — bankable.** Every claimed component re-derived in full: (1) the truncated
2-adic Riesz kernel is PSD via the exact telescoping expansion (verified symbolically and
in exact rational arithmetic); (2) the weighted bound follows from PSD-Cauchy + layer-cake
over superlevel sets with split s₀ = L₂²/L₁, convergence condition 2α > 1 ⟺ θ < 1, and
explicit constant C_B(θ)·(2/θ + 1/(1−θ))²; (3) the interface to banked B9/F6 is SOUND:
the banked proof (FABLE_ASM_W1 §(a)) runs on the hereditary ambient-capacity count, so it
is valid for arbitrary subsets of the selected set with the ambient X unchanged — exactly
what the superlevel sets need — and the diagonal cap 2^{θK} ≤ (4X)^θ is absorbed with an
explicit constant 4; (4) refutation attempts FAIL: worst adversarial ratio observed 4.7
(θ = 0.9, B9-saturating cluster, optimized weights) against a proved cap ≈ 149·C_B, flat
or saturating in n up to 1600. θ = 1 endpoint SURVIVES WITH A LOG (proof: ≤ log³;
numerics: effective single log). The theorem is SHARP (indicator weights on the
one-class cluster attain the order; observed 1.71 vs optimized 1.72 at θ = 1/2).
Dial: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED (this is a tool-strengthening, not a
gap closure). Consumption-chain impact in §7.

---

## §1. Setup: kernel and the hereditary capacity hypothesis

**Kernel.** For θ ∈ (0, 1], X ≥ 2, K := ⌈log₂(2X)⌉, and integers a, b:

    R_{θ,K}(a,b) := 2^{θ·min(v₂(a−b), K)},   v₂(0) := +∞ (so diagonal = 2^{θK}).

Write t := 2^θ ∈ (1, 2].

**Hypothesis (CAP).** A finite set 𝒜 = {A₁, …, A_R} of distinct integers satisfies
(CAP) with parameters (X, C₀), C₀ ≥ 1, if for every i and every integer r ≥ 0

    #{ j ≠ i : v₂(A_j − A_i) ≥ r } ≤ C₀ · X · 2^{−r}.

Two banked instances:
- **(CAP-int)** any set of integers inside an interval of length X: C₀ = 1 (a residue
  class mod 2^r meets the window ≤ X·2^{−r} times, excluding i itself).
- **(CAP-W)** the 1-separated large-value family of FABLE_ASM_W1 §(a): ≤ q·2^{−r}
  characters with A_j ≡ A_i (mod 2^r), × ≤ (T+1) 1-separated t-slots, so C₀X ≍ qT — this
  IS the banked B9/F6 capacity count ("a counting bound on the ambient family").

**Key structural fact (hereditarity).** (CAP) is a per-point bound against the AMBIENT
family, so every subset S ⊆ 𝒜 satisfies (CAP) with the SAME (X, C₀). Consequently
E_{≥r}(S) := #{(i,j) ∈ S², i ≠ j, v₂(A_i−A_j) ≥ r} ≤ |S| · min(|S|, C₀X·2^{−r}).
This is the property the layer-cake consumes; it is free here, by construction — no
appeal to any non-hereditary selection property is made anywhere below.

---

## §2. Lemma W1 (PSD) — PROVED

**Lemma W1.** For every finite set of integers, every θ ≥ 0 and every K ≥ 0, the matrix
R_ij = R_{θ,K}(A_i, A_j) is positive semidefinite.

*Proof.* Telescoping identity, exact for every integer m ≥ 0 and every real t:

    t^m = 1 + (t − 1) Σ_{k=1}^{m} t^{k−1}      [geometric sum: Σ = (t^m−1)/(t−1)].

Apply with m = min(v₂(A_i−A_j), K) and note 1_{min(v₂,K) ≥ k} = 1_{A_i ≡ A_j mod 2^k}
for k ≤ K (v₂(0) = ∞ included). Entrywise:

    R = J + (t − 1) Σ_{k=1}^{K} t^{k−1} P_k,
    (P_k)_{ij} := 1_{A_i ≡ A_j (mod 2^k)}.

J (all-ones) = Gram matrix of the constant map; P_k = Gram matrix of i ↦ e_{A_i mod 2^k}
(block-diagonal all-ones after grouping by residue class mod 2^k) — both PSD. For θ > 0,
t − 1 > 0 and t^{k−1} > 0, so R is a nonnegative combination of PSD matrices, hence PSD.
(θ = 0: R = J, trivial.) ∎

*Verification.* `weighted_energy_check.py` part (A): the expansion identity checked
ENTRYWISE in exact Fraction arithmetic (t ∈ {9/8, 3/2, 2}) and PSD checked by exact
symmetric congruence diagonalization (Sylvester inertia: all pivots ≥ 0; zero-diagonal
tail forces zero block) on random 30-point sets in [0, 10⁶], the 2-adic tower {2^i},
its odd translate, a one-class cluster mod 2^12, and a mixed set — all PASS, exactly.
Part (B): float eigenvalues at irrational θ = 1/2, λ_min > 0 on all test sets.

---

## §3. Lemma W2 (subset-uniform indicator bound = B9/F6 with diagonal) — PROVED

**Lemma W2.** Assume (CAP) with (X, C₀). Then for every subset S ⊆ 𝒜, s := |S| ≥ 1:

    (i)  θ ∈ (0, 1):  1_Sᵀ R_{θ,K} 1_S ≤ C_B(θ) X^θ s^{2−θ},
         C_B(θ) := 4 + C₀^θ [ 2^{θ+1} + 1/(1 − 2^{θ−1}) ] ≤ 8C₀ + C₀/(1 − 2^{θ−1});
    (ii) θ = 1:       1_Sᵀ R_{1,K} 1_S ≤ C C₀ X s (1 + log₂ s).

*Proof.* Diagonal: s·2^{θK} ≤ s·(4X)^θ ≤ 4X^θ s ≤ 4X^θ s^{2−θ} (θ ≤ 1, s ≥ 1).
Off-diagonal, by the W1 expansion summed over pairs:

    Σ_{i≠j∈S} t^{min(v_ij,K)} = E_{≥0}(S) + (t−1) Σ_{k=1}^{K} t^{k−1} E_{≥k}(S),

with E_{≥k}(S) ≤ s·min(s, C₀X 2^{−k}) (hereditarity, §1). Split at
r₀ := max(0, ⌈log₂(C₀X/s)⌉):
- E_{≥0} = s(s−1) ≤ s² ≤ (2C₀X)^θ s^{2−θ}   [ (CAP) at r = 0 gives s ≤ 2C₀X ];
- k ≤ r₀: Σ (t−1)t^{k−1} s² ≤ s² t^{r₀} ≤ s²·t·(C₀X/s)^θ = 2^θ C₀^θ X^θ s^{2−θ};
- k > r₀ (θ < 1, so t/2 = 2^{θ−1} < 1):
  Σ (t−1)t^{k−1}·sC₀X·2^{−k} ≤ sC₀X·Σ_{k>r₀}(t/2)^k ≤ sC₀X·(C₀X/s)^{θ−1}/(1−2^{θ−1})
  = C₀^θ X^θ s^{2−θ}/(1 − 2^{θ−1}).
Sum the four pieces: (i). At θ = 1 each tail term equals sC₀X/2 and there are
K − r₀ ≤ log₂(8s/C₀) of them: (ii). ∎

Remarks. (a) This RE-PROVES the banked B9/F6 (FABLE_ASM_W1 §(a): S_θ ≪_θ X^θR^{2−θ},
C_θ = 1/(1−2^{θ−1}) — same tail constant, recovered exactly) and makes the two
previously implicit points EXPLICIT: subset-uniformity (with ambient X — does not shrink
with S) and the diagonal absorption. (b) In the character application the cap never
bites off-diagonal: distinct Postnikov parameters differ by < q ≤ X < 2^K, so
min(v_ij, K) = v_ij for i ≠ j; the cap is a diagonal-only regularization making the
kernel finite. (c) The per-interval variant (capacity Q_I ≍ q(1+U) replacing C₀X) holds
verbatim — (CAP) is the only input.

---

## §4. Theorem W3 (WEIGHTED DEPTH-ENERGY) — PROVED

**Theorem W3.** Assume (CAP) with (X, C₀), and let θ ∈ (0, 1). For ALL x₁,…,x_R ≥ 0:

    Q(x) := Σ_{i,j} R_{θ,K}(A_i, A_j) x_i x_j
          ≤ C_B(θ) · (2/θ + 1/(1−θ))² · X^θ · (Σ x_i)^{2−2θ} (Σ x_i²)^θ.

**Corollary W3.5 (θ = 1/2, the consumed endpoint).**

    X^{−1/2} Σ_{i,j} 2^{min(v₂(A_i−A_j),K)/2} x_i x_j ≤ 36·C_B(1/2)·(Σx)(Σx²)^{1/2}
                                                     ≤ 36·C_B(1/2)·R^{1/2} Σx².

**Corollary W3.6 (per-interval ℓ²-currency form).** With capacity Q_I and R_I points:
Q(x) ≤ C(θ)·Q_I^θ R_I^{1−θ}·(Σx²) ≤ C(θ)·Q_I·(Σx²) — the weighted analogue of the
banked linearized product form S_θ ≪ C_θ R_I Q_I (which is the case x = 1).

**Endpoint θ = 1: SURVIVES WITH A LOG (does not fail).**
Q(x) ≤ C C₀ X (Σx²)(1 + log₂ R)³ — single log from W2(ii), log² from the truncated
layer-cake tail (the s-integral runs only to x_max, and log(x_max/s₀) ≤ log R since
x_max ≤ L₂ and L₂²/L₁ ≥ x_max/R). Numerically the effective growth is a SINGLE log
(part (E): Q/(X·Σx²) = 5.6, 6.1, 6.5, 7.0, 7.5 at n = 50…800; ratio/log n slowly
DEcreasing ≈ 1.4 → 1.1). Consistent with the θ = 1 claim degenerating to diagonal scale.

*Proof of W3.* Layer-cake: x_i = ∫₀^∞ 1_{x_i > s} ds, so with S_s := {i : x_i > s},

    Q(x) = ∫₀^∞ ∫₀^∞ 1_{S_s}ᵀ R 1_{S_u} du ds
         ≤ ( ∫₀^∞ (1_{S_s}ᵀ R 1_{S_s})^{1/2} ds )²        [PSD bilinear Cauchy–Schwarz, W1]
         ≤ C_B(θ) X^θ ( ∫₀^∞ n(s)^α ds )²,                 [W2, hereditary — S_s ⊆ 𝒜 arbitrary]

with n(s) := |S_s| (non-increasing) and α := (2−θ)/2 = 1 − θ/2 ∈ (1/2, 1). Let
L₁ := Σx_i, L₂² := Σx_i². Markov/Chebyshev: n(s) ≤ min(L₁/s, L₂²/s²), the two bounds
crossing exactly at s₀ := L₂²/L₁ (Markov smaller below, Chebyshev smaller above). Split:

    ∫₀^{s₀} (L₁/s)^α ds        = L₁^α s₀^{1−α}/(1−α)     [α < 1: integrable at 0]
    ∫_{s₀}^∞ (L₂²/s²)^α ds     = L₂^{2α} s₀^{1−2α}/(2α−1) [REQUIRES 2α > 1 ⟺ θ < 1]

and with s₀ = L₂²/L₁ BOTH pieces equal L₁^{2α−1} L₂^{2−2α} = L₁^{1−θ} L₂^{θ} times
1/(1−α) = 2/θ and 1/(2α−1) = 1/(1−θ) respectively. Hence
∫ n^α ds ≤ (2/θ + 1/(1−θ)) L₁^{1−θ} L₂^θ and Q(x) ≤ C_B(θ)(2/θ+1/(1−θ))² X^θ
L₁^{2−2θ} L₂^{2θ}. Note (Σx²)^θ = L₂^{2θ}. Homogeneity check: both sides degree 2 in x;
x = 1_S recovers W2 exactly (the weighted form INTERPOLATES the indicator bound). ∎
W3.5: Cauchy–Schwarz Σx ≤ R^{1/2}(Σx²)^{1/2}. W3.6: same + Q_I^θR_I^{1−θ} =
R_I(Q_I/R_I)^θ ≤ Q_I for R_I ≤ Q_I. θ = 1: replace W2(i) by W2(ii) and truncate the
tail integral at x_max as above. ∎

**Sharpness.** x = 1_S on the one-class-mod-2^{r₀} cluster with class capacity = s
(the B9-saturating configuration, FABLE_DETGRAM_ATTEMPT §6): every pair has v ≥ r₀,
Q ≥ s²·2^{θr₀} ≍ X^θ s^{2−θ} = X^θ(Σx)^{2−2θ}(Σx²)^θ. The weighted theorem is sharp at
indicator weights; numerics (part F): indicator ratio 1.71 at θ = 1/2, and gradient-
optimized weights improve this only to 1.72 — indicators are essentially extremal.

---

## §5. Interface audit (the three tasked questions)

**(a) PSD expansion:** PROVED symbolically (§2) + exact rational Gram/inertia check on
30-point sets (part A) + float eigenvalues (part B). No caveats; holds for ANY integers,
any θ ≥ 0, any K.

**(b) Layer-cake:** split point s₀ = L₂²/L₁ is the exact crossing of Markov and
Chebyshev and balances the two integrals identically (both = L₁^{1−θ}L₂^θ); convergence
condition 2α > 1 ⟺ θ < 1 is genuine — at θ = 1 the tail integral diverges
logarithmically but is truncated at x_max, giving log-survival, NOT failure (§4).
The full chain Q(x) ≤ (∫E(S_s)^{1/2}ds)² was ALSO verified numerically as an
inequality of record (part C), independently of the final bound.

**(c) Interface to banked B9/F6:** SOUND, on three points.
1. *Subset-validity:* B9's banked proof (FABLE_ASM_W1 §(a)) rests on the per-point
   ambient count E_{≥r} ≤ R·min(R, C·X·2^{−r}) — "no distributional assumption on W…
   a counting bound on the ambient family." That count is (CAP-W), which is HEREDITARY:
   any S ⊆ W is still 1-separated in the same ambient family. So the indicator bound
   holds for every superlevel set with the AMBIENT X (not shrunk) — precisely what the
   layer-cake consumes. No non-hereditary selection property is used.
2. *Diagonal capping:* banked B9 sums i ≠ j; the kernel adds the diagonal
   s·2^{θK} ≤ 4X^θs ≤ 4X^θs^{2−θ} — absorbed with explicit constant 4 (θ ≤ 1). In the
   character application the cap NEVER bites off-diagonal (|A_i − A_j| < q ≤ X < 2^K),
   so the capped kernel dominates the applied kernel 2^{θv_ij} with zero loss.
3. *Normalization:* X is the same capacity qT ≍ X in both statements; the per-interval
   variant substitutes Q_I ≍ q(1+U) verbatim (W3.6). No prefactor discrepancy (this is
   NOT touched by the §89 B6 modulus-prefactor audit, which concerns the completed
   kernel C^comp, upstream of any Gram bound).

**(d) Stress test:** refutation attempt FAILED (theorem survives). Adversarial battery:
2-adic towers {2^i} with geometric weights (all γ incl. 2^{−θ/2}), B9-saturating
one-class clusters, nested dyadic block towers (multi-scale saturation), random sets;
weights further optimized by multiplicative gradient ascent on log(Q/RHS) with Perron-
eigenvector starts; n up to 1600. Worst ratios: 2.02 (θ=.5), 3.00 (θ=.75), 4.71 (θ=.9)
— versus proved caps 36·C_B, 44·C_B, 149·C_B; flat or saturating in n (nested at θ=.9:
4.04 → 4.09 → 4.42 over n=400→1600 with ratio/log DEcreasing). The configurations that
saturate B9 saturate the weighted form at INDICATOR weights (the interpolation is tight
there) and gain nothing from non-flat weights — consistent with the proof, where the
only inequality beyond B9 is Cauchy–Schwarz in a PSD form.

---

## §6. Numerics evidence (script of record)

`/private/tmp/claude-501/-Users-john-arc/b3ba2db7-c59e-4af1-861e-81f8e4888f7c/scratchpad/weighted_energy_check.py`
(seed 20260721; copy into the vault if the scratchpad is ephemeral). Parts: (A) exact
expansion + exact PSD via Sylvester inertia, Fractions, t ∈ {9/8, 3/2, 2} × 7 sets — all
PASS; (B) float λ_min > 0 at θ = 1/2 — PASS; (C) layer-cake chain inequality — PASS;
(D) stress test table (§5(d)); (E) θ = 1 log-survival; (F) sharpness. Zero failures.

---

## §7. Where this strengthens the consumption chain

Grading note first: DIAL UNMOVED — at ℓ²-normalized coefficients the weighted form
reproduces exactly the banked exponents (W3.5 ⟹ the same R^{1/2}Σx², W3.6 ⟹ the same
R_IQ_I). It closes NO open lemma (L1/L2/R3ε/census untouched). What it does:

1. **B13's Cauchy step is SHORTENED and its hypotheses weakened.** The current route
   (FABLE_ASM_W1 (b′), enabled by §86(4) detector-removal-BEFORE-Gram) is forced to
   strip coefficients first because banked B9 was indicator-only, then apply the unit-
   weight depth-energy count. With W3 the coefficient-carrying Cauchy is ONE
   application: Σ c_i c_j |B_ij| ≪ X^ε(M/Q)·Q(c) with the banked masses (Σ|c|²W ≪ X^εM,
   §86(4)) slotting directly into (Σc²)^θ. Detector removal remains AVAILABLE but is no
   longer NECESSARY for this step — the coefficient-free (3.2) route and the weighted
   route now both close it, and the weighted route loses no X^ε to superlevel/dyadic
   pigeonholing (the layer-cake is loss-free).
2. **It is the native instrument for DET-GRAM-C route (c)** (FABLE_MASTER_CHAIN §3.3:
   "consume |C∘| in ℓ²-currency"). The cusp class is Parseval-flat; what was missing was
   a depth-energy bound that integrates completion WEIGHTS in ℓ² rather than counting
   selected pairs. W3.6 (Q(x) ≪ Q_I^θR_I^{1−θ}Σx²) is exactly that currency — linear in
   the ℓ²-mass, subset-uniform, PSD-native for a Gram expansion. This upgrades route (c)
   from "anticipated" to "tooled": its remaining content is only the cusp-class weight
   accounting, not the energy inequality.
3. **It completes the budget half of the endpoint-factorable reduction (§90(C)).** If
   |E_ij| ≤ Q^{1/2}ω_ij√(μ_iμ_j) with Σμ_i ≪ R, then W3.5 with x_i = √μ_i gives
   Σ|E_ij| ≪ Q^{1/2}X^{1/2}R^{1/2}·Σμ ≪ (QX)^{1/2}R^{3/2} in ONE line — the R^{3/2}
   envelope. The surviving gap of that route is therefore EXACTLY the endpoint
   factorization of the masses (a flatness-type statement, converging with §89's (MA)
   decomposition and §90(D)'s column-energy crux), NOT the energy budget. This sharpens
   the frontier statement: every route now points at factorization/flatness-through-
   completion as the unique analytic residue.
4. **B9/F6 itself is upgraded:** subset-uniformity and diagonal handling are now
   explicit banked statements (W2), and the capacity hypothesis (CAP) is isolated as
   the single input — any future selection scheme need only verify (CAP) to inherit the
   whole weighted toolkit.

---

## §8. Fail-closed inventory

PROVED this session: W1 (symbolic + exact-rational inertia); W2 incl. explicit constants
and the θ = 1 log form; W3 + W3.5 + W3.6 + θ = 1 endpoint (log³ proof, effective single
log numerically); sharpness at indicator weights; hereditarity of (CAP); compatibility
of the diagonal cap; the §7(3) one-line R^{3/2} consequence. VERIFIED-numerically: the
layer-cake chain inequality as such; stress battery to n = 1600, zero violations.
NOT claimed: any movement on L1 (P′_tw-exc/cusp), L2 (DET-GRAM-C weight accounting),
R3ε, census/L7; any change to POL-FRAME's flatness crux (W3 consumes masses, it does not
produce their factorization); any dial movement. Scope caveat: W3 is conditional on
(CAP) — hereditary by construction for (CAP-int) and (CAP-W); a selection scheme whose
depth bound does NOT come from an ambient capacity count would need separate audit.
DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED. NO PUBLISHING — vault only.
