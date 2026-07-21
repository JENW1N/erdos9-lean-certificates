# FABLE_U5_CLOSURE_AUDIT — AUDIT A: the cross/model closure on the TRUE masked D₂ (U5(b)) — **VERDICT: BANK.** All three routes verified and mutually consistent; the four-endpoint averaging lemma re-derived from scratch; the reversal bijection [βν]=[νβ] is EXACT (stronger than the digest states); constants agree across routes and against exact numerics (κ-decay measured at its predicted rate 1/16 per period); q|2W factor-2 hazard confirmed NOT to touch any of the three routes and NOT present in the batch-3 records

Date 2026-07-21. Auditor: fresh session, vault only, §94 discipline (glued identities
independently re-derived). Sources: FABLE_BATCH3_TRIAGE.md U5(b)(d), MATH_NOTES §117
(CB-42 census), §120 (banked D₁/T1, D₂-ceiling/T2), §121–§123. Conventions pinned from
FABLE_B2_D1_AUDIT §0 and FABLE_B2_D2_AUDIT header (no drift): free exponents a ∈ {1,…,m},
m = d−2; ι_d(x) = 2^{d−1}+1+Σ_{a∈supp(x)}2^a (bijection onto odd integers of
[2^{d−1}+1, 2^d−1]); ν = (log ι)/2·1_prime; β_W = (W/φ(W))1_{(ι,W)=1}, B_W = W/φ(W),
W odd squarefree, fixed; g = ν−β; layers K_m: |k−m/2| ≤ L_m = √(η₀ m log m), η₀ ≤ 0.17;
Q_m = ORDERED pairs (A,B) of disjoint 2-subsets, |Q_m| = C(m,2)C(m−2,2) ≍ m⁴/4;
E_{A,B}(x) = Π_{a∈A}x_a·Π_{b∈B}(1−x_b); exchange y = x−1_A+1_B (layer-preserving,
Gram multiplicity 1 per CB-42); h_{A,B} = 2^{b₁}+2^{b₂}−2^{a₁}−2^{a₂}, ALWAYS EVEN
(exponents ≥ 1 — load-bearing for §5); r_W = L_W = ord_W(2);
σ_W(h) := Π_{p|W,p|h} p/(p−1) · Π_{p|W,p∤h} p(p−2)/(p−1)² = W·ρ_W(h)/φ(W)²,
ρ_W(h) := Π_{p|W}(p−1 if p|h else p−2) = #{c mod W : (c,W) = (c+h,W) = 1}
(identity verified symbolically and numerically; S_W^odd(h) is the same quantity under
its arc-side name). The refuted scalar surrogate (U1/§121) and the ternary lift (U2) are
under the separate batch3-lift/carry audits — cross-referenced only, per mission scope.
Numeric certificate: scratchpad u5_census_check.py (all asserts PASS; §6).

CLAIM UNDER AUDIT (U5(b), the batch's decisive unconditional item): for every fixed odd
squarefree W, with all sums over the masked layered two-exchange family,
  Σ[νβ] = Σ[βν] = Σ[ββ] = (1/16)Σ_{Q∈Q_m}σ_W(h_Q) + o_W(m⁴) = M_W·m⁴ + o_W(m⁴),
  M_W = (1/(64 r_W⁴))·Σ_{i,i′,j,j′ mod r_W} s_W(2^j+2^{j′}−2^i−2^{i′})   (s_W = σ_W),
hence **D₂(d,W) = [masked νν] − M_W·m⁴ + o_W(m⁴) unconditionally** (D₂(g) = [νν]−[νβ]
−[βν]+[ββ] is bookkeeping; the three non-νν terms are what is audited here).

---

## §1. ROUTE 1 [90m10 window] — re-derived end-to-end: **PROVED** (arithmetic input: fixed-modulus PNT-APs, CITED-classical; layer step: Kátai, CITED)

**(1-i) Endpoint-class concentration — PROVED (elementary).** U_r(x) = #{j ∈ [1,m] :
j ≡ r mod L_W, x_j = 1}; M_r = #{j ≡ r} = m/L_W + O(1). Under the uniform cube measure
the bits are iid Bernoulli(1/2), so Hoeffding gives, for each of the L_W classes,
P(|U_r − M_r/2| > m^{3/4}) ≤ 2exp(−2m^{3/2}/M_r) ≤ 2exp(−2√m). Union bound:
#{atypical x} ≤ 2L_W·2^m·e^{−2√m} = C_W·2^m·e^{−c√m} with c = 2, C_W = 2L_W. The digest
display is verified as stated (any c ≤ 2 and C_W ≥ 2L_W works). Note the exceptional set
is measured on the FULL cube; layer restriction is handled downstream (1-iii), so no
conditional-measure subtlety arises.

