# FABLE_ROWPARSEVAL_AUDIT — the §96 ROW-PARSEVAL window, audited item by item
(2026-07-21, audit of MATH_NOTES §96, session b3ba2db7. Fail-closed. Sources re-read from
disk this session: MATH_NOTES §§89, 90, 93, 94, 96; FABLE_WEIGHTED_ENERGY.md (the banked
§90(C) theorem W1/W2/W3 — the PSD and capacity inputs consumed below). The window's own
transcript is NOT on disk (§96 header: "audit pending access restore"), so every claim is
re-derived from the ledger statement independently; where the compressed ledger display is
ambiguous, all natural readings are adjudicated and the discrepancies are flagged
explicitly, per the §94 meta-lesson (mis-identifications gluing individually-proved
objects are the recurring failure — every identification verified independently here).
Numerics: `FABLE_ROWPARSEVAL_check.py` (vault copy; original at scratchpad
`rowparseval_check.py`), EXACT arithmetic on every algebraic claim — the θ = 1/2 kernel
lives in ℚ(√2), so PSD/Sylvester inertia, the congruence-Gram expansion, PSD-Cauchy,
D_I, and the ℓ^{4/3} certificate are all done in exact ℚ(√2)/Fraction arithmetic
(4th-power comparisons for the fractional exponents); floats only for corroboration and
adversarial search. ALL CHECKS PASS, zero failures. Dial does not move. Vault only.)

## §0. VERDICT UP FRONT (per-item grades)

| §96 item | grade |
|---|---|
| (1) ℓ^{4/3} weighted depth inequality | **PROVED** (explicit constant √2 ≤ 2; two fences noted) |
| (1a) D_I ≪ X^{1/2+ε} | **PROVED conditional on banked (CAP)**, with the 2^J ≪ X fence |
| (2) vector-valued accounting (R^{3/2} with ‖B‖_rP) | **PROVED** (one notation ERRATUM: Minkowski arrow direction as recorded is reversed; the inequality actually consumed is true; hypothesis fence: κ-majorant must be uniform in ω) |
| (3) Hadamard obstruction | **PROVED**, and strengthened: ‖B‖_rP = R^{1/2} EXACTLY (lower bound AND attained) |
| (4a) Fourier-product factorization lemma (5.1)–(5.2) | **PROVED in repaired form; the recorded display is CONDITIONAL** (exact for flat multipliers; REFUTED as a universal display under both natural readings — factor-\|G\| counterexample) |
| (4b) positive-definite localization | **PROVED** (in the natural reading; exact Schur-product/row-energy law) |

DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED (these are tool/architecture theorems;
no open lemma of the frontier closes). Vault only.

---

## §1. Item (1): the ℓ^{4/3} WEIGHTED DEPTH INEQUALITY — PROVED

**Statement audited.** κ_{rs} := 2^{min(v₂(A_r−A_s),J)/2} (v₂(0) := ∞, so diagonal
= 2^{J/2}); D_I := sup_{∅≠E} |E|^{−3/2} Σ_{r,s∈E} κ_{rs}. Claim:

    Σ_{r,s} κ_{rs} |x_r||y_s|  ≤  C · D_I · log^{1/2}(2R) · ‖x‖_{4/3} ‖y‖_{4/3}.

**Proof re-derived in full (with explicit constant C = √2, natural log).**

1. *PSD of κ (input).* κ = R_{1/2,J} of FABLE_WEIGHTED_ENERGY, at the irrational point
   t = √2. Lemma W1's telescoping congruence-Gram expansion
   κ = J₁ + (√2−1) Σ_{k=1}^{J} (√2)^{k−1} P_k (J₁ all-ones, P_k the mod-2^k congruence
   Gram) is algebraic in t and needs only t > 1 — valid verbatim at t = √2. RE-VERIFIED
   this session EXACTLY in ℚ(√2) (part A: entrywise identity + Sylvester-inertia PSD on
   towers, translates, one-class clusters, nested blocks, mixed, random; J binding and
   non-binding). This upgrades the banked audit, which had exact rational t plus float
   eigenvalues at t = √2. **The §90(C) PSD input stands, now exact at the consumed θ.**
