# FABLE_DETGRAM_ATTEMPT — fail-closed attempt at the DET-GRAM completion lemma (W2)

(2026-07-18. Task W2 of §75: prove the detector-preserving local Gram-completion lemma, the last
assembly link. Grading: PROVED / GAP (with MISSING SUB-LEMMA) / REFUTED. Sources read in full:
§75 CONTEXT statement; FABLE_TIED_VERDICT (P′_tw ≡ T1-twist adjudication); FABLE_NU_MULTIPLICITY
(ν, the completed pair kernel, Q/2 involution); FABLE_MASTER_CHAIN §(C→C∘); AGENT8_BILINEAR
§0–§3 (two-leg completion, second-moment origin of the shift). Numerics: none required — this is
a structural-derivation audit.)

## Headline

**VERDICT: GAP.** The Gram skeleton and the diagonal profile (a) are PROVED at the required
strength, and the archimedean mode-count that caps the number of completion modes at X^ε from the
interval scale U₀ = V²/q is PROVED (made precise in §3). But part (b) as *stated* does not follow
from the *stated* input: the honest Poisson/Mellin completion of a **single** Gram entry
Σ_n c_n χ_iχ̄_j(n) n^{−iτ} w(n/M) produces the **single-parameter** completed kernel
C_{A_i−A_j}(h) = Σ*_{x} e_Q((A_i−A_j)F(x) + hx) — NOT the **two-parameter shifted** kernel
C∘_{A_i,A_j}(v_ν; h_ν) with distinct A_i, A_j evaluated at x and x−v that P′_tw is written to bound.
The shift v and the second parameter are the signature of a **second-moment / bilinear opening**,
one completion step beyond the stated input. That extra step is exactly the additive-twist family
FABLE_TIED_VERDICT already graded **transfer MISMATCH** (T1-twist). DET-GRAM therefore inherits,
verbatim, the one unresolved gap of the whole program; it does not remove it.

MISSING SUB-LEMMA stated exactly in §5. F3 resolved in §4 (detector structure IS load-bearing —
but precisely at the opening step that is missing, not at the single-entry completion).

---

## 1. The Gram skeleton — PROVED (standard duality, coefficient-agnostic)

Let W_I = {(t_i, χ_i)}_{i≤R_I} be 1-separated with |D_M(t_i,χ_i)| ≥ V, the t_i in an interval of
length U. Write D_M(t,χ) = Σ_n a_n χ(n) n^{−it} w(n/M), coefficients a_n = O(X^{o(1)}) detector
convolutions, Σ_n |a_n|² w(n/M) =: ‖a‖² ≍ X^{o(1)} M.

Set e_i(n) = χ_i(n) n^{−it_i} w(n/M)^{1/2}. Choosing unit phases b_i = D(t_i,χ_i)/|D(t_i,χ_i)|,
the vector T = Σ_i b_i e_i satisfies ⟨a·w^{1/2}, T⟩ = Σ_i |D(t_i,χ_i)| ≥ R_I V. Cauchy–Schwarz:

    (R_I V)² ≤ ‖a‖² · ‖T‖² = ‖a‖² · Σ_{i,j} b_i b̄_j G_{ij},   G_{ij} := Σ_n w(n/M) χ_iχ̄_j(n) n^{i(t_j−t_i)}.

Hence, with ‖a‖² ≪ X^ε M,

    **R_I² V² ≪ X^ε · M · (G_diag + G_off)**,   G_diag := Σ_i G_{ii},   G_off := Σ_{i≠j} |G_{ij}|.   (1.1)

This is (1.1) with the sign/duality structure the task names. It is the classical Montgomery/Halász
"squared" large-value inequality. **PROVED.** Note the off-diagonal kernel G_{ij} is
**coefficient-free** — the detector went into the scalar ‖a‖² ≍ M. This is the first crack that
F3 (§4) must resolve.

---

## 2. (a) Diagonal profile G_diag ≪ X^ε M R_I — PROVED, with the Q/2 spike counted honestly

G_{ii} = Σ_n w(n/M) |·|... = Σ_n w(n/M) = M·ŵ(0) ≍ M for each i (the coefficient-free kernel on the
diagonal is just the smooth mass). Summing, Σ_i G_{ii} ≍ M R_I, so G_diag ≪ X^ε M R_I. Feeding this
alone into (1.1) gives R_I V² ≪ X^ε M², the honest Gram diagonal bound. ✔

