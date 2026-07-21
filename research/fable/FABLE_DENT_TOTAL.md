# FABLE_DENT_TOTAL — TOTAL THE BANK: the best unconditional G_off exponent derivable from banked results alone, and the proof that γ = 0
(2026-07-21, session b3ba2db7, "dent-total" audit. Fail-closed. Sources re-read from disk
this session: MATH_NOTES §§86–99 (esp. §86(1)(2)(5)(6), §87 R1/R2, §89–§90, §93 PF-2a,
§94 W0-VAN, §96, §97 CB-15..21, §99 W4); FABLE_CRUX_SYNTHESIS.md IN FULL (incl. §9);
FABLE_POLFRAME_SPEC2.md IN FULL; FABLE_WEIGHTED_ENERGY.md IN FULL; FABLE_MASTER_CHAIN.md
IN FULL; FABLE_TKCOMP_ATTEMPT.md §§4–7. Numerics of record: scratchpad
`dent_total_check.py` (exact-Fraction exponent LP over the consumed grid, 227 configs;
certificate feasibility; W4-slack identity; Hadamard-vs-coherent quadratic forms;
single-relaxation arithmetic) — ALL PASS, zero mismatches. Grades fail-closed. DIAL:
b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED. NO PUBLISHING — vault only.)

## §0. VERDICT UP FRONT

**γ = 0. No dent has been sitting unnoticed in the vault.** The best unconditional bound
on G_off = Σ_{i≠j} z_i z̄_j B_ij (value-selected, |D_i| ≥ V ≥ M^{1/2+δ}, unsaturated
consumed scope) derivable from the currently-banked results — including everything banked
SINCE anyone last totaled (W4 Lorentz master, Lemma BU, PF-2a, the exact identities E1–E4,
W0-VAN, IF-α/TP-1, the branch-parity zeros, the ξ_loc law, B10–B14) — is EXACTLY the
bound the bank already held on 2026-07-19:

    (TF-LS⁰, TKCOMP §6.1)   G_off ≪ X^ε · min{ R²·Q_I^{1/2},  R^{3/2}·(M·Q_I)^{1/2} }
                            (+ the M-term variants for M > q),

sharp IN-MODEL on both branches, with crossover at R ≍ M. In the task's normalization
(target Q_I^{1/2}R^{3/2}): for every R ≤ M the in-model value is EXACTLY Q_I^{1/2}R² —
γ = 0 on the whole sub-crossover range, not at one point; for R > M the value is
M^{1/2}·Q_I^{1/2}R^{3/2} (the ℓ²-branch, already banked, whose count-feed is trivial-grade
per TKCOMP (6.2)). The exponent LP was solved exactly (adversary max = analyst min on all
227 grid configurations, Part A of the script): **the post-TKCOMP bank entries contribute
zero to this exponent — every one of them is either slack on the extremal configuration
or vacuous for aggregates.**

The obstruction (§3, §5): the depth-stacked coherent-column certificate — the §86(2)/D11
profile ported into value-selected scope at polarization scale q₁ ≍ V²/M — satisfies every
banked constraint (entry cap (4.1) AT the cap, Lemma O row-ℓ² AT equality-in-shape, CAP
depth capacity with room, Parseval masses exactly, W4/B9 with slack (c/R)^{1/2} ≥ 1,
fibre-2 / cusp facts / forced zeros / W0-VAN vacuously) and attains TF-LS⁰. This upgrades
TKCOMP (7.1)'s concentration fact to a full totalization: it survives the ENTIRE current
bank, item by item.

