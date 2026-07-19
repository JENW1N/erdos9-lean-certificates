import Mathlib

namespace AGENT4ParabolicCarryCounterexample

def K : ℕ := 8
def F : ℕ := 1048576
def M : ℕ := 21
def N1 : ℕ := F * F / 2
def mean : ℕ := N1 / 2 ^ (M - 1)
def muLow : ℕ := 524161
def muHigh : ℕ := 524415

theorem determinantOne :
    (1 - 8 * (1 : ℤ)) * (1 + 8 * (1 : ℤ)) + 64 * (1 : ℤ) ^ 2 = 1 := by
  norm_num

theorem chartSize : N1 = 2 ^ 39 := by
  norm_num [N1, F]

theorem meanValue : mean = 524288 := by
  norm_num [mean, N1, F, M]

theorem liftSplit : muLow + muHigh = F := by
  norm_num [muLow, muHigh, F]

theorem carryDifference : (muLow : ℤ) - muHigh = -254 := by
  norm_num [muLow, muHigh]

theorem positiveDiscrepancy : muHigh - mean = 127 := by
  norm_num [muHigh, mean, N1, F, M]

theorem exceedsKSquared : muHigh - mean > K ^ 2 := by
  norm_num [muHigh, mean, N1, F, M, K]

end AGENT4ParabolicCarryCounterexample
