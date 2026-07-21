# FABLE_DIAL_ADJUDICATOR — the referee card for any (J-iter) dial-move claim
(2026-07-18, Fable. Pre-staged conditional adjudicator. Given ANY claimed (J-iter)
power saving η + its hypotheses (GPT swarm's or Fable's), plug in and get an instant
verdict: real dial-mover or not. Sources carried through and cross-checked:
SDAVG_FINAL.md (§4–7, the (J-iter)⟹(SD-avg) chain), SD_ASSAULT.md (Thm SD-1 bent law,
the ℓ²-rigidity wall), AUDIT_LEMMA_S.md (B1 PROVED, corrected threshold Q^{1/2−η}),
GM_COLLISION.md (envelope b(σ), peak 30/13, DH-value (qT)^{3/5}), WGEN_PIECEWISE.md §5
(dial c*=1−2/b*), SIEVE_2ADIC.md §1.2 + SDAVG_DICHOTOMY.md §9 (the (12/13) wedge).
Grades fail-closed. This is a Fable_ file — the only write.)

## 0. What this is / how to use it

A (J-iter) claim asserts a power saving of size **η** in the level-2 (and, for full
closure, level-ℓ, ℓ≥2) iterated inverse-difference count (SDAVG_FINAL §5.2). To rule
on it: (1) run the **claim-validity checklist (§4)** — fail-closed GATE; if any item
fails the verdict is *not a dial-mover* (at best (SD-avg)_ε, §5). (2) If the GATE
passes, read the dial off the **master formulas (§2)** and the **milestone thresholds
(§3)**. (3) Report Δc* = 2/15 − c*(η) and which milestones η clears (§5 table).

The single number that decides everything downstream is the **frontier count exponent**
E(η); the whole card is arithmetic in E.

## 1. The chain, arrow by arrow (each transfer is the exact bookkeeping)

    (J-iter) η  ──①──▶  (SD-avg) η′  ──②──▶  Lemma S (Δ_A ≤ Q^{1−η′})  ──③──▶
      frontier count  R((qT)^{10/13},(qT)^{7/13}) ⪅ (qT)^{E(η)}  ──④──▶  b*  ──⑤──▶  c*

**① (J-iter) η → (SD-avg) η′.**  η′ = **η − o(1)**  [SDAVG_DICHOTOMY §9, line 346].
The o(1) is the enumerated per-level cost of the A-process (κ-splits + sign-sup +
dyadic sums, SDAVG_FINAL §4.2–4.3) plus the terminal-O level-2 closure loss (§5.1).
These renormalize η by 1−O(k) at the k=2 rung; they do NOT subtract a fixed constant,
so any fixed η>0 survives with η′>0. (Alternate entry: a raw (SD-gap) improvement of
size δ_gap gives η′ ≈ δ_gap/2, DICHOTOMY §9 line 353 — a factor-2, not the (J-iter)
entry; use η′=η−o(1) for a (J-iter) claim.)

**② (SD-avg) η′ ⟹ Lemma S.**  (SD-avg) at η′ for all A ⟹ Δ_A ≤ Q^{1−η′} (AUDIT §5.2
v-slice assembly of the Rayleigh form). This is Lemma S with parameter η′ — the SAME
η′ propagates; no conversion loss. [SDAVG_FINAL §5; SIEVE_2ADIC §1.2.]

**③ Lemma S ⟹ frontier count.**  Per GM2 window (N=Q^{5/6}, T₀≍1, so qT≍Q in-window):
spread part |A| ≤ Q^{1−η′}·N^{1−2σ+ε′}, concentrated part dead (Cor S1.2). Summing the
≍qT/Q windows: |W| ⪅ qT·Q^{−η′}·N^{1−2σ}. At the binding config (z,σ)=(10/13,7/10),
using Q=N^{6/5}:
    Q^{−η′} = N^{−(6/5)η′} = (qT)^{−(12/13)η′},   qT·N^{1−2σ}|_{σ=7/10} = (qT)^{9/13},
so   **R((qT)^{10/13},(qT)^{7/13}) ⪅ (qT)^{E(η)},  E(η) = 9/13 − δ*(η),
      δ*(η) = (12/13)η′ − ε‴.**