2. *PSD-Cauchy.* For the PSD bilinear form: (1_Eᵀ κ 1_F)² ≤ (1_Eᵀ κ 1_E)(1_Fᵀ κ 1_F),
   hence by definition of D_I: 1_Eᵀ κ 1_F ≤ D_I |E|^{3/4}|F|^{3/4}. (Exact subset-pair
   check, part B: 600 random pairs, zero violations.) Note D_I's sup runs over subsets of
   the SAME index set that the superlevel sets live in — no ambient mismatch.
3. *Layer-cake + rearrangement.* |x_r| = ∫₀^∞ 1_{S_s}(r) ds with S_s = {r : |x_r| > s};
   Fubini (all terms ≥ 0) and step 2 give
   Σ κ|x||y| ≤ D_I (∫₀^∞ n(s)^{3/4} ds)(∫₀^∞ m(u)^{3/4} du). By Abel/rearrangement,
   ∫ n^{3/4} ds = Σ_m (m^{3/4} − (m−1)^{3/4}) x_{(m)} (decreasing rearrangement), and
   m^{3/4} − (m−1)^{3/4} ≤ m^{−1/4} — MVT gives (3/4)(m−1)^{−1/4} for m ≥ 2 and the
   comparison (3/4)(m−1)^{−1/4} ≤ m^{−1/4} ⟺ 81m ≤ 256(m−1), verified exactly to
   m = 10⁴ (part C-rearr; m = 1 is equality 1 = 1). Exactly the claimed
   m^{3/4}−(m−1)^{3/4} ≪ m^{−1/4}.
4. *Hölder 4/3-vs-4.* Σ_m m^{−1/4} x_{(m)} ≤ ‖x‖_{4/3} (Σ_{m≤R} m^{−1})^{1/4}
   ≤ ‖x‖_{4/3} (2 ln 2R)^{1/4} (H_R ≤ 1 + ln R ≤ 2 ln 2R, part C-harm). One log^{1/4}
   per side, log^{1/2} total — exactly as claimed. Collecting: **C = √2** (natural-log
   normalization); certified with slack as C = 2.

**Exact end-to-end certificate (part C).** Weights chosen as x = t³, t rational, so
‖x‖_{4/3}^{4/3} = Σt⁴ is rational; the inequality is certified by comparing FOURTH powers
in ℚ(√2), with D_I computed EXACTLY by full subset enumeration (bitmask DP) and a
rational lower bound for ln(2R) (safe direction). Configurations: 2-adic tower {2^i}
(flat/geometric/anti-geometric weights), one-class cluster mod 2^10 (flat/spike/opposed
geometric x≠y), nested dyadic block set, mixed multi-scale set, binding cap J = 6, plus a
float gradient-ascent adversarial search snapped to rationals and re-certified exactly.
All certificates PASS; worst observed ratio against D_I ln^{1/2}(2R)‖x‖‖y‖ is **0.576**
(vs proved √2) — no configuration approaches refutation, saturation is flat.

**(1a) D_I ≪ X^{1/2+ε}: PROVED conditional on banked (CAP), one fence.** By W2(i) at
θ = 1/2 + hereditarity of (CAP) (both banked in FABLE_WEIGHTED_ENERGY §§1–3):
Σ_{E×E} R_{1/2,K} ≤ C_B(1/2) X^{1/2}|E|^{3/2} for EVERY subset E with the AMBIENT X —
precisely "B9/F6 at θ = 1/2 applied to subsets"; dividing by |E|^{3/2} and taking the sup
gives D_I ≤ C_B(1/2) X^{1/2}. **Fence:** this needs J ≤ K = ⌈log₂ 2X⌉ (κ ≤ R_{1/2,K}
entrywise iff the cap does not exceed K; for 2^J ≫ X the SINGLETON subsets already force
D_I ≥ 2^{J/2} ≫ X^{1/2} — the diagonal, not the pairs). In the consumed regime
2^J ≍ Q_I ≤ X this is automatic, but it must be stated. Numerics (part D): D_I exact vs
C_B(1/2)X^{1/2} on all six configurations with the K-cap — all pass with margin.

