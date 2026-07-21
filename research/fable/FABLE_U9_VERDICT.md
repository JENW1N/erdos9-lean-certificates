# FABLE_U9_VERDICT — wave-6 adjudication (fail-closed) + THE ENDGAME PROBLEM STATEMENT OF RECORD

(2026-07-21. Adjudicator of wave 6, fresh session. Subjects: FABLE_U9_SECTOR_AUDIT.md (A1–A6),
FABLE_U9_CENSUS_AUDIT.md (B1–B6), against FABLE_BATCH3_TRIAGE.md U9 + MATH_NOTES §120–§127.
Under audit elsewhere, cross-referenced only, never consumed as proved: u8-A (masked major
closure + R-minor equivalence), u8-B (middle-box), u8-C (80/27 census + multiplicity + grid
spine). Personal re-verification certificate: 30/30 checks PASS, fresh code independent of both
auditors' scripts — /private/tmp/claude-501/-Users-john-arc/b3ba2db7-c59e-4af1-861e-81f8e4888f7c/scratchpad/u9_adjudicator_check.py.
Grades PROVED/CITED/CONDITIONAL/GAP/REFUTED; §94 glue discipline observed throughout.)

---

## §1. ADJUDICATOR RE-VERIFICATIONS (personal, fresh code — the three mandated items)

**(i) The s-sector optimization — CONFIRMED, with one pedigree repair (AD-U9-1).**
Exponent table at H = m^{3/5} recomputed exactly: s+1+(3/5)(4−s) = 17/5, 19/5, 21/5, 23/5, 5
for s = 0..4; s = 2 exceeds the m⁴ target by exactly m^{1/5}; H = m reproduces the CS-trivial
m⁵ ceiling (§120 T4 ladder — correct interpolation). β-caps (3−s)/(4−s) = 3/4, 2/3, 1/2, 0:
**s = 3 requires β < 0 — impossible for every H = m^β, β ≥ 0** (and closure at any
non-power H needs H = o(1), whose sublevel set {|F| ≤ o(1)} has vanishing measure — thin,
useless); **s = 4 has no H-leverage at all** (R₄ ≪ m⁵, no free roles). So s ≥ 3 is
L²-ledger-inaccessible at EVERY threshold covering any non-vanishing angular density —
confirmed. Paley–Zygmund constants from the banked exact moments recomputed:
meas{|F_J| > c√|J|} ≥ (1−c²)²|J|²/(2|J|²−|J|) → (1−c²)²/2 (0.28125 at c = 1/2, 0.01805 at
c = 0.9). Hence density-one coverage forces H ≥ (1−o(1))√m, and the s = 2 ledger bound is
then ≥ (1−o(1))m³·H² ≥ (1−o(1))m⁴ — **never o(m⁴): the density-one pure-L² cap s ≤ 1 is
PROVED by PZ + banked moments alone.** Audit A's theorem stands.
  **AD-U9-1 (pedigree repair, conclusion unchanged):** A4(iii)'s stronger phrase "s = 2 fails
by ω² → ∞ for EVERY admissible threshold" over-derives from PZ alone: PZ caps at c < 1 and
forces only ω ≥ 1−o(1) (which is exactly enough for the cap — the ledger then cannot deliver
o(m⁴)). The DIVERGENT margin needs meas{|F| > λ√m} ≥ c(λ) > 0 for every fixed λ, i.e. the
lacunary CLT (Salem–Zygmund genre for Hadamard-gap systems; equivalently moment convergence
∫|F_J|^{2r} = r!|J|^r(1+O_r(1/|J|)) — matching-dominance; NOT derivable from the banked
UPPER bound 8^r r! m^r, which carries 8^r slack). Numerically supported this adjudication:
∫|F_J|⁶/(3!|J|³) = 0.9225/0.9635/0.9789/0.9863 at |J| = 8/12/16/20, rising to 1; ∫|F_J|⁴ =
2|J|²−|J| exact on contiguous AND scattered J. Grade of the margin phrase: PROVED mod
classical CITED (Salem–Zygmund); grade of the cap: PROVED outright. Carry the cap as the
banked statement; the ω²-margin as its CITED refinement.

