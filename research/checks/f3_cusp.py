"""F3 — decisive numerics on the renormalized tied block (cusp adjudication).

Fresh evaluator: written from the coefficient definition c_k = (-1)^{k+1} 2^{2k-6-v2(k)} / odd(k)
and the closed forms H'(X) = X^2/(1+4X), H^[2](X) = (X+2X^2)/(1+4X)^2 (P1 section 0).
Independent implementation; numpy uint64 ring arithmetic = exact mod 2^64.
"""
import numpy as np

np.seterr(over='ignore')
U = np.uint64
W64 = 1 << 64


def v2_int(x):
    x = int(x) % W64
    return (x & -x).bit_length() - 1 if x else 999


def inv_odd_int(a):
    return pow(int(a) % W64, -1, W64)


def inv_odd_np(a):
    # Newton iteration for inverse mod 2^64, a odd (elementwise)
    x = a.copy()
    for _ in range(6):
        x = x * (U(2) - a * x)
    return x


def v2_np(z, cap=60):
    # elementwise 2-adic valuation of uint64 array (0 -> cap)
    low = z & (U(0) - z)            # lowest set bit (0 if z==0)
    out = np.full(z.shape, cap, dtype=np.int64)
    nz = low != 0
    out[nz] = np.log2(low[nz].astype(np.float64)).astype(np.int64)
    np.minimum(out, cap, out=out)
    return out


def H_coeffs(s=2, Kmax=64):
    cs = {}
    for k in range(3, Kmax + 1):
        a = (k & -k).bit_length() - 1
        e = s * (k - 3) - a
        if e >= 64:
            continue
        c = (pow(2, e, W64) * inv_odd_int(k >> a)) % W64
        if k % 2 == 0:
            c = (-c) % W64
        cs[k] = c
    return cs


CS2 = H_coeffs(2)


def H_vals(N):
    # H_2(x) mod 2^64 for all x mod 2^N (Horner)
    n = 1 << N
    x = np.arange(n, dtype=U)
    acc = np.zeros(n, dtype=U)
    K = max(CS2)
    for k in range(K, 2, -1):
        acc = acc * x + U(CS2.get(k, 0))
    return acc * x * x * x


def phase(Hv, N, A, Ap, v, xi=0):
    n = 1 << N
    x = np.arange(n, dtype=U)
    sh = np.roll(Hv, v % n)          # sh[i] = Hv[i - v]  = H(x-v)
    ph = U(A % W64) * Hv - U(Ap % W64) * sh + U(xi % W64) * x
    return ph & U(n - 1)


def Ssum(Hv, N, A, Ap, v, xi=0):
    ph = phase(Hv, N, A, Ap, v, xi)
    return np.exp((2j * np.pi / (1 << N)) * ph.astype(np.float64)).sum()


def H1_np(x):
    # H'(X) = X^2 / (1+4X)  mod 2^64
    return x * x * inv_odd_np(U(1) + U(4) * x)


def H2_np(x):
    # H^[2](X) = (X + 2X^2) / (1+4X)^2
    den = U(1) + U(4) * x
    return (x + U(2) * x * x) * inv_odd_np(den * den)


def report(s):
    print(s, flush=True)


# ----------------------------------------------------------------------------
report("=" * 78)
report("PART 0: instrument self-check (closed-form H' vs series derivative)")
rng = np.random.default_rng(20260718)
pts = rng.integers(0, 1 << 50, 24, dtype=np.uint64)
K = max(CS2)
acc = np.zeros(24, dtype=U)
for k in range(K, 2, -1):
    acc = acc * pts + U((k * CS2.get(k, 0)) % W64)   # series H'(x)*x^{-2} part
acc = acc * pts * pts
cf = H1_np(pts)
mask50 = U((1 << 50) - 1)
ok = np.all((acc & mask50) == (cf & mask50))
report(f"  H' series vs closed form mod 2^50 on 24 random points: {'PASS' if ok else 'FAIL'}")

acc = np.zeros(24, dtype=U)
for k in range(K, 2, -1):
    acc = acc * pts + U((k * (k - 1) * CS2.get(k, 0)) % W64)
acc = acc * pts
ok2 = np.all(((U(2) * H2_np(pts)) & mask50) == (acc & mask50))
report(f"  2*H^[2] closed form vs series H'' mod 2^50: {'PASS' if ok2 else 'FAIL'}")