The stated worry ("count the Q/2-spike classes honestly") is real and I discharge it. Two i, j
with χ_i ≠ χ_j but t_i = t_j can produce a **near-diagonal** contribution when the Postnikov
involution ι: x ↦ x + Q/2 aligns the two phases. With F the dyadic Postnikov phase,
F(x+Q/2) = F(x) + (Q/2)·u(x), u a unit (FABLE_NU §2; MASTER_CHAIN line 164), so
e_Q(A_i F(x) − A_j F(x)) has a second stationary class exactly when 2(A_i − A_j) ≡ 0 (mod Q),
i.e. A_i − A_j ∈ {0, Q/2}. The v-multiplicity map derived from t_i − t_j therefore has spikes on
the single residue A_i − A_j = Q/2 (besides the true diagonal A_i = A_j). Because W_I is
1-separated and the characters are distinct, each i has at most O(1) partners with
A_i − A_j ∈ {0, Q/2}; the spike classes contribute Σ_i O(1)·M ≪ X^ε M R_I, absorbed into G_diag.
The spike does NOT inflate the bound. **(a) PROVED.** (This is the same "involution deletion is
O(1)" bookkeeping graded PASS in FABLE_TIED_VERDICT §2(4) and FABLE_NU §4.)

---

## 3. Archimedean mode count — PROVED: U₀ = V²/q ⟹ O(X^ε) completion modes

This is the one place the task flags as the *raison d'être* of U₀, and it does close. Take a single
off-diagonal entry and complete it. With τ := t_i − t_j, |τ| ≤ U ≤ V²/q, Q := q = 2^j:

    G_{ij} = Σ_n χ_iχ̄_j(n) n^{−iτ} w(n/M).

Write n = x + Qm, x mod Q, m ∈ [0, ≈ M/Q]. Poisson in m (dual variable h):

    G_{ij} = (M/Q) Σ_h ŵ_τ(h; ·) Σ*_{x mod Q} e_Q((A_i−A_j)F(x) + hx) + (archimedean weight),   (3.1)

where ŵ_τ carries the archimedean factor n^{−iτ} through Mellin. Two independent mode counts:

- **Additive (h) modes.** ŵ is negligible unless |h| ≪ (Q/M)·X^ε. Since Q = q ≤ X^{2/15}
  (RESTRICTED-CONDUCTOR complement, window 2 §9) and M ≥ X^{1/2}, we have Q/M ≤ X^{2/15−1/2} =
  X^{−11/30} ≪ 1. **#{h} = O(X^ε).** ✔

- **Archimedean (stationary) modes.** The m-phase is −(τ/2π) log(x+Qm) + (A_i−A_j)F′(x)m/(…) − hm.
  Its m-derivative varies by Δ ≍ |τ|·Q/(x+Qm) across m ∈ [0, M/Q], i.e. Δ ≍ |τ|·Q/M. The number of
  h admitting an interior stationary point is 1 + Δ = 1 + |τ|·Q/M. Now |τ| ≤ V²/q = V²/Q, so

        |τ|·Q/M ≤ V²/M.

  In the regime where the OFF-diagonal is not dominated by the diagonal (V ≲ M^{1/2+ε}; for
  V ≫ M^{1/2} the diagonal bound R_I ≪ M²/V² already wins and G_off is not needed), V²/M ≤ X^ε.
  **#{stationary modes} = O(X^ε).** ✔

So the total number of surviving modes ν in (3.1) is O(X^ε), and the choice U₀ = V²/q is *exactly*
the threshold making the archimedean oscillation contribute O(1)·X^ε: the identity
|τ|·(q/V²) ≤ 1 is the design equation. The weight bound Σ_ν |ω_ν| ≪ X^ε (the ω_ν being the ŵ_τ
Fourier coefficients times the stationary-phase amplitudes) follows: O(X^ε) modes each of amplitude
O(1) after normalization. **The mode-count claim of (b) is PROVED.**

**The Q^{1/2} normalization** (P′_tw is |C∘| ≪ Q^{1/2+ε}·2^{θv₂}) enters as the size of the
*complete* inner sum Σ*_{x mod Q}(…) in (3.1) after diagonal/involution removal; the prefactor in
(3.1) is M/Q. Combining, a single entry is bounded by (M/Q)·Q^{1/2}·(#modes) = M/Q^{1/2}·X^ε. The
**M/Q^{3/2}** of the target statement is M/Q^{1/2} divided by Q — see §5: that extra 1/Q is exactly
the normalizer AGENT8 §0(4) proves is *mandatory* once a **second** (bilinear) leg is completed,
which is the missing step. The normalization discrepancy is thus a symptom of the gap, not
independent of it.

---

## 4. F3 — where detector structure lives (RESOLVED: it is NOT used in the stated single-entry
completion; the overreach lives one step up, at the opening that is missing)

F3 asks whether a generic-coefficient version overreaches, and if so where the detector is used.

Finding: **the single Gram entry G_{ij} is coefficient-free** (§1) — the detector a_n was spent on
‖a‖² ≍ M. Therefore the completion of §3 uses NO property of the detector, and a
generic-O(1)-coefficient Dirichlet polynomial would satisfy the *identical* (1.1), (a), and the §3
mode count. If DET-GRAM were provable purely from §1–§3, it would prove a **generic** large-value
theorem — and that overreaches (it would contradict the known FKM/twelfth-moment barrier the corpus
lands on, FABLE_NU §5; a generic length-M polynomial does not enjoy R ≪ X^ε(M²V^{−2}+XM²V^{−4})).

The resolution of the paradox is the same object as the gap. The two-parameter shifted kernel
C∘_{A_i,A_j}(v; h) — distinct parameters at x and x−v — can only arise by **keeping** the detector
coefficients inside the sum and **opening the convolution by Cauchy–Schwarz**: writing
a_n = Σ_{de=n} α_d β_e (truncated Möbius powers) and completing in e with d as the correlation
variable, the diagonal of the opened square produces the shift v = e − e′ and, across the (i,j)
pair, the two distinct parameters A_i, A_j at the shifted arguments (AGENT8 §2 line 126; §3
"exact unit-box bilinear saturator"). **So the detector IS load-bearing — precisely at the opening
step that manufactures (v, h) — and that step is NOT the stated Poisson/Mellin completion of
Σ_n c_n χ_iχ̄_j(n) n^{−iτ}.** F3's second horn is the correct one: the overreach a generic version
would cause is blocked *only* by a step that DET-GRAM (b), as written, has silently assumed already
done. This is the gap, stated exactly in §5.

---

## 5. The GAP — MISSING SUB-LEMMA (exact statement)

The stated input of (b) is the single-index completion; its honest output is single-parameter:

    Σ_n c_n χ_iχ̄_j(n) n^{−iτ} w(n/M)  =  (M/Q) Σ_h ω_h · C_{A_i−A_j}(h) + O(X^{−100}),
    C_A(h) := Σ*_{x odd mod Q} e_Q(A·F(x) + h x).                                              (5.1)

The target of (b) is the two-parameter shifted kernel

    B_ij = (M/Q^{3/2}) Σ_ν ω_ν C∘_{A_i,A_j}(v_ν; h_ν),
    C_{A,A′}(v;h) = Σ*_{x odd mod Q} e_Q(A·F(x) − A′·F(x−v) + h x).                            (5.2)

(5.1) ≠ (5.2): the RHS of (5.1) has one parameter A_i−A_j, no shift, and prefactor M/Q; (5.2) has
two parameters, a shift v, and prefactor M/Q^{3/2}. Bridging them requires:

> **MISSING SUB-LEMMA (DET-GRAM opening).** For detector coefficients a = α ∗ β with the truncated
> dyadic Möbius profile, and for a 1-separated large-value pair contributing to G_off, there is a
> Cauchy–Schwarz / second-moment opening
>
>   Σ_{i≠j} |G_{ij}|  ≪  X^ε · (M/Q^{3/2}) · Σ_{A_i≠A_j} Σ_ν |ω_ν| · |C∘_{A_i,A_j}(v_ν; h_ν)|,
>
> with Σ_ν |ω_ν| ≪ X^ε and the (v_ν, h_ν) supported on O(X^ε) modes with |v_ν| controlled so that
> the extra 1/Q normalizer of (5.2) is the two-dimensional-completion Plancherel factor (AGENT8
> §0(4)); i.e. the opening must produce **exactly** the additive-twist two-parameter kernel that
> P′_tw bounds, uniformly in the twist h_ν, on the **incomplete** window of length |I| = F inside
> modulus Q.

This sub-lemma is **not proved anywhere in the corpus** and is, term-for-term, the object graded
**transfer MISMATCH** in FABLE_TIED_VERDICT §2(1): "Decomposing I into complete balls produces
unboundedly many balls, each carrying a recentering twist ξ·x; the theorem has no twist parameter."
The h_ν in (5.2) IS that per-ball twist ξ. P′_tw is stated with the twist h, so IF the opening
sub-lemma holds then P′_tw closes (b); but the opening sub-lemma is precisely T1-twist +
T1-ledger + T1-depth (FABLE_TIED_VERDICT §5), of which only T1-twist is "closest, plausibly
provable" and T1-ledger / T1-depth remain open corpus computations. DET-GRAM cannot be graded
PROVED while its own reduction depends on an unproved opening.

---

## 6. The refutation of naive depth-density — VERIFIED valid (as instructed)

Both windows REFUTED inserting a naive "selected-pair depth density 2^{−r}." Verification: if the
large-value set concentrates its parameters A_i in a single residue class mod 2^r (A_i ≡ a₀ mod
2^r for all i), then v₂(A_i − A_j) ≥ r for **every** pair, so 2^{θ v₂(A_i−A_j)} ≥ 2^{θ r} for all
~R² pairs — selected-pair depth density is **1**, not 2^{−r}. The naive insertion is therefore
false, and any bound resting on average depth density 2^{−r} for adversarial W collapses. ✔
REFUTATION CONFIRMED.

The DEPTH-ENERGY LEMMA (component (a) of §75) survives this because it does **not** use average
density; it uses the energy bound E_{≥r} ≪ R·min(R, X·2^{−r}). On the adversarial concentrated set
the min selects the **R** branch (not X·2^{−r}), capping the deep-pair count at R²·(bounded number
of deep levels) and giving S_θ(W) ≪_θ X^θ R^{2−θ} via the split at 2^{r₀} ≍ X/R. So the concentrated
adversary is exactly the case the min(R, ·) is designed to absorb — the lemma is honest, the naive
shortcut is not, and the two are consistent. This is a correct internal check, independent of the
§5 gap: the depth machinery is fine; the gap is upstream, in producing the depth-carrying kernel at
all.

---

## 7. Verdict and consequence for the assembly

- **§1 Gram skeleton (1.1):** PROVED (coefficient-agnostic duality).
- **(a) G_diag ≪ X^ε M R_I:** PROVED, Q/2 involution spike counted (O(1) per point).
- **§3 archimedean mode count / Σ|ω_ν| ≪ X^ε from U₀ = V²/q:** PROVED (|τ|·q/V² ≤ 1 is the design
  equation; #modes = O(X^ε) via #h = O(1) and V²/M ≤ X^ε in the off-diagonal-relevant regime).
- **F3:** RESOLVED — detector structure is NOT used in the single-entry completion (that entry is
  coefficient-free and a generic version would overreach); it IS used at the convolution-opening
  that manufactures the shift v and the two distinct parameters, and that opening is the missing
  step.
- **(b) reduction to C∘_{A_i,A_j}(v_ν; h_ν):** **GAP.** The stated single-index completion yields
  the single-parameter kernel (5.1); reaching the twisted two-parameter kernel (5.2) that P′_tw
  bounds requires the MISSING SUB-LEMMA of §5, which is identical to the T1-twist / additive-twist
  transfer object graded MISMATCH in FABLE_TIED_VERDICT. The extra 1/Q in M/Q^{3/2} is the
  Plancherel normalizer of that (second) completion — a symptom of the missing opening, not an
  independent quantity.

**Consequence.** DET-GRAM does NOT independently close the last assembly link. It reduces cleanly to
the *same* two-parameter additive-twist kernel the corpus already knows is the load-bearing open
item; it does not manufacture that kernel from the Gram off-diagonal by the stated completion alone.
Conditional on the §5 opening sub-lemma (equivalently on T1-twist + T1-ledger + T1-depth landing),
parts §1–§3 assemble the local Gram bound R_I ≪ X^ε M²V^{−2} and, via LOCAL-TO-GLOBAL (b of §75),
the global R ≪ X^ε(M²V^{−2} + XM²V^{−4}). Unconditionally: **GAP at the opening step.** FAIL-CLOSED.

Broken step: the reduction (b), specifically the emergence of the shifted two-parameter kernel
C∘_{A_i,A_j}(v_ν;h_ν) with prefactor M/Q^{3/2} from the single-index Poisson/Mellin completion,
whose honest output is the single-parameter C_{A_i−A_j}(h) with prefactor M/Q. The bridge is the
untracked bilinear opening = the corpus's own MISMATCHed T1-twist transfer.
