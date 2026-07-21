import numpy as np

W = 1 << 64
M64 = W - 1

def v2(k):
    return (k & -k).bit_length() - 1

def inv_odd(m):
    return pow(m % W, -1, W)

def H_coeffs(s, Kmax=120):
    # H_s(X) = sum_{k>=3} (-1)^{k+1} 2^{s k - 3 s} X^k / k   mod 2^64
    cs = {}
    for k in range(3, Kmax + 1):
        a = v2(k)
        e = s * k - 3 * s - a
        if e >= 64:
            continue
        m = k >> a
        c = (pow(2, e, W) * inv_odd(m)) % W
        if k % 2 == 0:
            c = (-c) % W
        cs[k] = c
    return cs

def H_vals(s, N):
    cs = H_coeffs(s)
    K = max(cs)
    n = 1 << N
    x = np.arange(n, dtype=np.uint64)
    acc = np.zeros(n, dtype=np.uint64)
    for k in range(K, 2, -1):
        acc = acc * x + np.uint64(cs.get(k, 0))
    acc = acc * x
    acc = acc * x
    acc = acc * x
    return acc

def H_point(s, x):
    # exact python-int eval mod 2^64 at a single point
    cs = H_coeffs(s)
    K = max(cs)
    acc = 0
    for k in range(K, 2, -1):
        acc = (acc * x + cs.get(k, 0)) % W
    return (acc * pow(x, 3, W)) % W

def Ssum(N, A, Ap, v, Hv):
    n = 1 << N
    mask = np.uint64(n - 1)
    idx = ((np.arange(n) - v) % n).astype(np.uint64)
    ph = (np.uint64(A % W) * Hv - np.uint64(Ap % W) * Hv[idx]) & mask
    return np.exp((2j * np.pi / n) * ph.astype(np.float64)).sum()

# ---------- generic-phase machinery (attack d) ----------
def P_vals(coeffs, N):
    # coeffs: dict k -> python int mod 2^64; phase P(x) = sum c_k x^k
    n = 1 << N
    K = max(coeffs)
    x = np.arange(n, dtype=np.uint64)
    acc = np.zeros(n, dtype=np.uint64)
    for k in range(K, 0, -1):
        acc = acc * x + np.uint64(coeffs.get(k, 0))
    acc = acc * x
    return acc