# ----------------------------------------------------------------------------
report("=" * 78)
report("PART A1: cusp witness (A,A',v,xi) = (243,245,4,-248), fresh evaluator")
A, Ap, v, rho = 243, 245, 4, 1
for N in range(12, 25):
    Hv = H_vals(N)
    s = abs(Ssum(Hv, N, A, Ap, v, -248))
    tgt = 2 ** ((N + rho) / 2)
    Nmod = N % 3
    pred = 0 if Nmod == 2 else 2 ** ((2 * N) / 3) if Nmod == 0 else 2 ** ((2 * N + 1) / 3)
    report(f"  N={N:2d}  |S|={s:14.4f}  predicted={pred:14.4f}  ratio_to_sqrt={s/tgt:8.4f}")
    del Hv

# ----------------------------------------------------------------------------
report("=" * 78)
report("PART A2-A4: full-spectrum FFT: per-class maxima, Parseval, l2-means, fallback")
GERMS = [  # (A, Ap, v, rho, label)
    (243, 245, 4, 1, "witness rho=1"),
    (7, 9, 12, 1, "generic rho=1 eta=3"),
    (3, 7, 8, 2, "rho=2"),
    (5, 29, 80, 3, "rho=3 delta=3 eta=5"),
    (6829, 6887, 28, 1, "P2-cert germ rho=1"),
]
N = 18
Hv18 = H_vals(N)
for (A, Ap, v, rho, lab) in GERMS:
    n = 1 << N
    f = np.exp((2j * np.pi / n) * phase(Hv18, N, A, Ap, v).astype(np.float64))
    T = np.fft.fft(f)               # T[k] = twisted sum at xi = -k
    aT = np.abs(T)
    del f, T
    pars = (aT ** 2).sum() / (2.0 ** (2 * N))
    k = np.arange(n)
    vk = v2_np(k.astype(U), cap=N)
    sh = (vk < rho) & (k > 0)
    off_support = aT[sh].max() if sh.any() else 0.0
    sup_mask = ~sh
    l2mean = (aT[sup_mask] ** 2).mean() / 2.0 ** (N + rho)
    fallback = aT.max() / (2 ** 1.5 * 2 ** ((3 * N + rho) / 4))
    tgt = 2 ** ((N + rho) / 2)
    report(f"  N={N} germ[{lab}] A={A} A'={Ap} v={v}:")
    report(f"    Parseval sum|T|^2/2^2N = {pars:.6f}; max|T| off support 2^rhoZ = {off_support:.2e}")
    report(f"    l2-mean on support/2^(N+rho) = {l2mean:.6f}; sup|T|/(2^1.5*2^((3N+rho)/4)) = {fallback:.4f}")
    rows = []
    offcusp_max = 0.0
    for t in range(0, N - rho):
        cls = (vk == (rho + t)) & (k > 0)
        if cls.sum() == 0:
            continue
        mx = aT[cls].max() / tgt
        l2 = (aT[cls] ** 2).mean() / 2.0 ** (N + rho)
        if t != 2:
            offcusp_max = max(offcusp_max, mx)
        rows.append(f"t={t}:mx{mx:6.3f},l2m{l2:6.3f}")
    report("    [v2(xi)=rho+t] " + "  ".join(rows))
    report(f"    untwisted |T(0)|/tgt = {aT[0]/tgt:.4f}; OFF-CUSP MAX/tgt = {offcusp_max:.4f} (C=8?)"
           f"  CUSP MAX/tgt = {aT[(vk==rho+2)&(k>0)].max()/tgt:.4f}")
    del aT

# quick N=20 confirmation on witness + P2 cert
for (A, Ap, v, rho, lab) in [GERMS[0], GERMS[4]]:
    N = 20
    Hv = H_vals(N)
    n = 1 << N
    f = np.exp((2j * np.pi / n) * phase(Hv, N, A, Ap, v).astype(np.float64))
    T = np.abs(np.fft.fft(f))
    del f
    k = np.arange(n)
    vk = v2_np(k.astype(U), cap=N)
    tgt = 2 ** ((N + rho) / 2)
    cusp = (vk == rho + 2) & (k > 0)
    noncusp = (vk != rho + 2) & (k > 0)
    report(f"  N=20 germ[{lab}]: cusp max/tgt = {T[cusp].max()/tgt:.3f}; "
           f"off-cusp max/tgt = {T[noncusp].max()/tgt:.3f} (C=8 check)")
    if lab.startswith("P2"):
        s = abs(Ssum(Hv, N, A, Ap, v, 978248))
        report(f"    P2 certificate xi=978248: |T| = {s:.2f} (claimed 16384 = 2^14)")
    del T, Hv

