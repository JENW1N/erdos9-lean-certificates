# ENDGAME GPT-8 / ROLE-SPLIT — the `s=2` same/cross partition is algebraically independent of `s<=1`

Date: 2026-07-21.  Route: exact Walsh-sector triage.  Grades are PROVED /
GAP / REFUTED-AS-ALGEBRAIC-ROUTE.  This note does not use an L-function,
zero-density estimate, Gram matrix, or any quarantined lift statement.

## 0. Result and scope

Split the six degree-two endpoint characters into the two same-side choices
`J=A,B` and the four cross-side choices `|J cap A|=|J cap B|=1`.

1. **PROVED (exact split of K2).**  In the all-pairs extension, the two
   same-side roles give

       K_same = Re((R_x^2-F_2) conjugate(G)),

   while all four cross roles give

       K_cross = -|F R_x-R_{2,x}|^2.

   Thus the two terms in the banked K2 identity are exactly, rather than
   merely analogous to, the `2+4` role split.
2. **PROVED (no physical sign).**  For the native disjoint-label quadratic
   forms, each of `S_same` and `S_cross` takes both signs even on nonnegative
   fields.  The pointwise negativity of `K_cross(theta)` is therefore not a
   usable sign after coefficient extraction.
3. **PROVED (independence from all five low sectors).**  Already at `m=4`
   there are exact integer-valued fields for which the empty sector and each
   of the four individual `s=1` role sums vanish, while either `S_same` or
   `S_cross` is independently `+4` or `-4` and the other degree-two slice is
   zero.  Hence neither positive role fraction is an exact linear
   combination of, nor absolutely dominated solely by, the already-closed
   `s<=1` sector sums.

This is a fail-closed algebraic obstruction, not an arithmetic obstruction
specific to primes.  It closes **0%** of T1--T5 and proves no positive-density
label theorem.  A successful `2/6` or `4/6` closure still requires arithmetic
cancellation.

## 1. Native quadratic forms

Use indices `0,...,m-1`, put

    epsilon_j(x)=(-1)^{x_j},
    h_{A,B}=sum_{b in B}2^b-sum_{a in A}2^a,

and extend a real field `g` by zero outside `[0,2^m)`.  Write each two-set in
increasing order, `A=(a_1<a_2)` and `B=(b_1<b_2)`.  Over ordered disjoint
labels `(A,B)`, define the seven unnormalized native forms

    S_0(g)    = sum_{A,B,x} g(x)g(x+h),
    S_Ai(g)   = sum_{A,B,x} g(x)g(x+h)(-epsilon_{a_i}(x)),  i=1,2,
    S_Bi(g)   = sum_{A,B,x} g(x)g(x+h)(+epsilon_{b_i}(x)),  i=1,2,
    S_same(g) = sum_{A,B,x} g(x)g(x+h)
                  [epsilon_{a_1}(x)epsilon_{a_2}(x)
                   +epsilon_{b_1}(x)epsilon_{b_2}(x)],
    S_cross(g)= sum_{A,B,x} g(x)g(x+h)
                  [-(epsilon_{a_1}(x)+epsilon_{a_2}(x))
                    (epsilon_{b_1}(x)+epsilon_{b_2}(x))].       (1.1)

The common endgame factor `1/(16*2^m)` and a layer collar may be inserted
without changing any role identity.  If the four signed role bits are

    u=(-epsilon_{a_1},-epsilon_{a_2},
        epsilon_{b_1}, epsilon_{b_2}),

then

    e_2(u)= [epsilon_{a_1}epsilon_{a_2}
             +epsilon_{b_1}epsilon_{b_2}]
            -[epsilon_{a_1}+epsilon_{a_2}]
             [epsilon_{b_1}+epsilon_{b_2}].                   (1.2)

Consequently the native aggregate degree-two sector is exactly
`S_same+S_cross`.

## 2. Exact `2+4` split of the all-pairs K2 identity

Put `z_j=e(2^j theta)` and

    F=sum_j z_j,                    F_2=sum_j z_j^2,
    R_x=sum_j epsilon_j(x)z_j,     R_{2,x}=sum_j epsilon_j(x)z_j^2,
    G=sum_{i<j}z_i z_j,
    Q_x=sum_{i<j}epsilon_i(x)epsilon_j(x)z_i z_j,
    D_x=sum_{i<j}(epsilon_i(x)+epsilon_j(x))z_i z_j.

The elementary identities

    Q_x=(R_x^2-F_2)/2,             D_x=F R_x-R_{2,x}           (2.1)

