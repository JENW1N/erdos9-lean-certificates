import Std

/-!
# Executable certificates for level-three power-of-two obstructions

The trusted theorem reduces arbitrary exponents modulo a certified common
period.  The concrete certificate itself is a finite proposition, intended to
be discharged with `native_decide`.
-/

namespace Erdos10.Obstruction

/-- A linear-time modular exponentiation function.  Unlike `b ^ e % m`, its
intermediate values stay reduced modulo `m`. -/
def modPow (b : Nat) : Nat → Nat → Nat
  | 0, m => 1 % m
  | e + 1, m => (modPow b e m * (b % m)) % m

theorem modPow_eq_pow_mod (b e m : Nat) : modPow b e m = b ^ e % m := by
  induction e with
  | zero => simp [modPow]
  | succ e ih =>
      rw [modPow, ih, Nat.pow_succ]
      exact (Nat.mul_mod (b ^ e) b m).symm

/-- Constructive finite-list existential.  This has an executable
`Decidable` instance even when the ambient element type is infinite. -/
def AnyP {α : Type} (p : α → Prop) : List α → Prop
  | [] => False
  | x :: xs => p x ∨ AnyP p xs

def anyPDecidable {α : Type} (p : α → Prop) [DecidablePred p] :
    (xs : List α) → Decidable (AnyP p xs)
  | [] => isFalse id
  | x :: xs =>
      match (inferInstance : Decidable (p x)), anyPDecidable p xs with
      | isTrue hx, _ => isTrue (Or.inl hx)
      | isFalse _, isTrue hxs => isTrue (Or.inr hxs)
      | isFalse hx, isFalse hxs => isFalse fun h =>
          h.elim hx hxs

instance {α : Type} (p : α → Prop) [DecidablePred p] (xs : List α) :
    Decidable (AnyP p xs) := anyPDecidable p xs

theorem anyP_iff_exists_mem {α : Type} {p : α → Prop} {xs : List α} :
    AnyP p xs ↔ ∃ x, x ∈ xs ∧ p x := by
  induction xs with
  | nil => simp [AnyP]
  | cons x xs ih =>
      simp only [AnyP, List.mem_cons, ih]
      constructor
      · rintro (hx | hxs)
        · exact ⟨x, Or.inl rfl, hx⟩
        · rcases hxs with ⟨y, hy, hpy⟩
          exact ⟨y, Or.inr hy, hpy⟩
      · rintro ⟨y, (rfl | hy), hpy⟩
        · exact Or.inl hpy
        · exact Or.inr ⟨y, hy, hpy⟩

/-- Constructive finite-list universal. -/
def AllP {α : Type} (p : α → Prop) : List α → Prop
  | [] => True
  | x :: xs => p x ∧ AllP p xs

def allPDecidable {α : Type} (p : α → Prop) [DecidablePred p] :
    (xs : List α) → Decidable (AllP p xs)
  | [] => isTrue trivial
  | x :: xs =>
      match (inferInstance : Decidable (p x)), allPDecidable p xs with
      | isTrue hx, isTrue hxs => isTrue ⟨hx, hxs⟩
      | isFalse hx, _ => isFalse fun h => hx h.1
      | _, isFalse hxs => isFalse fun h => hxs h.2

instance {α : Type} (p : α → Prop) [DecidablePred p] (xs : List α) :
    Decidable (AllP p xs) := allPDecidable p xs

theorem allP_iff_forall_mem {α : Type} {p : α → Prop} {xs : List α} :
    AllP p xs ↔ ∀ x, x ∈ xs → p x := by
  induction xs with
  | nil => simp [AllP]
  | cons x xs ih => simp [AllP, ih, or_imp, forall_and]

structure Certificate where
  /-- Common exponent period. -/
  period : Nat
  /-- A representative for the desired odd residue class. -/
  target : Nat
  /-- Modulus of the arithmetic progression represented by `target`. -/
  progression : Nat
  /-- Candidate odd divisors used to capture cells.  They may be composite. -/
  moduli : List Nat
  deriving Repr

namespace Certificate

def GoodModulus (c : Certificate) (q : Nat) : Prop :=
  1 < q ∧ q ∣ c.progression ∧ modPow 2 c.period q = 1

instance (c : Certificate) (q : Nat) : Decidable (c.GoodModulus q) := by
  unfold GoodModulus
  infer_instance

def AllGood (c : Certificate) : Prop :=
  AllP c.GoodModulus c.moduli

instance (c : Certificate) : Decidable c.AllGood := by
  unfold AllGood
  infer_instance

/-- The mixed-row structural check used by CRT emission: every row modulus is
odd and nontrivial, and distinct rows are pairwise coprime. -/
def PairwiseCoprimeOddModuli (c : Certificate) : Prop :=
  AllP (fun q => 1 < q ∧ q % 2 = 1) c.moduli ∧
    c.moduli.Pairwise (fun q r => Nat.gcd q r = 1)

instance (c : Certificate) : Decidable c.PairwiseCoprimeOddModuli := by
  unfold PairwiseCoprimeOddModuli
  infer_instance

def sum0Mod (_q : Nat) : Nat := 0

def sum1Mod (q a : Nat) : Nat := modPow 2 a q

def sum2Mod (q a b : Nat) : Nat :=
  (sum1Mod q a + sum1Mod q b) % q

def sum3Mod (q a b d : Nat) : Nat :=
  (sum2Mod q a b + sum1Mod q d) % q

def Captures0 (c : Certificate) : Prop :=
  AnyP (fun q => c.target % q = sum0Mod q) c.moduli

def Captures1 (c : Certificate) (a : Nat) : Prop :=
  AnyP (fun q => c.target % q = sum1Mod q a) c.moduli

def Captures2 (c : Certificate) (a b : Nat) : Prop :=
  AnyP (fun q => c.target % q = sum2Mod q a b) c.moduli

def Captures3 (c : Certificate) (a b d : Nat) : Prop :=
  AnyP (fun q => c.target % q = sum3Mod q a b d) c.moduli

