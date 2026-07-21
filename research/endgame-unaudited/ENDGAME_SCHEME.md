# ENDGAME_SCHEME — the fixed point of the mechanism family, and the one program that converges
(2026-07-15, Strike 3 endgame session. Inputs: ERDOS9_NEW_CANON.md, GM_COLLISION.md,
COUPLED_WALL.md, TWELFTH_P2.md + AUDIT_TWELFTH_FULL, LEMMA_S_ASSAULT.md + AUDIT_LEMMA_S,
RECON_FAMILY_DH.md. Grades fail-closed: PROVED / CITED / HEURISTIC / REFUTED.
This file is the only write. Question: does the toolkit {2k-th moments, depth-aspect,
subdivision, duality} have a fixed-point envelope b_∞(σ), is b_∞ > 2 provable, and is
"all moments" (= family Lindelöf) the exact convergent scheme?)

## 0. Executive summary

1. **The toolkit has an exact LP fixed point (THEOREM E1):** every composition of
   {moments ≤ 2K, subdivision, detector swaps, duality, fixed depth-aspect savings}
   collapses onto a finite LP — via the new all-K envelope collapse (LEMMA E1a,
   extending COUPLED_WALL's two-moment lemma: multi-moment dyadic splits equal the
   min over single integer-order Hölder bounds, exactly).
2. **For every finite K, b_K > 2 somewhere on 𝒲 (THEOREM E2):** the Jutila mechanism
   floors at σ = 3/4 under UNLIMITED moments (the (i)∧(iii) pinch is moment-free,
   inf_r α₃(r) = 3/4); the GM/Chen side is moment-saturated at the peak (30/13 at
   σ = 7/10, cliff 7); only the flat Lindelöf cap 2 + 4θ touches the peak, and
   θ_K > 0 for every finite K.
3. **The dichotomy resolves AGAINST a new-input-class no-go: b_∞ = 2 needs only
   k → ∞ moments.** The missing "class" is the moment ladder's own limit: e_k = o(k)
   ⟺ family Lindelöf (LIND-2^∞) ⟹ (q-Ingham schema E3) b ≤ 2 + 4θ → 2 on ALL of
   σ ∈ (1/2, 1) — the window closes entirely, peak included.
4. **Quantified rungs:** at MW-shape (e_k = 2) the 26th moment ties the entire
   campaign to the digit (cap 30/13, c* = 2/15); the 28th strictly beats it;
   c* ≤ 2/(k+2) → 0. The chart machinery is k-uniform (16th/20th ports are
   mechanical IF an odd-p rung exists) but each rung's amplification geometry is
   open at every conductor aspect — Heath-Brown's 45-year barrier.
5. **PROGRAM Λ2 (§6) is the endgame in one sentence:** prove the hybrid 2-power
   family moments with sub-linear exponents; convergence condition e_k = o(k);
   sup/moment/energy/zero faces are one program (the J-chain = the moment ladder at
   AFE length); FF anchor says the endpoint is true (Katz/Weil, θ = 0). Ante work:
   discharge H12, audit E3, sub-Weyl below 1/13 at 2^j.

## 1. The toolkit formalized: what "any composition" means

