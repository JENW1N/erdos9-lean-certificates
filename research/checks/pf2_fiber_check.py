# PF-2 fiber check: exact 2-adic root count of the twisted stationary equation
# Psi(x) = 2P(x) + xi*D(x), P(x) = 4d x^2 + d(1-4v)x - A'v, D=(1+4x)(1+4x-4v)
# over x mod 2^N, for resonant germs (v2(d)=rho, v2(v)=rho+1), all xi classes.
# Claims to test: (1) v2(Psi'(x)) = rho+1 identically when v2(xi) >= rho-1 (on Z2);
# (2) root count of Psi(x) == 0 mod 2^N equals 2^(rho+1) residues (= ONE Hensel class
#     mod 2^(N-rho-1), i.e. fibre 1 per chart at cell resolution 2^(rho+1)) whenever
#     the fibre is nonempty; (3) fibres over v2(xi) <= rho are empty.
import random
def v2(x, cap=64):
    if x == 0: return cap
    n = 0
    while x % 2 == 0: x //= 2; n += 1
    return n

N = 16
mod = 1 << N
random.seed(7)
worst = {}
for trial in range(60):
    rho = random.choice([1,1,2,2,3,4])
    delta = random.randrange(1, 256, 2)
    eta   = random.randrange(1, 256, 2)
    A  = random.randrange(1, mod, 2)
    d  = (1 << rho) * delta
    Ap = (A + d) % mod
    v  = ((1 << (rho+1)) * eta) % mod
    def P(x):  return (4*d*x*x + d*(1-4*v)*x - Ap*v)
    def D(x):  return ((1+4*x)*(1+4*x-4*v))
    def Psi(x, xi): return (2*P(x) + xi*D(x)) % mod
    def dPsi(x, xi): return (2*d*(1-4*v) + 8*xi*(1-2*v) + (16*d+32*xi)*x) % mod
    # scan xi over classes v2(xi)=rho+1..rho+4 and a few shallow (expect empty)
    for t in [rho-1, rho, rho+1, rho+2, rho+3]:
        if t < 0 or t+2 >= N: continue
        xi = ((1 << t) * random.randrange(1, 1 << (N-t-1), 2)) % mod
        roots = [x for x in range(mod) if Psi(x, xi) == 0]
        # derivative valuation on 32 random points
        dv = set(v2(dPsi(random.randrange(mod), xi), cap=N) for _ in range(32))
        key = (rho, t - rho)
        nroots = len(roots)
        if nroots:
            # check they form single classes mod 2^(N-rho-1) per "chart"
            classes = set(r % (1 << (N - rho - 1)) for r in roots)
            worst.setdefault(key, []).append((nroots, len(classes), sorted(dv)))
        else:
            worst.setdefault(key, []).append((0, 0, sorted(dv)))
for k in sorted(worst):
    rho, toff = k
    entries = worst[k]
    counts = set(e[0] for e in entries); ncls = set(e[1] for e in entries)
    dvs = set()
    for e in entries: dvs.update(e[2])
    print(f"rho={rho} v2(xi)=rho+{toff}: root-counts={sorted(counts)} "
          f"hensel-classes={sorted(ncls)} v2(Psi') seen={sorted(dvs)} expected-dv={rho+1}")
