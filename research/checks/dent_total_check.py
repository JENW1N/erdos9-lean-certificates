#!/usr/bin/env python3
# dent_total_check.py -- exact computations for FABLE_DENT_TOTAL.md
# (session b3ba2db7, 2026-07-21; "total the bank" audit for G_off, value-selected systems)
#
# Currency: exponents of X, exact Fractions. M = X^m with m = 1/2 (corpus normalization),
# V = M^sigma, V^2 = X^sigma. Unsaturated consumed scope only: q >= 2^C q1, q1 = V^2/M.
# Capacity Q_I = q(1+U), U = min(U0, T), U0 = max(1, V^2/q), T = X/q (full range).
# Cell count |Omega| = Q_I M^2 V^-4. Banked unconditional per-interval count:
#   R <= X^eps * (M^2/V^2 + M Q_I / V^2)  [diagonal MVT + full-family Parseval genre].
#
# PART A: the exponent LP. Adversary chooses depth profile + mass distribution + phases
#   subject to BANKED constraints only:
#     (C1) entry cap (4.1):        |G_ij| <= X^eps Q_I^{1/2}
#     (C2) Lemma O row ell^2:      sum_j |G_ij|^2 <= X^eps (q M U' + M^2 1_{M>q})
#     (C3) CAP depth capacity:     #{j : v2(A_i-A_j) >= r} <= C0 Q_I 2^{-r}
#     (C4) Parseval masses:        mu_i <= X^eps, sum mu_i <= X^eps R
#     (C5) W4 / B9-F6 depth energy (a THEOREM given C3 -- verified as slack, not binding)
#   Analyst routes (all-banked): LS = Lemma-O + Cauchy; CAP-trivial = R^2 * entry cap;
#   both = TF-LS0 (TKCOMP 6.1). Model-level (L1-conditional) routes DS_off / DS_cusp
#   computed separately and NOT counted in the unconditional total.
#
# PART B: W4-slack on the extremal configuration (the dent candidate named by the task:
#   "W4 applied with the actual coefficient masses as weights").
# PART C: Hadamard vs coherent adjudication (quadratic-form value of H vs J).
# PART D: the single-relaxation consumption arithmetic ((6.6)_eta -> gamma = eta/2).

from fractions import Fraction as F
import itertools, math, random

m = F(1, 2)  # M = X^{1/2}

def scope_data(sigma, qe):
    """Return dict of exponents for a consumed configuration, or None if out of scope."""
    v2 = sigma          # exponent of V^2  (V = M^sigma = X^{sigma/2})
    q1 = sigma - m      # exponent of q1 = V^2/M
    if qe < q1:         # saturated regime q < q1*2^C -> POL-SAT, excluded (SPEC2 PF-0(alpha))
        return None
    Te = 1 - qe         # T = X/q
    U0 = max(F(0), v2 - qe)   # exponent of U0 = max(1, V^2/q)
    Ue = min(U0, Te)
    if Ue < 0:
        return None
    QI = qe + Ue        # capacity exponent
    ce = qe - q1        # quotient modulus c = q/q1
    Om = QI + 2 * m - 2 * v2   # |Omega| = Q_I M^2/V^4
    Rmax = min(Om, m + QI - v2)  # R <= min(|Omega|, M Q_I/V^2) (banked count genre)
    Rmax = max(Rmax, F(0))
    return dict(sigma=sigma, qe=qe, v2=v2, q1=q1, Ue=Ue, QI=QI, ce=ce, Om=Om, Rmax=Rmax)

def rowE(d):
    """Lemma O row ell^2 ceiling exponent: qMU' + M^2*1_{M>q}."""
    return max(m + d['QI'], 2 * m) if d['qe'] < m else m + d['QI']

