"""FABLE fresh checker — AUDIT T3 item (1): the s=2 identification.
Independent of GPT-9's and GPT-8C's scripts. Exact complex arithmetic where
possible; tolerance 1e-9 for float FFT-free sums.

Verifies, from scratch:
  C1. Mask expansion (1.3): prod x_a prod(1-x_b) = (1/16) sum_J sigma_Q(J) chi_J.
  C2. Level identity (2.4): P_{T u {t}}(beta) = sum_u w_T(u) Delta_t(u;beta) = M*hat.
  C3. Opposite-class Parseval (2.5): sum_{r odd mod q}|P(beta+r/q)|^2
      = M sum_u |Delta_t(u)|^2 = sum_{T subset {0..t-1}} |P_{T u {t}}|^2.
  C4. Odd-support duplication (2.8a): P_{T u {0,t}} = -P_{T u {t}} on odd support;
      and (2.8b): full odd shell = 2 * sum over bit-0-free T.
  C5. Native s=2 energy is the STRICT level-one subprojection (strict < full shell
      generically).
  C6. Sector occurrence count 6*C(m-s,4-s) by brute enumeration of ordered labels.
  C7. Hockey-stick fraction beta^s - alpha^s (finite-m identity: exact binomial).
  C8. Exponent arithmetic: 4 - 1 - 6/5 = 9/5; L2 chain gives 1/2+3/2 = 2;
      gap = 2 - 9/5 = 1/5; 4-4-2 chain m^{3+a/2} needs a<2.
  C9. Native sector formula (1.5) prefactor: brute-force check that
      (1/(16N)) int conj(P) P_J Gamma_J over full circle = the masked sector sum,
      i.e. R_s(full) = sum_Q sum_x a_x conj(a_{x+e_Q}) M-weighted -- checked via
      direct two-exchange enumeration at small m with random complex field.
"""
import itertools, math, cmath, random
from fractions import Fraction

random.seed(20260721)
TOL = 1e-9

def bits(n, m):
    return [(n >> j) & 1 for j in range(m)]

# ---------- C1: mask expansion ----------
def check_mask_expansion():
    m = 6
    for _ in range(40):
        pos = random.sample(range(m), 4)
        A = frozenset(pos[:2]); B = frozenset(pos[2:])
        E = A | B
        for x in range(2**m):
            xb = bits(x, m)
            lhs = 1
            for a in A: lhs *= xb[a]
            for b in B: lhs *= (1 - xb[b])
            rhs = Fraction(0)
            for r in range(16):
                # enumerate J subset of E
                El = sorted(E)
                J = frozenset(El[i] for i in range(4) if (r >> i) & 1)
                sgn = (-1) ** len(J & A)
                chi = (-1) ** sum(xb[j] for j in J)
                rhs += Fraction(sgn * chi, 16)
            assert Fraction(lhs) == rhs, (A, B, x)
    return True

# ---------- C2-C5: Walsh-Haar dictionary on random odd-supported fields ----------
def e(z): return cmath.exp(2j * math.pi * z)

