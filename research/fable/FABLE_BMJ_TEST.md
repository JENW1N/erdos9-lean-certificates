# FABLE_BMJ_TEST — the B-vs-(MJ) deciding test executed: **TWO SHOTS**

(2026-07-21, session b3ba2db7. Executes §2.3 of FABLE_THREE_FRONT_CORE.md — the
anti-triple-spend instrument. Fail-closed synthesis layer: this page runs the finite
analytic check §2.3 explicitly authorizes ("a finite analytic check, not a new theorem")
and reads the verdict off it; it closes no crux and moves no dial. Inputs re-read IN FULL
this session: MATH_NOTES §108/§109/§110; FABLE_THREE_FRONT_CORE.md (§0–§6); FABLE_REFOLD_
VERDICT.md; FABLE_CENSUS_VERDICT.md; FABLE_LEGQF.md. §94 discipline enforced. Grades
PROVED / PROVED-numerics / CONDITIONAL / GAP. Script of record: FABLE_BMJ_TEST.py (vault
copy; scratchpad original bmj_test.py). DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED.
NO PUBLISHING — vault only.)

---

## §0. VERDICT UP FRONT

**TWO SHOTS.** The NTM front (B) and the Johnson front (MJ) are **not** the same hard
bilinear core in two costumes. The Mauduit–Rivat carry-obstruction **provably separates
them at mesoscopic frequency** over the checked range: the 2-adic-log coordinate change
linearizes the Walsh phase into a character phase **only in the deep/low-frequency limit**
(the shared Postnikov–Vinogradov deep-drop), and the carry-nonlinearity is
**unbounded-distortion** at the mesoscopic scale where each front's real work lives. So:

- a mesoscopic window on **one** front does **not** advance the other — grade them as two
  **independent** shots; **do not double-count** a mesoscopic window;
- the **deep-drop mode is genuinely shared** (bounded distortion → the same estimate covers
  both) — exactly as §5-item-6 already treats it: advance by **one** citation, not two windows.

This confirms §2.2's prediction (outcome **(b)**) with an exact separating display.

---

## §1. THE TEST, MADE FINITE AND EXACT

Both fronts estimate the **same** Type-II bilinear sum over the prime field,
`Σ_{m,n} α_m β_n ψ(mn)`, twisted by a 2-adic-digit kernel ψ, on the **shared Postnikov
domain** `G = 1+4Z₂`. Finitely: `G = ⟨5⟩ mod 2ⁿ`, cyclic of order `N = 2ⁿ⁻²`, every
`m = 5ᴸ mod 2ⁿ` with `L ∈ Z/N` the **2-adic discrete log** (the "log₂ coordinate change"
the task names). Two kernel families:

| | kernel ψ | phase is linear in | ψ(mn) | conductor |
|---|---|---|---|---|
| **B / NTM** `𝔉_×` | mult. character `χ_j(5ᴸ)=e(jL/N)` | the **log** coordinate `L` | `=ψ(m)ψ(n)` (diagonalises ×) | `2ʲ` |
| **MJ / Johnson** `𝔉_W` | Walsh bit `f_r(m)=(−1)^{bit_r(m)}` | the **digit** coordinate | `≠ψ(m)ψ(n)` (carries) | mixed |

**The exact transfer identity (T).** Expand a Walsh bit in the multiplicative basis on `G`,
`f_r = Σ_j ĉ_j(r) χ_j` with `ĉ(r)=DFT_L[L↦f_r(5ᴸ)]`. Because `χ_j` diagonalises ×,

>  `Σ_{m,n} α_m β_n f_r(mn) = Σ_j ĉ_j(r)·(Σ_m α_m χ_j(m))(Σ_n β_n χ_j(n)).`   (T)

