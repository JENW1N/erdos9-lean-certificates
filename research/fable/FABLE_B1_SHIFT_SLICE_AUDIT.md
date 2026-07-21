# FABLE_B1_SHIFT_SLICE_AUDIT — AUDIT A3+A4: common-shift polarization VERIFIED (with two edge riders), rank-one floor VERIFIED and reconciled with 𝒟*′/DD (it re-derives DD branch-2 from below, sharpens nothing), resonant-slice theorem VERIFIED (case analysis exact; F4's structure independently reproduced by machine on 27k+ pairs with the constant 2 SHARP; one binding-corner Q_I flag), composition A3∘A4 ANALYZED: bookkeeping-coherent but VACUOUS at binding (landing X^{14/13} vs capacity X^{4/13}) — blocked FIRST by the coefficient-removal bridge, THEN by the shallow layer. DIAL UNMOVED.

(2026-07-21, session b3ba2db7, fail-closed audit of FABLE_BATCH1_TRIAGE.md Part A items A3, A4.
Sources re-read from disk this session: FABLE_BATCH1_TRIAGE.md Part A in full; MATH_NOTES
§107 (Theorem DC, γ₀ = 13/30, 𝒟*′ repair), §111 (Theorem DD, reprice rule, DD-E1), §115
(6-gate verdict, η(CD4) = 0), §116 (batch digest); FABLE_DENT_VERDICT.md in full (esp. §3
DT-F1/DT-R1, §4 Theorem DD); FABLE_DD_AUDIT.md in full (esp. §2 tightness-on-𝒟*′, §3 DD-E1).
Source material: the vaulted digest's displays (the 13 full window texts are NOT available;
per MV-9 the digest reproduces the load-bearing displays verbatim-faithfully — everything
graded here is graded AS DIGESTED, flagged where the digest underdetermines a parameter).
Mission normalizations of record: D_M(t,χ) = Σ_{M<n≤2M} b_n χ(n) n^{−it}, Σ|b_n|² ≪ X^ε M,
rows per-character 1-separated in a length-U interval, U ≤ max(1, V²/q), |D| ≥ V ≥ M^{1/2+δ₀},
Q_I = q(1+U), conductors 2^j ≥ X^{2/15}, Postnikov depth m = j−2. §94 discipline enforced
(no glued identifications). Script: `b1_shift_check.py` (scratchpad; exact Fractions + numpy
toy systems + full Postnikov resonance sweep): **63/63 PASS**. THE DIAL DOES NOT MOVE IN
THIS WORKFLOW. Vault only.)

## §0. VERDICT UP FRONT

1. **A3 common-shift polarization (92m33 form): VERIFIED — grade PROVED** (as digested),
   with two edge riders made explicit (§1.4): (i) the theorem needs q₁′ ≥ 2, i.e.
   V² ≥ 8C_η X^η M — guaranteed on mission scope by the floor V ≥ M^{1/2+δ₀} for
   η < η₀(δ₀); (ii) the 2-power-ness of q₁′ is load-bearing twice (φ(2^ℓ) = 2^{ℓ−1}
   exactly, AND the principal-character recovery D_i(ψ₀) = D_i needs supp(b·χ_i) ⊆ odds).
   The factor bookkeeping φ(q₁′)·(2M/q₁′) = M is EXACT — the pigeonhole loses nothing.
   Numeric toy: every step reproduced to machine precision, including the conclusion
   max_h ℜC(h) ≥ (7/8)RV²/M on a coherent system.
2. **Rank-one floor: VERIFIED — grade PROVED** (elementary linear algebra; PSD identity
   machine-checked). RECONCILIATION (§2.3): the floor is NOT the same object as 𝒟*′'s
   saturation and NEITHER sharpens NOR merely restates it — it is the **detector-side
   complement**: 𝒟*′ bounds what the analyst can PROVE (upper-bound machinery,
   model-realized, not detector-realizable); the floor bounds what any REAL admissible
   system must HAVE (G_off ≥ R²V²/M − RM unconditionally). Its one genuinely new
   consequence: it re-derives Theorem DD's branch-2 count R ≪ M^{3−η}Q_I/V⁴ **from
   below** — (6.6)_η self-limits R to exactly DD's count — certifying that DD's
   rider-free Cauchy is unimprovable (independent confirmation of FABLE_DD_AUDIT §2
   "equality on 𝒟*′"). No dial content (wrong direction); bank as a consistency
   certificate.
