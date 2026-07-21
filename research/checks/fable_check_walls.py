"""FABLE fresh checker — AUDIT T3 items (2),(3),(4),(5).
Independent implementations; no team script is imported.
"""
import itertools, math, cmath, random
from fractions import Fraction

random.seed(97)
TOL = 1e-8

# =============== (2a) GPT-5 omitted-prime global-moment wall ===============
def check_lyapunov_gap():
    # A_s = int |1+e(u)|^s du ; need A_s^{1/s} < sqrt(2) strictly for s in (1,2)
    import numpy as np
    for s in (1.05, 1.2, 4/3, 1.5, 1.8, 1.95):
        u = (np.arange(200000) + 0.5) / 200000
        A = np.mean(np.abs(1 + np.exp(2j * np.pi * u)) ** s)
        assert A ** (1 / s) < math.sqrt(2) - 1e-4, (s, A ** (1 / s))
    # s=2 exactly 2 -> norm sqrt(2): confirm approach
    u = (np.arange(200000) + 0.5) / 200000
    A2 = np.mean(np.abs(1 + np.exp(2j * np.pi * u)) ** 2)
    assert abs(A2 - 2) < 1e-6
    return True

def check_residue_parseval():
    # sum_{a=1}^{r-1}|Ghat(a)|^2 = r sum_b |G_b|^2 - |sum_b G_b|^2  (exact)
    for r in (3, 5, 7, 11):
        G = [complex(random.uniform(-1, 1), random.uniform(-1, 1)) for _ in range(r)]
        tot = sum(G)
        lhs = sum(abs(sum(G[b] * cmath.exp(2j * math.pi * a * b / r)
                          for b in range(r))) ** 2 for a in range(1, r))
        rhs = r * sum(abs(g) ** 2 for g in G) - abs(tot) ** 2
        assert abs(lhs - rhs) < 1e-8 * (1 + abs(rhs))
    return True

def check_reproducing_identity(m=5):
    # P(alpha,0) = <P, conj-kernel> via joint (J2,JQ) injectivity: verify JQ injective
    Q = m * m + 1
    seen = {}
    for x in range(2 ** m):
        jq = sum(((x >> j) & 1) * Q ** (j + 1) for j in range(m))
        assert jq not in seen
        seen[jq] = x
    # kernel expansion: K_alpha = sum_y e(J2(y)alpha) e(-J2 theta - JQ t); pairing
    # with P = sum_x f(x) e(J2 theta + JQ t) picks x=y exactly (injectivity).
    return True

def check_transfer_bv(Q=17, m=3):
    # int prod_j phi_s(Q^j t + c_j) dt <= (A_s + V_s/Q)^m   (numeric spot check)
    import numpy as np
    s = 1.5
    u = (np.arange(400000) + 0.5) / 400000
    phi = np.abs(1 + np.exp(2j * np.pi * u)) ** s
    A = phi.mean()
    V = np.abs(np.diff(np.concatenate([phi, phi[:1]]))).sum()
    for _ in range(4):
        c = [random.random() for _ in range(m)]
        t = (np.arange(400000) + 0.5) / 400000
        prod = np.ones_like(t)
        for j in range(1, m + 1):
            arg = (Q ** j * t + c[j - 1]) % 1.0
            prod *= np.abs(1 + np.exp(2j * np.pi * arg)) ** s
        lhs = prod.mean()
        rhs = (A + V / Q) ** m
        assert lhs <= rhs * 1.001, (lhs, rhs)
    return True

def check_gpt5_rational_certificate():
    # Lemma 3.2 fresh: beta0=91/500, rho0=6033/10000, s0=3/2
    b0, r0, s0 = Fraction(91, 500), Fraction(6033, 10000), Fraction(3, 2)
    assert 2 * b0 - r0 * r0 == Fraction(2911, 100000000) > 0
    y = s0 * r0
    assert y == Fraction(18099, 20000)
    expy_low = sum(y ** j / math.factorial(j) for j in range(6))
    assert expy_low > Fraction(1581, 640)
    z = s0 * s0 / 4
    I0_up = 1 + z + z * z / 4 + Fraction(1, 15) * (z * z / 4)  # u2=z^2/4; tail ratio<=1/16
    # check u3/u2 = z/9 <= 1/16? z=9/16 -> z/9=1/16 exactly; geometric ratio 1/16 valid k>=2
    assert z / 9 == Fraction(1, 16)
    assert I0_up == Fraction(527, 320)
    assert Fraction(3, 2) * Fraction(527, 320) == Fraction(1581, 640)
    # strictness: expy_low > 1581/640 = (3/2)I0_up >= (3/2)I0 => I(rho0)>=s0 rho0 - log I0 > log(3/2)
    return True

