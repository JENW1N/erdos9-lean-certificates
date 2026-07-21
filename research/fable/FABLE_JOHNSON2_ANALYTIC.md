# FABLE_JOHNSON2_ANALYTIC — audit of §100 (Johnson window 2): the literature and analytic core

Auditor: Fable 5 (fail-closed). Date: 2026-07-21 session.
Numeric certificate: `/Users/john/Documents/Erdos Problems Attempt/FABLE_JOHNSON2_ANALYTIC_check.py`
(vault copy; run from scratchpad, ALL CHECKS PASS; key outputs quoted inline).

## 0. Provenance and audit standard

The window-2 manuscript is NOT in the vault (searched: no file containing
"Drmota"/"mesoscopic" other than MATH_NOTES.md; bits0ocr.txt is the 2001
Wagstaff OCR, unrelated). The audited object is §100 as digested plus the
orchestrator's task spec, which quotes the operative DMR display and the four
analytic-core items verbatim. Same standard as FABLE_JOHNSON_ROUTE.md §0:
every graded item is re-derived here in the auditor's own formalization; where
the manuscript's definition is unavailable, the formalization that makes the
digested claim true is stated explicitly and the item is capped at
CONDITIONAL. §94 meta-lesson applied throughout: the identification between
the window's quoted DMR form and the actual published theorem was verified
against the literature independently, not assumed.

Notation: d = block exponent, x = 2^d, blocks I_d = [2^{d-1}, 2^d), m = d - 4
active window (window-1 conventions, CB-10), K = total binary digit sum,
k = window digit sum, Delta = deviation from the relevant center (each center
identified explicitly below; all differ by O(1)), L_m = sqrt(eta0 * m * log m),
H_m = m^{3/4}/log m.

---

## 1. The DMR citation — VERIFIED; grade CITED (with one scope caveat, §1.4)

### 1.1 The exact paper

Michael Drmota, Christian Mauduit, Joël Rivat, **"Primes with an average sum
of digits"**, Compositio Mathematica **145** (2009), no. 2, **271–292**,
DOI 10.1112/S0010437X08003898. (Confirmed on Rivat's own publication list at
i2m.univ-amu.fr and on Cambridge Core.)

### 1.2 The exact theorem (from the literature)

Harman (J. Integer Seq. 15 (2012), Article 12.2.2, §1) quotes DMR Theorem 1
verbatim, base b, with s_b = (b^2-1)/12, mu_b = (b-1)/2:

> **Theorem 1 (Drmota/Mauduit/Rivat).** Uniformly for all integers k >= 0 with
> (k, b-1) = 1,
> S(k,x) = (b-1)/phi(b-1) * pi(x)/sqrt(2*pi*s_b*log_b x)
>          * [ exp( -(k - mu_b*log_b x)^2 / (2*s_b*log_b x) ) + O((log x)^{-1/2+eps}) ],
> where eps > 0 is arbitrary but fixed.

Independent confirmation of the SHAPE by Drmota's own team: Drmota–Müllner–
Spiegelhofer (arXiv 2109.04068, Theorem 1.2) state the Zeckendorf analogue in
exactly this format — prefactor pi(x)/sqrt(2*pi*sigma^2*log_gamma x), bracket
[Gaussian + O((log x)^{-1/2+eps})], "**uniformly for all integers k >= 0**" —
and attribute the q-ary original to [DMR09]. The Compositio abstract confirms
the object ("asymptotic expansions for #{p<=x : s_q(p)=k}" for k near
(q-1)/2 * log_q x). Primary PDF is paywalled (Cambridge) / blocked (HAL);
grade capped at CITED, but two independent verbatim-consistent sources plus
the authors' own analogue leave no realistic doubt about the form.

### 1.3 Base-2 specialization = the window's display, EXACTLY

