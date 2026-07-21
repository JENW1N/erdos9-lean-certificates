# FABLE E251 BUILD-STATE — Lean compile truth for the GPT/codex Erdős-251 workspace

Mined: 2026-07-21 00:00 EDT (rollout timestamps below are UTC; disk mtimes are EDT).
Workspace: `/Users/john/Documents/erdos problems attempt gpt suggestions/` (Lean 4.19.0, mathlib pinned, `lakefile.toml`).
Sources: 200+ rollout files under `/Users/john/.codex/sessions/2026/07/**` (21,047 lean/lake-touching exec events extracted, deduped), cross-checked against the live filesystem (file SHA-256, `.olean` mtimes, git state) at mining time.

Evidence grades used here: **exit-0-in-log** (captured `"exit_code":0` or "Build completed successfully" in the rollout) > **artifact** (`.olean` newer than its `.lean` on disk) > **agent-claim** (agent said so; no display). Per fail-closed discipline, agent-claims are listed but never counted as verification. Note: the codex exec tool is yield-based (scripts often return after a 10s yield with empty output while the process continues), so many successful builds have their evidence in later poll events or only as artifacts — in-log exit codes undercount successes but never fake them.

---

## 1. Build timeline (lean/lake exec events on the Erdos251 workspace)

Per-day aggregate (UTC days; "err" = events whose captured output contains a Lean `error:`; "ok-in-log" = events with in-band "Build completed successfully"):

| UTC day | lake/lean execs | errors captured | ok-in-log | Notes |
|---|---|---|---|---|
| 07-12 | 220 | 2 | 1 | Workspace bootstrap (toolchain 07-11 23:59, lakefile 04:00). **First full `lake -K maxJobs=1 build` success 05:42:27Z** (parent session). |
| 07-13 | 73 | 0 | 0 | Steady module growth; successes evidenced via polls/artifacts. |
| 07-14 | 118 | 0 | 0 | Adaptive* module wave. |
| 07-15 | 82 | 1 | 0 | AdaptiveQuarterCollision* wave. |
| 07-16 | 92 | 0 | 0 | Support/Representative wave. |
| 07-17 | 4 | 0 | 0 | Near-idle. |
| 07-18 | 194 | 31 | 15 | Heaviest verified day. Full-package `lake -K maxJobs=1 build Erdos251` OK at 08:07:25Z, 09:35:25Z, 09:40:12Z, 11:32:22Z, 11:56:03Z, **16:19:55Z (last full-package OK before tonight)**. Named-target OKs incl. `...RepresentativeHighModesPrime` 14:51:02Z. Error bursts were in-progress proof repair, all cleared same-day. |
| 07-19, 07-20 (day) | 0 | 0 | 0 | Campaign idle ~29h (matches Σ-pause window). |
| 07-21 (tonight, = 07-20 evening EDT) | 60 | 3 | 0 | Detailed below. All three captured error events resolved with exit-0 evidence by 03:46Z. |

Parent thread: `rollout-2026-07-11T23-55-10-019f5476-f4de...` (41,364 lines and growing), objective: "work on proving a resolution for PrimeHafBlockConjecture so the proof can be complete" — running continuously since 07-11, 17.9M tokens, ~112h agent-time.

## 2. Tonight in detail (2026-07-20 EDT / 07-21 UTC)