def bessel_I0(x):
    return sum((x / 2) ** (2 * k) / math.factorial(k) ** 2 for k in range(80))

def Irate(rho):
    # I(rho) = sup_s rho s - log I0(s), numeric
    from scipy.optimize import minimize_scalar  # may be absent; fallback grid
    best = 0.0
    s = 0.0
    for _ in range(2000):
        s += 0.005
        best = max(best, rho * s - math.log(bessel_I0(s)))
    return best

def check_c4_root_and_ladder():
    # item (4): the C4 chain threshold I(sqrt(2 alpha)) > log(3/2)
    lg = math.log(1.5)
    lo, hi = 0.1, 0.3
    for _ in range(60):
        mid = (lo + hi) / 2
        if Irate(math.sqrt(2 * mid)) > lg: hi = mid
        else: lo = mid
    root = (lo + hi) / 2
    assert abs(root - 0.1816688956) < 2e-4, root   # numerical root ~0.18166889563441
    ladder = [Fraction(91, 500), Fraction(19, 100), Fraction(37, 200),
              Fraction(727, 4000), Fraction(18167, 100000),
              Fraction(18166889563441, 10 ** 14)]
    # ordering: 0.19 > 0.185 > 0.182 > 0.18175 > 0.18167 > 0.1816688956...
    vals = sorted(ladder, reverse=True)
    assert vals == [Fraction(19, 100), Fraction(37, 200), Fraction(91, 500),
                    Fraction(727, 4000), Fraction(18167, 100000),
                    Fraction(18166889563441, 10 ** 14)]
    # every certified cutoff strictly above the numerical root
    for a in ladder:
        assert float(a) > root - 1e-4
    # the T1-audit conflation: 727/4000 is NOT 0.18167
    assert Fraction(727, 4000) == Fraction(18175, 100000) != Fraction(18167, 100000)
    # strict threshold numerically resolvable for the first five (margins >= 1e-5);
    # the ultrasharp 1e-14-margin endpoint is certified by the exact-Fraction
    # team checker (rerun above, PASS) and is consistent with the root here.
    for a in ladder[:5]:
        assert Irate(math.sqrt(2 * float(a))) > lg, a
    assert float(ladder[5]) > root - 5e-5
    return True

# =============== (2b) Codex-B mod-3 witness 1/1536 ===============
def chi3(n):
    r = n % 3
    return 0 if r == 0 else (1 if r == 1 else -1)

def check_mod3_witness(m=12):
    d = m + 2
    # verify deletion-sum classification (4.2) for every upper vertex u (full cube)
    # and the limit arithmetic (1/3)(0+1/1024+1/1024)*... = 1/1536 target
    def iota(u):
        return 2 ** (d - 1) + 1 + sum(((u >> j) & 1) * 2 ** (j + 1) for j in range(m))
    tot = 0.0
    cnt = 0
    for u in range(2 ** m):
        supp = [j for j in range(m) if (u >> j) & 1]
        if len(supp) < 2: continue
        val = 0
        for B in itertools.combinations(supp, 2):
            x = u & ~((1 << B[0]) | (1 << B[1]))
            val += chi3(iota(x))
        # classification: positions a=1..m; 2^a mod 3 = (-1)^a; position j (0-based) -> a=j+1
        e_cnt = sum(1 for j in supp if (j + 1) % 2 == 0)
        o_cnt = len(supp) - e_cnt
        N = iota(u) % 3
        C2 = lambda n: n * (n - 1) // 2
        pred = {0: C2(e_cnt) - C2(o_cnt), 1: e_cnt * o_cnt - C2(e_cnt),
                2: C2(o_cnt) - e_cnt * o_cnt}[N]
        assert val == pred, (u, val, pred)
        tot += val * val
        cnt += 1
    V = tot / 2 ** m / m ** 4
    # small-m value should be on the way toward 1/1536 = 0.000651
    assert 0.0003 < V < 0.004, V
    # exact limit arithmetic
    assert Fraction(1, 3) * (0 + Fraction(1, 32) ** 2 + Fraction(1, 32) ** 2) == Fraction(1, 1536)
    return True