def adversary_value(d, Re):
    """Max of G_off exponent over banked-constraint configurations.
    Structure: S rows 'alive-coherent' with common entry size s and mass mu<=1:
       G = S^2 * s,  subject to  s <= QI/2 (entry cap C1),  S + 2s' ... in exponents:
       rowE: (S-1 partners) + 2*s <= rowE   ;   S <= Re  ; depth-capacity C3 is
       never binding for s <= cap (checked separately in PART A2).
    Exponent LP: maximize 2S + s  s.t.  s <= QI/2,  S + 2s <= rowEe,  S <= Re, S>=0.
    """
    cap = d['QI'] / 2
    rE = rowE(d)
    best = None
    # candidate vertices of the little LP
    for S in {Re, max(F(0), rE - 2 * cap)}:
        if S < 0 or S > Re:
            continue
        s = min(cap, (rE - S) / 2)
        if s < 0:
            continue
        val = 2 * S + s
        if best is None or val > best:
            best = val
    return best

def routes(d, Re):
    LS = (m + d['QI']) / 2 + F(3, 2) * Re          # Lemma O + Cauchy (M<=q branch)
    if d['qe'] < m:                                 # M > q : Lemma O has M^2 term
        LS = max(LS, m + F(3, 2) * Re)
    CAPTRIV = 2 * Re + d['QI'] / 2                  # R^2 * entry cap
    TFLS0 = min(LS, CAPTRIV)
    # model-level (L1-conditional) sup-kernel + W4 routes (NOT unconditional):
    DS_off = d['ce'] / 2 + d['QI'] / 2 + F(3, 2) * Re     # off-cusp kernel * W4@1/2
    DS_cusp = 2 * d['ce'] / 3 + d['QI'] / 3 + F(5, 3) * Re  # cusp 2/3-law * B9@1/3
    return dict(LS=LS, CAPTRIV=CAPTRIV, TFLS0=TFLS0, DS_off=DS_off, DS_cusp=DS_cusp)

print("=" * 100)
print("PART A: exponent LP over the consumed grid  (exact Fractions; M = X^{1/2})")
print("=" * 100)
sigmas = [F(13, 20), F(7, 10), F(3, 4)]
qgrid = [F(2, 15), F(1, 5), F(1, 4), F(3, 10), F(2, 5), F(1, 2), F(23, 40),
         F(3, 5), F(7, 10), F(4, 5), F(9, 10), F(1)]
Rfracs = [F(1, 8), F(1, 4), F(1, 2), F(5, 8), F(3, 4), F(7, 8), F(1)]

worst_gamma = None
worst_at = None
n_checked = 0
mismatch = 0
l1_region = []
for sigma in sigmas:
    for qe in qgrid:
        d = scope_data(sigma, qe)
        if d is None or d['Rmax'] <= 0:
            continue
        # also insert the crossover R = M and R = Rmax into the R grid
        Rlist = sorted(set([f * d['Rmax'] for f in Rfracs] + ([m] if m <= d['Rmax'] else []) + [d['Rmax']]))
        for Re in Rlist:
            if Re <= 0:
                continue
            n_checked += 1
            adv = adversary_value(d, Re)
            rt = routes(d, Re)
            if adv != rt['TFLS0']:
                mismatch += 1
                print(f"  MISMATCH sigma={sigma} q=X^{qe} R=X^{Re}: adv={adv} vs TFLS0={rt['TFLS0']}")
            # gamma in the task's normalization: G_off = Q_I^{1/2} R^{2-gamma}
            gamma_pt = 2 - (adv - d['QI'] / 2) / Re
            if worst_gamma is None or gamma_pt < worst_gamma:
                worst_gamma = gamma_pt
                worst_at = (sigma, qe, Re)
            # record where the L1-conditional model route would dip below TF-LS0.
            # HONEST route only: DS_cusp (the 2/3-law is the uniform sup majorant;
            # DS_off would additionally need cusp-mass control = PF-3a <- PF-1, open).
            if rt['DS_cusp'] < rt['TFLS0']:
                l1_region.append((sigma, qe, Re, rt['TFLS0'] - rt['DS_cusp']))

print(f"\nconfigs checked: {n_checked};  adversary == TF-LS0 on all: {mismatch == 0}")
print(f"WORST (infimum) gamma over consumed grid: {worst_gamma}  at (sigma,q_e,R_e) = {worst_at}")

