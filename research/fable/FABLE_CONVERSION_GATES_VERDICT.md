# FABLE_CONVERSION_GATES_VERDICT — fail-closed adjudication of gates (G1)/(G2) for the A6 conversion pair

**VERDICT: GATES NOT CLEARED — NO ADOPTION. (G1) FAILS: NOT EXECUTED (the blind-derivation deliverable does not exist). (G2) is DISCHARGED CLEAN on both axes — γ honestly CORNER-CAPPED with a corrected pair, η STRIP-UNIFORM with a corrected milestone table, and the two strips cross-reconcile EXACTLY — but adoption required (G1) ∧ (G2). Therefore DC's γ₀ = 13/30 and DD's η₀ = 53/65 REMAIN THE OPERATIVE GRADING THRESHOLDS. The REGISTERED-PENDING object is SUPERSEDED: the point tables 30/(8+18γ) and 30/(10η+7) are replaced by the G2-corrected pairs (§3), and (G1) is RE-TARGETED at the corrected pairs. HOT-band rule stays in force with the corrected conditional promise (§4). DIAL: b\* = 30/13 at σ = 7/10, c\* = 2/15 — UNMOVED.**

(2026-07-21, session b3ba2db7, fail-closed adjudication per FABLE_B1_DIAL_VERDICT §2.4. Sources read IN FULL this session: FABLE_G2_GAMMA_STRIP.md, FABLE_G2_ETA_STRIP.md, FABLE_B1_DIAL_VERDICT.md (conversion §§1.2–1.3, 2, 3 = the withheld candidate), MATH_NOTES §118 entry. FABLE_G1_BLIND.md: SOUGHT AND ABSENT (§1). Fresh instrument: `FABLE_CONVERSION_GATES_VERDICT_check.py` (vault; scratchpad original `gates_verdict_check.py`) — no code shared with any prior script, exact Fractions: **ALL 172 CHECKS PASS**. §94 discipline. THE DIAL DOES NOT MOVE IN THIS WORKFLOW. Vault only.)

## §0. Gate scoreboard

| gate | deliverable | outcome |
|---|---|---|
| (G1) blind fresh-session confirmation | FABLE_G1_BLIND.md | **FAILED — NOT EXECUTED** (file absent; nothing to compare) |
| (G2-γ) executed σ-strip | FABLE_G2_GAMMA_STRIP.md (28321/28321) | **CLEAN — CORNER-CAPPED**, corrected pair supplied |
| (G2-η) executed σ-strip | FABLE_G2_ETA_STRIP.md (2325/2325) | **CLEAN — STRIP-UNIFORM**, corrected milestones supplied |
| cross-strip reconciliation | η-file §4 prediction vs γ-file §4 | **EXACT AGREEMENT** (re-verified, §2.3) |
| adoption (G1 ∧ G2) | — | **NO** |

## §1. (G1): FAILED — the blind derivation was never delivered

Exhaustive search (directory listing, `find` over ~/Documents, Spotlight, git status of the vault repo): **no FABLE_G1_BLIND.md and no file matching \*G1\*/\*BLIND\* of this workflow exists.** (FB2_G1\*.md are the unrelated FB-2 objects from §§103–105.) There is no blind derivation to compare threshold-by-threshold against 30/(8+18γ) and 9/(10η+7) (≡ b = 30/(10η+7) in b-units); the confirmation demanded by DIAL_VERDICT §2.4 ("fresh session, no shared scripts, digest + bank only") is unmet. Both G2 files independently concur (G1) is OPEN: γ-file ledger (b), η-file §5 ("does not count as (G1), per B1_DIAL_VERDICT §2.3 ground 1" — session family b3ba2db7, same as this file). Fail-closed: a missing gate deliverable is a failed gate. No divergence diagnosis arises — there is nothing to diagnose against.

**Materially, the (G1) target has also MOVED (§2):** a blind derivation confirming the registered point tables verbatim would now confirm objects G2 has shown are not the family statements. (G1) must be re-issued against the corrected pairs (§5, re-targeted spec).

## §2. (G2): both strip analyses adjudicated CLEAN

**2.1 γ-axis (CORNER-CAPPED — the honest variant permitted by the gate).** The candidate table is CONFIRMED as the σ = 7/10 point price and generalized: b(σ,γ) = max(2, min(3/(2−σ), 15/(5σ+3), 3/D)), D = 2(2σ−1)+6γ(1−σ); executed sup/inf equals the closed form at every grid point; DC's 1/γ subsumed pointwise for γ < 2/3 (σ-free — re-verified exact). The cap is the sliding-Ingham corner at σ_c(γ) = (4−6γ)/(5−6γ) < 7/10, where the k = 2 peak is uncut and no tool in the route's set escapes it — a genuine strip-record cap, correctly diagnosed, with exact certificates (factorization −2(18γ−5)(3γ−2); both strict comparisons). Corner sweep complete (σ-edges, conductor/U-regimes with the ρ = 1 legal-attainment identities, ρ₀-consumer, block scales); the new DC-E1-genre display corner (G2-E1, active exactly on γ ∈ (1/3, 1/2], σ-free) is priced and NON-BINDING — erratum note, not a defect. CLEAN.