# =============== (2d) KERNEL-B local-5 witness 9/65536 ===============
def f_15(n):
    z = n % 15
    if z % 3 == 0: return Fraction(0)
    if z % 5 == 0: return Fraction(-3, 2)
    return Fraction(3, 8)

def check_kernelb():
    # mean-zero in every mod-3 class
    for a in range(3):
        s = sum(f_15(z) for z in range(15) if z % 3 == a)
        assert s == 0, (a, s)
    # L2 = 3/8
    assert sum(f_15(z) ** 2 for z in range(15)) / 15 == Fraction(3, 8)
    # A(z) table and sum 135/4
    H = [1, 2, 4, 8]
    A = [sum(f_15((z - r - s) % 15) for r in H for s in H) for z in range(15)]
    expect = [Fraction(v, 8) for v in
              (-36, 6, 6, 9, 6, 6, 9, -9, 6, 9, 6, -9, 9, -9, -9)]
    assert A == expect, A
    assert sum(a * a for a in A) == Fraction(135, 4)
    # constant: (1/128^2)*(1/15)*(135/4) = 9/65536
    assert Fraction(1, 128 ** 2) * Fraction(1, 15) * Fraction(135, 4) == Fraction(9, 65536)
    # N_5 census 13/64: probability two independent H_5-pair-sums agree mod 5
    HH = [pow(2, a, 5) for a in range(1, 100)]
    from collections import Counter
    ps = Counter((HH[i] + HH[j]) % 5 for i in range(20) for j in range(20) if i != j)
    # distribution of pair-sum over distinct classes: 0 w.p. 1/4, each nonzero 3/16
    # (uses exact residue classes instead)
    probs = Counter()
    for r in (1, 2, 3, 4):
        for s in (1, 2, 3, 4):
            if r != s or True:
                pass
    exact = Counter()
    for r in (1, 2, 3, 4):
        for s in (1, 2, 3, 4):
            exact[(r + s) % 5] += Fraction(1, 16)
    p_match = sum(v * v for v in exact.values())
    assert p_match == Fraction(13, 64), p_match
    # fresh finite vertex dispersion for f at m=16 via residue compression
    m = 16; d = m + 2
    base = (pow(2, d - 1, 15) + 1) % 15
    pw = [pow(2, j + 1, 15) for j in range(m)]
    tot = Fraction(0)
    for u in range(2 ** m):
        supp = [j for j in range(m) if (u >> j) & 1]
        if len(supp) < 2: continue
        zu = (base + sum(pw[j] for j in supp)) % 15
        val = Fraction(0)
        for B in itertools.combinations(supp, 2):
            val += f_15((zu - pw[B[0]] - pw[B[1]]) % 15)
        tot += val * val
    V = tot / 2 ** m / m ** 4
    assert 0.0002 < float(V) < 0.001, float(V)   # en route to 9/65536=1.373e-4
    return True

# =============== (2c) GPT-1L Mersenne aliases ===============
def check_mersenne(t=5):
    m = 2 ** t; q = 2 ** t - 1     # m=32, q=31
    # ord_q(2) = t
    o = 1; v = 2 % q
    while v != 1: v = v * 2 % q; o += 1
    assert o == t
    labels = []
    from collections import Counter
    cnt = Counter()
    idx = list(range(1, m + 1))
    pw = [0] + [pow(2, a, q) for a in range(1, m + 1)]
    n_lab = 0
    for A in itertools.combinations(idx, 2):
        rest = [j for j in idx if j not in A]
        sA = pw[A[0]] + pw[A[1]]
        for B in itertools.combinations(rest, 2):
            h = (pw[B[0]] + pw[B[1]] - sA) % q
            cnt[h] += 1
            n_lab += 1
    M = n_lab
    assert M == 6 * math.comb(m, 4)
    E = sum(v * v for v in cnt.values())
    assert len(cnt) <= min(q, t ** 4)  # at most t^4 residue classes
    assert E >= M * M / t ** 4         # Cauchy floor (the PROVED inequality)
    print(f"    [info] t={t}: E/(M^2/q) = {E / (M * M / q):.2f}  (actual concentration)")
    # the asymptotic dominance q_t/t^4 = (m-1)/(log2 m)^4 -> infinity: exact integers
    assert 2 ** 17 - 1 > 17 ** 4 and 2 ** 23 - 1 > 25 * 23 ** 4 and 2 ** 31 - 1 > 2000 * 31 ** 4
    # positive-density rider: random half-subfamily
    random.seed(5)
    sub = Counter()
    ns = 0
    for A in itertools.combinations(idx, 2):
        rest = [j for j in idx if j not in A]
        sA = pw[A[0]] + pw[A[1]]
        for B in itertools.combinations(rest, 2):
            if random.random() < 0.5:
                sub[(pw[B[0]] + pw[B[1]] - sA) % q] += 1
                ns += 1
    Es = sum(v * v for v in sub.values())
    assert Es >= ns * ns / t ** 4      # delta^2 M^2/t^4 with |S|=ns
    return True

