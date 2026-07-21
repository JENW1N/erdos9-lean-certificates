# FABLE_MOAT_TRANSCRIPT — vaulted transcript of the §102 moat window
(Vaulted 2026-07-21 per process rule MV-9, from the in-context paste of the 93-min window.
Sections §2–§5, §8, §10–§15 and the ledger are VERBATIM-FAITHFUL reproductions of the
mathematical content (ChatGPT UI chrome stripped, LaTeX-mangling normalized to plain math).
Sections §1, §6–§7, §9, §16–§18 are FAITHFUL SUMMARIES — collation against them must be
flagged as summary-level. Collation targets per FABLE_MOAT_VERDICT: Thm 14.1's TMD
normalization, the expected-size clause, the W=2/census clause.)

## §2 (VERBATIM) — The moated rectangular family
J = ⌊log₂ X⌋, K = ⌊log log X⌋, L = J − 2K − 6. B = {1,…,L}, M = {L+1,…,L+K} (unused moat),
C = {L+K+1,…,L+2K}. Shifts h_{b,c} = 2^b + 2^c, b ∈ B, c ∈ C; R = LK.
Lemma 2.1 [PROVED]: 0 < h_{b,c} < X/32; (b,c) ↦ h_{b,c} injective (v₂(h_{b,c}) = b since b < c).
Lemma 2.2 [PROVED] (exact valuation moat): for (b,c) ≠ (b′,c′): if b ≠ b′ then
v₂(h_{b,c} − h_{b′,c′}) = min(b,b′) ∈ {1,…,L−1} (parenthetical factor 1 − 2^{b′−b} + 2^{c−b}
− 2^{c′−b} odd); if b = b′ then v₂ = min(c,c′) ∈ {L+K+1,…,L+2K−1}. No difference has
valuation in the moat {L,…,L+K}.
Lemma 2.3 [PROVED] (exact census): N_r = 2(L−r)K² for 1 ≤ r ≤ L−1; N_r = 2L(L+2K−r) for
L+K+1 ≤ r ≤ L+2K−1; 0 otherwise.

## §3 (VERBATIM) — Fixed local model
W even squarefree, W = 2·W_odd, ℓ = ord_{W_odd}(2) (ℓ = 1 if W_odd = 1).
Def 3.1 (admissible): for every odd r mod W there exist positive u,v with (r − 2^u − 2^v, W) = 1.
Lemma 3.2 [PROVED]: W = 2 is admissible (r − 2^u − 2^v odd). [NOTE: base conditional theorem
needs NO F1 quantifier — W = 2 suffices.]
Lemma 3.3 [PROVED] (local multiplicity floor): admissible W ⟹ for large X and every odd n:
#{(b,c) ∈ B×C : (n − h_{b,c}, W) = 1} ≥ LK/(4ℓ²).
Remark 3.4 [CITED—F1, quantifier caveat]: W_D = 2·∏_{ord_p(2) ≤ D} p is admissible if F1 is
read as excluding every finite cover; only the audited period range of F1 may be used.

## §4 (VERBATIM) — Centered representation function
c_W = W/φ(W). For odd n ∈ [X, 2X]:
R_X(n) = Σ_{b,c} Λ(n − h_{b,c});  M_X(n) = c_W Σ_{b,c} 1_{(n−h_{b,c}, W)=1}.
By Lemma 3.3: M_X(n) ≥ m_X := c_W·LK/(4ℓ²)  (4.1).
g_X(m) = 1_{[3X/4, 2X]}(m)·1_{m odd}·(Λ(m) − c_W·1_{(m,W)=1})  (4.2).
E_X(n) := R_X(n) − M_X(n) = Σ_{b,c} g_X(n − h_{b,c})  (4.3).
If R_X(n) = 0 then E_X(n) = −M_X(n), so |E_X(n)| ≥ m_X  (4.4). [Positivity spent HERE.]

## §5 (VERBATIM) — Fourier reduction and the same-b sector
ĝ_X(α) = Σ g_X(m)e(mα); B_X(α) = Σ_{b∈B} e(2^b α); C_X(α) = Σ_{c∈C} e(2^c α).
Lemma 5.1 [PROVED]: Σ_n |E_X(n)|² = ∫₀¹ |ĝ_X|²|B_X|²|C_X|² dα  (5.1).
C_X(d) = Σ_m g_X(m)·conj(g_X(m+d))  (5.2).
Split |B_X|² = L + Σ_{b≠b′} e((2^b − 2^{b′})α): variance = U_X + T_X  (5.3) with
U_X = L∫|ĝ_X|²|C_X|² = LK·C_X(0) + L·Σ_{c≠c′} C_X(2^c − 2^{c′})  (5.4)/(5.6)  [same-b sector]
T_X = ∫|ĝ_X|²(|B_X|²−L)|C_X|² = Σ_{b≠b′}Σ_{c,c′} C_X(h_{b,c} − h_{b′,c′})  (5.5)/(5.7)  [tied shell].

