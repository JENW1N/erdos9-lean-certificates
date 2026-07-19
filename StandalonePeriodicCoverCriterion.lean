import StandaloneObstructionCriterion

/-!
Finite periodic-cover criterion.

This is the standalone Lean interface for certificates of the form used by the
search scripts: a finite check on exponent residues modulo `period` implies a
conditional modular obstruction for arbitrary exponent lists.
-/

namespace StandaloneErdos10

def ReduceExponents (period : Nat) (as : List Nat) : List Nat :=
  as.map fun a => a % period

def PowerPeriod (q period : Nat) : Prop :=
  0 < period /\ 1 < q /\ 2 ^ period % q = 1

def ResidueClassFor (target : Nat) (moduli : List Nat) (N : Nat) : Prop :=
  forall q : Nat, q ∈ moduli -> N % q = target % q

def PeriodicCover (k period target : Nat) (moduli : List Nat) : Prop :=
  forall as : List Nat,
    as.length <= k ->
      Exists fun q : Nat =>
        q ∈ moduli /\
          PowerPeriod q period /\
            target % q = powTwoSum (ReduceExponents period as) % q

def PeriodicCoverSmallModuli (k _period : Nat) (moduli : List Nat) (N : Nat) : Prop :=
  forall as : List Nat,
    as.length <= k -> powTwoSum as < N ->
      forall q : Nat, q ∈ moduli -> q < N - powTwoSum as

theorem modEq_mul {q x x' y y' : Nat}
    (hx : x % q = x' % q) (hy : y % q = y' % q) :
    (x * y) % q = (x' * y') % q := by
  rw [Nat.mul_mod, hx, hy]
  rw [← Nat.mul_mod]

theorem modEq_add {q x x' y y' : Nat}
    (hx : x % q = x' % q) (hy : y % q = y' % q) :
    (x + y) % q = (x' + y') % q := by
  rw [Nat.add_mod, hx, hy]
  rw [← Nat.add_mod]

theorem modEq_pow {q x y : Nat} (h : x % q = y % q) (e : Nat) :
    x ^ e % q = y ^ e % q := by
  induction e with
  | zero => rfl
  | succ e ih =>
      rw [Nat.pow_succ, Nat.pow_succ]
      exact modEq_mul ih h

theorem pow_two_mod_periodic {q period : Nat}
    (hp : PowerPeriod q period) (a : Nat) :
    2 ^ a % q = 2 ^ (a % period) % q := by
  rcases hp with ⟨hperiod, hq, horder⟩
  have horder' : 2 ^ period % q = 1 % q := by
    rw [horder, Nat.mod_eq_of_lt hq]
  have hpow : (2 ^ period) ^ (a / period) % q =
      1 ^ (a / period) % q := by
    exact modEq_pow horder' (a / period)
  calc
    2 ^ a % q =
        2 ^ (a % period + period * (a / period)) % q := by
      rw [Nat.mod_add_div]
    _ = (2 ^ (a % period) * (2 ^ period) ^ (a / period)) % q := by
      rw [Nat.pow_add, Nat.pow_mul]
    _ = (2 ^ (a % period) * 1 ^ (a / period)) % q := by
      exact modEq_mul rfl hpow
    _ = 2 ^ (a % period) % q := by
      simp

theorem powTwoSum_mod_periodic {q period : Nat}
    (hp : PowerPeriod q period) (as : List Nat) :
    powTwoSum as % q = powTwoSum (ReduceExponents period as) % q := by
  induction as with
  | nil =>
      simp [powTwoSum, ReduceExponents]
  | cons a as ih =>
      simp [powTwoSum, ReduceExponents]
      exact modEq_add (pow_two_mod_periodic hp a) ih

theorem conditionalModularObstruction_of_periodicCover {k period target N : Nat}
    {moduli : List Nat}
    (hres : ResidueClassFor target moduli N)
    (hcover : PeriodicCover k period target moduli)
    (hsmall : PeriodicCoverSmallModuli k period moduli N) :
    ConditionalModularObstruction k N := by
  intro as hlen hsum
  rcases hcover as hlen with ⟨q, hqmem, hp, htarget⟩
  refine ⟨q, hp.2.1, hsmall as hlen hsum q hqmem, ?_⟩
  calc
    N % q = target % q := hres q hqmem
    _ = powTwoSum (ReduceExponents period as) % q := htarget
    _ = powTwoSum as % q := (powTwoSum_mod_periodic hp as).symm

theorem exceptional_of_periodicCover {k period target N : Nat}
    {moduli : List Nat}
    (hres : ResidueClassFor target moduli N)
    (hcover : PeriodicCover k period target moduli)
    (hsmall : PeriodicCoverSmallModuli k period moduli N) :
    Exceptional k N :=
  exceptional_of_conditionalModularObstruction
    (conditionalModularObstruction_of_periodicCover hres hcover hsmall)

end StandaloneErdos10
