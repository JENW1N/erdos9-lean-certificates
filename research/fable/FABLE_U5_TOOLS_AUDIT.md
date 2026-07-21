# FABLE_U5_TOOLS_AUDIT — Audit C of the U5 digest: moments, multitorus, carry expansion, walls
(2026-07-21. Auditor window, fresh code + fresh proofs per §94 discipline. Scope: §123/U5
items (1)–(5) of the audit-C spec. The ternary lift + carry refutation are under the
separate batch3-lift-audit and are only cross-referenced here. Numerics:
/private/tmp/claude-501/-Users-john-arc/b3ba2db7-c59e-4af1-861e-81f8e4888f7c/scratchpad/u5_carry_expansion.py
(+ u5_run.log). Vault only, MV-9.)

## VERDICT SUMMARY
- C1 all-moment bounds: **PROVED** (complete certified proof below; the two windows'
  versions reconcile, 8^k k! m^k is the sharper and implies (8km)^k). Sub-Gaussian level
  sets with c₀ = log2/32 at λ² ≥ 64: **PROVED**.
- C2 multitorus: I₀ identity/tails/E₂ bound/level sets: **PROVED** (one caveat: L ≤ m
  needed, c = 1/2). Parseval + Σ|g|² ≪_W 2^m·m: **PROVED**. The mask-automatic exact
  m-torus identity: **PROVED** (2 lines, reconstructed). Thm 4.7 assembly: **PROVED as
  reconstructed** (verbatim window statement not re-readable). L2 ⟹ D₂ = o_W(m⁴) every
  fixed W, with banked D₁ + diagonal: **PROVED assembly** (one normalization flag). L2
  itself: GAP (the frontier, as intended). "Stronger than Lemma R": CONFIRMED.
- C3 base-B coding: inequality ⟺ B ≥ 3: **PROVED** (both index conventions; B = 2
  fails, consistent with W13/CARRY). B = 3 two-variable integral = the batch-3 lift:
  cross-reference only (separate audit).
- C4 balanced carry expansion: automaton **PROVED and SHARPENED (|t| ≤ 1, not just
  ≤ 2)**; certified **COMPLETE** numerically (exact DP-vs-brute agreement on all 6210
  labels, m = 10–12). P/M expansions, balance ⟹ (r+2)-exchange, (r+1)² count for
  separated labels, 53/432, 53/1728, ratio 53/27: **PROVED** (asymptotic, density-one
  labels). Constants reconciled — ONE TABLE OF RECORD below. Finding: 93m37's "first
  rung (1/256+o(1))m⁴" is the SINGLE-CONSTRUCTION count; the complete first rung is
  (1/64+o(1))m⁴ (numerics already exceed 1/256 at m = 10 and rise). Three additional
  vanishing-density alias sectors identified (collision, degenerate-shift, interaction).
- C5 walls: both failure displays re-derived exactly; **PROVED (display-level)**;
  names **W14-RESTRICTION** and **W15-SPINE-POINTWISE** proposed (numbering after
  W12/AB §118, W13/CARRY candidate §121).

---

## C1. ALL-MOMENT BOUNDS ∫|F|^{2k} ≤ 8^k k! m^k ≤ (8km)^k  — PROVED (certified proof)

F(θ) = Σ_{a=0}^{m−1} e(2^aθ); ∫₀¹|F|^{2k} = #{(a⃗,b⃗) ∈ [0,m)^{2k} ordered, Σ2^{a_i} =
Σ2^{b_j}}.

**Step 1 (merging-to-binary).** Let R_k(t) = # multisets M of k powers of 2 with sum t,
and s = s(t) the binary digit sum. If M has two equal elements 2^a, merging them to
2^{a+1} gives a multiset of size k−1 with the same sum; a multiset with all-distinct
powers is the binary expansion of t (uniqueness), so s ≤ k or R_k(t) = 0, and every M
reduces to the binary expansion by finitely many merges.

**Step 2 (plane-forest encoding, count < 8^k).** A split-forest for t with k leaves:
attach to each 1-bit p_i of t a full binary tree T_i (each internal node has exactly two
children); a leaf of T_i at depth δ carries the power 2^{p_i−δ}. Claim: every M with sum
t is the leaf multiset of some split-forest — induction on k−s: k = s gives M = binary
expansion (trivial forest); otherwise merge two equal leaves 2^a of M, obtain a forest
for M′ by induction, and re-expand its leaf 2^{a+1} into a node with two 2^a children.
Hence R_k(t) ≤ #split-forests = Σ_{j₁+…+j_s = k, j_i ≥ 1} Π_i Cat(j_i−1)
≤ 4^{k−s}·C(k−1, s−1) ≤ 4^{k−1}·2^{k−1} = 8^{k−1} < 8^k.
(Cat(n) ≤ 4^n; the depth restriction δ ≤ p_i only shrinks the count.)

