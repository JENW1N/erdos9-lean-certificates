#!/usr/bin/env python3
"""ASC_delta decisive numerics (Fable skeptic probe).

Kernel (AGENT6_BYPASS (2.2)): K_{omega,d,w} = sum_{m ~ H/d} W(dm/H) chi(m) m^{it},
conductor q = 2^n (dyadic, per TWELFTH_P2_FULL/LEMMA_62S corpus), window scale
Q = H^{12/5} = q (T0 ~ 1), mu = sum |W(dm/H)|^2  (exact (2.4)).

Computes, over the FULL primitive family mod 2^n (the most cancellation-friendly
well-spaced set possible; detector large-point sets are subsets):
    C3   = sum_chi (|K|^2 - mu)^3      (signed)
    TRIV = sum_chi ||K|^2 - mu|^3      (no-cancellation trivial size)
plus a Steinhaus random-phase control, tail counts, and threshold subsets.

chi primitive mod 2^n:  (Z/2^n)* = <-1> x <5>,  chi_{a,eps}(m) = (-1)^{eps e} e(a k / 2^{n-2}),
a odd <=> primitive. K over all a at once = FFT of the dlog-binned weight vector.
"""
import numpy as np, sys

rng = np.random.default_rng(20260718)

def dlogs(n, ms):
    """for odd m: (e, k) with m = (-1)^e 5^k mod 2^n, k mod 2^{n-2}."""
    q = 1 << n
    out_e = np.empty(len(ms), dtype=np.int64); out_k = np.empty(len(ms), dtype=np.int64)
    pow5 = [pow(5, 1 << i, q) for i in range(n - 2)]
    for idx, m in enumerate(ms):
        m = int(m); e = 0 if m % 4 == 1 else 1
        mp = m if e == 0 else q - m
        k = 0; cur = 1
        for i in range(n - 2):
            mod = 1 << (i + 3)
            if cur % mod != mp % mod:
                k |= (1 << i); cur = cur * pow5[i] % q
        assert cur % q == mp % q
        out_e[idx] = e; out_k[idx] = k
    return out_e, out_k

def W(x):  # smooth bump on (1/2, 1)
    y = np.zeros_like(x)
    inside = (x > 0.5) & (x < 1.0)
    y[inside] = np.sin(np.pi * (2 * x[inside] - 1)) ** 2
    return y

def scale_stats(n, d=1, t=0.0):
    q = 1 << n
    H = 2.0 ** (5 * n / 12.0)          # Q = H^{12/5} = q exactly
    M = 1 << (n - 2)
    lo, hi = int(H / (2 * d)), int(H / d)
    ms = np.arange(lo + 1, hi + 1); ms = ms[ms % 2 == 1]
    w = W(d * ms / H)
    if t != 0.0:
        ph = np.exp(1j * t * np.log(ms))
    else:
        ph = np.ones(len(ms))
    mu = float(np.sum(w ** 2))
    es, ks = dlogs(n, ms)
    A_all = []
    for eps in (0, 1):
        v = np.zeros(M, dtype=complex)
        np.add.at(v, ks, w * ((-1.0) ** (eps * es)) * ph)
        K = np.fft.fft(v)[1::2]        # a odd -> primitive
        A_all.append(np.abs(K) ** 2)
    A = np.concatenate(A_all)          # 2^{n-2} primitive characters
    X = (A - mu) / mu
    c3b = float(np.mean(X ** 3)); trb = float(np.mean(np.abs(X) ** 3))
    res = dict(n=n, d=d, t=t, H=H, mu=mu, N=len(A),
               c3_bar=c3b, triv_bar=trb, ratio=c3b / trb,
               EA_over_mu=float(np.mean(A)) / mu,
               maxA_over_mu=float(np.max(A)) / mu,
               n_ge_H14=int(np.sum(A >= H ** 1.4)))
    # threshold subsets (the shape of detector-returned sets): A > lam*mu
    for lam in (2, 4, 8, 16):
        S = A[A > lam * mu]
        if len(S):
            c3s = float(np.sum(((S - mu) / mu) ** 3))
            trs = float(np.sum(np.abs((S - mu) / mu) ** 3))
            res[f"thr{lam}"] = (len(S), c3s / trs)
        else:
            res[f"thr{lam}"] = (0, None)
    return res

def random_control(L_mu_pairs, R=32768):
    out = []
    for (n, d) in L_mu_pairs:
        H = 2.0 ** (5 * n / 12.0)
        lo, hi = int(H / (2 * d)), int(H / d)
        ms = np.arange(lo + 1, hi + 1); ms = ms[ms % 2 == 1]
        w = W(d * ms / H); mu = float(np.sum(w ** 2))
        Rr = min(R, 32768)
        U = np.exp(2j * np.pi * rng.random((Rr, len(ms))))
        K = U @ w.astype(complex)
        A = np.abs(K) ** 2
        X = (A - mu) / mu
        out.append(dict(n=n, d=d, c3_bar=float(np.mean(X ** 3)),
                        triv_bar=float(np.mean(np.abs(X) ** 3)),
                        ratio=float(np.mean(X ** 3) / np.mean(np.abs(X) ** 3)),
                        maxA_over_mu=float(np.max(A)) / mu))
    return out

if __name__ == "__main__":
    ns = [int(x) for x in sys.argv[1:]] or [12, 14, 16, 18, 20, 22, 24]
    print("== arithmetic (primitive chi mod 2^n, d=1, t=0) ==")
    rows = []
    for n in ns:
        r = scale_stats(n)
        rows.append(r)
        print(f"n={r['n']:2d} H={r['H']:7.1f} N={r['N']:8d} mu={r['mu']:8.2f} "
              f"c3_bar={r['c3_bar']:12.4f} triv_bar={r['triv_bar']:12.4f} "
              f"ratio={r['ratio']:+.4f} maxA/mu={r['maxA_over_mu']:7.2f} "
              f"#A>=H^1.4={r['n_ge_H14']}")
        for lam in (2, 4, 8, 16):
            cnt, rat = r[f"thr{lam}"]
            print(f"      subset A>{lam:2d}mu: count={cnt:7d} C3/TRIV={'-' if rat is None else f'{rat:+.4f}'}")
    print("== random Steinhaus control (same weights/lengths) ==")
    for r in random_control([(n, 1) for n in ns]):
        print(f"n={r['n']:2d} c3_bar={r['c3_bar']:10.4f} triv_bar={r['triv_bar']:10.4f} "
              f"ratio={r['ratio']:+.4f} maxA/mu={r['maxA_over_mu']:7.2f}")
    # growth-exponent fit of arithmetic c3_bar vs H (off-diag prediction ~ H^{3/5})
    hs = np.log2([r["H"] for r in rows]); cs = [r["c3_bar"] for r in rows]
    if all(c > 0 for c in cs):
        slope = np.polyfit(hs, np.log2(cs), 1)[0]
        print(f"growth fit: c3_bar ~ H^{slope:.3f}   (random model: H^0; off-diagonal count: H^0.6)")
