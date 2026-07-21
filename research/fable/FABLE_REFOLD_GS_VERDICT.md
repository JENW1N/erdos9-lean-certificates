# FABLE_REFOLD_GS_VERDICT — fail-closed adjudication of (1) the RED-ε refold theorem and (2) the (GS) strike

(2026-07-21, session b3ba2db7, FAIL-CLOSED ADJUDICATOR. Inputs read in full:
FABLE_REFOLD_THEOREM.md, FABLE_GS_STRIKE.md; MATH_NOTES §§108–112 (§112 binding);
summaries 0/1. Independent re-verification of the GS covariance display run this session
(`scratchpad/verify_gs.py`). Grades PROVED / PROVED-numerics / CITED / CONDITIONAL / GAP /
REFUTED. DIAL UNMOVED (b*=30/13, σ=7/10, c*=2/15). Vault only. PENDING-AUDIT.)

---

## VERDICT UP FRONT

- **(1) Refold theorem: ACCEPTED.** Conclusion is stated EXACTLY as the (DH-pow)-CONDITIONAL
  density BOUND — not unconditional, not density zero. The C_var ≠ V* trap is flagged
  load-bearing; "on the full tower" and A1-supersession are both applied. No overstatement.
- **(2) (GS) strike: REDUCED / RESHAPED, not closed** — and honestly self-graded as such.
  The per-term subgroup-Gauss-sum framing is REMOVED (GS-E extends UT-1 unconditionally); the
  bag-divergence fear is REFUTED; a weak-δ partial is banked. The sharp constant V*≈0.05
  remains OPEN, now relocalized to the BGK-failing log-order corner d_r≍log r.
- **(3) (QF) residual after this workflow:** `{(GS-sharp)=(GS-open) in the log-order regime
  d_r≍log r} + {δ≤V* limiting lower tail (census-(4.3) genre)}`, with the per-term Gauss sum
  removed and `Var≤0.9363 ⟹ (QF) for δ>0.9363` banked (uniformity on the scalar ELEM<∞,
  PROVED on bags / PROVED-numerics overall).

---

## TASK 1 — the refold theorem's conclusion (does it overstate?)

**Checked against §112's binding correction. It does NOT overstate. ACCEPTED.**

- **Conclusion = the (DH-pow)-CONDITIONAL bound.** Theorem C5-1 (§5) reads
  `d̄(E9|odd) ≤ 9.766·C_var^{(ε)} + 0.0273`, with `4/c_F² = 625/64 = 9.765625` EXACT
  (re-verified: c_F=16/25, c_F²=256/625, 4·625/256=625/64=9.765625 ✓), and **(DH-pow) [OPEN]**
  displayed as exactly the hypothesis forcing `C_var^{(ε)}=o(1) ⟹ ≤ 0.0273+o(1)`. The
  unconditional fallback is displayed honestly: at the C3 sieve wall `C_var^{(ε)}=Θ(1)`,
  **no numeric value**, none beats B1. Both prohibited labels ("first unconditional #9",
  "density zero") are explicitly corrected fail-closed (§0, §5); the positive floor
  `1/65535 = 1.526·10⁻⁵` and the OPEN growing-pool census (4.3) are cited for why d̄=0 is NOT
  reached. **No "unconditional," no "density zero."**
- **C_var ≠ V\* trap: FLAGGED, load-bearing (§1 item 4, full remark §6).** Plugging
  V*≈0.0498 gives `9.765625·0.0498+0.0273 = 0.5136` (re-verified ✓), correctly labelled a
  category error on two counts (wrong leg; V* not banked / (GS)-conditional). Recorded so no
  downstream reader computes 0.5136 as "the bound."
- **"On the full tower": APPLIED** (§3 S2-2 property 1) as MANDATORY and load-bearing —
  without it S2-2's Consequence 1 would read as a false contradiction with the (W_c) C4 proves.
- **A1-supersession: APPLIED** (§7) — SUPERSEDED not HIGH, not DEBT, with the standing rider
  that the C2 leg rides at CITED grade and reverts to A1-DEBT if the census workflow reopens.
- Arithmetic spot-checks all exact: break-evens 0.0484 / 0.0718 / 0.0720; 19/55=0.34545 from
  `2−(21/11)(13/15)`; `(30/13)(13/15)=2`; δ_total=0.027325.

**One cosmetic note (non-blocking):** the displayed `+0.0273` slightly understates the exact
δ_total = 0.027325; harmless because (a) the exact 0.027325 is carried verbatim in §3/C1 and
(b) the 2.5·10⁻⁵ gap is absorbed by the o(1) in the collapse `≤0.0273+o(1)`. Fail-closed one
would print 0.0274; not a substantive overstatement of the result.

## TASK 2 — the (GS) strike: close, reduce, or obstruction?

**Verdict: REDUCED / RESHAPED (leg not closed) — faithfully self-graded.**

The strike's central finding is CONFIRMED: UT-1's unique-completion mechanism extends to the
diagonal joint subgroup H_r=⟨2⟩⊆(ℤ/rℤ)*. **Lemma GS-E** (`E⁺(H_r)≤d_r³ ⟹ S_r≤1/d_r`, no
Gauss sum) is a correct one-line unique-completion argument. **Lemma GS-BAG** (`Σ_d B(d)≤e²·3R
<∞`) is genuinely PROVED: σ(d)<2 (primes of order d divide 2^d−1, count <d, each ≥d+1) times
Romanoff (CITED) — re-derived, correct. So §3.4's asserted k≥3 bag-divergence is REFUTED. The
general mixed-order `ELEM<∞` is honestly held at PROVED-numerics only (0.9363, geometric decay
≈0.24/decade) — fail-closed, not overclaimed. The elementary majorant is ×19 lossy, so it buys
only (QF) for δ>0.9363; V*≈0.05 still needs the power-saving η>0, correctly relocalized to the
log-order corner d_r≍log r where the BGK hypothesis |H|>r^ε FAILS (Weil ≪√r is useless there).

