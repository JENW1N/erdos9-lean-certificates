# FABLE_CENSUS_R1 script 1 — rung enumeration + exact constants + member checks
# Exact integer/rational arithmetic throughout (Fraction); floats for display only.
import re, math
from fractions import Fraction as Fr

WS = "/Users/john/Documents/Erdos Problems Attempt"

def is_prime(n):
    if n < 2: return False
    for q in range(2, int(n**0.5)+1):
        if n % q == 0: return False
    return True

def ord2(p):
    d, x = 1, 2 % p
    while x != 1:
        x = (x*2) % p; d += 1
        assert d <= p
    return d

def v2(n):
    k = 0
    while n % 2 == 0: n //= 2; k += 1
    return k

primes = [p for p in range(3, 3001) if is_prime(p)]
assert len(primes) == 429, len(primes)
print("odd primes <= 3000:", len(primes))

info = {}   # p -> (d, v2(d), oddpart)
for p in primes:
    d = ord2(p)
    info[p] = (d, v2(d), d >> v2(d))

# --- classification ---
odd_order  = [p for p in primes if info[p][0] % 2 == 1]
even_order = [p for p in primes if info[p][0] % 2 == 0]
pure_rung  = [p for p in even_order if info[p][2] == 1]   # d = 2^k  <=>  p | 2^(2^(k-1))+1
print("odd-order (no rung possible):", len(odd_order))
print("even-order (rung-kill primes):", len(even_order))
print("pure v2-rung primes (d = 2^k):", pure_rung, "orders", [info[p][0] for p in pure_rung])
assert pure_rung == [3, 5, 17, 257, 641]

# rung stratum k_p = v2(d_p) - 1 ; rung event: v2(t) = k_p AND t/2^{k_p} fixed mod oddpart
from collections import Counter
strat = Counter()
for p in even_order:
    strat[(info[p][1]-1)] += 1
print("rung-stratum census over even-order primes (stratum k: count):",
      dict(sorted(strat.items())))
# which strata contain a pure-rung prime
pure_strata = {info[p][1]-1: p for p in pure_rung}
print("strata owned by pure-rung primes:", pure_strata)
# mixed-rung primes in strata with no in-S pure prime (new kill mass at their 0-classes)
newmass = sorted(p for p in even_order if info[p][2] > 1 and (info[p][1]-1) not in pure_strata)
print("mixed-rung primes in PURE-FREE strata (k=4 or k>=6):",
      [(p, info[p][0], info[p][1]-1) for p in newmass])

# 65537 check
d65537 = ord2(65537)
print("ord_65537(2) =", d65537, " pure rung, stratum", v2(d65537)-1)
assert d65537 == 32

# --- S_1536 pool (R2 §2.1) ---
S1536 = [p for p in primes if 1536 % info[p][0] == 0]
print("S1536 =", S1536, " orders:", [info[p][0] for p in S1536],
      " D =", math.lcm(*[info[p][0] for p in S1536]))
assert S1536 == [3, 5, 7, 13, 17, 97, 193, 241, 257, 641, 673, 769]

# --- exact constants ---
B = [3, 5, 17, 257]
B5 = [3, 5, 17, 257, 641]
W  = lambda L: math.prod([Fr(p, p-1) for p in L])
JF   = Fr(1,16) * W(B)
BF   = math.prod([(1 - Fr(1, info[p][0])) * Fr(p, p-1) for p in B])
print("J_F  = (1/16)*prod p/(p-1)  =", JF, "=", float(JF))
print("B_F  = prod sigma_p(0)      =", BF, "=", float(BF))
print("ratio B_F/J_F =", BF/JF, "=", float(BF/JF))
assert JF == Fr(65535, 524288) and BF/JF == Fr(315, 64)

# five-fold class (adjoin 641): kill mass 15/16 + 1/64 (disjoint strata 0-3 and 5)
J5 = (1 - Fr(15,16) - Fr(1,64)) * W(B5)
B5F = math.prod([(1 - Fr(1, info[p][0])) * Fr(p, p-1) for p in B5])
print("J_{F+641} =", J5, "=", float(J5), "  product form:", float(B5F),
      "  ratio:", float(B5F/J5))
# hypothetical 65537-fold class (all of 3,5,17,257,65537 | c): strata 0-3 and 4
J65537 = (1 - Fr(15,16) - Fr(1,32)) * (W(B) * Fr(65537, 65536))
print("J_{F+65537} =", J65537, "=", float(J65537))
# all six
J6 = (1 - Fr(15,16) - Fr(1,32) - Fr(1,64)) * (W(B5) * Fr(65537,65536))
print("J_{F+65537+641} =", J6, "=", float(J6))

WB5 = W(B5); W1536 = W(S1536); WS_all = W(primes)
print("W_B5 = prod_{B5} p/(p-1) =", WB5, "=", float(WB5))
print("W_1536 =", float(W1536), " crude certified floor 2*W/384^2 =", float(2*W1536/384**2))
print("W_S(429) =", float(WS_all), "  (sup of product observable /2:", float(WS_all), ")")

# --- census member checks ---
mem = []
for line in open(f"{WS}/hunt_e9_second.log"):
    m = re.search(r"E9 MEMBER: m = (\d+)", line)
    if m: mem.append(int(m.group(1)))
mem = sorted(set(mem))
print("census members:", len(mem), " min", mem[0], " max", mem[-1])
assert len(mem) == 111
assert all(m % 2 == 1 and m % 65535 == 0 and m % 65537 != 0 for m in mem)
assert all(m % 641 != 0 for m in mem), "a member IS divisible by 641!"
print("all 111: odd, 65535|m, 65537 never divides, 641 never divides  -- OK")
# extra in-S divisors and in-S1536 divisors
extraS  = {m: [p for p in primes if m % p == 0 and p not in B] for m in mem}
n_extra = sum(1 for m in mem if extraS[m])
print("members with extra in-S divisors:", n_extra, "/111 (R3 said 52)")
extra1536 = {m: [p for p in S1536 if m % p == 0 and p not in B] for m in mem}
n_e1536 = sum(1 for m in mem if extra1536[m])
print("members with extra in-S1536 divisors:", n_e1536, "/111 :",
      sorted({p for v in extra1536.values() for p in v}))
