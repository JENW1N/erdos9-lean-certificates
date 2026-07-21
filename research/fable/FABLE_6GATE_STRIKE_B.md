# FABLE_6GATE_STRIKE_B — does (CD4)-in-hand feed a DENT (b = 30/13 − δ) via the DC/DD conversion calculus?

(2026-07-21, session b3ba2db7. STRIKE B, run **independently of** the 6-gate map
(FABLE_6GATE_MAP.md = strike A, which places (CD4) on the SD-avg / C1–C6 axis). This page
asks the orthogonal question: does (CD4) convert to a **dent** on the mass-accounting
**η-axis** (6.6)_η via Theorem DD? Sources re-read from disk IN FULL this session:
MATH_NOTES §107 (Thm DC), §111 (Thm DD PROVED/BANKED), §113 (R3ε CLOSED, (CD4) LANDS);
FABLE_DD_AUDIT §1–§5 (the b_direct chain + reprice rule); FABLE_CRUX_SYNTHESIS §6 (W6 =
M-inflated column energy, the pair-ℓ² wall/target endpoints + Jensen floor); FABLE_6GATE_MAP
§0/§2 (the N₂=F⁴ identification and the η=0 reading); FABLE_D1_VERDICT §4. §94 discipline
enforced: the R3ε pin's germ-content exposure is named where it bears, and the negative
verdict here is shown to NOT rest on it. Grades PROVED/CONDITIONAL/GAP. Exact arithmetic:
`scratchpad/cd4_eta_check.py` (Fractions only; all checks pass). DIAL: b* = 30/13, σ = 7/10,
c* = 2/15 — UNMOVED. NO PUBLISHING — vault only.)

---

## §0. VERDICT UP FRONT

**η(CD4) = 0 exactly. Since 0 < 53/65 = η₀, (CD4) sits BELOW the DD threshold — it is
worthless for the dial. NO DENT. The deficit is the ENTIRE gap, 53/65.**

```
CD4-DELIVERS-η=0  ∧  η₀=53/65  ⟹  NO-DENT  ∧  DIAL-UNMOVED
deficit = η₀ − η(CD4) = 53/65 − 0 = 53/65   (the full interpolation gap, the whole factor M)
```

**Why it is exactly η = 0 (three independent readings, all agreeing):**

1. **Strike-A identification (arithmetic-exact).** (CD4) = E₄ ≪ polylog·(F⁶ + F⁸·2^{−L})
   with N₂ = F⁴ IS the level-2 near-diagonal count `D^{(2)}(t) ≤ Q^{O(η)}·N₂·(N₂^{1/2} +
   N₂·2^{−t})` at **Q^{O(η)} = polylog ⟺ η = 0** (FABLE_6GATE_MAP §0). The "F⁷→F⁶·log"
   gain is the trivial-to-diagonal step; nothing lies past it.
2. **The pair-ℓ² wall (CRUX §6.1).** On the canonical axis the ordinary large sieve gives
   Σ_{i≠j}|G_ij|² ≪ **M·(Q_I R)** = the η=0 endpoint of (6.6)_η; the flat target (η=1) is
   Q_I R; the gap is EXACTLY the factor M. (CD4)/E₄ is the M-inflated column energy — it
   lands **on** the η=0 wall, not below it.
3. **The Jensen floor + the coherent adversary (CRUX §6.2, DD_AUDIT §2).** Σ|G_ij|² ≥
   G_off²/R² has its floor at the flat level, and the value-selected coherent column 𝒟*′
   **saturates** Σ_{i≠j}|G_ij|² ≍ M²Q_I = the η=0 wall (at R≍M), *violating (6.6)_η for
   every η>0*. E₄ is a fourth-moment ℓ² energy — the exact object 𝒟*′ saturates — so it
   provably **cannot** exceed η=0.

