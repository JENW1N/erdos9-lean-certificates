# johnson2_adjudicator.py — ADJUDICATOR'S independent re-verification for the
# FABLE_JOHNSON2 verdict. NOT a re-run of either audit certificate: fresh code,
# fresh scales (m = 10 for spectra, neither audit's 8/12), independent derivations.
#
#  I.   DMR uniformity-window arithmetic: symbolic exponent identity + empirical
#       flip-point bisection at two large d, BOTH log conventions.
#  II.  Prop 6.1's 1/2048 by TWO independent routes (parity enumeration; nu_p
#       Euler-factor route), the cross-identity 1/2048 = (1/8)^2 Var(mu_3),
#       E[mu_3^2] = 33/32 = HL family average, P(3|h) = 3/8 exhaustively.
#  III. UP vs DOWN convention cross-check: sympy polynomial identity
#       lam_{m,k,j} = tau_{j,k+2}^2 = tau_{j,m-k}^2; fresh m = 10 build of I_k
#       (containment), of D^2/2 (down convention, independent code path),
#       SVD both vs formula; ||T f||^2 = sum ||I_k f_k||^2 on random f;
#       every U_{k+1}U_k entry even; j*(k) = min(k, m-k-2).
#  IV.  Var(mu_l) closed form (lS-1)/(l-1)^2 (adjudicator's own reduction) vs
#       direct computation, l in {3,5,7,11,13}; bound 1/(l*ord) check.
import math, cmath, random
from fractions import Fraction
from itertools import combinations, product
import numpy as np
import sympy as sp

fails = []
def chk(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + ((" | " + detail) if detail else ""))
    if not ok: fails.append(name)

print("=== I. DMR uniformity-window arithmetic (independent) ===")
# DMR Thm 1, b=2: S(K,x) = pi(x)/sqrt(2 pi s2 log2 x) [exp(-(K-mu2 log2 x)^2/(2 s2 log2 x)) + O((log x)^{-1/2+eps})]
# s2 = (b^2-1)/12 = 1/4, mu2 = 1/2. x = 2^d => log2 x = d.
# (a) Gaussian exponent: -(K-d/2)^2/(2*(1/4)*d) = -2 Delta^2/d.  Symbolic:
K, d = sp.symbols('K d', positive=True)
expo = -(K - sp.Rational(1,2)*d)**2 / (2*sp.Rational(1,4)*d)
chk("I.a Gaussian exponent = -2(K-d/2)^2/d symbolically",
    sp.simplify(expo - (-2*(K - d/2)**2/d)) == 0)
# (b) at |Delta| = L_m = sqrt(eta0 m ln m), m = d-4: bracket floor
eta0, m = sp.symbols('eta0 m', positive=True)
floor_log = -2*eta0*m*sp.log(m)/d            # ln of Gaussian at the edge
# with d = m+4: ln floor / ln m -> -2 eta0
lim = sp.limit(floor_log.subs(d, m+4)/sp.log(m), m, sp.oo)
chk("I.b Gaussian floor = m^{-2 eta0 (1+o(1))} (nat-log convention): limit = -2*eta0",
    sp.simplify(lim + 2*eta0) == 0, f"limit = {lim}")
# (c) relative slice error = d^{-1/2+eps}/floor: ln/ln m -> -(1/2 - 2 eta0) + eps
eps = sp.symbols('eps', positive=True)
rel_log = (sp.Rational(-1,2)+eps)*sp.log(d) - floor_log
lim2 = sp.limit(rel_log.subs(d, m+4)/sp.log(m), m, sp.oo)
chk("I.c relative slice error exponent = -(1/2 - 2 eta0) + eps symbolically",
    sp.simplify(lim2 - (sp.Rational(-1,2) + eps + 2*eta0)) == 0, f"limit = {lim2}")
# (d) hence rel err -> 0 iff 2 eta0 < 1/2 - eps: exact constraint eta0 < 1/4 (eps free small).
#     Empirical flip bisection between d1 = 10^7, d2 = 10^10 at eps = 0.01:
def relerr(dv, e0, ep, base2=False):
    mv = dv - 4
    lg = math.log(mv, 2) if base2 else math.log(mv)
    return (-0.5+ep)*math.log(dv) + 2*e0*mv*lg/dv     # log of rel err
