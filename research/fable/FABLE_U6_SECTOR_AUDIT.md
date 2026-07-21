# FABLE_U6_SECTOR_AUDIT — Audit S: the HBP peak-sector closure + citation imports
(2026-07-21. Auditor window, fail-closed. Subject: FABLE_BATCH3_TRIAGE.md §U6(c)/(e) +
MATH_NOTES §124 citation layer. Citation-critical: the sector margin is 10^{−8}; every
import verified against the PRIMARY source (arXiv/publisher text), not survey memory.
BANKED items (carry refutation, ternary lift, cross/model closure + bridge kit) NOT
re-audited per instructions. §94 discipline: identifications independently verified.)

## S1. HEATH-BROWN–PUCHTA IMPORT — VERDICT: **BANKED** (all four sub-claims verified
## against the paper's full text; margin independently RECOMPUTED, not merely cited)

SOURCE OBTAINED: arXiv:math/0201299 full text (33 pp., = Asian J. Math. 6 (2002)
535–565, "Integers represented as a sum of primes and powers of two"; identity of the
paper confirmed by its Theorems: K = 13 powers unconditionally, K = 7 on GRH —
"When λ = 0.863665 this is satisfied for K > 12.991, so that K = 13 is admissible").

(i) LEMMA 1 — EXACT STATEMENT VERIFIED (their §1, proof §7). Verbatim content:
  A_λ = {α ∈ [0,1] : |T(α)| ≥ λL},  T(α) = Σ_{1≤ν≤L} e(α2^ν),  L = [log(N/2K)/log 2];
  "meas(A_λ) ≪ N^{−E(λ)} with E(0.722428) > 1/2 and E(0.863665) > 109/154."
  §7 works with T_L(α) = T(α/2) = Σ_{0≤n≤L−1}e(α2^n) — measure-identical (stated in
  paper) — which is EXACTLY the window's T_L(θ) = Σ_{a≤L}e(2^aθ) form. ✓
  THE MARGIN — VERBATIM FROM §7 (p.31): "After taking suitable care over rounding
  errors we find that we may take ξ = 1.181 to get E(0.863665) > 109/154 + 10^{−8}
  and ξ = 0.905 to get E(0.722428) > 1/2 + 10^{−8}." The window's 10^{−8} claim is
  the paper's own stated strict excess, not a window gloss. ✓
  INDEPENDENT RECOMPUTATION (this audit; float64, error ≲ 10^{−13} rel): their §7
  formula E(λ) = ξλ/log2 − log F(ξ,h)/(h log2) − ϖ/log2, F(ξ,h) = 2^{−h}Σ_{r<2^h}
  exp{ξ Re T_h(r/2^h)} (sup over (β,ρ) attained at β = 0, ρ = 1 — proved in §7 via
  power-series + the mod-2^h congruence count; re-derivation read and checked):
    F(1.181,16) = 4770.13773;  E(0.863665) = 0.7077937055  vs 109/154 = 0.7077922078
    ⟹ TRUE EXCESS ≈ 1.4977·10^{−6}  (> 10^{−8} with two orders to spare);
    E(0.722428) = 0.5000006588, excess ≈ 6.59·10^{−7}. Both margins CONFIRMED;
  HBP's published 10^{−8} is a conservative understatement of a ~1.5·10^{−6} margin.

(ii) §6 MINOR-ARC EXPONENT — VERIFIED VERBATIM. Their §6 ("Completion of the Proof"):
  Vaughan [17, Thm 3.1]: Σ_{p≤x}e(αp)log p ≪ (log x)⁴{xq^{−1/2} + x^{4/5} + x^{1/2}q^{1/2}};
  on m with P ≪ q ≪ N/P: S(α) ≪ (log N)³{N^{4/5} + NP^{−1/2}}; "Taking P = N^{45/154−4ϖ},
  we obtain S(α) ≪ N^{263/308+3ϖ}" and "we take θ = 263/308 in general, and θ = 3/4
  under GRH". Exponent bookkeeping re-derived: NP^{−1/2} = N^{1−45/308+2ϖ} = N^{263/308+2ϖ},
  log³ absorbed into +ϖ; N^{4/5} dominated (4/5 < 263/308). Their combination step:
  ∫_{m∩A_λ}S²T^K e(−αN) ≪ meas(A_λ)N^{2θ+o(1)}L^K ≪ N^{−E(λ)+2θ+o(1)} ≪ N "providing
  that E(λ) > 2θ − 1" — the identity 2·(263/308) − 1 = 526/308 − 308/308 = 218/308 =
  109/154 re-verified in exact rational arithmetic. ✓ GLOSS CORRECTION (cosmetic): the
  §6 parameter is P (their major-arc cutoff N^{45/154−4ϖ}), not "Y" — the U6 prompt's
  "Y parameter" phrasing should read P; no mathematical content affected.