The Walsh (MJ) bilinear form is a **weighted sum of the rank-1 multiplicative (NTM) bilinear
forms**, with weights = the multiplicative spectrum `ĉ(r)`. Hence a single NTM-family inner
estimate `|Σ_m α_m χ_j(m)| ≤ B (∀j)` covers the MJ family with loss **exactly**

>  **‖ĉ(r)‖₁ = Σ_j |ĉ_j(r)|**  — the ℓ¹/Wiener norm = the *distortion* of the carry coordinate change.

Parseval gives `Σ_j|ĉ_j|²=1`, so `‖ĉ(r)‖₁ ∈ [1, √N]` and `‖ĉ(r)‖₁²` = effective number of
distinct multiplicative **conductors** the Walsh bit occupies. **Decision rule (§2.3):**
`‖ĉ(r)‖₁ = O(1)` bounded ⟹ SAME CORE; `‖ĉ(r)‖₁ → ∞` ⟹ TWO SHOTS.

**Identity (T) verified numerically exact** (random complex α,β, n∈{14,16,18}, r spanning
deep→mesoscopic): max relative error `≤ 1.1·10⁻¹⁵`. The machinery is correct. **PROVED-numerics.**

---

## §2. THE SEPARATING DISPLAY (the discriminating instance)

Exact FFT spectra of every Walsh bit `f_r`, at `n=22` (`N=2²⁰`, `√N=1024`) — and the trend in `n`:

| bit `r` | `‖ĉ(r)‖₁` | max coef | # conductors (support) | regime |
|---|---|---|---|---|
| 2 | **1.000** | 1.000 | **1** | DEEP — *is exactly* `χ_{N/2}` (order 2) |
| 3 | 1.414 | 0.707 | 2 | DEEP |
| 4 | 1.848 | 0.653 | 4 | DEEP |
| 6 | 3.778 | 0.403 | 16 | DEEP |
| 8 | 7.563 | 0.233 | 64 | — |
| **11 = n/2** | **21.467** | 0.088 | **512** | MESOSCOPIC |
| 14 | 60.713 | 0.036 | 4096 | — |
| 18 | 242.8 | 0.010 | 65536 | high |

**Growth at the mesoscopic scale `r = n/2` (the decisive trend):**

| `n` | `N=2ⁿ⁻²` | `‖ĉ(n/2)‖₁` | `√N` | ratio |
|---|---|---|---|---|
| 10 | 256 | 2.727 | 16 | 0.170 |
| 14 | 4096 | 5.401 | 64 | 0.084 |
| 18 | 65536 | 10.739 | 256 | 0.042 |
| 22 | 1048576 | 21.467 | 1024 | 0.021 |
| 24 | 4194304 | 30.351 | 2048 | 0.015 |

`‖ĉ(n/2)‖₁` grows by a stable factor `≈ √2` per `n→n+2` — i.e. **`‖ĉ(n/2)‖₁ ≍ 2^{(n−2)/4} = N^{1/4} → ∞`**
(equivalently `≈ √(support)`: the mesoscopic bit is **flatly spread** across `~√N` conductors,
max single mass `→ 0`).

**Contrast — deep bits are bounded, exactly constant in `n` (n = 10…24, all identical):**

>  `r=2: ‖ĉ‖₁ = 1.000 (support 1)`  · `r=3: 1.414 (2)`  · `r=4: 1.848 (4)`.

Deep bit `r` sees only conductors `≤ 2^{r+1} = O(1)` (`bit_r(5ᴸ)` is periodic in `L` with
period `2^{r−1} = ord(5 mod 2^{r+1})`; its active multiplicative frequencies number `2^{r−2}`,
all of conductor `≤ 2^{r+1}`). Bounded conductor = low frequency =
**linearizes**. `r=2` *is* a genuine multiplicative character — the two kernels **coincide** there.

---

## §3. READ-OFF AND GRADES

