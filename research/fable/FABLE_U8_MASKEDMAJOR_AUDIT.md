# FABLE_U8_MASKEDMAJOR_AUDIT — Audit A: the masked major-arc closure + R-minor equivalence
(2026-07-21. Subject: U8(a), 93m35 window, FABLE_BATCH3_TRIAGE.md; MATH_NOTES §126.
Grading per §94 discipline: PROVED / CITED / CONDITIONAL / GAP / REFUTED. Banked items
cross-referenced, not re-audited: U5 cross/model closure ×2 routes, four-endpoint
averaging lemma (FEA), DMR/Kátai κ-layer removal, Selberg fixed-modulus PNT-APs (U3a).
Numerics: FABLE_U8_MASKEDMAJOR_AUDIT_check.py, all asserts pass.)

## VERDICT (summary)
**ACCEPTED WITH TWO BOOKKEEPING REPAIRS (both standard, both verified here): the
reduction D₂(d,W) = P_m(T ∖ M_m(W)) + o_W(m⁴) and Prop 6.7 (R-minor ⟺ Lemma R) are
PROVED modulo the banked ledger {FEA, κ-layer removal, U5 cross/model closure, Selberg
fixed-W} — i.e. they become the REDUCTION OF RECORD the moment the u5 audit clears its
queue (nothing in this window adds a new unproved analytic input).** The DMR layer-swap
caveat (Prop 4.6) is CONFIRMED and registered as a standing constraint. One robustness
UPGRADE found: no lower bound on η₀ is needed (the window's T ≤ m^{1/8} cap suggests
one; the diagonalization below removes it).

---

## §1. Checkpoint (1): odd-lattice normalization + the P_m(T) identity — PROVED

Setup verified: ι_d(x) = 2^{d−1} + 1 + Σ_{a=1}^m x_a 2^a is a BIJECTION from {0,1}^m
onto the odd integers of (2^{d−1}, 2^d) with leading bit set (checked exhaustively
m = 5,6,7). All shifts h_{A,B} = Σ_B 2^b − Σ_A 2^a are even and nonzero on Q_m
(positions ≥ 1; h = 0 impossible by binary uniqueness for disjoint {a,a'} ≠ {b,b'}), so
κ_m = (ι−1)/2 and t_{A,B} = h/2 are integers; κ ranges bijectively over an interval I of
length N = 2^m. The exchange never touches bit 0 or bit d−1, so ι(x) + h stays in the
block whenever x is masked.

**The no-alias mechanism (the heart, and it is sound):** for x masked by (A,B)
(x ≡ 1 on A, 0 on B), ι^{−1}(ι(x) + h_{A,B}) = x − 1_A + 1_B EXACTLY — subtracting 2^a
where the bit is 1 and adding 2^b where the bit is 0 generates no carries. Verified
exhaustively (m = 5,6,7: all labels × all masked x; 60/360/1680 pairs). Route-I's
carry disease came from constraining only the DIFFERENCE of two free variables; here x
is fixed and masked, so the integer shift IS the Boolean exchange. Consequently, with
  B_m(θ) = Σ_Q e(t_Q θ) Σ_{x ∈ K_m, masked(Q)} ν(x) e(κ(x)θ),
  A_m(θ) = Σ_{y ∈ K_m} ν(y) e(κ(y)θ),
the coefficient matching in ∫₀¹ B_m \overline{A_m} dθ picks out y = x − 1_A + 1_B (both
endpoints in K_m automatically — the |A| = |B| = 2 exchange is LAYER-PRESERVING, so no
edge mismatch is even possible), giving
  P_m := N^{−1} ∫_T B_m \overline{A_m} = 2^{−m} Σ_Q Σ_{x masked, K_m} ν(x)ν(x_ex)
EXACTLY, and P_m(S) := N^{−1}∫_S B_m\overline{A_m} is additive: P_m(T) = P_m(M) +
P_m(T∖M). Identity verified numerically with arbitrary weights (m = 6, random ν,
integer arithmetic, exact equality). **Grade: PROVED.**

