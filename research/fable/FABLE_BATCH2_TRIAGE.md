# FABLE_BATCH2_TRIAGE — 10 (EX)-mission windows (2026-07-21, ~7:55 AM sends)
(Vaulted per MV-9. All ten windows ran the EXCHANGE DISPERSION prompt (§117-validated).
NO window claims full (EX); all fail-closed clean. Convergence is extreme: all ten proved
the same D₁ closure by the same sieve skeleton with ≥4 distinct citation pedigrees.)

## T1. ★ COMPLETE UNCONDITIONAL CLOSURE OF D₁ (convergent ×10 — the batch's theorem)
STATEMENT: for every fixed odd squarefree W: |D₁(d,W)| ≪_W m³·(log m)^{O(1)} = o_W(m⁴)
(variants: C_W m³ exactly [3 windows]; m³log(m+2) [4]; m³(1+log m)^{14,16} [2];
m⁴/log m + C_W m³ [1]). THE ENTIRE ONE-EXCHANGE FAMILY — the m-WEIGHTED, a-priori more
dangerous half of the exchange mass — IS CLOSED, including after any c_ℓ^{−2} division
(inner limsup exactly 0 per fixed ℓ).
PROOF SKELETON (identical across windows): (i) fixed-shift dimension-two sieve upper bound
  #{p ≤ Y : p, p+2r prime} ≪ (2r/φ(2r))·Y/(log Y)²   [uniform in r]
(citations used: Ford Sieve Methods Notes Thm 2.5/Cor 2.6; Halberstam–Richert Thm 5.7 /
Ch.5; Ding–Verwee JNT 289 (2026) Lemma 3.2 (Selberg); one window re-derived from Tao's
fundamental lemma with self-computed dimension κ=28,32); (ii) per-shift absolute majorant
  2^{−m}Σ_x |g(x)g(Tx)| ≪_W 1 + H/φ(H) ≪_W S₂(H)+1,  H = |shift| < 2^{m+1}
(positivity |gg| ≤ νν+νβ+βν+ββ; prime-prime via the sieve, cross terms O_W(1) via
Chebyshev/PNT-upper, model-model ≤ B_W²; 2^{−m} = 4/X exact); (iii) THE ROMANOFF ORDER
AVERAGE: with e(q) = ord_q(2),
  Σ_{q odd squarefree} μ²(q)/(φ(q)·e(q)) < ∞
(elementary proofs ×4: q | M_K = Π(2^j−1), σ(M_K)/M_K ≪ loglog M_K, partial summation;
also CITED Erdős (14) with B=3; Chen–Sun/Elsholtz–Schlage-Puchta tail ≤ 2.7961·logD/D);
hence Σ_{t≤M}(2^t−1)/φ(2^t−1) ≪ M and
  Σ_{a≠b} |2^b−2^a|/φ(|2^b−2^a|) = 4Σ_t (m−t)(2^t−1)/φ(2^t−1) ≪ m²
(uses |2^b−2^a| = 2^{min}(2^t−1), H/φ(H) = 2(2^t−1)/φ(2^t−1)); (iv) weight |m−k−1| ≤ m ×
m(m−1) ordered pairs ⟹ m·m² = m³. DMR rider respected (no residue-conditioned primes);
X2 respected (W one modulus); no L-functions.

## T2. D₂: THE SIEVE RECOVERS THE CRITICAL BOUND + EXACT STOPPING POINT (convergent)
(a) DIVISOR-INCIDENCE COUNT (convergent): for odd q, three exponents fixed ⟹ the fourth
solves 2^j ≡ R (mod q) in ≤ m/e(q)+1 values (one residue class mod e(q)):
  N_q := #{Q ∈ Q_m : q | h_Q} ≪ m³(m/e(q) + 1).
(b) With the odd-divisor expansion H/φ(H) = 2Σ_{q|H odd} μ²(q)/φ(q) and Σ_{q≤2^{m+1}}
μ²(q)/φ(q) ≪ m:
  Σ_{Q∈Q_m} S₂(h_Q) ≍ m⁴   (UPPER via T1(iii)+(a); LOWER via S₂ ≥ 2C₂ > 0, |Q_m| ≍ m⁴/4)