At b = 2: (k, b-1) = (k,1) = 1 vacuous — **no congruence obstruction, uniform
in ALL K >= 0**; (b-1)/phi(b-1) = 1; s_2 = 3/12 = 1/4 (variance of a uniform
bit); mu_2 = 1/2. Then sqrt(2*pi*(1/4)*log_2 x) = sqrt(pi*log_2 x/2) and the
Gaussian exponent -(K - (1/2)log_2 x)^2/((1/2)log_2 x) = -2(K - (1/2)log_2 x)^2
/ log_2 x. So:

#{p <= x : s_2(p) = K} = pi(x)/sqrt(pi*log_2 x/2)
    * [ exp(-2(K - (1/2)log_2 x)^2 / log_2 x) + O_eps((log x)^{-1/2+eps}) ]

— **identical to the window's stated form, term for term** (certificate
checks A: prefactor and Gaussian identities to 1e-9/1e-12). The three
load-bearing structural facts all hold in the actual theorem:

- **Uniform in all K >= 0** (not restricted to |K - d/2| <= C*sqrt(d)). The
  "central range" phrasing in the abstract and in Lehmann (arXiv 2606.04677,
  Remark 7) describes where the formula is a genuine asymptotic, not the range
  of validity of the display.
- **Error ADDITIVE, INSIDE the bracket** next to the Gaussian (so the relative
  error on a slice is (log x)^{-1/2+eps} / Gaussian — exactly the reading the
  window needs, and the difference the task flagged as mattering).
- Error exponent **-1/2 + eps**, eps > 0 arbitrary fixed, implied constant
  depends on (b, eps) only.

### 1.4 SCOPE CAVEAT (interface flag, feeds the Lemma 4.1 audit)