**(1-ii) THE FOUR-ENDPOINT AVERAGING LEMMA — re-derived from scratch: PROVED.**
Statement: for Φ defined mod W with |Φ| ≤ 1, c ∈ ℤ, and x typical in the sense of (1-i):
  Σ_{(A,B)∈Q_m} E_{A,B}(x)·Φ(c + h_{A,B}) = (1/16)·Σ_{(A,B)∈Q_m} Φ(c + h_{A,B}) + O_W(m^{15/4}).
Derivation verified in the following steps.
(a) KEY POINT (verified, and numerically asserted over all of Q_m at m = 14): 2^j mod W
is L_W-periodic in j, so h_{A,B} mod W — hence Φ(c+h_{A,B}) — depends ONLY on the residue
quadruple (r₁,r₂,r₃,r₄) of (a₁,a₂,b₁,b₂) mod L_W. This is what makes the mask separable
from the shift: the summand factors as [mask indicator depending on positions] ×
[Φ-value depending only on classes].
(b) Pass to labeled endpoints: each ordered (A,B) ∈ Q_m has exactly 4 labelings
(a₁,a₂,b₁,b₂) with distinct positions, and every 4-tuple of distinct positions arises;
both sides of the lemma carry the same 1/4, which therefore cancels from the comparison.
(c) Fixed residue quadruple (r₁..r₄): the labeled masked count is
U_{r₁}U_{r₂}(M_{r₃}−U_{r₃})(M_{r₄}−U_{r₄}) + O(m³) and the labeled unmasked count is
M_{r₁}M_{r₂}M_{r₃}M_{r₄} + O(m³), where BOTH O(m³)'s are the repeated-coordinate
cleanup: distinct-position counting replaces products by falling factorials when classes
repeat (e.g. r₁ = r₂ costs U_{r₁}² − U_{r₁}(U_{r₁}−1) = U_{r₁} ≤ m per repeated slot,
≤ O(m³) per quadruple pattern); a₁ ≠ b₁ collisions cannot occur inside the masked count
(a slot with x = 1 is never a slot with x = 0) and are part of the same O(m³) in the
unmasked count. Verified.
(d) Typicality ⟹ with U_{r_i} = M_{r_i}/2 + δ_i, |δ_i| ≤ m^{3/4} (and M−U = M/2 − δ):
|Π masked − (1/16)Π M| ≤ Σ_{∅≠S⊆[4]} m^{3|S|/4}·(m/2)^{4−|S|} = 4m^{3/4}(m/2)³ + … =
O(m^{15/4}). Per-factor deviation m^{3/4} ⟹ product deviation O(m^{3+3/4}): verified,
the exponent 15/4 is exactly right and is o(m⁴).
(e) Sum over the L_W⁴ = O_W(1) residue quadruples with |Φ| ≤ 1: total error
O_W(m^{15/4}) + O_W(m³). ∎
The mechanism (masked count = class-quadruple product) is EXACTLY what the numeric
certificate implements, so the numerics test this lemma's skeleton, not just its output.

**(1-iii) ASSEMBLY — order of operations verified rider-safe.** The audited order is:
(0) layer removal FIRST; (1) endpoint elimination by (1-ii) on the full cube; (2) only
then the prime input, at fixed modulus. In detail for Σ[νβ] (Φ = 1_{(·,W)=1}, amplitude
B_W = O_W(1) pulled out; c = ι(x)):
- LAYER REMOVAL (Kátai): [νβ]_{K_m} = [νβ]_full − [νβ]_{K^c}, and |[νβ]_{K^c}| ≤
  B_W|Q_m|·2^{−m}Σ_{x∉K_m}ν(x). Kátai's digit-sum moments for primes (s₂(p) has mean
  m/2 + O(1), variance O(m) over the dyadic block) + Chebyshev give
  2^{−m}Σ_{x∉K_m}ν ≪ m/L_m² = 1/(η₀ log m) = o(1), so the cost is o_W(m⁴). Grade:
  CITED (Kátai 1968 genre; only the variance is used — no DMR local theorem, no
  exponential tail needed). The ββ/ν-free analogue needs only cube Hoeffding: P(x∉K_m)
  ≤ 2m^{−2η₀} — PROVED. This step is where the layer indicator 1_{K}(x) (= 1_K(y),
  exchanges are layer-preserving) is discharged, BEFORE any concentration argument, so
  (1-i) legitimately runs on the full cube.