# corner spotlight
d = scope_data(F(7, 10), F(1))
print("\n--- zero-slack corner (q = X, T ~ 1, M = X^{1/2}, sigma = 7/10) ---")
print(f"    q1 = X^{d['q1']}, c = X^{d['ce']}, Q_I = X^{d['QI']}, |Omega| = X^{d['Om']}, Rmax = X^{d['Rmax']}")
for Re in [m, d['Rmax']]:
    adv = adversary_value(d, Re)
    rt = routes(d, Re)
    gamma_pt = 2 - (adv - d['QI'] / 2) / Re
    tgt = d['QI'] / 2 + F(3, 2) * Re
    print(f"    R = X^{Re}: bank total = X^{adv}  (target X^{tgt}, excess X^{adv - tgt}); "
          f"gamma_pt = {gamma_pt};  routes LS=X^{rt['LS']} CAPTRIV=X^{rt['CAPTRIV']}")

# A2: depth-capacity consistency of the extremal configuration (certificate feasibility)
print("\n--- A2: certificate feasibility at the crossover (R = M) at the corner ---")
Re = m
S = Re
s = min(d['QI'] / 2, (rowE(d) - S) / 2)     # entry exponent used by the adversary
print(f"    entries s = X^{s} vs entry cap X^{d['QI']/2} -> at cap: {s == d['QI']/2}")
# depth needed for kernel realization at that entry size: c*2^dep = s^2 -> dep = 2s - c
dep = 2 * s - d['ce']
partners = d['QI'] - dep                      # CAP partner exponent at that depth
print(f"    kernel depth 2^dep = X^{dep} (= q1 U'), CAP partners at that depth = X^{partners},"
      f" need >= R = X^{Re}: {partners >= Re}")
print(f"    row-energy saturation: S + 2s = X^{S + 2*s} vs Lemma-O ceiling X^{rowE(d)}: "
      f"{S + 2*s == rowE(d)}")

print("\n--- A3: where would the FIRST dent open if L1 (twisted-kernel sup law) lands? ---")
if l1_region:
    best = max(l1_region, key=lambda t: t[3])
    print(f"    L1-conditional improvement region exists: {len(l1_region)} grid points;")
    print(f"    largest conditional saving X^{best[3]} at sigma={best[0]}, q=X^{best[1]}, R=X^{best[2]}")
    lows = sorted(set((t[0], t[1]) for t in l1_region))
    print(f"    (sigma, q) pairs in region: {lows}")
else:
    print("    none on this grid")

print()
print("=" * 100)
print("PART B: W4 with actual masses -- slack on the extremal configuration (exact)")
print("=" * 100)
# On the extremal certificate all S = R rows sit in one class at depth 2^dep = q1 U'.
# W4/B9 depth-energy bound at capacity Q_I:   sum 2^{delta/2} <= Q_I^{1/2} R^{3/2};
# certificate's actual depth sum: R^2 (q1 U')^{1/2}.  Slack factor = (c/R)^{1/2}.
for (sigma, qe) in [(F(7, 10), F(1)), (F(7, 10), F(3, 5)), (F(3, 4), F(1))]:
    d = scope_data(sigma, qe)
    Re = min(m, d['Rmax'])
    dep = d['q1'] + d['Ue']
    actual = 2 * Re + dep / 2
    w4bound = d['QI'] / 2 + F(3, 2) * Re
    print(f"  sigma={sigma}, q=X^{qe}, R=X^{Re}: depth-sum actual X^{actual} vs W4 X^{w4bound}"
          f" -> W4 slack X^{w4bound - actual} = (c/R)^(1/2)? {w4bound - actual == (d['ce'] - Re)/2}")
print("  => W4 is NOT the binding constraint on the certificate (slack (c/R)^{1/2} >= 1);")
print("     tightening the weighted energy inequality cannot cut the adversary.")

