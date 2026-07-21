# FABLE_UNIFY — second-skeptic verification of the Head-A↔budget link + unification test
(2026-07-18, Fable, independent substrate. Task: (1) verify AGENT5_MULTISTAGE_LP.md's exit
claim and decide whether the θ<1/4 exit = Head A (Prop 2₂^{(2)}); (2) test whether Agent 5's
exit object and FABLE_JITER_ATTACK's level-2 k=4 2-adic VMVT are the same object. Sources
read in full: AGENT5_MULTISTAGE_LP.md; RUNG14.md; TWELFTH_P2_FULL.md (=T12) §§9–12, esp.
Prop 3₂ lines 176–179 and its proof (γ)(δ) line 178; IGUSA_CORE.md; POISSON_J2.md;
FABLE_JITER_ATTACK.md; MATH_NOTES §§60–61. Grades fail-closed: PROVED / CITED / HEURISTIC /
REFUTED. Nothing here is banked as a moment bound.)

## 1. Verification of Agent 5's central link

**1.1 Agent 5's internal logic: VERIFIED.** Theorem 1 + Lemma 2 + Lemma 3 + Theorem 4 +
Corollary 5 are correct relative to the dyadic (P3) display, and the (P3) citation is
accurate: T12 Prop 3₂ (line 176–177) is stated at Q = q₁³ but its proof (line 178, steps
(γ)(δ) = MW ln:1080–1146) carries q₁ and Q separately and produces (q₁Q)^{1/4} with no
power relation used. The LP arithmetic (α+λ ≤ 8 from (1.3); objective 4+α+ρ ≤ 12), the
layer-cake weighted version, the chain-collapse U_eff ≤ φ(Q), and the coset-cancellation
Theorem 4 all check by hand. Attempt 1's diagnosis (invariant = log_V(q₁Q)) is right.
`lean/AGENT5_MultistageLP.lean` exists (algebraic certificate only; not re-run here).
**[VERIFIED by line-inspection; PROVED-grade relative to (P3)]**

**1.2 Provenance of the exponent 1/4 — the exact map.** In T12 Prop 3₂'s proof the
|Ψ|-proportional pair term arises as: per pair (ψ₂,ψ₂′), the completed m-sum of
K_{χψ₂}K̄_{χψ₂′} is bounded by Prop 2₂(1) — a COMPLETE rank-1 sum at the pair conductor
Q_pair = (Q₁/2^η)/(Q₁/2^η, PM), Weil-tight ≪ Q_pair^{1/2} (RUNG14 §2: "square-root is
optimal there, not improvable") — then summed over pairs by depth and fed through
Cauchy–Schwarz, yielding (q₁Q)^{1/4}|Ψ|. The map is:

    per-pair saving exponent s (m-sum ≪ Q_pair^s)  ⟼  (P3) pair term (q₁Q)^{s/2}|Ψ|,
    i.e.  **θ = s/2.  θ = 1/4 is the exact CS-image of rank-1 Weil s = 1/2.**  [PROVED, §2/§4.2 of RUNG14 + T12 line 178]

So θ < 1/4 ⟺ s < 1/2 on the rank-1 pair object: either per-pair sub-Weil (REFUTED —
complete-sum square root is optimal) or cancellation ACROSS the pair family beyond CS
(outside (H4); a 4-character sums-of-products/energy statement — see §2).

**1.3 Head A is not that object.** Head A = Prop 2₂^{(2)} (RUNG14 §6.2, IGUSA §0): the
rank-3 trace pair sum produced by Poisson on the RAISED core S₄ = Σ_{ψ₁}|L|⁴ — the input
to a Prop 3₂^{(2)} for the j = 2 ladder, NOT an input to (P3). (P3)'s θ = 1/4 is already
rigorous from rank-1 Prop 2₂ alone; no rank-3 statement enters its proof. Head A's target
(POISSON_J2-corrected form: 2-dim dual box (k₁,k₂), save Q^{(2j−1)/2}·Q^{−(j−1)}, i.e.
square root PER VARIABLE with degenerate-locus control) is the rank-3 ANALOGUE of s = 1/2
— the θ=1/4-equivalent of its own display, not a sub-Weil statement at any rank.
**Resolving Head A lands exactly at θ = 1/4 (rank-3 ladder), never below 1/4 on (P3).** [PROVED-inspection]

**1.4 Quantitative consequence of a strong Head A.** Grant Prop 2₂^{(2)} in full (2-dim
box, degenerate-locus controlled) PLUS the unwritten Prop 3₂^{(2)} assembly. The raised-core
ledger (RUNG14 §6.1, PROVED arithmetic) gives 2k = 4j+2d+2, and the core-independent
resolution cap (RUNG14 §4.1) + digit budget (W-2) still force d ≤ 3: best point
(j,d) = (2,3) ⟹ **2k = 16.** Dial arithmetic (RUNG14 §8.2, PROVED): 2k = 16 ⟹ e₈ = 2,
cap = 5/2 = 2.5 > 30/13 ≈ 2.3077 — **INERT**; the dial moves only at 2k ≥ 26 (in Agent-5
coordinates θ ≤ 1/11 — the exit needs not "θ < 1/4" but θ below 1/11 to pay). So a strong
Head A breaks Agent 5's NUMBER 12 (to 16, by exiting (H1)–(H5) through H3's display RANK,
raising the objective 4 → 4j while keeping the budget α+λ ≤ 8) — but it does not realize
the θ<1/4 exit and does not move the dial. And fail-closed: even the 16 is conditional —
POISSON_J2 shows the true j=2 kernel is underived (chain-model proof is for the wrong,
1-dim object); Head A today yields nothing rigorously beyond the already-banked 12.