- ATYPICAL STRINGS: pointwise ν(x) ≤ (d log 2)/2 ≪ m and the masked Φ-sum is ≤ B_W|Q_m|
  ≪_W m⁴, so the atypical contribution is ≤ m·m⁴·C_W e^{−c√m}·B_W = o(1). No prime
  equidistribution on digitally-constrained sets is EVER invoked — this is the decisive
  rider-safety point, and it checks out: the mask is removed by cube-measure
  concentration, not by prime-side input.
- TYPICAL MAIN TERM: (1/16)·B_W·2^{−m}Σ_x ν(x)·T(ι(x) mod W) + O(m^{15/4})·B_W·
  (2^{−m}Σν), where T(c) := Σ_{Q_m}1_{(c+h_Q,W)=1} is a fixed mod-W function ≪ m⁴, and
  2^{−m}Σν = O(1) by Chebyshev (upper bound suffices). SELBERG/PNT-APs, ONLY NOW: ι
  ranges bijectively over the odd integers of the dyadic block, so for the FIXED modulus
  2W (CRT: n odd ∧ n ≡ c mod W), elementary fixed-modulus PNT-APs (Selberg-style; no
  uniformity, no Siegel) gives 2^{−m}Σ_{ι≡c(W)}ν = ν̄/φ(W)·(1+o(1)) for (c,W) = 1 and
  o(1) otherwise, with ν̄ := 2^{−m}Σν = 1+o(1) (PNT). Hence the main term equals
  (1/16)B_W·(1/φ(W))Σ_{(c,W)=1}T(c)·(1+o_W(1)). The exact rational identity
  B_W·(1/φ(W))Σ_{(c,W)=1}T(c) = Σ_{Q_m}σ_W(h_Q) (per shift: B_W·ρ_W(h)/φ(W) =
  Wρ_W(h)/φ(W)² = σ_W(h)) is verified symbolically and is asserted numerically. Total:
  Σ[νβ] = (1/16)Σ_{Q_m}σ_W(h_Q) + o_W(m⁴). ∎
- THE REVERSAL BIJECTION FOR [βν] — **stronger than the digest claims: it is an EXACT
  IDENTITY, error zero.** The involution (x,A,B) ↦ (x−1_A+1_B, B,A) maps the index set
  {E_{A,B}(x) = 1} to itself (E_{B,A}(y) = 1; ι(x) = ι(y)+h_{B,A}; Q_m is closed under
  (A,B)↦(B,A); layers preserved), and transports the summand β(x)ν(y) to the [νβ]-summand
  at the image. Hence Σ[βν] = Σ[νβ] exactly, at every finite m, with layers, before any
  analysis. Verified numerically to 3×10⁻¹⁴ (relative) at m = 10 by independent brute
  force. (The digest's "reversal bijection" is thus confirmed with room to spare; σ_W(−h)
  = σ_W(h) is not even needed.)
- THE ββ VERSION: same skeleton, no primes anywhere: layer removal by Hoeffding (PROVED),
  four-endpoint lemma with Φ = 1_{(·,W)=1} and prefactor B_W²1_{(ι,W)=1}, then the
  subset-sum census (§3 machinery) for 2^{−m}Σ_x 1_{(ι,W)=1}T(ι mod W) =
  (1/W)Σ_{(c,W)=1}T(c) + O_W(m⁴κ_W^m). Fully elementary; per-shift constant
  B_W²·ρ_W(h)/W = σ_W(h). ✓ Σ[ββ] = (1/16)Σσ_W + o_W(m⁴). ∎

**Route-1 grade: PROVED**, with exactly two external inputs, both classical and both
entering AFTER endpoint elimination: fixed-modulus PNT-APs (CITED-classical) and Kátai
digit-variance for primes (CITED). No DMR, no sieve, no minor arcs, no use of the refuted
scalar surrogate anywhere in the chain — the argument lives on the Boolean object itself.