3. **A4 resonant slice (88m26): VERIFIED — grade PROVED given F4 (CITED) + A1/A2 (CITED,
   parallel audit)**, and the F4 structure itself is now **PROVED-numerics at toy scale**:
   this audit independently implemented the completed Postnikov correlation and confirmed,
   on 27,216 off-resonance pairs (j = 9 exhaustive + j = 11 sampled), EXACT vanishing for
   r ≠ s at s ≤ m−4 (both cases r < s and r > s), the diagonal kill, and the resonant
   magnitude ≤ 2·2^{(m+s)/2} with the constant 2 **attained exactly** (sharp; the "2" is
   precisely the j = m+2 conversion 2^{(j+s)/2}). Deepest-slice arithmetic exact:
   8/13 − 2/15 = 94/195, and A₀ = 90/195 < 94/195 so the B-term dominates. ONE FLAG
   (§3.4): the quoted binding B₀ = X^{8/13} presupposes Q_I = X^{12/13}; admissible
   (U = X^{154/195} ≤ cap X^{184/195} at the conductor floor) but corner-specific — at
   U-saturation B₀ reaches M = X^{10/13} and the deepest slice reads X^{124/195}. The
   X^{−2/15} SAVING RATIO (64/q ≤ 64X^{−2/15}) is scope-uniform; the absolute level
   X^{94/195} is not.
4. **Composition A3∘A4 (§4): the objects compose FORMALLY and the bookkeeping is
   coherent — but the composed chain yields NO new estimate.** A3's forced shift
   w = hq₁′ has depth s = v₂(w) ≥ ℓ with 2^ℓ ≍ V²/M = the polarization scale, which
   lands EXACTLY in A4's slice range and in the regime where the slice bound is
   occupancy-dominated (crossover Q_I/M = X^{2/13} < V²/M = X^{4/13}). Granting the
   completion bridge for free, the composed inequality lands at
   R ≪ X^ε M⁴/V⁴·X^{2/13} = X^{14/13} at binding — vacuous by X^{5/13} against the
   actual R = X^{9/13} and by X^{10/13} against the F7 capacity X^{4/13}. Ranked blocks:
   (B1) the coefficient-removal bridge (dominant — its diagonal E·RM ≍ X^ε RM² alone caps
   the route at R ≪ (M²/V²)² = H², the SQUARE of the deep-ball capacity); (B2) the
   shallow layer (the expected block — it re-enters at Pólya–Vinogradov size the moment
   the complete-sum vanishing is left, and A2's PROVED all-shallow construction blocks
   every assembled/G_off-level variant). The one positive by-product: a FORCED-DEPTH
   structure lemma (§4.4), real but vacuous on mission binding (nonempty regime iff
   V > M^{3/4}; binding has V = X^{7/13} < M^{3/4} = X^{15/26}).

**DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED** (nothing here is a dent; A3+A4 are
γ-axis/η-axis = 0 objects per the §111 reprice rule, fully consistent with §115's η = 0
structural floor).

---

## §1. A3 — the common-shift polarization theorem, step by step

Setup as digested (92m33 window, the stronger form). R rows (χ_i, t_i), each with
|D_i| ≥ V; coefficients b_n supported on odd n ∈ (M, 2M] with E := Σ|b_n|² ≤ C_η X^η M;
q₁′ := the largest 2-power ≤ min(q, V²/(4C_η X^η M)); write q₁′ = 2^ℓ.

### 1.1 The local second moment and its expansion — VERIFIED (identity)

S_i(q₁′) := Σ_{ψ mod q₁′} |D_i(ψ)|², D_i(ψ) := Σ_n b_n χ_i(n) ψ(n) n^{−it_i}. Opening the
square and applying orthogonality Σ_ψ ψ(n)ψ̄(m) = φ(q₁′)·1_{n≡m (q₁′)} (valid since all
n, m in the support are odd, hence coprime to the 2-power q₁′):

  S_i(q₁′) = φ(q₁′) Σ_{n≡m mod q₁′} b_n b̄_m χ_i(n)χ̄_i(m)(n/m)^{−it_i}.   ✓ EXACT

Machine check (script Part 1): the identity holds to machine precision on the toy system
(j = 9, M = 256, q₁′ = 8, four rows) AND for random b (it is structural, not tuned).

### 1.2 Principal-character lower bound — VERIFIED, with the load-bearing observation