**Reconciliation with FABLE_WEIGHTED_ENERGY (tasked).** ‖x‖²_{4/3} ≤ ‖x‖₁‖x‖₂ always
(4/3 is the midpoint interpolation of 1 and 2; part C-reconcile, 2000 trials), so at
x = y the new inequality is SHARPER than the W3.5 shape X^{1/2}(Σx)(Σx²)^{1/2} for skew
weights, at the price of log^{1/2}(2R) at flat weights — consistent with §96's "sharper
for spread weights". The derivation path is genuinely different (rearrangement/Hölder
instead of Markov–Chebyshev split), sharing only W1-PSD and the capacity input; it is an
independent second route, not a corollary of W3.

**GRADE: PROVED** (bankable with the two riders: κ-PSD via W1 at t = √2; D_I-bound
conditional on (CAP) with the 2^J ≪ X fence).

---

## §2. Item (2): the VECTOR-VALUED ACCOUNTING THEOREM — PROVED (one erratum, one fence)

**Statement audited.** ‖B‖_rP := inf over factorizations B^ω_{rs} = Σ_ℓ u_{r,ω,ℓ} v̄_{s,ω,ℓ}
of U·V, U := sup_r (Σ_{ω,ℓ}|u_{r,ω,ℓ}|²)^{1/2}, V := sup_s (Σ_{ω,ℓ}|v_{s,ω,ℓ}|²)^{1/2}.
Claim: if |T^ω_{rs}| ≤ κ_{rs} then |Σ_ω Σ_{r,s} B^ω_{rs} T^ω_{rs}|
≪ D_I log^{1/2}(2R) ‖B‖_rP R^{3/2}.

**Proof re-derived — TWO valid orders of operations.**

*Kernel-first order (no Minkowski needed).* Insert the factorization, majorize
|T^ω_{rs}| ≤ κ_{rs} (kernel-first), Cauchy over (ω,ℓ) AT FIXED (r,s):
Σ_{ω,ℓ}|u_{rωℓ}||v_{sωℓ}| ≤ ‖u_r‖₂‖v_s‖₂ (full (ω,ℓ)-energies). Then item (1) with
x_r = ‖u_r‖₂, y_s = ‖v_s‖₂ gives D_I log^{1/2}(2R)·‖(‖u_r‖₂)_r‖_{4/3}‖(‖v_s‖₂)_s‖_{4/3},
and the sup-row constraint gives ‖(‖u_r‖₂)_r‖_{4/3} ≤ R^{3/4}U. Product: R^{3/2}·UV; inf
over factorizations: ‖B‖_rP. In this order Minkowski is not used at all.

*Per-coordinate order (this is where Minkowski lives).* Apply item (1) per packet
coordinate (ω,ℓ) first, then Cauchy over (ω,ℓ) on the resulting products: one arrives at
‖u‖_{ℓ²_{(ω,ℓ)}(ℓ^{4/3}_r)} per side, and needs
**‖u‖_{ℓ²_{(ω,ℓ)}(ℓ^{4/3}_r)} ≤ ‖u‖_{ℓ^{4/3}_r(ℓ²_{(ω,ℓ)})}** — generalized Minkowski,
valid precisely because 4/3 ≤ 2 (the norm with the SMALLER exponent OUTERMOST dominates),
then ≤ R^{3/4}U as before. Same conclusion, same constant class.