| EDT | UTC | Session/agent | Event | Evidence |
|---|---|---|---|---|
| 21:23 | 01:23 | `21-23-35` "Planck" (/root/escape_bypass/external_tree_audit) | Read-only audit of John's own `/Users/john/Documents/Erdos Problems Attempt` tree for anything advancing 251; verdict 01:34Z: nothing there upgrades conditional T2 → analytic T1; MATH_NOTES "dyadic entropy conjecture" graded redundant-stronger-meta-conjecture. | agent report (read-only; no builds) |
| 21:29–22:04 | 01:29–02:04 | `18/15-55-52` | Repeated `lake env lean Erdos251/...LowestShellCohomology.lean` + `lake -K maxJobs=1 build` (01:53Z); Cohomology cycle-space/coboundary no-go module finished, imported by root. | olean 21:55 EDT; sha on disk `4a0455d1...` |
| 21:47–22:56 | — | `18/15-54-06` | `CriticalCongruentStringHalfBlocks.lean` (terminal two-lift half-block criterion) + read-only docs audit (02:23Z lists 7 wording corrections for the .md files, "No files were edited"). | olean 22:56 EDT |
| 22:12 | 02:12:09 | `18/15-57-43` | **Error (exit 1)**: `LogCarryOscillationBarrierAverage.lean` → "object file ...LogCarryOscillationBarrier.olean does not exist" (dependency not yet built — ordering, not math). Fixed by `lake build Erdos251.LogCarryOscillationBarrier`. | exit-1 then oleans 22:21 / 22:49 EDT |
| 22:51 | 02:51:24 | parent `/root` | Serial `lake -K maxJobs=1 build` of the project. | root `Erdos251.olean` built 23:01 EDT (artifact) |
| 23:08 | 03:08:32 | `18/15-55-52` | **Axiom audit #1, exit 0**: 6 theorems (oscillatingLogCarryGap_hasRationalSum, ..., primeSeriesValue_irrational_of_halfBlockConjecture) all `[propext, Classical.choice, Quot.sound]`, + `Lean.ofReduceBool` on the two secondShell* (native_decide). | exit-0-in-log |
| 23:11–23:12 | 03:11–03:12 | parent | Spawns tonight's three forks: **Boole** /root/fixed_mod8_density, **Anscombe** /root/phase_state_reduction, **Planck** /root/controlled_carry (inter-agent briefs are Fernet-encrypted in the rollouts). | session_meta |
| 23:23 | 03:23 | Planck-fork | Creates `LogCarrySublinearOscillationBarrier.lean` (720 lines: polylog/sqrt-bounded rational carry countermodel). | file mtime |
| 23:33 | 03:33:35 | Planck-fork | **The source-check episode.** Quote: "I'm reproducing the source-check failure now... I'll use the direct `lean` invocation after every patch and **treat `lake build` as insufficient evidence** until the source command is clean." (They independently learned our grep-vs-build lesson: a stale-cache `lake build` had masked source errors; also 03:11Z: "The independent recompile caught a stale-build-cache trap".) | agent statement + reproduced below |
| 23:39 | 03:39:15 | Planck-fork | **Error (exit 1), 17 errors** in `LogCarrySublinearOscillationBarrier.lean`: `Nat.log_lt_self` argument-shape mismatch (l.40); `omega could not prove the goal` at l.110/131/183 with counterexample constraints on `2^k - 1`-type truncated ℕ-subtraction terms; `linarith failed` (l.258); `subst failed, variable 'j' is a let-declaration` (l.182); type mismatch (l.727). Exactly the "Nat-subtraction semantics breaking omega/nlinarith in later-half lemmas" issue. | exit-1-in-log, full display captured |
| 23:42–23:45 | 03:42–03:45 | Anscombe + Boole | Both verify repairs in **temporary copies only** (shared file untouched) and send line-level patches to Planck: `Nat.log_lt_self` nonzero arg, ramp-step reassociation, ramp-exit natural subtraction, `Nat.sub_pos_iff_lt`, induction dependency, explicit nonnegativity (Anscombe); explicit witnesses where omega can't see through opaque `let`s / truncated subtraction, lines 365–716 (Boole). | agent reports (their own temp-copy compiles are agent-claims) |
| 23:45:56 | 03:45:56 | Planck-fork | **All 17 errors resolved**: `lake env lean Erdos251/LogCarrySublinearOscillationBarrier.lean` exit 0, output empty, placeholder scan clean, SHA-256 `70429039...118956`. **Disk file SHA matches this exactly right now** (independently re-hashed at mining time); olean 23:53 EDT > file 23:43 EDT. | exit-0 claim + SHA match + artifact (grade: PROVED-artifact) |
| 23:48–23:55 | 03:48–03:55 | parent | **Axiom audit #2** via transient `NewAxiomAudit.lean`: attempt 1 (import root) → 6× unknown constant (stale root env); attempt 2 → missing olean (mid-rebuild); attempt 3 **exit 0 at 03:55:07Z**: `secondShellConstantTripleMass...`, `lowestShellPairCountermodelWordA_product_one_but_additive_large`, `two_mul_lowestShellWordPhaseRealSum...` = `[propext, Classical.choice, Lean.ofReduceBool, Quot.sound]`; `sublinearOscillatingLogCarryGap_{hasRationalSum, le_polylog, dyadic_block_mean_bounds}` = `[propext, Classical.choice, Quot.sound]` (no ofReduceBool). Audit file then deleted (03:55:12Z) — it is gone from disk now. | exit-0-in-log |
| 23:55:19 | 03:55:19 | parent | Final serial `lake -K maxJobs=1 build`; 03:55:59Z: "reached the final project modules... only pre-existing linter warnings." **Root `Erdos251.olean` rebuilt 23:57 EDT.** | artifact |
| 23:57:52 | 03:57:52 | parent | Direct root source elaboration `lake env lean Erdos251.lean` launched — **still in flight at mining cutoff (23:58 EDT)**. | in flight |

## 3. Current state (filesystem truth at 2026-07-21 00:00 EDT)