S_i ≥ |D_i(ψ₀)|², and D_i(ψ₀) = D_i EXACTLY — not approximately — because χ_i (conductor
a 2-power) already annihilates even n, so the coprimality restriction (n, q₁′) = 1 is
EMPTY on the support. Hence S_i ≥ |D_i|² ≥ V². ✓
**Load-bearing subtlety (would break for general q₁′):** if q₁′ had an odd prime factor p,
ψ₀ would delete the n ≡ 0 (mod p) terms and the lower bound |D_i(ψ₀)| ≥ V would FAIL.
The 2-power choice is essential, not cosmetic. (Second use of 2-power-ness below in 1.4.)

### 1.3 Diagonal budget and off-diagonal mass — VERIFIED

Diagonal (n = m) contribution = φ(q₁′)·E. With φ(2^ℓ) = 2^{ℓ−1} = q₁′/2 (ℓ ≥ 1):
φ(q₁′)E ≤ (q₁′/2)·C_η X^η M ≤ (1/2)·(V²/(4C_η X^η M))·C_η X^η M = **V²/8**. ✓
(The same bound holds when the min is attained at q: q₁′ = q ≤ V²/(4C_ηX^ηM) gives the
identical chain.) Hence per row: Off_i := S_i − φ(q₁′)E ≥ V² − V²/8 = **7V²/8**. ✓
Machine check: off-mass ≥ 7V²/8 confirmed per row on the toy.

### 1.4 The two edge riders (new, minor — the only findings against A3)

- **(R-A3-1) q₁′ ≥ 2 is required** (at q₁′ = 1: φ(1)·(2M/1) = 2M ≠ M, and the budget
  chain needs φ = q₁′/2). q₁′ ≥ 2 ⟺ min(q, V²/(4C_ηX^ηM)) ≥ 2, i.e. **V² ≥ 8C_ηX^ηM**.
  On mission scope V ≥ M^{1/2+δ₀} with M ≥ X^c (binding c = 10/13) this holds for every
  η < 2cδ₀ and X large — a rider, not a gap. Script: the ℓ = 0 failure is exhibited.
- **(R-A3-2)** the display's congruence classes and shift range: pairs n ≡ m (q₁′), both
  in (M, 2M], n ≠ m ⟹ m = n + hq₁′ with h ≠ 0, **|h|q₁′ < M strictly** ✓ (|n−m| ≤ M−1);
  admissible-shift count ≤ 2M/q₁′ ✓ (both signs).

### 1.5 The pigeonhole and the exact factor bookkeeping — VERIFIED (the ordered check)

Summing over rows: φ(q₁′) Σ_{h≠0} ℜC(h) = Σ_i Off_i ≥ (7/8)RV², where
C(h) := Σ_{i=1}^R Σ_n b_{n+hq₁′} b̄_n χ_i(n+hq₁′)χ̄_i(n)((n+hq₁′)/n)^{−it_i}
(support convention kills out-of-window terms; Σ_h is real since C(−h) = C̄(h)).
Pigeonhole over the ≤ 2M/q₁′ shifts (max ≥ average, valid with signed terms):

  max_h ℜC(h) ≥ (7/8)RV² / (φ(q₁′)·2M/q₁′) = (7/8)RV²/M,

because **φ(q₁′)·(2M/q₁′) = 2^{ℓ−1}·2M/2^ℓ = M EXACTLY** — the factor-2 from φ(2^ℓ) =
2^{ℓ−1} cancels the factor-2 from the two-sided shift range. No constant is lost; the
digest's bookkeeping is exact. ✓ (Script: integer identity for ℓ = 1..12; toy conclusion
max_h ℜC(h) ≥ (7/8)RV²/M attained; global bookkeeping φΣ_hℜC(h) = Σ_iOff_i to machine
precision.)