**ERRATUM (direction of the recorded arrow).** §96/task record the step as "Minkowski
ℓ²(ℓ^{4/3}) ↪ ℓ^{4/3}(ℓ²)". Read as a normed embedding (X ↪ Y meaning ‖·‖_Y ≤ ‖·‖_X,
outer(inner) notation), that arrow is FALSE: the tensor u_{r,(ω,ℓ)} = δ_{(ω,ℓ),c(r)}
(each row its own mode, R rows) has ‖u‖_{ℓ^{4/3}(ℓ²)} = R^{3/4} > R^{1/2} =
‖u‖_{ℓ²(ℓ^{4/3})} — refuted EXACTLY at 4th powers (R³ > R², part F1). The TRUE
inequality — and the one the proof consumes — is the reverse embedding
ℓ^{4/3}(ℓ²) ↪ ℓ²(ℓ^{4/3}), i.e. ‖·‖_{ℓ²(ℓ^{4/3})} ≤ ‖·‖_{ℓ^{4/3}(ℓ²)}, valid since
4/3 ≤ 2 (part F2, 1000 trials). The "valid since 4/3 ≤ 2" tag in the record shows the
window knew the correct validity condition; the arrow as compressed into the ledger is
reversed. **Consequence for the theorem: NONE** — the consumed inequality is true and the
R^{3/2} conclusion stands; but the ledger display must not be cited as an embedding.

**Hypothesis fence.** The κ-majorant must hold UNIFORMLY IN ω per pair
(|T^ω_{rs}| ≤ κ_{rs} for every ω), not merely in ℓ²-mean over ω — the kernel-first step
consumes it inside the ω-sum. This is what "apply the κ-majorant per packet coordinate
FIRST" must mean; any consumption with only an averaged majorant needs a separate
argument.

**"NO square-root loss in mode count": CONFIRMED.** The mode count Ω never appears: the
Cauchy pairs u- against v-energies instead of counting modes, and the (ω,ℓ)-energy is
rolled into the rP-norm. R^{3/2} = (R^{3/4})² is forced by ‖1‖_{4/3} = R^{3/4} — the 4/3
exponent is exactly the one matching the R^{3/2} target, as the ledger says.

**Not verifiable here:** the "W2-safe by ordering" rider (a claim about where this sits
in the W-etiquette ordering of the campaign spec) references the window's construction,
whose transcript is not on disk. Flagged for the access-restore audit; it does not affect
the inequality itself.

**End-to-end numerics (part G):** adversarial sign-matched T (|T| = κ exactly, phases
aligned with B) on tower/cluster/nested configurations with random factorized B: bound
holds with ratio ≤ 0.04 against the certified constant.

**GRADE: PROVED** (with the Minkowski-arrow erratum recorded and the ω-uniform-majorant
fence stated).

---

## §3. Item (3): THE HADAMARD OBSTRUCTION — PROVED (and sharpened to equality)

**Statement audited.** H = Sylvester Hadamard of order R = 2^k as a single-mode tensor
(one ω, B^ω = H): entrywise Σ_ω|B^ω_{rs}|² = |H_{rs}|² = 1 (the STRONGEST fixed-pair
flatness), yet ‖B‖_rP ≥ R^{1/2}.

**Nuclear-norm argument re-verified, every link.**
1. *‖H‖_\* = R^{3/2}.* HHᵀ = R·I exactly (verified in integers for R = 2,4,8,16,32, part
   E1), so every singular value is √R and the nuclear norm is R·√R = R^{3/2}. ✓
2. *‖UV*‖_\* ≤ ‖U‖_F‖V‖_F.* By nuclear/operator duality: ‖UV*‖_\* = sup_{‖W‖_op≤1}
   |tr(W UV*)| = |⟨V, WU⟩_F| ≤ ‖WU‖_F‖V‖_F ≤ ‖U‖_F‖V‖_F. Standard and sound; float
   corroboration part E4 (300 trials). ✓
3. *Definition compatibility (the tasked chain-check).* The rP-norm constrains SUP-ROW
   energies U, V; Frobenius is the ℓ² of rows, so ‖U‖_F ≤ √R·U and ‖V‖_F ≤ √R·V —
   the "sup-row ⟹ ‖U‖_F ≤ √R·U" link is exactly right, and it is the only place R enters.
   The single-mode case is a genuine instance of the (ω,ℓ)-energy convention (the ω-sum
   is a singleton; ℓ runs over the arbitrary factorization rank L — the chain is uniform
   in L, including L > R; exact random-rational-factorization tests at L = R and L > R,
   part E3, zero violations). ✓
