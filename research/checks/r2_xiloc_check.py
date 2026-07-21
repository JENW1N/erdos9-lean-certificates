# r2_xiloc_check.py — fresh exhaustive verifier for the R2 valuation law
# (FABLE_R2_XILOC_LAW.md). Exact integer arithmetic; no code shared with f3_cusp*.py.
import random, sys
from fractions import Fraction

INF = 10**9

def v2(n):
    if n == 0:
        return INF
    return (n & -n).bit_length() - 1

def make_germ(A, Ap, v):
    assert A % 2 == 1 and Ap % 2 == 1
    d = Ap - A
    rho = v2(d); delta = d >> rho
    assert v2(v) == rho + 1, (v2(v), rho)
    eta = v >> (rho + 1)
    assert eta % 2 == 1
    return dict(A=A, Ap=Ap, v=v, d=d, rho=rho, delta=delta, eta=eta)

GERMS = [
    make_germ(243, 245, 4),        # witness, rho=1, delta=1, eta=1
    make_germ(6829, 6887, 28),     # P2 germ,  rho=1, delta=29, eta=7
    make_germ(101, 113, 24),       # rho=2, delta=3, eta=3
    make_germ(15, 55, 16),         # rho=3, delta=5, eta=1
    make_germ(7, 55, 160),         # rho=4, delta=3, eta=5
    make_germ(9, 41, 448),         # rho=5, delta=1, eta=7
    make_germ(3, 195, 384),        # rho=6, delta=3, eta=3
]

def numerator(g, x):
    A, Ap, d, v = g['A'], g['Ap'], g['d'], g['v']
    return (-d*x*x - 4*d*x**3 + 2*Ap*x*v + (8*Ap - 4*A)*x*x*v
            - Ap*v*v - 4*Ap*x*v*v)

def numerator_direct(g, x):
    # N = A x^2 (1+4(x-v)) - A' (x-v)^2 (1+4x)  [pre-expansion form]
    A, Ap, v = g['A'], g['Ap'], g['v']
    y = x - v
    return A*x*x*(1 + 4*y) - Ap*y*y*(1 + 4*x)

# ---------- Lemma 1: rational identity, exact Fractions, random tuples ----------
def check_lemma1(trials=300):
    rng = random.Random(20260720)
    for _ in range(trials):
        A = 2*rng.randrange(1, 1 << 20) + 1
        rho = rng.randrange(1, 7)
        delta = 2*rng.randrange(0, 1 << 10) + 1
        Ap = A + (delta << rho)
        eta = 2*rng.randrange(0, 1 << 10) + 1
        v = eta << (rho + 1)
        x = rng.randrange(-(1 << 22), 1 << 22)
        if (1 + 4*x) == 0 or (1 + 4*(x - v)) == 0:
            continue
        lhs = Fraction(A*x*x, 1 + 4*x) - Fraction(Ap*(x - v)**2, 1 + 4*(x - v))
        g = dict(A=A, Ap=Ap, d=Ap - A, v=v)
        rhs = Fraction(numerator(g, x), (1 + 4*x)*(1 + 4*(x - v)))
        assert lhs == rhs, (A, Ap, v, x)
        assert numerator(g, x) == numerator_direct(g, x)
    print(f"Lemma 1 identity: PASS ({trials} random tuples, exact Fractions)")

# ---------- 2-adic evaluation of A H'(x) - A' H'(x-v) mod 2^K (independent) ----
K = 48
MOD = 1 << K
def xi_loc_padic(g, x):
    A, Ap, v = g['A'], g['Ap'], g['v']
    t1 = (A * x % MOD) * x % MOD * pow((1 + 4*x) % MOD, -1, MOD) % MOD
    y = (x - v) % MOD
    t2 = (Ap * y % MOD) * y % MOD * pow((1 + 4*y) % MOD, -1, MOD) % MOD
    return (t1 - t2) % MOD

def check_padic(sample=4096):
    rng = random.Random(7)
    for g in GERMS:
        for _ in range(sample):
            x = rng.randrange(0, 1 << 20)
            xi = xi_loc_padic(g, x)
            D = ((1 + 4*x) * (1 + 4*(x - g['v']))) % MOD
            assert xi == numerator(g, x) * pow(D, -1, MOD) % MOD, (g, x)
    print(f"2-adic closed-form vs numerator/denominator mod 2^{K}: PASS "
          f"({sample} centers x {len(GERMS)} germs)")