instance (c : Certificate) : Decidable c.Captures0 := by
  unfold Captures0
  infer_instance

instance (c : Certificate) (a : Nat) : Decidable (c.Captures1 a) := by
  unfold Captures1
  infer_instance

instance (c : Certificate) (a b : Nat) : Decidable (c.Captures2 a b) := by
  unfold Captures2
  infer_instance

instance (c : Certificate) (a b d : Nat) : Decidable (c.Captures3 a b d) := by
  unfold Captures3
  infer_instance

/-- The complete finite certificate: all zero-, one-, two-, and three-power
cells modulo `period` are captured. -/
def Valid (c : Certificate) : Prop :=
  0 < c.period ∧
  c.AllGood ∧
  c.Captures0 ∧
  (∀ a : Fin c.period, c.Captures1 a.val) ∧
  (∀ a b : Fin c.period, c.Captures2 a.val b.val) ∧
  (∀ a b d : Fin c.period, c.Captures3 a.val b.val d.val)

instance (c : Certificate) : Decidable c.Valid := by
  unfold Valid
  infer_instance

/-- Reduced level-three certificate.  Exact triple coverage plus the direct
constant cells `0`, `1 = 2^0`, and `2 = 2^1` generates every shorter cell by
splitting powers. -/
def ReducedValid (c : Certificate) : Prop :=
  0 < c.period ∧
  c.AllGood ∧
  c.Captures0 ∧
  c.Captures1 0 ∧
  c.Captures1 1 ∧
  (∀ a b d : Fin c.period, c.Captures3 a.val b.val d.val)

instance (c : Certificate) : Decidable c.ReducedValid := by
  unfold ReducedValid
  infer_instance

/-- The progression is an odd residue class. -/
def OddClass (c : Certificate) : Prop :=
  2 ∣ c.progression ∧ c.target % 2 = 1

instance (c : Certificate) : Decidable c.OddClass := by
  unfold OddClass
  infer_instance

/-- Coverage together with the requested parity condition. -/
def FullValid (c : Certificate) : Prop := c.Valid ∧ c.OddClass

instance (c : Certificate) : Decidable c.FullValid := by
  unfold FullValid
  infer_instance

def ReducedFullValid (c : Certificate) : Prop := c.ReducedValid ∧ c.OddClass

instance (c : Certificate) : Decidable c.ReducedFullValid := by
  unfold ReducedFullValid
  infer_instance

end Certificate

theorem modEq_mul {q x x' y y' : Nat}
    (hx : x % q = x' % q) (hy : y % q = y' % q) :
    (x * y) % q = (x' * y') % q := by
  calc
    (x * y) % q = (x % q * (y % q)) % q := Nat.mul_mod ..
    _ = (x' % q * (y' % q)) % q := by rw [hx, hy]
    _ = (x' * y') % q := (Nat.mul_mod ..).symm

theorem modEq_add {q x x' y y' : Nat}
    (hx : x % q = x' % q) (hy : y % q = y' % q) :
    (x + y) % q = (x' + y') % q := by
  calc
    (x + y) % q = (x % q + y % q) % q := Nat.add_mod ..
    _ = (x' % q + y' % q) % q := by rw [hx, hy]
    _ = (x' + y') % q := (Nat.add_mod ..).symm

theorem modEq_pow {q x y : Nat} (h : x % q = y % q) (e : Nat) :
    x ^ e % q = y ^ e % q := by
  induction e with
  | zero => rfl
  | succ e ih =>
      rw [Nat.pow_succ, Nat.pow_succ]
      exact modEq_mul ih h

/-- A certified order dividing `L` makes powers periodic modulo `q`. -/
theorem pow_two_mod_periodic {q L : Nat}
    (hq : 1 < q) (horder : modPow 2 L q = 1) (a : Nat) :
    2 ^ a % q = 2 ^ (a % L) % q := by
  have horder' : 2 ^ L % q = 1 % q := by
    rw [← modPow_eq_pow_mod]
    rw [horder, Nat.mod_eq_of_lt hq]
  have hpow : (2 ^ L) ^ (a / L) % q = 1 ^ (a / L) % q :=
    modEq_pow horder' (a / L)
  calc
    2 ^ a % q = 2 ^ (a % L + L * (a / L)) % q := by
      rw [Nat.mod_add_div]
    _ = (2 ^ (a % L) * (2 ^ L) ^ (a / L)) % q := by
      rw [Nat.pow_add, Nat.pow_mul]
    _ = (2 ^ (a % L) * 1 ^ (a / L)) % q := modEq_mul rfl hpow
    _ = 2 ^ (a % L) % q := by simp

theorem sum1_mod_eq (q a : Nat) :
    2 ^ a % q = Certificate.sum1Mod q a := by
  simp [Certificate.sum1Mod, modPow_eq_pow_mod]

theorem sum2_mod_eq (q a b : Nat) :
    (2 ^ a + 2 ^ b) % q = Certificate.sum2Mod q a b := by
  calc
    (2 ^ a + 2 ^ b) % q = (2 ^ a % q + 2 ^ b % q) % q := Nat.add_mod ..
    _ = Certificate.sum2Mod q a b := by
      simp only [Certificate.sum2Mod, Certificate.sum1Mod, modPow_eq_pow_mod]

theorem sum3_mod_eq (q a b d : Nat) :
    (2 ^ a + 2 ^ b + 2 ^ d) % q = Certificate.sum3Mod q a b d := by
  calc
    (2 ^ a + 2 ^ b + 2 ^ d) % q =
        ((2 ^ a + 2 ^ b) % q + 2 ^ d % q) % q := Nat.add_mod ..
    _ = Certificate.sum3Mod q a b d := by
      rw [sum2_mod_eq, sum1_mod_eq]
      rfl

theorem pow_two_split_single (n : Nat) :
    2 ^ (n + 2) = 2 ^ (n + 1) + 2 ^ n + 2 ^ n := by
  simp only [Nat.pow_succ]
  omega