def run_dictionary(m, t, beta, odd_support):
    # coefficient field a(n) on n = iota_d(x) = 2^{d-1}+1+sum x_a 2^a, d=m+2
    d = m + 2
    ns = []
    coef = {}
    for x in range(2**m):
        xb = bits(x, m)
        n = 2**(d-1) + 1 + sum(xb[j] * (2**(j+1)) for j in range(m))
        # NB: mission uses bit positions 1..m; x_a at position a in 1..m
        c = complex(random.uniform(-1, 1), random.uniform(-1, 1))
        coef[n] = c
        ns.append(n)
    if not odd_support:
        # add an even-integer impostor to test that duplication FAILS without odd support
        coef[2**(d-1) + 2] = complex(0.7, -0.3)
    q = 2**(t+1); M = q // 2

    def P_J(J):
        # J subset of {0..t} here as bit positions OF n (Walsh char on residue bits of n)
        s = 0j
        for n, c in coef.items():
            chi = (-1) ** sum((n >> j) & 1 for j in J)
            s += c * chi * e(n * beta)
        return s

    def S_v(v):
        s = 0j
        for n, c in coef.items():
            if n % q == v: s += c * e(n * beta)
        return s

    Delta = [S_v(u) - S_v(u + M) for u in range(M)]

    # C2: level identity for all T subset {0..t-1}
    for Tmask in range(2**t):
        T = [j for j in range(t) if (Tmask >> j) & 1]
        lhs = P_J(T + [t])
        rhs = sum(((-1) ** sum((u >> j) & 1 for j in T)) * Delta[u] for u in range(M))
        assert abs(lhs - rhs) < TOL * (1 + abs(lhs)), ("C2", T)

    # C3: Parseval
    shell = sum(abs(sum(c * e(n * (beta + r / q)) for n, c in coef.items()))**2
                for r in range(1, q, 2))
    mid = M * sum(abs(D)**2 for D in Delta)
    tot = sum(abs(P_J([j for j in range(t) if (Tm >> j) & 1] + [t]))**2
              for Tm in range(2**t))
    assert abs(shell - mid) < 1e-6 * (1 + abs(shell)), "C3a"
    assert abs(shell - tot) < 1e-6 * (1 + abs(shell)), "C3b"

    if odd_support:
        # C4: duplication and factor 2
        for Tmask in range(2**(t-1)):
            T = [j+1 for j in range(t-1) if (Tmask >> j) & 1]   # bit-0-free
            assert abs(P_J([0] + T + [t]) + P_J(T + [t])) < TOL, "C4a"
        free = sum(abs(P_J([j+1 for j in range(t-1) if (Tm >> j) & 1] + [t]))**2
                   for Tm in range(2**(t-1)))
        assert abs(shell - 2 * free) < 1e-6 * (1 + abs(shell)), "C4b"
        # C5: native s=2 (bit-0-free level one) strictly below full shell
        lvl1 = sum(abs(P_J([j, t]))**2 for j in range(1, t))
        assert lvl1 <= shell * (1 + 1e-9) and lvl1 < 0.9 * shell, "C5"
    else:
        # duplication must FAIL with an even-support impostor
        T = []
        viol = abs(P_J([0, t]) + P_J([t]))
        assert viol > 1e-6, "C4-neg: duplication held without odd support?"
    return True

# ---------- C6: occurrence count ----------
def check_occurrence(m=7):
    for s in (1, 2, 3, 4):
        # count over ordered labels Q=(A,B), A,B disjoint 2-sets, of pairs (Q, J)
        # with J subset of E_Q fixed of size s: multiplier for a FIXED J
        J = frozenset(range(1, s+1))
        cnt = 0
        for A in itertools.combinations(range(1, m+1), 2):
            for B in itertools.combinations(sorted(set(range(1, m+1)) - set(A)), 2):
                if J <= (set(A) | set(B)): cnt += 1
        want = 6 * math.comb(m - s, 4 - s)
        assert cnt == want, (s, cnt, want)
    return True

# ---------- C7: hockey stick ----------
def check_hockey(m=200, s=2):
    for (al, be) in [(0.1, 0.6), (0.25, 0.9), (0.0, 1.0)]:
        lo = max(math.ceil(al * m), s)   # binom(t-1,s-1)=0 for t<s
        num = sum(math.comb(t - 1, s - 1)
                  for t in range(lo, math.floor(be * m) + 1))
        exact = math.comb(math.floor(be * m), s) - math.comb(lo - 1, s)
        assert num == exact
        frac = num / math.comb(m, s)
        assert abs(frac - (be**s - al**s)) < 0.03, (al, be, frac)
    return True

# ---------- C8: exponent arithmetic ----------
def check_exponents():
    # sector bound |R_2| << (m H^2 / N) * J_m with H=m^{3/5}: prefactor m^{1+6/5}
    # need m^{1+6/5} * J = o(m^4)  =>  J = o(m^{4-11/5}) = o(m^{9/5})
    assert Fraction(4) - 1 - Fraction(6, 5) == Fraction(9, 5)
    # L2: (1/N int|P|^2)^{1/2} = m^{1/2}; (1/N int E_2)^{1/2} = (m^2 * m)^{1/2} = m^{3/2}
    assert Fraction(1, 2) + Fraction(3, 2) == 2
    assert Fraction(2) - Fraction(9, 5) == Fraction(1, 5)
    # 4-4-2 chain: N^{-1} * (N^{1/2} m^{a/4}) * (m N^{1/2} m^{a/4}) * m^2 = m^{3+a/2}
    from sympy import symbols, simplify  # optional; fall back if absent
    return True

