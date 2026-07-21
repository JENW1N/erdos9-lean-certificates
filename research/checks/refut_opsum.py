# refut_opsum.py -- ADVERSARIAL REFUTER independent recomputation of FABLE_D1_OPERATIONAL
# central measurements: exact Z[zeta_{2^N}] completed sums T_N(xi), lambda-adic budgets,
# selection law, plateau (incl. tuned class), F2 raw data (G1 vs G1b).
# Independent implementation from the file's STATEMENTS (formulas re-derived, no code reuse).
from fractions import Fraction

def v2int(n):
    n = abs(n); k = 0
    while n % 2 == 0: n //= 2; k += 1
    return k

def F_val(x, A_s, d, s, N):
    # F(x) = -(1/s) log(1 + sd/x) = -sum_{k>=1} (-1)^{k+1} s^{k-1} d^k x^{-k} / k  (mod 2^N)
    mod = 1 << N
    w = v2int(s); rho = v2int(d)
    xinv = pow(x % mod, -1, mod)
    tot = 0
    k = 1
    while True:
        val_lb = (k-1)*w + k*rho - (v2int(k) if k > 1 else 0)
        if val_lb >= N + 2: break
        num = s**(k-1) * d**k
        tk = v2int(k)
        num //= (1 << tk)          # exact: (k-1)w + k rho >= v2(k)
        odd = k >> tk
        term = (num % mod) * pow(xinv, k, mod) % mod * pow(odd, -1, mod) % mod
        if k % 2 == 1: tot = (tot - term) % mod   # -(+1)*term for odd k
        else: tot = (tot + term) % mod
        k += 1
    return tot % mod

def Phi(a, A, Ap, v, s, N):
    d = Ap - A
    mod = 1 << N
    return (A * F_val(a, A, d, s, N) - Ap * F_val((a - v) % mod, A, d, s, N)) % mod

def T_sum(A, Ap, v, s, N, xi):
    mod = 1 << N; m = mod >> 1
    coeff = [0] * m
    for a in range(1, mod, 2):
        e = (Phi(a, A, Ap, v, s, N) + xi * a) % mod
        if e < m: coeff[e] += 1
        else: coeff[e - m] -= 1
    return coeff

def lam_val(coeff):
    # v_lambda by repeated exact division by (1 - zeta); returns (val, is_zero)
    x = list(coeff)
    m = len(x)
    if all(c == 0 for c in x): return None, True
    val = 0
    while True:
        S = sum(x)                      # x is divisible by lambda iff sum even
        if S % 2 != 0: return val, False
        # y = x / (1-zeta):  y_i = y0 + S_i,  y0 = (x0 - sum_{i>=1} x_i)/2
        Srest = S - x[0]
        y0num = x[0] - Srest
        y0 = y0num // 2                 # exact when S even
        y = [0]*m
        y[0] = y0
        run = 0
        for i in range(1, m):
            run += x[i]
            y[i] = y0 + run
        x = y
        val += 1

def msv(a, d, s, mod):
    # m_s(a) = d / (a (a+sd)) mod 2^N
    den = (a * ((a + s*d) % mod)) % mod
    return d % mod * pow(den, -1, mod) % mod

def Phip(a, A, Ap, v, s, N):
    mod = 1 << N
    d = Ap - A
    return (A * msv(a % mod, d, s, mod) - Ap * msv((a - v) % mod, d, s, mod)) % mod

def digits(val, N):
    return Fraction(val, 1 << (N-1))

def run_germ(tag, A, Ap, v, s, N, expect_digits, sel_mod, run_scan=True):
    d = Ap - A; rho = v2int(d)
    print(f"--- {tag}: (A,A',v,s)=({A},{Ap},{v},{s}) rho={rho} N={N} ---")
    # xi = 0 exact vanishing
    c0 = T_sum(A, Ap, v, s, N, 0)
    _, z0 = lam_val(c0)
    print("  xi=0 exact zero:", z0)
    # selecting class: image of -Phi' mod sel_mod
    xis = (-Phip(1, A, Ap, v, s, N)) % sel_mod
    print(f"  -Phi'(1) mod {sel_mod} = {xis}  (selection coset rep)")
    # budget at selecting xi
    c = T_sum(A, Ap, v, s, N, xis)
    val, z = lam_val(c)
    print(f"  digits at xi={xis}: {digits(val, N) if not z else 'ZERO'}  expected {expect_digits}",
          "MATCH" if (not z and digits(val, N) == expect_digits) else "MISMATCH")
    # plateau: two more survivors in the coset
    for extra in (1, 3):
        xi2 = xis + extra * sel_mod
        c2 = T_sum(A, Ap, v, s, N, xi2)
        val2, z2 = lam_val(c2)
        ok = (not z2) and val2 == val
        print(f"  plateau at xi={xi2}: digits {digits(val2, N) if not z2 else 'ZERO'}", "MATCH" if ok else "MISMATCH")
    # tuned class: xi = -Phi'(a0) full precision, a0 in {1, 9}
    for a0 in (1, 9):
        xit = (-Phip(a0, A, Ap, v, s, N)) % (1 << N)
        ct = T_sum(A, Ap, v, s, N, xit)
        valt, zt = lam_val(ct)
        ok = (not zt) and valt == val
        print(f"  tuned xi=-Phi'({a0})={xit}: digits {digits(valt, N) if not zt else 'ZERO'}", "PLATEAU-MATCH" if ok else "MISMATCH")
    if run_scan:
        # off-coset exact zeros: xi_s + 2^j, j up to log2(sel_mod)-1
        import math
        for j in range(0, int(math.log2(sel_mod))):
            cj = T_sum(A, Ap, v, s, N, xis + (1 << j))
            _, zj = lam_val(cj)
            print(f"  off-coset xi={xis}+2^{j}: exact zero: {zj}")
    return val

# G1 at N=9: expect digits 97/16, selection mod 2^5, survivors == 20 mod 32
v1 = run_germ("G1", 243, 245, 4, 8, 9, Fraction(97,16), 32)
# G1 at N=10: expect 209/32
v2_ = run_germ("G1", 243, 245, 4, 8, 10, Fraction(209,32), 32, run_scan=False)
# G1b at N=10: expect IDENTICAL profile 209/32  (F2 raw data)
v3 = run_germ("G1b", 239, 241, 4, 8, 10, Fraction(209,32), 32, run_scan=False)
# G2 at N=10: expect 61/8, selection mod 2^7, survivors == 80 mod 128
v4 = run_germ("G2", 241, 245, 8, 8, 10, Fraction(61,8), 128, run_scan=False)
print("done")
