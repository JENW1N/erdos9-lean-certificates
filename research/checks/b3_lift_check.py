"""B3 U2 audit: ternary carry-free lift — exact numeric verification.

(1) Kernel enumeration: c in [-2,2]^m with sum c_a 3^a = 0  ==> only c = 0.
    Contrast: base 2 at height 2 has nonzero kernel vectors (the carry aliases);
    base 2 at height 1 (eps in {-1,0,1}) has none (dissociativity).
(2) Identity check (combinatorial, NO assumption c=0): for random complex f,
    2^{-m} * [joint-frequency-matched double sum over (x,A),(y,B)]
      = D2(f) + (m-2)*D1form(f) + C(m,2)*2^{-m}*sum|f|^2.
(3) Doubling identity: G~ = (F~^2 - H2~)/2 at random (theta,phi).
(4) Per-fiber Parseval prerequisites: binary injectivity of x -> sum x_a 2^a;
    distinctness of S_A = 2^a+2^b across 2-sets A.
(5) MGF sanity check (Riemann sum; the lemma itself is proved analytically):
    int_0^1 exp(Re sum c_a e(2^a t)) dt <= exp(0.5 sum |c_a|^2),
    with unimodular ternary twists c_a = lam * conj(w) * e(3^a phi).
Indices a = 1..m throughout (P5 convention).
"""
import itertools, math, cmath, random

OK = True
def report(name, cond, detail=""):
    global OK
    status = "PASS" if cond else "FAIL"
    if not cond: OK = False
    print(f"[{status}] {name} {detail}")

def e(t): return cmath.exp(2j*math.pi*t)

# ---------- (1) kernel enumerations ----------
def kernel_count(m, base, height):
    pows = [base**a for a in range(1, m+1)]
    nz = 0
    example = None
    for c in itertools.product(range(-height, height+1), repeat=m):
        if any(c) and sum(ca*p for ca, p in zip(c, pows)) == 0:
            nz += 1
            if example is None: example = c
    return nz, example

for m in (6, 8):
    nz3, _ = kernel_count(m, 3, 2)
    report(f"ternary height-2 kernel trivial, m={m}", nz3 == 0, f"(nonzero solutions: {nz3} of 5^{m}={5**m})")
    nz2, ex2 = kernel_count(m, 2, 2)
    report(f"binary height-2 kernel NONtrivial (aliasing), m={m}", nz2 > 0, f"(nonzero solutions: {nz2}; e.g. {ex2})")
for m in (8, 12):
    nz1, _ = kernel_count(m, 2, 1)
    report(f"binary height-1 dissociativity, m={m}", nz1 == 0, f"(nonzero solutions: {nz1} of 3^{m}={3**m})")
# general principle b = h+1 minimal: base h fails at height h (witness -h*b^1 + 1*b^2? use c_1=-b?):
for h, b in ((2,2), (3,3)):
    nz, ex = kernel_count(5, b, h)
    report(f"base b=h={b} fails at height {h}", nz > 0, f"e.g. {ex}")
for h, b in ((2,3), (3,4)):
    nz, _ = kernel_count(5, b, h)
    report(f"base b=h+1={b} carry-free at height {h}", nz == 0)