theorem pow_two_split_pair_left (n b : Nat) :
    2 ^ (n + 1) + 2 ^ b = 2 ^ n + 2 ^ n + 2 ^ b := by
  rw [Nat.pow_succ]
  omega

theorem pow_two_split_pair_right (a n : Nat) :
    2 ^ a + 2 ^ (n + 1) = 2 ^ a + 2 ^ n + 2 ^ n := by
  rw [Nat.pow_succ]
  omega

theorem sum3Mod_split_single (q n : Nat) :
    Certificate.sum3Mod q (n + 1) n n =
      Certificate.sum1Mod q (n + 2) := by
  calc
    Certificate.sum3Mod q (n + 1) n n =
        (2 ^ (n + 1) + 2 ^ n + 2 ^ n) % q :=
      (sum3_mod_eq q (n + 1) n n).symm
    _ = 2 ^ (n + 2) % q := by rw [← pow_two_split_single]
    _ = Certificate.sum1Mod q (n + 2) := sum1_mod_eq ..

theorem sum3Mod_split_pair_left (q n b : Nat) :
    Certificate.sum3Mod q n n b =
      Certificate.sum2Mod q (n + 1) b := by
  calc
    Certificate.sum3Mod q n n b = (2 ^ n + 2 ^ n + 2 ^ b) % q :=
      (sum3_mod_eq q n n b).symm
    _ = (2 ^ (n + 1) + 2 ^ b) % q := by
      rw [pow_two_split_pair_left]
    _ = Certificate.sum2Mod q (n + 1) b := sum2_mod_eq ..

theorem sum3Mod_split_pair_right (q a n : Nat) :
    Certificate.sum3Mod q a n n =
      Certificate.sum2Mod q a (n + 1) := by
  calc
    Certificate.sum3Mod q a n n = (2 ^ a + 2 ^ n + 2 ^ n) % q :=
      (sum3_mod_eq q a n n).symm
    _ = (2 ^ a + 2 ^ (n + 1)) % q := by
      rw [pow_two_split_pair_right]
    _ = Certificate.sum2Mod q a (n + 1) := sum2_mod_eq ..

theorem sum2Mod_zero_zero_eq_sum1Mod_one (q : Nat) :
    Certificate.sum2Mod q 0 0 = Certificate.sum1Mod q 1 := by
  calc
    Certificate.sum2Mod q 0 0 = (2 ^ 0 + 2 ^ 0) % q :=
      (sum2_mod_eq q 0 0).symm
    _ = 2 ^ 1 % q := by rfl
    _ = Certificate.sum1Mod q 1 := sum1_mod_eq ..

theorem captures1_of_split3 {c : Certificate} {n : Nat}
    (h : c.Captures3 (n + 1) n n) : c.Captures1 (n + 2) := by
  rw [Certificate.Captures3, anyP_iff_exists_mem] at h
  rw [Certificate.Captures1, anyP_iff_exists_mem]
  rcases h with ⟨q, hqmem, hq⟩
  exact ⟨q, hqmem, hq.trans (sum3Mod_split_single q n)⟩

theorem captures2_of_split3_left {c : Certificate} {n b : Nat}
    (h : c.Captures3 n n b) : c.Captures2 (n + 1) b := by
  rw [Certificate.Captures3, anyP_iff_exists_mem] at h
  rw [Certificate.Captures2, anyP_iff_exists_mem]
  rcases h with ⟨q, hqmem, hq⟩
  exact ⟨q, hqmem, hq.trans (sum3Mod_split_pair_left q n b)⟩

theorem captures2_of_split3_right {c : Certificate} {a n : Nat}
    (h : c.Captures3 a n n) : c.Captures2 a (n + 1) := by
  rw [Certificate.Captures3, anyP_iff_exists_mem] at h
  rw [Certificate.Captures2, anyP_iff_exists_mem]
  rcases h with ⟨q, hqmem, hq⟩
  exact ⟨q, hqmem, hq.trans (sum3Mod_split_pair_right q a n)⟩

theorem captures2_zero_zero_of_captures1_one {c : Certificate}
    (h : c.Captures1 1) : c.Captures2 0 0 := by
  rw [Certificate.Captures1, anyP_iff_exists_mem] at h
  rw [Certificate.Captures2, anyP_iff_exists_mem]
  rcases h with ⟨q, hqmem, hq⟩
  exact ⟨q, hqmem, hq.trans (sum2Mod_zero_zero_eq_sum1Mod_one q).symm⟩

theorem Certificate.valid_of_reduced {c : Certificate}
    (h : c.ReducedValid) : c.Valid := by
  rcases h with ⟨hL, hall, h0, h1, h2, h3⟩
  refine ⟨hL, hall, h0, ?_, ?_, h3⟩
  · rintro ⟨a, ha⟩
    cases a with
    | zero => exact h1
    | succ a =>
        cases a with
        | zero => exact h2
        | succ n =>
            apply captures1_of_split3
            exact h3 ⟨n + 1, by omega⟩ ⟨n, by omega⟩ ⟨n, by omega⟩
  · rintro ⟨a, ha⟩ ⟨b, hb⟩
    cases a with
    | zero =>
        cases b with
        | zero => exact captures2_zero_zero_of_captures1_one h2
        | succ n =>
            apply captures2_of_split3_right
            exact h3 ⟨0, hL⟩ ⟨n, by omega⟩ ⟨n, by omega⟩
    | succ n =>
        apply captures2_of_split3_left
        exact h3 ⟨n, by omega⟩ ⟨n, by omega⟩ ⟨b, hb⟩

theorem sum2_mod_periodic {q L : Nat}
    (hq : 1 < q) (horder : modPow 2 L q = 1) (a b : Nat) :
    (2 ^ a + 2 ^ b) % q =
      (2 ^ (a % L) + 2 ^ (b % L)) % q := by
  exact modEq_add (pow_two_mod_periodic hq horder a)
    (pow_two_mod_periodic hq horder b)