## §6–§7 (SUMMARY) — Elementary norms + sieve kill of U_X
‖g_X‖₁ ≪_W X, ‖g_X‖₂² ≪_W X log X (Chebyshev). Lemma 7.1 [CITED]: dimension-two upper-bound
sieve, uniform in nonzero even |d| ≤ X/8: Σ Λ(m)Λ(m+d) ≪ X(log log 3X)^{C₀} (local product ≤
(log log)^power; prime powers O(X^{1/2}log³X)). Lemma 7.2: |C_X(d)| ≪_W X(log log 3X)^{C₁}.
Prop 7.3 [PROVED]: U_X = o_W(XL²K²) (diagonal o by K ≍ log log X; off-diagonal LK(K−1) terms
× X(log log)^{C₁} ≪ XLK²(log log)^{C₁} = o(XL²K²) since K^{C₁+2}/L → 0).

## §8 (VERBATIM) — The tied moat decorrelation statement
Missing Lemma 8.1 [GAP] (TMD): for at least one fixed admissible W:
  |T_X| = o_W(X L² K²)     (TMD)
Stronger quantitative version: ∃ fixed δ > 0 with |T_X| ≪_{W,δ} X(log X)·L·K^{2−δ}  (TMDδ)
(implies TMD since L ≍ log X). TMD is a SIGNED global estimate — it does NOT ask for
Σ|C_X(h−h′)| = o(XL²K²), which would be substantially stronger.
[VAULT ANNOTATION, not window text — per FABLE_MOAT_VERDICT's binding entry clause: TMD is a
Romanov-type EXPECTED-SIZE bound at scale XL²K² (the square of the m_X floor times the block
count); o(1)-normalized restatements are malformed. Collators: treat this bracket as
adjudication gloss, the surrounding §8 text as verbatim.]

## §9 (SUMMARY) — Conditional theorem
Thm 9.1 [PROVED conditional on TMD]: TMD (one fixed admissible W) ⟹ #(A ∩ [1,N]) = o(N).
Chain: Chebyshev on |E_X| ≥ m_X against Σ|E_X|² = U_X + T_X = o(XL²K²); prime-power cleanup
O(X^{1/2}(log X)² log log X); dyadic blocks → density. Needs NO F2/F7/zero-density input.

## §10 (VERBATIM) — Exact oversampled quadrature
ω_X(α) = (|B_X(α)|² − L)|C_X(α)|²  (10.1); T_X = ∫₀¹|ĝ_X|²ω_X  (10.2).
Q = 2^M with X^{20} ≤ Q < 2X^{20}  (10.3).
Lemma 10.1 [PROVED]: T_X = (1/Q)Σ_{r mod Q} |ĝ_X(r/Q)|² ω_X(r/Q)  (10.4) — the integrand is a
trig polynomial of degree O(X) ≪ Q. [LOAD-BEARING degree condition — aliasing counterexample
on record in FABLE_MOAT_RESOLUTION.] Reduced denominators q = 2^j, 0 ≤ j ≤ M:
T_X = (1/Q)Σ_j Σ_{u mod 2^j odd} |G_j(u)|² ω_j(u)  (10.5), G_j(u) = Σ_m g_X(m)e_{2^j}(um).

## §11 (VERBATIM) — Primitive character expansion
For q = 2^j, j ≥ 2, m odd: e_q(um) = (1/φ(q))Σ_{χ mod q} τ_q(χ̄)χ(u)χ(m); τ_q vanishes for
every character induced from a proper divisor ⟹ only PRIMITIVE χ occur:
G_j(u) = (1/φ(q))Σ*_{χ} τ(χ̄)χ(u)D_j(χ),  D_j(χ) = Σ_m g_X(m)χ(m)  (11.2)/(11.3).
|τ(χ)| = √q for primitive. ε_χ = τ(χ̄)/√q. Pair expansion (11.5) with
K_j^×(ψ) = Σ_{u odd} ω_j(u)ψ(u) = Σ_{b≠b′}Σ_{c,c′}Σ_{u odd} ψ(u)e_q(u(h_{b,c} − h_{b′,c′}))  (11.6)/(11.7).