**Conclusion: ∃ h ≠ 0, |h|q₁′ < M with ℜC(h) ≥ (7/8)RV²/M — as digested. PROVED.**
Pre-completion, common to the whole system, W4-compliant as claimed (no completion is
ever applied; compliance labels CITED from the bank's wall definitions).

### 1.6 The conditional partner — CONFIRMED as stated, NOT proved

If |C(h)| ≪ X^ε Q_I^{1/2}R^{1/2} (square-root cancellation in rows AND modulus), then
RV²/M ≪ X^ε Q_I^{1/2}R^{1/2} ⟹ **R ≪ X^{2ε} Q_I M²/V⁴** = the F7 capacity. Algebra
verified exactly (script, two parameter tuples; at Q_I = V² it degenerates to the
deep-ball capacity M²/V², matching A1). The hypothesis is a genuine open estimate —
correctly displayed as NOT proved. The rowwise (91m59) variant Σ_{h≠0} ≥ 3V²/4 is the
same argument with budget V²/4; consistent.

## §2. The coherent rank-one floor — verification and the ordered reconciliation

### 2.1 The projection identity — VERIFIED (PROVED; machine-checked PSD)

Let u_i ∈ ℂ^N be the unit-modulus row vectors u_i(n) = χ_i(n)n^{−it_i} on odd n ∈ (M, 2M]
(N ≍ M/2), U the R×N matrix with rows u_i, b the coefficient vector. Then D = Ub (i.e.
D_i = Σ_n b_n u_i(n)) and the raw window Gram B := UU^* satisfies

  B = DD*/‖b‖² + C,  C = U(I − bb*/‖b‖²)U^* ⪰ 0,

since I − P_b ⪰ 0 (orthogonal projection). ✓ Exact one-line proof; numerically the
smallest eigenvalue of C is ≥ −10⁻⁸‖B‖ on a random 5-row system (script Part 2).

### 2.2 The floor — VERIFIED (PROVED)

Test with z_i = D_i/|D_i|: z*Bz ≥ |z*D|²/‖b‖² = (Σ|D_i|)²/‖b‖² ≥ R²V²/‖b‖². Subtracting
G_diag = tr B ≍ RM (each B_ii = #odd window points ≍ M/2, unconditionally):

  G_off ≥ (R²V²/‖b‖² − G_diag)_+ ≍ R²V²/M  whenever R ≫ M²/V² (= X^{6/13} at binding,
  where R = X^{9/13} qualifies). ✓  [G_off = the sup-normalized off-diagonal bilinear form.]

Machine check: the full chain z*Bz ≥ (Σ|D_i|)²/‖b‖² ≥ R²V²/‖b‖², and the Cauchy
consistency Σ_{i≠j}|B_ij|² ≥ G_off²/R², both PASS.

### 2.3 RECONCILIATION with 𝒟*′ (§107 DT-R1) and Theorem DD (§111) — the ordered question

**Is this floor the same object as 𝒟*′'s saturation? NO — they are complements sitting on
opposite sides of the same wall:**

- **𝒟*′** (FABLE_DENT_VERDICT §3, DT-R1) is an *upper-bound-side adversary*: an in-model
  configuration (explicitly "not claimed realizable by an actual detector") certifying that
  the banked machinery cannot PROVE G_off below R²Q_I^{1/2}, and saturating
  Σ|G_ij|² ≍ M²Q_I at R ≍ M — which VIOLATES (6.6)_η for every η > 0 (FABLE_DD_AUDIT §2).
  It fences the hypothesis (6.6)_η from being provable.
- **The floor** is a *lower bound on the true object for every REAL admissible system*
  (any actual selected detector family with |D_i| ≥ V): coherent off-diagonal Gram mass
  ≥ R²V²/M − O(RM) is FORCED. It fences the hypothesis space from below: no theorem, on
  any axis, can assert G_off ≪ R²V²/M^{1+κ} (κ > 0) for the mission class.

**Does it sharpen 𝒟*′? NO.** At the binding T-degenerate corner (M = X^{1/2}, Q_I ≍ X,
R = M) the floor gives MV² ≍ X^{1+δ₀} ≪ R²Q_I^{1/2} = X^{3/2}; the floor is strictly
below 𝒟*′'s certified value everywhere in mission range (V ≤ M ⟹ R²V²/M ≤ R²Q_I^{1/2}).
γ = 0 (§107) is untouched.

**Does it merely re-derive it? Also no — it re-derives something else, and that is its
value:** combining the floor with the Cauchy Σ_{i≠j}|G_ij|² ≥ G_off²/R² ≥ R²V⁴/M² and
inserting the hypothesis (6.6)_η: Σ_{i≠j}|G_ij|² ≪ X^ε M^{1−η}Q_I R forces

  R²V⁴/M² ≪ X^ε M^{1−η}Q_I R  ⟺  **R ≪ X^ε M^{3−η}Q_I/V⁴** — EXACTLY Theorem DD's
  branch-2 count (FABLE_DD_AUDIT §1), now derived FROM BELOW: the hypothesis (6.6)_η
  self-limits the row count to DD's bound on every real system. ✓ (script: symbolic
  identity at two rational tuples incl. η = 53/65.)

So the floor is an independent **tightness certificate for Theorem DD**: DD's one
rider-free Cauchy cannot be improved (matching DD-audit's "equality on 𝒟*′" from the
model side, now confirmed from the detector side). It is "the quantitative form of 𝒟*′'s
coherence" in exactly this sense — same *phenomenon* (coherence forces off-diagonal
mass), different *side of the inequality*. **§94 hygiene note:** the floor lives on the
RAW window Gram; identifying B_ij with TKCOMP completed entries would be glue — the
argument never does this (it never invokes (3.2)), and none of the above requires it.