theorem sum3_mod_periodic {q L : Nat}
    (hq : 1 < q) (horder : modPow 2 L q = 1) (a b d : Nat) :
    (2 ^ a + 2 ^ b + 2 ^ d) % q =
      (2 ^ (a % L) + 2 ^ (b % L) + 2 ^ (d % L)) % q := by
  exact modEq_add
    (modEq_add (pow_two_mod_periodic hq horder a)
      (pow_two_mod_periodic hq horder b))
    (pow_two_mod_periodic hq horder d)

/-- Equal remainders give an explicit divisor of the natural-number
difference. -/
theorem dvd_sub_of_mod_eq {q n s : Nat} (h : n % q = s % q) :
    q ∣ n - s := by
  refine ⟨n / q - s / q, ?_⟩
  calc
    n - s = (n % q + q * (n / q)) - (s % q + q * (s / q)) := by
      rw [Nat.mod_add_div, Nat.mod_add_div]
    _ = (n % q + q * (n / q)) - (n % q + q * (s / q)) := by rw [h]
    _ = q * (n / q) - q * (s / q) := Nat.add_sub_add_left _ _ _
    _ = q * (n / q - s / q) := by rw [Nat.mul_sub]

/-- The executable order test entails the stated Mersenne divisibility. -/
theorem goodModulus_dvd_mersenne {c : Certificate} {q : Nat}
    (hgood : c.GoodModulus q) : q ∣ 2 ^ c.period - 1 := by
  apply dvd_sub_of_mod_eq
  calc
    2 ^ c.period % q = modPow 2 c.period q :=
      (modPow_eq_pow_mod 2 c.period q).symm
    _ = 1 := hgood.2.2
    _ = 1 % q := (Nat.mod_eq_of_lt hgood.1).symm

/-- Congruence modulo the progression implies congruence modulo each divisor
of the progression. -/
theorem mod_eq_of_progression {q M N R : Nat} (hqM : q ∣ M)
    (hNR : N % M = R % M) : N % q = R % q := by
  calc
    N % q = (N % M) % q := (Nat.mod_mod_of_dvd N hqM).symm
    _ = (R % M) % q := by rw [hNR]
    _ = R % q := Nat.mod_mod_of_dvd R hqM

theorem valid_target_mod_of_progression (c : Certificate) (hc : c.Valid)
    (N : Nat) (hclass : N % c.progression = c.target % c.progression) :
    ∀ q, q ∈ c.moduli → N % q = c.target % q := by
  intro q hqmem
  have hgood : c.GoodModulus q :=
    (allP_iff_forall_mem.mp hc.2.1) q hqmem
  exact mod_eq_of_progression hgood.2.1 hclass

theorem odd_mod_two_of_class (c : Certificate) (hc : c.OddClass)
    (N : Nat) (hclass : N % c.progression = c.target % c.progression) :
    N % 2 = 1 := by
  calc
    N % 2 = c.target % 2 := mod_eq_of_progression hc.1 hclass
    _ = 1 := hc.2

private theorem reduce_lt {L : Nat} (hL : 0 < L) (a : Nat) : a % L < L :=
  Nat.mod_lt a hL

/-- Every member of the certified residue class has a nontrivial divisor
after subtracting three powers of two. -/
theorem valid_capture3 (c : Certificate) (hc : c.Valid) (N a b d : Nat)
    (hN : ∀ q, q ∈ c.moduli → N % q = c.target % q) :
    ∃ q, q ∈ c.moduli ∧ 1 < q ∧ q ∣ N - (2 ^ a + 2 ^ b + 2 ^ d) := by
  rcases hc with ⟨hL, hall, _h0, _h1, _h2, h3⟩
  let ar : Fin c.period := ⟨a % c.period, reduce_lt hL a⟩
  let br : Fin c.period := ⟨b % c.period, reduce_lt hL b⟩
  let dr : Fin c.period := ⟨d % c.period, reduce_lt hL d⟩
  have hcell := h3 ar br dr
  rw [Certificate.Captures3, anyP_iff_exists_mem] at hcell
  rcases hcell with ⟨q, hqmem, hcover⟩
  rcases (allP_iff_forall_mem.mp hall) q hqmem with ⟨hq, _hqM, horder⟩
  refine ⟨q, hqmem, hq, dvd_sub_of_mod_eq ?_⟩
  calc
    N % q = c.target % q := hN q hqmem
    _ = Certificate.sum3Mod q (a % c.period) (b % c.period) (d % c.period) := hcover
    _ = (2 ^ (a % c.period) + 2 ^ (b % c.period) +
        2 ^ (d % c.period)) % q := (sum3_mod_eq _ _ _ _).symm
    _ = (2 ^ a + 2 ^ b + 2 ^ d) % q :=
      (sum3_mod_periodic hq horder a b d).symm

/-- Two-power specialization of the same certificate. -/
theorem valid_capture2 (c : Certificate) (hc : c.Valid) (N a b : Nat)
    (hN : ∀ q, q ∈ c.moduli → N % q = c.target % q) :
    ∃ q, q ∈ c.moduli ∧ 1 < q ∧ q ∣ N - (2 ^ a + 2 ^ b) := by
  rcases hc with ⟨hL, hall, _h0, _h1, h2, _h3⟩
  let ar : Fin c.period := ⟨a % c.period, reduce_lt hL a⟩
  let br : Fin c.period := ⟨b % c.period, reduce_lt hL b⟩
  have hcell := h2 ar br
  rw [Certificate.Captures2, anyP_iff_exists_mem] at hcell
  rcases hcell with ⟨q, hqmem, hcover⟩
  rcases (allP_iff_forall_mem.mp hall) q hqmem with ⟨hq, _hqM, horder⟩
  refine ⟨q, hqmem, hq, dvd_sub_of_mod_eq ?_⟩
  calc
    N % q = c.target % q := hN q hqmem
    _ = Certificate.sum2Mod q (a % c.period) (b % c.period) := hcover
    _ = (2 ^ (a % c.period) + 2 ^ (b % c.period)) % q :=
      (sum2_mod_eq _ _ _).symm
    _ = (2 ^ a + 2 ^ b) % q := (sum2_mod_periodic hq horder a b).symm