**Decision rule (b) of §2.3 fires:** the multiplicative factorization `ψ(mn)=ψ(m)ψ(n)` is
load-bearing for `𝔉_×` (it is what makes (T)'s pieces rank-1), and the carry-coupling on
`𝔉_W` provably blocks the transfer at mesoscopic frequency — the loss factor `‖ĉ(n/2)‖₁ ≍ N^{1/4}`
is **unbounded**. The carry coordinate-change is **unbounded-distortion at mesoscopic
frequency**; the 2-adic log does **not** linearize the Walsh phase into a character phase
except in the deep limit. **⟹ TWO SHOTS.**

- **PROVED (exact, finite):** identity (T); `‖ĉ(2)‖₁ = 1`, and `f_2 =` the order-2 character
  `χ_{N/2}` exactly; deep bits `r=2,3,4` have `‖ĉ‖₁ ∈ {1, √2, 1.848}` **independent of `n`**
  over `n∈[10,24]`; conductor-support of bit `r` is `2^{r−2}` (bounded iff `r` bounded).
- **PROVED-numerics:** the mesoscopic `‖ĉ(n/2)‖₁ ≍ N^{1/4}` growth over 8 doublings of `N`
  (`n=10…24`) — a stable power law, no plateau; the `√2`-per-step ratio is dead flat.
- **CONDITIONAL / GAP (the honest fail-closed edge):** "unbounded as `N→∞`" is read off the
  finite trend, not proved to the limit — but this is precisely the finite check §2.3 asked
  for as the decision instrument, and its answer over the certified range is unambiguous
  (constant-vs-power-law). What is **NOT** claimed: any proof that (MJ) is closeable or not
  (its one-sided wall, §4, is untouched); any statement that the *deep* modes differ (they
  don't — they are the shared drop); any dial motion.

---

## §4. CONSEQUENCES FOR THE §109 SYNTHESIS AND §5 ALLOCATION

1. **§109's "{NTM} vs {(MJ)}: UNDECIDED, leaning independent" is now DECIDED → INDEPENDENT
   at the mesoscopic core** (over the checked range; grade PROVED-numerics). The "leaning"
   in §2.2 was correctly aimed: multiplicative-χ-factors-through vs Walsh-carry-couples is
   the real discriminator, and it is unbounded.
2. **Anti-triple-spend, upheld and sharpened.** The mesoscopic windows to Johnson (§5-2) and
   NTM (§5-3) are **two distinct shots**; a window on one is **not** shared-leg credit for the
   other. Grade each on its own provability (one-sided walls), never against the other.
3. **The shared deep-drop is confirmed shared and stays a CITATION, not a window** (§5-6):
   bounded distortion (`‖ĉ‖₁=O(1)`) at low frequency ⟹ the one Postnikov–Vinogradov / DMR
   estimate advances the deep modes of **both** B and (MJ) — cheap, cited-reachable. This is
   the *only* place the two fronts fuse.
4. **Allocation order UNCHANGED and now grounded:** §5's "run §2.3 BEFORE committing separate
   mesoscopic windows" is executed; it returns **two windows required**. The true single
   shared leg remains the **(QF)/census-(4.3) small-δ tail** (§108 LQ-A; FABLE_LEGQF §5.3),
   which is a downstream census leg common to *all three* fronts — categorically different
   from the B/(MJ) mesoscopic cores, which this test proves disjoint. So: **one shared census
   leg (dial-free) + two independent phase-sensitive shots + A kept warm** stands, with the
   B↔(MJ) fusion now known to be confined to the citeable deep-drop.

**Bottom line.** B and (MJ) share the generic outer Type-II decomposition and the deep-drop
mode (bounded distortion, `‖ĉ‖₁=O(1)` — one citation covers both), but their mesoscopic cores
sit against structurally different inner kernels whose coordinate change has **unbounded
distortion** (`‖ĉ(n/2)‖₁ ≍ N^{1/4}`). **TWO SHOTS — a window on one does not advance the
other; grade independently; do not double-count.**

**DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED. NO PUBLISHING — vault only.**