The wedge constant **12/13 = (10/13)·(6/5)** (z-exponent × window-scale). ε‴ = the
density-assembly loss (mollifier X=(qT)^ε, class-II family-4th-moment, Y-scale);
choosable < any fixed multiple of η′ since σ=7/10 is bounded from 1 (WGEN §3, type ii).
[SIEVE_2ADIC §1.2, SDAVG_DICHOTOMY §9, matches GM_COLLISION §6 frontier — three files.]

**④ frontier count → b*.**  The peak b*=30/13 IS this binding config (GM_COLLISION §6:
z=1/(2−σ)=10/13, σ=7/10, count (qT)^{9/13}), and by definition the density exponent
b_env(σ) = [log_{qT} N(σ)]/(1−σ), with 1−σ = 3/10 at the peak. So
    **b*(η) = (10/3)·E(η) = 30/13 − (10/3)δ*(η) = 30/13 − (40/13)η′ + (10/3)ε‴.**
At σ=7/10 GM2, MVT and Ingham degenerate into one object (GM_COLLISION §6), and Lemma S
is a large-sieve improvement of exactly that mean-value/reflection object on a σ-nbhd of
7/10 — so the envelope drops on positive measure, and by the envelope theorem the peak
value falls (to first order) by the cap at σ=7/10. The peak stays pinned at 7/10 to
O(η′²). [Convention flag: DICHOTOMY §9's numeric aside quotes Δb*≈δ* — i.e. it omits
the 1/(1−σ)=10/3 rescaling that the dial integral actually consumes (WGEN §2.2). This
card uses the rescaled (10/3)δ*; anchor any verdict on δ*/E, which is convention-free.]

**⑤ b* → c* (the dial).**  Exact, WGEN_PIECEWISE §5 Theorem W-GEN″: W(c) holds for
every fixed c > c* with **c* = 1 − 2/b***. Composing with ④:
    **c*(η) = 1 − 2/b*(η) = 1 − 3/(5·E(η)).**

## 2. Master formulas (the referee reads these)

Let η′ = η − o(1) and pick ε‴ < (12/13)η′ (always possible for fixed η′>0). Then:

    E(η)  = 9/13 − (12/13)η′ + ε‴            [frontier count exponent; PRIMARY metric]
    b*(η) = (10/3)·E(η) = 30/13 − (40/13)η′ + (10/3)ε‴
    c*(η) = 1 − 3/(5·E(η)) = 1 − 2/b*(η)

Sanity at η=0: E=9/13, b*=30/13≈2.30769, c*=1−13/15=2/15≈0.13333. ✓ (matches the
standing dial). First-order dial motion: dc*/db* = 2/b*² = 169/450, so
    **c*(η) = 2/15 − (52/45)η′ + O(η′², ε‴),   b*(η) = 30/13 − (40/13)η′ + O(ε‴).**
Direction: η′↑ ⟹ E↓ ⟹ b*↓ ⟹ c*↓ (a smaller threshold = strictly better).

## 3. Milestone η-thresholds

**M0 — ANY dial decrement (b*<30/13, c*<2/15).**  Condition: **δ*(η) > 0**, i.e.
(12/13)η′ > ε‴, i.e. η′ > (13/12)ε‴. Since ε‴ is choosable (fixed-ε density assembly),
ANY genuine fixed η′>0 clears it. There is no positive floor on η — the floor is
QUALITATIVE (the GATE, §4): η must be a genuine fixed power, uniform in Q≥Q₀. A
per-ε / o(1) / ineffective "saving" clears no milestone (it only reproves (SD-avg)_ε,
already in hand, §5). This is the whole fail-closed content: **size of η sets how far
the dial moves; the GATE decides whether it moves at all.**

**M1 — family-Lindelöf limit (b*=2, c*=0 ⟹ W(c) ∀c>0 ⟹ Erdős #9 exceptional-set
density 0, WGEN §6 / P2-1 / E1 pipeline).**  The peak count must reach the density-
hypothesis value: **E ≤ 3/5** (= (qT)^{2(1−σ)} at σ=7/10, GM_COLLISION §6 DH-value).
    E = 3/5  ⟺  δ* = 9/13 − 3/5 = 6/65  ⟺  **η′ = (13/12)(6/65) = 1/10.**
