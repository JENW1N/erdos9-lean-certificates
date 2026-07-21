#!/usr/bin/env python3
# audit_r3eps_refuter.py -- ADVERSARIAL REFUTER audit of FABLE_R3EPS_D2.md.
# Independent implementation (integer arithmetic where possible; no code shared with
# r3eps_d2_check.py). Targets:
#   (1) Display (H): flat law v2(psi_log slot_j) = 2rho+1 -- recomputed via pure-integer
#       numerator/denominator valuations, on the original germs PLUS adversarial germs
#       (v2(A+A') >= 4, delta != 1, eta != 1, rho = 4, s = 24 (non-2-power), s = 64).
#   (2) Display (I): recentered-chart sum rows -- recomputed independently; TEST of the
#       deliverable's law  min(2rho+1+v2(A+A'), 2rho+4+v2(j+1))  on germs with
#       v2(A+A') >= 4 where the j-arm would bind, vs the refuter's hand-derived law
#       row_j = 2rho+1+v2(A+A') flat (corrections at 2rho+3+v2(A+A')+v2(j+1)).
#   (3) Display (K): branch sigma-row 2rho+s2(k)-2k INCLUDING the constant 2rho
#       (the deliverable's script only fits the constant; here it is asserted).
#   (4) Parity-split identities re-verified with an independent random sweep.
#   (5) Stationary quadratic/Delta certification re-derived symbolically via sympy-free
#       integer expansion at random points.
from fractions import Fraction as Fr
import random
random.seed(987654321)

def v2i(n):
    n = abs(n)
    if n == 0: return None
    k = 0
    while n % 2 == 0: n //= 2; k += 1
    return k

def v2f(x):
    if x == 0: return None
    return v2i(x.numerator) - v2i(x.denominator)

def s2(k): return bin(k).count("1")

# germ tuples (A, Ap, v, s, tag)
ORIG = [(243,245,4,8,"orig"), (243,245,4,16,"orig"), (241,245,8,8,"orig"),
        (237,245,16,8,"orig"), (1017,1023,20,8,"orig"), (101,113,24,16,"orig")]
ADV  = [(239,241,4,8,   "w2=5 rho=1"),      # A+A'=480=2^5*15 -- I-law j-arm would bind
        (207,209,4,8,   "w2=5 rho=1"),      # A+A'=416=2^5*13
        (231,249,4,8,   "w2=5 rho=1 d=18"), # d=18=2*9 delta=9, A+A'=480
        (255,257,4,8,   "w2=9 rho=1"),      # A+A'=512=2^9 -- extreme
        (509,515,12,8,  "w2=10 rho=1 d=6"), # A+A'=1024, delta=3, eta=3
        (225,241,32,8,  "rho=4"),           # d=16, v=32
        (243,245,4,24,  "s=24 non-2-power"),
        (243,245,4,64,  "s=64"),
        (355,357,20,8,  "eta=5 rho=1"),     # d=2, v=20=4*5
        ]

def germdata(A, Ap, v, s):
    d = Ap - A
    rho = v2i(d)
    assert v2i(v) == rho + 1 and s % 8 == 0
    return d, rho

def psi_log_slot_v2(A, Ap, v, s, y0, j):
    """v2 of slot_j of psi_log = -(A'/2s)[L(y-p+)-L(y-p-)] at y0, pure integers.
       slot_j = -(A'/2s)(-1)^{j+1}(1/j)[(y0-p+)^{-j} - (y0-p-)^{-j}]."""
    d, rho = germdata(A, Ap, v, s)
    assert (s*d) % 2 == 0
    h2 = s*d//2
    pp = (v + h2)**2; pm = (v - h2)**2
    ap = y0 - pp; am = y0 - pm            # odd integers
    num = Ap * (am**j - ap**j)            # integer
    if num == 0: return None
    # denominator: 2s * j * ap^j * am^j ; ap, am odd
    return v2i(num) - (1 + v2i(s) + v2i(j))

def sec1_H():
    print("== REFUTER (1): psi_log flat law, independent integer recomputation ==")
    allok = True
    centers = [1+8*t for t in
               (1,3,-3,5,7,-5,2,6,-6,10,4,12,-12,8,24,16,48,32,96,-96,128,384,
                1024,3072,4096,12288,2**16,3*2**16,-2**20)]
    for (A,Ap,v,s,tag) in ORIG + ADV:
        d, rho = germdata(A,Ap,v,s)
        law = 2*rho + 1
        bad = []
        for y0 in centers:
            for j in range(1,7):
                got = psi_log_slot_v2(A,Ap,v,s,y0,j)
                if got != law: bad.append((y0,j,got))
        stat = "PASS flat 2rho+1=%d" % law if not bad else "FAIL %s" % bad[:4]
        print("   germ (%d,%d,%d)@s=%d [%s]: %s  (%d centers x 6 slots)"
              % (A,Ap,v,s,tag,stat,len(centers)))
        allok = allok and not bad
    return allok

