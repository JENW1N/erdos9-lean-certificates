#!/usr/bin/env python3
"""
U7 mod-3 global-variance wall check (W18-GLOBALVAR candidate).

Verifies, with ACTUAL primes at X = 10^7:
  (a) the case table: 2^a mod 3 = (-1)^a; pair-sum classes mod 6
      (s = 2^a+2^b, a,b >= 1 => s even):
        s === 0 (mod 6)  <=>  one exponent even, one odd   (2EO ordered pairs)
        s === 2 (mod 6)  <=>  both exponents even          (E^2 ordered pairs)
        s === 4 (mod 6)  <=>  both exponents odd           (O^2 ordered pairs)
  (b) class means of R^nu_X(n) = sum_{1<=a,b<=L} nu(n - 2^a - 2^b),
      nu = log-weighted prime indicator, over odd n in (X/2, X],
      per class n mod 6 in {1,3,5}.  Model (2,3-local factors only,
      admissible pair weight 6/phi(6) = 3):
        mu_1 = 3(2EO + E^2),  mu_3 = 3(E^2 + O^2),  mu_5 = 3(2EO + O^2)
      (E = floor(L/2) even exponents in [1,L], O = ceil(L/2) odd).
      Asymptotically (E=O=L/2): (9/4, 3/2, 9/4) L^2; grand mean = 2L^2 EXACT
      (identity 2(E^2+O^2) + 4EO = 2(E+O)^2).
  (c) between-class variance: sum over odd n <= X-window of
      (classmean - grandmean)^2 = (X/6)*[dev1^2+dev3^2+dev5^2] -> X L^4/16
      asymptotically ((1/4)^2 + (1/2)^2 + (1/4)^2 = 3/8; (X/6)(3/8) = X/16).
"""
import numpy as np

X = 10**7

# ---------- (a) case table, exact, small brute force ----------
print("== (a) case table ==")
ok_pow = all(pow(2, a, 3) == (1 if a % 2 == 0 else 2) for a in range(1, 200))
print(f"2^a mod 3 == (-1)^a  (a=1..199): {ok_pow}")
tab = {}
for a in range(1, 30):
    for b in range(1, 30):
        s6 = (2**a + 2**b) % 6
        par = (a % 2, b % 2)  # 0=even,1=odd
        tab.setdefault(s6, set()).add(par)
print("s mod 6 -> parity patterns (0=even exp, 1=odd exp):")
for k in sorted(tab):
    print(f"  s={k} mod 6 : {sorted(tab[k])}")
assert tab[0] == {(0, 1), (1, 0)}       # mixed parity
assert tab[2] == {(0, 0)}               # both even
assert tab[4] == {(1, 1)}               # both odd
assert set(tab) == {0, 2, 4}
print("case table CONFIRMED: 0<->2EO, 2<->E^2, 4<->O^2\n")

# ---------- sieve + nu array ----------
print("== sieving to X =", X, "==")
sieve = np.ones(X + 1, dtype=bool)
sieve[:2] = False
for p in range(2, int(X**0.5) + 1):
    if sieve[p]:
        sieve[p * p:: p] = False
nu = np.zeros(X + 1, dtype=np.float64)
pr = np.nonzero(sieve)[0]
nu[pr] = np.log(pr)
print(f"pi(X) = {len(pr)}")

# ---------- (b) R^nu over the window ----------
# window (X/2, X]; exponents 1..L with 2^(L+1) <= X/2 so n - s > 0 always
L = 1
while 2 ** (L + 2) <= X // 2:
    L += 1
# now 2^(L+1) <= X/2 < 2^(L+2)... recompute cleanly:
L = int(np.floor(np.log2(X / 4)))          # 2*2^L = 2^(L+1) <= X/2
assert 2 ** (L + 1) <= X // 2
E = L // 2            # even exponents in [1,L]
O = L - E             # odd exponents  (= ceil(L/2))
print(f"L = {L}, E = {E} (even), O = {O} (odd), max s = {2**(L+1)}")

n_lo, n_hi = X // 2 + 1, X
ns = np.arange(n_lo, n_hi + 1, dtype=np.int64)
odd_mask = (ns % 2 == 1)
ns_odd = ns[odd_mask]
R = np.zeros(len(ns), dtype=np.float64)
for a in range(1, L + 1):
    for b in range(a, L + 1):
        w = 2.0 if a != b else 1.0        # ordered-pair multiplicity
        s = 2 ** a + 2 ** b
        R += w * nu[n_lo - s: n_hi - s + 1]
R_odd = R[odd_mask]

# class means, empirical vs model
L2 = float(L * L)
mu_model = {1: 3.0 * (2 * E * O + E * E),
            3: 3.0 * (E * E + O * O),
            5: 3.0 * (2 * E * O + O * O)}
print("\n== (b) class means over odd n in (X/2, X] ==")
print(f"{'class':>6} {'emp/L^2':>10} {'model/L^2':>10} {'asympt':>8} {'emp/model':>10}")
emp = {}
for c in (1, 3, 5):
    m = ns_odd % 6 == c
    emp[c] = R_odd[m].mean()
    print(f"n={c}(6) {emp[c]/L2:10.4f} {mu_model[c]/L2:10.4f} "
          f"{(2.25 if c != 3 else 1.5):8.2f} {emp[c]/mu_model[c]:10.4f}")
grand_emp = R_odd.mean()
print(f"grand  {grand_emp/L2:10.4f} {2.0:10.4f}   (identity: exactly 2L^2)")

# ---------- (c) between-class variance ----------
print("\n== (c) between-class variance ==")
dev_model = {c: mu_model[c] - 2.0 * L2 for c in (1, 3, 5)}
Vb_model = sum(dev_model[c] ** 2 for c in (1, 3, 5)) / 3.0   # per odd n
Vb_emp = sum((emp[c] - grand_emp) ** 2 for c in (1, 3, 5)) / 3.0
print(f"per-odd-n between-class variance: emp = {Vb_emp:.6g}, "
      f"model(exact E,O) = {Vb_model:.6g}, asympt L^4/8 = {L2*L2/8:.6g}")
print(f"emp/model = {Vb_emp/Vb_model:.4f}")
# audit's normalization: sum over n <= X odd  ~  (X/2)*Vb  vs  X L^4/16
tot_emp = (X / 2) * Vb_emp
print(f"window-extrapolated Sigma (X/2)*Vb = {tot_emp:.4g}  vs  "
      f"X*L^4/16 = {X * L2 * L2 / 16:.4g}   ratio = {tot_emp/(X*L2*L2/16):.4f}")
print("\nWALL CONSEQUENCE: min over constants c of sum_n (R-c)^2 >= between-class"
      "\npart ~ X L^4/16 (law of total variance): any UNCONDITIONED global-model"
      "\nvariance o(X L^4) claim is FALSE; W-conditioning (3 | W) is mandatory.")