---

## §2. ROUTE 2 [94m12 window] — regular-profile factorization: **PROVED-in-structure, independence confirmed** (window file not on disk; digest-level statement re-derived and found forced)

The raw 94m12 deliverable is not in the vault folder (digests are the record), so this
route was re-derived from its recorded statement rather than line-audited. The statement:
for W-regular x (endpoint classes within m^{2/3} of M_r/2, say) and L = ⌊m^{1/3}⌋
top-exponent deletion, K_{x,L}(a/q) = (1/16)|G_L(a/q)|² + O_W(m^{11/3}), q | 2W, where
K_{x,L} is the masked pair kernel Σ_{(A,B)}E_{A,B}(x)e(h_{A,B}a/q) over the L-deleted
family and G_L(θ) = Σ_{|A|=2}e(S_Aθ) likewise deleted. Verification of the three
load-bearing components:
- **Class-pair product expansion — verified.** At θ = a/q, e(h_{A,B}θ) depends only on
  the endpoint classes mod ord(2 mod q-odd-part): for odd q this is (1-ii-a) verbatim;
  for q = 2q′ (q′ | W) every h is EVEN, so e(ha/q) = e((h/2)a/q′) and h/2 =
  2^{b₁−1}+2^{b₂−1}−2^{a₁−1}−2^{a₂−1} is again class-determined mod ord_{q′}(2); for
  q = 2, e(ha/2) ≡ 1. So the even denominators forced by the [94m28] Q-erratum are LEGAL
  inputs to the factorization — no parity obstruction (this is where h-evenness, i.e.
  the pinned bit 0 of ι_d, is consumed). Meanwhile Σ_{(A,B) disjoint}e(hθ) =
  |G_L(θ)|² − [non-disjoint corrections], with O(m³) non-disjoint labeled pairs. ✓
- **Averaging error — arithmetic template forced.** Replacing masked class-pair counts by
  (1/16)×(unmasked) at regularity threshold t costs O(t·m³ + m³); t = m^{2/3} gives
  O(m^{11/3}), and Hoeffding still yields an e^{−2m^{1/3}}-small irregular set. The
  exponent pair (m^{2/3}, m^{11/3}) is self-consistent and slightly sharper than Route 1's
  (m^{3/4}, m^{15/4}); both are o(m⁴). Any t ∈ (m^{1/2}log m, m) works — the claim is
  robust, not knife-edge. ✓
- **Deleted family is o(m⁴/polylog)-closed — verified.** Pairs (A,B) meeting the top-L
  band number O(L·m³) = O(m^{10/3}); each contributes O_W(1) to any of the normalized
  correlation sums (mask ⊆ cylinder positivity + B_W-boundedness — the same
  mask-⊆-interval principle already banked in §120). O(m^{10/3}) = o(m⁴/(log m)^A) for
  every fixed A. The deletion is there to control arc RADII (caps |h| ≤ 2^{m−L+2}), which
  concerns the surrogate/arc assembly, not the cross/model constants. ✓
- **Independence from Route 1 — confirmed in mechanism.** Route 2 runs concentration
  BEFORE prime input in frequency space (deterministic factorization of the kernel at
  rationals, then fixed-modulus prime amplitudes on the q | 2W arcs), whereas Route 1
  never leaves physical space. They share only the classical PNT-APs input and the
  cube-side Hoeffding genre — as independent as two correct proofs of this statement can
  be. The two windows' constants agree: both land (1/16)Σσ_W (Route 2 via the arc
  amplitudes μ(q)/(2φ(q)) matched to the model, U3(a) machinery, now on the TRUE masked
  kernel). ✓
Grade: the factorization itself **PROVED** (re-derived above — it is (1-ii) in Fourier
clothing); the recorded O_W(m^{11/3}) constant **CONSISTENT-VERIFIED** (template forced;
line-level window arithmetic not re-audited for want of the file). Nothing in the banked
statement depends on Route 2 alone — it is a confirming route.

---

## §3. ROUTE 3 [94m28 window] — per-shift true-cylinder census: **PROVED** (fully elementary), and its κ_W^m error is MEASURED at the predicted rate

