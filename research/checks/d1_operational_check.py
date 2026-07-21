#!/usr/bin/env python3
# d1_operational_check.py -- R3eps OPERATIONAL route: one completed sum, two ways, twist included.
# EXACT arithmetic only: phases as integers mod 2^B (odd inverses), completed sums as exact
# elements of Z[zeta_{2^N}] (integer vectors, zeta^{2^{N-1}} = -1), cancellation via exact
# lambda-adic valuation, lambda = 1 - zeta.  No floats anywhere.
import sys
from fractions import Fraction

# ---------------- exact 2-adic helpers ----------------
def v2(n):
    n = int(n)
    if n == 0:
        return 10**9
    return (n & -n).bit_length() - 1

def inv_mod2(x, B):
    return pow(x % (1 << B), -1, 1 << B)

# ---------------- spec-chart phase (CROSS_D Thm 1 / NU sec.2 kernel) ----------------
# F(x) = (1/s)[L(x) - L(x+sd)] = -sum_{k>=1} (-1)^{k+1} s^{k-1} d^k x^{-k} / k
# term 2-adic valuation (k-1)w + k rho - v2(k); integral since w>=3.
def F_mod(x, s, d, B):
    w = v2(s); rho = v2(d)
    so = s >> w; do = d >> rho          # odd parts
    acc = 0
    k = 1
    M = 1 << B
    while True:
        val = (k - 1) * w + k * rho - v2(k)
        if val >= B:
            break
        ko = k >> v2(k)
        num_odd = pow(so, k - 1, M) * pow(do, k, M) % M
        den = ko * pow(x % M, k, M) % M
        t = (num_odd * inv_mod2(den, B)) % M
        t = (t << val) % M
        if k % 2 == 1:
            acc = (acc - t) % M       # sign = (-1)^k
        else:
            acc = (acc + t) % M
        k += 1
    return acc % M

def Phi_table(A, Ap, vshift, N, s=8, guard=10):
    """Phi(a) mod 2^B for all odd a mod 2^N; returns dict a->Phi and B."""
    d = Ap - A
    B = N + guard
    M = 1 << B
    tab = {}
    for a in range(1, 1 << N, 2):
        f1 = F_mod(a, s, d, B)
        f2 = F_mod(a - vshift, s, d, B)
        tab[a] = (A * f1 - Ap * f2) % M
    return tab, B

def Phip_table(A, Ap, vshift, s, N):
    """Phi'(a) = A m_s(a) - A' m_s(a-v) mod 2^N (integral)."""
    d = Ap - A
    B = N + 6
    M = 1 << B
    out = {}
    for a in range(1, 1 << N, 2):
        m1 = d * inv_mod2(a * (a + s * d), B) % M
        m2 = d * inv_mod2((a - vshift) * (a - vshift + s * d), B) % M
        out[a] = (A * m1 - Ap * m2) % (1 << N)
    return out

# ---------------- exact cyclotomic ring Z[zeta_{2^N}] ----------------
# element = list of ints length H = 2^{N-1}; zeta^H = -1.
def cyc_from_counts(counts, N):
    H = 1 << (N - 1)
    return [counts[i] - counts[i + H] for i in range(H)]

def cyc_is_zero(S):
    return all(c == 0 for c in S)

