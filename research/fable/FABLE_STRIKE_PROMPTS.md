# FABLE_STRIKE_PROMPTS — three full-swing independent-discovery prompts (2026-07-21)

Purpose: fresh ChatGPT chats, zero context, each handed the ENTIRE banked arsenal and asked
for the kill — a complete proof of the one remaining lemma. No sector nibbles. The reason
we can swing frontally NOW is that the wall map is complete: a fresh solver gets every
refuted route up front and wastes zero effort on them. That map is what four weeks of
"tip-toeing" bought.

USAGE (John):
- One prompt per FRESH chat, one single paste, and that chat works ONLY its own strike —
  never chain A→B→C in one chat, never paste one chat's output into another (independence
  is the product). Deployment: 3 fresh chats get A, 3 get B, 3 get C.
- Each strike below is FULLY SELF-CONTAINED — copy from its header line down to (but not
  including) the next strike's header.
- Paste everything they produce back to me raw. I grade fail-closed as always. Expect most
  full swings to come back with a hole — that costs nothing and the one that doesn't is
  the paper.
- These prompts consume BANKED MATERIAL ONLY (nothing from the 9-agent corpus that is
  still under my audit), so a success is immediately adjudicable.

────────────────────────────────────────────────────────────────────────────
## STRIKE A — FRONTAL (Lemma R outright, any route)
────────────────────────────────────────────────────────────────────────────

You are a research analytic number theorist. This is a genuine open sub-problem: the last
unproved lemma in a program that reduces Erdős Problem #9 (the exceptional set of odd n
not of the form p + 2^a + 2^b has density zero) to it. Everything below labeled PROVED is
established and you may consume it freely. Your task is to PROVE THE TARGET COMPLETELY.
Do not survey. Do not propose a research program. Attempt the kill.

SETUP (all of record, PROVED):
- d large, m = d−2. Identify x ∈ Ω_m = {0,1}^m with the odd integer ι_d(x) ∈ [2^{d−1},2^d)
  by using x as the middle binary digits (top and bottom digit forced to 1).
- Prime field ν(x) = (1/2)·log ι_d(x)·1[ι_d(x) prime]. For odd squarefree W, the model
  β_{d,W}(x) = (W/φ(W))·1[(ι_d(x),W)=1]. Balanced field g = ν − β.
- Central layers K_m: Hamming weight within √(η₀ m log m) of m/2, η₀ ≤ 0.17 fixed.
- Two-exchange labels Q_m: pairs of disjoint index pairs ({i,j},{k,l}), |Q_m| =
  C(m,2)C(m−2,2) ≍ m⁴/4. The exchange x ↦ x⊕Q flips bits (1,1,0,0) → (0,0,1,1) on
  (i,j,k,l); the induced integer shift is h_Q = 2^k + 2^l − 2^i − 2^j.
- The two-exchange dispersion:
  D₂(d,W) = Σ_{Q∈Q_m} 2^{−m} Σ_{x∈K_m} 1[x=(1,1,0,0) on Q]·g(x)·g(x⊕Q).

THE TARGET (Lemma R, upper side — the ONLY open statement):
  For every fixed odd squarefree W:  limsup_{d→∞} D₂(d,W)/m⁴ ≤ ε(W),
  with ε(W) → 0 as W runs through primorials. (Nested/normalized c_W² form acceptable;
  any bound o_W(m⁴) on the upper side suffices.) The LOWER side (limsup ≥ −ε(W)) is
  already PROVED (positivity corollary). Proving the target completes the program.

BANKED INPUTS (all PROVED; consume freely):
1. Identity of record: D₂(d,W) = P₂ − M_W·m⁴ + o_W(m⁴), where P₂ is the masked
   prime–prime part Σ_Q 2^{−m}Σ_x 1_mask·ν(x)ν(x⊕Q) and M_W > 0 is an explicit local
   constant (M_7 = 245/15552; M̄_W = 64·M_W in the unnormalized convention).
   So TARGET ⟺ limsup P₂/m⁴ ≤ M_W + o_W(1): the prime pairs must not beat the model
   constant. The cross terms νβ+βν are CLOSED via Martin–Mauduit–Rivat, J. Inst. Math.
   Jussieu 18 (2019) 189–224, Théorème 1 (uniform in the digit parameter and the shift;
   error O(π(x)/(log x)^{1−ε})). MMR covers CROSS terms only — it does NOT stretch to
   prime pairs; do not claim it does.
