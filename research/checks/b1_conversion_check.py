# b1_conversion_check.py — AUDIT A6: exact-fraction verification of the
# conversion-table candidate b(gamma) = 30/(8+18*gamma) on (5/18, 7/18)
# vs Theorem DC b(gamma) = max(2, 1/gamma), and the eta-axis (DD) analogue.
#
# Model (sigma = 7/10 throughout, X-exponent bookkeeping, nu = log_X N of the
# ORIGINAL class-I detector length, all counts as X-exponents):
#   Classical k-power hybrid-MVT estimate (unconditional, family mod 2^j):
#     C_k(nu)      = max( 3k*nu/5 , 1 - 2k*nu/5 )
#   Gamma-premise consumed on the k-th power system (G_off << Q_I^{1/2} R^{2-g}):
#     G_k(nu,g)    = max( 3k*nu/5 , (1/2 - 2k*nu/5)/g )        [defined when dec>=0 else only inc? no: if (1/2-2k nu/5)<0 branch is vacuous -> estimate = 3k nu/5]
#   (6.6)_eta premise consumed on the k-th power system (DD-branches, mu_eff = k*nu):
#     H_k(nu,eta)  = max( 3k*nu/5 , 1 + k*nu*(1/5 - eta) )
#   Class-II (lengths >= Y = X^y): fourth moment  e_II = 1 - 4y/5.
#   Class-I total: e_I = sup_{0 < nu <= y} min_k [available estimates](nu).
#   Record exponent e = max(e_I, e_II); b = e/(1-sigma) = 10*e/3.
from fractions import Fraction as F

S = F(7,10); ONE = F(1); HALF = F(1,2)
FAIL = []
def chk(name, cond):
    print(("PASS " if cond else "FAIL ") + name)
    if not cond: FAIL.append(name)

def lines_for(k, mode, par):
    """Return list of (a,b) meaning a*nu + b for the two branches; estimate = max of branches."""
    inc = (F(3*k,5), F(0))
    if mode == 'C':   dec = (F(-2*k,5), ONE)
    elif mode == 'G': dec = (F(-2*k,5)/par, HALF/par)      # (1/2 - 2k nu/5)/g
    elif mode == 'H': dec = (F(k,1)*(F(1,5)-par), ONE)     # 1 + k nu (1/5 - eta)
    return [inc, dec]

def est(nu, branches):
    return max(a*nu + b for (a,b) in branches)

# Class-I lengths are N >= X^{delta0} with powering order k = O(1/delta0)
# (the standing chain's own banked condition, MATH_NOTES section 79:
# "k=O(1) needs class-I N >= X^{delta0}"). We take delta0 = 1/10, K = 30
# (peaks 5/(5k+3) < 1/10 need k > 9; estimates at nu >= 1/10 need k <= 13).
NU_MIN = F(1,10)

def class_I_sup(y, toolsets, Ks):
    """sup over nu in [NU_MIN, y] of min over available estimates (exact:
    piecewise-linear, breakpoints = pairwise line intersections + endpoints)."""
    all_ests = []
    for (mode, par, Kset) in toolsets:
        for k in Kset:
            all_ests.append(lines_for(k, mode, par))
    L = [ln for e in all_ests for ln in e]
    cands = set([NU_MIN, y])
    for i in range(len(L)):
        for j in range(i+1, len(L)):
            a1,b1 = L[i]; a2,b2 = L[j]
            if a1 != a2:
                x = (b2-b1)/(a1-a2)
                if NU_MIN < x <= y: cands.add(x)
    def T(nu): return min(est(nu, e) for e in all_ests)
    return max(T(nu) for nu in cands)

KFULL = list(range(1, 31))

# ---------- (1) endpoint / identity arithmetic ----------
def bA6(g): return F(30,1)/(8+18*g)
chk("gamma=5/18 -> 30/13 (tie with standing record)", bA6(F(5,18)) == F(30,13))
chk("gamma=7/18 -> 2 (full target)",                  bA6(F(7,18)) == 2)
gs = [F(5,18)+F(i,1000) for i in range(0, 101, 20)]
chk("30/(8+18g) strictly decreasing", all(bA6(gs[i])>bA6(gs[i+1]) for i in range(len(gs)-1)))
def nuL(g): return F(5,1)/(8+18*g)
def yA6(g): return F(5,4)*(1 - F(9,1)/(8+18*g))
for g in [F(2,7), F(1,3), F(7,20), F(7,18)]:
    # meet of 9nu/5 with (1/2-4nu/5)/g
    lhs = F(9,5)*nuL(g); rhs = (HALF - F(4,5)*nuL(g))/g
    chk(f"nu_L meet identity at g={g}", lhs == rhs == F(9,1)/(8+18*g))
    chk(f"class-II balance 1-4y/5 = 9/(8+18g) at g={g}", 1 - F(4,5)*yA6(g) == F(9,1)/(8+18*g))