# ----------------------------------------------------------------------------
report("=" * 78)
report("PART B1: completion twists xi_loc = Phi'(x0) of the renormalized block")
report("  xi_loc = A H'(x0) - A' H'(x0-v);  q_loc = A H^[2](x0) - A' H^[2](x0-v)")
R = 20   # centers mod 2^R
x0 = np.arange(1 << R, dtype=U)
XI = {}
for (A, Ap, v, rho, lab) in GERMS[:4]:
    x1 = x0 - U(v)
    xi = U(A) * H1_np(x0) - U(Ap) * H1_np(x1)
    q = U(A) * H2_np(x0) - U(Ap) * H2_np(x1)
    XI[lab] = (xi, rho)
    e = v2_np(x0, cap=40)
    t = v2_np(xi, cap=40) - rho
    tq = v2_np(q, cap=40) - rho
    report(f"  germ[{lab}] (rho={rho}): t = v2(xi_loc)-rho over ALL centers mod 2^{R}:")
    vals, cnt = np.unique(t, return_counts=True)
    tot = t.size
    report("    " + "   ".join(f"t={int(a)}:{c/tot:.4f}" for a, c in zip(vals, cnt)))
    report(f"    CUSP fraction P(t=2) = {(t==2).mean():.4f}")
    for ee in range(0, 6):
        m = e == ee
        if not m.any():
            continue
        va, ca = np.unique(t[m], return_counts=True)
        s = "  ".join(f"t={int(a)}:{c/m.sum():.3f}" for a, c in zip(va, ca))
        report(f"      e=v2(x0)={ee} (frac {m.mean():.3f}):  {s}")
    report(f"    quadratic shield q_loc: P(v2(q)-rho=1) all = {(tq==1).mean():.4f}; "
           f"e>=2: {(tq[e>=2]==1).mean():.4f}; e=1: {(tq[e==1]==1).mean():.4f}; "
           f"e=0: {(tq[e==0]==1).mean():.4f}")
    va, ca = np.unique(tq[e == 1], return_counts=True)
    report("    v2(q_loc)-rho on e=1: " +
           "  ".join(f"{int(a)}:{c/(e==1).sum():.3f}" for a, c in zip(va, ca)))

# ----------------------------------------------------------------------------
report("=" * 78)
report("PART B2: aligned per-ball decomposition -> cusp census (witness germ)")
xi_all, rho = XI["witness rho=1"]
t_all = v2_np(xi_all, cap=40) - rho
for kap in (2, 3, 4, 5, 6):
    centers = np.arange(0, 1 << R, 1 << kap, dtype=np.int64)
    tc = t_all[centers]
    va, ca = np.unique(tc, return_counts=True)
    report(f"  aligned balls scale 2^{kap}: {centers.size} centers, cusp hits (t=2): {(tc==2).sum()}"
           "   [t dist: " + "  ".join(f"{int(a)}:{c}" for a, c in zip(va, ca)) + "]")

report("  binary decomposition of adversarial unaligned windows [B, B+F):")


def binary_decomp(B, F):
    out = []
    a, b = B, B + F
    while a < b:
        k = (a & -a).bit_length() - 1 if a else 60
        while (1 << k) > b - a:
            k -= 1
        out.append((a, k))
        a += 1 << k
    return out


rng2 = np.random.default_rng(7)
thr18 = 2 ** ((18 - rho) / 3 - rho / 2)
thr24 = 2 ** ((24 - rho) / 3 - rho / 2)
for F in (1 << 12, 1 << 15):
    for trial in range(4):
        B = int(rng2.integers(1, (1 << R) - F))
        blocks = binary_decomp(B, F)
        big = [(a, k) for (a, k) in blocks if k >= 2]
        small = [(a, k) for (a, k) in blocks if k <= 1]
        cusp_big = sum(1 for (a, k) in big if t_all[a] == 2)
        cusp_small = sum(1 for (a, k) in small if t_all[a] == 2)
        report(f"    B={B} F=2^{F.bit_length()-1}: {len(blocks)} balls ({len(big)} len>=4, "
               f"{len(small)} edge len<=2); cusp among len>=4: {cusp_big}; among edge: {cusp_small}")
report(f"  absorption threshold 2^((N-rho)/3-rho/2): N=18: {thr18:.1f};  N=24: {thr24:.1f}")

# ----------------------------------------------------------------------------
report("=" * 78)
report("PART B3: faithfulness of the pure-twist model - Airy proximity on e=1 centers")
e_all = v2_np(x0, cap=40)
m1 = e_all == 1
dist = v2_np(xi_all - U((-248) % W64), cap=40)[m1]
va, ca = np.unique(dist, return_counts=True)
report("  v2(xi_loc - xi*) histogram on e=1 centers (witness germ, xi* = -248):")
report("    " + "  ".join(f"{int(a)}:{c}" for a, c in zip(va, ca)))
idx1 = np.arange(1 << R, dtype=np.int64)[m1]
best = int(np.argmax(dist))
x0best = int(idx1[best])
xibest = int(xi_all[m1][best])
report(f"  deepest-proximity center x0* = {x0best} (v2(xi_loc - xi*) = {int(dist[best])}); "
       f"xi_loc mod 2^24 = {xibest & ((1<<24)-1)}")