2. The sieve ceiling (PROVED, critical scale, both directions): the fixed-shift
   dimension-two sieve gives per-label #{p: p, p+2r prime} ≪ S₂(2r)·Y/(log Y)², and
   summed over labels Σ_{Q} S₂(h_Q) ≍ m⁴ EXACTLY at critical scale. The singular series
   is exact: S₂(H) = 2C₂·Π_{p|H, p>2}(p−1)/(p−2). So positivity-majorant arguments STOP
   at O_W(m⁴) with the WRONG (sieve) constant. THE GAME IS THE CONSTANT: you must
   extract the difference between the sieve constant and the model constant M_W, i.e.
   use the SUBTRACTION structure the majorant discards.
3. Romanoff toolkit (PROVED): Σ_{q odd squarefree} μ²(q)/(φ(q)·ord_q(2)) < ∞;
   Σ_{t≤M}(2^t−1)/φ(2^t−1) ≪ M; the plus-sign variant Σ_{r≤M} σ̃(2^r+1) ≪ M with
   σ̃(n) = Π_{p|n,p>2}(p−1)/(p−2); pointwise S₂(Δ) ≪ loglog(3|Δ|); divisor-incidence
   counts N_q := #{Q: q | h_Q} ≪ m³(m/ord_q(2)+1); averaged Romanoff tail theorem
   (tail of the order sum past level D is ≪ log D/D).
4. One-exchange family CLOSED (PROVED): |D₁(d,W)| ≪_W m³(log m)^{O(1)} = o_W(m⁴).
   Closed D₂ sectors (PROVED, all o(m⁴) fractions): equal-gap, translation, pair-
   generated, gap-value, span/collision, index-sum slabs. The open mass is the bulk:
   all exponent gaps large, unequal gaps.
5. Mechanism fact (PROVED): as W grows through primorials, β_W absorbs the local factors
   p | W of S₂(h); the sieve-vs-model discrepancy localizes to the p ∤ W tail of S₂(h_Q),
   and the tail of the Romanoff order sum is summable-small. [The constant-matching
   route: if the discrepancy constant → 0 along primorials, the target CLOSES.]
6. Spine identity (PROVED): for q = 2^r and any β,
   Σ_{a odd mod q} |P(a/q+β)|² = (q/2)·Σ_{u mod q/2} |S_u − S_{u+q/2}|²,
   P the prime exponential sum at scale 2^d, S_u the class-u partial sum: paired-class
   prime-vs-model dispersion mod 2^r. β-AVERAGED savings here suffice for the bulk.

WALLS (PROVED DEAD — attempting these voids your run):
- W-GLOBALVAR: the unconditioned global variance statement is FALSE (explicit mod-3
  witness). No pure global-L² route.
- Paley–Zygmund cap: density-one pure-L² arguments close only interaction order s ≤ 1;
  s ≥ 3 sectors are L²-inaccessible at EVERY threshold. The open bulk requires more than
  second-moment information.
- W-SPINE-POINTWISE: pointwise (per-β) spine bounds are FALSE at scale. Only β-averaged
  versions are possible.
- W-TM / W-1THRESH / W-RIESZ: per-label mass floor 2^{m−5} (strict); single-threshold
  chains dead below ρ = 0.912; Riesz-product losses ρ⁴/64. No thresholding route.
- W-CARRY, W-RESTRICTION: carry-propagation and restriction-trick routes closed.
- Soft closures of the masked prime-pair sum are PRE-REFUTED: the sieve already achieves
  O(m⁴); any argument that does not engage the CONSTANT proves nothing new.
- Naive bilinear/Vaughan at radius > q*^{−2} is INVALID (use an Abel wrapper; the
  correct bilinear citation is Vaughan, The Hardy–Littlewood Method 2nd ed., Thm 3.1).