/-- One-power specialization of the same certificate. -/
theorem valid_capture1 (c : Certificate) (hc : c.Valid) (N a : Nat)
    (hN : ∀ q, q ∈ c.moduli → N % q = c.target % q) :
    ∃ q, q ∈ c.moduli ∧ 1 < q ∧ q ∣ N - 2 ^ a := by
  rcases hc with ⟨hL, hall, _h0, h1, _h2, _h3⟩
  let ar : Fin c.period := ⟨a % c.period, reduce_lt hL a⟩
  have hcell := h1 ar
  rw [Certificate.Captures1, anyP_iff_exists_mem] at hcell
  rcases hcell with ⟨q, hqmem, hcover⟩
  rcases (allP_iff_forall_mem.mp hall) q hqmem with ⟨hq, _hqM, horder⟩
  refine ⟨q, hqmem, hq, dvd_sub_of_mod_eq ?_⟩
  calc
    N % q = c.target % q := hN q hqmem
    _ = Certificate.sum1Mod q (a % c.period) := hcover
    _ = 2 ^ (a % c.period) % q := (sum1_mod_eq _ _).symm
    _ = 2 ^ a % q := (pow_two_mod_periodic hq horder a).symm

/-- Zero-power specialization of the same certificate. -/
theorem valid_capture0 (c : Certificate) (hc : c.Valid) (N : Nat)
    (hN : ∀ q, q ∈ c.moduli → N % q = c.target % q) :
    ∃ q, q ∈ c.moduli ∧ 1 < q ∧ q ∣ N := by
  rcases hc with ⟨_hL, hall, h0, _h1, _h2, _h3⟩
  rw [Certificate.Captures0, anyP_iff_exists_mem] at h0
  rcases h0 with ⟨q, hqmem, hcover⟩
  rcases (allP_iff_forall_mem.mp hall) q hqmem with ⟨hq, _hqM, _horder⟩
  refine ⟨q, hqmem, hq, ?_⟩
  apply Nat.dvd_of_mod_eq_zero
  calc
    N % q = c.target % q := hN q hqmem
    _ = 0 := hcover

/-- Progression-form corollary for three powers: the caller supplies only the
single residue-class congruence modulo `c.progression`. -/
theorem valid_capture3_of_progression (c : Certificate) (hc : c.Valid)
    (N a b d : Nat) (hclass : N % c.progression = c.target % c.progression) :
    ∃ q, q ∈ c.moduli ∧ 1 < q ∧ q ∣ N - (2 ^ a + 2 ^ b + 2 ^ d) := by
  exact valid_capture3 c hc N a b d
    (valid_target_mod_of_progression c hc N hclass)

theorem valid_capture2_of_progression (c : Certificate) (hc : c.Valid)
    (N a b : Nat) (hclass : N % c.progression = c.target % c.progression) :
    ∃ q, q ∈ c.moduli ∧ 1 < q ∧ q ∣ N - (2 ^ a + 2 ^ b) := by
  exact valid_capture2 c hc N a b
    (valid_target_mod_of_progression c hc N hclass)

theorem valid_capture1_of_progression (c : Certificate) (hc : c.Valid)
    (N a : Nat) (hclass : N % c.progression = c.target % c.progression) :
    ∃ q, q ∈ c.moduli ∧ 1 < q ∧ q ∣ N - 2 ^ a := by
  exact valid_capture1 c hc N a
    (valid_target_mod_of_progression c hc N hclass)

theorem valid_capture0_of_progression (c : Certificate) (hc : c.Valid)
    (N : Nat) (hclass : N % c.progression = c.target % c.progression) :
    ∃ q, q ∈ c.moduli ∧ 1 < q ∧ q ∣ N := by
  exact valid_capture0 c hc N
    (valid_target_mod_of_progression c hc N hclass)

/-! ## Equality-killer certificate

Divisibility leaves the exceptional possibility that the prime remainder is
the capturing modulus itself.  A second finite residue test excludes all such
equalities simultaneously.
-/

structure EqualityKiller where
  modulus : Nat
  period : Nat
  deriving Repr

namespace EqualityKiller

def GoodFor (k : EqualityKiller) (c : Certificate) : Prop :=
  0 < k.period ∧ 1 < k.modulus ∧ k.modulus ∣ c.progression ∧
    modPow 2 k.period k.modulus = 1

instance (k : EqualityKiller) (c : Certificate) : Decidable (k.GoodFor c) := by
  unfold GoodFor
  infer_instance

def Kills0 (k : EqualityKiller) (c : Certificate) (q : Nat) : Prop :=
  c.target % k.modulus ≠ q % k.modulus

def Kills1 (k : EqualityKiller) (c : Certificate) (q a : Nat) : Prop :=
  c.target % k.modulus ≠
    (q % k.modulus + Certificate.sum1Mod k.modulus a) % k.modulus

def Kills2 (k : EqualityKiller) (c : Certificate) (q a b : Nat) : Prop :=
  c.target % k.modulus ≠
    (q % k.modulus + Certificate.sum2Mod k.modulus a b) % k.modulus

def Kills3 (k : EqualityKiller) (c : Certificate) (q a b d : Nat) : Prop :=
  c.target % k.modulus ≠
    (q % k.modulus + Certificate.sum3Mod k.modulus a b d) % k.modulus

instance (k : EqualityKiller) (c : Certificate) (q : Nat) :
    Decidable (k.Kills0 c q) := by
  unfold Kills0
  infer_instance

instance (k : EqualityKiller) (c : Certificate) (q a : Nat) :
    Decidable (k.Kills1 c q a) := by
  unfold Kills1
  infer_instance

instance (k : EqualityKiller) (c : Certificate) (q a b : Nat) :
    Decidable (k.Kills2 c q a b) := by
  unfold Kills2
  infer_instance

instance (k : EqualityKiller) (c : Certificate) (q a b d : Nat) :
    Decidable (k.Kills3 c q a b d) := by
  unfold Kills3
  infer_instance