κ-normalization consistency with the q | 2W erratum catch (U5(d)): an ι-side arc at
a/(2q) satisfies e(ιθ) = e(a/(2q))·e(κ a/q), i.e. the ι-side EVEN-denominator arcs ARE
the κ-side arcs at odd q | W. The κ-lattice automatically carries the full arc system;
no half-main-term loss is possible in this normalization. All h even ⟹ c₂(h) = 1
uniformly, pre-absorbed by t = h/2 and by ν = (log ι)/2 having cube-mean 1
(Σν = ½(θ(2^d) − θ(2^{d−1})) ~ 2^{d−2} = N). Consistent. ✓

## §2. Checkpoint (2): the slow scale T_{m,W} — PROVED (with a robustness upgrade)

The three defining conditions: (i) T → ∞ (needed for J(T) → 1 and for m⁴/T = o(m⁴));
(ii) T·τ_m → 0 (kills the layer-replacement cross term); (iii) ε_{m,W}·T² → 0 (kills
the Selberg replacement error), where τ_m = m^{−κ} (any fixed 0 < κ < 2η₀, from banked
κ-layer removal) and ε_{m,W} → 0 at fixed W (Selberg elementary, fixed modulus — rate
unknown, none needed).

**Simultaneous satisfiability — verified by explicit diagonalization:**
  T_{m,W} := min( m^{1/8}, ε_{m,W}^{−1/3}, τ_m^{−1/2} ).
Then T → ∞ (min of three sequences each → ∞); T·τ_m ≤ τ_m^{1/2} → 0; ε T² ≤ ε^{1/3} → 0.
This is the standard diagonalization over Selberg errors and it closes. **Note the
upgrade: with the τ^{−1/2} branch, NO lower bound on η₀ (equivalently on κ) is needed** —
the naive reading "T ≍ m^{1/8} requires κ > 1/8, i.e. η₀ > 1/16" is avoidable; the
m^{1/8} cap survives only as a convenience ceiling for the phase-error term m⁴T2^{−L}.
Any η₀ ∈ (0, 0.17] works. **Grade: PROVED.**

## §3. Checkpoint (3): the pointwise masked factorization on a fixed arc — PROVED
## (modulo banked FEA), all four error sources verified

Reorder B_m(θ) = Σ_x ν(x)e(κ(x)θ)·[Σ_Q M_Q(x)e(t_Q θ)] and set θ = a/q + β, q | W
(κ-side), |β| ≤ T/N. The four mechanisms, each matching one claimed error term:

(E1) **Phase error, m⁴T2^{−L}:** after top-L deletion, |t_Q| ≤ 2^{m−L+1} and
|e(t_Qβ) − 1| ≤ 2π|t_Q||β| ≤ 4πT·2^{−L}, uniformly per label. Σ_Q sup|A^{(Q)}| ≤
Σ_x ν(x)·#{Q: x ∈ cyl_Q} ≪ Nm⁴ ⟹ pointwise cost ≪ Nm⁴T2^{−L}. ✓

(E2) **Top-L_{m,W} deletion, m³L_{m,W}:** labels with an endpoint in the top L
positions number O(Lm³). AUDIT REPAIR A2 (needed — verified sound): do NOT bound a
single masked cylinder's ν-mass (prime mass in a digit cylinder is NOT available
without equidistribution input); instead double-count:
Σ_{deleted Q} (ν-mass of cyl_Q) = Σ_x ν(x)·#{deleted Q: x ∈ cyl_Q} ≤ Σ_x ν(x)·O(Lm³)
= O(N·Lm³). Same device caps Σ_Q sup|A^{(Q)}| ≤ N·O(m⁴) in (E1). Any L with
ω(log m) ≤ L ≤ o(m/log m) works (e.g. L = ⌈log²m⌉); the digest leaves L unspecified —
robust, but the choice should be pinned in the writeup. ✓

(E3) **Four-endpoint averaging at the rational, m^{15/4}:** for typical x,
Σ_Q M_Q(x) e(t_Q a/q) = (1/16)H_m(a/q) + O_W(m^{15/4}), H_m(a/q) := Σ_Q e(t_Q a/q).
CONSISTENCY WITH U5 ROUTE 1 CONFIRMED: the phase Φ_Q = e(t_Q a/q) is a bounded function
of h_Q mod 2q, hence of the four endpoint residues mod r_q = ord_q(2) | r_W (2̄ exists,
q odd) — the U5 lemma's class-function hypothesis, in the SPECIAL CASE of no x-dependent
offset (strictly easier than the banked Φ(c(x) + h) form). Same m^{15/4} = m⁴·m^{−1/4}
(McDiarmid m^{3/4}-typicality) scale. Uniform over the ≤ Σ_{q|W}φ(q) = W rationals
(finitely many at fixed W, constants into O_W). Applied under Σ_x ν(x)·(…): cost
N·O_W(m^{15/4}). **CONDITIONAL on FEA (banked, u5 queue) — otherwise PROVED.** ✓