**2.2 η-axis (STRIP-UNIFORM).** Registered table = exact σ = 7/10 slice of b_A6(σ,η) = max(2, 3/(σ+η)) on the cut range η ≥ 2(1−σ); no σ-corner, conductor, block-scale, effective-length, or ρ₀ corner caps it (the kν̂ ≤ 1 scope wall and the cut threshold are the SAME wall — no hidden corner between). DD strictly dominated on the whole cut range (quadratic certificate D(σ,2−2σ) = σ(1−2σ) < 0, D(σ,1) = 2(2σ−1)(σ−1) < 0, convexity — re-verified at endpoints and interior points). The record milestones move because the record witness migrates DOWN-strip to the cut boundary σ\* = 1−η/2, where the witness value is the UNCONDITIONAL Ingham envelope (record robust; premise only caps σ > σ\*). DD-E1 discipline maintained (M-form; the Q_I-gloss fail-open witness 6/11 < 3/5 re-verified). CLEAN.

**2.3 Cross-strip reconciliation — EXACT.** The η-file's independent γ-side prediction (§4: record (5−6γ)/(2−2γ) at σ\* = (4−6γ)/(5−6γ), tie 30/13 at 5/18, full target γ = 1/2, sample 24/11 at 7/18) coincides IDENTICALLY with the γ-file's executed result. Re-verified in exact fractions (instrument, xstrip block). The reconciliation precondition the η-file imposed ("if the γ-side G2 lands elsewhere, reconcile before adoption") is SATISFIED. The same peak-migration mechanism (record witness at the cut/cross boundary, down-strip of 7/10) appears on both axes — structural consistency, not coincidence.

## §3. The corrected registered object (SUPERSEDES the point tables; adjudicator re-verified, 172/172 exact)

Tie-points re-verified by this file's fresh instrument (all exact Fractions): candidate ties 30/13 at γ = 5/18 and η = 3/5; candidate b = 2 at γ = 7/18, η = 4/5 (point-level only); γ₂(7/10) = 5/18, γ₂(25/32) = 1/14; σ_c ∈ {7/10, 2/3, 1/2} at γ ∈ {5/18, 1/3, 1/2}; strip-record strictness both directions on (5/18, 1/2); every γ-table and η-table row incl. c\*-values; boundary tie 3/(2−σ\*) = 3/(σ\*+η) = 6/(2+η); DD threshold (4σ²−7σ+4)/(2−σ) = 53/65 at 7/10; stakes 27/47 → 90/47 < 2 vs record 90/43; DD witnesses 130/61 < 30/13, 90/43 < 9/4, 120/59 < 74/35; G2-E1 locus γ ≤ 1/3 σ-free; HOT bands nonempty.