# numeric confirmation on an explicit one-class 2-adic family (B9 sharpness + W4 slack)
print("\n  numeric: one-class cluster (B9-saturating) vs W4 bound, and flat-mass extremality")
random.seed(20260721)
def depth_sum(A, x, theta=0.5):
    S = 0.0
    for i in range(len(A)):
        for j in range(len(A)):
            if i != j:
                v = (A[i] - A[j]) & -(A[i] - A[j])   # 2^{v2(diff)}
                S += (v ** theta) * x[i] * x[j]
    return S
R_, cap_ = 64, 4096
r0 = int(math.log2(cap_ // R_))
A = [1 + (2 * i + 1) * (1 << r0) for i in range(R_)]   # one class mod 2^{r0}, capacity-consistent
flat = [1.0] * R_
Sflat = depth_sum(A, flat)
bound = (cap_ ** 0.5) * (R_ ** 1.5)
print(f"    R={R_}, capacity={cap_}: flat depth-sum/bound = {Sflat/bound:.3f}  (O(1) -> B9 sharp)")
best_ratio = Sflat / bound
for _ in range(300):   # crude random search over masses, sum x^2 <= R
    x = [random.random() for _ in range(R_)]
    n2 = sum(t * t for t in x) ** 0.5
    x = [t / n2 * (R_ ** 0.5) for t in x]
    s = depth_sum(A, x) / ((cap_ ** 0.5) * (R_ ** 0.5) * sum(t * t for t in x))
    best_ratio = max(best_ratio, s)
print(f"    best mass-optimized ratio over 300 random masses: {best_ratio:.3f} "
      f"(flat = {Sflat/bound:.3f}) -> flat/indicator masses are extremal-genre")

print()
print("=" * 100)
print("PART C: Hadamard vs coherent -- who is the VALUE adversary for the quadratic form?")
print("=" * 100)
def sylvester(k):
    H = [[1]]
    for _ in range(k):
        H = [row + row for row in H] + [row + [-t for t in row] for row in H]
    return H
for k in [5, 6, 7]:
    R_ = 1 << k
    H = sylvester(k)
    # max over unimodular z of |z* H z| <= ||H||_op * R = R^{3/2}; try eigvector-sign + random
    best = 0.0
    for _ in range(200):
        z = [random.choice((1, -1)) for _ in range(R_)]
        val = abs(sum(H[i][j] * z[i] * z[j] for i in range(R_) for j in range(R_)))
        best = max(best, val)
    coher = R_ * R_   # all-ones J with z = 1
    print(f"  R={R_}: max|z*Hz| found = {best:.0f} <= R^(3/2) = {R_**1.5:.0f}; "
          f" J-config z*Jz = {coher} = R^2   (ratio H/J = {best/coher:.3f})")
print("  => Hadamard phases keep the QUADRATIC FORM at the R^{3/2} target level;")
print("     the value adversary is the COHERENT (rank-one/D11) configuration. Hadamard's role")
print("     is route-killing (F-cert): it defeats factorization-certificates, not the bound.")

print()
print("=" * 100)
print("PART D: the single-relaxation consumption  (6.6)_eta -> gamma = eta/2 at crossover")
print("=" * 100)
eta = F(1, 10)
d = scope_data(F(7, 10), F(1))
Re = m
# hypothesis: sum_{i != j} |G_ij|^2 <= X^eps M^{1-eta} Q_I R  (a power saving over Lemma O)
G = (m * (1 - eta) + d['QI'] + Re) / 2 + Re   # Cauchy: R * (rowsum)^{1/2}... exponent algebra:
G = Re + (m * (1 - eta) + d['QI'] + Re) / 2
gamma = 2 - (G - d['QI'] / 2) / Re
print(f"  eta = {eta} at (corner, R = M): G_off <= X^{G}; gamma = {gamma} = eta/2? {gamma == eta/2}")
print("  one slack-free Cauchy, no riders -- the unique rider-free dent axis is the pair-ell^2")
print("  (Lemma O / W6 / column-energy) constraint; every other banked constraint is exact/")
print("  sharp (F(iii) Gauss magnitudes, CAP, Parseval, entry cap) or slack (W4, cusp, zeros).")

print("\nALL PARTS COMPLETE.")