So η′ = 1/10 (linear) drives c*→0. CAVEAT (fail-closed): b*=2 requires lowering the
WHOLE residual window 𝒲=(1/2,21/26) to DH, not just the σ=7/10 peak — i.e. the
hypothesis (DH-𝒲) (WGEN §6), strictly stronger than any single localized η. η′=1/10 is
the linear-extrapolation figure at the peak only; a single (J-iter) η moves the peak,
not the whole window.

**M(intermediate) — reading the dial at a given η′** (ε‴→0, the achievable limit):

| η′     | E(η)=9/13−(12/13)η′ | b*=(10/3)E | c*=1−2/b* | Δc*=2/15−c* | milestone |
|--------|--------------------|-----------|-----------|-------------|-----------|
| 0      | 0.69231            | 2.30769   | 0.13333   | 0           | standing dial |
| 0.005  | 0.68769            | 2.29231   | 0.12752   | 0.00581     | M0 cleared |
| 0.01   | 0.68308            | 2.27692   | 0.12162   | 0.01171     | b*<30/13 |
| 0.03   | 0.66462            | 2.21538   | 0.09722   | 0.03611     | c* below 1/10 |
| 0.05   | 0.64615            | 2.15385   | 0.07143   | 0.06190     |            |
| 0.10   | 0.60000            | 2.00000   | 0.00000   | 0.13333     | M1 (Lindelöf) |

Any row with E<9/13 is a real dial-mover **iff** the GATE (§4) passed.

## 4. Claim-validity checklist — the hypotheses a (J-iter) claim must satisfy

Run EVERY item; fail-closed (any miss ⟹ not a dial-mover). These are the exact feeds
the chain of §1 consumes.

**C1 — Named count, right shape.**  Delivers the level-2 near-diagonal count
    D^{(2)}(t) ≤ Q^{O(η)}·N₂·(N₂^{1/2} + N₂·2^{−t})        [SDAVG_FINAL §5.2],
for the two-fold iterated inverse-difference family (differences of difference-
quotients, P″≈(m′₁−m′₂)/2^{ν′}). The half-exponent / quadric (square-structure)
phenomenon (SDAVG_FINAL §2.2(i)) MUST be re-counted at level 2, not assumed away — it
recurs (the level-2 parameters re-organize along quadrics). A count that only controls
the linear/hyperbola witness (the k=2 special case) is insufficient: this is a k≥3
2-adic multiplicative VMVT case, a known wall (LEMMA_J2 §5).

**C2 — Genuine fixed power, uniform in Q (the fail-closed core).**  η is a FIXED η>0,
uniform for all Q=2^j ≥ Q₀ — not o(1), not per-fixed-ε, not ineffective, not
polylog. (SD-avg)_ε for every fixed ε>0 is ALREADY PROVED on the spread branch
(SDAVG_FINAL §4.3, geometric contraction to the η=0 wall); it moves NOTHING. Only a
fixed power that does not shrink with the ε-budget feeds Lemma S.

**C3 — Full uniformity in A and the family.**  Holds for every coefficient vector c on
every A with |A|≤Q^{2/3} that is γ-spread (γ<1/6) on [s₁,n], s₁=O(ηj), κ=max(3,s₁);
uniformly over the family F_ρ (AP step 2^κ, F=H/2^κ terms), over ALL unit cosets ρ, and
position-uniform. Spread-at-every-conductor-level with the SAME η (SIEVE §1.3 descent)
— else the unrestricted statement does not follow.

**C4 — Stratum / window range.**  Holds for v ≤ C=O(1) across the surviving window
    H ∈ [Q^{1/6−2η}·2^{−v}, Q^{2/3+2η}·2^{−3v}]           [SDAVG_FINAL §6].
Level-2 alone closes blocks with H ≥ Q^{1/3−…}·2^{−cv}; ALL battlefield blocks need the
level-3 analogous count (iterate once more, §5.2). State which blocks the claim covers.

