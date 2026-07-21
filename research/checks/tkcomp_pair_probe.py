"""Probe: is K_A conj(K_B)(m) exactly a character in m?  Which modulus/period?
Also directly evaluate G(w') = sum_{m odd mod c} chi*(m) e_c(-m w') for the
explicit even character to locate the two-class support."""
import cmath, math

def v2(x):
    if x == 0: return 10**9
    k = 0
    while x % 2 == 0: x //= 2; k += 1
    return k

def dyadic_log(u, Nbits):
    M = 1 << (Nbits + 8)
    x = (u - 1) % M
    s = 0; xk = 1; k = 1
    while True:
        xk = (xk * x) % (M << (k.bit_length() + 2))
        e = v2(k); ko = k >> e
        t = xk >> e
        t = (t * pow(ko, -1, M)) % M
        s = (s + t) % M if k % 2 == 1 else (s - t) % M
        if 2 * (k + 1) - v2(k + 1) > Nbits + 4 and k > 4: break
        k += 1
    return s % (1 << Nbits)

n = 9; Q = 1 << n
A, B = 261, 297          # delta = 2
d = B - A; delta = v2(d)
tp = 2 * math.pi / Q
ell = {}
for x in range(1, Q, 2):
    u = x if x % 4 == 1 else (Q - x) % Q
    ell[x] = dyadic_log(u, n)
inv = {x: pow(x, -1, Q) for x in range(1, Q, 2)}

def K(Adat):
    Ks = {}
    for m in range(1, Q, 2):
        s = 0j
        for x in range(1, Q, 2):
            ph = (Adat * ell[x] + m * inv[x]) % Q
            s += cmath.exp(1j * tp * ph)
        Ks[m] = s / math.sqrt(Q)
    return Ks

KA, KB = K(A), K(B)
P = {m: KA[m] * KB[m].conjugate() for m in range(1, Q, 2)}
P1 = P[1]
print("|P(1)| =", abs(P1))
r = {m: P[m] / P1 for m in range(1, Q, 2)}

# multiplicativity check
bad = 0
for m1 in range(1, Q, 2):
    for m2 in (3, 5, 7, 15):
        if abs(r[(m1 * m2) % Q] - r[m1] * r[m2]) > 1e-8: bad += 1
print("multiplicativity violations:", bad)

# periodicity: smallest 2^j with r(m + 2^j) = r(m) for all odd m
for j in range(2, n + 1):
    per = 1 << j
    ok = all(abs(r[(m + per) % Q] - r[m]) < 1e-8 for m in range(1, Q, 2))
    if ok:
        print("period 2^%d = %d  (=> conductor divides this)" % (j, per)); break
else:
    print("no period found below Q")

# even? r(-m) = r(m)?
even_ok = all(abs(r[(Q - m) % Q] - r[m]) < 1e-8 for m in range(1, Q, 2))
print("even (r(-m)=r(m)):", even_ok)

# compare to predicted character: chi_tilde(m) = e_Q((A-B) * ell(m))  (datum A-B)
worst = 0.0
for m in range(1, Q, 2):
    pred = cmath.exp(1j * tp * (((A - B) * ell[m]) % Q))
    worst = max(worst, abs(r[m] - pred))
print("max |r(m) - e_Q((A-B) ell(m))| =", worst)
# also with sign: datum B-A
worst2 = 0.0
for m in range(1, Q, 2):
    pred = cmath.exp(1j * tp * (((B - A) * ell[m]) % Q))
    worst2 = max(worst2, abs(r[m] - pred))
print("max |r(m) - e_Q((B-A) ell(m))| =", worst2)

# root numbers: kappa_A = K_A(1) should be Q^{-1/2} g(psibar_A) etc. Check |kappa|:
print("|K_A(1)|, |K_B(1)| =", abs(KA[1]), abs(KB[1]))

# Direct two-class support check on the raw character sum:
# S(w) = sum_{m odd mod Q} r(m) e_Q(-m w)
sup = {}
for w in range(Q):
    s = sum(r[m] * cmath.exp(-1j * tp * m * w) for m in range(1, Q, 2))
    if abs(s) > 1e-6:
        sup.setdefault(v2(w) if w else 'w=0', []).append((w, abs(s)))
for k, vals in sorted(sup.items(), key=str):
    mags = sorted(set(round(m, 6) for _, m in vals))
    print("support v2(w) =", k, " count =", len(vals), " |S| values =", mags)