(iii) L-FUNCTION-FREENESS OF LEMMA 1 — VERIFIED. §7 in full is: (a) phase discretization
  (union over M = 1+[2π/ϖ] phases ρ, factor O_ϖ(1)); (b) Chernoff: S(ξ,ρ,L) =
  ∫exp{ξRe(ρT_L)}; (c) the dyadic self-similarity T_L(α) = T_{L−h}(2^hα) + T_h(α) +
  exact 2^{−h}-averaging identity ⟹ submultiplicativity S(ξ,ρ,L) ≤ S(ξ,ρ,L−h)F(ξ,h)
  ("martingale method for proving exponential inequalities in probability theory" —
  Keith Ball); (d) sup-location lemma (combinatorial: coefficients are counts of
  2^{a₁}+…+2^{a_m} ≡ 2^{b₁}+…+2^{b_{n−m}} mod 2^h); (e) finite computation h = 16
  (Mathematica 4.1). NO Dirichlet L-functions, zero-free regions, zero-density, or
  Siegel input anywhere in §6–§7. The paper's L-function content (Gallagher-style
  major arcs, zero-density: their §§2–5, refs Huxley/Iwaniec/Jutila/Heath-Brown) is
  NOT consumed by the window — §1 states the split explicitly ("The paper naturally
  divides into two parts, one of which involves the circle method and zeros of
  L-functions, and the other of which is devoted to the proof of Lemma 1"). Their
  major arcs are also where "hypothetical zeros close to σ = 1 play no rôle" — that
  claim belongs to the UNCONSUMED half; the consumed half needs no zeros at all. ✓

(iv) NORMALIZATION TRANSPLANT — VERIFIED, and cleaner than claimed. Their L =
  [log(N/2K)/log2] = log₂N + O(1) matches our m (window ✓). Stronger: the §7 proof's
  core inequality meas{|T_L| ≥ λL} ≪_{ξ,h,ϖ} exp{−ξ(1−ϖ)λL}F(ξ,h)^{L/h} is INTRINSIC
  IN L — N enters only through L. So with L = m, X ≍ 2^m: meas ≪ X^{−E(λ)+O(ϖ)}
  directly; the N↔X constant offset costs a constant factor only. ✓ The window's
  exponent chain X^{2θ−E−1+6ω}m⁴: the 6ω is exactly 2×(their 3ϖ) from squaring
  S(α) ≪ N^{263/308+3ϖ} — bookkeeping matches the paper's own. Chain closes strictly:
  6ω < 10^{−8} < E − 109/154 (true excess 1.5·10^{−6}). ✓ Residual proof burden that
  is the WINDOW'S OWN (not the citation's, flagged for completeness): Vaughan Thm 3.1
  is for the full log-weighted sum Σ_{p≤x}e(αp)log p; the window's Q (odd dyadic range,
  ν/β weights) needs the standard dyadic-subtraction/partial-summation wrapper + the
  elementary β-side minor-arc bound — routine, no new arithmetic input, but the sector
  file should display it. Does not affect the citation verdict.

LOAD-BEARING CHECK (why the import is genuinely needed): naive Chernoff from our
banked sub-Gaussian MGF at the same threshold gives only E_naive(λ) = λ²/(2log2) =
0.538 < 109/154 — insufficient. HBP's h = 16 self-similarity computation is what
lifts 0.538 → 0.70779371. The citation is essential, not decorative.

S1 VERDICT: the HBP peak-sector closure is **BANKED** as CITED(HBP Lemma 1 + §6
Vaughan) + PROVED(transplant arithmetic, re-verified; margin recomputed). Sector
statement of record: ∫_{minor ∩ {|F| ≥ 0.863665m}}|Q|²|G|² = o_W(Xm⁴) closes with
strict exponent margin ≥ 10^{−8} − 6ω > 0; unresolved surrogate band now exactly
m^{1/2+α} < |F| < 0.863665m.

## S2. PINTZ–RUZSA IMPORT — VERDICT: **VERIFIED** (primary source obtained:
## real.mtak.hu open repository PDF of Acta Math. Hungar. 161 (2020) 569–582)

LEMMA 6 — VERBATIM MATCH: "Lemma 6. We have (µ(S) is the Lebesgue measure of S)
|G(α)| = |Σ_{j=1}^{L} e(2^j α)| < 0.789401L =: c₁L if α ∈ [0,1]\E* where
µ(E*) ≪ N^{−3/5}L^{−100}." Threshold and measure exactly as the window cited.
PEDIGREE NOTE (locator hygiene): PR II states it "is exactly Corollary 2 of [PR]" =
Pintz–Ruzsa I (Acta Arith. 109 (2003)); "Lemma 6 of the 2020 paper" is the correct
citation locator, but the result's origin is PR I — record both.