4. *Chain.* R^{3/2} = ‖H‖_\* ≤ ‖U‖_F‖V‖_F ≤ R·UV ⟹ UV ≥ R^{1/2} for EVERY
   factorization ⟹ ‖B‖_rP ≥ R^{1/2}. ✓

**Sharpening found by this audit:** the bound is EXACT. The balanced SVD factorization
U = H·R^{−1/4}, V = R^{1/4}·I attains UV = R^{1/2} (squared row energies R^{1/2}·R^{1/2}
= R, verified exactly, part E2), so **‖B‖_rP = R^{1/2} exactly** for the single-mode
Sylvester tensor. Float minimization search over factorizations finds nothing below
√R (part E5). The obstruction constant is not merely a lower bound — it is the value.

**Scope of the separation (stated precisely, fail-closed).** What is proved: fixed-pair
Parseval flatness (entrywise Σ_ω|B^ω_{rs}|² ≤ 1) does NOT bound ‖B‖_rP by anything below
R^{1/2}; hence ANY mass-accounting route that reaches the R^{3/2} envelope through the
rP-interface (item (2)) must consume structural input beyond entrywise flatness, or eat
an R^{1/2} loss (R^{3/2} → R²). Flatness is compatible with BOTH extremes: rank-one phase
tensors have ‖B‖_rP ≤ 1, Hadamard has R^{1/2} — so the rP-norm is genuinely invisible to
fixed-pair information. What is NOT claimed (and not needed for the architecture
conclusion): that the true completed-coefficient tensors of the campaign attain the
Hadamard extremal — the obstruction lives at the interface level, "exactly identifies
where the banked facts do not compose" (§96's wording is accurate). This upgrades §89's
qualitative "concentration is the enemy / Parseval alone cannot give flatness" to a
quantified separation with an explicit extremal witness.

**GRADE: PROVED** (with the sharpening ‖B‖_rP = R^{1/2} exactly).

---

## §4. Item (4a): the Fourier-product factorization lemma (5.1)–(5.2) —
## PROVED in repaired form; recorded display CONDITIONAL

The window text with the literal (5.1)–(5.2) displays is not on disk; the ledger records:
"row products through any finite-abelian completion have ‖·‖_rP ≤ (Σ|α_ξ|/|G|)·sup‖f‖·
sup‖g‖ — NO mode-count loss."

**What is PROVED (re-derived and exactly verified, part I1).** For a finite abelian G and

    B^ω_{rs} = (1/|G|) Σ_{ξ∈Ĝ} α_ξ f_r(ξ) ḡ_s(ξ) χ_ξ(ω),   ω ∈ G,

the balanced character factorization u_{r,ω,ξ} := s_ξ(|α_ξ|/|G|)^{1/2} f_r(ξ)χ_ξ(ω),
v_{s,ω,ξ} := (|α_ξ|/|G|)^{1/2} g_s(ξ) (s_ξ the phase of α_ξ) reproduces B exactly, and
its row energies are EXACTLY

    Σ_{ω,ξ} |u_{r,ω,ξ}|² = Σ_ξ |α_ξ| |f_r(ξ)|²   (same for v with g),

because the |G| modes ride on unimodular characters and the |G| from Σ_ω cancels the 1/|G|
of the balanced split. Hence

**Lemma FP (general form, PROVED):  ‖B‖_rP ≤ sup_r (Σ_ξ|α_ξ||f_r(ξ)|²)^{1/2} ·
sup_s (Σ_ξ|α_ξ||g_s(ξ)|²)^{1/2}** — with genuinely NO mode-count loss (no factor grows
with |G| beyond the α-mass itself; the naive per-mode triangle inequality would cost the
full mode count). Verified exactly over G = (ℤ/2)³ (real characters, rational α = ±8c²,
random rational f, g): factorization identity and row energies exact.