Statement: per fixed (A,B), 16·2^{−m}Σ_{x: E_{A,B}(x)=1}β(ι)β(ι+h) = σ_W(h) + O_W(κ_W^m)
uniformly in the shift (S_W^odd(h) = σ_W(h) — same Euler factors, verified §0-identity).
Re-derivation: on the cylinder (4 bits pinned), ι(x) mod W = c₀ + Σ_{a free}x_a2^a mod W.
For s ≢ 0 mod W the Fourier coefficient of the free subset-sum distribution is
Π_{a free}|cos(πs2^a/W)|. STRICT-INEQUALITY COMPACTNESS ARGUMENT — verified: over one
full period the factor is γ_s = Π_{ρ mod r_W}|cos(πs2^ρ/W)|, and γ_s = 1 would force
every |cos| = 1, i.e. W | s2^ρ, i.e. W | s (W odd, 2 invertible) — contradiction; s
ranges over the FINITE set of nonzero residues, so κ_W := max_{s≠0}γ_s^{1/r_W} < 1
(finiteness is the only "compactness" needed at fixed W; the continuous compactness in
the Cauchy radius enters only for the layer refinement, below). Each free class has
m/r_W − O(1) members, so every nonzero frequency decays like κ_W^{m−O(1)}, uniformly
over the O(m⁴) cylinders and shifts; summing over s and using
1_{(n,W)=1} = Σ_{c:(c,W)=1}1_{n≡c} gives the census with error O_W(κ_W^m). Constant:
the equidistributed main term is B_W²·ρ_W(h)/W = σ_W(h), and the cylinder measure 2^{−4}
supplies the 1/16 — verified exactly in the certificate. Summing the
per-shift statement over Q_m: (1/16)Σσ_W + O_W(m⁴κ_W^m) — a THIRD arrival at the same
constant, with an exponentially small (not just o(m⁴)) model-term error. ∎
LAYER-RESTRICTED REFINEMENT (the [z^r] Cauchy-radius form): the layer census needs
[z^k]Π_{a free}(1+z·e(s2^a/W)) versus [z^k](1+z)^{m−4}. On |z| = z₀ (saddle radius
z₀ = k/(m−k), bounded in a compact subinterval of (0,∞) for k in the central band),
|1+z₀e(t)| ≤ (1+z₀)·exp(−c z₀(1−cos 2πt)/(1+z₀)²), so one full period again contributes
a strict factor κ_W(z₀) < 1 (same W-odd argument), continuous in z₀; max over the
compact radius range is < 1 — THIS is the compactness step, and it is sound. Cauchy on
that circle + the standard central-layer lower bound for [z^k](1+z)^{m−4} gives relative
error κ′_W^m. Grade: PROVED (elementary; the digest's description matches the forced
argument). NUMERIC CONFIRMATION (certificate check 4/4b): max over all (A,B) of
|16·cylββ/σ_W(h) − 1| at W = 15: m = 20: 1.6×10⁻³; m = 24: 1.0×10⁻⁴; m = 28: 6×10⁻⁶ —
factor ≈ 16 per 4 steps of m, i.e. κ ≈ 1/2 per free position, EXACTLY the predicted
worst per-period product γ_s = 1/16 (attained at s ∈ {3,5}: |cos| products
(0.309·0.809)² and (1/2)⁴). At toy m ≤ 18 the max is inflated (0.17 at m = 14) by
DEGENERATE deletions that empty an entire free class (worst profiles all contain a 0) —
a finite-size artifact impossible for m ≥ 4(r_W+4)-ish since every class retains
m/r_W − 4 → ∞ members; restricted to profiles with min ≥ 2 the deviation is already
≤ 6×10⁻³ at m = 14. The uniformity-in-shift claim survives this scrutiny: the κ_W^m
bound's constant absorbs the profile offset (κ^{m−16} form), it does not fail.

---

## §4. CONSTANT CONSISTENCY: M_W = (1/(64 r_W⁴))Σ_{quadruples}s_W = lim (1/(16m⁴))Σ_{Q_m}σ_W(h_Q) — **PROVED + measured**