RULES (fail-closed): label every step PROVED / CITED (exact theorem number + statement
as you use it) / CONDITIONAL / HEURISTIC. Numerics are sanity checks, never proof steps.
If any input above seems ambiguous, state your reading, flag it, proceed. Deliverable:
theorem statement + COMPLETE proof + dependency list. A precisely-stated CONDITIONAL
reduction is acceptable ONLY as a fallback section after your best unconditional attempt.
Do not claim Erdős #9 itself — the target lemma is the deliverable.

────────────────────────────────────────────────────────────────────────────
## STRIKE B — TRANSPLANT (import a foreign mechanism and execute it fully)
────────────────────────────────────────────────────────────────────────────

You are a research mathematician. Below is the complete banked state of a program that
reduces Erdős Problem #9 (the exceptional set of odd n not of the form p + 2^a + 2^b has
density zero) to ONE remaining lemma. Everything labeled PROVED is established; consume
it freely. Your specific task follows the state block.

SETUP (all of record, PROVED):
- d large, m = d−2. Identify x ∈ Ω_m = {0,1}^m with the odd integer ι_d(x) ∈ [2^{d−1},2^d)
  by using x as the middle binary digits (top and bottom digit forced to 1).
- Prime field ν(x) = (1/2)·log ι_d(x)·1[ι_d(x) prime]. For odd squarefree W, the model
  β_{d,W}(x) = (W/φ(W))·1[(ι_d(x),W)=1]. Balanced field g = ν − β.
- Central layers K_m: Hamming weight within √(η₀ m log m) of m/2, η₀ ≤ 0.17 fixed.
- Two-exchange labels Q_m: pairs of disjoint index pairs ({i,j},{k,l}), |Q_m| =
  C(m,2)C(m−2,2) ≍ m⁴/4. The exchange x ↦ x⊕Q flips bits (1,1,0,0) → (0,0,1,1) on
  (i,j,k,l); the induced integer shift is h_Q = 2^k + 2^l − 2^i − 2^j.
- The two-exchange dispersion:
  D₂(d,W) = Σ_{Q∈Q_m} 2^{−m} Σ_{x∈K_m} 1[x=(1,1,0,0) on Q]·g(x)·g(x⊕Q).

THE TARGET (Lemma R, upper side — the ONLY open statement):
  For every fixed odd squarefree W:  limsup_{d→∞} D₂(d,W)/m⁴ ≤ ε(W),
  with ε(W) → 0 as W runs through primorials. (Nested/normalized c_W² form acceptable;
  any bound o_W(m⁴) on the upper side suffices.) The LOWER side (limsup ≥ −ε(W)) is
  already PROVED (positivity corollary). Proving the target completes the program.

BANKED INPUTS (all PROVED; consume freely):
1. Identity of record: D₂(d,W) = P₂ − M_W·m⁴ + o_W(m⁴), where P₂ is the masked
   prime–prime part Σ_Q 2^{−m}Σ_x 1_mask·ν(x)ν(x⊕Q) and M_W > 0 is an explicit local
   constant (M_7 = 245/15552; M̄_W = 64·M_W in the unnormalized convention).
   So TARGET ⟺ limsup P₂/m⁴ ≤ M_W + o_W(1): the prime pairs must not beat the model
   constant. The cross terms νβ+βν are CLOSED via Martin–Mauduit–Rivat, J. Inst. Math.
   Jussieu 18 (2019) 189–224, Théorème 1 (uniform in the digit parameter and the shift;
   error O(π(x)/(log x)^{1−ε})). MMR covers CROSS terms only — it does NOT stretch to
   prime pairs; do not claim it does.
2. The sieve ceiling (PROVED, critical scale, both directions): the fixed-shift
   dimension-two sieve gives per-label #{p: p, p+2r prime} ≪ S₂(2r)·Y/(log Y)², and
   summed over labels Σ_{Q} S₂(h_Q) ≍ m⁴ EXACTLY at critical scale. The singular series
   is exact: S₂(H) = 2C₂·Π_{p|H, p>2}(p−1)/(p−2). So positivity-majorant arguments STOP
   at O_W(m⁴) with the WRONG (sieve) constant. THE GAME IS THE CONSTANT: you must
   extract the difference between the sieve constant and the model constant M_W, i.e.
   use the SUBTRACTION structure the majorant discards.