**(CD4) is on the CORRECT axis (DD), and still delivers nothing.** By the reprice rule
(DD_AUDIT §4) a pair-ℓ² fragment is graded by DD (threshold 53/65), never by DC's γ₀=13/30.
E₄ is precisely a pair-ℓ² object, so DD is the right converter — and it prices (CD4) at the
wall. (The map's C6 line already flagged E₄ as "the archetype of one more exact ℓ²-identity,
auto-rejected"; this page supplies the exact η that flagging corresponds to.)

---

## §1. THE DD AXIS AND ITS THRESHOLD (the ruler)

Canonical pair-ℓ² axis, M-dent normalization (DD_AUDIT §1, erratum DD-E1):

```
(6.6)_η :  Σ_{i≠j} |G_ij|²  ≪  X^ε · M^{1−η} · Q_I · R
           η = 0  →  M Q_I R   (ordinary large sieve = WALL = standing dial)
           η = 1  →    Q_I R   (flat target ⟹ b = 2)
```

Rider-free Cauchy → branch-2 R_I ≪ M^{3−η}Q_I/V⁴ → ρ-free collapse e_off = 1+μ(3−η−4σ) →
zero-detector conversion, at σ = 7/10 (μ=1/2 sup branch, η ≥ 1/5):

```
b_direct(7/10, η) = (11 − 5η)/3 .
```

Threshold: (11−5η)/3 = 30/13 ⟺ 143 − 65η = 90 ⟺ **η₀ = 53/65** (EXACT; verified
`cd4_eta_check.py` §1). Endpoints: b_direct(7/10,1) = 2 ✓. **Dial moves iff η > 53/65
(strict).** Milestones (DD_AUDIT §1 witnesses): η = 53/65 → TIE (b*=30/13, c*=2/15,
unmoved); **η = 13/15 → strip-peak b* = 9/4 at σ*=11/15, c* = 1/9** (first genuine dent);
η = 1 → b = 2. This is the currency in which any (CE)/mass-accounting / (6.6)_η partial —
including (CD4) — must be weighed.

---

## §2. TRACING (CD4) ONTO THE η-AXIS (the measurement)

**Object.** (CD4): E₄ ≪ polylog·(F⁶ + F⁸·2^{−L}), N₂ = F⁴. Two terms:
- **diagonal** F⁶ = N₂^{3/2} — the ℓ²-diagonal / large-sieve value;
- **off-diagonal** F⁸·2^{−L} = N₂²·2^{−L} — the near-diagonal shells, geometric decay in
  the distance parameter t = L.

**Match to (6.6)_η.** In trace-frame currency the η=0 wall is the diagonal
Σ|G_ij|² ≍ M Q_I R ↔ F⁶ (CRUX §6.1). So M^{1−η}Q_I R ↔ F⁶·M^{−η}, and reading η off a term
F^k means η = 6 − k as a saving *below* the F⁶ wall that holds **uniformly over the whole
sum** (i.e. for every L):

| term of (CD4) | exponent (f-units) | implied η | reading |
|---|---|---|---|
| diagonal F⁶ | 6 | 6 − 6 = **0** | sits ON the wall |
| off-diag F⁸·2^{−L} | 8 (before 2^{−L}) | 6 − 8 = −2 | ABOVE the wall; 2^{−L} only drags it DOWN TO F⁶, never below |

The bound is a **sum**, so the ℓ² energy is **floored by the diagonal F⁶ for every L** — the
2^{−L} decay, however strong, cannot push the *whole-sum* bound below the F⁶ = η=0 floor.
The off-diagonal decay is the standard near-diagonal geometry every ℓ² energy already
enjoys; it supplies no *fixed power saving in the modulus M*, which is what (6.6)_η demands.

```
η(CD4) = 0   (exact; = the large-sieve wall = the Jensen floor = the 𝒟*′-saturated value)
```

**Nominal record it yields:** b_direct(7/10, 0) = **11/3 ≈ 3.667** — not merely below
threshold, it is *above the standing envelope* 30/13 ≈ 2.308. At η=0 the direct axis is the
wall itself and contributes nothing even before comparison. (`cd4_eta_check.py` §2–§3.)

**γ-axis cross-check (in case one mis-grades E₄ as a sup/R^{2−γ} fragment).** The rider-free
Cauchy sends η → γ = η/2, so γ(CD4) = 0 < 13/30 = γ₀ (DC). No dent on the γ-axis either — but
this is the WRONG axis for a pair-ℓ² object; quoting γ₀ against E₄ is exactly the overpricing
§111/DD_AUDIT §4 forbid. Both rulers return the wall. (`cd4_eta_check.py` §5.)

---

## §3. THE EXACT DEFICIT, AND WHAT WOULD PUSH IT OVER

**Deficit.** η₀ − η(CD4) = **53/65 − 0 = 53/65 ≈ 0.8154** — the entire M-factor interpolation
gap. (CD4) closes **0** of it. Even the first genuine dent (η = 13/15 → b* = 9/4) requires a
jump of 13/15 in η from a base of 0; the full target b=2 requires η = 1.

**The additional gate.** A dent needs a *genuine fixed power saving* η > 53/65 on the pair-ℓ²
sum Σ_{i≠j}|G_ij|², i.e. beating 𝒟*′'s coherent saturation Σ|G_ij|² ≍ M²Q_I by a factor
M^{53/65+}. Because 𝒟*′ is an **ℓ²-coherent** adversary and E₄ is an **ℓ² energy**, no further
second-moment / fourth-moment / amplifier identity can get there — that is the C6 wall of the
6-gate (transcend ℓ², break the SD-1 bent rigidity; FABLE_6GATE_MAP §2/C6). Concretely, only
one of the two disjoint OPEN inputs pushes it over:

- **(A) a selection ⇒ pair-mass constraint** proving (6.6)_η with η > 53/65 directly — the
  C6 / SD-1-rigidity-breaking axis (Route 1). OPEN; (CD4) supplies none of it.
- **(B) the (CE)/POL-FRAME mass-flatness closure** delivering the same pair-ℓ² bound at
  η > 53/65 (Route 2, Stage β). OPEN; independent of the 6-gate by Lemma HJ; not fed by (CD4).

Neither is an ℓ² identity, and (CD4) — being the ℓ² energy 𝒟*′ saturates — is structurally
incapable of producing either. The **first milestone worth naming** is η = 13/15 (b*=9/4,
c*=1/9); the deficit *even to the TIE* at η₀ = 53/65 is the whole 53/65.

---

## §4. FAIL-CLOSED LEDGER

- **PROVED / cross-checked this strike** (no new math; `cd4_eta_check.py`, Fractions, all
  pass): the DD law b_direct(7/10,η)=(11−5η)/3 and threshold η₀=53/65 (re-derived);
  η(CD4)=0 by three concordant readings (Strike-A η=0 count; CRUX §6.1 M-wall; CRUX §6.2
  Jensen floor + DD_AUDIT §2 𝒟*′ saturation); the deficit 53/65; b_direct(7/10,0)=11/3;
  the γ-axis cross-check γ(CD4)=0<13/30.
- **§94 EXPOSURE — checked and does NOT bind here.** (CD4)'s landing carries the R3ε pin's
  germ-content/model-fidelity clause (FABLE_6GATE_MAP §5, D1_VERDICT §6). The **negative**
  verdict of this page does not depend on that clause: η(CD4)=0 is a structural floor (large
  sieve = Jensen floor = 𝒟*′-saturated), so even a fully kernel-independent (CD4) still
  delivers η=0. The exposure would only matter to a *positive* claim; there is none to flag.
- **NOT claimed:** any η > 0; any dent; any dial motion; any closure of C6 or (CE)/POL-FRAME.
  This page measures; it does not close.
- **Corrected temptation:** reading the F⁸·2^{−L} off-diagonal decay as an η-fragment. It is
  not — it sits *above* the F⁶ wall and the sum is floored by the diagonal; the 2^{−L} is
  near-diagonal geometry, not a modulus power saving.

**Consistency with strike A:** strike A found (CD4) pays C1 at η=0 on the SD-avg axis; strike
B finds (CD4) delivers η=0 on the DD mass-accounting axis. Same number, both axes: **(CD4) is
the η=0 wall, wherever you measure it.** No dent from either route.

**DIAL: b* = 30/13 at σ = 7/10, c* = 2/15 — UNMOVED. NO PUBLISHING — vault only.**
