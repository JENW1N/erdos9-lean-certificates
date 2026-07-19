import GeneratedIntervalWitnessK3_8192_10240
import GeneratedIntervalWitnessK3_10240_12288
import GeneratedIntervalWitnessK3_12288_14336
import GeneratedIntervalWitnessK3_14336_16384

namespace GeneratedIntervalWitnessK3_8192_16384

open StandaloneErdos10

theorem chunk0_length :
    GeneratedIntervalWitnessK3_8192_10240.witnesses.length = 2048 := by
  native_decide

theorem chunk1_length :
    GeneratedIntervalWitnessK3_10240_12288.witnesses.length = 2048 := by
  native_decide

theorem chunk2_length :
    GeneratedIntervalWitnessK3_12288_14336.witnesses.length = 2048 := by
  native_decide

theorem chunk3_length :
    GeneratedIntervalWitnessK3_14336_16384.witnesses.length = 2048 := by
  native_decide

theorem representable_in_interval {n : Nat}
    (hlo : 8192 <= n) (hhi : n < 16384) :
    Representable 3 n := by
  by_cases h0 : n < 10240
  · exact GeneratedIntervalWitnessK3_8192_10240.representable_in_interval
      (by
        simp [GeneratedIntervalWitnessK3_8192_10240.start]
        omega)
      (by
        rw [chunk0_length]
        simp [GeneratedIntervalWitnessK3_8192_10240.start]
        omega)
  ·
    by_cases h1 : n < 12288
    · exact GeneratedIntervalWitnessK3_10240_12288.representable_in_interval
        (by
          simp [GeneratedIntervalWitnessK3_10240_12288.start]
          omega)
        (by
          rw [chunk1_length]
          simp [GeneratedIntervalWitnessK3_10240_12288.start]
          omega)
    ·
      by_cases h2 : n < 14336
      · exact GeneratedIntervalWitnessK3_12288_14336.representable_in_interval
          (by
            simp [GeneratedIntervalWitnessK3_12288_14336.start]
            omega)
          (by
            rw [chunk2_length]
            simp [GeneratedIntervalWitnessK3_12288_14336.start]
            omega)
      ·
        exact GeneratedIntervalWitnessK3_14336_16384.representable_in_interval
          (by
            simp [GeneratedIntervalWitnessK3_14336_16384.start]
            omega)
          (by
            rw [chunk3_length]
            simp [GeneratedIntervalWitnessK3_14336_16384.start]
            omega)

end GeneratedIntervalWitnessK3_8192_16384