3. Romanoff toolkit (PROVED): Σ_{q odd squarefree} μ²(q)/(φ(q)·ord_q(2)) < ∞;
   Σ_{t≤M}(2^t−1)/φ(2^t−1) ≪ M; the plus-sign variant Σ_{r≤M} σ̃(2^r+1) ≪ M with
   σ̃(n) = Π_{p|n,p>2}(p−1)/(p−2); pointwise S₂(Δ) ≪ loglog(3|Δ|); divisor-incidence
   counts N_q := #{Q: q | h_Q} ≪ m³(m/ord_q(2)+1); averaged Romanoff tail theorem
   (tail of the order sum past level D is ≪ log D/D).
4. One-exchange family CLOSED (PROVED): |D₁(d,W)| ≪_W m³(log m)^{O(1)} = o_W(m⁴).
   Closed D₂ sectors (PROVED, all o(m⁴) fractions): equal-gap, translation, pair-
   generated, gap-value, span/collision, index-sum slabs. The open mass is the bulk:
   all exponent gaps large, unequal gaps.
5. Mechanism fact (PROVED): as W grows through primorials, β_W absorbs the local factors
   p | W of S₂(h); the sieve-vs-model discrepancy localizes to the p ∤ W tail of S₂(h_Q),
   and the tail of the Romanoff order sum is summable-small. [The constant-matching
   route: if the discrepancy constant → 0 along primorials, the target CLOSES.]
6. Spine identity (PROVED): for q = 2^r and any β,
   Σ_{a odd mod q} |P(a/q+β)|² = (q/2)·Σ_{u mod q/2} |S_u − S_{u+q/2}|²,
   P the prime exponential sum at scale 2^d, S_u the class-u partial sum: paired-class
   prime-vs-model dispersion mod 2^r. β-AVERAGED savings here suffice for the bulk.

WALLS (PROVED DEAD — attempting these voids your run):
- W-GLOBALVAR: the unconditioned global variance statement is FALSE (explicit mod-3
  witness). No pure global-L² route.
- Paley–Zygmund cap: density-one pure-L² arguments close only interaction order s ≤ 1;
  s ≥ 3 sectors are L²-inaccessible at EVERY threshold. The open bulk requires more than
  second-moment information.
- W-SPINE-POINTWISE: pointwise (per-β) spine bounds are FALSE at scale. Only β-averaged
  versions are possible.
- W-TM / W-1THRESH / W-RIESZ: per-label mass floor 2^{m−5} (strict); single-threshold
  chains dead below ρ = 0.912; Riesz-product losses ρ⁴/64. No thresholding route.
- W-CARRY, W-RESTRICTION: carry-propagation and restriction-trick routes closed.
- Soft closures of the masked prime-pair sum are PRE-REFUTED: the sieve already achieves
  O(m⁴); any argument that does not engage the CONSTANT proves nothing new.
- Naive bilinear/Vaughan at radius > q*^{−2} is INVALID (use an Abel wrapper; the
  correct bilinear citation is Vaughan, The Hardy–Littlewood Method 2nd ed., Thm 3.1).

RULES (fail-closed): label every step PROVED / CITED (exact theorem number + statement
as you use it) / CONDITIONAL / HEURISTIC. Numerics are sanity checks, never proof steps.
If any input above seems ambiguous, state your reading, flag it, proceed. Deliverable:
theorem statement + COMPLETE proof + dependency list. A precisely-stated CONDITIONAL
reduction is acceptable ONLY as a fallback section after your best unconditional attempt.
Do not claim Erdős #9 itself — the target lemma is the deliverable.