DMR 2009 counts primes with given digit sum **without arithmetic-progression
conditioning**. If the W-tricked field g conditions the PRIME counts on
residues mod W (rather than using DMR only for plain slice means and doing all
mod-W bookkeeping on the integer side via the window's Lemma 4.1), then the
citation as digested does NOT cover it: a local limit theorem for
{s_2(p) = K, p ≡ a mod W} is a hybrid statement outside DMR 2009's stated
theorem. Quantitative hybrid exponential-sum machinery of the required genre
exists in the Mauduit–Rivat corpus (MR Annals 2010 handles joint digit-sum
residues; Martin–Mauduit–Rivat 2014/15 handle digital PNT variants), so this
is likely dischargeable, but it must be cited or proved SEPARATELY — it is
not contained in the §100 citation. Undecidable from the digest which side of
the interface the manuscript takes; flagged for the Lemma 4.1 / quantile-
census auditor.

**Grade (item 1): CITED** — citation verified against the literature; base-2
form exact; uniformity and error placement exactly as the window states; one
scope caveat (§1.4) at the DMR × W-trick interface.

---

## 2. The uniformity window — PROVED; exact constraint eta0 < 1/4

### 2.1 Setup and center bookkeeping

Fibre F_{d,e}: positions 0 and d-1 forced 1, fibre bits e at d-3, d-2, so
K = k + 2 + |e| and the DMR center is d/2 = m/2 + 2, giving
Delta_DMR = K - d/2 = (k - m/2) + |e|. The window's slice range
|k - m/2| <= L_m + 2 therefore means |Delta_DMR| <= L_m + O(1); all O(1)
shifts are absorbed into the (1+o(1))'s below (checked at every step).

### 2.2 The Gaussian floor and the exact exponent

At the window edge, with L_m = sqrt(eta0 * m * log m), NATURAL-log convention:

exp(-2 L_m^2 / d) = exp(-2 eta0 (m/d) log m) = m^{-2*eta0*(1+o(1))}
   (m/d = 1 - 4/d).

**The exact exponent is 2*eta0 — NOT 4*eta0/log 2.** The task spec's guess
"m^{-2eta0*(1+o(1))*2/log2}-ish" double-counts a log-2 conversion: DMR's
Gaussian denominator 2*s_2*log_2 x = d/2 is already in digit units, and L_m^2
in digit^2 units divides by d directly; no ln 2 enters unless the manuscript's
"log m" in L_m means log_2 m, in which case the floor is
m^{-2*eta0/ln 2 * (1+o(1))} = m^{-2.885*eta0*(1+o(1))}. Convention flagged
(manuscript not in vault); both cases computed below.

### 2.3 The relative error and the exact eta0 constraint

Additive error O_eps((log x)^{-1/2+eps}) = O_eps(d^{-1/2+eps}). Relative error
on the slice at the window edge:

rel-err ≍ d^{-1/2+eps} / exp(-2 Delta^2/d) <= m^{-(1/2 - 2*eta0) + eps + o(1)}.

(Certificate check "B exponent identity": log r = -1.657862 vs predicted
-1.657861 at d = 10^8, eta0 = 0.2, eps = 0.01.)

**EXACT CONSTRAINT (natural-log convention): eta0 < 1/4**, with eps chosen
0 < eps < 1/2 - 2*eta0; the slice prime-mean is then 1 + O(m^{-(1/2-2*eta0)+eps}).
Monotone-direction certificate: rel-err shrinks d = 10^6 -> 10^9 at eta0 =
0.10, 0.24 and grows at 0.26, 0.30 (checks B).

**If L_m uses log_2: eta0 < (ln 2)/4 = 0.173286...**, effective threshold at
fixed eps being (1/4 - eps/2)*ln 2 (certificate: at eps = 0.01 the flip is
bracketed between eta0 = 0.169 and 0.171, matching (1/4 - 0.005)*ln2 =
0.16982). **Safe under either convention: any fixed eta0 <= 0.17.**

The digest's "eta0 smallness must suffice" is CONFIRMED, and the window
(0, 1/4) is genuinely open at both ends: the only pressure toward LARGE eta0
is the non-central-slice tail (Hoeffding mass fraction <= m^{-2*eta0}, which
kills the trivial-envelope m^4 contribution to m^{4-2*eta0} = o(m^4) for ANY
fixed eta0 > 0), while DMR caps eta0 < 1/4. The two demands are compatible
with a full open interval to spare.

### 2.4 Block differencing — SUPPORTED, no main-term cancellation

Dyadic block count N_d(K) = S(K, 2^d) - S(K, 2^{d-1}). At x' = 2^{d-1}:
log_2 x' = d-1, center (d-1)/2, so the deviation shifts to Delta + 1/2 (an
O(1) recentering; the task's "Delta + 3/2" corresponds to the window-sum
variable — either way O(1), absorbed). Exact computation:

(Delta+1/2)^2/(d-1) - Delta^2/d = (Delta^2 + d*Delta + d/4)/(d(d-1))
  = Delta/d * (1+o(1)) + O(log d / d),

so the shifted-center Gaussian ratio G_{d-1}(K)/G_d(K) = 1 + O(sqrt(eta0 *
log m / m)) -> 1 (certificate C: 0.9967–1.0033 at d = 10^6, both signs of
Delta). With pi(2^{d-1})/pi(2^d) = (1/2)(1 + O(1/d)) and sqrt(d/(d-1)) =
1 + O(1/d), the subtracted main term is (1/2)(1+o(1)) of the top one
(certificate C: ratio 0.4983–0.5017 at d = 10^6):

N_d(K) = pi(2^d)/sqrt(pi d/2) * [ (1/2) G_d(K) (1 + O(sqrt(log m/m)))
         + O_eps(d^{-1/2+eps}) ].

**No cancellation**: the differenced main term retains a (1/2)(1+o(1))
fraction — differencing costs a bounded constant on the relative error, which
stays O(m^{-(1/2-2*eta0)+eps}). Same eta0 constraint.

