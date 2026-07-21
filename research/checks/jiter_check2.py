import random
from collections import Counter
# CONCENTRATION function C(t)=max_rho #{param == rho mod 2^t}.
# Half-power 2^{-t/2} => BLOCKED ; full 2^{-t} => recovered.
# Control: LEVEL-1 family, where Lemma Q PROVES the half-power (must show ~2 ratios).
# Test:    LEVEL-2 = odd part of (m'_i - m'_j)  [the /2^{nu'} renormalization of SDAVG 5.2].

def inv(x, mod): return pow(x, -1, mod)
def oddpart(x, mod):
    if x % mod == 0: return 0
    x %= mod
    while x % 2 == 0: x //= 2
    return x

def level1_family(n, w, F):
    mod = 1 << n
    fam = []
    for i in range(F):
        h = 2*i+1
        for j in range(F):
            d = 2*j+1
            a = h % mod; b = (h + (1<<w)*d) % mod
            mp = ((a-b)*inv(a,mod)%mod)*inv(b,mod)%mod
            fam.append(oddpart(mp, mod))   # unit part of the level-1 parameter
    return fam, mod

def conc(vals, mod, t):
    m = 1 << t
    c = Counter(v % m for v in vals)
    return max(c.values()), sum(v*v for v in c.values())  # (max class, energy)

def level2_family(vals, mod):
    out = []
    L = len(vals)
    for i in range(L):
        for j in range(L):
            if i==j: continue
            out.append(oddpart(vals[i]-vals[j], mod))   # odd part of difference = P''
    return out

for (n,w,F) in [(20,4,14),(22,5,16)]:
    fam, mod = level1_family(n,w,F)
    N1 = len(fam)
    lvl2 = level2_family(fam, mod)
    random.seed(2)
    if len(lvl2) > 4000: lvl2 = random.sample(lvl2, 4000)
    M = len(lvl2)
    ctl = [oddpart(random.randrange(mod), mod) for _ in range(M)]  # random odd control, size M
    ts = [4,6,8,10,12]
    print(f"=== n={n} w={w} F={F}  N1={N1} M(level2)={M} ===  [maxclass ratio C(t)/C(t+2): 2=half/BLOCKED, 4=full]")
    for label, S, sz in [("LEVEL-1 (Lemma Q, half proven)", fam, N1),
                         ("LEVEL-2 twice-iter  (the test)", lvl2, M),
                         ("random odd control           ", ctl, M)]:
        mx = {t: conc(S, mod, t)[0] for t in ts}
        ratios = [mx[ts[k]]/mx[ts[k+1]] for k in range(len(ts)-1)]
        row = " ".join(f"{mx[t]:6d}" for t in ts)
        rr = " ".join(f"{r:4.2f}" for r in ratios)
        print(f"  {label}: maxclass {row}   ratios {rr}")