**(ii) u(r)/ord_r(2) = μ²/(φ·ord) — CONFIRMED EXACTLY.** Π_{p|r}(p−1) = φ(r) verified for
every odd squarefree r ≤ 2·10⁴ (multiplicativity of φ on squarefree support), so the η(W)
u-series termwise EQUALS the banked Romanoff sum Σ μ²(q)/(φ(q)ord_q(2)) (§120 T1, four
elementary proofs) restricted to odd r ∤ W — no new convergence input. Fresh-code partials
(own order routine via λ(r)-reduction): 0.5172 / 0.5239 / 0.5246 at R = 10³/10⁴/2·10⁴ —
byte-matching audit B's 0.5172/0.5239. v-Euler product Π_{p>2}(1+(p−1)⁻²) = 1.41321
(primes ≤ 10⁶) ✓. η_trunc strictly decreasing along primorials W = 3 → 15015:
0.4378 → 0.2659 → 0.1544 → 0.1229 → 0.0978 (η(primorial) → 0 trend confirmed; tails of
convergent positive series). B3's identification and mechanism: RATIFIED.

**(iii) The E_j census at a small case BY HAND — CONFIRMED.** (m,j) = (5,2), a case in
neither audit: the ten 2-subsets of {1..5} give S_A mod 4 = 2 for the four sets containing
exponent 1, and 0 for the six sets inside {2..5}; E_2(5) = 4² + 6² = 52. Formula: H = 4,
C(4,2)² + 1·4² + C(1,2) = 36 + 16 + 0 = 52 ✓ — and the three residue types are exactly
{type-1: residue 2, mult H = 4} ∪ {type-0: residue 0, mult C(H,2) = 6}, type-2 empty. Code:
formula == brute force at ten further points incl. fresh ones ((7,3),(9,5),(13,4),(11,8),
(6,5),(15,11)); per-type multiplicities at (12,6) = {21; 7×5; 1×C(5,2)} ✓; endpoints
E_1 = C(m,2)², E_m = C(m,2) (diagonal-only, m = 5..12) ✓; primitive average = 2E_j−E_{j−1}
against direct odd-numerator sums (E_0 = C(m,2)² convention) ✓; audit anchors E_6(12) = 696,
E_5(12) = 1046, average 346 ✓; exact identity 2C(H,2)²−C(H+1,2)² = H²(H²−6H+1)/4 for
H ≤ 60 ✓; (2E_j−E_{j−1})/m⁴ → (1−α)⁴/4 at α = 1/3, 1/2, 2/3 (m = 2400, <1%) ✓;
nonnegativity 4 ≤ m ≤ 25 ✓. B1: RATIFIED in full, including the Ym⁵ separate-norms wall
(2^{−m}Σν² ≍ (ln2/2)m re-verified: ratios 1.130/1.107/1.095 at d = 14/16/18, drifting to 1).

## §2. VERDICT ON AUDIT A (sector) — ACCEPTED, with one erratum to a patch

- A1 density-one box J_m: **PROVED — ACCEPTED** (decay, three Vaughan ranges, Diophantine
  dichotomy, ℓ¹ absorption all re-checked at statement level; fixed-C honesty clause adopted
  as a standing rider). **E-U9A-1 (erratum to A1 PATCH 2 — the patch itself is wrong,
  harmlessly):** for even q = 2q_o the reduced denominator is q* = 2^{t+1}q_o (= 2^t·q), so
  v₂(q*) = t+1 in BOTH parities; numerically certified (300 random q | 2W, t ≤ 30, odd k:
  q odd ⟹ q* = 2^{t+1}q; q even ⟹ q* = 2^{t+1}q_o; 2^{t+1} | q* always). The ORIGINAL
  "2^{t+1} | q*" phrasing was correct, and matches u8-B's Lemma 7.4 proof verbatim. Zero
  load-bearing consequence — every use is q* ≍_W 2^t.
- A2 four-bit census shape: **CONDITIONAL on u8-B/u8-A — ACCEPTED as scoped** (DMR-rider
  compliance at shape level confirmed: digit conditions live in the Walsh layer; arithmetic
  input = fixed-modulus Selberg + Vaughan only).