**Step 3 (leaf labels ≤ k!).** # ordered b⃗ with sum t ≤ k!·R_k(t) ≤ k!·8^{k−1}. With
m^k choices of a⃗: ∫|F|^{2k} ≤ 8^{k−1} k! m^k ≤ **8^k k! m^k** [93m37's version]
≤ **(8km)^k** [94m28's version, via k! ≤ k^k]. Both windows RECONCILED; 93m37's is
sharper; both certified. Numerics (script, k ≤ 5, m = 10 and 13): all bounds hold with
large slack; exact checks ∫|F|² = m, ∫|F|⁴ = 2m²−m reproduced (10, 190; 13, 325).

**Sub-Gaussian level sets — PROVED.** For λ² ≥ 64 take k = ⌊λ²/32⌋ ≥ 2: Markov gives
meas{|F| > λ√m} ≤ (8km)^k/(λ√m)^{2k} = (8k/λ²)^k ≤ 4^{−k} ≤ 4·2^{−λ²/16} ≤ 2^{−λ²/32}
(last step ⟺ λ² ≥ 64). So meas{|F| > λ√m} ≤ e^{−c₀λ²}, **c₀ = log2/32**, exactly as
displayed. (The sharper moment version would improve c₀; not needed.)

## C2. MULTITORUS MACHINERY [94m28] — verified

**MGF identity + Bessel bound — PROVED.** With S_m(z) = Σ_{a=1}^m e(z_a) on T^m,
independence gives ∫ e^{sℜS_m} dz = (∫₀¹e^{s cos 2πt}dt)^m = I₀(s)^m exactly; termwise
(s/2)^{2j}/(j!)² ≤ (s²/4)^j/j! gives I₀(s) ≤ e^{s²/4}.

**Haar tail — PROVED.** Chernoff at s = 2u/m: meas{ℜS_m ≥ u} ≤ e^{−su}I₀(s)^m ≤
e^{−u²/m}; z ↦ −z gives the lower tail, z ↦ z + 1/4·1 rotates S by i so ℑS ~ ℜS; the
split |S| ≥ t ⟹ |ℜS| ≥ t/√2 or |ℑS| ≥ t/√2 yields **meas{|S_m| ≥ t} ≤ 4e^{−t²/2m}** ✓.

**E₂ bound — PROVED** (with E₂,m = Σ_{a<b}e(z_a+z_b)): E₂ = (S_m² − Σ_a e(2z_a))/2 ⟹
|E₂,m| ≤ (|S_m|² + m)/2 ✓. Level set: if |E₂|² > m³/L then |S|² > 2m^{3/2}/√L − m ≥
m^{3/2}/√L **provided L ≤ m**, so meas{|E₂,m|² > m³/L} ≤ 4e^{−(1/2)√(m/L)} — the display
holds with c = 1/2 and the (harmless, previously implicit) constraint L ≤ m; take
L → ∞, L ≤ m (e.g. L = log m). CAVEAT RECORDED, not a defect.

**Parseval + coefficient mass — PROVED.** Q_{g,K}(z) = Σ_{x∈K} g(x)e(Σ_a x_a z_a) has
0/1 frequency vectors, so ∫_{T^m}|Q_{g,K}|² = Σ_{x∈K}|g(x)|² ≤ Σ_x|g(x)|². And
Σν² ≤ (m log 2 + O(1))²/4 · #{primes} ≪ 2^m m (Chebyshev only), Σβ² ≤ (W/φ(W))²2^m,
so Σ|g|² ≪_W 2^m·m ✓.

**The mask-automatic exact identity — PROVED (2 lines).** For disjoint A, B:
∫_{T^m}|Q(z)|² e(Σ_{a∈A}z_a − Σ_{b∈B}z_b) dz = Σ_{x,y∈K} g(x)ḡ(y)·1{x−y = 1_A−1_B
coordinatewise}, and coordinatewise x_a − y_a = 1 with x,y ∈ {0,1} forces x_a = 1,
y_a = 0 (resp. on B) — **the bit mask is automatic on T^m; there are no carries because
each coordinate is its own frequency.** This is the exact cube-side counterpoint to the
scalar W13/CARRY refutation. Summing over Q_m and expanding |E₂,m(z)|² =
[Q_m-kernel] + [|A∩B| = 1 kernel] + C(m,2):
  Σ_{Q_m}(masked two-exchange corr.) = ∫|Q|²|E₂|² − [D₁-type] − C(m,2)Σ_{x∈K}|g|².

**Theorem 4.7 (o_W(2^m m⁴) outside H_m(L)) — PROVED as reconstructed:**
∫_{H_m(L)^c}|Q|²|E₂|² ≤ (m³/L)·∫|Q|² ≪_W (m³/L)·2^m m = o_W(2^m m⁴) for L → ∞. Every
ingredient independently verified; I cannot re-read the window's verbatim statement, so
provenance is flagged, but the mathematics stands.

**Lemma L2 and the assembly — PROVED assembly, L2 = GAP.** L2 (as consumed):
∫_{H_m(L)}|Q_{g,K}|²|E₂,m|²dz = o_W(2^m m⁴) for some admissible L → ∞, L ≤ m. Then
2^{−m}|D₂| ≤ 2^{−m}[Thm 4.7 term] + 2^{−m}[L2 term] + 2^{−m}|D₁-kernel term| +
2^{−m}C(m,2)Σ|g|² ≪_W o(m⁴) + o(m⁴) + m³·polylog (BANKED T1, §120) + m³ ⟹
**D₂(d,W) = o_W(m⁴) for every fixed W**. One flag for the mission prompt: the
|A∩B| = 1 kernel carries its exchange multiplicity (~m per shift, §117/§122 census);
T1's m³ already includes the m-weight ("weight m × m² pairs"), but the two
normalizations must be matched line-by-line when L2 is spec'd — one-line check, not a
gap. "STRONGER than Lemma R": confirmed — R consumes exactly the fixed-W conclusion
(via U5(b)'s D₂ = maskedνν − M_W m⁴ + o_W(m⁴) reduction, under separate audit item),
and L2 delivers it for EVERY fixed W with no prime input beyond banked D₁.

## C3. BASE-B CODING — PROVED

For j ≥ 1: 2Σ_{a=1}^{j−1}B^a = 2(B^j−B)/(B−1) < B^j ⟺ 3B^{j−1} − 2 < B^j (j ≥ 2)
⟺ B ≥ 3 (at B = 3: 3^j − 2 < 3^j ✓; B ≥ 3: 3B^{j−1} ≤ B^j ✓; B = 2: 3·2^{j−1}−2 ≥ 2^j
for j ≥ 2 ✗). The a = 0 variant needed when c₀ ≠ 0: 2(B^j−1)/(B−1) < B^j ⟺ 3 − 2B^{−j}
< B ⟺ B ≥ 3 likewise (B = 2 fails for all j ≥ 1). Either way: at coefficient height 2,
the largest nonzero index dominates ⟺ **B ≥ 3; base 2 fails exactly** — the algebraic
root of W13/CARRY. U2's "3^k − 3" display is the a ≥ 1 variant (fine there; the a ≥ 0
variant covers c₀ ≠ 0 and also works). The two-variable (θ,φ) integral at B = 3 is
identically the batch-3 ternary lift object — equivalence is definitional
(J₃, T_A phases coincide); the lift identity itself is under batch3-lift-audit, not
re-audited here.

## C4. BALANCED CARRY EXPANSION [93m37/90m42] — verified, sharpened, constants reconciled

**Carry automaton — PROVED + SHARPENED.** Σ_a c_a 2^a = 0, c ∈ [−2,2]^m ⟺ the partial
sums P_j = Σ_{i≤j}c_i2^i satisfy 2^{j+1} | P_j (since P_j ≡ −Σ_{i>j}c_i2^i), and
t_j := P_j/2^{j+1} gives c_j = 2t_j − t_{j−1} with t_{−1} = t_{m−1} = 0. Moreover
**|t_j| ≤ 1 always** (t_j = 2 forces c_j = 4 − t_{j−1} > 2 back to the start —
impossible), sharper than the displayed |t| ≤ 2. Numerics: all alias pairs at
m = 10, 11 pass divisibility and max|t| = 1.

**Completeness certificate (new, this audit).** The automaton yields an exact per-label
transfer-matrix enumeration (state t_{j−1} ∈ {−1,0,1}; d_j := c_j + 1_A − 1_B =
x_j − y_j must lie in {−1,0,1}; d_j = 0 ⟹ free bit ×2; balance Σd_j = 0). This DP
reproduces the brute-force per-label same-layer pair counts **exactly, in every Hamming
class, for all 1260 + 1980 + 2970 labels at m = 10, 11, 12** — the run-decomposition
model of aliases is COMPLETE.

**P/M interval expansions + balance ⟹ (r+2)-exchange — PROVED.** Runs of t = −1 must
start at an element of A (c = −2 legal only there), runs of t = +1 at an element of B;
a minus-run of length ℓ at a realizes −2^a = −2^{a+ℓ} + Σ_{i=a}^{a+ℓ−1}2^i (M_a), a
plus-run +2^b = +2^{b+ℓ} − Σ_{i=b}^{b+ℓ−1}2^i (P_b); run of length ℓ contributes ℓ+1
differing bits and up/down surplus ℓ vs the genuine single move. Balance (same layer)
⟺ Σ_A ℓ = Σ_B ℓ = r ⟹ Hamming = 4 + 2r, i.e. an **(r+2)-exchange** ✓. For labels
whose four endpoints are pairwise separated by > r+1 with headroom (density 1 for fixed
r), runs cannot touch other mask elements and the configuration count is ordered
(ℓ₁,ℓ₂) ≥ 0 on each side: **(r+1)² configurations, each fixing 2r+4 bits ⟹ per-label
mass (r+1)²·2^{−2r−4}** ✓.

**Generating function arithmetic — PROVED.** Σ_{r≥0}(r+1)²x^r = (1+x)/(1−x)³; at
x = 1/4: 80/27; Σ_{r≥1}(r+1)²2^{−2r−4} = (1/16)(80/27 − 1) = **53/432**; label density
|Q_m|/m⁴ = m(m−1)(m−2)(m−3)/(4m⁴) → **1/4** ⟹ labelled alias mass (53/1728)m⁴; genuine
per-label 2^{−4} ⟹ (1/64)m⁴; ratio (53/1728)/(1/64) = 1728/64 = 27 ⟹ **53/27** ✓ all
exact.

**Finite-m sectors found by enumeration (all vanishing label-density at fixed r):**
(i) COLLISION sector: same-layer Hamming-4 aliases = genuine exchanges of a different
label with the same integer shift (e.g. 2^5+2^2−2^4−2^1 = 2^4+2^3−2^2−2^1 = 18);
26–31% of alias mass at m = 10–13, decreasing — the batch-2 collision-sector closure
(§120 T2, banked) is what controls it asymptotically. (ii) DEGENERATE-SHIFT sector:
Hamming-2 aliases when h = 2^u − 2^v exactly (one-exchange realizations of a
two-exchange shift). (iii) INTERACTION sector: runs crossing or landing on other mask
elements (free bit there), e.g. m = 10, A = {0,2}, B = {4,7}: the fifth Hamming-6
pattern (+2,+3; −7,−8,+9; bit 4 free) beyond the four clean configs — requires a
bounded gap, hence vanishing density for fixed r. These explain ALL deviations of the
enumeration from the clean (r+1)² model (DP certifies nothing else exists).

**TABLE OF RECORD (ordered labels (A,B), |Q_m| = m(m−1)(m−2)(m−3)/4 ~ m⁴/4 throughout;
"per-label" = fraction of 2^m unrestricted; totals normalized 2^{−m}, leading order):**

| object | per-label | × labels → total | source claim | status |
|---|---|---|---|---|
| genuine two-exchange | 2^{−4} = 1/16 | (1/64)m⁴ | "genuine mass 1/64" | ✓ exact |
| rung r = 1 complete (4 configs) | 4·2^{−6} = 1/16 | **(1/64)m⁴** | — | PROVED; numerics 0.0041→0.0065 (m 10→13), rising past 1/256 |
| rung r = 1 single construction | 2^{−6} | (1/256)m⁴ | 93m37 "first rung (1/256+o(1))m⁴" | **RESOLVED: single-construction convention, NOT the full rung** |
| 69m Hamming-6 family (one config) | 2^{−6} = (1/4)·genuine | (1/256)m⁴ sharp | 69m claimed "≥ (1/1024+o(1))m⁴" | ✓ valid, conservative ×4 |
| 68m Hamming-8 family (one of 9 r=2 configs) | 2^{−8} | (1/1024)m⁴ | 68m "6·C(m−4,4)·2^{m−8} ⟹ ≥ m⁴/1024" | ✓ exact (6·C(m−4,4) = all separated labels) |
| rung r = 2 complete | 9·2^{−8} | (9/1024)m⁴ | — | PROVED (separated labels) |
| all rungs r ≥ 1 | 53/432 | **(53/1728)m⁴ = (53/27)×genuine** | U5(a) | ✓ PROVED asymptotic; the "≥" in U5(a) correct (sectors i–iii add mass) |
| constant-field unrestricted surrogate | ~2^m per label (2^m−|h| linear; 2^m exact circular) | 16 × genuine | U5(a) "= 16× exactly (unrestricted)" | ✓ exact in the circular convention; linear = 16(1−o(1)), numerics 11.8→12.4 rising |

Resolution of the constants tangle: **every discrepancy is convention (single
construction vs complete rung), none is an error in a banked object.** The one
correction of record: 93m37's "first rung" figure must be read per-construction; the
complete first rung is (1/64)m⁴ — equal to the entire genuine mass, which is the
sharpest way to state that the surrogate is majority-alias at labelled level ((53/27)×
overall). Not asserted for signed/weighted sums (U5's caveat stands).

## C5. WALLS — both displays re-derived exactly; PROVED (display-level); names proposed

**W14-RESTRICTION (Green–Tao restriction route dies).** Hölder: ∫|P|²|G|² ≤
‖P‖_p²‖G‖_r² with r = 2p/(p−2) ✓. ‖G‖_r ≤ ‖G‖₂^{2/r}‖G‖_∞^{1−2/r} ≤ (m²/2)^{... } =
O(m^{2−2/r}) = O(m^{1+2/p}) ✓. Restriction/majorant: ‖P‖_p ≪ X^{1−1/p} (p > 2 fixed).
Chain total: X^{2−2/p}m^{2+4/p}; against the critical scale Xm⁴ the overshoot is
X^{2−2/p}m^{2+4/p}/(Xm⁴) = X^{1−2/p}m^{4/p−2} = **(X/m²)^{1−2/p}** — the bookkeeping is
EXACT as displayed, and → ∞ for every fixed p > 2 since X = 2^m ≫ m². p ↓ 2: closing
needs 1−2/p ≪ 1/m i.e. p − 2 ≪ 1/m, outside fixed-p restriction theory (and the
majorant constant degenerates as p → 2) — the route cannot close even with uniform-in-p
constants down to any fixed p. PROVED failure display of this chain; wall name
**W14-RESTRICTION**.

**W15-SPINE-POINTWISE (dyadic q-cancellation).** Spine level q = 2^r, ≍ q odd
numerators, arc radius ≍ 1/X: measure ≍ q/X ✓. Pointwise Vaughan on the arcs:
sup|P|² ≍ (X/√q)²(log X)⁸ = X²/q·(log X)⁸ (the X/√q regime; larger q is no better) ✓.
|G|² ≤ m⁴ trivially. Product: (q/X)·(X²/q)(log X)⁸·m⁴ = **Xm⁴(log X)⁸ — q cancels
identically, uniform in q**, per level, before summing the ~m levels. The direct
measure × sup² insertion therefore stops at (log)⁸ ABOVE critical scale and cannot close
any single spine level. PROVED failure display; wall name **W15-SPINE-POINTWISE**.
(Consistent with, and the motivation for, the narrow-radius power-saving spine closure
of U5(c), which is a different chain.)

## CLOSING NOTES
- Bank-candidate additions from this audit: the |t| ≤ 1 sharpening + DP transfer-matrix
  enumeration of aliases (exact, per label — reusable for any future alias bookkeeping);
  the certified moment proof (Steps 1–3); the L ≤ m caveat on H_m(L).
- Nothing audited here moves the dial; Lemma R remains OPEN; the frontier
  (masked-PP ⟺ E ⟺ LIFT-HARD ⟺ L2 ⟺ Lemma 9.1) is unchanged, with L2's assembly now
  independently certified on the cube side.
- §94 discipline: all identities re-derived from scratch; no window code reused; the
  single unverifiable item (verbatim text of Thm 4.7/L2) is flagged above.