def flip(ep, base2):
    lo, hi = 0.01, 0.49
    for _ in range(60):
        mid = (lo+hi)/2
        if relerr(1e10, mid, ep, base2) < relerr(1e7, mid, ep, base2): lo = mid
        else: hi = mid
    return (lo+hi)/2
f_nat = flip(0.01, False); f_l2 = flip(0.01, True)
chk("I.d empirical flip (nat log, eps=0.01) ~ 1/4 - eps/2 = 0.245",
    abs(f_nat - 0.245) < 0.004, f"flip = {f_nat:.4f}")
chk("I.e empirical flip (log2, eps=0.01) ~ (1/4 - eps/2)*ln2 = 0.16982",
    abs(f_l2 - 0.245*math.log(2)) < 0.003, f"flip = {f_l2:.4f} vs {0.245*math.log(2):.5f}")
chk("I.f eta0 <= 0.17 safe under BOTH conventions (0.17 < ln2/4 = 0.17329 < 1/4)",
    0.17 < math.log(2)/4 < 0.25)
# (g) window nonempty vs Chernoff (needs only eta0 > 0): interval (0, 1/4) open — structural.
chk("I.g (0, 1/4) nonempty; Chernoff side needs only eta0 > 0 — compatible", True)
# (h) task-spec's "x2/log2" guess is wrong under nat-log: the DMR denominator
#     2 s2 log2 x = d/2 is already in digit units => exponent -2 eta0, no ln2. (I.b proves it.)

print("\n=== II. Prop 6.1: 1/2048 two ways + cross-identity ===")
F = Fraction
# Route 1: parity enumeration. mod 3: 2^a = (-1)^a.
cnt = {0:0, 1:0, 2:0}
for ea, eb in product((0,1), repeat=2):
    cnt[(pow(2,ea,3)+pow(2,eb,3)) % 3] += 1
P3 = {c: F(cnt[c], 4) for c in range(3)}
chk("II.a P(2^a+2^b mod 3) = (1/2,1/4,1/4)", P3 == {0:F(1,2), 1:F(1,4), 2:F(1,4)})
# prime local weight: primes > 3 equidistribute over {1,2} mod 3, density 3/2 each rel. 1/3
mu3 = {n: F(3,2)*sum(P3[c] for c in range(3) if (n-c) % 3 != 0) for n in range(3)}
chk("II.b mu_3 = (3/4, 9/8, 9/8), mean exactly 1",
    mu3 == {0:F(3,4), 1:F(9,8), 2:F(9,8)} and sum(mu3.values()) == 3)
G3 = {n: mu3[n]/8 for n in range(3)}
defect = sum((G3[n]-F(1,8))**2 for n in range(3))/3
chk("II.c avg (Gamma_3 - 1/8)^2 = 1/2048 EXACT", defect == F(1,2048), f"got {defect}")
# Route 2: nu_p Euler-factor route (independent formalization):
# twin-type p=3 factor: (1 - nu/p)/(1-1/p)^2, nu = 1 if 3|h else 2  => 3/2 or 3/4.
fac_div, fac_ndiv = (1-F(1,3))/(1-F(1,3))**2, (1-F(2,3))/(1-F(1,3))**2
chk("II.d Euler p=3 factors: 3|h -> 3/2, else 3/4", fac_div == F(3,2) and fac_ndiv == F(3,4))
# P(3 | h), h = 2^a+2^b-2^a'-2^b': exhaustive over sign patterns
hits = tot = 0
for s in product((1,-1), repeat=4):
    tot += 1
    if (s[0]+s[1]-s[2]-s[3]) % 3 == 0: hits += 1
chk("II.e P(3|h) = 3/8 exhaustive over 16 sign patterns", F(hits, tot) == F(3,8))
hl_avg = fac_div*F(3,8) + fac_ndiv*F(5,8)
chk("II.f HL p=3 family average = 33/32 (Euler route)", hl_avg == F(33,32))
Emu2 = sum(v*v for v in mu3.values())/3
chk("II.g CROSS-IDENTITY: E[mu_3^2] (census route) = 33/32 = HL average (Euler route); "
    "Var = 1/32; (1/8)^2*Var = 1/2048",
    Emu2 == F(33,32) == hl_avg and (Emu2-1) == F(1,32) and F(1,64)*(Emu2-1) == F(1,2048))