def AllKilled (k : EqualityKiller) (c : Certificate) : Prop :=
  AllP (fun q =>
    k.Kills0 c q ∧
    (∀ a : Fin k.period, k.Kills1 c q a.val) ∧
    (∀ a b : Fin k.period, k.Kills2 c q a.val b.val) ∧
    (∀ a b d : Fin k.period, k.Kills3 c q a.val b.val d.val)) c.moduli

instance (k : EqualityKiller) (c : Certificate) : Decidable (k.AllKilled c) := by
  unfold AllKilled
  infer_instance

def ValidFor (k : EqualityKiller) (c : Certificate) : Prop :=
  k.GoodFor c ∧ k.AllKilled c

instance (k : EqualityKiller) (c : Certificate) : Decidable (k.ValidFor c) := by
  unfold ValidFor
  infer_instance

/-- Reduced equality-killer check matching `Certificate.ReducedValid`: test
the constants `0`, `1`, `2` directly and test every exact triple. -/
def ReducedAllKilled (k : EqualityKiller) (c : Certificate) : Prop :=
  AllP (fun q =>
    k.Kills0 c q ∧
    k.Kills1 c q 0 ∧
    k.Kills1 c q 1 ∧
    (∀ a b d : Fin k.period, k.Kills3 c q a.val b.val d.val)) c.moduli

instance (k : EqualityKiller) (c : Certificate) :
    Decidable (k.ReducedAllKilled c) := by
  unfold ReducedAllKilled
  infer_instance

def ReducedValidFor (k : EqualityKiller) (c : Certificate) : Prop :=
  k.GoodFor c ∧ k.ReducedAllKilled c

instance (k : EqualityKiller) (c : Certificate) :
    Decidable (k.ReducedValidFor c) := by
  unfold ReducedValidFor
  infer_instance

end EqualityKiller

theorem kills1_of_split3 {k : EqualityKiller} {c : Certificate} {q n : Nat}
    (h : k.Kills3 c q (n + 1) n n) : k.Kills1 c q (n + 2) := by
  intro hbad
  apply h
  simpa [EqualityKiller.Kills1, EqualityKiller.Kills3,
    sum3Mod_split_single] using hbad

theorem kills2_of_split3_left {k : EqualityKiller} {c : Certificate}
    {q n b : Nat} (h : k.Kills3 c q n n b) : k.Kills2 c q (n + 1) b := by
  intro hbad
  apply h
  simpa [EqualityKiller.Kills2, EqualityKiller.Kills3,
    sum3Mod_split_pair_left] using hbad

theorem kills2_of_split3_right {k : EqualityKiller} {c : Certificate}
    {q a n : Nat} (h : k.Kills3 c q a n n) : k.Kills2 c q a (n + 1) := by
  intro hbad
  apply h
  simpa [EqualityKiller.Kills2, EqualityKiller.Kills3,
    sum3Mod_split_pair_right] using hbad

theorem kills2_zero_zero_of_kills1_one {k : EqualityKiller} {c : Certificate}
    {q : Nat} (h : k.Kills1 c q 1) : k.Kills2 c q 0 0 := by
  intro hbad
  apply h
  simpa [EqualityKiller.Kills1, EqualityKiller.Kills2,
    sum2Mod_zero_zero_eq_sum1Mod_one] using hbad

theorem EqualityKiller.validFor_of_reduced {k : EqualityKiller}
    {c : Certificate} (h : k.ReducedValidFor c) : k.ValidFor c := by
  rcases h with ⟨hgood, hall⟩
  refine ⟨hgood, ?_⟩
  rw [EqualityKiller.ReducedAllKilled, allP_iff_forall_mem] at hall
  rw [EqualityKiller.AllKilled, allP_iff_forall_mem]
  intro q hqmem
  rcases hall q hqmem with ⟨h0, h1, h2, h3⟩
  refine ⟨h0, ?_, ?_, h3⟩
  · rintro ⟨a, ha⟩
    cases a with
    | zero => exact h1
    | succ a =>
        cases a with
        | zero => exact h2
        | succ n =>
            apply kills1_of_split3
            exact h3 ⟨n + 1, by omega⟩ ⟨n, by omega⟩ ⟨n, by omega⟩
  · rintro ⟨a, ha⟩ ⟨b, hb⟩
    cases a with
    | zero =>
        cases b with
        | zero => exact kills2_zero_zero_of_kills1_one h2
        | succ n =>
            apply kills2_of_split3_right
            exact h3 ⟨0, hgood.1⟩ ⟨n, by omega⟩ ⟨n, by omega⟩
    | succ n =>
        apply kills2_of_split3_left
        exact h3 ⟨n, by omega⟩ ⟨n, by omega⟩ ⟨b, hb⟩

/-- The divisor characterization of primality is the only prime fact used by
the equality-killer argument. -/
def PrimeLike (p : Nat) : Prop :=
  1 < p ∧ ∀ d, d ∣ p → d = 1 ∨ d = p

/-- A positive number with a nontrivial divisor different from itself is not
prime-like.  This is the direct composite-row branch. -/
theorem not_primeLike_of_proper_divisor_ne {m D : Nat}
    (_hD : 0 < D) (hm : 1 < m) (hdiv : m ∣ D) (hne : D ≠ m) :
    ¬ PrimeLike D := by
  intro hprime
  rcases hprime.2 m hdiv with hm1 | hmD
  · exact (Nat.ne_of_gt hm) hm1
  · exact hne hmD.symm

private theorem captured_divisor_eq_prime {q p : Nat}
    (hq : 1 < q) (hp : PrimeLike p) (hqp : q ∣ p) : q = p := by
  by_cases heq : q = p
  · exact heq
  · exact False.elim ((not_primeLike_of_proper_divisor_ne
      (m := q) (D := p) (Nat.zero_lt_of_lt hp.1) hq hqp
      (Ne.symm heq)) hp)

private def reducedFin {L : Nat} (hL : 0 < L) (a : Nat) : Fin L :=
  ⟨a % L, Nat.mod_lt a hL⟩

