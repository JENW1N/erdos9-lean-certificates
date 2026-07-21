import random
from collections import Counter
# Decisive test: does the twice-iterated difference-quotient family's additive energy
# decay at FULL rate 2^{-t} (recovery => J-iter holds => dial moves) or HALF rate 2^{-t/2}
# (parabola/fold => BLOCKED)?  Measure decay exponent alpha via E(t)/E(t+2):  4 => full, 2 => half.

def inv(x, mod): return pow(x, -1, mod)

def level1_family(n, w, F):
    mod = 1 << n
    fam = []
    for i in range(F):
        h = 2*i+1
        for j in range(F):
            d = 2*j+1
            a = h % mod; b = (h + (1<<w)*d) % mod
            mp = ((a-b)*inv(a,mod)%mod)*inv(b,mod)%mod
            fam.append(mp)
    return fam, mod

def add_energy(vals, mod, t):
    m = 1 << t
    c = Counter((x-y) % m for x in vals for y in vals)
    return sum(v*v for v in c.values())

def level2_family(vals, mod):
    # twice-iterated: differences of level-1 params (then we take THEIR additive energy)
    return [ (vals[i]-vals[j]) % mod for i in range(len(vals)) for j in range(len(vals)) if i!=j ]

for (n,w,F) in [(18,4,9),(20,5,10),(22,6,10)]:
    fam, mod = level1_family(n,w,F)
    N1 = len(fam)
    lvl2 = level2_family(fam, mod)
    # subsample level-2 to keep O(M^2) feasible
    if len(lvl2) > 1400:
        random.seed(1); lvl2 = random.sample(lvl2, 1400)
    M = len(lvl2)
    rnd = [random.randrange(mod) for _ in range(M)]   # random control, same size
    ts = [6,8,10,12,14]
    print(f"=== n={n} w={w} F={F}  N1={N1}  M(level2)={M} ===")
    print("        t:   " + "".join(f"{t:9d}" for t in ts))
    for label, S in [("LEVEL-2 fam", lvl2), ("random ctl", rnd)]:
        E = {t: add_energy(S, mod, t) for t in ts}
        row = "  ".join(f"{E[t]:8d}" for t in ts)
        # decay ratios E(t)/E(t+2): 4.0 => full 2^{-t}, 2.0 => half 2^{-t/2}
        ratios = [E[ts[k]]/E[ts[k+1]] for k in range(len(ts)-1)]
        rr = " ".join(f"{r:4.2f}" for r in ratios)
        print(f" {label}: {row}")
        print(f"     ratios E(t)/E(t+2) [4=full,2=half]: {rr}")