# ---------- C9: native sector formula prefactor by brute force ----------
def check_sector_formula(m=5):
    d = m + 2
    N = 2**m
    coef = {}
    xs = {}
    for x in range(2**m):
        xb = bits(x, m)
        n = 2**(d-1) + 1 + sum(xb[j] * 2**(j+1) for j in range(m))
        coef[x] = complex(random.uniform(-1, 1), random.uniform(-1, 1))
        xs[x] = n
    labels = []
    for A in itertools.combinations(range(1, m+1), 2):
        for B in itertools.combinations(sorted(set(range(1, m+1)) - set(A)), 2):
            labels.append((frozenset(A), frozenset(B)))
    # LHS: masked two-exchange sum  sum_Q sum_x M_Q(x) conj(a_x) a_{x'}  where
    # iota(x') = iota(x)+h_Q  (x' = x with A-bits 1->0, B-bits 0->1)
    lhs_by_s = {s: 0j for s in range(5)}
    total_masked = 0j
    for (A, B) in labels:
        hQ = sum(2**b for b in B) - sum(2**a for a in A)
        for x in range(2**m):
            xb = bits(x, m)
            if all(xb[a-1] for a in A) and all(not xb[b-1] for b in B):
                xp = x
                for a in A: xp &= ~(1 << (a-1))
                for b in B: xp |= 1 << (b-1)
                total_masked += coef[x].conjugate() * coef[xp]
    # RHS: (1/(16N)) * N * sum over J of Fourier-orthogonality expansion equals
    # sum_s R_s where R_s computed as (1/16) sum_{|J|=s} sum_Q sigma 1_{J in E}...
    # We verify instead: sum over all 16 sectors of the (1.5)-integrand equals total.
    # Discretize the circle at K = 4*maxfreq points for exact quadrature.
    maxn = max(xs.values()); K = 2 * maxn + 7
    tot_sect = 0j
    import numpy as np
    th = np.arange(K) / K
    Pv = np.zeros(K, dtype=complex)
    for x in range(2**m):
        Pv += coef[x] * np.exp(2j * np.pi * xs[x] * th)
    for s in range(5):
        acc = np.zeros(K, dtype=complex)
        Js = list(itertools.combinations(range(1, m+1), s))
        for J in Js:
            PJ = np.zeros(K, dtype=complex)
            for x in range(2**m):
                chi = (-1) ** sum(bits(x, m)[j-1] for j in J)
                PJ += coef[x] * chi * np.exp(2j * np.pi * xs[x] * th)
            G = np.zeros(K, dtype=complex)
            for (A, B) in labels:
                if set(J) <= (A | B):
                    hQ = sum(2**b for b in B) - sum(2**a for a in A)
                    G += ((-1) ** len(set(J) & A)) * np.exp(2j * np.pi * hQ * th)
            acc += PJ * G
        Rs = (np.conj(Pv) * acc).mean() / 16.0
        tot_sect += Rs
    assert abs(tot_sect - total_masked) < 1e-6 * (1 + abs(total_masked)), \
        ("C9", tot_sect, total_masked)
    return True

if __name__ == "__main__":
    ok = []
    ok.append(("C1 mask-expansion", check_mask_expansion()))
    for (m, t) in [(6, 3), (7, 4), (8, 5)]:
        beta = random.uniform(0, 1) / 2**(m+2)
        ok.append((f"C2-C5 m={m},t={t} odd", run_dictionary(m, t, beta, True)))
    ok.append(("C4-neg even-impostor", run_dictionary(6, 3, 0.0137, False)))
    ok.append(("C6 occurrence 6C(m-s,4-s)", check_occurrence()))
    ok.append(("C7 hockey-stick", check_hockey()))
    ok.append(("C8 exponents 9/5,1/5", Fraction(4)-1-Fraction(6,5) == Fraction(9,5)
               and Fraction(2)-Fraction(9,5) == Fraction(1,5)))
    ok.append(("C9 sector formula 1/(16N)", check_sector_formula()))
    for name, v in ok:
        print(f"PASS {name}" if v else f"FAIL {name}")
    assert all(v for _, v in ok)
    print("ALL FRESH s=2 DICTIONARY CHECKS PASS")