# ---------- the law (theorem statement, incl. refinements) ----------
def predicted(g, x):
    """Return ('exact', m) or ('lb', m) exactly as stated in the theorem."""
    rho, delta, eta, Ap = g['rho'], g['delta'], g['eta'], g['Ap']
    if x == 0:
        return ('exact', 2*rho + 2)
    e = v2(x)
    if e == 0:
        return ('exact', rho)
    if e == 1:
        return ('exact', rho + 2)
    if e == 2:
        if rho == 1:
            return ('exact', rho + 3)
        if rho == 2:
            return ('exact', rho + 4)
        x2 = x >> 2
        s = v2(Ap*eta - delta*x2)          # >= 1, both factors odd
        a, b, c = rho + 4 + s, 2*rho + 2, rho + 7
        m = min(a, b, c)
        mult = [a, b, c].count(m)
        if mult % 2 == 1:
            return ('exact', m)
        # exceptional stratum E2: first-cascade refinement (Prop 5.2)
        if rho in (3, 4) and s == rho - 2:
            # tie C1~T5 at 2rho+2: merged unit x2*gg - Ap*eta^2, gg=(Ap eta-delta x2)/2^s
            gg = (Ap*eta - delta*x2) >> s
            t2 = v2(x2*gg - Ap*eta*eta)
            cap = rho + 7                   # next level (rho=3: 10; rho=4: 11)
            val = 2*rho + 2 + t2
            if val < cap:
                return ('exact', val)
            if val == cap:
                return ('lb', cap + 1)
            return ('exact', cap)
        return ('lb', m + 1)
    # e >= 3
    if e < rho:
        return ('exact', rho + e + 2)
    if e > rho:
        return ('exact', 2*rho + 2)
    # e == rho >= 3  (tie stratum)
    xe = x >> e
    w = v2(xe - eta)                        # >= 1, both odd
    if w != rho - 2:
        return ('exact', min(2*rho + 2 + w, 3*rho))
    # exceptional stratum E_rho: first-cascade refinement (Prop 5.1)
    z = (xe - eta) >> (rho - 2)
    t = v2(Ap*eta*z - delta*xe*xe)
    if t <= 2:
        return ('exact', 3*rho + t)
    if t >= 4:
        return ('exact', 3*rho + 3)
    return ('lb', 3*rho + 4)

def check_law(nbits=20):
    N = 1 << nbits
    stats = []
    for g in GERMS:
        rho = g['rho']
        fails = 0
        exc = 0
        tau_bad = 0
        classes = set()
        tau_pred = (-g['delta']) % 4 if rho == 1 else (2 - g['delta']) % 4
        for x in range(N):
            n = numerator(g, x)
            val = v2(n)
            kind, m = predicted(g, x)
            if kind == 'exact':
                if val != m:
                    fails += 1
                    if fails < 6:
                        print("FAIL", g['A'], g['Ap'], g['v'], "x0=", x,
                              "e=", v2(x) if x else 'inf', "got", val, "pred", kind, m)
            else:
                exc += 1
                if val < m:
                    fails += 1
                    if fails < 6:
                        print("FAIL-LB", g['A'], g['Ap'], g['v'], "x0=", x,
                              "got", val, "lb", m)
            if x != 0:
                classes.add(min(val - rho, 99))
            # Corollary C3: tau_loc mod 4 on e=1 centers
            if x % 4 == 2:
                D = (1 + 4*x) * (1 + 4*(x - g['v']))
                # tau_loc = (n / 2^{rho+2}) * D^{-1}; mod 4
                u = (n >> (rho + 2)) % 16
                tau = u * pow(D % 16, -1, 16) % 4
                if tau != tau_pred:
                    tau_bad += 1
        stats.append((g, fails, exc, tau_bad, sorted(classes)))
        print(f"germ (A={g['A']}, A'={g['Ap']}, v={g['v']}, rho={rho}, "
              f"delta={g['delta']}, eta={g['eta']}): centers=2^{nbits}, "
              f"law failures={fails}, exceptional-stratum centers={exc}, "
              f"tau-mod-4 mismatches={tau_bad}, "
              f"image classes v2-rho = {sorted(classes)}")
    total = sum(f for _, f, _, _, _ in stats) + sum(t for _, _, _, t, _ in stats)
    print("TOTAL failures:", total)
    return total

if __name__ == "__main__":
    check_lemma1()
    check_padic()
    total = check_law(20)
    sys.exit(0 if total == 0 else 1)