**Fibre-level restriction**: the fibre F_{d,e} is the subinterval
[2^{d-1} + e*2^{d-3}, 2^{d-1} + (e+1)*2^{d-3}) (length x/8-ish, positive
proportion; top bits d-1, d-2, d-3 constant on it, so total digit sum =
window sum + 2 + |e| throughout). DMR is uniform in x (real x), so two more
differencings at the interior endpoints give the fibre slice count with the
identical analysis (log_2-parameter drift O(1), Gaussian ratio -> 1,
pi-difference a positive proportion) at the cost of another bounded constant.
NOTE: §100's digest mentions differencing only at 2^d and 2^{d-1}; if the
route needs PER-FIBRE slice means (as the banked CB-10 skeleton does), the
four-endpoint version is required — same theorem, same constraint,
repairable presentation point, flagged not graded down.

### 2.5 Slice prime-mean 1 + o(1), end to end

Prime mean on the fibre slice = (fibre-slice prime count)/(C(m,k) * delta),
delta = fibre prime density ≍ 2/(d ln 2). Assembling: fibre-slice prime count
(from §2.4) = (2^{d-3}/(d ln 2)) * sqrt(2/(pi d)) * G_d(K) * (1+o(1)); and
C(m,k) = 2^m * sqrt(2/(pi m)) * exp(-2(k-m/2)^2/m) * (1 + O(log^2 m/m))
(symmetric Bernoulli: third cumulant vanishes, first local-CLT correction
O(Delta^4/m^3 + 1/m) = O(log^2 m/m) on the window — certificate D:
|log ratio| = 1.1e-4 at m = 10^4, 2.7e-5 at m = 10^5, an order below the
stated bound). The ratio telescopes:

mean = sqrt(m/d) * exp( 2*Delta_k^2/m - 2*Delta_K^2/d ) * (1 + errors)
     = 1 + O(m^{-(1/2-2*eta0)+eps})  since
  2*Delta_k^2*(1/m - 1/d) = 8*eta0*log m/d -> 0 and the |e|-shift gives
  O(Delta/d) -> 0.

**Grade (item 2): PROVED** (audit re-derivation + numeric certificate), with
the exact constraint **eta0 < 1/4** (natural log; **eta0 < (ln 2)/4 ≈ 0.1733**
if L_m uses log_2; eta0 <= 0.17 safe under either), slice-mean error
m^{-(1/2-2*eta0)+eps}, and block differencing legitimate with no main-term
cancellation. All conditional on item 1's citation (CITED) and on §1.4's
interface caveat if the manuscript conditions prime counts mod W.

---

## 3. The analytic-core items

### 3.1 Lemma 9.1 (E|g|^2 << m via Chebyshev) — CONDITIONAL (consistent; Chebyshev suffices under the natural normalization)

The manuscript's definition of g is not in the vault. The claim is TRUE by
Chebyshev exactly when g is the recentered prime field at the m-normalization,
g = m*(f - beta_W) (f = fibre prime indicator, beta_W the W-tricked local
model): fibre prime count <= pi(2^d) << 2^d/d (Chebyshev, no BT needed), so
E[f^2] = E[f] = delta << 16/d ≍ 1/m, and beta_W = O_W(1/m) pointwise on
central slices, giving E|g|^2 <= 2 m^2 (delta + E[beta_W^2]) <<_W m.
This is the only normalization consistent with §100's other two exponents
(terminal band H_m^4 * E|g|^2 and diagonal O(m^3) below), so the digest is
internally forced. WARNING kept explicit: if g were instead the T_m-level
field F - F_W, then E|g|^2 << m would be essentially (MJ)/(JD-HL) itself and
NOT Chebyshev-provable — the grade rests on the m-normalized single-site
reading. Cap: CONDITIONAL until the manuscript's display is sighted.

### 3.2 Lemma 10.1 (diagonal O(m^3)) — CONDITIONAL (consistent)