# ---------- (2) the lift identity, exact combinatorial check ----------
def identity_check(m, trials=3, seed=1):
    rng = random.Random(seed)
    pow2 = {a: 2**a for a in range(1, m+1)}
    pow3 = {a: 3**a for a in range(1, m+1)}
    X = list(itertools.product((0,1), repeat=m))           # x[i] = bit a=i+1
    binv = {x: sum(x[a-1]*pow2[a] for a in range(1, m+1)) for x in X}
    terv = {x: sum(x[a-1]*pow3[a] for a in range(1, m+1)) for x in X}
    report(f"binary injectivity m={m}", len(set(binv.values())) == 2**m)
    subs2 = list(itertools.combinations(range(1, m+1), 2))  # 2-subsets of {1..m}
    SA = {A: pow2[A[0]]+pow2[A[1]] for A in subs2}
    TA = {A: pow3[A[0]]+pow3[A[1]] for A in subs2}
    report(f"S_A distinct across 2-sets m={m}", len(set(SA.values())) == len(subs2))

    fs = []
    for t in range(trials):
        fs.append(("random%d" % t,
                   {x: complex(rng.gauss(0,1), rng.gauss(0,1)) for x in X}))
    fs.append(("constant1", {x: 1.0+0j for x in X}))
    delta = {x: 0j for x in X}; delta[X[len(X)//3]] = 1.0+0j
    fs.append(("delta", delta))

    for name, f in fs:
        # LHS: sum over ordered (A,B) of 2-sets; joint integer frequency match,
        # binary AND ternary simultaneously.  No use of the c=0 theorem.
        LHS = 0j
        for A in subs2:
            for B in subs2:
                d = {}
                for y in X:
                    k = (binv[y]+SA[B], terv[y]+TA[B])
                    d[k] = d.get(k, 0j) + f[y].conjugate()
                for x in X:
                    k = (binv[x]+SA[A], terv[x]+TA[A])
                    if k in d: LHS += f[x]*d[k]
        LHS /= 2**m
        # RHS pieces (Boolean sums, bit-masked):
        diag = math.comb(m,2) * sum(abs(v)**2 for v in f.values()) / 2**m
        D1 = 0j   # ordered one-exchange: x_a=1, x_b=0, y = x - e_a + e_b
        for a in range(1, m+1):
            for b in range(1, m+1):
                if a == b: continue
                for x in X:
                    if x[a-1] == 1 and x[b-1] == 0:
                        y = list(x); y[a-1] = 0; y[b-1] = 1
                        D1 += f[x]*f[tuple(y)].conjugate()
        D1 /= 2**m
        D2 = 0j   # ordered disjoint (A,B): x=1 on A, 0 on B, y = x - 1_A + 1_B
        for A in subs2:
            for B in subs2:
                if set(A) & set(B): continue
                for x in X:
                    if x[A[0]-1]==1 and x[A[1]-1]==1 and x[B[0]-1]==0 and x[B[1]-1]==0:
                        y = list(x); y[A[0]-1]=0; y[A[1]-1]=0; y[B[0]-1]=1; y[B[1]-1]=1
                        D2 += f[x]*f[tuple(y)].conjugate()
        D2 /= 2**m
        RHS = D2 + (m-2)*D1 + diag
        err = abs(LHS - RHS)
        scale = max(1.0, abs(LHS))
        report(f"lift identity m={m} f={name}", err/scale < 1e-9,
               f"LHS={LHS:.6f} RHS={RHS:.6f} |err|={err:.2e}")

for m in (6, 8):
    identity_check(m)

# ---------- (3) doubling identity G~ = (F~^2 - H2~)/2 ----------
rng = random.Random(7)
for m in (6, 8):
    subs2 = list(itertools.combinations(range(1, m+1), 2))
    worst = 0.0
    for _ in range(20):
        th, ph = rng.random(), rng.random()
        F = sum(e(2**a*th + 3**a*ph) for a in range(1, m+1))
        H2 = sum(e(2**(a+1)*th + 2*3**a*ph) for a in range(1, m+1))
        G = sum(e((2**A[0]+2**A[1])*th + (3**A[0]+3**A[1])*ph) for A in subs2)
        worst = max(worst, abs(G - (F*F - H2)/2))
    report(f"doubling identity m={m}", worst < 1e-8, f"worst |err|={worst:.2e}")

# ---------- (5) MGF sanity (lemma proved analytically; Riemann-sum spot check) ----------
N = 1 << 14
for m in (6,):
    for lam in (0.3, 1.0, 2.5):
        for trial in range(3):
            ph = rng.random(); w = e(rng.random())
            c = [lam * w.conjugate() * e(3**a * ph) for a in range(1, m+1)]
            tot = 0.0
            for j in range(N):
                th = (j + 0.5)/N
                tot += math.exp(sum((ca * e(2**a*th)).real for a, ca in zip(range(1, m+1), c)))
            lhs = tot/N
            rhs = math.exp(0.5*sum(abs(ca)**2 for ca in c))
            report(f"MGF m={m} lam={lam} trial={trial}", lhs <= rhs*(1+1e-6),
                   f"lhs={lhs:.6f} <= e^(m lam^2/2)={rhs:.6f}")

print("\nALL PASS" if OK else "\nSOME CHECKS FAILED")