**The single banked-constraint relaxation that gives γ > 0** (§5.3): a power fragment of
the pair-ℓ² mass bound — (6.6)_η: Σ_{i≠j}|G_ij|² ≪ X^ε M^{1−η} Q_I R for any η > 0 —
which consumes in ONE slack-free Cauchy with NO riders, giving γ = η/2 at the crossover.
Every other axis fails to be a single relaxation: the exact constraints (Lemma O, (4.1),
CAP, F(iii) magnitudes, Parseval) cannot be strengthened (banked equalities/witnesses);
the slack constraints (W4, cusp, zeros, fibres) don't touch the certificate even at their
sharp forms; CE_β on profiles excludes the certificate but consumes only through the open
R1/R2 riders; LPP_β needs KM. By the §6-of-CRUX_SYNTHESIS exact identification
(W6's loss IS column-energy loss), the (6.6)_η axis IS the (CE)-fragment axis: **the audit
independently re-derives, from the totalization side, that the program's canonical crux
is not merely sufficient but the unique minimal dent axis. The vault is exactly totaled;
nothing was left on the table.**

Secondary findings (§6): (i) the HADAMARD config is NOT a value-adversary — its quadratic
form sits AT the R^{3/2} target (max|z*Hz| ≤ R^{3/2}, certified); its role is
route-killing (F-cert). The value-adversary is uniquely the COHERENT/rank-one family.
(ii) A named FIRST-DENT LOCUS: if L1 (the restated twisted-kernel bounds P′_tw-exc +
P′_tw-cusp, MASTER_CHAIN §3.2 — currently OPEN) lands, the cusp-law sup route
c^{2/3}Q_I^{1/3}R^{5/3} dips below TF-LS⁰ on a small-q region (79/227 grid points,
q ≲ X^{1/2}, max conditional saving X^{13/60} at (σ = 7/10, q = X^{1/5}, R = X^{3/10}))
— but it NEVER touches the binding corner (where c ≥ M^{3/4}), so even L1 alone moves no
dial exponent. (iii) The W4-slack law: on the extremal configuration the weighted
depth-energy has slack exactly (c/R)^{1/2} — a clean quantitative statement of WHY
strengthening the energy machinery cannot cut the adversary.

---

## §1. Currency, benchmark, scope

Standing objects (banked; SPEC2 §1, CRUX_SYNTHESIS §1.1): q = 2^n, interval I, capacity
Q_I = q(1+U) =: qU′, U = min(U₀,T), U₀ = max(1, V²/q); W_I 1-separated with |D_i| ≥ V,
V = M^σ, σ ≥ 7/10-genre scope (σ ∈ (1/2, 25/32)); detector ‖b‖² ≪ X^ε M; polarization
scale q₁ ≍ V²/M; quotient modulus c = q/q₁ = qM/V²; |Ω| ≍ Q_I M²/V⁴. Scope:
UNSATURATED (q ≥ 2^C q₁) consumed configurations only — the saturated interior is
POL-SAT (§93(4)), separately open, not totaled here. G_off = Σ_{i≠j} z_i z̄_j G_ij with
unit phases z (the rank-one-phase quadratic form the skeleton consumes, TKCOMP (7.1)).

Benchmark: target G_off ≪ X^ε Q_I^{1/2}R^{3/2} (⟹ (3.2) ⟹ b = 2, banked chain §86(5)).
"R² trivial" = Q_I^{1/2}R² (entries at the banked cap). "R^{2−γ}" means
G_off ≪ X^ε Q_I^{1/2}R^{2−γ} uniformly over consumed configurations. Banked unconditional
row-count envelope: R ≤ X^ε(M²/V² + MQ_I/V²) (diagonal MVT + full-family Parseval genre,
B10/B12); the crossover configuration R ≍ M is inside this envelope at the corner
(M ≤ MQ_I/V² ⟺ V² ≤ Q_I ✓).

## §2. The banked inventory (what the adversary must satisfy / what the analyst may use)

| # | banked fact | source | role in the LP |
|---|---|---|---|
| C1 | entry cap |G_ij| ≪ X^ε Q_I^{1/2} | TKCOMP (4.1); realization witness §80(3b) | adversary ceiling, ATTAINED |
| C2 | Lemma O row-ℓ²: Σ_j|G_ij|² ≪ X^ε(qMU′ + M²1_{M>q}), equality-in-shape | TKCOMP (4.2) | the binding envelope |
| C3 | CAP depth capacity #{j: v₂(A_i−A_j) ≥ r} ≪ Q_I 2^{−r} | W2/(CAP), FABLE_WEIGHTED_ENERGY §1 | partner counts; sharp (one-class families) |
| C4 | Parseval masses ‖a_i‖²₂ ≪ X^ε, Σμ_i ≪ X^ε R | SPEC2 §1.3 (PF-C), (vi) TENS §97 | mass budget; exact |
| C5 | W4 Lorentz master / B9-F6 depth energy (all θ, all weights) | §99, FABLE_WEIGHTED_ENERGY W3 | theorem — verified SLACK on the certificate |
| C6 | F(i)–(iii) exact kernel magnitudes (c2^δ)^{1/2}; F(ii) near-diagonal O(1)-partner fence | TKCOMP §1 | kernel realization; exact Gauss |
| C7 | pair bounds B3/B4/B5: tied-leg (§72), plain-phase R1 (§76/§87, h=0), twist salvage + 2/3-law + ℓ²-flat cusp (§78, H-model), branch-parity exact zeros on forced hits (R1 §87), ξ_loc law (R2 §87) | model-level | pair-local; certificate sits OFF their loci |
| C8 | PF-2a fibre-2 + (NDG); Lemma BU (N_i ≍ |Ω|); W0-VAN; IF-α (U ≤ M); TP-1; E1–E4 | §93, §97, §94 | geometry/interface; vacuous for the aggregate |

NOT available (open, hence NOT usable by the analyst and NOT restricting the adversary):
PF-1/CE/SUP/L⁴-uniform (all profile-flatness), R2/KN kernel ℓ²-clause, L1 (P′_tw-exc/cusp
at the actual F-kernel), LPP/KM, the fibre-composition ledger. The selection |D_i| ≥ V
enters the bank ONLY through q₁-scale-setting and the C-envelope count — there is no
banked constraint linking selection to profile concentration (that IS the crux;
Montgomery guard TKCOMP (7.2)).

## §3. The optimization, solved

**Model.** Adversary chooses: depth profile of {A_i} (subject to C3, C6-fence), mass
distribution {μ_i} on cells (subject to C4; support inside BU-bands — BU constrains band
SIZE, not concentration), kernel values within banked caps (C1, C6, C7), and phases
(unconstrained by any banked aggregate fact — the only phase-sensitive banked items,
E1–E4/R1-zeros, are pair-local and sit on loci the certificate avoids). Analyst uses any
composition of C1–C8. Both sides exact-exponent (Fractions), M = X^{1/2}, grid over
σ ∈ {13/20, 7/10, 3/4} × q ∈ [X^{q₁-scale}, X] × R ∈ (0, R_max].

**Theorem DT-1 (in-model value; PROVED + certified on 227 configs, zero mismatches).**
    val(σ, q, R) = min{ R²·Q_I^{1/2},  R^{3/2}·(MQ_I)^{1/2} }·X^{O(ε)}  (M ≤ q branch)
— i.e. exactly TF-LS⁰. Upper (analyst): CAP-trivial = R² × C1; LS = C2 + Cauchy. Lower
(adversary): the CERTIFICATE 𝒟*: S = min(R, M-tuned) rows in ONE depth class at
2^d ≍ q₁U′ (so kernel magnitude (c·2^d)^{1/2} = (c q₁U′)^{1/2} = Q_I^{1/2} — entries AT
the C1 cap), coherent phases, masses tuned μ = min(1, (qMU′/(Rc·2^d))^{1/2}).
Feasibility at the crossover (script A2, corner): entries at cap EXACTLY; CAP partners at
depth q₁U′ = Q_I/2^d = c = X^{4/5} ≥ R = X^{1/2} — room to spare; row-energy
S + 2s = X^{3/2} = Lemma-O ceiling EXACTLY (the equality case of C2 — consistent, since
Lemma O is banked as equality-in-shape and W6 is sharp on coherent columns). The exact
identities behind the saturation: c·q₁U′ = qU′ = Q_I and R·Q_I = qMU′ at R ≍ M.

**Theorem DT-2 (γ = 0).** For every consumed configuration with R ≤ M:
val = Q_I^{1/2}R² exactly, so γ_pt = 0 on the entire sub-crossover range (script:
infimum of γ over the grid = 0, attained broadly). For R > M, γ_pt = ½·log_R(R/M) > 0
pointwise — but this is TF-LS⁰'s banked ℓ²-branch, and its feed into the count is
trivial-grade (TKCOMP (6.2): at the corner qU′M³V^{−4} = X^{1.1} vs trivial X). Hence:
**no combination of currently-banked results yields G_off ≪ Q_I^{1/2}R^{2−γ} for any
uniform γ > 0. The unconditional dial-relevant exponent stands where TKCOMP left it.**

Honesty clause (grading of DT-1/DT-2): this is an obstruction on DERIVABILITY — the
certificate is a constraint-model object; it is NOT claimed realizable by an actual
detector/selection (in-scope realizability is not banked either way; D11 realizes the
profile out-of-scope at q = M). It therefore does not refute TF-LS/(6.6); it proves that
no proof assembled from current bank entries through the current aggregate interfaces
(all phase-blind or modulus-level) can beat TF-LS⁰. Any future route exploiting aggregate
phase structure is Side-B/LPP-genre — open, fenced by Lemma HJ (§99/CRUX §9.4).

## §4. The task's candidate combinations, adjudicated one by one

1. **W4 with the actual coefficient masses as weights (not indicators): NO γ.** Two
   independent reasons. (a) Flat masses are extremal: given the budget Σμ ≪ X^ε R, the
   Lorentz functionals Λ_{p(θ)}(√μ) are maximized at flat μ (certified numerically —
   mass-optimization over the B9-saturating cluster does not beat flat, ratio 2.112 both);
   the weighted form helps only if masses were FORCED nonflat, and nothing banked forces
   that. (b) More decisively: on the certificate the depth-energy is not binding AT ALL —
   W4@θ=1/2 gives Q_I^{1/2}R^{3/2} while the certificate's depth sum is R²(q₁U′)^{1/2},
   slack factor (c/R)^{1/2} ≥ 1 throughout scope (exact identity, script Part B). The
   binding constraint is Lemma O; W4 never enters the binding face of the LP.
2. **Deep/shallow pair split: NO γ.** The split is exactly the depth-profile LP; its
   interior maximum sits at the one-class stack (the B9-saturating configuration — the
   banked SHARPNESS witness of W3/W4, FABLE_WEIGHTED_ENERGY §4). Deep pairs' fewer
   partners (C3) and shallow pairs' stronger bounds are both encoded; the adversary
   simply sits at the crossover depth q₁U′ where neither bites. The F(ii) near-diagonal
   fence is far away (q₁U′ ≪ 2^{n−2}).
3. **Partial spending of V via the short-moment diagonal (B12 + q₁-scale): NO γ.** The
   selection yields only the banked count envelope R ≤ X^ε(M²/V² + MQ_I/V²) — it trims
   the R-range but leaves the crossover R ≍ M inside it at the binding corner. The
   diagonal spend q₁M ≍ V² makes a large G_off CONSISTENT with |D_i| ≥ V (it is the
   direction that FEEDS the lower bound V²R ≤ diag + G_off), not forbidden. No banked
   upper-bound leverage exists on this axis (that absence is the crux, by construction).
4. **Forced-cusp exact zeros deleting mass: NO γ.** R1's zeros are pair-local and live on
   the FORCED cusp locus; the certificate is entirely off-cusp (ordinary deep cells), so
   the deletion is vacuous. (Even a cusp-seeking adversary gains nothing beyond the C2
   envelope — the row-energy cap dominates all cell types; script Part A.)
5. **Fibre-2/PF-2a, BU, E1–E4, W0-VAN, IF-α/TP-1, ξ_loc law: NO γ.** All are geometry /
   interface / pair-local facts; the certificate satisfies them (the D11-precedent from
   SPEC2 §2.4: the coherent profile violates ONLY PF-1-genre statements, and PF-1 is
   open, i.e. not a constraint). W0-VAN concerns the h = 0 block; the certificate lives
   at h ≠ 0. IF-α/TP-1 are capacity bookkeeping already inside C2/C3.

## §5. The obstruction, cleanly, and the unique relaxation axis

**5.1 Why nothing can be squeezed.** For γ > 0 some valid inequality must EXCLUDE 𝒟*.
Go down the inventory: C2 (Lemma O) — banked as equality-in-shape, saturated by 𝒟*;
strengthening it is impossible (it is full-family Parseval, and W6/§6-CRUX verified its
sharpness on coherent columns). C1 — attained, with a banked realization witness at the
corner (§80(3b)). C3 — sharp (one-class families realize it; they ARE 𝒟*'s depth
structure). C4 — exact Parseval. C6 — exact Gauss evaluations. C5 (W4) — slack
(c/R)^{1/2} on 𝒟*; even its zero-slack Lorentz form (banked §99: "no room between W4 and
its input") lies strictly above the certificate's depth sum. C7/C8 — vacuous on 𝒟*.
Conclusion: **the feasible region's binding face is spanned by C1 ∧ C2 alone, both exact;
the only way to cut 𝒟* is a NEW constraint on the currently-empty axis "selection ⇒
aggregate pair mass".** This is the totalization-side proof of the program's standing
claim (§86(2): V must enter through selection; TKCOMP (7.2): coefficient-free is
Montgomery-hard; CRUX §4.3: all selection input lives at or above (CE)).

**5.2 What TF-LS⁰ + the certificate pin exactly.** The R^{1/2} wall acquires a FOURTH
incarnation, the LP-face form: at the crossover R ≍ M the entry-cap branch and the
row-energy branch of TF-LS⁰ intersect at Q_I^{1/2}R², exactly R^{1/2} above target, and
the certificate sits in the intersection. (The other three: L⁴ row-Cauchy §97/CB-17;
large-sieve M^{1/2} W6/D10; rP-vs-flatness Hadamard §99. One number, four currencies.)

**5.3 The single relaxation that gives γ > 0.** Define, for η ∈ (0, 1]:
    (6.6)_η    Σ_{i≠j} |G_ij|² ≪ X^ε · M^{1−η} · Q_I · R    on value-selected W_I.
Then ONE Cauchy (no riders, no fibre/kernel/scope inputs):
    G_off ≤ R^{1/2}·(R·Σ|G|²)^{1/2}·R^{... } ⟹ G_off ≪ X^ε M^{(1−η)/2} Q_I^{1/2} R^{3/2},
i.e. γ = η/2 at the crossover (exact arithmetic, script Part D). η = 1 is the full crux
((6.6), Jensen-floor-equivalent to (CE) by CRUX §6.2, slack-free). Minimality of this
axis: (6.6)_η excludes 𝒟* (its pair-ℓ² is R·M^{...}-saturating) AND consumes rider-free;
by contrast CE_β/PF-1_β/L⁴_β exclude 𝒟* but consume only through R1 (fibre composition,
open) + R2/KN (open); LPP_β consumes through KM (open) — none is a SINGLE relaxation.
Grade of the necessity claim: PROVED within the model of §3 (relative to the banked
inventory as listed); the sufficiency claim ((6.6)_η ⟹ γ = η/2) is PROVED outright.

## §6. Secondary findings

1. **Hadamard adjudicated (task's second candidate): NOT a value-adversary.** For
   Sylvester H, max over unimodular z of |z*Hz| ≤ ‖H‖_op·R = R^{3/2} — the quadratic
   form sits AT target (certified R = 32..128; observed max well below R^{3/2}; the
   all-ones/coherent J gives R² exactly). Hadamard phases are the analyst's FRIEND for
   the value and the adversary's weapon only against factorization-certificates (F-cert,
   Lemma HJ). The two named adversaries thus split cleanly: D11-coherent kills the VALUE;
   Hadamard kills the ROUTES. Consistent with the phase divide (§99): the value-extremal
   configuration is rank-one/coherent = maximal anti-factorization on the phase-blind
   side.
2. **First-dent locus under L1 (flagged for the L1 strike, NOT a dent today).** Granting
   L1 (P′_tw-exc + P′_tw-cusp as the MASTER_CHAIN §3.2 shapes, at the actual F-kernel,
   quotient currency), the uniform sup-majorant becomes the cusp 2/3-law and the route
   G_off ≪ X^ε c^{2/3}·Q_I^{1/3}·R^{5/3} (B9@θ = 1/3 — the first consumer the program
   has produced for the θ = 1/3 depth energy) undercuts TF-LS⁰ exactly on the small-q
   region: 79/227 grid points, all with q ≲ X^{1/2} (case-2 genre), max saving X^{13/60}
   at (σ = 7/10, q = X^{1/5}, R = X^{3/10}). It never reaches the binding corner
   (c ≥ M^{3/4} there), so L1 alone still moves no dial exponent — but it would be the
   first UNCONDITIONAL sub-TF-LS⁰ point of the program, and the region should be
   re-totaled when L1 lands.
3. **The W4-slack identity.** On any one-class certificate at depth 2^d with S rows:
   (W4 bound)/(actual depth sum) = (Q_I/(S·2^d))^{1/2}; at the 𝒟*-tuning 2^d = q₁U′ this
   is (c/R)^{1/2} — the slack is exactly the quotient-modulus-to-rowcount ratio. A
   future selection-consuming strike that could FORCE 2^d up to Q_I/R-scale (i.e. force
   deep stacking to pay full capacity) would close the W4 face onto the target; that is
   another face-level restatement of what (CE) must do.

## §7. Numerics of record

`/private/tmp/claude-501/-Users-john-arc/b3ba2db7-c59e-4af1-861e-81f8e4888f7c/scratchpad/dent_total_check.py`
(seed 20260721; copy into the vault if the scratchpad is ephemeral). Part A: exact
exponent LP, 227 consumed configs, adversary = TF-LS⁰ on ALL (zero mismatches); corner
spotlight (q₁ = X^{1/5}, c = X^{4/5}, Q_I = X, |Ω| = X^{3/5}): at R = M = X^{1/2} the
bank total is X^{3/2} vs target X^{5/4}, excess X^{1/4} = M^{1/2}, γ_pt = 0; certificate
feasibility (entries at cap, CAP room X^{4/5} ≥ X^{1/2}, Lemma-O saturation exact).
Part B: W4-slack (c/R)^{1/2} verified exactly at three configs + numeric extremality of
flat masses (2.112 = 2.112). Part C: Hadamard quadratic forms ≤ R^{3/2} vs J = R²
(ratios 0.125/0.054/0.032 at R = 32/64/128). Part D: (6.6)_{η=1/10} ⟹ γ = 1/20 = η/2
exact. ALL PASS.

## §8. Fail-closed inventory

- PROVED this file: Theorem DT-1 (in-model value = TF-LS⁰, both directions, exact
  exponents; the certificate's three saturation identities c·q₁U′ = Q_I, R·Q_I = qMU′ at
  R ≍ M, S + 2s = rowE); Theorem DT-2 (γ = 0 uniformly; γ_pt = 0 on all R ≤ M);
  the W4-slack identity (c/R)^{1/2}; the (6.6)_η ⟹ γ = η/2 consumption (one Cauchy,
  rider-free); the Hadamard quadratic-form ceiling R^{3/2} (op-norm, one line) and its
  adjudication; the candidate-combination table §4 (each reduced to a face of the LP).
- PROVED-within-model (relative to the §2 inventory): minimality of the pair-ℓ² axis
  (§5.1/§5.3) — every other single relaxation is exact-unimprovable or slack-irrelevant.
- CONDITIONAL: the §6.2 first-dent region (on L1 — flagged, not claimed); the DS_off
  variant additionally needs cusp-mass control (PF-3a ⟸ PF-1, open) and was excluded.
- NOT claimed: any realizability of 𝒟* by an actual detector (obstruction ≠ refutation
  of TF-LS/(6.6)); any statement in the POL-SAT interior or at general U; any movement
  on (CE), L1, R2/KN, LPP, or any rider; any dial motion. The totalization covers the
  currently-banked AGGREGATE interfaces (phase-blind + modulus-level + pair-local exact);
  a Side-B (phase-structural) breakthrough is outside the model by construction and
  remains fenced by Lemma HJ's auto-refutation rule.
- Script: `dent_total_check.py`, ALL PASS, zero failures/mismatches.

**DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED (this file proves the dial COULD NOT
have moved from the current bank alone: γ = 0 is the totalization). NO PUBLISHING — vault
only. PENDING-AUDIT (canon discipline): the ledger should record (a) TF-LS⁰ re-confirmed
as the bank total for G_off against the full post-TKCOMP bank, γ = 0, with 𝒟* as the
certificate; (b) the pair-ℓ² axis (6.6)_η as the unique rider-free partial-dent target
(γ = η/2); (c) the L1-conditional first-dent locus (small-q, θ = 1/3 depth-energy
consumer) for re-totaling when L1 lands; (d) the fourth incarnation of the R^{1/2} wall
(the LP-face form).**