⟹ **|D₂(d,W)| ≪_W m⁴ PROVED (arithmetically, by the sieve — see T4: this SUPERSEDES the
prompt's erroneous CS attribution)** and the termwise sieve+triangle chain stops EXACTLY
at critical scale — proved failure display, both directions.
(c) SECTOR CLOSURES (all proved, all vanishing fractions): pair-generated families
(≪_W S_m·m², closes S_m = o(m²)); gap-value families (≪_W |G|·m³, closes |G| = o(m));
EQUAL-GAP sector E_m = {diam A = diam B} (≍ m³/3; via the factorization h = 2^u(2^t−1)
(2^r+1), submultiplicativity of σ(n) = Π(p−1)/(p−2), and the NEW plus-sign Romanoff
average Σ_{r≤M} σ(2^r+1) ≪ M [q | 2^r+1 ⟹ e(q) | 2r]); TRANSLATION sector B = A+t
(Θ(m³)); span/collision/near-collision sectors (fractions up to Θ(1/log m)); index-sum
slabs |σ(A)−σ(B)| ≤ log m. Best closed D₂ fraction in one window: Θ(1/(log m·loglog m)).
(d) RESIDUAL (= Lemma R, displayed with exact quantifiers in every window): the bulk
prime-vs-model dispersion on the density-1 family (all exponent gaps large, unequal
gaps): limsup (P₂ − M₂)(B_m)/m⁴ ≤ 0 in the nested c_ℓ form. Several windows PROVED
(EX) ⟺ Lemma R after their removals. One window noted the discarded CROSS TERMS −νβ−βν
and the sieve's leading constant are exactly where the missing bulk information lives.

## T3. NEW BANK CANDIDATES (beyond T1/T2)
- The per-shift majorant lemma (T1(ii)) — reusable for ANY lacunary shift family.
- Romanoff toolkit: order sum (4 elementary proofs + 2 citations); Mersenne average
  Σσ(2^t−1) ≪ M; PLUS-SIGN average Σσ(2^r+1) ≪ M (new); S₂(Δ) ≪ loglog(3|Δ|) pointwise
  (via Rosser–Schoenfeld n/φ(n) < e^γ loglog n + 2.50637/loglog n, Thm 15).
- Divisor-incidence N_q counts for 1-, 2-, 3-free-exponent congruence families (T2(a),
  gap-restricted variants ≪ |T|m²(m/e(q)+1)).
- The exact S₂ singular-series computation for binary shifts (ρ_H(p) = 1 if p|H else 2;
  S₂(H) = 2C₂Π_{p|H,p>2}(p−1)/(p−2) = 2C₂Σ_{r|H}λ(r)).
- (EX) ⟺ Lemma-R reduction of record.

## T4. ⚠️ THE NORMALIZATION AUDIT — E1-ERRATUM (prompt error, caught by 4 windows)
FOUR windows independently proved: under the LITERAL D₂ display (multiplicity-one over
|Q_m| = C(m,2)C(m−2,2) ≍ m⁴/4 exchange pairs), per-shift Cauchy–Schwarz from the
displayed L² bound (2^{−m}Σ|g|² ≪_W m) gives only O_W(m⁵), NOT O_W(m⁴) — with ATTAINING
witnesses: (w1) the constant field f ≡ √m: D₂[f] = m·2^{−m}Σ_{k∈K_m}C(m,k)C(k,2)C(m−k,2)
≍ m⁵ (binomial mass of K_m → 1; C(k,2)C(m−k,2) ≍ m⁴ centrally); (w2) a scaled first-
Johnson-eigenfunction on one layer, D₂ = mλ_k = Θ(m⁵), λ_k = C(k,2)C(m−k,2)(1−2(k−2)/
(m−k)). VERDICT: the prompt's E1 sentence "trivial Cauchy–Schwarz per shift gives D₁+D₂ =
O_W(m⁴) EXACTLY at target scale" is TRUE FOR D₁ (m² shifts × weight m × corr ≪ m = m⁴)
but FALSE FOR D₂ as attributed — the orchestrator's own gloss, NOT part of the audited
chain (§117/CB-42 contain the equivalence and D₀ = O(m³) only; no banked object asserted
the CS-attribution). THE CONCLUSION IS NEVERTHELESS NOW TRUE AND PROVED by T2(b): the
SIEVE (not CS) gives |D₂| ≪_W m⁴. Net effect: E1's pedigree corrected, its content
upgraded from (erroneous-trivial) to (proved-arithmetic); the "one power of room"
framing survives in the correct form: trivial-CS ceiling m⁵ → sieve ceiling m⁴ (critical)
→ target o(m⁴), diagonal floor m³. AUDIT MUST CONFIRM: nothing in CB-35..42 / §117 /
FABLE_B1MJ_* consumed the erroneous attribution.

## T5. THE STRATEGIC PRIZE — THE CONSTANT-MATCHING ROUTE (next strike)
The batch reduces (EX) to: beat the sieve CONSTANT on the D₂ bulk. All pieces now on the
table: per-shift sieve bound WITH h-dependent constant S₂(h); Σ S₂(h_Q) ≍ m⁴ with an
EXPLICIT leading constant; the model correlations [ββ], [νβ] are COMPUTABLE census
objects (E4) — and the windows' crude majorant (positivity, which DISCARDS the model
subtraction) is exactly what stops at O(m⁴). THE MECHANISM TO TEST: as W_ℓ grows through
products of small primes, β_{W_ℓ} absorbs the local factors p | W_ℓ of the singular
series; the per-shift sieve-vs-model discrepancy should localize to the p ∤ W_ℓ TAIL of
S₂(h) — and the tail of the Romanoff order sum is SUMMABLE-SMALL (Chen–Sun: ≤ 2.7961
logD/D past order D). If the discrepancy constant → 0 along W_ℓ, (EX) CLOSES. This is
E5's "the game is the constant," now with every ingredient banked or in this batch.
