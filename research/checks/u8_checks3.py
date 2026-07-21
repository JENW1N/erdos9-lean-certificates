import itertools, math
from fractions import Fraction
exec(open('u8_checks2.py').read().split("# CHECK 3")[0])  # reuse helpers

def ordW2(W):
    r=1; v=2%W
    while v!=1: v=v*2%W; r+=1
    return r

# CHECK 4b: per-label average of S_W(h_Q) vs class average (isolates equidistribution)
for (m,W) in ((30,7),(60,7),(120,7)):
    r=ordW2(W)
    tot=Fraction(0); cnt=0
    for A in itertools.combinations(range(1,m+1),2):
        for B in itertools.combinations(range(1,m+1),2):
            if set(A)&set(B): continue
            h=sum(1<<b for b in B)-sum(1<<a for a in A)
            tot+=SW_euler(W,h); cnt+=1
    avgQ=tot/cnt
    pow2=[pow(2,i,W) for i in range(r)]
    S=Fraction(0)
    for i in range(r):
        for i2 in range(r):
            for j in range(r):
                for j2 in range(r):
                    hmod=(pow2[j]+pow2[j2]-pow2[i]-pow2[i2])%W
                    S+=SW_euler(W,hmod if hmod!=0 else W)
    avgC=S/r**4
    print(f"CHECK4b m={m} W={W}: avg_Q S_W = {float(avgQ):.6f}, class avg = {float(avgC):.6f}, ratio = {float(avgQ/avgC):.5f}")

# CHECK 5: J(T) = N^{-1} int_{|beta|<=T/N} |D_N(beta)|^2 dbeta -> 1 - O(1/T)
# exact: = 2*delta*N + sum_{j=1}^{N-1} 2*(N-j)*sin(2*pi*j*delta)/(pi*j) with delta=T/N... 
# (integral of e((k-k')beta) over [-d,d] = sin(2 pi j d)/(pi j), j=k-k')
def J(N,T):
    d=T/N
    s=2*d*N
    for j in range(1,N):
        s+=2*(N-j)*math.sin(2*math.pi*j*d)/(math.pi*j)
    return s/N
N=4096
for T in (2,4,8,16,32,64):
    j=J(N,T)
    print(f"CHECK5 N={N} T={T}: J(T)={j:.6f}, (1-J)*T={(1-j)*T:.4f}")

# CHECK 6: T-conditions simultaneity (symbolic, printed as arithmetic facts)
# tau_m ~ m^{-kappa}, any 0<kappa<2*eta0 (eta0<=0.17); choose T=min(m^{1/8}, eps^{-1/3}, tau^{-1/2}).
# (i) T->inf; (ii) T*tau <= tau^{1/2} -> 0; (iii) eps*T^2 <= eps^{1/3} -> 0. No lower bound on eta0 needed.
print("CHECK6: T=min(m^{1/8},eps^{-1/3},tau^{-1/2}) => T->inf, T*tau<=tau^{1/2}->0, eps*T^2<=eps^{1/3}->0 : OK (symbolic)")
# DMR caveat arithmetic: m*tau_m ~ m^{1-2*eta0}; at eta0=0.17 exponent = 0.66 > 0 -> diverges
print(f"CHECK6b: eta0=0.17 => m*tau_m ~ m^{{{1-2*0.17:.2f}}} -> infinity (layer swap fails), 5-4=1>2*eta0 confirmed")
# phase error: |e(t*beta)-1| <= 2*pi*|t||beta| <= 2*pi*T*2^{-L} after top-L deletion
print("CHECK7: |t|<=2^{m-L+1}, |beta|<=T*2^{-m} => |t*beta| <= 2T*2^{-L}; need L in omega(log m) cap o(m): e.g. L=ceil(log^2 m)")
# error-ledger consistency: m^4 labels x m^{-1/4} typicality = m^{15/4}; m^3*L; m^4*T*2^{-L}; N*e^{-c sqrt m}*m^4*m = m^5 e^{-c sqrt m}
print("CHECK8: ledger scales m^{15/4} / m^3 L / m^4 T 2^{-L} / m^5 e^{-c sqrt m} all o(m^4) under L choice: OK")