**γ-axis (conditional on (G_off^γ), riders = DC's + B1-R1 quantifier-uniform + ρ₀-scope):**
- per-σ price: b(σ,γ) = max(2, min(3/(2−σ), 15/(5σ+3), 3/(2(2σ−1)+6γ(1−σ)))), σ ∈ (1/2, 25/32); registered 30/(8+18γ) = its σ = 7/10 column (point-CORRECT, family-INSUFFICIENT).
- **strip record: b\*(γ) = 30/13 (γ ≤ 5/18); (5−6γ)/(2(1−γ)) (5/18 < γ < 1/2); 2 (γ ≥ 1/2)**, at σ_c(γ) = (4−6γ)/(5−6γ); c\*(γ) = (1−2γ)/(5−6γ).
- Thresholds: **γ₀′ = 5/18 SURVIVES** (tie 30/13 exactly); **b = 2 endpoint 7/18 → 1/2** (record level; = DC's endpoint).

**η-axis (conditional on (6.6)_η, M-dent normalization per §111; riders = DD's verbatim):**
- per-σ price: b_A6(σ,η) = max(2, 3/(σ+η)) on the cut range η ≥ 2(1−σ); registered 30/(10η+7) = its σ = 7/10 slice.
- **strip record: b\*(η) = 30/13 (η ≤ 3/5); 6/(2+η) (3/5 < η < 1); 2 (η = 1)**, at σ\*(η) = 1−η/2; c\*(η) = (1−η)/3.
- Thresholds: **η₀′ = 3/5 SURVIVES** (tie 30/13 exactly, at σ = 7/10); **b = 2 endpoint 4/5 → 1** (record level). Corrected milestones: 9/4 at η = 2/3 (was DD's 13/15); 15/7 at η = 4/5 (the point-table "full target" — corrected); 90/43 at η = 13/15 (c\* = 2/45); full target ONLY at η = 1.

Both corrected records remain strictly below the operative DC/DD records on their improving ranges (re-verified), so both thresholds 5/18 and 3/5 carry unchanged meaning — only the DEPTH of the conditional dent is corrected (shallower than the point tables promised for γ > 5/18; η-depth corrected at record level for η > 3/5).

## §4. DECISION

1. **OPERATIVE (unchanged): Theorem DC, γ₀ = 13/30, b(γ) = max(2, 1/γ); Theorem DD, η₀ = 53/65, b_direct(7/10,η) = max(2, (11−5η)/3).** The §111 reprice rule keeps these thresholds. Nothing is adopted today.
2. **REGISTERED-PENDING (updated in place):** the corrected pair of §3 REPLACES the point tables as the pending object (γ-file ledger (a) executed; η-file ledger (a) executed). The superseded point-table milestones (b = 2 at 7/18 / 4/5) must not be quoted as family statements anywhere downstream.
3. **HOT-BAND RULE (still mandatory, fail-closed both directions):** bands UNCHANGED — γ ∈ (5/18, 13/30], η ∈ (3/5, 53/65]; incoming windows there are graded UNMOVED under DC/DD and flagged HOT-PENDING-CONVERSION. **No regrade today.** Regrade instruction, CONDITIONAL on (G1)-corrected clearing: HOT-PENDING windows become dents retroactively to the CORRECTED record values b\*(γ) = (5−6γ)/(2(1−γ)) / b\*(η) = 6/(2+η) — NOT to the point-table values; c\*-credit per §3.
4. **Errata registered:** G2-E1 (γ-file §5(v)) alongside DC-E1 — unsplit display illegal at binding m̂ exactly for γ ∈ (1/3, 1/2), priced, non-binding. DD-E1 M-form mandate REAFFIRMED: the Q_I-gloss fail-opens (over-credits); all future η-axis consumption in M-dent form only.
5. **Rejected residue (standing):** the "1/4" fixed-point and "1/3" cruder claims remain un-adopted/un-registered.

## §5. What remains: (G1) alone — RE-TARGETED spec

One gate stands between the corrected pair and adoption. Launch (G1)-corrected as a genuinely fresh session (OUTSIDE family b3ba2db7, no shared scripts, digest + bank only — B1-BANK-1/-11, Theorem DC/DD displays, the classical pieces). It must blindly derive and confirm, threshold-by-threshold in exact fractions: (i) B1-F1 (squared-only gap, sup 2/3 on (11/36, 7/18)) and B1-R1 (all-powers repair); (ii) both per-σ closed forms of §3 incl. the cut conditions γ₂(σ) = (4−5σ)/(6(1−σ)) and η > 2(1−σ); (iii) both strip records with knees {5/18, 1/2} and {3/5, 1}, peak loci σ_c(γ)/σ\*(η), and the milestone values (9/4 at η = 2/3; 90/43 at 13/15; 24/11 at γ = 7/18); (iv) the ties 30/13 at γ = 5/18 and η = 3/5. ANY divergence from §3 = gate fails again; diagnose which derivation is right before any re-registration. On (G1)-corrected PASS: adopt γ₀′ = 5/18 / η₀′ = 3/5 with the RECORD tables, supersede DC/DD as prices on their ranges (record = min), update §111's reprice thresholds, and execute the §4.3 retroactive regrade.

## §6. Fail-closed inventory

**PROVED this file (fresh instrument, 172/172 exact):** every §3 tie-point, both strictness certificates, the cross-strip identity, DD-dominance endpoints + interior, G2-E1 locus, stakes arithmetic, HOT-band nonemptiness, per-σ slice regressions at σ = 7/10. **ACCEPTED:** both G2 deliverables with their verdicts, corner inventories, errata, and ledgers (corrections adopted into the pending object per §4.2). **FAILED:** gate (G1) — not executed. **WITHHELD (consequence):** adoption of 5/18 / 3/5; DC 13/30 and DD 53/65 remain operative. **NOT claimed:** any dent (𝒟\*′ stands; every §3 line is CONDITIONAL on (G_off^γ)/(6.6)_η exactly as DC/DD); any unconditional content; any change to DC/DD as prices of their own chains; POL-SAT/POL-FRAME motion. **Ledger owed on acceptance:** (a) file this verdict as the §2.4 gate adjudication; update §118's REGISTERED-PENDING entry to the corrected pair with THIS file + both G2 files as its certificates; (b) launch (G1)-corrected per §5; (c) triage instruction: HOT-PENDING-CONVERSION flags continue; (d) MATH_NOTES entry citing this file.

**DIAL: b\* = 30/13 at σ = 7/10, c\* = 2/15 — UNMOVED. NO PUBLISHING — vault only. Script: `FABLE_CONVERSION_GATES_VERDICT_check.py`, ALL 172 CHECKS PASS.**