Notation: q = 2^j, family {χ mod 2^j}, hybrid size P := qT. Moment ORDER is 2k
(k = task's k); Jutila's reflection power is r (corpus's "k" in TOP_EDGE/COUPLED_WALL).
b(σ): Σ_χ N(σ,T,χ) ≪ P^{b(σ)(1−σ)+ε}. Window 𝒲 = (1/2, 21/26); closure ⟺ b → 2 on 𝒲.

**The input inventory ℐ_K (everything the campaign's mechanism family can consume):**

- **(M_k) moments, order 2k, exponent e_k:** Σ*_{χ mod 2^m} ∫_{T₀-window} |L(1/2+it,χ)|^{2k}
  ≪ (2^mT₀)^{e_k+ε}. Banked: e_1 = e_2 = 1 (2nd/4th, In-1 [CITED]); e_6 = 2
  (THEOREM TWELFTH-P2, t = 0, AUDITED today; hybrid H12 still HEURISTIC). Trivial
  ladder from Weyl sup q^{1/6}: e_k ≤ 1 + (k−2)/3 (linear, slope 1/3 = 2θ_Weyl).
- **(SUB) subdivision:** coset × window partition at any ξ ∈ [0,1], any recursion depth,
  any asymmetry (COUPLED_WALL §2: ξ-additive, convex-dominated — already an LP variable).
- **(DUAL) duality:** Prop B1 exact stationary phase (AUDITED) — an exact unitary
  re-coordinatization k(δ) = 2√(q′2^v)·e(A/q′)·(dual χ̄_δ-sum); it creates no exponent
  by itself and enters only through per-block factor savings on dual sums.
- **(VK) depth-aspect savings:** (VK-2) |Σ_{h∼K}χ(h)e(βh)| ≪ K·exp(−c₀κ³/j²) + K^{1/2+o(1)}
  — a FIXED positive scalar saving per scale (η₀ = c₀/216 at κ = j/6); pinned by
  AUDIT_LEMMA_S. Yields sup-exponents θ ≥ 1/4 − c₀/8 at AFE length; strictly weaker
  than Weyl there.
- **(DET) detectors:** any zero-detection polynomial — pinned to the calibration
  (G, V, ν) with G = N^{1−2σ+ε}, ν_min = 2/3 (COUPLED_WALL §3.1, detector-blind).
- **(LV) large-values plays:** MVT, Halász–Montgomery, Chen Prop 3.1 branches [CITED],
  GM2 (PROVED, = GM with T → qT via (SUB)), Jutila mechanism at any r with any (M_k).

A **composition** is any finite tree of these moves (subdivide, dualize, swap detector,
raise to power r, apply a moment or an LV play per node, sum). b_K(σ) := the infimum
envelope over all compositions using moments of order ≤ 2K. b_∞ := lim_K b_K (monotone).

## 2. THEOREM E1 — the LP/convex-envelope characterization of b_K(σ)

**LEMMA E1a (all-moments envelope collapse; extends COUPLED_WALL §4.2(c) from two
moments to any finite set) [PROVED].** Let H ≥ 0 on a finite index set, R = #indices,
and suppose the moment bounds M_k := Σ|H|^k ≤ B_k are known for k ∈ S ⊂ {2,…,2K}.
Then the dyadic large-values split yields exactly
    Σ_{pairs}|H| ⪅ sup_{H₀} min(R²H₀, min_{k∈S} B_kH₀^{1−k}) = **min_{k∈S} R^{2(k−1)/k}B_k^{1/k}**
— the min over the INDIVIDUAL integer-k Hölder bounds. No convex combination, no
multi-moment split, no fractional interpolation produces a value below that min.
*Proof.* f(H₀) := R²H₀ is increasing; g := min_k g_k with g_k := B_kH₀^{1−k} is
decreasing; the sup of min(f,g) is f(h*) at the unique crossing h*. (≤): for each k,
f(h_k) = g_k(h_k) ≥ g(h_k), so the crossing with g is at h* ≤ h_k, giving f(h*) ≤
f(h_k) = R^{2(k−1)/k}B_k^{1/k}. (≥): let k₀ be the active branch at h*, i.e. g(h*) =
g_{k₀}(h*). Then f(h*) = g_{k₀}(h*), so h* is a crossing point of f with g_{k₀}; f
increasing and g_{k₀} decreasing make that crossing unique, so h* = h_{k₀} and
f(h*) = value_{k₀} ≥ min_k value_k. ∎
(Same collapse as §4.2(c); the two-moment case is verbatim theirs. Consequence: the
continuous-k phantom optima remain unreachable at every K — the moment ladder's
information content is exactly its integer rungs.)

**THEOREM E1 (LP characterization) [PROVED, relative to the inventory ℐ_K].**
b_K(σ) equals the value of the finite LP whose variables are (ν, ξ, r, k, play) and
whose constraints are the corpus's audited branch exponents, because every composition
collapses onto one LP point:
1. Recursion/asymmetry in (SUB) is ξ-additive and convex-dominated (COUPLED_WALL §2,
   PROVED) — depth and adaptivity buy exactly nothing beyond the ξ-interval.
2. Any finite set of moment inputs collapses to the best single integer order
   (LEMMA E1a) — so "composition of moments" = one (M_k), k ≤ K.
3. (DUAL) is an exact identity (B1): it re-coordinatizes but adds no exponent; its
   entire envelope effect is the scalar η₀ of (VK) on dual blocks (LEMMA_S §2.3).
4. (DET) enters only through (G, V, ν), all pinned (COUPLED_WALL §3.1).
5. (LV) plays are the LP's generators; per-scale min over plays is the fixpoint
   machinery already audited in GM_COLLISION §5 / W-GEN″.
Hence b_K is a piecewise-rational function of σ determined by {e_k : k ≤ K} ∪ {η₀}
∪ {branch exponents}, monotone nonincreasing in K, and b_∞ = lim b_K exists. The
infimum is ATTAINED by finite data on every compact sub-interval of 𝒲: no infinite
composition beats the LP (every tree is finite; every limit is a sup over finite trees).

## 3. THEOREM E2 — the fixed point: b_K > 2 for every finite K; where each σ-piece floors

**3.1 The Jutila-mechanism sub-LP floors at σ = 3/4 with UNLIMITED moments [PROVED
arithmetic].** In the (i)/(ii)/(iii) system, the moment side at reflection power r with
(M_k)-inputs of any strength weakens to triviality as the inputs strengthen (Hölder:
Σ_rows|L|⁴ ≤ R^{1−2/k}(Σ|L|^{2k})^{2/k} → R·P^{ε} as k → ∞, for e_k = O(1)); but the
(i)∧(iii) pinch is MOMENT-FREE: α₃(r) = (5r−4)/(6r−4), increasing in r, min at r = 2:
    edge_∞^{Jutila} = inf_r α₃(r) = α₃(2) = **3/4**.
So the full moment ladder pushes DH exactly to σ ∈ (3/4, 21/26] through this mechanism
— and provably no further: both pinch branches are positive-definite diagonal COUNTS
(COUPLED_WALL §1.2, §3.2a: saturated by pair-principal, t-direction configurations),
untouched by any (M_k), any ξ, any detector, any duality. This is the six-attack no-go
extended to the full toolkit: on σ ≤ 3/4 the Jutila family contributes NOTHING new.

**3.2 The GM/Chen sub-LP is moment-saturated at the peak [PROVED + canon cliff 7].**
At the envelope peak σ = 7/10 the binding configuration is (z, V) = (10/13, 7/13),
where GM2 degenerates to MVT and the class-II moment (family 4th) is already optimal
(GM_COLLISION §6). Raising the class-II moment order lowers only the class-II count,
which is NOT binding at the peak; and subdivision cannot see below the per-window GM
bound (cliff 7). So for every finite K carrying only (M_k)-improvements:
    **b_K(7/10) = 30/13 unless a flat cap from §5 undercuts it** — the peak is immune
to the moment ladder ROUTED THROUGH the existing large-values plays.

**3.3 What survives as b_∞ if the ladder stops at any finite K [PROVED, assembly].**
b_K(σ) = min( Ingham 3/(2−σ) | GM2 15/(5σ+3) | Huxley | Jutila-edge_K piece (= 2 on
(α_K, 21/26], α_K = min_r max(α₂(r; e_k, k ≤ K), α₃(r)) ∈ [3/4, 21/26]) | flat cap
2 + 4θ_K of §5 ). With today's bank (K = 6, e_6 = 2): α_6 = 11/14 pending TE-1's audit
chain, and the flat cap 2 + 4/6·(e_6=2 ⟹ θ_6 = 1/6) = 8/3 is inert. Peak stays 30/13;
c* stays 2/15. **For every finite K, sup_𝒲 b_K > 2** — because θ_K > 0 for every
finite K (a finite set of finite-exponent moments cannot force θ = 0), the flat cap
sits strictly above 2, and §§3.1–3.2 close the other routes below σ = 3/4.
**Conclusion of the dichotomy: this is NOT a missing-input-class no-go.** The missing
class IS the moment ladder itself, continued to k = ∞: b_∞ = 2 on 𝒲 follows from
e_k = o(k) (§5–§6), and no finite prefix of that program reaches it. The wall-bites
converge iff the ladder does; the six-attack-style no-go survives only as: "no finite
composition, and no finite moment set, closes the window."

## 4. The k → ∞ ladder: TWELFTH-P2 at 16th/20th/(2k)-th moments

**4.1 Which parts of the p = 2 chart argument are k-uniform [PROVED at inventory
level].** The R1–R5 repair dictionary is about the CONDUCTOR, not the moment order:
R1 (the (1+4t)-chart, blueprint Thm 1), R2 (dyadic square roots, (11₂) shift), R3
(v₂(4^k/k!) ≥ k+1 stationary-phase discipline), R4 (dyadic Gauss evaluation, ω-unit
normalization), R5 (4-vs-2 root doubling) apply verbatim to ANY complete-sum/stationary
computation over ℤ/2^m, with constants independent of the moment order. So: **if an
odd-p (2k)-th-moment proof of MW/Heath-Brown type exists, its p = 2 port is mechanical
at constant cost** — the chart machinery is k-uniform. [Grade: PROVED for R1–R3, R5
(order-blind statements); R4's β-stratification is the L2-pattern, also order-blind.]

**4.2 Why the ladder itself is the hard part [CITED + structural].** No 16th or 20th
moment with sub-Weyl-line exponent exists at ANY conductor aspect: for ζ (t-aspect)
the 12th (Heath-Brown 1978, e = 2) has never been extended (45 years); e_8, e_10 are
known only by Weyl-line interpolation (e_k = 1 + (k−2)/3-grade). MW's 12th needs the
CUBE amplifier q₂ = q₁³ matching the degree-3 stationary geometry; a 16th would need
a new quartic miracle. The obstruction is not the chart (4.1) — it is the amplification
geometry, order-specific at every rung. Fail-closed: (M_8) at e_8 < 7/3, (M_10) at
e_10 < 8/3 are OPEN, not HEURISTIC-easy.

**4.3 What the (2k)-th moment at exponent e_k costs/buys in the density LP [PROVED
arithmetic given §5's conversion].** Two consumption routes:
(a) *Inside the Jutila mechanism:* lowers α₂(r) toward 3/4 (TWELFTH_P2 §3 pattern);
    edge gain capped at 3/4 by §3.1 — a WINDOW-PARTIAL buy: DH on (max(3/4, α_K), 21/26].
(b) *Through the sup/Lindelöf conversion (§5):* the large-values count #{χ, t-window :
    |L| > V} ≪ P^{e_k+ε}V^{−2k} gives the family sup bound θ_k = e_k/(2k), hence the
    FLAT cap b(σ) ≤ 2 + 4θ_k = 2 + 2e_k/k on ALL of σ ∈ (1/2, 1). This is the only
    known route that touches the peak σ = 7/10.
Milestone arithmetic for route (b), at MW-shape e_k = 2:
    θ_k = 1/k;  cap = 2 + 4/k;  and 2 + 4/13 = 30/13 EXACTLY: **the 26th moment at
    MW-shape ties today's whole campaign (cap = 30/13, c* = 2/15 to the digit); the
    28th moment (k = 14) is the first rung that strictly moves the global peak** — and it already beats
    the dial too: c* ≤ 1 − 2/(2+4/k) = 2/(k+2), so k = 14 gives c* ≤ 1/8 < 2/15,
    and c* → 0 linearly in 1/k along the ladder. At Lindelöf-shape e_k = 1+ε the
    crossovers halve (k > 6.5: the 14th moment already bites).
**Convergence condition, exact: e_k = o(k).** Sub-linear moment exponents ⟺ θ_k → 0
⟺ the caps converge to 2 uniformly on 𝒲 ⟺ (DH-𝒲). The Weyl line e_k = 1 + (k−2)/3
has slope 1/3 (⟹ θ = 1/6, no convergence); TWELFTH-P2's (6, 2) sits below it with
chord slope 1/4 from (2, 1) — the first strict bend of the 2-power ladder; the program
is to keep bending the convex hull of {(k, e_k)} to asymptotic slope 0.

## 5. Family Lindelöf: the classical equivalence, made exact for {χ mod 2^j}

**5.1 All moments ⟺ family Lindelöf [PROVED, both directions, at bookkeeping level].**
Define (LIND-2^∞): sup_{χ mod 2^j, |t| ≤ T} |L(1/2+it,χ)| ≪_ε (2^j(1+|t|))^ε.
(⟸): |L| ≪ P^ε makes every e_k = 1 + ε trivially. (⟹): a hybrid (M_k) with any
e_k = O(1) gives #{(χ, t-cell) : |L| > V} ≪ P^{e_k+ε}V^{−2k}; taking V = P^{e_k/(2k)+ε'}
empties the set: sup |L| ≪ P^{e_k/(2k)+ε'} = P^{θ_k+ε'}. So e_k = o(k) ⟺ θ_k → 0 ⟺
(LIND-2^∞): "all moments" and "family Lindelöf" are the SAME hypothesis, with the
dictionary θ = e/2k. CAVEAT (inherits H12): t = 0 moments give t = 0 Lindelöf only;
the zero-density conversion below needs the hybrid form — the H12 debt is load-bearing
for the whole scheme and must be discharged once, at any single order.

**5.2 Lindelöf ⟹ square-root cancellation in every family sum [PROVED].** For
nonprincipal χ mod 2^j and smooth w: Σ_n χ(n)n^{−it}w(n/N) = (1/2πi)∫_{(2)} L(s+it,χ)
Ñ w̃(s)N^s ds shifted to Re s = 1/2 (no pole): ≪ N^{1/2}·sup|L|·‖w̃‖ ≪ N^{1/2}P^{θ+ε}
for all N ≤ P^{O(1)}. Two structural facts make this a FAMILY statement: (a) the
family is closed under pair products (χ_rχ̄_s mod 2^j — the Halász inner products
stay inside the family); (b) the conductor chain keeps pair conductors ≤ 2^j. This is
exactly the FF mechanism (Katz/Weil: square-root cancellation per character sum) in
ε-form: **(LIND-2^∞) is the number-field name of RECON_FAMILY_DH's "RH-grade input",
in its weakest sufficient (Lindelöf-grade, not RH-grade) form.**

**5.3 THEOREM-SCHEMA E3 (q-Ingham conversion) [CITED-route + PROVED bookkeeping;
PENDING-AUDIT as a theorem].** If sup_{χ mod 2^j, |t|≤T}|L(1/2+it,χ)| ≪ P^{θ+ε}, then
    Σ_{χ mod 2^j} N(σ,T,χ) ≪_ε P^{(2+4θ)(1−σ)+ε}   uniformly on σ ∈ (1/2, 1).
Route (Ingham 1937 ported, all ingredients in-corpus): mollified detection; the
2k-th family moment ≪ P^{1+(2k−4)θ+ε} manufactured from the hybrid 4th moment (In-1)
times sup^{2k−4} (5.1's dictionary run backwards); class I via Halász with 5.2's pair
inner products; optimize k ≍ 1/θ. The three port obligations, each finite: (P-a) the
mollifier bookkeeping uniform in q (standard, same shape as Chen §12 class I/II);
(P-b) In-1 in hybrid form (Montgomery Topics Ch.10 shape) — CITED; (P-c) pair-product
closure — trivial for 2^j (5.2a). **Range answer for the task: family Lindelöf closes
DH on the ENTIRE window — all σ ∈ (1/2, 1), peak included — not just σ > 3/4;
b − 2 ≤ 4θ decays linearly in θ.** Partial-θ version is what §4.3(b) consumes.
Consistency checks: θ = 1/6 (Weyl at 2^m, CITED) gives 8/3 — inert vs 30/13 ✓ (the
cap only bites below θ = 1/13); θ = 0 gives b = 2 = FF/Katz ✓; Halász–Turán regime
(b ≈ 0 for σ > 3/4 + δ under θ → 0) is strictly stronger there but not needed — the
window's binding point is the peak σ = 7/10 < 3/4, which ONLY this flat cap reaches.

## 6. THE ENDGAME PROGRAM (one statement, one convergence condition)

**PROGRAM Λ2 (the endgame).** Prove, for the single family {χ mod 2^j}, the hybrid
moment ladder
    (M_k):  Σ*_{χ mod 2^m} ∫_{|t|≤T} |L(1/2+it,χ)|^{2k} dt ≪ (2^mT)^{e_k+ε}
with exponents **e_k = o(k)** (any sub-linear shape; e_k = O(1) is the natural target).
Chain, every link audited or named: e_k = o(k) ⟺ (LIND-2^∞) (§5.1) ⟹ [E3] b(σ) ≤
2 + 4θ_k → 2 on 𝒲 (§5.3) ⟹ (DH-𝒲) ⟹ THEOREM W-DH″: W(c) ∀c > 0 ⟹ (P2-1)
Var* = o(Ā⁴x) ⟹ d̄(E9) = 0. **The convergence condition is sub-linearity of the
moment exponents — nothing else.** Quantified rungs (MW-shape e_k = 2): rung k moves
the dial to c* ≤ 2/(k+2) once k ≥ 14; every rung is a finite, well-posed problem.

**One program, four faces (the canon's dictionary extends):**
| sup-face | moment-face | energy-face | zero-face |
|---|---|---|---|
| θ_k → 0 (sub-Weyl ladder; Milićević 0.1645 = rung 1; θ < 1/13 = first bite) | e_k = o(k) (12th at e=2 = TWELFTH-P2, banked; 16th/20th = §4.2) | E_k^×(2^{m/2}; 2^m) Lindelöf-grade for k ≥ 3 (= canon open move 4, the J-chain) | b(σ) → 2 on 𝒲 (= Summit 1's limit b → 2) |
The energy-face identity: by Postnikov + orthogonality the 2k-th family moment at AFE
length IS the 2-adic multiplicative energy count E_k^×(N; 2^m) at N ≍ 2^{m/2} — the
k ≥ 3 J-chain and the moment ladder are the same object in two coordinates; C1's
pointwise cap (LEMMA_S) is the sup-face at length Q^{5/6}, the first power-saving
rung of that face at ANY length.

**Reach assessment [fail-closed].** Within current machinery: NO finite prefix closes
(THEOREM E2), and each rung k ≥ 8 (16th moment on) requires order-specific
amplification geometry that exists at no conductor aspect (§4.2) — the chart/depth
machinery ports rungs (k-uniformly, §4.1) but does not create them. What the toolkit
CAN deliver next, in program coordinates: (i) discharge H12 at k = 6 (makes the
banked 12th hybrid — the schema's ante); (ii) audit E3 (the conversion is classical;
one session); (iii) the sup-face below 1/6 via depth-aspect (Milićević's mechanism at
2^j — RECON lever (a), no prior art) — target θ < 1/13 for first peak movement;
(iv) the energy-face J₃ (canon move 4) — feeds e_3-grade inputs directly. The FF
anchor (Katz/Weil: θ = 0 true with infinite margin) certifies the program's endpoint
is TRUE in the model world; its number-field cost is Lindelöf-grade, strictly below
RH-grade, and the entire remaining difficulty of Erdős #9's analytic pincer is now
this one ladder.

**Relation to the two Summits.** Summit 1 (Missing Lemma D, δ > 0 at the seam) is the
FIRST FINITE STEP of Λ2 seen from the zero-face (any δ > 0 = envelope peak below
30/13); Λ2 is its completion — the statement "no finite set of wall-bites reaches
b → 2 unless the bites form a convergent scheme" is THEOREM E2 + §4.3: the unique
convergent scheme available to the mechanism family is the moment/sup/energy ladder,
and its convergence condition is e_k = o(k). Summit 2 (structural pincer) is
unaffected and remains the cheap flank.

## 7. Grading ledger (fail-closed)

- LEMMA E1a (all-K envelope collapse): **PROVED** (monotone-crossing argument; k = 2,3
  case verbatim COUPLED_WALL §4.2(c)).
- THEOREM E1 (LP characterization of b_K relative to inventory ℐ_K): **PROVED** given
  the cited collapse lemmas (COUPLED_WALL §2 ξ-additivity/asymmetry [PROVED there],
  §3.1 detector pinning [PROVED there], B1 exactness [AUDITED]); scope: infimum over
  the mechanism family, NOT over all of mathematics.
- THEOREM E2 (§3.1 Jutila floor 3/4 under unlimited moments; §3.2 peak immunity;
  §3.3 sup_𝒲 b_K > 2 ∀ finite K): **PROVED arithmetic** on top of canon cliff 7 and
  COUPLED_WALL; the dichotomy resolution (missing class = the ladder's own limit) is
  the file's main structural claim.
- §4.1 k-uniformity of the R1–R5 chart dictionary: **PROVED** (order-blind statements).
- §4.2 nonexistence of 16th/20th rungs in print, order-specific amplification barrier:
  **CITED** (RECON_FAMILY_DH; Heath-Brown 1978 unextended) + structural remark.
- §4.3 milestone arithmetic (26th ties 30/13 and 2/15 exactly; 28th strictly beats;
  c* ≤ 2/(k+2)): **PROVED** (rationals; python-checked this session). Conditional on E3.
- §5.1 moments ⟺ Lindelöf dictionary θ = e/2k: **PROVED** (counting both ways);
  hybrid caveat (H12) flagged LOAD-BEARING.
- §5.2 Lindelöf ⟹ family square-root cancellation; pair-product closure: **PROVED**.
- §5.3 THEOREM-SCHEMA E3 (q-Ingham, b ≤ 2+4θ all σ > 1/2): **CITED-route (Ingham
  1937) + PROVED bookkeeping obligations (P-a,b,c); PENDING-AUDIT** — the schema is
  consumable for program planning only, not yet for banking dial values.
- §6 PROGRAM Λ2 statement + four-faces identity (moment = energy at AFE length):
  **PROVED** (Postnikov/orthogonality identity is the corpus's own J-chain frame);
  reach assessment: honest OPEN markers throughout.
- Filters (§4 canon): Λ2 passes Filter 1 (spectral input, not class-count-decidable),
  Filter 2 (enters via W-DH″'s declared window currency), Filter 3 (case (b): genuine
  L-function input beyond sieve parity — exactly the licensed class).

## VERDICT

**THE ENDGAME IS ONE CONVERGENT LADDER, AND IT IS NAMED.** (1) The mechanism family
has a provable LP fixed point: LEMMA E1a (all-K moment collapse — the integer rungs
are the exact information content, no interpolation exists) + the cited collapse
lemmas make b_K an explicit finite LP; THEOREM E2 shows sup_𝒲 b_K > 2 for every
finite K — the Jutila route floors at 3/4 with unlimited moments (moment-free pinch),
the GM route is moment-saturated at the 30/13 peak, and only the flat Lindelöf cap
2 + 4θ_K reaches σ = 7/10. (2) So the task's dichotomy resolves: b_∞ = 2 is NOT
blocked by a missing input class outside the toolkit — it needs exactly the k → ∞
moment ladder. e_k = o(k) ⟺ family Lindelöf at 2-power conductors ⟹ (E3, q-Ingham,
PENDING-AUDIT) b ≤ 2 + 4θ on ALL σ ∈ (1/2, 1): **family Lindelöf closes the whole
window**, hence density zero via W-DH″. (3) The program is precise and quantified:
PROGRAM Λ2 = hybrid moments (M_k) with sub-linear exponents; rung payoffs c* ≤ 2/(k+2)
(26th moment ties today's c* = 2/15 exactly; 28th strictly beats); chart machinery is
k-uniform so odd-p rungs port at constant cost; the rungs themselves are the open
content (no 16th moment exists anywhere, 45 years). Milićević's sub-Weyl is rung one
of the sup-face; first peak movement needs θ < 1/13. The FF world certifies the
endpoint true at Weil-grade; the number-field cost is Lindelöf-grade — strictly below
RH — and Erdős #9's entire analytic pincer is now this single ladder.

**BLOCKED AT [each rung k ≥ 8 of (M_k): order-specific amplification geometry
(quartic analogue of MW's q₂ = q₁³ cube amplifier) — open at every conductor aspect;
equivalently θ < 1/13 on the sup-face; the H12 hybrid discharge and the E3 audit are
the two finite ante items before any rung pays]**