(E4) **Atypical strings, m⁵e^{−c√m}:** #atypical ≤ Ne^{−c√m} (McDiarmid count bound —
no prime-typicality input needed, since atyp ∩ primes ⊆ atyp), each contributing
≤ m⁴ labels × ν ≤ m ⟹ N·m⁵e^{−c√m}. The m⁵ (not m⁴) is exactly the free ν ≤ m. ✓

Restoring atypical x into A_m costs another Ne^{−c√m}·m, absorbed. Hence on every arc:
  B_m(a/q+β) = (1/16)H_m(a/q)·A_m(a/q+β) + E,
  |E| ≪_W N(m^{15/4} + m³L_{m,W} + m⁴T2^{−L} + m⁵e^{−c√m}),
uniformly over M_m(W). **Grade: PROVED mod banked FEA; error ledger exactly as claimed.**

## §4. Checkpoint (4): major-arc integral assembly — PROVED, with REPAIR A1
## (the per-arc L¹ bound is load-bearing; naive Cauchy–Schwarz FAILS)

**REPAIR A1 (the audit's main finding).** The error term must be integrated as
N^{−1}·sup_M|E|·∫_M|A_m|, with the PER-ARC L¹ Dirichlet bound
  ∫_{|β|≤T/N}|D_N(β)|dβ ≪ 1 + log T  (⟹ ∫_M|A| ≪_W log T + ε_{m,W}T² ≪_W log m).
Then N^{−1}∫_M|E||A| ≪_W (m^{15/4} + m³L + m⁴T2^{−L} + m⁵e^{−c√m})·log m = o(m⁴). ✓
A global Cauchy–Schwarz instead gives N^{−1}·sup|E|·√(meas(M)·Σν²) ≍ m^{15/4}·√(WTm)
= m^{17/4}√(WT) — EXCEEDS m⁴. The closure is TRUE but only through the L¹ route (or an
L²(arc) treatment of E against the main term); the digest is too compressed to certify
which the window used — the writeup of record must use A1.

**|A_m|² replacement (κ-layer tails):** sup_θ|A_all − A_m| ≤ Σ_{x∉K_m}ν(x) ≤ Nτ_m is
the banked ONE-prime DMR tail (legitimate; no prime-pair swap used). Cross-term
bookkeeping: ∫_M ||A_m|² − |A_all|²| ≤ sup|A_m − A_all|·∫_M(|A_m|+|A_all|) ≪
Nτ_m·O_W(log m), so the cost against (1/16)|H| ≤ m⁴/4 is ≪_W m⁴τ_m·log m — SHARPER
than the claimed m⁴·T·τ_m (both o(m⁴); the claimed form also verifies via the
meas(M) ≤ 2WT/N × sup² bookkeeping: ≪ m⁴·τ_m·T·W). Condition (ii) kills it either way. ✓

**Selberg replacement:** partial summation on ψ(y;q,c)-errors gives, on an arc,
|A_all − main| ≤ (1+T)ε_{m,W}N; integrated cost ≪_W m⁴(εT log T + ε²T³) → 0 ⟸ εT² → 0
(ε²T³ = (εT²)²/T). ✓

**Main term and the ā2̄ phase:** primes ι ≡ c (q) have κ ≡ (c−1)2̄ (q), so
A_main(a/q+β) = (μ(q)/φ(q))·e(−a2̄/q)·D_N(β) — an extra UNIMODULAR rational phase.
It cancels EXACTLY because B's factorization (1/16)H_m·A_m puts the SAME prime sum
(same phase) in both slots of B\overline{A}: |A_main|² = (μ²/φ²)|D_N|². This is
load-bearing: were the phases unequal, the numerator sum would produce a SHIFTED
Ramanujan sum c_q(t ± 2·2̄) and wreck the singular series. Verified structurally. ✓

**Plancherel/J(T):** N^{−1}∫_{|β|≤T/N}|D_N|² = J(T) = 1 − O(1/T). Numerically
(N = 4096): (1 − J)·T = 0.1001…0.1013 ≈ 1/π² — the clean Fejér tail. m⁴·O(1/T) = o(m⁴)
⟸ T → ∞. ✓

**Ramanujan assembly:** Σ_{a mod q}^* e(t_Q a/q) = c_q(t_Q), and
Σ_{q|W} μ²(q)c_q(t)/φ(q)² = Π_{p|W,p|t} p/(p−1) · Π_{p|W,p∤t} p(p−2)/(p−1)² = S_W(h)
(p odd: p | t ⟺ p | h, h = 2t). VERIFIED EXACTLY in rational arithmetic for
W = 7, 15, 105, all t ∈ [−40, 40]. Hence
  P_m(M_m(W)) = (1/16)·J(T)·Σ_Q S_W(h_Q) + o_W(m⁴) = (1/16)Σ_Q S_W(h_Q) + o_W(m⁴). ✓
**Grade: PROVED (with A1 as the assembly of record).**

## §5. Checkpoint (5) ★: the equivalence — PROVED mod banked U5; normalizations
## COMPATIBLE (verified numerically); Prop 6.7 limit order CORRECT

**Assembly.** U5 (banked, cross-referenced): D₂(d,W) = [masked νν] − M_W·m⁴ + o_W(m⁴).
§1 here: [masked νν] = P_m(T) exactly, in the SAME normalization — checked term by term:
(i) 2^{−m} prefactor: both sides ✓. (ii) Layers: the exchange preserves Hamming weight,
so "x ∈ K_m" = "both endpoints in K_m" — no mismatch is expressible ✓. (iii) Label
family: separated/disjoint (A,B); endpoint-cap conventions differ by O(m³) labels =
o(m⁴), normalization-insensitive ✓. (iv) Singular series: U5's s_W/M_W(h) forms and
this window's S_W(h) are the SAME Euler product (§4 Ramanujan check) ✓.
(v) **The constant bookkeeping (1/16 vs 1/64):** (1/16)Σ_Q S_W(h_Q) = M_W·m⁴ + o(m⁴)
with M_W = (1/64 r_W⁴)Σ_{i,i',j,j'} s_W(2^j+2^{j'}−2^i−2^{i'}): the 1/64 = (1/16)·(1/4)
(unordered label count |Q_m| = C(m,2)C(m−2,2) = m⁴/4·(1+O(1/m)) vs ordered class
4-tuples). VERIFIED NUMERICALLY: per-label average of S_W(h_Q) vs class average, W = 7,
m = 30/60/90: ratio 0.99722 / 0.99859 / 0.99906, i.e. (1 − ratio)·m ≈ 0.085 CONSTANT —
pure O(1/m) equidistribution error, exactly as required. ✓

Therefore D₂ = P_m(T) − M_W m⁴ + o_W(m⁴) = P_m(T) − P_m(M_m(W)) + o_W(m⁴)
= **P_m(T ∖ M_m(W)) + o_W(m⁴)** (additivity of P_m(·) is trivial for the integral). ✓

**Prop 6.7 (R-minor ⟺ Lemma R) — limit order verified.** At each FIXED ℓ:
|D₂(d,W_ℓ) − P_m(T∖M_m(W_ℓ))| = o_{W_ℓ}(m⁴), so dividing by the FIXED c_ℓ² > 0 and
taking limsup_m: limsup_m |D₂|/(c_ℓ²m⁴) = limsup_m |P_minor|/(c_ℓ²m⁴) — the
o_{W_ℓ}(m⁴) (W-dependent rate) dies under the INNER limsup_m, BEFORE ℓ → ∞. The outer
ℓ-limit then transfers each way; both directions symmetric ⟹ equivalence for the same
(W_ℓ, c_ℓ) sequences. This is exactly the e_W/c_W² ratio discipline the blind audits
(U7) flagged, and it is respected. **Grade: PROVED (mod banked U5 inputs).**

## §6. Checkpoint (6): the DMR layer-swap caveat (Prop 4.6) — CONFIRMED; constraint
## registered

Two-prime layer swap: P_all − P_m per label ≤ Σ_{x∉K}ν(x)·ν(x_ex)·#labels; the only
unconditional inputs are Σ_{x∉K}ν(x) ≤ Nτ_m (one-prime DMR tail) and ν(x_ex) ≤ m (a
FREE log-weight — no prime-pair tail exists in the bank), giving m⁴·τ_m·m = m⁵τ_m
normalized. Since the exchange is layer-preserving, the two-sided removal IS one-sided —
no factor-2 rescue. m⁵τ_m = o(m⁴) ⟺ mτ_m → 0 ⟺ κ > 1 ⟺ η₀ > 1/2: UNAVAILABLE at
η₀ ≤ 0.17 (mτ_m ≍ m^{1−2η₀} ≥ m^{0.66} → ∞). **CONSTRAINT NOTE (standing, for all
future bridge lemmas): any bridge between the masked minor integral and unlayered
objects must either preserve K_m throughout or route around the swap.** This window
complies: everything stays layered; the only unlayering (A_m → A_all) happens INSIDE
the major-arc integral where the per-arc L¹ localization prices it at m⁴τ_m log m, and
it uses only the ONE-prime tail. **Grade: CONFIRMED (caveat correct, construction
compliant).**

## §7. Ledger

DEPENDENCIES (banked/cited, not re-audited here — the reduction inherits their status):
  [B1] U5 cross/model closure (νβ/βν/ββ, two independent routes) — u5 audit queue.
  [B2] Four-endpoint averaging lemma, O_W(m^{15/4}), typical x — u5 audit queue.
  [B3] DMR/Kátai κ-layer removal, sup-norm one-prime tail Nτ_m, τ_m = m^{−κ}, κ < 2η₀.
  [B4] Selberg elementary PNT-APs at fixed modulus (U3a; admissible — no L-functions).

REPAIRS/NOTES OF RECORD (this audit):
  A1  Per-arc L¹(D_N) ≪ log T assembly is mandatory (global CS gives m^{17/4}√(WT) —
      insufficient). Verified sufficient.
  A2  Deleted-label and Σ_Q|A^{(Q)}| bounds via double counting (Σ_x ν·#labels), NOT
      per-cylinder prime mass (unavailable). Verified sufficient.
  A3  L_{m,W} must be pinned: any ω(log m) ≤ L ≤ o(m/log m); e.g. L = ⌈log²m⌉.
  A4  Robustness upgrade: T := min(m^{1/8}, ε_{m,W}^{−1/3}, τ_m^{−1/2}) needs NO lower
      bound on η₀; all three slow-scale conditions simultaneously satisfiable for any
      η₀ ∈ (0, 0.17].
  A5  Constraint note (from §6): bulk-front bridges must preserve the layer restriction
      (m^{1−2η₀} swap loss at η₀ ≤ 0.17).

NUMERICS (FABLE_U8_MASKEDMAJOR_AUDIT_check.py; all asserts pass):
  N1 ι-bijection + all-h-even + t,κ ∈ ℤ (m = 5,6,7, exhaustive).
  N2 Masked exchange = integer shift, NO aliases (m = 5,6,7: 60/360/1680 pairs; plus
     the exact P_m identity with random weights, m = 6, integer arithmetic).
  N3 Ramanujan-to-Euler S_W assembly EXACT (ℚ-arithmetic; W = 7,15,105; t ∈ [−40,40]).
  N4 (1/16)ΣS_W vs M_W m⁴ compatibility: (1−ratio)·m ≈ 0.085 const (m = 30/60/90).
  N5 J(T) = 1 − (1/π² + o(1))/T (N = 4096, T = 2..64).
  N6 Slow-scale + caveat arithmetic (m^{1−2η₀} at η₀ = 0.17: exponent 0.66).

## FINAL VERDICT

**YES — "D₂(d,W) = P_m(T ∖ M_m(W)) + o_W(m⁴), R-minor ⟺ Lemma R" is certified as the
REDUCTION OF RECORD**, grade PROVED modulo the banked ledger [B1]–[B4] (all four are
either already banked-CITED or sitting in the u5 audit queue; this window introduces NO
new unproved analytic input), with repairs A1–A3 incorporated into the statement of
record and constraint A5 registered. The frontier of the bulk front is now literally
ONE object: the masked minor-arc integral P_m(T ∖ M_m(W)) at scale c_ℓ²m⁴ — the sixth
equivalent packaging, and the cleanest. Literal-bulk fraction closed by this window: 0%
(the window's own honesty confirmed). Dial-irrelevant (no DH content): b* = 30/13 at
σ = 7/10, c* = 2/15 UNMOVED. Vault only.

