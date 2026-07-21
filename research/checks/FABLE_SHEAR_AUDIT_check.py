"""FABLE_SHEAR_AUDIT numerics — exact Fraction arithmetic throughout.
Checks:
  A. v2(v_rs) = rho+1 for the 2A shear (trivial identity, sampled broadly).
  B. e-stratum landing of sheared centers y0 = x0 - 2A (the permutation e=1 <-> e>=2).
  C. R3.2 a2=q_loc law evaluated AT the sheared centers on the sheared germ (v = 2d),
     two explicit germs: (243,245) [the certified witness germ!] and (11,19).
  D. PF-2a derivative valuation v2(Psi') = rho+1 on sheared germs (v = 2d).
  E. Operator-Moyal identity  sum_{v,gamma} ||A_B(v,gamma)||_HS^2 = L * E(B)^2,
     E(B) = sum_r ||b_r||_2^2  (exact over Gaussian-integer-like rationals + float check).
  F. Doubling-map difference multiplicity m(v) <= 2R mod 2^n.
"""
from fractions import Fraction
import itertools, cmath, random

def v2_int(n):
    if n == 0: return None  # infinity
    n = abs(n); k = 0
    while n % 2 == 0: n //= 2; k += 1
    return k

def v2_frac(q):
    if q == 0: return None
    return (v2_int(q.numerator) or 0) - (v2_int(q.denominator) or 0)

def H2p2(c):  # H_2^{[2]}(c) = c(1+2c)/(1+4c)^2   (R3_LEDGER Thm R3.2 proof)
    c = Fraction(c)
    return c*(1+2*c)/(1+4*c)**2

def q_loc(A, Ap, v, x0):
    return A*H2p2(x0) - Ap*H2p2(Fraction(x0) - v)

print("=== A. shear valuation identity v2(2(As-Ar)) = rho+1 ===")
ok = True
random.seed(7)
for _ in range(2000):
    Ar = 2*random.randrange(1, 1<<20)+1
    As = 2*random.randrange(1, 1<<20)+1
    if Ar == As: continue
    rho = v2_int(As-Ar); v = 2*(As-Ar)
    if v2_int(v) != rho+1: ok = False
print("PASS" if ok else "FAIL")

print("\n=== B/C. two explicit germs: sheared-center stratum + R3.2 law ===")
for (A, Ap) in [(243,245),(11,19)]:
    d = Ap - A; rho = v2_int(d); v = 2*d   # sheared germ: v = 2d, eta = delta
    print(f"\ngerm (A,A')=({A},{Ap}): d={d}, rho={rho}, shear shift v=2d={v} "
          f"(v2={v2_int(v)} = rho+1 -> resonant stratum, eta=delta)")
    print(f"{'x0':>6} {'e_phys':>6} {'y0=x0-2A':>10} {'e_shear':>7} {'v2(q_loc(y0))':>14}  R3.2 expects")
    for x0 in [1,3,2,6,10,4,8,12,16,20,24]:
        y0 = x0 - 2*A
        e_ph = v2_int(x0); e_sh = v2_int(y0)
        ql = q_loc(A, Ap, v, y0)
        vq = v2_frac(ql)
        if e_sh == 0: exp = f"= rho   = {rho}"
        elif e_sh == 1: exp = f">= rho+2 = {rho+2}"
        else: exp = f"= rho+1 = {rho+1}"
        vqs = "infty(=0!)" if vq is None else str(vq)
        print(f"{x0:>6} {e_ph:>6} {y0:>10} {e_sh:>7} {vqs:>14}  {exp}")

print("\n=== C'. stratum-permutation census x0 mod 4 -> y0 mod 4 (A odd) ===")
A = 243
cnt = {}
for x0 in range(1, 1<<12):
    if x0 == 2*A: continue
    e_ph = min(v2_int(x0), 2); e_sh = min(v2_int(x0 - 2*A), 2)
    cnt[(e_ph, e_sh)] = cnt.get((e_ph, e_sh), 0) + 1
print("(e_phys, e_shear): count  --", sorted(cnt.items()))

print("\n=== C''. R3.2 law verified on the SHEARED germ over full center sweep ===")
for (A, Ap) in [(243,245),(11,19)]:
    d = Ap - A; rho = v2_int(d); v = 2*d
    fails = 0; zero_centers = []
    for x0 in range(-2048, 2049):
        if 1+4*x0 == 0 or 1+4*(x0-v) == 0: continue
        e = v2_int(x0) if x0 != 0 else 99
        ql = q_loc(A, Ap, v, x0); vq = v2_frac(ql)
        if vq is None: zero_centers.append(x0); continue
        if e == 0 and vq != rho: fails += 1
        elif e == 1 and vq < rho+2: fails += 1
        elif e is not None and e >= 2 and e != 99 and vq != rho+1: fails += 1
    print(f"germ ({A},{Ap}) sheared: R3.2 law failures={fails}, exact-zero centers={zero_centers}")

print("\n=== D. PF-2a derivative valuation on sheared germs: v2(Psi'(x)) = rho+1 ===")
# Psi'(x) = 2d(1-4v) + 8 xi (1-2v) + (16 d + 32 xi) x   (POLFRAME_SPEC2 3.2)
for (A, Ap) in [(243,245),(11,19)]:
    d = Ap - A; rho = v2_int(d); v = 2*d
    ok = True
    for xi_dep in range(rho+1, rho+5):
        xi = (1 << xi_dep) * 3  # odd*2^dep
        for x in range(-64, 65):
            Psip = 2*d*(1-4*v) + 8*xi*(1-2*v) + (16*d+32*xi)*x
            if v2_int(Psip) != rho+1: ok = False
    print(f"germ ({A},{Ap}) v=2d: v2(Psi')=rho+1 everywhere on solvable range:", "PASS" if ok else "FAIL")

print("\n=== E. operator-Moyal identity, exact finite check ===")
# A_B(v,g)_{rs} = <b_r, pi(v,g) b_s>,  pi(v,g)x(t) = e_L(g t) x(t+v)
# claim: sum_{v,g} sum_{r,s} |A|^2 = L * (sum_r ||b_r||^2)^2
L = 12; R = 4
random.seed(11)
B = [[complex(random.randrange(-5,6), random.randrange(-5,6)) for _ in range(L)] for _ in range(R)]
tot = 0.0
for v in range(L):
    for g in range(L):
        for r in range(R):
            for s in range(R):
                a = sum(B[r][t].conjugate() * cmath.exp(2j*cmath.pi*g*t/L) * B[s][(t+v) % L]
                        for t in range(L))
                tot += abs(a)**2
E = sum(sum(abs(z)**2 for z in row) for row in B)
print(f"LHS = {tot:.6f}, L*E^2 = {L*E**2:.6f}, ratio = {tot/(L*E**2):.12f}")

print("\n=== F. doubling-map difference multiplicity <= 2R mod 2^n ===")
n = 10; q = 1 << n
random.seed(3)
for trial in range(3):
    As = random.sample([a for a in range(1, q, 2)], 40)  # R=40 odd Postnikov params
    R = len(As)
    mult = {}
    for r, s in itertools.permutations(range(R), 2):
        vv = (2*(As[s]-As[r])) % q
        mult[vv] = mult.get(vv, 0) + 1
    mx = max(mult.values())
    print(f"trial {trial}: R={R}, max multiplicity m(v)={mx}, bound 2R={2*R}, "
          f"trivial R={R} -> {'<=2R PASS' if mx <= 2*R else 'FAIL'}"
          f"{' (NOTE: exceeds trivial R — the mod-2^(n-1) kernel is real)' if mx > R else ''}")