N = 18
n = 1 << N
s_model = abs(Ssum(Hv18, N, 243, 245, 4, xibest))
s_plain = abs(Ssum(Hv18, N, 243, 245, 4, 0))
ph0 = phase(Hv18, N, 243, 245, 4, 0)
ph_shift = np.roll(ph0, -(x0best % n))
s_faith = abs(np.exp((2j * np.pi / n) * ph_shift.astype(np.float64)).sum())
tgt = 2 ** ((N + 1) / 2)
report(f"  N=18 PURE-TWIST MODEL at xi_loc(x0*): |T| = {s_model:.2f} (ratio {s_model/tgt:.3f})")
report(f"       FAITHFUL recentered complete block at x0*: |S| = {s_faith:.6f} "
       f"(untwisted |S| = {s_plain:.6f}; translate identity)")
mid = np.where(dist == 5)[0]
if mid.size:
    xim = int(xi_all[m1][mid[0]])
    sm = abs(Ssum(Hv18, N, 243, 245, 4, xim))
    report(f"  generic e=1 center (proximity 5): model |T| = {sm:.2f} (ratio {sm/tgt:.3f})")

# ----------------------------------------------------------------------------
report("=" * 78)
report("PART B3b: DIRECT test - |T(xi_loc)| at actual e=1 completion twists, all germs, N=18")
for (A, Ap, v, rho, lab) in GERMS[:4]:
    xi_g, _ = XI[lab]
    cen = idx1[rng2.integers(0, idx1.size, 48)]        # random e=1 centers
    worst = 0.0
    xi2mod4 = set()
    tgt_g = 2 ** ((18 + rho) / 2)
    for c in cen:
        xl = int(xi_g[int(c)])
        s = abs(Ssum(Hv18, 18, A, Ap, v, xl))
        worst = max(worst, s / tgt_g)
        xi2mod4.add((xl >> (rho + 2)) & 3)
    report(f"  germ[{lab}]: max |T(xi_loc)|/tgt over 48 e=1 centers = {worst:.4f}; "
           f"xi_loc/2^(rho+2) mod 4 values seen: {sorted(xi2mod4)}")

# ----------------------------------------------------------------------------
report("=" * 78)
report("PART B4: ground truth - twisted INCOMPLETE-WINDOW sums, N=18, witness germ")
f0 = np.exp((2j * np.pi / n) * ph0.astype(np.float64))
xarr = np.arange(n, dtype=np.int64)


def window_stats(h):
    g = f0 * np.exp((2j * np.pi / n) * ((h % n) * xarr % n))
    Cs = np.concatenate([[0], np.cumsum(g)])
    out = {}
    for LL in (1 << 9, 1 << 12, 1 << 15, 1 << 17):
        d = np.abs(Cs[LL:] - Cs[:-LL])
        out[LL] = d.max()
    P = np.column_stack([Cs.real, Cs.imag])
    P = P[np.lexsort((P[:, 1], P[:, 0]))]

    def cross2(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

    def half(Pts):
        hll = []
        for p in Pts:
            while len(hll) >= 2 and cross2(hll[-2], hll[-1], p) <= 0:
                hll.pop()
            hll.append(p)
        return hll
    hull = np.array(half(P)[:-1] + half(P[::-1])[:-1])
    D = 0.0
    for i in range(len(hull)):
        D = max(D, float(np.max(np.hypot(*(hull - hull[i]).T))))
    out['diam'] = D
    return out


tests = [("h=0 (actual untwisted window object)", 0),
         ("h=+248 (Airy twist, sign A)", 248),
         ("h=-248 (Airy twist, sign B)", (-248) % n),
         ("h=-248+2^15 (cusp class, off core)", (-248 + (1 << 15)) % n),
         ("h=8 (deep class)", 8),
         ("h=2 (v2=1)", 2),
         ("h=1 (odd)", 1),
         ("h random cusp-class", int(8 * (2 * int(rng2.integers(1, 1 << 14)) + 1)) % n)]
report(f"  targets: sqrt 2^((N+rho)/2) = {2**9.5:.0f};  diagonal 2^((2N+rho)/3) = {2**(37/3):.0f}")
for lab, h in tests:
    st = window_stats(h)
    report(f"  {lab:40s} L=2^9:{st[512]:7.1f}  2^12:{st[4096]:7.1f}  2^15:{st[32768]:8.1f}  "
           f"2^17:{st[131072]:8.1f}  diam:{st['diam']:8.1f} ({st['diam']/2**9.5:.2f}x sqrt)")

report("=" * 78)
report("DONE")