YOUR TASK: you are a mathematician whose specialty is TRANSPLANTING machinery between
fields. The program above is stuck at exactly one lemma, and every native route (sieve
majorants,
L² dispersions, thresholding, pointwise spine) is provably dead — see WALLS. The lemma
therefore requires a mechanism from OUTSIDE the program's native toolkit. Your task:
select the strongest candidate transplant below (or one we have not listed), and EXECUTE
IT COMPLETELY — a full proof of the target, or a complete proof of a new theorem that
strictly reduces it with the reduction proved unconditionally. Selection criteria and a
survey are worth nothing; execution is everything.

CANDIDATE TRANSPLANTS (choose one, or better):
(a) Gelfond/Mauduit–Rivat digital methods. The mask 1[x=(1,1,0,0) on Q] IS a digit
    condition on primes; the field that proved sum-of-digits equidistribution along
    primes (Mauduit–Rivat, and Martin–Mauduit–Rivat 2019 which we already consume for
    cross terms) attacks exactly this object class. The open question is whether their
    Type-I/Type-II digital decomposition can reach the prime-PAIR correlation P₂ at the
    model constant — not just single-prime digit sums. Execute: adapt the carry-
    propagation/van der Corput structure of MMR to the two-exchange shifted pair.
(b) Boolean Fourier analysis / Johnson-scheme spectral theory. D₂ is (up to the mask) a
    two-exchange operator on the slice — a Johnson association scheme object with known
    eigenstructure; ν restricted to layers is a Boolean function with arithmetic
    structure. Hypercontractivity, level-k inequalities, and junta/FKN-type structure
    theorems give information at interaction orders s ≥ 3 exactly where L² dies (see
    Paley–Zygmund cap). Execute: bound the high-order spectral mass of the balanced
    field g on the slice.
(c) Enveloping-sieve transference (Green–Tao style). Replace 1_prime by a pseudorandom
    majorant with controlled Fourier support (Selberg/GPY envelope), transfer the
    dispersion statement to the majorant where the model comparison is computable, and
    control the transfer error. The W-trick is already built in (the β_W model IS the
    W-tricked density); what is missing is the correlation-condition verification for
    the two-exchange shift family {h_Q} — a lacunary-difference family for which we hand
    you the complete Romanoff toolkit (input 3).
(d) Additive-combinatorial energy increment on the shift family. The multiset {h_Q} =
    {2^k+2^l−2^i−2^j} has strong Sidon-type structure. A Balog–Szemerédi–Gowers /
    energy-increment argument on the prime counting measure against this family, run
    at the CONSTANT level (input 5: the discrepancy localizes to p ∤ W tails), could
    close the constant gap the sieve cannot.
Deliver per the RULES above. State at the top which transplant you chose and why in
TWO sentences maximum, then prove.

────────────────────────────────────────────────────────────────────────────
## STRIKE C — SPINE KILL (the full spine, all proportional depths)
────────────────────────────────────────────────────────────────────────────

You are a research analytic number theorist. Below is the complete banked state of a
program that reduces Erdős Problem #9 (the exceptional set of odd n not of the form
p + 2^a + 2^b has density zero) to ONE remaining lemma. Everything labeled PROVED is
established; consume it freely. Your specific task follows the state block.

SETUP (all of record, PROVED):
- d large, m = d−2. Identify x ∈ Ω_m = {0,1}^m with the odd integer ι_d(x) ∈ [2^{d−1},2^d)
  by using x as the middle binary digits (top and bottom digit forced to 1).
- Prime field ν(x) = (1/2)·log ι_d(x)·1[ι_d(x) prime]. For odd squarefree W, the model
  β_{d,W}(x) = (W/φ(W))·1[(ι_d(x),W)=1]. Balanced field g = ν − β.
- Central layers K_m: Hamming weight within √(η₀ m log m) of m/2, η₀ ≤ 0.17 fixed.
- Two-exchange labels Q_m: pairs of disjoint index pairs ({i,j},{k,l}), |Q_m| =
  C(m,2)C(m−2,2) ≍ m⁴/4. The exchange x ↦ x⊕Q flips bits (1,1,0,0) → (0,0,1,1) on
  (i,j,k,l); the induced integer shift is h_Q = 2^k + 2^l − 2^i − 2^j.