Diagonal of the dispersion expansion: ≍ m^2 diagonal shift-pairs (the
2^a - 2^b family has m(m-1)/2 members; the coincidence pattern (a,b) = (a',b')
of the 4-power family likewise contributes m^2 terms), each carrying E|g|^2
<< m (item 3.1) ⟹ O(m^3), one full power below the m^4 target — the digest's
arithmetic is exactly reproduced. Cannot be upgraded to PROVED without the
manuscript's kernel display (which coincidence classes are called "diagonal",
and the off-diagonal-coincidence classes a = a', b ≠ b' contribute m^3 * per-
term-size — consistent only if those carry the o(1) cancellation or an extra
1/m from the kernel; this wiring is not in the digest). Flagged for the
Props 13.1/13.2 auditor.

### 3.3 Terminal band (H_m^4 * m = m^4/log^4 m) — PROVED (arithmetic + envelope vs banked (3.13)); 3/4 sharp

- Arithmetic exact: H_m^4 * m = (m^{3/4}/log m)^4 * m = m^4/log^4 m
  (certificate E, 1e-6 relative).
- Envelope consistency against the BANKED singular values (CB-11, re-certified
  in FABLE_JOHNSON_ROUTE.md §2): tau_{l,r} = (1/2)sqrt((r-l)(r-1-l)(m-r+1-l)
  (m-r+2-l)). For modes within t <= H_m of the slice kernel (l = k - t) on a
  central slice (|k - m/2| <= L_m), tau^2 ≍ (1/4) t(t-1)(t + O(L_m))^2, and
  since L_m ≍ m^{1/2}sqrt(log m) = o(H_m) (H_m/L_m ≍ m^{1/4}/log^{3/2} m ->
  ∞), the band maximum is tau^2 <= H_m^4 (1+o(1)) — the digest's H_m^4
  envelope is exactly right, including at the other terminal end (l near
  m - k, same form with the roles of the factor pairs swapped). Band total
  <= H_m^4 * E|g|^2 << m^4/log^4 m = o(m^4) using item 3.1.
- **Sharpness of 3/4**: with H_m = m^theta/log m, the band bound is
  m^{4*theta+1}/log^4 m; o(m^4) forces theta <= 3/4, with log^4 supplying the
  o(1) exactly at theta = 3/4 (certificate E in log-domain: theta = 0.75
  decreasing at ln m = 20/90/200; theta = 0.80 crosses zero at ln m = 90,
  i.e. m ≈ e^90 — asymptotic sharpness confirmed). §100's "3/4 is the exact
  largest exponent this input allows" is CORRECT given E|g|^2 ≍ m sharp.

Grade: PROVED as arithmetic + envelope identification; inherits the
CONDITIONAL of item 3.1 for the E|g|^2 input.

### 3.4 Block-to-density passage (Lemma 1.2) — PROVED (re-proved)

Claim: |A ∩ I_d| <= eps_d * 2^{d-2} with eps_d -> 0 for ALL large d implies A
has density zero. Proof: the I_d partition [1, 2^D); for X = 2^D,
|A ∩ [1,X]| <= 2^{D_0} + sup_{d > D_0} eps_d * sum_{D_0 < d <= D} 2^{d-2}
<= 2^{D_0} + sup_{d > D_0} eps_d * 2^{D-1}; divide by X and let D -> ∞ then
D_0 -> ∞. QED. (A ⊆ odd integers per the standing convention, CB-10; density
zero among odds gives density zero.) CAVEAT, stated so it cannot be lost: the
conditional theorem must supply eps_d -> 0 for EVERY large d, not along a
subsequence — window 1's inverse theorem was limsup-phrased; the F1(3.2)+(MJ)
⟹ density-zero wiring needs the all-d form. Interface point for the (3.2)/
quantile-census auditor, not a defect of Lemma 1.2 itself.

---

## 4. Grades

