import GeneratedIntervalWitnessK3_2_8192
import GeneratedIntervalWitnessK3_8192_16384

namespace GeneratedIntervalWitnessK3_2_16384

open StandaloneErdos10

theorem representable_in_interval {n : Nat}
    (hlo : 2 <= n) (hhi : n < 16384) :
    Representable 3 n := by
  by_cases hmid : n < 8192
  · exact GeneratedIntervalWitnessK3_2_8192.representable_in_interval hlo hmid
  · exact GeneratedIntervalWitnessK3_8192_16384.representable_in_interval
      (by omega)
      hhi

end GeneratedIntervalWitnessK3_2_16384