**C5 — Shift/window bookkeeping compatible.**  The count must survive: (a) the
smoothing/Gallagher absorption of n^{it}, |t|≤T₀≍1, at cost (qT)^ε; (b) per-a
multiplicity ≤ Q^ε; (c) the linear twist e(βh′) riding free (Iwaniec 1974 Lemma 5,
arbitrary a₁ — AUDIT §2.2); (d) the congruence h′≡r (mod 8) restricting OUTER cosets
only; (e) the sign flip h′*=ε_r h′ as one fixed affine reparametrization. All ε-losses
absorb because σ=7/10 is bounded from 1 (ε-form admissible, WGEN §3 type ii).

**C6 — Transcends ℓ² (breaks the bent rigidity).**  Every ℓ²/CS/second-moment/amplifier
route evaluates EXACTLY at η=0: the (SD) kernel is a perfect bent function, |K̂(ξ)| ≡
√(q′/2^{v+2}) for all ξ, K⋆K̄ = (q′/2^{v+2})δ₀, and duality is an involution with no
length parameter (SD_ASSAULT Thm SD-1 + cor (a)–(c)). So the claim must inject
cancellation BEYOND ℓ²: phase of ĉ, additive structure of A−A against the 5-power
phase, or restriction at Q^{2/3}-support — equivalently a curve-restriction bound
(no c-mass of A aligns with {(d,h′): h′(h′+2^wd)≡dρ̄}, SDAVG_FINAL §6(b)) or a
structured-sign bound (|Σ_class ε̄₁ε₂| ≤ C^{1−c}, §6(c)). A claim reducible to "one
more exact ℓ²-identity" is auto-rejected — that is the fourth appearance of the rigidity
and it ties at η=0 every time.

## 5. Instant-verdict procedure (put a claim through this)

1. **GATE.** Run C1–C6. If any fails → VERDICT: *not a dial-mover*; at most it reproves
   (SD-avg)_ε (SDAVG_FINAL §4.3) — the dial does not move, b*=30/13, c*=2/15 stand.
2. **If GATE passes.** Set η′=η−o(1); pick ε‴<(12/13)η′. Compute
   E=9/13−(12/13)η′+ε‴, b*=(10/3)E, c*=1−2/b*, Δc*=2/15−c*. VERDICT: *real dial-mover*,
   c* → c*(η); report the milestones cleared (§3 table). Note whether the claim is
   level-2 (partial blocks) or level-2+level-3 (all blocks / full (SD-avg)).
3. **Boundary readings.** δ*≤0 (η′ swamped by ε‴) → no motion (M0 not cleared).
   E≤3/5 (η′≥1/10, and only under (DH-𝒲) across the whole window) → family-Lindelöf.

## 6. Provenance / fail-closed ledger

- ①: η′=η−o(1) — SDAVG_DICHOTOMY §9 line 346 [PROVED-route].
- ②: (SD-avg)⟹Δ_A≤Q^{1−η′} — AUDIT_LEMMA_S §5.2 v-slice [PROVED assembly]; Lemma S
  target Δ_A≤Q^{1−η} — SIEVE_2ADIC §1.1 [OPEN object; the thing (J-iter) would buy].
- ③ wedge δ*=(12/13)η′: re-derived here (12/13=(10/13)·(6/5)); matches SIEVE §1.2,
  SDAVG_DICHOTOMY §9 line 351, GM_COLLISION §6 frontier — three independent files.
- ④ b*=(10/3)E and the σ=7/10 degeneration: GM_COLLISION §6 [PROVED assembly];
  envelope-theorem pin is first-order (O(η′²) peak drift).
- ⑤ c*=1−2/b*: WGEN_PIECEWISE §5 Thm W-GEN″ [mechanism PROVED; P5b edge CITED].
- η=0 rigidity wall (why nothing here is free): SD_ASSAULT Thm SD-1 [PROVED, machine-
  exact j=16,18]; the A-process fixed point sits ON the η=0 boundary (SDAVG_FINAL §4.3).
- Standing dial UNMOVED today: b*=30/13, c*=2/15. No claim in-corpus clears the GATE;
  numerics (SD_ASSAULT §6: worst A at Q^{0.35}≪Q^{1/2}) say the truth supports η>0 but
  the methods are ℓ²-blind to it. This card fires the instant a claim clears C1–C6.
