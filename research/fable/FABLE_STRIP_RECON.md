# FABLE_STRIP_RECON — settling the strip/dial bookkeeping inconsistency
(2026-07-18, Fable recon agent. Fail-closed; every claim line-ref'd to the actual reduction.)

## 0. The flagged inconsistency
External expert: on [3/4, 25/32) the unconditional record is max b = 16/7 at σ = 3/4
(Chen 4/(1+σ) beats Huxley 3/(3σ−1) there; both decreasing), yet our notes bank
b* = 30/13 at σ = 7/10 — a point BELOW the strip OPEN_PROBLEM_9 §2 prints. Correct
observation; the resolution is (B), not (A).

## 1. Task 1 — the σ-range on which family DH is GENUINELY needed (from the reduction)
- The audited consumer is W-DH″ = WGEN_PIECEWISE.md §6: 𝒲 := **(1/2, 21/26)** — "Outside
  𝒲 the unconditional envelope already sits at ≤ 2" (Jutila b=2 on [21/26, 5/6], Huxley
  ≤ 2 above). AUDIT_WGENPW ln 132 CONFIRMS this arithmetic verbatim. Per-fixed-c: only
  𝒲_c = {σ : b_env(σ) ≥ 2/(1−c)} is needed, σ₋(c) = 1/2 + 3c/2; 𝒲_c ↑ 𝒲 as c ↓ 0.
  The ∀c>0 payout (⟹ P2-1 ⟹ E1 ⟹ #9 density zero) therefore needs DH on ALL of 𝒲.
- MATH_NOTES §39 (post-GM2, the dial's own note): "W-DH″ window after GM2: DH still
  needed on **(1/2, 21/26)** with the reduced peak." GM2 (GM_COLLISION.md) gives
  b(σ) = 15/(5σ+3) ≥ 20/9 > 2 on [7/10, 4/5] — it moved the envelope PEAK (7/3@5/7 →
  30/13@7/10), it never produced b ≤ 2 anywhere, so it CANNOT have moved the DH-needed
  left edge to 3/4.
- Top-edge movements are real and audited: TE-1 (21/26 → 11/14), FB-2 tier (i)
  (→ 29/37, mod listed debts), FB-2 tier (ii)/G5-paid (→ **25/32**, THEOREM_FB2 §0,
  MATH_NOTES §56).
- **Provenance of the bogus "[3/4" left edge:** RECON_FAMILY_DH bottom line 1 / point 3
  ("c → 0 needs b(σ) → 2 only on [3/4, 21/26)") was written under W13_CONSOLIDATION's
  plateau-pinning sentence — which WGEN_PIECEWISE §2.3 subsequently REFUTED (sup runs
  over ALL of [1/2, 1−η); §7 flag 2 explicitly supersedes the plateau sentence).
  TOP_EDGE_JUTILA ln 176/242 took its window from the stale RECON_FAMILY_DH line, not
  from WGEN_PIECEWISE §6; AUDIT_FB2 Lane 4 only checked that THEOREM_FB2's recollection
  of TOP_EDGE_JUTILA was faithful ("3/4-edge GM2" — an attribution GM2's own file never
  makes). The error then propagated: W-DH‴ (THEOREM_FB2 §0) → MATH_NOTES §§42-57 →
  OPEN_PROBLEM_9 §2.
- **ANSWER: DH is needed on (1/2, 25/32) — the strip includes σ = 7/10 and reaches down
  to (open) 1/2.** [(1/2, 29/37) without G5; (1/2, 11/14) at the TE-1-only tier.]
  OPEN_PROBLEM_9's "the ONLY gap is [3/4, 25/32)" is internally inconsistent on its
  face: its own parenthetical peak "30/13 at σ = 7/10" lies outside its printed strip.

## 2. Task 2 — what b* the dial c* = 1 − 2/b* is taken over
The FULL window, not the residual strip. WGEN_PIECEWISE §2.2: threshold is
sup_{σ∈[1/2,1−η)} b_eff(σ); §2.3 PROVES the plateau-only reading fails (δ(σ*) < 0 at
any σ* injects x^{κ/4} into (CORE); "the plateau-only reading c > 1/8 is REFUTED").
MATH_NOTES §39: post-GM2 envelope sup = 30/13 at σ = 7/10 ⟹ **c* = 1 − 2/(30/13) =
2/15, correct as banked**. The expert's proposed c* = 1 − 2/(16/7) = 1/8 (arithmetic
right) is exactly the refuted plateau reading: at c = 1/8, σ = 7/10 gives
b(1−c) = (30/13)(7/8) = 105/52 > 2 — (CORE) is destroyed from BELOW the strip. No gain
exists; 2/15 is not pessimistic.

## 3. Chen recon check (task 3c)
CONFIRMED banked: RECON_CHEN73 §1 — Chen arXiv:2507.08296 Thm 1.4,
Σ_{χ mod q} N(σ,T,χ) ⪅ (qT)^{4(1−σ)/(1+σ)}, ALL σ ∈ [1/2,1], general q incl. 2^j,
all-χ sum, effective, PRIMARY-VERIFIED (ε-loss, absorbable for σ ≤ 7/9 per §2).
Side note: the expert's "16/7 record on the strip" is the PUBLISHED record; our banked
on-strip record is better — GM2's 15/(5σ+3) < 4/(1+σ) for σ > 3/5, giving sup 20/9 at
σ = 3/4 on [3/4, 25/32). Irrelevant to the dial either way (pinned at 7/10).

## 4. Corrections to fold in (bookkeeping only; no theorem changes)
1. OPEN_PROBLEM_9.md §2: strip [3/4, 25/32) → **(1/2, 25/32)** (uniformity clause and
   "width-1/32" sentence need rewording; the width is 9/32, of which [3/4, 25/32) is
   the hardest 1/32 — everything below 3/4 is nearer the mean-value edge but still open).
2. THEOREM_FB2 W-DH‴ statement + MATH_NOTES §§42, 43, 55-57: left edge [3/4 → (1/2
   throughout. All TOP-edge shrinks (TE-1, FB-2, G5) are unaffected and stand.
3. RECON_FAMILY_DH bottom lines 1/3: stamp SUPERSEDED-by-WGEN_PIECEWISE §2.3/§6 (the
   plateau-era source of the propagated left edge).
Orthogonal standing caveat (unchanged by this recon): W-DH‴'s ∀c>0 payout still carries
the E7/F1b b ≤ 2 edge-source flag near σ = 1 (AUDIT_FB2 F1 correction, P5B_RECON).

RECONCILIATION: [B: 30/13 stands, strip mis-stated — banked c* = 2/15 is CORRECT (the 16/7 ⟹ 1/8 reading is WGEN_PIECEWISE §2.3's refuted plateau-only reading); OPEN_PROBLEM_9/W-DH‴'s left edge 3/4 is a stale RECON_FAMILY_DH plateau-era artifact]; the exact #9-relevant σ-strip is [(1/2)⁺, 25/32) — i.e. (1/2, 25/32), open at 1/2, and it INCLUDES σ = 7/10.