**Adjudication of the recorded constant (Σ|α_ξ|/|G|)·sup‖f‖·sup‖g‖ — three readings.**
- *Flat-multiplier reading* (|α_ξ| ≡ const on Ĝ — the regime of completed sums, where
  the multiplier is unimodular-normalized): Lemma FP's row energy becomes
  ᾱ‖f_r‖²_{ℓ²(Ĝ)} with ᾱ = Σ|α_ξ|/|G|, and the recorded display is EXACT — verified as
  an exact equality of squares (part I2). **In this reading (5.1)–(5.2) is TRUE.**
- *Sup-norm reading* (‖f‖ = sup_ξ|f(ξ)|): REFUTED exactly, off by a factor |G|:
  α = |G|·δ_{ξ₀}, f = g ≡ 1 gives B^ω_{rs} ≡ 1, and the diagonal lower bound
  ‖B‖_rP ≥ sup_r Σ_ω|B^ω_{rr}| = |G| (the Cauchy diagonal lemma, corroborated part I5)
  against a recorded display of 1 (part I3).
- *ℓ²(Ĝ)-norm reading with concentrated α*: REFUTED exactly (α = |G|δ_{ξ₀}, f = g =
  1_{ξ₀}: lower bound |G| vs display 1, part I4). Lemma FP handles both refuting
  configurations correctly (its bound is |G|, attained).

**GRADE:** the mechanism and the no-mode-count-loss claim are **PROVED** (Lemma FP is the
correct general statement and should be the banked form); the recorded compressed display
is **CONDITIONAL** — exact under flat multipliers, false as a universal statement under
either natural norm reading. Reconciliation against the window's literal (5.1)–(5.2)
normalization is OWED on access restore; until then only Lemma FP and its flat-multiplier
corollary may be consumed. This is precisely a §94-type compression hazard, caught at the
identification step.

## Item (4b): positive-definite localization — PROVED

Natural reading re-derived: if w is an autocorrelation window (w = ψ ∗ ψ̃, equivalently
positive-definite, ŵ = |ψ̂|² ≥ 0), then w(t_r − t_s) = ⟨φ_r, φ_s⟩ is a Gram of translates
φ_r = ψ(·−t_r), and Schur-multiplying any row-factorized tensor by it preserves row
factorization: u′_{r,ω,(ℓ,λ)} = u_{r,ω,ℓ}φ_r(λ), v′ likewise, gives EXACTLY
(B ∘ K)^ω_{rs} with row energies multiplying EXACTLY by K_rr = ‖ψ‖² = w(0):

    ‖B ∘ K‖_rP ≤ (sup_r K_rr)^{1/2} (sup_s K_ss)^{1/2} ‖B‖_rP = w(0)·‖B‖_rP.

Both the reproduction identity and the row-energy product law verified in exact rational
arithmetic (parts H1–H2). So time-windowing by autocorrelation windows costs only w(0) in
the rP-currency — "autocorrelation time-windows preserve row factorization" is correct,
and this is the right primitive for POL-FRAME v2's (1+U)/(1+|t_i|) concentration-ledger
item (that consumption itself is NOT audited here — the window text is owed).
**GRADE: PROVED** (as the Schur-PSD lemma above; literal window display owed on restore).

---

## §5. Numerics of record

`FABLE_ROWPARSEVAL_check.py` (vault; scratchpad original `rowparseval_check.py`,
seed 20260721). Parts: (A) exact ℚ(√2) congruence-Gram expansion + Sylvester-inertia PSD,
6 sets × 2 caps; (B) exact PSD-Cauchy, 600 subset pairs; (C) exact 4th-power certificates
of the ℓ^{4/3} inequality on 12 adversarial configurations (towers/clusters/nested/mixed,
binding and non-binding J, x ≠ y, spike/geometric/anti-geometric/depth-tuned weights,
snapped adversarial search; worst ratio 0.576 vs proved √2), exact rearrangement lemma,
harmonic bound, ‖x‖²_{4/3} ≤ ‖x‖₁‖x‖₂ reconciliation; (D) D_I ≤ C_B(1/2)X^{1/2} with the
K-cap fence; (E) Hadamard: exact HHᵀ = RI (R ≤ 32), exact attainment (UV)² = R, exact
(UV)² ≥ R on random rational factorizations incl. L > R, float nuclear-duality and
minimization; (F) exact Minkowski-arrow refutation + true-direction trials; (G)
accounting end-to-end with sign-matched adversarial T; (H) exact PD-localization; (I)
exact Fourier-product lemma + flat-case equality + both compressed-reading refutations.
**Zero failures.**

