import GeneratedIntervalWitnessK3_2_2050
import GeneratedIntervalWitnessK3_2050_4098
import GeneratedIntervalWitnessK3_4098_6146
import GeneratedIntervalWitnessK3_6146_8192

namespace GeneratedIntervalWitnessK3_2_8192

open StandaloneErdos10

theorem chunk0_length :
    GeneratedIntervalWitnessK3_2_2050.witnesses.length = 2048 := by
  native_decide

theorem chunk1_length :
    GeneratedIntervalWitnessK3_2050_4098.witnesses.length = 2048 := by
  native_decide

theorem chunk2_length :
    GeneratedIntervalWitnessK3_4098_6146.witnesses.length = 2048 := by
  native_decide

theorem chunk3_length :
    GeneratedIntervalWitnessK3_6146_8192.witnesses.length = 2046 := by
  native_decide

theorem representable_in_interval {n : Nat}
    (hlo : 2 <= n) (hhi : n < 8192) :
    Representable 3 n := by
  by_cases h0 : n < 2050
  · exact GeneratedIntervalWitnessK3_2_2050.representable_in_interval
      (by
        simp [GeneratedIntervalWitnessK3_2_2050.start]
        omega)
      (by
        rw [chunk0_length]
        simp [GeneratedIntervalWitnessK3_2_2050.start]
        omega)
  ·
    by_cases h1 : n < 4098
    · exact GeneratedIntervalWitnessK3_2050_4098.representable_in_interval
        (by
          simp [GeneratedIntervalWitnessK3_2050_4098.start]
          omega)
        (by
          rw [chunk1_length]
          simp [GeneratedIntervalWitnessK3_2050_4098.start]
          omega)
    ·
      by_cases h2 : n < 6146
      · exact GeneratedIntervalWitnessK3_4098_6146.representable_in_interval
          (by
            simp [GeneratedIntervalWitnessK3_4098_6146.start]
            omega)
          (by
            rw [chunk2_length]
            simp [GeneratedIntervalWitnessK3_4098_6146.start]
            omega)
      ·
        exact GeneratedIntervalWitnessK3_6146_8192.representable_in_interval
          (by
            simp [GeneratedIntervalWitnessK3_6146_8192.start]
            omega)
          (by
            rw [chunk3_length]
            simp [GeneratedIntervalWitnessK3_6146_8192.start]
            omega)

end GeneratedIntervalWitnessK3_2_8192
