# FABLE_NU_MULTIPLICITY — the determinantal ν for the actual K4 kernel
(2026-07-18 evening. Task: verify the external determinantal averaging criterion, compute ν for
our completed pair kernel after removing ι(x)=−d−x, settle DIAL vs WALL. Sources read in full:
CROSS_D_K4_FULL_BOX (Thm 1–3, §4–6), AGENT2_CROSSD_POSTNIKOV (§1–§9), LEMMA_62S §0–§3
(L-1…L-4, S-0, 6₂-S⁰), MATH_NOTES §62–§67, FABLE_JITER_ATTACK. Numerics: scratchpad
nu_check.py, exact 2-adic arithmetic, all five checks PASS. Grades fail-closed:
PROVED / CITED / HEURISTIC / REFUTED.)

## 1. The criterion is CORRECT — with two load-bearing gates [PROVED, with caveats]
(a) Sublevel lemma: det B(a)=unit·G(a)^ν, G with a unit partial ⟹ #{a: v₂(det B)≥h} ≪ 2^{−h/ν}
of the box — correct (unit derivative ⟹ each level set v₂(G)≥j is an exact 2^{−j} fibration,
Hensel). (b) Averaging: Σ_h 2^{h/2−h/ν} = O(m) for ν≤2, = 2^{m(1/2−1/ν)} (power loss) for ν≥3 —
correct arithmetic. Two gates: (i) #ker B = 2^{min(v₂ det B, m)} needs ≤1 non-unit elementary
divisor (fails on any rank-deficient locus — the criterion's own "rank-0" exclusion); (ii) the
pointwise input |S| ≤ Q·2^{d(a)/2} is a QUADRATIC-model bound: it requires a single dominant
quadratic Taylor leg at the critical scale. Gate (ii) is where our object decides everything.

## 2. Level 1 (the pair kernel itself): criterion applies, ν = 1 [PROVED; consistency check]
Involution removed explicitly: ι(a) = −sd−a fixes a(a+sd), hence m_s; the two stationary points
r± of AF′(r)=A′F′(r−v) are ι-conjugate, separated by √Δ_stat, Δ_stat = d²λ²+4AA′v². Factor it:
it is the norm form (dλ)² + AA′(2v)²; AA′ ≡ 1 (8) so −AA′ ≡ 7 (8) is a 2-adic NONSQUARE ⟹
ANISOTROPIC ⟹ no repeated factor. Exact valuation law (verified, 4000 exact samples, nu_check §B):
v₂(Δ) = 2+2v₂(v) below the cap, = 2δ above it, and on the tie stratum v₂(v)=δ−1 EXACTLY 2δ+1 —
ODD, so Δ is a nonsquare and the critical locus is EMPTY there (the same "nothing survives to be
hard" as S-0/L-4's b=2 stratum). det B ~ √Δ·unit ⟹ v₂(det B) = 1+v₂(v) capped at δ: the residual
factor is G(v)=v (unit derivative), multiplicity **ν = 1**. The criterion then gives averaged
square-root cancellation — which is exactly LEMMA_62S Thm 6₂-S⁰/6₂-S, already PROVED (all 16
sign-systems, ν∈{1,2,b,δ,δ+b−2}, v₂(Ψ″)=ν−1, growth linear in the family parameter). The
criterion reproduces proved ground. But the pair kernel is NOT the dial: the dial is the level-2
energy D^{(2)}(t) of this family (J-iter), and there the gates fail.

## 3. Level 2 (the dial-relevant K4 object): the computation
(a) **Rank gate fails as stated, fixably.** The 8-variable Hessian of Φ=m₁−m₂−m₃+m₄ has
v₂(det)=8 in (a,d)-coordinates (block det −4/(a³B³), identity sd(3a²+3asd+s²d²)+a³=(a+sd)³,
nu_check §C) — but AGENT2 §2 [PROVED]: four p-directions are EXACTLY FLAT. det B ≡ 0 on the full
object; d(a)=min(v₂ det B, m) undercounts nothing only after quotienting the flat fibration.
That quotient is legal (exact bijection (a,d)↔(m,p), unit Jacobian, CROSS_D Thm 1) and its cost
is precisely the "one factor of F" of AGENT2 §8/(6.8): the energy lives on the exceptional slice
k=0 where 2-dim Plancherel gives nothing.
(b) **Multiplicity of the residual factor: ν = 2, SHARP — not ≥3, no rank-0 locus off the flats.**
On the quotient the transversality determinant is the four-jet alternant, with EXACT factorization
(AGENT2 (5.5), re-verified on the actual curve g(x)=−x/(A(A+Kx)) by exact 2-adic determinants,
300 random tuples, nu_check §D): v₂(det Γ) = 8κ + Σ_{i<j} v₂(xᵢ−xⱼ). Residual G = Vandermonde:
six linear factors, EACH with unit partial (ν=1 each). Their joint sublevel count has exponent
exactly 1/2 (AGENT2 Thm 5.1; sharpness = the all-four collision family, codim 3h vs valuation 6h
⟹ 6h/3h = 2; Monte-Carlo tail P(V≥β)·2^{β/2} flat up to polylog, nu_check §E): in the
criterion's language **#{v₂(det B) ≥ h} ≪ polylog·2^{−h/2}, i.e. ν = 2** — the good boundary case.
(c) **But gate (ii) fails: the critical scale is CUBIC–QUARTIC-TIED.** The ι-quotient consumes
the quadratic leg (m′ ↔ x²; the first renormalization linearizes to the hyperbola, J₂-reachable —
FABLE_JITER §2.1), and the /2^{ν′} renormalization pushes the surviving phase onto the higher
legs of the Postnikov log, whose ledger is w_k = v₂(4^k/k) = 2k−v₂(k): w₁,w₂,…=2,3,6,6,10,11
(nu_check §A). **w₃ = w₄ = 6**: the cubic and quartic legs sit at the SAME 2-adic scale — and
this is not an artifact of the log chart: in L-4's operative ledger k(b−2)+s₂(k) the same tie
3b−4 = 4b−7 occurs exactly at b = 3, the MINIMAL coherent shift valuation (S-0 forces 8|l), i.e.
on the dominant stratum carrying half the support. So after the involution is removed there is
no single dominant leg: no unit-derivative quadratic model exists at the critical scale, the
pointwise |S| ≤ Q·2^{d(a)/2} is unavailable, and what stationary phase actually delivers at a
tied cubic scale is the fold/degenerate exponent. This is verbatim the criterion's own third
failure mode: **nonquadratic (cubic) critical scale**.

## 4. Reconciliation [PROVED-level bookkeeping]
The "off by one factor of F" (AGENT2 (6.8), MATH_NOTES §66) is EXACTLY this: with ν=2 and the
quadratic local model, the criterion would give E₄ ≪ polylog·(F⁶+F⁸2^{−L}) = (CD4) ⟹ J-iter paid
⟹ dial moves. The unavailable local square-root at the tied scale costs exactly the square root
of one source fiber = one F: F⁷ = F⁶·F. So the residual F is NOT a ν≥3-vs-ν≤2 question (the
multiplicity is 2, sharp); it is the ν=2-but-nonquadratic-scale question. This also squares with
"leaning blocked"→blocked (§62–§64): Agent 4's explicit family saturates the N₂^{3/2} scale, the
half power 2^{−t/2} recurs (FABLE_JITER dichotomy), and the small-prime/degenerate efficient-
congruencing route pays the same fold exponent. Three prior independent mechanisms + this one
(criterion-internal) now agree on the SAME wall, each naming the same scale.

## 5. Verdict
- Criterion: VERIFIED (correct as an averaging lemma; two applicability gates).
- Level 1 (pair kernel): ν = 1, criterion applies, reproduces the PROVED Lemma 6₂-S — no new gain.
- Level 2 (K4, the actual last piece): flat directions quotiented, residual det B factors into six
  unit-derivative linear factors, joint sublevel multiplicity ν = 2 SHARP (numerics + Thm 5.1);
  the ν≤2 ⟹ DIAL branch is INAPPLICABLE because the quadratic reduction provably fails at the
  cubic–quartic-tied critical scale w₃ = w₄ = 6 (= L-4 tie at b = 3, the dominant coherent
  stratum). The determinantal method delivers only the fold exponent there; the loss is the
  proved factor F (F⁷ vs F⁶), attained by the saturating family. DIAL MOVES is REFUTED as a
  consequence of this criterion. (J-iter) itself remains formally open, but every quantitative
  output lands on the FKM/twelfth-moment barrier scale. Dial UNMOVED: b* = 30/13, c* = 2/15.

ν = 2 (sublevel multiplicity, sharp; no rank-0 locus, no ν≥3 factor); VERDICT: WALL CONFIRMED at
the cubic critical scale — the criterion's own nonquadratic-critical-scale failure mode (w₃=w₄=6,
tied at b=3), not a multiplicity-ν≥3 wall; the ν≤2 dial branch is inapplicable, the loss is
exactly the one factor of F, and the last piece is genuinely the FKM/twelfth-moment barrier.
Dial UNMOVED: c* = 2/15, b* = 30/13.