**Grade: PROVED. Bank as: consistency/tightness certificate (no dial content — a lower
bound points the wrong way; it can never move b).** Per the §111 reprice rule it is
neither a γ-fragment nor an η-fragment: it PRICES the axes, it does not pay them.

## §3. A4 — the resonant-slice theorem

### 3.1 Slice survival: the case analysis — VERIFIED (PROVED given F4's structure)

F4's structure (as digested): C_{A,A'}(v) = 0 unless v₂(v) = r := v₂(A−A') exactly,
whenever m − min(r, v₂(v)) ≥ 4; diagonal law kills A = A'. Fix v_s with v₂(v_s) = s,
1 ≤ s ≤ m−4. For an off-diagonal pair of depth r:

- **r < s:** min(r, s) = r < s ≤ m−4 ⟹ m − r > 4 ≥ 4: vanishing criterion ACTIVE;
  resonance would need v₂(v_s) = r, but v₂(v_s) = s ≠ r ⟹ C = 0. ✓
- **r > s:** min(r, s) = s ≤ m−4 ⟹ m − s ≥ 4: criterion ACTIVE; resonance needs
  v₂(v_s) = r ≠ s ⟹ C = 0. ✓
- **r = s:** resonant — survives, |C| ≤ 2·2^{(m+s)/2} (F4 magnitude law).
- **diagonal:** killed at s ≤ m−4 by the diagonal law (consistently: r = ∞ ⟹
  min = s, criterion active, resonance impossible). ✓

So for EVERY s in [1, m−4], only exact-depth-s pairs survive — both directions checked;
the range cap s ≤ m−4 is exactly what keeps the criterion active in the r > s case and
kills the diagonal. **The case analysis is complete and correct.**

### 3.2 Independent machine verification of F4's structure itself (NEW: PROVED-numerics)

This audit did not merely consume the digest: the completed Postnikov correlation
C_{A,A'}(v) = Σ_{n odd mod 2^j} χ_{η,A}(n+v)χ̄_{η,A'}(n) (χ_{η,A}((−1)^e5^x) =
(−1)^{ηe}e(Ax/2^{j−2}), m = j−2) was implemented from scratch (script Part 3):

- **j = 9 exhaustive** (all 64 odd A mod 2^7, all ordered pairs, slices s = 1..3, two
  odd multipliers per depth): 17,024 off-resonance evaluations — **exact vanishing, zero
  violations**; diagonal kill at s ≤ m−4 — zero violations; 7,168 resonant evaluations —
  all ≤ 2·2^{(m+s)/2}, **max ratio |C|/2^{(m+s)/2} = 2.000000: the constant 2 is
  ATTAINED (sharp)**, and indeed 2·2^{(m+s)/2} = 2^{(j+s)/2} exactly — the "2" is the
  m = j−2 conversion, not slack.
- **j = 11 sampled** (36 of 256 odd A, s = 1..5): 10,192 off-resonance — zero
  violations; 2,408 resonant — bound holds, ratio again exactly 2.
- **η = 1 same-η pairs** (2,080 pairs): off-resonance vanishing holds verbatim. (Cross-η
  pairs untested — presumed outside F4's same-η scope; flag if a window consumes them.)

This upgrades the load-bearing input of A4 from CITED-as-digested to **CITED + reproduced
at toy scale**, the strongest grade available without the F4 window text.

### 3.3 The slice bound R_s(z) ≤ 2P_s and its A2 consumption — VERIFIED

Triangle inequality over surviving (= exact-depth-s ordered) pairs with |z_i| = 1:
R_s(z) := 2^{−(m+s)/2}|Σ_{i≠k} z_iz̄_k C(v_s)| ≤ 2^{−(m+s)/2}·P_s·2·2^{(m+s)/2} = 2P_s. ✓
Then P_s ≤ Σ_i #{k : A_k ≡ A_i mod 2^s} ≤ R·max_a R(s,a) and A1's occupancy theorem
(CITED here; audited in the parallel A1+A2 workflow) gives

  R_s(z) ≪_ε X^ε R(A₀ + B₀2^{−s}),  A₀ = M²/V², B₀ = MQ_I/V². ✓ formula-level.

### 3.4 Binding values and the deepest slice — VERIFIED EXACT, with ONE FLAG

At M = X^{10/13}, V = X^{7/13}: A₀ = X^{6/13} ✓. **FLAG (F-A4-1): B₀ = X^{8/13} forces
Q_I = X^{12/13}** (exact: 10/13 + Q − 14/13 = 8/13 ⟺ Q = 12/13); the digest does not
display which (q, U) realizes it. Admissibility CHECKED: at the conductor floor
q = X^{2/15}, U = Q_I/q = X^{154/195} ≤ cap V²/q = X^{184/195} ✓ — the corner exists in
mission scope. But it is a CORNER, not the envelope: at U-saturation (Q_I ≍ V²) B₀
reaches M = X^{10/13} and the deepest slice reads X^{10/13−2/15} = X^{124/195}. **The
X^{−2/15} saving RATIO is scope-uniform** (2^{−(m−4)} = 2^4·2^{−m} = 64/q exactly, since
q = 2^{m+2} — verified for m = 6..13 — and q ≥ X^{2/15} is the mission conductor floor);
**the absolute level X^{94/195} holds at the quoted Q_I = X^{12/13} corner only.**
Deepest-slice arithmetic exact: 8/13 − 2/15 = 94/195 ✓; A₀ = 90/195 < 94/195 so the
B-term dominates and R_{m−4}(z) ≪ X^ε R X^{94/195} ✓ — a genuine X^{−2/15+ε} saving
against the slice benchmark R·B₀ = RX^{8/13} at that corner. Also verified: s = m−4 is
inside the theorem's range (endpoint included).

### 3.5 "Direct summation ... no assembly" — CONFIRMED

Σ_{s≤m−4} R_s ≪ X^ε R(A₀·m + B₀) = X^ε R(X^{6/13}m + X^{8/13}): one shift per depth
controls only the deep-stratified pair mass; the depth-0/shallow population — which by
A2's PROVED limitation can be ALL R(R−1) off-diagonal pairs — is reached by NO slice
with s ≥ 1, and R² at the hard scale stands. The window's own honesty is correct.

## §4. STRATEGIC — does A3 ∘ A4 compose? (the ordered question)

### 4.1 The formal composition — YES, the objects meet

A3 outputs ONE system-wide shift w = hq₁′ with ℜC(h) ≥ (7/8)RV²/M, and its 2-adic depth
is CONTROLLED FROM BELOW: s := v₂(w) = ℓ + v₂(h) ≥ ℓ, where 2^ℓ = q₁′ ≍ V²/(X^ηM) — the
polarization scale of A1. A4 controls exactly the completed pair correlation at a shift
of prescribed depth s, and the surviving pairs are the exact-depth-s population, which
for s ≥ ℓ is the deep-ball population that A1 caps at H = M²/V² per ball. The interface
is real: **A3's forced shift lands inside A4's slice range** (2^s ≤ M < 2^{m−4} = q/64
whenever q > 64M, true at the A4 binding corner q = X^{12/13} > 64·X^{10/13}; at small
conductors q < 64M an adversarial v₂(h) can push s past m−4 into the near-diagonal zone
where F4's criterion is silent — composition caveat C-1). Moreover the forced depth
s ≥ ℓ sits ABOVE the slice bound's internal crossover 2^{s*} = B₀/A₀ = Q_I/M (binding:
X^{2/13} < X^{4/13} ⟺ Q_I < V²) — so the composed slice bound is always
occupancy-dominated: P_s ≪ X^ε R·M²/V², with the B₀-term subdominant. All exact-fraction
checks PASS.

### 4.2 What estimate results if the bridge is granted — and why it is VACUOUS

The two objects live in different currencies: A3's C(h) is COEFFICIENT-WEIGHTED and
PRE-COMPLETION; A4's kernel is COEFFICIENT-FREE and COMPLETED. The only rider-free
bridge is coefficient removal (Cauchy in n) followed by completion of the length-M
pair sums (legitimate for deep pairs, whose ratio conductor 2^{m−r} ≤ q·M/(64M)... is
< M precisely when 2^r > q/(4M); at the A4 binding q/M = X^{2/13} ≪ 2^ℓ = X^{4/13} ✓ —
all forced-depth pairs complete legitimately). In the flat-coefficient model (|b_n|² ≍
E/M — the model where the extremal certificates live; general b_n only worsen the
bridge), Cauchy gives

  (7/8·RV²/M)² ≤ X^ε M·[ R·M  +  4M(2^s/q)^{1/2}·P_s ]      (†)

(diagonal RM from the R rows × M points; each surviving pair contributes, post-
completion, ≍ (M/2^m)·2·2^{(m+s)/2} = 4M(2^s/q)^{1/2}). Inserting P_s ≪ X^ε R(A₀ +
B₀2^{−s}) and solving:

  R ≪ X^ε [ M⁴/V⁴ + (M⁴/V⁴)( A₀(2^s/q)^{1/2} + B₀(2^s q)^{−1/2} ) ].

**At the binding specialization** (M = X^{10/13}, V = X^{7/13}, q = Q_I = X^{12/13},
s = ℓ, 2^ℓ = X^{4/13}): M⁴/V⁴ = X^{12/13} = H²; A₀-term = X^{6/13}·X^{−4/13} = X^{2/13};
B₀-term = X^{8/13}·X^{−8/13} = X⁰. Landing:

  **R ≪ X^ε X^{14/13}** — vacuous by X^{5/13} against the actual row count R = X^{9/13},
  and by **X^{10/13}** against the F7 capacity Q_IM²/V⁴ = X^{4/13} that the composition
  would need to approach to matter. Adversarially deep h (up to 2^s < M) only worsens
  the A₀-term (to X^{5/13}·H² = X^{17/13}). All exponents exact-fraction verified.

### 4.3 The blocks, ranked — the ordered "what still blocks" answer

- **(B1) The coefficient-removal bridge — the DOMINANT block.** Even with the pair term
  deleted entirely, (†)'s diagonal E·RM ≍ X^ε RM² caps the route at R ≪ X^ε M⁴/V⁴ = H²
  — the SQUARE of the deep-ball capacity. Structural reason: A3's coherence lower bound
  is LINEAR in R, and the bridge squares it against a diagonal that is itself linear in
  R; the composition spends the coherence twice. This is why A3's conditional partner
  attacks |C(h)| DIRECTLY (sublinearly in R, Q_I^{1/2}R^{1/2}) — the pair route through
  any n-second-moment can never see the capacity. The block is the n-DIAGONAL
  (incoherence in n), not the pair geometry.
- **(B2) The shallow layer — the expected block, CONFIRMED as the terminal one.** Two
  appearances: (i) leaving the complete sum revives off-resonance pairs at
  Pólya–Vinogradov size (2^{m−r})^{1/2+ε} each — for the all-shallow adversary (A2's
  PROVED construction: R distinct classes mod 2^k ⟹ ALL R(R−1) pairs shallow) this is
  ≍ R²q^{1/2}/2^{r/2}, subdominant to (B1) at binding (X^{24/13} < X^{29/13}) but fatal
  to any refinement that discards (B1) by working per-pair; (ii) any ASSEMBLED
  (G_off-level) use of the slices fails outright — no slice s ≥ 1 sees the depth-0
  population (§3.5), which is exactly A2's limitation and §115's η = 0 structural floor
  (the large sieve overshoots by M on precisely this layer). Removing (B1) alone would
  therefore still not produce a dent: the composition would then face the wall that C2/C6
  (§115) already name. Consistency with the bank: COMPLETE — nothing in the composition
  touches phase (Lemma HJ fence), selection ((6.6)_η), or the ℓ²-transcendence wall.
- **(C-1, caveat)** at conductors q < 64M the pigeonholed h can have v₂(hq₁′) > m−4,
  exiting F4's certified range — the composition as analyzed requires q > 64M (true at
  the A4 binding corner; false near the conductor floor at binding M).

### 4.4 The one positive by-product: a forced-depth structure lemma (CONDITIONAL scope)

Reading (†) backwards: IF R ≫ X^ε M⁴/V⁴, THEN the system must populate depth s with

  P_s ≫ X^{−ε} (R²V⁴/M⁴ − CR)·(q/2^s)^{1/2},

i.e. selected systems exceeding H² rows are FORCED to carry exact-depth-s pair mass at
the polarization depth — a genuine structure statement (the shifted-mass cousin of A1's
occupancy). Its regime R > M⁴/V⁴ is nonempty within R ≤ M iff M⁴/V⁴ < M ⟺ **V > M^{3/4}**
— strictly above the binding V = X^{7/13} < M^{3/4} = X^{15/26} (exact check PASS). Grade:
PROVED-as-stated but VACUOUS on mission binding; bank as a supercritical-V structure
lemma (potential consumer: any future window operating at V ≥ M^{3/4+δ}, e.g. post-Halász
amplified selections). Not a dent axis.

## §5. Numeric certificate

`b1_shift_check.py` (scratchpad copy of record;
/private/tmp/claude-501/-Users-john-arc/b3ba2db7-c59e-4af1-861e-81f8e4888f7c/scratchpad/):
**63/63 PASS.** Contents: (Part 0) 33 exact-Fraction checks — φ(2^ℓ) bookkeeping incl.
the ℓ = 0 failure mode, 8/13 − 2/15 = 94/195, 64/q = 2^{−(m−4)} for m = 6..13, the
2·2^{(m+s)/2} = 2^{(j+s)/2} identity, B₀ ⟺ Q_I = X^{12/13}, U-admissibility 154/195 ≤
184/195, U-saturated variant 124/195, A2's 37/26 vs 40/26 (saving 3/26) re-derived, F7
capacity algebra at two tuples, floor ⟹ DD-branch-2 identity at two tuples (incl.
η = 53/65), all §4 composition exponents, the V > M^{3/4} regime check. (Part 1) A3 toy,
j = 9, M = 256, q₁′ = 8, R = 4 coherent rows: hypothesis, mod-8 orthogonality, the S_i
expansion identity (coherent AND random b), principal-char lower bound, 7V²/8 off-mass,
shift count, φ·2M/q₁′ = M integer-exact, the global bookkeeping φΣ_hℜC(h) = Σ_iOff_i,
and the pigeonhole conclusion max_h ℜC(h) ≥ (7/8)RV²/M. (Part 2) rank-one identity PSD
(eigmin ≥ −10⁻⁸‖B‖), the floor chain, Cauchy consistency. (Part 3) F4 resonance
structure: j = 9 exhaustive + j = 11 sampled + η = 1 probe — 29,296 off-resonance
evaluations, ZERO violations; 9,576 resonant evaluations, bound holds, **constant 2
attained exactly at both j** (sharp).

## §6. Fail-closed inventory

- **PROVED (this audit):** A3's full chain as digested, with riders R-A3-1 (V² ≥ 8C_ηX^ηM
  ⟸ mission floor) and R-A3-2 (strict shift range) made explicit; the exactness of the
  φ(q₁′)·(2M/q₁′) = M pigeonhole bookkeeping; the rank-one projection identity and floor
  G_off ≥ (R²V²/‖b‖² − G_diag)_+; the floor ⟹ DD-branch-2 self-limitation (tightness
  certificate for Theorem DD); A4's slice-survival case analysis (both cases + diagonal +
  range cap); the slice bound R_s ≤ 2P_s; the deepest-slice arithmetic 94/195 (at its
  corner) and the scope-uniformity of the 2/15 saving ratio; the composed inequality (†)
  and its vacuous landing X^{14/13} (flat-b model); the forced-depth lemma of §4.4 with
  its V > M^{3/4} scope.