def recentered_slots(A, Ap, v, s, y0):
    """Independent recomputation of section I: slots j=1..6 of
       psi'(y') = (1/2) sum_i M_i L(y'-q_i^2), q=(g0+h,g0-h,g0+v+h,g0+v-h),
       M=(A/s,-A/s,-A'/s,A'/s), g0 = Av/d. Returns (Apair, Bpair, total) Fractions."""
    d, rho = germdata(A,Ap,v,s)
    h = Fr(s*d,2); g0 = Fr(A*v,d)
    q = [g0+h, g0-h, g0+v+h, g0+v-h]
    M = [Fr(A,s), Fr(-A,s), Fr(-Ap,s), Fr(Ap,s)]
    out = []
    for j in range(1,7):
        terms = [Fr(1,2)*M[i]*Fr((-1)**(j+1),1)/(j*(y0-q[i]**2)**j) for i in range(4)]
        out.append((terms[0]+terms[1], terms[2]+terms[3],
                    terms[0]+terms[1]+terms[2]+terms[3]))
    return out, rho

def sec2_I():
    print("== REFUTER (2): recentered-chart rows; deliverable law vs refuter law ==")
    print("   deliverable: row_j = min(2rho+1+w2, 2rho+4+v2(j+1)), w2 := v2(A+A')")
    print("   refuter    : row_j = 2rho+1+w2 flat (corr at 2rho+3+w2+v2(j+1))")
    verdicts = []
    for (A,Ap,v,s,tag) in ORIG + ADV:
        d, rho = germdata(A,Ap,v,s)
        w2 = v2i(A+Ap)
        rows = set(); pairok = True
        for t in (1,3,-3,2,6,4,8,16,48,1024,4096):
            y0 = Fr(1+8*t)
            sl, _ = recentered_slots(A,Ap,v,s,y0)
            rA = [v2f(a) for a,b,tt in sl]; rB = [v2f(b) for a,b,tt in sl]
            rT = tuple(v2f(tt) for a,b,tt in sl)
            rows.add(rT)
            if any(r != rho+1 for r in rA+rB): pairok = False
        deliv = tuple(min(2*rho+1+w2, 2*rho+4+v2i(j+1)) for j in range(1,7))
        refut = tuple(2*rho+1+w2 for j in range(1,7))
        meas = list(rows)[0] if len(rows)==1 else ("VARIES", sorted(rows))
        okD = (len(rows)==1 and meas == deliv)
        okR = (len(rows)==1 and meas == refut)
        print("   germ (%d,%d,%d)@s=%d [%s] rho=%d w2=%d: pair-rows rho+1: %s" %
              (A,Ap,v,s,tag,rho,w2,"PASS" if pairok else "FAIL"))
        print("      measured=%s  deliverable-law=%s [%s]  refuter-law=%s [%s]" %
              (meas, deliv, "match" if okD else "MISMATCH",
               refut, "match" if okR else "MISMATCH"))
        verdicts.append((tag, okD, okR, pairok))
    return verdicts

def branch_slots_v2(A, Ap, v, s, y0, K=6):
    """Independent recomputation of section K: v2 of branch slots (o in y-chart).
       do/dy = (1/(2 sqrt y)) R(y), R = A d/(y-h^2) - (A'/s)(v+h)/(y-p+)
       + (A'/s)(v-h)/(y-p-). Own series code."""
    d, rho = germdata(A,Ap,v,s)
    h = Fr(s*d,2)
    polesR = [(Fr(A*d,1), h*h), (Fr(-Ap*(v+h),s), (v+h)**2), (Fr(Ap*(v-h),s), (v-h)**2)]
    R = []
    for k in range(K+1):
        R.append(sum(cf*Fr((-1)**k,1)/(y0-P)**(k+1) for cf,P in polesR))
    # (1/(2 sqrt(y0+u))) with global sqrt(y0) unit dropped: (1/2)*C(-1/2,k)/y0^k
    def Cm12(k):
        out = Fr(1); x = Fr(-1,2)
        for i in range(k): out = out*(x-i)/(i+1)
        return out
    sq = [Fr(1,2)*Cm12(k)/(Fr(y0)**k) for k in range(K+1)]
    prod = [sum(sq[i]*R[k-i] for i in range(k+1)) for k in range(K+1)]
    return [v2f(prod[k-1]/k) if prod[k-1] != 0 else None for k in range(1,K+1)], rho

