#!/usr/bin/env python3
# Re-run of the two failed items with exact rational phase reduction.
import math, cmath, random
random.seed(7)
# 1) GPT-9B witness event threshold: smallest m with m*(2a-rho^2) > 1, gap = 882639/1e14
m0 = 10**14 // 882639 + 1
print("GPT9B 18167/1e5 witness: event inclusion for all m >=", m0,
      "(~1.13e8):", "PASS" if 1.13e8 < m0 < 1.14e8 and m0*882639 > 10**14 and (m0-1)*882639 <= 10**14 else "FAIL")
# 2) pair identity F^2 = 2H + F_{Q,2} with EXACT rational angles: theta=j/D, t=k/D
ok = True
for m in (3,5):
    Q = m*m+1; D = 999983  # prime denominator
    for _ in range(10):
        j = random.randrange(D); k = random.randrange(D)
        def e_int(freq_theta, freq_t):
            ph = (freq_theta*j + freq_t*k) % D          # exact integer mod
            return cmath.exp(2j*math.pi*ph/D)
        F  = sum(e_int(2**(a+1), Q**(a+1)) for a in range(m))
        F2 = sum(e_int(2**(a+2), 2*Q**(a+1)) for a in range(m))
        H  = sum(e_int(2**(a+1)+2**(b+1), Q**(a+1)+Q**(b+1))
                 for a in range(m) for b in range(a+1,m))
        if abs(F*F - (2*H+F2)) > 1e-10*(1+abs(F)**2): ok = False
print("pair identity F^2 == 2H + F_{Q,2} exact-angle check m=3,5:", "PASS" if ok else "FAIL")
# 3) bonus: 2|H| <= |F|^2 + m pointwise on the same samples
ok2 = True
for m in (3,5):
    Q = m*m+1; D = 999983
    for _ in range(200):
        j = random.randrange(D); k = random.randrange(D)
        F  = sum(cmath.exp(2j*math.pi*(((2**(a+1))*j + (Q**(a+1))*k) % D)/D) for a in range(m))
        H  = sum(cmath.exp(2j*math.pi*(((2**(a+1)+2**(b+1))*j + (Q**(a+1)+Q**(b+1))*k) % D)/D)
                 for a in range(m) for b in range(a+1,m))
        if 2*abs(H) > abs(F)**2 + m + 1e-9: ok2 = False
print("event bound 2|H| <= |F|^2 + m (400 samples):", "PASS" if ok2 else "FAIL")
