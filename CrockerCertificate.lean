/-!
Standalone Lean certificate for the explicit finite data in Crocker's
level-2 obstruction construction.

This file deliberately avoids Mathlib.  It is checked directly with:

  lean CrockerCertificate.lean
-/

namespace CrockerCertificate

def powMod (a e m : Nat) : Nat :=
  match e with
  | 0 => if m = 0 then 0 else 1 % m
  | n + 1 => if m = 0 then 0 else (powMod a n m * (a % m)) % m

def divides (d n : Nat) : Bool :=
  n % d == 0

def primeLoopFuel (n d : Nat) : Nat -> Bool
  | 0 => false
  | fuel + 1 =>
      if d * d > n then
        true
      else if divides d n then
        false
      else
        primeLoopFuel n (d + 1) fuel

def primeLoop (n d : Nat) : Bool :=
  primeLoopFuel n d 1000000

def isPrime (n : Nat) : Bool :=
  if n < 2 then
    false
  else if n == 2 then
    true
  else if divides 2 n then
    false
  else
    primeLoop n 3

def noDup : List Nat -> Bool
  | [] => true
  | x :: xs => (!(xs.contains x)) && noDup xs

def orderIs (q m : Nat) : Bool :=
  isPrime q
    && (powMod 2 m q == 1)
    && ((List.range m).all fun d => d == 0 || powMod 2 d q != 1)

def congruences : List (Nat × Nat × Nat) :=
  [ (0, 3, 7),
    (0, 5, 31),
    (1, 9, 73),
    (1, 10, 11),
    (8, 12, 13),
    (8, 15, 151),
    (4, 18, 19),
    (7, 20, 41),
    (5, 24, 241),
    (29, 30, 331),
    (2, 36, 37),
    (14, 36, 109),
    (17, 40, 61681),
    (34, 45, 631),
    (43, 45, 23311),
    (13, 48, 97),
    (37, 48, 673),
    (16, 60, 61),
    (19, 60, 1321),
    (26, 72, 433),
    (62, 72, 38737),
    (52, 90, 18837001),
    (37, 120, 4562284561),
    (49, 144, 577),
    (121, 144, 487824887233),
    (103, 180, 181),
    (106, 180, 54001),
    (229, 360, 168692292721) ]

def residuesCover720 : Bool :=
  (List.range 720).all fun x =>
    congruences.any fun (a, m, _) => x % m == a

def orderChecks : Bool :=
  congruences.all fun (_, m, q) => orderIs q m

def primes : List Nat :=
  congruences.map fun (_, _, q) => q

def distinctModuli : Bool :=
  noDup (2 :: 8191 :: primes)

def trialDivisionFuelAdequate : Bool :=
  ((List.range 1000000).length == 1000000)
    && ((1000000 : Nat) * 1000000 == 1000000000000)
    && ((8191 :: primes).all fun q => q < 1000000000000)

def avoid8191 (c : Nat) : Bool :=
  isPrime 8191
    && orderIs 8191 13
    && ((List.range 13).all fun d =>
      primes.all fun q => c % 8191 != (q + powMod 2 d 8191) % 8191)

def crtN : Nat :=
  20549659713846895339230826884746397449137971275347420864440736788647919650195378497605318334173164935935

def crtModulus : Nat :=
  35871349772030520707957578104881705756766856708190215887601336044856888184448946682960349026093161231216

def crtChecks : Bool :=
  (crtN % 16 == 15)
    && (crtN % 8191 == 0)
    && (congruences.all fun (a, _, q) => crtN % q == powMod 2 a q)
    && (crtModulus % 16 == 0)
    && (crtModulus % 8191 == 0)
    && (primes.all fun q => crtModulus % q == 0)

def crockerCertificate : Bool :=
  residuesCover720
    && orderChecks
    && distinctModuli
    && trialDivisionFuelAdequate
    && avoid8191 0
    && crtChecks

#guard residuesCover720
#guard orderChecks
#guard distinctModuli
#guard trialDivisionFuelAdequate
#guard avoid8191 0
#guard crtChecks
#guard crockerCertificate

theorem crockerCertificate_verified : crockerCertificate = true := by
  native_decide

end CrockerCertificate
