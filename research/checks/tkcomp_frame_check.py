"""TK-COMP frame certification: dyadic Postnikov trace kernel at GL(1).
Checks, for q = 2^n:
  (1) Gauss identity: K_A(m) = Q^{-1/2} sum_{x odd mod Q} e_Q(A*l(x) + m*xbar)
      has |K_A(m)| = 1 for all odd m, = 0 for even m  (A odd).
  (2) Diagonal pair correlation C_{A,A}(w) = sum_m K_A conj(K_A) e_Q(-m w)
      = (q/2)(1_{w=0} - 1_{w=q/2})  exactly (pure spikes).
  (3) Off-diagonal C_{A,B}(w): support exactly {w : v2(w) = delta+2},
      delta := v2(A-B) (delta <= n-5), with |C_{A,B}(w)| = q / sqrt(c),
      c := 2^{n-2-delta} the pair conductor.  (multiplicity q/c = 2^{delta+2},
      |C| = (q/c)*sqrt(c).)
Pure python, exact 2-adic log, direct summation. No FFT.
"""
import cmath, math, random

def v2(x):
    if x == 0: return 10**9
    k = 0
    while x % 2 == 0: x //= 2; k += 1
    return k

def dyadic_log(u, Nbits):
    """log_2(u) mod 2^Nbits for u = 1 mod 4 (exact integer 2-adic series)."""
    M = 1 << (Nbits + 8)
    x = (u - 1) % M          # v2(x) >= 2
    term = 1
    s = 0
    xk = 1
    k = 1
    while True:
        xk = (xk * x) % (M << (k.bit_length()+2))
        # term x^k / k : k = 2^e * ko ; x^k divisible by 2^{2k} >= 2^e
        e = v2(k); ko = k >> e
        t = xk >> e            # exact division by 2^e (x^k has v2 >= 2k >= e)
        assert (xk % (1 << e)) == 0
        inv_ko = pow(ko, -1, M)
        t = (t * inv_ko) % M
        if k % 2 == 1: s = (s + t) % M
        else: s = (s - t) % M
        if 2*(k+1) - v2(k+1) > Nbits + 4 and k > 4: break
        k += 1
        xk = xk % (M << 8)
    return s % (1 << Nbits)

def run(n, trials=6, seed=20260718):
    rng = random.Random(seed)
    Q = 1 << n
    # l(x) = log_2(sign-normalized x); phase e_Q(A l(x))
    ell = {}
    for x in range(1, Q, 2):
        u = x if x % 4 == 1 else (Q - x) % Q   # sign coset: u = ±x ≡ 1 mod 4
        ell[x] = dyadic_log(u, n)
    inv = {x: pow(x, -1, Q) for x in range(1, Q, 2)}
    tp = 2 * math.pi / Q

    def K(A):
        Ks = []
        for m in range(Q):
            s = 0j
            for x in range(1, Q, 2):
                ph = (A * ell[x] + m * inv[x]) % Q
                s += cmath.exp(1j * tp * ph)
            Ks.append(s / math.sqrt(Q))
        return Ks

    ok = True
    for _ in range(trials):
        A = rng.randrange(1, Q, 2)
        delta = rng.choice([0, 1, 2, 3])
        B = (A + (1 << delta) * rng.randrange(1, Q >> (delta+1), 2)) % Q
        if B % 2 == 0: continue
        KA, KB = K(A), K(B)
        # (1) Gauss identity
        for m in range(Q):
            mag = abs(KA[m])
            if m % 2 == 1:
                if abs(mag - 1.0) > 1e-7: ok = False; print("FAIL |K|=1", n, A, m, mag)
            else:
                if mag > 1e-7: ok = False; print("FAIL K=0 even", n, A, m, mag)
        # (2) diagonal spikes
        for w in range(Q):
            C = sum(KA[m] * KA[m].conjugate() * cmath.exp(-1j * tp * m * w) for m in range(Q))
            target = Q/2 if w == 0 else (-Q/2 if w == Q//2 else 0.0)
            if abs(C - target) > 1e-5: ok = False; print("FAIL diag", n, A, w, C, target)
        # (3) off-diagonal
        d = v2(A - B)
        assert d == delta or (A-B) % Q == 0
        c = 1 << (n - 2 - d)          # pair conductor 2^{n-2-delta}
        expect_mag = Q / math.sqrt(c) # = (Q/c) * sqrt(c)
        for w in range(Q):
            C = sum(KA[m] * KB[m].conjugate() * cmath.exp(-1j * tp * m * w) for m in range(Q))
            on = (v2(w) == d + 2) if w != 0 else False
            if on:
                if abs(abs(C) - expect_mag) > 1e-4 * expect_mag:
                    ok = False; print("FAIL offdiag mag", n, A, B, d, w, abs(C), expect_mag)
            else:
                if abs(C) > 1e-5: ok = False; print("FAIL offdiag supp", n, A, B, d, w, abs(C))
        print(f"n={n} A={A} B={B} delta={d}: Gauss id OK, diag spikes OK, "
              f"offdiag support v2(w)={d+2} mag {expect_mag:.4f} OK")
    return ok

if __name__ == "__main__":
    allok = True
    for n in (7, 8, 9):
        allok &= run(n, trials=4)
    print("ALL OK" if allok else "FAILURES PRESENT")