**1.5 Verdict on (1).** MATH_NOTES §61's conjecture "exit (ii) IS Head A; if quantitatively
exact, W2 collapses to just Head A" is **REFUTED**: the identification is quantitatively
INEXACT. θ<1/4 is a sub-Weil demand on the rank-1 (S₂-core) pair family; Head A is the
rank-3 Weil-target of a different core, delivering exactly its own θ=1/4-analogue and at
best a dial-inert 2k = 16. Agent 5's §5.9 dichotomy is complete WITHIN (H1)–(H5) as scoped,
and the raised-core route is the (already-RUNG14-mapped) third exit outside it — capped at
16 by the same budget, eight ledger-degrees short of the first paying rung (2k = 26).
**§60's "Head A can't move the dial" STANDS** — now with the sharper reason: Head A and the
budget wall are perpendicular coordinates (core rank vs pair exponent), not the same dial.

## 2. Unification test: Agent 5's θ<1/4 exit vs (J-iter) level-2

**2.1 What the θ<1/4 exit IS, arithmetically.** By 1.2, θ<1/4 = cancellation across the
rank-1 pair family beyond CS. The corpus already names this object twice: (a) the pair
phase is σ(u) = [a₀g_± − a₀′g_±]/PM, a difference of 2-adic square-root series whose
valuation ledger is LEMMA_62S L-1–L-4 (v₂(σ′)=0, **v₂(σ″)=−1** — the (11₂) ramified −1
shift); beating CS = extracting cancellation in the (ψ,ψ′)-family of these σ-sums = by
energy duality, bounding the SIGNED 4-FOLD MULTIPLICATIVE ENERGY of the square-root-curve
values. (b) RUNG14 §5.2 (PROVED arithmetic) states this identity internally: the
2c-correlation stationarity condition is (E-c): ∏_{i≤2c}(1+(q/q̃)s_±(mᵢ/a))^{εᵢ} ≡ 1
(mod 2^{n−ñ+κ}) — "a c-fold multiplicative-energy condition on the chart points…
rung 14 and the J₃-chain are one problem." At the CS-pair level 2c = 4: four square-root
curve points, signs ε, one multiplicative congruence at renormalized depth.

**2.2 What (J-iter) level-2 IS.** FABLE_JITER §2.2: four renormalized level-2 points
P″ = (m′₁−m′₂)/2^{ν′} (each m′ ↔ x², the ramified squaring cover; each P″ two variables),
coupled by one 8-variable multiplicative congruence: a k=4-restricted 2-adic multiplicative
VMVT on the SAME LEMMA_62S σ-curve (FABLE_JITER cites L-3's v₂(σ″) = −1 as its ramified
Hessian — literally the same lemma-file ledger as (a) above).