| # | Item | Grade |
|---|---|---|
| 1 | DMR citation (paper, form, uniformity, error placement) | **CITED** — verified vs literature; base-2 display EXACT; uniform in all K, additive error inside bracket; scope caveat §1.4 (no mod-W conditioning in DMR 2009) |
| 2a | Gaussian floor exponent at window edge | **PROVED**: m^{-2*eta0*(1+o(1))} (nat log), m^{-2*eta0/ln2*(1+o(1))} (log_2) — task spec's 2/log2 guess corrected |
| 2b | Exact eta0 constraint | **PROVED**: eta0 < 1/4 (nat log) / eta0 < (ln 2)/4 ≈ 0.1733 (log_2); eta0 <= 0.17 safe either way; slice-mean error m^{-(1/2-2*eta0)+eps} |
| 2c | Block differencing (2^d vs 2^{d-1}; fibre endpoints) | **PROVED** — shifted-center Gaussian ratio 1+O(sqrt(log m/m)); main terms do NOT cancel (ratio -> 1/2); fibre needs 4-endpoint version (repairable presentation flag) |
| 2d | Slice prime-mean 1+o(1) incl. binomial side | **PROVED** (modulo item 1 CITED + §1.4) |
| 3.1 | Lemma 9.1: E\|g\|^2 << m via Chebyshev | **CONDITIONAL** — true by Chebyshev iff g = m*(f - beta_W)-normalized (forced by the digest's other exponents); NOT Chebyshev-provable for the T_m-level reading |
| 3.2 | Lemma 10.1: diagonal O(m^3) | **CONDITIONAL** — arithmetic consistent (m^2 pairs × E\|g\|^2); coincidence-class wiring not in digest |
| 3.3 | Terminal band H_m^4*m = m^4/log^4 m; 3/4 sharp | **PROVED** (arithmetic exact; envelope matches banked (3.13); L_m = o(H_m) verified; sharpness asymptotic, crossover e^90) |
| 3.4 | Lemma 1.2 block-to-density | **PROVED** (re-proved; needs all-d, not limsup — interface note) |

## VERDICT

The window's load-bearing external input survives the literature audit: the
Drmota–Mauduit–Rivat local limit theorem (Compositio Math. 145 (2009),
271–292, Theorem 1) has EXACTLY the form §100 states — base-2 prefactor
pi(x)/sqrt(pi*log_2 x/2), Gaussian exp(-2(K - (1/2)log_2 x)^2/log_2 x),
additive error O_eps((log x)^{-1/2+eps}) INSIDE the bracket, uniform in ALL
K >= 0 with no base-2 congruence obstruction — verified through two
independent verbatim-consistent secondary quotations plus the author team's
own analogue statement (primary PDF paywalled; grade CITED, not PROVED). The
uniformity window closes cleanly: the Gaussian floor at |Delta| <= L_m is
m^{-2*eta0*(1+o(1))}, the relative error is m^{-(1/2-2*eta0)+eps}, and the
EXACT constraint is eta0 < 1/4 (natural-log convention; (ln 2)/4 ≈ 0.1733
under log_2 — any eta0 <= 0.17 is safe under either), leaving a genuinely
open interval since the opposing tail pressure needs only eta0 > 0; block
differencing is supported with no main-term cancellation (differenced main
term = (1/2)(1+o(1)) of the top count). The analytic-core items check out at
digest level — terminal-band arithmetic exact with 3/4 the sharp exponent
against the banked (3.13) envelope, block-to-density re-proved — while
Lemma 9.1 and Lemma 10.1 are capped at CONDITIONAL: their digested claims are
Chebyshev-consistent only under the m-normalized single-site reading of g,
which the digest's own exponents force but the absent manuscript must
confirm. Two interface flags exported: (i) DMR 2009 does not condition mod W
— if the W-tricked prime counts are residue-conditioned, a hybrid citation
(Mauduit–Rivat-genre) must be added; (ii) the fibre restriction needs
four-endpoint differencing, and the density passage needs the all-d (not
limsup) form of the block bound. Nothing in the radial-mode discharge is
refuted; the discharge stands CONDITIONAL on the two flags, and (MJ) remains
the gap. DIAL: b* = 30/13 at sigma = 7/10, c* = 2/15 — UNMOVED. Vault only.