| Item | State | Evidence |
|---|---|---|
| `Erdos251/*.lean` (110 modules) | **All 110 have `.olean`s and NO module source is newer than its `.olean`** — every leaf's current content has compile-artifact evidence. | mtime sweep by this miner |
| Root `Erdos251.lean` (105 imports; BlockCore/Carry/Escape/PrimeConclusion/PrimeGaps reached transitively) | Root olean 23:57 EDT > root source 23:28 EDT — full-tree serial rebuild done; **direct root source check in flight**. | artifact; parent log |
| Outstanding Lean errors | **None known on disk.** Last error state (17 errors in LogCarrySublinearOscillationBarrier) cleared 23:45:56 EDT with exit-0 + SHA match; the two other error events tonight were a missing-dependency ordering error (fixed) and the transient audit-file staleness (superseded by exit-0 audit). | above |
| Tonight's module SHAs vs agent claims | LogCarrySublinearOscillationBarrier `70429039...` = Planck's claim; LogCarryOscillationBarrierAverage `2632580a...` = 15-57-43's claim; ConstantTripleBarrier `33388c68...` = Anscombe's audit sha. All three **match disk**. | re-hashed |
| Git | **Repo has NO commits** ("branch 'main' does not have any commits yet"); entire workspace untracked. No VCS safety net; `.gitignore` exists but nothing is committed. | `git log` |

## 4. sorry / admit / axiom / native_decide census (current on-disk tree)

- `sorry`: **0**  `admit`: **0**  `axiom` declarations: **0** (grep over `Erdos251.lean` + all 110 modules; note textual grep only — but tonight's two `#print axioms` audits, both exit 0, confirm the kernel-level footprint for 12 headline theorems).
- `native_decide`: **33 occurrences in 5 files**, all in the lowest-shell finite-combinatorics cluster: `...LowestShellCohomology` (13), `...LowestShellPairCountermodel` (11), `...LowestShellCharacters` (4), `...LowestShellMultiplicativeCoboundary` (3), `...LowestShellConstantTripleBarrier` (2). Consequence: theorems downstream of these carry `Lean.ofReduceBool` (compiler-trust) — confirmed in both audits. The carry/oscillation-barrier line (incl. all three `sublinearOscillatingLogCarryGap` theorems) is ofReduceBool-free.
- Plain `decide`: 0.

## 5. Agent activity right now (last ~500 events of each tonight-session)

- **Boole** (/root/fixed_mod8_density, `23-11-36`): tonight repaired later-half lemmas (365–716) of the sublinear carry barrier in a temp copy and handed patches to Planck; noted 6 then-remaining earlier-half errors (l.40/110/131/183/258/290) — all since cleared by Planck's pass. Stated next: awaiting the full Lean pass ("compilation is slow because another agent is checking the same large import graph"). Home mission per path: the fixed-mod-8 stationary-triple density target (A14k-next-stationary-triple).
- **Anscombe** (/root/phase_state_reduction, `23-12-04`): audited ConstantTripleBarrier (exit-clean claim + sha now matching disk) with explicit scope caveats: Maynard fixed q=8,m=2 gives density along dyadic-shell subsequences only, no uniform per-window bound; the theorem is a necessary compensation condition, **not** a noncancellation proof; no prime-histogram/Maynard bridge is formalized — those assumptions remain external. Then sent the six tested arithmetic repairs to Planck. Stated next: none beyond that handoff in-log.
- **Planck** (/root/controlled_carry, `23-12-26`): owned the source-check failure; 17→2→0 errors; final verification block (exit 0, sha, placeholder scan) at 03:45:56Z. Stated position: failures were "fragile arithmetic proof scripts and `let`-bound rewriting, not false theorem statements."
- **Parent /root** (orchestrator): axiom audits done; serial build done (root olean 23:57); currently polling the direct root source elaboration (`lake env lean Erdos251.lean`), then per its own statement: documentation integration into `Erdos251.md`/`PrimeHalfBlockProgress.md` (it paused doc integration at 03:32Z until reproducing the fork's direct check itself — fail-closed behavior).
- Earlier tonight, the three 07-18 sessions (`15-54-06`, `15-55-52`, `15-57-43`) delivered CriticalCongruentStringHalfBlocks, the LowestShell cohomology no-go, and LogCarryOscillationBarrier(+Average); `21-23-35` did the external-tree audit (read-only, incl. of our workspace — it read MATH_NOTES.md and graded it).

## 6. Caveats

1. The parent's direct root elaboration was in flight at cutoff; until it lands, "whole tree compiles from current sources" rests on the 23:57 serial-build artifact plus per-module checks, not a captured root exit-0.
2. Exec outputs are yield-truncated; per-day "ok/err" counts are lower bounds on in-log evidence, not on activity.
3. Math status is unchanged by all of this: everything Lean-verified is the conditional/obstruction/countermodel scaffolding; `PrimeHalfBlockConjecture` (fixed g_n=2 prime series) itself remains open, and the agents' own progress file says all moving-prime inputs remain unproved.
4. The workspace git repo has zero commits — worth flagging to John.