**2.3 The dictionary.**
| moment-ladder route | SD-avg route (J-iter) |
|---|---|
| per-pair rank-1 sum, 2 characters (k=2): Prop 2₂(1), Weil-PROVED | level-1 difference = modular hyperbola (k=2): LEMMA_J2, PROVED |
| pair depth v₂(a₀−a₀′); renormalize Q = q̃/(q̃,PM) | ν′ = v₂(m′₁−m′₂); renormalize /2^{ν′} |
| (11₂) shift −1; v₂(σ″) = −1 (LEMMA_62S) | ramified Hessian v₂(σ″) = −1 (same L-3) |
| open: 4-point signed energy (E-2)/𝔈₂ of √-curve values, 4 m's + signs (8 after unfolding each pair) | open: D^{(2)}(t), 4 P″'s, 8 variables (aᵢ,dᵢ), k=4-restricted |
| full resolution ⟹ θ < 1/4-grade budget break | full resolution ⟹ 2^{−t} decay, dial moves |

**2.4 Verdict on (2): SAME object.** Both bottlenecks are the single count

    (K4): #{u⃗ ∈ (odd)⁴, ε⃗ ∈ {±1}⁴ balanced : ∏ᵢ σ-curve(uᵢ)^{εᵢ} ≡ 1 (mod 2^t)}
          ≤ 2^{o(t)} N²(N + N²·2^{−t})   — full 2^{−t} to the √-floor,

the k=4-restricted 2-adic multiplicative VMVT on the ramified (v₂(σ″) = −1) square-root
curve, at the second renormalization depth — reached from the moment side as the
beyond-CS pair-family energy (E-2) and from the SD side as D^{(2)}(t). Same curve (same
lemma file), same restriction grade k=4, same k=2-level solved by the same linearization,
same −1 ramification as the sole obstruction. Honest caveats, fail-closed: (i) the
identification of the θ<1/4 display with (K4) passes through RUNG14 §5.2's (E-c) identity
(PROVED at stationarity level) plus standard energy duality — the display-level
equivalence is not a written theorem in the corpus [HEURISTIC-strong, corpus-grounded];
(ii) global weights differ (τ-weights/structured signs vs |Ψ|-family/A(m;2^η)/v-linear
term) — same local object, different wrappers; (iii) the dial arithmetic is ASYMMETRIC:
full (K4) moves the dial via SD-avg directly, but via the moment ladder only if the
induced θ reaches ≤ 1/11 (2k ≥ 26) — partial strength pays on the SD side first. So (K4)
is the true last piece in the precise sense: it is the unique object whose full resolution
is necessary on BOTH routes and sufficient on at least one (SD-avg).

## 3. Ledger (fail-closed)
- 1.1 Agent 5 internal proofs relative to (P3): **VERIFIED** (line inspection; Lean not re-run).
- 1.2 θ = s/2 map; 1/4 = CS-image of rank-1 Weil: **PROVED** (T12 line 178 + RUNG14 §2/§4.2).
- 1.3–1.4 Head A ⟹ θ = 1/4-analogue only; strong Head A ⟹ 2k = 16, cap 5/2, dial-inert;
  today OPEN even for 16 (POISSON_J2): **PROVED-inspection / PROVED arithmetic**.
- 1.5 §61's exact-identification conjecture: **REFUTED**. §60: **STANDS**.
- 2.3 dictionary rows: **PROVED-inspection** (shared LEMMA_62S ledger is literal, not analogy).
- 2.4 (K4) single-object identification: **HEURISTIC-strong** (via PROVED (E-c) identity +
  standard duality; display-level equivalence unwritten); asymmetry caveat binding.
- Dial: UNMOVED throughout. b* = 30/13, c* = 2/15. No moment bound claimed.

HEAD-A LINK: REFUTED §60 stands; UNIFICATION: SAME object