def sec3_K():
    print("== REFUTER (3): branch sigma-row INCLUDING the constant 2rho ==")
    allok = True
    for (A,Ap,v,s,tag) in ORIG + ADV:
        rows = set()
        for t in (1,3,2,4,8,32,1024):
            row, rho = branch_slots_v2(A,Ap,v,s,Fr(1+8*t))
            rows.add(tuple(row))
        law = tuple(2*rho + s2(k) - 2*k for k in range(1,7))
        ok = (len(rows)==1 and list(rows)[0] == law)
        print("   germ (%d,%d,%d)@s=%d [%s]: measured=%s law(2rho+s2(k)-2k)=%s %s" %
              (A,Ap,v,s,tag, list(rows)[0] if len(rows)==1 else "VARIES",
               law, "PASS" if ok else "FAIL"))
        allok = allok and ok
    return allok

def sec4_split():
    print("== REFUTER (4): parity-split + quad/Delta identities, independent sweep ==")
    allok = True
    for (A,Ap,v,s,tag) in ORIG + ADV:
        d, rho = germdata(A,Ap,v,s)
        h = Fr(s*d,2)
        ok = True
        for _ in range(40):
            c = Fr(2*random.randrange(-10**8,10**8)+1)
            y = c*c
            def dPhi(cc):   # Phi'(a(c)) = A m_s(a) - A' m_s(a-v), a = c-h
                a = cc - h
                return Fr(A*d,1)/(a*(a+s*d)) - Fr(Ap*d,1)/((a-v)*(a-v+s*d))
            oddp  = (dPhi(c) - dPhi(-c))/2
            evenp = (dPhi(c) + dPhi(-c))/2
            psilogp = Fr(-Ap,2*s)*(1/(y-(v+h)**2) - 1/(y-(v-h)**2))
            if oddp != 2*c*psilogp: ok = False
            branch = Fr(A*d,1)/(y-h*h) - Fr(Ap,s)*(v+h)/(y-(v+h)**2) \
                     + Fr(Ap,s)*(v-h)/(y-(v-h)**2)
            if evenp != branch: ok = False
            # m_s-level even part of Phi0 equals D-form (independent identity):
            D = y + v*v - h*h
            ms_even = Fr(A*d,1)/(y-h*h) - Fr(Ap*d,1)*D/(D*D - 4*v*v*y)
            pf = Fr(A*d,1)/(y-h*h) - Fr(Ap*(2*v+s*d),2*s)/(y-(v+h)**2) \
                 + Fr(Ap*(2*v-s*d),2*s)/(y-(v-h)**2)
            if ms_even != pf: ok = False
            # stationary quadratic identity at r = c-h (independent expansion):
            r = c - h
            lhs = Fr(A*d,1)/(r*(r+s*d)) - Fr(Ap*d,1)/((r-v)*(r-v+s*d))
            quad = -d*r*r - (s*d*d + 2*A*v)*r + A*v*(v - s*d)
            rhs = d*quad/(r*(r+s*d)*(r-v)*(r-v+s*d))
            if lhs != rhs: ok = False
        Delta = (s*d*d + 2*A*v)**2 + 4*d*A*v*(v - s*d)
        okD = (Delta == s*s*d**4 + 4*A*Ap*v*v) and v2i(Delta) == 2*rho + 4
        print("   germ (%d,%d,%d)@s=%d [%s]: split identities %s; Delta cert %s" %
              (A,Ap,v,s,tag,"PASS" if ok else "FAIL", "PASS" if okD else "FAIL"))
        allok = allok and ok and okD
    return allok

if __name__ == "__main__":
    ok1 = sec1_H()
    vs  = sec2_I()
    ok3 = sec3_K()
    ok4 = sec4_split()
    dmis = [t for (t,okD,okR,_) in vs if not okD]
    rmis = [t for (t,okD,okR,_) in vs if not okR]
    print("== REFUTER SUMMARY ==")
    print("   (1) H flat law:            %s" % ("CONFIRMED" if ok1 else "BROKEN"))
    print("   (2) I deliverable-law mismatches on: %s" % (dmis if dmis else "none"))
    print("       I refuter-law   mismatches on: %s" % (rmis if rmis else "none"))
    print("   (3) K sigma-row w/ const:  %s" % ("CONFIRMED" if ok3 else "BROKEN"))
    print("   (4) split/Delta:           %s" % ("CONFIRMED" if ok4 else "BROKEN"))