Verified chain: (a) labeled-to-ordered: Σ_{Q_m}σ_W = (1/4)Σ_{labeled distinct 4-tuples}σ_W
(each ordered (A,B) has 2!·2! = 4 labelings — the 1/4 is the ordered-to-unordered factor
WITHIN A and B, not between them; Q_m itself stays ordered in (A,B), |Q_m| ≍ m⁴/4). ✓
(b) "equidistribution of exponent residues mod r_W" is nothing deeper than counting:
class r contains M_r = m/r_W + O(1) exponents of [1,m], so the labeled sum over a fixed
residue quadruple carries weight (m/r_W)⁴(1+O(1/m)) (falling factorials for repeated
classes — an O(m³) correction). ✓ (c) h mod W is class-determined (§1-ii-a), so
Σ_{labeled}σ_W = (m/r_W)⁴Σ_{i,i′,j,j′ mod r_W}s_W(2^j+2^{j′}−2^i−2^{i′}) + O_W(m³), and
(1/16)Σ_{Q_m}σ_W = M_W m⁴ + O_W(m³) with exactly the digest's M_W. Note h = 0 never
occurs in Q_m (binary uniqueness), but residue quadruples with h ≡ 0 mod W do and are
correctly retained in the limit formula (s_W(0 mod W) = W/φ(W), bounded). ✓
NUMERICS: M_15 = 1065/65536 = 0.01625061…, and (1/(16m⁴))Σ_{Q_m}σ_15/M_15 =
0.4956 / 0.6157 / 0.9383 / 0.9937 / 0.99937 at m = 10 / 14 / 100 / 1000 / 10000, with
(1−ratio)·m → 6.31 — an exact O(1/m) approach, precisely the predicted O_W(m³)/m⁴. The
m ≤ 14 values LOOK far from 1 only because |Q_m|/(m⁴/4) = (1−1/m)(1−2/m)(1−3/m) is still
0.62 at m = 14 — the deficit is the pair-counting polynomial, not a constant mismatch. ✓

---

## §5. THE Q|2W CHECK (U5(d) erratum-catch): **all three routes UNAFFECTED — confirmed; no factor-2 error found in the batch-3 records**

The hazard: fixed-W major-arc computations restricted to ODD denominators q | W lose
exactly half the scalar main term, because every shift h_Q is EVEN (exponents ≥ 1 — the
pinned bit 0 of ι_d), the universe is odd integers, and the 2-adic singular factor for
even shifts is c₂(h)·(2-power normalization) = a global factor 2 carried by the even
denominators q | 2W \ {odd} (equivalently, by P(θ+1/2) = −P(θ) on odd support [93m37]:
|P|² is 1/2-periodic, so the arc family at a/q, q odd, tiles only half the mass).
Route-by-route determination:
- ROUTE 1: never touches arcs. The 2-adic bookkeeping is PRE-PAID in the setup: ι ranges
  over odds only, and ν = (log ι)/2 carries the 1/2 that converts prime density among
  odds (2/log) to mean 1. The per-shift constant σ_W(h) is an ODD-PRIME Euler product by
  construction; no p = 2 factor belongs in it, and none was inserted. UNAFFECTED. ✓
- ROUTE 2: evaluated at q | 2W INCLUDING even q (verified legal in §2 — h even makes
  e(ha/2) ≡ 1 coherent, and q = 2q′ reduces to the odd modulus q′ via h/2). The recorded
  arc assembly (U3(a) "denominators q | 2W"; U4(e) joint modulus Q = 2^R·W with
  W/(Qφ(W)) = 1/(2φ(Q)) exact) had the even denominators IN from the start. UNAFFECTED,
  and no repair needed. ✓
- ROUTE 3: pure census on the cube — no arcs exist in the argument. UNAFFECTED. ✓
- BATCH-3 RECORD SWEEP for the factor-2 error: U3(a) constants (all four =
  ρ_I(h)·M_W(h)) are stated on q | 2W arcs — correctly normalized, and in any case the
  g = ν−β cancellation consumes only the EQUALITY of the four constants, which a global
  factor would not disturb; U3(b) dyadic spine is denominator-2^r work where the parity
  bookkeeping is explicit; U4(e)'s four-constant cancellation M_W−M_W−M_W+M_W = 0 is
  normalization-independent. NO recorded batch-3 constant carries the error. The catch
  REMAINS A LIVE RIDER for future arc-side work: any fixed-W arc computation that
  enumerates odd q only must be flagged (recommended rider name: **Q2W-RIDER**, per
  [94m28]). Registered here for the bank.

---