if __name__ == "__main__":
    np.seterr(over='ignore')
    print("== check 1: identities (I2),(I3), step (i) at random points mod 2^40 ==")
    import random
    random.seed(7)
    mod = 1 << 40
    ok = True
    for _ in range(20):
        X = random.randrange(1 << 40)
        lhs = H_point(2, (2 * X) % W)
        rhs = (8 * H_point(3, X)) % W
        if lhs % mod != rhs % mod:
            ok = False
            print("I2 FAIL", X)
    for _ in range(20):
        X = random.randrange(1 << 40)
        w = random.randrange(1, 1 << 20)
        s = random.choice([2, 3, 4])
        # J_{s,2w}(2X) = 4 J_{s+1,w}(X)  <=>  H_s(2X)-H_s(2X-2w) = 8(H_{s+1}(X)-H_{s+1}(X-w))
        lhs = (H_point(s, (2 * X) % W) - H_point(s, (2 * X - 2 * w) % W)) % W
        rhs = (8 * (H_point(s + 1, X) - H_point(s + 1, (X - w) % W))) % W
        if lhs % mod != rhs % mod:
            ok = False
            print("I3 FAIL", s, X, w)
    print("identities ok" if ok else "IDENTITY FAILURE")

    print("== check 2: sharpness  |sum e(A H(x))| vs 2^(2N/3) ==")
    for N in [6, 9, 12, 15, 18]:
        Hv = H_vals(2, N)
        for A in [1, 3, 5, 7, 11]:
            s = Ssum(N, A, 0, 0, Hv)
            print(f"  N={N} A={A}  |S|={abs(s):.4f}   2^(2N/3)={2**(2*N/3):.4f}")
    for N in [10, 11, 13, 14]:
        Hv = H_vals(2, N)
        s = Ssum(N, 1, 0, 0, Hv)
        print(f"  N={N} (N mod 3 = {N%3}) A=1 |S|={abs(s):.4f}  2^(2N/3)={2**(2*N/3):.2f}")

    print("== check 3: rho=1 exact vanishing claim ==")
    for N in [8, 10, 12, 14, 16]:
        Hv = H_vals(2, N)
        for (A, delta, eta) in [(1, 1, 1), (3, 1, 1), (1, 3, 5), (5, -1, 3), (7, 5, -3), (11, -7, 9)]:
            rho = 1
            Ap = A + (1 << rho) * delta
            if Ap % 2 == 0:
                continue
            v = (1 << (rho + 1)) * eta
            s = Ssum(N, A, Ap, v % (1 << N), Hv)
            print(f"  N={N} A={A} d=2*{delta} eta={eta}: |S|={abs(s):.6f}")

    print("== check 4: main bound sweep, ratio = |S| / 2^(N/2+rho/2) ==")
    maxratio = 0.0
    argmax = None
    for N in [10, 12, 14, 16]:
        Hv = H_vals(2, N)
        n = 1 << N
        for rho in range(1, N):
            for delta in [1, -1, 3, -3, 5, 7]:
                for eta in [1, -1, 3, 5, -7]:
                    for A in [1, 3, 5, 9, 15]:
                        Ap = A + (1 << rho) * delta
                        if Ap % 2 == 0 or Ap % n == 0:
                            continue
                        v = ((1 << (rho + 1)) * eta) % n
                        s = abs(Ssum(N, A, Ap, v, Hv))
                        r = s / (2 ** (N / 2 + rho / 2))
                        if r > maxratio:
                            maxratio = r
                            argmax = (N, rho, delta, eta, A)
        print(f"  through N={N}: max ratio {maxratio:.4f} at {argmax}")

    print("== check 5: adversarial eta sweep (full residue range), N=14 ==")
    N = 14
    n = 1 << N
    Hv = H_vals(2, N)
    worst = 0.0
    wa = None
    for rho in [2, 3, 4]:
        for eta in range(1, 1 << (N - rho - 1), 2):
            for (A, delta) in [(1, 1), (3, -1), (5, 3)]:
                Ap = A + (1 << rho) * delta
                v = ((1 << (rho + 1)) * eta) % n
                s = abs(Ssum(N, A, Ap, v, Hv))
                r = s / (2 ** (N / 2 + rho / 2))
                if r > worst:
                    worst = r
                    wa = (rho, eta, A, delta)
    print(f"  max ratio over full eta range: {worst:.4f} at (rho,eta,A,delta)={wa}")

    print("== check 6: boundary rho -> N ==")
    for N in [12, 14]:
        Hv = H_vals(2, N)
        n = 1 << N
        for rho in [N - 3, N - 2, N - 1]:
            for (A, delta, eta) in [(1, 1, 1), (3, -1, 3), (5, 3, -1)]:
                Ap = A + (1 << rho) * delta
                if Ap % 2 == 0:
                    continue
                v = ((1 << (rho + 1)) * eta) % n
                s = abs(Ssum(N, A, Ap, v, Hv))
                r = s / (2 ** (N / 2 + rho / 2))
                print(f"  N={N} rho={rho}: |S|={s:.2f} ratio={r:.4f}")

    print("== check 7: large-N spot checks ==")
    for N in [18, 20]:
        Hv = H_vals(2, N)
        n = 1 << N
        for (rho, delta, eta, A) in [(2, 1, 1, 1), (2, -3, 7, 5), (3, 1, -5, 3), (4, 5, 3, 7), (5, -1, 1, 1), (1, 1, 1, 1), (1, 3, -9, 11)]:
            Ap = A + (1 << rho) * delta
            if Ap % 2 == 0:
                continue
            v = ((1 << (rho + 1)) * eta) % n
            s = abs(Ssum(N, A, Ap, v, Hv))
            r = s / (2 ** (N / 2 + rho / 2))
            print(f"  N={N} rho={rho} delta={delta} eta={eta} A={A}: |S|={s:.2f} ratio={r:.4f}")

    print("== check 8: generic-phase guardrail (attack d) ==")
    # pure cubic x^3 ; truncated x^3/3 - x^4 ; perturbed x^3/3 - x^4 + x^5 ; junk 5x^3+7x^4+3x^5
    inv3 = inv_odd(3)
    phases = {
        "x^3": {3: 1},
        "x^3/3 - x^4": {3: inv3, 4: (-1) % W},
        "x^3/3 - x^4 + x^5": {3: inv3, 4: (-1) % W, 5: 1},
        "5x^3+7x^4+3x^5": {3: 5, 4: 7, 5: 3},
    }
    for name, cf in phases.items():
        N = 14
        n = 1 << N
        Pv = P_vals(cf, N)
        mx = 0.0
        for rho in [1, 2, 3, 4]:
            for (A, delta, eta) in [(1, 1, 1), (3, -1, 3), (5, 3, -5), (7, 1, 9)]:
                Ap = A + (1 << rho) * delta
                if Ap % 2 == 0:
                    continue
                v = ((1 << (rho + 1)) * eta) % n
                mask = np.uint64(n - 1)
                idx = ((np.arange(n) - v) % n).astype(np.uint64)
                ph = (np.uint64(A % W) * Pv - np.uint64(Ap % W) * Pv[idx]) & mask
                s = abs(np.exp((2j * np.pi / n) * ph.astype(np.float64)).sum())
                r = s / (2 ** (N / 2 + rho / 2))
                mx = max(mx, r)
        print(f"  phase {name}: max ratio {mx:.4f}")
