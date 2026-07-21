from fractions import Fraction as F

# ranges: M = X^mu, V = M^sigma, q = X^rho
# saturation: rho < mu*(2*sigma - 1)  <=>  V^2 > q*M  <=>  q1 = V^2/M > q

sigma = F(7,10)
# (1) binding configuration mu=1/2, rho=2/15: saturated?
mu, rho = F(1,2), F(2,15)
q1 = mu*(2*sigma-1)          # exponent of V^2/M
assert q1 == F(1,5) and q1 > rho, (q1, rho)
print("binding config: q1 exp =", q1, "> rho =", rho, "-> SATURATED, ratio X^", q1-rho)
assert q1 - rho == F(1,15)

# (2) at sigma=7/10, floor conductor rho=2/15+: saturated mu-range = mu > rho/(2s-1)
print("saturation threshold mu at rho=2/15:", F(2,15)/(2*sigma-1))  # = 1/3 -> ALL mu in [1/2,1]
print("saturation threshold mu at rho=17/60:", F(17,60)/(2*sigma-1)) # = 17/24
assert F(2,15)/(2*sigma-1) == F(1,3)
assert F(17,60)/(2*sigma-1) == F(17,24)
# region cannot be emptied: sup_mu mu(2s-1) at mu=1 is 2/5 > 17/60
assert F(2,5) > F(17,60)

# (3) tool deficits vs b=2 need X^{2-2sigma}, conductor-blind:
# tool k=1 (hybrid MVT): R << X^{1+mu(1-2s)} for mu<=1 -> deficit d1=(1-mu)(2s-1)
# tool k=2 (square + MVT, valid mu>=1/2): R << X^{2mu(2-2s)} -> deficit d2=(2mu-1)(2-2s)
d1 = lambda m,s: (1-m)*(2*s-1)
d2 = lambda m,s: (2*m-1)*(2-2*s)
# zero deficits at edges:
assert d1(F(1),sigma)==0 and d2(F(1,2),sigma)==0
# worst point: d1=d2 -> mu* = 1/(3-2s), Delta* = (2s-1)(2-2s)/(3-2s)
mustar = 1/(3-2*sigma); assert mustar == F(5,8)
Dstar = (2*sigma-1)*(2-2*sigma)/(3-2*sigma); assert Dstar == F(3,20)
assert d1(mustar,sigma)==Dstar==d2(mustar,sigma)
print("worst interior point at sigma=7/10: mu* =", mustar, " deficit X^", Dstar)
# with rho0 -> 17/60 the saturated set is mu>17/24 > 5/8; deficit sup at mu->17/24:
d_at = min(d1(F(17,24),sigma), d2(F(17,24),sigma)); print("deficit at mu=17/24:", d_at)
assert d_at == F(7,60)
# 2/5 - 17/60 = 7/60 consistency (capped-polarization miss = saturation ratio at mu=1)
assert F(2,5)-F(17,60) == F(7,60)

# (4) strip sweep of unconstrained worst deficit
for s in [F(3,5),F(7,10),F(3,4),F(25,32)]:
    print("sigma",s,"mu*",1/(3-2*s),"Delta*",(2*s-1)*(2-2*s)/(3-2*s))

# (5) beta: case-1 (V^2>X) <=> 2*s*mu>1; at sigma=7/10: mu>5/7; Q_I ~ X < V^2 (floor regime)
assert 1/(2*sigma) == F(5,7)
# at U0: Q_I ~ max(q,V^2) >= V^2 always: case2 Q_I=V^2 (#j~1), case3 V^2<=q<=Q_I
# 86(6) display self-consistency: #h*#j = (M/q1)*(Q_I/(q1*M)) = Q_I/q1^2 = Q_I*M^2/V^4 at q1=V^2/M
# as printed "#j = Q_I/(q1 M) * M" would give Q_I*M^3/V^4 -- factor-M typo confirmed.
print("all checks pass")
