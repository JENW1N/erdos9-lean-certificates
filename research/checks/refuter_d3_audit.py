# refuter_d3_audit.py — ADVERSARIAL independent recomputation for FABLE_R3EPS_D3.md
# Fresh code, no import from r3eps_d3_check.py. Exact Fractions throughout.
#
# Recomputes (independently):
#   [A] D3.1 polarization split + D3.2 row laws (their displays, re-derived)
#   [B] D3.3 identities (i)-(iii) (their display, re-derived)
# New audit displays (not in their script):
#   [G1] spend mismatch: mechanism spend = D2 = 16b1+64C0^2 b2, claimed spend = 2d.
#        v2(D2-2d) vs v2(16qloc) vs v2(S2); where the k=2 residual slot DIFFERS
#        between mechanism-residual S2 and claimed residual 16qloc.
#   [G2] tied rows are b2-shadows: closed forms
#        D3 - 256*C0*b2 = -64 d C0^3/(3 u^3)   (v2 = rho+6, gap 2 above the rho+4 unit)
#        D4 - 256*b2    = 128 d C0^2 W^2/u^4   (v2 = 3rho+11: quartic is PURE b2-shadow)
#   [G3] twist regeneration: on the selection-tuned twist class xi = -D1 the
#        z~-chart quadratic of phi_d + xi*z is exactly D2 (back at rho+1):
#        64 C0^2 b2 - 2*xi/C0 |_{xi=-D1} = D2, v2 = rho+1.
#   [S2LAW] S2 is CENTER-FREE: v2(S2) = rho + v2(Sig) + 4 at every center (no
#        e-stratification) — a different law than q_loc's (e-stratified).
from fractions import Fraction as Fr

def v2(q):
    if q == 0: return None
    n, den = q.numerator, q.denominator
    r = 0
    while n % 2 == 0: n //= 2; r += 1
    while den % 2 == 0: den //= 2; r -= 1
    return r

def v2i(n):
    if n == 0: return None
    r = 0
    while n % 2 == 0: n //= 2; r += 1
    return r

def ell_row(c, j):
    # Taylor coefficient of z^j of (1/4)log(1+4(c+z)) about z=0
    return Fr((-1)**(j+1) * 4**(j-1), 1) / (Fr(j) * Fr(1+4*c)**j)

def H2_row2(c):
    # tail germ H2 second Taylor coefficient (P1 s=2): c(1+2c)/(1+4c)^2
    return Fr(c*(1+2*c), 1) / Fr(1+4*c)**2

germs = []
for (A, Ap) in [(243,245),(1,3),(5,7),(3,5),(7,11),(17,21),(5,13),(11,19),(3,35),(7,39)]:
    d = Ap - A; rho = v2i(d)
    for eta in (1,3):
        germs.append((A, Ap, d, rho, 2**(rho+1)*eta))

centers = list(range(10))
fails = []; nchk = 0
g1_diff = 0; g1_same_val = 0; g1_rows = []
def CK(cond, tag, *info):
    global nchk
    nchk += 1
    if not cond: fails.append((tag,)+info)

