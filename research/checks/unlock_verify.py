from fractions import Fraction as F
import cmath, math

print("=== RE-VERIFY 1: FABLE_S22_AUDIT load-bearing displays ===")
# 1-2/b0 = 2/15 with b0=30/13 ; (30/13)(13/15)=2
b0 = F(30,13)
print("1 - 2/b0 =", 1 - 2/b0, "(want 2/15 =", F(2,15), ")", 1-2/b0==F(2,15))
print("(30/13)(13/15) =", F(30,13)*F(13,15), "(want 2)")
# MAIN exactness: 2^j * 2^(j+s) * 2^s = 2^(2(j+s)) = y*^2
for j,s in [(2,3),(5,7),(3,4)]:
    ystar = 2**(j+s)
    lhs = 2**j * 2**(j+s) * 2**s
    print(f"j={j},s={s}: 2^j*y*·2^s ratio to y*^2 =", F(lhs, ystar**2), "(want 1)")
# zeta-slice margin: 2 - (30/13)(13/15 - r - d - c) = (30/13)(r+d+c)
import sympy as sp
r,d,c = sp.symbols('rho delta c')
expr = sp.simplify(2 - F(30,13)*(F(13,15) - r - d - c) - F(30,13)*(r+d+c))
print("zeta-slice margin identity residual (want 0):", expr)

print("\n=== RE-VERIFY 2: FABLE_A1_READJ erratum 39/55 -> 19/55 ===")
val = 2 - F(21,11)*F(13,15)
print("2 - (21/11)(13/15) =", val, "=", float(val), " (A1 printed 39/55=%.4f; correct 19/55=%.4f)"%(39/55,19/55))
print("  matches 19/55:", val==F(19,55), " NOT 39/55:", val!=F(39,55))

print("\n=== RE-VERIFY 3: FABLE_UNIFORM_TAIL Theorem UT-1 (E+(H)<=|H|^3, Var<=1/(l*ord)) ===")
def ordq(a,q):
    x=a%q; k=1
    while x!=1:
        x=(x*a)%q; k+=1
    return k
def check_prime(l):
    d=ordq(2,l); H=set(pow(2,a,l) for a in range(d)); assert len(H)==d
    # additive energy E+ = sum_c r(c)^2
    from collections import Counter
    cnt=Counter((x+y)%l for x in H for y in H)
    Eplus=sum(v*v for v in cnt.values())
    S=F(Eplus, d**4)
    Var=(l*S-1)/F((l-1)**2)
    bound=F(1,l*d)
    return d,Eplus,d**3,S,Var,bound,(Eplus<=d**3),(Var<=bound)
for l in [3,5,7,127,257,641,1499]:
    d,Ep,d3,S,Var,bnd,ok1,ok2=check_prime(l)
    print(f"l={l}: ord={d}, E+={Ep}<=d^3={d3}:{ok1}, Var={float(Var):.3e}<=1/(l*ord)={float(bnd):.3e}:{ok2}")
# full sweep to 1500
allok=all(check_prime(l)[6] and check_prime(l)[7] for l in range(3,1500) if all(l%k for k in range(2,int(l**.5)+1)))
print("all odd primes <1500 satisfy both:", allok)
print("anchor Var(mu_3)=", check_prime(3)[4], "(want 1/32)")

print("\n=== RE-VERIFY 4: FABLE_BMJ_TEST mesoscopic ||c(n/2)||_1 ~ N^{1/4} ===")
def walsh_bit(m,r): return 1.0 if ((m>>r)&1)==0 else -1.0   # (-1)^{bit_r}
def norm1_meso(n):
    N=2**(n-2); r=n//2
    # f_r(5^L mod 2^n) as function of L in Z/N
    vals=[]; x=1
    for L in range(N):
        vals.append(walsh_bit(x,r)); x=(x*5)%(2**n)
    # DFT
    import numpy as np
    c=np.fft.fft(vals)/N
    return float(np.sum(np.abs(c)))
import numpy as np
print(" n   N        ||c(n/2)||_1   N^{1/4}   ratio")
for n in [10,14,18,22,24]:
    nn=norm1_meso(n); N=2**(n-2); q=N**0.25
    print(f"{n:3d} {N:8d}  {nn:10.4f}   {q:8.3f}  {nn/q:.4f}")

print("\n=== RE-VERIFY 5: density-bound arithmetic ===")
cF=F(16,25); pref=4/cF**2
print("c_F=0.64, 4/c_F^2 =", pref, "=", float(pref), "(want 625/64=9.765625)")
delta=0.0273
print("Fixed-pool delta_total =", delta)
# conditional-on-(DH-pow): C_var=o(1) -> bound -> 0.0273
print("Under (DH-pow), C_var=o(1): bound -> %.4f  (<1/2? %s ; <0.7287? %s)"%(delta, delta<0.5, delta<0.7287))
# break-even C_var to hit thresholds
for thr,name in [(0.5,"1/2"),(0.7287,"B1 0.7287")]:
    cstar=(thr-delta)/float(pref)
    print(f"  C_var break-even for RHS={name}: C_var < {cstar:.5f}")
# if one (WRONGLY) plugged census V*=0.0498:
Vstar=0.0498
print("If census V*=%.4f were plugged (CATEGORY ERROR): 9.766*V*+0.0273 = %.4f"%(Vstar, float(pref)*Vstar+delta))
print("  -> that value <1/2? %s ; <0.7287? %s"%(float(pref)*Vstar+delta<0.5, float(pref)*Vstar+delta<0.7287))