**Independent re-verification of the key display (joint covariance at shared-order prime
pairs), computed this session from scratch:**

| r = ℓ·m | orders | d_r | E⁺(H_r) ≤ d_r³ | S_r ≤ 1/d_r | Cov = S_r − S_ℓS_m |
|---|---|---|---|---|---|
| 23·89 = 2047 | 11, 11 | 11 | 231 ≤ 1331 ✓ | 0.015778 ≤ 0.0909 ✓ | +0.0148 |
| 3·5 = 15 | 2, 4 | 4 | 28 ≤ 64 ✓ | 0.109375 ≤ 0.25 ✓ | **+0.0332** |
| 7·73 = 511 | 3, 9 | 9 | 153 ≤ 729 ✓ | 0.023320 ≤ 0.111 ✓ | **+0.0190** |
| 17·5 = 85 | 8, 4 | 8 | 120 ≤ 512 ✓ | 0.029297 ≤ 0.125 ✓ | **+0.0162** |
| 3·7 = 21 | 2, 3 (coprime) | 6 | 90 ≤ 216 ✓ | 0.069444 ≤ 0.167 ✓ | **+0.0000** |

Every bolded value **reproduces the strike's §2.1/§3.3 table EXACTLY** (bag pair 2047:
E⁺=231, S_r=0.01578; 3·5:+0.0332; 7·73:+0.0190; 17·5:+0.0162; coprime-order Cov=0). GS-E's
`E⁺≤d_r³` holds in every case with margin. The shared-period covariance is confirmed to be an
energy object with NO Gauss sum per term. **The strike's arithmetic is sound; its disposition
("reshaped, not closed") is faithful and fail-closed.**

## TASK 3 — exact residual open content of (QF) after this workflow

LQ-A was `{(i),(ii),small-δ}`; UNIFORM_TAIL shrank it to `{(GS)}+{δ≤V* tail}`; **this workflow
shrinks it to:**

1. **(GS-sharp) = (GS-open)** — a uniform power-saving `max_{k≠0}|Ĥ_r(k)| ≪ d_r^{1−η}`
   (η>0 absolute) for ⟨2⟩⊆(ℤ/rℤ)* **valid down to logarithmic order d_r≍log r**
   (|H_r|≪r^ε), the corner where BGK/Bourgain-Konyagin (hypothesis |H|>r^ε) FAILS. Grade
   **OPEN**, designated CITATION TARGET, UNVERIFIED. This is the sole hard core; it dominates
   the residual mixed-order `ELEM<∞` proof (which is otherwise a PROVED-numerics Romanoff
   extension).
2. **The δ≤V* limiting lower tail** — UNCHANGED census-(4.3) genre (structured cosets
   c≡0 mod 15; three-front shared core of §109). Second moments provably vacuous there.

**Removed / banked this workflow:** the per-term subgroup Gauss sum (replaced by GS-E energy);
the k≥3 bag-divergence (REFUTED by GS-BAG); and a **banked weak-δ partial** —
`Var(μ_W) ≤ 0.9363` unconditionally ⟹ **(QF) for δ>0.9363**, per-term rigorous via GS-E, its
uniformity resting only on the scalar `ELEM<∞` (PROVED on the equal-order-bag skeleton,
PROVED-numerics overall). **If (GS-sharp) is cited, UT-3 fires and (QF) is PROVED for every
δ>V*≈0.05, leaving the δ≤V* limiting-law tail alone.**

**Consistency across the two legs:** the refold's §6 insistence that V* is "not banked, it is
(GS)-conditional" is preserved and if anything reinforced — after the strike, V*-attainment is
(GS-sharp)-conditional (BGK log-order corner), still not banked; the 0.5136 plug remains a
category error. No conflict between the two deliverables.

---

## FAIL-CLOSED LEDGER

| item | disposition |
|---|---|
| Refold conclusion = (DH-pow)-CONDITIONAL bound | **ACCEPTED**; not unconditional, not density zero |
| C_var ≠ V* trap (0.5136 category error) | **FLAGGED load-bearing** (re-verified) |
| "on the full tower" + A1-SUPERSEDED | **APPLIED** (§3, §7) |
| Lemma GS-E (`E⁺≤d_r³`, no Gauss sum) | **PROVED** (re-verified across pairs incl. 2047) |
| Lemma GS-BAG (`Σ_d B(d)<∞`), §3.4 bag-divergence | GS-BAG **PROVED**; divergence **REFUTED** |
| GS covariance §3.3 table (3·5,7·73,17·5,coprime) | **RE-VERIFIED EXACT** this session |
| `ELEM=0.9363` general convergence | **PROVED-numerics** (honestly graded; rigorous general proof owed) |
| (GS) strike overall | **REDUCED/RESHAPED, not closed** |
| (GS-sharp)=(GS-open), log-order corner d_r≍log r | **OPEN** (BGK-failing; citation target) |
| δ≤V* limiting tail | **OPEN** (unchanged census-(4.3)) |
| banked partial: (QF) for δ>0.9363 | **PROVED** (per-term) / uniformity on ELEM<∞ |
| cosmetic: `+0.0273` vs exact 0.027325 | non-blocking (o(1)-absorbed; exact value carried) |

Neither deliverable overstates; both are internally consistent and fail-closed.
**DIAL UNMOVED (b*=30/13, σ=7/10, c*=2/15).** No new mathematics. Vault only. PENDING-AUDIT.
