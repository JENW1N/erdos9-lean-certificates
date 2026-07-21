# FABLE_JOHNSON2_ANALYTIC numeric certificate
# Checks: (A) DMR base-2 prefactor identity; (B) uniformity-window exponent algebra
# (relative error direction for eta0 < 1/4 vs > 1/4, both log conventions);
# (C) block-differencing: main-term ratio -> 1/2, Gaussian shift ratio -> 1,
# no cancellation; (D) binomial local-CLT relative error at Delta = L_m;
# (E) terminal-band arithmetic H_m^4 * m = m^4/log^4 m and theta = 3/4 sharpness.
import math

ok = True
def check(name, cond, detail=""):
    global ok
    print(("PASS " if cond else "FAIL ") + name + (" | " + detail if detail else ""))
    ok = ok and cond

# (A) prefactor: pi(x)/sqrt(2*pi*s_b*log_b x) with s_2 = (4-1)/12 = 1/4 equals pi(x)/sqrt(pi*d/2)
for d in (100, 10**4, 10**6):
    lhs = math.sqrt(2*math.pi*0.25*d); rhs = math.sqrt(math.pi*d/2)
    check(f"A prefactor d={d}", abs(lhs-rhs) < 1e-9*rhs)
# Gaussian: exp(-(K-d/2)^2/(2*s2*d)) = exp(-2*(K-d/2)^2/d)
for d, K in ((1000, 520), (1000, 480), (10**5, 50200)):
    lhs = math.exp(-(K-d/2)**2/(2*0.25*d)); rhs = math.exp(-2*(K-d/2)**2/d)
    check(f"A gaussian d={d},K={K}", abs(lhs-rhs) < 1e-12*max(rhs,1e-300))

# (B) relative error r(d) = d^{-1/2+eps} / exp(-2 L^2/d), L = sqrt(eta0 * m * ln m), m = d-4
def relerr(d, eta0, eps, base2=False):
    m = d - 4
    lg = math.log(m)/math.log(2) if base2 else math.log(m)
    L = math.sqrt(eta0*m*lg)
    return d**(-0.5+eps) * math.exp(2*L*L/d)
eps = 0.01
for eta0, should_decrease in ((0.10, True), (0.24, True), (0.245-eps/2, True), (0.26, False), (0.30, False)):
    r1, r2 = relerr(10**6, eta0, eps), relerr(10**9, eta0, eps)
    check(f"B nat-log eta0={eta0} {'shrinks' if should_decrease else 'grows'}",
          (r2 < r1) == should_decrease, f"r(1e6)={r1:.3e} r(1e9)={r2:.3e}")
# log2 convention threshold ln2/4
# effective threshold with fixed eps: eta0 < (1/4 - eps/2)*ln2 = 0.16982 at eps=0.01
for eta0, should_decrease in ((0.16, True), (0.169, True), (0.171, False), (0.19, False)):
    r1, r2 = relerr(10**6, eta0, eps, True), relerr(10**9, eta0, eps, True)
    check(f"B log2 eta0={eta0} {'shrinks' if should_decrease else 'grows'}",
          (r2 < r1) == should_decrease, f"r(1e6)={r1:.3e} r(1e9)={r2:.3e}")
# exact algebra: r(d) = m^{2*eta0*(1+o(1))} * d^{-1/2+eps}; exponent check at large d
d = 10**8; m = d-4; eta0 = 0.2
r = relerr(d, eta0, eps)
pred = m**(2*eta0) * d**(-0.5+eps)   # up to (m/d)-correction exp(-2 eta0 ln m *4/d) ~ 1
check("B exponent identity", abs(math.log(r) - math.log(pred)) < 1e-4,
      f"log r={math.log(r):.6f} log pred={math.log(pred):.6f}")

# (C) block differencing at x=2^d vs 2^{d-1}, Delta = K - d/2 up to +-L
def li_ratio(d):  # pi(2^{d-1})/pi(2^d) ~ (1/2)*d/(d-1)
    return 0.5*d/(d-1)
for d in (10**4, 10**6):
    m = d-4
    for sgn in (+1,-1):
        L = sgn*math.sqrt(0.2*m*math.log(m))
        G_top = math.exp(-2*L*L/d)
        G_bot = math.exp(-2*(L+0.5)**2/(d-1))
        ratio_main = li_ratio(d)*math.sqrt(d/(d-1))*G_bot/G_top
        # main-term ratio must -> 1/2, i.e. differenced main term ~ (1/2) top main term
        check(f"C ratio d={d} sgn={sgn:+d}", abs(ratio_main-0.5) < 3*math.sqrt(math.log(d)/d)+0.5*math.sqrt(0.2*math.log(m)/m)*2,
              f"ratio={ratio_main:.6f}")
        check(f"C gauss-shift d={d} sgn={sgn:+d}", abs(G_bot/G_top-1) < 4*math.sqrt(0.2*math.log(m)/m)+3*math.log(d)/d,
              f"G_bot/G_top={G_bot/G_top:.6f}")

# (D) binomial slice vs Gaussian at Delta = L_m (eta0 = 0.2), m moderate
from math import lgamma
def logC(m,k): return lgamma(m+1)-lgamma(k+1)-lgamma(m-k+1)
for m in (10**4, 10**5):
    L = math.sqrt(0.2*m*math.log(m)); k = round(m/2 + L)
    exact = logC(m,k) - m*math.log(2)
    gauss = 0.5*math.log(2/(math.pi*m)) - 2*(k-m/2)**2/m
    check(f"D binomial m={m}", abs(exact-gauss) < 5*(math.log(m)**2)/m + 4/math.sqrt(m)*0 + 0.01,
          f"|log ratio|={abs(exact-gauss):.3e} bound~{5*(math.log(m)**2)/m:.3e}")

# (E) terminal band arithmetic
for m in (10**3, 10**6):
    H = m**0.75/math.log(m)
    check(f"E H^4*m identity m={m}", abs(H**4*m - m**4/math.log(m)**4) < 1e-6*m**4/math.log(m)**4)
# sharpness in log-domain: log(H^4*m/m^4) = (4*theta-3)*ln m - 4*ln ln m;
# theta=3/4 -> -4 ln ln m -> -inf always; theta>3/4 eventually grows
# (crossover ln m where (4*theta-3)*ln m = 4*ln ln m; ~ e^90 at theta=0.8).
f_th = lambda th, lnm: (4*th-3)*lnm - 4*math.log(lnm)
check("E theta=0.75 -> -inf", f_th(0.75,200) < f_th(0.75,90) < f_th(0.75,20) < 0,
      f"{f_th(0.75,20):.2f}, {f_th(0.75,90):.2f}, {f_th(0.75,200):.2f}")
check("E theta=0.80 eventually grows", f_th(0.80,200) > 0 > f_th(0.80,20),
      f"{f_th(0.80,20):.2f} -> {f_th(0.80,200):.2f} (crossover ln m = 90)")

print("\nALL CHECKS " + ("PASS" if ok else "FAIL"))