## §12 (VERBATIM) — Generalized Gauss support
Lemma 12.1 [PROVED]: ψ mod 2^j nonprincipal, induced by primitive ψ* mod 2^s, t = j − s:
Σ_{u odd mod 2^j} ψ(u)e_{2^j}(du) = 2^t·conj(ψ*)(d/2^t)·τ(ψ*) if v₂(d) = t; 0 otherwise  (12.1).
Prop 12.2 [PROVED]: (1) t ∉ {1,…,L−1} ⟹ K_j^×(ψ) = 0; (2) ψ(−1) = −1 ⟹ K_j^×(ψ) = 0
(ω_j(−u) = ω_j(u)); (3) ψ even, 1 ≤ t ≤ L−1:
K_j^×(ψ) = 2^t τ(ψ*) Σ_{min(b,b′)=t} conj(ψ*)((h_{b,c} − h_{b′,c′})/2^t)  (12.2).
Survivors: ratio even, imprimitive, conductor drop = a tied valuation EXACTLY; primitive
ratios (t = 0) vanish identically. Entrywise |K_j^×(ψ)| ≤ 2(L−t)K²·2^j/2^{t/2}·… (12.3)
[entrywise absolute-value use reproduces large-sieve-type loss — NOT sufficient for TMD].

## §13 (VERBATIM) — Principal sector
K_j^×(1) via Ramanujan sums; c_{2^j}(d) = 0 if v₂(d) ≤ j−2  (13.2).
Lemma 13.1 [PROVED]: j ≥ L+1 ⟹ K_j^×(1) = 0. Lemma 13.2 [PROVED]: with Q ≍ X^{20}, the total
χ = χ′ contribution to T_X is O_W(X^{−2}) (uses Σ_{χ mod q}|D_j(χ)|² ≤ (2X+q)‖g_X‖₂²
[audit: true constant 5X/8 + q/2 — ~3× slack; full character group, no primitivity needed]).
Denominators q ∈ {1,2}: ≪ ‖g_X‖₁²L²K²/Q = O_W(X^{−2})  (13.6).

## §14 (VERBATIM) — Exact nonprincipal form (THE GAP)
N_{X,W}(Q) := (1/Q)Σ_{j=2}^{M} (2^j/φ(2^j)²) Σ_{χ,χ′ primitive mod 2^j, χ≠χ′, ψ=χχ̄′ even,
1 ≤ j−s(ψ) ≤ L−1} ε_χ ε̄_{χ′} D_j(χ) conj(D_j(χ′)) K_j^×(ψ)   (14.1)
Thm 14.1 [PROVED]: T_X = N_{X,W}(Q) + O_W(X^{−2})  (14.2)   [TMD ⟺ NTM].
Missing Lemma 14.2 [GAP] (NTM): |N_{X,W}(Q)| = o_W(XL²K²) for some fixed admissible W.

## §15 (VERBATIM) — Moat normal form
For b = t, b′ = t+Δ (1 ≤ Δ ≤ L−t): (h_{b,c} − h_{b′,c′})/2^t = 1 − 2^Δ + 2^{c−t} − 2^{c′−t}
(15.1); reverse orientation = negative with c,c′ swapped; even ψ ⟹ equal contributions.
Lemma 15.1 [PROVED]: K_j^×(ψ) = 2^{t+1}τ(ψ*)Σ_{Δ=1}^{L−t}Σ_{c,c′} conj(ψ*)(1 − 2^Δ + 2^{c−t}
− 2^{c′−t})  (15.2); c − t ≥ K+2 ⟹ cap terms divisible by 4; Δ ≥ 2 arguments ≡ 1 mod 4,
Δ = 1 arguments ≡ −1 mod 4 (evenness permits ×(−1)) ⟹ all arguments in 1+4Z₂ (Postnikov domain).

## §16–§18 (SUMMARY) — Wall audit + auxiliary tools
Shifted products before completion (W4 ✓); ratio degree one (W5 ✓); no premature ℓ² collapse
(W2 ✓); exact census not W9; W6 coherent-column sector = the peeled U_X. MW ordering cited as
precedent [HEURISTIC bridge to F3–F5 explicitly flagged GAP]. Prop 17.1 [PROVED]: subgroup
equidistribution 2nd-moment bound (1/K + 1/d)(1/d + d/(Lp))·… for N_p(r). Prop 18.1
[CITED—F6 + PROVED]: Lorentz-form weighted depth energy via PSD congruence kernel + level sets
(≡ the W4-bank family). [GAP]: level-set masses of |D_j(χ)| needed to consume it — the W7
coefficient-spending obstruction restated.

## Ledger (VERBATIM, abridged)
PROVED: reduction, geometry, local main term (W=2 unconditional), same-b removal, conditional
implication, character dissection (6 exact vanishing classes), TMD ⟺ NTM, moat normal form,
Props 17.1/18.1. CITED: F1 (optional richer-W only), F3–F6, Chebyshev/sieve/Gauss-sums, MW
ordering. GAP: NTM (14.1) — sole analytic gap. Final: TMD ⟺ NTM ⟹ density(A) = 0; unconditional
NOT established.