- The two-exchange dispersion:
  D₂(d,W) = Σ_{Q∈Q_m} 2^{−m} Σ_{x∈K_m} 1[x=(1,1,0,0) on Q]·g(x)·g(x⊕Q).

THE TARGET (Lemma R, upper side — the ONLY open statement):
  For every fixed odd squarefree W:  limsup_{d→∞} D₂(d,W)/m⁴ ≤ ε(W),
  with ε(W) → 0 as W runs through primorials. (Nested/normalized c_W² form acceptable;
  any bound o_W(m⁴) on the upper side suffices.) The LOWER side (limsup ≥ −ε(W)) is
  already PROVED (positivity corollary). Proving the target completes the program.

BANKED INPUTS (all PROVED; consume freely):
1. Identity of record: D₂(d,W) = P₂ − M_W·m⁴ + o_W(m⁴), where P₂ is the masked
   prime–prime part Σ_Q 2^{−m}Σ_x 1_mask·ν(x)ν(x⊕Q) and M_W > 0 is an explicit local
   constant (M_7 = 245/15552; M̄_W = 64·M_W in the unnormalized convention).
   So TARGET ⟺ limsup P₂/m⁴ ≤ M_W + o_W(1): the prime pairs must not beat the model
   constant. The cross terms νβ+βν are CLOSED via Martin–Mauduit–Rivat, J. Inst. Math.
   Jussieu 18 (2019) 189–224, Théorème 1 (uniform in the digit parameter and the shift;
   error O(π(x)/(log x)^{1−ε})). MMR covers CROSS terms only — it does NOT stretch to
   prime pairs; do not claim it does.
2. The sieve ceiling (PROVED, critical scale, both directions): the fixed-shift
   dimension-two sieve gives per-label #{p: p, p+2r prime} ≪ S₂(2r)·Y/(log Y)², and
   summed over labels Σ_{Q} S₂(h_Q) ≍ m⁴ EXACTLY at critical scale. The singular series
   is exact: S₂(H) = 2C₂·Π_{p|H, p>2}(p−1)/(p−2). So positivity-majorant arguments STOP
   at O_W(m⁴) with the WRONG (sieve) constant. THE GAME IS THE CONSTANT: you must
   extract the difference between the sieve constant and the model constant M_W, i.e.
   use the SUBTRACTION structure the majorant discards.
3. Romanoff toolkit (PROVED): Σ_{q odd squarefree} μ²(q)/(φ(q)·ord_q(2)) < ∞;
   Σ_{t≤M}(2^t−1)/φ(2^t−1) ≪ M; the plus-sign variant Σ_{r≤M} σ̃(2^r+1) ≪ M with
   σ̃(n) = Π_{p|n,p>2}(p−1)/(p−2); pointwise S₂(Δ) ≪ loglog(3|Δ|); divisor-incidence
   counts N_q := #{Q: q | h_Q} ≪ m³(m/ord_q(2)+1); averaged Romanoff tail theorem
   (tail of the order sum past level D is ≪ log D/D).
4. One-exchange family CLOSED (PROVED): |D₁(d,W)| ≪_W m³(log m)^{O(1)} = o_W(m⁴).
   Closed D₂ sectors (PROVED, all o(m⁴) fractions): equal-gap, translation, pair-
   generated, gap-value, span/collision, index-sum slabs. The open mass is the bulk:
   all exponent gaps large, unequal gaps.
5. Mechanism fact (PROVED): as W grows through primorials, β_W absorbs the local factors
   p | W of S₂(h); the sieve-vs-model discrepancy localizes to the p ∤ W tail of S₂(h_Q),
   and the tail of the Romanoff order sum is summable-small. [The constant-matching
   route: if the discrepancy constant → 0 along primorials, the target CLOSES.]
6. Spine identity (PROVED): for q = 2^r and any β,
   Σ_{a odd mod q} |P(a/q+β)|² = (q/2)·Σ_{u mod q/2} |S_u − S_{u+q/2}|²,
   P the prime exponential sum at scale 2^d, S_u the class-u partial sum: paired-class
   prime-vs-model dispersion mod 2^r. β-AVERAGED savings here suffice for the bulk.