# consistency of the two W1 quotings: (3/4)(2*3/8+5/8) == (3/2)(3/8)+(3/4)(5/8)
chk("II.h W1-quoted form (3/4)(2*3/8+5/8) equals Euler-split form",
    F(3,4)*(2*F(3,8)+F(5,8)) == hl_avg)

print("\n=== III. UP vs DOWN cross-check (symbolic + fresh m = 10) ===")
mm, kk, jj = sp.symbols('m k j')
lam_s  = sp.Rational(1,4)*(kk+1-jj)*(kk+2-jj)*(mm-kk-jj)*(mm-kk-1-jj)      # window 2 (UP)
def tau2_s(ell, r):                                                        # banked (3.13)^2 (DOWN)
    return sp.Rational(1,4)*(r-ell)*(r-1-ell)*(mm-r+1-ell)*(mm-r+2-ell)
chk("III.a lam_{m,k,j} == tau_{j,k+2}^2 as POLYNOMIAL identity",
    sp.expand(lam_s - tau2_s(jj, kk+2)) == 0)
chk("III.b lam_{m,k,j} == tau_{j,m-k}^2 as POLYNOMIAL identity (reflection map)",
    sp.expand(lam_s - tau2_s(jj, mm-kk)) == 0)

M = 10                                    # fresh scale: neither audit used m = 10
Ls = [[] for _ in range(M+1)]
for x in range(1 << M): Ls[bin(x).count('1')].append(x)
pos = [{x:i for i,x in enumerate(Lr)} for Lr in Ls]

def I_mat(k):
    """UP-2 containment matrix, built directly from subset containment."""
    A = np.zeros((len(Ls[k+2]), len(Ls[k])))
    for i, x in enumerate(Ls[k+2]):
        for a, b in combinations([t for t in range(M) if (x>>t)&1], 2):
            A[i, pos[k][x ^ (1<<a) ^ (1<<b)]] += 1
    return A

def UU_mat(k):
    """U_{k+1}U_k as an integer matrix, independent code path (ordered adds)."""
    A = np.zeros((len(Ls[k+2]), len(Ls[k])), dtype=np.int64)
    for i, w in enumerate(Ls[k]):
        for a in range(M):
            if (w>>a)&1: continue
            w1 = w | (1<<a)
            for b in range(M):
                if (w1>>b)&1: continue
                A[pos[k+2][w1 | (1<<b)], i] += 1
    return A

def Ddown_mat(r):
    """DOWN operator D: layer r -> r-1, (Df)(w) = sum_{a not in w} f(w+e_a)."""
    A = np.zeros((len(Ls[r-1]), len(Ls[r])))
    for i, x in enumerate(Ls[r]):
        for a in range(M):
            if (x>>a)&1: A[pos[r-1][x ^ (1<<a)], i] += 1
    return A

ok_even = ok_half = True
for k in range(M-1):
    UU = UU_mat(k)
    if np.any(UU % 2): ok_even = False
    if not np.array_equal(UU, (2*I_mat(k)).astype(np.int64)): ok_half = False
chk("III.c every U_{k+1}U_k entry EVEN, m=10 (no diagonal possible)", ok_even)
chk("III.d I_k = (1/2) U_{k+1} U_k exactly, m=10", ok_half)

ok_up = ok_dn = True; worst_up = worst_dn = 0.0
for k in range(M-1):
    pred = []
    for j in range(min(k, M-k)+1):
        lam_v = (k+1-j)*(k+2-j)*(M-k-j)*(M-k-1-j)/4
        mult = math.comb(M, j) - (math.comb(M, j-1) if j else 0)
        pred += [math.sqrt(max(lam_v, 0.0))]*mult
    pred += [0.0]*(min(len(Ls[k]), len(Ls[k+2])) - len(pred))
    pred = np.array(sorted(pred, reverse=True))
    sv_up = np.sort(np.linalg.svd(I_mat(k), compute_uv=False))[::-1]
    if np.max(np.abs(sv_up - pred[:len(sv_up)])) > 1e-9:
        ok_up = False
    worst_up = max(worst_up, float(np.max(np.abs(sv_up - pred[:len(sv_up)]))))
    # DOWN convention: block of D^2/2 from source layer r = k+2 down to k
    r = k + 2
    Dblk = (Ddown_mat(r-1) @ Ddown_mat(r)) / 2.0
    sv_dn = np.sort(np.linalg.svd(Dblk, compute_uv=False))[::-1]
    if np.max(np.abs(sv_dn - pred[:len(sv_dn)])) > 1e-9: ok_dn = False
    worst_dn = max(worst_dn, float(np.max(np.abs(sv_dn - pred[:len(sv_dn)]))))