give the promised split immediately.  Indeed, on summing over all ordered
pairs of two-subsets (temporarily allowing intersection but retaining four
separate endpoint roles), the same-side kernel is

    G conjugate(Q_x)+Q_x conjugate(G)
      = Re((R_x^2-F_2)conjugate(G)),                            (2.2)

and the cross-side kernel factorizes as

    -D_x conjugate(D_x)=-|F R_x-R_{2,x}|^2.                   (2.3)

Adding (2.2) and (2.3) recovers K2 exactly.  For the endgame field, deleting
the intersecting labels costs `O_W(m^3)` separately for the two pieces: the
same and cross endpoint polynomials have absolute values at most `2` and `4`,
respectively, so the banked L2/Lemma-M/Romanoff argument used for the full K2
intersection repair applies term for term.  Thus the all-pairs split loses
nothing at the target `m^4` scale.

The sign in (2.3) is only a sign of a theta-kernel with `x` frozen.  The native
quantity (1.1) extracts coefficients after multiplication by an
`x`-dependent field, and is not an integral of (2.3) against a nonnegative
measure.

## 3. Exact native sign counterexamples

Take `m=4`, so the weights are `1,2,4,8`.  Let

    A={0,1},  B={2,3},  h_{A,B}=9.

Every ordered disjoint pair of two-sets partitions the four indices, and
`h_{A,B}=15-2 sum_{a in A}2^a`.  Binary uniqueness makes `h=9` unique to this
label and `h=-9` unique to its reverse.  Hence a field supported at `x,x+9`
isolates precisely those two oriented correlations.  Direct substitution in
(1.1) gives

| nonnegative field `g` | `S_same(g)` | `S_cross(g)` |
|---|---:|---:|
| `1_{0}+1_{9}` | 0 | -4 |
| `1_{1}+1_{10}` | -2 | 0 |
| `1_{3}+1_{12}` | 4 | 8 |

Thus both slices take positive and negative values even within the cone of
nonnegative fields.  In particular, the negative square (2.3) cannot be
dropped for an upper bound, and the same-side slice has no hidden positivity
either.

## 4. Exact separation from every `s<=1` role

The following four signed fields on `{0,...,15}` are written as dictionaries
of their nonzero values:

    g_same,+ = {0:1, 4:-1, 10:1, 11:1, 14:-1, 15:1},
    g_same,- = {0:1, 4: 1, 10:-1,11:1, 14: 1, 15:1},
    g_cross,+= {2:-1,3:-1,6:-1,7:1,14:-1},
    g_cross,-= {1:1,2:-1,3:-1,5:1,6:1,7:-1}.

Exact enumeration of all six ordered disjoint labels and all sixteen `x`
gives, in the coordinate order

    (S_0,S_A1,S_A2,S_B1,S_B2,S_same,S_cross),

the four value vectors

    (0,0,0,0,0, 4, 0),
    (0,0,0,0,0,-4, 0),
    (0,0,0,0,0, 0, 4),
    (0,0,0,0,0, 0,-4).                                      (4.1)

These are finite identities, not numerical approximations.  They have three
immediate consequences.

* No universal exact linear identity expresses either degree-two slice in
  terms of the empty sector and the four individual degree-one sectors.
* No inequality of the form
  `|S_slice(g)| <= C sum_{|J|<=1}|S_J(g)|` can hold for arbitrary real fields,
  for any finite `C`.
* There is no forced cancellation between the `2/6` and `4/6` slices: either
  one can vanish while the other is nonzero with either sign.

The accompanying checker `ENDGAME_GPT8_check_role_split.py` verifies (1.2),
(2.1)--(2.3) over exact Gaussian integers, uniqueness of the `h=9` label,
the nonnegative sign table, and every entry of (4.1).

## 5. Fail-closed verdict

| Claim | Grade | Consequence |
|---|---|---|
| K2 is exactly the same/cross `2+4` split | PROVED | The tempting negative square is precisely the four cross roles. |
| Either native slice has a fixed sign | REFUTED | Exact nonnegative two-point fields give both signs. |
| Either slice reduces algebraically to `s<=1` | REFUTED | Four low-null witnesses (4.1) isolate both slices and both signs. |
| Separate intersection repair | PROVED using banked Lemma M/Romanoff | All-pairs compression is valid up to `O_W(m^3)`. |
| Prime-specific cancellation for either slice | GAP | Requires new arithmetic input; arbitrary-field algebra cannot supply it. |
| Fraction of T1--T5 closed | 0% | No acceptance-grade label/Haar slice is claimed. |