chk("y-range: y(5/18)=5/13, y(7/18)=1/2, monotone",
    yA6(F(5,18))==F(5,13) and yA6(F(7,18))==HALF and yA6(F(1,3))>F(5,13) and yA6(F(1,3))<HALF)
chk("g2 cuts the 9/13 peak iff gamma > 5/18: (5/26)/g < 9/13 <=> g > 5/18",
    (F(5,26)/F(5,18) == F(9,13)))   # equality exactly at threshold
chk("9/(8+18g) = 2/3 at g = 11/36 (k=3-peak breakpoint)", F(9,1)/(8+18*F(11,36)) == F(2,3))

# ---------- (2) standing record reproduced (gamma = 0: classical only) ----------
y0 = F(5,13)
e0 = class_I_sup(y0, [('C', None, KFULL)], KFULL)
chk("classical class-I sup at y=5/13 is 9/13", e0 == F(9,13))
chk("classical class-II at y=5/13 is 9/13", 1 - F(4,5)*y0 == F(9,13))
chk("b0 = 30/13", F(10,3)*F(9,13) == F(30,13))
# classical peak table: peaks 3(k+1)/(5k+3) at nu = 5/(5k+3)
for k in [2,3,4,5]:
    nu = F(5,5*k+3)
    chk(f"classical peak k={k}: value 3(k+1)/(5k+3)",
        min(est(nu, lines_for(kk,'C',None)) for kk in KFULL) == F(3*(k+1), 5*k+3))

# ---------- (3) the A6 chain, k=2-only conditional (as digested) ----------
for g, ok in [(F(2,7), True), (F(3,10), True), (F(11,36), True), (F(1,3), False), (F(7,20), False), (F(7,18), False)]:
    y = yA6(g)
    eI = class_I_sup(y, [('C',None,KFULL), ('G',g,[2])], KFULL)
    tot = max(eI, 1 - F(4,5)*y)
    claim = F(9,1)/(8+18*g)
    if ok:
        chk(f"k=2-only chain DELIVERS 9/(8+18g) at g={g} (<=11/36)", tot == claim)
    else:
        chk(f"k=2-only chain FAILS at g={g}: sup = {tot} > {claim} (k=3 peak 2/3 uncut)",
            tot > claim and eI >= F(2,3))
# exact failing configuration: nu = 5/18
g = F(1,3)
v_cl = min(est(F(5,18), lines_for(k,'C',None)) for k in KFULL)
v_g2 = est(F(5,18), lines_for(2,'G',g))
chk("failing config at g=1/3: classical(5/18)=2/3, g2(5/18)=5/6 (no cut)",
    v_cl == F(2,3) and v_g2 == F(5,6))

# ---------- (4) the REPAIRED chain (premise on all powers k<=12) ----------
for g in [F(2,7), F(3,10), F(11,36), F(1,3), F(7,20), F(13,36), F(7,18)]:
    y = yA6(g)
    eI = class_I_sup(y, [('C',None,KFULL), ('G',g,KFULL)], KFULL)
    tot = max(eI, 1 - F(4,5)*y)
    chk(f"REPAIRED chain: e(g)=9/(8+18g) at g={g}", tot == F(9,1)/(8+18*g))
    chk(f"  b(g)=30/(8+18g) at g={g}", F(10,3)*tot == bA6(g))
# cut-peak formula 3(k+1)/(6(k+1)g+4k), max at k=2
g = F(1,3)
vals = [F(3*(k+1),1)/(6*(k+1)*g+4*k) for k in range(2,10)]
chk("cut-peak max at k=2 = 9/(8+18g)", max(vals)==vals[0]==F(9,1)/(8+18*g))
# spot values
chk("spot: b(1/3) = 15/7",  bA6(F(1,3)) == F(15,7))
chk("spot: b(7/20) = 100/43 wrong? compute", bA6(F(7,20)) == F(30,1)/(8+F(63,10)))  # 30/(143/10)=300/143
chk("spot: b(7/20) = 300/143", bA6(F(7,20)) == F(300,143))

# ---------- (5) DC reconciliation: strict improvement, no contradiction ----------
for g in [F(2,7), F(1,3), F(7,20), F(7,18), F(2,5), F(9,20), F(49,100)]:
    dc = min(F(30,13), 1/g)
    new = bA6(g) if g < F(7,18) else F(2)
    chk(f"new < DC record-min at g={g}: {new} < {dc}", new < dc)