## §6. Fail-closed inventory

PROVED this session: items (1), (2), (3) of §96 in full, with explicit constants
(C = √2 for (1); the same constant class for (2); exact value R^{1/2} for (3)); Lemma FP
(the repaired (5.1)–(5.2)) and its flat-multiplier corollary; the Schur-PSD localization
lemma; the W1-PSD input re-proved exactly at t = √2. ERRATA/FENCES recorded: (i) the
Minkowski arrow in §96 as compressed is direction-reversed (the consumed inequality is
true — notation-only); (ii) the κ-majorant of (2) must be ω-uniform; (iii) the D_I bound
needs 2^J ≪ X (automatic in the consumed regime, must be stated); (iv) the (5.1)–(5.2)
display is flat-multiplier-only — the general banked form is Lemma FP. NOT verifiable
without the window transcript (owed on access restore): the "W2-safe by ordering" rider,
the literal (5.1)–(5.2)/(7.4)–(7.5) displays, the unit-packet-energy item (≡ §90(vi),
already banked-convergent, not re-audited), and the GAP = LPP formulation itself (a gap
statement, not a proved claim — nothing to grade). Nothing here closes L1/L2/R3ε/POL-SAT/
census; the Hadamard separation constrains ROUTES, it does not move the frontier.

---

**VERDICT.** All three §96 PROVED claims survive full independent re-derivation and an
exact-arithmetic adversarial battery, and are bankable: (1) the ℓ^{4/3} weighted depth
inequality is PROVED with explicit constant √2 (PSD-Cauchy on the exactly-re-verified
√2-kernel congruence-Gram expansion; rearrangement m^{3/4}−(m−1)^{3/4} ≤ m^{−1/4};
Hölder 4/3-vs-4 giving one log^{1/4} per side), its D_I ≪ X^{1/2+ε} corollary is PROVED
conditional on the banked (CAP)/B9-F6 capacity with the 2^J ≪ X diagonal fence; (2) the
vector-valued accounting theorem is PROVED — the kernel-first order needs no Minkowski at
all, the per-coordinate order uses the TRUE mixed-norm inequality ‖·‖_{ℓ²(ℓ^{4/3})} ≤
‖·‖_{ℓ^{4/3}(ℓ²)} (valid since 4/3 ≤ 2), and the ledger's arrow as recorded is
direction-reversed (notation erratum, exactly refuted by counterexample; no consequence
for the theorem) — with the fence that the κ-majorant be uniform in ω; (3) the Hadamard
obstruction is PROVED and SHARPENED to an exact value ‖B‖_rP = R^{1/2} (nuclear chain
R^{3/2} = ‖H‖_\* ≤ ‖U‖_F‖V‖_F ≤ R·UV verified link by link including the sup-row-to-
Frobenius step, attained by the balanced SVD factorization), making the flatness-vs-rP
separation an equality-witnessed architecture theorem. Of the auxiliary items, the
positive-definite localization lemma is PROVED (exact Schur-product/row-energy law,
cost w(0)), while the Fourier-product display (5.1)–(5.2) as compressed in the ledger is
CONDITIONAL: the correct general statement (Lemma FP, row energy Σ_ξ|α_ξ||f_r(ξ)|², no
mode-count loss) is PROVED and matches the recorded constant exactly for flat
multipliers, but the recorded display is exactly refuted (factor |G|) under both natural
non-flat readings — reconciliation with the window's literal normalization is owed on
access restore, and only Lemma FP may be consumed until then. No open lemma of the
frontier closes; the dial b* = 30/13 at σ = 7/10, c* = 2/15 is UNMOVED. Vault only.