THE WINDOW'S USE — BOTH HALVES VERIFIED IN THE PAPER'S OWN MECHANICS:
(a) "Exceptional set affordable under Vaughan": PR II Lemma 2 is the classical bound
  S(α) ≪ (N/√P + N^{4/5} + √(NP))L⁴ ≪ L⁴N^{4/5} on minor arcs (Vinogradov, "proved
  more easily by the method of Vaughan"); their (6.5): ∫_{C(M)∩E*}|SG^k|² ≪
  |E*|·N^{8/5}L^8 ≪ L^{−92}N. Exponent design identity: 2·(4/5) − 1 = 3/5 exactly
  cancels the measure exponent and L^{−100} beats Vaughan's L^8 — the exceptional
  set costs only L^{−92}N. ✓ (Note the affordability pairing is with Vaughan 4/5,
  NOT with HBP's 263/308 — at 263/308 the pairing would diverge as N^{0.108}; the
  window's phrasing is correct as stated but the sector file should pin the 4/5.)
(b) "Fixed contraction insufficient for a vanishing-constant target": in PR II the
  contraction enters as c₁^{2k−2} in their Lemma 9 bound 2NL^{2k}(1 + A(k) +
  C₂'c₁^{2k−2} + ε) — the saving is a fixed constant PER SPARE POWER OF TWO, and
  their K = 8 theorem consumes k = 8 powers to beat it down. Lemma R has no spare
  powers (single |G|²) and needs the CONSTANT to vanish, not shrink by a fixed
  factor. The honest-failure framing is exactly right: Lemma 6 imports a fixed
  contraction + an affordable exceptional set, which narrows but cannot close the
  band. ✓ Context confirmed: PR II Theorem 1 = "sum of two primes and 8 powers of
  two" unconditionally; their intro independently confirms HBP K = 13/K = 7-GRH and
  Elsholtz K = 12 — cross-consistent with S1.

## S3. LEUNG IMPORT — VERDICT: **VERIFIED** (arXiv:2402.07941 full text obtained;
## "Moments of primes in progressions to a large modulus", Sun-Kai Leung)

Both halves of the citation frame verified from the paper's own introduction:
(a) Individual variance open: the intro defines V(N;q) = Σ*_{a mod q}(ψ(N;q,a) −
  N/φ(q))² and states verbatim "For individual V(N;q), however, much less is known.
  Hooley [Hoo76] conjectured that V(N;q) ~ N log q…"; the only individual-q result
  cited is Friedlander–Goldston, CONDITIONAL on RH + a uniform Hardy–Littlewood
  prime-pair conjecture, for q ∈ [N^{1/2+ε}, N]; unconditional knowledge is
  averaged-over-q only (Barban–Davenport–Halberstam/Hooley/Montgomery/Vaughan). ✓
(b) Conditional moments: all main theorems assume "Conjecture 1.1 (Uniform q-variant
  of the Hardy–Littlewood prime k-tuple conjecture)" (Montgomery–Soundararajan
  adapted); Gaussian/Poisson regimes by size of φ(q). ✓
⟹ the U6(e) honest-difficulty note on the dyadic Haar-variance identity (Lemma DV:
our spine ⟺ smoothed paired-class variance mod 2^s, with the individual-variance
problem OPEN at large modulus and moment theory CONDITIONAL) is accurately sourced.

## S4. BOURGAIN "PRESCRIBED DIGITS II" — VERDICT: **BARRED classification VERIFIED**
## (primary source obtained: arXiv:1307.0398 = Israel J. Math. 206 (2015) 165–182)

The window's inadmissibility claim is verified VERBATIM from Bourgain's own §1:
  "In the treatment of the major arcs, we switch immediately to multiplicative
  characters … This issue for Λ is classical and depends on Dirichlet L-function
  theory." / "we subdivide primitive characters X into two classes G and B ('good'
  and 'bad') depending on the zero-free region of L(s,X)" / "we are again invoking
  the Gallagher-Iwaniec estimate on the improved zero-free region of L(s,X) for X
  (mod q) with q a power of 2" / "possible Siegel zero's in any case forces us to
  introduce the class B, even if r were further reduced" / "possible Siegel zero's
  do not affect the final statement (though they play technically a role)."
So: Dirichlet L-functions + zero-free regions (Gallagher–Iwaniec, 2-power moduli) +
Siegel-zero bookkeeping are all load-bearing ⟹ BARRED under the campaign's
L-function-free discipline. ✓ ONE-PRIME NOT TWO-PRIME — verified from the theorem:
it counts single primes p < N = 2^n with r = |A| < cn prescribed binary digits,
asymptotic 2^{−r}N/log N; no prime-pair correlation anywhere. ✓ CONSISTENCY BONUS
(new, small): at r = 4 Bourgain's object 1[x_j = α_j, j ∈ A] has density 2^{−4} =
1/16 — EXACTLY our mask density; his theorem is precisely the one-prime analogue of
masked-νν, proved WITH L-functions. The window's difficulty class for masked-PP
(two-prime + our L-function bar) is thereby sharpened, not weakened. Locator note:
arXiv title carries a typo ("Prescribin the binary digits of the primes, II");
same paper as IJM 206 (2015); part I = IJM 194 (2013) = arXiv:1105.3895.

## S5. THE SHARP ONE-THRESHOLD FAILURE [73m window] — VERDICT: arithmetic **VERIFIED**;
## BANK with a constant-provenance caveat (wall content robust)

Arithmetic as displayed: X^{3/5}e^{−ρ²m/4} = e^{m(3log2/5 − ρ²/4)} → 0 ⟺ ρ² >
12log2/5 = 1.66355… > 1 ≥ ρ² — impossible. Exact-rational/float check: 12log2/5 =
1.6635532…; 3/5·log2 = 0.4158883…. ✓ (X ≍ 2^m; X^{3/5} = Vaughan pairing at the
classical θ = 4/5, 2θ−1 = 3/5 — same pairing PR II uses, S2.) CAVEAT (§94 honesty,
recorded so the bank is sharp): the displayed impossibility is relative to the tail
constant 1/4 (what the phase-union/two-sided machinery as banked provides). At the
Chernoff-ideal constant 1/2 (E_naive(ρ) = ρ²/(2log2) in X-exponent) the same chain
requires ρ² > 6log2/5 = 0.8318, i.e. ρ > 0.9120 — a nonempty sliver, but STRICTLY
INSIDE the HBP-closed sector (0.9120 > 0.863665), so it adds nothing; and no
constant in e^{−cρ²m} reaches the band's lower end ρ → 0. Banked form of the wall:
one-threshold sub-Gaussian × sup-Vaughan chains cannot close ANY fixed ρ below
0.912 even idealized (below 1.29 = √1.664 i.e. never, at the provable 1/4), while
the open band requires ρ ↓ 0 — multiscale (HBP-type self-similarity, which is how
0.863665 itself was reached) or arithmetic input REQUIRED. Consistent with and
subsumed by the U6(b) adversary walls.

## S6. SUMMARY OF VERDICTS
- S1 HBP peak-sector closure: **BANKED.** Lemma 1 statement + 10^{−8} margin verbatim
  in source; margin independently RECOMPUTED (true excess 1.4977·10^{−6}); θ =
  263/308 from Vaughan Thm 3.1 with P = N^{45/154−4ϖ} verbatim; 2θ−1 = 109/154 exact;
  §6–§7 L-function-free (martingale/Chernoff + dyadic self-similarity + h = 16 finite
  computation); major arcs (their L-function half) NOT consumed; transplant clean
  (proof intrinsic in L = m). Gloss fix: parameter is P, not "Y". Naive Chernoff gives
  only E = 0.538 < 109/154 — the citation is load-bearing.
- S2 Pintz–Ruzsa Lemma 6: **VERIFIED** verbatim (0.789401L, N^{−3/5}L^{−100}; origin =
  PR I Cor. 2); affordability = Vaughan-4/5 pairing (their (6.5): L^{−92}N), NOT
  263/308-compatible; fixed-contraction-insufficient framing correct (c₁^{2k−2} needs
  spare powers; Lemma R has none and needs a vanishing constant).
- S3 Leung frame: **VERIFIED** (individual V(N;q) open; moments conditional on
  Conjecture 1.1 uniform q-variant HL k-tuple).
- S4 Bourgain II BARRED: **VERIFIED** (L-functions/zero-free/Siegel verbatim in §1;
  one-prime only; r = 4 density = 1/16 consistency bonus).
- S5 one-threshold wall: arithmetic **VERIFIED**, banked with constant-provenance
  caveat; wall content robust (even idealized constant closes nothing below ρ = 0.912
  > 0.863665 = HBP's multiscale reach).
No dial contact. Vault only. Sources: arXiv:math/0201299 (full text), real.mtak.hu
124682 (PR II, full text), arXiv:2402.07941 (full text), arXiv:1307.0398 (full text);
all four extracted and read directly this audit; recomputation script inputs recorded
in S1 (h = 16, ξ = 1.181/0.905, F(1.181,16) = 4770.13773).
