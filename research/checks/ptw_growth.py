#!/usr/bin/env python3
"""
Focused growth scan for the plain-phase twisted-kernel cusp.
Family under test: s = v2(v) = r-3, twist class t = v2(h) = s+1  (and neighbors).
Law hypothesis: sup |T| ~ 2^{2m/3 + c(r)} => ratio to 2^{(m+r)/2} ~ 2^{(m-...)/6} unbounded.
Also: full (s,t) map at fixed m, r to find ALL bad strata; certificate tuples printed
with exact direct-summation verification (no FFT dependence).
"""
import numpy as np, random, time
from collections import defaultdict

random.seed(424242)
BIG = 10**6

def coeffs(M):
    mask = (1 << M) - 1
    out = {}
    for k in range(2, 2*M + 10):
        v2 = (k & -k).bit_length() - 1
        val = 2*k - 3 - v2
        if val >= M: continue
        c = (pow(2, val, 1 << M) * pow(k >> v2, -1, 1 << M)) & mask
        if k % 2 == 0: c = (-c) & mask
        out[k] = c
    return out

def F_table(m, extra=6):
    M = m + extra
    assert 2*M <= 62
    Q = 1 << m
    mask = (1 << M) - 1
    cs = coeffs(M)
    x = np.arange(Q, dtype=np.int64)
    acc = np.zeros(Q, dtype=np.int64)
    p = (x*x) & mask
    for k in range(2, max(cs)+1):
        c = cs.get(k, 0)
        if c: acc = (acc + c*p) & mask
        p = (p*x) & mask
    return acc & (Q - 1)

def v2_of(t):
    return BIG if t == 0 else (t & -t).bit_length() - 1

CACHE = {}
def get(m):
    if m not in CACHE:
        F = F_table(m)
        roots = np.exp(2j*np.pi*np.arange(1 << m)/(1 << m))
        CACHE[m] = (F, roots)
    return CACHE[m]

def all_twists(m, A, Ap, v):
    Q = 1 << m
    F, roots = get(m)
    odd = np.arange(1, Q, 2)
    ph = (A*F[odd] - Ap*F[(odd - v) % Q]) % Q
    g = np.zeros(Q, dtype=complex)
    g[odd] = roots[ph]
    T = np.fft.ifft(g) * Q
    return np.abs(T), ph, odd, roots

def direct(m, A, Ap, v, h):
    Q = 1 << m
    F, roots = get(m)
    odd = np.arange(1, Q, 2)
    ph = (A*F[odd] - Ap*F[(odd - v) % Q] + h*odd) % Q
    return abs(roots[ph].sum())

def growth_scan():
    print("=== GROWTH SCAN: family s = r-3, all h (sup over the class t=v2(h)=s+1) ===")
    print("law columns: log2 sup|T|, vs 2m/3+r/2 ref, ratio to 2^{(m+r)/2}")
    for r in [3, 4, 5]:
        s = r - 3
        print(f"-- r={r}, s={s} --")
        for m in range(max(10, r+5), 23, 2):
            Q = 1 << m
            best = (0.0, None)
            for _ in range(4):
                A = random.randrange(1, Q, 2)
                delta = random.randrange(1, 1 << (m - r), 2)
                Ap = (A + (delta << r)) % Q
                eta = random.randrange(1, 1 << (m - s), 2)
                v = (eta << s) % Q
                aT, _, _, _ = all_twists(m, A, Ap, v)
                hstar = int(np.argmax(aT))
                if aT[hstar] > best[0]:
                    best = (aT[hstar], (A, Ap, v, hstar))
            sup, (A, Ap, v, hstar) = best
            dv = direct(m, A, Ap, v, hstar)
            assert abs(dv - sup) < 1e-5 * max(1.0, sup)
            ratio = sup / 2.0**((m + r)/2)
            print(f"   m={m:2d}: log2|T|={np.log2(sup):7.3f}  (2m/3={2*m/3:6.2f})  "
                  f"ratio={ratio:8.4f}  v2(h*)={v2_of(hstar)}  h*={hstar}  "
                  f"[direct-sum verified]", flush=True)

def st_map():
    print("\n=== FULL (s,t) MAP at m=16: max ratio over t=v2(h), rows s, few draws, r=3,4 ===")
    m = 16; Q = 1 << m
    for r in [3, 4]:
        agg = defaultdict(float)
        for _ in range(3):
            A = random.randrange(1, Q, 2)
            delta = random.randrange(1, 1 << (m - r), 2)
            Ap = (A + (delta << r)) % Q
            for s in list(range(0, min(m-1, r+4))) + []:
                eta = random.randrange(1, 1 << (m - s), 2)
                v = (eta << s) % Q
                aT, _, _, _ = all_twists(m, A, Ap, v)
                h = np.arange(Q)
                tv = np.empty(Q, dtype=np.int64); tv[0] = BIG
                hh = h[1:]; tv[1:] = np.log2(hh & -hh).astype(np.int64)
                base = 2.0**((m + r)/2)
                for t in np.unique(tv):
                    mx = aT[tv == t].max() / base
                    key = (s, int(t) if t != BIG else -1)
                    agg[key] = max(agg[key], mx)
        print(f"-- r={r} (m={m}) --  entries (s, v2(h)) with max ratio >= 1.9:")
        for (s, t), val in sorted(agg.items()):
            if val >= 1.9:
                print(f"   s={s:2d} v2(h)={t:2d}: {val:8.4f}")

def certificates():
    print("\n=== EXPLICIT CERTIFICATES (direct summation only, no FFT) ===")
    # reuse best found; do a dedicated hunt at m=22, r=3, s=0
    m, r, s = 22, 3, 0
    Q = 1 << m
    best = (0.0, None)
    for _ in range(3):
        A = random.randrange(1, Q, 2)
        delta = random.randrange(1, 1 << (m - r), 2)
        Ap = (A + (delta << r)) % Q
        eta = random.randrange(1, Q, 2)
        v = eta
        aT, _, _, _ = all_twists(m, A, Ap, v)
        hstar = int(np.argmax(aT))
        if aT[hstar] > best[0]:
            best = (aT[hstar], (A, Ap, v, hstar))
    sup, (A, Ap, v, hstar) = best
    dv = direct(m, A, Ap, v, hstar)
    ratio = dv / 2.0**((m + r)/2)
    print(f" m={m} r={r} s={s}: A={A} A'={Ap} v={v} h={hstar} (v2(h)={v2_of(hstar)})")
    print(f"   |T| = {dv:.3f} = 2^{np.log2(dv):.3f};  2^(2m/3)={2.0**(2*m/3):.0f};  "
          f"target 2*2^((m+r)/2) = {2*2.0**((m+r)/2):.1f};  ratio = {ratio:.4f}")

if __name__ == "__main__":
    t0 = time.time()
    growth_scan()
    st_map()
    certificates()
    print(f"\ntotal time {time.time()-t0:.0f}s")
