import StandaloneExceptionCriterion

/-!
Standalone divisor-obstruction criterion.

If every allowed power-sum subtracted from `N` has a proper nontrivial divisor,
then `N` is exceptional at that level.  This is the bridge from congruence-cover
certificates to the logical criterion for a negative resolution of Erdős #10.
-/

namespace StandaloneErdos10

def ProperDivisor (d n : Nat) : Prop :=
  1 < d /\ d < n /\ Exists fun c : Nat => n = d * c

def DivisorObstructsPowerSum (N : Nat) (as : List Nat) : Prop :=
  Exists fun d : Nat => ProperDivisor d (N - powTwoSum as)

def DivisorObstruction (k N : Nat) : Prop :=
  forall as : List Nat,
    as.length <= k -> DivisorObstructsPowerSum N as

def ConditionalDivisorObstruction (k N : Nat) : Prop :=
  forall as : List Nat,
    as.length <= k -> powTwoSum as < N -> DivisorObstructsPowerSum N as

def ModularObstruction (k N : Nat) : Prop :=
  forall as : List Nat,
    as.length <= k ->
      Exists fun q : Nat =>
        1 < q /\
          q < N - powTwoSum as /\
            N % q = powTwoSum as % q

def ConditionalModularObstruction (k N : Nat) : Prop :=
  forall as : List Nat,
    as.length <= k -> powTwoSum as < N ->
      Exists fun q : Nat =>
        1 < q /\
          q < N - powTwoSum as /\
            N % q = powTwoSum as % q

theorem dvd_sub_of_mod_eq {N s q : Nat} (hmod : N % q = s % q) :
    Exists fun c : Nat => N - s = q * c := by
  refine ⟨N / q - s / q, ?_⟩
  calc
    N - s = (N % q + q * (N / q)) - (s % q + q * (s / q)) := by
      rw [Nat.mod_add_div, Nat.mod_add_div]
    _ = (N % q + q * (N / q)) - (N % q + q * (s / q)) := by
      rw [hmod]
    _ = q * (N / q) - q * (s / q) := by
      rw [Nat.add_sub_add_left]
    _ = q * (N / q - s / q) := by
      rw [Nat.mul_sub]

theorem divisorObstruction_of_modularObstruction {k N : Nat}
    (h : ModularObstruction k N) : DivisorObstruction k N := by
  intro as hlen
  rcases h as hlen with ⟨q, hq1, hqLt, hmod⟩
  exact ⟨q, hq1, hqLt, dvd_sub_of_mod_eq hmod⟩

theorem conditionalDivisorObstruction_of_conditionalModularObstruction {k N : Nat}
    (h : ConditionalModularObstruction k N) :
    ConditionalDivisorObstruction k N := by
  intro as hlen hsum
  rcases h as hlen hsum with ⟨q, hq1, hqLt, hmod⟩
  exact ⟨q, hq1, hqLt, dvd_sub_of_mod_eq hmod⟩

theorem not_prime_of_proper_divisor {n d : Nat}
    (hd : ProperDivisor d n) : Not (Prime n) := by
  intro hp
  rcases hd with ⟨hd1, hdn, c, hn⟩
  rcases hp with ⟨_, hprime⟩
  rcases hprime d c hn with hd_eq | hc_eq
  · omega
  · subst c
    omega

theorem exceptional_of_divisorObstruction {k N : Nat}
    (h : DivisorObstruction k N) : Exceptional k N := by
  intro hrep
  rcases hrep with ⟨p, as, hp, hlen, hEq⟩
  rcases h as hlen with ⟨d, hd⟩
  have hpEq : p = N - powTwoSum as := by
    omega
  exact not_prime_of_proper_divisor (by simpa [hpEq] using hd) hp

theorem exceptional_of_conditionalDivisorObstruction {k N : Nat}
    (h : ConditionalDivisorObstruction k N) : Exceptional k N := by
  intro hrep
  rcases hrep with ⟨p, as, hp, hlen, hEq⟩
  have hp2 : 2 <= p := hp.1
  have hsum : powTwoSum as < N := by omega
  rcases h as hlen hsum with ⟨d, hd⟩
  have hpEq : p = N - powTwoSum as := by omega
  exact not_prime_of_proper_divisor (by simpa [hpEq] using hd) hp

theorem exceptional_of_modularObstruction {k N : Nat}
    (h : ModularObstruction k N) : Exceptional k N :=
  exceptional_of_divisorObstruction
    (divisorObstruction_of_modularObstruction h)

theorem exceptional_of_conditionalModularObstruction {k N : Nat}
    (h : ConditionalModularObstruction k N) : Exceptional k N :=
  exceptional_of_conditionalDivisorObstruction
    (conditionalDivisorObstruction_of_conditionalModularObstruction h)

def UnboundedDivisorObstructions (k : Nat) : Prop :=
  forall N0 : Nat,
    Exists fun N : Nat => N0 <= N /\ DivisorObstruction k N

def UnboundedModularObstructions (k : Nat) : Prop :=
  forall N0 : Nat,
    Exists fun N : Nat => N0 <= N /\ ModularObstruction k N

def UnboundedConditionalModularObstructions (k : Nat) : Prop :=
  forall N0 : Nat,
    Exists fun N : Nat => N0 <= N /\ ConditionalModularObstruction k N

theorem unbounded_exceptions_of_unbounded_divisorObstructions {k : Nat}
    (h : UnboundedDivisorObstructions k) : UnboundedExceptions k := by
  intro N0
  rcases h N0 with ⟨N, hN0, hObs⟩
  exact ⟨N, hN0, exceptional_of_divisorObstruction hObs⟩

theorem unbounded_divisorObstructions_of_unbounded_modularObstructions {k : Nat}
    (h : UnboundedModularObstructions k) :
    UnboundedDivisorObstructions k := by
  intro N0
  rcases h N0 with ⟨N, hN0, hObs⟩
  exact ⟨N, hN0, divisorObstruction_of_modularObstruction hObs⟩

theorem unbounded_exceptions_of_unbounded_modularObstructions {k : Nat}
    (h : UnboundedModularObstructions k) : UnboundedExceptions k :=
  unbounded_exceptions_of_unbounded_divisorObstructions
    (unbounded_divisorObstructions_of_unbounded_modularObstructions h)

theorem unbounded_exceptions_of_unbounded_conditionalModularObstructions {k : Nat}
    (h : UnboundedConditionalModularObstructions k) : UnboundedExceptions k := by
  intro N0
  rcases h N0 with ⟨N, hN0, hObs⟩
  exact ⟨N, hN0, exceptional_of_conditionalModularObstruction hObs⟩

theorem not_erdosProblem10_of_unbounded_divisorObstructions
    (h : forall k : Nat, UnboundedDivisorObstructions k) :
    Not ErdosProblem10 := by
  apply not_erdosProblem10_of_unbounded_exceptions
  intro k
  exact unbounded_exceptions_of_unbounded_divisorObstructions (h k)

theorem not_erdosProblem10_of_unbounded_modularObstructions
    (h : forall k : Nat, UnboundedModularObstructions k) :
    Not ErdosProblem10 := by
  apply not_erdosProblem10_of_unbounded_exceptions
  intro k
  exact unbounded_exceptions_of_unbounded_modularObstructions (h k)

theorem not_erdosProblem10_of_unbounded_conditionalModularObstructions
    (h : forall k : Nat, UnboundedConditionalModularObstructions k) :
    Not ErdosProblem10 := by
  apply not_erdosProblem10_of_unbounded_exceptions
  intro k
  exact unbounded_exceptions_of_unbounded_conditionalModularObstructions (h k)

end StandaloneErdos10
