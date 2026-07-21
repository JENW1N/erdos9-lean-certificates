"""Independent verification of FABLE_TKCOMP_ATTEMPT Theorem F.
Fresh instrument: 2-adic log via guarded-precision integer series (no code
shared with tkcomp_pair_probe.py / tkcomp_frame_check.py). Direct summation
only, no FFT. Checks:
  (0) ell additivity: ell(xy) = ell(x)+ell(y) mod 2^n  (exhaustive pairs, sampled)
  (i) K_A(m): |K|=1 odd m, 0 even m; K_A(m) = kappa_A * psi_A(m), |kappa|=1
  (iii) C_{A,B}(w): support exactly v2(w)=delta, |C| = 2^((n+delta)/2)
  (iv) C_{A,A}(w) = (Q/2)(1_{w=0} - 1_{w=Q/2})
Also cross-checks C via the branch-free x-sum on even w: y = x/(1-wx).
"""
import cmath, math, random
random.seed(20260720)

def ell(x, n):
    """dyadic Postnikov log: log2(sign(x)*x) mod 2^n, sign*x = 1 mod 4."""
    Q = 1 << n
    x %= Q
    assert x & 1
    u = x if x % 4 == 1 else (-x) % Q          # ς_x x mod Q, ≡ 1 mod 4
    GUARD = 2 * n + 12
    BIG = 1 << GUARD
    t = (u - 1) % BIG                           # u = 1 + t, 4 | t
    # log(1+t) = sum_{k>=1} (-1)^{k+1} t^k / k, v2(t^k/k) >= 2k - v2(k)
    total = 0
    tk = 1
    k = 1
    while 2 * k - k.bit_length() <= n + 2:      # crude but safe cutoff below
        tk = (tk * t) % BIG
        if tk == 0 and k > 1:
            pass
        a = (k & -k).bit_length() - 1           # v2(k)
        m_odd = k >> a
        # residue tk is divisible by 2^min(2k,GUARD); divide by 2^a exactly
        assert tk % (1 << a) == 0
        term = (tk >> a) * pow(m_odd, -1, BIG) % BIG
        total = (total + term) if k % 2 == 1 else (total - term)
        k += 1
        if 2 * k > GUARD:  # all further terms vanish mod BIG
            break
    return total % Q

def check_additivity(n, trials=4000):
    Q = 1 << n
    bad = 0
    for _ in range(trials):
        x = random.randrange(1, Q, 2); y = random.randrange(1, Q, 2)
        if (ell(x, n) + ell(y, n)) % Q != ell(x * y % Q, n):
            bad += 1
    return bad

def frame(n, A):
    """K_A(m) for all m mod Q, direct summation."""
    Q = 1 << n
    e = lambda z: cmath.exp(2j * cmath.pi * z / Q)
    ph = [None] * Q
    inv = [None] * Q
    for x in range(1, Q, 2):
        ph[x] = ell(x, n)
        inv[x] = pow(x, -1, Q)
    K = []
    s = math.sqrt(Q)
    for m in range(Q):
        acc = 0
        for x in range(1, Q, 2):
            acc += e((A * ph[x] + m * inv[x]) % Q)
        K.append(acc / s)
    return K

def v2(x):
    return (x & -x).bit_length() - 1 if x else 10**9

def run(n, pairs):
    Q = 1 << n
    e = lambda z: cmath.exp(2j * cmath.pi * z / Q)
    print(f"n={n}: additivity violations {check_additivity(n)}")
    for (A, B) in pairs:
        d = v2((A - B) % Q)
        KA, KB = frame(n, A), frame(n, B)
        # (i) magnitude law + character identity
        mag_odd = max(abs(abs(KA[m]) - 1) for m in range(1, Q, 2))
        mag_evn = max(abs(KA[m]) for m in range(0, Q, 2))
        kap = KA[1]  # psi_A(1)=1 so kappa = K_A(1)
        chr_dev = max(abs(KA[m] - kap * e(A * ell(m, n) % Q))
                      for m in range(1, Q, 2))
        # (iii)/(iv) completed pair via m-sum
        supp_bad = 0.0; law_dev = 0.0; nsupp = 0
        target = 2 ** ((n + d) / 2) if A != B else 0.0
        for w in range(Q):
            C = sum(KA[m] * KB[m].conjugate() * e((-m * w) % Q)
                    for m in range(1, Q, 2))
            if A == B:
                want = Q / 2 if w == 0 else (-Q / 2 if w == Q // 2 else 0)
                law_dev = max(law_dev, abs(C - want))
            elif v2(w) == d and w != 0:
                nsupp += 1
                law_dev = max(law_dev, abs(abs(C) - target) / target)
            else:
                supp_bad = max(supp_bad, abs(C))
        if A == B:
            print(f"  A=B={A}: |K| dev odd {mag_odd:.2e} even {mag_evn:.2e}; "
                  f"char dev {chr_dev:.2e}; diag-spike dev {law_dev:.2e}")
        else:
            print(f"  A={A} B={B} delta={d}: |K| dev {mag_odd:.2e}/{mag_evn:.2e}; "
                  f"char dev {chr_dev:.2e}; support count {nsupp} "
                  f"(expect c={1<<(n-d)}... minus?) off-support max {supp_bad:.2e}; "
                  f"|C| rel dev on support {law_dev:.2e}")
        # cross-check on a few w via branch-free x-sum (w even, y = x/(1-wx))
        if A != B:
            for w in random.sample([w for w in range(2, Q, 2) if v2(w) == d], 2):
                acc = 0
                for x in range(1, Q, 2):
                    den = (1 - w * x) % Q
                    if den % 2 == 0:
                        continue
                    y = x * pow(den, -1, Q) % Q
                    acc += e((A * ell(x, n) - B * ell(y, n)) % Q)
                Cm = sum(KA[m] * KB[m].conjugate() * e((-m * w) % Q)
                         for m in range(1, Q, 2))
                print(f"    x-sum cross-check w={w}: |xsum-msum| = {abs(acc-Cm):.2e}")

for n in (7, 8):
    Q = 1 << n
    ps = []
    for d in (1, 2, 3):
        while True:
            A = random.randrange(1, Q, 2)
            B = (A + (random.randrange(1, Q >> (d + 1)) * 2 + 1) * (1 << d)) % Q
            if B % 2 == 1 and v2((A - B) % Q) == d:
                ps.append((A, B)); break
    ps.append((ps[0][0], ps[0][0]))  # diagonal
    run(n, ps)
print("done")
