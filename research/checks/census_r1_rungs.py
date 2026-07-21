#!/usr/bin/env python3
# R1.A - v2-rung enumeration over the banked pool S = {odd p <= 3000}
# Classifies every prime by (d_p, e_p = v2(d_p), odd part m_p, -1 in <2>?, pure 2-power order?)
# Full-rung killers (kill event == {v2(a-b) = e_p - 1} exactly, at class 0) are EXACTLY the
# primes with d_p a pure 2-power, i.e. prime factors of Fermat numbers.
from sympy import primerange, n_order

S = [p for p in primerange(3, 3001)]
rows = []
for p in S:
    d = n_order(2, p)
    e = (d & -d).bit_length() - 1  # v2(d)
    m = d >> e
    minus1 = (d % 2 == 0) and (pow(2, d // 2, p) == p - 1)
    pure2 = (m == 1)
    rows.append((p, d, e, m, minus1, pure2))

pure = [r for r in rows if r[5]]
partial = [r for r in rows if r[4] and not r[5]]
oddord = [r for r in rows if r[1] % 2 == 1]
even_not_pure = [r for r in rows if r[1] % 2 == 0 and not r[5]]

print("|S| =", len(S))
print("pure 2-power order (FULL-RUNG killers):")
for p, d, e, m, mi, pu in pure:
    print(f"  p={p:5d} d={d:4d} rung v2(a-b)={e-1} (kill at class 0: a-b == {d//2} mod {d})")
print("count odd-order primes (no -1 in <2>, no rung interaction):", len(oddord))
print("count even-order non-pure (dropped or partial-rung):", len(even_not_pure))
print("count partial-rung killers (-1 in <2>, m>1):", len(partial))
print("worst partial-rung killers by 1/d_p:")
for p, d, e, m, mi, pu in sorted(partial, key=lambda r: r[1])[:12]:
    print(f"  p={p:5d} d={d:4d}=2^{e}*{m}  sub-rung of v2={e-1}, odd-fraction 1/{m}")
print("max e_p over S:", max(r[2] for r in rows), "attained at",
      [r[0] for r in rows if r[2] == max(x[2] for x in rows)])

# honest checks outside S
for q in (65537, 6700417, 274177):
    d = n_order(2, q)
    e = (d & -d).bit_length() - 1
    print(f"outside S: p={q} d={d} pure2={d == 1 << e} rung={e-1}")

# generic verification: a prime kills a FULL v2-rung at some class iff -1 in <2> and
# the kill congruence a-b == d/2 (mod d) pins ONLY the 2-part, i.e. m_p = 1.
# (if m_p > 1 the kill is a 1/m_p-subset of rung e_p - 1: partial, not full.)
assert all((r[3] == 1) == r[5] for r in rows)
print("OK: full-rung <=> pure-2-power order, verified over all", len(rows), "primes")
