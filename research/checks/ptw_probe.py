#!/usr/bin/env python3
"""
P'_tw numerical probe (TASK W3, task 3): twisted plain-phase kernel
  T(h) = sum_{x odd mod Q} e_Q( A F(x) - A' F(x-v) + h x ),  Q = 2^m,
  F(X) = (log(1+4X)-4X)/8,  d = A'-A = 2^r delta (delta odd), s = v2(v).
Target under test (theta = 1/2 form):  sup_h |T(h)| <= C * 2^{(m+r)/2}, C absolute.

Key adversarial question: does the H-model cusp (FABLE_T1TWIST_N1/P2: v2(xi)=rho+2,
diagonal law resurrects, ratio ~ 2^{M/6} unbounded) have a plain-phase analogue?
One FFT per (A,A',v) gives ALL 2^m twist classes h exactly.
"""
import numpy as np, random, time, sys
from collections import defaultdict

random.seed(20260718)
BIG = 10**6

def coeffs(M):
    mask = (1 << M) - 1
    out = {}
    for k in range(2, 2*M + 10):
        v2 = (k & -k).bit_length() - 1
        val = 2*k - 3 - v2
        if val >= M:
            continue
        c = (pow(2, val, 1 << M) * pow(k >> v2, -1, 1 << M)) & mask
        if k % 2 == 0:
            c = (-c) & mask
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
        if c:
            acc = (acc + c*p) & mask
        p = (p*x) & mask
    return acc & (Q - 1)

def v2_of(t):
    return BIG if t == 0 else (t & -t).bit_length() - 1

def probe(m, r, vlist, A, delta, results, roots_cache={}):
    """For fixed (m, A, A'=A+2^r delta): sweep v in vlist; FFT over all twists h."""
    Q = 1 << m
    F = roots_cache.get(('F', m))
    if F is None:
        F = F_table(m); roots_cache[('F', m)] = F
    roots = roots_cache.get(('roots', m))
    if roots is None:
        roots = np.exp(2j*np.pi*np.arange(Q)/Q); roots_cache[('roots', m)] = roots
    d = (delta << r) % Q
    Ap = (A + d) % Q
    odd = np.arange(1, Q, 2)
    base = 2.0 ** ((m + r)/2)
    sv = None
    for v in vlist:
        ph = (A*F[odd] - Ap*F[(odd - v) % Q]) % Q
        g = np.zeros(Q, dtype=complex)
        g[odd] = roots[ph]
        # T(h) = sum_x g[x] e^{+2pi i h x/Q} = ifft(g)*Q evaluated at h
        T = np.fft.ifft(g) * Q
        aT = np.abs(T)
        # validate FFT vs direct at argmax
        hstar = int(np.argmax(aT))
        direct = roots[(ph + (hstar*odd) % Q) % Q].sum()
        assert abs(abs(direct) - aT[hstar]) < 1e-6 * max(1.0, aT[hstar]), (m, A, Ap, v, hstar)
        s = v2_of(v)
        # per-twist-class maxima
        h = np.arange(Q)
        t_v2 = np.empty(Q, dtype=np.int64)
        t_v2[0] = BIG
        hh = h[1:]
        t_v2[1:] = np.log2(hh & -hh).astype(np.int64)
        for tv in np.unique(t_v2):
            msk = t_v2 == tv
            mx = aT[msk].max()
            key = (r, s if s != BIG else 'inf', int(tv) if tv != BIG else 'inf')
            rec = results['strata'].get(key, (-1.0, None))
            if mx / base > rec[0]:
                results['strata'][key] = (mx / base, (m, A, Ap, v, int(h[msk][np.argmax(aT[msk])])))
        gm = aT.max() / base
        rec = results['global'].get(m, (-1.0, None))
        if gm > rec[0]:
            results['global'][m] = (gm, (m, A, Ap, r, v, s if s != BIG else 'inf', hstar, v2_of(hstar)))
        # h=0 cross-check (should match R1: <= sqrt(2) with tolerance)
        results['h0max'] = max(results['h0max'], aT[0]/base)
        results['count'] += Q

def main():
    t0 = time.time()
    results = {'strata': {}, 'global': {}, 'h0max': -1.0, 'count': 0}
    for m in [10, 12, 14, 16, 18, 20]:
        Q = 1 << m
        rs = sorted(set([1, 2, 3, max(1, m//2), m-3, m-2]))
        for r in rs:
            if r >= m: continue
            ndraw = 3 if m <= 16 else 2
            for _ in range(ndraw):
                A = random.randrange(1, Q, 2)
                dm = 1 << (m - r)
                delta = random.randrange(1, dm, 2) if dm > 2 else 1
                # v strata: focus near resonance s=r and shallow; plus v=0 and random deep
                vset = {0}
                for s in [max(0, r-2), r-1, r, r+1, r+2, r+3]:
                    if s >= m: continue
                    for _ in range(3):
                        eta = random.randrange(1, 1 << (m - s), 2)
                        vset.add((eta << s) % Q)
                for _ in range(3):
                    vset.add(random.randrange(Q))
                probe(m, r, sorted(vset), A, delta, results)
        g = results['global'].get(m)
        print(f"[m={m:2d}] sup_h ratio so far = {g[0]:.4f} at {g[1]}   "
              f"h0max={results['h0max']:.4f}  t={time.time()-t0:.0f}s", flush=True)

    print("\n=========== GLOBAL sup_h |T|/2^((m+r)/2) by m ===========")
    for m in sorted(results['global']):
        g = results['global'][m]
        print(f"  m={m:2d}: {g[0]:8.4f}  at (m,A,A',r,v,s,h*,v2(h*))={g[1]}")
    print(f"\nh=0 max ratio (R1 cross-check, expect <= 1.4143): {results['h0max']:.6f}")
    print(f"total twisted sums checked: {results['count']:,}")

    # top strata by ratio
    print("\ntop 25 (r, s, v2(h)) strata by max ratio:")
    top = sorted(results['strata'].items(), key=lambda kv: -kv[1][0])[:25]
    for key, (ratio, at) in top:
        print(f"  r={key[0]:>3} s={str(key[1]):>4} t=v2(h)={str(key[2]):>4}: {ratio:8.4f}  at {at}")

if __name__ == "__main__":
    main()