chk("30/(8+18g) < 1/g iff g < 2/3 (whole range)", all(bA6(g) < 1/g for g in [F(5,18)+F(1,100), F(1,3), F(7,18)]))

# ---------- (6) eta-axis (DD) analogue ----------
def bDD(eta): return F(30,1)/(10*eta+7)
def yDD(eta): return F(5,2)*(5*eta-1)/(10*eta+7)
chk("eta=3/5 -> 30/13 (tie)", bDD(F(3,5)) == F(30,13))
chk("eta=4/5 -> 2",           bDD(F(4,5)) == 2)
chk("yDD(3/5)=5/13, yDD(4/5)=1/2", yDD(F(3,5))==F(5,13) and yDD(F(4,5))==HALF)
chk("uniform-k cut criterion: H_k dec cuts classical peak k iff eta > 3/5",
    all((1 - F(k,1)*F(5,5*k+3)*(F(3,5)-F(1,5)) == F(3*(k+1),5*k+3)) for k in [2,3,4,5]))
for eta in [F(5,8), F(2,3), F(7,10), F(3,4), F(31,40)]:
    y = yDD(eta)
    eI = class_I_sup(y, [('C',None,KFULL), ('H',eta,KFULL)], KFULL)
    tot = max(eI, 1 - F(4,5)*y)
    chk(f"DD-powered: e(eta)=9/(10eta+7) at eta={eta}", tot == F(9,1)/(10*eta+7))
    chk(f"  class-II balance at eta={eta}", 1-F(4,5)*y == F(9,1)/(10*eta+7))
for eta in [F(4,5), F(13,15), F(1,1)]:
    y = HALF
    eI = class_I_sup(y, [('C',None,KFULL), ('H',eta,KFULL)], KFULL)
    tot = max(eI, 1 - F(4,5)*y)
    chk(f"DD-powered floor: e=3/5 (b=2) at eta={eta}", tot == F(3,5))
# DD cut-peak values 3(k+1)/(k(5eta+2)+3): max at k=2 -> 9/(10eta+7)
eta = F(7,10)
vals = [F(3*(k+1),1)/(k*(5*eta+2)+3) for k in range(2,10)]
chk("DD cut-peak max at k=2 = 9/(10eta+7)", max(vals)==vals[0]==F(9,1)/(10*eta+7))
chk("threshold drop: 3/5 = 39/65 < 53/65 (DD), gap 14/65", F(53,65)-F(3,5) == F(14,65))
chk("milestone reprice: eta=13/15 (> 4/5) now b=2 at sigma=7/10", F(13,15) > F(4,5))
# k=1 DD peak sits outside class-I (nu-hat = 1/(1+eta) > 1/2)
chk("k=1 DD peak outside class-I for eta<1", all(F(1,1)/(1+e) > HALF for e in [F(3,5),F(7,10),F(4,5)]))

# ---------- (7) c* lists ----------
chk("c*(gamma) = (7-18g)/15 on middle range; ties 2/15 at 5/18, 0 at 7/18",
    (1 - 2/bA6(F(5,18)) == F(2,15)) and (1-2/bA6(F(1,3)) == (7-18*F(1,3))/15) and (1-2/bA6(F(7,18)) == 0))
chk("c*(eta) = (8-10eta)/15; ties 2/15 at 3/5, 0 at 4/5",
    (1-2/bDD(F(3,5)) == F(2,15)) and (1-2/bDD(F(7,10)) == (8-10*F(7,10))/15) and (1-2/bDD(F(4,5)) == 0))

# ---------- (8) squared-system normalization identities ----------
# V_sq = V^2 = N^{7/5} = (N^2)^{7/10}: same sigma; mission floor 1/2+delta0 kept for delta0<=1/5
chk("sigma preserved under powering", F(7,5)/2 == F(7,10))
# class-II fourth moment: R * Y^{14/5} << (X + Y^2) Y^2  ->  R << X Y^{-4/5} for Y<=X^{1/2}
chk("fourth-moment exponent identity: 1 + 2y - 14y/5 = 1 - 4y/5", 2 - F(14,5) == -F(4,5))
# branch-2 of squared consumption: (N^2 * Q_I^{1/2} / N^{14/5})^{1/g} = (Q_I^{1/2} N^{-4/5})^{1/g}
chk("squared branch-2 exponent: 2 - 14/5 = -4/5", F(2)-F(14,5) == -F(4,5))

print()
print("ALL PASS" if not FAIL else f"{len(FAIL)} FAILURES: {FAIL}")