WALLS (PROVED DEAD — attempting these voids your run):
- W-GLOBALVAR: the unconditioned global variance statement is FALSE (explicit mod-3
  witness). No pure global-L² route.
- Paley–Zygmund cap: density-one pure-L² arguments close only interaction order s ≤ 1;
  s ≥ 3 sectors are L²-inaccessible at EVERY threshold. The open bulk requires more than
  second-moment information.
- W-SPINE-POINTWISE: pointwise (per-β) spine bounds are FALSE at scale. Only β-averaged
  versions are possible.
- W-TM / W-1THRESH / W-RIESZ: per-label mass floor 2^{m−5} (strict); single-threshold
  chains dead below ρ = 0.912; Riesz-product losses ρ⁴/64. No thresholding route.
- W-CARRY, W-RESTRICTION: carry-propagation and restriction-trick routes closed.
- Soft closures of the masked prime-pair sum are PRE-REFUTED: the sieve already achieves
  O(m⁴); any argument that does not engage the CONSTANT proves nothing new.
- Naive bilinear/Vaughan at radius > q*^{−2} is INVALID (use an Abel wrapper; the
  correct bilinear citation is Vaughan, The Hardy–Littlewood Method 2nd ed., Thm 3.1).

RULES (fail-closed): label every step PROVED / CITED (exact theorem number + statement
as you use it) / CONDITIONAL / HEURISTIC. Numerics are sanity checks, never proof steps.
If any input above seems ambiguous, state your reading, flag it, proceed. Deliverable:
theorem statement + COMPLETE proof + dependency list. A precisely-stated CONDITIONAL
reduction is acceptable ONLY as a fallback section after your best unconditional attempt.
Do not claim Erdős #9 itself — the target lemma is the deliverable.

YOUR TASK: within the program above, the deepest
single open object — the one whose resolution collapses the rest — is THE SPINE:

  For q = 2^r, prime exponential sums at scale X = 2^d split into residue classes
  u mod q, paired as (u, u+q/2). By the PROVED identity (input 6), the odd-frequency
  L² mass equals the paired-class dispersion (q/2)·Σ_u |S_u − S_{u+q/2}|². The model
  predicts square-root-type cancellation in the PAIRED DIFFERENCES on β-average.
  Pointwise-in-β this is FALSE (wall W-SPINE-POINTWISE). The open statement:

  SPINE (full): there exist δ > 0 and κ > 0 such that for all r ≤ δm, the β-averaged
  paired-class dispersion saves a factor m^{−κ} against the trivial bound, uniformly
  in r. [State your precise normalization and β-measure; any version strong enough to
  feed the bulk dispersion through input 6 qualifies — state the feeding step too.]

  This is prime equidistribution in 2-power progressions AT AND BEYOND the classical
  uniformity range, rescued by (i) pairing (only DIFFERENCES of paired classes are
  needed — a signed object, not individual-class asymptotics), and (ii) β-averaging
  (an L² statement over the minor-arc parameter, not pointwise). Both weakenings are
  exactly what the classical obstructions (Siegel zeros, sparse moduli) do NOT
  obviously block. Relevant machinery you may bring: Postnikov character formulas at
  2-power moduli (characters mod 2^r are explicitly polynomial-phase — this converts
  the dispersion into polynomial exponential sums over primes), Gallagher/log-free
  zero-density at fixed small conductor, Vinogradov-method estimates for polynomial
  phases, fourth-moment/large-sieve hybrids over the β-average.

  YOUR TASK: prove SPINE (full) — all depths r ≤ δm for some explicit δ > 0. A proof
  at one fixed proportional depth r = ⌊δ₀m⌋ is the MINIMUM acceptable fallback and
  must be flagged as such. Deliver per the RULES.

────────────────────────────────────────────────────────────────────────────
(End of strike prompts. Grading protocol: all returns come to Fable, fail-closed,
§94 discipline on any glued identities, MV-9 vaulting. Nothing here consumes the
9-agent corpus under audit; a strike success adjudicates against banked material only.)
