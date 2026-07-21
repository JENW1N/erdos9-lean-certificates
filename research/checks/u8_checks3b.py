import itertools, math

def ordW2(W):
    r=1; v=2%W
    while v!=1: v=v*2%W; r+=1
    return r
def sw(W,ps,hmodW):
    r=1.0
    for p in ps:
        r *= p/(p-1) if hmodW%p==0 else p*(p-2)/((p-1)**2)
    return r
def primes_of(W):
    ps=[]; n=W; p=2
    while p*p<=n:
        if n%p==0:
            if p!=2: ps.append(p)
            while n%p==0: n//=p
        p+=1
    if n>2: ps.append(n)
    return ps

W=7; ps=primes_of(W); r=ordW2(W)
pow2=[pow(2,i,W) for i in range(r)]
Sclass=sum(sw(W,ps,(pow2[j]+pow2[j2]-pow2[i]-pow2[i2])%W)
           for i in range(r) for i2 in range(r) for j in range(r) for j2 in range(r))
avgC=Sclass/r**4
for m in (30,60,90):
    tot=0.0; cnt=0
    # h mod W determined by exponent classes; loop over ordered distinct 4-tuples via A,B combos
    powm=[pow(2,a,W) for a in range(m+1)]
    for a in range(1,m+1):
        for a2 in range(a+1,m+1):
            sA=powm[a]+powm[a2]
            for b in range(1,m+1):
                if b==a or b==a2: continue
                for b2 in range(b+1,m+1):
                    if b2==a or b2==a2: continue
                    tot+=sw(W,ps,(powm[b]+powm[b2]-sA)%W); cnt+=1
    print(f"CHECK4b m={m} W={W}: avg_Q={tot/cnt:.6f} classavg={avgC:.6f} ratio={tot/cnt/avgC:.5f} (1-ratio)*m={(1-tot/cnt/avgC)*m:.3f}")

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
print("CHECK6: T=min(m^{1/8},eps^{-1/3},tau^{-1/2}): T->inf; T*tau<=tau^{1/2}->0; eps*T^2<=eps^{1/3}->0  [no eta0 lower bound needed]")
print(f"CHECK6b: eta0<=0.17 => m*tau_m ≍ m^(1-2eta0), exponent at 0.17 = {1-0.34:.2f} > 0 => layer-swap m^5*tau_m fails vs m^4: CONFIRMED")