for (A, Ap, d, rho, v) in germs:
    Sig = A + Ap; vS = v2i(Sig)
    for x0 in centers:
        X0 = 1+4*x0; C0 = X0-2*v; W = 2*v
        u = Fr(X0*(X0-4*v))
        e = v2i(x0)  # None means x0=0 (treat as e>=2 bucket)
        # y-chart rows of phi_d = -(d/8) log(Y - W^2) about Y0 (u = Y0 - W^2)
        b = {j: -Fr(d,8)*Fr((-1)**(j-1),1)/(Fr(j)*u**j) for j in range(1,7)}
        D = {k: -Fr(d,2)*(ell_row(x0,k)+ell_row(x0-v,k)) for k in range(1,7)}
        S = {k:  Fr(Sig,2)*(ell_row(x0,k)-ell_row(x0-v,k)) for k in range(1,7)}
        # [A] split + row laws
        for k in range(1,7):
            afull = A*ell_row(x0,k) - Ap*ell_row(x0-v,k)
            CK(D[k]+S[k] == afull, "A-split", A,Ap,x0,k)
            CK(v2(D[k]) == rho+2*(k-1)-v2i(k), "A-Dk", A,Ap,x0,k,v2(D[k]))
            CK(v2(S[k]) == rho+vS+2*k, "A-Sk", A,Ap,x0,k,v2(S[k]))
        # [B] fold identities (i)-(iii)
        CK(8*C0*b[1] == D[1], "B-i", A,Ap,x0)
        CK(16*b[1] == -Fr(2*d)/u and v2(16*b[1]) == rho+1, "B-ii", A,Ap,x0)
        CK(64*C0*C0*b[2] == Fr(4*d*C0*C0)/u**2 and v2(64*C0*C0*b[2]) == rho+2, "B-iii", A,Ap,x0)
        CK(D[2] == 16*b[1] + 64*C0*C0*b[2], "B-D2", A,Ap,x0)
        # leg identity (R3.4) re-derived
        qloc = A*H2_row2(x0) - Ap*H2_row2(x0-v)
        a2full = D[2]+S[2]
        CK(a2full == 2*d + 16*qloc, "B-leg", A,Ap,x0)
        # [G1] spend mismatch
        mism = D[2] - 2*d          # mechanism spend minus claimed spend
        res_mech  = S[2]           # residual if spend = D2 (the displayed mechanism)
        res_claim = 16*qloc        # residual claimed in §5
        CK(res_claim - res_mech == mism, "G1-alg", A,Ap,x0)
        vm, vc = v2(res_mech), v2(res_claim)
        if vm != vc: g1_diff += 1
        else: g1_same_val += 1
        g1_rows.append((A,Ap,d,rho,x0,e,v2(mism),vm,vc))
        # [S2LAW] center-free law for the mechanism residual
        CK(v2(S[2]) == rho+vS+4, "S2LAW", A,Ap,x0,v2(S[2]))
        # [G2] tied rows are b2-shadows (closed forms, derived by hand)
        CK(D[3] - 256*C0*b[2] == -Fr(64*d*C0**3,3)/u**3, "G2-D3", A,Ap,x0)
        CK(v2(D[3] - 256*C0*b[2]) == rho+6, "G2-D3v", A,Ap,x0)
        CK(D[4] - 256*b[2] == Fr(128*d*C0*C0*W*W)/u**4, "G2-D4", A,Ap,x0)
        CK(v2(D[4] - 256*b[2]) == 3*rho+11, "G2-D4v", A,Ap,x0)
        # leading contents of the tied rows ARE the shadows of b2:
        CK(v2(256*C0*b[2]) == rho+4 == v2(D[3]), "G2-D3lead", A,Ap,x0)
        CK(v2(256*b[2]) == rho+4 == v2(D[4]), "G2-D4lead", A,Ap,x0)
        # [G3] twist shadow regeneration on the tuned class xi = -D1
        xi = -D[1]
        zt2 = 64*C0*C0*b[2] - 2*xi/Fr(C0)   # z~^2 coefficient of phi_d + xi*z in z~-chart
        CK(zt2 == D[2], "G3-id", A,Ap,x0)
        CK(v2(zt2) == rho+1, "G3-v", A,Ap,x0, v2(zt2))
        # exact series check of the z~^2 coefficient via composition to order 3:
        # z(z~) = z~ - 2 z~^2/C0 + 8 z~^3/C0^2 - ...  (inverse of z~ = z + 2 z^2/C0)
        # phi_d z-rows: D[1] z + D[2] z^2 + D[3] z^3; xi*z
        c1, c2, c3 = Fr(1), -Fr(2,C0), Fr(8,C0*C0)
        # compose P(z) = (D1+xi) z + D2 z^2 + D3 z^3 with z = c1 t + c2 t^2 + c3 t^3
        t2 = (D[1]+xi)*c2 + D[2]*c1*c1
        CK(t2 == zt2, "G3-series", A,Ap,x0)

print("independent audit checks:", nchk, " FAILURES:", len(fails))
for f in fails[:20]: print("  ", f)

# ---- G1 landing-slot table: where does the k=2 residual valuation differ? ----
print()
print("[G1] k=2 residual slot: mechanism residual S2 vs claimed residual 16*qloc")
print("     (valuations relative to rho; e = v2(x0), None = x0=0)")
diff_by_e = {}
for (A,Ap,d,rho,x0,e,vmis,vm,vc) in g1_rows:
    key = ('e=0' if e==0 else 'e=1' if e==1 else 'e>=2')
    st = diff_by_e.setdefault(key, [0,0])
    st[0] += 1
    if vm != vc: st[1] += 1
for k in sorted(diff_by_e):
    tot, dif = diff_by_e[k]
    print(f"     {k:5s}: centers {tot:3d}, valuation of k=2 slot DIFFERS in {dif:3d}")
ex = [r for r in g1_rows if r[5]==0][:4] + [r for r in g1_rows if r[5]==1][:4]
print("     examples (A,A',x0): v2(D2-2d), v2(S2), v2(16qloc), rho:")
for (A,Ap,d,rho,x0,e,vmis,vm,vc) in ex:
    print(f"       ({A},{Ap},x0={x0},e={e}): v2(D2-2d)={vmis}, v2(S2)={vm}, v2(16qloc)={vc}, rho={rho}")