def lam_val(S, N, cap=None):
    """exact lambda-adic valuation of S in Z[zeta_{2^N}]; returns (v, 'digits' Fraction)."""
    H = 1 << (N - 1)
    if cyc_is_zero(S):
        return None, None                      # exact zero
    S = list(S)
    v = 0
    # strip powers of 2 (2 = unit * lam^H)
    while all(c % 2 == 0 for c in S):
        S = [c // 2 for c in S]
        v += H
    # now finite lambda-valuation < H remains... (divide until coeff-sum odd)
    while True:
        tot = sum(S)
        if tot % 2 == 1:
            break
        # divide by (1 - zeta): T0 = S0 - tot/2 ; T_i = T_{i-1} + S_i
        T = [0] * H
        T[0] = S[0] - tot // 2
        for i in range(1, H):
            T[i] = T[i - 1] + S[i]
        S = T
        v += 1
        while all(c % 2 == 0 for c in S):
            S = [c // 2 for c in S]
            v += H
        if cap is not None and v > cap:
            return ('>cap', None)
    return v, Fraction(v, H)

# ---------------- completed sums ----------------
def T_sum(tab, N, xi, B):
    """T_N(xi) = sum_{a odd mod 2^N} zeta^{Phi(a)+xi*a mod 2^N} as exact Z[zeta] elt."""
    Q = 1 << N
    counts = [0] * Q
    for a, ph in tab.items():
        t = (ph + xi * a) % Q
        counts[t] += 1
    return cyc_from_counts(counts, N)

def T_sum_subset(tab, N, xi, subset):
    Q = 1 << N
    counts = [0] * Q
    for a in subset:
        t = (tab[a] + xi * a) % Q
        counts[t] += 1
    return cyc_from_counts(counts, N)

# ---------------- germ data ----------------
GERMS = {
    'G1': dict(A=243, Ap=245, v=4, s=8),    # rho=1 certified witness
    'G2': dict(A=241, Ap=245, v=8, s=8),    # rho=2
}

def digits_str(fr):
    if fr is None:
        return 'ZERO'
    return f"{fr} (~{float(fr):.3f})"

# ================= SECTION A: raw scan =================
def section_A(name, N):
    g = GERMS[name]
    A, Ap, vs, s = g['A'], g['Ap'], g['v'], g['s']
    d = Ap - A; rho = v2(d)
    print(f"== SECTION A: germ {name} (A={A},A'={Ap},v={vs},s={s},rho={rho}), N={N} ==")
    tab, B = Phi_table(A, Ap, vs, N)
    ptab = Phip_table(A, Ap, vs, s, N)
    # dual support: classes of -Phi'(a) mod 2^N
    Q = 1 << N
    vals = sorted(set((-p) % Q for p in ptab.values()))
    print(f"  dual-support classes: {len(vals)} distinct -Phi' values mod 2^N")
    # value spread: v2 differences
    base = vals[0]
    spread = sorted(set(v2((x - base) % Q) if x != base else 999 for x in vals))
    print(f"  v2(-Phi' spread from base {base}): {spread[:12]}")
    # scan xi: representatives in image + off-image perturbations
    xis = []
    seen = set()
    for x in vals[:6]:
        if x not in seen:
            xis.append(('in-image', x)); seen.add(x)
    for j in range(0, N):
        x = (base + (1 << j)) % Q
        if x not in seen:
            xis.append((f'base+2^{j}', x)); seen.add(x)
    xis.append(('zero', 0))
    results = []
    for tag, xi in xis:
        S = T_sum(tab, N, xi, B)
        val, dig = lam_val(S, N)
        results.append((tag, xi, val, dig))
        print(f"  xi={xi:>6} [{tag:>10}]  v_lam={val}  digits={digits_str(dig)}")
    return results

if __name__ == '__main__':
    which = sys.argv[1] if len(sys.argv) > 1 else 'A'
    if which == 'A':
        for nm in ('G1', 'G2'):
            for N in (9, 10, 11):
                section_A(nm, N)

# ================= SECTION B: the quotient route (fiber pairing displays) =================
def iota(a, s, d, N):
    return (-s * d - a) % (1 << N)

def section_B(name, N, xi_sel, xi_dead):
    g = GERMS[name]
    A, Ap, vs, s = g['A'], g['Ap'], g['v'], g['s']
    d = Ap - A; rho = v2(d)
    Q = 1 << N; H = Q >> 1
    print(f"== SECTION B: germ {name} (rho={rho}), N={N}, xi_sel={xi_sel}, xi_dead={xi_dead} ==")
    tab, B = Phi_table(A, Ap, vs, N)
    MB = 1 << B
    # --- E/O split (exact, mod 2^{B-1}) ---
    E = {}; O = {}
    par_fail = 0
    for a in tab:
        ia = iota(a, s, d, N)
        tot = (tab[a] + tab[ia]) % MB
        dif = (tab[a] - tab[ia]) % MB
        if tot % 2 or dif % 2:
            par_fail += 1
        E[a] = (tot // 2) % (MB >> 1)
        O[a] = (dif // 2) % (MB >> 1)
    print(f"  parity of Phi(a)+Phi(iota a), Phi(a)-Phi(iota a): failures={par_fail} (0 expected)")
    # E fiber-constancy across the (6.17) quartet: E(a) vs E(a+2^{N-1}) mod 2^N
    prof = {}
    for a in tab:
        a2 = (a + H) % Q
        dv = v2((E[a] - E[a2]) % Q)
        dv = min(dv, N)
        prof[dv] = prof.get(dv, 0) + 1
    print(f"  v2(E(a)-E(a+2^(N-1))) mod 2^N histogram: {sorted(prof.items())}")
    # O oddness check: O(iota a) = -O(a)
    ofail = sum(1 for a in tab if (O[iota(a, s, d, N)] + O[a]) % (1 << (N)) != 0)
    print(f"  O(iota a)+O(a) =? 0 mod 2^N: failures={ofail}")
    # d-borne content display: v2 profile of O and of E-variation
    ov = {}
    for a in tab:
        t = min(v2((2 * O[a]) % Q), N)
        ov[t] = ov.get(t, 0) + 1
    print(f"  v2(2*O(a)) mod 2^N histogram (branch/odd content): {sorted(ov.items())}")
    # --- pair displays at xi_sel and xi_dead ---
    for tag, xi in (('SELECTED', xi_sel), ('KILLED', xi_dead)):
        # Delta_phi(a) = phi(iota a) - phi(a) = -2 O(a) - xi(sd + 2a) mod 2^N
        hist = {}
        ann = 0
        idfail = 0
        for a in tab:
            ia = iota(a, s, d, N)
            dphi = (tab[ia] + xi * ia - tab[a] - xi * a) % Q
            chk = (-2 * O[a] - xi * (s * d + 2 * a)) % Q
            if dphi != chk:
                idfail += 1
            u = (dphi + H) % Q          # pair v_lam = 2^{v2(u)}; u=0 -> annihilation
            if u == 0:
                ann += 1
            else:
                t = v2(u)
                hist[t] = hist.get(t, 0) + 1
        print(f"  [{tag} xi={xi}] pair identity failures={idfail}; annihilated pairs={ann}/{len(tab)}")
        print(f"      pair-coherence v_lam=2^t histogram t: {sorted(hist.items())}")
        # quartet: Delta2 = phi(a+H)-phi(a) mod 2^N ; coherent iff == 0, killed iff == H
        q_coh = q_kill = q_other = 0
        for a in tab:
            a2 = (a + H) % Q
            d2 = (tab[a2] + xi * a2 - tab[a] - xi * a) % Q
            if d2 == 0:
                q_coh += 1
            elif d2 == H:
                q_kill += 1
            else:
                q_other += 1
        print(f"      quartet transl. factor: coherent={q_coh}, killed={q_kill}, other={q_other}")
    # --- exact reassembly sanity: partition by iota-pairs reproduces T ---
    S1 = T_sum(tab, N, xi_sel, B)
    counts = [0] * Q
    done = set()
    for a in tab:
        if a in done:
            continue
        ia = iota(a, s, d, N)
        done.add(a); done.add(ia)
        for b in ((a,) if ia == a else (a, ia)):
            counts[(tab[b] + xi_sel * b) % Q] += 1
    S2 = cyc_from_counts(counts, N)
    print(f"  reassembly T == sum over iota-orbits: {'EXACT MATCH' if S1 == S2 else 'MISMATCH'}")

# ================= SECTION C: per-ball localization + tuned twist =================
def section_C(name, N, L):
    g = GERMS[name]
    A, Ap, vs, s = g['A'], g['Ap'], g['v'], g['s']
    d = Ap - A; rho = v2(d)
    Q = 1 << N
    print(f"== SECTION C: germ {name} (rho={rho}), N={N}, ball scale L={L} ==")
    tab, B = Phi_table(A, Ap, vs, N)
    ptab = Phip_table(A, Ap, vs, s, N)
    MB = 1 << (N + 6)
    # second derivative Phi''(a)/2 mod 2^N
    def a2slot(a):
        def msp(x):
            return (-d * (2 * x + s * d)) % MB * inv_mod2(pow(x * (x + s * d) % MB, 2, MB), N + 6) % MB
        t = (A * msp(a) - Ap * msp(a - vs)) % MB
        assert t % 2 == 0
        return (t // 2) % Q
    # tuned twist: pick stationary ball center a0* = the a minimizing v2-structure of Phi'
    # choose a0s = odd unit 1; tune xi = -Phi'(a0s) exactly (in-image class, per-ball a1=0)
    a0s = 1
    xi = (-ptab[a0s]) % Q
    print(f"  tuned twist xi = -Phi'({a0s}) = {xi}  (the per-ball xi=-D1 analog: linear slot killed at ball {a0s})")
    balls = {}
    for a in tab:
        a0 = a % (1 << L)
        balls.setdefault(a0, []).append(a)
    rows = []
    for a0 in sorted(balls):
        sub = T_sum_subset(tab, N, xi, balls[a0])
        val, dig = lam_val(sub, N)
        va1 = min(v2((ptab[a0] + xi) % Q), N)
        va2 = min(v2(a2slot(a0)), N)
        rows.append((a0, va1, va2, dig))
    live = [(r if r[3] is not None else None) for r in rows]
    print("  a0 | v2(a1)=v2(Phi'+xi) | v2(a2)=v2(Phi''/2) | digits(B(a0))")
    for a0, va1, va2, dig in rows:
        print(f"   {a0:>4} | {va1:>3} | {va2:>3} | {digits_str(dig)}")
    # total vs min
    Sfull = T_sum(tab, N, xi, B)
    vt, dt = lam_val(Sfull, N)
    mins = min((Fraction(r[3]) for r in rows if r[3] is not None), default=None)
    print(f"  TOTAL digits={digits_str(dt)}  vs  min ball digits={mins}  "
          f"(strict excess = measured CROSS-BALL cancellation)")

if __name__ == '__main__' and (len(sys.argv) > 1 and sys.argv[1] in ('B', 'C')):
    if sys.argv[1] == 'B':
        section_B('G1', 11, 20, 24)
        section_B('G2', 11, 80, 96)
    else:
        section_C('G1', 11, 6)
        section_C('G2', 11, 6)

GERMS['G1b'] = dict(A=239, Ap=241, v=4, s=8)   # rho=1, v2(Sigma)=v2(480)=5 (adversarial w2 germ)
GERMS['G3']  = dict(A=237, Ap=245, v=16, s=8)  # rho=3, v2(Sigma)=v2(482)=1

# exact per-ball Taylor slots: m_s^{(k)} = d * R_k(x) / P^{k+1}, P = x(x+sd)
def ms_deriv_at(x, s, d, k):
    # returns Fraction m_s^{(k)}(x)
    import fractions
    P = [0, s * d, 1][::-1]  # x^2 + sd x  as coeff list high->low? use low->high instead
    P = [0, s * d, 1]        # low->high: 0 + sd*x + x^2
    def polyd(p):
        return [i * p[i] for i in range(1, len(p))]
    def polymul(p, q):
        r = [0] * (len(p) + len(q) - 1)
        for i, pi in enumerate(p):
            for j, qj in enumerate(q):
                r[i + j] += pi * qj
        return r
    def polysub(p, q):
        n = max(len(p), len(q)); p = p + [0] * (n - len(p)); q = q + [0] * (n - len(q))
        return [pi - qi for pi, qi in zip(p, q)]
    def polyscale(p, c):
        return [c * pi for pi in p]
    R = [1]
    Pp = polyd(P)
    for kk in range(k):
        Rp = polyd(R) if len(R) > 1 else [0]
        R = polysub(polymul(Rp, P), polyscale(polymul(Pp, R), kk + 1))
    def ev(p, x):
        acc = 0
        for c in reversed(p):
            acc = acc * x + c
        return acc
    return Fraction(d * ev(R, x), ev(P, x) ** (k + 1))

def ball_slots(name, a0, jmax=5):
    g = GERMS[name]
    A, Ap, vs, s = g['A'], g['Ap'], g['v'], g['s']
    d = Ap - A
    out = []
    fact = 1
    for j in range(1, jmax + 1):
        fact *= j
        der = A * ms_deriv_at(a0, s, d, j - 1) - Ap * ms_deriv_at(a0 - vs, s, d, j - 1)
        aj = der / fact
        num, den = aj.numerator, aj.denominator
        assert den % 2 == 1
        out.append(v2(num) if num else None)
    return out

# ============ SECTION D: family law + sub-leading discriminator ============
def find_selecting_xi(tab, ptab, N, B):
    Q = 1 << N
    vals = sorted(set((-p) % Q for p in ptab.values()))
    for x in vals[:8]:
        S = T_sum(tab, N, x, B)
        val, dig = lam_val(S, N)
        if dig is not None:
            return x, val, dig
    return None, None, None

def section_D():
    print("== SECTION D: family law m(N) = (N+rho+2)/2 + 2^(rho+4-N), sub-leading discriminator ==")
    for name in ('G1', 'G1b', 'G2', 'G3'):
        g = GERMS[name]
        A, Ap, vs, s = g['A'], g['Ap'], g['v'], g['s']
        d = Ap - A; rho = v2(d); Sg = A + Ap
        print(f"  germ {name}: rho={rho}, v2(Sigma)={v2(Sg)}; predictions: P-ONE corr depth rho+3={rho+3}; "
          f"S2-law depth rho+v2(Sigma)+4={rho+v2(Sg)+4}")
        for N in (10, 11):
            tab, B = Phi_table(A, Ap, vs, N)
            ptab = Phip_table(A, Ap, vs, s, N)
            xi, val, dig = find_selecting_xi(tab, ptab, N, B)
            main = Fraction(N + rho + 2, 2)
            corr = dig - main if dig is not None else None
            pred = Fraction(1, 1 << (N - rho - 4))
            ok = 'MATCH' if corr == pred else 'MISMATCH'
            print(f"    N={N}: xi_sel={xi} digits={dig} = main {main} + corr {corr} "
                  f"(pred 2^(rho+4-N)={pred}) {ok}")

def section_D2():
    print("== SECTION D2: N=12 confirmation, G1 ==")
    N = 12
    g = GERMS['G1']
    tab, B = Phi_table(g['A'], g['Ap'], g['v'], N)
    ptab = Phip_table(g['A'], g['Ap'], g['v'], g['s'], N)
    xi, val, dig = find_selecting_xi(tab, ptab, N, B)
    print(f"    N=12: xi_sel={xi} v_lam={val} digits={digits_str(dig)} "
          f"(pred {Fraction(N+3,2) + Fraction(1, 1 << (N-5))})")

def section_D3():
    print("== SECTION D3: exact per-ball z-chart slots (spec chart), v2(a_j), j=1..5 ==")
    for name in ('G1', 'G2', 'G3'):
        rho = v2(GERMS[name]['Ap'] - GERMS[name]['A'])
        for a0 in (1, 3, 5, 9):
            sl = ball_slots(name, a0)
            print(f"  {name} (rho={rho}) a0={a0}: v2(a1..a5) = {sl}")

if __name__ == '__main__' and (len(sys.argv) > 1 and sys.argv[1] in ('D', 'D2', 'D3')):
    {'D': section_D, 'D2': section_D2, 'D3': section_D3}[sys.argv[1]]()

def section_E():
    print("== SECTION E: G1 N=12 + G3 (rho=3, SPLIT stationary field) N=12,13 ==")
    for name, Ns in (('G1', (12,)), ('G3', (12, 13))):
        g = GERMS[name]
        rho = v2(g['Ap'] - g['A'])
        for N in Ns:
            tab, B = Phi_table(g['A'], g['Ap'], g['v'], N)
            ptab = Phip_table(g['A'], g['Ap'], g['v'], g['s'], N)
            xi, val, dig = find_selecting_xi(tab, ptab, N, B)
            main = Fraction(N + rho + 2, 2)
            corr = (dig - main) if dig is not None else None
            corr_vlam = int(corr * (1 << (N - 1))) if corr is not None else None
            print(f"  {name} (rho={rho}) N={N}: xi_sel={xi} digits={dig}  main={main}  "
                  f"corr={corr}  corr_vlam={corr_vlam} (2^(2rho+2)={1 << (2*rho+2)})")

if __name__ == '__main__' and (len(sys.argv) > 1 and sys.argv[1] == 'E'):
    section_E()

def section_F():
    print("== SECTION F: G3 selection width at N=12 (2rho+3=9 vs 2rho+1=7 discriminator) ==")
    N = 12
    g = GERMS['G3']
    tab, B = Phi_table(g['A'], g['Ap'], g['v'], N)
    Q = 1 << N
    base = 320
    for j in (5, 6, 7, 8, 9, 10):
        xi = (base + (1 << j)) % Q
        S = T_sum(tab, N, xi, B)
        val, dig = lam_val(S, N)
        print(f"    xi=base+2^{j}={xi}: digits={digits_str(dig)}")

if __name__ == '__main__' and (len(sys.argv) > 1 and sys.argv[1] == 'F'):
    section_F()