/-- A valid coverage certificate plus a valid equality killer rules out a
prime-like remainder after three powers. -/
theorem no_primeLike_representation3 (c : Certificate) (k : EqualityKiller)
    (hc : c.Valid) (hk : k.ValidFor c) (N p a b d : Nat)
    (hclass : N % c.progression = c.target % c.progression)
    (hrep : N = p + (2 ^ a + 2 ^ b + 2 ^ d)) (hp : PrimeLike p) : False := by
  rcases valid_capture3_of_progression c hc N a b d hclass with
    ⟨q, hqmem, hq, hqdiv⟩
  have hqdivp : q ∣ p := by simpa [hrep] using hqdiv
  have hqp : q = p := captured_divisor_eq_prime hq hp hqdivp
  rcases hk.1 with ⟨hkL, hkm, hkmM, hkorder⟩
  have hqKilled := (allP_iff_forall_mem.mp hk.2) q hqmem
  let ar := reducedFin hkL a
  let br := reducedFin hkL b
  let dr := reducedFin hkL d
  have hkill := hqKilled.2.2.2 ar br dr
  change k.Kills3 c q (a % k.period) (b % k.period) (d % k.period) at hkill
  apply hkill
  have hsum : (2 ^ a + 2 ^ b + 2 ^ d) % k.modulus =
      Certificate.sum3Mod k.modulus (a % k.period) (b % k.period)
        (d % k.period) := by
    rw [sum3_mod_periodic hkm hkorder]
    exact sum3_mod_eq _ _ _ _
  calc
    c.target % k.modulus = N % k.modulus :=
      (mod_eq_of_progression hkmM hclass).symm
    _ = (p + (2 ^ a + 2 ^ b + 2 ^ d)) % k.modulus := by rw [hrep]
    _ = (q + (2 ^ a + 2 ^ b + 2 ^ d)) % k.modulus := by rw [hqp]
    _ = (q % k.modulus + (2 ^ a + 2 ^ b + 2 ^ d) % k.modulus) %
        k.modulus := Nat.add_mod ..
    _ = (q % k.modulus + Certificate.sum3Mod k.modulus
        (a % k.period) (b % k.period) (d % k.period)) % k.modulus := by rw [hsum]

theorem no_primeLike_representation2 (c : Certificate) (k : EqualityKiller)
    (hc : c.Valid) (hk : k.ValidFor c) (N p a b : Nat)
    (hclass : N % c.progression = c.target % c.progression)
    (hrep : N = p + (2 ^ a + 2 ^ b)) (hp : PrimeLike p) : False := by
  rcases valid_capture2_of_progression c hc N a b hclass with
    ⟨q, hqmem, hq, hqdiv⟩
  have hqdivp : q ∣ p := by simpa [hrep] using hqdiv
  have hqp : q = p := captured_divisor_eq_prime hq hp hqdivp
  rcases hk.1 with ⟨hkL, hkm, hkmM, hkorder⟩
  have hqKilled := (allP_iff_forall_mem.mp hk.2) q hqmem
  let ar := reducedFin hkL a
  let br := reducedFin hkL b
  have hkill := hqKilled.2.2.1 ar br
  change k.Kills2 c q (a % k.period) (b % k.period) at hkill
  apply hkill
  have hsum : (2 ^ a + 2 ^ b) % k.modulus =
      Certificate.sum2Mod k.modulus (a % k.period) (b % k.period) := by
    rw [sum2_mod_periodic hkm hkorder]
    exact sum2_mod_eq _ _ _
  calc
    c.target % k.modulus = N % k.modulus :=
      (mod_eq_of_progression hkmM hclass).symm
    _ = (p + (2 ^ a + 2 ^ b)) % k.modulus := by rw [hrep]
    _ = (q + (2 ^ a + 2 ^ b)) % k.modulus := by rw [hqp]
    _ = (q % k.modulus + (2 ^ a + 2 ^ b) % k.modulus) % k.modulus :=
      Nat.add_mod ..
    _ = (q % k.modulus + Certificate.sum2Mod k.modulus
        (a % k.period) (b % k.period)) % k.modulus := by rw [hsum]

theorem no_primeLike_representation1 (c : Certificate) (k : EqualityKiller)
    (hc : c.Valid) (hk : k.ValidFor c) (N p a : Nat)
    (hclass : N % c.progression = c.target % c.progression)
    (hrep : N = p + 2 ^ a) (hp : PrimeLike p) : False := by
  rcases valid_capture1_of_progression c hc N a hclass with
    ⟨q, hqmem, hq, hqdiv⟩
  have hqdivp : q ∣ p := by simpa [hrep] using hqdiv
  have hqp : q = p := captured_divisor_eq_prime hq hp hqdivp
  rcases hk.1 with ⟨hkL, hkm, hkmM, hkorder⟩
  have hqKilled := (allP_iff_forall_mem.mp hk.2) q hqmem
  let ar := reducedFin hkL a
  have hkill := hqKilled.2.1 ar
  change k.Kills1 c q (a % k.period) at hkill
  apply hkill
  have hsum : 2 ^ a % k.modulus =
      Certificate.sum1Mod k.modulus (a % k.period) := by
    rw [pow_two_mod_periodic hkm hkorder]
    exact sum1_mod_eq _ _
  calc
    c.target % k.modulus = N % k.modulus :=
      (mod_eq_of_progression hkmM hclass).symm
    _ = (p + 2 ^ a) % k.modulus := by rw [hrep]
    _ = (q + 2 ^ a) % k.modulus := by rw [hqp]
    _ = (q % k.modulus + 2 ^ a % k.modulus) % k.modulus := Nat.add_mod ..
    _ = (q % k.modulus + Certificate.sum1Mod k.modulus
        (a % k.period)) % k.modulus := by rw [hsum]