- A3 model factor B_C: **PROVED — ACCEPTED** (periodic×Walsh geometric sums; consistent with
  u8-B's B4(iii) treatment).
- A4 ledger: **PROVED — ACCEPTED** with validity floor H ≥ 2√m and the c = ±3 clause; the
  +1 = L²-of-g reading re-verified against the X = 2^d pin (2^{−m}Σν² ≍ (ln2/2)m ✓). The
  (iii) optimization sharpening ACCEPTED as repaired in AD-U9-1: **density-one cap s ≤ 1
  (PROVED); s = 2 critical-excluded ∀H (PROVED), divergent margin CITED-CLT; s = 3,4
  inaccessible ∀H (PROVED).** Division of labor vs W16/W17 (ledger-internal vs
  method-independent) correctly recorded — ACCEPTED.
- A5 Haar-doubling MGF: **PROVED — ACCEPTED** (+ box version + φ-uniformity; the cosh step
  is pointwise in the fiber — uniformity claim is right).
- A6 headline: the density-one box replication (R2) **BANKS as replication + strengthening,
  gated only on u8-B's own adjudication** — CONFIRMED from this side; u8-B's audit reports
  BANK (B9 there), so the gate is expected to clear at the wave-5 adjudication.

## §3. VERDICT ON AUDIT B (census/η/archimedean/collar) — ACCEPTED IN FULL

- B1 census: **PROVED — ACCEPTED** (see §1(iii); wall statement included).
- B2 dispersion identity + telescope: **PROVED — ACCEPTED**; my fresh numerics: identity at
  q = 8, 16 (random coefficients, random β, odd-support variant) to 10⁻⁹; telescope at
  N = 64 to 10⁻⁹. The ⟸ weight-freezing scope of the statement of record is ADOPTED
  (the identity carries no |G|-weight; sharpness is B1's census, not the identity's).
- B3 η(W): **PROVED/CITED — ACCEPTED**, and the **(QF) display repair is ADOPTED AS OF
  RECORD: "(QF) ⟸ η(W_ℓ)/c_ℓ² → 0" — sufficiency proved, necessity undisplayed.** The
  next-mission prompt must quote it in this direction only.
- B4 archimedean: **PROVED — ACCEPTED, and the X = 2^d pin is ADOPTED AS OF RECORD.** My
  independent enumeration at (m,d) = (10,12): ι-image = all odd points of (2^{d−1},2^d);
  |Q_m| = 1260 = C(10,2)C(8,2); max|h_Q| = 1530 = 3X/8−6; α_min = 259/1024 = 1/4+12/X
  exact; per-label masked = 2^{m−4}, unrestricted = 2^m−|h|/2, ratio = 1/(16α_X(h)) exact
  (rational arithmetic, 15 random labels). Scalar transfers are dead; E/E_W bridge forms
  mandatory.
- B5 collar: **PROVED — ACCEPTED with the sharpened caveat IN the statement**: α_ℓ ≤ 12ε_ℓ
  ≤ 12/ℓ → 0 forced (my check: 1−(1−3ε)⁴ ≤ 12ε since the difference is 27ε²(3ε²−4ε+2),
  discriminant 16−24 < 0; gap census C(m−3T,4) re-enumerated at three points).
  Classification majorant-on-thin-mass: ADOPTED — the collar must never be quoted as a
  positive-density closure. **Y2 locator flag ADOPTED**: "Y2" has no vault definition;
  until the walls ledger defines it, tag the collar's boundary against U6(b)/W16-TM.

## §4. CROSS-CONSISTENCY OF WAVE 6 WITH THE U8 SUBJECTS (flags for the u8 adjudicator)

No contradiction found between the two U9 replications and their u8 originals. Five precise
flags, none load-bearing on the U9 side:

- **F1 (to u8-A, the one substantive flag).** R1's refinement "EVEN/dyadic denominators
  carry main coefficient EXACTLY ZERO (μ(2^j) = 0 + odd-numerator geometric kill)" is safe
  ONLY in the κ-normalization (t = h/2), where the ι-side even-denominator arcs a/(2q) ARE
  the κ-side odd arcs a/q (u8-A §1 mechanism: "no half-main-term loss is possible in this
  normalization"; c₂(h) = 1 pre-absorbed since every h_Q is even) and the genuinely dyadic
  κ-side denominators 2^j, j ≥ 2 carry μ = 0. In the raw ι-normalization the same words
  would drop the q = 2·odd arcs and lose exactly half the main term — the banked U5(d)
  erratum. ACTION: u8-A adjudicator to confirm the [88m] R1 window's all-q ≤ R_m format is
  κ-normalized (or otherwise carries q = 2·odd at full weight) before banking R1 as a
  second derivation. U9-side consistency (B3's odd-q σ-expansion with S₂ = 2C₂σ pinned in
  the header) is clean.
- **F2 (to u8-B, benign convergence).** The upper-half-box 1/q² gap has TWO independent
  repairs: u8-B's partial-summation-at-the-exact-rational wrapper (their B4(ii),
  "MANDATORY on the upper half-box") and U9-A1(iii)'s two-rational Dirichlet dichotomy at
  level Q = X·2^{−r_m}. Both valid; register as convergent confirmation the gap was real
  and is closed. CAVEAT to carry: on the U9 box extension beyond [εm,(1−ε)m] the saving
  degrades from power X^{−η} to super-polylog 2^{−r_m/2} — u8-B's power-saving statements
  must NOT be quoted on the extended box (fixed-C rider, A1(i)).
- **F3 (normalization pin, to both).** B4 pins X = 2^d = 4·2^m as the UNIQUE scale making
  α_X(h) = 1−2|h|/X exact. u8-A/u8-B work at order level X ≍ 2^m (log₂X = m+O(1)) —
  unaffected; but every CONSTANT-level bridge (the E/E_W forms) must re-pin X = 2^d.
  Wave-6 internal consistency check passes: the sector ledger's normalized L²-of-g ≍ m is
  exact under the same pin.
- **F4 (object labels, to u8-C).** C3's "all dyadic levels q ≥ m²R_m closed" is LIFT-side
  (grid L², no |G|-weight, no prime input); B1 proves the MASKED ONE-TORUS spine carries
  critical m⁴ energy at EVERY proportional depth. No contradiction — the descent from the
  lift closure to the masked θ-fiber against |G̃|² is exactly LIFT-HARD. Keep the two spine
  objects distinct in every downstream prompt (the endgame statement below does).
- **F5 (cosmetic, internal).** Triage U9(R2) writes J_m = [(log m)², m−(log m)²]; audit A
  re-derived with r_m = ⌈(log₂(m+2))²⌉. Either works for fixed C; the log₂ version is of
  record.

## §5. WHAT BANKS (wave-6 ledger; gates in parentheses)

1. **WSL** — the Walsh-sector L² ledger R_s ≪_W m^{s+1}H^{4−s} on E_m, validity floor
   H ≥ 2√m, exact table 17/5..5, β-caps (3−s)/(4−s), and the **density-one cap s ≤ 1**
   (PZ-proved; ω²-margin CITED-CLT per AD-U9-1). [PROVED]
2. **Density-one box mechanism** J_m + four-bit census shape + model factor B_C — the R2
   replication+strengthening. [A1/A3 PROVED; A2 + final banking CONDITIONAL on u8-B/u8-A
   adjudication — their own audits report BANK / PROVED-mod-banked; no obstruction visible]
3. **Haar-doubling MGF** + subset/box version + uniformity in any measurable phase field.
   [PROVED]
4. **E_j census** E_j = C(H,2)²+(j−1)H²+C(j−1,2) + primitive average 2E_j−E_{j−1} +
   leading (1−α)⁴m⁴/4 + the **Ym⁵ separate-norms spine wall**. [PROVED]
5. **Signed-dispersion identity** Σ_{a odd mod 2^r}|P(a/2^r+β)|² = 2^{r−1}Σ_u|S_u−S_{u+2^{r−1}}|²
   + Haar telescope, statement of record ⟸-scoped with census-frozen weights. [PROVED]
6. **η(W) machinery**: u-series = banked Romanoff sum exactly; v-Euler product 1.41321;
   two-series split from banked N_d; averaged tail ≪ η(W)m⁴ + o_W(m⁴); **(QF) ⟸
   η(W_ℓ)/c_ℓ² → 0** (sufficiency only). [PROVED/CITED]
7. **Archimedean pin**: X = 2^d; deconditioning 1/(16α_X(h)) exact; scalar transfers
   REFUTED; E/E_W bridge forms mandatory. [PROVED]
8. **Collar** as majorant-on-thin-mass with α_ℓ ≤ 12/ℓ → 0 forced — caveat inside the
   statement; never a density closure. [PROVED]

Errata/repairs adopted: AD-U9-1 (PZ-margin pedigree), E-U9A-1 (A1 Patch 2 wrong, original
correct), B3 (QF) ⟺→⟸, B5 may→does, Y2 locator. Flags F1–F5 handed to the u8 adjudicator.

## §6. THE ENDGAME PROBLEM STATEMENT OF RECORD (E9-END — the target of the next mission)

SETUP (pinned). d → ∞, m = d−2, X = 2^d; ι_d(x) = 2^{d−1}+1+Σ_{a=1}^m x_a2^a on the cube
{0,1}^m; ν = (log ι_d)/2·1_prime, β_{d,W} the W-local model, g = ν−β; layer window K_m of
halfwidth √(η₀ m log m) where the consumed reductions are layered (κ-layer removal bridges
layered/unlayered at m^{−κ}, κ < 2η₀ — route AROUND the DMR layer-swap, never through).
Labels Q = (A,B): ordered disjoint 2-subsets of {1..m}, |Q_m| = C(m,2)C(m−2,2) ≍ m⁴/4;
h_Q = S_B−S_A, even, |h_Q| ≤ 3X/8−6; mask M_Q (density 1/16); quantile floors c_ℓ along
W_ℓ; all closures c_ℓ²-normalized against m⁴ in the iterated limit m → ∞ then ℓ → ∞.

BANKED REDUCTION (u8-A + R1, gate F1): D₂(d,W) = P_m(T∖M(R_m)) + (1/16)Σ_Q(σ_{R_m}−σ_W)(h_Q)
+ o_W(m⁴), with σ-convention σ_Y = Σ_{q odd sqfree; q ≤ Y resp. q | Y} μ²(q)c_q(h)/φ(q)²
(S₂ = 2C₂σ; factor-2 discipline: even q = 2·odd carry full weight in ι-normalization,
κ-normalization absorbs them; pure 2-powers ≥ 4 carry μ = 0). LEMMA R ⟺ R-MINOR (proved,
u8-A): (c_ℓ²m⁴)^{−1}|P_m(T∖M)| → 0. The tail term is controlled by (d) below. THE OBJECT
IS THE MASKED MINOR INTEGRAL. Its Walsh anatomy M_Q = (1/16)Σ_{C⊆A∪B}(−1)^{|C∩A|}χ_C
(s = |C|) splits it into 16 sectors; its state:

(a) **CLOSED (density-one angles, sectors s ≤ 1).** On the box J_m = [r_m, m−r_m],
r_m = ⌈(log₂(m+2))²⌉ (excluded labels o(m⁴), carried by banked Romanoff averages) and on
E_m = {|F_{J_m}| ≤ H}, H = √m·ω with ω → ∞ slowly: sectors s = 0 and the four s = 1 close
(WSL: m·H⁴, m²H³ = o(m⁴) for ω ≤ m^{1/6−δ}); meas(E_mᶜ) ≤ 4e^{−ω²/4} → 0. All 16 sectors
are ALSO matched on the captured major arcs over the density-one box (A1–A3 + u8-B
mechanism: every nonempty χ_C moves the frequency to q* with 2^{t+1} ∥ q*, q* ≍_W 2^t,
Vaughan-range; model side geometric O_W(q*)). Nothing in (a) remains open.

(b) **OPEN — the eleven sectors + the high-F core; arithmetic input MANDATORY.** Remaining
minor-arc mass: six s = 2, four s = 3, one s = 4 sectors on E_m, PLUS ∫_{minor ∩ {|F_{J_m}|>H}}
in all sectors. PROVED constraints hemming it: density-one pure-L² cap is s ≤ 1 (PZ; s = 2
critical-excluded for every admissible H, margin ω² by CLT; s ≥ 3 inaccessible for every
threshold, even on thin angular sets); W16-TM/W17-Riesz: NO measure/L²/sup-genre argument
closes s ≥ 2 or the high-F core — prime-vs-model cancellation on digitally twisted
configurations is required. The designated toolset: twisted Vaughan/bilinear forms at the
composite denominators q* (the mechanism already beating these sectors on major arcs), the
MMR citation route (u10(b)/U11(c), two derivations, citation verification pending u10), and
the finite-hash/lift characters. NOTE: the ledger's forfeit is cancellation over the m^s
twisted label positions — any winning scheme must retain it (that is precisely what
Vaughan-on-twisted-primes does on major arcs).

(c) **OPEN — the spine, named and weighed.** At dyadic denominators q = 2^r the exact
identity converts the odd-numerator |P_g|²-mass into 2^{r−1}Σ_{u mod 2^{r−1}}|S_u(β) −
S_{u+2^{r−1}}(β)|² — a β-averaged PAIRED-CLASS prime-vs-model dispersion mod 2^r (BDH
genre; coefficient-agnostic, so it applies per Walsh sector with c_n = g(n)χ_C(n)). The
census weighs it: primitive spine average of |G|² = 2E_j−E_{j−1} = ((1−α)⁴/4+o(1))m⁴ at
EVERY proportional depth j = αm — critical energy; separate-norm chains return Ym⁵ (PROVED
wall); joint P–G cancellation is forced. REQUIRED: an o(1)-RELATIVE saving in the
β-averaged paired-class dispersion of g mod 2^r at critical depths εm ≤ r ≤ (1−ε)m, after
census-weight freezing (the proved ⟸ reduction). Already closed without prime input and
NOT to be re-fought: lift-side grid levels q ≥ m²R_m (u8-C C3 — LIFT object; descent =
LIFT-HARD), preimage-grid depths r ≤ m−(1+ε)log₂m (U6), narrow-radius half-spine (U5),
HBP/PR/growing-base amplitude compressions (U6/U10/U11). Coherence: SS-3's 2-adic
Postnikov pre-completion (§128) names this same object from the batch-2 side.

(d) **CLOSED as a sufficient criterion — (QF).** η(W) = Σ_{r odd sqfree, r∤W}
μ²(r)/(φ(r)ord_r(2)) + Σ_{s odd sqfree, s∤W} μ²(s)/φ(s)², both convergent, η(primorial) → 0;
averaged singular tail ≪ η(W)m⁴ + o_W(m⁴). **Direction of record: (QF) ⟸ η(W_ℓ)/c_ℓ² → 0.**
The next mission may CONSUME it: choose W_ℓ primorial with η(W_ℓ) ≤ c_ℓ²/ℓ. It may NOT
assert necessity.

(e) **FORM CONSTRAINT — the α_X-corrected bridges.** Every transfer between masked and
unrestricted/interval objects carries the h-DEPENDENT factor 1/(16α_X(h)), α_X(h) =
1−2|h|/X at X = 2^d exactly (α ∈ (1/4+12/X, 1]; ratio exact at count level per label).
ALL fixed-scalar transfers, including bare 1/16, are REFUTED (off by up to 4−o(1)).
Bridge lemmas must be stated in the E/E_W forms with this factor explicit.

SUCCESS = any one of: (S1) close the eleven sectors + high-F core on E_m by twisted
bilinear/MMR input; (S2) prove the spine saving (c) at critical depths + its non-dyadic
composite-q analogue; (S3) kill an equivalent packaging (LIFT-HARD on T²; multitorus L2;
hash-hybrid; vertex dispersion/Lemma MR) — each proved ⟹ Lemma R, which with the banked
(3.2)-role and (d) closes the D₂ frontier and engages the program target (upper density
0.392352 → 0). FAIL-CLOSED RULES: naive constant-matching windows BANNED (§128); factor-2
and α_X discipline mandatory; every sector claim must state its angular density AND its H;
collar closures are thin-mass only; fixed-C-only super-polynomial decay on the extended
box (never uniformize over C ≍ log m); Bourgain prescribed-digits remains BARRED
(L-functions); DMR layer-swap must be routed around.

## §7. DIAL

No dial contact anywhere in wave 6 or this adjudication. b* = 30/13 at σ = 7/10, c* = 2/15 —
UNMOVED. Literal-bulk fraction of Lemma R closed by wave 6: 0% (both audits and this verdict
exact about it). Vault only.