- **PROVED-numerics (toy scale):** F4's stated structure itself — exact off-resonance
  vanishing (r ≠ s, both directions, s ≤ m−4), diagonal kill, resonant magnitude with
  SHARP constant 2 — independently reimplemented, 27k+ zero-violation pair evaluations.
- **CITED (not re-proved here):** F4's structure at general j (window text unavailable —
  digest-faithful per MV-9); A1's occupancy R(d,a) and A2's excess-depth energy (parallel
  A1+A2 audit workflow owns them); TKCOMP (3.2)/Lemma O/𝒟*′ displays (§107); Theorems
  DC/DD and the reprice rule (§111, FABLE_DD_AUDIT); wall labels W4/W7, Lemma HJ, §115
  gate table.
- **FLAGS/CAVEATS carried:** F-A4-1 (B₀ = X^{8/13} is the Q_I = X^{12/13} corner, not the
  scope envelope; U-saturated value 124/195); C-1 (composition needs q > 64M for the
  forced shift to stay in F4's certified range); cross-η pairs untested in the resonance
  probe; the composed analysis (†) is stated in the flat-coefficient model (general b_n
  worsen the bridge — direction verified, constant not).
- **REFUTED:** nothing (no digest display failed any check).
- **NOT claimed:** any dent on any axis (γ = 0, η = 0 unchanged); any improvement of
  𝒟*′/DD/DC; any G_off-level consequence of the slices (blocked, §4.3); any proof of
  A3's conditional partner Lemma 1; any statement about the full window texts beyond the
  digest; any dial motion.

**DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED. Vault only.**