theorem no_primeLike_representation0 (c : Certificate) (k : EqualityKiller)
    (hc : c.Valid) (hk : k.ValidFor c) (N p : Nat)
    (hclass : N % c.progression = c.target % c.progression)
    (hrep : N = p) (hp : PrimeLike p) : False := by
  rcases valid_capture0_of_progression c hc N hclass with
    ⟨q, hqmem, hq, hqdiv⟩
  have hqdivp : q ∣ p := by simpa [hrep] using hqdiv
  have hqp : q = p := captured_divisor_eq_prime hq hp hqdivp
  rcases hk.1 with ⟨_hkL, _hkm, hkmM, _hkorder⟩
  have hqKilled := (allP_iff_forall_mem.mp hk.2) q hqmem
  apply hqKilled.1
  calc
    c.target % k.modulus = N % k.modulus :=
      (mod_eq_of_progression hkmM hclass).symm
    _ = p % k.modulus := by rw [hrep]
    _ = q % k.modulus := by rw [hqp]

def powTwoSum : List Nat → Nat
  | [] => 0
  | a :: as => 2 ^ a + powTwoSum as

def PrimePlusAtMostThree (N : Nat) : Prop :=
  ∃ p as, PrimeLike p ∧ as.length ≤ 3 ∧ N = p + powTwoSum as

/-- One theorem packages all four shorter-sum cases. -/
theorem progression_avoids_primePlusAtMostThree
    (c : Certificate) (k : EqualityKiller) (hc : c.Valid) (hk : k.ValidFor c)
    (N : Nat) (hclass : N % c.progression = c.target % c.progression) :
    ¬ PrimePlusAtMostThree N := by
  rintro ⟨p, as, hp, hlen, hrep⟩
  cases as with
  | nil =>
      exact no_primeLike_representation0 c k hc hk N p hclass
        (by simpa [powTwoSum] using hrep) hp
  | cons a as =>
      cases as with
      | nil =>
          exact no_primeLike_representation1 c k hc hk N p a hclass
            (by simpa [powTwoSum] using hrep) hp
      | cons b as =>
          cases as with
          | nil =>
              exact no_primeLike_representation2 c k hc hk N p a b hclass
                (by simpa [powTwoSum, Nat.add_assoc] using hrep) hp
          | cons d as =>
              cases as with
              | nil =>
                  exact no_primeLike_representation3 c k hc hk N p a b d hclass
                    (by simpa [powTwoSum, Nat.add_assoc] using hrep) hp
              | cons e es =>
                  simp at hlen

/-- Mixed pairwise-coprime odd row systems use the same finite coverage and
equality-killer data.  Composite unequal captures are rejected by the proper
divisor lemma; equality is passed to the existing killer. -/
theorem mixed_progression_avoids_primePlusAtMostThree
    (c : Certificate) (k : EqualityKiller)
    (_hrows : c.PairwiseCoprimeOddModuli)
    (hc : c.Valid) (hk : k.ValidFor c)
    (N : Nat) (hclass : N % c.progression = c.target % c.progression) :
    ¬ PrimePlusAtMostThree N :=
  progression_avoids_primePlusAtMostThree c k hc hk N hclass

/-- Every explicit member `target + progression * t` of a fully certified odd
progression is odd and avoids prime-like representations with at most three
powers. -/
theorem certified_odd_progression (c : Certificate) (k : EqualityKiller)
    (hc : c.FullValid) (hk : k.ValidFor c) (t : Nat) :
    (c.target + c.progression * t) % 2 = 1 ∧
      ¬ PrimePlusAtMostThree (c.target + c.progression * t) := by
  have hclass : (c.target + c.progression * t) % c.progression =
      c.target % c.progression := Nat.add_mul_mod_self_left ..
  exact ⟨odd_mod_two_of_class c hc.2 _ hclass,
    progression_avoids_primePlusAtMostThree c k hc.1 hk _ hclass⟩

/-- Reduced triple-only certificates feed the same final progression theorem. -/
theorem reduced_certified_odd_progression
    (c : Certificate) (k : EqualityKiller)
    (hc : c.ReducedFullValid) (hk : k.ReducedValidFor c) (t : Nat) :
    (c.target + c.progression * t) % 2 = 1 ∧
      ¬ PrimePlusAtMostThree (c.target + c.progression * t) := by
  exact certified_odd_progression c k
    ⟨Certificate.valid_of_reduced hc.1, hc.2⟩
    (EqualityKiller.validFor_of_reduced hk) t

/-- Generated mixed-row certificates invoke this focused entry point. -/
theorem reduced_certified_mixed_odd_progression
    (c : Certificate) (k : EqualityKiller)
    (hc : c.ReducedFullValid) (hrows : c.PairwiseCoprimeOddModuli)
    (hk : k.ReducedValidFor c) (t : Nat) :
    (c.target + c.progression * t) % 2 = 1 ∧
      ¬ PrimePlusAtMostThree (c.target + c.progression * t) := by
  have hcValid : c.Valid := Certificate.valid_of_reduced hc.1
  have hkValid : k.ValidFor c := EqualityKiller.validFor_of_reduced hk
  have hclass : (c.target + c.progression * t) % c.progression =
      c.target % c.progression := Nat.add_mul_mod_self_left ..
  exact ⟨odd_mod_two_of_class c hc.2 _ hclass,
    mixed_progression_avoids_primePlusAtMostThree
      c k hrows hcValid hkValid _ hclass⟩

/-! Small executable regression tests. -/

def round3 : Certificate where
  period := 6
  target := 39
  progression := 42
  moduli := [3, 7]

def killer7 : EqualityKiller where
  modulus := 7
  period := 3

example : round3.Captures3 0 0 0 := by native_decide
example : round3.Captures3 0 0 1 := by native_decide
example : ¬round3.Captures3 0 0 3 := by native_decide
example : ¬round3.Valid := by native_decide
example : ¬round3.ReducedValid := by native_decide
example : round3.OddClass := by native_decide
example : killer7.GoodFor round3 := by native_decide
example : ¬killer7.ValidFor round3 := by native_decide
example : ¬killer7.ReducedValidFor round3 := by native_decide

end Erdos10.Obstruction