## §6. NUMERIC CERTIFICATE — u5_census_check.py (scratchpad), all asserts PASS

W = 15 (r_W = 4, B_W = 15/8), m = 10..14 full enumeration (2^m strings × exact
class-quadruple sums), d = m+2, primality by sieve to 2^16; exact rationals wherever no ν.
1. σ_W = Wρ_W/φ(W)² on h ∈ [−40,40]: PASS. h_{A,B} mod 15 class-determined + h always
   even, over all Q_m at m = 14: PASS (the four-endpoint lemma's key point, exact).
2. REVERSAL BIJECTION: brute-force [νβ] vs [βν] at m = 10: equal to 3×10⁻¹⁴ (relative) —
   the exact-identity claim of §1. PASS. Class-trick [νβ] = brute-force [νβ]: PASS.
3. FOUR-ENDPOINT AVERAGING, direct: max_x|masked − unmasked/16| / m^{15/4} = 0.008–0.010
   (m = 10..14) — comfortably inside the lemma bound. Honest caveat: at these m every
   string is "typical" (max class deviation 2 < m^{3/4}), so the typicality THRESHOLD is
   not stress-tested — but the lemma is a finite Hoeffding statement (PROVED §1); what
   the numerics test is the class mechanism and the 1/16, which is the glued part.
4. PER-SHIFT CENSUS (Route 3): max|16cylββ/σ_W − 1| = 1.6e−3 / 1.0e−4 / 6e−6 at
   m = 20/24/28 — geometric at the exact predicted rate (§3); toy-m plateau diagnosed as
   degenerate free-class profiles (worst profiles all contain an emptied class).
5. FULL SUMS vs D := (1/16)Σ_{Q_m}σ_15: [ββ]/D = 1.030/0.994/0.998/0.998/1.003 and
   [νβ]/D = 1.042/0.985/0.997/0.990/1.001 (m = 10..14). Factored diagnostics: the
   AP-equidistribution step B/(ν̄D) = 1.0002/1.0000/1.0000/1.0000/0.9999 (essentially
   exact already — the mod-15 prime bias at 2^{16} is negligible against T's near-
   constancy on reduced classes), averaging step A/B = 1.044→1.005, ν̄ = 0.997–1.000.
   All drift shrinks with m; no constant-level offset (a 2× or 16/15-type error would be
   flagrant at this precision).
6. [ββ] COMPUTED TWO EXACT WAYS (per-x class trick vs per-shift cylinder DP): equal as
   RATIONALS at every m — PASS (this doubles as an internal Route-1-vs-Route-3
   consistency proof at finite m).
7. M_W: residue-quadruple formula vs (1/(16m⁴))Σσ: §4 table, O(1/m) approach. PASS.
8. Layer illustration: [ββ]_{K_m}/[ββ] = 0.71–0.91 at m = 10..14 (toy-scale layer mass;
   the removal argument itself is §1-iii, analytic).

---

## §7. VERDICT

**BANK the consequence of record as stated in U5(b)/§123:**
  **D₂(d,W) = [masked νν] − M_W·m⁴ + o_W(m⁴) for every fixed odd squarefree W, with
  M_W = (1/(64 r_W⁴))Σ_{i,i′,j,j′ mod r_W} s_W(2^j+2^{j′}−2^i−2^{i′}) — UNCONDITIONAL.**
Grades: Route 1 PROVED (inputs: fixed-modulus PNT-APs, Kátai variance — both CITED-
classical, both consumed AFTER endpoint elimination; rider-safe order of operations
verified); Route 3 PROVED (elementary census; κ_W^m measured); Route 2 PROVED-in-
structure/CONSISTENT (digest-level; confirming route only — the bank does not lean on
it); constants consistent three ways and against exact numerics; [βν] = [νβ] upgraded to
an EXACT identity. The q|2W hazard: no exposure in the three routes, no error in the
batch-3 records, Q2W-RIDER registered for future arc-side consumption. Cross-references,
not re-audited here per scope: ternary lift + carry refutation (batch3-lift-audit, in
flight); Lemma PP + QF-floor ⟹ Lemma R assembly and the Romanoff W(M) floor (frontier
packaging, outside AUDIT A). With this bank, Lemma R's critical content is confirmed to
be PURELY the masked prime-prime term — the cross and model fronts are CLOSED. Dial
untouched by construction (dial-free front). Vault only.