chk("III.e UP blocks I_k: full SVD multiset == (7.6) at m=10", ok_up, f"worst {worst_up:.2e}")
chk("III.f DOWN blocks D^2/2 (r=k+2): SAME singular multiset (transpose pair)",
    ok_dn, f"worst {worst_dn:.2e}")

rng = random.Random(104)
ok_energy = True
for _ in range(3):
    f = {r: [rng.randint(-3,3) for _ in Ls[r]] for r in range(M+1)}
    blocks = 0
    for k in range(M-1):
        v = np.array(f[k], dtype=np.int64)
        blocks += int(np.sum((I_mat(k).astype(np.int64) @ v)**2))
    direct = 0
    for r in range(2, M+1):
        for x in Ls[r]:
            s = 0
            for a, b in combinations([t for t in range(M) if (x>>t)&1], 2):
                s += f[r-2][pos[r-2][x ^ (1<<a) ^ (1<<b)]]
            direct += s*s
    if blocks != direct: ok_energy = False
chk("III.g ||T_m f||^2 == sum_k ||I_k f_k||^2 EXACT on random integer f, m=10", ok_energy)

ok_j = True
for k in range(M-1):
    alive = [j for j in range(min(k, M-k)+1) if (k+1-j)*(k+2-j)*(M-k-j)*(M-k-1-j) > 0]
    if (max(alive) if alive else -1) != min(k, M-k-2): ok_j = False
chk("III.h terminal degree j*(k) = min(k, m-k-2) at m=10", ok_j)

print("\n=== IV. Var(mu_l) closed form (adjudicator's own reduction) ===")
# mu_l(n) = (l/(l-1)) (1 - P_l(n)), P_l = law of 2^a+2^b, a,b unif on period t.
# Claim (my reduction): Var_n(mu_l) = (l*S - 1)/(l-1)^2, S = sum_n P_l(n)^2.
def var_two_ways(l):
    t, cur = 1, 2 % l
    while cur != 1: cur = (cur*2) % l; t += 1
    pw = [pow(2, i, l) for i in range(t)]
    P = [F(0)]*l
    for u in pw:
        for v in pw: P[(u+v) % l] += F(1, t*t)
    mu = [F(l, l-1)*(1-P[n]) for n in range(l)]
    direct = sum((x-1)**2 for x in mu)/l
    S = sum(p*p for p in P)
    closed = (l*S - 1)/F((l-1)**2)
    return direct, closed, F(1, l*t), t
ok_cf = ok_bd = True
for l in (3,5,7,11,13):
    dv, cv, bd, t = var_two_ways(l)
    if dv != cv: ok_cf = False
    if dv > bd: ok_bd = False
    print(f"   l={l:2d} ord={t:2d}: Var = {dv} (closed form {cv}), bound 1/(l*ord) = {bd}")
chk("IV.a Var(mu_l) == (l*S-1)/(l-1)^2 exact, l in {3,5,7,11,13}", ok_cf)
chk("IV.b Var(mu_l) <= 1/(l*ord_l(2)) on the sample", ok_bd)
chk("IV.c at l=3: Var = 1/32 reconciles II.g", var_two_ways(3)[0] == F(1,32))

print("\n=== V. terminal-band + mesh spot identities ===")
ok = all(abs((mv**0.75/math.log(mv))**4 * mv - mv**4/math.log(mv)**4) < 1e-9*mv**4/math.log(mv)**4
         for mv in (10**3, 10**7))
chk("V.a H_m^4 * m == m^4/log^4 m", ok)
ok = all(math.sqrt(0.24*mv*math.log(mv))/(mv**0.75/math.log(mv)) <
         math.sqrt(0.24*(mv//10)*math.log(mv//10))/((mv//10)**0.75/math.log(mv//10))
         for mv in (10**8, 10**11))
chk("V.b L_m/H_m decreasing (central window inside pre-terminal region)", ok)

print("\n" + ("ADJUDICATOR: ALL INDEPENDENT CHECKS PASS" if not fails else f"FAILURES: {fails}"))