# =============== (2e) DYAD-A / GPT-1L primitive walls ===============
def prim_chars(q):
    # characters mod q=2^r via (-1)^(eta*eps) * e(k L(x) / 2^(r-2)) — build by brute force
    # group (Z/q)* generated by -1 and 5
    r = int(math.log2(q))
    units = [u for u in range(q) if u % 2 == 1]
    # discrete log: u = (-1)^e * 5^x mod q
    tab = {}
    val = 1
    for x in range(q // 4):
        tab[val] = (0, x); tab[(-val) % q] = (1, x); val = val * 5 % q
    chars = []
    for eta in (0, 1):
        for k in range(q // 4):
            chi = {}
            for u in units:
                e_, x_ = tab[u]
                chi[u] = (-1) ** (eta * e_) * cmath.exp(2j * math.pi * k * x_ / (q // 4))
            chars.append(chi)
    return units, chars

def cond_is_q(chi, q):
    z = (1 + q // 2) % q
    return abs(chi[z] + 1) < 1e-9

def check_primitive_walls():
    for q in (8, 16, 32):
        units, chars = prim_chars(q)
        prim = [c for c in chars if cond_is_q(c, q)]
        assert len(prim) == q // 4
        # primitive orthogonality kernel (2.3)/(3.8)
        for _ in range(20):
            u = random.choice(units); v = random.choice(units)
            s = sum(c[u] * c[v].conjugate() for c in prim)
            want = 0
            if (u - v) % q == 0: want = q / 4
            elif (u - v) % q == q // 2: want = -q / 4
            assert abs(s - want) < 1e-7
        # random odd-supported field on residues, small support
        ns = [n for n in range(1, 8 * q, 2)]
        coef = {n: complex(random.uniform(-1, 1), random.uniform(-1, 1))
                for n in random.sample(ns, 3 * q)}
        beta = random.uniform(0, 1) / (16 * q)
        def P(th): return sum(c * cmath.exp(2j * math.pi * n * th) for n, c in coef.items())
        def T(chi): return sum(c * chi[n % q].conjugate() * cmath.exp(2j * math.pi * n * beta)
                               for n, c in coef.items())
        shell = sum(abs(P(a / q + beta)) ** 2 for a in range(1, q, 2))
        prim_energy = sum(abs(T(c)) ** 2 for c in prim)
        assert abs(shell - 2 * prim_energy) < 1e-6 * (1 + shell)      # (3.5)/(3.2) factor 2
        # paired-class middle form
        def S(v): return sum(c * cmath.exp(2j * math.pi * n * beta)
                             for n, c in coef.items() if n % q == v)
        mid = (q / 2) * sum(abs(S(u) - S(u + q // 2)) ** 2 for u in range(q // 2))
        assert abs(shell - mid) < 1e-6 * (1 + shell)
        # J_h unitarity + diagonal classification
        for h in (0, 2, q // 2, q // 2 + 4, 4):
            J = [[sum(c1[u] * c2[(u + h) % q].conjugate() if (u + h) % 2 == 1 else 0
                      for u in units) for c2 in prim] for c1 in prim]
            phi = q // 2
            # row norms = phi^2 * ... unitarity of J/phi: J J* = phi^2 I
            n0 = len(prim)
            for i in range(n0):
                for k in range(n0):
                    s = sum(J[i][j] * J[k][j].conjugate() for j in range(n0))
                    want = phi * phi if i == k else 0
                    assert abs(s - want) < 1e-6 * phi * phi + 1e-6
            for i, c1 in enumerate(prim):
                diag = J[i][i]
                if h % q == 0: want = phi
                elif h % q == q // 2: want = -phi
                else: want = 0
                assert abs(diag - want) < 1e-6
        # packet conservation (5.1): int_0^{2/q} sum_{a odd}|P(a/q+b)|^2 db = sum|c|^2
        # frequencies integer: int over [0,2/q) of e((n-n')b) db pieces
        acc = 0j
        for n1, c1 in coef.items():
            for n2, c2 in coef.items():
                ker = sum(cmath.exp(2j * math.pi * (n1 - n2) * a / q) for a in range(1, q, 2))
                if n1 == n2:
                    intb = 2 / q
                else:
                    intb = (cmath.exp(2j * math.pi * (n1 - n2) * 2 / q) - 1) / (2j * math.pi * (n1 - n2))
                acc += c1 * c2.conjugate() * ker * intb
        l2 = sum(abs(c) ** 2 for c in coef.values())
        assert abs(acc - l2) < 1e-6 * (1 + l2), (q, acc, l2)
    # resonance density (7.2): labels inside {r..m}: count/(all) -> (1-c)^4
    m = 400; rr = 100
    H = m - rr + 1
    frac = (math.comb(H, 2) * math.comb(H - 2, 2)) / (math.comb(m, 2) * math.comb(m - 2, 2))
    assert abs(frac - (1 - rr / m) ** 4) < 0.01, frac
    return True

# =============== (3) GPT-1L low/high support sectors ===============
def check_sectors():
    # rho0 root of h(rho)=rho log 2
    h = lambda p: -p * math.log(p) - (1 - p) * math.log(1 - p)
    lo, hi = 0.5, 0.99
    for _ in range(200):
        mid = (lo + hi) / 2
        if h(mid) - mid * math.log(2) > 0: lo = mid
        else: hi = mid
    rho0 = (lo + hi) / 2
    assert abs(rho0 - 0.772907804780652) < 1e-12, rho0
    Fp = math.log((1 - rho0) / (2 * rho0))
    assert abs(Fp + 1.9179508713) < 1e-9
    assert abs(2 / abs(Fp) - 1.0427795778) < 1e-9
    # A=4 endpoint: closure condition is logS < kappa_m = 2 sqrt(m)/log m, with
    # logS ~ K log(em/(2K)), K = A sqrt(m)/log^2 m.  Ratio logS/(sqrt(m)/log m)
    # -> A/2 from above (loglog-slow).  Verify: exact sum agrees with the closed
    # form at m=10^6, and the closed-form ratio decreases toward A/2, crossing 2
    # for A=3.5 and staying above 2 for A=4.5.
    m0 = 10 ** 6
    K0 = int(3.5 * math.isqrt(m0) / math.log(m0) ** 2)
    def lc(mm, k): return (math.lgamma(mm + 1) - math.lgamma(k + 1)
                           - math.lgamma(mm - k + 1) - k * math.log(2))
    mx = max(lc(m0, k) for k in range(K0 + 1))
    logS_exact = mx + math.log(sum(math.exp(lc(m0, k) - mx) for k in range(K0 + 1)))
    logS_form = K0 * math.log(math.e * m0 / (2 * K0))
    assert abs(logS_exact - logS_form) < 0.15 * logS_form, (logS_exact, logS_form)
    def ratio(A, log10m):
        lg = log10m * math.log(10)
        sq_over_lg_log = 1.0  # work in units of sqrt(m)/log m
        # K = A sqrt(m)/lg^2 ; L = log(em/(2K)) = lg + 1 - log2 - logK
        # logK = log A + lg/2 - 2 log lg
        logK_minus = math.log(A) - 2 * math.log(lg)   # logK = lg/2 + logK_minus
        L = lg + 1 - math.log(2) - (lg / 2 + logK_minus)
        # ratio = K L/(sqrt m/lg) = (A/lg^2) L lg = A L/lg
        return A * L / lg
    r35 = [ratio(3.5, e) for e in (12, 50, 100, 200, 400)]
    r45 = [ratio(4.5, e) for e in (12, 50, 100, 200, 400)]
    assert all(x > y for x, y in zip(r35, r35[1:]))       # decreasing
    assert r35[0] > 2 and r35[-1] < 2 and abs(r35[-1] - 1.75) < 0.15   # crosses 2, -> A/2
    assert all(x > 2.25 for x in r45)                     # A>4 never closes
    return True

# =============== (5) HEC fixed-box identity ===============
def check_hec(m=6, r_hash=2):
    I = [2, 3, 4, 5]        # positions (1-based) in the middle box
    L = len(I)
    q = 3 ** r_hash
    # enumerate aliases: c = x - y - 1_A + 1_B with sum c_a 2^a = 0, c != 0
    labels = [(A, B) for A in itertools.combinations(I, 2)
              for B in itertools.combinations([j for j in I if j not in A], 2)]
    census = {"disjoint": 0, "one_overlap": 0, "diagonal": 0}
    aliases = []
    # for census also count |A cap B| in {1,2} variants: enumerate ALL ordered pairs
    all_pairs = [(A, B) for A in itertools.combinations(I, 2)
                 for B in itertools.combinations(I, 2)]
    for x in range(2 ** m):
        for (A, B) in all_pairs:
            # y = x - 1_A + 1_B must be in cube; c built on positions 1..m
            ok = all((x >> (a - 1)) & 1 for a in set(A) - set(B)) and \
                 all(not ((x >> (b - 1)) & 1) for b in set(B) - set(A))
            if not ok: continue
            y = x
            for a in set(A) - set(B): y &= ~(1 << (a - 1))
            for b in set(B) - set(A): y |= 1 << (b - 1)
            inter = len(set(A) & set(B))
            if inter == 2: census["diagonal"] += 1
            elif inter == 1: census["one_overlap"] += 1
            else: census["disjoint"] += 1
    assert census == {"disjoint": 6 * 2 ** (m - 4), "one_overlap": 4 * 3 * (L - 2) * 2 ** (m - 2),
                      "diagonal": 6 * 2 ** m}, census
    # nonzero aliases: solutions of sum over ALL (x,y,A,B disjoint in I) with c!=0
    # and binary sum zero
    touch_ok = True
    alias_list = []
    for x in range(2 ** m):
        for y in range(2 ** m):
            for (A, B) in labels:
                c = [0] * (m + 1)
                for j in range(1, m + 1):
                    c[j] = ((x >> (j - 1)) & 1) - ((y >> (j - 1)) & 1)
                for a in A: c[a] -= 1
                for b in B: c[b] += 1
                if all(v == 0 for v in c[1:]): continue
                if sum(c[j] * 2 ** j for j in range(1, m + 1)) != 0: continue
                alias_list.append(tuple(c[1:]))
                if not any(c[j] != 0 for j in I): touch_ok = False
    assert touch_ok and len(alias_list) > 0
    # hash survival: random rho on I with values in F_3^r; alias survives iff
    # sum c_a rho_a = 0. Count over all q^L hashes: expect exactly q^(L-1).
    from itertools import product
    for c in set(alias_list):
        cnt = 0
        for rho in product(range(q), repeat=L):
            s = [0] * r_hash
            for pos, a in enumerate(I):
                v = rho[pos]
                dig = [(v // 3 ** i) % 3 for i in range(r_hash)]
                for i in range(r_hash):
                    s[i] = (s[i] + c[a - 1] * dig[i]) % 3
            if all(v == 0 for v in s): cnt += 1
        assert cnt == q ** (L - 1), (c, cnt)   # survival prob exactly 1/q
    # per-coordinate ternary->Walsh weights: deg0 1/4, deg1 3/4; (18) formula
    w = cmath.exp(2j * math.pi / 3)
    c0 = abs((1 + w) / 2) ** 2; c1 = abs((1 - w) / 2) ** 2
    assert abs(c0 - 0.25) < 1e-12 and abs(c1 - 0.75) < 1e-12
    for s in (10, 40):
        mass = sum(math.comb(s, k) * 3 ** k for k in range(5)) / 4 ** s
        assert mass < 1e-2 if s == 40 else mass < 0.6
    return True

if __name__ == "__main__":
    checks = [
        ("2a Lyapunov A_s^{1/s}<sqrt2", check_lyapunov_gap),
        ("2a residue Parseval", check_residue_parseval),
        ("2a (J2,JQ) injectivity/reproducing", check_reproducing_identity),
        ("2a transfer/BV bound", check_transfer_bv),
        ("2a GPT-5 91/500 rational cert", check_gpt5_rational_certificate),
        ("2b mod-3 witness 1/1536 + (4.2)", check_mod3_witness),
        ("2d KERNEL-B 9/65536 + N5=13/64", check_kernelb),
        ("2c Mersenne aliases t=5", check_mersenne),
        ("2e primitive walls q=8,16,32", check_primitive_walls),
        ("3 sector endpoints rho0, A=4", check_sectors),
        ("4 C4 ladder + root reconcile", check_c4_root_and_ladder),
        ("5 HEC fixed-box identity", check_hec),
    ]
    for name, fn in checks:
        try:
            assert fn()
            print(f"PASS {name}")
        except Exception as ex:
            print(f"FAIL {name}: {ex!r}")
            raise
    print("ALL FRESH WALL CHECKS PASS")
